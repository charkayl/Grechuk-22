"""Exact small-integer screen in a reciprocal 3-term Laurent subfamily."""
import itertools, json, platform, sys
import sympy as s

T=s.symbols('T')
def L(vals, exps): return sum(v*T**e for v,e in zip(vals,exps))
results=[]; checked=0
# X=a(T^5+T^-5)+p, Y=T^6+T^-6+q, Z=c(T^3+T^-3)+r.
# This is only a deliberately narrow reciprocal subfamily; endpoints are nonzero.
for a,p,q,c,r in itertools.product(range(-2,3), repeat=5):
    if not a or not c: continue
    X=L([a,p,a],[5,0,-5]); Y=L([1,q,1],[6,0,-6]); Z=L([c,r,c],[3,0,-3])
    F=s.expand(X**3+Y**2*Z+Z**2-2)
    checked+=1
    if F==0: results.append(dict(a=a,p=p,q=q,c=c,r=r))
manifest={"python":sys.version,"platform":platform.platform(),"sympy":s.__version__,"family":"X=a(T^5+T^-5)+p; Y=T^6+T^-6+q; Z=c(T^3+T^-3)+r", "ranges":"a,p,q,c,r in [-2,2], a*c != 0", "checked":checked,"solutions":results}
print(json.dumps(manifest,indent=2))
