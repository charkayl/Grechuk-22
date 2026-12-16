"""Verify the independent pole enumeration, including fibres on the normalized special curve."""
from collections import Counter
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import tempfile

from laurent_lifts import transverse
from sextic_reductions import ROOT, mul, recover, solve

P = 13
HERE = Path(__file__).resolve().parent


def trim(f):
    f = list(f)
    while f and f[-1] == 0:
        f.pop()
    return f


def gcd13(f, g):
    f, g = trim(f), trim(g)
    while g:
        u = pow(g[-1], -1, P)
        while len(f) >= len(g):
            d = len(f) - len(g)
            v = f[-1] * u
            for i, a in enumerate(g):
                f[i+d] = (f[i+d] - v*a) % P
            f = trim(f)
        f, g = g, f
    return f


def target_points():
    for x in range(P):
        for y in range(P):
            for z in range(P):
                if (x**3 + y*y*z + z*z - 2) % P == 0:
                    yield x, y, z, 1
    yield 0, 0, 1, 0
    for t in range(P):
        yield t, 1, (-t**3) % P, 0


def fibre_length(forms, point):
    j = next(j for j, v in enumerate(point) if v)
    common = []
    at_infinity = 7
    for i in range(4):
        f = trim([(point[j]*a-point[i]*b) % P for a, b in zip(forms[i], forms[j])])
        if f:
            at_infinity = min(at_infinity, 7-len(f))
            common = gcd13(common, f)
    return len(common)-1 + at_infinity


def verify(lines):
    quadrics = Counter()
    ranks = Counter()
    maximum = Counter()
    targets = list(target_points())
    seen = set()
    counts = []
    for line in lines:
        if line.startswith('COUNT'):
            counts.append(line.strip())
            continue
        tag, h, k, *entries = line.split()
        assert tag == 'MAP'
        h, k = int(h), int(k)
        x, y, z = [list(map(int, row.split(','))) for row in entries]
        quad = [-h % P, 0, 1]
        w = mul(quad, mul(quad, quad))
        x2, y2, z2 = [mul(f, f) for f in (x, y, z)]
        assert all((a+b+c-2*d) % P == 0 for a,b,c,d in
                   zip(mul(x2,x),mul(y2,z),mul(z2,w),mul(w,mul(w,w))))
        rhs = [-(zz+3*k*zx+3*k*k*xx-k**3*yy) % P
               for zz,zx,xx,yy in zip(z2,mul(x,z),x2,y2)]
        tail = solve([mul(w,u) for u in (x,y,z,w)],rhs)
        assert tail is not None and tail[1] == 0
        quadrics[(k,*tail)] += 1
        data = dict(X=x,Y=y,Z=z,H=quad)
        rank, lam = transverse(data)
        assert rank == 9 and lam != 0
        ranks[h,rank] += 1
        lens = [fibre_length([x,y,z,w],pt) for pt in targets]
        maximum[h,max(lens)] += 1
        for pt,ell in zip(targets,lens):
            if ell >= 3:
                seen.add(((k,*tail),pt,ell))
    assert ranks == {(1,9):12,(2,9):18}
    assert maximum == {(1,2):12,(2,2):18} and not seen
    assert quadrics == recover()[1] and all(n==1 for n in quadrics.values())
    print(*counts, sep='\n')
    print('intrinsic quadrics',len(quadrics),'ranks',sorted(ranks.items()))
    print('maximal fibre length over rational target points',sorted(maximum.items()))
    print('triple or higher',sorted(seen))
    return maximum,seen


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--rebuild',action='store_true')
    args=parser.parse_args()
    saved=(HERE/'finite_pole_maps.txt').read_text().splitlines()
    if args.rebuild:
        csc=shutil.which('csc') or os.path.join(os.environ.get('WINDIR','.'),
            'Microsoft.NET','Framework64','v4.0.30319','csc.exe')
        with tempfile.TemporaryDirectory() as tempdir:
            exe=Path(tempdir)/'PoleSieve.exe'
            subprocess.run([csc,'/nologo','/optimize+','/out:'+str(exe),str(HERE/'PoleSieve.cs')],check=True)
            actual=subprocess.check_output([str(exe)],text=True).splitlines()
        assert actual == saved
    verify(saved)
