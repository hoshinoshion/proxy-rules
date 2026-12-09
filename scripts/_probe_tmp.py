"""临时：探测一批域名（排查用，合并前删除）。"""
import sys
sys.path.insert(0, "scripts")
import audit
from sources import resolve1, redirect_target
names = sys.argv[1:]
for h in names:
    st, ips, cn = resolve1(h)
    print(f"## {h} status={st} ips={sorted(ips)[:3]} cname={sorted(cn)[:2]} redirect={redirect_target(h) if ips else None}")
    for x in audit.live_subdomains(h):
        print("   live:", x)
