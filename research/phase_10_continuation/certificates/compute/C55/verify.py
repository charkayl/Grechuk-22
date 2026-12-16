import sympy as s,sys
t,T,a,b=s.symbols('t T a b')
P=5*t**4+380*t**3-240*t*t-1600*t-256
k=147*62208;d=21600*62208**2
h=lambda v:(v+k)**2-d
Q=t*t+56*t-80
print('P prime',s.factor(s.diff(P,t)))
print('P(-1)',P.subs(t,-1),'P mod Q',s.rem(P,Q,t))
print('h critical input',-k,'value',-d,'h(0)',h(0))
print('h(P(-1))',h(P.subs(t,-1)))
print('h(P) mod Q',s.rem(h(P),Q,t))
print('P roots images',h(0))
print('P+k factor',s.factor(P+k))
print('h(P)-h(P(-1)) factors',s.factor(h(P)-h(P.subs(t,-1))))
print('h(P)+d',s.factor(h(P)+d))
print('h(P)-h(0)',s.factor(h(P)-h(0)))
print('disc P',s.factor(s.discriminant(P,t)))
# Homogenize at shared degree, not separately.
F8=t**8-2080*t**7+50320*t**6+367040*t**5+2924800*t**4+3491840*t**3+2805760*t**2+1064960*t-327680
F3=t**3-96*t*t+48*t+64
N5=t*F8**3;D5=P**6
N3=F3**3;D3=729*t*t*(t+4)**6
def hom(f,n):
 p=s.Poly(f,t)
 return s.factor(sum(c*a**i*b**(n-i) for (i,),c in p.terms()))
for n,N,D,deg in [(3,N3,D3,9),(5,N5,D5,25)]:
 nh=hom(N,deg);dh=hom(D,deg)
 print('R',n,'degree',deg,'den',dh,'gcd',s.gcd(nh,dh),'affine match',s.cancel(nh.subs({a:t,b:1})/dh.subs({a:t,b:1})-N/D))
 print('numerator total degree',s.Poly(nh,a,b).total_degree(),'den degree',s.Poly(dh,a,b).total_degree())
 assert s.gcd(nh,dh)==1
print('versions',sys.version,s.__version__)
