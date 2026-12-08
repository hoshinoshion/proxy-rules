"""审计用的公共工具：下载、上游规则解析、公共后缀表、域名匹配。

只依赖 Python 3.9+ 标准库，由 scripts/audit.py、scripts/import_log.py 调用。
"""
from __future__ import annotations

import ipaddress
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field

RAW = "https://raw.githubusercontent.com"
UA = "proxy-rules-audit (+https://github.com/hoshinoshion/proxy-rules)"
_cache: dict[str, str] = {}


class FetchError(Exception):
    pass


def fetch(url: str, timeout: int = 60, retries: int = 2, headers: dict | None = None) -> str:
    if url in _cache:
        return _cache[url]
    last: Exception | None = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                text = r.read().decode("utf-8", "replace")
            _cache[url] = text
            return text
        except urllib.error.HTTPError as e:
            last = e
            if e.code == 404:
                break
        except Exception as e:  # 超时、连接重置等
            last = e
        time.sleep(2 * (attempt + 1))
    raise FetchError(f"{url}: {last}")


# ---------------------------------------------------------------------------
# 规则集合：一个来源对一个服务给出的域名 / IP 规则
# ---------------------------------------------------------------------------

@dataclass
class RuleSet:
    domain: set[str] = field(default_factory=set)
    suffix: set[str] = field(default_factory=set)
    keyword: set[str] = field(default_factory=set)
    nets: list = field(default_factory=list)

    def add(self, kind: str, value: str) -> None:
        value = value.strip().strip(".").lower()
        if not value:
            return
        if kind in ("ip-cidr", "ip-cidr6"):
            try:
                self.nets.append(ipaddress.ip_network(value, strict=False))
            except ValueError:
                pass
        elif kind in ("domain", "suffix", "keyword"):
            getattr(self, kind).add(value)

    def match_suffix(self, host: str) -> str | None:
        """host 被哪条 suffix 覆盖（含自身）。"""
        parts = host.split(".")
        for i in range(len(parts)):
            if ".".join(parts[i:]) in self.suffix:
                return ".".join(parts[i:])
        return None

    def matches(self, host: str) -> bool:
        return host in self.domain or self.match_suffix(host) is not None

    def matches_keyword(self, host: str) -> bool:
        return any(k in host for k in self.keyword)

    def hosts(self) -> set[str]:
        return self.domain | self.suffix

    def __len__(self) -> int:
        return len(self.domain) + len(self.suffix) + len(self.keyword) + len(self.nets)


CLASSICAL = {"domain": "domain", "domain-suffix": "suffix", "domain-keyword": "keyword",
             "ip-cidr": "ip-cidr", "ip-cidr6": "ip-cidr6"}


def parse_classical(text: str) -> RuleSet:
    """Surge / Clash classical 格式：DOMAIN-SUFFIX,example.com[,策略]。也接受 YAML payload 列表。"""
    rs = RuleSet()
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip().lstrip("-").strip().strip("'\"")
        if "," not in line:
            continue
        kind, value = line.split(",")[:2]
        if kind.strip().lower() in CLASSICAL:
            rs.add(CLASSICAL[kind.strip().lower()], value)
    return rs


def parse_mihomo_domain(text: str) -> RuleSet:
    """mihomo domain 文本：`+.example.com` 为后缀，`example.com` 为完整域名。"""
    rs = RuleSet()
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip().strip("'\"").lstrip("- ").strip("'\"")
        if not line or line == "payload:" or "," in line:
            continue
        if line.startswith("+."):
            rs.add("suffix", line[2:])
        elif line.startswith("."):
            rs.add("suffix", line[1:])
        elif "*" not in line:
            rs.add("domain", line)
    return rs


def parse_ip_list(text: str) -> RuleSet:
    rs = RuleSet()
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip().lstrip("- ").strip("'\"")
        if line:
            rs.add("ip-cidr", line)
    return rs


def parse_hosts(text: str) -> RuleSet:
    """hosts 格式（StevenBlack）：0.0.0.0 example.com，按完整域名处理。"""
    rs = RuleSet()
    for line in text.splitlines():
        parts = line.split("#", 1)[0].split()
        if len(parts) >= 2 and parts[0] in ("0.0.0.0", "127.0.0.1"):
            for h in parts[1:]:
                if "." in h and h not in ("localhost", "local", "0.0.0.0"):
                    rs.add("domain", h)
    return rs


def parse_plain_suffix(text: str) -> RuleSet:
    """每行一个域名、按后缀匹配的列表（anti-AD domains）。"""
    rs = RuleSet()
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip()
        if line and " " not in line:
            rs.add("suffix", line)
    return rs


def load_v2fly(name: str, base: str = f"{RAW}/v2fly/domain-list-community/master/data",
               skip_attrs: tuple[str, ...] = ("ads",), _seen: set | None = None) -> RuleSet:
    """v2fly/domain-list-community 数据文件，递归展开 include，默认跳过 @ads 条目。"""
    seen = _seen if _seen is not None else set()
    rs = RuleSet()
    if name in seen:
        return rs
    seen.add(name)
    for line in fetch(f"{base}/{name}").splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        tokens = line.split()
        body, attrs = tokens[0], {t[1:] for t in tokens[1:] if t.startswith("@")}
        if attrs & set(skip_attrs):
            continue
        kind, _, value = body.rpartition(":") if ":" in body else ("domain", "", body)
        if kind == "include":
            sub = load_v2fly(value, base, skip_attrs, seen)
            rs.domain |= sub.domain
            rs.suffix |= sub.suffix
            rs.keyword |= sub.keyword
        elif kind == "full":
            rs.add("domain", value)
        elif kind == "domain":
            rs.add("suffix", value)
        elif kind == "keyword":
            rs.add("keyword", value)
        # regexp 无法在其他工具中等价表达，忽略
    return rs


def load_sukka_stream(name: str) -> RuleSet:
    """SukkaW/Surge 的 Source/stream.ts：按服务名取出 rules 和 ip。"""
    text = fetch(f"{RAW}/SukkaW/Surge/master/Source/stream.ts")
    m = re.search(r"name:\s*'" + re.escape(name) + r"'(.*?)\n};", text, re.S)
    if not m:
        raise FetchError(f"SukkaW stream.ts 中找不到 {name!r}")
    block = m.group(1)
    rs = parse_classical("\n".join(re.findall(r"'([A-Z0-9-]+,[^']+)'", block)))
    ip = re.search(r"ip:\s*{(.*?)}", block, re.S)
    if ip:
        for net in re.findall(r"'([0-9a-fA-F:.]+/\d+)'", ip.group(1)):
            rs.add("ip-cidr", net)
    return rs


# 上游来源。family 相同的来源互相派生或大量重合，交叉对比时只算一票（报告里显示 family 名）。
SOURCES = {
    "v2fly": dict(family="v2fly", title="v2fly/domain-list-community",
                  url="https://github.com/v2fly/domain-list-community/blob/master/data/{name}",
                  load=lambda n: load_v2fly(n)),
    "metacubex": dict(family="v2fly", title="MetaCubeX/meta-rules-dat",
                      url="https://github.com/MetaCubeX/meta-rules-dat/blob/meta/geo/geosite/{name}.list",
                      load=lambda n: parse_mihomo_domain(fetch(f"{RAW}/MetaCubeX/meta-rules-dat/meta/geo/geosite/{n}.list"))),
    "metacubex-ip": dict(family="v2fly", title="MetaCubeX/meta-rules-dat (geoip)",
                         url="https://github.com/MetaCubeX/meta-rules-dat/blob/meta/geo/geoip/{name}.list",
                         load=lambda n: parse_ip_list(fetch(f"{RAW}/MetaCubeX/meta-rules-dat/meta/geo/geoip/{n}.list"))),
    # blackmatrix7 会合并 v2fly 等其他项目的数据，与 v2fly 高度重合，不算独立一票
    "blackmatrix7": dict(family="v2fly", title="blackmatrix7/ios_rule_script",
                         url="https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/{name}",
                         load=lambda n: parse_classical(fetch(f"{RAW}/blackmatrix7/ios_rule_script/master/rule/Surge/{n}/{n}.list"))),
    "acl4ssr": dict(family="acl4ssr", title="ACL4SSR/ACL4SSR",
                    url="https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/{name}.list",
                    load=lambda n: parse_classical(fetch(f"{RAW}/ACL4SSR/ACL4SSR/master/Clash/Ruleset/{n}.list"))),
    "sukka": dict(family="sukka", title="SukkaW/Surge",
                  url="https://github.com/SukkaW/Surge/blob/master/Source/stream.ts",
                  load=load_sukka_stream),
    # 以下为广告规则的核对来源（整份列表，不按服务区分）
    "stevenblack": dict(family="stevenblack", title="StevenBlack/hosts", url="https://github.com/StevenBlack/hosts",
                        load=lambda n: parse_hosts(fetch(f"{RAW}/StevenBlack/hosts/master/hosts"))),
    "anti-ad": dict(family="anti-ad", title="anti-AD", url="https://github.com/privacy-protection-tools/anti-AD",
                    load=lambda n: parse_plain_suffix(fetch(f"{RAW}/privacy-protection-tools/anti-AD/master/anti-ad-domains.txt"))),
    "loyalsoldier": dict(family="loyalsoldier", title="Loyalsoldier/clash-rules",
                         url="https://github.com/Loyalsoldier/clash-rules/blob/release/{name}.txt",
                         load=lambda n: parse_mihomo_domain(fetch(f"{RAW}/Loyalsoldier/clash-rules/release/{n}.txt"))),
    "v2fly-ads": dict(family="v2fly", title="v2fly/domain-list-community",
                      url="https://github.com/v2fly/domain-list-community/blob/master/data/{name}",
                      load=lambda n: load_v2fly(n, skip_attrs=())),
}


# ---------------------------------------------------------------------------
# 公共后缀表：算出可注册域名（eTLD+1）
# ---------------------------------------------------------------------------

class PSL:
    URL = f"{RAW}/publicsuffix/list/main/public_suffix_list.dat"

    def __init__(self, text: str | None = None):
        # 分别记录 ICANN 部分（真正的注册局）和私有部分（如 github.io、akamaized.net 这类公司自己的子域）
        self.rules: dict[bool, set[str]] = {True: set(), False: set()}
        self.wild: dict[bool, set[str]] = {True: set(), False: set()}
        self.exc: dict[bool, set[str]] = {True: set(), False: set()}
        icann = True
        for line in (text if text is not None else fetch(self.URL)).splitlines():
            line = line.strip()
            if "BEGIN PRIVATE DOMAINS" in line:
                icann = False
            if not line or line.startswith("//"):
                continue
            line = line.split()[0].lower()
            if line.startswith("!"):
                self.exc[icann].add(line[1:])
            elif line.startswith("*."):
                self.wild[icann].add(line[2:])
            else:
                self.rules[icann].add(line)

    def suffix_len(self, labels: list[str], icann_only: bool = False) -> int:
        sections = (True,) if icann_only else (True, False)
        rules = set().union(*(self.rules[s] for s in sections))
        wild = set().union(*(self.wild[s] for s in sections))
        exc = set().union(*(self.exc[s] for s in sections))
        best = 1
        for i in range(len(labels)):
            cand = ".".join(labels[i:])
            n = len(labels) - i
            if cand in exc:
                return n - 1
            if cand in rules:
                best = max(best, n)
            if i + 1 < len(labels) and ".".join(labels[i + 1:]) in wild:
                best = max(best, n)
        return best

    def registrable(self, host: str, icann_only: bool = False) -> str | None:
        """可注册域名（eTLD+1）。icann_only=True 时忽略私有后缀，得到在注册局登记的那一级。"""
        labels = host.lower().strip(".").split(".")
        n = self.suffix_len(labels, icann_only)
        if len(labels) <= n:
            return None
        return ".".join(labels[-(n + 1):])


HOST_RE = re.compile(r"(?<![\w.-])((?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63})(?![\w-])", re.I)


def extract_hosts(text: str) -> list[str]:
    return [h.lower() for h in HOST_RE.findall(text)]


def doh(name: str, rtype: str = "A") -> dict[str, int | list]:
    """用两个 DoH 解析器查询。status: {解析器: Status 或 None}；answer: 应答数据；records: (类型号, 数据)，5 为 CNAME。"""
    out: dict = {"status": {}, "answer": [], "records": []}
    q = urllib.parse.urlencode({"name": name, "type": rtype})
    for resolver, url in (("cloudflare", f"https://cloudflare-dns.com/dns-query?{q}"),
                          ("google", f"https://dns.google/resolve?{q}")):
        try:
            data = json.loads(fetch(url, timeout=15, retries=1, headers={"accept": "application/dns-json"}))
            _cache.pop(url, None)
            out["status"][resolver] = data.get("Status")
            out["answer"] += [a.get("data", "") for a in data.get("Answer", []) or []]
            out["records"] += [(a.get("type"), a.get("data", "").rstrip(".").lower()) for a in data.get("Answer", []) or []]
        except Exception:
            out["status"][resolver] = None
    return out


def tls_sans(host: str, timeout: int = 8) -> list[str]:
    """连接 host:443，读取对方证书里的域名（不校验证书，只用来看证书属于谁）。"""
    import os
    import ssl
    import tempfile
    pem = ssl.get_server_certificate((host, 443), timeout=timeout)
    with tempfile.NamedTemporaryFile("w", suffix=".pem", delete=False) as fh:
        fh.write(pem)
    try:
        info = ssl._ssl._test_decode_cert(fh.name)
    finally:
        os.unlink(fh.name)
    return [v.lower().removeprefix("*.") for k, v in info.get("subjectAltName", ()) if k == "DNS"]


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def redirect_target(host: str, timeout: int = 8, hops: int = 5) -> str | None:
    """访问 http://host/，手动跟随最多 5 次跳转，返回最终落到的主机名；首页不跳到别的主机时返回 None。
    只看跳转目标，不校验证书（品牌保护域名的证书常常对不上）。"""
    import ssl
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    opener = urllib.request.build_opener(_NoRedirect, urllib.request.HTTPSHandler(context=ctx))
    url, final = f"http://{host}/", None
    for _ in range(hops):
        try:
            opener.open(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=timeout)
            break
        except urllib.error.HTTPError as e:
            if not (300 <= e.code < 400 and e.headers.get("Location")):
                break
            url = urllib.parse.urljoin(url, e.headers["Location"])
            final = (urllib.parse.urlsplit(url).hostname or "").lower() or None
        except Exception:
            break
    return final if final and final != host else None


def edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]
