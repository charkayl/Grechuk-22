"""Enumerate all possible one-ended F13 sections in degree <= 30.
Uses nmod_poly from python-flint 0.9.0. No random choices. Run python -B.
"""
from collections import Counter
from itertools import combinations, product
from pathlib import Path

import sys

from flint import nmod_poly
p=13
Q=nmod_poly([0,1],p)
U=Q**0
Z=0*U
ranges=tuple(range(4))

def F(V):
    x,y,z,w=V
    return x**3+y*y*z+z*z*w-2*w**3

def grad(V):
    x,y,z,w=V
    return 3*x*x, 2*y*z, y*y+2*z*w, z*z-6*w*w

def dot(A,B):
    return sum(a*b for a,b in zip(A,B))

def lines():
    """RREF equations L0=L1=0, vectors E,F span their kernel."""
    for i,j in combinations(ranges,2):
        free=[k for k in ranges if k not in (i,j)]
        slots=[(a,k) for a,h in enumerate((i,j)) for k in free if k>h]
        for vec in product(range(p),repeat=len(slots)):
            L=[[0]*4,[0]*4]
            L[0][i]=1
            L[1][j]=1
            for (a,k),v in zip(slots,vec):
                L[a][k]=v
            EF=[]
            for k in free:
                u=[0]*4
                u[k]=1
                u[i]=-L[0][k]%p
                u[j]=-L[1][k]%p
                EF.append(tuple(u))
            yield tuple(L[0]),tuple(L[1]),EF[0],EF[1]

def base(E,H):
    """Rational proper basepoints with lengths of their clusters."""
    R=[]
    for i in range(p+1):
        A=E if i==p else tuple((i*x+y)%p for x,y in zip(E,H))
        if F(A)%p:
            continue
        B=H if i==p else E
        order=1 if dot(grad(A),B)%p else 2 if dot(grad(B),A)%p else 3
        if order==3:
            assert F(B)%p
        R.append((A,order))
    assert sum(j for _,j in R) in (0,1,3)
    return tuple(R)

def normalized(A,L):
    """Primitive polynomial coordinates, first nonzero entry monic."""
    g=next(c for c in A if c)
    for c in A:
        if c:
            g=g.gcd(c)
        if not g.degree():
            break
    if g.degree():
        A=tuple(a//g for a in A)
    a=next(c for c in A if c)
    m=int(a.leading_coefficient())
    if m!=1:
        A=tuple(c*pow(m,-1,p) for c in A)
    assert not dot(A,L) and not F(A)
    return A

def chord(A,B,L):
    """Third intersection. A=B invokes the tangent in the pencil plane."""
    G=grad(A)
    if A!=B:
        r=dot(G,B)
        s=dot(grad(B),A)
    else:
        omit=next(i for i,a in enumerate(A) if a)
        i,j,k=[v for v in ranges if v!=omit]
        C=[Z,Z,Z,Z]
        for a,b,c in [(i,j,k),(j,k,i),(k,i,j)]:
            C[a]=G[b]*L[c]-G[c]*L[b]
        B=tuple(C)
        assert any(B) and not dot(G,B) and not dot(L,B)
        r=dot(grad(B),A)
        s=F(B)
    C=tuple(r*b-s*a for a,b in zip(A,B))
    assert any(C)
    return normalized(C,L)

def index(nmax=10):
    result=[]
    for h in product(range(-4,5),repeat=3):
        if sum(h)!=1:
            continue
        n=(sum(v*v for v in h)-1)//2
        if not 1<=n<=nmax or max(h)>n:
            continue
        result.append((n,h))
    return tuple(sorted(result))

poss=index()
known={}
for h in product(range(-4,5),repeat=3):
    if sum(h)==1:
        known[h]=(sum(v*v for v in h)-1)//2
powers={n:[(Q-i)**(3*n) for i in range(p)] for n,h in poss}

def singleton(W,n):
    if W.degree()==0:
        return "inf"
    if W.degree()!=3*n:
        return None
    lead=int(W[3*n])
    a=(-int(W[3*n-1])*pow(3*n*lead,-1,p))%p
    return a if W==lead*powers[n][a] else None

def sections(L0,L1,R):
    L=tuple(U*a+Q*b for a,b in zip(L0,L1))
    Ps=tuple(normalized(tuple(U*x for x in P),L) for P,j in R for _ in range(j))
    if len(Ps)==1:
        # Other two basepoints are conjugate. Their sum as divisor class is H-P.
        P=Ps[0]
        T=chord(P,P,L)
        V=chord(T,T,L)
        M=chord(P,V,L)
        yield 1,(-1,1,1),T
        yield 5,(3,-1,-1),V
        yield 8,(-3,2,2),M
        return
    assert len(Ps)==3
    cache={tuple(int(i==j) for i in range(3)):P for j,P in enumerate(Ps)}
    def term(h):
        if h not in cache:
            i=h.index(min(h))
            assert h[i]<0
            k=tuple(1-h[j]-int(i==j) for j in range(3))
            assert known[k]==known[h]+h[i]
            cache[h]=chord(Ps[i],term(k),L)
        return cache[h]
    for n,h in poss:
        if all(Ps[i]!=Ps[i+1] or h[i]<=h[i+1] for i in (0,1)):
            yield n,h,term(h)

def dual(W,n):
    if n%2:
        return None
    m=3*n//2
    d=W.degree()
    if d not in (m,2*m):
        return None
    W=W*pow(int(W[d]),-1,p)
    a=int(W[d-1])*pow(m,-1,p)%p
    if d==m:
        return ('split',1,a) if W==(Q+a)**m else None
    b=(int(W[d-2])-(m*(m-1)//2)*a*a)*pow(m,-1,p)%p
    disc=(a*a-4*b)%p
    if not disc or W!=(Q**2+a*Q+b)**m:
        return None
    return ('split' if pow(disc,(p-1)//2,p)==1 else 'nonsplit',a,b)

def unequal_split(W,n):
    degree=W.degree()
    poles=[] if degree==3*n else [('inf',3*n-degree)]
    for a in range(p):
        if W(a):
            continue
        if len(poles)==2:
            return None
        e=0
        r=Q-a
        while W.degree()>0 and not W(a):
            W=W//r
            e+=1
        poles.append((a,e))
    if len(poles)==2 and W.degree()==0 and poles[0][1]!=poles[1][1]:
        return tuple(poles)
    return None

def endpoint(A,n,a):
    L=tuple(int(f[3*n]) if a=='inf' else int(f(a)) for f in A)
    assert any(L) and F(L)%p==0 and L[3]==0
    v=next(x for x in L if x)
    return tuple((x*pow(v,-1,p))%p for x in L)

def run():
    types=Counter()
    tests=Counter()
    degreeOK=Counter()
    accepted=Counter()
    double=Counter()
    unequal=Counter()
    count=0
    for L0,L1,E,H in lines():
        count+=1
        R=base(E,H)
        key=tuple(sorted(j for _,j in R))
        types[key]+=1
        if not R:
            continue
        for n,h,A in sections(L0,L1,R):
            tests[n]+=1
            d=max(x.degree() for x in A)
            assert d<=3*n
            if d!=3*n:
                continue
            degreeOK[n]+=1
            W=A[3]
            if not W:
                continue
            q=singleton(W,n)
            if q is not None:
                accepted[n]+=1
                if accepted[n]<=10:
                    print("candidate",n,h,L0,L1,R,q,flush=True)
            pair=dual(W,n)
            if pair is not None:
                double[n,pair[0]]+=1
                assert n==2 and pair==('split',1,0)
                assert L0==(1,0,0,0) and L1[:3]==(0,0,1)
                assert {endpoint(A,n,0),endpoint(A,n,"inf")}=={(0,1,0,0),(0,0,1,0)}
                if double[n,pair[0]]<=10:
                    print("dual",n,h,L0,L1,R,pair,flush=True)
                    print("dual_coordinates",A,flush=True)
            else:
                pp=unequal_split(W,n)
                if pp is not None:
                    k=n,tuple(sorted(e for _,e in pp))
                    unequal[k]+=1
                    if n!=1:
                        assert L0==(1,0,0,0) and L1==(0,1,0,0)
                        assert pp in ((('inf',6),(0,9)),(('inf',6),(0,18)))
                        if n==5:
                            assert {endpoint(A,n,0),endpoint(A,n,"inf")}=={(0,1,0,0),(0,0,1,0)}
                    if unequal[k]<=4:
                        print("unequal",n,h,L0,L1,R,pp,flush=True)
    assert count==(p*p+1)*(p*p+p+1)
    for label,v in [('lines',types),('sections',tests),('degree',degreeOK),('one end',accepted),('two ends',double),('unequal split',unequal)]:
        print(label,sorted(v.items()),flush=True)
    assert not accepted
    assert double=={(2,'split'):8}
    assert unequal=={(1,(1,2)):4056,(5,(6,9)):1,(8,(6,18)):1}

if __name__=="__main__":
    run()
