import sympy as s,sys
a,b,z,t,d=s.symbols('a b z t d')
T=a+b*z
P=[4*T**4,4*T**3,z-8*T**6]
def red(f):return s.Poly(s.rem(s.Poly(f,z),s.Poly(z*z-2,z)).as_expr(),z).as_expr().expand()
P=list(map(red,P))
P0=[s.factor(f.coeff(z,0)) for f in P]
R=[s.factor(f.coeff(z,1)) for f in P]
A=s.factor(R[0]**3+R[1]**2*R[2])
B=s.factor(3*P0[0]*R[0]**2+P0[2]*R[1]**2+2*P0[1]*R[1]*R[2]+R[2]**2)
print('P0',P0,'R',R,flush=True)
print('A',A,'B',B,flush=True)
coords=[s.factor(s.cancel(x-B*y/A)) for x,y in zip(P0,R)]
def top(f):
 p=s.Poly(f,a,b);n=p.total_degree()
 return n,s.factor(sum(c*a**i*b**j for (i,j),c in p.terms() if i+j==n))
for name,f in zip('xyz',coords):
 n,q=s.fraction(f)
 print(name,'num',s.factor(n),'den',s.factor(q),flush=True)
 print('top',top(n),top(q),flush=True)
 print('disc_b',s.factor(s.discriminant(q,b)),flush=True)
print('surface',s.factor(coords[0]**3+coords[1]**2*coords[2]+coords[2]**2-2),flush=True)
print('versions',sys.version,s.__version__)
