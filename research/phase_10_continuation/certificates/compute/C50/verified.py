import sympy as s
t,c,u,U=s.symbols('t c u U',nonzero=True)
F=t**24+540*t**12-108;B=c*F
w0=-t**4*(t**12+738)/468
def A(w):return 3*t*w*w+6*t**5*w+2*t**3*(t**6-B)
def C(w):return w**3+(B-t**6-3*t**2*w)**2-2
a0=s.cancel(A(w0)/B);c0=s.cancel(C(w0)/B)
Q=s.factor(a0*a0-4*c0)
print('A/B',s.factor(a0))
print('C/B',s.factor(c0))
print('Q',Q)
Q0=s.factor(Q.subs(t**6,u)) # powers t12 etc may not replace
Q0=s.Poly(s.expand(Q).subs(t,u**s.Rational(1,6)),u).as_expr()
print('quartic',s.factor(Q0))
disc=s.factor(s.discriminant(Q0,u))
print('disc_u',disc)
num=s.fraction(disc)[0]
print('rational c roots',s.polys.polytools.ground_roots(num,c))
def modF(f):return s.factor(s.rem(s.Poly(f,t),s.Poly(F,t)).as_expr())
print('A/B mod F at w0+BU',modF(s.cancel(A(w0+B*U)/B)))
print('C/B mod F at w0+BU',modF(s.cancel(C(w0+B*U)/B)))
v0,v1=s.symbols('v0 v1');w=t**4*(v0+v1*t**12)
aa=s.Poly(s.rem(s.Poly(3*t*w*w+6*t**5*w+2*t**9,t),s.Poly(F,t)).as_expr(),t)
cc=s.Poly(s.rem(s.Poly(w**3+(-t**6-3*t**2*w)**2-2,t),s.Poly(F,t)).as_expr(),t)
print('v solutions',s.solve(aa.all_coeffs()+cc.all_coeffs(),[v0,v1],dict=True))
