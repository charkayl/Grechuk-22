"""Replay the identities and finite checks in Blind_Fibers.md using Python 3.

No packages or data files are required. The script checks the algebra, not
the use of the class number, Riemann-Hurwitz or Siegel's theorem.
"""

from fractions import Fraction as Q
from itertools import product
from math import isqrt


def check(value, name):
    if not value:
        raise ArithmeticError(name)


# Small sparse Laurent polynomials over Q. Negative powers are used only
# for parameters explicitly assumed nonzero in the corresponding case.
NAMES = "pstudeLSjyr"
ZERO = (0,) * len(NAMES)


class Poly:
    def __init__(self, terms):
        self.terms = {k: Q(v) for k, v in terms.items() if v}

    def __add__(self, other):
        terms = self.terms.copy()
        for k, c in poly(other).terms.items():
            terms[k] = terms.get(k, 0) + c
        return Poly(terms)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        terms = {}
        other = poly(other)
        for a, x in self.terms.items():
            for b, y in other.terms.items():
                k = tuple(m + n for m, n in zip(a, b))
                terms[k] = terms.get(k, 0) + x * y
        return Poly(terms)

    __rmul__ = __mul__

    def __pow__(self, n):
        if n < 0:
            ((k, v),) = self.terms.items()
            return Poly({tuple(n * i for i in k): v**n})
        result = poly(1)
        for _ in range(n):
            result *= self
        return result

    def __truediv__(self, other):
        return self * poly(other)**-1

    def __rtruediv__(self, other):
        return poly(other) * self**-1

    def coeff(self, name, n):
        i = NAMES.index(name)
        return Poly({k[:i] + (0,) + k[i+1:]: v
                     for k, v in self.terms.items() if k[i] == n})

    def sub(self, **values):
        result = poly(0)
        for powers, c in self.terms.items():
            term = poly(c)
            for key, n in zip(NAMES, powers):
                if n:
                    term *= poly(values.get(key, var(key)))**n
            result += term
        return result

    def diff(self, name):
        i = NAMES.index(name)
        return Poly({k[:i] + (k[i]-1,) + k[i+1:]: k[i] * v
                     for k, v in self.terms.items() if k[i]})


def poly(a):
    return a if isinstance(a, Poly) else Poly({ZERO: a})


def var(name):
    return Poly({tuple(int(key == name) for key in NAMES): 1})


def same(a, b, label):
    diff = (poly(a) - poly(b)).terms
    if diff:
        raise ArithmeticError(f"{label}: residual terms {diff}")


def det(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g)


p, s, t, u, d, e, L, S, j, y, r = map(var, NAMES)
C1 = p*s + t**2 + 2 - e**2 - d*u
C2 = 2*p*t + s**2 - d**2 - 2*e*u
J = (p**3 - 6*p*d*e + 3*p*u**2 - s**3 - 2*t**3 - 18*p*s*t
     + 9*s*d**2 + 18*t*e**2 - 12*t)


def norm(a, b, c):
    matrix = ((a, 2*c, 2*b), (b, a, 2*c), (c, b, a))
    value = a**3 + 2*b**3 + 4*c**3 - 6*a*b*c
    same(det(matrix), value, "norm determinant")
    return value


def lift():
    a, b, c, h, i, k = p-u, s-d, t-e, p+u, s+d, t+e
    same(a*h+2*b*k+2*c*i, p**2+4*s*t-u**2-4*d*e, "4x")
    same(a*i+b*h+2*c*k, 2*C1-4, "theta coefficient")
    same(a*k+b*i+c*h, C2, "theta^2 coefficient")
    raw = (norm(a, b, c) + norm(h, i, k))/2
    same(raw-J, 6*t*C1 + 3*s*C2, "4y^2 reduction")
    print("Lift: norm, product and 4y^2 identities verified.")


def matrix(q):
    rho = (3*q-2)/(6*q)
    g = 6*q-2
    h = -16-rho*g
    return (
        (6*q**2-10*q+2, 12*q-4, 8+16*q*rho+q*g*rho**2),
        (12*(q-1)-g**2/(6*q)-3*(q-2)/2, 6,
         -3*(1-4*q*rho+2*q*rho**2)/2),
        (-6*q**2-12*q+18-g*h/3-3*q*(q-2)*rho,
         -12-12*q*rho, -3*q*rho+3*q**2*rho**2)
    )


def conic():
    c = 2-L**2*d**2
    R0 = d**2 + 2*L*c + L**2*p**2
    R = 2*L*t**2 - 2*p*t + R0
    U = (p*(S+L*p) + t**2 + c)/d
    values = dict(e=L*d, s=S+L*p, u=U)
    same(C1.sub(**values), 0, "eliminate u")
    same(C2.sub(**values), S**2-R, "shift conic")
    same(R-2*L*(t-p/(2*L))**2,
         (1-2*L**3)*(d**2-p**2/(2*L))+4*L, "degenerate conic")
    raw = J.sub(**values)
    F = raw.coeff("S", 0) + R*raw.coeff("S", 2)
    G = raw.coeff("S", 1) + R*raw.coeff("S", 3)
    same(raw-F-S*G, (S**2-R)*(raw.coeff("S", 2)+S*raw.coeff("S", 3)),
         "conic reduction")
    same((F+S*G).sub(p=0),
         S*(9*d**2-R.sub(p=0))+t*(-2*t**2+18*L**2*d**2-12),
         "p=0 branch")
    P = p**2/d**2
    D = L*p**2+c
    F0 = p**3 + 3*L*p*d**2 + 3*p*(D**2+p**2*R0)/d**2 - 3*L*p*R0-L**3*p**3
    F1 = -6*p**4/d**2-12*L*p**2+18*L**2*d**2-12
    F2 = 6*p*(D+L*p**2)/d**2-6*L**2*p
    F4 = 3*p/d**2
    G0 = 6*P*D+8*d**2-2*L*c-4*L**2*p**2
    G2 = 6*P-2*L
    same(F, F4*t**4-2*t**3+F2*t**2+F1*t+F0, "F coefficients")
    same(G, G2*t**2-16*p*t+G0, "G coefficients")
    same(-2*G2+32*p*F4, 4*(L+21*P), "constant I obstruction")

    # In the linear I case, I=C(t+b) and 2CH=G2*t+B.
    q = P/L
    Csq = 3*p/(2*L*d**2)
    b = p*(3*q-2)/(6*L*q)
    B = -16*p-b*G2
    pred_F = (G2*t+B)**2/(4*Csq) + R*Csq*(t+b)**2
    pred_G = (G2*t+B)*(t+b)
    for k in [4, 3]:
        same(pred_F.coeff("t", k), F.coeff("t", k), f"leading F{k}")
    for k in [2, 1]:
        same(pred_G.coeff("t", k), G.coeff("t", k), f"leading G{k}")
    residuals = ((G-pred_G).coeff("t", 0)/d**2,
                 (F-pred_F).coeff("t", 2)*L/p,
                 (F-pred_F).coeff("t", 1)*L/d**2)
    for idx, ((a0, a1, a2), residual) in enumerate(zip(matrix(q), residuals)):
        same(a0*L**3+a1*L/d**2+a2, residual, f"matrix row {idx+1}")
    same(det(matrix(j)), 4*(15*j-4)*(3*j+1)**2*(9*j**2-66*j+4)/(27*j**2),
         "determinant factorization")
    disc = 66**2-4*9*4
    check(isqrt(disc)**2 != disc, "quadratic factor")
    (a0, a1, a2), (b0, b1, b2), _ = matrix(Q(4, 15))
    den = a0*b1-b0*a1
    check(den != 0 and (a1*b2-b1*a2)/den == 4, "candidate L^3")
    check((b0*a2-a0*b2)/den == Q(189, 40), "candidate L/d^2")
    print("Conic: exact reductions, coefficient equations and determinant verified.")
    print("Only j > 0 rational candidate: 4/15, forcing L^3 = 4.")


# Dense polynomials over F_13, ascending coefficients. [] represents zero.
MOD = 13


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def gcd(a, b):
    while b:
        rem = a[:]
        inv = pow(b[-1], -1, MOD)
        while len(rem) >= len(b):
            shift = len(rem)-len(b)
            factor = rem[-1]*inv % MOD
            for i, v in enumerate(b):
                rem[i+shift] = (rem[i+shift]-factor*v) % MOD
            trim(rem)
        a, b = b, rem
    return a


def derivative(a):
    return trim([k*a[k] % MOD for k in range(1, len(a))])


def odd_degree(a):
    # A root with multiplicity m contributes 1-1+... for m steps.
    degree, sign = 0, 1
    while len(a) > 1:
        b = gcd(a, derivative(a))
        check(0 < len(b) < len(a), "degree < characteristic")
        degree += sign*(len(a)-len(b))
        sign = -sign
        a = b
    return degree


def reduce13(poly_in_r, p0, e0):
    a = [0]*12
    for powers, c in poly_in_r.terms.items():
        i, k, n = (powers[NAMES.index(z)] for z in "per")
        check(min(powers) >= 0 and sum(powers) == i+k+n, "p,e,r only")
        val = c.numerator * pow(c.denominator, -1, MOD)
        a[n] = (a[n]+val*pow(p0, i, MOD)*pow(e0, k, MOD)) % MOD
    return trim(a)


def exceptional():
    for sign in [-1, 1]:
        same(J.sub(p=0, e=0, s=sign*d), sign*8*d**3-2*t**3-12*t,
             "p=epsilon=0")
    for branch in ["delta=0", "epsilon=0"]:
        E, P = e**2, p**3  # e denotes the nonzero difference coordinate
        if branch == "delta=0":
            X = r**2+2-E
            V = X**2+2*P*r
            H = X**3+16*P*r**3+24*P*r+P**2
            values = dict(d=0, t=r, s=-X/p, u=V/(2*e*p**2))
            scale = 4*E*P
        else:
            X = r**2-E
            V = X**2+4*P*r+8*p**2
            H = X**3+32*P*r**3+24*p**2*X+4*P**2
            values = dict(e=0, d=e, s=r, t=-X/(2*p), u=V/(4*e*p**2))
            scale = 16*E*P
        F = 3*V**2+4*E*H
        G = 2*V.diff("r")*H-V*H.diff("r")
        same(C1.sub(**values), 0, branch+" C1")
        same(C2.sub(**values), 0, branch+" C2")
        same(F, scale*J.sub(**values), branch+" octic")
        same(2*V.diff("r")*F-V*F.diff("r"), 4*E*G, branch+" gcd")
        first, both = [], []
        for a, b in product(range(MOD), repeat=2):
            f = reduce13(F, a, b)
            g = reduce13(G, a, b)
            check(len(f) == 9 and f[-1] == 3, "leading octic coefficient")
            if len(gcd(gcd(f, derivative(f)), g)) >= 4:
                first.append((a, b))
                if odd_degree(f) <= 2:
                    both.append((a, b))
        check(first == [(0, b) for b in range(MOD)], branch+" first sieve")
        check(both == [(0, 0)], branch+" joint sieve")
        check(all((a*a+2) % MOD for a in range(MOD)), "-2 nonsquare")
        print(f"{branch}: 169 pairs -> {len(first)} by gcd -> {both} -> none.")


def taylor():
    # p/q is the contact point. e denotes q here.
    q = e
    A = 128*q**8-96*p**4*q**4-6*p**8
    B = -2*p*(p**8-48*p**4*q**4-192*q**8)
    D = p**4+8*q**4
    T = p**2*(p**4+24*q**4)*y**2-32*p**3*q**3*y+8*q**2*(3*p**4+8*q**4)
    same(T, (D**2+2*p**3*D*(q*y-p)+p**2*(p**4+24*q**4)*(q*y-p)**2)/q**2,
         "Taylor numerator")
    same((y**4+8)*D**3-T**2, 4*(q*y-p)**3*(A*q*y+B), "Taylor identity")
    cubes = {a**3 % MOD for a in range(MOD)}
    squares = {a**2 % MOD for a in range(MOD)}
    rows, count = [], 0
    for a, b in product(range(MOD), repeat=2):
        if not (a or b) or (a**4+8*b**4) % MOD not in squares:
            continue
        av = (reduce13(A, a, b) or [0])[0]
        bv = (reduce13(B, a, b) or [0])[0]
        check(av*b % MOD == 0 and bv not in cubes, "Taylor mod 13")
        if b == 1:
            rows.append((a, av, bv))
        count += 1
    check(count == 108, "Taylor primitive residues")
    print(f"Taylor: {count} admissible nonzero pairs all excluded.")
    print("Taylor rows (p/q, A/q^8, B/q^9):", rows)


if __name__ == "__main__":
    lift()
    conic()
    exceptional()
    taylor()
    print("PASS: all stated algebraic and finite computations verified.")
