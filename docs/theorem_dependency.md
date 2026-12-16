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
