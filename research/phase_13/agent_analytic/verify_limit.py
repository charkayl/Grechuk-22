"""Rational bounds for the limiting exponent, and finite checks of the determinant."""
from fractions import Fraction as F
from verify_moments import hermite, dimensions, dot
from math import pi,sqrt
from cmath import exp
from itertools import product

def bound():
    uppers = [163,375,589,802,1014,1223,1430,1634,1837,2037,2232,2420,
              2601,2773,2937,3091,3235,3369,3491,3602,3701,3788,3862,3925]
    lowers = [256,469,681,891,1098,1304,1506,1706,1904,2099,2289,2472,
              2647,2814,2973,3122,3262,3391,3509,3616,3712,3796,3867,3927]
    mu=[sum(v*v for v in level.values()) for level in dimensions(48)]
    upper=dot(hermite(uppers,1),mu[:48])
    lower=dot(hermite(lowers,-1),mu[1:49])
    assert F(88433,100000)<lower<upper<F(88563,100000)
    def atan(x,n):
        return sum(F((-1)**j,2*j+1)*x**(2*j+1) for j in range(n))
    # Machin: pi = 16 arctan(1/5) - 4 arctan(1/239)
    lo = 16*atan(F(1,5),12)-4*atan(F(1,239),13)
    hi = 16*atan(F(1,5),13)-4*atan(F(1,239),12)
    assert F(43619,100000)<1-2*upper/lo<1-2*lower/hi<F(43702,100000)
    print("rational Hermite checks passed")
    print("E|tr U| lower and upper",float(lower),float(upper))
    print("kappa lower and upper",float(1-2*upper/lo),float(1-2*lower/hi))

def det_check(p):
    generator=next(g for g in range(2,p) if len({pow(g,i,p) for i in range(p-1)})==p-1)
    chi=[0]*p; eta=[0]*p
    for i in range(p-1):
        a=pow(generator,i,p)
        chi[a]=exp(2j*pi*(i%3)/3)
        eta[a]=chi[a]*(-1)**i
    e=[exp(2j*pi*a/p) for a in range(p)]
    def jac(l,r):
        return sum(l[i]*r[(1-i)%p] for i in range(p))
    phi=[(pow(i,(p-1)//2,p)+1)%p-1 for i in range(p)]
    xi=-chi[4].conjugate()*jac(phi,chi)/sqrt(p)
    gamma=sum(eta[i]*e[i] for i in range(p))/sqrt(p)
    disc=(256*8**3)%p
    target=(jac(chi,chi)/sqrt(p))**4
    # For H=h0+h1*y+h2*y^2+h3*y^3 the norm is c^2+8*d^2
    # from H(y)H(-y)=c+d*y^2 in the algebra y^4=-8.
    by_h3=[0]*p
    for h0,h1,h2,h3 in product(range(p),repeat=4):
        c=h0*h0-8*h2*h2+16*h1*h3
        d=2*h0*h2-h1*h1+8*h3*h3
        by_h3[h3]+=eta[(c*c+8*d*d)%p]
    err=0
    for h in range(1,p):
        det=sum(a*e[(-i*h)%p] for i,a in enumerate(by_h3))/(p*p)
        rhs=phi[disc]*eta[disc]*gamma**4*eta[h]**(-4)
        err=max(err,abs(det-rhs),abs(xi**12*det**3-target))
    assert err < 1e-9
    print("floating determinant check",p,"max discrepancy",err)
if __name__=="__main__":
    bound()
    for p in (7,13,19,31):
        det_check(p)
