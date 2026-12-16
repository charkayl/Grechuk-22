# Results and evidentiary limits

[Definitions](problem_statement.md) · [Dependency map](theorem_dependency.md) · [Machine-readable selection](../data/results.json)

A **written proof** is a proof supplied by the project in the stated scope. A **computer-assisted proof** also needs exact finite steps and a mathematical reduction proving their sufficiency. A **Lean check** attaches only to the declaration checked. An **internal review** records a second reading or calculation, often by another AI role. It is a separate attribute from the type of proof. None of these designations reports external peer review.

We label reliance on recent specialized external inputs explicitly as **conditional** in this edition. **Finite checks** certify finite statements. **Experiments** include floating-point diagnostics. A **conjecture** or **draft** carries no claim of proof. Historical grades and filenames such as Proven_Lemmas do not override these distinctions. The editorial checks covered statements, references and selected replays. Independent line-by-line validation of the entire archive remains open.

## From fibres to fixed curves

1. **I.1, formal.** The declarations `finite_fiber` and `infinitude_iff_factor_pairs` in [Proof.lean](../research/phase_01/Proof.lean) connect the signed divisor problem to the original equation. The proposition `InfinitudeQuestion` is a definition. The [Pell audit](../research/pell_audit/AuditReport.md) studies separate parameter curves of genera 15 and 51. Finiteness of candidate images alone did not exclude an individual infinite orbit.
2. **IV, computer-assisted and internally reviewed.** For each geometrically integral projective sextic on the surface defined over $\mathbb Q$, the affine integral points are finite. The [sign-off](../research/phase_04/Mathematical_Signoff.md) traces the reduction to the [valuation obstruction](../research/phase_04/Global_Obstruction.md). The [incidence argument](../research/phase_04/Incidence_Projection.md) is essential when specializing elimination factors. The check at one fibre verifies a witness, not the universal implication by itself.
3. **VI.7–9, computer-assisted and internally reviewed.** The polynomial-map obstruction needs local integral seeds at both 7 and 13. The [nonic proof](../research/phase_06/Global_Nonic_Obstruction.md) uses incompatible reflection constraints. [VI.9](../research/phase_06/Proven_Lemmas.md) combines the Picard argument, plane sections, sextics and nonics. For each fixed polynomial of total degree at most three with nonzero restriction, the intersection with the integral points is finite. The surface equation itself is excluded.
4. **Degree twelve, partial.** [VII.21](../research/phase_07/Degree12_Effective_Enumeration.md) concerns two poles each of orders $(5,6,3)$ and an integral seed over $\mathbb Q_{19}$. The [X.16 manuscript](../research/phase_10_continuation/proofs/All_426.md) treats $(4,2,6)$ over $\mathbb Q_{13}$ under its stated conditions. Read the [review](../research/phase_10_continuation/certificates/review/All_426_Audit.md) and [proposed removal of the trace condition](../research/phase_10_continuation/proofs/No_Trace_426.md) separately. The release checks four rank matrices, leaving full enumeration and the extension for independent review.

## Dynamics and global counts

- **VII.9, written.** Allow finite words in nonzero multiplications preserving $z$ or $z'=-z-y^2$, the Vieta involution and sign change in $y$. Each step must be defined in the affine chart. Require integral endpoints and some $\lvert n\rvert\ge2$. The union of all visited rational points is finite. [Proof](../research/phase_07/All_Multipliers.md) · [Review of the variable-multiplier step](../research/phase_07/certificates/review/Unlimited_Audit.md).
- **VIII.12, written.** With all four fibres, rational inputs and the allowed symmetries, count distinct integral endpoints with $\lvert x\rvert\le N$ after a nontrivial multiplication. The bound is $O_\epsilon(N^{3/4+\epsilon})$. For last nontrivial absolute multiplier at least fixed $m\ge3$ the exponent becomes $6/m^2+\epsilon$. See [the precise pair count](../research/phase_08/Four_Fiber_Dynamics.md) and [audit](../research/phase_08/Independent_Audit.md).
- **IX.5, written.** [The sieve argument](../research/phase_09/Integral_Point_Counting.md) gives $\sum_{\lvert x\rvert\le N}R(x)^k\ll_k N$ for each fixed real $k\ge1$, $N\ge2$. See the [full-moment audit](../research/phase_09/certificates/review/All_Moments_Audit.md) and [later reading](../research/phase_10/certificates/review/IX5_Audit.md). The finite sample does not verify the asymptotic argument.
- **IX.24, finite.** The [158 triples](../research/phase_09/certificates/lead/verify_fibers.json) use only the bound on $x$. The definition of [primitive](../research/phase_09/Primitive_Integral_Points.md) uses rational predecessors in four fibre models and counts torsion repetitions. It differs from coprimality of the two signed factors.
- **14X.17–19, written with separate experiments.** [Short frequencies](../research/phase_10/Short_Frequencies.md) give a growing zero-frequency contribution in the specified interval. [Squaring the kernel](../research/phase_10/Full_Spectrum.md) gives a summable error over nonsquares and a divergence criterion. The [numerics](../research/phase_10/certificates/compute/kernel/results.json) use a relaxed interval and floating arithmetic. Cancellation in the remaining frequencies is unresolved.

## Continuation of X

| Statement | Dependence and limit |
|---|---|
| [X.3](../research/phase_10_continuation/proofs/Small_Ideals.md) | Written criterion for the specified small-norm ideals, with parity, order, coprimality and size conditions. Four-torsion alone is insufficient. See [review](../research/phase_10_continuation/certificates/review/Small_Ideals_Audit.md). |
| [X.93](../research/phase_10_continuation/proofs/Six_Term_Repulsion.md) to [X.95](../research/phase_10_continuation/proofs/Primitive_Six_Terms.md) | Assuming the precise six-term inequality HA₆, fixed real $k\ge1$ and $\epsilon>0$ give the upper bound $O_{k,\epsilon}(N^{3/4+\epsilon})$ for the full moment. Check the exceptional sets and [supplement](../research/phase_10_continuation/proofs/Short_Interval_Supplement.md). |
| [X.128–129](../research/phase_10_continuation/proofs/Last_Two_Steps.md) | Conditional on [integer abc as specified](../research/phase_10_continuation/proofs/Radical_Transfer.md). At least two nontrivial multiplications give only finitely many integral endpoints in the stated four-fibre model. |
| [X.135](../research/phase_10_continuation/proofs/Primitive_Matching.md) | Under integer abc, HA₄, Siegel and the preceding vertical argument, the matching outside finitely many exceptions reduces infinitude to that of primitive points. Neither infinitude is proved. |
| [X.138–139](../research/phase_10_continuation/proofs/Local_Disc_Budget.md) | Local written argument under the specified characteristic-zero parameter and unit assumptions. The final strict global inequality is single-ended. The residual interval remains possible. See [R105](../research/phase_10_continuation/certificates/review/R105.md) and [B53](../research/phase_10_continuation/certificates/recheck/B53.md). |

[Internal review index](../research/phase_10_continuation/Independent_Audit.md) · [Outstanding issues](open_problems.md)

## Phase XI

The [phase register](../research/phase_11/Mathematical_Signoff.md) and [review ledger](../research/phase_11/Independent_Audit.md) distinguish two chains of reasoning. The historical status labels in review drafts refer to the time they were written. No Phase XI result has been formalized in Lean.

### Coordinates and heights

Write $s$ for any of $x,y,z,-z-y^2$. Use logarithmic heights and let $\operatorname{rad}(m)$ be the product of the distinct prime factors of a positive integer $m$.

- **[XI.1](../research/phase_11/proofs/Fibre.md)** assumes the [rational-point truncated Vojta inequality (VQ)](../research/phase_11/Effective_Vojta.md) and classical curve results. A single unspecified constant bounds the number of integral points with $s=t$ for every integer $t$ and all four choices of $s$. It does not bound the number of admissible $t$.
- **[XI.2](../research/phase_11/proofs/Moving_Centre.md)** also uses [X.48](../research/phase_10_continuation/proofs/All_Shifted_Z.md). For $c=a/b$ in lowest terms with $b>0$ and $bs(P)\ne a$, it gives $h(P)\ll 1+h(c)+\log\operatorname{rad}|bs(P)-a|$ uniformly in the centre and point. The review addresses a boundary case where an end maps to the centre.
- **[XI.3](../research/phase_11/proofs/Polynomial.md)** is a conditional consequence. For variable integral polynomials of degree between one and a fixed $D$, the logarithmic coefficient height and $\log\operatorname{rad}|F(s)|$ control $h(P)$ when $F(s)\ne0$. The constant may depend on $D$.

### Local exclusions and a restricted count

[**XI.5**](../research/phase_11/proofs/Division.md) works in characteristic zero with one or two ends, prescribed pole orders, $eJ^2=4X^3+8+cL^4$ and $J\mid X^2$. Under its geometric hypotheses the divisor estimate (8) forces $J\nmid X$. The separate arithmetic deduction $\operatorname{rad}|J|\ll |J|^{14/15}$ for the specified fixed-$y$ doubling pairs requires the global reduction.

[**XI.4**](../research/phase_11/proofs/Double_96.md) and [**XI.6**](../research/phase_11/proofs/Double_104.md) exclude the indicated single-end models at $n=21$ and $n=27$. Their local arguments are independent of the external height inputs. See the [degree-21 review](../research/phase_11/agent_geo/n21.md), [degree-27 derivation](../research/phase_11/agent_lit/n27.md) and [cross-check](../research/phase_11/agent_geo/division.md).

For the global application retain integer abc, the four-term HA inequality with exceptional set, Siegel's theorem and the previous reductions, including [X.130](../research/phase_10_continuation/proofs/Double_Curves.md). Count distinct rational input and integral output pairs for one nontrivial multiplication in the stated four-fibre model with $\lvert x_{\rm out}\rvert\le B$. The previous exponent $1/72$ becomes $1/96$ and then $1/104$. The resulting upper bound gives neither an absolute height bound nor a count of all integral points.
