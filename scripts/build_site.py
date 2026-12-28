#!/usr/bin/env python3
"""生成规则网站的静态文件，输出到 site/dist/（不提交，由 .github/workflows/site.yml 部署到 Cloudflare Workers）。

用法：python3 scripts/build_site.py

- 网页：规则列表、每个规则的详情、配置生成、使用说明，数据全部来自 data/services/ 和根目录 README。
- 订阅文件：把 rules/ 里的规则文件原样复制到 /<工具>/<文件名>（如 /mihomo/netflix.yaml），内容与 GitHub raw 相同。
- data.json：配置生成页用的规则数据和排序约束。

只依赖 Python 3.9+ 标准库，复用 build.py 的解析结果。
"""
from __future__ import annotations

import datetime
import html
import json
import re
import shutil
import subprocess
import sys

import build as b

SRC = b.ROOT / "site" / "src"
DIST = b.ROOT / "site" / "dist"
SITE_NAME = "代理分流规则"
TOOL_LABEL = {"mihomo": "mihomo", "surge": "Surge"}
FILES_WARN, FILES_MAX = 19500, 20000  # Cloudflare 免费版每次部署最多 20,000 个文件，超过会部署失败，提前警告
# 配置生成页「推荐配置」载入的规则和策略，顺序由排序约束决定
RECOMMENDED = {
    "DIRECT": ["lan", "steam-download", "microsoft", "apple", "streaming-cn", "cn"],
    "REJECT": ["ads"],
    "AI": ["openai", "anthropic", "google-ai", "xai", "perplexity", "microsoft-copilot"],
    "YouTube": ["youtube"],
    "Netflix": ["netflix"],
    "Spotify": ["spotify"],
    "Streaming": ["apple-tv", "streaming-intl"],  # Apple 直连，Apple TV 要单独写出来
    "Telegram": ["telegram"],
    "Social": ["x", "meta", "discord"],
    "PROXY": ["google", "github", "steam", "intl"],
}
SITE_HOST = "rules.hoshinoshion.org"  # 只用于显示，复制时用访问者当前的域名
LARGE_PREVIEW = 200  # cn / intl 有十几万条，详情页只显示开头这些

# 规则在配置里的固定位置，数字小的写在前面；没列出的都是 2
TIERS = {"lan": 0, "ads": 1, "intl": 3, "cn": 4}
# 自动计算的结果和规则说明不一致时，以说明为准：(写在前面的, 写在后面的)
ORDER_OVERRIDES = {
    # 两者互有重叠（tvb.com 与 news.now.com），streaming-intl 的说明要求写在新闻规则前面
    ("streaming-intl", "news-intl-zh"),
}
# 同时选了第三个规则时不再适用的约束，避免形成循环：(写在前面的, 写在后面的) → 第三个规则。
# 国际中文媒体要先于 Now TV（news.now.com），但海外流媒体合集要先于国际中文媒体，又要晚于 Now TV；
# 三个都用时优先保证流媒体能播放，Now 新闻跟着 Now TV 走
ORDER_UNLESS = {("news-intl-zh", "now-tv"): "streaming-intl"}
# 两个规则收录了完全相同的条目时，条目数相差这么多倍才认为小的更具体、应写在前面
SPECIFIC_RATIO = 10

HEADERS = """\
/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Content-Security-Policy: default-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'
"""


class SiteError(Exception):
    pass


def warn(text: str) -> None:
    """数据问题只警告，不中断构建：规则更新比排序提示重要。在 GitHub Actions 里显示为警告。"""
    print(f"::warning::{text}", file=sys.stderr)


# ---------------------------------------------------------------------------
# 排序约束
# ---------------------------------------------------------------------------

def covers(c: b.Service, kind: str, e: str, c_domain: set[str], c_suffix: set[str]) -> str:
    """c 会不会匹配到条目 e：same 表示收录了相同的条目，wider 表示被更宽的条目覆盖，空表示不会。"""
    if e in (c_suffix if kind == "suffix" else c_domain):
        return "same"
    return "wider" if e in c_suffix or b.covered(e, c_suffix) or any(k in e for k in c.keyword) else ""


def order_constraints(services: dict[str, b.Service]) -> list[dict]:
    """算出哪些规则必须写在哪些规则之前。cn / intl / lan / ads 的位置由 TIERS 决定，不在这里比对。

    每条约束除了 before、after、why，还有：
      hosts   重叠的域名，用于提示；没有时表示 before 全部包含在 after 里
      covers  重叠的部分还会被哪些规则匹配。每组里都有一个规则写在 after 前面时，before 和 after 的先后不影响结果
      prefer  重叠的部分都属于这些规则，而两边都包含它们，先后只是偏好：默认 before 在前，写反不算错
    """
    included = {i: set(b.Target.closure(s, services, "includes")) for i, s in services.items()}
    normal = [s for s in services.values() if s.id not in TIERS]
    sets = {s.id: (set(s.domain), set(s.suffix)) for s in normal}
    out, prefer = [], []

    def overlaps(a: b.Service, c: b.Service) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
        """a 的域名里会被 c 匹配到的部分：(被 c 更宽的条目覆盖的, 两边完全相同的)。"""
        found = {"wider": [], "same": [], "": []}
        for kind, items in (("domain", a.domain), ("suffix", a.suffix)):
            for e in items:
                found[covers(c, kind, e, *sets[c.id])].append((kind, e))
        return found["wider"], found["same"]

    def add(first: b.Service, then: b.Service, entries: list[tuple[str, str]]) -> None:
        c = {"before": first.id, "after": then.id}
        if entries:
            c["hosts"] = entries[0][1] + (f" 等 {len(entries)} 条" if len(entries) > 1 else " ")
            c["why"] = f"{c['hosts']}也会被「{then.name}」匹配"
            groups = {frozenset(s.id for s in normal if s.id not in (first.id, then.id) and covers(s, *e, *sets[s.id]))
                      for e in entries}
        else:
            c["why"] = f"「{then.name}」包含「{first.name}」的全部规则"
            groups = {frozenset(i for i in sets if first.id in included[i] and i != then.id)}
        if all(groups):  # 有一条没有其他规则匹配，就一定受先后影响
            c["covers"] = sorted(sorted(g) for g in groups if not any(o < g for o in groups))
        if (first.id, then.id) in ORDER_UNLESS:
            c["unless"] = ORDER_UNLESS[first.id, then.id]
        out.append(c)

    for i, x in enumerate(normal):
        for y in normal[i + 1:]:
            if y.id in included[x.id] or x.id in included[y.id]:
                add(*((y, x) if y.id in included[x.id] else (x, y)), [])
                continue
            x_wider, x_same = overlaps(x, y)
            y_wider, y_same = overlaps(y, x)
            nx, ny = len(x.domain + x.suffix), len(y.domain + y.suffix)
            override = (x.id, y.id) in ORDER_OVERRIDES or (y.id, x.id) in ORDER_OVERRIDES
            entries = x_wider + x_same + y_wider
            shared = [i for i in sorted(included[x.id] & included[y.id])
                      if any(covers(services[i], *e, *sets[i]) for e in entries)]
            if not override and entries and all(any(covers(services[i], *e, *sets[i]) for i in shared) for e in entries):
                # 包含规则少的是某个服务自己的合集（如 Google），多的是跨服务的合集（如海外流媒体），前者默认在前
                first, then = (x, y) if len(included[x.id]) <= len(included[y.id]) else (y, x)
                names = "、".join(services[i].name for i in shared)
                prefer.append({"before": first.id, "after": then.id, "prefer": shared,
                               "why": f"两者都包含 {names}，{names} 会跟着写在前面的走"})
                continue
            if override:
                x_first = (x.id, y.id) in ORDER_OVERRIDES
            elif x_wider and y_wider:
                x_first = len(x_wider) >= len(y_wider)
                warn(f"{x.id} 和 {y.id} 互相覆盖（{x_wider[0][1]} / {y_wider[0][1]}），暂按 {x.id if x_first else y.id} 在前，"
                     "请按规则说明在 ORDER_OVERRIDES 里指定顺序")
            elif x_wider or y_wider:
                x_first = bool(x_wider)
            elif x_same and max(nx, ny) >= SPECIFIC_RATIO * min(nx, ny):
                x_first = nx < ny
            else:
                continue
            if found := (x_wider + x_same if x_first else y_wider + y_same) or entries:
                add(*((x, y) if x_first else (y, x)), found)
    return drop_cycles(out, included) + prefer


def drop_cycles(constraints: list[dict], included: dict[str, set[str]]) -> list[dict]:
    """逐条加入约束，会形成循环的去掉并警告（自动排序要求没有循环）。包含关系和人工指定的先加入，不会被去掉。"""
    def sure(c: dict) -> bool:
        return c["before"] in included[c["after"]] or (c["before"], c["after"]) in ORDER_OVERRIDES

    later: dict[str, set[str]] = {}
    kept = []
    for c in sorted(constraints, key=lambda c: not sure(c)):
        if "unless" not in c:
            seen, todo = set(), [c["after"]]
            while todo:
                n = todo.pop()
                if n not in seen:
                    seen.add(n)
                    todo += later.get(n, ())
            if c["before"] in seen:
                warn(f"排序约束 {c['before']} → {c['after']} 和其他约束形成循环，已忽略；请检查 ORDER_OVERRIDES / ORDER_UNLESS")
                continue
            later.setdefault(c["before"], set()).add(c["after"])
        kept.append(c)
    return kept


# ---------------------------------------------------------------------------
# Markdown（只支持规则说明和 README 用到的语法）
# ---------------------------------------------------------------------------

esc = html.escape


def fix_link(url: str, services: dict[str, b.Service]) -> str:
    if re.match(r"https?://|#", url):
        return url
    if m := re.fullmatch(r"(?:\.\./|rules/mihomo/)([a-z0-9-]+)/", url):
        if m[1] not in services:
            raise SiteError(f"说明里的链接指向不存在的规则：{url}")
        return f"/rules/{m[1]}/"
    return f"{b.REPO}/blob/main/{url.lstrip('./')}"


def md_inline(text: str, services: dict[str, b.Service]) -> str:
    kept: list[str] = []

    def keep(s: str) -> str:
        kept.append(s)
        return f"\0{len(kept) - 1}\0"

    text = re.sub(r"`([^`]+)`", lambda m: keep(f"<code>{esc(m[1])}</code>"), text)
    text = esc(text, quote=False)

    def link(m: re.Match) -> str:
        url = fix_link(html.unescape(m[2]), services)
        ext = ' rel="noopener"' if url.startswith("http") else ""
        return keep(f'<a href="{esc(url)}"{ext}>') + m[1] + "</a>"

    text = re.sub(r"\[((?:[^\[\]]|\[[^\]]*\])+)\]\(([^)\s]+)\)", link, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    while "\0" in text:
        text = re.sub(r"\0(\d+)\0", lambda m: kept[int(m[1])], text)
    return text


def md_block(lines: list[str], services: dict[str, b.Service]) -> str:
    out: list[str] = []
    i = 0
    inline = lambda t: md_inline(t, services)
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            end = lines.index("```", i + 1)
            out.append(code_block("\n".join(lines[i + 1:end])))
            i = end + 1
        elif m := re.match(r"(#+) (.+)", line):
            out.append(f"<h{len(m[1])}>{inline(m[2])}</h{len(m[1])}>")
            i += 1
        elif line.startswith("|"):
            end = next((j for j in range(i, len(lines)) if not lines[j].startswith("|")), len(lines))
            rows = [[c.strip() for c in l.strip().strip("|").split(" | ")] for l in lines[i:end]]
            head = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[2:])
            out.append(f'<div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
            i = end
        elif line.startswith("- "):
            end = next((j for j in range(i, len(lines)) if not lines[j].startswith("- ")), len(lines))
            out.append("<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in lines[i:end]) + "</ul>")
            i = end
        elif line.strip():
            out.append(f"<p>{inline(line)}</p>")
            i += 1
        else:
            i += 1
    return "\n".join(out)


def code_block(text: str) -> str:
    # 页面脚本会把其中的 GitHub raw 链接换成本站链接（域名在构建时未知）；没有脚本时 raw 链接同样可用
    return (f'<div class="code"><button type="button" class="btn small" data-copy-code>复制</button>'
            f"<pre><code>{esc(text, quote=False)}</code></pre></div>")


def readme_section(title: str) -> list[str]:
    lines = (b.ROOT / "README.md").read_text(encoding="utf-8").splitlines()
    try:
        start = lines.index(f"## {title}")
    except ValueError:
        raise SiteError(f"README.md 里找不到「{title}」一节，使用说明页需要它") from None
    fence = False
    for end in range(start + 1, len(lines)):
        fence ^= lines[end].startswith("```")
        if lines[end].startswith("## ") and not fence:
            return lines[start + 1:end]
    return lines[start + 1:]


# ---------------------------------------------------------------------------
# 页面
# ---------------------------------------------------------------------------

ICONS = {
    "copy": '<rect class="v" x="8" y="8" width="12" height="12" rx="2.5"/><path class="v" d="M16 8V6.5A2.5 2.5 0 0 0 13.5 4h-7A2.5 2.5 0 0 0 4 6.5v7A2.5 2.5 0 0 0 6.5 16H8"/><path class="ok" d="m5 12.5 4.5 4.5L19 7.5"/>',
    "auto": '<circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 1 0 16Z" fill="currentColor"/>',
    "light": '<circle cx="12" cy="12" r="4"/><path d="M12 3v1.5M12 19.5V21M3 12h1.5M19.5 12H21M5.6 5.6l1.1 1.1M17.3 17.3l1.1 1.1M5.6 18.4l1.1-1.1M17.3 6.7l1.1-1.1"/>',
    "dark": '<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"/>',
    "github": '<path d="M12 .3a12 12 0 0 0-3.8 23.4c.6.1.8-.3.8-.6v-2c-3.3.7-4-1.6-4-1.6-.6-1.4-1.4-1.8-1.4-1.8-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.8 1.3 3.5 1 0-.8.4-1.3.7-1.6-2.700-.3-5.5-1.3-5.5-6 0-1.2.5-2.3 1.3-3.1-.2-.4-.6-1.6 0-3.2 0 0 1-.3 3.4 1.2a11.5 11.5 0 0 1 6 0c2.3-1.5 3.3-1.2 3.3-1.2.6 1.6.2 2.8 0 3.2.9.8 1.3 1.9 1.3 3.2 0 4.6-2.8 5.6-5.5 5.9.5.4.9 1 .9 2.2v3.3c0 .3.1.7.8.6A12 12 0 0 0 12 .3Z"/>',
    "add": '<path class="v" d="M12 5v14"/><path class="v" d="M5 12h14"/><path class="ok" d="m5 12.5 4.5 4.5L19 7.5"/>',
}


def icon(name: str) -> str:
    return f'<svg class="i-{name}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def page(path: str, title: str, desc: str, body: str, scripts: tuple[str, ...] = (), version: str = "",
         hero: str = "", cls: str = "") -> str:
    nav = "".join(
        f'<a href="{href}"{" aria-current=page" if path.startswith(href) else ""}>{label}</a>'
        for href, label in (("/rules/", "规则"), ("/config/", "配置"),
                            ("/lookup/", "查询"), ("/guide/", "说明")))
    full = SITE_NAME if path == "/" else f"{title} · {SITE_NAME}"
    tags = "".join(f'<script type="module" src="/{s}"></script>' for s in ("app.js", *scripts))
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#eaddea" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#352738" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/geist.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
<script src="/theme.js"></script>
{tags}
</head>
<body{f' class="{cls}"' if cls else ""}>
<a class="skip" href="#main">跳到正文</a>
<header class="top"><div class="wrap"><a class="brand" href="/" title="首页"><img src="/favicon.svg" alt="{SITE_NAME}首页" width="28" height="28"></a><nav aria-label="主导航">{nav}</nav><div class="top-tools"><button type="button" class="icon" id="theme">{icon("auto")}{icon("light")}{icon("dark")}</button><a class="icon" href="{b.REPO}" rel="noopener" title="GitHub" aria-label="GitHub">{icon("github")}</a></div></div></header>
<main id="main">
{hero}{f'<div class="wrap body">{body}</div>' if body else ""}</main>
{f'<footer><div class="wrap">{version}</div></footer>' if version else ""}
<div id="toast" role="status" aria-live="polite"></div>
</body>
</html>
"""


def copy_btn(path: str, label: str, title: str) -> str:
    return f'<button type="button" class="btn small" data-copy-path="{path}" title="{esc(title)}">{label}</button>'


MARK = ('<svg class="mark" viewBox="5 5 22 23" aria-hidden="true">'
        '<path d="M14.7 5.5h2.6v21.5h-2.6z"/>'
        '<path d="M8 7.5H21.6L25.8 11.2L21.6 14.9H8A1.3 1.3 0 0 1 6.7 13.6V8.8A1.3 1.3 0 0 1 8 7.5Z"/>'
        '<path d="M24 16.5H10.4L6.2 20.2L10.4 23.9H24A1.3 1.3 0 0 0 25.3 22.6V17.8A1.3 1.3 0 0 0 24 16.5Z"/></svg>')


def board(x: int, y: int, w: int, h: int, right: bool, cls: str) -> str:
    """一块路牌：一端尖、一端圆角，和 logo 同形。"""
    t, r = h * .5, h * .16
    d = (f"M{x + r:.0f} {y}H{x + w - t:.0f}L{x + w} {y + h / 2:.0f}L{x + w - t:.0f} {y + h}H{x + r:.0f}A{r:.0f} {r:.0f} 0 0 1 {x} {y + h - r:.0f}V{y + r:.0f}A{r:.0f} {r:.0f} 0 0 1 {x + r:.0f} {y}Z" if right else
         f"M{x + w - r:.0f} {y}H{x + t:.0f}L{x} {y + h / 2:.0f}L{x + t:.0f} {y + h}H{x + w - r:.0f}A{r:.0f} {r:.0f} 0 0 0 {x + w} {y + h - r:.0f}V{y + r:.0f}A{r:.0f} {r:.0f} 0 0 0 {x + w - r:.0f} {y}Z")
    return f'<path class="{cls}" d="{d}"/>'


def home_page() -> str:
    """首页：标题，背景是山丘和一块路牌（与 logo 同形）。画面随高度缩放，窗口更宽时只拉长山丘，太阳和路牌不变形。"""
    fixed = '<svg x="20.83%" viewBox="1019.5 60 1 840" preserveAspectRatio="xMidYMax" overflow="visible">'  # 以路牌柱子（x=1020，宽度的 70.83%）为中心
    art = (f'<svg class="art" aria-hidden="true">{fixed}<circle class="p0" cx="1130" cy="330" r="190"/></svg>'
           '<svg viewBox="0 60 1440 840" preserveAspectRatio="none" overflow="visible">'  # 山丘四周多画一点，边缘不露缝
           '<path class="p1" d="M-10 640H0C200 560 380 560 600 610S1000 470 1200 480S1380 520 1440 500H1450V910H-10Z"/>'
           '<path class="p2" d="M-10 740H0C260 660 480 690 720 700S1160 580 1440 620H1450V910H-10Z"/>'
           '<path class="p5" d="M-10 830H0C300 780 620 800 860 770S1240 700 1440 730H1450V910H-10Z"/></svg>'
           f'{fixed}<path class="p4" d="M1011 400h18v366h-18z"/>' + board(935, 430, 196, 70, True, "p3") + board(908, 518, 196, 70, False, "p6") + "</svg></svg>")
    return f"""<div class="front"><section class="hero"><h1>代理分流规则</h1><p>订阅分流规则，或生成 mihomo、Surge 配置</p>
<div class="go"><a class="btn primary" href="/rules/">浏览规则</a><a class="btn" href="/config/">生成配置</a></div></section></div>
{art}"""


def index_page(services: list[b.Service], files: dict) -> str:
    cats = b.by_category(services)
    chips = f'<button type="button" class="chip" data-cat="" aria-pressed="true">全部<small>{len(services)}</small></button>' + "".join(
        f'<button type="button" class="chip" data-cat="{esc(c)}" aria-pressed="false">{esc(c)}<small>{len(i)}</small></button>' for c, i in cats)
    groups = []
    for cat, items in cats:
        cells = []
        for s in items:
            summary = s.summary or s.desc
            tag = '<span class="tag">合集</span>' if b.is_collection(s) else ""
            paths = " ".join(f'data-{t}="/{t}/{files[t][s.id][0].filename}"' for t in files)
            cells.append(
                f'<li class="rule" data-search="{esc(f"{s.id} {s.name} {s.group} {summary}".lower())}">'
                f'<div class="r-name"><a href="/rules/{s.id}/">{esc(s.name)}</a>{tag}</div>'
                f'<div class="r-sum" title="{esc(summary)}">{esc(summary)}</div>'
                f'<div class="r-act"><button type="button" class="icon" data-copy-rule {paths} title="复制订阅链接" '
                f'aria-label="复制 {esc(s.name)} 的订阅链接">{icon("copy")}</button>'
                f'<button type="button" class="icon add" data-add="{s.id}" data-icon title="加入配置" '
                f'aria-pressed="false" aria-label="把 {esc(s.name)} 加入配置">{icon("add")}</button></div></li>')
        groups.append(f'<section class="group" data-cat="{esc(cat)}"><h2>{esc(cat)}</h2>'
                      f'<ul class="rules">{"".join(cells)}</ul><button type="button" class="more" hidden></button></section>')
    tools = "".join(f'<button type="button" data-tool="{t}" aria-pressed="{str(i == 0).lower()}">{TOOL_LABEL[t]}</button>'
                    for i, t in enumerate(files))
    return f"""<div class="panes split"><aside class="side"><h1>规则</h1>
<div class="find"><input type="search" id="q" placeholder="搜索" aria-label="搜索规则" autocomplete="off"><kbd>/</kbd></div>
<div class="tool-pick"><span id="t-label">链接格式</span><div class="seg" role="group" aria-labelledby="t-label">{tools}</div></div>
<div class="chips" role="group" aria-label="按分类筛选">{chips}</div></aside>
<div class="list">{"".join(groups)}
<p class="empty" id="none" hidden>没有找到</p>
<p id="to-lookup" hidden><a href="/lookup/"></a></p></div></div>"""


def rule_page(s: b.Service, services: dict[str, b.Service], files: dict, constraints: list[dict]) -> str:
    link = lambda i: f'<a href="/rules/{i}/">{esc(services[i].name)}</a>'
    c = b.counts(s)
    facts = [("分类", esc(s.category)), ("规则 ID", f"<code>{s.id}</code>")]
    if s.policy:
        facts.append(("建议策略", f"<code>{esc(s.policy)}</code>"))
    if s.url:
        facts.append(("官网", f'<a href="{esc(s.url)}" rel="noopener">{esc(re.sub("^https?://(www[.])?", "", s.url).split("/")[0])}</a>'))
    if inc := b.Target.closure(s, services, "includes"):
        facts.append(("包含", "、".join(map(link, inc))))
    if by := b.Target.closure(s, services, "included_by"):
        facts.append(("被包含于", "、".join(map(link, by))))
    if s.asn:
        facts.append(("ASN", "、".join(f"AS{a}" for a in s.asn)))
    facts += [("探索时间", f'<span title="最近一次人工查找来源与域名的日期">{s.explored}</span>'),
              ("源文件", f'<a href="{b.REPO}/blob/main/data/services/{s.id}.txt" rel="noopener">{s.id}.txt</a>')]
    facts_html = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)

    rows = []
    for t in b.TARGETS:
        for f in files[t.id][s.id]:
            path = f"/{t.id}/{f.filename}"
            rows.append(f'<tr><td>{TOOL_LABEL[t.id]}</td><td><a href="{path}">{f.filename}</a></td><td>{f.kind}</td>'
                        f'<td class="num">{f.count:,}</td><td>{copy_btn(path, "复制", f"复制 {f.filename} 的订阅链接")}</td></tr>')

    usage = "".join(f"<div><h3>{TOOL_LABEL[t.id]}</h3>" + md_block(
        [l for x in t.usage(s, files[t.id][s.id]) for l in x.split("\n")], services) + "</div>" for t in b.TARGETS)

    before = [x for x in constraints if x["before"] == s.id and "prefer" not in x]
    after = [x for x in constraints if x["after"] == s.id and "prefer" not in x]
    prefer = [x for x in constraints if s.id in (x["before"], x["after"]) and "prefer" in x]
    order = []
    if s.id in TIERS:
        order.append({"lan": "写在所有规则的最前面。", "ads": "写在最前面，只排在局域网规则之后。",
                      "intl": f"写在所有服务规则之后、{link('cn')}之前。", "cn": f"写在所有服务规则和{link('intl')}之后。"}[s.id])
    order += [f"写在「{link(x['after'])}」之前：{esc(x['why'])}。" for x in before]
    order += [f"写在「{link(x['before'])}」之后：{esc(x['why'])}。" for x in after]
    order += [f"通常写在「{link(x['after'])}」之前：{esc(x['why'])}。" if x["before"] == s.id
              else f"通常写在「{link(x['before'])}」之后：{esc(x['why'])}。" for x in prefer]
    order_html = ("<section><h2>顺序</h2><p>和这些规则策略不同时，注意先后：</p>"
                  + ("<details><summary>" + f"共 {len(order)} 条</summary>" if len(order) > 8 else "")
                  + "<ul>" + "".join(f"<li>{x}</li>" for x in order) + "</ul>"
                  + ("</details>" if len(order) > 8 else "") + "</section>") if order else ""

    lists = [("DOMAIN", s.domain), ("DOMAIN-SUFFIX", s.suffix), ("DOMAIN-KEYWORD", s.keyword),
             ("IP-CIDR", s.ip4), ("IP-CIDR6", s.ip6), ("PROCESS-NAME", s.process)]
    blocks = []
    for kind, items in lists:
        if not items:
            continue
        shown = items[:LARGE_PREVIEW] if s.large else items
        more = f'<p class="hint">只显示前 {len(shown)} 条，完整内容见规则文件</p>' if len(shown) < len(items) else ""
        is_open = " open" if len(shown) <= 60 else ""
        blocks.append(f'<details class="entries"{is_open}><summary>{kind}<b>{len(items):,}</b></summary>{more}<ul>'
                      + "".join(f"<li>{esc(x)}</li>" for x in shown) + "</ul></details>")
    total = sum(c.values())
    finder = ('<input type="search" id="find" placeholder="查找" aria-label="在本规则中查找" autocomplete="off">'
              if total > 20 and not s.large else "")

    notes = "<section><h2>注意</h2><ul>" + "".join(f"<li>{md_inline(n, services)}</li>" for n in s.notes) + "</ul></section>" if s.notes else ""
    sources = "<section><h2>数据来源</h2><ul>" + "".join(f"<li>{md_inline(n, services)}</li>" for n in s.sources) + "</ul></section>" if s.sources else ""
    tag = '<span class="tag">合集</span>' if b.is_collection(s) else ""
    links = "".join(f'<div class="sub"><span>{TOOL_LABEL[t.id]}</span><code>{SITE_HOST}<wbr>/{t.id}/<b>{(f := files[t.id][s.id][0]).filename}</b></code>'
                    f'<button type="button" class="btn small" data-copy-path="/{t.id}/{f.filename}">复制</button></div>' for t in b.TARGETS)
    return f"""<div class="panes split"><aside class="side"><p class="crumb"><a href="/rules/">全部规则</a> / <a href="/rules/?cat={esc(s.category)}">{esc(s.category)}</a></p>
<h1>{esc(s.name)}{tag}</h1>
<p class="lead">{md_inline(s.desc, services)}</p>
<button type="button" class="btn primary wide add" data-add="{s.id}" aria-pressed="false">加入配置</button>
<div class="subs">{links}</div>
<dl class="facts">{facts_html}</dl></aside>
<div class="content sections"><section><h2>全部文件</h2><div class="scroll"><table class="files"><thead><tr><th>工具</th><th>文件</th><th>类型</th><th class="num">条数</th><th></th></tr></thead><tbody>{"".join(rows)}</tbody></table></div></section>
{notes}
{order_html}
<section class="usage"><h2>配置示例</h2><div class="cols">{usage}</div></section>
<section><div class="head"><h2>规则内容<small>{total:,} 条</small></h2>{finder}</div>{"".join(blocks)}<p class="empty" id="none" hidden>没有找到</p></section>
{sources}</div></div>"""


def guide_page(services: dict[str, b.Service]) -> str:
    collections = md_block(readme_section("合集与细分规则"), services)
    return f"""<div class="panes split"><aside class="side"><h1>使用说明</h1>
<nav class="toc" aria-label="目录"><a href="#subscribe">订阅</a><a href="#config">生成配置</a><a href="#order">顺序</a><a href="#collections">合集</a></nav></aside>
<article class="content sections prose"><section id="subscribe"><h2>订阅</h2>
<div class="scroll"><table><thead><tr><th>工具</th><th>链接</th><th>写法</th></tr></thead><tbody>
<tr><td>mihomo</td><td><code>/mihomo/&lt;规则 ID&gt;.yaml</code></td><td><code>rule-providers</code>，<code>behavior: classical</code></td></tr>
<tr><td>Surge</td><td><code>/surge/&lt;规则 ID&gt;.list</code></td><td><code>RULE-SET</code></td></tr></tbody></table></div>
<p>内容与 GitHub 仓库一致，仓库更新后自动同步。其他格式见各规则的详情页。</p>
</section>
<section id="config"><h2>生成配置</h2>
<ul><li>在<a href="/rules/">规则列表</a>点加号，或在<a href="/config/">配置</a>页勾选，规则会自动排到合适的位置。</li>
<li>策略填策略组名、<code>DIRECT</code> 或 <code>REJECT</code>。节点写在你自己的配置里。</li>
<li>分流组共用一份默认设置，需要例外时再单独修改。勾选的节点组会加进默认设置，各组都能选用。</li>
<li>复制 Surge 配置时不含段名，粘贴到对应的段落里即可。</li>
<li>选择只保存在当前浏览器。</li></ul>
</section>
<section id="order"><h2>顺序</h2>
<p>从上到下匹配，先匹配先生效。</p>
<ol class="steps"><li><a href="/rules/lan/">局域网</a></li><li><a href="/rules/ads/">广告</a></li><li>细分规则</li><li>合集</li>
<li><a href="/rules/intl/">海外域名</a>、<a href="/rules/cn/">国内域名</a></li><li><code>GEOIP,CN</code> 和最终规则</li></ol>
</section>
<section id="collections"><h2>合集</h2>
{collections}</section>
</article></div>"""


CONFIG_BODY = """<h1 class="offscreen">生成配置</h1>
<noscript><p class="empty wrap">请启用 JavaScript</p></noscript>
<div class="gen" id="gen" data-step="pick" hidden>
<div class="seg steps-nav" role="group" aria-label="步骤"><button type="button" data-step="pick">选择</button><button type="button" data-step="order">排序</button><button type="button" data-step="out">生成</button></div>
<div class="panes">
<section class="side pick" aria-label="选择"><div class="find"><input type="search" id="pq" placeholder="搜索" aria-label="搜索规则" autocomplete="off"></div><div id="picker"></div></section>
<section class="order" aria-label="排序"><div class="head"><div class="tabs" role="group" aria-label="切换"><button type="button" data-view="rules">顺序</button><button type="button" data-view="groups">策略组</button></div>
<span class="tools"><button type="button" class="btn small" id="recommend">推荐配置</button><button type="button" class="btn small" id="sort">自动排序</button><button type="button" class="btn small" id="clear">清空</button></span></div>
<div id="view-rules"><div id="notice" aria-live="polite"></div><div id="issues" aria-live="polite"></div>
<ol id="list"></ol><p class="empty" id="blank">先选规则，或载入推荐配置</p>
<div class="bulk" id="bulk"><label>代理规则统一走 <input id="bulk-policy" list="policies" value="PROXY" autocomplete="off"></label><button type="button" class="btn small" id="bulk-go">应用</button></div>
<datalist id="policies"></datalist></div>
<div id="view-groups" hidden><p class="empty" id="groups-blank">先选规则，或载入推荐配置</p>
<div class="empty" id="groups-off">现在只生成规则，不含策略组 <button type="button" class="btn small" id="groups-on">生成策略组</button></div>
<div id="groups"></div></div></section>
<section class="out" aria-label="生成"><div class="seg" role="group" aria-label="代理工具"><button type="button" data-tool="mihomo">mihomo</button><button type="button" data-tool="surge">Surge</button></div>
<div class="opts"><div class="fields"><label>链接<select id="base"><option value="site">本站</option><option value="raw">GitHub raw</option><option value="cdn">jsDelivr</option></select></label>
<label id="fmt-wrap">格式<select id="format"><option value="classical">完整</option><option value="split">域名、IP 分开</option></select></label>
<label>其余流量<input id="final" list="policies" autocomplete="off"></label></div>
<div class="checks"><label class="check"><input type="checkbox" id="with-groups"> 策略组</label><label class="check"><input type="checkbox" id="tail"> 结尾规则</label></div></div>
<div id="result"></div></section>
</div></div>
<dialog id="editor" tabindex="-1" aria-labelledby="editor-title"></dialog>"""


LOOKUP_BODY = f"""<div class="panes split"><aside class="side"><h1>查询域名</h1>
<form id="lookup" class="find"><input type="search" id="d" placeholder="如 netflix" aria-label="域名" autocomplete="off" autocapitalize="off" spellcheck="false"></form>
<p class="hint">输入一部分也可以。只匹配域名规则，不含 IP 和进程规则</p></aside>
<div class="content"><noscript><p class="empty">请启用 JavaScript</p></noscript><div id="found" aria-live="polite"></div><div class="blank">{MARK}</div></div></div>"""


def main() -> int:
    services = {p.stem: b.parse(p) for p in sorted(b.SERVICES_DIR.glob("*.txt"))}
    b.resolve(services)
    files = {t.id: {s.id: t.files(s) for s in services.values()} for t in b.TARGETS}
    constraints = order_constraints(services)
    if missing := [i for ids in RECOMMENDED.values() for i in ids if i not in services]:
        raise SiteError(f"RECOMMENDED 里有不存在的规则：{'、'.join(missing)}")

    # 只清空内容、保留目录本身，正在运行的 wrangler dev 才能继续监视它
    DIST.mkdir(exist_ok=True)
    for p in DIST.iterdir():
        shutil.rmtree(p) if p.is_dir() else p.unlink()
    shutil.copytree(SRC, DIST, dirs_exist_ok=True)

    def write(rel: str, text: str) -> None:
        p = DIST / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    have = set((SRC.parent / "title-chars.txt").read_text(encoding="utf-8"))
    if lost := sorted({c for s in services.values() for c in s.name + s.category} - have):
        warn("标题字体缺少「" + "".join(lost) + "」，会用正文字体显示。补字方法见 site/src/style.css 开头")

    commit = subprocess.run(["git", "log", "-1", "--format=%H %ct"], cwd=b.ROOT, capture_output=True, text=True).stdout.split()
    version = ""
    if commit:  # 网站随 main 的每次更新重新部署，构建时的最新提交就是 main 的最近一次更新。页面脚本会换成访问者的本地时间
        beijing = datetime.timezone(datetime.timedelta(hours=8))
        when = datetime.datetime.fromtimestamp(int(commit[1]), beijing)
        version = (f'<span>更新于 <time datetime="{when.isoformat()}">{when:%Y-%m-%d %H:%M}（北京时间）</time>'
                   f' <a href="{b.REPO}/commit/{commit[0]}" rel="noopener">{commit[0][:7]}</a></span>')

    def put(path: str, title: str, desc: str, body: str, *scripts: str, hero: str = "", cls: str = "") -> None:
        write(path.strip("/") + "/index.html" if path != "/" else "index.html",
              page(path, title, desc, body, scripts, "" if path == "/" else version, hero, cls))  # 首页不显示更新时间

    n = 0
    headers = [HEADERS]
    for tool, by_id in files.items():
        exts = set()
        for sid, fs in by_id.items():
            for f in fs:
                dst = DIST / tool / f.filename
                if dst.exists():
                    raise SiteError(f"订阅文件重名：{tool}/{f.filename}")
                dst.parent.mkdir(exist_ok=True)
                shutil.copyfile(b.OUT_DIR / tool / sid / f.filename, dst)
                exts.add(f.filename.rsplit(".", 1)[1])
                n += 1
        for ext in sorted(exts):  # 响应类型和 GitHub raw 一致
            kind = "application/octet-stream" if ext == "mrs" else "text/plain; charset=utf-8"
            headers.append(f"/{tool}/*.{ext}\n  Content-Type: {kind}\n  Access-Control-Allow-Origin: *\n")
    write("_headers", "\n".join(headers))

    put("/", SITE_NAME, f"{len(services)} 个 mihomo 与 Surge 分流规则，可直接订阅或生成配置", "", "home.js", hero=home_page(), cls="is-front")
    put("/rules/", "规则", f"{len(services)} 个 mihomo 与 Surge 分流规则，按分类浏览、搜索和订阅", "", "list.js",
        hero=index_page(list(services.values()), files), cls="is-app")
    for s in services.values():
        put(f"/rules/{s.id}/", s.name, s.summary or s.desc, "", "rule.js", hero=rule_page(s, services, files, constraints), cls="is-app")
    put("/config/", "生成配置", "选择分流规则并排序，生成 mihomo 或 Surge 配置", "", "config.js", hero=CONFIG_BODY, cls="is-app is-config")
    put("/lookup/", "查询域名", "查询一个域名会被哪些分流规则匹配", "", "lookup.js", hero=LOOKUP_BODY, cls="is-app is-lookup")
    put("/guide/", "使用说明", "订阅链接、排列顺序与合集的用法", "", hero=guide_page(services), cls="is-app")
    write("404.html", page("/404", "页面不存在", "页面不存在", "", (), version, cls="is-app",
                           hero=f'<div class="panes split"><aside class="side"><h1>页面不存在</h1><a class="btn primary wide" href="/rules/">查看全部规则</a></aside><div class="content blank">{MARK}</div></div>'))

    data = {
        "bases": {"raw": b.RAW, "cdn": b.CDN},
        "rules": [{
            "id": s.id, "name": s.name, "target": s.target, "category": cat, "summary": s.summary or s.desc, "policy": s.policy,
            "count": sum(b.counts(s).values()), "collection": b.is_collection(s), "large": s.large,
            "tier": TIERS.get(s.id, 2), "includes": b.Target.closure(s, services, "includes"),
            "lost": [n for n, v in (("关键词", s.keyword), ("进程", s.process)) if v],
            "files": {t: [[f.filename, f.kind] for f in files[t][s.id]] for t in files},
        } for cat, items in b.by_category(list(services.values())) for s in items],
        "order": constraints,
        "recommended": [[sid, policy] for policy, ids in RECOMMENDED.items() for sid in ids],
    }
    write("data.json", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    write("lookup.json", json.dumps({
        "small": {s.id: [s.domain, s.suffix, s.keyword] for s in services.values() if not s.large},
        "large": [[s.id, f"/mihomo/{s.id}_domain.txt"] for s in services.values() if s.large],
    }, ensure_ascii=False, separators=(",", ":")))
    total = sum(p.is_file() for p in DIST.rglob("*"))
    if total > FILES_WARN:
        warn(f"网站共 {total:,} 个文件，接近或超过 Cloudflare 免费版的上限（{FILES_MAX:,}），超过后部署会失败，请减少文件或升级付费版")
    print(f"{len(services)} 个规则，{n} 个订阅文件，共 {total:,} 个文件，{len(constraints)} 条排序约束 → {DIST.relative_to(b.ROOT)}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (SiteError, b.SourceError) as e:
        print(e, file=sys.stderr)
        sys.exit(1)
