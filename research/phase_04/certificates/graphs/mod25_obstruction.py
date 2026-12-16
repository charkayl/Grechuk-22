from itertools import product
p=5
def tr(a):
 while a and a[-1]%p==0:a.pop()
 return a
def add(a,b):
 c=[0]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=(c[i]+x)%p
 for i,x in enumerate(b):c[i]=(c[i]+x)%p
 return tr(c)
def mul(a,b):
 if not a or not b:return []
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
 return tr(c)
def div(a,b):
 a=a[:];q=[0]*max(0,len(a)-len(b)+1);ib=pow(b[-1],-1,p)
 while a and len(a)>=len(b):
  k=len(a)-len(b);v=a[-1]*ib%p;q[k]=v
  for i,x in enumerate(b):a[k+i]=(a[k+i]-v*x)%p
  tr(a)
 return tr(q),a
def gcd(a,b):
 while b:a,b=b,div(a,b)[1]
 if a:
  z=pow(a[-1],-1,p);a=[x*z%p for x in a]
 return a
def invmod(a,m):
 # extended Euclidean polynomials
 r0,r1=m[:],a[:];s0,s1=[],[1]
 while r1:
  q,r=div(r0,r1);r0,r1=r1,r
  s0,s1=s1,add(s0,[-x%p for x in mul(q,s1)])
 assert len(r0)==1
 return [x*pow(r0[0],-1,p)%p for x in div(s0,m)[1]]
def fmt(a):return '['+','.join(map(str,a))+']'
def conv_int(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c

def compute(sign):
 # f = 3+3T^4 + sign*T^6, coefficients modulo5
 f=[3,0,0,0,3,0,sign%5]
 f3=mul(mul(f,f),f)
 D=[0]*max(5,len(f3))
 for i,x in enumerate(f3):D[i]=(-4*x)%5
 D[4]=(D[4]+1)%5;D[0]=(D[0]+8)%5;tr(D)
 found=[]
 # Find monic degree 8 g with g^2 dividing D and quotient degree 2.
 for tail in product(range(5),repeat=8):
  g=list(tail)+[1]
  q,r=div(D,mul(g,g))
  if not r and len(q)==3:found.append((g,q))
 assert len(found)==1,(sign,len(found))
 g,Q=found[0]
 ggq=mul(mul(g,g),Q)
 assert ggq==D
 # Integer lifts and E = (D_lift - g^2 Q_lift)/5. D polynomial using coefficient representatives.
 f3int=[0]*19
 for i,x in enumerate(f):
  for j,y in enumerate(f):
   for k,z in enumerate(f):f3int[i+j+k]+=x*y*z
 Dint=[0]*max(5,len(f3int))
 for i,x in enumerate(f3int):Dint[i]=-4*x
 Dint[4]+=1;Dint[0]+=8
 G2Qint=conv_int(conv_int(g,g),Q)
 n=max(len(Dint),len(G2Qint));Dint+= [0]*(n-len(Dint));G2Qint += [0]*(n-len(G2Qint))
 assert all((Dint[i]-G2Qint[i])%5==0 for i in range(n))
 E=[((Dint[i]-G2Qint[i])//5)%5 for i in range(n)];tr(E)
 # 12*f^2 delta = E mod g; if gcd(f,g)=1 solve uniquely.
 lhs=mul([12%5],mul(f,f));assert len(gcd(f,g))==1
 rhs=div(E,g)[1]
 delta=div(mul(invmod(lhs,g),rhs),g)[1]
 assert len(delta)<8
 assert div(add(mul(lhs,delta),[-x%5 for x in rhs]),g)[1]==[]
 print('f=',fmt(f),'g=',fmt(g),'Q=',fmt(Q),'g2Q_mod5=',fmt(ggq))
 print('E=',fmt(E),'gcd(f,g)=',fmt(gcd(f,g)),'gcd(g,Q)=',fmt(gcd(g,Q)))
 print('delta=',fmt(delta),'degree=',len(delta)-1)
for s in (1,-1):compute(s)
