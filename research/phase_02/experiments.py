"""Exact, reproducible experiments for the independent Grechuk 22 report."""

import argparse
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd, isqrt


def primes_through(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p::p] = bytes((limit - p * p) // p + 1)
    return [i for i in range(2, limit + 1) if flags[i]]


def divisors(n, primes):
    found = [1]
    for p in primes:
        if p * p > n:
            break
        if n % p:
            continue
        power = 1
        initial = found.copy()
        while n % p == 0:
            n //= p
            power *= p
            found.extend(d * power for d in initial)
    if n > 1:
        found += [d * n for d in found]
    return found


def canonical_points(bound):
    # One representative per orbit: y >= 0 and u=-z <= v.
    primes = primes_through(isqrt(bound**3 + 2))
    points = []
    for x in range(-bound, bound + 1):
        n = x**3 - 2
        for d in divisors(abs(n), primes):
            for u in (d, -d):
                v = n // u
                s = u + v
                if u > v or s < 0:
                    continue
                y = isqrt(s)
                if y * y == s:
                    assert x**3 + u*u - u*y*y == 2
                    points.append((x, y, -u))
    return sorted(points)


def full_orbits(points):
    return {(x, s*y, w) for x, y, z in points
            for s in (1, -1) for w in (z, -y*y-z)}


def direct_check(bound):
    result = set()
    for x in range(-bound, bound + 1):
        # For nonzero factors u,v of n, |u+v| <= |n|+1.
        for y in range(isqrt(abs(x**3 - 2) + 1) + 1):
            delta = y**4 - 4*x**3 + 8
            if delta >= 0 and (k := isqrt(delta))**2 == delta:
                assert (k-y*y) % 2 == 0
                result.add((x, y, (k-y*y)//2))
    return sorted(result)


def elliptic_add(p, q):
    # V^2=U^3-2U. None is the point at infinity.
    if p is None or q is None:
        return q if p is None else p
    x, y = p
    u, v = q
    if x == u and y == -v:
        return None
    m = (3*x*x-2)/(2*y) if p == q else (v-y)/(u-x)
    w = m*m-x-u
    return w, m*(x-w)-y


def osculating_data(point):
    u, v = point
    r, z0 = v/u, -u
    h = 2*z0+r*r
    slope = -2*r*z0/h
    a = -(slope*slope + 2*r*slope + z0)/h
    m = -a*(a+1)
    ell = -(2*a*slope+2*a*r+slope)
    # z(y)=a*y^2+b*y+c, (x/(y-r))^3=m*y+n.
    b, c = slope-2*a*r, z0-slope*r+a*r*r
    n = ell-m*r
    for y in map(Q, range(5)):
        z = a*y*y+b*y+c
        assert 2-z*(z+y*y) == (y-r)**3*(m*y+n)
    return r, a, b, c, m, n


def order(value, p):
    if value == 0:
        raise ValueError("valuation requires a nonzero argument")
    value = Q(value)
    top, bot = abs(value.numerator), value.denominator
    e = 0
    while top % p == 0:
        e += 1
        top //= p
    while bot % p == 0:
        e -= 1
        bot //= p
    return e


def residue(value, p):
    return value.numerator * pow(value.denominator, -1, p) % p


def contact_obstruction(data, primes):
    r, a, b, c, m, n = data
    for p in primes:
        em, en = order(m, p), order(n, p)
        if em > en:
            # Integral y forces ord_p(m*y+n)=en.
            if en % 3:
                return p, "valuation"
            modulus = 9 if p == 3 and em-en >= 2 else p
            unit = residue(n / (Q(p)**en), modulus)
            if modulus == 9 and unit not in (1, 8):
                return p, "cube mod 9"
            if modulus == p and pow(unit, (p-1)//gcd(3, p-1), p) != 1:
                return p, "cube residue"
        # If z(y) has bad denominators and no possible residue, integral y,z fail.
        lowest = min(order(q, p) for q in (a, b, c) if q)
        if lowest < 0:
            aa, bb, cc = [residue(q / (Q(p)**lowest), p) for q in (a,b,c)]
            if aa and p != 2:
                disc = (bb*bb-4*aa*cc) % p
                if disc and pow(disc, (p-1)//2, p) != 1:
                    return p, "quadratic residue"
            elif not any((aa*t*t+bb*t+cc) % p == 0 for t in range(min(p, 2))) and (p == 2 or not bb):
                return p, "no integral z"
    return None


def run_baseline(bound):
    pts = canonical_points(bound)
    small = min(bound, 250)
    assert [p for p in pts if abs(p[0]) <= small] == direct_check(small)
    print("bound orbits distinct_x triples")
    for b in sorted({min(bound, n) for n in (10, 100, 1000, bound)}):
        part = [p for p in pts if abs(p[0]) <= b]
        print(b, len(part), len({p[0] for p in part}), len(full_orbits(part)))
    print("first examples by |x|:", sorted(pts, key=lambda p: (abs(p[0]), p))[:14])
    print("largest |x|:", sorted(pts, key=lambda p: abs(p[0]))[-3:])


def run_contacts(count, prime_bound, bound):
    pts = full_orbits(canonical_points(bound))
    primes = primes_through(prime_bound)
    generator = (Q(-1), Q(-1))
    point = None
    print("n r (when short) obstruction nonsingular_integer_seeds")
    for n in range(1, count + 1):
        point = elliptic_add(point, generator)
        data = osculating_data(point)
        r, a, b, c, m, constant = data
        if not m or not constant:
            print(n, "degenerate leading or constant coefficient", data)
            continue
        seeds = [v for v in sorted(pts) if v[1] != r and
                 v[2] == a*v[1]**2 + b*v[1] + c]
        print(n, str(r) if len(str(r)) < 40 else "(large)",
              contact_obstruction(data, primes), seeds, flush=True)


def shear_coefficients(k, c):
    # C^2 y^2 = k^3(t^3-2)^2+3k^2 C t(t^3-2)+3k C^2 t^2+C(t^3-2)+C^3.
    return [4*k**3-2*c+c**3, -6*k*k*c, 3*k*c*c, c-4*k**3,
            3*k*k*c, 0, k**3]


def trim(poly):
    while poly and not poly[-1]:
        poly.pop()
    return poly


def gcd_poly(a, b, prime=None):
    if prime:
        a, b = [v % prime for v in a], [v % prime for v in b]
    a, b = trim(a[:]), trim(b[:])
    while b:
        inv = pow(b[-1], -1, prime) if prime else Q(1)/b[-1]
        while len(a) >= len(b):
            scale = a[-1] * inv
            offset = len(a) - len(b)
            for i, coeff in enumerate(b):
                v = a[offset+i] - scale*coeff
                a[offset+i] = v % prime if prime else v
            trim(a)
        a, b = b, a
    return a


def derivative(f):
    return [i*f[i] for i in range(1, len(f))]


def certified_gcd_test(k, c):
    for p in (17, 19, 23, 29, 31, 37):
        if (k.numerator*k.denominator*c.denominator) % p == 0:
            continue
        f = shear_coefficients(residue(k, p), residue(c, p))
        degree = len(gcd_poly(f, derivative(f), p)) - 1
        if degree < 2:
            return False
    f = shear_coefficients(k, c)
    return len(gcd_poly(f, derivative(f))) - 1 >= 2


def run_shear(height, denominator_bound, bound):
    ratios = sorted({Q(n,d) for n in range(1, height+1)
                     for d in range(1, denominator_bound+1)})
    slopes = [k for k in ratios if isqrt(k.numerator)**2 != k.numerator
              or isqrt(k.denominator)**2 != k.denominator]
    constants = ratios + [-q for q in ratios]
    grid = {(k,c) for k in slopes for c in constants}
    # An actual integer point determines C, even when C is outside the grid.
    selected = {(x,z) for x, _, z in full_orbits(canonical_points(bound))}
    seeded = set()
    for k in slopes:
        for x,z in selected:
            c = (2-(x+k*z)**3)/z
            seeded.add((k,c))
    for name, pairs in (("grid",grid),("seeded",seeded),("union",grid|seeded)):
        survivors = [(k,c) for k,c in sorted(pairs) if certified_gcd_test(k,c)]
        print(name, "tested",len(pairs), "gcd degree >=2",len(survivors))
        for k,c in survivors:
            print("  candidate", k,c)


@lru_cache(maxsize=None)
def binomial_basis(degree, prime):
    basis = [[1]]
    for i in range(1, degree+1):
        row = [0]*(i+1)
        for j,v in enumerate(basis[-1]):
            row[j] -= (i-1)*v
            row[j+1] += v
        inv = pow(i,-1,prime) if prime else Q(1,i)
        basis.append([(v*inv) % prime if prime else v*inv for v in row])
    return basis


def cubic_discriminant(a,b,c):
    # Discriminant of X^3+a*X^2+b*X+c.
    return a*a*b*b - 4*b**3 - 4*a**3*c - 27*c*c + 18*a*b*c


def projected_discriminant(kind, a, b, c, d, prime=None):
    degree = 8 if kind == "z=P(y)+Dx" else 10
    values = []
    for t in range(degree+1):
        p = a*t*t+b*t+c
        if kind == "z=P(y)+Dx":
            value = cubic_discriminant(d*d, d*(2*p+t*t), p*(p+t*t)-2)
        else:
            value = cubic_discriminant(d*d*t, 2*d*t*p, t*p*p+t*t-2)
        values.append(value % prime if prime else value)
    coeffs = [0]*(degree+1)
    for basis in binomial_basis(degree, prime):
        for j,v in enumerate(basis):
            coeffs[j] += values[0]*v
        values = [v-u for u,v in zip(values,values[1:])]
    return [v % prime if prime else v for v in coeffs]


def odd_root_count(poly, prime=None):
    # Number of distinct geometric roots of odd multiplicity in char 0 or > degree.
    total = 0
    sign = 1
    while len(poly) > 1:
        nxt = gcd_poly(poly,derivative(poly),prime)
        total += sign*(len(poly)-len(nxt))
        sign = -sign
        poly = nxt
    return total


@lru_cache(maxsize=80000)
def local_odd_count(kind, a,b,c,d, prime):
    return odd_root_count(projected_discriminant(kind,a,b,c,d,prime),prime)


def passes_branch_test(kind, a,b,c,d):
    for p in (17,19,23,29,31):
        vals = (a,b,c,d)
        if any(v.denominator % p == 0 for v in vals):
            continue
        av,bv,cv,dv = [residue(v,p) for v in vals]
        if av == 0 or (kind == "z=P(y)+Dx" and (av+1) % p == 0):
            continue
        if local_odd_count(kind,av,bv,cv,dv,p) > 2:
            return False
    return odd_root_count(projected_discriminant(kind,a,b,c,d)) <= 2


def run_mixed(height, denominator_bound, bound):
    ratios = sorted({Q(n,d) for n in range(-height,height+1)
                     for d in range(1,denominator_bound+1)})
    nonzero = [v for v in ratios if v]
    points = full_orbits(canonical_points(bound))
    for kind in ("z=P(y)+Dx", "y=P(z)+Dx"):
        count, survivors = 0, []
        for a in nonzero:
            if kind == "z=P(y)+Dx" and a == -1:
                continue
            for b in ratios:
                for d in nonzero:
                    cs = set(ratios)
                    for x,y,z in points:
                        variable, target = (y,z) if kind == "z=P(y)+Dx" else (z,y)
                        cs.add(target-a*variable**2-b*variable-d*x)
                    count += len(cs)
                    for c in cs:
                        if passes_branch_test(kind,a,b,c,d):
                            survivors.append((a,b,c,d))
        print(kind, "tested",count, "odd discriminant roots <=2", len(survivors), flush=True)
        for candidate in sorted(survivors):
            print("  candidate", tuple(str(q) for q in candidate))


def monic_square(f, p):
    if (len(f)-1) % 2 or f[-1] != 1:
        return False
    m = (len(f)-1)//2
    g = [0]*m + [1]
    for k in range(1,m+1):
        middle = sum(g[m-j]*g[m-k+j] for j in range(1,k))
        g[m-k] = (f[2*m-k]-middle)*pow(2,-1,p) % p
    coefficients = [0]*len(f)
    for i,v in enumerate(g):
        for j,w in enumerate(g):
            coefficients[i+j] += v*w
    return all((v-w) % p == 0 for v,w in zip(coefficients,f))


@lru_cache(maxsize=None)
def quadratic_signatures(p):
    results = []
    for u in range(p):
        for v in range(p):
            mask1, mask2 = value_masks([(t*t+u*t+v) % p for t in range(p)],p)
            results.append((u,v,mask1,mask2))
    return results


def value_masks(values, p):
    squares = {t*t % p for t in range(1,p)}
    pos = sum(1 << i for i,v in enumerate(values) if v in squares)
    neg = sum(1 << i for i,v in enumerate(values) if v and v not in squares)
    return pos,neg


def square_times_quadratic(f, p):
    # Independent of the derivative/gcd routine. Test the factorization itself.
    inv = pow(f[-1],-1,p)
    f = [v*inv % p for v in f]
    if monic_square(f,p):
        return True
    values = [sum(v*pow(t,i,p) for i,v in enumerate(f)) % p for t in range(p)]
    pos,neg = value_masks(values,p)
    for u,v,quad_pos,quad_neg in quadratic_signatures(p):
        if (pos & ~quad_pos) or (neg & ~quad_neg):
            continue
        remainder = f.copy()
        q = [0]*(len(f)-2)
        for i in range(len(q)-1,-1,-1):
            q[i] = remainder[i+2] % p
            remainder[i+1] -= q[i]*u
            remainder[i] -= q[i]*v
        if remainder[0] % p == 0 and remainder[1] % p == 0 and monic_square(q,p):
            return True
    return False


def run_residues():
    print("p kind tested survivors survivors_with_B_nonzero")
    for p in (11,13,17):
        for kind in ("z=P(y)+Dx", "y=P(z)+Dx"):
            total,passed,nonzero_b = 0,0,0
            for a in range(1,p):
                if kind == "z=P(y)+Dx" and a == p-1:
                    continue
                for b in range(p):
                    for c in range(p):
                        for d in range(1,p):
                            total += 1
                            f = projected_discriminant(kind,a,b,c,d,p)
                            accept = odd_root_count(f,p) <= 2
                            if p == 13:
                                assert accept == square_times_quadratic(f,p)
                            if accept:
                                passed += 1
                                nonzero_b += int(b != 0)
            print(p,kind,total,passed,nonzero_b,flush=True)


def run_certificates():
    cubes = {t**3 % 13 for t in range(13)}
    assert cubes == {0,1,5,8,12}
    errors = [((9*d*d+12*d-44)**2-512*(2-d)**3) % 7 for d in (0,1,2,4)]
    assert errors == [3,3,4,2]
    generator = (Q(-1), Q(-1))
    assert elliptic_add((Q(-1),Q(1)),(Q(0),Q(0))) == (Q(2),Q(2))
    double = elliptic_add(generator,generator)
    assert tuple(residue(q,13) for q in double) == (12,1)
    # The three-torsion equality above is after reduction.
    for x,y,z in full_orbits(canonical_points(100)):
        for k in (Q(2),Q(1,2),Q(5,3)):
            t = x+k*z
            c = (2-t**3)/z
            assert c and sum(a*t**i for i,a in enumerate(shear_coefficients(k,c))) == c*c*y*y
    for y in range(-8,9):
        s = Q(y*y)
        assert s*s-4*((31+5*s)/27)**3+8 == (s-10)**2*(383-500*s)/19683
    for kind in ("z=P(y)+Dx", "y=P(z)+Dx"):
        f = projected_discriminant(kind,*map(Q,(2,-1,1,3)))
        t = Q(13,2)
        p = 2*t*t-t+1
        cubic = (9,3*(2*p+t*t),p*(p+t*t)-2) if kind == "z=P(y)+Dx" else (9*t,6*t*p,t*p*p+t*t-2)
        assert sum(v*t**i for i,v in enumerate(f)) == cubic_discriminant(*cubic)
        assert [residue(Q(v), 17) for v in f] == projected_discriminant(kind,2,-1,1,3,17)
    # t^2 (t-1)^3 (t+1) has two distinct roots with odd multiplicity.
    assert odd_root_count([0,0,-1,2,0,-2,1]) == 2
    assert odd_root_count([0,0,-1,2,0,-2,1],17) == 2
    print("mod 13 cubes:", sorted(cubes))
    print("mod 7 differences:", errors)
    print("exact group-law, shear and tangent-family identities checked")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("baseline", "contact", "shear", "mixed", "residues", "certificates"))
    parser.add_argument("--bound", type=int, default=4000)
    parser.add_argument("--count", type=int, default=18)
    parser.add_argument("--prime-bound", type=int, default=1000)
    parser.add_argument("--height", type=int, default=12)
    parser.add_argument("--denominator-bound", type=int, default=6)
    args = parser.parse_args()
    if args.mode == "baseline":
        run_baseline(args.bound)
    elif args.mode == "contact":
        run_contacts(args.count, args.prime_bound, args.bound)
    elif args.mode == "shear":
        run_shear(args.height, args.denominator_bound, args.bound)
    elif args.mode == "mixed":
        run_mixed(args.height, args.denominator_bound, args.bound)
    elif args.mode == "residues":
        run_residues()
    else:
        run_certificates()
