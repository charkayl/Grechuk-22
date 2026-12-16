import sympy as s
t,z,u,v=s.symbols('t z u v')
M=1+u*z+v*z*z
n=18;d=2
N=n*M-z*s.diff(M,z)
K=(n-d)*N-z*s.diff(N,z)
expr=s.series(M*N*K-2*N**3+6480*(1-z)*M**s.Rational(8,3),z,0,3).removeO().expand()
print('j1',s.factor(expr.coeff(z,1)))
u0=s.solve(expr.coeff(z,1),u)[0]
print('a1',u0,'j2',s.factor(expr.coeff(z,2).subs(u,u0)))
for n,d,L,W,C in [(18,2,(t*t+u)**9,t,6480),(9,1,(t+u)**9,1,810)]:
 J=s.cancel(s.diff(L,t)/t) if d==2 else s.diff(L,t)
 E=L*J*s.diff(J,t)-2*J**2*s.diff(L,t)
 rootpower=(t*t+u)**24 if d==2 else (t+u)**24
 residual=s.factor(E+C*W*rootpower)
 print('family n',n,'residual',residual)
 assert residual==0
