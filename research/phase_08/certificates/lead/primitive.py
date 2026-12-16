"""Exact finite check after an explicit canonical height bound. No EC library."""
from math import gcd, isqrt
from fractions import Fraction as F
import json
def height(s):
    return max(abs(s.numerator),s.denominator)
def case(x,y,z):
    assert z*z+z*y*y+x**3==2
    A=x**3-2
    assert A>0 and y!=0
    pairs=[]
    for u in range(1,isqrt(A)+1):
        if A%u:continue
        v=A//u
        if isqrt(u+v)**2==u+v:pairs.append([u,v])
    res=[]
    for t in (None,z,-z-y*y):
        D=F(y**4+8,4) if t is None else F(2-t*t)
        out=height(-F(x**3)/D)
        assert out**3>16*46656
        # C^12= (16*46656)^4 *729 * Hout^3
        rhs=(16*46656)**4*729*out**3
        limit=1
        while (limit**3)**12*D.denominator**12<=rhs*abs(D.numerator)**12:limit*=2
        hits=[]
        for x0 in range(-limit,limit+1):
            r=F(y**4+8-4*x0**3) if t is None else F(t*(2-t*t-x0**3))
            if r<0 or isqrt(r.numerator)**2!=r:continue
            if height(-F(x0**3)/D)**12<=rhs:
                hits.append([x0,isqrt(r.numerator)])
        res.append(dict(t=t,D=str(D),out=out,limit=limit,hits=hits))
    return dict(P=[x,y,z],pairs=pairs,fibers=res)
out=[case(8,7,-15),case(301,330,-108649)]
assert out[0]['pairs']==[[15,34]]
assert out[1]['pairs']==[[251,108649]]
for row in out:
    assert all(h[0]==row['P'][0] for d in row['fibers'] for h in d['hits'])
print(json.dumps(out,sort_keys=True))
