import sympy as S
t=S.symbols('t',nonzero=True)
c,v=S.symbols('c v',nonzero=True)
def H(w):return 3*t*w*w+(6*t**5-2/(3*t))*w+2*t**9-20*t**3/3-2/(27*t**3)
def R(w):return (-8+1296*t**6+2808*t**12)/(81*t**4)*w+(-4-3636*t**6-23436*t**12+10692*t**18+5832*t**6)/(729*t**6)
def coeff(expr,n):return S.factor(S.expand(expr).coeff(t,n))
def run(d):
 if d==8:delta=52/(9*c)/t+v/t**2+S.Rational(2,27)/t**3;lead=c
 elif d==9:delta=52/(9*c)/t**2+S.Rational(2,27)/t**3;lead=c
 else:delta=S.Rational(2,27)/t**3;lead=S.Integer(78)
 w=lead*t**d
 def E(w):return 2*H(w)*delta+delta**2-R(w)
 for k in range(1,d+1):
  z=S.symbols('z')
  eq=coeff(E(w+z*t**(d-k)),d+8-k)
  sol=S.solve(eq,z)
  if len(sol)!=1:raise ValueError((d,k,eq,sol))
  w+=S.factor(sol[0])*t**(d-k)
  w=S.collect(w,t)
  print('d',d,'w',d-k,'=',S.factor(sol[0]),flush=True)
 rem=S.Poly(S.expand(t**6*E(w)),t)
 eq=[S.factor(S.together(x).as_numer_denom()[0]) for x in rem.all_coeffs() if x!=0]
 print('d',d,'remaining nonzero',len(eq),'first',eq[:5],flush=True)
 if d==10:print('d10 gcd',S.gcd_list(eq),flush=True)
 else:
  # Remove factors c (nonzero) and compute Groebner ideal with inverse variable.
  inv=S.symbols('inv')
  gb=S.groebner(eq+[inv*c-1],inv,v,c) if d==8 else S.groebner(eq+[inv*c-1],inv,c)
  print('d',d,'groebner',list(gb),flush=True)
for d in [10,9,8]:run(d)
