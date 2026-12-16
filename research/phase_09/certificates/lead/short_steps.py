"""Alternate IX.14 check. No division polynomials. Plain Python 3."""
from fractions import Fraction as F
from math import isqrt,prod,gcd
import json,sys
from pathlib import Path
if not __debug__:raise ValueError("no -O")
data=json.loads(Path(sys.argv[1]).read_text('utf8'))
proven={2}
for p in sorted(map(int,data['prime_certificates'])):
 if p==2:continue
 r=data['prime_certificates'][str(p)]
 l=r['factorization_p_minus_1'];a=r['witness']
 assert all(q in proven and t>=1 for q,t in l)and prod(q**t for q,t in l)==p-1
 assert pow(a,p-1,p)==1 and all(gcd(pow(a,(p-1)//q,p)-1,p)==1 for q,t in l)
 proven.add(p)
cases={(e,n)for e in (1,-2)for n in range(3,14,2)}
for item in data['inputs']:
 e,n=item['e'],item['n'];cases.remove((e,n))
 ps=[p for p,t in item['factorization']]
 assert len(ps)==len(set(ps)) and set(ps)<=proven
 assert prod(ps)==abs(3*(2-e*e*(2*e)**(n*n-1)))
assert not cases
def add(P,Q,A):
 if P is None:return Q
 x,y=P;u,v=Q
 if x==u and y==-v:return None
 l=(3*x*x+A)/(2*y) if P==Q else (v-y)/(u-x)
 w=l*l-u-x
 return w,l*(x-w)-y
rows=[]
for e in (1,-2):
 for m in (1,3):
  a=-e;b=m*m+e;A=a*b
  P=(F(a),F(a*m)); R=P
  for n in range(2,14):
   R=add(R,P,A)
   assert R
   if n%2==0:continue
   r=R[0]/a
   J=isqrt(r.denominator);L=isqrt(r.numerator)
   assert F(L*L,J*J)==r
   rhs=2+A*J**4
   if rhs==0:
    assert (e,m,n,J,L)==(-2,1,3,1,13)
    modulus=None
   else:
    modulus=next(p for p in range(2,3000) if rhs%p not in {pow(i,3,p) for i in range(p)})
   rows.append([e,m,n,J,L,rhs,modulus])
print(json.dumps({'primes':len(proven),'columns':['e','m','n','J','L','rhs','noncube_modulus'],'checks':rows},indent=2))
