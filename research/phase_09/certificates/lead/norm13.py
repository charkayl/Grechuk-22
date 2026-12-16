"""Independent F13 certificate. Work in F13[w], w^3=2. No dependencies."""
from itertools import product
from collections import Counter
from pathlib import Path
import json,sys
p=13
E=list(product(range(p),repeat=3))
zero=(0,0,0)
one=(1,0,0)
def plus(x,y):return tuple((a+b)%13 for a,b in zip(x,y))
def scale(x,t):return tuple((a*t)%13 for a in x)
def times(x,y):
 a,b,c=x
 d,e,f=y
 return ((a*d+2*(b*f+c*e))%13,(a*e+b*d+2*c*f)%13,(a*f+b*e+c*d)%13)
def inv(x):
 a,b,c=x
 z=((a*a-2*b*c)%13,(2*c*c-a*b)%13,(b*b-a*c)%13)
 return scale(z,pow(times(x,z)[0],-1,13))
def norm(v):
 result=[one]
 for _ in range(3):
  w=[zero]*(len(v)+len(result)-1)
  for i,a in enumerate(v):
   for j,b in enumerate(result):w[i+j]=plus(w[i+j],times(a,b))
  result=w
  v=[(a,b*pow(2,4,13)%13,c*pow(2,8,13)%13)for a,b,c in v]
 assert all(c[1:]==(0,0)for c in result)
 return [a for a,b,c in result]
def mul(x,y):
 z=[0]*(len(x)+len(y)-1)
 for i,a in enumerate(x):
  for j,b in enumerate(y):z[i+j]=(z[i+j]+a*b)%13
 return z
def trim(x):
 while x and x[-1]==0:x.pop()
 return x
def divide(x,y):
 a=x[:]; q=[0]*max(0,len(x)-len(y)+1); inv_y=pow(y[-1],-1,13)
 while a and len(a)>=len(y):
  k=len(a)-len(y);f=q[k]=a[-1]*inv_y%13
  for j,b in enumerate(y):a[j+k]=(a[j+k]-f*b)%13
  trim(a)
 return trim(q),a
def odd(y):
 # All roots of odd multiplicity, by the derivative gcd recursion.
 if len(y)<=1:return 0
 a=y[:];b=trim([i*y[i]%13 for i in range(1,len(y))])
 while b:a,b=b,divide(a,b)[1]
 return len(y)-len(a)-odd(a)
def det(m):
 w=[r[:] for r in m];d=1
 for c in range(6):
  j=next((i for i in range(c,6) if w[i][c]%13),None)
  if j is None:return 0
  if j!=c:w[j],w[c]=w[c],w[j];d=-d
  d=d*w[c][c]%13
  for i in range(c+1,6):
   t=w[i][c]*pow(w[c][c],-1,13)
   w[i]=[(x-t*y)%13 for x,y in zip(w[i],w[c])]
 return d%13
def key(x,z,zp,y):return tuple(map(tuple,(x,z,zp,y)))
found={};exam=Counter()
def test(x,z):
 f=mul(x,mul(x,x));f[0]=(f[0]-2)%13
 zp,rem=divide(f,z)
 assert not rem and len(zp)==len(z)
 y=trim([(-a-b)%13 for a,b in zip(z,zp)])
 exam[len(x)-1]+=1
 if len(y)>5 or odd(y)>2:return
 assert len(y)==len(x) and odd(y)==2
 d=0
 if len(x)==5:
  assert not any(x[1::2]+z[1::2]+zp[1::2]+y[1::2])
  k=[(a-b)%13 for a,b in zip(z,zp)]
  col=[[0]+[(3*a)%13 for a in mul(x,x)]]+[[0]*j+k for j in (1,3,5)]+[[0]*j+z for j in (1,3)]
  d=det([[(row+[0]*12)[i]for row in col] for i in range(1,12,2)])
  assert d
 ky=key(x,z,zp,y)
 assert ky not in found
 found[ky]=d
def run():
 assert all((i**3-2)%13 for i in range(13))
 for c in [1,2]:
  a=-c*c%13;ia=pow(a,-1,13)
  def visit(s,t,w,b,h):
   r=times(t,w)
   if r[2] or r[1]!=-ia%13:return
   x=[r[0]*a%13,h,b,0,a]
   zz=norm([t,s,one])
   for e in [c**3,-c**3]:test(x,[v*e%13 for v in zz])
  for b in range(13):
   for s in E:
    k=plus(times(s,s),(b*ia%13,0,0))
    if s==zero:
     for t in E:visit(s,t,plus(k,scale(t,-1)),b,0)
    else:
     j=scale(inv(s),ia)
     for h in range(13):
      t=scale(plus(k,scale(j,-h)),7)
      visit(s,t,plus(k,scale(t,-1)),b,h)
 for a in (1,2):
  for b in E:
   r=plus((0,1,0),scale(times(b,b),-a))
   if r[1:]!=(0,0):continue
   zz=norm([scale(b,-1),one])
   for e in range(1,13):test([r[0],0,a],[v*e%13 for v in zz])
 target=json.loads(Path(sys.argv[1]).read_text('utf8'))['records']
 assert len(found)==len(target)==132
 assert set(found)=={key(*(r[t+'_low_to_high'] for t in ('X','Z','Zprime','Y')))for r in target}
 print(json.dumps({'checked_factor_pairs':dict(exam),'total_pass':len(found),
                   'det_counts_quartic':dict(Counter(d for d in found.values() if d)),
                   'quadratic':sum(d==0 for d in found.values()),'same_set':True},indent=2))
if __name__=='__main__':run()
