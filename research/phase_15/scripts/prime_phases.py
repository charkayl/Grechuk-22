"""Check the paired formula from raw enumeration of the two divisor sums."""
if not __debug__: raise SystemExit("Enable Python assertions")
from math import isqrt
from functools import lru_cache
from check_identities import a
assert __debug__
def lam(n,D):
    n=abs(n)
    if n==0:return isqrt(D) if isqrt(D)**2==D else 0
    return sum(a(n//(c*c),D) for c in range(1,isqrt(n)+1) if n%(c*c)==0)
def ch(n,p):
    v=pow(n,(p-1)//2,p)
    return v if v<2 else -1
def F(j,p,b,D):
    m,r=divmod(j+b*D,p)
    return 0 if r else lam(m,D)
def rhs(j,p,b,D):
    if j%p:
        return lam(j,D)*ch(D,p)*sum((v+b*D)%p==0 for v in [j,-j])
    if D%p:return 0
    if j%(p*p):
        r=j//p
        return lam(r,D)*sum(ch(v+b*D//p,p)*ch(v,p) for v in [r,-r])
    return 0 if D%(p*p) else p*rhs(j//(p*p),p,b,D//(p*p))
def main():
    count=0
    for p in (11,23):
        for b in (1,2):
            for D in range(1,5*p*p+1):
                if D%4>1:continue
                assert F(0,p,b,D)==0
                for j in [1,2,3,5,p,2*p,3*p,p*p,2*p*p,p**3]:
                    assert F(j,p,b,D)+F(-j,p,b,D)==rhs(j,p,b,D)
                    count+=1
    for p in (11,23):
        for j in (1,3,p,2*p,p*p):
            v=j
            while v%p==0:v//=p
            for D0 in range(4*v):
                if D0%4>1:continue
                for b in (1,2):
                    assert sum(rhs(j,p,b,D0+k*4*v) for k in range(1,1+p*j//v))==0
    print("checked",count,"paired values, all tested centres and CRT means")
if __name__=='__main__':main()
