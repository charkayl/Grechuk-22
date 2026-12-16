from math import isqrt,gcd
from fractions import Fraction as F
from time import monotonic
def S(m,n):
 return 27*m**6-144*m**4*n**2+72*m**3*n**3+144*m*m*n**4-96*m*n**5+16*n**6
def cube_root(n):
 sign=-1 if n<0 else 1;n=abs(n);lo=0;hi=1<<((n.bit_length()+2)//3)
 while lo<hi:
  mid=(lo+hi+1)//2
  if mid**3<=n:lo=mid
  else:hi=mid-1
 return sign*lo if lo**3==n else None
def lifts(q):
 if not q:return None
 v=1/q;a=cube_root(v.numerator);b=cube_root(v.denominator)
 if a is None or b is None:return None
 a=F(a,b);hh=2-a**3
 if hh<0:return None
 h1=isqrt(hh.numerator);h2=isqrt(hh.denominator)
 if h1*h1!=hh.numerator or h2*h2!=hh.denominator:return None
 h=F(h1,h2)
 return (a,h) if a and h else None
def main():
 start=monotonic();N=3000
 mods=[64,63,65,11,17]
 allowed=[]
 for mod in mods:
  sq={i*i%mod for i in range(mod)}
  allowed.append([{m for m in range(mod) if S(m,n)%mod in sq} for n in range(mod)])
 pts=[];qs=set()
 for n in range(1,N+1):
  sets=[(mod,tab[n%mod]) for mod,tab in zip(mods,allowed)]
  for m in range(-N,N+1):
   if any(m%mod not in ok for mod,ok in sets):continue
   if gcd(abs(m),n)!=1:continue
   val=S(m,n)
   if val<0:continue
   z=isqrt(val)
   if z*z!=val:continue
   w=F(m,n);y=F(z,n**3)
   if w:
    A=32*w**3;B=40*w**3-96*w+32
    qv=[(-B+sgn*8*y)/(2*A) for sgn in [1,-1]]
   else:qv=[F(1,2)]
   data=[(q,lifts(q)) for q in sorted(set(qv))]
   pts.append((w,y,data))
 print('height',N,'distinct nonnegative-y points',len(pts),'elapsed',round(monotonic()-start,3))
 for w,y,data in pts:print('w',w,'sqrtS',y,'q and (a,h)',data)
if __name__=='__main__':main()
