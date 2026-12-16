import sympy as S,sys
x,y,d,s,a,b=S.symbols('x y D s a b')
def red(f):
 return S.rem(S.Poly(S.expand(f),y),S.Poly(y*y-x**3-d,y)).as_expr().expand()
psi={1:S.Integer(1),2:2*y,3:3*x**4+12*d*x,4:4*y*(x**6+20*d*x**3-8*d*d)}
psi[5]=red(psi[4]*psi[2]**3-psi[3]**3)
psi[6]=red(S.cancel(psi[3]*(psi[5]*psi[2]**2-psi[4]**2)/(2*y)).subs(y**2,x**3+d))
# Prefer relation by clearing denominator to avoid rational y terms.
print('psi5',S.factor(psi[5]),flush=True)
def quotient(n):
 den=red(psi[n]**2)
 phi=red(x*den-psi[n-1]*psi[n+1])
 print('n',n,'phi',S.factor(phi),'psi²',S.factor(den),flush=True)
 # normalize D=1, reduce x powers into s using congruence classes
 def cv(poly):
  p=S.Poly(S.expand(poly),x)
  assert all(k[0]%3==0 for k,c in p.terms())
  return sum(c*s**(k[0]//3) for k,c in p.terms())
 f=cv(phi.subs(d,1)**3)
 g=cv(den.subs(d,1)**3)
 out=S.factor(f/g)
 print('f',S.factor(f),'g',S.factor(g),'s_n',out,flush=True)
 return out
r3=quotient(3);r5=quotient(5)
for n,r in [(3,r3),(5,r5)]:
 num,den=S.fraction(r)
 N=S.factor(S.together(r).as_numer_denom()[0]);Q=S.factor(S.together(r).as_numer_denom()[1])
 def hom(f):
  p=S.Poly(f,s);deg=p.degree()
  return S.factor(sum(c*a**k[0]*b**(deg-k[0]) for k,c in p.terms()))
 print('n',n,'hom N',hom(N),'hom Q',hom(Q),flush=True)
P=32*(a+b)**2*(a*a+20*a*b-8*b*b)-27*a*(a+4*b)**3
print('P',S.factor(P),'disc',S.factor(S.discriminant(P.subs(b,1),a)),flush=True)
print('disc factors',S.factorint(S.discriminant(P.subs(b,1),a)),flush=True)
print('rational roots',S.polys.polytools.ground_roots(P.subs(b,1),a),'gcd',S.gcd(P,S.diff(P,a)),flush=True)
print('res P,Pa',S.factor(S.resultant(P,S.diff(P,a),a)),flush=True)
c=a+4*b;lam=S.symbols('lambda')
print('congruence remainder',S.rem(S.Poly(27*(a*c*c*lam)**3+c**9*lam**3,a),S.Poly(a+b,a)).as_expr(),flush=True)
print('versions',sys.version,S.__version__)
