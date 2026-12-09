import subprocess, time, os
A = """
SELECT c.id, san FROM (
  SELECT cai.certificate_id AS id FROM certificate_and_identities cai
  WHERE plainto_tsquery('certwatch', :'v') @@ identities(cai.certificate)
    AND cai.name_value ILIKE ('%' || :'v')
  ORDER BY cai.certificate_id DESC LIMIT 300
) ids JOIN certificate c ON c.id = ids.id, LATERAL x509_altNames(c.certificate, 2, TRUE) san
WHERE x509_notAfter(c.certificate) > now() AT TIME ZONE 'UTC';
"""
B = """
WITH sub AS (
  SELECT cai.certificate_id AS id FROM certificate_and_identities cai
  WHERE plainto_tsquery('certwatch', :'v') @@ identities(cai.certificate)
    AND cai.name_value ILIKE ('%' || :'v' || '%')
  LIMIT 10000
), ids AS (
  SELECT DISTINCT s.id FROM sub s JOIN certificate c ON c.id = s.id
  WHERE x509_notAfter(c.certificate) > now() AT TIME ZONE 'UTC'
  ORDER BY 1 DESC LIMIT 25
)
SELECT c.id, san FROM ids JOIN certificate c ON c.id = ids.id, LATERAL x509_altNames(c.certificate, 2, TRUE) san;
"""
for name, sql in (("A", A), ("B", B)):
    for d in ["gamer.com.tw", "spotify.com", "t.me", "nflxvideo.net", "netflix.com", "facebook.com"]:
        t = time.time()
        r = subprocess.run(["psql", "-h", "crt.sh", "-U", "guest", "-d", "certwatch", "-X", "-q", "-A", "-t", "-F", "\t",
                            "-v", "ON_ERROR_STOP=1", "-v", f"v={d}"], input=sql, capture_output=True, text=True, timeout=300,
                           env={**os.environ, "PGCONNECT_TIMEOUT": "20"})
        ids = {l.split("\t")[0] for l in r.stdout.splitlines() if l}
        print(name, d, f"{time.time()-t:.1f}s rc={r.returncode} certs={len(ids)} rows={len(r.stdout.splitlines())}",
              sorted(ids)[-3:], r.stderr.strip()[-120:], flush=True)
