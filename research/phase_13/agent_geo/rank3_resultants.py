from flint import fmpz_mpoly_ctx
import sys
x= int(sys.argv[1]) if len(sys.argv)>1 else 0
u= int(sys.argv[2]) if len(sys.argv)>2 else -1
C=fmpz_mpoly_ctx.get(['r','b','t']);r,b,t=C.gens()
b1=r*x;b2=x+r
l1=2*r*b1+4*(1-b);l2=4*r*(1+b)-4*b2
q11=-4*r*b+4*b2;q12=4*r*b2-4*b1;q22=-4*r*b1+8*b
L=l1*t+l2;q0=-(q11*t*t+q12*t+q22);q1=t*L;q2=L
P0=2*q0+2*b2*q1-2*b1*q2
P1=b1*q0-2*b*q1
P2=2*b*q2-b2*q0
N=lambda a,b,c:a**3+2*b**3+4*c**3-6*a*b*c
H=N(P0,P1,P2)+2*u*u*(r**3-2)*N(q0,q1,q2)
ctx=fmpz_mpoly_ctx.get(['r','b']);r,b=ctx.gens()
hh=[ctx.from_dict({(i,j):v for (i,j,k),v in H.to_dict().items() if k==n}) for n in range(7)]
g,f,e,d,c,b5,a=hh
Bn=4*a*c-b5*b5;Cn=8*a*a*d-b5*Bn
conds=[64*a**3*e-Bn**2-4*b5*Cn,64*a**4*f-Bn*Cn,256*a**5*g-Cn**2]
# strip irrelevant known factors for x=0
if x==0:
 print('r=0 conds',[G.subs({r:0}).factor() if False else ctx.from_dict({(i,j):v for (i,j),v in G.to_dict().items() if i==0}).factor() for G in conds],flush=True)
 clean=[]
 for G in conds:
  fac=G.factor()
  remain=ctx.constant(1)
  for f,n in fac[1]:
   if f==r or f==b-1:continue
   remain*=f
  clean.append(remain)
 ctx2=fmpz_mpoly_ctx.get(['R','b'])
 assert all(i%3==0 for G in clean for i,j in G.to_dict())
 clean=[ctx2.from_dict({(i//3,j):v for (i,j),v in g.to_dict().items()}) for g in clean]
else:
 clean=conds
print('computing res',flush=True)
res1=clean[0].resultant(clean[1],1);print('res1 deg',res1.total_degree(),flush=True)
res2=clean[0].resultant(clean[2],1);print('res2 deg',res2.total_degree(),flush=True)
G=res1.gcd(res2);print('gcd factors',G.factor(),flush=True)
