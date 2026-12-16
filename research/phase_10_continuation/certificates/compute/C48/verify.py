from math import isqrt
def divisors(n):
 out=[]
 for i in range(1,isqrt(n)+1):
  if n%i==0:
   out.append(i)
   if i*i!=n:out.append(n//i)
 return out
pairs=integer=passed=0
for s in range(-10000,10001):
 x=1+12*s**2+4*s**4;p=4*s+8*s**3
 C=6*s+4*s**3;q=1+6*s**2;z=-1-30*s**2-60*s**4-8*s**6
 R=C*q**3-p**3;V=(C**2-z)*q**2-3*x*p**2
 for d in divisors(abs(2*s*s-1)):
  if not d%2:continue
  pairs+=1
  A=q*q*d**6-R
  if not A or (V-d**12)%A:continue
  integer+=1;l=(V-d**12)//A
  if (l*l-2)%d**6:continue
  passed+=1
  nx=x+p*l;ny=C+q*l;nz=z+(d**6-C*q)*l
  assert nx**3+ny**2*nz+nz**2==2*d**12
  print('pass',s,d,l,'integer coordinates',nx%d**4==ny%d**3==nz%d**6==0)
print('pairs',pairs,'integer lambda',integer,'passed',passed)
