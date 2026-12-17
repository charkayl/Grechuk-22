# Grechuk-22

**Status: Open — Partial Results Only**

[简体中文](README.zh-CN.md) · [Results and assumptions](docs/main_results.md) · [Proof dependencies](docs/theorem_dependency.md) · [Reproduction](verification/README.md) · [Open questions](docs/open_problems.md)

Does the surface

$$
S\colon z^2+y^2z+x^3-2=0
$$

have finitely or infinitely many points in $\mathbb Z^3$?

Bogdan Grechuk lists this as [equation (5), size $H=22$](https://arxiv.org/pdf/2404.08518v12#page=3). The number 22 denotes size. The precise finiteness question is [Problem 1.3 in his work on cubics](https://arxiv.org/html/2612.06358v1#S1). A literature check on 17 December 2026 found no public resolution. See [sources and numbering](docs/bibliography.md).

## Phase XV · v0.6.0

**Can a test detect a single solution in a height interval?** The [shell criterion, §5](research/phase_15/Hard_Box_Phases.md) gives a signed sum for each of a set of primes. For all sufficiently large $T$, the shell $T<H(x,y)\le 2T$ contains a solution exactly when at least one sum has absolute value above $1/2$. Here $H(x,y)=\max(\lvert x\rvert^{1/4},\lvert y\rvert^{1/3})$.

For small discriminants the test reads beyond a full period. **No lower bound forces infinitely many nonempty shells.** [Cancellation for nonzero phases](research/phase_15/Prime_Phases.md) leaves the zero phase uncontrolled. A separate [secant calculation](research/phase_15/Integral_Secant_Graph.md) gives a closed set of 34 points under the specified moves with primitive direction component $\lvert b\rvert\le64$. The numerical bounds below are unchanged.

[Report](research/phase_15/PhaseXV_Report.md) · [Results and hypotheses](docs/main_results.md#phase-xv) · [Internal review](research/phase_15/Independent_Audit.md) · [Run all ten checks](verification/README.md#phase-xv)

## Phase XIV · v0.5.0

The [witness table](research/phase_14/checks/final/witnesses.csv) gives **1,099 distinct signed pairs** and **2,198 ordered triples** by $T=200$. Here $N(T)$ counts pairs $(x,y)$ with $\lvert x\rvert\le T^4$, $\lvert y\rvert\le T^3$ admitting an integer $z$ of any size.

| $T$ | 100 | 120 | 140 | 160 | 200 |
|---|---:|---:|---:|---:|---:|
| $N(T)$ | 579 | $\ge697$ | $\ge781$ | $\ge883$ | $\ge1099$ |

**The last complete box is $T=100$.** The second sieve missed eight previously known orbits. The [merged counts](research/phase_14/checks/final/counts.csv) include them. The data give no lower bound tending to infinity.

The phase [bounds the absolute integral](research/phase_14/Absolute_Mass.md) and proves [cancellation for selected arcs](research/phase_14/Absolute_Arcs.md). The signed contribution from all remaining arcs is unknown. A separate [cubic-field argument](research/phase_14/Blind_Fibers.md) gives finiteness for each fixed parameter triple. The parameters can vary.

[Report](research/phase_14/PhaseXIV_Report.md) · [Results and hypotheses](docs/main_results.md#phase-xiv) · [Internal review](research/phase_14/Independent_Audit.md) · [Reproduce the counts](verification/README.md#phase-xiv)

## Phase XIII · v0.4.0 (historical counts)

[Phase XIII](research/phase_13/README.md) counts distinct signed pairs $(x,y)$ with $\lvert x\rvert\le T^4$ and $\lvert y\rvert\le T^3$ admitting an integer $z$ of any size. Each pair gives two ordered triples.

| $T$ | Signed pairs $N(T)$ | Ordered triples | Evidence |
|---|---:|---:|---|
| 100 | 579 | 1,158 | [Complete box enumeration](research/phase_13/checks/T100/counts.csv) |
| 128 | at least 657 | at least 1,314 | [Explicit witnesses](research/phase_13/checks/T100/T160_witness.csv) |
| 160 | at least 681 | at least 1,362 | [Explicit witnesses](research/phase_13/checks/T100/T160_witness.csv) |

The larger boxes were only partly searched. [XIII.22](research/phase_13/All_Pencil_Sections.md) gives finiteness on each rational section of a pencil of planes. The union over all sections remains uncontrolled. [XIII.36](research/phase_13/agent_analytic/Triple_NoSquares.md) shows that the congruence estimate for factor triples survives deletion of every exact square. A lower bound that grows without limit is still missing.

[Results and hypotheses](docs/main_results.md#phase-xiii) · [Register through XIII.60](research/phase_13/Mathematical_Signoff.md) · [Internal reviews](research/phase_13/Independent_Audit.md) · [Reproduction](verification/README.md#phase-xiii)

## Phase XII · v0.3.0 (historical counts)

How many distinct signed pairs $(x,y)$ admit an integer $z$? [Phase XII](research/phase_12/README.md) counts them in the box $\lvert x\rvert\le T^4$, $\lvert y\rvert\le T^3$, with no cutoff on $z$.

| Region | Signed pairs | Ordered triples | Evidence |
|---|---:|---:|---|
| $T=38$ | 249 | 498 | [Complete finite search](research/phase_12/Numerical_Experiments.md) |
| $T\ge160$ | at least 313 | at least 626 | [Explicit witnesses](research/phase_12/checks/T38/enriched.csv) |

The second row includes points found outside the first box by keeping the same $x$ bound and removing the $y$ cutoff. The exact value of $N(160)$ remains unknown. [XII.1](research/phase_12/proofs/False_Hits.md) counts near misses that pass congruence tests. [XII.5](research/phase_12/Counting_Lower_Bounds.md) constrains growth if the integral points are Zariski non-dense. Neither result gives a divergent lower bound.

[Six results and hypotheses](docs/main_results.md#phase-xii) · [Internal review](research/phase_12/Independent_Audit.md) · [Reproduce the counts](verification/README.md#phase-xii)

## Phase XI · v0.2.0

[Phase XI](research/phase_11/README.md) studies two separate questions. Under the stated truncated Vojta inequality, the number of integral points in any one coordinate fibre has a common upper bound. This leaves open how many fibres are nonempty. Under different arithmetic assumptions, [XI.6](research/phase_11/proofs/Double_104.md) bounds the number of distinct nontrivial multiplication pairs with integral output and $\lvert x_{\mathrm{out}}\rvert\le B$ by $O(B^{1/104})$. This count excludes points with no such predecessor.

[Statements and hypotheses](docs/main_results.md#phase-xi) · [Internal reviews](research/phase_11/Independent_Audit.md) · [Finite checks](research/phase_11/checks/test.json)

## What the archive establishes within its stated hypotheses

For each fixed $x$, set $u=-z$ and $v=z+y^2$. Then $uv=x^3-2$ and $u+v=y^2$. Each fibre is finite. Infinitude requires a square sum for unboundedly many distinct $x$. The [Lean file](research/phase_01/Proof.lean) uses an equivalent signed factor convention.

| Result | Scope and evidence |
|---|---|
| [Sextics](research/phase_04/Mathematical_Signoff.md) and [nonics](research/phase_06/Global_Nonic_Obstruction.md) | Computer-assisted arguments exclude infinitely many integral points on **each fixed** geometrically integral curve over $\mathbb Q$ of projective degree six or nine in this surface. |
| [Fixed extra relations, VI.9](research/phase_06/Proven_Lemmas.md) | Each polynomial of degree at most three whose restriction to $S$ is nonzero cuts out only finitely many integral points. This gives no uniform bound as the polynomial varies. |
| [Restricted dynamics, VII.9](research/phase_07/All_Multipliers.md) | The union of points visited by the specified two-fibre multiplication paths with integral endpoints and a nontrivial multiplication is finite. The [four-fibre result](research/phase_08/Four_Fiber_Dynamics.md) bounds distinct endpoints by height. |
| [Counting, IX.5](research/phase_09/Integral_Point_Counting.md) | With $R(x)$ counting ordered pairs $(y,z)$, the manuscript proves $\sum_{\lvert x\rvert\le N}R(x)^k\ll_k N$ for fixed real $k\ge1$. [X.95](research/phase_10_continuation/proofs/Primitive_Six_Terms.md) obtains $O_{k,\epsilon}(N^{3/4+\epsilon})$ **conditional here on the stated six-term input**. |
| [Square detector, 14X.19](research/phase_10/Full_Spectrum.md) | A nonnegative series diverges exactly when the solution set is infinite. Its convergence remains undecided. |
| [Finite sample, IX.24](research/phase_09/certificates/lead/verify_fibers.json) | For $\lvert x\rvert\le5000$ there are 158 ordered triples in 40 symmetry orbits. The [project definition](research/phase_09/Primitive_Integral_Points.md) classifies 148 as primitive and 10 as generated. |

The fixed-curve results leave open an infinite set spread over many curves. Upper bounds alone give no unbounded lower bound. [Evidence levels and caveats](docs/main_results.md) distinguish written proofs, internal checks, conditional arguments, finite certificates, experiments and unfinished directions.

## Research record

The source manuscripts and internal reports are predominantly in Chinese. Historical status statements are dated. The [reading guide](docs/research_overview.md) links their proofs and reviews.

| Phase | Focus |
|---|---|
| [I](research/phase_01/Theorem_Register.md) · [Pell audit](research/pell_audit/AuditReport.md) | Factorization, graphs, parameter curves and selected Lean proofs |
| [II](research/phase_02/Proven_Lemmas.md) · [joint audit](research/cross_stage/Unified_Theorem_Register.md) | Picard group, sections, fixed planes and local obstructions |
| [III](research/phase_03/Proven_Lemmas.md) | Sextic symmetry and local seed restrictions |
| [IV](research/phase_04/Proven_Lemmas.md) | Sextic exclusion and quadratic sections |
| [V](research/phase_05/Proven_Lemmas.md) | Fixed multipliers and the remaining nonic type |
| [VI](research/phase_06/Proven_Lemmas.md) | Nonic exclusion and cubic sections |
| [VII](research/phase_07/Proven_Lemmas.md) | Variable multipliers and the two-pole type $(5,6,3)$ |
| [VIII](research/phase_08/Proven_Lemmas.md) | Four-fibre endpoints and rational predecessors |
| [IX](research/phase_09/Proven_Lemmas.md) | Moments and primitive points |
| [X, 14 December](research/phase_10/Proven_Lemmas.md) | Square detection and the frequency sum, cited here as 14X |
| [X, continuation](research/phase_10_continuation/Proven_Lemmas.md) | X.1–139, including small ideals, external height inputs and [local disc bounds](research/phase_10_continuation/proofs/Local_Disc_Budget.md) |
| [XI](research/phase_11/Mathematical_Signoff.md) | Uniform fibre bounds, moving centres, divisor constraints and the single-end cases $n=21,27$ |
| [XII](research/phase_12/Mathematical_Signoff.md) | Weighted counts, false positives, moving divisors and two-step tangent rules |
| [XIII](research/phase_13/PhaseXIII_Report.md) | Closed boxes through 100, fixed-target estimates, plane pencils and restrictions on two-ended models |
| [XIV](research/phase_14/README.md) | Global counting, shifted squares, cubic-field fibres and explicit bounds through 200 |
| [XV](research/phase_15/README.md) | Shell detection, square-class recovery, restricted secants and fixed cubic fields |

## Reproduce and review

Run from the repository root with Python 3.12 and assertions enabled.

```sh
python -B verification/verify.py quick
python -B verification/verify.py core
```

The [verification guide](verification/README.md) covers extended checks, Lean 4.19, dependencies, test scope and omitted computations. [SHA256SUMS](SHA256SUMS) covers the release files. The [result index](data/results.json) and [provenance table](data/provenance.csv) support machine-assisted review.

Priorities include checking the exceptional sets in counting arguments, testing the remaining degree-twelve hypotheses and understanding cancellation in the square detector. See the [roadmap](docs/research_roadmap.md) and [failed approaches](docs/failed_approaches.md). To submit an independent review, identify the exact version, statement and first disputed or verified step using [CONTRIBUTING.md](CONTRIBUTING.md).

## Authorship and citation

This is independent AI-assisted research. AI systems participated in derivations, programming, cross-checks and editing. Internal AI reviews are distinct from external peer review. Only specific Lean declarations have kernel checks. No endorsement by Grechuk is implied.

Cite **charkayl, Grechuk-22, v0.6.0**, with the theorem identifier and file path. See [CITATION.cff](CITATION.cff), [bibliography](docs/bibliography.md) and [license terms](LICENSE). Original writing and data are offered under CC BY 4.0 and original code under MIT.
