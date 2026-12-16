"""Exact F13 certificate for the canonical parameter r.
Run adjacent to R13.log and NormNine.log. Python standard library only."""
from collections import defaultdict
from itertools import zip_longest
from pathlib import Path
from math import comb
p=13
def cp(A):
 return tuple(a%p for a in A)
def scale(A,k):
 return cp(a*k for a in A)
def add(a,b):
 return cp(i+j for i,j in zip_longest(a,b,fillvalue=0))
def mul(a,b):
 return cp(sum(a[i]*b[k-i] for i in range(len(a)) if 0<=k-i<len(b)) for k in range(len(a)+len(b)-1))
def move(A,l,d):
 return cp(sum(a*comb(j,i)*l**i*d**(j-i) for j,a in enumerate(A) if j>=i) for i in range(len(A)))
def canonical(q):
 x,y,z=q
 h=-z[9]*pow(x[6],-1,p)%p
 assert (-h*h-x[6])%p==(h**3-z[9])%p==0
 l=h*pow(y[4],-1,p)%p;d=-z[8]*pow(9*z[9],-1,p)%p
 r=h**4*pow(y[4],-3,p)%p
 x,y,z=(move(t,l,d) for t in q)
 assert (x[6],y[4],z[8],z[9])==(-r*r%p,r,0,r**3%p)
 assert not any(add(add(mul(x,mul(x,x)),mul(z,add(mul(y,y),z))),(-2,)))
 return r,(x,y,z)
def det(cols):
 mat=list(map(list,zip(*cols)));res=1
 assert len(mat)==len(cols)
 for i in range(len(mat)):
  j=next(j for j in range(i,len(mat)) if mat[j][i]%p)
  if i!=j:mat[i],mat[j]=mat[j],mat[i];res=-res
  res=res*mat[i][i]%p
  for k in range(i+1,len(mat)):
   c=mat[k][i]*pow(mat[i][i],-1,p)
   mat[k]=[(a-c*b)%p for a,b in zip(mat[k],mat[i])]
 return res%p
def jac(row):
 x,y,z=row
 terms=[(scale(mul(x,x),3),6),(scale(mul(y,z),2),4),(add(scale(z,2),mul(y,y)),8)]
 return det([((0,)*i+v+(0,)*18)[:18] for v,n in terms for i in range(n)])
def load(file):
 for line in Path(file).read_text().splitlines():
  if not line.startswith('HIT'):continue
  a=line.split();off=3 if file.startswith('Norm') else 4
  assert a[1:3]==['6','4']
  x,y,z=[tuple(map(int,u.split(','))) for u in a[off:off+3]]
  assert not any(x[7:])
  yield x[:7],y,z
if __name__=='__main__':
 r13=list(load('R13.expected.txt'));short=list(load('NormNine.expected.txt'))
 assert len(r13)==12 and len(short)==4
 data=defaultdict(set)
 for x,y,z in r13:
  for sign in (1,-1):
   r,w=canonical((x,scale(y,sign),z))
   data[r].add(w)
 assert set(data)==set(range(1,p))
 four={canonical((scale(x,t),scale(y,s),z)) for x,y,z in short for s in (1,-1) for t in (1,3,9)}
 assert four=={(r,w) for r in data for w in data[r]}
 for r in sorted(data):
  assert len(data[r])==2
  for i,w in enumerate(sorted(data[r])):
   x,y,z=w
   rp,wp=canonical((x,y,scale(add(z,mul(y,y)),-1)))
   assert rp==r and wp!=w and wp in data[r]
   assert canonical((x,scale(y,-1),z))[1] in data[(-r)%p]
   print('r',r,'pair',i,'det',jac(w),'x',x,'y',y,'z',z)
 print('PASS 12 units, each with two distinct canonical residues exchanged by Vieta and nonsingular fixed-r Jacobians')
