#!/usr/bin/env python3
"""刷新 data/asn/ 下的 ASN 前缀缓存，以及 data/ip/ 下服务官方公布的 IP 列表。

ASN 数据源：ipverse/as-ip-blocks（每日根据 BGP / RIR 数据更新的聚合前缀）。
官方 IP 列表：见 OFFICIAL_LISTS（如 Google 的 goog.json 减去 cloud.json）。
用法：python3 scripts/update_asn.py            # 刷新所有服务源文件里引用到的 ASN 和官方 IP 列表
      python3 scripts/update_asn.py 2906 8403  # 只刷新指定 ASN
"""
from __future__ import annotations

import ipaddress
import json
import sys
import urllib.request

from sources import github_auth
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASN_DIR = ROOT / "data" / "asn"
IP_DIR = ROOT / "data" / "ip"
SERVICES_DIR = ROOT / "data" / "services"
URL = "https://raw.githubusercontent.com/ipverse/as-ip-blocks/master/as/{asn}/aggregated.json"


def referenced(kind: str) -> list[str]:
    out: set[str] = set()
    for f in SERVICES_DIR.glob("*.txt"):
        for line in f.read_text(encoding="utf-8").splitlines():
            line = line.split("#", 1)[0].strip()
            if line.lower().startswith(kind + ","):
                out.add(line.split(",", 1)[1].strip())
    return sorted(out)


def referenced_asns() -> list[int]:
    return sorted(int(a.upper().removeprefix("AS")) for a in referenced("asn"))


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "proxy-rules-updater (+https://github.com/hoshinoshion/proxy-rules)", **github_auth(url)})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch(asn: int) -> dict:
    return fetch_json(URL.format(asn=asn))


def write(asn: int, data: dict) -> int:
    meta = data.get("metadata", {})
    prefixes = data.get("prefixes", {})
    nets = [ipaddress.ip_network(p) for p in prefixes.get("ipv4", []) + prefixes.get("ipv6", [])]
    v4 = list(ipaddress.collapse_addresses(n for n in nets if n.version == 4))
    v6 = list(ipaddress.collapse_addresses(n for n in nets if n.version == 6))
    if not v4 and not v6:
        raise SystemExit(f"AS{asn}: 数据源返回 0 个前缀，拒绝覆盖缓存（若确属下线，请手动从源文件移除）")
    lines = [
        f"# AS{asn} {meta.get('handle', '')} - {meta.get('description', '')}".rstrip(" -"),
        "# 由 scripts/update_asn.py 自动生成，请勿手动编辑",
        *[str(n) for n in v4],
        *[str(n) for n in v6],
    ]
    (ASN_DIR / f"AS{asn}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(v4) + len(v6)


# ---------------------------------------------------------------------------
# 服务官方公布的 IP 列表（源文件里写 ip-list,<名>）
# ---------------------------------------------------------------------------

def google_prefixes(data: dict) -> list:
    return [ipaddress.ip_network(p.get("ipv4Prefix") or p.get("ipv6Prefix")) for p in data.get("prefixes", [])
            if p.get("ipv4Prefix") or p.get("ipv6Prefix")]


def subtract(nets: list, minus: list) -> list:
    """nets 覆盖的地址减去 minus 覆盖的地址，返回聚合后的网段。"""
    out = []
    merged = [x for v in (4, 6) for x in ipaddress.collapse_addresses(n for n in nets if n.version == v)]
    for n in merged:
        parts = [n]
        for m in minus:
            if m.version != n.version:
                continue
            nxt = []
            for p in parts:
                if p.subnet_of(m):
                    continue
                if m.subnet_of(p):
                    nxt.extend(p.address_exclude(m))
                else:
                    nxt.append(p)
            parts = nxt
        out.extend(parts)
    return out


def google() -> tuple[str, list]:
    """Google 自有服务的 IP 段：goog.json（Google 所有对外 IP）减去 cloud.json（Google Cloud 客户的 IP）。
    这是 Google 官方给出的算法：https://support.google.com/a/answer/10026322"""
    goog = fetch_json("https://www.gstatic.com/ipranges/goog.json")
    cloud = fetch_json("https://www.gstatic.com/ipranges/cloud.json")
    v4 = [n for n in google_prefixes(goog) if n.version == 4]
    v6 = [n for n in google_prefixes(goog) if n.version == 6]
    minus = google_prefixes(cloud)
    nets = (list(ipaddress.collapse_addresses(subtract(v4, minus)))
            + list(ipaddress.collapse_addresses(subtract(v6, minus))))
    return f"Google 自有服务 IP 段 = goog.json − cloud.json（goog.json syncToken {goog.get('syncToken', '?')}）", nets


GITHUB_META_KEYS = ("web", "api", "git", "pages", "packages", "copilot")
GITHUB_EXCLUDE = [ipaddress.ip_network("13.107.0.0/16")]


def github() -> tuple[str, list]:
    """GitHub 官方 meta 接口公布的服务 IP：只取用户会连接的 web / api / git / pages / packages / copilot。
    不取 actions（GitHub 托管 Runner 用的 Azure 大段地址，是出站 IP）、hooks / importer / dependabot（GitHub 主动外连用的 IP）。
    https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-githubs-ip-addresses"""
    meta = fetch_json("https://api.github.com/meta")
    nets = [ipaddress.ip_network(p, strict=False) for k in GITHUB_META_KEYS for p in meta.get(k, [])]
    # 13.107.0.0/16 是微软全球边缘网络的共用任播地址（copilot 里列了 13.107.5.93），多个微软服务共用，不收
    nets = [n for n in nets if not any(n.version == x.version and n.subnet_of(x) for x in GITHUB_EXCLUDE)]
    nets = (list(ipaddress.collapse_addresses(n for n in nets if n.version == 4))
            + list(ipaddress.collapse_addresses(n for n in nets if n.version == 6)))
    return f"GitHub 官方 meta 接口（api.github.com/meta）的 {' / '.join(GITHUB_META_KEYS)} 网段", nets


M365_AREAS = ("Exchange", "Skype", "SharePoint")
# 微软全球边缘网络（Azure Front Door）的共用任播地址：必应、Copilot 等多个微软服务也在用，不收
M365_EXCLUDE = [ipaddress.ip_network(n) for n in ("13.107.0.0/16", "150.171.0.0/16")]


def microsoft_365() -> tuple[str, list]:
    """Microsoft 365 官方端点接口里 Exchange Online（Outlook）、Teams、SharePoint / OneDrive 商业版的 IP 段。
    https://learn.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-ip-web-service
    不取：只给邮件服务器之间投递用的 Exchange Online Protection（*.protection.outlook.com，端口 25 等）；
    「Common」一项（Entra ID 登录等全微软共用的地址）；单个 IP（/32、/128，多为共用任播地址）；
    13.107.0.0/16、150.171.0.0/16（微软全球边缘网络的共用任播段）。"""
    data = fetch_json("https://endpoints.office.com/endpoints/worldwide?clientrequestid=b10c5ed1-bad1-445f-b386-b919946339a7")
    nets = []
    for e in data:
        if e.get("serviceArea") not in M365_AREAS or not e.get("ips"):
            continue
        urls = e.get("urls", [])
        if urls and all(u.endswith("protection.outlook.com") for u in urls):
            continue
        for p in e["ips"]:
            n = ipaddress.ip_network(p, strict=False)
            if n.prefixlen == n.max_prefixlen:
                continue
            if any(n.version == x.version and n.overlaps(x) for x in M365_EXCLUDE):
                continue
            nets.append(n)
    nets = (list(ipaddress.collapse_addresses(n for n in nets if n.version == 4))
            + list(ipaddress.collapse_addresses(n for n in nets if n.version == 6)))
    return "Microsoft 365 官方端点接口（endpoints.office.com）的 Exchange / Teams / SharePoint 网段", nets


OFFICIAL_LISTS = {"google": google, "github": github, "microsoft-365": microsoft_365}


def write_list(name: str) -> int:
    if name not in OFFICIAL_LISTS:
        raise SystemExit(f"不认识的官方 IP 列表 {name!r}，可用：{', '.join(OFFICIAL_LISTS)}")
    title, nets = OFFICIAL_LISTS[name]()
    if not nets:
        raise SystemExit(f"{name}: 数据源返回 0 个网段，拒绝覆盖缓存")
    v4 = [n for n in nets if n.version == 4]
    v6 = [n for n in nets if n.version == 6]
    lines = [f"# {title}", "# 由 scripts/update_asn.py 自动生成，请勿手动编辑", *map(str, v4), *map(str, v6)]
    IP_DIR.mkdir(parents=True, exist_ok=True)
    (IP_DIR / f"{name}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(nets)


def main() -> None:
    ASN_DIR.mkdir(parents=True, exist_ok=True)
    asns = [int(a.upper().removeprefix("AS")) for a in sys.argv[1:]] or referenced_asns()
    for asn in asns:
        print(f"AS{asn}: {write(asn, fetch(asn))} 个前缀")
    if len(sys.argv) == 1:
        for name in referenced("ip-list"):
            print(f"官方 IP 列表 {name}: {write_list(name)} 个网段")


if __name__ == "__main__":
    main()
