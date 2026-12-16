import csv,math
for row in csv.DictReader(open('hits.csv')):
 r,s,e,q,a,x,y,l,z1,z2,T=map(int,[row[k] for k in ['r','s','e','q','a','x','y','l','z_plus','z_minus','T']])
 E=4*q**4+2
 d=E;f=1;i=2
 while i*i<=d:
  while d%(i*i)==0:d//=i*i;f*=i
  i+=1
 assert f*f*d==E and d%4==2
 print('tuple',r,s,e,q,'E',E,'squarefree',d,'conductor',f)
 for z in [z1,z2]:
  u=-z;v=z+y*y
  val=T**3-6*x*T-2*(x**3+2+v*v)
  print('point',x,y,z,'u,v',u,v,'P(T)',val)
  assert x**3+y*y*z+z*z==2
 assert any(T**3-6*x*T-2*(x**3+2+(z+y*y)**2)==0 for z in [z1,z2])
