#!/usr/bin/env python3
"""规则审计：多来源交叉对比（含各服务专门来源、官方网页版引用的域名）、单一来源归属验证、DNS 存活检查。

用法：
  python3 scripts/audit.py                      # 全部检查，只输出报告
  python3 scripts/audit.py --apply              # 同时把结果写回 data/services/（之后需运行 build.py）
  python3 scripts/audit.py --only netflix       # 只检查指定规则（可重复）
  python3 scripts/audit.py --no-dns              # 跳过联网较慢的 DNS 检查
  python3 scripts/audit.py --report reports/audit.md

--apply 只做三类改动，其余发现都只写进报告供人工判断：
  1. 加入至少 min_votes 个独立来源（默认 2）都收录、且 DNS 能解析的域名；
  2. 加入只有一个来源收录、但自动验证（CNAME / IP 归属 / NS / 站点证书 / RDAP）确认属于该服务的域名；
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
import sys
import threading
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
from sources import (PSL, SOURCES, FetchError, RuleSet, pt_retired, v2fly_tagged, doh, doh_cn, edit_distance, fetch,  # noqa: E402
                     load_extra, redirect_target, resolve1, tls_sans)

ROOT = build.ROOT
CONFIG = ROOT / "data" / "audit" / "upstreams.json"
IGNORE = ROOT / "data" / "audit" / "ignore.txt"
PARKING_NS = ("sedoparking", "parkingcrew", "bodis", "above.com", "dan.com", "afternic", "uniregistrymarket",
              "parklogic", "domaincontrol.com.parked", "hugedomains", "namebrightdns", "dnsowl")
MAX_LIST = 60
PARKING_IP_MIN = 10  # 单来源候选中有这么多个解析到同一 IP，就把该 IP 视为品牌保护服务器
PARKING_IP_COUNT: dict[str, int] = defaultdict(int)
# 判定「品牌保护 / 只做跳转 / 解析不到」之前要探测的常见子域名。功能性服务常常只在子域名上
# （如 Muse 的接口 api.muse.ai），根域名本身只跳转到主站或没有 A 记录。只看根域名曾把 muse.ai 误判为品牌保护域名。
PROBE_SUBS = ("www", "api", "app", "apps", "m", "web", "graph", "gateway", "edge", "auth", "login", "account",
              "accounts", "connect", "static", "cdn", "assets", "media", "upload", "download", "ws", "chat",
              "push", "video", "img", "s", "dev", "developers", "help", "business", "admin", "beta")
PROBE_PARALLEL = 4  # 同时探测几个域名的子域名（每个域名内部再并发 8 个查询）
TEMPLATE_MIN = 6  # 常见子域名里这么多个都「在用」，视为按模板批量配置
UPSTREAM_HOSTS: set[str] = set()  # 所有来源里出现过的主机名，探测子域名时一并检查
REVIEWED_RE = re.compile(r"子域名已复查[:：]\s*([a-z0-9.\-、,，\s]+)", re.I)
# 单一来源候选的判定结果缓存（--cache）：同一批候选（多为官方网页版引用的第三方域名）每周都一样，
# 记住结果、到期再重新验证，避免每次全部重查。只缓存「没加入规则」的判定（待审、品牌保护、解析不到、网页版第三方），
# 已验证的会直接加入规则，不缓存。有效期随机 CACHE_DAYS 天，错开到期时间，免得同一周全部重查。
CACHE_DAYS = (21, 35)
CACHE_LOCK = threading.Lock()


class VerdictCache:
    def __init__(self, path: Path | None):
        self.path = path
        self.data: dict[str, dict] = {}
        self.hits = 0
        if path and path.exists():
            try:
                self.data = json.loads(path.read_text(encoding="utf-8"))
            except ValueError:
                self.data = {}
        today = dt.date.today().isoformat()
        self.data = {k: v for k, v in self.data.items() if v.get("until", "") > today}

    @staticmethod
    def key(sid: str, kind: str, host: str) -> str:
        return f"{sid}|{kind},{host}"

    def get(self, sid: str, kind: str, host: str, src: list[str]) -> dict | None:
        v = self.data.get(self.key(sid, kind, host))
        if v and v.get("src") == sorted(src):  # 来源变了（如被新来源收录）就重新验证
            self.hits += 1
            return v
        return None

    def put(self, sid: str, kind: str, host: str, src: list[str], cat: str, note: str = "", ev: str = "") -> None:
        if not self.path:
            return
        until = dt.date.today() + dt.timedelta(days=random.randint(*CACHE_DAYS))
        with CACHE_LOCK:
            self.data[self.key(sid, kind, host)] = {"cat": cat, "note": note, "ev": ev, "src": sorted(src),
                                                   "until": until.isoformat()}

    def save(self) -> None:
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.path.with_suffix(".tmp")
            tmp.write_text(json.dumps(self.data, ensure_ascii=False, sort_keys=True), encoding="utf-8")
            tmp.replace(self.path)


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
    errors: list[str] = field(default_factory=list)
    quiet_families: set[str] = field(default_factory=set)                    # 只用来发现候选的来源组（官方网页版）
    web_unverified: list[str] = field(default_factory=list)                   # 只有这类来源、又确认不了归属的域名
    retired: list[tuple[str, str]] = field(default_factory=list)              # BT/PT：上游标记已关站或旧域名 (条目, 原因)
    unreachable: list[tuple[str, str]] = field(default_factory=list)          # BT/PT：监控长期无法访问，只进运行摘要
    tagged: RuleSet = field(default_factory=RuleSet)                          # v2fly 里带 @ads / @telemetry 的条目（默认不参与对比）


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
    # 官方网页版（format: web）提取的主机名里大量是第三方域名：只用来发现候选，确认不了归属的不进「待你决定」
    f.quiet_families |= {x.get("family", x["title"]) for x in cfg.get("extra", [])
                         if x.get("format") == "web" or x.get("verify_only")}
    for title, name, family, load, official in jobs:
        try:
            rs = load()
        except (FetchError, Exception) as e:  # 单个来源失败不影响其他来源
            f.errors.append(f"{title}（{name}）获取失败：{e}")
            continue
        if rs.note:
            print(f"  {title}：{rs.note}，{len(rs.hosts())} 个主机名", file=sys.stderr)
        f.errors += [f"{title}（{name}）{w}" for w in rs.warnings]
        UPSTREAM_HOSTS.update(rs.hosts())
        fam = fams.setdefault(family, RuleSet())
        fam.domain |= rs.domain
        fam.suffix |= rs.suffix
        fam.keyword |= rs.keyword
        fam.nets += rs.nets
        if official:
            f.official_nets += [(n, title) for n in rs.nets]
    v2 = cfg.get("sources", {}).get("v2fly")
    if v2 and cfg.get("mode") != "verify":
        try:
            f.tagged = v2fly_tagged(v2)
        except (FetchError, Exception) as e:
            f.errors.append(f"v2fly @ads / @telemetry 条目获取失败：{e}")
    return fams


def compare(sid: str, cfg: dict, own: build.Service, ours: RuleSet, others: list[RuleSet],
            ignore: set[str], claimed: set[str], f: Finding, psl: PSL, family_rs: list[RuleSet],
            reviewed: dict[str, set[str]] | None = None) -> None:
    reviewed = reviewed or {}
    brands = cfg.get("brands", [])
    labels = {(psl.registrable(h, icann_only=True) or h).split(".")[0] for h in ours.hosts()}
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
        support = sorted(k for k, r in fams.items() if r.matches(h))
        # 只在官方网页版里出现、已在同一合集的其他规则里的（如 Instagram 网页引用的 meta.com 已在 Meta 合集），不再提议
        if set(support) <= f.quiet_families and any(r.matches(h) for r in family_rs):
            f.elsewhere += 1
            continue
        if cfg.get("mode") != "category" or len(support) >= min_votes:
            claimed.add(h)  # 分类规则的单一来源候选不占位：同一来源（如 v2fly category-pt）可能同时供中文站和海外站规则
        as_suffix = sum(1 for k in support if fams[k].match_suffix(h))
        kind = "suffix" if as_suffix * 2 >= len(support) else "domain"
        # 拼写变体即使多个来源都收录也不直接加入（上游常互相抄录品牌保护域名），交给单一来源验证排除
        if len(support) >= min_votes and lookalike(h, brands, psl, labels) != "typo":
            f.add.append((kind, h, support))
            if kind == "suffix":
                added.add(h)
        else:
            f.weak.append((kind, h, support))

    # v2fly 标 @ads / @telemetry 的条目不参与投票，但服务自己挂在第三方平台上的统计、错误上报主机也在里面（本项目收录这类
    # 服务专属主机，只排除多家共用的平台本身），所以不静默跳过：没被任何规则和忽略清单覆盖的列进「待你决定」
    for h in sorted(f.tagged.hosts(), key=lambda h: (h.count("."), h)):
        if h in hosts or ours.matches(h) or any(o.matches(h) for o in others) or h in claimed:
            continue
        parent = next((i for i in ignore if h.endswith("." + i)), None)
        if h in ignore or (parent and h[: -len(parent) - 1] in reviewed.get(parent, set())):
            continue  # 已排除，或上级是共用平台、这个子域名已人工复查过
        kind = "suffix" if f.tagged.match_suffix(h) else "domain"
        f.pending.append((kind, h, ["v2fly"], "v2fly 标为 @ads / @telemetry：是本服务专属的统计 / 错误上报 / 自家广告主机就收录，"
                                             "第三方广告平台就加进忽略清单"))
        claimed.add(h)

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
                  owners: list[str] | None = None, cache: VerdictCache | None = None, sid: str = "",
                  full: bool = False) -> None:
    """只有一个来源组收录的域名：自动验证是否确实属于该服务。

    归属证据（任一即可）：CNAME 指向本服务已收录的域名；解析到的 IP 在本服务（或所属合集）的 ASN 网段内；
    域名的权威 DNS 服务器是本服务自己的（NS）；该域名 443 端口的证书里写着本服务已收录的其他域名；
    RDAP 登记的注册人是本服务的公司（upstreams.json 的 owner）。
    排除：拼写变体（typo）一律排除；含品牌词的域名无法证明归属、或首页只是跳转到主站的，视为仿冒 / 品牌保护排除。
    其余：验证通过且不是单纯跳转的自动加入；解析得到但无法确认归属、或只做跳转的，列入待审。

    只在官方网页版里出现、又不含品牌词的候选（多是统计、支付、嵌入内容等第三方域名，结果只进运行摘要）走简查：
    只看 CNAME / IP / NS，不连证书、不查 RDAP，根域名没有地址也不探测子域名。这类候选占了验证耗时的大头。
    full=True（--only，新增规则或重新探索时）不走简查、不用缓存，网页版里属于本公司的域名也能进「待你决定」。
    """
    def evidence(h: str, quick: bool = False) -> tuple[str, str | None]:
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
        if quick:
            return "unverified", None
        try:
            for san in tls_sans(h):
                if san != h and not san.endswith("." + h) and related.matches(san):
                    return "ok", f"证书含 {san}"
        except Exception:
            pass
        if owners and (who := rdap_registrant(reg)) and any(o.lower() in who.lower() for o in owners):
            return "ok", f"RDAP 注册人 {who}"
        return "unverified", None

    ip_count = PARKING_IP_COUNT  # 跨规则累计：合集里的少量候选也能用子规则里发现的跳转服务器 IP 判断
    todo = []
    for kind, h, src in f.weak:
        if cache and not full and (c := cache.get(sid, kind, h, src)):
            if c["ev"].startswith("IP "):  # 缓存的候选也计入跳转服务器 IP 的统计，否则新候选凑不够数、被误加
                ip_count[c["ev"].split()[1]] += 1
            {"pending": lambda: f.pending.append((kind, h, src, c["note"])), "lookalike": lambda: f.lookalike.append(h),
             "dead": lambda: f.weak_dead.append(h), "web": lambda: f.web_unverified.append(h)}[c["cat"]]()
            continue
        lk = lookalike(h, brands, psl, own_labels)
        if lk == "typo":
            f.lookalike.append(h)
        else:
            todo.append((kind, h, src, lk))
    quick = set() if full else {x[1] for x in todo if not x[3] and set(x[2]) <= f.quiet_families}
    with ThreadPoolExecutor(12) as ex:
        results = list(ex.map(lambda x: evidence(x[1], x[1] in quick), todo))
    evs = {x[1]: ev or "" for x, (_, ev) in zip(todo, results)}
    # 大量候选解析到同一个 IP（如 Meta 的 57.144.x.141），按品牌保护的嫌疑处理。只是旁证：这个 IP 也是 Meta 主站入口，
    # 所以排除前还要用 live_subdomains 探测子域名
    for state, ev in results:
        if state == "ok" and ev.startswith("IP "):
            ip_count[ev.split()[1]] += 1
    parking = {ip for ip, n in ip_count.items() if n >= PARKING_IP_MIN}
    probe = [x[1] for x, (st, _) in zip(todo, results) if st == "nodata" and x[1] not in quick]
    with ThreadPoolExecutor(PROBE_PARALLEL) as ex:
        nodata_live = dict(zip(probe, ex.map(lambda h: live_subdomains(h, UPSTREAM_HOSTS), probe)))
    redirect_todo = []
    for (kind, h, src, lk), (state, ev) in zip(todo, results):
        if state == "nodata" and h in quick:
            f.web_unverified.append(h)
        elif state == "nodata":
            live = nodata_live[h]
            if live and not lk and set(src) <= f.quiet_families:
                # 只在官方网页版里出现、又不含品牌词的（akamaized.net、cloudfront.net 这类共用平台）：子域名在用很正常，不打扰你
                f.web_unverified.append(h)
            elif live:
                f.pending.append((kind, h, src, f"根域名没有地址记录，但子域名在用：{'、'.join(live[:3])}"))
            else:
                f.weak_dead.append(h)
        elif state == "dead":
            f.weak_dead.append(h)
        elif state == "unverified":
            if lk:
                f.lookalike.append(h)
            elif set(src) <= f.quiet_families:
                f.web_unverified.append(h)  # 网页里引用的第三方域名（统计、支付、嵌入内容等），不打扰你
            else:
                f.pending.append((kind, h, src, "解析正常，但无法自动确认归属"))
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
        elif set(src) <= f.quiet_families:
            # 只在官方网页版里出现的：归属确认了，但网页会引用同一家公司的其他产品（如 Instagram 页面里的 metacareers.com），
            # 自动加进当前规则可能放错地方，所以列入待你决定
            f.pending.append((kind, h, src, f"{ev}；只在官方网页版里出现，请确认是否需要、放进哪个规则"))
        else:
            f.verified.append((kind, h, src, ev))
    if cache:
        pend = {h: note for _, h, _, note in f.pending}
        look, dead_, web = set(f.lookalike), set(f.weak_dead), set(f.web_unverified)
        for kind, h, src, _ in todo:
            cat = ("pending" if h in pend else "lookalike" if h in look else "dead" if h in dead_
                   else "web" if h in web else None)
            if cat:
                cache.put(sid, kind, h, src, cat, pend.get(h, ""), evs.get(h, ""))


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
    """请求节流：最多 concurrency 个同时进行，上一个请求结束后至少间隔 interval 秒才发下一个。"""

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




RDAP_THROTTLE = Throttle(1.0, 2)  # rdap.org 会转到各注册局的 RDAP 服务器，别查太快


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


_retired: tuple[dict[str, str], set[str]] | None = None


def check_retired(sid: str, own: build.Service, f: Finding, psl: PSL) -> None:
    """BT/PT 规则：对照 PT-depiler 的关站标记、旧域名和 pt-plugins/monitor 的可用性监控。

    规则里的条目与这些域名属于同一个注册域名、且该注册域名下没有任何站点仍在使用时：已关站的列入「待你决定」；
    旧域名和监控长期无法访问的只进运行摘要（旧种子的 Tracker 可能还在用旧域名；很多站屏蔽海外或 GitHub 的 IP，
    监控显示不可用不代表关站）。同时把这些域名从加入候选里去掉。"""
    global _retired
    if _retired is None:
        try:
            _retired = pt_retired()
        except (FetchError, Exception) as e:
            f.errors.append(f"PT-depiler / monitor 关站数据获取失败：{e}")
            _retired = ({}, set())
    retired, live = _retired
    reg = lambda h: psl.registrable(h, icann_only=True) or h  # noqa: E731
    live_regs = {reg(h) for h in live}
    by_reg: dict[str, list[tuple[str, str]]] = defaultdict(list)
    for h, why in retired.items():
        by_reg[reg(h)].append((h, why))
    for kind in ("domain", "suffix"):
        for h in getattr(own, kind):
            r = reg(h)
            if r in live_regs or r not in by_reg or h in KEEP.get(sid, set()):  # ignore.txt 里写了＝人工确认仍在用
                continue
            why = "；".join(sorted({w for x, w in by_reg[r] if x == h or x.endswith("." + h) or h.endswith("." + x)}
                                  or {w for _, w in by_reg[r]}))
            (f.retired if "已关站" in why else f.unreachable).append((f"{kind},{h}", why))
    dead_regs = {r for r in by_reg if r not in live_regs}
    f.add = [a for a in f.add if reg(a[1]) not in dead_regs]
    f.weak = [w for w in f.weak if reg(w[1]) not in dead_regs]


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
            body += [f"**{add_v}**（多个独立来源一致收录，或来自规则指定的逐站维护的站点库，括号内为来源）：", ""]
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
            body += ["多来源收录但域名已不存在或已停放，未加入：" + "、".join(f"`{h}`" for h, _ in f.add_nxdomain), ""]
        why = {"nxdomain?": "NXDOMAIN（本次 NXDOMAIN 数量异常，未删除）",
               "nxdomain-cn?": "海外解析器返回 NXDOMAIN，但国内解析器无响应，无法交叉确认，未删除",
               "nxdomain-sub": "本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除"}
        flagged = [f"- `{h}`：" + ("NS 指向域名停放服务 " + s.split(":", 1)[1] if s.startswith("parked") else why[s])
                   for h, s in sorted(dns.items()) if (s.startswith("parked") or s in why) and h in own_hosts.get(sid, ())
                   and h not in KEEP.get(sid, set()) | KEEP.get("*", set())]  # 已人工确认保留的不再提示
        if flagged:
            body += ["**DNS 异常，请人工确认**：", "", *flagged, ""]
        if f.official_nets:
            body += ["**官方 IP 列表里有、本规则没覆盖的网段**（官方新增了网段，或所属 ASN 还没宣告；确认后以 `ip-cidr,<网段>` 加进源文件）：", ""]
            body += [f"- `{n}`（{t}）" for n, t in f.official_nets] + [""]
        if f.ignored_subs:
            body += ["**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；"
                     "无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：", ""]
            body += cap([f"- `{h}`（忽略的是 `{p}`；来源：{'、'.join(s)}）" for h, p, s in f.ignored_subs]) + [""]
        if f.retired:
            body += ["**上游显示已关站**（PT-depiler 标记关站，且同一注册域名下已没有站点在用）："
                     "确认后从源文件删除；仍在用就把它加进 `data/audit/ignore.txt`", ""]
            body += [f"- `{x}`：{why}" for x, why in f.retired] + [""]
        if f.unlisted:
            body += ["**以下广告条目已不在任何上游广告列表中**，请复核是否仍是广告域名：", ""]
            body += [f"- `{x}`" for x in f.unlisted] + [""]
        if body:
            actionable = True
        if full:
            body += details("排除的仿冒 / 品牌保护域名（拼写变体，或含品牌词但无法证明归属 / 首页只跳转到主站）",
                            [f"- `{h}`" for h in sorted(f.lookalike)])
            body += details("单一来源、已解析不到的域名（未加入）", [f"- `{h}`" for h in sorted(f.weak_dead)])
            body += details("只在官方网页版里出现、无法确认归属的域名（多是第三方服务，不列入待你决定）",
                            [f"- `{h}`" for h in sorted(f.web_unverified)])
            if not (f.verified or f.pending or f.lookalike or f.weak_dead):  # 跳过 DNS 时、或分类规则不做验证
                body += details("只有一个来源收录的域名（未验证；分类规则需要的话手动加入）",
                                [f"- `{k},{h}`（{'、'.join(s)}）" for k, h, s in f.weak])
            body += details("旧域名与可用性监控长期无法访问的站点（不删除：旧种子的 Tracker 可能还在用旧域名；"
                            "监控不可用多是站点屏蔽海外或 GitHub 的 IP）",
                            [f"- `{x}`：{why}" for x, why in f.unreachable])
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
    ap.add_argument("--report", type=Path, help="只含需要处理的发现（提交到仓库用）")
    ap.add_argument("--full-report", type=Path, help="完整报告，含参考信息")
    ap.add_argument("--cache", type=Path, help="单一来源候选判定结果的缓存文件（JSON），有效期内不重新验证")
    args = ap.parse_args()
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
    # 地区兜底规则（cn / intl，mode: region）有十几万条，由 scripts/update_region.py 按上游同步，不在这里逐条审计，
    # 也不参与其他规则的多来源对比和忽略清单复查
    region = {s for s, c in cfgs.items() if c.get("mode") == "region"}
    if only & region:
        print(f"--only 不能指定地区兜底规则（{', '.join(sorted(only & region))}），它们由 scripts/update_region.py 同步",
              file=sys.stderr)
        return 1
    targets = sorted((s for s in own if (not only or s in only) and s not in region),
                     key=lambda s: (len(resolved[s].includes), s))
    claimed: set[str] = set()
    ignore = load_ignore()
    ignore_entries = load_ignore_entries()
    KEEP.update(ignore)
    rulesets = {s: ruleset_of(v) for s, v in resolved.items() if s not in region}
    psl = PSL()
    findings: dict[str, Finding] = {sid: Finding() for sid in targets}
    cache = VerdictCache(args.cache)
    ign_of = {sid: ignore.get(sid, set()) | ignore.get("*", set()) for sid in targets}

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
            fam_rs = [rulesets[s] for s in related if s != sid]
            compare(sid, cfg, own[sid], rulesets[sid], others, ign, claimed, f, psl, fam_rs, reviewed)
        if cfg.get("retired"):
            check_retired(sid, own[sid], f, psl)
        if cfg.get("trusted"):
            # 逐站维护的站点库（Prowlarr、PT-depiler）：只有它们一家收录的站点也直接加入，解析不到的随后由 DNS 检查剔除
            trusted = set(cfg["trusted"])
            take = [w for w in f.weak if set(w[2]) & trusted and w[1] not in claimed]
            claimed.update(h for _, h, _ in take)
            f.add += take
            f.weak = [w for w in f.weak if w not in take]
            sfx = {h for k, h, _ in f.add if k == "suffix"}
            f.add = [a for a in f.add if not any(a[1].endswith("." + x) for x in sfx)]  # 去掉被上级后缀覆盖的
        print(f"{sid}: +{len(f.add)} 单来源 {len(f.weak)} 错误 {len(f.errors)}", file=sys.stderr)
        for e in f.errors:  # 日志里也列出来，dry_run 时不用翻运行摘要
            print(f"  ! {e}", file=sys.stderr)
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
                (f.add_nxdomain.append((h, s)) if dns.get(h, "").startswith(("nxdomain", "parked")) else keep.append((k, h, s)))
            f.add = keep
            # 只删除两种可靠的情况：完整域名不存在；在注册局登记的域名（如 example.com）查不到。
            # 后缀规则若是 CDN / 大公司的子域（如 ad.xiaomi.com），不少权威 DNS 对「只有下级记录」的名字也回 NXDOMAIN，只报告不删除。
            # ignore.txt 里写了的现有条目是人工确认保留的（如只在局域网内由路由器解析的 router.asus.com），不删除
            kept = KEEP.get(sid, set()) | KEEP.get("*", set())
            dead[sid] = [f"{k},{h}" for k in ("domain", "suffix") for h in getattr(own[sid], k)
                         if dns.get(h) == "nxdomain" and h not in kept
                         and (k == "domain" or psl.registrable(h, icann_only=True) == h)]
            for h in own[sid].suffix:
                if dns.get(h) == "nxdomain" and psl.registrable(h, icann_only=True) != h:
                    dns[h] = "nxdomain-sub"
        print(f"DNS：检查 {len(hosts)} 个域名，异常 {len(dns)} 个", file=sys.stderr)
        for h, s in sorted(dns.items()):
            print(f"  {h}: {s}", file=sys.stderr)

        for sid, f in findings.items():
            # 分类规则（测速、媒体、加密货币等，mode: category）收录的是许多不相关公司的域名，无法按公司验证归属：
            # 单一来源的候选只列在运行摘要里，不进「待你决定」，否则每周都会冒出几百条
            if not f.weak or cfgs.get(sid, {}).get("mode") == "category":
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
            verify_single(f, related, cfgs.get(sid, {}).get("brands", []), psl, labels, owners, cache, sid,
                          full=bool(only))  # 只审计部分规则：新增或重新探索，全部完整验证
            cache.save()  # 每个规则验证完就存一次，任务超时被取消也能留下已完成的部分
            print(f"{sid}: 单来源 {len(f.weak)} → 已验证 {len(f.verified)}、待审 {len(f.pending)}、"
                  f"仿冒/品牌保护 {len(f.lookalike)}、解析不到 {len(f.weak_dead)}、网页版第三方 {len(f.web_unverified)}",
                  file=sys.stderr)
            for k, h, s, ev in f.verified:
                print(f"  + {k},{h}：{ev}", file=sys.stderr)
            for k, h, s, note in f.pending:
                print(f"  ? {k},{h}：{note}", file=sys.stderr)
        if cache.path:
            print(f"缓存：{cache.hits} 个候选沿用上次结果，现有 {len(cache.data)} 条", file=sys.stderr)
        t = lap("单一来源归属验证", t)

    # 只审计部分规则（--only）时，只复查这些规则的忽略条目
    recheck_entries = [e for e in ignore_entries if (not only or e.svc in only) and e.svc not in region]
    rechecked = recheck_ignore(recheck_entries, psl, [r for s, r in rulesets.items() if s != "ads"]) if not args.no_dns else []
    if not args.no_dns:
        t = lap("忽略清单复查", t)
    asn_issues = check_asn(cfgs, resolved)
    missing = sorted(s for s in own if s not in cfgs)
    asn_issues += [f"规则 {s} 没有写进 data/audit/upstreams.json，本次没有审计它" for s in missing]
    if args.apply:
        date = dt.date.today().isoformat()
        for sid, f in findings.items():
            if f.add or f.verified or dead.get(sid):
                apply(sid, f.add, f.verified, dead.get(sid, []), date)

    names = {s: own[s].name for s in own}
    text, actionable = report(findings, names, dead, dns, dns_errors, asn_issues, args.apply, full=False, rechecked=rechecked)
    full_text, _ = report(findings, names, dead, dns, dns_errors, asn_issues, args.apply, full=True, rechecked=rechecked)
    total = time.time() - t_start
    full_text += ("\n<details>\n<summary>运行耗时（" + f"共 {total / 60:.1f} 分钟" + "）</summary>\n\n"
                  + "".join(f"- {n}：{v:.0f} 秒\n" for n, v in timings)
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
