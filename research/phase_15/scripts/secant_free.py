"""Unrestricted cubic leading coefficient at the nine moving components' seeds.
Re-run with python -B scripts/secant_free.py.
"""
if not __debug__: raise SystemExit("Enable Python assertions")
from collections import Counter
from math import gcd, isqrt
from secant import (abc, add, components, exact, F, load, neg, quotient, vieta)

B_FULL = 64
ORBIT_XY = {(-7, 8), (26, 19), (416, 149), (-2, 3), (0, 1), (1, 0),
            (8, 7), (20, 17), (960, 487)}


def boundary(valid):
    """Last nonnegative integer s satisfying an initial-segment predicate."""
    small, large = 0, 1
    assert valid(small)
    while valid(large):
        large *= 2
    while large-small > 1:
        mid = (large+small)//2
        if valid(mid):
            small = mid
        else:
            large = mid
    assert valid(small) and not valid(large)
    return small


def divisors(n):
    assert n > 0
    divisors_found = [1]
    d = 2
    while d*d <= n:
        k = 1
        old_len = len(divisors_found)
        while n % d == 0:
            k *= d
            n //= d
            divisors_found.extend([j*k for j in divisors_found[:old_len]])
        d = d+1 if d == 2 else d+2
    if n != 1:
        divisors_found.extend([j*n for j in divisors_found])
    return divisors_found


def acaps(P, b):
    x, y, z = P
    w = abs(y*y+2*z)
    x, y, z = abs(x), abs(y), abs(z)
    assert w and b > 0
    g = b*b+w

    def secant(s):
        E = s**3-3*x*x*s-2*y*z*b-g*(2*y*b+2*w)
        return E <= 0 or E*E <= g*g*(3*x*s*s+6*x*x*s+z*b*b+4*y*z*b)

    def tangent(s):
        J = 3*x*x*s + 2*y*z*b
        return w*w*s**3 <= w*w*(3*x*s*s+z*b*b)+J*J+(2*y*b+b*b)*w*J

    return boundary(secant), boundary(tangent)


def triple_candidates(P, stats):
    x, y, z = P
    w = y*y+2*z
    # b = 0. Orient the primitive direction so a=1.
    r = boundary(lambda h: h*h <= abs(w)*h + 3*x*x+3*abs(x)+1)
    r = max(r, 3*x*x//abs(w))
    stats['max |c| b0'] = max(stats['max |c| b0'], r)
    stats['b0 tests'] += 2*r+1
    for c in range(-r, r+1):
        yield (1, 0, c)
    for b in range(1, B_FULL+1):
        cap_s, cap_t = acaps(P, b)
        stats['max cap S'] = max(stats['max cap S'], cap_s)
        stats['max cap T'] = max(stats['max cap T'], cap_t)
        for a in range(-cap_s, cap_s+1):
            if gcd(a, b) != 1:
                continue
            f = a**6-2*y*b**3*a**3+3*x*b**4*a*a+z*b**6
            g = -w*a**3+3*x*x*a*b*b+2*y*z*b**3
            D = gcd(f, g)
            assert D > 0 and gcd(D, b) == 1
            stats['max gcd'] = max(D, stats['max gcd'])
            stats['gcd tests'] += 1
            for m in divisors(D):
                for A in (m, -m):
                    if (A-a**3) % (b*b):
                        continue
                    stats['S tests'] += 1
                    yield (a, b, (A-a**3)//(b*b))
        # A simple intersection plus a double one satisfies the tangent bound.
        for a in range(-cap_t, cap_t+1):
            if gcd(a, b) != 1:
                continue
            J = -(3*x*x*a+2*y*z*b)
            if J % w:
                continue
            c = J//w
            if a**3+b*b*c:
                stats['T tests'] += 1
                yield (a, b, c)
        # A triple contact has no distinct neighbour. Include it separately.
        # Substitute c=-(U*a+V)/w in w^2 B.
        U, V = 3*x*x, 2*y*z*b
        F2 = 3*x*w*w+U*U
        F1 = 2*U*V-2*y*b*w*U
        F0 = z*b*b*w*w+V*V-2*y*b*w*V
        if F2:
            Delta = F1*F1-4*F2*F0
            if Delta < 0 or isqrt(Delta)**2 != Delta:
                continue
            roots = [(-F1+sign*isqrt(Delta), 2*F2) for sign in [-1, 1]]
        elif F1:
            roots = [(-F0, F1)]
        else:
            assert F0 != 0
            continue
        for num, den in roots:
            if num % den:
                continue
            a = num//den
            if gcd(a, b) != 1 or (U*a+V) % w:
                continue
            c = -(U*a+V)//w
            if a**3+b*b*c:
                stats['flex tests'] += 1
                yield (a, b, c)


def triples(points):
    stats = Counter()
    out = set()
    for P in sorted(points):
        if P[1] < 0:
            continue
        for d in triple_candidates(P, stats):
            L = exact(P, d)
            if L:
                out.update([L, tuple(sorted(map(neg, L)))])
    print('unbounded |A| != 0', sorted(stats.items()))
    print('lines', sorted(out))
    return out


def binary(points, K, label):
    # b=k^3, direction = (h k^2, k^3, -h^3), changing x only.
    out = set()
    stats = Counter()
    for x, y, z in sorted(points):
        if y < 0:
            continue
        w = y*y+2*z
        for k in range(1, K+1):
            B3, B2, B0 = -2*y*k**3, 3*x*k**4, z*k**6
            C1, C0 = 3*x*x*k*k, 2*y*z*k**3

            def valid(h):
                return h**6 <= ((abs(B3)+abs(w))*h+abs(B2))*h*h+C1*h+abs(B0)+abs(C0)

            bound = boundary(valid)
            stats['max |h|'] = max(stats['max |h|'], bound)
            for h in range(-bound, bound+1):
                if not h or gcd(h, k) != 1:
                    continue
                stats['tests'] += 1
                B = ((h**3+B3)*h+B2)*h*h+B0
                C = -w*h**3+C1*h+C0
                if B and C and C % B == 0:
                    P = x, y, z
                    d = h*k*k, k**3, -h**3
                    assert abc(P, d) == (0, B, C)
                    Q = add(P, d, -C//B)
                    assert F(Q) == 0
                    out.add(tuple(sorted([P, Q])))
                    out.add(tuple(sorted([neg(P), neg(Q)])))
    print('binary', label, K, sorted(stats.items()), sorted(out))
    return out


def raw_unit(points):
    out = set()
    from secant import cap
    for x, y, z in sorted(points):
        if y < 0:
            continue
        P = x, y, z
        limit = cap(P, 1, 1)
        # No modular sieve. Introduce both signs in B,C via their deviations
        # from the cubic coefficient A=0 calculation.
        w = y*y+2*z
        for a in range(-limit, limit+1):
            h = a**3
            B0 = 3*x*a*a + z - 2*y*h + h*h+1
            C0 = 3*x*x*a+2*y*z-w*h
            for A in [-1, 1]:
                B = B0 + 2*A*(y-h)
                C = C0 + A*w
                if C != 0 and abs(B) > abs(C)+1:
                    continue
                D = B*B-4*A*C
                if D < 0 or isqrt(D)**2 != D:
                    continue
                L = exact(P, (a, 1, A-h))
                assert L
                out.update([L, tuple(sorted(map(neg, L)))])
    print('unsieved b=|A|=1', sorted(out))
    return out


def report(points, L, E):
    assert not ({P for l in L | E for P in l} - points)
    edges = set(E)
    quotient_edges = set(E)
    edges |= {(P, f(P)) for P in points for f in [neg, vieta]}
    for l in L:
        for P in l:
            for Q in l:
                edges.add((P, Q))
                quotient_edges.add((P, Q))
    n, sizes, _, path = components(points, edges)
    print('both plus binary', n, sizes, path)
    qs = set(map(quotient, points))
    qe = {(quotient(P), quotient(Q)) for P, Q in quotient_edges}
    print('quotient plus binary', components(qs, qe))


def main():
    assert __debug__
    points = load()
    seeds = {P for P in points if (P[0], abs(P[1])) in ORBIT_XY}
    assert len(seeds) == 34
    print('seeds', len(seeds), 'max b', B_FULL)
    lines = triples(seeds)
    links = binary(seeds, 4, '34')
    assert all(set(l) <= seeds for l in lines | links)
    report(points, lines, links)
    assert links == binary(points, 2, '2198')
    unit = raw_unit(points)
    assert unit == {l for l in lines if len(set(l)) == 3}
    print('verified')


if __name__ == '__main__':
    main()
