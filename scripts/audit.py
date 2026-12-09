#!/usr/bin/env python3
"""规则审计：多来源交叉对比、证书透明日志发现、DNS 存活检查。

用法：
  python3 scripts/audit.py                      # 全部检查，只输出报告
  python3 scripts/audit.py --apply              # 同时把结果写回 data/services/（之后需运行 build.py）
  python3 scripts/audit.py --only netflix       # 只检查指定规则（可重复）
  python3 scripts/audit.py --no-dns --no-crtsh  # 跳过联网较慢的检查
  python3 scripts/audit.py --report reports/audit.md

--apply 只做三类改动，其余发现都只写进报告供人工判断：
  1. 加入至少 min_votes 个独立来源（默认 2）都收录、且 DNS 能解析的域名；
  2. 加入只有一个来源收录、但自动验证（CNAME / IP 归属 / 证书）确认属于该服务的域名；
  3. 删除海外和国内 DNS 解析器都确认不存在（NXDOMAIN）的条目。
广告规则只做核对，不会自动增加条目。方法说明见 docs/audit.md。
"""
from __future__ import annotations

import argparse
import datetime as dt
import ipaddress
import json
import os
import random
import re
import ssl
import sys
import tempfile
import threading
import time
import urllib.parse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
from sources import (PSL, SOURCES, FetchError, RuleSet, doh, doh_cn, edit_distance, fetch,  # noqa: E402
                     load_extra, redirect_target, resolve1, tls_sans)

ROOT = build.ROOT
CONFIG = ROOT / "data" / "audit" / "upstreams.json"
IGNORE = ROOT / "data" / "audit" / "ignore.txt"
PARKING_NS = ("sedoparking", "parkingcrew", "bodis", "above.com", "dan.com", "afternic", "uniregistrymarket",
              "parklogic", "domaincontrol.com.parked", "hugedomains", "namebrightdns", "dnsowl")
MAX_LIST = 60
PARKING_IP_MIN = 10  # 单来源候选中有这么多个解析到同一 IP，就把该 IP 视为品牌保护服务器
PARKING_IP_COUNT: dict[str, int] = defaultdict(int)
CRTSH_CERTS = 25    # 每个查询最多下载的证书数
CRTSH_BUDGET = 480  # 每个服务的 crt.sh 总耗时上限（秒），crt.sh 经常很慢，超时就跳过剩下的
CRTSH_INTERVAL = 1.5  # 上一个 crt.sh 请求结束后至少等几秒再发下一个（所有线程共用）
# crt.sh 同时进行的请求数。实测 3 个并发就频繁 429 限流、超时，证书下载成功率明显下降，所以保持逐个请求；
# 提速靠和其他检查同时进行、以及证书缓存
CRTSH_PARALLEL = 1
CERT_CACHE_DAYS = 90  # 证书缓存里多少天没用到的条目清理掉
CS_EXACT_PAGES = 5    # Cert Spotter「只查域名本身」每次最多翻几页（每页 100 张）
CS_SUB_PAGES = 10     # Cert Spotter「含子域名」每次最多翻几页；没拉完的下次运行接着拉。未登录的额度约每小时一百多次
CS_LOOKBACK_DAYS = 14 # 「含子域名」只看最近几天新签发的证书
CS_IDS_PER_DAY = 20_000_000  # Cert Spotter 签发编号每天大约增加多少（2026-12 实测：9 月到 12 月约每天 2000 万），用来估算两周前的编号
CERTSPOTTER_LIMITED: list[str] = []
CT_SHARED_MAX = 10  # 一张证书里有超过这么多个未收录的可注册域名，视为 CDN 共用证书，不计入候选
CRTSH_EVERY = 4     # crt.sh 每个规则每几周补查一次
CRTSH_ALL = False   # --crtsh-all：本次所有规则都查 crt.sh
FORCE_CERTSPOTTER = False  # --certspotter：完全跳过 crt.sh
FORCE_CRTSH_ONLY = False   # --crtsh-only：不用 Cert Spotter，只用 crt.sh（测试用）
ONLY_SOME = False          # --only：只审计部分规则
# 判定「品牌保护 / 只做跳转 / 解析不到」之前要探测的常见子域名。功能性服务常常只在子域名上
# （如 Muse 的接口 api.muse.ai），根域名本身只跳转到主站或没有 A 记录。只看根域名曾把 muse.ai 误判为品牌保护域名。
PROBE_SUBS = ("www", "api", "app", "apps", "m", "web", "graph", "gateway", "edge", "auth", "login", "account",
              "accounts", "connect", "static", "cdn", "assets", "media", "upload", "download", "ws", "chat",
              "push", "video", "img", "s", "dev", "developers", "help", "business", "admin", "beta")
PROBE_PARALLEL = 4  # 同时探测几个域名的子域名（每个域名内部再并发 8 个查询）
TEMPLATE_MIN = 6  # 常见子域名里这么多个都「在用」，视为按模板批量配置
UPSTREAM_HOSTS: set[str] = set()  # 所有来源里出现过的主机名，探测子域名时一并检查
REVIEWED_RE = re.compile(r"子域名已复查[:：]\s*([a-z0-9.\-、,，\s]+)", re.I)


@dataclass
class Finding:
    add: list[tuple[str, str, list[str]]] = field(default_factory=list)       # (kind, host, 支持的来源)
    weak: list[tuple[str, str, list[str]]] = field(default_factory=list)      # 只有一个来源组 (kind, host, 来源)
    verified: list[tuple[str, str, list[str], str]] = field(default_factory=list)  # 单来源、已验证归属 (+证据)
    pending: list[tuple[str, str, list[str], str]] = field(default_factory=list)   # 单来源、无法自动确认，待审
    lookalike: list[str] = field(default_factory=list)                        # 仿冒 / 品牌保护，排除
    ignored_subs: list[tuple[str, str, list[str]]] = field(default_factory=list)  # 来源明确列出、但落在忽略域名下的子域名
    weak_dead: list[str] = field(default_factory=list)                        # 单来源、解析不到
    add_nxdomain: list[tuple[str, list[str]]] = field(default_factory=list)   # 多来源但已解析不到
    elsewhere: int = 0
    keywords: list[tuple[str, list[str]]] = field(default_factory=list)
    nets: list[tuple[str, list[str]]] = field(default_factory=list)
    official_nets: list[tuple[str, str]] = field(default_factory=list)       # 官方 IP 列表里有、本规则没覆盖的网段 (网段, 来源)
    ours_only: list[str] = field(default_factory=list)
    unlisted: list[str] = field(default_factory=list)                         # 广告：上游都没收录
    crtsh: list[tuple[str, int, list[str]]] = field(default_factory=list)
    ct_shared: int = 0                                                        # 跳过的 CDN 共用证书张数
    errors: list[str] = field(default_factory=list)


def load_ignore() -> dict[str, set[str]]:
    out: dict[str, set[str]] = defaultdict(set)
    if IGNORE.exists():
        for line in IGNORE.read_text(encoding="utf-8").splitlines():
            line = line.split("#", 1)[0].strip()
            if "," in line:
                svc, value = (s.strip().lower() for s in line.split(",", 1))
                out[svc].add(value.strip("."))
    return out


@dataclass
class IgnoreEntry:
    svc: str
    value: str
    reason: str
    reviewed: set[str]  # 「子域名已复查：www、api」里列出的、人工确认过的子域名前缀


def load_ignore_entries() -> list[IgnoreEntry]:
    out = []
    if IGNORE.exists():
        for line in IGNORE.read_text(encoding="utf-8").splitlines():
            body, _, comment = line.partition("#")
            if "," not in body.strip():
                continue
            svc, value = (x.strip().lower() for x in body.split(",", 1))
            m = REVIEWED_RE.search(comment)
            reviewed = {x.strip().lower() for x in re.split(r"[、,，\s]+", m.group(1)) if x.strip()} if m else set()
            out.append(IgnoreEntry(svc, value.strip("."), comment.strip(), reviewed))
    return out


def live_subdomains(host: str, known: set[str] | None = None, psl: PSL | None = None) -> list[str]:
    """探测 host 下的常见子域名（PROBE_SUBS）和来源里出现过的子域名，返回看起来在用的子域名及说明。

    来源里明确列出的子域名（如官方 SDK 里的 api.muse.ai）：能解析就算在用。
    常见子域名：能解析，解析结果（IP 或 CNAME）与根域名、随机生成的不存在子域名（泛解析）、品牌保护跳转服务器都不同，
    且不是「镜像」才算——大公司的品牌保护域名常按模板配好 api / account 等子域名，指回主站：
      - CNAME 指向主站的同名主机（api.facebook-login.com → api.facebook.com）或根域名本身（www.x.com → x.com）；
      - 首页跳转（account.facebook.ca → www.facebook.com，www.x.com → x.com）；
      - 保留地址（如 192.0.2.1）；
      - 常见子域名里有 TEMPLATE_MIN 个以上都能解析：按模板批量配置（Meta 的品牌保护域名就是这样），不算在用。
    结果只用于把域名从「自动排除」改成「待你决定」，不会自动加入规则。
    """
    listed = {k for k in (known or ()) if k.endswith("." + host)}
    names = sorted({f"{x}.{host}" for x in PROBE_SUBS} | listed)
    canary = f"audit-{random.randrange(16**8):08x}.{host}"
    queries = [host, canary, *names]
    with ThreadPoolExecutor(8) as ex:
        res = dict(zip(queries, ex.map(resolve1, queries)))
        # 两个 DoH 解析器都没响应的名字（并发高时偶尔发生）隔一会儿再查一次，避免把在用的子域名当成不存在
        failed = [q for q in queries if res[q][0] is None]
        if failed:
            time.sleep(3)
            res.update(zip(failed, ex.map(resolve1, failed)))
    _, base_ip, base_cn = res[host]
    _, wild_ip, wild_cn = res[canary]
    parking = {ip for ip, n in PARKING_IP_COUNT.items() if n >= PARKING_IP_MIN}
    boring_ip, boring_cn = base_ip | wild_ip | parking, base_cn | wild_cn
    cand = []
    for n in names:
        _, ips, cn = res[n]
        new_ip, new_cn = ips - boring_ip, cn - boring_cn
        if not (new_ip or new_cn):
            continue
        if not cn and all(ipaddress.ip_address(i).is_reserved or ipaddress.ip_address(i).is_private
                          or i.startswith("192.0.2.") for i in ips):
            continue
        cand.append(n)
    with ThreadPoolExecutor(8) as ex:
        tgts = dict(zip(cand, ex.map(redirect_target, cand)))
    out = []
    for n in cand:
        _, ips, cn = res[n]
        label = n[: -len(host) - 1]
        tgt = tgts[n]
        if n not in listed:
            if any(c == host or (c.split(".")[0] == label.split(".")[0] and not c.endswith("." + host)) for c in cn):
                continue  # 指向根域名或主站同名主机的镜像
            if tgt:
                continue  # 首页只是跳转
        how = f"CNAME {sorted(cn)[0]}" if cn else f"IP {sorted(ips)[0]}"
        out.append((n in listed, f"{n}（{how}" + ("，来源中列出" if n in listed else "")
                    + (f"，首页跳转到 {tgt}" if tgt else "") + "）"))
    common = [x for is_listed, x in out if not is_listed]
    if len(common) >= TEMPLATE_MIN:
        common = []  # 按模板批量配置的子域名
    return [x for is_listed, x in out if is_listed] + common


def recheck_ignore(entries: list[IgnoreEntry], psl: PSL, rules: list[RuleSet]) -> list[tuple[IgnoreEntry, list[str]]]:
    """复查忽略清单：被当作品牌保护 / 旧品牌 / 无关域名排除的可注册域名，下面有没有在用的子域名。
    忽略一个域名会连带忽略它的全部子域名，判断错了就会一直漏掉（muse.ai 就是这样漏掉 api.muse.ai 的），
    所以每周都重新探测；人工确认过的子域名写进该行注释「子域名已复查：www、api」，不再提示。"""
    todo = [e for e in entries
            if psl.registrable(e.value, icann_only=True) == e.value  # 只查可注册域名，具体主机名不需要
            and e.value not in own_hosts.get(e.svc, set())            # 现有条目写进忽略清单表示「保留」，不是排除
            and "不复查" not in e.reason                               # 明确是其他产品 / 多方共用的域名，子域名在用是正常的
            and not any(r.matches(e.value) for r in rules)]           # 已被其他规则收录（如 meta.com 在 Meta 合集里）
    values = sorted({e.value for e in todo})
    with ThreadPoolExecutor(PROBE_PARALLEL) as ex:  # 每个域名约 35 次 DNS 查询，逐个查要好几分钟
        seen = dict(zip(values, ex.map(lambda v: live_subdomains(v, UPSTREAM_HOSTS), values)))
    out = []
    for e in todo:
        live = [x for x in seen[e.value] if x.split("（")[0][: -len(e.value) - 1] not in e.reviewed]
        if live:
            out.append((e, live))
            print(f"  ! {e.svc},{e.value}：{'、'.join(live[:5])}", file=sys.stderr)
    print(f"忽略清单复查：{len(todo)} 个域名，{len(out)} 个有在用的子域名", file=sys.stderr)
    return out


def ruleset_of(svc: build.Service) -> RuleSet:
    rs = RuleSet(domain=set(svc.domain), suffix=set(svc.suffix), keyword=set(svc.keyword))
    rs.nets = [ipaddress.ip_network(n) for n in svc.ip4 + svc.ip6]
    return rs


def load_services() -> tuple[dict[str, build.Service], dict[str, build.Service]]:
    """返回 (源文件自身条目, 展开 include 后的结果)。"""
    own = {p.stem: build.parse(p) for p in sorted(build.SERVICES_DIR.glob("*.txt"))}
    resolved = {p.stem: build.parse(p) for p in sorted(build.SERVICES_DIR.glob("*.txt"))}
    build.resolve(resolved)
    return own, resolved


def fetch_families(cfg: dict, f: Finding) -> dict[str, RuleSet]:
    fams: dict[str, RuleSet] = {}
    jobs = [(SOURCES[key]["title"], name, SOURCES[key]["family"], lambda k=key, n=name: SOURCES[k]["load"](n), False)
            for key, name in cfg.get("sources", {}).items()]
    # extra：该服务专门的社区列表、官方文档、抓包记录等，任意 URL，见 docs/audit.md
    # official_ip: true 表示这是服务官方发布的 IP 列表，其中本规则没覆盖的网段会写进 PR 报告（其他来源的 IP 只列在运行摘要里）
    jobs += [(x["title"], x["url"], x.get("family", x["title"]), lambda x=x: load_extra(x), x.get("official_ip", False))
             for x in cfg.get("extra", [])]
    for title, name, family, load, official in jobs:
        try:
            rs = load()
        except (FetchError, Exception) as e:  # 单个来源失败不影响其他来源
            f.errors.append(f"{title}（{name}）获取失败：{e}")
            continue
        UPSTREAM_HOSTS.update(rs.hosts())
        fam = fams.setdefault(family, RuleSet())
        fam.domain |= rs.domain
        fam.suffix |= rs.suffix
        fam.keyword |= rs.keyword
        fam.nets += rs.nets
        if official:
            f.official_nets += [(n, title) for n in rs.nets]
    return fams


def compare(sid: str, cfg: dict, own: build.Service, ours: RuleSet, others: list[RuleSet],
            ignore: set[str], claimed: set[str], f: Finding, reviewed: dict[str, set[str]] | None = None) -> None:
    reviewed = reviewed or {}
    fams = fetch_families(cfg, f)
    if not fams:
        return
    min_votes = cfg.get("min_votes", 2)
    added: set[str] = set()
    hosts = sorted(set().union(*(r.hosts() for r in fams.values())), key=lambda h: (h.count("."), h))
    for h in hosts:
        if ours.matches(h) or ours.matches_keyword(h) or any(h.endswith("." + a) or h == a for a in added):
            continue
        if h in ignore:
            continue
        parent = next((i for i in ignore if h.endswith("." + i)), None)
        if parent:
            # 忽略的是上级域名，但来源明确列出了这个子域名：可能上级是跳转 / 品牌保护，而子域名是功能接口
            # （如 muse.ai 与 api.muse.ai），不能静默跳过。确认无关就把这个子域名写进忽略清单该行的「子域名已复查」
            if h[: -len(parent) - 1] not in reviewed.get(parent, set()):
                f.ignored_subs.append((h, parent, sorted(k for k, r in fams.items() if r.matches(h))))
            continue
        if any(o.matches(h) for o in others) or h in claimed:
            f.elsewhere += 1  # 已在其他规则中，或已作为子规则的候选处理过（合集不重复提议）
            continue
        claimed.add(h)
        support = sorted(k for k, r in fams.items() if r.matches(h))
        as_suffix = sum(1 for k in support if fams[k].match_suffix(h))
        kind = "suffix" if as_suffix * 2 >= len(support) else "domain"
        if len(support) >= min_votes:
            f.add.append((kind, h, support))
            if kind == "suffix":
                added.add(h)
        else:
            f.weak.append((kind, h, support))

    kws = sorted(set().union(*(r.keyword for r in fams.values())) - ours.keyword)
    f.keywords = [(k, sorted(n for n, r in fams.items() if k in r.keyword)) for k in kws if k not in ignore]

    our_nets = ours.nets
    seen_nets: dict[str, list[str]] = defaultdict(list)
    for name, r in fams.items():
        for n in r.nets:
            if not any(n.version == o.version and n.subnet_of(o) for o in our_nets):
                seen_nets[str(n)].append(name)
    f.nets = sorted(seen_nets.items()) if our_nets else []  # 本规则不含 IP（如 Facebook 的 IP 在 Meta 合集里）时不比较
    f.official_nets = sorted({(str(n), t) for n, t in f.official_nets
                              if not any(n.version == o.version and n.subnet_of(o) for o in our_nets)})

    for kind in ("domain", "suffix"):
        for h in getattr(own, kind):
            if not any(r.matches(h) or r.matches_keyword(h) for r in fams.values()):
                f.ours_only.append(f"{kind},{h}")


def lookalike(host: str, brands: list[str], psl: PSL, own_labels: set[str]) -> str | None:
    """判断是否像仿冒 / 品牌保护域名。返回 'typo'（拼写变体）、'brand'（含品牌词）或 None。"""
    reg = psl.registrable(host, icann_only=True) or host
    label = reg.split(".")[0]
    if label in own_labels:  # 与已收录域名同名、只是后缀不同（如 facebook.hu），按含品牌词处理
        return "brand"
    plain = label.replace("-", "")
    for b in brands:
        if b in plain:
            return "brand"
        if len(b) >= 5 and edit_distance(plain, b) <= (3 if len(b) >= 8 else 2):
            return "typo"
    return None


def ns_owner(reg: str, related: RuleSet) -> str | None:
    """域名的权威 DNS 服务器是否是本服务自己的（如 facebookhome.info 的 NS 是 a.ns.facebook.com）。
    只有域名的所有者才能把 NS 设到自家 DNS 上，是很强的归属证据；用公共 DNS 服务（Cloudflare、AWS 等）的证明不了。"""
    if reg not in _NS_MEMO:
        _NS_MEMO[reg] = [n.rstrip(".").lower() for n in doh(reg, "NS")["answer"]]
    return next((n for n in _NS_MEMO[reg] if related.matches(n)), None)


def rdap_registrant(reg: str) -> str | None:
    """RDAP（WHOIS 的新标准）里登记的注册人组织名。多数域名做了隐私保护，查不到时返回 None。"""
    if reg in _RDAP_MEMO:
        return _RDAP_MEMO[reg]
    out = None
    try:
        with RDAP_THROTTLE():
            data = json.loads(fetch(f"https://rdap.org/domain/{reg}", timeout=20, retries=1))
        stack = list(data.get("entities", []))
        while stack:
            e = stack.pop()
            stack += e.get("entities", [])
            if "registrant" not in (e.get("roles") or []):
                continue
            card = (e.get("vcardArray") or [None, []])[1]
            vals = [str(x[3]) for x in card if x and x[0] in ("org", "fn") and x[3]]
            vals = [v for v in vals if not re.search(r"redact|privacy|proxy|withheld|not disclosed|domain admin", v, re.I)]
            if vals:
                out = " / ".join(dict.fromkeys(vals))
                break
    except Exception:
        out = None
    _RDAP_MEMO[reg] = out
    return out


_NS_MEMO: dict[str, list[str]] = {}
_RDAP_MEMO: dict[str, str | None] = {}


def verify_single(f: Finding, related: RuleSet, brands: list[str], psl: PSL, own_labels: set[str],
                  owners: list[str] | None = None) -> None:
    """只有一个来源组收录的域名：自动验证是否确实属于该服务。

    归属证据（任一即可）：CNAME 指向本服务已收录的域名；解析到的 IP 在本服务（或所属合集）的 ASN 网段内；
    域名的权威 DNS 服务器是本服务自己的（NS）；该域名 443 端口的证书里写着本服务已收录的其他域名；
    RDAP 登记的注册人是本服务的公司（upstreams.json 的 owner）。
    排除：拼写变体（typo）一律排除；含品牌词的域名无法证明归属、或首页只是跳转到主站的，视为仿冒 / 品牌保护排除。
    其余：验证通过且不是单纯跳转的自动加入；解析得到但无法确认归属、或只做跳转的，列入待审。
    """
    def evidence(h: str) -> tuple[str, str | None]:
        r = doh(h, "A")
        if all(v == 3 for v in r["status"].values()) or not any(t in (1, 5, 28) for t, _ in r["records"]):
            r6 = doh(h, "AAAA")
            if not any(t in (1, 5, 28) for t, _ in r6["records"]):
                # NOERROR 但没有地址：名字存在，可能只有下级域名在用（如 xxx.api 只在子域名上提供服务）
                return ("nodata" if 0 in r["status"].values() else "dead"), None
            r["records"] += r6["records"]
        for t, d in r["records"]:
            if t == 5 and (related.matches(d) or related.matches_keyword(d)):
                return "ok", f"CNAME → {d}"
            if t in (1, 28):
                try:
                    ip = ipaddress.ip_address(d)
                except ValueError:
                    continue
                if any(ip.version == n.version and ip in n for n in related.nets):
                    return "ok", f"IP {d} 属于本服务 ASN"
        reg = psl.registrable(h, icann_only=True) or h
        if ns := ns_owner(reg, related):
            return "ok", f"NS {ns}"
        try:
            for san in tls_sans(h):
                if san != h and not san.endswith("." + h) and related.matches(san):
                    return "ok", f"证书含 {san}"
        except Exception:
            pass
        if owners and (who := rdap_registrant(reg)) and any(o.lower() in who.lower() for o in owners):
            return "ok", f"RDAP 注册人 {who}"
        return "unverified", None

    todo = []
    for kind, h, src in f.weak:
        lk = lookalike(h, brands, psl, own_labels)
        if lk == "typo":
            f.lookalike.append(h)
        else:
            todo.append((kind, h, src, lk))
    with ThreadPoolExecutor(12) as ex:
        results = list(ex.map(lambda x: evidence(x[1]), todo))
    # 大量候选解析到同一个 IP（如 Meta 的 57.144.x.141），按品牌保护的嫌疑处理。只是旁证：这个 IP 也是 Meta 主站入口，
    # 所以排除前还要用 live_subdomains 探测子域名
    ip_count = PARKING_IP_COUNT  # 跨规则累计：合集里的少量候选也能用子规则里发现的跳转服务器 IP 判断
    for state, ev in results:
        if state == "ok" and ev.startswith("IP "):
            ip_count[ev.split()[1]] += 1
    parking = {ip for ip, n in ip_count.items() if n >= PARKING_IP_MIN}
    with ThreadPoolExecutor(PROBE_PARALLEL) as ex:
        nodata_live = dict(zip(
            [x[1] for x, (st, _) in zip(todo, results) if st == "nodata"],
            ex.map(lambda h: live_subdomains(h, UPSTREAM_HOSTS),
                   [x[1] for x, (st, _) in zip(todo, results) if st == "nodata"])))
    redirect_todo = []
    for (kind, h, src, lk), (state, ev) in zip(todo, results):
        if state == "nodata":
            live = nodata_live[h]
            if live:
                f.pending.append((kind, h, src, f"根域名没有地址记录，但子域名在用：{'、'.join(live[:3])}"))
            else:
                f.weak_dead.append(h)
        elif state == "dead":
            f.weak_dead.append(h)
        elif state == "unverified":
            (f.lookalike.append(h) if lk else f.pending.append((kind, h, src, "解析正常，但无法自动确认归属")))
        elif lk and ev.startswith(("NS ", "RDAP ")):
            # NS / RDAP 只证明域名归该公司所有，不证明在用。含品牌词、又只有这类证据的，正是品牌保护域名的特征
            # （公司注册下来防止被抢注），按原来的规则排除；品牌保护判断不受这两种新证据影响
            f.lookalike.append(h)
        else:
            redirect_todo.append((kind, h, src, lk, ev))
    with ThreadPoolExecutor(12) as ex:
        targets = list(ex.map(lambda x: redirect_target(x[1]), redirect_todo))
    flags = []
    for (kind, h, src, lk, ev), tgt in zip(redirect_todo, targets):
        to_main = tgt and psl.registrable(tgt) != psl.registrable(h) and related.matches(tgt)
        shared = ev.startswith("IP ") and ev.split()[1] in parking
        flags.append((to_main, shared))
    # 首页跳转 / 落在跳转服务器上只说明根域名不提供服务，子域名可能是功能接口（如 api.muse.ai），排除前先探测。
    # Facebook 这类规则一次有几百个候选，逐个探测要近十分钟，所以并发探测
    with ThreadPoolExecutor(PROBE_PARALLEL) as ex:
        lives = list(ex.map(lambda x: live_subdomains(x[0][1], UPSTREAM_HOSTS) if (x[1][0] or x[1][1]) else [],
                            zip(redirect_todo, flags)))
    for (kind, h, src, lk, ev), tgt, (to_main, shared), live in zip(redirect_todo, targets, flags, lives):
        if live:
            why = f"首页跳转到 {tgt}" if to_main else "根域名落在品牌保护跳转服务器上"
            f.pending.append((kind, h, src, f"{ev}，{why}，但子域名在用：{'、'.join(live[:3])}，可能是功能域名"))
        elif (to_main or shared) and lk:
            f.lookalike.append(h)  # 含品牌词、只跳转到主站或落在品牌保护服务器上
        elif to_main:
            f.pending.append((kind, h, src, f"{ev}，但首页只是跳转到 {tgt}，可能是品牌保护域名"))
        elif shared:
            f.pending.append((kind, h, src, f"{ev}，但该 IP 上有 {ip_count[ev.split()[1]]} 个同类域名，可能是品牌保护服务器"))
        else:
            f.verified.append((kind, h, src, ev))


def verify_ads(cfg: dict, own: build.Service, f: Finding) -> None:
    fams = fetch_families(cfg, f)
    if not fams:
        return
    for kind in ("domain", "suffix"):
        for h in getattr(own, kind):
            hit = False
            for r in fams.values():
                if r.matches(h) or (kind == "suffix" and any(x.endswith("." + h) for x in r.hosts())):
                    hit = True
                    break
            if not hit:
                f.unlisted.append(f"{kind},{h}")


class Throttle:
    """crt.sh 请求的节流：最多 concurrency 个同时进行，上一个请求结束后至少间隔 interval 秒才发下一个。"""

    def __init__(self, interval: float, concurrency: int):
        self.interval, self.lock, self.next = interval, threading.Lock(), 0.0
        self.sem = threading.BoundedSemaphore(concurrency)

    @contextmanager
    def __call__(self):
        with self.sem:
            with self.lock:
                now = time.monotonic()
                wait, self.next = self.next - now, max(now, self.next) + self.interval
            if wait > 0:
                time.sleep(wait)
            try:
                yield
            finally:
                with self.lock:
                    self.next = max(self.next, time.monotonic() + self.interval)

    def pause(self, seconds: float) -> None:
        """被限流（HTTP 429）后，所有线程都暂停一会儿再发请求。"""
        with self.lock:
            self.next = max(self.next, time.monotonic() + seconds)

    def fetch(self, url: str, timeout: int) -> str:
        """经节流的请求；遇到 429 限流时暂停后重试（不算失败），其他错误直接抛出。"""
        for attempt in range(3):
            try:
                with self():
                    return fetch(url, timeout=timeout, retries=0)
            except FetchError as e:
                if "429" not in str(e) or attempt == 2:
                    raise
                print(f"  crt.sh 限流（429），暂停 {20 * (attempt + 1)} 秒后重试", file=sys.stderr)
                self.pause(20 * (attempt + 1))
        raise AssertionError("unreachable")


CRTSH_THROTTLE = Throttle(CRTSH_INTERVAL, CRTSH_PARALLEL)
RDAP_THROTTLE = Throttle(1.0, 2)  # rdap.org 会转到各注册局的 RDAP 服务器，别查太快


class CertCache:
    """crt.sh 证书编号 → SAN 域名。证书签发后内容不会变，下载过的就不用每周重新下载
    （每次最新 25 张证书里大部分上周已经下载过）。只缓存下载成功的证书；查询（有哪些证书）每次都重新做。
    GitHub Actions 里用 actions/cache 在两次运行之间保存，本地运行保存在 .cache/ 下。"""

    def __init__(self, path: Path | None):
        self.path, self.lock, self.data, self.hits = path, threading.Lock(), {}, 0
        if path and path.exists():
            try:
                self.data = json.loads(path.read_text(encoding="utf-8"))
            except ValueError:
                self.data = {}
        self.today = dt.date.today().isoformat()

    def get(self, cid: int) -> list[str] | None:
        with self.lock:
            e = self.data.get(str(cid))
            if e is None:
                return None
            e["used"] = self.today
            self.hits += 1
            return e["sans"]

    def put(self, cid: int, sans: list[str]) -> None:
        with self.lock:
            self.data[str(cid)] = {"sans": sans, "used": self.today}

    def save(self) -> None:
        if not self.path:
            return
        cutoff = (dt.date.today() - dt.timedelta(days=CERT_CACHE_DAYS)).isoformat()
        keep = {k: v for k, v in self.data.items() if v.get("used", "") >= cutoff}
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(keep, ensure_ascii=False, sort_keys=True), encoding="utf-8")
        print(f"证书缓存：{len(keep)} 张（本次命中 {self.hits} 张），已写入 {self.path}", file=sys.stderr)


CERT_CACHE = CertCache(None)


def cert_sans(cert_id: int) -> list[str]:
    """从 crt.sh 下载证书，用标准库解析出 SAN 里的全部域名，并写进缓存。"""
    pem = CRTSH_THROTTLE.fetch(f"https://crt.sh/?d={cert_id}", timeout=30)
    with tempfile.NamedTemporaryFile("w", suffix=".pem", delete=False) as fh:
        fh.write(pem)
    try:
        info = ssl._ssl._test_decode_cert(fh.name)  # 标准库内部函数，可解析 PEM 证书
    finally:
        os.unlink(fh.name)
    sans = [v for k, v in info.get("subjectAltName", ()) if k == "DNS"]
    CERT_CACHE.put(cert_id, sans)
    return sans


class CTState:
    """Cert Spotter 增量拉取的状态：每个域名的翻页游标和已拉到的未过期证书（编号 → 过期时间、SAN）。
    第一次运行从头拉取该域名（含子域名）全部未过期证书，以后每次只拉上次之后新登记的证书；
    报告仍然基于全部未过期证书，所以每周的结果和每次都全量拉取一样，只是快得多。"""

    def __init__(self, path: Path | None):
        self.path, self.lock, self.data, self.touched = path, threading.Lock(), {}, set()
        if path and path.exists():
            try:
                self.data = json.loads(path.read_text(encoding="utf-8"))
            except ValueError:
                self.data = {}

    def get(self, key: str) -> dict:
        with self.lock:
            self.touched.add(key)
            return self.data.setdefault(key, {"after": None, "complete": False, "certs": {}})

    def save(self) -> None:
        if not self.path:
            return
        now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        if self.touched and not ONLY_SOME:  # 配置里已删掉的域名不再保留（只审计部分规则时不清理）
            self.data = {k: v for k, v in self.data.items() if k in self.touched}
        for st in self.data.values():  # 过期证书不再需要
            st["certs"] = {k: v for k, v in st["certs"].items() if not v[0] or v[0] > now}
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.data, ensure_ascii=False, sort_keys=True), encoding="utf-8")
        n = sum(len(st["certs"]) for st in self.data.values())
        print(f"Cert Spotter 缓存：{len(self.data)} 个查询、{n} 张未过期证书，已写入 {self.path}", file=sys.stderr)


CT_STATE = CTState(None)


CS_MAX_ID = [0]  # 本次运行见到的最大签发编号（Cert Spotter 的编号全局递增，用来估算「现在」的编号）


def _cs_scan(domain: str, sub: bool, f: Finding, max_pages: int) -> tuple[int, int, Exception | None]:
    """按 CTState 里的游标往后翻页，把新证书写进状态。返回 (新增张数, 页数, 错误)。"""
    st = CT_STATE.get(f"{domain}|{'sub' if sub else 'exact'}")
    if sub:
        # 含子域名的查询证书极多（Netflix 每天约 200 张，Meta 更多），从头拉取免费额度不够。
        # 只看最近 CS_LOOKBACK_DAYS 天：第一次从那时开始，以后每周接着拉；落后太多就跳到那时
        # （更早的证书由不含子域名的查询和 crt.sh 补查覆盖）
        floor = CS_MAX_ID[0] - CS_LOOKBACK_DAYS * CS_IDS_PER_DAY if CS_MAX_ID[0] else 0
        if floor > 0 and int(st["after"] or 0) < floor:
            if st["after"]:
                f.errors.append(f"Cert Spotter {domain}（含子域名）落后超过 {CS_LOOKBACK_DAYS} 天，跳过了中间的证书")
            st["after"] = str(floor)
    key = os.environ.get("CERTSPOTTER_API_KEY")  # 可选：仓库 Secret
    pages = new = 0
    err = None
    while pages < max_pages and not CERTSPOTTER_LIMITED:
        q = {"domain": domain, "include_subdomains": "true" if sub else "false", "expand": "dns_names"}
        if st["after"]:
            q["after"] = st["after"]
        try:
            rows = json.loads(fetch("https://api.certspotter.com/v1/issuances?" + urllib.parse.urlencode(q),
                                    timeout=60, retries=2,
                                    headers={"Authorization": f"Bearer {key}"} if key else None) or "[]")
        except Exception as e:
            err = e
            if "429" in str(e):
                CERTSPOTTER_LIMITED.append(domain)  # 本小时额度用完，后面的查询不再尝试；已拉到的保留，下次接着拉
            break
        pages += 1
        with CT_STATE.lock:
            for r in rows:
                st["certs"][str(r["id"])] = [r.get("not_after") or "", r.get("dns_names") or []]
                CS_MAX_ID[0] = max(CS_MAX_ID[0], int(r["id"]))
            new += len(rows)
            if rows:
                st["after"] = rows[-1]["id"]
        st["complete"] = len(rows) < 100
        if st["complete"]:
            break
    return new, pages, err


def certspotter(domain: str, f: Finding) -> list[list[str]] | None:
    """Cert Spotter（SSLMate）证书透明日志接口，返回证书的 SAN 域名列表；完全失败返回 None。
    每张证书直接带 SAN，不用逐张下载（实测每页 100 张、不到 1 秒）。两种查询：
      - 只查该域名本身（不含子域名）：证书少（Netflix 7 张、Facebook 约 140 张），全部未过期证书都看；
        同时收录多个品牌域名的主证书多在这里（如 netflix.com 与 netflix.ca、facebook.com 与 messenger.com）；
      - 含子域名：只看最近 CS_LOOKBACK_DAYS 天新签发的，每周接着拉。
    都是增量拉取，已拉到的未过期证书保存在缓存里。"""
    t0 = time.time()
    n1, p1, e1 = _cs_scan(domain, False, f, CS_EXACT_PAGES)
    n2, p2, e2 = _cs_scan(domain, True, f, CS_SUB_PAGES)
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    certs: dict[str, list[str]] = {}
    for part in ("exact", "sub"):
        for cid, (na, names) in CT_STATE.get(f"{domain}|{part}")["certs"].items():
            if not na or na > now:
                certs[cid] = names
    sub_st = CT_STATE.get(f"{domain}|sub")
    print(f"  Cert Spotter {domain}：本身 新增 {n1} 张（{p1} 页），含子域名 新增 {n2} 张（{p2} 页），"
          f"未过期共 {len(certs)} 张（{time.time() - t0:.0f}s）" + ("" if sub_st["complete"] else "，含子域名的还没拉完，下次继续")
          + "".join(f"；出错 {e}" for e in (e1, e2) if e), file=sys.stderr)
    for e in (e1, e2):
        if e:
            f.errors.append(f"Cert Spotter 查询 {domain} 出错：{e}")
    if CERTSPOTTER_LIMITED and (e1 or e2):
        f.errors.append("Cert Spotter 本小时查询次数已用完（可在仓库 Secrets 加 CERTSPOTTER_API_KEY）")
    if not certs and (e1 or e2):
        return None  # 什么都没拉到：改用 crt.sh
    return list(certs.values())


def crtsh_due(sid: str) -> bool:
    """crt.sh 只作补充：每个规则每 CRTSH_EVERY 周轮到一次（按规则名错开，避免同一周全部集中）。"""
    week = dt.date.today().isocalendar()[1]
    return CRTSH_ALL or (week + sum(map(ord, sid))) % CRTSH_EVERY == 0


def crtsh(cfg: dict, psl: PSL, all_rules: list[RuleSet], ignore: set[str], f: Finding, sid: str = "") -> None:
    """证书透明日志：取该服务主域名下的证书，读出证书里的全部域名（SAN），
    找出同一张证书里出现、但还没有任何规则覆盖的域名（只报告，不自动加入）。

    以 Cert Spotter 为主（增量拉取全部未过期证书）；crt.sh 只作补充：每 CRTSH_EVERY 周轮到一次，
    或 Cert Spotter 查不了的域名，以及按组织名搜索（Cert Spotter 不支持）。
    和其他检查同时在后台运行（只读规则文件，不依赖其他检查的结果）。"""
    t_start = time.time()
    found: dict[str, set[str]] = defaultdict(set)
    hits: dict[str, int] = defaultdict(int)
    shared = [0]

    def tally(names: list[str]) -> None:
        """一张证书里的 SAN：没被任何规则覆盖的，按可注册域名计数。"""
        regs: dict[str, set[str]] = defaultdict(set)
        for n in names:
            n = n.strip().lower().removeprefix("*.").strip(".")
            if not n or "." not in n or any(r.matches(n) or r.matches_keyword(n) for r in all_rules):
                continue
            reg = psl.registrable(n)
            if reg and reg not in ignore and not any(reg.endswith("." + i) for i in ignore):
                regs[reg].add(n)
        if len(regs) > CT_SHARED_MAX:
            shared[0] += 1  # CDN 给很多客户共用的证书（如 Cloudinary、Cloudflare 的 SNI 证书），里面的域名与本服务无关
            return
        for reg, ns in regs.items():
            found[reg] |= ns
            hits[reg] += 1

    names = cfg.get("names", [])
    fallback = []
    for d in names:
        certs = None if FORCE_CRTSH_ONLY else certspotter(d, f)
        if certs is None:
            fallback.append(d)
        else:
            for c in certs:
                tally(c)
    due = crtsh_due(sid) and not FORCE_CERTSPOTTER
    queries = [] if FORCE_CERTSPOTTER else [{"q": n} for n in (names if due else fallback)]
    if due and (org := cfg.get("org")):
        queries.append({"O": org})
    if queries:
        crtsh_query(queries, f, sid, tally)
    elif not due:
        print(f"  crt.sh {sid}：本周不轮到（每 {CRTSH_EVERY} 周补查一次）", file=sys.stderr)
    f.ct_shared = shared[0]
    f.crtsh = sorted(((reg, hits[reg], sorted(found[reg])[:3]) for reg in found), key=lambda x: (-x[1], x[0]))
    print(f"  证书透明日志 {sid}：候选 {len(f.crtsh)} 个，跳过共享证书 {shared[0]} 张（{time.time() - t_start:.0f}s）",
          file=sys.stderr)
    for reg, c, ex in f.crtsh[:MAX_LIST]:
        print(f"    候选 {reg}（{c} 张证书）：{', '.join(ex)}", file=sys.stderr)


def crtsh_query(queries: list[dict], f: Finding, sid: str, tally) -> None:
    """crt.sh 网页接口：按域名 / 组织名查出最新 CRTSH_CERTS 张证书的编号，再逐张下载（下载过的用缓存）。"""
    deadline = time.time() + CRTSH_BUDGET
    t_start = time.time()
    ids: set[int] = set()
    for q in queries:
        if time.time() > deadline:
            f.errors.append(f"crt.sh 超出时间上限，跳过查询 {q}")
            continue
        t0 = time.time()
        url = "https://crt.sh/?" + urllib.parse.urlencode({**q, "output": "json", "exclude": "expired"})
        try:
            rows = json.loads(CRTSH_THROTTLE.fetch(url, timeout=120) or "[]")
        except Exception as e:
            f.errors.append(f"crt.sh 查询 {q} 失败：{e}")
            print(f"  crt.sh {q}: 失败（{time.time() - t0:.0f}s）{e}", file=sys.stderr)
            continue
        new = sorted({r["id"] for r in rows if "id" in r}, reverse=True)[:CRTSH_CERTS]
        print(f"  crt.sh {q}: {len(rows)} 条记录，取最新 {len(new)} 张证书（{time.time() - t0:.0f}s）", file=sys.stderr)
        ids.update(new)

    reasons: dict[str, int] = defaultdict(int)

    def download(cid: int) -> list[str] | None:
        cached = CERT_CACHE.get(cid)  # 以前下载过的证书（内容不会变）
        if cached is not None:
            return cached
        if time.time() > deadline:
            reasons["超出时间上限"] += 1
            return None
        try:
            return cert_sans(cid)
        except Exception as e:
            m = re.search(r"HTTP Error \d+|timed out|reset|refused", str(e))
            reasons[m.group(0) if m else type(e).__name__] += 1
            return None

    with ThreadPoolExecutor(CRTSH_PARALLEL) as ex:  # 节流在 cert_sans 里
        got = list(ex.map(download, sorted(ids, reverse=True)))
    failed = sum(1 for x in got if x is None)
    for names in got:
        if names is not None:
            tally(names)
    if ids:
        why = "，失败原因：" + "、".join(f"{k} {v}" for k, v in sorted(reasons.items())) if reasons else ""
        print(f"  crt.sh {sid}：解析 {len(ids) - failed}/{len(ids)} 张证书（{time.time() - t_start:.0f}s{why}）",
              file=sys.stderr)
    if failed > len(ids) // 2:
        f.errors.append(f"crt.sh 证书下载失败 {failed}/{len(ids)} 张")


# ---------------------------------------------------------------------------
# DNS
# ---------------------------------------------------------------------------

def cn_confirms_dead(h: str, psl: PSL) -> str:
    """海外两个解析器都说 NXDOMAIN 时，再问国内解析器（阿里、腾讯 DNSPod）。

    返回 'dead'：国内也不存在，或国内给出的 IP 不可信（对同一域名下随机生成、肯定不存在的名字也给出 IP，
    说明是污染或泛解析，这时以海外结果为准）；'alive'：只在国内能解析，保留；'unknown'：国内解析器都无响应。
    """
    r = doh_cn(h, "A")
    st = [v for v in r["status"].values() if v is not None]
    if not st:
        return "unknown"
    if all(v == 3 for v in st):
        return "dead"
    if not any(t in (1, 5, 28) for t, _ in r["records"]):
        # NOERROR 但没有 A 记录：名字存在（只有下级域名或其他类型记录），污染不会给出这种应答
        return "alive" if 0 in st else "unknown"
    base = psl.registrable(h) or h
    canary = f"audit-{random.randrange(16**8):08x}.{base}"
    c = doh_cn(canary, "A")
    if any(t in (1, 5, 28) for t, _ in c["records"]):
        return "dead"
    return "alive"


def dns_check(hosts: list[str], psl: PSL) -> tuple[dict[str, str], list[str]]:
    """返回 ({域名: 'nxdomain' | 'nxdomain-cn?' | 'parked:<ns>' | 'unknown'}, 错误)。正常的域名不出现在结果里。

    只有海外（Cloudflare、Google）和国内（阿里、DNSPod）都确认不存在，才算 nxdomain。
    """
    cn_alive: list[str] = []
    errors: list[str] = []
    # 自检：国内解析器能否访问；被墙域名下随机名字的应答是否被识别为不可信
    probe = doh_cn("www.taobao.com")
    canary = doh_cn(f"audit-{random.randrange(16**8):08x}.facebook.com")
    print(f"国内 DoH 自检：www.taobao.com {probe['status']} {probe['answer'][:2]}；"
          f"随机 facebook.com 子域 {canary['status']} {canary['answer'][:2]}", file=sys.stderr)
    if all(v is None for v in probe["status"].values()):
        errors.append("国内 DoH 解析器（阿里、DNSPod）都无法访问，海外解析不到的域名本次不删除")

    def one(h: str) -> tuple[str, str | None]:
        r = doh(h, "A")
        st = r["status"]
        if all(v is None for v in st.values()):
            return h, "unknown"
        if all(v == 3 for v in st.values()):
            cn = cn_confirms_dead(h, psl)
            if cn == "alive":
                cn_alive.append(h)
                return h, None
            return h, ("nxdomain" if cn == "dead" else "nxdomain-cn?")
        if psl.registrable(h) == h:
            ns = doh(h, "NS")["answer"]
            bad = next((n for n in ns if any(p in n.lower() for p in PARKING_NS)), None)
            if bad:
                return h, f"parked:{bad.rstrip('.')}"
        return h, None

    with ThreadPoolExecutor(12) as ex:
        res = {h: s for h, s in ex.map(one, hosts) if s}
    unknown = [h for h, s in res.items() if s == "unknown"]
    if len(unknown) > len(hosts) // 2:
        return {}, errors + [f"DNS 检查未完成：{len(unknown)}/{len(hosts)} 个域名两个 DoH 解析器都无响应"]
    # NXDOMAIN 复查一次，避免偶发错误导致误删
    nx = [h for h, s in res.items() if s == "nxdomain"]
    if nx:
        time.sleep(10)
        with ThreadPoolExecutor(12) as ex:
            again = dict(ex.map(one, nx))
        for h in nx:
            if again.get(h) != "nxdomain":
                res[h] = "nxdomain-cn?" if again.get(h) == "nxdomain-cn?" else "unknown"
    if cn_alive:
        print(f"  海外 NXDOMAIN、国内可解析（保留）：{', '.join(sorted(set(cn_alive)))}", file=sys.stderr)
    cn_unknown = [h for h, s in res.items() if s == "nxdomain-cn?"]
    if cn_unknown:
        errors.append(f"国内 DoH 解析器无响应，{len(cn_unknown)} 个海外解析不到的域名无法交叉确认，本次不删除")
    if len([h for h, s in res.items() if s == "nxdomain"]) > max(5, len(hosts) // 10):
        errors.append("NXDOMAIN 数量异常（超过 10%），可能是解析器故障，本次不删除任何条目")
        res = {h: ("nxdomain?" if s == "nxdomain" else s) for h, s in res.items()}
    return res, errors


# ---------------------------------------------------------------------------
# 写回与报告
# ---------------------------------------------------------------------------

def apply(sid: str, add: list[tuple[str, str, list[str]]], verified: list[tuple[str, str, list[str], str]],
          remove: list[str], date: str) -> None:
    path = build.SERVICES_DIR / f"{sid}.txt"
    lines = path.read_text(encoding="utf-8").splitlines()
    if remove:
        drop = set(remove)
        lines = [l for l in lines if l.split("#", 1)[0].strip().lower().replace(" ", "") not in drop]
    if add or verified:
        while lines and not lines[-1].strip():
            lines.pop()
    if add:
        lines += ["", f"# 自动发现 {date}：多个独立来源一致收录，待审"]
        lines += [f"{k},{h}  # {', '.join(s)}" for k, h, s in add]
    if verified:
        lines += ["", f"# 自动发现 {date}：单一来源收录，已自动验证归属，待审"]
        lines += [f"{k},{h}  # {', '.join(s)}；{ev}" for k, h, s, ev in verified]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def cap(items: list[str]) -> list[str]:
    return items[:MAX_LIST] + ([f"- ……另有 {len(items) - MAX_LIST} 条"] if len(items) > MAX_LIST else [])


def details(title: str, items: list[str]) -> list[str]:
    if not items:
        return []
    return ["<details>", f"<summary>{title}（{len(items)}）</summary>", "", *cap(items), "", "</details>", ""]


def report(findings: dict[str, Finding], names: dict[str, str], dead: dict[str, list[str]],
           dns: dict[str, str], dns_errors: list[str], asn_issues: list[str], applied: bool,
           full: bool, rechecked: list | None = None) -> tuple[str, bool]:
    """生成报告，返回 (Markdown, 是否有需要处理的发现)。

    full=False 时只含需要处理的内容，且不含每周都会波动的数字，供提交到仓库、决定是否开 PR；
    full=True 时附带参考信息（单一来源、关键词、IP 段、抓取错误等），用于 Actions 运行摘要。
    """
    add_v, del_v = ("已加入", "已删除") if applied else ("建议加入", "建议删除")
    sections: list[str] = []
    actionable = False

    notes = list(asn_issues)
    if full:
        notes += dns_errors + [f"{names[s]}：{e}" for s, f in findings.items() for e in f.errors]
    if notes:
        sections += ["## 需要注意", "", *[f"- {e}" for e in notes], ""]
        actionable = actionable or bool(asn_issues)
    if rechecked:
        sections += ["## 忽略清单复查：被排除的域名下有在用的子域名", "",
                     "这些域名在 `data/audit/ignore.txt` 里被当作品牌保护 / 旧品牌 / 无关域名排除，但下面的子域名能解析到"
                     "与根域名不同的地址，可能是功能接口（muse.ai 与 api.muse.ai 就是这种情况）。逐个确认："
                     "属于该服务就把域名从忽略清单删掉并加进规则；确认无关就在该行注释里加「子域名已复查：www、api」，以后不再提示。", ""]
        sections += cap([f"- `{e.svc},{e.value}`：" + "、".join(live[:5]) for e, live in rechecked]) + [""]
        actionable = True

    for sid in sorted(findings, key=lambda s: names[s].lower()):
        f = findings[sid]
        body: list[str] = []
        if f.add:
            body += [f"**{add_v}**（多个独立来源一致收录，括号内为来源）：", ""]
            body += [f"- `{k},{h}`（{'、'.join(s)}）" for k, h, s in f.add] + [""]
        if f.verified:
            body += [f"**{add_v}**（只有一个来源收录，但已自动验证属于该服务）：", ""]
            body += [f"- `{k},{h}`（{'、'.join(s)}；{ev}）" for k, h, s, ev in f.verified] + [""]
        if f.pending:
            body += ["**待你决定**（只有一个来源收录，域名有效，但无法自动确认归属）："
                     "确认属于该服务就加进 `data/services/`，否则加进 `data/audit/ignore.txt`", ""]
            body += cap([f"- `{k},{h}`（{'、'.join(s)}；{note}）" for k, h, s, note in f.pending]) + [""]
        if dead.get(sid):
            body += [f"**{del_v}**（海外 Cloudflare、Google 与国内阿里、DNSPod 解析器复查均确认不存在）：", ""]
            body += [f"- `{x}`" for x in dead[sid]] + [""]
        if f.add_nxdomain:
            body += ["多来源收录但域名已不存在，未加入：" + "、".join(f"`{h}`" for h, _ in f.add_nxdomain), ""]
        why = {"nxdomain?": "NXDOMAIN（本次 NXDOMAIN 数量异常，未删除）",
               "nxdomain-cn?": "海外解析器返回 NXDOMAIN，但国内解析器无响应，无法交叉确认，未删除",
               "nxdomain-sub": "本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除"}
        flagged = [f"- `{h}`：" + ("NS 指向域名停放服务 " + s.split(":", 1)[1] if s.startswith("parked") else why[s])
                   for h, s in sorted(dns.items()) if (s.startswith("parked") or s in why) and h in own_hosts.get(sid, ())
                   and h not in KEEP.get(sid, set()) | KEEP.get("*", set())]  # 已人工确认保留的不再提示
        if flagged:
            body += ["**DNS 异常，请人工确认**：", "", *flagged, ""]
        if f.crtsh:
            body += ["**证书透明日志发现的候选域名**（只报告，不自动加入；确认属于该服务后手动加入，否则加进 `data/audit/ignore.txt`）：", ""]
            body += cap([f"- `{r}`" + (f"：{c} 张证书，如 {'、'.join(f'`{e}`' for e in ex)}" if full else "")
                         for r, c, ex in f.crtsh]) + [""]
        if full and f.ct_shared:
            body += [f"另有 {f.ct_shared} 张 CDN 共用证书（含 {CT_SHARED_MAX} 个以上未收录的域名）已跳过，里面的域名与本服务无关。", ""]
        if f.official_nets:
            body += ["**官方 IP 列表里有、本规则没覆盖的网段**（官方新增了网段，或所属 ASN 还没宣告；确认后以 `ip-cidr,<网段>` 加进源文件）：", ""]
            body += [f"- `{n}`（{t}）" for n, t in f.official_nets] + [""]
        if f.ignored_subs:
            body += ["**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；"
                     "无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：", ""]
            body += cap([f"- `{h}`（忽略的是 `{p}`；来源：{'、'.join(s)}）" for h, p, s in f.ignored_subs]) + [""]
        if f.unlisted:
            body += ["**以下广告条目已不在任何上游广告列表中**，请复核是否仍是广告域名：", ""]
            body += [f"- `{x}`" for x in f.unlisted] + [""]
        if body:
            actionable = True
        if full:
            body += details("排除的仿冒 / 品牌保护域名（拼写变体，或含品牌词但无法证明归属 / 首页只跳转到主站）",
                            [f"- `{h}`" for h in sorted(f.lookalike)])
            body += details("单一来源、已解析不到的域名（未加入）", [f"- `{h}`" for h in sorted(f.weak_dead)])
            if not (f.verified or f.pending or f.lookalike or f.weak_dead):  # 跳过 DNS 时未做验证
                body += details("只有一个来源收录的域名（未验证）",
                                [f"- `{k},{h}`（{'、'.join(s)}）" for k, h, s in f.weak])
            body += details("上游有、本仓库没有的关键词规则（关键词容易误伤，不自动加入）",
                            [f"- `keyword,{k}`（{'、'.join(s)}）" for k, s in f.keywords])
            multi = [(n, s) for n, s in f.nets if len(s) > 1]
            body += details(f"上游有、本仓库 ASN 未覆盖、且至少两个来源收录的 IP 段（另有 {len(f.nets) - len(multi)} 个单一来源）",
                            [f"- `{n}`（{'、'.join(s)}）" for n, s in multi])
            body += details("只有本仓库收录、所有上游都没有的条目（不代表有误，供复核）",
                            [f"- `{x}`" for x in f.ours_only])
            if f.elsewhere:
                body += [f"另有 {f.elsewhere} 个上游域名已在本仓库其他规则中，已跳过。", ""]
        if body:
            sections += [f"## {names[sid]}", "", *body]

    n_add = sum(len(f.add) + len(f.verified) for f in findings.values())
    n_dead = sum(len(v) for v in dead.values())
    out = ["# 规则审计报告", "", "<!-- 本文件由 scripts/audit.py 自动生成。方法说明见 docs/audit.md -->", "",
           "## 概要", "",
           f"- {add_v}：**{n_add}** 条（多来源一致，或单一来源但已验证归属）",
           f"- 单一来源、待你决定：**{sum(len(f.pending) for f in findings.values())}** 条",
           f"- {del_v}：**{n_dead}** 条（域名已不存在）",
           f"- 证书透明日志候选域名：{sum(len(f.crtsh) for f in findings.values())} 个（只报告）",
           f"- 广告规则中上游已不再收录的条目：{sum(len(f.unlisted) for f in findings.values())} 条（只报告）", ""]
    if not actionable:
        out += ["没有需要处理的发现。", ""]
    return "\n".join(out + sections).rstrip() + "\n", actionable


own_hosts: dict[str, set[str]] = {}
KEEP: dict[str, set[str]] = {}  # ignore.txt 中同时也是现有条目的域名：人工确认保留，不再报 DNS 异常


def check_asn(cfgs: dict, resolved: dict[str, build.Service]) -> list[str]:
    issues = []
    for sid, cfg in cfgs.items():
        kws = [k.lower() for k in cfg.get("asn_owner", [])]
        if not kws or sid not in resolved:
            continue
        for a in resolved[sid].asn:
            p = build.ASN_DIR / f"AS{a}.txt"
            head = p.read_text(encoding="utf-8").splitlines()[0].lower() if p.exists() else ""
            if not any(k in head for k in kws):
                issues.append(f"AS{a} 的登记信息「{head.lstrip('# ')}」不含 {'/'.join(kws)}，ASN 可能已易主，请核实")
    return issues


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--only", action="append", default=[])
    ap.add_argument("--no-dns", action="store_true")
    ap.add_argument("--no-crtsh", action="store_true")
    ap.add_argument("--certspotter", action="store_true", help="完全跳过 crt.sh，只用 Cert Spotter")
    ap.add_argument("--crtsh-all", action="store_true", help=f"本次所有规则都用 crt.sh 补查（平时每 {CRTSH_EVERY} 周轮一次）")
    ap.add_argument("--crtsh-only", action="store_true", help="不用 Cert Spotter，只用 crt.sh（测试用）")
    ap.add_argument("--report", type=Path, help="只含需要处理的发现（提交到仓库用）")
    ap.add_argument("--full-report", type=Path, help="完整报告，含参考信息")
    ap.add_argument("--cache-dir", type=Path, default=ROOT / ".cache" / "audit",
                    help="crt.sh 证书缓存目录（证书内容不会变，下载过的不再下载）")
    args = ap.parse_args()
    global FORCE_CERTSPOTTER, CERT_CACHE, CT_STATE, CRTSH_ALL, FORCE_CRTSH_ONLY
    FORCE_CERTSPOTTER, CRTSH_ALL, FORCE_CRTSH_ONLY = args.certspotter, args.crtsh_all, args.crtsh_only
    CERT_CACHE = CertCache(args.cache_dir / "crtsh-certs.json")
    CT_STATE = CTState(args.cache_dir / "certspotter.json")
    t_start = time.time()
    timings: list[tuple[str, float]] = []

    def lap(name: str, since: float) -> float:
        now = time.time()
        timings.append((name, now - since))
        print(f"[耗时] {name}：{now - since:.0f}s", file=sys.stderr)
        return now

    cfgs = json.loads(CONFIG.read_text(encoding="utf-8"))["services"]
    own, resolved = load_services()
    unknown = [s for s in cfgs if s not in own]
    if unknown:
        print(f"{CONFIG.relative_to(ROOT)} 中的规则不存在：{', '.join(unknown)}", file=sys.stderr)
        return 1
    # 子规则先于合集处理：同一个域名只在最具体的规则里提议一次
    only = {x.strip() for o in args.only for x in re.split(r"[,\s]+", o) if x.strip()}
    if only - set(own):
        print(f"--only 指定的规则不存在：{', '.join(sorted(only - set(own)))}", file=sys.stderr)
        return 1
    targets = sorted((s for s in own if (not only or s in only)), key=lambda s: (len(resolved[s].includes), s))
    global ONLY_SOME
    ONLY_SOME = bool(only)
    claimed: set[str] = set()
    ignore = load_ignore()
    ignore_entries = load_ignore_entries()
    KEEP.update(ignore)
    rulesets = {s: ruleset_of(v) for s, v in resolved.items()}
    psl = PSL()
    findings: dict[str, Finding] = {sid: Finding() for sid in targets}
    ign_of = {sid: ignore.get(sid, set()) | ignore.get("*", set()) for sid in targets}

    # 证书透明日志最慢（crt.sh 经常要等几十秒），而且只读规则文件、不依赖其他检查的结果，
    # 所以放在后台和其他检查同时进行；请求频率由 CRTSH_THROTTLE 控制
    ct_rules = [r for s, r in rulesets.items() if s != "ads"]
    ct_pool = ThreadPoolExecutor(CRTSH_PARALLEL)
    ct_jobs = {sid: ct_pool.submit(crtsh, cfgs[sid]["crtsh"], psl, ct_rules, ign_of[sid], findings[sid], sid)
               for sid in targets if cfgs.get(sid, {}).get("crtsh") and cfgs[sid].get("mode") != "verify"
               and not args.no_crtsh}
    t = time.time()

    for sid in targets:
        f = findings[sid]
        own_hosts[sid] = set(own[sid].domain) | set(own[sid].suffix)
        cfg = cfgs.get(sid, {})
        ign = ign_of[sid]
        reviewed: dict[str, set[str]] = defaultdict(set)
        for e in ignore_entries:
            if e.svc in (sid, "*"):
                reviewed[e.value] |= e.reviewed
        if cfg.get("mode") == "verify":
            verify_ads(cfg, own[sid], f)
            continue
        if cfg.get("sources") or cfg.get("extra"):
            related = {sid, *resolved[sid].includes, *resolved[sid].included_by}
            others = [r for s, r in rulesets.items() if s not in related and s != "ads"]
            compare(sid, cfg, own[sid], rulesets[sid], others, ign, claimed, f, reviewed)
        print(f"{sid}: +{len(f.add)} 单来源 {len(f.weak)} 错误 {len(f.errors)}", file=sys.stderr)
    t = lap("多来源对比", t)

    dns: dict[str, str] = {}
    dns_errors: list[str] = []
    dead: dict[str, list[str]] = {}
    if not args.no_dns:
        hosts = sorted(set().union(*own_hosts.values(), *({h for _, h, _ in f.add} for f in findings.values())))
        dns, dns_errors = dns_check(hosts, psl)
        t = lap("DNS 存活检查", t)
        for sid, f in findings.items():
            keep = []
            for k, h, s in f.add:
                (f.add_nxdomain.append((h, s)) if dns.get(h, "").startswith("nxdomain") else keep.append((k, h, s)))
            f.add = keep
            # 只删除两种可靠的情况：完整域名不存在；在注册局登记的域名（如 example.com）查不到。
            # 后缀规则若是 CDN / 大公司的子域（如 ad.xiaomi.com），不少权威 DNS 对「只有下级记录」的名字也回 NXDOMAIN，只报告不删除。
            dead[sid] = [f"{k},{h}" for k in ("domain", "suffix") for h in getattr(own[sid], k)
                         if dns.get(h) == "nxdomain" and (k == "domain" or psl.registrable(h, icann_only=True) == h)]
            for h in own[sid].suffix:
                if dns.get(h) == "nxdomain" and psl.registrable(h, icann_only=True) != h:
                    dns[h] = "nxdomain-sub"
        print(f"DNS：检查 {len(hosts)} 个域名，异常 {len(dns)} 个", file=sys.stderr)
        for h, s in sorted(dns.items()):
            print(f"  {h}: {s}", file=sys.stderr)

        for sid, f in findings.items():
            if not f.weak:
                continue
            group = {sid, *resolved[sid].includes, *resolved[sid].included_by}
            for s in list(group):  # 合集的子规则也算同一家（如 Facebook ↔ Meta ↔ Messenger）
                group |= set(resolved[s].includes)
            related = RuleSet()
            for s in group:
                related.domain |= rulesets[s].domain
                related.suffix |= rulesets[s].suffix
                related.keyword |= rulesets[s].keyword
                related.nets += rulesets[s].nets
            labels = {(psl.registrable(h, icann_only=True) or h).split(".")[0] for h in related.hosts()}
            owners = sorted({o for s in group for o in cfgs.get(s, {}).get("owner", [])})
            verify_single(f, related, cfgs.get(sid, {}).get("brands", []), psl, labels, owners)
            print(f"{sid}: 单来源 {len(f.weak)} → 已验证 {len(f.verified)}、待审 {len(f.pending)}、"
                  f"仿冒/品牌保护 {len(f.lookalike)}、解析不到 {len(f.weak_dead)}", file=sys.stderr)
            for k, h, s, ev in f.verified:
                print(f"  + {k},{h}：{ev}", file=sys.stderr)
            for k, h, s, note in f.pending:
                print(f"  ? {k},{h}：{note}", file=sys.stderr)
        t = lap("单一来源归属验证", t)

    # 只审计部分规则（--only）时，只复查这些规则的忽略条目
    recheck_entries = [e for e in ignore_entries if not only or e.svc in only]
    rechecked = recheck_ignore(recheck_entries, psl, [r for s, r in rulesets.items() if s != "ads"]) if not args.no_dns else []
    if not args.no_dns:
        t = lap("忽略清单复查", t)
    for sid, job in ct_jobs.items():
        f = findings[sid]
        try:
            job.result()
        except Exception as e:  # 后台线程里的意外错误不让整个审计失败，写进报告
            f.errors.append(f"证书透明日志检查出错：{type(e).__name__}: {e}")
        print(f"{sid}: crt.sh 候选 {len(f.crtsh)}", file=sys.stderr)
    ct_pool.shutdown()
    if ct_jobs:
        lap("等待证书透明日志（后台进行，与上面的检查同时开始）", t)
        CERT_CACHE.save()
        CT_STATE.save()
    asn_issues = check_asn(cfgs, resolved)
    missing = sorted(s for s in own if s not in cfgs)
    asn_issues += [f"规则 {s} 没有写进 data/audit/upstreams.json，本次没有审计它" for s in missing]
    applied = False
    if args.apply:
        date = dt.date.today().isoformat()
        for sid, f in findings.items():
            if f.add or f.verified or dead.get(sid):
                apply(sid, f.add, f.verified, dead.get(sid, []), date)
                applied = True

    names = {s: own[s].name for s in own}
    text, actionable = report(findings, names, dead, dns, dns_errors, asn_issues, args.apply, full=False, rechecked=rechecked)
    full_text, _ = report(findings, names, dead, dns, dns_errors, asn_issues, args.apply, full=True, rechecked=rechecked)
    total = time.time() - t_start
    full_text += ("\n<details>\n<summary>运行耗时（" + f"共 {total / 60:.1f} 分钟" + "）</summary>\n\n"
                  + "".join(f"- {n}：{v:.0f} 秒\n" for n, v in timings)
                  + f"- 证书缓存命中 {CERT_CACHE.hits} 张\n"
                  + ("- 只审计了：" + "、".join(sorted(only)) + "\n" if only else "") + "\n</details>\n")
    for path, content in ((args.report, text), (args.full_report, full_text)):
        if path:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            print(f"报告已写入 {path}", file=sys.stderr)
    if not args.report and not args.full_report:
        print(full_text)
    if gh := os.environ.get("GITHUB_OUTPUT"):
        with open(gh, "a", encoding="utf-8") as fh:
            fh.write(f"actionable={'true' if actionable else 'false'}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
