import sympy as s
t=s.symbols('t',nonzero=True)
w=78*t**10+s.Rational(895,26)*t**4
delta=s.Rational(2,27)/t**3
H=3*t*w*w+(6*t**5-2/(3*t))*w+2*t**9-20*t**3/3-2/(27*t**3)
R=(-8+1296*t**6+2808*t**12)/(81*t**4)*w+(-4-3636*t**6-23436*t**12+10692*t**18+5832*t**6)/(729*t**6)
print('d10 residual',s.factor(2*H*delta+delta**2-R))
print('expanded',s.expand(2*H*delta+delta**2-R))
