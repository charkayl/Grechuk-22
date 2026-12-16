from sympy import divisors
from collections import Counter
from fractions import Fraction as F
from time import monotonic
def params(s):
 x=1+12*s*s+4*s**4;p=4*s+8*s**3
 C=6*s+4*s**3;q=1+6*s*s;z=-(1+30*s*s+60*s**4+8*s**6)
 R=C*q**3-p**3;V=(C*C-z)*q*q-3*x*p*p
 return x,p,C,q,z,R,V
def main():
 start=monotonic();count=Counter();passes=[];ints=[]
 for s in range(-10000,10001):
  x,p,C,q,z,R,V=params(s)
  for d0 in divisors(abs(2*s*s-1)):
   d=int(d0)
   if d%2==0:continue
   count['pairs']+=1
   A=q*q*d**6-R;N=V-d**12
   if not A:count['A zero']+=1;continue
   # Small prime-power divisibility screens, recorded by first obstruction.
   blocked=False
   for m in [2,3,5,7,11,13,16,27,25,49]:
    from math import gcd
    g=gcd(A,m)
    if N%g:count['blocked mod '+str(m)]+=1;blocked=True;break
   if blocked:continue
   if N%A:count['noninteger lambda']+=1;continue
   lam=N//A;count['integer lambda']+=1
   if (lam*lam-2)%d**6:count['d6 condition fails']+=1;continue
   count['pass']+=1
   X=F(x+p*lam,d**4);Y=F(C+q*lam,d**3);Z=F(z+(d**6-C*q)*lam,d**6)
   assert X**3+Y**2*Z+Z**2==2
   passes.append((s,d,lam,str(X),str(Y),str(Z)))
   if all(v.denominator==1 for v in (X,Y,Z)):ints.append((s,d,lam,int(X),int(Y),int(Z)))
 print('counts',dict(count),'seconds',round(monotonic()-start,3),flush=True)
 print('passes',*passes,sep='\n')
 print('integral',*ints,sep='\n')
if __name__=='__main__':main()
