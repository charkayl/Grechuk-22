"""Recover and verify the quadrics of the archived characteristic-13 parametrizations."""
import json
from collections import Counter
from pathlib import Path

P = 13
ROOT = Path(__file__).resolve().parent.parent


def mul(f, g, p=P):
    h = [0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):
            h[i+j] += x*y
    return [x % p for x in h]


def solve(columns, rhs, p=P):
    rows = [list(row)+[v % p] for row,v in zip(zip(*columns),rhs)]
    n = len(columns)
    i = 0
    for j in range(n):
        pivot = next((l for l in range(i,len(rows)) if rows[l][j] % p), None)
        if pivot is None:
            raise ValueError("dependent columns")
        rows[i],rows[pivot] = rows[pivot],rows[i]
        inverse = pow(rows[i][j],-1,p)
        rows[i] = [u*inverse % p for u in rows[i]]
        for l in range(len(rows)):
            if l != i:
                u = rows[l][j]
                rows[l] = [(x-u*y) % p for x,y in zip(rows[l],rows[i])]
        i += 1
    if any(r[-1] for r in rows[n:]):
        return None
    return tuple(r[-1] for r in rows[:n])


def recover():
    hits = json.loads((ROOT/'compute'/'PellRound3Hits.json').read_text())
    counts = Counter()
    intrinsic = Counter()
    for hit in hits:
        x,y,z,h = (hit[s] for s in ('X','Y','Z','H'))
        w = mul(h,mul(h,h))
        x2,y2,z2 = (mul(q,q) for q in (x,y,z))
        sums = zip(mul(x2,x),mul(y2,z),mul(z2,w),mul(w,mul(w,w)))
        assert all((i+j+l-2*m) % P == 0 for i,j,l,m in sums)
        columns = [mul(w,u) for u in [x,y,z,w]]
        xz = mul(x,z)
        found = []
        for k in range(1,P):
            rhs = [-(zz+3*k*zx+3*k*k*xx-k**3*yy) % P
                   for zz,zx,xx,yy in zip(z2,xz,x2,y2)]
            answer = solve(columns,rhs)
            if answer is not None:
                found.append((k,*answer))
        assert len(found) <= 1
        if hit['type'] == 2:
            assert len(found) == int(hit['boundary'] != 'cusp')
        else:
            roots = [t for t in range(P) if sum(v*t**j for j,v in enumerate(h)) % P == 0]
            assert len(roots) == 2
            smooth_ends = all(sum(v*t**j for j,v in enumerate(y)) % P for t in roots)
            assert bool(found) == smooth_ends
        if found:
            k,a,b,c,d = found[0]
            counts[hit['type'],bool(b)] += 1
            for sign in set((b,-b % P)):
                intrinsic[k,a,sign,c,d] += 1
    return counts,intrinsic


if __name__ == "__main__":
    counts,intrinsic = recover()
    print("normalized representatives (type, b nonzero):",sorted(counts.items()))
    print("distinct normalized quadrics including both y signs:",len(intrinsic))
    for row,count in sorted(intrinsic.items()):
        print(*row, "representatives",count)
