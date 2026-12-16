"""Exploratory searches. The Lean proofs do not depend on this script."""

from itertools import product
from math import gcd, isqrt
from fractions import Fraction
from functools import lru_cache
import sympy as sp


def box_search(x_bound=5000, y_bound=1000):
    representatives = []
    total = 0
    for x in range(-x_bound, x_bound + 1):
        offset = 8 - 4 * x**3
        for y in range(y_bound + 1):
            delta = y**4 + offset
            if delta < 0:
                continue
            w = isqrt(delta)
            if w*w == delta and (w-y*y) % 2 == 0:
                z = (w-y*y)//2
                assert z*z + y*y*z + x**3 == 2
                representatives.append((x, y, z))
                total += (1 if y == 0 else 2) * (1 if w == 0 else 2)
    print("box: representatives, signed triples, distinct x:", len(representatives),
          total, len({x for x, y, z in representatives}))
    print("extreme x representatives:", representatives[0], representatives[-1])


def discriminant_coeffs(a, b, c, d):
    # Coefficients of d^3 (Y^4+8) - 4 (aY^2+bY+c)^3, in ascending order.
    return [8*d**3-4*c**3, -12*b*c*c, -12*(a*c*c+b*b*c),
            -4*(b**3+6*a*b*c), d**3-12*(a*a*c+a*b*b), -12*a*a*b, -4*a**3]


def gcd_degree_mod(coeffs, p):
    def trim(poly):
        while poly and poly[-1] == 0:
            poly.pop()
        return poly
    f = trim([c % p for c in coeffs])
    g = trim([(i*f[i]) % p for i in range(1, len(f))])
    while g:
        inv = pow(g[-1], -1, p)
        while len(f) >= len(g):
            shift = len(f) - len(g)
            q = f[-1]*inv % p
            for j, v in enumerate(g):
                f[j+shift] = (f[j+shift] - q*v) % p
            trim(f)
        f, g = g, f
    return len(f)-1


def quadratic_search():
    # For p not dividing a*d, modular gcd degree bounds the rational degree above.
    primes = (5, 7, 11, 13)
    good = {}
    for p in primes:
        good[p] = {(a, b, c) for a, b, c in product(range(1,p), range(p), range(p))
                   if gcd_degree_mod(discriminant_coeffs(a,b,c,1), p) >= 2}
    Y = sp.symbols("Y")
    count = survivors = 0
    candidates = []
    for d in range(1, 33):
        for a in range(-36, 37):
            if not a:
                continue
            tests = [(p, pow(d, -1, p)) for p in primes if (a*d) % p]
            for b, c in product(range(37), range(-36, 37)):
                if gcd(gcd(a,b), gcd(c,d)) != 1:
                    continue
                count += 1
                if any(((a*i)%p,(b*i)%p,(c*i)%p) not in good[p] for p,i in tests):
                    continue
                survivors += 1
                f = sp.Poly.from_list(discriminant_coeffs(a,b,c,d)[::-1], Y)
                if f.gcd(f.diff()).degree() < 2:
                    continue
                _, factors = f.sqf_list()
                residual_degree = sum(g.degree() for g,k in factors if k % 2)
                if residual_degree <= 2:
                    candidates.append((a,b,c,d,sp.factor(f.as_expr())))
    print("quadratics: tested, passed modular sieve, degree <= 2 residual:",
          count, survivors, len(candidates))
    for data in candidates:
        print(data)


@lru_cache(None)
def has_residue_family(prime, c, w0):
    """The same even/odd family, with central coordinates x=c and w=w0."""
    inv = pow(2*w0, -1, prime)
    for q,a,b,p in product((0,1), range(prime), range(prime), range(prime)):
        if q == a == b == p == 0:
            continue
        u = -12*c*c*b*inv % prime
        v = (q**4-12*c*c*a-12*c*b*b-u*u)*inv % prime
        h = (4*q**3*p-24*c*a*b-4*b**3-2*u*v)*inv % prime
        eq = (v*v+2*u*h+12*c*a*a+12*a*b*b-6*q*q*p*p,
              2*v*h+12*a*a*b-4*q*p**3, h*h+4*a**3-p**4)
        if all(k % prime == 0 for k in eq):
            return True
    return False


def rational_centers():
    # Add P=(-1,1) repeatedly on Y^2=X^3+2 using exact fractions.
    X, Y = Fraction(-1), Fraction(1)
    obstructions = []
    for n in range(1,21):
        assert Y*Y == X**3 + 2
        c, w0 = -X, 2*Y
        for prime in (5,7,11,13,17,19,23,29,31,37,41,43):
            if c.denominator*w0.denominator*w0.numerator % prime == 0:
                continue
            def residue(r):
                return r.numerator * pow(r.denominator,-1,prime) % prime
            if not has_residue_family(prime, residue(c), residue(w0)):
                obstructions.append((n, prime))
                break
        slope = 3*X**2/(2*Y) if n == 1 else (Y-1)/(X+1)
        x_next = slope*slope-X+1
        X, Y = x_next, slope*(X-x_next)-Y
    print("center multiples and first obstruction primes:", obstructions)


if __name__ == "__main__":
    box_search()
    quadratic_search()
    rational_centers()
