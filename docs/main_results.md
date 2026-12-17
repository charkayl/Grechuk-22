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

## Phase XII

The [register](../research/phase_12/Mathematical_Signoff.md) and [internal review](../research/phase_12/Independent_Audit.md) cover the following statements. The written arguments have no Lean certification in this phase. Use the [signed-pair convention](problem_statement.md).

### Counting and exceptional sets

- **[XII.1](../research/phase_12/proofs/False_Hits.md)** gives a written estimate on fixed rectangles away from $X=0$ with $Y^4-4X^3$ uniformly positive. For $M\le T^{2/3}$ and $0<\Delta\le1/3$ it counts congruence hits at distance in $[\Delta/2,\Delta)$ above the larger real root, with error $O_\epsilon(T^{19/3+\epsilon})$. The main term dominates for $M/\Delta\le T^{2/3-\eta}$ with fixed $\eta>0$. Every such hit misses the square condition.
- **[XII.2](../research/phase_12/agent_review/Radical_and_Count.md)** bounds the number of integers $\lvert s\rvert\le X$ admitting a reduced centre $a/b$ with $b>0$, $bs\ne a$ and $\max(\lvert a\rvert,b)\operatorname{rad}\lvert bs-a\rvert\le Y$. The written bound is $O_\epsilon(YX^\epsilon)$ for $X\ge2$ and $1\le Y\le X$. This estimate concerns ordinary integers.
- **[XII.3](../research/phase_12/proofs/Moving_Budget.md)** assumes VQ, classical geometric inputs, VI.7 and X.85. Fix the degree bound and the logarithmic coefficient height limit $\lambda(T)=o(\log T)$. On each shell, outside $O_\epsilon(T^{1/2+\epsilon})$ points, the ratio of absolute value to radical is at most $T^{1+\epsilon}$ simultaneously for nonzero evaluations of the admissible primitive polynomials. Their affine zero divisors must be geometrically reduced with simple normal crossings. Products must satisfy the same conditions. The constants can depend on both fixed bounds.

### Constructions and growth

- **[XII.4](../research/phase_12/proofs/Two_Tangents.md)** fixes one integral parent $UV=a^3-2$ and one rational second-step rule. Infinitely many integral square hits require $P=A/(uv)$ and $6\le d=\deg A-6\le91$, with upper limit 88 for $U=-V$. The upper estimate is written. The lower estimate uses a [finite mod-13 calculation](../research/phase_12/agent_lit/DoubleTangent.md). No surviving degree guarantees a construction.
- **[XII.5](../research/phase_12/Counting_Lower_Bounds.md)** is an implication. Under Zariski non-density, $N(T)$ is a finite sum of positive multiples of powers of $T$, plus $c\log T+O(1)$ for $c\ge0$. The sum may be empty. VI.7 bounds the exponents by $1/2$. An unbounded ratio $N(T)/\sqrt T$ would force density. The premise and this growth criterion both remain undecided.
- **[XII.6](../research/phase_12/Division_Extensions.md)** gives local multiplicity estimates. The arithmetic count assumes integer abc, four-term HA, Siegel and the X.130 reductions. Restrict to signed doubling preserving $y$, with $\lvert x_{\rm out}\rvert\le B$ and $\operatorname{rad}\lvert J\rvert\ge\lvert J\rvert^\theta$, where $J=2z_{\rm in}+y^2$. The exponents are $1/112$ for $\theta>5/7$ and $1/120$ for $\theta>3/4$. The general conditional exponent of XI.6 remains $1/104$. The $n=30$ case remains open.

### Finite evidence

The [search](../research/phase_12/Numerical_Experiments.md) scanned 4,170,273 values of $x$ and 47,377,565 unordered absolute factor pairs. Of 157 orbits, 125 meet the $T=38$ box, giving 249 signed pairs. All 313 signed pairs in the wider scan enter by $T=160$. [Direct substitution](../research/phase_12/scripts/verify.py) suffices for the lower bound. Exactness at 38 also relies on complete factor enumeration. The [model](../research/phase_12/Local_Densities.md) uses primes through two million and suggests a slope near 5.86515. Convergence to this slope is unproved.

## Phase XIII

The [register](../research/phase_13/Mathematical_Signoff.md) lists the hypotheses of XIII.1–60. The [internal audit](../research/phase_13/Independent_Audit.md) records corrections and the use of shared code. These are project claims subject to independent review.

### Signed pairs and the density model

The [complete boxes](../research/phase_13/checks/T100/counts.csv) at $T=38,50,64,80,90,100$ contain respectively 249, 313, 381, 455, 529 and 579 pairs. The last count corresponds to 290 orbits with nonnegative $y$. [Substitution](../research/phase_13/scripts/census_check.py) verifies the lower bounds of 657 pairs at 128 and 681 at 160. Completeness through 100 also depends on the [search algorithm and block coverage](../research/phase_13/Numerical_Experiments.md).

[XIII.7](../research/phase_13/Singular_Series.md) encloses the product of the real density and the infinite singular series between 5.8648180689 and 5.8648182580, using interval computations. Phase XII used a finite truncation. The proposed asymptotic $N(T)\sim cT$ remains conjectural.

### Fixed target and square detection

- [XIII.5–6](../research/phase_13/Fixed_Target_Counting.md) isolate a positive major-arc term for the specified smooth weights. The signed integral over the complement could still cancel it. [XIII.12](../research/phase_13/Full_Frequency_Test.md) limits the specified Fourier multipliers.
- [XIII.32](../research/phase_13/Transition_Square_Sieve.md) gives $O(X^{1-10^{-8}})$ actual triples for $X\le\lvert x\rvert\le2X$ and $\min(\lvert z\rvert,\lvert z+y^2\rvert)\le X^{1+10^{-7}}$. This covers only part of the surface.
- [XIII.35](../research/phase_13/Full_Triple_Distribution.md) treats weighted factorizations $n^3+2=uv$ with $U=A^3$, $U<u\le V_0\le2U$, $A^{3-.0187}\le X\le2A^3$ and moduli $m\le A^{.0003}$ coprime to 6. [XIII.36](../research/phase_13/agent_analytic/Triple_NoSquares.md) shows that removing all triples with $\lvert v-u\rvert$ a square preserves the main term and error bound. Local distribution at this precision cannot ensure a square.

### Curves and constructions

- **[XIII.22](../research/phase_13/All_Pencil_Sections.md)** rules out infinitely many integral points on the image of each rational section of a rational pencil of planes. The computer-assisted proof includes two enumerations modulo 13. It gives no bound on the union of the images.
- **[XIII.42](../research/phase_13/Tangent_Jets.md)** fixes $a,U,V$ with $UV=a^3-2$. The number of pairs of independent rational parameters with integral endpoint in the stated box satisfying the square condition is $O_\epsilon(T^{4/3+\epsilon})$ with seed-dependent constants. For $1+\lvert t\rvert\ge T^{37/20}$ the stated bound is $O(T^{0.992})$. Coverage by any fixed seed is unknown. The separate non-density argument [XIII.4](../research/phase_13/Independent_Tangent_Parameters.md) assumes VQ.
- **[XIII.49](../research/phase_13/Vertex_Exclusion.md)** excludes a common critical point under the generating and pole-order hypotheses. Under the two-ended hypotheses of XIII.50 and proportionality of the indicated linear forms, **[XIII.55](../research/phase_13/Proportional_Obstruction.md)** excludes a 3-adic point on the normalization mapping to integral coordinates. The direct statement about the image requires $y\ne0$.
- **[XIII.60](../research/phase_13/Normal_Cone.md)** rules out a nondegenerate X.35 identity with real quadratic conjugates, $Me\ne0$, $s=A+C,k=AC,B,M$ integral at 3 and $(1+k)^2-s^2$ a 3-adic unit. The argument no longer requires trace zero or an integral seed. Inputs outside those local hypotheses remain open.

The [fixed-input procedure](../research/phase_13/Remaining_Contact.md) tests a proposed identity and seed. Its negative regression tests provide no positive family.

## Phase XIV

The [C08 register](../research/phase_14/Mathematical_Signoff.md) and [internal audit](../research/phase_14/Independent_Audit.md) describe project manuscripts. The arguments have not been formally verified or externally peer reviewed.

### Finite evidence

The [merged table](../research/phase_14/checks/final/witnesses.csv) gives 550 orbits on 549 distinct values of $x$. The single orbit with $y=0$ explains the count of 1,099 signed pairs. Of these, 697 pairs were already known in the $T=200$ box. The two searches and the historical data together add 402. The [second filter](../research/phase_14/Audit_Large.md) requires at least one factor to have no prime factor above two billion. It misses eight of the 349 historical orbits in this box. Thus only the inherited counts through 100 are complete. The estimates in the [first](../research/phase_14/Counting_Predictions.md) and [second](../research/phase_14/Second_Predictions.md) prediction records are heuristic.

### Fixed-target counting

- For $n=-x>0$ and $w=2z+y^2$, the [absolute integral](../research/phase_14/Absolute_Mass.md) has order $T^{13/2}$ for three fixed nonzero smooth factors compactly supported on the positive axes, even after removing a set of measure $o(1)$. The signed integral is the quantity relevant to counting.
- On the original lattice, [grouping numerators](../research/phase_14/Absolute_Arcs.md) saves a factor of at least order $T^{3/2}$ for the specified arcs around fractions with prime denominator $p\equiv7\bmod12$, $P\le p\le2P$, $CT^3\le P$ and $2P\le cT^4$. The real weight is fixed, nonzero, nonnegative, smooth and compactly supported. This leaves the other arcs and cancellation across denominators open.
- With $D=y^4+4n^3+8$, the [shifted family](../research/phase_14/Resonance.md) gives $\gg T(\log T)^6$ pairs in the stated scaled open regions with $D-8$ square and $D$ nonsquare. The [homogeneous major arcs](../research/phase_14/Zero_Arcs.md) concern level zero. The original target is level two.
- For a fixed nonnegative smooth weight of positive integral $I$ supported inside $(-1,-1/2)\times(1/2,1)$, the [square detector](../research/phase_14/All_Squares.md) preserves the weighted count up to $O(T^{-50})$. Its zero mode is asymptotic to $IT/16$. The other modes could still cancel it. The [moment construction](../research/phase_14/Divisor_Square_Arcs.md) shows how removing even near-squares and reweighting the remaining factor pairs can preserve the specified statistics.

### Geometry and arithmetic

For nonzero rational $k$ that is not a rational cube, [the Brauer argument](../research/phase_14/Brauer.md) identifies the cohomological Brauer group of $x^3+y^2z+z^2=k$ with that of the base field and gives a trivial geometric étale fundamental group. Strong approximation remains unproved.

[The projection argument](../research/phase_14/Audit_History.md) shows that Zariski non-density would force the actual integral $x$ coordinates to omit a positive fraction of classes for all sufficiently large primes splitting completely in a suitable finite Galois extension. Local solubility in every $x$ class for $p\ge7$ does not establish coverage by global integral points.

The [cubic-field lift](../research/phase_14/Blind_Fibers.md) uses $\theta^3=2$ and $AB=x-\theta$. Fixing the constant coefficient of $A+B$ and the two nonconstant coefficients of $B-A$ gives only finitely many integral solutions for each triple. The argument includes finite mod-13 checks. No bound on the set of triples follows.

## Phase XV

The [statement register](../research/phase_15/Mathematical_Signoff.md) and [internal review](../research/phase_15/Independent_Audit.md) give the scope of the written arguments. No XV proof has been formalized here.

### Detecting a nonempty shell

Let $S^\star=N(2T)-N(T)$ and let $S_p^\star$ count those pairs with $p\mid w$, where $w$ is the positive square root of $D$. Fix $0<\sigma<1/6$, $\gamma=\sigma/100$, a real smooth weight supported compactly in $(1,2)$ with integral one, and $b=1$. For primes $T^\gamma<p\le2T^\gamma$ with $p\equiv2\pmod3$, the [hard-box proof, (1) and (5)](../research/phase_15/Hard_Box_Phases.md) gives

$$
R_p^\star=pS_p^\star-S^\star+O_{\sigma,W}(T^{-\sigma/2}).
$$

An empty shell forces all these sums below $1/2$ in absolute value for large $T$. If $S^\star>0$, only boundedly many eligible primes can divide it since $S^\star=O(T^7)$. At every other prime the integer difference has magnitude at least one. Hence infinitude is equivalent to a positive limsup of the average of $|R_p^\star|^2$ over these primes at $T=2^k$. The small-discriminant bands use tests longer than the period. The required positive limsup is unproved. The separate abc implication in §4 is unnecessary for (5).

### What the other arguments cover

- [Prime phases](../research/phase_15/Prime_Phases.md) give arbitrary power savings for nontrivial cosine phases of the square-multiple convolution on smooth compact boxes in $v^4-4u^3>0$. Here $0<\rho<3/2$, $T^{9+\rho}\le Q\le T^{12-\rho}$ and $p\le T^{\rho/3}$ is prime with $p\equiv11\pmod{12}$. Samples with $p\mid D$ are included. The mean may still carry the entire discrepancy.
- [Prime-square dilation](../research/phase_15/Prime_Dilation.md) shortens the detector on $p^2\mid v-u$ in the stated divisor box for $0<\lambda<2/321$. Equation (2) is an open sufficient inequality. [Integer recovery](../research/phase_15/Resolution_Audit.md) requires the stated mass and height bounds and either restricted losses or marked histograms. It also works when the square class has zero mass.
- [Cross-modulus estimates](../research/phase_15/Cross_Modulus_Cancellation.md) distinguish selected composite denominators, GRH assumptions in §8 and changed weights in §9. The sheaf and monodromy arguments await expert review. The claimed savings do not cover all complementary arcs.
- [Secant closure](../research/phase_15/Integral_Secant_Graph.md) uses exact finite calculations and bounds. With the listed involutions and intersection rules, paths starting at any of 34 points stay there for primitive directions $(a,b,c)$ with $|b|\le64$. There is no path-length restriction. No conclusion follows for larger $|b|$.
- For $f(t)=t^3-3xt-y^2$, the [cubic-field bounds](../research/phase_15/Cubic_Field_Gap.md) outside finite exceptions give $w\gg H^4$ for reducible $f$ and $w\gg_{K,\epsilon}H^{2-\epsilon}$ for irreducible $f$ with fixed root field $K$. Fixing also a finite set containing every prime with $p^2\mid x$ and $p^2\mid y$ gives exponent $5-\epsilon$ in the latter case. Section 4 weakens that support condition. The constants depend on the fixed data.

**Coprimality clarification.** In the [homogeneous argument](../research/phase_15/Homogeneous_Gaps.md), size alone cannot exclude a multiple of five. The [audit, §1](../research/phase_15/Homogeneous_Audit.md) uses [XIV, (3)](../research/phase_14/Resonance.md), since $1/5>1/10$. The conclusion is unchanged.
