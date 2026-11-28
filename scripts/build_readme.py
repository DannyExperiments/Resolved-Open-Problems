#!/usr/bin/env python3
"""Generate README.md from data/solves.yaml.  Usage: python3 scripts/build_readme.py [--check]"""
import sys, re, pathlib, collections
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
OWNER = "DannyExperiments"
CATEGORIES = [  # display order
    "Combinatorics & Graph Theory", "Number Theory", "Algebra & Algebraic Geometry",
    "Geometry & Topology", "Real & Complex Analysis", "Functional Analysis & Operator Theory",
    "Dynamical Systems & Ergodic Theory", "Probability & Stochastic Processes", "Statistics",
    "Logic & Foundations", "Theory of Computation", "Game Theory & Social Choice",
    "AI, Decision & Causal Reasoning", "Computations & Enumerations",
]
STATUS = {"solved": "Solved", "independent-proof": "Independent proof", "corollary": "Corollary"}
LEAN = {"full": "☑", "partial": "◐", "none": ""}
CATALOG = "https://github.com/10m-u/open-problems-catalog"


def anchor(text):
    a = re.sub(r"[^\w\- ]", "", text.lower()).strip().replace(" ", "-")
    return a


def esc(s):
    return str(s).replace("|", "\\|").strip()


def row(e):
    url = f"https://github.com/{OWNER}/{e['repo']}"
    v = e.get("verification", {})
    marks = ("✅" if v.get("audits") else "") + ("🔢" if v.get("computation") else "") + LEAN.get(v.get("lean", "none"), "")
    src = esc(e["source"]["cite"])
    if e["source"].get("url"):
        src = f"[{src}]({e['source']['url']})"
    links = [f"[repo]({url})", f"[PDF]({url}/blob/main/{e['pdf']})"]
    if e.get("doi"):
        links.append(f"[DOI](https://doi.org/{e['doi']})")
    return (f"| **[{esc(e['title'])}]({url})**<br>{esc(e['result'])} | {src} | {e['type']} | "
            f"{STATUS[e['status']]} | {marks} | {' · '.join(links)} |")


def build(data):
    E = data["entries"]
    for e in E:
        assert e["category"] in CATEGORIES, e["category"]
        assert e["status"] in STATUS, e["status"]
    by_cat = collections.OrderedDict((c, []) for c in CATEGORIES)
    for e in sorted(E, key=lambda e: e["title"].lower()):
        by_cat[e["category"]].append(e)
    st = collections.Counter(e["status"] for e in E)
    solves = [e for e in E if e["category"] != "Computations & Enumerations"]
    n_new = sum(1 for e in solves if e["status"] == "solved")
    n_lean = sum(1 for e in E if e.get("verification", {}).get("lean") in ("full", "partial"))
    n_doi = sum(1 for e in E if e.get("doi"))

    out = []
    w = out.append
    w("# Resolved Open Problems\n")
    w(f"**{n_new} open problems from the research literature, resolved.** Each problem was stated as open in a published paper, "
      "thesis or problem list. Each linked repository gives the original source, the answer, a complete proof, disproof or "
      "counterexample, independent audits, reproducible checks and a DOI. The results have not been peer reviewed.\n")
    w("| Solved (apparently new) | Independent proofs | Corollaries | With Lean checks | With DOIs |")
    w("|:-:|:-:|:-:|:-:|:-:|")
    w(f"| **{st['solved']}** | {st['independent-proof']} | {st['corollary']} | {n_lean} | {n_doi} |\n")
    w("## Browse by field\n")
    w(" · ".join(f"[{c}](#{anchor(c)}) ({len(v)})" for c, v in by_cat.items() if v) + "\n")
    w("Symbols: ✅ independent mathematical and literature audits · 🔢 reproducible computation · "
      "☑ headline theorem checked in Lean · ◐ part of the argument checked in Lean. "
      "Status labels are defined [below](#status-labels).\n")
    for c, v in by_cat.items():
        if not v:
            continue
        w(f"## {c}\n")
        w("| Result | Original source | Type | Status | Checks | Links |")
        w("|---|---|---|---|:-:|---|")
        for e in v:
            w(row(e))
        w("")
    w("## Status labels\n")
    w("- **Solved**: the repository answers the question exactly as stated in the source, and a documented literature search "
      "found no earlier resolution. Novelty is stated as \"appears to be new after a documented search\", never as certain.")
    w("- **Independent proof**: the question is answered, but an earlier resolution is reported elsewhere; the repository credits it.")
    w("- **Corollary**: the answer follows quickly from known results, which the repository credits. Corollaries are listed but not "
      "counted in the headline number.\n")
    w("## How these results were produced\n")
    w("The problems were selected from the research literature, many through the "
      f"[open-problems catalog]({CATALOG}). Proofs were found with AI systems and then gated before release: independent "
      "mathematical audits, literature and priority searches against the latest version of each source, reproducible "
      "computations, and Lean formalization where feasible. Each repository's `AI_DISCLOSURE.md` describes the exact roles. "
      "These audits are not peer review. Corrections are welcome as issues on the individual repositories.\n")
    w("## How to cite\n")
    w("Cite the individual result by its DOI, listed in each row and in each repository's `CITATION.cff`. "
      "To cite this index as a whole, use [`CITATION.cff`](CITATION.cff).\n")
    w("## Maintaining this index\n")
    w("Entries live in [`data/solves.yaml`](data/solves.yaml). After editing, run `python3 scripts/build_readme.py`; "
      "CI fails if the README is out of date or a repository link or DOI does not resolve.\n")
    return "\n".join(out)


def main():
    data = yaml.safe_load((ROOT / "data/solves.yaml").read_text())
    text = build(data)
    readme = ROOT / "README.md"
    if "--check" in sys.argv:
        if readme.read_text() != text:
            sys.exit("README.md is out of date: run python3 scripts/build_readme.py")
        print("README.md is up to date")
    else:
        readme.write_text(text)
        print(f"wrote README.md ({len(data['entries'])} entries)")


if __name__ == "__main__":
    main()
