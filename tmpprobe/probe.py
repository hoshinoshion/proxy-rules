import json, time, urllib.request, urllib.error, collections
def get(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "proxy-rules-audit-probe"}), timeout=60) as r:
            return 200, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:200]
    except Exception as e:
        return None, str(e)
for dom, sub, maxp in [("netflix.com", "true", 40), ("netflix.com", "false", 5), ("facebook.com", "false", 5), ("tiktok.com", "false", 5), ("facebook.com", "true", 3)]:
    after, n, regs, nb = None, 0, collections.Counter(), []
    for p in range(maxp):
        q = f"domain={dom}&include_subdomains={sub}&expand=dns_names" + (f"&after={after}" if after else "")
        st, rows = get("https://api.certspotter.com/v1/issuances?" + q)
        if st != 200:
            print(dom, sub, "page", p + 1, "HTTP", st, rows); break
        if not rows: break
        n += len(rows); after = rows[-1]["id"]
        nb.append((rows[0].get("not_before"), rows[-1].get("not_before")))
        for r in rows:
            for d in r.get("dns_names", []):
                regs[".".join(d.lstrip("*.").split(".")[-2:])] += 1
        if len(rows) < 100: break
    print(dom, "sub=" + sub, "certs", n, "pages", p + 1, "first nb", nb[:1], "last nb", nb[-1:], "top", regs.most_common(8), flush=True)
    if n:
        print("   sample names:", rows[-1].get("dns_names", [])[:6], "ids", after, flush=True)
