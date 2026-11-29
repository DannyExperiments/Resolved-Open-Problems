#!/usr/bin/env python3
"""Check that every repository, PDF and DOI in data/solves.yaml resolves.

Repositories and PDFs are checked through the GitHub REST API (using GITHUB_TOKEN when set,
which avoids the rate limiting that bulk requests to github.com pages trigger); DOIs through
the doi.org handle API. Each request is retried with backoff on 429/5xx or network errors."""
import os, sys, time, json, pathlib, urllib.request, urllib.error, urllib.parse, yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
OWNER = "DannyExperiments"
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def get(url, headers=None, tries=5):
    h = {"User-Agent": "resolved-open-problems-linkcheck"}
    h.update(headers or {})
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and i < tries - 1:
                time.sleep(int(e.headers.get("Retry-After") or 2 ** (i + 1)))
                continue
            return e.code, b""
        except Exception:
            if i < tries - 1:
                time.sleep(2 ** (i + 1))
                continue
            return 0, b""


def gh(path):
    h = {"Accept": "application/vnd.github+json"}
    if TOKEN:
        h["Authorization"] = f"Bearer {TOKEN}"
    return get(f"https://api.github.com/{path}", h)[0] == 200


def doi_ok(doi):
    code, body = get(f"https://doi.org/api/handles/{urllib.parse.quote(doi)}")
    try:
        return code == 200 and json.loads(body).get("responseCode") == 1
    except Exception:
        return False


def main():
    E = yaml.safe_load((ROOT / "data/solves.yaml").read_text())["entries"]
    bad = []
    for e in E:
        repo = e["repo"]
        if not gh(f"repos/{OWNER}/{repo}"):
            bad.append(f"repo {repo}")
        elif not gh(f"repos/{OWNER}/{repo}/contents/{urllib.parse.quote(e['pdf'])}"):
            bad.append(f"pdf {repo}/{e['pdf']}")
        if e.get("doi") and not doi_ok(e["doi"]):
            bad.append(f"doi {repo} {e['doi']}")
        time.sleep(0.2)
    print("\n".join(f"BROKEN {b}" for b in bad) or f"OK: {len(E)} entries, all repositories, PDFs and DOIs resolve")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
