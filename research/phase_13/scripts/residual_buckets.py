"""Independent finite check. Generate candidates by prime products and
filter on residue pairs, with no division mod p or big-integer bit sets."""
from math import gcd,isqrt
from itertools import product
from collections import defaultdict
import sys
assert __debug__
H=int(sys.argv[1]) if len(sys.argv)>1 else 500000
prime=bytearray([1])*(H+1)
for i in range(2,isqrt(H)+1):
    if prime[i]:prime[i*i::i]=bytes(1+(H-i*i)//i)
def generate(allowed):
    v=[1]
    for p in range(2,H+1):
        if not prime[p] or p%24 not in allowed:continue
        q=p
        base=len(v)
        while q<=H:
            top=H//q
            if top<min(allowed-{1}):v.append(q)
            else:v.extend(x*q for x in v[:base] if x<=top)
            q*=p
    assert len(v)==len(set(v))
    return v
R=generate({1,5});S=generate({1,7})
def pair(r,s):
    # Work with the original m,n binary cubics, multiplied by 6^3.
    m=s*s-r*r;n=2*r*r+4*s*s
    return (((32*m+72*n)*m+12*n*n)*m+n**3,((-16*m+24*n)*m-18*n*n)*m+n**3)
def table(p):
    squares={216*k*k%p for k in range(p)}
    return [[r for r in range(p) if all(c%p in squares for c in pair(r,s))] for s in range(p)]
ps=[31,17,41]
tables=list(map(table,ps))
more=[(p,[set(a) for a in table(p)]) for p in [83,53,23,29,37,43,61,13,7,11,5,19,47,101]]
buckets=defaultdict(list)
for r in R:buckets[tuple(r%p for p in ps)].append(r)
surv=[];hits=[]
for s in sorted(S):
    for k in product(*(t[s%p] for p,t in zip(ps,tables))):
        for r in buckets.get(k,()):
            if not all(r%p in t[s%p] for p,t in more):continue
            if gcd(r,s)>1:continue
            surv.append((r,s))
            a,b=pair(r,s)
            assert a%216==b%216==0
            if all(c>=0 and isqrt(c//216)**2*216==c for c in (a,b)):hits.append((r,s))
print('H',H,'sizes',len(R),len(S),'post sieve',surv)
print('integer square matches',hits)
assert hits==[(1,1)]
