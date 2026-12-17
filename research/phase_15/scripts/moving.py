"""Independent integer and rational tests. No external CAS."""
if not __debug__: raise SystemExit("Enable Python assertions")
from math import isqrt,gcd
from fractions import Fraction as F
from itertools import product,combinations
from pathlib import Path
from collections import Counter
import csv
assert __debug__
root=Path(__file__).resolve().parents[1]
def geometry():
    P=set()
    fn=root/'checks/witnesses.csv'
    for row in csv.DictReader(fn.open(encoding='utf8')):
        for z,y in product((int(row['z1']),int(row['z2'])),(int(row['abs_y']),-int(row['abs_y']))):
            x=int(row['x'])
            assert x**3+z*(z+y*y)==2
            P.add((x,y,z))
    assert len(P)==2198
    stats=Counter()
    for (x,y,z),(r,s,t) in combinations(sorted(P),2):
        a,b,c=r-x,s-y,t-z
        A=a**3+b*b*c
        if A==0:
            stats['binary']+=1
            stats['other']+=bool(a)
            continue
        # Non-primitive direction. Parameters 0,1,C/A.
        C=3*x*x*a+2*y*z*b+(y*y+2*z)*c
        if C*gcd(a,b,c)%A:continue
        third=(x+C*a//A,y+C*b//A,z+C*c//A)
        assert third in P
        stats['tangent' if C in (0,A) else 'triple']+=1
    assert stats==dict(binary=2201,other=4,tangent=2,triple=18)
    for pt in [(-7,8,5),(26,19,-303),(416,149,-3943)]:
        x,y,z=pt
        ans=[]
        for a,sign in product(range(-999,1000),(-1,1)):
            c=sign-a**3
            def f(q):return (x+q*a)**3+(z+q*c)*((y+q)**2+z+q*c)-2
            S=-(f(1)+f(-1))//(2*sign)
            K=f(1)//sign+S-1
            D=S*S-4*K
            if D>=0 and isqrt(D)**2==D and (S or K):ans.append((a,c))
        assert ans==[(3,-28)]
    print('pairs',sorted(stats.items()),'seeds ok')
    return P
def norm(P):
    count=0
    for x,y,u in P:
        n,v=-x,u+y*y
        for c,t in product(range(-3,4),repeat=2):
            b=t*v-n*c
            if not (b or c): continue
            k=(2*c**3-b**3)//v
            a=(n*b*b+2*c*c)//v
            assert k and a*c==t*b*b+k and k*n==2*t*c*c-a*b
            assert k*v==2*c**3-b**3
            assert k*k*u==a**3+2*(t*b)**3+4*(t*c)**3-6*a*t*t*b*c
            assert (k*y)**2==-a**3+(4*t**3-k)*b**3+(2*k-4*t**3)*c**3+6*k*t*t*b
            count+=1
    print('lift tests',count)
    out=[]
    for B in range(-1500,1501):
        d=2*B**2+1
        for a in range(1,isqrt(d)+1):
            if d%a:continue
            for A in set((a,-a,d//a,-d//a)):
                c=d//A
                R=4*B**3+6*B-2*A**3
                if R<0 or isqrt(R)**2!=R:continue
                n=c*c-2*A*B
                v=c**3-4*B**3
                u=v-R
                assert u*v==n**3+2
                out.append((A,B,c,-n,isqrt(R),u))
    assert out==[(-3,1,-1,-7,8,-69)]
    print('t=1 k=2',out)
def sharp():
    for h,C,e in product(range(9),repeat=3):
        B=C-h
        A=-F(4*h,3)
        b=F(8*h*(h-9*C),27)
        L=F(4*h,81)*(-h*h+162*h*C+351*C*C)
        M=4*b*b-B*B*b-8*h
        V=8*A-6*B
        W=8*b-B*B
        U=2*h+702*C
        S2=(L+e*V)**2-12*e*(M+e*W+4*e**2)
        RHS=e*(h*h*(F(106496,9)*C*C-F(4,3)*e)+h*(24576*C**3+2520*C*e-96)+492756*C*C*e+48*e*e)
        assert (L+e*U)**2-S2==RHS
    print('Sharp (9) passed')
if __name__=='__main__':
    norm(geometry())
    sharp()
