# Reproducing the release

Run in the repository root after checkout. Python 3.12.10 on Windows x86-64 was used for release checks. Use assertions. Avoid `-O` and `PYTHONOPTIMIZE`. The driver runs in a temporary copy, performs no package installation and uses the active Python interpreter.

```sh
python -B verification/verify.py hashes
python -B verification/verify.py quick
python -B verification/verify.py core
```

The standard modes are cumulative. The separate [Phase XV](#phase-xv) command checks hashes and just that phase. The extended mode adds python-flint and SymPy with mpmath. In a fresh Python 3.12 environment run

```sh
python -m pip install -r verification/requirements.txt
python -B verification/verify.py extended
```

| Mode | Checks actually performed |
|---|---|
| hashes | All listed files except the manifest itself, Python syntax, index paths, public provenance, IX embedded archive references and Cartier table digests |
| quick | Pell irreducibility certificate, joint identities, II congruences and 150 triples through absolute x of 4000, IV valuation tables and degree-28 witness, two VIII predecessor samples, 14X kernel diagnostics, X real contraction inequalities and four rank matrices, XI sample and local checks, XII witness tables, mod-9 identities and 625 centre rows, XIII block coverage, census, orbit, mod-9 and Laurent checks, XIV witnesses, algebra, mod-13 checks and the homogeneous series, six XV checks |
| core | Checks the other four XV calculations and both XIV sieves, rebuilds their 13 tables and the five XIII box tables, and adds J1 finite exclusions, III pole maps, V model and residual checks, VI two independent mod-7 checks and mod-13 data, IX exact table and predecessor checks |
| extended | Adds III algebraic specialization and 2-adic and 3-adic tables, VII mod-13 and mod-19 CRT rows and hits, C42–44, C48, C53 and C56 checks, XIII trace, normal cone and selected FLINT replays |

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

- The release run passed the extended suite of 62 top-level invocations and six Lean source checks. The suite does not execute every archived script. Individual commands in historical manuscripts may assume files outside the public selection. Use the driver above for this edition.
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

## Phase XIII

The ordinary suite uses only local files. Start at the repository root with assertions enabled. Quick mode validates 1,252 contiguous block records against the digest of the C source, checks witnesses by substitution, and tests the small Pell orbits, congruences and negative Laurent examples. Core mode regenerates six files at each of $T=50,64,80,90,100$ in a temporary copy and compares all 30 with the release. Extended mode adds the trace-zero elimination, the 26 nonzero vectors modulo 3 in XIII.60, and 13 subprocess checks in the selected replay. Some subprocesses check execution only. See [the detailed scope](../research/phase_13/Reproduction.md).

For the main Phase XIII checks alone, run these commands in an environment with the dependencies pinned above.

```sh
python -B research/phase_13/scripts/verify.py
python -B research/phase_13/scripts/census_check.py
python -B research/phase_13/scripts/replay_selected.py
python -B research/phase_13/scripts/trace_zero.py
python -B research/phase_13/scripts/normal_cone.py
```

The independent FLINT sample refactored 7,859 values of $x$, including all 358 distinct hit coordinates, testing 506,210 signed divisors. All matched. This verifies the sample. The complete enumeration claim still relies on the [original kernel and reduction](../research/phase_13/Numerical_Experiments.md). A fresh scan of the full interval was not run for this release.

### Additional release checks

From [the phase directory](../research/phase_13/) the following optional commands reproduce the two finite-field runs and the density enclosure. Their text outputs matched the archived numerical results.

```sh
python -B agent_analytic/Pencil_F13.py
python -B scripts/sections_replay.py
python -B scripts/singular.py 10000000
```

The optional `python -B scripts/public_compare.py` fetches a [pinned external table](../research/phase_13/checks/public_compare.json), verifies its digest, parses it as data and compares the result with the archived summary. It was tested separately. No external CSV is distributed.

Both C sources compiled in an isolated Windows x86-64 directory with Zig 0.14.1. The search kernel passed 4,960 modular multiplication tests and a direct divisor comparison for $-256\le x\le256$ at three sieve cutoffs. Zig warns that the comparison with $2^{64}$ is always true in the 64-bit specialization. This selects the intended 12-base branch. The wider specialization retains the 13-base branch. To repeat the small test, follow [the build instructions](../research/phase_13/Numerical_Experiments.md) through compilation in a disposable copy, then run `python -B agent_geo/scan_smoke.py` and `python -B -c "import sys; sys.path.insert(0,'scripts'); import scan; scan.verify_arithmetic()"`.

The separate norm sieve was compiled only. Other optional research scripts and searches outside the stated checks were not rerun. No positive Laurent certificate is known. The six Lean files recompiled for this release belong to earlier phases.

## Phase XIV

Run `python -B verification/verify.py quick` at the repository root. For the signed pairs alone use `python -B research/phase_14/scripts/verify.py`. It uses integer arithmetic to check each row of the [final CSV](../research/phase_14/checks/final/witnesses.csv), both roots and both signs, 550 orbits, 549 distinct x values and all 200 rows of [the cumulative table](../research/phase_14/checks/final/counts.csv). Only heights through 100 inherit complete enumeration. The two prediction digests establish consistency with the archive. They do not independently establish when the predictions were made.

Quick mode also runs the first-pass witness audit, two algebraic checks and the [integer program](../research/phase_14/scripts/zero_series.py) extracted from the [zero-level audit](../research/phase_14/Zero_Series_Audit.md). The periodic Gauss sum comparison uses floating point. The finite checks do not certify the analytic or geometric arguments.

Core mode checks 4,976 first-pass and 4,975 second-pass records with [an independent reader](../research/phase_14/audit_large.py). The [first](../research/phase_14/blocks.jsonl) and [second](../research/phase_14/bigblocks.jsonl) JSONL tables preserve left-closed, right-open intervals. The last field is null in pass one and a bucket count in pass two. See [provenance conventions](../docs/research_overview.md). The suite also rebuilds 11 CSV files and two JSON summaries in a disposable copy, then compares all values with the archive.

### Additional release checks

From the [phase directory](../research/phase_14/), `python -B audit_model.py` uses SciPy 1.18.0 for the numerical model. This separate check reproduced the [stored output](../research/phase_14/checks/audit_model.expected.txt). Both native libraries were rebuilt with Zig 0.14.1 on Windows x86-64. The small-prime root table was regenerated and checked. Both libraries reproduced the first-pass counts and 100 orbits on the block $[-385280,139008)$. The first large-prime chunk matched its archived digest and a bucket sample was checked.

The release run did not repeat the two full sweeps or rebuild all large-prime caches. The [historical cache review](../research/phase_14/Audit_Large.md) describes checks made at the research stage. To repeat the optional native scans, follow the [rebuild instructions](../research/phase_14/Reproduction.md) in a disposable checkout. Separate block directories, when present, take precedence over the corresponding JSONL files. Run the verification suite in an untouched checkout.

## Phase XV

From the repository root, with Python 3.12 and the standard library, run

~~~sh
python -B verification/verify.py phase15
~~~

After the repository hash and reference checks, this mode compares the witness CSV byte for byte with Phase XIV. It runs ten programs in a temporary copy and compares every output line to its [expected values](../research/phase_15/checks). See the [individual commands](../research/phase_15/Reproduction.md).

- **Quick** includes `check_identities`, `homogeneous`, `prime_phases`, `tubes`, `secant_seed` and `secant_sharp`. These include 43 rational kernel intervals, the witness reconstruction, local tests and a floating-point diagnostic.
- **Core and extended** also run `final_crosscheck`, `moving`, `secant` and `secant_free`. These cover selected complete periods, field identities, historical point pairs and the bounded-direction graph. The two secant programs share the final intersection routine.

The finite tests do not re-enumerate the large boxes or establish any asymptotic estimate. See the [review scope](../research/phase_15/Independent_Audit.md).
