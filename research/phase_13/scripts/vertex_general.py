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
show('den',den)
show('h',h)
show('w',w)
# p=(a^2-2h+A/D)/2, q=1/(2aD). h,w both divided by den.
L=2*den*Na*ND
P=add(scale(mul(a,a),den*Na*ND),(-2*h*Na*ND,zero,zero),scale(adj(D),A*den*Na))
Q=scale(mul(adj(a),adj(D)),den)
# coefficients of [N(1+a t+b t²)-N(1-a t+c t²)]/(2 B t²), t=B s, B^2=w/den
# scaled uniformly by den^3 L^3
aa=adj(a);pp=adj(P);qq=adj(Q)
f0=-tr(Q)*den**3*L**2
f1=(Na*L-tr(mul(a,P)))*den**3*L**2
f2=w*(tr(mul(P,Q))-tr(P)*tr(Q)-L*tr(mul(aa,Q)))*den**2*L
f3=w*tr(mul(a,add(scale(pp,den),scale(qq,w))))*den*L
f4=-w**2*(den*tr(mul(pp,Q))+w*norm(Q))
fs=[f0,f1,f2,f3,f4]
g=f0
for x in fs[1:]:g=g.gcd(x)
f0,f1,f2,f3,f4=[x//g for x in fs]
for i,x in enumerate([f0,f1,f2,f3,f4]):show('f'+str(i),x)
j=4*f0*f2-f1**2
U=8*f0**2*f3-f1*j
V=64*f0**3*f4-j**2
show('U',U);show('V',V)
G=U.gcd(V)
show('common',G)
if True:
    res=(U//G).resultant(V//G,2)
    show('resultant',res)
    for j,(p,k) in enumerate(res.factor()[1]):
        if k<=4:
            print('factor',j,[(int(i),int(t),int(v)) for (i,t,z),v in p.to_dict().items()],flush=True)
