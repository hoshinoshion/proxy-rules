#!/usr/bin/env python3
"""从 Surge / mihomo 的请求日志中找出还没有被任何规则覆盖的域名。

用法：
  python3 scripts/import_log.py mihomo.log                    # 列出所有未覆盖的域名
  python3 scripts/import_log.py surge.txt --grep Netflix      # 只看包含 Netflix 的日志行（App 名 / 进程名 / 策略）
  python3 scripts/import_log.py a.log b.log --covered         # 同时列出已覆盖域名及所属规则

日志格式不限：脚本从每行中提取域名，所以 mihomo 的连接日志、Surge 的「最近请求」导出、
HAR 文件、甚至手动复制的文本都可以。详见 docs/audit.md 的「抓包补充」一节。
结果只是候选，确认属于该服务后再手动写入 data/services/<规则>.txt。
"""
from __future__ import annotations

import argparse
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit import load_services, ruleset_of  # noqa: E402
from sources import PSL, extract_hosts  # noqa: E402

SKIP_TLDS = {"local", "lan", "home", "arpa", "internal", "localdomain", "json", "js", "png", "jpg", "html", "txt", "log"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--grep", action="append", default=[], help="只处理包含该文本的行（不区分大小写，可重复）")
    ap.add_argument("--covered", action="store_true", help="同时列出已被规则覆盖的域名")
    args = ap.parse_args()

    hits: Counter[str] = Counter()
    for f in args.files:
        for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
            if args.grep and not any(g.lower() in line.lower() for g in args.grep):
                continue
            hits.update(h for h in extract_hosts(line) if h.rsplit(".", 1)[-1] not in SKIP_TLDS)
    if not hits:
        print("日志中没有找到域名", file=sys.stderr)
        return 1

    _, resolved = load_services()
    rulesets = {s: ruleset_of(v) for s, v in resolved.items()}
    psl = PSL()
    covered: dict[str, list[str]] = {}
    groups: dict[str, Counter[str]] = defaultdict(Counter)
    for h, n in hits.items():
        by = sorted(s for s, r in rulesets.items() if r.matches(h) or r.matches_keyword(h))
        if by:
            covered[h] = by
        else:
            groups[psl.registrable(h) or h][h] += n

    print(f"共 {len(hits)} 个域名：已覆盖 {len(covered)}，未覆盖 {sum(len(g) for g in groups.values())}\n")
    print("## 未覆盖（按可注册域名分组，括号内为出现次数）\n")
    for reg, g in sorted(groups.items(), key=lambda x: (-sum(x[1].values()), x[0])):
        print(f"- {reg}（{sum(g.values())}）")
        for h, n in g.most_common():
            if h != reg:
                print(f"    - {h}（{n}）")
    if args.covered:
        print("\n## 已覆盖\n")
        for h in sorted(covered):
            print(f"- {h} → {', '.join(covered[h])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
