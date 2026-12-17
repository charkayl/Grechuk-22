# Proof dependencies

Read the arrows as selected dependencies. Several statements also invoke external theorems recorded in their manuscripts. The graph omits exploratory implications.

```mermaid
flowchart TD
  I["I.1 signed divisors"] --> IX["IX.1 fibres"]
  II["II Picard and planes"] --> III["III sextic reduction"]
  J["Joint audit J1 and J6"] --> III
  III --> IV["IV sextic obstruction"]
  V["V residual nonic type"] --> VI["VI.7 local incompatibility"]
  J --> N["VI.8 nonics"]
  VI --> N
  II --> C["VI.9 fixed section"]
  IV --> C
  N --> C
  IX --> M["IX.5 moments"]
  IX --> F["IX.24 finite table"]
  K["14X.17 kernel"] --> S["14X.19 criterion"]
  HA["External HA6"] --> T["X.93 to X.95"]
  ABC["Integer abc"] --> D["X.127 to X.129"]
  D --> P["X.135 matching"]
  H["HA4 and Siegel"] --> P
  IX --> P
  L["X.136 to X.138"] --> R["X.139 local restriction"]
```

- [Joint register](../research/cross_stage/Unified_Theorem_Register.md) and [J1 calculation](../research/cross_stage/verify_degree_five.py) give the early reductions. Check the normalization hypotheses before applying a seed obstruction.
- Read [IV geometry](../research/phase_04/Geometry_Recheck.md), [V polynomial maps](../research/phase_05/Degree9_Polynomial_Maps.md) and [VI review](../research/phase_06/Independent_Audit.md) alongside the finite-field output. The 24 residue rows are inherited inputs to the VI checks.
- The two-fibre [VII.9](../research/phase_07/All_Multipliers.md) and four-fibre [VIII.12](../research/phase_08/Four_Fiber_Dynamics.md) have different endpoints and operations. Do not transfer the finiteness quantifier between them.
- External height inputs are separable. See the [input ledger](../research/phase_10_continuation/Arithmetic_Tensor_Geometry.md) and [independent hypothesis check](../research/phase_10_continuation/certificates/review/Tensor_Hypotheses.md). X.95 has a separate proof route from IX.5.
- No node above settles the original question. For exact assumptions see the [result notes](main_results.md).

## Phase XI

| Inputs | Consequence | Limit |
|---|---|---|
| VQ and classical curve results | XI.1 uniform fibre bound | No bound on nonempty fibres |
| VQ, XI.1 quotient estimates and X.48 | XI.2, then XI.3 | The degree bound is fixed in XI.3 |
| X.130 pole hypotheses | XI.5 geometric divisor estimate | The arithmetic consequence also needs the global reduction |
| X.138–139, reviewed local steps and XI.5 for degree 27 | XI.4 and XI.6 local exclusions | No induction to arbitrary degree |
| X.130–135 global inputs and the two local exclusions | Conditional exponent $1/104$ | Only the designated multiplication pairs |

The two arithmetic chains use distinct inputs. See the [detailed dependency graph](../research/phase_11/Theorem_Dependency_Graph.md).

## Phase XII

[The phase graph](../research/phase_12/Theorem_Dependency_Graph.md) traces the inputs and missing steps. XII.1 and XII.2 are independent of VQ. XII.3 needs VQ, VI.7 and X.85, with an exceptional set. XI.2 still uses X.48. XII.4 separates a finite lower-degree check from the upper-degree proof. Removing VI.7 leaves the growth decomposition of XII.5 without the square-root threshold. XII.6 separates the local divisor argument from the conditional arithmetic reduction. The explicit witnesses are independent of these chains.

## Phase XIII

| Inputs | Claim | Limit |
|---|---|---|
| XIII.3, VQ and curve bounds | XIII.4 | Conditional non-density for fixed seeds. The moving-seed estimate also needs VI.7 and X.85. |
| XIII.18–21 and the mod-13 reductions | XIII.22 | Each section separately. No VQ or VI.7 needed. |
| XIII.35 and the square-count estimate | XIII.36 | The same local distribution is compatible with no squares. |
| VI.7 and XIII.40–41 | XIII.42 | Fixed seed. No uniform sum over seeds. |
| Two-ended model, XIII.49–50 and proportionality | XIII.55 | The local obstruction bypasses the finite search in XIII.53. |
| X.35, XIII.57 and the translated coefficient equations | XIII.60 | Extends XIII.59 beyond trace zero, retaining integrality and the unit condition. |

See the [full dependency graph](../research/phase_13/Proof_Dependency_Graph.md). The witness counts use none of the conjectural inputs.

## Phase XIV

| Input | Result | Scope |
|---|---|---|
| Smooth cubic surfaces, purity, Kummer theory and cohomology | [Brauer group](../research/phase_14/Brauer.md) | Nonzero rational noncubes |
| Siegel, unit theory, inertia and finite-field estimates | [Common omitted classes](../research/phase_14/Audit_History.md) §2 | Assumes non-density. Independent of VI.7, unlike the square-root bound in §1. |
| Cubic-field arithmetic, Siegel and mod-13 checks | [Fibre finiteness](../research/phase_14/Blind_Fibers.md) | Fixed mixed coordinates |
| Fourth moments, Poisson summation and small values of the quadratic sum | [Absolute mass](../research/phase_14/Absolute_Mass.md) | Fixed product weights on the transformed lattice |
| XIII.5 and the [zero-level calculation](../research/phase_14/Zero_Series_Audit.md) | [Two levels on the same arcs](../research/phase_14/Zero_Arcs.md) | The level-zero main term counts a different target |
| XIII.35–36 and X.64–65 | [Factor moments and theta arcs](../research/phase_14/Divisor_Square_Arcs.md) | Uses earlier analytic inputs |
| Higher-order congruence weights and the Burgess estimate | [Square identity](../research/phase_14/All_Squares.md) | The [sufficient inequalities](../research/phase_14/Fixed_Target_Gap.md) remain unproved |

The finite lower bounds require only the witnesses. Completeness through 100 depends on the earlier search.

## Phase XV

- [Kernel and duality](../research/phase_15/Analytic_Review.md), [prime-square means](../research/phase_15/Prime_Square_Phases.md) and the [five-column bound](../research/phase_15/Near_Cusp.md) yield [the large-band estimate (2)](../research/phase_15/Hard_Box_Phases.md). Longer tests give (5). Neither abc nor the unproved high-frequency bound in the divisor problem enters (5).
- [XIV divisor box](../research/phase_14/Divisor_Square_Arcs.md) and the kernel give [dilation (1)](../research/phase_15/Prime_Dilation.md). The step to infinitely many hits still needs a lower bound such as (2).
- [Secants](../research/phase_15/Integral_Secant_Graph.md) use the historical witness table for the graph. [Cubic fields](../research/phase_15/Cubic_Field_Gap.md) use a separate algebraic argument, including Siegel and Roth. See the [full dependency map](../research/phase_15/Proof_Dependency_Graph.md).
