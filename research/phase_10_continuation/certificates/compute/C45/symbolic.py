import sympy as s
import shutil,importlib.util,sys
q,w=s.symbols('q w')
F=(-1+40*q+32*q*q)*w**3+12*(1-8*q)*w+16*(2*q-1)
D=s.factor(s.discriminant(F,q))
S=27*w**6-144*w**4+72*w**3+144*w**2-96*w+16
print('F',s.expand(F))
print('disc_q',D,'check',s.expand(D-64*S)==0)
print('sextic factor',s.factor(S),'gcd derivative',s.gcd(S,s.diff(S,w)))
print('sextic discriminant',s.factorint(s.discriminant(S,w)))
print('depressed sextic',s.Poly(S,w).all_coeffs())
z=s.symbols('z')
print('shift w=z+1',s.expand(S.subs(w,z+1)))
print('shift w=z+2/3',s.factor(S.subs(w,z+s.Rational(2,3))))
print('reciprocal',s.factor(w**6*S.subs(w,1/w)))
print('software', {x:shutil.which(x) for x in ['gp','sage','magma','pari','cypari2']})
print('cypari2',bool(importlib.util.find_spec('cypari2')),'sympy',s.__version__,'python',sys.version)
# Rational Mobius transformations with small coefficients, excluding scalar duplicates
from itertools import product
from math import gcd
hits=[]
for a,b,c,d in product(range(-2,3),repeat=4):
 if a*d-b*c==0 or gcd(gcd(abs(a),abs(b)),gcd(abs(c),abs(d)))!=1:continue
 if next(v for v in (a,b,c,d) if v)!=abs(next(v for v in (a,b,c,d) if v)):continue
 f=s.Poly(S,w)
 g=s.Poly(sum(co*(a*w+b)**(6-i)*(c*w+d)**i for i,co in enumerate(f.all_coeffs())),w)
 ratio=s.cancel(g.as_expr()/S)
 if not ratio.has(w):hits.append(((a,b,c,d),ratio))
print('small Mobius preserving sextic up to scalar',hits)
