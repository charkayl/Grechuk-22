exec(open('symbolic.py',encoding='utf-8-sig').read().split("print('G'")[0])
Delta=s.factor(s.discriminant(G,W)/324)
S=s.diff(G,W)/18
L0=B**2-(81*e+324*t**6)*B/2+s.Rational(2187,8)*e**2-(113724*e*t**6+2808*t**12)/8
F=t**24+540*t**12-108;W0=-t**6*(t**12+738)/468
for name,f in [('minus S+L0',-S-L0),('minus S-L0',-S+L0)]:
 print(name,'B=cF mod F',s.factor(s.rem(s.Poly(f.subs(W,W0).subs(B,0),t),s.Poly(F,t)).as_expr()))
print('Delta-L0²',s.factor(Delta-L0**2))
print('L0 leading check',s.expand(Delta-L0**2).coeff(B,3),s.expand(Delta-L0**2).coeff(B,2))
