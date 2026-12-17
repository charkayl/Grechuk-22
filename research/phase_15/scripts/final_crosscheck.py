"""Independent finite checks for the ramified p^2 averages, cusp identities and signs.
No symbolic algebra or external data. Not used to prove the infinite assertions."""
if not __debug__: raise SystemExit("Enable Python assertions")
from collections import Counter
from fractions import Fraction as F
from math import isqrt,gcd
from functools import lru_cache
from prime_phases import lam
assert __debug__
@lru_cache(None)
def counts(m):
    # Exact raw distribution of y^4-4x^3+8 with both variables modulo m.
    raw=[0]*m
    first=Counter((8+pow(y,4,m))%m for y in range(m))
    second=Counter((-4*pow(x,3,m))%m for x in range(m))
    for y,r in first.items():
        for x,s in second.items():
            raw[(x+y)%m]+=r*s
    assert sum(raw)==m*m
    return raw
def shift(j,b,p,D):
    m,r=divmod(j+b*D,p*p)
    return 0 if r else lam(m,D)
def check_p():
    checks=0
    for p in (5,11):
        pp=p*p
        for b in (1,2):
            for D in range(1,10*pp+1):
                if D%4>1:continue
                k=isqrt(D)
                assert shift(0,b,p,D)==(k//p if k*k==D and k%p==0 else 0)
            for j in [1,-1,2,-3,4,p,-p,2*p]+([pp,-pp] if p==5 else []):
                m=4*pp*abs(j)
                q=4*abs(j)
                while q%p==0:q//=p
                r=m//q
                assert gcd(r,q)==1
                # CRT is exact on the two independent coordinates.
                num=baseline=0
                n1,n2=counts(q),counts(r)
                for D in range(1,m+1):
                    w=n1[D%q]*n2[D%r]
                    if not w:continue
                    num+=w*shift(j,b,p,D)
                    baseline+=w*lam(j,D)
                delta=F(int((j+8*b)%pp==0))-F(int((j+8*b)%p==0),p)
                assert pp*num==(1+delta)*baseline,(p,b,j,num,delta,baseline)
                checks+=1
        w=counts(pp)
        assert w[8]==pp+p*(p-1) and w[8+p]==p*(p-1)
        assert sum(w[i] for i in range(8%p,pp,p))==p**3
    print("original x,y: signed p^2 complete mean checks",checks,"including critical class 8")
    for p in (5,23):
        m=p*p
        roots=Counter((pow(n,3,m)+2)%m for n in range(m))
        sv=[0]*m
        for u in range(m):
            for v in range(m):
                sv[(v-u)%m]+=roots[u*v%m]
        assert sv==[m]*m
    print("factor box: exact s distributions mod 25 and 529 are uniform")
def norm(a,b,c):return a**3+2*b**3+4*c**3-6*a*b*c
def check_number_field():
    counter=0
    for i in range(-8,9):
        for h in [F(-2),F(3,2),F(-1,5)]:
            u=F(i,3)
            c=h*h*(2-u**3)
            a,b,d=h*u*u,-2*h*u,-2*h
            assert b*b+2*a*d==0 and a*b+d*d==2*c
            assert a*a+4*b*d==h*h*(u**4+16*u)
            a1,a2,a3=3*u**2,3*u*(u**3-8),u**6-40*u**3-32
            assert (3*a3-a1*a2)**2-4*a1*a2*a3==48**2*(u**3-2)**2*(u**3+1)
            for j in range(-6,7):
                t=F(j,2)
                z=t/h
                for sign in [1,-1]:
                    assert norm(t+sign*a,sign*b,sign*d)==h**3*(z**3+sign*a1*z*z+a2*z+sign*a3)
                counter+=1
    for v in [F(5),F(-5)]:
        u,h=3,-1/v
        for t in range(-9,10):
            a,b,d=h*u*u,-2*h*u,-2*h
            y2=(norm(t-a,-b,-d)-norm(t+a,b,d))/8
            x=((u**4+16*u)/v**2-t*t)/4
            assert 3*u*u*x==u**3+4-v*y2
    print("field sign and discriminant checks",counter,"Pell signs +5,-5 OK")
def check_positive():
    known=set()
    for t in range(-11,12):
        for h in range(-21,22):
            x=4*t**4+4*h*t
            y=4*t**3+3*h
            D=y**4-4*x**3+8
            assert D==96*h*h*t**6+176*h**3*t**3+81*h**4+8
            assert 3*D-2*(12*h*t**3+11*h*h)**2==h**4+24
            if D>=0 and isqrt(D)**2==D:known.add((x,abs(y),isqrt(D)))
    print("tangent family small box only",sorted(known))
if __name__=='__main__':
    check_p()
    check_number_field()
    check_positive()
