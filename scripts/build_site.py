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
    "Streaming": ["streaming-intl"],
    "Telegram": ["telegram"],
    "Social": ["x", "meta", "discord"],
    "PROXY": ["google", "github", "steam", "intl"],
}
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

def overlaps(a: b.Service, c: b.Service) -> tuple[list[str], list[str]]:
    """a 的域名里会被 c 匹配到的部分：(被 c 更宽的条目覆盖的, 两边完全相同的)。"""
    c_domain, c_suffix = set(c.domain), set(c.suffix)
    wider, same = [], []
    for kind, items in (("domain", a.domain), ("suffix", a.suffix)):
        for e in items:
            if e in (c_suffix if kind == "suffix" else c_domain):
                same.append(e)
            elif e in c_suffix or b.covered(e, c_suffix) or any(k in e for k in c.keyword):
                wider.append(e)
    return wider, same


def order_constraints(services: dict[str, b.Service]) -> list[dict]:
    """算出哪些规则必须写在哪些规则之前。cn / intl / lan / ads 的位置由 TIERS 决定，不在这里比对。"""
    included = {i: set(b.Target.closure(s, services, "includes")) for i, s in services.items()}
    out = []

    def add(first: str, then: str, why: str) -> None:
        c = {"before": first, "after": then, "why": why}
        if (first, then) in ORDER_UNLESS:
            c["unless"] = ORDER_UNLESS[first, then]
        out.append(c)

    normal = [s for s in services.values() if s.id not in TIERS]
    for i, x in enumerate(normal):
        for y in normal[i + 1:]:
            if y.id in included[x.id]:
                x, y = y, x
                add(x.id, y.id, f"「{y.name}」包含「{x.name}」的全部规则")
                x, y = y, x
                continue
            if x.id in included[y.id]:
                add(x.id, y.id, f"「{y.name}」包含「{x.name}」的全部规则")
                continue
            x_wider, x_same = overlaps(x, y)
            y_wider, _ = overlaps(y, x)
            nx, ny = len(x.domain + x.suffix), len(y.domain + y.suffix)
            if (x.id, y.id) in ORDER_OVERRIDES or (y.id, x.id) in ORDER_OVERRIDES:
                first, then = (x, y) if (x.id, y.id) in ORDER_OVERRIDES else (y, x)
                shared = x_same or x_wider or y_wider
            elif x_wider and y_wider:
                first, then, shared = (x, y, x_wider) if len(x_wider) >= len(y_wider) else (y, x, y_wider)
                warn(f"{x.id} 和 {y.id} 互相覆盖（{x_wider[0]} / {y_wider[0]}），暂按 {first.id} 在前，"
                     "请按规则说明在 ORDER_OVERRIDES 里指定顺序")
            elif x_wider or y_wider:
                first, then, shared = (x, y, x_wider) if x_wider else (y, x, y_wider)
            elif x_same and max(nx, ny) >= SPECIFIC_RATIO * min(nx, ny):
                first, then = (x, y) if nx < ny else (y, x)
                shared = x_same
            else:
                continue
            more = f" 等 {len(shared)} 条" if len(shared) > 1 else " "
            add(first.id, then.id, f"{shared[0]}{more}也会被「{then.name}」匹配")
    return drop_cycles(out, included)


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
# 线路图
# ---------------------------------------------------------------------------

# 首页线路图：每条线是一个分类，线上的站点是其中的几个规则，从上到下排列
LINE_MAP = [
    ("社交", ["telegram", "x", "discord", "instagram"]),
    ("AI", ["openai", "anthropic", "google-ai", "perplexity"]),
    ("流媒体", ["netflix", "disney-plus", "youtube", "hbo-max"]),
    ("音乐", ["spotify", "apple-music", "qobuz"]),
    ("游戏", ["steam", "playstation", "nintendo", "xbox"]),
    ("网盘", ["pikpak", "onedrive", "dropbox"]),
]


def line_class(category: str) -> str:
    """分类对应的线路颜色，见 style.css 的 .l0、.l1……"""
    order = b.CATEGORY_ORDER
    return f"l{order.index(category) if category in order else len(order) - 1}"


def bend(x0: float, y0: float, x: float, y1: float, x1: float, r: float = 14) -> str:
    """从 (x0, y0) 水平走到 x，按 45° 转到高度 y1，再水平走到 x1，转角处是圆角。"""
    dy = y1 - y0
    k = min(r, abs(dy) / 2)
    d, sy = k * 0.7071, 1 if dy > 0 else -1
    x2 = x + abs(dy)
    return (f"M{x0:g} {y0:g}H{x - k:g}Q{x:g} {y0:g} {x + d:.1f} {y0 + sy * d:.1f}"
            f"L{x2 - d:.1f} {y1 - sy * d:.1f}Q{x2:g} {y1:g} {x2 + k:g} {y1:g}H{x1:g}")


def line_map(services: dict[str, b.Service], cls: str, *, width: int, gap: int, trunk: float, turn: float,
             first: float, step: float, end: float, stops: int) -> str:
    """几条线并排进入，再各自分开。trunk 是并排时最上面一条的高度，turn 是开始分开的位置。"""
    pitch, top = 11, 34
    paths, marks = [], []
    for i, (cat, ids) in enumerate(LINE_MAP):
        y0, y = trunk + i * pitch, top + i * gap
        x = turn + (i if y < y0 else len(LINE_MAP) - 1 - i) * pitch * 0.414
        lc = line_class(cat)
        paths.append(f'<path class="{lc}" d="{bend(-2400, y0, x, y, end)}"/>')
        for n, sid in enumerate(ids[:stops]):
            cx = first + n * step
            marks.append(f'<a class="{lc}" href="/rules/{sid}/"><circle cx="{cx:g}" cy="{y}" r="7.5"/>'
                         f'<text x="{cx:g}" y="{y - 16}" text-anchor="middle">{esc(re.sub("（.*）", "", services[sid].name))}</text></a>')
        w = 66
        marks.append(f'<a class="end {lc}" href="/?cat={esc(cat)}"><rect x="{end:g}" y="{y - 14}" width="{w}" height="28" rx="6"/>'
                     f'<text x="{end + w / 2:g}" y="{y + 5.5}" text-anchor="middle">{esc(cat)}</text></a>')
    height = top + gap * (len(LINE_MAP) - 1) + 20
    return (f'<svg class="map {cls}" viewBox="0 0 {width} {height}" role="group" aria-label="规则线路图">'
            f'{"".join(paths)}{"".join(marks)}</svg>')


# ---------------------------------------------------------------------------
# 页面
# ---------------------------------------------------------------------------

def page(path: str, title: str, desc: str, body: str, scripts: tuple[str, ...] = (), version: str = "",
         hero: str = "", cls: str = "") -> str:
    nav = "".join(
        f'<a href="{href}"{" aria-current=page" if href == path else ""}>{label}</a>'
        for href, label in (("/", "规则"), ("/config/", '配置生成<span class="badge" data-picked hidden></span>'),
                            ("/lookup/", "域名查询"), ("/guide/", "使用说明"), (b.REPO, "GitHub")))
    full = SITE_NAME if path == "/" else f"{title} · {SITE_NAME}"
    tags = "".join(f'<script type="module" src="/{s}"></script>' for s in ("app.js", *scripts))
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/figtree.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
{tags}
</head>
<body{f' class="{cls}"' if cls else ""}>
<a class="skip" href="#main">跳到正文</a>
<header class="top"><div class="wrap"><a class="brand" href="/"><img src="/favicon.svg" alt="" width="30" height="30">{SITE_NAME}</a><nav aria-label="主导航">{nav}</nav></div></header>
<main id="main">
{hero}<div class="wrap body">
{body}
</div></main>
<footer><div class="wrap">{version}</div></footer>
<div id="toast" role="status" aria-live="polite"></div>
</body>
</html>
"""


def copy_btn(path: str, label: str, title: str) -> str:
    return f'<button type="button" class="btn small" data-copy-path="{path}" title="{esc(title)}">{label}</button>'


def index_hero(services: dict[str, b.Service]) -> str:
    wide = line_map(services, "wide", width=1240, gap=49, trunk=224, turn=400, first=672, step=130, end=1174, stops=4)
    narrow = line_map(services, "narrow", width=358, gap=44, trunk=112, turn=8, first=146, step=88, end=292, stops=2)
    return f"""<div class="hero"><div class="wrap"><div class="hero-text"><h1>代理分流规则</h1>
<p>{len(services)} 个规则，适用于 mihomo 和 Surge。</p>
<div class="cta"><a class="btn primary" href="/config/">生成配置</a><a class="btn" href="/lookup/">查询域名</a></div></div>
{wide}{narrow}</div></div>
"""


def index_page(services: list[b.Service], files: dict) -> str:
    cats = b.by_category(services)
    chips = f'<button type="button" class="chip" data-cat="" aria-pressed="true">全部<small>{len(services)}</small></button>' + "".join(
        f'<button type="button" class="chip {line_class(c)}" data-cat="{esc(c)}" aria-pressed="false">{esc(c)}<small>{len(i)}</small></button>'
        for c, i in cats)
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
                f'<div class="r-act"><button type="button" class="btn small" data-copy-rule {paths} '
                f'aria-label="复制 {esc(s.name)} 的订阅链接">复制</button>'
                f'<button type="button" class="btn small add" data-add="{s.id}" data-short '
                f'aria-pressed="false" aria-label="把 {esc(s.name)} 加入配置">加入</button></div>'
                f'<div class="r-sum" title="{esc(summary)}">{esc(summary)}</div>'
                f'<div class="r-num">{sum(b.counts(s).values()):,} 条</div></li>')
        groups.append(f'<section class="group {line_class(cat)}" data-cat="{esc(cat)}"><h2><span class="sign">{esc(cat)}</span><small>{len(items)}</small></h2>'
                      f'<ul class="rules">{"".join(cells)}</ul><button type="button" class="more" hidden></button></section>')
    tools = "".join(f'<button type="button" data-tool="{t}" aria-pressed="{str(i == 0).lower()}">{TOOL_LABEL[t]}</button>'
                    for i, t in enumerate(files))
    return f"""<div class="home"><div class="chips" role="group" aria-label="按分类筛选">{chips}</div>
<div><div class="filter"><input type="search" id="q" placeholder="搜索规则，如 Netflix、网盘" aria-label="搜索规则" autocomplete="off">
<div class="tool-pick"><span id="t-label">复制链接用于</span><div class="seg" role="group" aria-labelledby="t-label">{tools}</div></div></div>
{"".join(groups)}
<p class="empty" id="none" hidden>没有符合的规则。</p>
<p id="to-lookup" hidden><a href="/lookup/"></a></p></div></div>"""


def rule_page(s: b.Service, services: dict[str, b.Service], files: dict, constraints: list[dict]) -> tuple[str, str]:
    """详情页的页头和正文。"""
    link = lambda i: f'<a href="/rules/{i}/">{esc(services[i].name)}</a>'
    c = b.counts(s)
    facts = [("分类", esc(s.category)), ("规则 ID", f"<code>{s.id}</code>"),
             ("建议策略", f"<code>{esc(s.policy)}</code>" if s.policy else "自行选择策略组")]
    if s.url:
        facts.append(("官网", f'<a href="{esc(s.url)}" rel="noopener">{esc(re.sub("^https?://(www[.])?", "", s.url).split("/")[0])}</a>'))
    if inc := b.Target.closure(s, services, "includes"):
        facts.append(("包含", "、".join(map(link, inc))))
    if by := b.Target.closure(s, services, "included_by"):
        facts.append(("被包含于", "、".join(map(link, by))))
    if s.asn:
        facts.append(("ASN", "、".join(f"AS{a}" for a in s.asn)))
    facts += [("探索时间", f'{s.explored}<span class="hint">最近一次人工查找来源与域名的日期</span>'),
              ("源文件", f'<a href="{b.REPO}/blob/main/data/services/{s.id}.txt" rel="noopener">{s.id}.txt</a>')]
    facts_html = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)

    rows = []
    for t in b.TARGETS:
        for f in files[t.id][s.id]:
            path = f"/{t.id}/{f.filename}"
            rows.append(f'<tr><td>{TOOL_LABEL[t.id]}</td><td><a href="{path}">{f.filename}</a></td><td>{f.kind}</td>'
                        f'<td class="num">{f.count:,}</td><td>{copy_btn(path, "复制链接", f"复制 {f.filename} 的订阅链接")}</td></tr>')

    usage = "".join(f"<h3>{TOOL_LABEL[t.id]}</h3>" + md_block(
        [l for x in t.usage(s, files[t.id][s.id]) for l in x.split("\n")], services) for t in b.TARGETS)

    before = [x for x in constraints if x["before"] == s.id]
    after = [x for x in constraints if x["after"] == s.id]
    order = []
    if s.id in TIERS:
        order.append({"lan": "写在所有规则的最前面。", "ads": "写在最前面，只排在局域网规则之后。",
                      "intl": f"写在所有服务规则之后、{link('cn')}之前。", "cn": f"写在所有服务规则和{link('intl')}之后。"}[s.id])
    order += [f"写在「{link(x['after'])}」之前：{esc(x['why'])}。" for x in before]
    order += [f"写在「{link(x['before'])}」之后：{esc(x['why'])}。" for x in after]
    order_html = ("<section><h2>排列顺序</h2><p>规则从上到下匹配，先匹配先生效。和下列规则一起使用、并且策略不同时，需要注意顺序。</p>"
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
        more = f'<p class="hint">只显示前 {len(shown)} 条，完整内容见上方文件。</p>' if len(shown) < len(items) else ""
        is_open = " open" if len(shown) <= 60 else ""
        blocks.append(f'<details class="entries"{is_open}><summary>{kind}<b>{len(items):,}</b></summary>{more}<ul>'
                      + "".join(f"<li>{esc(x)}</li>" for x in shown) + "</ul></details>")
    total = sum(c.values())
    finder = ('<input type="search" id="find" placeholder="在本规则中查找" aria-label="在本规则中查找" autocomplete="off">'
              if total > 20 and not s.large else "")

    notes = "<section><h2>注意事项</h2><ul>" + "".join(f"<li>{md_inline(n, services)}</li>" for n in s.notes) + "</ul></section>" if s.notes else ""
    sources = "<section><h2>数据来源</h2><ul>" + "".join(f"<li>{md_inline(n, services)}</li>" for n in s.sources) + "</ul></section>" if s.sources else ""
    tag = '<span class="tag">合集</span>' if b.is_collection(s) else ""
    copies = "".join(f'<button type="button" class="btn" data-copy-path="/{t.id}/{files[t.id][s.id][0].filename}">复制 {TOOL_LABEL[t.id]} 链接</button>'
                     for t in b.TARGETS)
    hero = f"""<div class="hero"><div class="wrap"><p class="crumb"><a href="/">全部规则</a> / <a href="/?cat={esc(s.category)}">{esc(s.category)}</a></p>
<h1>{esc(s.name)}{tag}</h1>
<p class="lead">{md_inline(s.desc, services)}</p>
<div class="cta"><button type="button" class="btn primary add" data-add="{s.id}" aria-pressed="false">加入配置</button>{copies}</div></div></div>
"""
    return hero, f"""<div class="detail"><dl class="facts">{facts_html}</dl>
<div class="sections"><section><h2>订阅链接</h2><div class="scroll"><table class="files"><thead><tr><th>工具</th><th>文件</th><th>类型</th><th class="num">条数</th><th></th></tr></thead><tbody>{"".join(rows)}</tbody></table></div></section>
{notes}
{order_html}
<section class="usage"><h2>配置示例</h2>{usage}</section>
<section><div class="head"><h2>规则内容<small>{total:,} 条</small></h2>{finder}</div>{"".join(blocks)}<p class="empty" id="none" hidden>没有符合的条目。</p></section>
{sources}</div></div>"""


def guide_page(services: dict[str, b.Service]) -> str:
    collections = md_block(readme_section("合集与细分规则"), services)
    return f"""<article class="prose"><h1>使用说明</h1>
<h2>订阅链接</h2>
<p>链接格式固定，内容和 GitHub 仓库里的规则文件完全相同。规则合并到主分支后，网站会自动重新部署。</p>
<div class="scroll"><table><thead><tr><th>工具</th><th>链接</th><th>引用方式</th></tr></thead><tbody>
<tr><td>mihomo</td><td><code>/mihomo/&lt;规则 ID&gt;.yaml</code></td><td><code>rule-providers</code>，<code>behavior: classical</code></td></tr>
<tr><td>Surge</td><td><code>/surge/&lt;规则 ID&gt;.list</code></td><td><code>RULE-SET</code></td></tr></tbody></table></div>
<p>部分规则还有其他格式，在各规则的详情页查看。国内域名和海外域名两个大型规则只提供纯域名格式。</p>
<h2>生成配置</h2>
<ul><li>在规则列表或<a href="/config/">配置生成</a>页加入规则，新加入的规则会自动放到合适的位置，也可以拖动调整。</li>
<li>点「推荐配置」可以载入一套常见组合，再自己增减。</li>
<li>策略填写策略组名，或 <code>DIRECT</code>、<code>REJECT</code>。勾选「同时生成策略组」后，各组共用一份「默认设置」，改一次全部生效；点选地区组可以添加按地区自动测速的组；需要例外的组再单独修改。节点仍要写在你自己的配置里。</li>
<li>不确定某个网站走哪条规则时，用<a href="/lookup/">域名查询</a>。</li>
<li>顺序会影响结果时，页面会给出提示并提供自动排序。</li>
<li>选择只保存在当前浏览器里，不会上传。</li></ul>
<h2>排列顺序</h2>
<p>规则从上到下匹配，先匹配先生效。推荐顺序：</p>
<ol class="route"><li><a href="/rules/lan/">局域网</a></li><li><a href="/rules/ads/">广告</a></li><li>细分规则</li><li>合集</li>
<li><a href="/rules/intl/">海外域名</a>，然后是<a href="/rules/cn/">国内域名</a></li><li><code>GEOIP,CN</code> 和最终规则</li></ol>
<h2>合集与细分规则</h2>
{collections}
</article>"""


CONFIG_BODY = """<div class="intro"><h1>配置生成</h1><p>选择规则、排好顺序，复制生成的配置。选择会保存在当前浏览器里。</p></div>
<noscript><p class="empty">配置生成需要启用 JavaScript。</p></noscript>
<div class="gen" id="gen" hidden>
<section class="pick" aria-labelledby="h-pick"><h2 id="h-pick">选择规则</h2>
<input type="search" id="pq" placeholder="搜索规则" aria-label="搜索规则" autocomplete="off"><div id="picker"></div></section>
<section class="order" aria-labelledby="h-order"><div class="head"><h2 id="h-order">顺序与策略</h2><span class="tools">
<button type="button" class="btn small" id="recommend">推荐配置</button><button type="button" class="btn small" id="sort">自动排序</button><button type="button" class="btn small" id="clear">清空</button></span></div>
<div id="notice" aria-live="polite"></div><div id="issues" aria-live="polite"></div>
<ol id="list"></ol><p class="empty" id="blank">还没有选择规则。可以从左侧或上方的列表里选，也可以点「推荐配置」载入一套常见组合，再自己增减。</p>
<div class="bulk" id="bulk"><label>没有固定策略的规则统一改为 <input id="bulk-policy" list="policies" value="PROXY" autocomplete="off"></label><button type="button" class="btn small" id="bulk-go">应用</button></div>
<datalist id="policies"></datalist>
<div class="groups" id="groups"><h2>策略组</h2><div id="group-list"></div></div></section>
<section class="out" aria-labelledby="h-out"><h2 id="h-out">生成结果</h2>
<div class="seg" role="group" aria-label="代理工具"><button type="button" data-tool="mihomo">mihomo</button><button type="button" data-tool="surge">Surge</button></div>
<div class="opts"><label>订阅来源 <select id="base"><option value="site">本站</option><option value="raw">GitHub raw</option><option value="cdn">jsDelivr</option></select></label>
<label id="fmt-wrap">规则格式 <select id="format"><option value="classical">完整（classical）</option><option value="split">域名与 IP 分开</option></select></label>
<label class="check"><input type="checkbox" id="with-groups"> 同时生成策略组</label><a href="#groups" id="to-groups">设置策略组</a>
<label class="check"><input type="checkbox" id="tail"> 附带结尾规则</label><label id="final-wrap">其余流量走 <input id="final" list="policies" autocomplete="off"></label></div>
<div id="result"></div></section>
</div>"""


LOOKUP_BODY = """<div class="intro"><h1>域名查询</h1><p>查询一个域名会被哪些规则匹配，以及按你在配置生成页的选择会走哪个策略。查询在浏览器里完成，不会上传。</p></div>
<noscript><p class="empty">域名查询需要启用 JavaScript。</p></noscript>
<form id="lookup" class="lookup"><input type="search" id="d" placeholder="域名或网址，如 www.netflix.com" aria-label="域名或网址" autocomplete="off" autocapitalize="off" spellcheck="false"><button class="btn primary">查询</button></form>
<div id="found" aria-live="polite"></div>
<p class="hint">只比对域名规则。直接连接 IP 的流量和按进程匹配的规则不在查询范围内。</p>"""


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

    commit = subprocess.run(["git", "log", "-1", "--format=%H %ct"], cwd=b.ROOT, capture_output=True, text=True).stdout.split()
    version = f'<a href="{b.REPO}" rel="noopener">hoshinoshion/proxy-rules</a>'
    updated = ""
    if commit:  # 网站随 main 的每次更新重新部署，构建时的最新提交就是 main 的最近一次更新。页面脚本会换成访问者的本地时间
        beijing = datetime.timezone(datetime.timedelta(hours=8))
        when = datetime.datetime.fromtimestamp(int(commit[1]), beijing)
        updated = (f'更新于 <time datetime="{when.isoformat()}">{when:%Y-%m-%d %H:%M}（北京时间）</time>'
                   f' <a href="{b.REPO}/commit/{commit[0]}" rel="noopener">{commit[0][:7]}</a>')
        version += f"<span>{updated}</span>"

    def put(path: str, title: str, desc: str, body: str, *scripts: str, hero: str = "", cls: str = "") -> None:
        write(path.strip("/") + "/index.html" if path != "/" else "index.html",
              page(path, title, desc, body, scripts, version, hero, cls))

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

    put("/", SITE_NAME, f"{len(services)} 个 mihomo 与 Surge 分流规则，可直接订阅或生成配置", index_page(list(services.values()), files), "list.js",
        hero=index_hero(services), cls="is-home")
    for s in services.values():
        hero, body = rule_page(s, services, files, constraints)
        put(f"/rules/{s.id}/", s.name, s.summary or s.desc, body, "rule.js", hero=hero, cls=f"is-rule {line_class(s.category)}")
    put("/config/", "配置生成", "选择分流规则并排序，生成 mihomo 或 Surge 配置", CONFIG_BODY, "config.js")
    put("/lookup/", "域名查询", "查询一个域名会被哪些分流规则匹配", LOOKUP_BODY, "lookup.js")
    put("/guide/", "使用说明", "订阅链接、排列顺序与合集的用法", guide_page(services))
    write("404.html", page("/404", "页面不存在", "页面不存在",
                           '<div class="intro"><h1>页面不存在</h1><p>规则可能已改名或删除，请在<a href="/">规则列表</a>里查找。</p></div>', (), version))

    data = {
        "bases": {"raw": b.RAW, "cdn": b.CDN},
        "rules": [{
            "id": s.id, "name": s.name, "target": s.target, "category": cat, "summary": s.summary or s.desc, "policy": s.policy,
            "count": sum(b.counts(s).values()), "collection": b.is_collection(s), "large": s.large,
            "tier": TIERS.get(s.id, 2), "line": line_class(cat), "includes": b.Target.closure(s, services, "includes"),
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
