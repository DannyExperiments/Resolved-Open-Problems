# Resolved Open Problems

**7 open problems from the research literature, resolved.** Each problem was stated as open in a published paper, thesis or problem list. Each linked repository gives the original source, the answer, a complete proof, disproof or counterexample, independent audits, reproducible checks and a DOI. The results have not been peer reviewed.

| Solved (apparently new) | Corollaries | Independent proofs | Partial results | Computations | With Lean checks | With DOIs |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **7** | 0 | 1 | 0 | 0 | 7 | 8 |

## Browse by field

[Combinatorics & Graph Theory](#combinatorics--graph-theory) (2) · [Dynamical Systems & Ergodic Theory](#dynamical-systems--ergodic-theory) (1) · [Probability & Stochastic Processes](#probability--stochastic-processes) (1) · [Logic & Foundations](#logic--foundations) (1) · [Theory of Computation](#theory-of-computation) (2)

Also listed, not counted in the headline: [Independent proofs of previously solved problems](#independent-proofs-of-previously-solved-problems) (1)

Symbols: ✅ independent mathematical and literature audits · 🔢 reproducible computation · ☑ headline theorem checked in Lean · ◐ part of the argument checked in Lean. Status labels are defined [below](#status-labels).

## Combinatorics & Graph Theory

| Result | Original source | Type | Checks | Links |
|---|---|---|:-:|---|
| **[Every tredoku pattern admits a digit filling](https://github.com/DannyExperiments/tredoku-pattern-digit-filling)**<br>Every tredoku pattern can be filled with the digits 1–9 so that every diamond and every line along a run of three diamonds contains each digit once. | [Blackburn, Tredoku patterns, Electron. J. Combin. 33(3) (2026) #P3.58, concluding remarks item 2](https://doi.org/10.37236/13659) | Proof | ✅🔢◐ | [repo](https://github.com/DannyExperiments/tredoku-pattern-digit-filling) · [PDF](https://github.com/DannyExperiments/tredoku-pattern-digit-filling/blob/main/paper/manuscript.pdf) · [DOI](https://doi.org/10.5281/zenodo.24544626) |
| **[The shortest rosary on seven symbols](https://github.com/DannyExperiments/seven-symbol-rosary)**<br>The shortest rosary on seven symbols has 24 beads, so r(7) = 24 (OEIS A373728); the best published bound was r(7) ≤ 25. | [Gupta (1981), Guy's problem E22; OEIS A373728](https://oeis.org/A373728) | Exact value | ✅🔢◐ | [repo](https://github.com/DannyExperiments/seven-symbol-rosary) · [PDF](https://github.com/DannyExperiments/seven-symbol-rosary/blob/main/paper/manuscript.pdf) · [DOI](https://doi.org/10.5281/zenodo.24518488) |

## Dynamical Systems & Ergodic Theory

| Result | Original source | Type | Checks | Links |
|---|---|---|:-:|---|
| **[A minimal system with a single orbit of generic points](https://github.com/DannyExperiments/minimal-system-single-generic-orbit)**<br>A minimal system with an invariant measure whose generic points are exactly the integer translates of one point, so countably infinitely many. | Deka, PhD dissertation (Jagiellonian University, 2024), Question 3.3.7, p. 23 | Construction | ✅🔢◐ | [repo](https://github.com/DannyExperiments/minimal-system-single-generic-orbit) · [PDF](https://github.com/DannyExperiments/minimal-system-single-generic-orbit/blob/main/paper/main.pdf) · [DOI](https://doi.org/10.5281/zenodo.24636060) |

## Probability & Stochastic Processes

| Result | Original source | Type | Checks | Links |
|---|---|---|:-:|---|
| **[Random first play in the Penney-ante game](https://github.com/DannyExperiments/penney-ante-random-first-play)**<br>Against a uniformly random first word of length n, the second player's optimal win probability is 2/3 + (2/3)n·2⁻ⁿ + O(2⁻ⁿ), proving Conjecture 7.1 with c = 2/3. | [Phillips and Hildebrand, Integers 21 (2021) #A27, Conjecture 7.1 and (7.4)](https://math.colgate.edu/~integers/v27/v27.pdf#page=23) | Asymptotics | ✅🔢◐ | [repo](https://github.com/DannyExperiments/penney-ante-random-first-play) · [PDF](https://github.com/DannyExperiments/penney-ante-random-first-play/blob/main/paper/manuscript.pdf) · [DOI](https://doi.org/10.5281/zenodo.24624856) |

## Logic & Foundations

| Result | Original source | Type | Checks | Links |
|---|---|---|:-:|---|
| **[Attainment of the chain Young metric on rational step words](https://github.com/DannyExperiments/chain-young-metric-attainment)**<br>With rational letter distances, the chain Young distance between rational step words is attained by a finite chain, as Messick conjectured. | [Messick, PhD thesis (Cornell, 2016), §3.3, footnote 2](https://ecommons.cornell.edu/entities/publication/ca4580ec-bb6a-4e1f-9390-2c1a63e9fe01) | Proof | ✅🔢◐ | [repo](https://github.com/DannyExperiments/chain-young-metric-attainment) · [PDF](https://github.com/DannyExperiments/chain-young-metric-attainment/blob/main/paper/manuscript.pdf) · [DOI](https://doi.org/10.5281/zenodo.24568149) |

## Theory of Computation

| Result | Original source | Type | Checks | Links |
|---|---|---|:-:|---|
| **[Existential probability thresholds for 2-CNF formulas](https://github.com/DannyExperiments/existential-threshold-2sat)**<br>2SAT-∃Prob≥p is decidable in O((1/p)^5.82 · \|φ\|) time, a fixed-parameter algorithm in 1/p, answering Akmal's Open Problem 3. | Akmal, PhD thesis (MIT, 2024), Open Problem 3, p. 92 | Algorithm | ✅🔢◐ | [repo](https://github.com/DannyExperiments/existential-threshold-2sat) · [PDF](https://github.com/DannyExperiments/existential-threshold-2sat/blob/main/paper/manuscript.pdf) · [DOI](https://doi.org/10.5281/zenodo.24567308) |
| **[Temporal graph burning at edge-interval-membership width one](https://github.com/DannyExperiments/temporal-graph-burning-width-one)**<br>Temporal Graph Burning stays NP-complete with one edge activation per timestep and one activation per edge, so it is para-NP-complete in this width. | [Hand, PhD thesis (Glasgow, 2025), §6.1, p. 94](https://doi.org/10.5525/gla.thesis.84865) | Hardness | ✅🔢◐ | [repo](https://github.com/DannyExperiments/temporal-graph-burning-width-one) · [PDF](https://github.com/DannyExperiments/temporal-graph-burning-width-one/blob/main/paper/manuscript.pdf) · [DOI](https://doi.org/10.5281/zenodo.24568155) |

## Independent proofs of previously solved problems

Each problem was answered here, but an earlier resolution is reported elsewhere; each repository credits it. Not counted in the headline.

| Result | Original source | Type | Checks | Links |
|---|---|---|:-:|---|
| **[Ultra log-concavity of domination counts of powers of paths and cycles](https://github.com/DannyExperiments/domination-powers-ultra-log-concave)**<br>For all n and ℓ, the dominating-set counts of the ℓ-th powers of paths and cycles are ultra log-concave; Galvin and Zhang report an earlier resolution by Zheng and Qin. | [Galvin and Zhang, Discrete Math. 350(3) (2027) 115520, Conjecture 1.7](https://doi.org/10.1016/j.disc.2026.115520) | Proof | ✅🔢 | [repo](https://github.com/DannyExperiments/domination-powers-ultra-log-concave) · [PDF](https://github.com/DannyExperiments/domination-powers-ultra-log-concave/blob/main/paper/manuscript.pdf) · [DOI](https://doi.org/10.5281/zenodo.24544624) |

## Status labels

- **Solved**: the repository answers the question exactly as stated in the source, and a documented literature search found no earlier resolution. Novelty is stated as "appears to be new after a documented search", never as certain.
- **Independent proof**: the question is answered, but an earlier resolution is reported elsewhere; the repository credits it.
- **Corollary**: the answer follows quickly from known results, which the repository credits.
- **Partial result**: proved progress on a named conjecture that remains open as a whole.
- **Computation**: an exact value, enumeration or search, verified by reproducible replays.
Only **Solved** entries appear in the field tables and the headline number.

## How these results were produced

The problems were selected from the research literature, many through the [open-problems catalog](https://github.com/10m-u/open-problems-catalog). Proofs were found with AI systems and then gated before release: independent mathematical audits, literature and priority searches against the latest version of each source, reproducible computations, and Lean formalization where feasible. Each repository's `AI_DISCLOSURE.md` describes the exact roles. These audits are not peer review. Corrections are welcome as issues on the individual repositories.

## How to cite

Cite the individual result by its DOI, listed in each row and in each repository's `CITATION.cff`. To cite this index as a whole, use [`CITATION.cff`](CITATION.cff).

## Maintaining this index

Entries live in [`data/solves.yaml`](data/solves.yaml). After editing, run `python3 scripts/build_readme.py`; CI fails if the README is out of date or a repository link or DOI does not resolve.
