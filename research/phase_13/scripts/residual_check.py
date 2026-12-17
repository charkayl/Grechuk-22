"""Check the two sextics of Residual_Parameter_Check.md in a finite box.
Python integers throughout. Bit j is r=rows[j]."""
from math import isqrt,gcd
import sys
assert __debug__
H=int(sys.argv[1]) if len(sys.argv)>1 else 200000
def allowed(limit,good):
    ok=bytearray(b'\x01')*(limit+1)
    for i in range(2,limit+1):
        if ok[i] and i%24 not in good:
            ok[i::i]=b'\x00'*(limit//i)
    # Because {1,5} and {1,7} are multiplicatively closed, this also
    # gives exactly those integers whose every prime has allowed residue.
    assert all(i%24 in good for i in range(1,limit+1) if ok[i])
    return [i for i in range(1,limit+1) if ok[i]]
R=allowed(H,{1,5}); S=allowed(H,{1,7})
P=[31,17,41,83,53,101,23,7,29,37,43,61,13,11,5,19,47]
def lhs(r,s):
    r*=r;s*=s
    return r**3-6*r*s*s+8*s**3,2*r**3+3*r*r*s-2*s**3
def sieve(p):
    squares={3*i*i%p for i in range(p)}
    good=[i for i in range(p) if all(x%p in squares for x in lhs(i,1))]
    masks=[0]*p
    for j,r in enumerate(R):masks[r%p]|=1<<j
    rows=[sum(masks[i*s%p] for i in good) for s in range(p)]
    rows[0]=sum(masks) if all(x%p in squares for x in lhs(1,0)) else masks[0]
    return rows
masks=[(p,sieve(p)) for p in P]
tested=0;hits=[]
for s in S:
    bits=(1<<len(R))-1
    for p,w in masks:
        bits&=w[s%p]
        if not bits:break
    while bits:
        j=(bits&-bits).bit_length()-1
        bits^=1<<j
        r=R[j]
        if gcd(r,s)!=1:continue
        tested+=1
        if all(v>=0 and v%3==0 and isqrt(v//3)**2==v//3 for v in lhs(r,s)):hits.append((r,s))
print('H',H,'R',len(R),'S',len(S),'initial',len(R)*len(S),'tested',tested)
print('coprime solutions in these sets',hits)
assert hits==[(1,1)]
print('excluded normalized n <=',((H+1)**2-1)//3,'and symmetric height <=',((H+1)**2-1)//24)
