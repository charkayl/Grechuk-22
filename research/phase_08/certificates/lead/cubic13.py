"""Nonsingular or degenerate odd kernel for a polynomial Vieta quotient."""
import flint,itertools,json
from collections import Counter
p=13
f=lambda a: flint.nmod_poly(list(a),p)
F=range(13)
assert {a for a in range(1,13) for b in F if (a**4-4*b**3)%p==0}=={(4*i**3)%13 for i in range(1,13)}
rows=[];hits=[];ct=Counter()
for b,c in itertools.product(F,repeat=2):
    # y -> -y, T -> -T fixes 4T^3 + b T and negates c.
    if c>6:continue
    Y=f([c,b,0,4]);rows.append((Y,Y**4+8))
for a in itertools.product(F,repeat=4):
    X=f([*a,4]); v=4*X**3
    for Y,w in rows:
        g=w-v
        assert g
        ct[g.degree()]+=1
        if 2*g.gcd(g.derivative()).degree()<g.degree()-1:continue
        sd=sum(q.degree() for q,e in g.factor()[1] if e%2)
        if sd<=1:
            hits.append([list(map(int,X.coeffs())),list(map(int,Y.coeffs())),sd,list(map(int,g.coeffs()))])
print(json.dumps(dict(p=p,scan=sum(ct.values()),hist=ct,hits=hits),sort_keys=True))
