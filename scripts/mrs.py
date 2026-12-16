#!/usr/bin/env python3
"""把大型规则的 mihomo 文本规则集转换成二进制 mrs 格式：
- 地区兜底规则（cn / intl）：<规则>_domain.txt → <规则>.mrs
- 写了 `@mrs: yes` 的规则：<规则>_domain.txt → <规则>_domain.mrs，<规则>_ipcidr.txt → <规则>_ipcidr.mrs

mrs 只能用 mihomo 自己转换（`mihomo convert-ruleset <domain|ipcidr> text <输入> <输出>`），所以不放在 build.py 里：
build.py 生成文本规则集之后，再运行本脚本。同一版本的 mihomo 转换结果逐字节相同，
CI 用固定版本（.github/workflows/build.yml 的 MIHOMO_VERSION）校验。

用法：python3 scripts/mrs.py [--check] [--mihomo /path/to/mihomo]
     不指定 --mihomo 时用环境变量 MIHOMO，再没有就用 PATH 里的 mihomo。
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="只确认 .mrs 已是最新，不写入")
    ap.add_argument("--mihomo", default=os.environ.get("MIHOMO") or shutil.which("mihomo"))
    args = ap.parse_args()
    if not args.mihomo:
        print("找不到 mihomo，请用 --mihomo 或环境变量 MIHOMO 指定", file=sys.stderr)
        return 1
    services = {p.stem: build.parse(p) for p in sorted(build.SERVICES_DIR.glob("*.txt"))}
    jobs = []  # (behavior, 输入 txt, 输出 mrs)
    for sid, s in services.items():
        d = build.OUT_DIR / "mihomo" / sid
        if s.large:
            jobs.append(("domain", d / f"{sid}_domain.txt", d / f"{sid}.mrs"))
        elif s.mrs:
            # 是否有 IP 要展开 include / ASN 后才知道，这里按 build.py 已生成的 txt 判断
            jobs += [(b, d / f"{sid}_{b}.txt", d / f"{sid}_{b}.mrs") for b in ("domain", "ipcidr")
                     if (d / f"{sid}_{b}.txt").exists()]
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        for behavior, src, dst in jobs:
            if not src.exists():
                print(f"缺少 {src.relative_to(build.ROOT)}，请先运行 scripts/build.py", file=sys.stderr)
                return 1
            out = Path(tmp) / dst.name
            subprocess.run([args.mihomo, "convert-ruleset", behavior, "text", str(src), str(out)],
                           check=True, stdout=subprocess.DEVNULL)
            same = dst.exists() and dst.read_bytes() == out.read_bytes()
            if args.check:
                if not same:
                    print(f"过期：{dst.relative_to(build.ROOT)}", file=sys.stderr)
                    bad += 1
            elif not same:
                shutil.copyfile(out, dst)
                print(f"已更新 {dst.relative_to(build.ROOT)}", file=sys.stderr)
    if bad:
        print("mrs 与文本规则不一致，请运行 python3 scripts/mrs.py", file=sys.stderr)
        return 1
    print(f"OK：{len(jobs)} 个 mrs 规则集" + ("均为最新" if args.check else "已生成"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
