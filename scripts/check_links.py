#!/usr/bin/env python3
"""Check that every repository, PDF and DOI in data/solves.yaml resolves (HTTP 200 after redirects)."""
import sys, pathlib, urllib.request, yaml
ROOT = pathlib.Path(__file__).resolve().parent.parent
E = yaml.safe_load((ROOT / "data/solves.yaml").read_text())["entries"]
bad = []
def ok(url):
    try:
        req = urllib.request.Request(url, method="GET", headers={"User-Agent": "resolved-open-problems-linkcheck"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status == 200
    except Exception as exc:
        return False
for e in E:
    base = f"https://github.com/DannyExperiments/{e['repo']}"
    urls = [base, f"{base}/blob/main/{e['pdf']}"]
    if e.get("doi"):
        urls.append(f"https://doi.org/api/handles/{e['doi']}")
    for u in urls:
        if not ok(u):
            bad.append(u)
print("\n".join(f"BROKEN {u}" for u in bad) or f"OK: {len(E)} entries, all links resolve")
sys.exit(1 if bad else 0)
