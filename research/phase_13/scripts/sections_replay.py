"""Second implementation of the F13 enumeration. Run python -B scripts/sections_replay.py."""
from pathlib import Path
import sys,itertools
from flint import nmod_poly as Polynomial
from collections import Counter,deque
p=13
one=Polynomial([1],p)
q=Polynomial([0,1],p)
idx=range(4)
def cubic(P):
    x,y,z,w=P
    return x**3+z*(y*y+w*z)-2*w**3
def polar(P,A):
    x,y,z,w=P
    a,b,c,d=A
    return 3*x*x*a+y*y*c+2*y*z*b+z*z*d+2*w*z*c-6*w*w*d
def vec(A,s,B,t):
    return tuple(s*a+t*b for a,b in zip(A,B))
def unit(j):
    return tuple(int(i==j) for i in idx)
def directions(n):
    for i in range(n):
        for w in itertools.product(range(p),repeat=n-i-1):
            yield (0,)*i+(1,)+w
def norm(P):
    s=pow(next(a%p for a in P if a%p),-1,p)
    return tuple(a*s%p for a in P)
def pencils():
    # The rational basepoint of least lexicographic order indexes a line.
    # Pick a direction modulo it. No RREF search in the dual space.
    for A in directions(4):
        if cubic(A)%p:continue
        i=A.index(1)
        for U in directions(3):
            B=U[:i]+(0,)+U[i:]
            j=B.index(1)
            base=[A]
            for k in range(p):
                v=vec(B,1,A,k)
                if cubic(v)%p==0:
                    base.append(norm(v))
            if min(base)!=A:continue
            labels=[]
            for P in base:
                D=A if P!=A else B
                r=1 if polar(P,D)%p else 2 if polar(D,P)%p else 3
                labels += [P]*r
            assert len(labels) in (1,3)
            c,d=[k for k in idx if k not in (i,j)]
            N=vec(unit(c),q,unit(d),one)
            yield A,B,N,labels
def canonical(P):
    P=tuple(a*one for a in P)
    g=P[3]
    for x in P[:3]:g=g.gcd(x)
    assert g
    V=tuple(x//g for x in P)
    u=pow(int(next(x for x in V if x).leading_coefficient()),-1,p)
    return tuple(x*u for x in V)
def reflect(P,Y,M,N):
    # P is a constant point. The plane is spanned by P,M,N.
    if Y==P:
        T=vec(N,polar(P,M),M,-polar(P,N))
        assert not polar(P,T)
        return canonical(vec(P,cubic(T),T,-polar(T,P)))
    return canonical(vec(P,polar(Y,P),Y,-polar(P,Y)))
def hn(h):
    return (sum(b*b for b in h)-1)//2
def forward(A,B,N,L):
    # Cayley graph, starting at all rational basepoints. No order exclusions.
    todo=deque()
    seen=set()
    for i,P in enumerate(L):
        h=tuple(int(j==i) for j in range(3))
        todo.append((h,P))
        seen.add(h)
    if len(L)==1:
        # H-2P and H-2(H-2P); for the latter use two of A,B,N independent mod T.
        T=reflect(A,A,B,N)
        if max(a.degree() for a in T)==0:
            T=norm(tuple(int(a[0]) for a in T))
        for M,K in ((A,B),(B,N),(A,N)):
            U=vec(K,polar(T,M),M,-polar(T,K))
            raw=vec(T,cubic(U),U,-polar(U,T))
            if any(c*one for c in raw):
                S=canonical(raw)
                break
        else:raise AssertionError()
        assert not cubic(S)
        todo.append(((3,-1,-1),S))
        seen.add((3,-1,-1))
    while todo:
        h,Y=todo.popleft()
        n=hn(h)
        if n and max(z.degree() for z in Y)==3*n and Y[3]:
            yield n,Y
        for i,P in enumerate(L):
            v=tuple(1-b-int(j==i) for j,b in enumerate(h))
            if v in seen or hn(v)<=n or hn(v)>10:continue
            M=B if P==A else A
            if n and max(z.degree() for z in Y)==0:
                z=norm(tuple(int(u[0]) for u in Y))
            else:z=Y
            S=reflect(P,z,M,N)
            assert not cubic(S) and max(t.degree() for t in S)<=3*hn(v)
            seen.add(v)
            todo.append((v,S))
    # Check reachability even if a repeated basepoint gives coinciding points.
    assert seen==targets[len(L)],(L,targets[len(L)]-seen)
targets={1:set(),3:set()}
for h in itertools.product(range(-5,6),repeat=3):
    if sum(h)==1 and hn(h)<=10:
        targets[3].add(h)
        if h[1]==h[2]:targets[1].add(h)
def run():
    shape=Counter()
    counts=Counter()
    hits=Counter()
    for A,B,N,L in pencils():
        shape[tuple(sorted(Counter(L).values()))]+=1
        seen=set()
        for n,Y in forward(A,B,N,L):
            key=tuple(tuple(int(t) for t in z) for z in Y)
            if key in seen:continue
            seen.add(key)
            counts[n]+=1
            f=Y[-1]
            factors=[(a.degree(),b) for a,b in f.factor()[1]]
            if f.degree()<3*n:factors.append((1,3*n-f.degree()))
            if sum(a for a,b in factors)>2:continue
            s=tuple(sorted(factors))
            hits[n,s]+=1
            if n!=1:
                print('survivor',n,s,A,B,key,flush=True)
                if n==2:
                    assert A[0]==B[0]==0 and (A[2]*B[3]-A[3]*B[2])%p==0
                    poles=[(q-r,1) for r in range(13) if not f(r)]
                    if f.degree()<3*n:poles.append((None,1))
                    images=set()
                    for g,_ in poles:
                        pt=tuple(int(v[3*n] if g is None else (v%g)[0]) for v in Y)
                        images.add(norm(pt))
                    assert images=={unit(1),unit(2)}
                else:assert A[0]==B[0]==A[1]==B[1]==0
    print('rational base',sorted(shape.items()))
    print('distinct',sorted(counts.items()))
    print('at most two ends',sorted(hits.items()))
    assert hits=={(1,((1,1),(1,2))):4056,(2,((1,3),(1,3))):8,(5,((1,6),(1,9))):1,(8,((1,6),(1,18))):1}
if __name__=='__main__':run()
