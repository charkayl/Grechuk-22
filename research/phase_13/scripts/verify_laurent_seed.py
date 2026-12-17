"""Positive certificate checker for the Laurent formula in Remaining_Contact.md.
No external packages. Reads rational strings, never floats. Use Python -I -B.
"""
from fractions import Fraction as F
from math import isqrt, lcm
import json
import sys

def require(ok, why):
    if not ok:
        raise ValueError(why)

def rational(v):
    require(type(v) in (str, int), "rational string or integer required")
    return F(v)

def unit(m):
    # Continued fractions for sqrt(m). Either period parity yields a
    # positive norm-one convergent. m is positive and nonsquare.
    root = isqrt(m)
    a, b, c = root, 0, 1
    u, v, x, y = 0, 1, 1, 0
    while True:
        u, v, x, y = a*u+x, a*v+y, u, v
        # u/v approximates 1/sqrt(m) in this initialization.
        if v*v-m*u*u == 1 and u > 0:
            return v, u
        b = c*a-b
        c = (m-b*b)//c
        a = (root+b)//c

def product(m, a, b):
    return a[0]*b[0]+m*a[1]*b[1], a[0]*b[1]+a[1]*b[0]

def orbit_test(m, target, modulus, test):
    require(target != 0 and modulus >= 1, "bad norm or modulus")
    eps = unit(m)
    # Every orbit meets 1 <= |I+J sqrt(m)| < eps. Its conjugate has
    # absolute value <= abs(target). A larger integer search box is safe.
    cap = eps[0]+(isqrt(m)+1)*eps[1]+abs(target)
    # Simultaneous sign changes x,y,z to x,-y,z in this application.
    for J in range(cap//(2*isqrt(m))+1):
        sq = target+m*J*J
        if sq < 0 or isqrt(sq)**2 != sq:
            continue
        for I in sorted({isqrt(sq),-isqrt(sq)}):
            start = I % modulus, J % modulus
            cur = start
            k = 0
            while True:
                if test(*cur):
                    # Recover the actual point only upon success.
                    point = I,J
                    power = eps
                    while k:
                        if k&1:
                            point = product(m,point,power)
                        k //= 2
                        if k:
                            power = product(m,power,power)
                    return point
                i,j = product(m,cur,eps)
                cur = i % modulus, j % modulus
                k += 1
                if cur == start:
                    break
    return None

def candidate(m, n, p, q, A, B, D, f0, e, Quad, coords):
    def den(z):
        if isinstance(z,Quad):
            return lcm(z.a.denominator,z.b.denominator)
        return z.denominator
    du = lcm(den(p*(e*n)**3),den(q*n))
    dv = lcm(den(p*e**3),den(q),den(n))
    dx = lcm(du*dv*den(e),den(f0/e**2))
    lead = p.conj()*(dx*e**4)
    require(den(lead)==1, "uncleared leading coefficient")
    norm = (lead*lead.conj()).integer()
    # Tr(alpha) and Tr(sqrt(m)*alpha) are integral for integral alpha.
    # Thus 2*m works even for nonsquarefree m.
    H = 2*m*abs(norm)
    target = H**2*n
    if target.denominator != 1:
        return None
    duv = lcm(den(p*e**3)*H**3,den(q)*H,H)
    E = lcm(den(e)*duv**2,den(f0/e**2),2*lcm(den(A),den(B))*duv**2,2*den(D/e**3))
    def integral(i,j):
        r = Quad(F(i,H),F(j,H))
        return all(t.b == 0 and t.a.denominator == 1 for t in coords(r,r.conj()))
    hit = orbit_test(m,target.numerator,E,integral)
    if hit is not None:
        r = Quad(F(hit[0],H),F(hit[1],H))
        require((r*r.conj()+(-n)).zero() and integral(*hit), "bad orbit reconstruction")
        return [str(r.a),str(r.b)]
    return None

def prepare(data):
    m = data['m']
    require(type(m) is int and m > 1 and isqrt(m)**2 != m, "real nonsquare m required")
    class Quad:
        def __init__(self, a, b=0):
            self.a, self.b = F(a), F(b)
        def __add__(self, s):
            if not isinstance(s, Quad): s = Quad(s)
            return Quad(self.a+s.a, self.b+s.b)
        __radd__ = __add__
        def __mul__(self, s):
            if not isinstance(s, Quad): s = Quad(s)
            return Quad(self.a*s.a+m*self.b*s.b, self.a*s.b+self.b*s.a)
        __rmul__ = __mul__
        def __pow__(self, k):
            require(type(k) is int and k >= 0, "bad power")
            z = Quad(1)
            for _ in range(k):
                z = z*self
            return z
        def conj(self):
            return Quad(self.a, -self.b)
        def zero(self):
            return not self.a and not self.b
        def integer(self):
            require(not self.b and self.a.denominator == 1, "nonintegral seed coordinate")
            return self.a.numerator
    def pair(k):
        v = data[k]
        require(type(v) is list and len(v)==2, "expected two rational coefficients")
        return Quad(*map(rational, v))
    A, p, q = map(pair, ['A','p','Q'])
    B, D, f0, M, e = map(lambda k:rational(data[k]), ['B','D','F','M','e'])
    require(e and M and not p.zero() and A.b, "degenerate input")
    n = M/e**3
    # Formal independent arguments with product n. The second is the actual
    # conjugate only when the first is a quadratic number of the specified norm.
    def coords(a, b):
        U = p*e**3*b**3 + q*b + a
        V = p.conj()*e**3*a**3 + q.conj()*a + b
        x = U*V*e + f0/e**2
        y = U+V
        K = A*U**2 + U*V*B + A.conj()*V**2 + D/e**3
        return x,y,(K + y**2*(-1))*F(1,2)
    return Quad, pair, n, coords, lambda: candidate(m,n,p,q,A,B,D,f0,e,Quad,coords)

def evaluate(data, solve=False):
    Quad,pair,n,coords,find = prepare(data)
    if not solve:
        r = pair("r")
        require((r*r.conj()+(-n)).zero(), "norm mismatch")
        x,y,z = [t.integer() for t in coords(r,r.conj())]
        require(z*z+y*y*z+x**3 == 2, "seed fails the original equation")
    # Exponents are even and between -12 and 12, so 13 distinct nonzero
    # squared arguments suffice by polynomial interpolation.
    def residual(a,b):
        X,Y,Z = coords(a,b)
        return Z**2+Y**2*Z+X**3+(-2)
    for i in range(1,14):
        require(residual(Quad(i),Quad(n/i)).zero(), f"identity fails at formal r={i}")
    if solve:
        hit = find()
        if hit is None:
            return None
        return hit, evaluate(data | {"r":hit})
    # Choose a positive Pell unit, then preserve each rational coordinate
    # by a power congruent to 1 modulo the fixed common denominator.
    return x,y,z

def selftest():
    # This deliberately invalid family passes the original seed (1,0,1).
    v = dict(m=2,A=[0,1],p=[0,1],Q=[-1,-1],r=[1,0],B=1,D=2,F=1,M=1,e=1)
    cases = [({},'identity fails at formal r=2'),({'m':4},'real nonsquare'),
             ({'r':[2,0]},'norm mismatch'),({'D':1},'nonintegral'),
             ({'e':1.0},'rational string'),({'D':0},'seed fails')]
    for changes, error in cases:
        try:
            evaluate(v | changes)
        except ValueError as exc:
            require(str(exc).startswith(error), f"unexpected error: {exc}")
        else:
            raise ValueError("invalid input accepted")
        print("rejected:", error)
    for d, want in [(2,(3,2)),(3,(2,1)),(5,(9,4)),(8,(3,1)),(13,(649,180))]:
        require(unit(d)==want, "wrong Pell unit")
    require(orbit_test(3,2,1,lambda i,j:True) is None, "norm obstruction failed")
    require(orbit_test(2,1,7,lambda i,j:i==0 and j==0) is None, "bad modular test")
    hit = orbit_test(2,1,29,lambda i,j:i==17 and j==12)
    require(hit is not None and hit[0]**2-2*hit[1]**2==1 and
            tuple(a % 29 for a in hit)==(17,12), "unit orbit test failed")
    # Deliberately bypass only the identity test here to exercise the
    # integrality subroutine on an invalid family with known integral seed.
    fixture = v | {'p':[1,0],'Q':[-2,0]}
    require(prepare(fixture)[-1]() is not None, "fixture missed")
    require(prepare(fixture|{'D':1})[-1]() is None, "bad fixture")
    print("Pell subroutines passed. No positive family certificate supplied.")

if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif len(sys.argv)==3 and sys.argv[1]=="--solve":
        with open(sys.argv[2], encoding="utf8") as f:
            result = evaluate(json.load(f),solve=True)
        if result is None:
            print("no integral seed for this verified input")
        else:
            print("r and integer seed verified", result)
    elif len(sys.argv)==2:
        with open(sys.argv[1], encoding="utf8") as f:
            print("identity and integer seed verified", evaluate(json.load(f)))
    else:
        raise SystemExit("usage: verify_laurent_seed.py --selftest | [--solve] INPUT.json")
