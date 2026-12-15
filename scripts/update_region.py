#!/usr/bin/env python3
"""生成地区兜底规则 cn（国内）、intl（海外）的域名列表：data/region/cn.txt、data/region/intl.txt。

这两个规则有十几万条，不走 audit.py 的逐条验证，而是以上游为准，每周同步一次（见 docs/audit.md「地区兜底规则」）：
  cn   = felixonmars/dnsmasq-china-list accelerated-domains（NS 在中国大陆的域名）+ v2fly geolocation-cn（去掉 @!cn）
  intl = v2fly geolocation-!cn（去掉 @cn）+ GFWList
冲突处理：
  - GFWList 收录的域名（含其子域名）一律从 cn 去掉，只留在 intl；
  - 其余两边都有的同一个域名：felixonmars 收录（NS 在国内）的留在 cn，否则留在 intl；
  - 不收顶级域名（整个 .cn、.中国 等）。公司品牌顶级域名（.baidu、.taobao 等）手写在 data/services/cn.txt；
  - 只收域名：v2fly 的 keyword、regexp 条目丢弃；
  - data/audit/ignore.txt 里写 cn,<域名> / intl,<域名> 的条目（含子域名）不收。
保护：任一上游取不到时不更新；某个列表比上次少了 10% 以上时不更新该列表，只在报告里报警。

用法：python3 scripts/update_region.py [--report region.md] [--sample 300]
只依赖 Python 3.9+ 标准库。
"""
from __future__ import annotations

import argparse
import base64
import os
import random
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
from sources import RAW, _v2fly_entries, doh, doh_cn, fetch, parse_classical  # noqa: E402

ROOT = build.ROOT
OUT = build.REGION_DIR
IGNORE = ROOT / "data" / "audit" / "ignore.txt"
V2FLY = f"{RAW}/v2fly/domain-list-community/master/data"
FELIX = f"{RAW}/felixonmars/dnsmasq-china-list/master/accelerated-domains.china.conf"
GFWLIST = f"{RAW}/gfwlist/gfwlist/master/gfwlist.txt"
# 交叉核对用，不并入：blackmatrix7 的 ChinaMax / Global 本身也是由 v2fly、felixonmars 等合成的
CROSS = {"cn": ("blackmatrix7 ChinaMax", f"{RAW}/blackmatrix7/ios_rule_script/master/rule/Surge/ChinaMax/ChinaMax_All.list"),
         "intl": ("blackmatrix7 Global", f"{RAW}/blackmatrix7/ios_rule_script/master/rule/Surge/Global/Global_All.list")}
SHRINK = 0.10  # 比上次少了这么多就不更新
# 抽样中不存在的比例超过它就报警。GFWList 留有不少已失效的旧域名，intl 平时就有 4～5%（2026-12 实测），所以不设得太低
DEAD_RATE = 0.10
HOST = re.compile(r"(?:[a-z0-9_](?:[a-z0-9_-]{0,61}[a-z0-9])?\.)+(?:[a-z]{2,63}|xn--[a-z0-9-]{1,59})")
IP = re.compile(r"^\d+\.\d+\.\d+\.\d+$")


def valid(h: str) -> bool:
    return bool(HOST.fullmatch(h)) and not IP.match(h)


def load_felix() -> set[str]:
    out = set()
    for line in fetch(FELIX, timeout=120).splitlines():
        if line.startswith("server=/"):
            h = line.split("/")[1].strip(".").lower()
            if valid(h):
                out.add(h)
    return out


def load_v2fly(name: str, drop_attr: str) -> tuple[set[str], set[str], int]:
    """返回 (后缀, 完整域名, 丢弃的 keyword/regexp 条数)。跳过 @ads 和带 drop_attr 的条目。"""
    suffix, full, skipped = set(), set(), 0
    for kind, value, attrs in _v2fly_entries(name, V2FLY, set()):
        if "ads" in attrs or drop_attr in attrs:
            continue
        value = value.strip(".").lower()
        if kind in ("keyword", "regexp"):
            skipped += 1
        elif not valid(value):
            continue
        elif kind == "full":
            full.add(value)
        elif kind == "domain":
            suffix.add(value)
    return suffix, full, skipped


def load_gfwlist() -> set[str]:
    """GFWList（Base64 编码的 Adblock Plus 语法）：只取主机名，按后缀处理；例外规则（@@）、正则、注释、主机名含通配符的跳过。"""
    text = base64.b64decode("".join(fetch(GFWLIST, timeout=120).split())).decode("utf-8", "replace")
    out = set()
    for line in text.splitlines():
        line = line.strip().lower()
        if not line or line[0] in "!@[/":
            continue
        line = line.lstrip("|")
        if "://" in line:
            line = line.split("://", 1)[1]
        h = re.split(r"[/:^?%]", line, maxsplit=1)[0].strip(".")
        if "*" not in h and valid(h):
            out.add(h)
    return out


def parents(h: str):
    p = h.split(".")
    for i in range(1, len(p)):
        yield ".".join(p[i:])


def under(h: str, suffixes: set[str], self_too: bool = True) -> bool:
    return (self_too and h in suffixes) or any(x in suffixes for x in parents(h))


def normalize(suffix: set[str], full: set[str]) -> tuple[set[str], set[str]]:
    """去掉顶级域名，以及被本列表后缀覆盖的条目。"""
    suffix = {s for s in suffix if "." in s}
    suffix = {s for s in suffix if not under(s, suffix, self_too=False)}
    full = {d for d in full if "." in d and not under(d, suffix)}
    return suffix, full


def read_list(path: Path) -> tuple[set[str], set[str]]:
    suffix, full = set(), set()
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line and not line.startswith("#"):
                (suffix.add(line[2:]) if line.startswith("+.") else full.add(line))
    return suffix, full


def write_list(path: Path, title: str, sources: list[str], suffix: set[str], full: set[str]) -> None:
    lines = [f"# {title}",
             "# 由 scripts/update_region.py 生成，请勿手动编辑；要排除某个域名，写进 data/audit/ignore.txt",
             *[f"# 来源：{s}" for s in sources],
             f"# 后缀 {len(suffix)} 条，完整域名 {len(full)} 条；`+.` 开头为后缀（含所有子域名）"]
    body = sorted([f"+.{s}" for s in suffix] + list(full), key=lambda x: x.removeprefix("+.").split(".")[::-1])
    path.write_text("\n".join(lines + body) + "\n", encoding="utf-8")


def load_ignore() -> dict[str, set[str]]:
    out: dict[str, set[str]] = {"cn": set(), "intl": set()}
    for line in IGNORE.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if "," in line:
            sid, host = (x.strip().lower() for x in line.split(",", 1))
            if sid in out:
                out[sid].add(host.strip("."))
    return out


def sample_dns(hosts: list[str], cn: bool) -> tuple[int, list[str]]:
    """抽样查 DNS，返回 (查询成功数, 解析器都回 NXDOMAIN 的域名)。国内列表用阿里 / DNSPod，海外列表用 Cloudflare / Google。"""
    def one(h: str) -> tuple[str, str]:
        r = (doh_cn if cn else doh)(h)
        st = [s for s in r["status"].values() if s is not None]
        if not st:
            return h, "error"
        return h, "nxdomain" if all(s == 3 for s in st) else "ok"
    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(one, hosts))
    return sum(1 for _, s in res if s != "error"), sorted(h for h, s in res if s == "nxdomain")


def project_overlap(intl: set[str]) -> list[str]:
    """intl 里落在本项目建议直连（@policy: DIRECT）的规则范围内的条目，只作参考。"""
    services = {p.stem: build.parse(p) for p in sorted(build.SERVICES_DIR.glob("*.txt"))}
    build.resolve(services)
    out = []
    for sid, s in sorted(services.items()):
        if s.policy != "DIRECT" or s.domain_lists:
            continue
        sfx = set(s.suffix)
        hits = sorted(h for h in intl if h in s.domain or under(h, sfx))
        if hits:
            out.append(f"{s.name}（`{sid}`）：{len(hits)} 条，如 " + "、".join(f"`{h}`" for h in hits[:5]))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--report", type=Path, help="简短报告（数量变化、警告、统计），并入每周审计 PR")
    ap.add_argument("--full-report", type=Path, help="完整报告，另含新增 / 删除样例、交叉核对、与直连规则的重叠，并入运行摘要")
    ap.add_argument("--sample", type=int, default=0, help="每个列表抽样查 DNS 的条数（0 不查）")
    args = ap.parse_args()
    head = ["## 地区兜底规则（cn / intl）", ""]
    body: list[str] = []
    extra: list[str] = []  # 只进完整报告
    warn: list[str] = []

    def finish() -> int:
        short = "\n".join(head + [f"- ⚠️ {w}" for w in warn] + ([""] if warn else []) + body)
        full = short + "\n" + "\n".join(extra)
        print(full, file=sys.stderr)
        for path, text in ((args.report, short), (args.full_report, full)):
            if path:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text + "\n", encoding="utf-8")
        if warn and (gh := os.environ.get("GITHUB_OUTPUT")):
            with open(gh, "a", encoding="utf-8") as fh:
                fh.write("region_warn=true\n")
        return 0

    try:
        felix = load_felix()
        gcn_s, gcn_f, gcn_skip = load_v2fly("geolocation-cn", "!cn")
        gncn_s, gncn_f, gncn_skip = load_v2fly("geolocation-!cn", "cn")
        gfw = load_gfwlist()
    except Exception as e:  # noqa: BLE001
        warn.append(f"上游获取失败，本周没有更新 cn / intl：{e}")
        return finish()
    print(f"felixonmars {len(felix)}、geolocation-cn {len(gcn_s) + len(gcn_f)}、"
          f"geolocation-!cn {len(gncn_s) + len(gncn_f)}、GFWList {len(gfw)}", file=sys.stderr)
    for name, n in (("felixonmars", len(felix)), ("GFWList", len(gfw)), ("geolocation-!cn", len(gncn_s) + len(gncn_f))):
        if n < 1000:
            warn.append(f"{name} 只取到 {n} 条，可能是上游格式变了，本周没有更新 cn / intl")
    if warn:
        return finish()

    ign = load_ignore()
    intl_s, intl_f = normalize(gncn_s | gfw, gncn_f)
    cn_s, cn_f = normalize(felix | gcn_s, gcn_f)
    # 被墙的（GFWList 收录的域名及其子域名）一律归 intl
    blocked = {h for h in cn_s | cn_f if under(h, gfw)}
    # 两边都有的同一个域名：felixonmars 收录（NS 在国内）的留在 cn，其余（两边 v2fly 自相矛盾）留在 intl
    both = ((cn_s | cn_f) & (intl_s | intl_f)) - blocked
    to_cn = {h for h in both if h in felix}
    to_intl = both - to_cn
    cn_s, cn_f = cn_s - blocked - to_intl, cn_f - blocked - to_intl
    intl_s, intl_f = intl_s - to_cn, intl_f - to_cn
    ignored = {}
    for sid, (s, f) in (("cn", (cn_s, cn_f)), ("intl", (intl_s, intl_f))):
        drop = {h for h in s | f if under(h, ign[sid])}
        s -= drop
        f -= drop
        ignored[sid] = len(drop)
    # 推荐顺序 intl 在前：cn 后缀之下的 intl 子域名能正确走代理；被 intl 后缀盖住的 cn 子域名会走代理（仍能访问）
    shadow_cn = sum(1 for h in cn_s | cn_f if under(h, intl_s, self_too=False))
    shadow_intl = sum(1 for h in intl_s | intl_f if under(h, cn_s, self_too=False))

    lists = {
        "cn": ("国内域名（地区兜底）", ["felixonmars/dnsmasq-china-list accelerated-domains.china.conf",
                                   "v2fly/domain-list-community geolocation-cn（去掉 @!cn）"], cn_s, cn_f),
        "intl": ("海外域名（地区兜底）", ["v2fly/domain-list-community geolocation-!cn（去掉 @cn）",
                                     "gfwlist/gfwlist"], intl_s, intl_f),
    }
    rows = [["列表", "上次", "本次", "新增", "删除"]]
    for sid, (title, srcs, s, f) in lists.items():
        path = OUT / f"{sid}.txt"
        old_s, old_f = read_list(path)
        old = {f"+.{x}" for x in old_s} | old_f
        new = {f"+.{x}" for x in s} | f
        added, removed = sorted(new - old), sorted(old - new)
        rows.append([f"`{sid}`", str(len(old)), str(len(new)), str(len(added)), str(len(removed))])
        if old and len(new) < len(old) * (1 - SHRINK):
            warn.append(f"`{sid}` 从 {len(old)} 条降到 {len(new)} 条（少了 {1 - len(new) / len(old):.0%}），"
                        "可能是上游出错，本周没有更新，请检查上游")
            continue
        if added or removed or not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            write_list(path, title, srcs, s, f)
        for label, items in (("新增", added), ("删除", removed)):
            if items and old:
                extra.append(f"<details><summary><code>{sid}</code> {label} {len(items)} 条</summary>\n")
                extra += [f"- `{x}`" for x in items[:60]] + (["- ……"] if len(items) > 60 else []) + ["", "</details>", ""]

    body += build.md_table(rows) + [""]
    body += [f"- GFWList 收录、从 cn 去掉的：{len(blocked)} 条",
             f"- 两边都有的同一域名：{len(to_cn)} 条 felixonmars 收录，留在 cn；{len(to_intl)} 条留在 intl",
             f"- ignore.txt 排除：cn {ignored['cn']} 条、intl {ignored['intl']} 条",
             f"- 丢弃的 v2fly keyword / regexp 条目：cn {gcn_skip}、intl {gncn_skip}",
             f"- 嵌套（推荐 intl 写在 cn 前）：cn 里被 intl 后缀覆盖的 {shadow_cn} 条会走代理；"
             f"intl 里位于 cn 后缀之下的 {shadow_intl} 条靠写在前面生效", ""]
    if args.sample:
        for sid, cn in (("cn", True), ("intl", False)):
            hosts = sorted(lists[sid][2] | lists[sid][3])
            pick = random.sample(hosts, min(args.sample, len(hosts)))
            ok, dead = sample_dns(pick, cn)
            rate = len(dead) / ok if ok else 0
            body.append(f"- `{sid}` 抽样 {len(pick)} 条查 DNS（{'阿里 / DNSPod' if cn else 'Cloudflare / Google'}）："
                        f"查到 {ok} 条，不存在 {len(dead)} 条（{rate:.1%}）"
                        + ("：" + "、".join(f"`{h}`" for h in dead[:20]) if dead else ""))
            if ok and rate > DEAD_RATE:
                warn.append(f"`{sid}` 抽样中不存在的比例 {rate:.1%}，超过 {DEAD_RATE:.0%}，上游可能积累了较多失效域名")
        body.append("")
    for sid, (title, url) in CROSS.items():
        try:
            rs = parse_classical(fetch(url, timeout=120))
        except Exception as e:  # noqa: BLE001
            extra.append(f"- 交叉核对 {title} 失败：{e}")
            continue
        s, f = lists[sid][2], lists[sid][3]
        other = lists["intl" if sid == "cn" else "cn"]
        miss = sorted(h for h in rs.suffix | rs.domain
                      if "." in h and not (h in f or under(h, s)) and not (h in other[3] or under(h, other[2])))
        extra.append(f"<details><summary>交叉核对：{title} 有、`{sid}` 和另一个列表都没有的 {len(miss)} 条（参考）</summary>\n")
        extra += [f"- `{h}`" for h in miss[:60]] + (["- ……"] if len(miss) > 60 else []) + ["", "</details>", ""]
    overlap = project_overlap(lists["intl"][2] | lists["intl"][3])
    if overlap:
        extra += ["<details><summary>intl 与本项目直连规则重叠的条目（参考：这些规则写在 intl 前面就不受影响）</summary>\n",
                 *[f"- {c}" for c in overlap], "", "</details>", ""]
    return finish()


if __name__ == "__main__":
    sys.exit(main())
