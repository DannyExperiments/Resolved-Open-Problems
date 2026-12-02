#!/usr/bin/env python3
"""Generate README.md from data/solves.yaml.  Usage: python3 scripts/build_readme.py [--check]"""
import sys, re, pathlib, collections
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
OWNER = "DannyExperiments"
# Public contact for corrections (dedicated alias set by the owner).
CONTACT_EMAIL = "mathrepoerror@gmail.com"

CATEGORIES = [  # display order
    "Combinatorics & Graph Theory", "Number Theory", "Algebra & Algebraic Geometry",
    "Geometry & Topology", "Real & Complex Analysis", "Functional Analysis & Operator Theory",
    "Dynamical Systems & Ergodic Theory", "Probability & Stochastic Processes", "Statistics",
    "Logic & Foundations", "Quantum Foundations", "Theory of Computation", "Game Theory & Social Choice",
    "AI, Decision & Causal Reasoning",
]
STATUS = {"solved": "Solved", "corollary": "Corollary", "independent-proof": "Independent proof",
          "partial": "Partial result", "computation": "Computation"}
# entries with these statuses get their own section at the end instead of a field table
SECTIONS = [
    ("corollary", "Corollaries of known work",
     "These answer a question stated as open, but follow quickly from earlier results, which each repository credits. Not counted in the headline."),
    ("independent-proof", "Independent proofs of previously solved problems",
     "Each problem was answered here, but an earlier resolution is reported elsewhere; each repository credits it. Not counted in the headline."),
    ("partial", "Partial results",
     "Proved progress on a stated open problem or named conjecture that remains open as a whole; each entry says what is settled and what is not. Not counted in the headline."),
    ("computation", "Computations and enumerations",
     "Exact values, enumerations and computer searches with reproducible replays. Not counted in the headline."),
]
LEAN = {"full": "☑", "partial": "◐", "none": ""}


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
            f"{marks} | {' · '.join(links)} |")


def build(data):
    E = data["entries"]
    for e in E:
        assert e["category"] in CATEGORIES, e["category"]
        assert e["status"] in STATUS, e["status"]
    solved = sorted((e for e in E if e["status"] == "solved"), key=lambda e: e["title"].lower())
    by_cat = collections.OrderedDict((c, []) for c in CATEGORIES)
    for e in solved:
        by_cat[e["category"]].append(e)
    st = collections.Counter(e["status"] for e in E)
    n_full = sum(1 for e in E if e.get("verification", {}).get("lean") == "full")
    n_part = sum(1 for e in E if e.get("verification", {}).get("lean") == "partial")
    n_doi = sum(1 for e in E if e.get("doi"))

    out = []
    w = out.append
    w("# Resolved Open Problems\n")
    w(f"**{(st['solved'] // 5) * 5}+ open problems from the research literature, resolved.** Each problem was stated as open in a paper, "
      "preprint, thesis or problem list. The proofs were found and audited by AI systems and curated by DannyExperiments. "
      "Each linked repository gives the original source, the answer, a complete proof, disproof or counterexample, "
      "AI-run mathematical and literature audits, reproducible checks, an AI disclosure and a DOI. "
      "None of these results has been peer reviewed. "
      "Found an error? See [Corrections](#corrections).\n")
    w("| Solved (apparently new) | Corollaries | Independent proofs | Partial results | Computations | **Total entries** | Full Lean check | Partial Lean check | With DOIs |")
    w("|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|")
    w(f"| **{st['solved']}** | {st['corollary']} | {st['independent-proof']} | {st['partial']} | {st['computation']} | **{len(E)}** | {n_full} | {n_part} | {n_doi} |\n")
    w("## Browse by field\n")
    w(" · ".join(f"[{c}](#{anchor(c)}) ({len(v)})" for c, v in by_cat.items() if v) + "\n")
    extra = [(k, t, d) for k, t, d in SECTIONS if st[k]]
    if extra:
        w("Also listed, not counted in the headline: " + " · ".join(f"[{t}](#{anchor(t)}) ({st[k]})" for k, t, d in extra) + "\n")
    w("Symbols: ✅ AI-run mathematical and literature audits · 🔢 reproducible computation · "
      "☑ headline theorem checked in Lean · ◐ part of the argument checked in Lean. "
      "Status labels are defined [below](#status-labels).\n")
    HEAD = ["| Result | Original source | Type | Checks | Links |", "|---|---|---|:-:|---|"]
    for c, v in by_cat.items():
        if not v:
            continue
        w(f"## {c}\n")
        out.extend(HEAD)
        for e in v:
            w(row(e))
        w("")
    for k, t, d in extra:
        w(f"## {t}\n")
        w(d + "\n")
        out.extend(HEAD)
        for e in sorted((e for e in E if e["status"] == k), key=lambda e: e["title"].lower()):
            w(row(e))
        w("")
    w("## Status labels\n")
    w("- **Solved**: the repository answers the question exactly as stated in the source, and a documented literature search "
      "found no earlier resolution. Novelty is stated as \"appears to be new after a documented search\", never as certain.")
    w("- **Independent proof**: the question is answered, but an earlier resolution is reported elsewhere; the repository credits it.")
    w("- **Corollary**: the answer follows quickly from known results, which the repository credits.")
    w("- **Partial result**: proved progress on a stated problem or named conjecture that remains open as a whole.")
    w("- **Computation**: an exact value, enumeration or search, verified by reproducible replays.")
    w("Only **Solved** entries appear in the field tables and the headline number.\n")
    w("## How these results were produced\n")
    w("The problems were selected from the research literature. Proofs were found with AI systems and then gated before release: "
      "mathematical audits by separate AI model instances that did not see the original reasoning, AI-run literature and priority searches against the latest version of each source, reproducible "
      "computations, and Lean formalization where feasible. Each repository's `AI_DISCLOSURE.md` describes the exact roles. "
      "These audits are not peer review, and no result here should be treated as refereed.\n")
    w("## Corrections\n")
    w("To report an error in a proof, an earlier resolution, or a misreading of the source, open an issue on that result's "
      "repository. To report a problem with the listing itself (a wrong category, a broken link, a missing entry), open an issue "
      "on this index" + (f" or email {CONTACT_EMAIL}" if CONTACT_EMAIL else "") + ". When a report is confirmed, the repository "
      "is corrected and the entry here is reclassified, for example to Corollary or Independent proof, with the reason stated "
      "in the repository. Entries are not silently removed.\n")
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
