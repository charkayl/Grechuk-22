from itertools import product

def tr(a):
 while a and a[-1]==0:a.pop()
 return a
def div(a,b,p):
 a=a[:]; q=[0]*max(0,len(a)-len(b)+1); ib=pow(b[-1],-1,p)
 while a and len(a)>=len(b):
  k=len(a)-len(b);v=a[-1]*ib%p;q[k]=v
  for i,x in enumerate(b):a[k+i]=(a[k+i]-v*x)%p
  tr(a)
 return tr(q),a
def gcd(a,b,p):
 while b:a,b=b,div(a,b,p)[1]
 if a:
  z=pow(a[-1],-1,p);a=[x*z%p for x in a]
 return a
def der(a,p):return tr([i*a[i]%p for i in range(1,len(a))])
def r_odd(a,p):
 if len(a)<=1:return 0
 if not der(a,p):
  return r_odd(tr([a[i] for i in range(0,len(a),p)]),p)
 c=gcd(a,der(a,p),p);w=div(a,c,p)[0];i=1;ans=0
 while len(w)>1:
  y=gcd(w,c,p); z=div(w,y,p)[0]
  if i%2:ans+=len(z)-1
  w=y;c=div(c,y,p)[0];i+=1
 if len(c)>1:
  ans+=r_odd(tr([c[j] for j in range(0,len(c),p)]),p)
 return ans

def mul(a,b,p):
 if not a or not b:return []
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
 return tr(c)
def powp(a,n,p):
 z=[1]
 while n:
  if n&1:z=mul(z,a,p)
  a=mul(a,a,p);n//=2
 return z
def sub(a,b,p):
 c=[0]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=(c[i]-x)%p
 return tr(c)
def shift1_pow(n,p):
 z=[1]
 for _ in range(n):z=mul(z,[p-1,1],p)
 return z
# Targeted p=7, exact degree 5; build D=T^4+8-4f^3.
p=7; keep=[]
for cs in product(range(p),repeat=5):
 for lead in range(1,p):
  f=list(cs)+[lead]; c=powp(f,3,p); D=[0]*max(5,len(c))
  for i,x in enumerate(c):D[i]=(-4*x)%p
  D[4]=(D[4]+1)%p;D[0]=(D[0]+8)%p;tr(D)
  rr=r_odd(D,p)
  if rr<=2:keep.append((f,rr,len(D)-1))
print('p=7 exact_degree=5 checked=',p**5*(p-1),'survivors=',len(keep))
for row in keep:print(row)
# zero-preservation regression tests
examples=[('T^7(T+1)^2',mul([0]*7+[1],[1,2,1],p)),('T^14',[0]*14+[1]),('(T-1)^7(T+1)^8',mul(shift1_pow(7,p),powp([1,1],8,p),p))]
expected={'T^7(T+1)^2':1,'T^14':0,'(T-1)^7(T+1)^8':1}
for name,poly in examples:
 result=r_odd(poly,p)
 assert result==expected[name],(name,result,expected[name])
 print('TEST PASS',name,'degree',len(poly)-1,'r=',result,'coeffs=',poly)


