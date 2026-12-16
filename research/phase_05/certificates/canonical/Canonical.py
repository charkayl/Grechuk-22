#!/usr/bin/env python3
"""Canonical normalization and Hensel lifts; Python standard library only."""
P=13
HITS=[
([2,12,4,4,8,3,12,0],[5,9,2,9,2],[9,2,9,4,9,4,2,3,0,1]),
([2,12,4,4,8,3,12,0],[1,7,3,7,3],[4,11,4,9,4,9,11,10,0,12]),
([6,5,1,6,8,3,12,0],[1,4,2,9,2],[8,5,9,2,7,10,12,3,0,1]),
([6,5,1,6,8,3,12,0],[8,6,3,7,3],[5,8,4,11,6,3,1,10,0,12]),
]
def trim(a):
 while a and a[-1]==0:a.pop()
 return a
def add(a,b,m):
 r=[0]*max(len(a),len(b))
 for i in range(len(r)):r[i]=((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)) if m==0 else ((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%m
 return trim(r)
def mul(a,b,m):
 if not a or not b:return []
 r=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):r[i+j]=(r[i+j]+x*y) if m==0 else (r[i+j]+x*y)%m
 return trim(r)
def scale(a,c,m):return trim([x*c if m==0 else (x*c)%m for x in a])
def shift(a,k):return [0]*k+a if a else []
def power(a,n,m):
 r=[1]
 for _ in range(n):r=mul(r,a,m)
 return r
def evalf(a,t,m):
 r=0
 for c in reversed(a):r=(r*t+c)%m
 return r
def divmodp(a,b,m):
 a=a[:]; q=[0]*max(0,len(a)-len(b)+1)
 while len(a)>=len(b) and a:
  k=len(a)-len(b); c=a[-1]*pow(b[-1],-1,m)%m;q[k]=c
  for j,v in enumerate(b):a[k+j]=(a[k+j]-c*v)%m
  trim(a)
 return trim(q),trim(a)
def determinant(A,m):
 a=[row[:] for row in A]; n=len(a); d=1
 for c in range(n):
  h=next((i for i in range(c,n) if a[i][c]%m),None)
  if h is None:return 0
  if h!=c:a[c],a[h]=a[h],a[c];d=-d
  v=a[c][c]%m;d=d*v%m;iv=pow(v,-1,m)
  for j in range(c,n):a[c][j]=a[c][j]*iv%m
  for i in range(c+1,n):
   t=a[i][c]%m
   for j in range(c,n):a[i][j]=(a[i][j]-t*a[c][j])%m
 return d%m
def solve(A,b,m):
 n=len(b);a=[A[i][:]+[b[i]%m] for i in range(n)]
 for c in range(n):
  h=next((i for i in range(c,n) if a[i][c]%m),None)
  if h is None:return None
  a[c],a[h]=a[h],a[c];iv=pow(a[c][c],-1,m)
  a[c]=[(x*iv)%m for x in a[c]]
  for i in range(n):
   if i!=c:
    t=a[i][c]
    a[i]=[(x-t*y)%m for x,y in zip(a[i],a[c])]
 return [a[i][-1] for i in range(n)]
def F(x,y,z,m):
 return add(add(power(x,3,m),mul(power(y,2,m),z,m),m),add(power(z,2,m),[-2%m],m),m)
def Fint(x,y,z):
 return add(add(power(x,3,0),mul(power(y,2,0),z,0),0),add(power(z,2,0),[-2],0),0)
def jac(x,y,z,m):
 xx=scale(power(x,2,m),3,m); yz=scale(mul(y,z,m),2,m); yyzz=add(power(y,2,m),scale(z,2,m),m)
 cols=[shift(xx,i) for i in range(6)]+[shift(yz,i) for i in range(4)]+[shift(yyzz,i) for i in range(8)]
 return [[(cols[j][i] if i<len(cols[j]) else 0)%m for j in range(18)] for i in range(18)]
def verify_original(x,y,z):
 return F(x,y,z,13)==[]
def normalize(x,y,z):
 s=(-z[9]*pow(x[6],-1,13))%13; a=s*pow(y[4],-1,13)%13
 X=[c*pow(a,i,13)%13 for i,c in enumerate(x)]
 Y=[c*pow(a,i,13)%13 for i,c in enumerate(y)]
 Z=[c*pow(a,i,13)%13 for i,c in enumerate(z)]
 r=Y[4]
 assert X[6]==-r*r%13 and Z[9]==r**3%13
 return r,X,Y,Z
def main():
 print('Input: four HIT rows from NormNine.log; F=x^3+y^2*z+z^2-2; P=13')
 canon=[]
 for n,(x,y,z) in enumerate(HITS,1):
  assert verify_original(x,y,z),('input does not satisfy F',n,F(x,y,z,13))
  x6=x[6]; y4=y[4]; z9=z[9]
  s=(-z9*pow(x6,-1,13))%13
  a=s*pow(y4,-1,13)%13
  xn=[c*pow(a,i,13)%13 for i,c in enumerate(x)]
  yn=[c*pow(a,i,13)%13 for i,c in enumerate(y)]
  zn=[c*pow(a,i,13)%13 for i,c in enumerate(z)]
  r=yn[4]
  assert xn[6]==-r*r%13 and zn[9]==r**3%13,(n,s,a,r,xn[6],zn[9])
  assert r==pow(s,4,13)*pow(y4,-3,13)%13
  assert zn[8]==0 and verify_original(xn,yn,zn)
  print('HIT',n,'s=',s,'scale a=s/y4=',a,'r=',r,'lead x6,y4,z9=',xn[6],yn[4],zn[9],'z8=',zn[8])
  print('  X=',xn);print('  Y=',yn);print('  Z=',zn)
  canon.append((r,xn,yn,zn))
 for n,(r,x,y,z) in enumerate(canon,1):
  variables=x[:6]+y[:4]+z[:8]
  J=jac(x,y,z,13);det=determinant(J,13)
  print('JAC',n,'r=',r,'det mod13=',det,'rank=',18 if det else 'singular')
  if det:
   modulus=13; vals=variables[:]
   # Keep the chosen smallest-absolute-value integer lift of r fixed.
   rint=r if r<=6 else r-13
   for k in range(1,8):
    xk=vals[:6]+[-rint*rint]
    yk=vals[6:10]+[rint]
    zk=vals[10:18]+[0,rint**3]
    f=Fint(xk,yk,zk)
    assert len(f)<=18,('nonzero T^18 residual',n,k,f[-1])
    f += [0]*max(0,18-len(f)); f=f[:18]
    assert all(v%modulus==0 for v in f),('not divisible',n,k,modulus,f)
    rhs=[(-(v//modulus))%13 for v in f]
    delta=solve(J,rhs,13)
    if delta is None:raise RuntimeError('unexpected singular lift matrix')
    vals=[(v+modulus*d) for v,d in zip(vals,delta)]
    modulus*=13
    # J remains valid modulo 13 at every step.
   xk=vals[:6]+[-rint*rint]
   yk=vals[6:10]+[rint]
   zk=vals[10:18]+[0,rint**3]
   full=Fint(xk,yk,zk)
   assert len(full)<=18,('nonzero T^18 final residual',n,full[-1])
   full += [0]*max(0,18-len(full));full=full[:18]
   print('LIFT',n,'r_integer=',rint,'modulus=',modulus,'all T^0..17 residuals zero=',all(v%modulus==0 for v in full))
   print('  X=',xk);print('  Y=',yk);print('  Z=',zk)
   print('  residual_mod=',[v%modulus for v in full])
  else:
   # Print pivot columns and one free column from RREF.
   print('  Singular: free-column report requires RREF; no lift attempted')
 # Symmetries: y sign is literal; Vieta z-root partner is -y^2-z; x cube-root scalings are μ3.
 for n,(r,x,y,z) in enumerate(canon,1):
  ym=[(-c)%13 for c in y]
  vieta=add(scale(power(y,2,13),-1,13),scale(z,-1,13),13)
  omega=3 # primitive cube root mod13: 3^3=1, 3!=1
  xomega=[c*omega%13 for c in x]
  yn=normalize(x,ym,z); vn=normalize(x,y,vieta); on=normalize(xomega,y,z)
  print('SYM',n,'F(y->-y)=',F(x,ym,z,13)==[],'canonical r after=',yn[0], 'F(Vieta)=',F(x,y,vieta,13)==[],'canonical r after=',vn[0], 'F(x->3x)=',F(xomega,y,z,13)==[],'canonical r after=',on[0])
if __name__=='__main__':main()
