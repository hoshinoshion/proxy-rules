#!/usr/bin/env python3
"""刷新 data/asn/ 下的 ASN 前缀缓存。

数据源：ipverse/as-ip-blocks（每日根据 BGP / RIR 数据更新的聚合前缀）。
用法：python3 scripts/update_asn.py            # 刷新所有服务源文件里引用到的 ASN
      python3 scripts/update_asn.py 2906 8403  # 只刷新指定 ASN
"""
from __future__ import annotations

import ipaddress
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASN_DIR = ROOT / "data" / "asn"
SERVICES_DIR = ROOT / "data" / "services"
URL = "https://raw.githubusercontent.com/ipverse/as-ip-blocks/master/as/{asn}/aggregated.json"


def referenced_asns() -> list[int]:
    asns: set[int] = set()
    for f in SERVICES_DIR.glob("*.txt"):
        for line in f.read_text(encoding="utf-8").splitlines():
            line = line.split("#", 1)[0].strip()
            if line.lower().startswith("asn,"):
                asns.add(int(line.split(",", 1)[1].strip().upper().removeprefix("AS")))
    return sorted(asns)


def fetch(asn: int) -> dict:
    with urllib.request.urlopen(URL.format(asn=asn), timeout=30) as r:
        return json.load(r)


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


def main() -> None:
    ASN_DIR.mkdir(parents=True, exist_ok=True)
    asns = [int(a.upper().removeprefix("AS")) for a in sys.argv[1:]] or referenced_asns()
    for asn in asns:
        print(f"AS{asn}: {write(asn, fetch(asn))} 个前缀")


if __name__ == "__main__":
    main()
