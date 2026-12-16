import sympy as s
j,n,d=s.symbols('j n d')
C=n*n*(n+d)
coef=s.factor(n*n*(n-d)+n*(n-j)*(n-d)+n*(n-j)*(n-d-j)-6*n*n*(n-j)+C*s.Rational(8,3))
print('linear coefficient',coef)
for nn,dd in [(18,2),(9,1)]:
 print('n,d',nn,dd,'coef',s.factor(coef.subs({n:nn,d:dd})))
 print('values',[(k,coef.subs({n:nn,d:dd,j:k})) for k in range(1,nn+1)])
