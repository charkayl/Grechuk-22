import sympy as s
z=s.symbols('z')
def mul(a,b,N):
 return [s.expand(sum(a[i]*b[k-i] for i in range(k+1) if i<len(a) and k-i<len(b))) for k in range(N+1)]
def power(a,alpha,N):
 f=[s.Integer(1)]
 for n in range(1,N+1):
  f.append(s.expand(sum(((alpha+1)*k-n)*a[k]*f[n-k] for k in range(1,min(n,len(a)-1)+1))/n))
 return f
def residual(M,n,d,W,N):
 M=M+[s.Integer(0)]*(N+1-len(M))
 V=[(n-k)*M[k] for k in range(N+1)]
 K=[(n-d-k)*V[k] for k in range(N+1)]
 E=mul(mul(M,V,N),K,N)
 V3=mul(mul(V,V,N),V,N)
 F=power(M,s.Rational(8,3),N)
 WF=mul(W,F,N)
 C=n*n*(n+d)
 return [s.expand(E[k]-2*V3[k]+C*WF[k]) for k in range(N+1)]
def run(n,d,W,N):
 M=[s.Integer(1)]
 for j in range(1,N+1):
  r=residual(M+[s.Integer(0)],n,d,W,j)[j]
  c=s.Rational(n,3)*(6*d*j-d*n+3*j*j+9*j*n-n*n)
  if c==0:
   u=s.Symbol('u')
   print('resonance',j,'compatibility',s.factor(r),flush=True)
   M.append(u)
  else:M.append(s.factor(-r/c))
  print('j',j,'coef',c,'a',M[-1],flush=True)
 return M
print('n18 W=t-1')
run(18,2,[1,-1],17)
print('n18 W=t')
run(18,2,[1],18)
print('n9 W=1')
run(9,1,[1],9)
