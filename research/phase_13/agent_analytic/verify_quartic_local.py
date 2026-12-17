"""Exact finite checks of QuarticTangents (T5) and QuarticDegenerate (Q4).

Uses direct two-coordinate lifts, then compares multisets of linear
values before any additive character is chosen.  No floating point.
Run python -B verify_quartic_local.py.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, isqrt


def points(p):
    """List all lifts grouped by affine residue point."""
    branches = {}
    for x in range(p):
        for w in range(p):
            if (w*w + 4*x**3 - 8) % p == 0:
                branches[x, w] = [(x, w)]
    q = p
    for _ in range(3):
        for key, pairs in branches.items():
            x0, w0 = key
            # Linear correction to F modulo the next power of p.
            fx, fw = 12*x0*x0, 2*w0
            coeff = pow(fw or fx, -1, p)
            out = []
            for x, w in pairs:
                t = (8 - w*w - 4*x**3)//q
                for i in range(p):
                    a, b = (i, (t-fx*i)*coeff % p) if fw else ((t-fw*i)*coeff % p, i)
                    out.append((x+q*a, w+q*b))
            branches[key] = out
        q *= p
    for key, pairs in branches.items():
        assert len(set(pairs)) == len(pairs) == p**3
        assert all((x % p, w % p) == key and (w*w + 4*x**3 - 8) % q == 0
                   for x, w in pairs)
    return branches


def check_direction(p, h, k, branches, counts):
    q = p**4
    if h*k and (h**6+13824*k**6) % p == 0:
        return  # The extra degeneracy is excluded in (T3).
    for (u, v), pairs in branches.items():
        hist = Counter((h*x + k*w) % q for x, w in pairs)
        if (h*v - 6*k*u*u) % p:
            # Uniform on one class modulo p, so all p^3 ∤ d vanish.
            assert len(hist) == p**3
            assert all(t % p == (h*u+k*v) % p for t in hist)
            counts["regular"] += 1
            continue
        if not h:
            [(x, omega)] = [(x, w) for x, w in pairs if x == 0]
            predicted = Counter((omega-2*p**3*r**3*pow(omega,-1,q)) % q for r in range(p))
            assert hist == Counter({t: n*p**2 for t, n in predicted.items()})
            counts["cubic"] += 1
            continue
        [(x, w)] = [(x, w) for x, w in pairs if (h*w-6*k*x*x) % q == 0]
        ell = (h*x+k*w) % q
        if k:
            A = -6*k*x*(8-x**3)*pow(w**3,-1,q)
            assert (2*h**6-ell**3*h**3+72*ell*h**3*k**2-27*k**2*(ell**2-8*k**2)**2) % q == 0
            if k == 1 and (h, u, v) in [(3, 1, 2), (-3, 1, p-2)]:
                assert ell == (5 if h == 3 else q-5)
                counts["integer_intercept"] += 1
            counts["ordinary"] += 1
        else:
            A = -pow(12*x*x,-1,q)
            counts["w_zero"] += 1
        assert A % p
        predicted = Counter((ell+p*p*A*r*r) % q for r in range(p*p))
        assert hist == Counter({t: n*p for t, n in predicted.items()})
        assert hist[ell] == p**2


def rational_points():
    """Check denominator and primitive intercept at m*(-1,1), E: Y²=X³+2."""
    X, Y = Fraction(-1), Fraction(1)
    counts = defaultdict(int)
    for m in range(1, 37):
        if m != 1:
            slope = 3*X*X/(2*Y) if m == 2 else (Y-1)/(X+1)
            x = slope**2-X+1
            X, Y = x, slope*(X-x)-Y
        assert Y*Y == X**3+2
        A, B, C = -X.numerator, Y.numerator, isqrt(X.denominator)
        assert C**2 == X.denominator and C**3 == Y.denominator and gcd(A*B,C) == 1
        g = gcd(3*A*A, B*C)
        h, k = 3*A*A//g, B*C//g
        assert gcd(h, k) == 1 and 2*h*Y == 6*k*X**2
        ell = -h*X+2*k*Y
        assert ell == Fraction(A**3+4*C**6, g*C**2)
        assert (ell.denominator == 1) == (C == 1)
        assert ell.denominator % (C*C) == 0
        for d in (2, 3):
            if C % d == 0:
                assert ((ell.denominator // (C*C)) % d == 0) == (g % d == 0)
                if g % d == 0:
                    assert ell.denominator % (d*C*C) == 0
                counts[d] += 1
    assert counts[2] and counts[3]
    print("checked rational multiples", m, "with 2|C,3|C", counts[2], counts[3])


def main():
    counts = Counter()
    for p in (5, 7, 11, 13, 17, 19):
        branches = points(p)
        for h in range(-3, 4):
            for k in range(1, 4):
                if gcd(h,k) == 1:
                    check_direction(p,h,k,branches,counts)
        check_direction(p,1,0,branches,counts)
        print("p, #E_aff(F_p), #E_aff(Z/p^4 Z)", p, len(branches), len(branches)*p**3)
    print("branches by type", sorted(counts.items()))
    assert all(counts[k] > 0 for k in ("regular","ordinary","integer_intercept","cubic","w_zero"))
    rational_points()


if __name__ == "__main__":
    main()
