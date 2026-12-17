from flint import fmpz_mpoly_ctx
import sys
x= int(sys.argv[1]) if len(sys.argv)>1 else 0
u= int(sys.argv[2]) if len(sys.argv)>2 else -1
C=fmpz_mpoly_ctx.get(['r','b','t']);r,b,t=C.gens()
# twice C coefficients
b1= r*x
b2=x+r
l1=2*r*b1+4*(1-b); l2=4*r*(1+b)-4*b2
q11=-4*r*b+4*b2;q12=4*r*b2-4*b1;q22=-4*r*b1+8*b
L=l1*t+l2
q0=-(q11*t*t+q12*t+q22);q1=t*L;q2=L
P0=2*q0+2*b2*q1-2*b1*q2
P1=b1*q0-2*b*q1
P2=2*b*q2-b2*q0
N=lambda a,b,c:a**3+2*b**3+4*c**3-6*a*b*c
H=N(P0,P1,P2)+2*u*u*(r**3-2)*N(q0,q1,q2)
ctx=fmpz_mpoly_ctx.get(['r','b'])
hh=[ctx.from_dict({(i,j):v for (i,j,k),v in H.to_dict().items() if k==n}) for n in range(7)]
g,f,e,d,c,b,a=hh
Bn=4*a*c-b*b; Cn=8*a*a*d-b*Bn
conds=[64*a**3*e-Bn**2-4*b*Cn,64*a**4*f-Bn*Cn,256*a**5*g-Cn**2]
print('a factor',a.factor(),flush=True)
for i,G in enumerate(conds):
 fac=G.factor()
 print('cond',i,'const',fac[0],[(str(f) if len(str(f))<500 else str(f)[:200]+'... ('+str(len(str(f)))+')',e) for f,e in fac[1]],flush=True)
