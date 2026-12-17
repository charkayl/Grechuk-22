"""General elimination at a marked ramified point x=f of the quotient.
python -B scripts/vertex_general.py 1 (a=theta+l theta^2) or 0 (a=theta^2)."""
from flint import fmpz_mpoly_ctx
import sys
R=fmpz_mpoly_ctx.get(['l','f','A']); l,f,A=R.gens()
zero=l*0; one=zero+1
D=(f,-one,zero)
a=(zero,one,l) if int(sys.argv[1]) else (zero,zero,one)
def mul(x,y):
    a,b,c=x;d,e,f=y
    return a*d+2*(b*f+c*e),a*e+b*d+2*c*f,a*f+b*e+c*d
def scale(x,z):return tuple(v*z for v in x)
def add(*xs):return tuple(sum(col) for col in zip(*xs))
def adj(x):
    a,b,c=x
    return a*a-2*b*c,2*c*c-a*b,b*b-a*c
def norm(x):return mul(x,adj(x))[0]
def tr(x):return 3*x[0]
def cross(x,y):return x[1]*y[2]-x[2]*y[1]
def show(name,v):
    print(name,'degrees',v.degrees(),'terms',len(v.to_dict()),flush=True)
    if v and name in ['den','common','resultant','f0','U','V']:
        print('factors',[(str(x) if len(x.to_dict())<20 else (x.degrees(),len(x.to_dict())),n) for x,n in v.factor()[1]],flush=True)
d=mul(mul(a,a),D); de=adj(d); Nd=norm(d); Na=norm(a); ND=norm(D)
H=add(d,(A,zero,zero))
F=mul(mul(H,H),adj(D))
# 4h d + W/d = (d+A)^2 / D modulo rationals.
den=4*ND*cross(d,de)
h=cross(F,de);w=4*Nd*cross(d,F)

disc=w.discriminant(2)
show1=lambda x:print([(str(p) if len(p.to_dict())<=20 else p.degrees(),k) for p,k in x.factor()[1]],flush=True)
show1(disc)
import ast
from pathlib import Path
lines=Path(sys.argv[2]).read_text().splitlines()
for row in lines:
    if row.startswith('factor '):
        T=R.from_dict({(i,j,0):v for i,j,v in ast.literal_eval(row.split(' ',2)[2])})
        poly=T.resultant(disc,0)
        if poly:show1(poly)
        else:print('common')
