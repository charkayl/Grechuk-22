import sympy as s
a,b=s.symbols('a b')
P=32*(a+b)**2*(a*a+20*a*b-8*b*b)-27*a*(a+4*b)**3
f=a**8-2080*a**7*b+50320*a**6*b**2+367040*a**5*b**3+2924800*a**4*b**4+3491840*a**3*b**5+2805760*a**2*b**6+1064960*a*b**7-327680*b**8
print('P equals psi5',s.expand(P-(5*a**4+380*a**3*b-240*a*a*b*b-1600*a*b**3-256*b**4)))
for name,v in [('Res(f8,P)',s.resultant(f,P,a)),('Res(a,P)',s.resultant(a,P,a)),('Res(P,Pa)',s.resultant(P,s.diff(P,a),a))]:
 print(name,s.factor(v),s.factorint(v) if v.is_Integer else s.factor(v.subs(b,1)),flush=True)
print('gcd f,P',s.gcd(f,P),'Res(P(a,1),P derivative)',s.factorint(s.resultant(P.subs(b,1),s.diff(P,a).subs(b,1),a)))
