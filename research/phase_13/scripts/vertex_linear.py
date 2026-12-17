from pathlib import Path
import sys
s=(Path(__file__).parent/'vertex_general.py').read_text()
exec(s.split("show('U'")[0].replace("if v and name","if False and name"))
def prim(v):return next(p for p,k in v.factor()[1] if p.degrees()[2]>0)
u=prim(U);v=prim(V)
def coeffs(p):
    return [R.from_dict({(i,j,0):v for (i,j,t),v in p.to_dict().items() if t==k}) for k in range(p.degrees()[2]+1)]
def prem(a,b):
    d=coeffs(b)
    while a and a.degrees()[2]>=b.degrees()[2]:
        e=a.degrees()[2]-b.degrees()[2]
        a=a*d[-1]-b*coeffs(a)[-1]*A**e
    return a
while u.degrees()[2]>1:
    b=prem(v,u);print('first',b.degrees(),flush=True)
    C=coeffs(b)
    g=C[0]
    for c in C[1:]:g=g.gcd(c)
    u,v=b//g,u
    show('G',g)
    print('now',u.degrees(),flush=True)
import json
Path('.build/subv.json').write_text(json.dumps([[(int(i),int(j),int(k),int(x)) for (i,j,k),x in p.to_dict().items()] for p in (u,w,den,h)]))
