import sympy as s
t,B=s.symbols('t B',nonzero=True)
w=78*t**10/B+s.Rational(895,26)*t**4
delta=2*B**2/(27*t**3)
H=3*t*w*w+(6*t**5-2*B/(3*t))*w+2*t**9-20*B*t**3/3-2*B**2/(27*t**3)
R=(-8*B**3+1296*B**2*t**6+2808*B*t**12)/(81*t**4)*w+(-4*B**4-3636*B**3*t**6-23436*B**2*t**12+10692*B*t**18+5832*B*t**6)/(729*t**6)
print(s.factor(2*H*delta+delta**2-R))
print(s.expand(2*H*delta+delta**2-R))
PYNOT
