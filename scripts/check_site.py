#!/usr/bin/env python3
"""核对网站上的订阅文件：内容与 rules/ 逐字节相同、响应类型和 GitHub raw 一致、没有跳转。

用法：python3 scripts/check_site.py <网址>     # 如 https://rules.example.com 或本地的 http://localhost:8787
"""
from __future__ import annotations

import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import build as b


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def check(job: tuple[str, bytes, str]) -> str | None:
    url, want, kind = job
    try:
        with OPENER.open(urllib.request.Request(url, headers={"User-Agent": "proxy-rules-check"}), timeout=30) as r:
            body, got = r.read(), r.headers.get("Content-Type", "")
    except (urllib.error.URLError, TimeoutError) as e:
        return f"{url}：{e}"
    if body != want:
        return f"{url}：内容不一致（{len(body)} 字节，应为 {len(want)}）"
    if got.replace(" ", "").lower() != kind:
        return f"{url}：响应类型是 {got!r}，应为 {kind!r}"
    return None


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    base = sys.argv[1].rstrip("/")
    jobs = []
    for t in b.TARGETS:
        for p in sorted((b.OUT_DIR / t.id).glob("*/*")):
            if p.name != "README.md":
                kind = "application/octet-stream" if p.suffix == ".mrs" else "text/plain;charset=utf-8"
                jobs.append((f"{base}/{t.id}/{p.name}", p.read_bytes(), kind))
    with ThreadPoolExecutor(8) as pool:
        errors = [e for e in pool.map(check, jobs) if e]
    for e in errors:
        print(e, file=sys.stderr)
    print(f"{len(jobs)} 个订阅文件，{len(errors)} 个有问题")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
