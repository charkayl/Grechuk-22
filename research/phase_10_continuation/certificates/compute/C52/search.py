from math import isqrt,gcd
import csv
def recover(r,s,q):
 A=-2*q*q
 x=-s*s+2*A*r*s+2*r*r
 l=A+s**3+6*s*r*r-4*A*r**3
 return x,2*q,l,l-2*q*q,-l-2*q*q
def main():
 hits=[]
 for s in range(-150,151):
  if not s or s%2==0:continue
  mod=abs(2*s**3)
  # Congruence tested directly on the bounded odd r interval.
  # For large mod use direct exact range filtering instead of allocating a huge table.
  for r in range(-50000+(1 if (-50000)%2==0 else 0),50001,2):
   v=2*r**3+3*r*s*s-1
   if v%(2*s**3):continue
   q2=v//(2*s**3)
   if q2<=0:continue
   q=isqrt(q2)
   if q*q!=q2:continue
   assert 2*r**3+3*r*s*s-2*q*q*s**3==1
   x,y,l,z,z2=recover(r,s,q)
   assert l*l==(2*q*q)**2+2-x**3
   for zz in (z,z2):assert x**3+y*y*zz+zz*zz==2
   hits.append((r,s,q,x,y,l,z,z2,gcd(x,l),gcd(r,s)))
 with open('hits.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow('r s q x y l z_plus z_minus gcd_x_l gcd_r_s'.split());w.writerows(hits)
 print('hits',len(hits))
 for row in hits:print(row)
if __name__=='__main__':main()

