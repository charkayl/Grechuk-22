import sympy as S,sys
s=S.symbols('s')
x0=1+12*s**2+4*s**4
p=4*s+8*s**3
C=6*s+4*s**3
q=1+6*s**2
z0=-(1+30*s**2+60*s**4+8*s**6)
R=S.expand(C*q**3-p**3)
V=S.expand((C*C-z0)*q**2-3*x0*p**2)
print('x0,p,C,q,z0',x0,p,C,q,z0)
print('R',S.factor(R),'V',S.factor(V))
print('R²−Vq⁴',S.factor(R**2-V*q**4))
print('V−R²/q⁴',S.factor(V-R**2/q**4))
for label,f,g in [('R/q²',R,q**2),('V/R',V,R)]:
 quo,rem=S.div(f,g,s)
 print(label,'quotient',S.factor(quo),'remainder',S.factor(rem),'denominator after cancel',S.factor(S.denom(S.cancel(f/g))))
# identity along conjugate chord, with θ²=2
th,l,d=S.symbols('theta l d')
def red(f):return S.rem(S.Poly(f,th),S.Poly(th**2-2,th)).as_expr().expand()
print('x check',S.expand(red((1+s*th)**4)-x0-th*p))
print('y check',S.expand(red(th*(1+s*th)**3)-C-th*q))
print('z check',S.expand(red(-(1+s*th)**6)-z0+th*C*q))
print('surface identity',S.factor(x0**3+4*p*p*0+0) if False else S.factor(red((x0+th*p)**3+(C+th*q)**2*(z0+th*(d**6-C*q))+(z0+th*(d**6-C*q))**2-2*d**12)))
print('versions',sys.version,S.__version__)
