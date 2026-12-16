import sympy as s
t,a,b=s.symbols('t a b')
p=5*t**4+380*t**3-240*t*t-1600*t-256
f=t**8-2080*t**7+50320*t**6+367040*t**5+2924800*t**4+3491840*t**3+2805760*t*t+1064960*t-327680
g=s.cancel(((f+3*t*s.diff(f,t))*p-6*t*f*s.diff(p,t))/5)
print('degree',s.degree(g,t),'g',s.expand(g))
def hom(f,n):return s.factor(sum(c*a**i*b**(n-i) for (i,),c in s.Poly(f,t).terms()))
g12=hom(g,12);f8=hom(f,8);P=hom(p,4)
print('g12',g12)
print('homogeneous identity residual',s.expand(a*f8**3+b*P**6-(a+b)*g12**2))
assert s.expand(a*f8**3+b*P**6-(a+b)*g12**2)==0
