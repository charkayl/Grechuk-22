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
| quick | Pell irreducibility certificate, joint identities, II congruences and 150 triples through absolute x of 4000, IV valuation tables and degree-28 witness, two VIII predecessor samples, 14X kernel diagnostics, X real contraction inequalities and four rank matrices, XI sample and local checks |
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

- The release run passed the extended suite of 27 invocations and six Lean source checks. The suite does not execute every archived script. Individual commands in historical manuscripts may assume files outside the public selection. Use the driver above for this edition.
- V reads the independent search counts. VI checks 24 inherited rows. VII verifies six raw residue arrays with 12 bytes per row and selected hits. Replaying a table does not independently regenerate its entire search space. The optional C# rebuilds, the large sieve and elimination searches, the full Cartier enumeration, historical PARI computations and external Lean projects were not rerun. SageMath is unnecessary for the release suite.
- The IV and VI optional C# branches target the Windows .NET Framework compiler. Some standalone Python programs write beside their input, use historical assumptions, or require optional numerical packages. Inspect the relevant script and run in a disposable copy. No support is claimed for legacy commands outside the driver.
- Expected text tables contain selected mathematical outputs used in comparisons. Run logs, environments, executable binaries and dependency trees are excluded. The empty one13 hit stream is represented by the SHA-256 of zero bytes in its summary. No placeholder is needed.
- Embedded IX hashes identify **archival** inputs. The [provenance table](../data/provenance.csv) resolves them to the public copies, where machine-specific metadata has been stripped. The [manifest](../SHA256SUMS) protects the public bytes. A matching digest establishes integrity relative to the manifest. Source authenticity requires a trusted release reference.
- If a check fails, report the exact script, version, system, first differing row and arithmetic domain. Redact personal information. See [review instructions](../CONTRIBUTING.md).

## Phase XI standalone replay

From the repository root run `python -B research/phase_11/checks/verify.py`. The same check is included in quick, core and extended modes. It regenerates the sample in a temporary directory, compares all 86 ordered triples with $\lvert x\rvert\le600$ and the 137 groups checked after exclusions, and repeats the archived slope and local case checks. The sample maxima do not establish a uniform bound.

The offline check compares 18 recorded hash pairs against the source inventory. At release preparation, the original bytes of all 34 listed external Git blobs were also checked against that inventory. The external proofs were not rebuilt. The six Lean files in the earlier phases were rechecked. Phase XI adds written arguments and Python checks only.
