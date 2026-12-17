"""Independent finite checks, based only on the statements in the mathematics notes."""
import math, cmath
from pathlib import Path
from fractions import Fraction as R
from math import gcd
root=Path(__file__).resolve().parents[1]
assert __debug__
def gauss():
    count=0
    def e(t):return cmath.exp(2j*math.pi*t)
    for m in range(1,6):
        c=[e((i*i+3*i)/11) for i in range(m)]
        for q in range(3,39):
            d=gcd(q,m*m);N=q//d
            D=N//2 if N%4==2 else N
            if D==1:continue
            g,ell=(8,1) if N%4==2 else (1,2) if N%4==0 else (4,1)
            for a in range(1,q):
                if gcd(q,a)!=1:continue
                b=pow(g*a*m*m//d,-1,D)
                h=(b*g*a*m*m//d-1)//D
                phase=-b/(D*ell**2*d**2)
                zeta=None
                for k in range(-6,7):
                    raw=sum(c[v%m]*e(((m*a*v*v+k*v)%(m*q))/(m*q)) for v in range(q*m))
                    beta=0j
                    for r in range(m):
                        s=k+2*a*m*r
                        if s%d or (N%2==0 and (s//d-N//2)%2):continue
                        u=m*d*(N//D)
                        beta+=c[r]*e((-h*(r*k+a*m*r*r)%u)/u)
                    test=d*math.sqrt(gcd(2,N)*N)*beta*e(phase*k*k)
                    if abs(test)>1e-7 and zeta is None:zeta=raw/test
                    assert abs((zeta or 1)*test-raw)<1e-7 and (zeta is None or abs(abs(zeta)-1)<1e-7)
                    count+=1
    print('periodic Gauss tests (floating point)',count)
def blind():
    # Build quotient algebra F_13[r]/(F); degree of gcd is the cokernel
    # dimension of multiplication by the generators, by Gaussian elimination.
    def add(a,b):return [(x+y)%13 for x,y in zip(a,b)]
    def mul(a,b):
        c=[0]*16
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                if x*y:c[i+j]=(c[i+j]+x*y)%13
        return c
    def c(v):return [v%13]+[0]*15
    def times(a,t):return [x*t%13 for x in a]
    def diff(a):return [(i+1)*v%13 for i,v in enumerate(a[1:])]+[0]
    def deg(F,*gs):
        basis={};n=max(i for i,x in enumerate(F) if x)
        for g in gs:
            for _ in range(n):
                for i in range(15,n-1,-1):
                    if g[i]:
                        factor=g[i]*pow(F[n],-1,13)%13
                        g=add(g,times([0]*(i-n)+F[:16-i+n],-factor))
                v=g[:n]
                for j in range(n):
                    if v[j]==0:continue
                    if j not in basis:
                        basis[j]=times(v,pow(v[j],-1,13));break
                    v=add(v,times(basis[j],-v[j]))
                g=[0]+g[:15]
        return n-len(basis)
    v=[0,1]+[0]*14
    for side in (0,1):
        keep=[]
        for p in range(13):
            for j in range(13):
                X=add(mul(v,v),c(2*(1-side)-j*j));D=mul(X,X)
                V=add(add(D,times(v,(2+2*side)*p**3)),c(8*side*p*p))
                H=add(add(mul(D,X),times(mul(mul(v,v),v),16*(1+side)*p**3)),c((1+3*side)*p**6))
                H=add(H,times(X,24*p*p) if side else times(v,24*p**3))
                F=add(times(mul(V,V),3),times(H,4*j*j))
                G=add(times(mul(diff(V),H),2),times(mul(V,diff(H)),-1))
                if deg(F,diff(F),G)>=3:keep.append((p,j))
        assert keep==[(0,j) for j in range(13)]
        # p=0: F=X^3(3X+4E), so for e nonzero the odd part
        # has degree 4 unless X or 3X+4E has a double root.
        for j in range(1,13):
            a=(2*(1-side)-j*j)%13
            assert a and (3*a+4*j*j)%13
    assert 11 not in {j*j%13 for j in range(13)}
    print('mod 13 via matrix rank and direct p=0 factorization passed')
def curvature():
    # The identity is a polynomial of degree <=8 after removing (rho/8)^4.
    for t in range(9):
        a,b,c,d=24-108*t+81*t*t,-48+156*t-108*t*t,72-216*t+144*t*t,-96+288*t-192*t*t
        assert (a*d-b*c)**2-4*(a*c-b*b)*(b*d-c*c)==-82944*t*t*(1-t)**2*(1-2*t)
    print('curvature polynomial identity passed')
if __name__=='__main__':
    blind()
    curvature()
    gauss()
