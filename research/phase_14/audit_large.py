"""Independent read-only audit. No DLLs, third-party packages or search imports.

python -B audit_large.py
python -B audit_large.py --cache --list-new
"""

import argparse
import csv
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import product
import json
from math import gcd, isqrt, prod
from pathlib import Path
from struct import unpack_from


ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / "phase_13/checks/T100/orbits.csv"
LIMITS = (10**7, 10**8, 5*10**8, 10**9, 2*10**9)
HEIGHTS = (100, 120, 140, 160, 200)
MAX = 200


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def right_end(t):
    a, b = 0, t**4+1
    while b-a > 1:
        mid = (a+b)//2
        if 4*mid**3 <= t**12+8:
            a = mid
        else:
            b = mid
    return b


LEFT, RIGHT = -MAX**4, right_end(MAX)
# The historical sweep ended on a block boundary, beyond right_end(100).
OLD_LO, OLD_HI = -100**4, 63_045_632
GOOD = {a for a in range(20) if a % 4 != 3 and a % 5 != 4}


def check_masks():
    for m, base, rem in ((16, 4, 3), (5, 5, 4)):
        require(not any((x**3+y*y*z+z*z-2) % m == 0
                        for x in range(rem, m, base)
                        for y in range(m) for z in range(m)), ("residue mask", m))
    require(sum(1 << r for r in {i*i % 64 for i in range(64)})
            == 0x202021202030213, "mod 64 mask")


def validate(row, lo, hi):
    x, y, u, v = row
    require(all(type(a) is int for a in row), row)
    require(lo <= x < hi and x % 20 in GOOD and 0 <= y <= MAX**3, row)
    D = y**4 - 4*x**3 + 8
    root = isqrt(D)
    require(root > 0 and root**2 == D and (root-y*y) % 2 == 0, row)
    require((u, v) == ((y*y-root)//2, (y*y+root)//2), row)
    require(u*v == x**3-2 and u+v == y*y and 0 < abs(u) <= v <= 2*MAX**6, row)
    for z in (-u, -v):
        require(x**3 + y*y*z + z*z == 2, (row, z))
    return tuple(row)


def old_rows():
    selected = set()
    with OLD.open(encoding="utf-8-sig", newline="") as src:
        for obj in csv.DictReader(src):
            row = tuple(int(obj[k]) for k in ("x", "y", "u", "v"))
            if row[1] <= MAX**3:
                require(row not in selected, ("duplicate historical witness", row))
                selected.add(validate(row, OLD_LO, OLD_HI))
    print("historical x interval", OLD_LO, OLD_HI, "selected", len(selected), digest(OLD))
    return selected


def read_blocks(name, readers):
    large = name == "bigblocks"
    folder = ROOT / name
    version = digest(ROOT/"scripts/smooth.c")
    if large:
        version = digest(ROOT/"scripts/bucket.c") + version
    if folder.is_dir():
        paths = sorted(folder.glob("*.json"), key=lambda f: int(f.stem.split("_")[0]))
        records = zip(paths, readers.map(Path.read_bytes, paths))
    else:
        lines = (ROOT / (name + ".jsonl")).read_bytes().splitlines()
        paths = [Path("{}_{}.json".format(*json.loads(raw)[:2])) for raw in lines]
        records = zip(paths, lines)
    require(len(paths) == (4975 if large else 4976), name)
    end, seen, emissions, bucket = LEFT, set(), [], []
    totals = Counter()
    block_hash = sha256()
    require(not list(folder.glob("*.tmp")), ("unfinished", folder))
    for path, raw in records:
        a, b, ver, counts, rows, meta = json.loads(raw)
        require(path.name == f"{a}_{b}.json" and a == end and a < b <= RIGHT, path)
        require(ver == version and b-a <= 2**19, ("source version", path))
        if large:
            require(b == min(a+2**19, RIGHT) and 0 <= meta <= 180000, path)
            bucket.append(meta)
        n, nf, nd, nhit = counts
        width, tail = divmod(b-a, 20)
        expected = len(GOOD)*width + sum((a+i) % 20 in GOOD for i in range(tail))
        require(n == expected and 0 <= nf <= n and nd >= nhit >= len(rows), path)
        require(nhit <= 4096 and rows == sorted(rows), path)
        records = {validate(row, a, b) for row in rows}
        require(len(records) == len(rows) and not seen.intersection(records), path)
        emissions.append((nhit, records, path.name))
        seen.update(records)
        totals.update(dict(enumerate(counts)))
        end = b
        block_hash.update(raw + b"\n")
    require(end == RIGHT, ("incomplete", name, end, RIGHT))
    print(name, "files", len(paths), "interval", LEFT, RIGHT, "orbit count", len(seen),
          "counter sums", tuple(totals[i] for i in range(4)),
          "bucket (sum,min,max)", (sum(bucket), min(bucket), max(bucket)) if bucket else "-")
    print(name, "ordered input JSON + LF sha256", block_hash.hexdigest())
    return seen, emissions


def prime_table(n):
    # Eratosthenes, independent of the search's cubic-root algorithms.
    flags = bytearray(b"\1")*(n+1)
    flags[:2] = b"\0\0"
    for i in range(2, isqrt(n)+1):
        if flags[i]:
            flags[i*i::i] = bytes((n-i*i)//i+1)
    return [p for p, ok in enumerate(flags) if ok]


def factor(n, primes):
    rem = abs(n)
    parts = []
    for p in primes:
        if p*p > rem:
            break
        while rem % p == 0:
            parts.append(p)
            rem //= p
    if rem != 1:
        parts.append(rem)
    require(prod(parts) == abs(n), ("factorization", n))
    return parts


def count_primes(n):
    """Exact counts of primes and of primes 2 mod 3, without sieving up to n."""
    h = isqrt(n)
    vals = [n//i for i in range(1, h+1)] + list(range(n//h-1, 0, -1))
    # For v in vals count integers in [2,v] of residues 1 and 2 mod 3.
    one = {v: (v+2)//3-1 for v in vals}
    two = {v: (v+1)//3 for v in vals}
    for p in range(2, h+1):
        if p == 3:
            continue
        cls = one if p % 3 == 1 else two
        if cls[p] == cls[p-1]:
            continue
        a0, b0 = one[p-1], two[p-1]
        for v in vals:
            if v < p*p:
                break
            u = v//p
            a, b = one[u]-a0, two[u]-b0
            if p % 3 == 2:
                a, b = b, a
            one[v] -= a
            two[v] -= b
    return one[n]+two[n]+int(n >= 3), two[n]


def verify_cache_table(raw, low, high, known, primes):
    count = len(raw)//8
    def read(i):
        return unpack_from("<II", raw, i*8)
    for i in {k*(count-1)//64 for k in range(65)}:
        p, x = read(i)
        require(low <= p < high and x < p and (x**3-2) % p == 0, (low, i, p, x))
        require(factor(p, primes) == [p], ("sample composite", p))
    for p in (p for p in known if low <= p < high):
        l, r = 0, count
        while l < r:
            i = (l+r)//2
            if read(i)[0] < p:
                l = i+1
            else:
                r = i
        residues = set()
        while l < count and read(l)[0] == p:
            x = read(l)[1]
            require(x < p and (x**3-2) % p == 0 and x not in residues, (p, x))
            residues.add(x)
            l += 1
        require(known[p] <= residues, ("missing witness roots", p, known[p]-residues))


def manifest(known, primes, cached):
    file = ROOT/"checks/prime_manifest.json"
    data = json.loads(file.read_bytes())
    npr = nroot = triple = 0
    end = LIMITS[0]+1
    version = digest(ROOT/"scripts/bucket.c") + digest(ROOT/"scripts/smooth.c")
    if cached:
        small = (ROOT/".build/roots").read_bytes()
        require(sha256(small).hexdigest() ==
                "2dc84caa2b026b3f9300a77669880b3b267dac1de67451102e7eef5d1709c221",
                "small cache")
        verify_cache_table(small, 2, end, known, primes)
    for lo, hi, s, k, n, h in data:
        require(lo == end and hi == min(end+25_000_000, LIMITS[-1]+1), (lo, hi))
        require(0 < k <= 2_000_000 and 0 <= 3*h <= k and k-2*h <= n, (lo, k, n, h))
        if cached:
            f = ROOT/".build/primes"/f"{lo}.bin"
            raw = f.read_bytes()
            require(json.loads(f.with_suffix(".json").read_bytes()) ==
                    [lo, hi, version, s, k, n, h], ("cache metadata", lo))
            require(sha256(raw).hexdigest() == s and len(raw) == 8*k, ("cache digest", lo))
            verify_cache_table(raw, lo, hi, known, primes)
        npr += n
        nroot += k
        triple += h
        end = hi
    require(end == LIMITS[-1]+1, "prime coverage")
    a, b = count_primes(LIMITS[-1])
    c, d = count_primes(LIMITS[0])
    require((a-c, b-d) == (npr, nroot-3*triple), ("prime totals", a, b, c, d))
    print("manifest", digest(file), "chunks", len(data), "primes, single, triple, roots",
          npr, nroot-3*triple, triple, nroot, "cache checks", cached)
    if cached:
        print("cache witness primes, (p,root) pairs", len(known),
              sum(map(len, known.values())), "sampled indices", 65*(len(data)+1))


def in_box(point, t):
    return abs(point[0]) <= t**4 and point[1] <= t**3


def number(points):
    return sum(1+int(y != 0) for x, y, u, v in points)


def check_emissions(emissions, factors, bound):
    for k, rows, name in emissions:
        expected = sum(1+int(abs(row[2]) != row[3] and max(factors[row]) <= bound)
                       for row in rows)
        require(k == expected, ("raw multiplicity", name, k, expected))


def check_final(prev, second, factors):
    folder = ROOT/"checks/final"
    def read(name):
        with (folder/name).open(encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))
    all_rows = prev | second
    seen = set()
    maximum = {}
    for item in read("witnesses.csv"):
        row = tuple(int(item[k]) for k in ("x", "abs_y", "u", "v"))
        x, y, u, v = row
        require(row in all_rows and row not in seen, row)
        seen.add(row)
        a, b = factors[row]
        for key, parts in [("factors_u", a), ("factors_v", b)]:
            require(item[key] == ("*".join(map(str, parts)) or "1"), (row, key))
        maximum[row] = min(max(a, default=1), max(b, default=1))
        values = (-u, -v, int(row in prev), int(row in second),
                  maximum[row], gcd(u, v), len(set(a+b)))
        fields = ("z1", "z2", "old", "smooth", "min_Pmax", "gcd", "omega")
        require(tuple(int(item[key]) for key in fields) == values, row)
    require(seen == all_rows, "final witness omission")
    cutoffs = read("cutoffs.csv")
    require([(int(i["T"]), int(i["B"])) for i in cutoffs]
            == list(product((38,)+HEIGHTS, (220000,)+LIMITS)), "cutoff intervals")
    for entry in cutoffs:
        t, bound = int(entry["T"]), int(entry["B"])
        box = {r for r in all_rows if in_box(r, t)}
        smooth = {r for r in box if maximum[r] <= bound}
        require((number(smooth), number((prev & box) | smooth), number(smooth-prev)) ==
                tuple(int(entry[k]) for k in ("smooth", "combined", "new_x")), entry)
    for name, heights in [("counts.csv", list(range(1, 201))),
                          ("shells.csv", [38, 50, 64, 80, 90, 100, 120, 140, 160, 200])]:
        entries = read(name)
        require([int(i["T"]) for i in entries] == heights, name)
        prior = set()
        for t, item in zip(heights, entries):
            full = {r for r in all_rows if in_box(r, t)}
            box = full if name == "counts.csv" else full-prior
            values = [number(box), len(box), number(r for r in box if r[0]<0),
                      number(r for r in box if not r[0]), number(r for r in box if r[0]>0),
                      number(box & prev), number(box & second),
                      number(r for r in box if maximum[r] <= 220000)]
            fields = ("N", "orbits", "neg", "zero", "pos", "old", "smooth", "smooth220k")
            require(values == [int(item[k]) for k in fields], item)
            if name == "counts.csv":
                require(number(full-prior) == int(item["witness_increment"]), item)
            prior = full
    print("matched final witnesses, 36 cutoffs, 200 cumulative and 10 shell integer rows")


def main(args):
    check_masks()
    prev = old_rows()
    with ThreadPoolExecutor(max_workers=6) as readers:
        first, em1 = read_blocks("blocks", readers)
        second, em2 = read_blocks("bigblocks", readers)
    all_rows = prev | first | second
    require(len({r[:2] for r in all_rows}) == len(all_rows), "duplicate (x,abs_y)")
    require(first <= second, "first round not recovered")
    require({r for r in second if OLD_LO <= r[0] < OLD_HI} <= prev, "historical mismatch")
    max_factor = max(r[3] for r in all_rows)
    primes = prime_table(isqrt(max_factor))
    allowed = [p for p in primes[:100] if p % 3 != 1 or pow(2, (p-1)//3, p) == 1]
    require(len(allowed) >= 20 and prod(allowed[:20]) > MAX**12+2, "19-prime row bound")
    largest, factors = {}, {}
    known = defaultdict(set)
    for row in sorted(all_rows):
        a, b = (factor(z, primes) for z in row[2:])
        factors[row] = a, b
        largest[row] = (max(a, default=1), max(b, default=1))
        for p in a+b:
            if p <= LIMITS[-1]:
                known[p].add(row[0] % p)
    for pool, bound in [(first, LIMITS[0]), (second, LIMITS[-1])]:
        require(pool == {r for r in all_rows if min(largest[r]) <= bound},
                ("smoothness mismatch", bound))
    check_emissions(em1, largest, LIMITS[0])
    check_emissions(em2, largest, LIMITS[-1])
    check_final(prev, second, factors)
    manifest(known, primes, args.cache)
    additions = second - (prev | first)
    xs = {r[0] for r in additions}
    require(len(xs) == len(additions) and xs.isdisjoint(r[0] for r in prev | first),
            "repeated x among additions")
    print("distinct fresh x", len(xs), "min cutoff for historical misses",
          min(min(largest[row]) for row in prev-second))
    print("first, second, prev, union, additions, recovered historical, still absent",
          len(first), len(second), len(prev), len(all_rows), len(additions),
          len((second-first) & prev), len(prev-second))
    print("new regions (x side, abs_y above 100^3)", sorted(Counter(
        ("left" if r[0] < OLD_LO else "right", r[1] > 100**3)
        for r in additions).items()))
    if args.list_new:
        print("x y u v min_Pmax")
        for row in sorted(additions):
            print(*row, min(largest[row]))
    print("T  B  smooth_signed  union_signed  union_orbits  x_neg  x_zero  x_pos  triples")
    for t in HEIGHTS:
        region = {r for r in all_rows if in_box(r, t)}
        for bound in LIMITS:
            smooth = {r for r in region if min(largest[r]) <= bound}
            joined = smooth | (prev & region)
            by_sign = [number(r for r in joined if (r[0] > 0)-(r[0] < 0) == side)
                       for side in [-1, 0, 1]]
            triples = {(x, yy, z) for x, y, u, v in joined for yy in {y, -y} for z in (-u, -v)}
            require(len(triples) == 2*number(joined), (t, bound, "triple count"))
            print(t, bound, number(smooth), number(joined), len(joined), *by_sign, len(triples))
        fresh = {r for r in additions if in_box(r, t)}
        print("added", t, number(fresh), "left, right", number(r for r in fresh if r[0]<OLD_LO),
              number(r for r in fresh if r[0]>=OLD_HI))
    print("PASS: audited witnesses and metadata only. No independent x sweep.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cache", action="store_true", help="verify existing binary caches too")
    parser.add_argument("--list-new", action="store_true", help="list additions absent from baseline")
    main(parser.parse_args())
