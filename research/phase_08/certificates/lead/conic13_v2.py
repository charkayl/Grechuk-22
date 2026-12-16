"""Independent G odd-kernel enumeration using python-flint. No lifting claim."""
import itertools, json, flint
from collections import Counter
p=13
f=lambda v:flint.nmod_poly(list(v),p)
T=f([0,1])
def coeff(P): return list(map(int,P.coeffs()))
def reps(k):
    return sorted({min(v*z%p for z in range(1,p) if pow(z,k,p)==1) for v in range(1,p)})
assert set(u*u*z%p for u in range(1,p) for z in range(1,p) if pow(z,4,p)==1)==set(range(1,p))
ys=[T*T+c for c in range(7)]+[T]+[f([c]) for c in [0]+reps(4)]
ys=[(y,y**4+8) for y in ys]
scan=Counter();hits=[]
for d in range(5):
    for c in reps(3)+([0] if d==0 else []):
        for low in itertools.product(range(p),repeat=d):
            x=f([*low,c]);u=4*x**3
            for y,v in ys:
                if d==0 and y.degree()<=0:continue
                g=v-u
                assert g
                scan[str((x.degree(),y.degree()))]+=1
                if g.gcd(g.derivative()).degree()*2 < g.degree()-2:continue
                sd=sum(F.degree() for F,e in g.factor()[1] if e%2)
                if sd<=2:
                    hits.append([coeff(x),coeff(y),sd,[i for i in range(p) if pow(int(g(i)),6,p) in [0,1]]])
print(json.dumps(dict(flint=flint.__version__,p=p,tested=sum(scan.values()),hist=dict(scan),hits=hits),sort_keys=True))
