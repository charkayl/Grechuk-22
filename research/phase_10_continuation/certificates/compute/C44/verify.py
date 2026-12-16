import json
from itertools import zip_longest
def mul(a,b,p):
 return [sum(a[i]*b[k-i] for i in range(len(a)) if 0<=k-i<len(b))%p for k in range(len(a)+len(b)-1)]
def add(a,b,p):return [(x+y)%p for x,y in zip_longest(a,b,fillvalue=0)]
def sc(a,c,p):return [x*c%p for x in a]
def powp(a,n,p):
 b=[1]
 for _ in range(n):b=mul(a,b,p)
 return b
def rank(rows,p):
 basis={}
 for row in rows:
  v=row[:]
  for j in range(len(v)):
   if not v[j]:continue
   if j in basis:
    c=v[j];v=[(a-c*b)%p for a,b in zip(v,basis[j])]
   else:
    c=pow(v[j],-1,p);basis[j]=[a*c%p for a in v];break
 return len(basis)
for obj in json.load(open('results.json')):
 p=obj['p'];x=obj['x'][:9];y=obj['y'][:6];k=obj['K'][:13]
 assert x[8]==-16%p and k[12]==128%p and y[5]
 r=add(add(sc(powp(x,3,p),4,p),powp(k,2,p),p),sc(powp(y,4,p),-1,p),p)
 r=add(r,[-8],p);assert not any(r)
 polys=[(sc(powp(x,2,p),12,p),i) for i in range(8)]+[(sc(powp(y,3,p),-4,p),i) for i in range(6)]+[(sc(k,2,p),i) for i in range(12)]
 M=[[a[j-i] if 0<=j-i<len(a) else 0 for a,i in polys] for j in range(24)]
 h=rank(M,p);assert h==24
 print('p',p,'rank',h,'seed',x[0],y[0],k[0],'residual zero')
