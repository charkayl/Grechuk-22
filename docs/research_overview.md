# How to read the archive

Start with the [problem](problem_statement.md) and [main results](main_results.md). The phase folders keep proofs, computations and certificates together so their relative references remain meaningful. The public edition contains selected stable mathematical materials. Original manuscripts are predominantly in Chinese. Dates, reviews and priority claims inside a phase reflect that phase's information.

| Period in 2026 | Read first | Cross-check |
|---|---|---|
| 29 November–1 December | [I report](../research/phase_01/Phase1_Research_Report.md) and [quadratic graphs](../research/phase_01/QuadraticGraph.md) | [Pell algebra](../research/pell_audit/Algebra.md) and [geometry](../research/pell_audit/Geometry.md) |
| 2–3 December | [II proofs](../research/phase_02/Proven_Lemmas.md) | [Conflict resolution](../research/cross_stage/Contradictions_and_Gaps.md) and [joint results](../research/cross_stage/Mathematical_Relationships.md) |
| 3–6 December | [III local seeds](../research/phase_03/Genus_Zero_Sections.md) | [Nonsymmetric sextics](../research/phase_03/Nonsymmetric_Sextics.md) |
| 7–12 December | [IV proof chain](../research/phase_04/Final_Audit.md) | [Sign-off](../research/phase_04/Mathematical_Signoff.md) |
| 12–14 December | [V rigidity](../research/phase_05/Coordinate_Rigidity.md) | [V audit and corrections](../research/phase_05/Independent_Audit.md) |
| 14 December | [VI local argument](../research/phase_06/Global_Nonic_Obstruction.md) | [VI audit](../research/phase_06/Independent_Audit.md) |
| 14 December | [VII arbitrary multipliers](../research/phase_07/All_Multipliers.md) | [VII audit](../research/phase_07/Independent_Audit.md) |
| 14 December | [VIII four fibres](../research/phase_08/Four_Fiber_Dynamics.md) | [VIII audit](../research/phase_08/Independent_Audit.md) |
| 14 December | [IX counting](../research/phase_09/Integral_Point_Counting.md) | [IX audit](../research/phase_09/Independent_Audit.md) |
| 14 December | [14X square detector](../research/phase_10/Full_Spectrum.md) | [14X audit](../research/phase_10/Independent_Audit.md) |
| 15–16 December | [X continuation register](../research/phase_10_continuation/Proven_Lemmas.md) | [X audit](../research/phase_10_continuation/Independent_Audit.md) |
| 16 December | [XI sign-off](../research/phase_11/Mathematical_Signoff.md) | [XI review](../research/phase_11/Independent_Audit.md) |
| 16 December | [XII sign-off](../research/phase_12/Mathematical_Signoff.md) | [XII review](../research/phase_12/Independent_Audit.md) |
| 16–17 December | [XIII report](../research/phase_13/PhaseXIII_Report.md) | [XIII sign-off](../research/phase_13/Mathematical_Signoff.md) and [internal audit](../research/phase_13/Independent_Audit.md) |
| 17 December | [XIV report](../research/phase_14/PhaseXIV_Report.md) | [XIV register](../research/phase_14/Mathematical_Signoff.md) and [internal audit](../research/phase_14/Independent_Audit.md) |
| 17 December | [XV report](../research/phase_15/PhaseXV_Report.md) | [XV register](../research/phase_15/Mathematical_Signoff.md) and [internal audit](../research/phase_15/Independent_Audit.md) |

The two tenth-stage series both use X in their original titles. Cite the first as **14X** and the continuation as **X**, always with a path. The v0.1.0 cutoff was X.139. Phase XI revisited specific local steps. Its [extract](../research/phase_11/proofs/Local_Disc_Extract.md) preserves sections 1, 2 and 9 for context. Only the uses specified by XI.4 and XI.6 carry the new review status. Sections 3–8 remain outside the release.

The [source table](../data/provenance.csv) pairs an archived byte digest with each public file digest. Public edits include formatting, link relocation, removal of administrative text, extraction of numerical inputs and adaptation of replay entry points. An omitted target is marked 〔原档〕. Links to early literature and superseded tasks retain their historical meaning. For runnable commands use the [release guide](../verification/README.md).

The first-stage archive and IV–X dated bundles matched 809 listed input hashes at intake. The continuation's earlier pause manifest was a snapshot. Of 812 entries, 15 had subsequently changed. The release records individual source digests and the later review cutoff, without asserting that the entire live tree matched that older snapshot.

Phase XI uses the signed-off archive of 16 December 2026. Its ZIP digest is `d4f86584b2b6721d3f043736efc5c1dda2537bec6e6e75f9a2b233884b9d9449`. All 50 listed entries matched the internal manifest. The public selection omits administrative records and third-party source trees. The X.139 extract is keyed to the full source file digest in the XI historical inventory. The existing phase folders remain unchanged.

Phase XII ends at XII.6. The 16 December 2026 ZIP had SHA-256 `fe95ceaf83e9dc893b42841000028214fcbbeaa3c79f8063ef163f6556d52a86`. All 58 entries in its internal manifest matched both the snapshot and the originals. The 49 selected records preserve the mathematics with public links, Markdown delimiters and portable verification paths. The weaker tangent test regenerates its C# variant and compares the nine mathematical output lines with [the reference](../research/phase_12/checks/degree_only.expected.txt). [Provenance](../data/provenance.csv) records the source and public hashes. No earlier research folder changed.

Phase XIII uses the 17 December 2026 C23 pause snapshot, SHA-256 `12bc2c2518ad8e4035f5aafd586c0cb1652fbcd2c6aa84ba1ff4b46ede164eed`. Its 1,574 manifest entries matched the archived and working copies at intake. The 1,527 public files include mathematical outputs extracted for comparison. Machine metadata, timings, administrative notes, intermediate archives and duplicated historical source trees were omitted. The public C10 input has a new digest after metadata removal. [Provenance](../data/provenance.csv) records both digests. The search kernel retains its original bytes.

The [register](../research/phase_13/Mathematical_Signoff.md) is cumulative. For current counts use the C23 report. The latest numbered statement is XIII.60. Grades express internal assessments. Treat supporting notes outside the signed register as pending review. No Phase XIII manuscript is formally verified.

Phase XIV uses the C08 pause snapshot dated 17 December 2026, SHA-256 `64147831ddac9370b53aba92c2b2e6f5e625ce6d33cf8e9df0492ba6b06c8345`. All 10,030 listed inputs matched the archive and the original files. The 72 public files include a bilingual guide based on the report and a standalone copy of the integer check from the zero-level audit. The original register groups results by title. The descriptive XIV identifiers in [the index](../data/results.json) are editorial.

For the two JSONL files, `archive_sha256` in [provenance](../data/provenance.csv) is the archived group digest from [the numerical audit](../research/phase_14/Audit_Large.md). Concatenate original block bytes in increasing order of left endpoint, adding LF after each file. The first public group replaces elapsed times with null. The second retains the original bucket counts. Prediction texts and CSV files retain their original bytes. The registration files contain only hashes and relative names. Administrative files, binary caches, logs and user directory information are excluded.

Phase XV uses the 17 December 2026 checkpoint `XV_C10_PAUSE`, SHA-256 `36dba0c55b50e1894beee622495817d64aa30f1d1cc4464f74bbed61bb83f0f7`. The archive CRC and all 74 listed digests matched. The 65 public files include 44 research and review documents, ten Python programs, their ten mathematical reference outputs and a byte-identical copy of the XIV witness CSV. The provenance rows for `*.expected.txt` refer to the corresponding archived output by stem. Public edits cover cross-references, math delimiters, reproduction instructions, assertion guards and removal of operational material. The [register](../research/phase_15/Mathematical_Signoff.md) gives internal assessments. Its letter grades express research priorities, with no implication of peer review.
