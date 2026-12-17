"""Exact checks for Gamma_Three, Cubic_Weyl and Strong_Weyl.
These inspect the algebra and exponent bookkeeping, not the analytic inequalities.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random


def mul(x,y):
    a,b,c=x
    d,e,f=y
    return a*d+2*b*f+2*c*e, a*e+b*d+2*c*f, a*f+b*e+c*d


def adj(x):
    a,b,c=x
    return a*a-2*b*c,2*c*c-a*b,b*b-a*c


def norm(x):
    return mul(x,adj(x))[0]


def coord(x,i):
    a,b,c=x
    return ((a,2*c,2*b),(b,a,2*c),(c,b,a))[i]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                n//=p
                e+=1
            yield p,e
        p+=1
    if n>1:
        yield n,1


def check_pair(rng):
    p=1000000007
    w=pow(2,pow(3,-1,p-1),p)
    assert p%3==2 and pow(w,3,p)==2
    used=0
    for _ in range(500):
        g,h=[tuple(rng.randrange(1,7) for i in range(3)) for _ in range(2)]
        L,K=coord(g,0),coord(g,1)
        v=mul(adj(h),(0,0,1))
        assert dot(coord(h,0),v)==dot(coord(h,1),v)==0
        D,E=dot(L,v),dot(K,v)
        if D==E==0:
            assert all(a*h[0]==g[0]*b for a,b in zip(g,h))
            continue
        assert (D**3-2*E**3)%p
        i=next(i for i in range(3) if E*L[i]!=D*K[i])
        kap=(L[i]-w*K[i])*pow(D-w*E,-1,p)%p
        b,t=rng.randrange(1,1000),rng.randrange(1,1000)
        V=b*t*kap%p
        val=(D*V-b*t*L[i])**3-2*(E*V-b*t*K[i])**3
        assert val and val%p==0
        used+=1
    print('Projection checks:',used)


def check_crt(rng):
    prim=nonprim=badnontrivial=0
    for _ in range(5000):
        alpha=tuple(rng.randrange(1,13) for _ in range(3))
        gamma=tuple(rng.randrange(1,7) for _ in range(3))
        u=norm(alpha)
        if u<=1: continue
        g=norm(gamma)
        beta=mul(gamma,alpha)
        a,b,c=beta
        A,B,C=adj(beta)
        q=a**3-2*b**3
        if not q: continue
        qs=1
        for p,f in factors(abs(q)):
            if f==1 and (6*g)%p: qs*=p
        qb=abs(q)//qs
        assert gcd(qs,6*g*qb*a*b)==1
        aa=adj(alpha)
        ct=gcd(*aa)
        assert (ct==1)==(gcd(qs,C)==1 and gcd(ct,qb)==1)
        if ct!=1:
            nonprim+=1
            continue
        prim+=1
        if qb>1 and qs>1: badnontrivial+=1
        n=-aa[1]*pow(aa[2],-1,u)%u
        assert (n**3+2)%u==0
        assert all(v%u==0 for v in mul((n,1,0),aa))
        E=2*a*a*c+4*b*c*c-4*a*b*b
        H=4*a*c*c-4*a*a*b+4*b*b*c
        T=(-2*b*b,a*a+2*b*c,-a*b)
        T2=(2*a*b,-2*(b*b+a*c),a*a)
        assert mul(beta,T)==(E,q,0)
        assert mul(beta,T2)==(-H,0,q)
        assert C*E==-a*b*g*u-B*q and C*H==-a*a*g*u+A*q
        j1,j2=(q*n-E)//u,(q*n*n-H)//u
        assert j1*u+E==q*n and j2*u+H==q*n*n
        assert (j1*C-a*b*g)%abs(q)==(j2*C-a*a*g)%abs(q)==0
        h1,h2=rng.randrange(-20,21),rng.randrange(-20,21)
        J=h1*j1+h2*j2
        v=mul(gamma,tuple(-h1*x+h2*y for x,y in zip(T,T2)))
        assert all((J*x-y)%abs(q)==0 for x,y in zip(aa,v))
        sig=1 if q>0 else -1
        val=F(sig*pow(qs,-1,qb)*J,qb)
        val+=F(sig*pow(qb,-1,qs)*a*g*(h1*b+h2*a)*pow(C,-1,qs),qs)
        val+=F(h1*E+h2*H,q*u)
        assert (val-F(h1*n+h2*n*n,u)).denominator==1
        assert (h1**3+2*h2**3)%gcd(qs,a*g*(h1*b+h2*a))==0
    print('Primitive, non-primitive, both CRT factors >1:',prim,nonprim,badnontrivial)


def check_sizes():
    for tau,bmin,bmax,mod,power in [
            ('.007','1.21','1.215','.0003','.001'),
            ('.00724','1.2245','1.2246','.00202','.001004')]:
        t,lo,hi,m,eta=map(F,(tau,bmin,bmax,mod,power))
        assert 2*hi+7*t<F('2.5')
        assert lo-1-7*t>8*(m+eta+F('.0187'))
        assert 3*t-F('.0187')>2*eta
        assert (F('.231')-3*t-m)/3-2*F('.023')>F('.023')
    assert F('.020125')/3==F(161,24000)
    print('Exponent tests passed')


if __name__=='__main__':
    rng=Random(226)
    check_pair(rng)
    check_crt(rng)
    check_sizes()
