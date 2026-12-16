from math import isqrt
coeff=[16,-96,144,72,-144,0,27]
def chi(x,p):
 v=pow(x%p,(p-1)//2,p)
 return -1 if v==p-1 else v
def count(p):
 delta=next(i for i in range(2,p) if chi(i,p)==-1)
 n1=1+chi(27,p)
 for x in range(p):
  y=0
  for c in reversed(coeff):y=(y*x+c)%p
  n1+=1+chi(y,p)
 n2=2
 for a in range(p):
  for b in range(p):
   u=v=0
   for c in reversed(coeff):u,v=(u*a+v*b*delta+c)%p,(u*b+v*a)%p
   n2+=1+chi(u*u-delta*v*v,p)
 a1=n1-p-1
 z=n2-p*p-1+a1*a1
 assert z%2==0
 a2=z//2
 return delta,n1,n2,a1,a2,1+(p+1)*a1+a2+p*p
for p in [7,11,13,17,19,23,29,31,37,41,43]:
 assert all(p%d for d in range(2,isqrt(p)+1))
 print(p,*count(p))
