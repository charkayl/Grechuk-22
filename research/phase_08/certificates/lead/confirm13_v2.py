"""Verify the claims consumed in the proof, check odd kernel data and lifting conditions."""
import json, flint, sys
from collections import Counter
from pathlib import Path
data=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'conic13_v2.json').read_bytes())
p=13
assert data['p']==p and data['tested']==1485160
f=lambda v:flint.nmod_poly(list(v),p)
count=Counter()
for a,b,e,S in data['hits']:
    x,y=f(a),f(b)
    d=(x.degree(),y.degree())
    count[d]+=1
    G=y**4+8-4*x**3
    F=G.factor()[1]
    assert e==sum(q.degree() for q,m in F if m%2)==2
    assert S==[i for i in range(p) if pow(int(G(i)),6,p) in [0,1]]
    if d==(4,2):
        assert a[1]==a[3]==b[1]==0 and G.degree()==12
        assert all(m in [1,2] for _,m in F)
        k=G.gcd(G.derivative())
        assert k.degree()==5 and k.gcd(k.derivative()).degree()==0 and k.gcd(x).degree()==0
        print("full",x,y,"double",k)
assert set(count)=={(1,1),(1,2),(2,1),(2,2),(4,2)}
print("PASS",data["tested"],sorted(count.items()))
