import sys, time
sys.path.insert(0, "scripts")
import audit
for q in [{"q": "spotify.com"}, {"O": "Spotify AB"}, {"q": "netflix.com"}, {"q": "facebook.com"}, {"q": "instagram.com"}, {"q": "t.me"}, {"q": "nflxvideo.net"}]:
    t = time.time(); r = audit.crtsh_sql(q)
    print(q, f"{time.time()-t:.1f}s", None if r is None else (len(r), sorted(r)[-3:], sum(len(v) for v in r.values())), flush=True)
    if r: print("   ", list(r.items())[0][1][:8])
