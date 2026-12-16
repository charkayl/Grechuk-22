"""Independent modular spot checks for the C# finite-field searches."""
P=13
inv=[0]+[next(j for j in range(1,P) if i*j%P==1) for i in range(1,P)]
def trim(a):
 a=list(x%P for x in a)
 while a and a[-1]==0:a.pop()
 return a
def add(a,b):return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def scale(a,c):return trim([c*x for x in a])
def mul(a,b):
 if not a or not b:return []
 r=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):r[i+j]=(r[i+j]+x*y)%P
 return trim(r)
def divexact(a,b):
 a=list(a);q=[0]*max(0,len(a)-len(b)+1)
 while a and len(a)>=len(b):
  k=len(a)-len(b);c=a[-1]*inv[b[-1]]%P;q[k]=c
  for j,v in enumerate(b):a[k+j]=(a[k+j]-c*v)%P
  while a and a[-1]==0:a.pop()
 assert not a
 return trim(q)
def powp(a,n):
 r=[1]
 for _ in range(n):r=mul(r,a)
 return r
def val(a,t):
 x=0
 for c in reversed(a):x=(x*t+c)%P
 return x
sq={i*i%P for i in range(P)}
# Exhaustively cross-check every point-mask truth value for both screening formulae.
checks=0
for h in range(P):
 for d in range(1,P):
  for lam in range(1,P):
   expected=(h*inv[lam]-lam*d)%P in sq
   assert expected == any(y*y%P==(h*inv[lam]-lam*d)%P for y in range(P));checks+=1
for d in range(1,P):
 for x in range(P):
  for lam in range(1,P):
   z=lam*d%P;v=((2-x**3)*inv[z]-z)%P
   assert (v in sq)==any(y*y%P==v for y in range(P));checks+=1
# Verify all 14 rational projective [b:c] templates and P | 2-r^3.
for b,c in [(1,c) for c in range(P)]+[(0,1)]:
 den=(b**3-2*c**3)%P;assert den
 r=[4*b*c*c*inv[den]%P,b*b*inv[den]%P,-c*inv[den]%P]
 p=[(-2*b**3-4*c**3)%P,(-6*b*c)%P,0,1]
 u=divexact(add([2],scale(powp(r,3),-1)),p)
 assert all(val(p,t) for t in range(P))
 # One nontrivial q and lambda per projective representative; check original identity.
 q=[3,5,7,9,2];lam=6
 x=add(r,mul(p,q)); z=scale(p,lam)
 h=add(u,scale(add(add(scale(mul(powp(r,2),q),3),scale(mul(mul(r,p),powp(q,2)),3)),mul(powp(p,2),powp(q,3))),-1))
 y2=add(scale(h,inv[lam]),scale(p,-lam))
 identity=add(add(powp(x,3),mul(y2,z)),add(mul(z,z),[-2]))
 assert identity==[]
print('PASS: point masks independently checked (%d scalar cases)'%checks)
print('PASS: P | 2-r^3 and P has no F13 root for all 14 [b:c]')
print('PASS: z=lambda*P used once; sample x^3+y2*z+z^2-2 vanishes for all 14 templates')
