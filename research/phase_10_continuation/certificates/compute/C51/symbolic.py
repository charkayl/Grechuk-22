import sympy as s
t,B,W,e,T=s.symbols('t B W e T',nonzero=True)
w=W/t**2
A=3*t*w**2+6*t**5*w+2*t**3*(t**6-B)
C=w**3+(B-t**6-3*t**2*w)**2-2
y=(e-W/3-7*t**6/3-B/27)/t**3
G=s.factor(s.cancel(729*t**6*(B*y*y+A*y+C)))
print('G',s.collect(s.expand(G),W),flush=True)
Delta=s.factor(s.discriminant(G,W)/324)
S=s.diff(G,W)/18
print('degree W',s.degree(G,W),'S²-Delta',s.factor(S*S-Delta),flush=True)
print('identity',s.factor(S*S-Delta-s.Poly(G,W).LC()*G/81),flush=True)
print('Delta',Delta,flush=True)
# sqrt at B infinity via expansion in z=1/B, leading coefficient chosen positive for positive real t
z=s.symbols('z',positive=True)
poly=s.Poly(Delta,B)
n=poly.degree()
print('degree B',n,'leading',poly.LC(),flush=True)
lead=s.sqrt(poly.LC())
print('sqrt lead',lead,flush=True)
ser=s.series(s.sqrt(s.factor(Delta.subs(B,1/z)*z**n)),z,0,n//2+1).removeO()
L0=s.factor(s.expand(ser.subs(z,1/B)*B**(n//2)))
print('L0',L0,flush=True)
F=t**24+540*t**12-108
W0=-t**6*(t**12+738)/468
print('minus S+L0 mod F W0',s.factor(s.rem(s.Poly(s.cancel((-S-L0).subs(W,W0)),t),s.Poly(F,t)).as_expr()),flush=True)
print('Delta-L0²',s.factor(Delta-L0**2),flush=True)
