from math import gcd,isqrt
import csv
def jac(a,n):
 assert n>0 and n%2
 a%=n;v=1
 while a:
  while a%2==0:
   a//=2
   if n%8 in (3,5):v=-v
  a,n=n,a
  if a%4==n%4==3:v=-v
  a%=n
 return v if n==1 else 0
def hilbert_odd_units(u,v):
 return (-1)**(((u-1)//2*((v-1)//2)+(u*u-1)//8+(v*v-1)//8)%2)
with open('hilbert.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['R_mod8','S_mod8','q_mod8','equation_mod8','hilbert','minus_jacobi','equal'])
 for R in [1,3,5,7]:
  for S in [1,3,5,7]:
   for q in range(8):
    h=hilbert_odd_units(R,-S)
    rhs=-jac(2,S)
    w.writerow([R,S,q,(2*R**3+3*R*S*S-2*q*q*S**3-1)%8,h,rhs,h==rhs])
print('Hilbert comparisons saved, equation-compatible rows:')
for R in [1,3,5,7]:
 for S in [1,3,5,7]:
  for q in range(8):
   if (2*R**3+3*R*S*S-2*q*q*S**3-1)%8==0:
    print(R,S,q,hilbert_odd_units(R,-S),-jac(2,S))
with open('hits.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('r s e q a x y l z_plus z_minus T hilbert jacobi rhs'.split())
 count=0
 for r in range(-79,80,2):
  for s in range(-79,80,2):
   n=s*s+2*r*r
   for e in range(1,n+1,2):
    if n%e or gcd(r,s)!=1 or gcd(r,e)!=1 or gcd(s,e)!=1:continue
    num=2*r**3+3*r*s*s-e**3
    den=2*s**3
    if num%den:continue
    q2=num//den
    if q2<0:continue
    q=isqrt(q2)
    if q*q!=q2:continue
    a=n//e;A=-2*q*q
    assert (2*r*e-a*a)% (s*s)==0
    x=(2*r*e-a*a)//(s*s)
    assert (s**3+6*s*r*r-4*A*r**3)%(e**3)==0
    l=A+(s**3+6*s*r*r-4*A*r**3)//e**3
    assert (2*(e*e-a*r))%(s*s)==0
    T=2*(e*e-a*r)//(s*s)
    y=2*q;zp=l-2*q*q;zm=-l-2*q*q
    for z in [zp,zm]:assert x**3+y*y*z+z*z==2
    lhs=jac(2,abs(s*e));rhs=-jac(r*s,e)
    assert lhs==rhs,(r,s,e,lhs,rhs)
    w.writerow([r,s,e,q,a,x,y,l,zp,zm,T,hilbert_odd_units(r*pow(e,-1,8)%8,-s*pow(e,-1,8)%8),lhs,rhs]);count+=1
print('hits',count)
