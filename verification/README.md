# Reproducing the release

Run in the repository root after checkout. Python 3.12.10 on Windows x86-64 was used for release checks. Use assertions. Avoid `-O` and `PYTHONOPTIMIZE`. The driver runs in a temporary copy, performs no package installation and uses the active Python interpreter.

```sh
python -B verification/verify.py hashes
python -B verification/verify.py quick
python -B verification/verify.py core
```

Each mode includes the preceding checks. The extended mode adds python-flint and SymPy with mpmath. In a fresh Python 3.12 environment run

```sh
python -m pip install -r verification/requirements.txt
python -B verification/verify.py extended
```

| Mode | Checks actually performed |
|---|---|
| hashes | All listed files except the manifest itself, Python syntax, index paths, public provenance, IX embedded archive references and Cartier table digests |
| quick | Pell irreducibility certificate, joint identities, II congruences and 150 triples through absolute x of 4000, IV valuation tables and degree-28 witness, two VIII predecessor samples, 14X kernel diagnostics, X real contraction inequalities and four rank matrices, XI sample and local checks, XII witness tables, mod-9 identities and 625 centre rows |
| core | Adds J1 finite exclusions, III pole maps, V model and residual checks, VI two independent mod-7 checks and mod-13 data, IX exact table and predecessor checks |
| extended | Adds III algebraic specialization and 2-adic and 3-adic tables, VII mod-13 and mod-19 CRT rows and hits, C42–44, C48, C53 and C56 checks |

A successful run ends with `PASS` and the selected mode. The archived 14X kernel comparison uses a floating tolerance and a relaxed interval. The other exact checks are restricted to their supplied mathematical inputs. An exit status cannot certify completeness of a geometric reduction.

## Lean

The six source files were compiled with Lean 4.19.0 and an existing matching mathlib cache. The first-phase [Lake manifest](../research/phase_01/lake-manifest.json) pins the dependency graph. With elan and network access for dependencies, the equivalent fresh checkout procedure is

```sh
cd research/phase_01
lake exe cache get
lake build
lake env lean ../phase_03/PhaseIII.lean
```

The release check used the compiler directly with the cached packages on `LEAN_PATH` and a temporary `Proof.olean` for `RoundTwo.lean`. A fresh network bootstrap was not tested. See the [declaration inventory](../research/phase_01/Lean_Verification_Report.md). No formal proof of the original dichotomy is included.

## Coverage and limitations

- The release run passed the extended suite of 30 invocations and six Lean source checks. The suite does not execute every archived script. Individual commands in historical manuscripts may assume files outside the public selection. Use the driver above for this edition.
- V reads the independent search counts. VI checks 24 inherited rows. VII verifies six raw residue arrays with 12 bytes per row and selected hits. Replaying a table does not independently regenerate its entire search space. The optional Phase IV and VI C# rebuilds, the large sieve and elimination searches, the full Cartier enumeration, historical PARI computations and external Lean projects were not rerun. SageMath is unnecessary for the release suite.
- The IV and VI optional C# branches target the Windows .NET Framework compiler. Some standalone Python programs write beside their input, use historical assumptions, or require optional numerical packages. Inspect the relevant script and run in a disposable copy. No support is claimed for legacy commands outside the driver.
- Expected text tables contain selected mathematical outputs used in comparisons. Run logs, environments, executable binaries and dependency trees are excluded. The empty one13 hit stream is represented by the SHA-256 of zero bytes in its summary. No placeholder is needed.
- Embedded IX hashes identify **archival** inputs. The [provenance table](../data/provenance.csv) resolves them to the public copies, where machine-specific metadata has been stripped. The [manifest](../SHA256SUMS) protects the public bytes. A matching digest establishes integrity relative to the manifest. Source authenticity requires a trusted release reference.
- If a check fails, report the exact script, version, system, first differing row and arithmetic domain. Redact personal information. See [review instructions](../CONTRIBUTING.md).

## Phase XI standalone replay

From the repository root run `python -B research/phase_11/checks/verify.py`. The same check is included in quick, core and extended modes. It regenerates the sample in a temporary directory, compares all 86 ordered triples with $\lvert x\rvert\le600$ and the 137 groups checked after exclusions, and repeats the archived slope and local case checks. The sample maxima do not establish a uniform bound.

The offline check compares 18 recorded hash pairs against the source inventory. At release preparation, the original bytes of all 34 listed external Git blobs were also checked against that inventory. The external proofs were not rebuilt. The six Lean files in the earlier phases were rechecked. Phase XI adds written arguments and Python checks only.

## Phase XII

From the repository root, these read-only checks use the Python standard library.

~~~sh
python -B research/phase_12/scripts/verify.py
python -B research/phase_12/agent_lit/CheckMod9.py
~~~

The first checks the archived orbits, 313 signed pairs and 626 triples, the 38 weighted counts, block coverage and the smaller search overlap. The second checks 18 polynomial cases modulo 9. The quick suite also rebuilds the 625 centre records from the 125 orbits in the box and compares both the CSV rows and the JSON summary in a temporary copy. These checks establish witness validity. Completeness of the $T=38$ count depends on the [factor search](../research/phase_12/Numerical_Experiments.md).

### Optional full replay

Use a **disposable copy** of [phase_12](../research/phase_12/) as the working directory. The search and analysis overwrite tables and the plot in that copy. Keep the original files for comparison. We used PowerShell 7.7 with .NET 11 and UInt128, Python 3.12.10, SciPy 1.18.0, NumPy 2.5.0 and Matplotlib 3.11.0. The figure uses Microsoft YaHei or Noto Sans CJK SC. The Windows tangent check also uses the .NET Framework 4.x C# compiler.

~~~powershell
pwsh -NoProfile -File scripts/run.ps1 -T 38 -Threads 1
python -B scripts/analysis12.py 38
python -B scripts/centres.py
python -B scripts/figure.py
python -B scripts/verify.py
pwsh -NoProfile -File scripts/check_tangents.ps1
~~~

The release replay reproduced the 64 search blocks and 157 orbits with no vertical cutoff. The analysis also checks a direct square scan at $T=9$. Compare the regenerated [T38 files](../research/phase_12/checks/T38/) with the untouched checkout, allowing for line endings, floating-point rounding and font differences. The machine-word implementation stops at $T=38$.

All four [mod-13 tangent modes](../research/phase_12/agent_lit/DoubleTangent.md) gave zero survivors with the full test. The weaker final test shares the initial filter and leaves one candidate, treated in [XII.4](../research/phase_12/proofs/Two_Tangents.md). Its output is compared with the saved reference. The separate Filter.cs cross-check of 231,686,832 cases compiled successfully. Its reported enumeration comes from the archive and was not repeated for this release.
