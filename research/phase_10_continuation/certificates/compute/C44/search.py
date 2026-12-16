from itertools import product
def mul(a,b,p):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
 return c
def add(a,b,p):
 return [((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%p for i in range(max(len(a),len(b)))]
def scale(a,c,p):return [x*c%p for x in a]
def comp(a,v,p):
 r=[0]
 for x in reversed(a):r=add(mul(r,v,p),[x],p)
 return r
def rank(x,y,k,p):
 xx=mul(x,x,p);yy=mul(mul(y,y,p),y,p)
 cols=[(xx,12,i) for i in range(8)]+[(yy,-4,i) for i in range(6)]+[(k,2,i) for i in range(12)]
 M=[[c*(a[r-i] if 0<=r-i<len(a) else 0)%p for a,c,i in cols] for r in range(24)]
 h=0
 for j in range(26):
  i=next((i for i in range(h,24) if M[i][j]),None)
  if i is None:continue
  M[h],M[i]=M[i],M[h];q=pow(M[h][j],-1,p)
  M[h]=[v*q%p for v in M[h]]
  for i in range(h+1,24):
   q=M[i][j];M[i]=[(v-q*w)%p for v,w in zip(M[i],M[h])]
  h+=1
  if h==24:break
 return h
def search(p):
 roots={}
 for h in range(1,p):roots.setdefault(h*h%p,[]).append(h)
 fourth={}
 for c in range(1,p):fourth.setdefault(pow(c,4,p),c)
 counts=[0,0,0]
 for a in range(p):
  for h in roots.get((2-a**3)%p,[]):
   for b in range(p):
    d1=-3*a*a*b*pow(2*h,-1,p)%p
    e=(3*a*a-3*a*b*b-d1*d1)*pow(2*h,-1,p)%p
    if (2*h+2*d1*e+b**3-6*a*b)%p:continue
    counts[0]+=1
    A4=(3*a-3*b*b+e*e+2*d1)%p
    A5=(2*e+3*b)%p
    if not A5:continue
    for s in (4,-4):
     c=fourth.get(4*A5*s%p)
     if c is None:continue
     counts[1]+=1
     v=[-A4*pow(A5,-1,p)%p,0,0,0,s%p]
     x=comp([a,b,-1],v,p)
     y=scale(mul([0,1],v,p),c,p)
     k=scale(comp([h,d1,e,1],v,p),2 if s==4 else -2,p)
     res=add(add(scale(mul(mul(x,x,p),x,p),4,p),mul(k,k,p),p),scale(mul(mul(y,y,p),mul(y,y,p),p),-1,p),p)
     res=add(res,[-8],p);assert not any(res)
     assert x[8]==-16%p and k[12]==128%p
     rr=rank(x,y,k,p)
     if rr==24:return dict(p=p,a=a,b=b,h=h,d1=d1,e=e,A4=A4,A5=A5,s=s,c=c,x=x,y=y,K=k,rank=rr)
     counts[2]+=1
 return dict(p=p,missing=True,counts=counts)
if __name__=='__main__':
 import json
 out=[search(p) for p in [5,7,11,37,193]]
 with open('results.json','w') as f:json.dump(out,f,indent=2)
 print('missing',[v['p'] for v in out if v.get('missing')])
 for v in out:print(v)
