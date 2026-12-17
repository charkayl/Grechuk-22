"""Independent density calculation. No third-party libraries, no writes.
The reported intervals bound the product through B only, not its infinite tail.
"""
from math import isqrt
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as F

def primes(B):
    ok=bytearray([1])*(B+1)
    if B>=1:
        ok[0]=ok[1]=0
    for i in range(2,isqrt(B)+1):
        if ok[i]:
            ok[i*i::i]=bytes((B-i*i)//i+1)
    return ok

def gaussian(B,ok):
    found={}
    for a in range(1,isqrt(B)+1,2):
        for b in range(2,isqrt(B-a*a)+1,2):
            p=a*a+b*b
            if p%12!=1 or not ok[p]:
                continue
            if (p+1+2*a)%8:
                z=-a
            else:
                z=a
            assert (p+1+2*z)%8==0 and p not in found
            found[p]=(z,b)
    return found

def ap(p, found):
    if p%3==2:
        return 0
    d=2 if pow(2,(p-1)//3,p)==1 else -1
    if p%4==3:
        return d
    a,b=found[p]
    i=(-a*pow(b,-1,p))%p
    assert (i*i+1)%p==0
    z=pow(2,(p-1)//4,p)
    lifted={1:-2*a,p-1:2*a,i:-2*b,p-i:2*b}[z]
    k=next(v for v in (-2,0,2) if (lifted-v)%3==0)
    return d*(1+k)

def verify_small(p,v):
    if p<=4000:
        squares={i*i%p for i in range(1,p)}
        trace=-sum(0 if t==0 else (1 if t in squares else -1)
                   for t in ((x**3-2*x)%p for x in range(p)))
        d=sum((x**3-2)%p==0 for x in range(p))-1
        b=next(b for b in (-2,0,2) if (trace-b)%3==0)
        assert v==d*(1+b)
    if p<=211:
        reps=[0]*p
        for x in range(p):
            reps[x**3%p]+=1
        n=sum(reps[(2-z*z-y*y*z)%p] for y in range(p) for z in range(p))
        assert n==p*p+p*v

def euler(B):
    ok=primes(B)
    found=gaussian(B,ok)
    factors=[]
    for p in range(5,B+1):
        if ok[p]:
            z=ap(p,found)
            verify_small(p,z)
            if z:
                factors.append((p+z,p))
    def prod(rounding):
        with localcontext() as c:
            c.prec=38
            c.rounding=rounding
            r=Decimal(2)/3
            for n,d in factors:
                r=r*n/d
            return F(r)
    return prod(ROUND_FLOOR),prod(ROUND_CEILING)

def arch(N=131072):
    assert N>0 and N%2==0
    s=10**26
    a=0; b=2*s
    while b-a>1:
        r=(a+b)//2
        if r**3<=4*s**3:
            a=r
        else:
            b=r
    assert a**3<=4*s**3<b**3
    v=[0,0,0]
    for j in range(N+1):
        w=1 if j==0 or j==N else (4 if j%2 else 2)
        q0=3*N**4-3*N*N*j*j+j**4
        q1=N**3+4*j**3
        q2=4*N**12+j**12
        for i,(num,den) in enumerate(((N**4,q0),(N**3,q1),(j**4*N**8,q2))):
            v[i]+=w*isqrt(s*s*num//den)
    # f=P/sqrt(Q). Bound f^(4) by 10^9 as in DensityAudit.md.
    eps=F(10**9,180*N**4)
    l=[F(x,3*N*s)-eps for x in v]
    u=[F(x,3*N*s)+eps+F(1,s) for x in v]
    plus=(12*l[0]*s/b,12*u[0]*s/a)
    minus=(6*l[1]+24*l[2],6*u[1]+24*u[2])
    return plus,minus

def show(tag,iv):
    lo,hi=iv
    with localcontext() as c:
        c.prec=19
        c.rounding=ROUND_FLOOR
        a=Decimal(lo.numerator)/lo.denominator
        c.rounding=ROUND_CEILING
        b=Decimal(hi.numerator)/hi.denominator
    print(tag,'[',a,',',b,']')

if __name__=='__main__':
    for j in (4,9):
        assert sum((x**3+y*y*z+z*z-2)%j==0 for x in range(j)
                   for y in range(j) for z in range(j))=={4:12,9:72}[j]
    s=euler(2000000)
    pos,neg=arch()
    coeff=tuple(s[i]*(pos[i]+neg[i]) for i in range(2))
    show('S_p<=2000000',s)
    show('positive',pos)
    show('negative',neg)
    show('truncated coefficient',coeff)
    assert F(58651491861,10**10)<coeff[0]<coeff[1]<F(58651491862,10**10)
