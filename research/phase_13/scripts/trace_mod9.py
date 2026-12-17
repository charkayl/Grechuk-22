"""XIII.57: Laurent coefficient comparisons in (Z/mod)[A]/(A^2-sA+k).
Pairs are coefficients in 1,A, and dictionaries index powers of S.
Only use e=0,1 because e^6 mod 9 is determined by divisibility by 3.
"""
assert __debug__
from itertools import product
def mul(a,b):
    return ((a[0]*b[0]-k*a[1]*b[1])%mod,(a[0]*b[1]+a[1]*b[0]+s*a[1]*b[1])%mod)
def add(a,b):return ((a[0]+b[0])%mod,(a[1]+b[1])%mod)
def w(a):return (a%mod,0)
def inv(a):
    r=conj(a)
    return mul(w(pow(mul(a,r)[0],-1,mod)),r)
def conj(a):return ((a[0]+s*a[1])%mod,-a[1]%mod)
def prod(a,b):
    r={}
    for i,x in a.items():
        for j,y in b.items():r[i+j]=add(r.get(i+j,w(0)),mul(x,y))
    return r
def scale(a,c):return {i:mul(x,c) for i,x in a.items()}
def plus(*objs):
    r={}
    for o in objs:
        for i,v in o.items():r[i]=add(r.get(i,w(0)),v)
    return r
def sq(a):return prod(a,a)

def test():
    A=(0,1)
    C=conj(A)
    i=mul(w(pow(4,-1,mod)),add(w(1),mul(w(-1),mul(A,A))))
    if mul(i,conj(i))[0]%3==0:return False
    p=inv(i)
    rhs=mul(w(pow(2,-1,mod)),add(mul(A,w(B)),w(-2)))
    q=mul(add(mul(conj(i),rhs),mul(w(3*M),conj(rhs))),inv(add(mul(i,conj(i)),w(-9*M*M))))
    U={3:p,1:q,-1:w(M)}
    V={1:w(1),-1:mul(conj(q),w(M)),-3:mul(conj(p),w(M**3))}
    G=plus(prod(U,V),{0:w(F)})
    K=plus(scale(sq(U),A),scale(sq(V),C),scale(prod(U,V),w(B)),{0:w(D)})
    H=plus(sq(K),scale(prod(sq(G),G),w(4)),scale(sq(sq(plus(U,V))),w(-1)),{0:w(-8*e**6)})
    if mod==9 and e==1:
        assert H[8]==w(6)
    return all(v==w(0) for v in H.values())
mod=3
r=[]
for s,k,M,B,D,F,e in product(range(3),range(3),range(3),range(3),range(3),range(3),(0,1)):
    if test():r.append((s,k,M,B,D,F,e))
print('mod3',r)
assert set(r)=={(0,0,1,0,0,0,0),(0,0,1,0,0,2,1)}
mod=9
t=[]
for base in r:
    for ds in product(range(3),repeat=6):
        s,k,M,B,D,F,e=[a+3*b for a,b in zip(base,ds+(0,))]
        if test():t.append((s,k,M,B,D,F,e))
assert len(t)==243 and all(e==0 and D==0 for s,k,M,B,D,F,e in t)
print("mod9 e unit: 0, coefficient at S^8 always 6")
print("mod9 e nonunit:",len(t),"all have D=0 mod9")
