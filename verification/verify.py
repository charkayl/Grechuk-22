"""Verify release hashes and replay selected checks in disposable copies."""
import argparse
import ast
import csv
import re
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def check_hashes():
    paths = set()
    for line in (ROOT / "SHA256SUMS").read_text("utf8").splitlines():
        digest, name = line.split("  ", 1)
        file = ROOT / name
        if name in paths or not file.resolve().is_relative_to(ROOT) or file.is_symlink():
            raise ValueError(name)
        paths.add(name)
        if hashlib.sha256(file.read_bytes()).hexdigest() != digest:
            raise ValueError(f"digest mismatch for {name}")
        if file.suffix == ".py":
            ast.parse(file.read_text("utf8"))
    for row in json.loads((ROOT / "data/results.json").read_text("utf8")):
        for key in ("source", "review"):
            if row.get(key) and row[key] not in paths:
                raise ValueError(row[key])
    with (ROOT / "data/provenance.csv").open(encoding="utf8", newline="") as stream:
        sources = list(csv.DictReader(stream))
    assert {row["public_path"] for row in sources} == {p for p in paths if p.startswith("research/")}
    source_hashes = {row["archive_sha256"] for row in sources}
    for row in sources:
        assert hashlib.sha256((ROOT / row["public_path"]).read_bytes()).hexdigest() == row["public_sha256"]
    for file in (ROOT / "research/phase_09").rglob("*.json"):
        for digest in re.findall(r'"\w*sha256": "([0-9a-f]{64})"', file.read_text("utf8")):
            assert digest in source_hashes
    cartier = ROOT / "research/phase_10_continuation/certificates/lead/cartier"
    for stem in ("f13", "low13", "all13", "one13"):
        summary = json.loads((cartier / f"{stem}_summary.json").read_bytes())
        for key in ("hits", "rows"):
            table = cartier / f"{stem}_{key}.jsonl"
            payload = b"" if table.name == "one13_hits.jsonl" else table.read_bytes()
            assert hashlib.sha256(payload).hexdigest() == summary[key + "_hash"]
    print(f"PASS {len(paths)} SHA-256 digests, provenance, IX, Cartier and result references", flush=True)


def replay(work, script, *args, compare=False):
    file = work / script
    result = subprocess.run([sys.executable, "-B", "-X", "utf8", file.name, *args],
                            cwd=file.parent, stdout=subprocess.PIPE, check=True)
    if compare:
        assert json.loads(result.stdout) == json.loads(file.with_suffix(".json").read_bytes())
    if "baseline" in args:
        assert b"4000 38 37 150" in result.stdout.splitlines()
    if script.endswith("verify_small_orbits.py"):
        assert b"small direct comparisons 3192 systems 648" in result.stdout
    if script.startswith("phase_15/"):
        stem = "identities" if file.stem == "check_identities" else file.stem
        reference = work / "phase_15/checks" / (stem + ".expected.txt")
        assert result.stdout.decode("utf8").splitlines() == reference.read_text("utf8").splitlines(), script
    if script.startswith("phase_14/"):
        stem = {"blind_check": "blind"}.get(file.stem, file.stem)
        reference = work / "phase_14/checks" / (stem + ".expected.txt")
        if reference.exists():
            lines = result.stdout.decode("utf8").splitlines()
            expected = reference.read_text("utf8").splitlines()
            if stem == "audit_large":
                lines = lines[lines.index(expected[0]):-1]
            assert lines == expected, script
        if stem == "zero_series":
            assert result.stdout.split() == [b"40345833000115845189185", b"40345833000115845267674", b"37324800"]
    print("PASS", script, *args, flush=True)


def rebuild_sieves(work):
    # Only recompute statistics from the archived records. No native scan.
    for phase, subfolder in (("stats", "checks"), ("final_stats", "checks/final")):
        folder = Path("phase_14") / subfolder
        files = list((work / folder).glob("*.csv")) + [work / folder / "stats.json"]
        assert len(files) == (6 if phase == "stats" else 7)
        for item in files:
            item.unlink()
        replay(work, f"phase_14/scripts/{phase}.py")
        for item in files:
            ref = ROOT / "research" / folder / item.name
            if item.suffix == ".csv":
                assert item.read_text("utf8").splitlines() == ref.read_text("utf8").splitlines(), item
            else:
                assert json.loads(item.read_bytes()) == json.loads(ref.read_bytes()), item


def rebuild_boxes(work):
    # Preserve the reference outside the temporary copy. Remove the generated
    # files in that copy so that a no-op cannot pass the comparison.
    for bound in (50, 64, 80, 90, 100):
        base = Path(f"phase_13/checks/T{bound}")
        outputs = ("counts.csv", "orbits.csv", "edges.csv", "T160_witness.csv",
                   "enriched.csv", "stats.json")
        for name in outputs:
            (work / base / name).unlink()
        replay(work, "phase_13/scripts/count.py", str(bound))
        for name in outputs:
            actual = (work / base / name).read_text("utf8")
            expected = (ROOT / "research" / base / name).read_text("utf8")
            if name.endswith(".json"):
                assert json.loads(actual) == json.loads(expected), base / name
            else:
                assert actual.splitlines() == expected.splitlines(), base / name


def phase15(work, full):
    table = work / "phase_15/checks/witnesses.csv"
    assert table.read_bytes() == (work / "phase_14/checks/final/witnesses.csv").read_bytes()
    scripts = ["check_identities", "homogeneous", "prime_phases", "tubes", "secant_seed", "secant_sharp"]
    if full:
        scripts.extend(["final_crosscheck", "moving", "secant", "secant_free"])
    for stem in scripts:
        replay(work, f"phase_15/scripts/{stem}.py")


def main():
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        raise SystemExit("Enable Python assertions, including in child processes.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["hashes", "phase15", "quick", "core", "extended"], nargs="?", default="quick")
    mode = parser.parse_args().mode
    check_hashes()
    if mode == "hashes":
        return
    with tempfile.TemporaryDirectory(prefix="grechuk22-") as temp:
        work = Path(temp) / "research"
        shutil.copytree(ROOT / "research", work,
                        ignore=shutil.ignore_patterns(".git", ".lake", ".venv", "__pycache__"))
        phase15(work, mode != "quick")
        if mode == "phase15":
            print("PASS", mode)
            return
        replay(work, "pell_audit/check_certificate.py")
        replay(work, "cross_stage/verify_cross_checks.py")
        replay(work, "phase_02/experiments.py", "certificates")
        replay(work, "phase_02/experiments.py", "baseline", "--bound", "4000")
        replay(work, "phase_04/certificates/reproduce.py")
        replay(work, "phase_04/certificates/degree28/verify_incidence_witness.py")
        for stem in ("predecessors", "primitive"):
            replay(work, "phase_08/certificates/lead/" + stem + ".py", compare=True)
        replay(work, "phase_10/replay_kernel.py")
        replay(work, "phase_11/checks/verify.py")
        replay(work, "phase_12/scripts/verify.py")
        replay(work, "phase_12/agent_lit/CheckMod9.py")
        tables = work / "phase_12/checks/T38"
        centres = tables / "centres.csv"
        summary = tables / "centres.json"
        expected_rows = centres.read_text("utf8").splitlines()
        expected_summary = json.loads(summary.read_bytes())
        assert len(expected_rows) == 626
        centres.unlink()
        summary.unlink()
        replay(work, "phase_12/scripts/centres.py")
        assert centres.read_text("utf8").splitlines() == expected_rows
        assert json.loads(summary.read_bytes()) == expected_summary
        for stem in ("verify", "census_check", "verify_small_orbits", "trace_mod9", "check_moving_moduli"):
            replay(work, f"phase_13/scripts/{stem}.py")
        replay(work, "phase_13/scripts/verify_laurent_seed.py", "--selftest")
        for stem in ("verify", "blind_check", "crosscheck", "zero_series"):
            replay(work, f"phase_14/scripts/{stem}.py")
        replay(work, "phase_14/audit_witness.py")
        prefix = "phase_10_continuation/certificates/"
        replay(work, prefix + "review/real12_fraction.py", "../compute/center.txt")
        folder = work / prefix / "lead/cartier"
        expected = folder / "ranks.json"
        expected.rename(folder / "reference.json")
        replay(work, prefix + "lead/cartier/ranks.py")
        assert json.loads(expected.read_bytes()) == json.loads((folder / "reference.json").read_bytes())
        if mode in {"core", "extended"}:
            replay(work, "phase_14/audit_large.py", "--list-new")
            rebuild_sieves(work)
            rebuild_boxes(work)
            replay(work, "cross_stage/verify_degree_five.py")
            replay(work, "phase_03/verify_pole_maps.py")
            for phase in ("05", "06", "09"):
                replay(work, f"phase_{phase}/replay.py")
        if mode == "extended":
            for stem in ("trace_zero", "normal_cone", "replay_selected"):
                replay(work, f"phase_13/scripts/{stem}.py")
            for stem in ("algebraic_sextic", "dyadic", "triadic"):
                replay(work, f"phase_03/verify_{stem}.py")
            replay(work, "phase_07/replay.py")
            for batch in ("C42", "C43", "C44", "C48", "C53"):
                replay(work, prefix + "compute/" + batch + "/verify.py")
            replay(work, prefix + "compute/C56/certificate.py")
    print("PASS", mode)


if __name__ == "__main__":
    main()
