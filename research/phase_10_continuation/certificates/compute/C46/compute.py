import sympy as s,sys
a,b,T,t=s.symbols('a b T t')
S=(T**3-s.Rational(56,81))/s.Rational(26,729)
P=[T*S,1+S,1-2*S/3-S**2/27]
def red(f):return s.rem(s.Poly(f,T),s.Poly(T**2-a*T+b,T)).as_expr().expand()
Q=[red(f) for f in P]
P0=[f.coeff(T,0) for f in Q]
R=[f.coeff(T,1) for f in Q]
A=s.factor(R[0]**3+R[1]**2*R[2])
B=s.factor(3*P0[0]*R[0]**2+P0[2]*R[1]**2+2*P0[1]*R[1]*R[2]+R[2]**2)
print('P0',list(map(s.factor,P0)),flush=True)
print('R',list(map(s.factor,R)),flush=True)
print('A',A,'B',B,flush=True)
lam=s.factor(-B/A-a)
coords=[s.factor(s.cancel(x+lam*y)) for x,y in zip(P0,R)]
def wt(poly):
 p=s.Poly(poly,a,b)
 terms=p.terms();w=max(i+2*j for (i,j),c in terms)
 return w,s.factor(sum(c*a**i*b**j for (i,j),c in terms if i+2*j==w))
for name,f in zip('xyz',coords):
 num,den=s.fraction(f)
 print(name,'num',s.factor(num),'den',s.factor(den),flush=True)
 print('weights',wt(num),wt(den),flush=True)
 print('disc_b_den',s.factor(s.discriminant(den,b)),flush=True)
print('surface check',s.factor(coords[0]**3+coords[1]**2*coords[2]+coords[2]**2-2),flush=True)
print('versions',sys.version,s.__version__)
