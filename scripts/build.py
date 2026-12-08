#!/usr/bin/env python3
"""把 data/services/*.txt 编译成各代理工具的规则文件，输出到 rules/。

用法：python3 scripts/build.py          # 生成
      python3 scripts/build.py --check  # 只校验源文件并确认 rules/ 已是最新（CI 用）

只依赖 Python 3.9+ 标准库。新增工具：写一个 render_xxx() 并登记到 TARGETS。
"""
from __future__ import annotations

import ipaddress
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERVICES_DIR = ROOT / "data" / "services"
ASN_DIR = ROOT / "data" / "asn"
OUT_DIR = ROOT / "rules"
REPO = "https://github.com/hoshinoshion/proxy-rules"

TYPES = ("domain", "suffix", "keyword", "ip-cidr", "asn", "process")


@dataclass
class Service:
    name: str          # 文件名（小写）
    title: str         # 显示名，取源文件第一行注释
    domain: list[str] = field(default_factory=list)
    suffix: list[str] = field(default_factory=list)
    keyword: list[str] = field(default_factory=list)
    ip4: list[str] = field(default_factory=list)
    ip6: list[str] = field(default_factory=list)
    asn: list[int] = field(default_factory=list)
    process: list[str] = field(default_factory=list)


class SourceError(Exception):
    pass


def load_asn(asn: int) -> list[ipaddress._BaseNetwork]:
    f = ASN_DIR / f"AS{asn}.txt"
    if not f.exists():
        raise SourceError(f"缺少 {f.relative_to(ROOT)}，请先运行 scripts/update_asn.py")
    return [ipaddress.ip_network(l.strip()) for l in f.read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")]


def parse(path: Path) -> Service:
    lines = path.read_text(encoding="utf-8").splitlines()
    title = lines[0].lstrip("# ").strip() if lines and lines[0].startswith("#") else path.stem
    svc = Service(name=path.stem, title=title)
    seen: set[tuple[str, str]] = set()
    nets: list[ipaddress._BaseNetwork] = []
    errors: list[str] = []
    for no, raw in enumerate(lines, 1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        where = f"{path.relative_to(ROOT)}:{no}"
        if "," not in line:
            errors.append(f"{where}: 缺少逗号：{raw!r}")
            continue
        kind, value = (s.strip() for s in line.split(",", 1))
        kind = kind.lower()
        if kind not in TYPES:
            errors.append(f"{where}: 未知类型 {kind!r}，可用：{', '.join(TYPES)}")
            continue
        if kind in ("domain", "suffix", "keyword"):
            value = value.lower().strip(".")
        if (kind, value) in seen:
            errors.append(f"{where}: 重复条目 {kind},{value}")
            continue
        seen.add((kind, value))
        try:
            if kind == "ip-cidr":
                nets.append(ipaddress.ip_network(value))
            elif kind == "asn":
                n = int(value.upper().removeprefix("AS"))
                svc.asn.append(n)
                nets.extend(load_asn(n))
            else:
                getattr(svc, kind).append(value)
        except (ValueError, SourceError) as e:
            errors.append(f"{where}: {e}")

    # 被后缀覆盖的条目属于冗余，报错提醒清理
    for kind in ("domain", "suffix"):
        for d in getattr(svc, kind):
            for s in svc.suffix:
                if d != s and d.endswith("." + s):
                    errors.append(f"{path.relative_to(ROOT)}: {kind},{d} 已被 suffix,{s} 覆盖")
    if errors:
        raise SourceError("\n".join(errors))

    svc.ip4 = [str(n) for n in ipaddress.collapse_addresses(n for n in nets if n.version == 4)]
    svc.ip6 = [str(n) for n in ipaddress.collapse_addresses(n for n in nets if n.version == 6)]
    return svc


def header(svc: Service, comment: str, counts: dict[str, int]) -> list[str]:
    out = [f"{comment} NAME: {svc.title}", f"{comment} REPO: {REPO}"]
    if svc.asn:
        out.append(f"{comment} ASN: " + ", ".join(f"AS{a}" for a in svc.asn))
    out += [f"{comment} {k}: {v}" for k, v in counts.items() if v]
    out.append(f"{comment} TOTAL: {sum(counts.values())}")
    return out


# ---------- mihomo ----------

def mihomo_classical(svc: Service) -> list[str]:
    return ([f"DOMAIN,{d}" for d in svc.domain]
            + [f"DOMAIN-SUFFIX,{d}" for d in svc.suffix]
            + [f"DOMAIN-KEYWORD,{d}" for d in svc.keyword]
            + [f"IP-CIDR,{n},no-resolve" for n in svc.ip4]
            + [f"IP-CIDR6,{n},no-resolve" for n in svc.ip6]
            + [f"PROCESS-NAME,{p}" for p in svc.process])


def render_mihomo(svc: Service) -> dict[str, str]:
    files: dict[str, str] = {}
    rules = mihomo_classical(svc)
    counts = {k: sum(r.startswith(k + ",") for r in rules)
              for k in ("DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "IP-CIDR", "IP-CIDR6", "PROCESS-NAME")}
    files[f"mihomo/classical/{svc.name}.yaml"] = "\n".join(
        header(svc, "#", counts) + ["payload:"] + [f"  - {r}" for r in rules]) + "\n"

    # behavior: domain 不支持关键词，会丢失 DOMAIN-KEYWORD，所以只在 classical 中提供
    domains = svc.domain + [f"+.{d}" for d in svc.suffix]
    if domains:
        files[f"mihomo/domain/{svc.name}.txt"] = "\n".join(
            header(svc, "#", {"DOMAIN": len(svc.domain), "DOMAIN-SUFFIX": len(svc.suffix)}) + domains) + "\n"
    ips = svc.ip4 + svc.ip6
    if ips:
        files[f"mihomo/ipcidr/{svc.name}.txt"] = "\n".join(
            header(svc, "#", {"IP-CIDR": len(svc.ip4), "IP-CIDR6": len(svc.ip6)}) + ips) + "\n"
    return files


# ---------- Surge ----------

def render_surge(svc: Service) -> dict[str, str]:
    files: dict[str, str] = {}
    rules = ([f"DOMAIN,{d}" for d in svc.domain]
             + [f"DOMAIN-SUFFIX,{d}" for d in svc.suffix]
             + [f"DOMAIN-KEYWORD,{d}" for d in svc.keyword]
             + [f"IP-CIDR,{n},no-resolve" for n in svc.ip4]
             + [f"IP-CIDR6,{n},no-resolve" for n in svc.ip6]
             + [f"PROCESS-NAME,{p}" for p in svc.process])
    counts = {k: sum(r.startswith(k + ",") for r in rules)
              for k in ("DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "IP-CIDR", "IP-CIDR6", "PROCESS-NAME")}
    files[f"surge/ruleset/{svc.name}.list"] = "\n".join(header(svc, "#", counts) + rules) + "\n"

    # DOMAIN-SET：大列表匹配更快；同样不含关键词 / IP / 进程
    domains = svc.domain + [f".{d}" for d in svc.suffix]
    if domains:
        files[f"surge/domainset/{svc.name}.txt"] = "\n".join(
            header(svc, "#", {"DOMAIN": len(svc.domain), "DOMAIN-SUFFIX": len(svc.suffix)}) + domains) + "\n"
    return files


TARGETS = [render_mihomo, render_surge]


def main() -> int:
    check = "--check" in sys.argv[1:]
    try:
        services = [parse(p) for p in sorted(SERVICES_DIR.glob("*.txt"))]
    except SourceError as e:
        print(e, file=sys.stderr)
        return 1

    wanted: dict[Path, str] = {}
    for svc in services:
        for render in TARGETS:
            for rel, text in render(svc).items():
                wanted[OUT_DIR / rel] = text

    existing = {p for p in OUT_DIR.rglob("*") if p.is_file()} if OUT_DIR.exists() else set()
    stale = sorted(p for p in existing if p not in wanted)
    changed = sorted(p for p, t in wanted.items()
                     if not p.exists() or p.read_text(encoding="utf-8") != t)

    if check:
        for p in changed + stale:
            print(f"过期：{p.relative_to(ROOT)}", file=sys.stderr)
        if changed or stale:
            print("rules/ 与源文件不一致，请运行 python3 scripts/build.py", file=sys.stderr)
            return 1
        print(f"OK：{len(services)} 个服务，{len(wanted)} 个规则文件均为最新")
        return 0

    for p in changed:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(wanted[p], encoding="utf-8")
    for p in stale:
        p.unlink()
    print(f"{len(services)} 个服务 → {len(wanted)} 个文件（更新 {len(changed)}，删除 {len(stale)}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
