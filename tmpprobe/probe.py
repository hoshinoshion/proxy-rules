import sys, json, time, collections
sys.path.insert(0, "scripts")
import audit, sources
from sources import load_extra, PSL
cfgs = json.load(open("data/audit/upstreams.json"))["services"]
own, resolved = audit.load_services()
rules = {s: audit.ruleset_of(v) for s, v in resolved.items()}
psl = PSL()
for sid, cfg in cfgs.items():
    for x in cfg.get("extra", []):
        if x.get("format") != "web":
            continue
        t = time.time()
        try:
            rs = load_extra(x)
        except Exception as e:
            print(f"{sid} {x['url']}: 失败 {e} ({time.time()-t:.0f}s)", flush=True); continue
        hosts = rs.hosts()
        mine = [h for h in hosts if rules[sid].matches(h) or rules[sid].matches_keyword(h)]
        other = [h for h in hosts if h not in mine and any(r.matches(h) for s, r in rules.items() if s not in ("ads",))]
        unc = sorted(h for h in hosts if h not in mine and h not in other)
        regs = collections.Counter(psl.registrable(h) or h for h in unc)
        print(f"{sid} {x['url']}: {rs.note}，主机 {len(hosts)}（本规则 {len(mine)}、其他规则 {len(other)}、未覆盖 {len(unc)}，{len(regs)} 个可注册域名）{time.time()-t:.0f}s", flush=True)
        print("   未覆盖:", ", ".join(f"{r}({n})" for r, n in regs.most_common(40)), flush=True)
# rerun 1796826939
