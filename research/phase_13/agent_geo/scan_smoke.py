"""Tiny independent divisor comparison. No invocation of the block driver main."""
import importlib.util
from math import isqrt
from pathlib import Path
import sys

sys.dont_write_bytecode = True
source = Path(__file__).resolve().parents[1] / "scripts" / "scan.py"
spec = importlib.util.spec_from_file_location("small_audit_scan", source)
scan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scan)

lo, hi = -256, 257
expected = []
for x in range(lo, hi):
    value = x**3 - 2
    for gap in range(1, isqrt(abs(value)) + 1):
        if abs(value) % gap:
            continue
        u = gap if value > 0 else -gap
        v = abs(value) // gap
        y = isqrt(u + v)
        if y * y == u + v:
            expected.append([x, y, u, v])

for cut in (41, 101, 997):
    row = scan.block(lo, hi, cut, scan.primesieve(cut))
    assert sorted(row["hits"]) == sorted(expected), (cut, row["hits"], expected)
    print(f"PASS tiny divisor comparison; cut={cut}; counts={row['stats']}")
