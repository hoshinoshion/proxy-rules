"""审计用的公共工具：下载、上游规则解析、公共后缀表、域名匹配。

只依赖 Python 3.9+ 标准库，由 scripts/audit.py、scripts/import_log.py 调用。
"""
from __future__ import annotations

import codecs
import ipaddress
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

RAW = "https://raw.githubusercontent.com"
UA = "proxy-rules-audit (+https://github.com/hoshinoshion/proxy-rules)"
_cache: dict[str, str] = {}


class FetchError(Exception):
    pass


def github_auth(url: str) -> dict:
    """api.github.com 未登录时每个 IP 每小时只有 60 次，GitHub Actions 的 runner 共用 IP 经常被限流；有 GH_TOKEN / GITHUB_TOKEN 时带上。"""
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    return {"Authorization": f"Bearer {token}"} if token and url.startswith("https://api.github.com/") else {}


def fetch(url: str, timeout: int = 60, retries: int = 2, headers: dict | None = None) -> str:
    if url in _cache:
        return _cache[url]
    last: Exception | None = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, **github_auth(url), **(headers or {})})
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
    note: str = ""  # 给报告看的说明（如网页来源下载了几个脚本）
    warnings: list = field(default_factory=list)  # 部分失败（如网页来源的某个子页面读不到），整体仍可用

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
             "ip-cidr": "ip-cidr", "ip-cidr6": "ip-cidr6",
             # Quantumult X 写法
             "host": "domain", "host-suffix": "suffix", "host-keyword": "keyword"}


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
        line = line.split("#", 1)[0].strip().lstrip("- ").strip("'\"`")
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


def parse_adblock(text: str) -> RuleSet:
    """Adblock / AdGuard DNS 语法：`||example.com^` 按后缀处理；带修饰符、例外（@@）和通配的行跳过。"""
    rs = RuleSet()
    for line in text.splitlines():
        m = re.fullmatch(r"\|\|([a-z0-9.-]+)\^", line.strip().lower())
        if m:
            rs.add("suffix", m.group(1))
    return rs


def parse_text(text: str, match: str | None = None) -> RuleSet:
    """从任意文本（文档、抓包记录、代码）里提取主机名，按完整域名处理；match 为正则，只保留匹配的主机名。"""
    rs = RuleSet()
    for h in extract_hosts(text):
        if not match or re.search(match, h):
            rs.add("domain", h)
    return rs


FORMATS = {
    "classical": parse_classical,
    "mihomo-domain": parse_mihomo_domain,
    "hosts": parse_hosts,
    "plain-suffix": parse_plain_suffix,
    "adblock": parse_adblock,
    "text": parse_text,
    "ip-list": parse_ip_list,  # 每行一个 IP 段（如 Telegram 官方的 cidr.txt）
}


SCRIPT_RE = re.compile(r"""<script[^>]+src\s*=\s*["']([^"']+)["']|<link[^>]+href\s*=\s*["']([^"']+\.js(?:\?[^"']*)?)["']""", re.I)
WEB_MAX_SCRIPTS = 40          # 每个来源最多下载几个脚本（同站点的优先）
WEB_BUDGET = 120              # 每个来源最多花几秒下载脚本
WEB_FOLLOW_MAX = 8            # follow 时最多再读几个同站子页面
WEB_MAX_BYTES = 20_000_000    # 单个脚本最多读多少字节（Discord 的网页版脚本有十几 MB）
WEB_SKIP_SUFFIX = (".js", ".css", ".json", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".woff", ".woff2",
                   ".ttf", ".map", ".mp4", ".webm", ".ico", ".html", ".php", ".txt", ".xml", ".wasm")


# 只取写在字符串、URL 里的主机名（前面是引号、斜杠或 @，可带一个前导点，如 ".discord.media"）。
# 压缩后的脚本里到处是 e.default、t.style 这种「看起来像域名」的代码，不在字符串里的一律不要
WEB_HOST_RE = re.compile(r"(?:[\"'`/@]|\\u002[fF])\.?((?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63})(?![\w-])", re.I)
LINK_RE = re.compile(r"""<a[^>]+href\s*=\s*["']([^"']+)["']""", re.I)
_PSL: list = []


def _web_psl():
    if not _PSL:
        _PSL.append(PSL())
    return _PSL[0]


def _get_bytes(url: str, timeout: int = 30, limit: int = WEB_MAX_BYTES, cookie: str | None = None) -> tuple[str, str]:
    """下载页面或脚本，返回 (最终 URL, 文本)。用本项目自己的 UA，网站拒绝（如人机验证）就算该来源失败，不绕过。
    cookie 只用于网站自己的年龄确认、语言选择这类公开设置（如 FANZA 的 `age_check_done=1`），不放登录凭据。"""
    import http.client
    headers = {"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9", "Accept": "text/html,application/xhtml+xml,*/*"}
    if cookie:
        headers["Cookie"] = cookie
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        try:
            data = r.read(limit)
        except http.client.IncompleteRead as e:  # 服务器提前断开：用已收到的部分
            data = e.partial
        return r.geturl(), data.decode("utf-8", "replace")


def load_web(item: dict) -> RuleSet:
    """官方网页版：下载页面，再下载页面引用的脚本（同站点或服务自己的 CDN 上的），提取其中出现的全部主机名。
    网页客户端会把要调用的接口、CDN、上传、实时通信等域名写在脚本里，能找到列表没收录的功能域名。
    这里不做筛选：结果里大量是第三方域名（统计、支付、嵌入的视频等），由审计的单一来源验证逐个确认归属，
    确认不了的不列进「待你决定」（见 docs/audit.md）。可选 item["scripts"] 正则：只下载 URL 匹配的脚本。"""
    want = re.compile(item["scripts"]) if item.get("scripts") else None
    follow = re.compile(item["follow"], re.I) if item.get("follow") else None
    psl = _web_psl()
    texts: list[str] = []
    pages = [item["url"], *item.get("more", [])]
    site = {psl.registrable(urllib.parse.urlsplit(p).hostname or "") for p in pages}
    script_urls: list[str] = []
    errors = []
    followed = 0
    i = 0
    while i < len(pages):
        page = pages[i]
        i += 1
        got_page = None
        for attempt in range(2):  # 偶尔超时 / 断开就隔几秒再试一次；4xx（网站拒绝）不重试
            try:
                got_page = _get_bytes(page, limit=5_000_000, cookie=item.get("cookie"))
                break
            except Exception as e:
                errors.append(f"{page}: {e}")
                if isinstance(e, urllib.error.HTTPError) and e.code < 500:
                    break
                if attempt == 0:
                    time.sleep(5)
        if got_page is None:
            continue
        final, html = got_page
        texts.append(html)
        for a, b in SCRIPT_RE.findall(html):
            u = urllib.parse.urljoin(final, (a or b).replace("&amp;", "&"))
            if u.startswith("http") and u not in script_urls and (not want or want.search(u)):
                script_urls.append(u)
        # follow：顺着页面里的同站链接再读几个子页面（帮助中心、支持设备、下载页等），路径要匹配 follow 正则
        if follow:
            for href in LINK_RE.findall(html):
                if followed >= item.get("follow_max", WEB_FOLLOW_MAX):
                    break
                u = urllib.parse.urljoin(final, href.replace("&amp;", "&")).split("#", 1)[0]
                parts = urllib.parse.urlsplit(u)
                if (parts.scheme in ("http", "https") and u not in pages and follow.search(parts.path + "?" + parts.query)
                        and psl.registrable(parts.hostname or "") in site):
                    pages.append(u)
                    followed += 1
    if not texts:
        raise FetchError("；".join(errors))
    got = 0
    script_urls.sort(key=lambda u: psl.registrable(urllib.parse.urlsplit(u).hostname or "") not in site)  # 同站点的先下
    deadline = time.time() + WEB_BUDGET
    for u in script_urls[:WEB_MAX_SCRIPTS]:
        if time.time() > deadline:
            break
        try:
            texts.append(_get_bytes(u, cookie=item.get("cookie"))[1])
            got += 1
        except Exception:
            continue
    rs = RuleSet()
    for t in texts:
        for h in WEB_HOST_RE.findall(t):
            h = h.lower().strip(".")
            if h.endswith(WEB_SKIP_SUFFIX) or not psl.known_suffix(h) or not psl.registrable(h, icann_only=True):
                continue
            rs.add("domain", h)
    rs.note = f"页面 {len(texts) - got}/{len(pages)} 个、脚本 {got}/{len(script_urls)} 个"
    if len(texts) - got < len(pages):
        rs.warnings.append("部分页面读取失败：" + "；".join(errors))
    return rs


def load_extra(item: dict) -> RuleSet:
    """upstreams.json 里 `extra` 的单个来源：任意 URL + 格式，用于某个服务专门的社区列表、抓包记录等。"""
    if item.get("format") == "web":
        return load_web(item)
    text = fetch(item["url"])
    if section := item.get("section"):
        # section: [开始标记] 或 [开始标记, 结束标记]，只取一节的文本（如官方文档里「入站 IP」一节，不要「出站 IP」「已停用 IP」）。
        # 只给开始标记且它是 Markdown 标题时，到下一个同级或更高级的标题为止，不受各节先后顺序影响
        start = text.find(section[0])
        if start < 0:
            raise ValueError(f"页面里找不到 {section[0]!r}，页面结构可能变了")
        body = start + len(section[0])
        if len(section) > 1:
            end = text.find(section[1], body)
            if end < 0:
                raise ValueError(f"{section[0]!r} 之后找不到 {section[1]!r}，页面结构可能变了")
        elif m := re.match(r"#+", section[0]):
            hit = re.search(rf"^#{{1,{len(m.group())}}}\s", text[body:], re.M)
            end = body + hit.start() if hit else -1
        else:
            end = -1
        text = text[start:end if end >= 0 else None]
    if item.get("format", "classical") == "text":
        return parse_text(text, item.get("match"))
    return FORMATS[item.get("format", "classical")](text)


def load_ddg_entity(name: str) -> RuleSet:
    """DuckDuckGo Tracker Radar 的公司实体文件：properties 是该公司拥有的可注册域名，按后缀处理。"""
    data = json.loads(fetch(f"{RAW}/duckduckgo/tracker-radar/main/entities/{urllib.parse.quote(name)}.json"))
    rs = RuleSet()
    for h in data.get("properties", []):
        rs.add("suffix", h)
    return rs


def _v2fly_entries(name: str, base: str, seen: set) -> list[tuple[str, str, set[str]]]:
    """展开 v2fly 数据文件，返回 (类型, 值, 属性集合)。`include:x @a @-b` 只取 x 里带 @a、不带 @b 的条目。"""
    if name in seen:
        return []
    seen.add(name)
    out: list[tuple[str, str, set[str]]] = []
    for line in fetch(f"{base}/{name}").splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        tokens = line.split()
        body, attrs = tokens[0], {t[1:] for t in tokens[1:] if t.startswith("@")}
        kind, _, value = body.rpartition(":") if ":" in body else ("domain", "", body)
        if kind == "include":
            need = {a for a in attrs if not a.startswith("-")}
            deny = {a[1:] for a in attrs if a.startswith("-")}
            out += [e for e in _v2fly_entries(value, base, seen) if need <= e[2] and not deny & e[2]]
        else:
            out.append((kind, value, attrs))
    return out


def load_v2fly(name: str, base: str = f"{RAW}/v2fly/domain-list-community/master/data",
               skip_attrs: tuple[str, ...] = ("ads",)) -> RuleSet:
    """v2fly/domain-list-community 数据文件，递归展开 include，默认跳过 @ads 条目。

    名字可以带属性筛选（同 v2fly 里 include 的写法）：`category-speedtest@cn` 只取带 @cn 的条目，
    `category-speedtest@-cn` 只取不带 @cn 的条目（用于把同一份列表拆成国内、国外两个规则）。
    多个文件用 `+` 连接（如 `category-anticensorship+category-vpnservices`），取并集。
    """
    names, _, want = name.partition("@")
    rs = RuleSet()
    entries = [e for n in names.split("+") for e in _v2fly_entries(n, base, set())]
    for kind, value, attrs in entries:
        if attrs & set(skip_attrs):
            continue
        if want and ((want[1:] in attrs) if want.startswith("-") else (want not in attrs)):
            continue
        if kind == "full":
            rs.add("domain", value)
        elif kind == "domain":
            rs.add("suffix", value)
        elif kind == "keyword":
            rs.add("keyword", value)
        # regexp 无法在其他工具中等价表达，忽略
    return rs


def v2fly_tagged(name: str, attrs: tuple[str, ...] = ("ads", "telemetry"),
                 base: str = f"{RAW}/v2fly/domain-list-community/master/data") -> RuleSet:
    """v2fly 数据文件里带 @ads / @telemetry 的条目（load_v2fly 默认跳过 @ads）。

    这里面既有服务自己挂在第三方平台上的统计 / 错误上报主机（如 OpenAI 的 Sentry 项目），也有真正的第三方广告平台，
    审计把它们列进「待你决定」，由人判断。"""
    names, _, want = name.partition("@")
    rs = RuleSet()
    for n in names.split("+"):
        for kind, value, a in _v2fly_entries(n, base, set()):
            if not a & set(attrs):
                continue
            if want and ((want[1:] in a) if want.startswith("-") else (want not in a)):
                continue
            if kind == "full":
                rs.add("domain", value)
            elif kind == "domain":
                rs.add("suffix", value)
    return rs

# ---------------------------------------------------------------------------
# BT / PT 站点库：Prowlarr 索引器定义、PT-depiler（PT 助手）站点定义、pt-plugins/monitor 站点可用性监控
# ---------------------------------------------------------------------------

_tarballs: dict[str, dict[str, str]] = {}
# 不是站点本身的主机：公共代理镜像服务（ninjaproxy、torrentbay 等）、本机地址、互联网档案馆
PT_SKIP = re.compile(r"(^|\.)(ninjaproxy1\.com|proxyninja\.org|torrentbay\.st|torrentsbay\.org|archive\.org)$|^(localhost|127\.|\[)|\.i2p$|^[^.]+$")


def _tarball(repo: str, branch: str, keep) -> dict[str, str]:
    """下载 GitHub 仓库的源码包，返回 keep(路径) 为真的文本文件（路径去掉顶层目录）。

    本地调试时可用环境变量 PT_LOCAL_<仓库名大写> 指向已 clone 的目录。"""
    key = f"{repo}@{branch}"
    if key in _tarballs:
        return _tarballs[key]
    files: dict[str, str] = {}
    local = os.environ.get("PT_LOCAL_" + re.sub(r"\W", "_", repo.split("/")[1]).upper())
    if local:
        root = Path(local)
        for f in root.rglob("*"):
            rel = f.relative_to(root).as_posix()
            if f.is_file() and ".git/" not in rel and keep(rel):
                files[rel] = f.read_text("utf-8", "replace")
    else:
        import io
        import tarfile
        req = urllib.request.Request(f"https://codeload.github.com/{repo}/tar.gz/refs/heads/{branch}",
                                     headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=180) as r:
            data = r.read()
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
            for m in tar.getmembers():
                rel = m.name.split("/", 1)[-1]
                if m.isfile() and keep(rel):
                    files[rel] = tar.extractfile(m).read().decode("utf-8", "replace")
    _tarballs[key] = files
    return files


def _pt_host(url: str) -> str:
    if url.startswith("uggc"):  # PT-depiler 用 ROT13 存站点地址
        url = codecs.decode(url, "rot13")
    h = re.sub(r"^[a-z]+://", "", url.strip()).split("/")[0].split(":")[0].lower()
    return h.removeprefix("www.")


@dataclass
class PTSite:
    id: str
    type: str          # private / semi-private / public
    lang: str          # zh / other
    urls: list[str]    # 现用域名
    legacy: list[str]  # 旧域名
    dead: bool = False


def _pt_lang(hosts: list[str], zh: bool) -> str:
    # 教育网站点（.edu.cn）归中文站
    return "zh" if zh or any(h.endswith(".edu.cn") for h in hosts) else "other"


_prowlarr: list[PTSite] | None = None


def prowlarr_sites() -> list[PTSite]:
    """Prowlarr/Indexers 的站点定义（definitions/ 下版本号最大的目录）。语言取定义里的 language。"""
    global _prowlarr
    if _prowlarr is None:
        files = _tarball("Prowlarr/Indexers", "master", lambda p: re.fullmatch(r"definitions/v\d+/[^/]+\.yml", p))
        by_ver: dict[str, dict[str, str]] = defaultdict(dict)
        for p, t in files.items():
            by_ver[p.split("/")[1]][p.split("/")[2]] = t
        latest = max((v for v in by_ver if len(by_ver[v]) > 50), key=lambda v: int(v[1:]))
        _prowlarr = []
        for name, text in sorted(by_ver[latest].items()):
            typ = re.search(r"^type:\s*(\S+)", text, re.M)
            lang = re.search(r"^language:\s*(\S+)", text, re.M)
            def links(key: str) -> list[str]:
                b = re.search(rf"^{key}:\s*\n((?:\s*-\s*.*\n)+)", text, re.M)
                return [_pt_host(u) for u in re.findall(r"https?://[^\s\"']+", b.group(1))] if b else []
            urls = links("links")
            _prowlarr.append(PTSite(name[:-4], typ.group(1) if typ else "",
                                    _pt_lang(urls, bool(lang and lang.group(1).lower().startswith("zh"))),
                                    urls, links("legacylinks")))
    return _prowlarr


_ptd: list[PTSite] | None = None
# PT-depiler 定义里写了 +0800 时区或用 NexusPHP、但不是中文站的（2026-12 人工核对）
PTD_NOT_ZH = {"ceskeforum", "gtnet", "gtru", "hqmusic", "latteam", "lpbits", "trancetraffic"}


def ptdepiler_sites() -> list[PTSite]:
    """PT-depiler（PT 助手 Plus 的后继）的站点定义 src/packages/site/definitions/*.ts。

    中文站判断：时区 +0800、或没写时区的 NexusPHP 站、或站名含汉字（PT-depiler 没有语言字段）。"""
    global _ptd
    if _ptd is None:
        files = _tarball("pt-plugins/PT-depiler", "master",
                         lambda p: re.fullmatch(r"src/packages/site/definitions/[^/]+\.ts", p))
        _ptd = []
        for p, text in sorted(files.items()):
            typ = re.search(r'^\s*type:\s*"(\w[\w-]*)"', text, re.M)
            if not typ:
                continue
            def arr(key: str) -> list[str]:
                b = re.search(rf"^\s*{key}:\s*\[(.*?)\]", text, re.M | re.S)
                return [_pt_host(u) for u in re.findall(r'"([^"]+)"', b.group(1))] if b else []
            urls = arr("urls")
            tz = re.search(r'timezoneOffset:\s*"([^"]+)"', text)
            schema = re.search(r'^\s*schema:\s*"([^"]+)"', text, re.M)
            name = re.search(r'^\s*name:\s*"([^"]+)"', text, re.M)
            zh = (tz and tz.group(1) == "+0800") or (not tz and schema and schema.group(1) == "NexusPHP") \
                or bool(name and re.search(r"[\u3400-\u9fff]", name.group(1)))
            sid = Path(p).stem
            if sid in PTD_NOT_ZH:
                zh = False
            _ptd.append(PTSite(sid, typ.group(1), _pt_lang(urls, bool(zh)), urls, arr("legacyUrls"),
                               bool(re.search(r"^\s*isDead:\s*true", text, re.M))))
        # Prowlarr 有同一站点（域名相同）时以它的 language 为准
        try:
            lang = {h: s.lang for s in prowlarr_sites() for h in s.urls}
        except Exception:  # Prowlarr 获取失败时只用上面的判断
            lang = {}
        for s in _ptd:
            known = [lang[h] for h in s.urls if h in lang]
            if known:
                s.lang = known[0]
    return _ptd


def _load_pt(sites: list[PTSite], spec: str) -> RuleSet:
    """`private:zh` 中文私有站（含教育网）、`private:other` 其他语言私有站、`public` 公开站（含半私有）。

    只取现用域名（去掉 www.，按后缀处理），已关站的不取。"""
    kind, _, lang = spec.partition(":")
    # 半私有（semi-private，开放注册的论坛式 BT 站，如 Kinozal、漫猫）按惯例与 RuTracker 一样算公开站
    types = {"private"} if kind == "private" else {"public", "semi-private"}
    rs = RuleSet()
    for s in sites:
        if s.dead or s.type not in types or (lang and s.lang != lang):
            continue
        for h in s.urls:
            if not PT_SKIP.search(h):
                rs.add("suffix", h)
    return rs


def load_prowlarr(spec: str) -> RuleSet:
    return _load_pt(prowlarr_sites(), spec)


def load_ptdepiler(spec: str) -> RuleSet:
    return _load_pt(ptdepiler_sites(), spec)


MONITOR = f"{RAW}/pt-plugins/monitor/main/data"


def monitor_down(days: int = 28, min_probes: int = 10) -> dict[str, str]:
    """pt-plugins/monitor 最近 days 天的探测记录里一次都没访问成功的站点（id → 说明）。

    监控从 GitHub Actions 探测，只对海外开放或屏蔽海外 IP 的站点也会显示不可用，所以只用来提示人工确认。"""
    import datetime as dt
    now = dt.datetime.now(dt.timezone.utc)
    since = now - dt.timedelta(days=days)
    lines: list[str] = []
    months_done: set[str] = set()
    for i in range(days + 1):
        d = (now - dt.timedelta(days=i)).date()
        try:
            lines += fetch(f"{MONITOR}/uptime/{d:%Y/%m/%d}.jsonl", retries=0).splitlines()
        except FetchError:
            m = f"{d:%Y/%m}"
            if m not in months_done:  # 过去的月份会被合并成一个月度文件
                months_done.add(m)
                try:
                    lines += fetch(f"{MONITOR}/uptime/{m}.jsonl", retries=0).splitlines()
                except FetchError:
                    pass
    probes: dict[str, list[str]] = defaultdict(list)
    seen: set[str] = set()
    for line in lines:
        try:
            run = json.loads(line)
        except ValueError:
            continue
        ts = run.get("timestamp", "")
        if ts in seen or ts < since.isoformat():
            continue
        seen.add(ts)
        for x in run.get("sites", []):
            probes[x.get("id", "")].append(x.get("status", ""))
    return {sid: f"pt-plugins/monitor 最近 {days} 天 {len(st)} 次探测都无法访问"
            for sid, st in probes.items() if len(st) >= min_probes and "up" not in st}


def pt_retired() -> tuple[dict[str, str], set[str]]:
    """PT-depiler 标记已关站的站点域名、各站的旧域名、监控长期无法访问的站点域名（主机 → 原因），以及仍在用的域名。"""
    retired: dict[str, str] = {}
    live: set[str] = set()
    down = monitor_down()
    for s in ptdepiler_sites():
        if s.dead:
            for h in s.urls + s.legacy:
                retired.setdefault(h, f"PT-depiler 标记 {s.id} 已关站")
            continue
        for h in s.legacy:
            retired.setdefault(h, f"PT-depiler 列为 {s.id} 的旧域名")
        if s.id in down:
            for h in s.urls:
                retired.setdefault(h, f"{s.id}：{down[s.id]}")
        else:
            live.update(s.urls)
    for s in prowlarr_sites():  # Prowlarr 仍在用的域名也算在用（两边更新节奏不同）
        live.update(s.urls)
    return {h: r for h, r in retired.items() if h not in live and not PT_SKIP.search(h)}, live


def load_adguard_service(name: str) -> RuleSet:
    """AdGuard HostlistsRegistry 的屏蔽服务列表（services.json）：按服务 id 取出 `||域名^` 规则，按后缀处理。"""
    data = json.loads(fetch(f"{RAW}/AdguardTeam/HostlistsRegistry/HEAD/assets/services.json"))
    svc = next((s for s in data.get("blocked_services", []) if s.get("id") == name), None)
    if svc is None:
        raise FetchError(f"AdGuard services.json 中找不到 {name!r}")
    rs = RuleSet()
    for r in svc.get("rules", []):
        m = re.fullmatch(r"\|\|([a-z0-9.\-]+)\^(\$.*)?", r.strip().lower())
        if m:
            rs.add("suffix", m.group(1))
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
    # 公司域名归属数据：DuckDuckGo 按公司整理的自有域名（不是代理规则，独立于其他来源）
    "ddg": dict(family="ddg", title="DuckDuckGo Tracker Radar",
                url="https://github.com/duckduckgo/tracker-radar/blob/main/entities/{name}.json",
                load=load_ddg_entity),
    # AdGuard 家长控制 / 屏蔽服务列表，按服务整理。2026-12 实测其 Facebook / Instagram / WhatsApp 部分照搬了 v2fly
    # （包括几百个品牌保护、拼写变体域名），所以算 v2fly 同一组，只提供候选、不单独投票（extra 里按正则筛选 services.json 的也一样）
    # BT / PT 站点库：按站点维护公开 / 私有、语言和现用域名，开站、关站、换域名都会及时更新。
    # Jackett 与 Prowlarr 同源（2026-12 实测 Jackett 只多 11 个主机，多是代理镜像），不再单独接入
    "prowlarr": dict(family="prowlarr", title="Prowlarr/Indexers",
                     url="https://github.com/Prowlarr/Indexers/tree/master/definitions",
                     load=load_prowlarr),
    "ptdepiler": dict(family="pt-plugins", title="PT-depiler 站点定义",
                      url="https://github.com/pt-plugins/PT-depiler/tree/master/src/packages/site/definitions",
                      load=load_ptdepiler),
    "adguard-services": dict(family="v2fly", title="AdGuard 屏蔽服务列表",
                             url="https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json",
                             load=load_adguard_service),
    # 以下为广告规则的核对来源（整份列表，不按服务区分）
    "stevenblack": dict(family="stevenblack", title="StevenBlack/hosts", url="https://github.com/StevenBlack/hosts",
                        load=lambda n: parse_hosts(fetch(f"{RAW}/StevenBlack/hosts/master/hosts"))),
    "anti-ad": dict(family="anti-ad", title="anti-AD", url="https://github.com/privacy-protection-tools/anti-AD",
                    load=lambda n: parse_plain_suffix(fetch(f"{RAW}/privacy-protection-tools/anti-AD/master/anti-ad-domains.txt"))),
    "loyalsoldier": dict(family="loyalsoldier", title="Loyalsoldier/clash-rules",
                         url="https://github.com/Loyalsoldier/clash-rules/blob/release/{name}.txt",
                         load=lambda n: parse_mihomo_domain(fetch(f"{RAW}/Loyalsoldier/clash-rules/release/{n}.txt"))),
    "adguard-dns": dict(family="adguard", title="AdGuard DNS filter",
                        url="https://github.com/AdguardTeam/AdGuardSDNSFilter",
                        load=lambda n: parse_adblock(fetch(f"{RAW}/AdguardTeam/AdGuardSDNSFilter/gh-pages/Filters/filter.txt"))),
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

    def known_suffix(self, host: str) -> bool:
        """顶级域是否真实存在（在公共后缀表的 ICANN 部分里）。"""
        tld = host.lower().rstrip(".").rsplit(".", 1)[-1]
        return tld in self.rules[True] or tld in self.wild[True]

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


_resolve1_memo: dict[str, tuple[int | None, set[str], set[str]]] = {}
_redirect_memo: dict[str, str | None] = {}


def resolve1(name: str) -> tuple[int | None, set[str], set[str]]:
    """只用一个 DoH 解析器（Cloudflare，失败改用 Google）查 A 记录，供大量子域名探测使用。
    返回 (Status, IP 集合, CNAME 集合)；两个都失败时 Status 为 None。
    同一次运行里同一个名字只查一次（子规则、合集和忽略清单复查会探测到相同的子域名）；查询失败的不记，下次重查。"""
    if name in _resolve1_memo:
        return _resolve1_memo[name]
    q = urllib.parse.urlencode({"name": name, "type": "A"})
    for url in (f"https://cloudflare-dns.com/dns-query?{q}", f"https://dns.google/resolve?{q}"):
        try:
            data = json.loads(fetch(url, timeout=10, retries=1, headers={"accept": "application/dns-json"}))
            _cache.pop(url, None)
        except Exception:
            continue
        ans = data.get("Answer", []) or []
        ips = {a.get("data", "") for a in ans if a.get("type") in (1, 28)}
        cnames = {a.get("data", "").rstrip(".").lower() for a in ans if a.get("type") == 5}
        out = _resolve1_memo[name] = (data.get("Status"), ips, cnames)
        return out
    return None, set(), set()


# 国内 DoH 解析器（RFC 8484 二进制格式，两家都支持）。GitHub 的服务器在国外，
# 只在国内解析的域名（国内广告、分区域解析）用海外解析器会查到 NXDOMAIN，删除前要用它们交叉确认。
CN_RESOLVERS = (("alidns", "https://dns.alidns.com/dns-query"), ("dnspod", "https://doh.pub/dns-query"))
RTYPES = {"A": 1, "NS": 2, "CNAME": 5, "AAAA": 28}


def _dns_query(name: str, qtype: int) -> bytes:
    import random
    import struct
    q = struct.pack(">HHHHHH", random.randrange(65536), 0x0100, 1, 0, 0, 0)
    for label in name.rstrip(".").split("."):
        b = label.encode("idna")
        q += bytes([len(b)]) + b
    return q + b"\0" + struct.pack(">HH", qtype, 1)


def _dns_name(msg: bytes, i: int) -> tuple[str, int]:
    """解析报文里的域名（支持压缩指针），返回 (域名, 名字之后的位置)。"""
    labels, end, hops = [], None, 0
    while True:
        n = msg[i]
        if n == 0:
            i += 1
            break
        if n & 0xC0 == 0xC0:
            if end is None:
                end = i + 2
            i = ((n & 0x3F) << 8) | msg[i + 1]
            hops += 1
            if hops > 50:
                raise ValueError("DNS 压缩指针循环")
            continue
        labels.append(msg[i + 1:i + 1 + n].decode("ascii", "replace"))
        i += 1 + n
    return ".".join(labels).lower(), (end if end is not None else i)


def doh_wire(url: str, name: str, rtype: str = "A", timeout: int = 15) -> tuple[int, list[tuple[int, str]]]:
    """RFC 8484 DoH 查询，返回 (rcode, [(类型号, 数据)])。数据：A/AAAA 为 IP，CNAME/NS 为域名。"""
    import base64
    import ipaddress as ipa
    import struct
    q = base64.urlsafe_b64encode(_dns_query(name, RTYPES[rtype])).rstrip(b"=").decode()
    req = urllib.request.Request(f"{url}?dns={q}", headers={"User-Agent": UA, "accept": "application/dns-message"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        msg = r.read()
    _, flags, qd, an = struct.unpack(">HHHH", msg[:8])
    i = 12
    for _ in range(qd):
        _, i = _dns_name(msg, i)
        i += 4
    out = []
    for _ in range(an):
        _, i = _dns_name(msg, i)
        t, _, _, ln = struct.unpack(">HHIH", msg[i:i + 10])
        i += 10
        rd = msg[i:i + ln]
        if t == 1 and ln == 4:
            out.append((t, str(ipa.IPv4Address(rd))))
        elif t == 28 and ln == 16:
            out.append((t, str(ipa.IPv6Address(rd))))
        elif t in (2, 5):
            out.append((t, _dns_name(msg, i)[0]))
        i += ln
    return flags & 0xF, out


def doh_cn(name: str, rtype: str = "A") -> dict[str, int | list]:
    """用国内 DoH 解析器查询，返回格式与 doh() 相同。"""
    out: dict = {"status": {}, "answer": [], "records": []}
    for resolver, url in CN_RESOLVERS:
        for attempt in range(2):
            try:
                rcode, recs = doh_wire(url, name, rtype)
                out["status"][resolver] = rcode
                out["answer"] += [d for _, d in recs]
                out["records"] += recs
                break
            except Exception:
                out["status"][resolver] = None
                time.sleep(1 + attempt)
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
    只看跳转目标，不校验证书（品牌保护域名的证书常常对不上）。同一次运行里同一个主机只访问一次。"""
    if host in _redirect_memo:
        return _redirect_memo[host]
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
    out = _redirect_memo[host] = final if final and final != host else None
    return out


def edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]
