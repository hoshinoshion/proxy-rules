#!/usr/bin/env python3
"""把 data/services/*.txt 编译成各代理工具的规则文件与说明文档，输出到 rules/。

用法：python3 scripts/build.py          # 生成
      python3 scripts/build.py --check  # 只校验源文件并确认 rules/ 已是最新（CI 用）

只依赖 Python 3.9+ 标准库。新增工具：写一个 Target 子类并登记到 TARGETS。
"""
from __future__ import annotations

import datetime
import ipaddress
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERVICES_DIR = ROOT / "data" / "services"
ASN_DIR = ROOT / "data" / "asn"
IP_DIR = ROOT / "data" / "ip"
REGION_DIR = ROOT / "data" / "region"
OUT_DIR = ROOT / "rules"
REPO = "https://github.com/hoshinoshion/proxy-rules"
RAW = "https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules"
CDN = "https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules"

RULE_TYPES = ("domain", "suffix", "keyword", "ip-cidr", "asn", "ip-list", "domain-list", "process", "include")
META_KEYS = ("name", "group", "category", "desc", "summary", "url", "policy", "explored", "mrs", "note", "source")
CATEGORY_ORDER = ["广告", "流媒体", "直播", "音乐", "社交", "AI", "游戏", "网盘", "下载", "新闻", "金融", "通信", "网络工具", "地区", "其他"]

GENERATED = "<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->"


class SourceError(Exception):
    pass


@dataclass
class Service:
    id: str
    name: str = ""
    group: str = ""    # 配置示例和网站生成的配置里默认的策略组名，用英文；@name 本身是英文时不用写
    category: str = "其他"
    desc: str = ""
    summary: str = ""  # 总览页用的简短说明，不写时用 desc
    url: str = ""
    policy: str = ""   # 配置示例里的策略，不写时用策略组名（见 target）
    # @mrs: yes：mihomo 额外提供 mrs 二进制格式（<规则>_domain.mrs，有 IP 时还有 <规则>_ipcidr.mrs）。
    # 只给条目上千的规则手动加，不按数量自动增减，免得链接随条目数变化而失效
    mrs: str = ""
    explored: str = ""  # 最近一次人工探索（新增规则或重新探索来源 / 域名）的日期，YYYY-MM-DD，北京时间
    notes: list[str] = field(default_factory=list)
    sources: list[str] = field(default_factory=list)
    includes: list[str] = field(default_factory=list)
    included_by: list[str] = field(default_factory=list)
    domain: list[str] = field(default_factory=list)
    suffix: list[str] = field(default_factory=list)
    keyword: list[str] = field(default_factory=list)
    nets: list = field(default_factory=list)
    asn: list[int] = field(default_factory=list)
    ip_lists: list[str] = field(default_factory=list)  # 服务官方发布的 IP 列表（data/ip/<名>.txt）
    process: list[str] = field(default_factory=list)
    # 生成的大型域名列表（data/region/<名>.txt，scripts/update_region.py 生成）。含有它的规则只输出纯域名格式
    domain_lists: list[str] = field(default_factory=list)
    # 展开 include 并去重后的结果
    ip4: list[str] = field(default_factory=list)
    ip6: list[str] = field(default_factory=list)

    @property
    def target(self) -> str:
        """配置示例和网站生成的配置里默认的策略。"""
        return self.policy or self.group or self.name

    @property
    def has_ip(self) -> bool:
        return bool(self.ip4 or self.ip6)

    @property
    def large(self) -> bool:
        """十几万条的地区兜底规则：不输出 classical（逐条比对太慢），只输出 mihomo domain / mrs 和 Surge DOMAIN-SET。"""
        return bool(self.domain_lists)


def load_asn(asn: int) -> list:
    f = ASN_DIR / f"AS{asn}.txt"
    if not f.exists():
        raise SourceError(f"缺少 {f.relative_to(ROOT)}，请先运行 scripts/update_asn.py")
    return [ipaddress.ip_network(l.strip()) for l in f.read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")]


def load_ip_list(name: str) -> list:
    f = IP_DIR / f"{name}.txt"
    if not f.exists():
        raise SourceError(f"缺少 {f.relative_to(ROOT)}，请先运行 scripts/update_asn.py")
    nets = [ipaddress.ip_network(l.strip()) for l in f.read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")]
    if not nets:
        raise SourceError(f"{f.relative_to(ROOT)} 是空的，请先运行 scripts/update_asn.py")
    return nets


def load_domain_list(name: str) -> tuple[list[str], list[str]]:
    """data/region/<名>.txt：每行一个域名，`+.` 开头为后缀。返回 (完整域名, 后缀)。"""
    f = REGION_DIR / f"{name}.txt"
    if not f.exists():
        raise SourceError(f"缺少 {f.relative_to(ROOT)}，请先运行 scripts/update_region.py")
    domain, suffix = [], []
    for line in f.read_text(encoding="utf-8").splitlines():
        line = line.strip().lower()
        if line and not line.startswith("#"):
            (suffix.append(line[2:]) if line.startswith("+.") else domain.append(line))
    if not domain and not suffix:
        raise SourceError(f"{f.relative_to(ROOT)} 是空的，请先运行 scripts/update_region.py")
    return domain, suffix


def covered(d: str, suffixes: set[str]) -> str | None:
    """d 被 suffixes 里的哪条上级后缀覆盖（不含自身）。按上级域名逐级查集合，十几万条也很快。"""
    parts = d.split(".")
    return next((s for s in (".".join(parts[i:]) for i in range(1, len(parts))) if s in suffixes), None)


def parse(path: Path) -> Service:
    svc = Service(id=path.stem)
    rel = path.relative_to(ROOT)
    seen: set[tuple[str, str]] = set()
    errors: list[str] = []
    for no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        where = f"{rel}:{no}"
        stripped = raw.strip()
        if stripped.startswith("@"):
            key, _, value = stripped[1:].partition(":")
            key, value = key.strip().lower(), value.strip()
            if key not in META_KEYS:
                errors.append(f"{where}: 未知元数据 @{key}，可用：{', '.join('@' + k for k in META_KEYS)}")
            elif key == "note":
                svc.notes.append(value)
            elif key == "source":
                svc.sources.append(value)
            else:
                setattr(svc, key, value)
            continue
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        if "," not in line:
            errors.append(f"{where}: 缺少逗号：{raw!r}")
            continue
        kind, value = (s.strip() for s in line.split(",", 1))
        kind = kind.lower()
        if kind not in RULE_TYPES:
            errors.append(f"{where}: 未知类型 {kind!r}，可用：{', '.join(RULE_TYPES)}")
            continue
        if kind in ("domain", "suffix", "keyword", "include", "ip-list", "domain-list"):
            value = value.lower().strip(".")
        if (kind, value) in seen:
            errors.append(f"{where}: 重复条目 {kind},{value}")
            continue
        seen.add((kind, value))
        try:
            if kind == "domain-list":
                svc.domain_lists.append(value)
            elif kind == "ip-cidr":
                svc.nets.append(ipaddress.ip_network(value))
            elif kind == "asn":
                svc.asn.append(int(value.upper().removeprefix("AS")))
            elif kind == "ip-list":
                svc.ip_lists.append(value)
            elif kind == "include":
                svc.includes.append(value)
            else:
                getattr(svc, kind).append(value)
        except ValueError as e:
            errors.append(f"{where}: {e}")
    if not svc.name:
        errors.append(f"{rel}: 缺少 @name")
    if not svc.policy and (not svc.target.isascii() or "," in svc.target):
        errors.append(f"{rel}: 策略组名要用英文、不含逗号，@name 不是英文时请写 @group（如 @group: Bilibili）")
    if svc.mrs not in ("", "yes"):
        errors.append(f"{rel}: @mrs 只能写 yes，现在是 {svc.mrs!r}")
    elif svc.mrs and svc.domain_lists:
        errors.append(f"{rel}: 含 domain-list 的大型规则本来就提供 mrs，不用写 @mrs")
    if not svc.explored:
        errors.append(f"{rel}: 缺少 @explored（最近一次探索该规则的日期，如 @explored: 2026-12-11）")
    else:
        try:
            day = datetime.date.fromisoformat(svc.explored)
        except ValueError:
            day = None
        if day is None or len(svc.explored) != 10:
            errors.append(f"{rel}: @explored 要写成 YYYY-MM-DD，现在是 {svc.explored!r}")
        elif day > datetime.date.today() + datetime.timedelta(days=1):  # 留一天给时区差
            errors.append(f"{rel}: @explored {svc.explored} 是未来的日期")
    own_suffix = set(svc.suffix)
    for kind in ("domain", "suffix"):
        for d in getattr(svc, kind):
            if s := covered(d, own_suffix):
                errors.append(f"{rel}: {kind},{d} 已被 suffix,{s} 覆盖")
    if errors:
        raise SourceError("\n".join(errors))
    return svc


def resolve(services: dict[str, Service]) -> None:
    """展开 include（可递归），合并去重，算出最终 IP 段。"""
    def expand(sid: str, stack: tuple[str, ...]) -> tuple[list, list, list, list, list, list, list]:
        if sid in stack:
            raise SourceError("include 循环：" + " → ".join(stack + (sid,)))
        if sid not in services:
            raise SourceError(f"{stack[-1]} include 了不存在的服务 {sid}")
        s = services[sid]
        dom, suf, kw, nets, asn, proc, ipl = (list(s.domain), list(s.suffix), list(s.keyword),
                                              list(s.nets), list(s.asn), list(s.process), list(s.ip_lists))
        if s.includes and s.domain_lists:
            raise SourceError(f"{sid}：domain-list 规则不能再 include 其他规则")
        for name in s.domain_lists:
            d, x = load_domain_list(name)
            dom += d
            suf += x
        for child in s.includes:
            c = expand(child, stack + (sid,))
            for acc, extra in zip((dom, suf, kw, nets, asn, proc, ipl), c):
                acc.extend(x for x in extra if x not in acc)
        return dom, suf, kw, nets, asn, proc, ipl

    for sid, s in services.items():
        dom, suf, kw, nets, asn, proc, ipl = expand(sid, ())
        suf = list(dict.fromkeys(suf))
        sufset = set(suf)
        s.suffix = [d for d in suf if not covered(d, sufset)]
        sufset = set(s.suffix)
        s.domain = [d for d in dict.fromkeys(dom) if d not in sufset and not covered(d, sufset)]
        s.keyword, s.process, s.asn, s.ip_lists = kw, proc, asn, ipl
        for a in asn:
            nets = nets + load_asn(a)
        for name in ipl:
            nets = nets + load_ip_list(name)
        s.ip4 = [str(n) for n in ipaddress.collapse_addresses(n for n in nets if n.version == 4)]
        s.ip6 = [str(n) for n in ipaddress.collapse_addresses(n for n in nets if n.version == 6)]
        for child in s.includes:
            services[child].included_by.append(sid)


def classical_rules(svc: Service) -> list[str]:
    return ([f"DOMAIN,{d}" for d in svc.domain]
            + [f"DOMAIN-SUFFIX,{d}" for d in svc.suffix]
            + [f"DOMAIN-KEYWORD,{d}" for d in svc.keyword]
            + [f"IP-CIDR,{n},no-resolve" for n in svc.ip4]
            + [f"IP-CIDR6,{n},no-resolve" for n in svc.ip6]
            + [f"PROCESS-NAME,{p}" for p in svc.process])


def counts(svc: Service) -> dict[str, int]:
    return {"DOMAIN": len(svc.domain), "DOMAIN-SUFFIX": len(svc.suffix), "DOMAIN-KEYWORD": len(svc.keyword),
            "IP-CIDR": len(svc.ip4), "IP-CIDR6": len(svc.ip6), "PROCESS-NAME": len(svc.process)}


def header(svc: Service, c: dict[str, int]) -> list[str]:
    out = [f"# NAME: {svc.name}", f"# REPO: {REPO}"]
    if svc.includes:
        out.append("# INCLUDES: " + ", ".join(svc.includes))
    if svc.asn:
        out.append("# ASN: " + ", ".join(f"AS{a}" for a in svc.asn))
    if svc.ip_lists:
        out.append("# IP-LIST: " + ", ".join(f"data/ip/{n}.txt" for n in svc.ip_lists))
    out += [f"# {k}: {v}" for k, v in c.items() if v]
    out.append(f"# TOTAL: {sum(c.values())}")
    return out


def md_table(rows: list[list[str]]) -> list[str]:
    out = ["| " + " | ".join(rows[0]) + " |", "|" + " --- |" * len(rows[0])]
    return out + ["| " + " | ".join(r) + " |" for r in rows[1:]]


def by_category(services: list[Service]) -> list[tuple[str, list[Service]]]:
    cats = sorted({s.category for s in services},
                  key=lambda c: (CATEGORY_ORDER.index(c) if c in CATEGORY_ORDER else len(CATEGORY_ORDER), c))
    return [(c, sorted((s for s in services if s.category == c), key=lambda s: (len(s.includes) < 2, s.name.lower()))) for c in cats]


# ---------------------------------------------------------------------------
# 工具输出
# ---------------------------------------------------------------------------

@dataclass
class RuleFile:
    filename: str
    kind: str      # 显示用：类型说明
    count: int
    text: str | None  # None：不由本脚本生成（mihomo 的 .mrs 由 scripts/mrs.py 调用 mihomo 转换）


# 不由本脚本生成、但属于规则输出的文件（.mrs），生成时不当作过期文件删除
EXTERNAL: set[Path] = set()


def is_collection(s: "Service") -> bool:
    """合集：包含多个规则，或 @desc 自称合集（如只包含 GitHub Copilot 的 GitHub 合集）。"""
    return len(s.includes) > 1 or (bool(s.includes) and "合集" in s.desc)


class Target:
    id = ""
    name = ""
    intro: list[str] = []

    def files(self, svc: Service) -> list[RuleFile]:
        raise NotImplementedError

    def usage(self, svc: Service, files: list[RuleFile]) -> list[str]:
        raise NotImplementedError

    def link(self, svc: Service, f: RuleFile, base: str = RAW) -> str:
        return f"{base}/{self.id}/{svc.id}/{f.filename}"

    def render(self, services: list[Service]) -> dict[str, str]:
        out: dict[str, str] = {}
        built = {s.id: self.files(s) for s in services}
        for s in services:
            for f in built[s.id]:
                if f.text is None:
                    EXTERNAL.add(OUT_DIR / self.id / s.id / f.filename)
                else:
                    out[f"{self.id}/{s.id}/{f.filename}"] = f.text
            out[f"{self.id}/{s.id}/README.md"] = self.service_md(s, built[s.id], {x.id: x for x in services})
        out[f"{self.id}/README.md"] = self.index_md(services, built)
        return out

    def index_md(self, services: list[Service], built: dict[str, list[RuleFile]]) -> str:
        lines = [GENERATED, "", f"# {self.name} 规则", "", *self.intro, "",
                 f"共 {len(services)} 个规则。点击名称进入规则目录查看说明、订阅链接和配置示例。", ""]
        for cat, items in by_category(services):
            lines += [f"## {cat}", ""]
            rows = [["名称", "说明", "规则数", "探索时间", "文件"]]
            for s in items:
                name = f"[{s.name}](./{s.id}/)"
                if is_collection(s):
                    name += "（合集）"
                files = " · ".join(f"[{f.filename}](./{s.id}/{f.filename})" for f in built[s.id])
                rows.append([name, s.summary or s.desc, str(sum(counts(s).values())), s.explored, files])
            lines += md_table(rows) + [""]
        lines += ["## 说明", "",
                  "- 规则从上到下匹配，先匹配先生效：局域网规则（直连）放在最前面，其次是广告规则；标注「合集」的规则包含其细分规则的全部内容，"
                  "所有产品走同一策略时只写合集，想让某个产品走别的策略就把细分规则写在合集之前。"
                  "Apple、Microsoft 合集建议设为 `DIRECT` 放在最后，xAI 要写在 X（Twitter）之前，"
                  "详见[根目录 README「合集与细分规则」](../../README.md#合集与细分规则)。",
                  "- 「地区」分类的国内域名 `cn`、海外域名 `intl` 是十几万条的兜底规则，写在所有服务规则之后、"
                  "`GEOIP,CN` 和最终规则之前，`intl` 写在 `cn` 之前；它们只提供纯域名格式，详见各自的说明。",
                  "- 所有 IP 规则都带 `no-resolve`，不会为了匹配 IP 而触发 DNS 解析。",
                  "- 「数据来源」里的「官方网页版」是每周审计会读取的网页，审计从网页及其脚本里找出引用的新域名。",
                  "- 「探索时间」是最近一次人工探索该规则（新增，或重新查找数据源与域名）的日期，不含每周自动审计的改动；时间久了可以考虑重新探索。",
                  "- 每个规则的说明里都有 GitHub 和 jsDelivr 两种订阅链接；国内网络访问 `raw.githubusercontent.com` 不稳定时用 jsDelivr（有缓存，规则更新后要晚一些才能拿到）。",
                  "- 规则源文件在 [`data/services/`](../../data/services/)，每周一自动审计（多来源对比、归属验证、DNS 存活检查）并刷新 ASN 对应的 IP 段和服务官方公布的 IP 列表，变更经人工审核后合并。", ""]
        return "\n".join(lines)

    @staticmethod
    def closure(s: Service, all_: dict[str, Service], attr: str) -> list[str]:
        """沿 includes / included_by 递归展开，按就近顺序去重（如 Meta 也会列出经 Facebook 间接包含的 Messenger）。"""
        out: list[str] = []
        todo = list(getattr(s, attr))
        while todo:
            i = todo.pop(0)
            if i not in out:
                out.append(i)
                todo += getattr(all_[i], attr)
        return out

    def service_md(self, s: Service, files: list[RuleFile], all_: dict[str, Service]) -> str:
        c = counts(s)
        lines = [GENERATED, "", f"# {s.name}", ""]
        if s.desc:
            lines += [s.desc, ""]
        meta = [["项目", "内容"], ["分类", s.category]]
        if s.url:
            meta.append(["官网", s.url])
        meta.append(["探索时间", s.explored])
        includes = self.closure(s, all_, "includes")
        included_by = self.closure(s, all_, "included_by")
        if includes:
            meta.append(["包含", "、".join(f"[{all_[i].name}](../{i}/)" for i in includes)])
        if included_by:
            meta.append(["被包含于", "、".join(f"[{all_[i].name}](../{i}/)" for i in included_by)])
        if s.policy:
            meta.append(["建议策略", f"`{s.policy}`"])
        if s.asn:
            meta.append(["ASN", "、".join(f"AS{a}" for a in s.asn)])
        if s.ip_lists:
            meta.append(["官方 IP 列表", "、".join(f"[`data/ip/{n}.txt`](../../../data/ip/{n}.txt)" for n in s.ip_lists)])
        meta.append(["源文件", f"[`data/services/{s.id}.txt`](../../../data/services/{s.id}.txt)"])
        if s.domain_lists:
            meta.append(["域名列表", "、".join(f"[`data/region/{n}.txt`](../../../data/region/{n}.txt)" for n in s.domain_lists)
                         + "（每周从上游同步生成）"])
        lines += md_table(meta) + [""]

        lines += ["## 规则统计", ""]
        lines += md_table([["类型", "数量"]] + [[k, str(v)] for k, v in c.items() if v]
                          + [["**合计**", f"**{sum(c.values())}**"]]) + [""]

        lines += ["## 文件", ""]
        rows = [["文件", "类型", "条数", "订阅链接"]]
        for f in files:
            rows.append([f"[{f.filename}](./{f.filename})", f.kind, str(f.count),
                         f"[GitHub]({self.link(s, f)}) · [jsDelivr]({self.link(s, f, CDN)})"])
        lines += md_table(rows) + [""]

        lines += ["## 使用", "", *self.usage(s, files), ""]
        tips = []
        if not s.policy:
            tips.append(f"示例里的 `{s.target}` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。")
        if includes:
            tips.append("本规则包含上表「包含」里所有规则的全部内容，所有产品走同一策略时不用再添加它们；想让某个产品走别的策略，把它的细分规则写在本规则之前。")
        if included_by:
            names = " 或 ".join(all_[i].name for i in included_by)
            fixed = [all_[i] for i in included_by if all_[i].policy and all_[i].policy != s.policy]
            if fixed:
                # 合集有固定策略（如 Apple 合集 DIRECT），本规则要走别的策略就必须写在它前面
                tips.append("、".join(f"{p.name} 规则建议设为 `{p.policy}`" for p in fixed)
                            + f"，本规则要走别的策略时，必须写在 {names} 之前，否则会被它先匹配。")
            else:
                tips.append(f"已使用 {names} 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 {names} 之前。")
        lines += [f"- {x}" for x in tips] + [""]
        if s.notes:
            lines += ["## 注意事项", "", *[f"- {n}" for n in s.notes], ""]
        if s.sources:
            lines += ["## 数据来源", "", *[f"- {x}" for x in s.sources], ""]
        return "\n".join(lines)


class Mihomo(Target):
    id = "mihomo"
    name = "mihomo (Clash Meta)"
    intro = [
        "每个规则目录下的文件如下，按需选择：",
        "",
        "| 文件 | rule-provider behavior | 内容 |",
        "| --- | --- | --- |",
        "| `<规则>.yaml` | `classical` | 全部规则类型（推荐，最完整） |",
        "| `<规则>_domain.txt` | `domain` | 仅域名，匹配最快，但不含关键词规则 |",
        "| `<规则>_ipcidr.txt` | `ipcidr` | 仅 IP 段，规则有 IP 时才提供 |",
        "| `<规则>.mrs` | `domain` | 仅域名的二进制格式，只有「地区」分类的大型规则提供（它们不提供 classical） |",
        "| `<规则>_domain.mrs`、`<规则>_ipcidr.mrs` | `domain`、`ipcidr` | 与对应 txt 内容相同的二进制格式，只有条目上千的规则提供 |",
    ]

    def files(self, s: Service) -> list[RuleFile]:
        c = counts(s)
        domains = s.domain + [f"+.{d}" for d in s.suffix]
        if s.large:
            text = "\n".join(header(s, {"DOMAIN": len(s.domain), "DOMAIN-SUFFIX": len(s.suffix)}) + domains) + "\n"
            return [RuleFile(f"{s.id}.mrs", "domain（mrs）", len(domains), None),
                    RuleFile(f"{s.id}_domain.txt", "domain", len(domains), text)]
        rules = classical_rules(s)
        out = [RuleFile(f"{s.id}.yaml", "classical", len(rules),
                        "\n".join(header(s, c) + ["payload:"] + [f"  - {r}" for r in rules]) + "\n")]
        if domains:
            out.append(RuleFile(f"{s.id}_domain.txt", "domain", len(domains), "\n".join(
                header(s, {"DOMAIN": len(s.domain), "DOMAIN-SUFFIX": len(s.suffix)}) + domains) + "\n"))
        if s.has_ip:
            ips = s.ip4 + s.ip6
            out.append(RuleFile(f"{s.id}_ipcidr.txt", "ipcidr", len(ips), "\n".join(
                header(s, {"IP-CIDR": len(s.ip4), "IP-CIDR6": len(s.ip6)}) + ips) + "\n"))
        if s.mrs:
            out += [RuleFile(f.filename.removesuffix(".txt") + ".mrs", f"{f.kind}（mrs）", f.count, None)
                    for f in out if f.kind in ("domain", "ipcidr")]
        return out

    def usage(self, s: Service, files: list[RuleFile]) -> list[str]:
        if s.large:
            mrs, txt = files
            return ["推荐用 mrs 二进制格式，体积小、加载快：", "", "```yaml", "rule-providers:",
                    f"  {s.id}:", "    type: http", "    behavior: domain", "    format: mrs",
                    f"    url: {self.link(s, mrs)}", f"    path: ./rules/{mrs.filename}", "    interval: 86400", "",
                    "rules:", f"  - RULE-SET,{s.id},{s.target}", "```", "",
                    f"也可以用文本格式（内容相同）：把 `format` 改成 `text`，链接和路径换成 `{txt.filename}`。"
                    "本规则不提供 classical 格式：classical 会逐条比对，十几万条会明显拖慢每个连接。"]
        f = files[0]
        out = ["推荐用 classical 规则集，一个文件包含全部规则：", "", "```yaml", "rule-providers:",
               f"  {s.id}:", "    type: http", "    behavior: classical", "    format: yaml",
               f"    url: {self.link(s, f)}", f"    path: ./rules/{f.filename}", "    interval: 86400", "",
               "rules:", f"  - RULE-SET,{s.id},{s.target}", "```"]
        split = [x for x in files if x.kind in ("domain", "ipcidr")]
        if split:
            lost = [n for n, v in (("关键词规则", s.keyword), ("进程规则", s.process)) if v]
            out += ["", "追求匹配性能时，可改用分开的 domain" + (" + ipcidr" if s.has_ip else "") + " 规则集"
                    + (f"（注意：会少掉{'和'.join(lost)}）" if lost else "") + "：",
                    "", "```yaml", "rule-providers:"]
            for x in split:
                out += [f"  {s.id}-{x.kind}:", "    type: http", f"    behavior: {x.kind}", "    format: text",
                        f"    url: {self.link(s, x)}", f"    path: ./rules/{x.filename}", "    interval: 86400"]
            out += ["", "rules:"]
            for x in split:
                out.append(f"  - RULE-SET,{s.id}-{x.kind},{s.target}" + (",no-resolve" if x.kind == "ipcidr" else ""))
            out.append("```")
            if s.mrs:
                out += ["", "也可以用 mrs 二进制格式（内容与 txt 相同，体积更小、加载更快）：把 `format` 改成 `mrs`，"
                        "链接和路径里的 `.txt` 换成 `.mrs`。"]
        return out


class Surge(Target):
    id = "surge"
    name = "Surge"
    intro = ["每个规则目录下有一个 `<规则>.list`，用 `RULE-SET` 引用，包含全部规则类型。"
             "`PROCESS-NAME` 规则只在 Surge for Mac 上生效，iOS 会忽略。"
             "「地区」分类的大型规则改为提供 `<规则>.txt`，用 `DOMAIN-SET` 引用。"]

    def files(self, s: Service) -> list[RuleFile]:
        if s.large:
            lines = s.domain + [f".{d}" for d in s.suffix]
            return [RuleFile(f"{s.id}.txt", "DOMAIN-SET", len(lines), "\n".join(
                header(s, {"DOMAIN": len(s.domain), "DOMAIN-SUFFIX": len(s.suffix)}) + lines) + "\n")]
        rules = classical_rules(s)
        return [RuleFile(f"{s.id}.list", "RULE-SET", len(rules), "\n".join(header(s, counts(s)) + rules) + "\n")]

    def usage(self, s: Service, files: list[RuleFile]) -> list[str]:
        if s.large:
            return ["```ini", "[Rule]", f"DOMAIN-SET,{self.link(s, files[0])},{s.target}", "```", "",
                    "`DOMAIN-SET` 是 Surge 为大型纯域名列表设计的格式。请用外部链接引用，不要把条目直接写进配置文件："
                    "iOS 上写在配置里的规则会全部常驻内存。"]
        return ["```ini", "[Rule]", f"RULE-SET,{self.link(s, files[0])},{s.target}", "```"]


TARGETS: list[Target] = [Mihomo(), Surge()]


def audit_coverage(services: dict[str, Service]) -> list[str]:
    """每个规则都必须进入每周审计（data/audit/upstreams.json），并写明数据来源（@source）。
    曾经漏配过 meta-ai，导致它从未被审计；这里在 CI 中强制检查，新增规则时漏配会直接报错。"""
    import json
    cfg = json.loads((ROOT / "data" / "audit" / "upstreams.json").read_text(encoding="utf-8"))["services"]
    errors = []
    for sid, s in services.items():
        if s.mrs and not (s.domain or s.suffix or s.has_ip):
            errors.append(f"{sid}：写了 @mrs，但没有域名或 IP，生成不了 mrs")
        c = cfg.get(sid)
        if c is None:
            errors.append(f"{sid}：没有写进 data/audit/upstreams.json，每周审计不会检查它")
        elif not (c.get("sources") or c.get("extra")):
            errors.append(f"{sid}：upstreams.json 里没有任何 sources / extra，审计无从对比")
        if not s.sources:
            errors.append(f"{sid}：源文件没有 @source，README 里无法写明数据来源")
    errors += [f"{sid}：upstreams.json 里有，但 data/services/ 里没有这个规则" for sid in cfg if sid not in services]
    return errors


def main() -> int:
    check = "--check" in sys.argv[1:]
    try:
        services = {p.stem: parse(p) for p in sorted(SERVICES_DIR.glob("*.txt"))}
        resolve(services)
    except SourceError as e:
        print(e, file=sys.stderr)
        return 1

    wanted: dict[Path, str] = {}
    for t in TARGETS:
        for rel, text in t.render(list(services.values())).items():
            wanted[OUT_DIR / rel] = text

    existing = {p for p in OUT_DIR.rglob("*") if p.is_file()} if OUT_DIR.exists() else set()
    stale = sorted(p for p in existing if p not in wanted and p not in EXTERNAL)
    changed = sorted(p for p, t in wanted.items()
                     if not p.exists() or p.read_text(encoding="utf-8") != t)

    coverage = audit_coverage(services)
    for e in coverage:
        print(f"审计覆盖：{e}", file=sys.stderr)

    if check:
        if coverage:
            return 1
        for p in changed + stale:
            print(f"过期：{p.relative_to(ROOT)}", file=sys.stderr)
        if changed or stale:
            print("rules/ 与源文件不一致，请运行 python3 scripts/build.py", file=sys.stderr)
            return 1
        print(f"OK：{len(services)} 个服务，{len(wanted)} 个文件均为最新")
        return 0

    for p in changed:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(wanted[p], encoding="utf-8")
    for p in stale:
        p.unlink()
    for d in sorted((d for d in OUT_DIR.rglob("*") if d.is_dir()), reverse=True):
        if not any(d.iterdir()):
            d.rmdir()
    print(f"{len(services)} 个服务 → {len(wanted)} 个文件（更新 {len(changed)}，删除 {len(stale)}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
