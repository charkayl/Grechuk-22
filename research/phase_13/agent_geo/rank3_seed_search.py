from fractions import Fraction as F
from math import gcd, isqrt
from itertools import product

def test(x,u,r,b,p=None,return_poly=False):
    # coefficients in F_p, or rational if p is None
    if p:
        inv2=pow(2,-1,p)
        red=lambda v:v%p
    else:
        inv2=F(1,2)
        red=lambda v:v
    b1=red(r*x*inv2)
    b2=red((x+r)*inv2)
    l1=red(2*r*b1+2*(1-b))
    l2=red(2*r*(1+b)-4*b2)
    q11=red(-2*r*b+4*b2)
    q12=red(4*r*b2-4*b1)
    q22=red(-4*r*b1+4*b)
    # t=q1/q2: q=(-Q(t),t L(t),L(t))
    q0=[red(-q22),red(-q12),red(-q11)]
    q1=[0,l2,l1]
    q2=[l2,l1]
    def add(*args):
        a=[0]*max(map(len,args))
        for v in args:
            for i,c in enumerate(v):a[i]=red(a[i]+c)
        return a
    def scale(a,c):return [red(x*c) for x in a]
    def mul(a,b):
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):c[i+j]=red(c[i+j]+x*y)
        return c
    P0=add(q0,scale(q1,2*b2),scale(q2,-2*b1))
    P1=add(scale(q0,b1),scale(q1,-b))
    P2=add(scale(q2,b),scale(q0,-b2))
    def norm(a,b,c):
        return add(mul(mul(a,a),a),scale(mul(mul(b,b),b),2),scale(mul(mul(c,c),c),4),scale(mul(mul(a,b),c),-6))
    h=add(norm(P0,P1,P2),scale(norm(q0,q1,q2),red(u*u*inv2*inv2*(r**3-2))))
    while h and not h[-1]:h.pop()
    if return_poly:return h,(l1,l2,q11,q12,q22)
    if not h:return True
    d=len(h)-1
    if d%2:return False
    f=[1]
    inv=pow(h[-1],-1,p) if p else 1/h[-1]
    a=[red(c*inv) for c in h[::-1]]
    for i in range(1,d//2+1):
        f.append(red((a[i]-sum(f[j]*f[i-j] for j in range(1,i)))*inv2))
    return mul(f,f)==a

def ratvals(H):
    return [F(a,b) for b in range(1,H+1) for a in range(-H,H+1) if gcd(a,b)==1]
def search(seeds,H=30,primes=(5,7,11,13,17,19)):
    R=ratvals(H);B=[b for b in R if b]
    # values mod each p
    mods={v:tuple(v.numerator*pow(v.denominator,-1,p)%p if v.denominator%p else None for p in primes) for v in R}
    for x,u in seeds:
        allowed=[]
        for p in primes:
            allowed.append({(r,b) for r,b in product(range(p),repeat=2) if test(x%p,u%p,r,b,p)})
        c=0
        for r in R:
            rr=mods[r]
            for b in B:
                bb=mods[b]
                if not all(a is None or z is None or (a,z) in S for a,z,S in zip(rr,bb,allowed)):continue
                c+=1
                if test(x,u,r,b):
                    print('hit',x,u,r,b,test(x,u,r,b,return_poly=True),flush=True)
        print('seed',x,u,'allowed',list(map(len,allowed)),'survive',c,flush=True)

if __name__=='__main__':
    search([(0,-1),(0,2),(8,15),(8,34),(-32,-145),(-32,226),(20,31),(20,258),(-7,-5),(-7,69)],H=20)
