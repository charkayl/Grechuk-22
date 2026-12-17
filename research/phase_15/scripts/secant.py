"""Integral three-intersection lines on x^3+y^2 z+z^2=2. Standard library only.
Run python -B scripts/secant.py
Keep __debug__ on. All branch decisions use Python integers.
"""
if not __debug__: raise SystemExit("Enable Python assertions")
import csv
import hashlib
import itertools
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
TABLE = HERE / 'checks/witnesses.csv'
DIGEST = 'cbf7afdeda34efa248bb06aabf6ec5ffc67c3761748f21d443462bb0df1c20f3'
MAX_B, MAX_A = 16, 64
SEEDS = ((-7, 8, 5), (26, 19, -303), (416, 149, -3943))


def F(P):
    x, y, z = P
    return x**3 + y*y*z + z*z - 2


def H(P):
    x, y, _ = P
    return max(abs(x)**3, y**4)


def neg(P):
    x, y, z = P
    return x, -y, z


def vieta(P):
    x, y, z = P
    return x, y, -y*y-z


def quotient(P):
    x, y, z = P
    return x, abs(y), min(z, -y*y-z)


def load():
    assert __debug__ and hashlib.sha256(TABLE.read_bytes()).hexdigest() == DIGEST
    with TABLE.open(newline='', encoding='utf8') as source:
        points = {(int(r['x']), sign*int(r['abs_y']), int(r[k]))
                  for r in csv.DictReader(source) for sign in [1, -1] for k in ['z1', 'z2']}
    assert len(points) == 2198
    assert all(F(P) == 0 and P != vieta(P) for P in points)
    assert points == set(map(vieta, points)) == set(map(neg, points))
    assert set(SEEDS) <= points
    return points


def add(P, d, t):
    return tuple(x + a*t for x, a in zip(P, d))


def abc(P, d):
    x, y, z = P
    a, b, c = d
    return (a**3+b*b*c, 3*x*a*a+z*b*b+2*y*b*c+c*c,
            3*x*x*a + 2*y*z*b + (y*y+2*z)*c)


def primitive(P, Q):
    diff = tuple(y-x for x, y in zip(P, Q))
    g = math.gcd(*diff)
    return g, tuple(a//g for a in diff)


def known_pairs(points):
    stats = Counter()
    lines = set()
    for P, Q in itertools.combinations(sorted(points), 2):
        g, d = primitive(P, Q)
        A, B, C = abc(P, d)
        assert A*g*g+B*g+C == 0
        if not A:
            assert B != 0
            if Q == neg(P):
                stats['neg'] += 1
            elif Q == vieta(P):
                stats['vieta'] += 1
            else:
                stats['other_binary'] += 1
                print('binary', P, Q, d)
        elif C % (A*g):
            stats['nonintegral'] += 1
        else:
            t = C//(A*g)
            assert t == -g-B//A
            R = add(P, d, t)
            assert F(R) == 0
            lines.add(tuple(sorted([P, Q, R])))
            stats['tangent' if t in [0, g] else 'triple'] += 1
    assert sum(stats.values()) == math.comb(len(points), 2)
    print('known pairs', sum(stats.values()), sorted(stats.items()))
    print('outside from two known points', sorted({P for L in lines for P in L}-points))
    return lines


def exact(P, d):
    A, B, C = abc(P, d)
    assert A and math.gcd(*d) == 1
    D = B*B - 4*A*C
    if D < 0:
        return
    r = math.isqrt(D)
    if r*r != D or (-B+r) % (2*A) or (-B-r) % (2*A):
        return
    s, t = (-B+r)//(2*A), (-B-r)//(2*A)
    L = tuple(sorted([P, add(P, d, t), add(P, d, s)]))
    assert all(F(Q) == 0 for Q in L)
    return L


def cap(P, b, m):
    """Largest S allowed by either of two necessary inequalities on |a|."""
    x, y, z = P
    w = abs(y*y+2*z)
    assert w and b > 0 and m > 0
    x, y, z = abs(x), abs(y), abs(z)
    B3 = 2*y*b**3 + 2*m + w*b*b
    B2 = 3*x*b**4
    B1 = 3*x*x*b**4
    B0 = m*m + 2*y*b**3*m + z*b**6 + 2*y*z*b**5 + w*b*b*m + m*b**4
    C1 = 3*x*x*b*b
    C0 = 2*y*z*b**3 + w*m

    def possible(s):
        return (s**6 <= ((B3*s + B2)*s + B1)*s + B0 or
                w*s**3 <= C1*s+C0)

    h, l = 1, 0
    while possible(h):
        h *= 2
    while l+1 < h:
        mid = (h+l)//2
        if possible(mid):
            l = mid
        else:
            h = mid
    assert possible(l) and not possible(h)
    return l


def trial():
    for P in SEEDS:
        hit = []
        for a in range(-999, 1000):
            for A in [-1, 1]:
                d = a, 1, A-a**3
                L = exact(P, d)
                if L:
                    hit.append((d, abc(P, d), tuple(Q[1]-P[1] for Q in L)))
                    assert L == SEEDS
        assert cap(P, 1, 1) <= 999 and len(hit) == 1
        print('seed', P, 'cap', cap(P, 1, 1), 'found', hit)


def residues(P, m):
    x, y, z = P
    return [r for r in range(m)
            if (r**6 - 2*y*r**3 + 3*x*r*r + z) % m == 0 and
               (3*x*x*r + 2*y*z - (y*y+2*z)*r**3) % m == 0]


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
QR = {p: [int(i in {j*j % p for j in range(p)}) for i in range(p)] for p in PRIMES}


def candidates(P, b, A, a0, M, n):
    """Sieve 0<=j<n by testing Delta(a0+j*M) mod p."""
    x, y, z = P
    mask = (1 << n)-1
    for p in PRIMES:
        if mask.bit_count() <= p+4:
            break
        if b % p == 0 or M % p == 0:
            continue
        inv = pow(b*b, -1, p)
        amount = 0
        xx, yy, zz, bb, aa = x % p, y % p, z % p, b % p, A % p
        B0, B1, B2 = (zz*bb*bb) % p, (2*yy*bb) % p, (3*xx) % p
        C0, C1, C2 = (2*yy*zz*bb) % p, (3*xx*xx) % p, (yy*yy+2*zz) % p
        qr = QR[p]
        for k in range(p):
            a = (a0+k*M) % p
            c = ((aa-a**3)*inv) % p
            B = B0+B1*c+B2*a*a+c*c
            C = C0+C1*a+C2*c
            amount |= qr[(B*B - 4*aa*C) % p] << k
        reps = (n+p-1)//p
        mask &= amount * (((1 << (p*reps))-1)//((1 << p)-1))
    while mask:
        low = mask & -mask
        yield a0+(low.bit_length()-1)*M
        mask -= low


def search(points):
    lines = set()
    stats = Counter()
    cube = {(b, A): [i for i in range(b*b) if (i**3-A) % (b*b) == 0]
            for A in range(-MAX_A, MAX_A+1) if A
            for b in range(1, MAX_B+1) if math.gcd(b, A) == 1}
    caps = {}
    for P in sorted(points):
        if P[1] < 0:
            continue
        caps[P] = cap(P, 1, 1)
        for m in range(1, MAX_A+1):
            root = residues(P, m)
            if not root:
                continue
            for b in range(1, MAX_B+1):
                if math.gcd(m, b) > 1 or not cube[b, m]:
                    continue
                S = cap(P, b, m)
                M = b*b*m
                key = 'unit' if m == b == 1 else 'larger'
                stats[key, 'max cap'] = max(stats[key, 'max cap'], S)
                for A, r in itertools.product([-m, m], root):
                    for h in cube[b, A]:
                        a0 = h + b*b*(((r*b-h)*pow(b*b, -1, m)) % m)
                        a0 = (a0+S) % M-S
                        assert (a0**3-A) % (b*b) == (a0-r*b) % m == 0
                        n = (S-a0)//M+1
                        if n <= 0:
                            continue
                        stats[key, 'progressions'] += 1
                        stats[key, 'before sieve'] += n
                        for a in candidates(P, b, A, a0, M, n):
                            stats[key, 'exact tests'] += 1
                            d = a, b, (A-a**3)//(b*b)
                            L = exact(P, d)
                            if L:
                                stats[key, 'root tests passed'] += 1
                                lines.update([L, tuple(sorted(map(neg, L)))])
    print('positive-or-zero y seeds', len(caps))
    print('limits b and |A|', MAX_B, MAX_A)
    for k, v in sorted(stats.items()):
        print(*k, v)
    print('outside from one seed', sorted({P for L in lines for P in L}-points))
    return lines


def components(points, edges):
    adj = {P: set() for P in points}
    for P, Q in edges:
        if P != Q:
            adj[P].add(Q)
            adj[Q].add(P)
    todo = set(points)
    groups = []
    while todo:
        frontier = [todo.pop()]
        block = []
        while frontier:
            P = frontier.pop()
            block.append(P)
            for Q in adj[P]:
                if Q in todo:
                    todo.remove(Q)
                    frontier.append(Q)
        groups.append(sorted(block))
    best = {}
    for P in sorted(points, key=lambda P: (H(P), P)):
        best[P] = max([best[Q] for Q in adj[P] if H(Q)<H(P)]+[()],
                      key=lambda p: (len(p), p)) + (P,)
    path = max(best.values(), key=lambda p: (len(p), p))
    return (sum(map(len, adj.values()))//2, sorted(Counter(map(len, groups)).items()),
            sorted(group for group in groups if len(group) > 1), path)


def report(points, lines):
    for L in sorted(lines):
        if L[0] == L[-1]:
            print('flex', L)
            continue
        d = primitive(L[0], L[-1])[1]
        print('line', L, 'direction', d, 'A', abc(L[0], d)[0])
    edges = set()
    for L in sorted(lines):
        edges.update(itertools.combinations(sorted(set(L)), 2))
    outside = {P for L in lines for P in L}-points
    points = points|outside
    for k, V, E in [
        ('bare', points, edges),
        ('signed', points, edges|{(P, neg(P)) for P in points}),
        ('vieta', points, edges|{(P, vieta(P)) for P in points}),
        ('both', points, edges|{(P, f(P)) for P in points for f in [neg, vieta]}),
        ('quotient', set(map(quotient, points)), {(quotient(P), quotient(Q)) for P, Q in edges})
    ]:
        n, hist, groups, path = components(V, E)
        print(k, 'vertices', len(V), 'edges', n, 'sizes', hist, 'longest rising', path)
        if k in ['bare', 'quotient']:
            print('nontrivial groups', groups)


def main():
    assert __debug__
    points = load()
    trial()
    lines = known_pairs(points)
    one = search(points)
    print('in pair search only', sorted(lines-one))
    print('in seed search only', sorted(one-lines))
    report(points, lines|one)


if __name__ == '__main__':
    main()
