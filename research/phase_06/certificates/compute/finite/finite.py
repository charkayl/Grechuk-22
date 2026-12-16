from pathlib import Path
from math import comb
import sys, platform, re
sys.stdout.reconfigure(encoding="utf-8")
P=13
ROOT=Path(__file__).resolve().parent

def trim(a):
 a=[v%P for v in a]
 while a and a[-1]==0:a.pop()
 return a
def add(a,b): return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def sub(a,b): return trim([(a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def scale(a,c): return trim([v*c for v in a])
def mul(a,b):
 c=[0]*(len(a)+len(b)-1) if a and b else []
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
 return trim(c)
def power(a,n):
 z=[1]
 for _ in range(n):z=mul(z,a)
 return z
def shift_scale(A,l,d):
 # P(T), T=u/r - 1/(18r) = alpha*u+beta
 alpha=pow(l,-1,P); beta=(-pow(18*l,-1,P))%P
 out=[0]*len(A)
 for j,c in enumerate(A):
  for i in range(j+1):out[i]=(out[i]+c*comb(j,i)*pow(alpha,i,P)*pow(beta,j-i,P))%P
 return trim(out)
def det(matrix):
 a=[row[:] for row in matrix]; n=len(a); z=1
 for i in range(n):
  piv=next((j for j in range(i,n) if a[j][i]%P),None)
  if piv is None:return 0
  if piv!=i:a[i],a[piv]=a[piv],a[i];z=-z
  q=a[i][i]%P;z=z*q%P; qi=pow(q,-1,P)
  for j in range(i+1,n):
   c=a[j][i]*qi%P
   for k in range(i,n):a[j][k]=(a[j][k]-c*a[i][k])%P
 return z%P
def jacobian(x,y,z):
 # F=x^3+z^2+y^2*z-2: columns 3x²*T^i, (2z+y²)*T^i, (2z+y²)*T^i? supplied formula from disc_proof.py: x,y,z variables derivative terms 3x², 2yz, 2z+y²
 # 18 unknowns x0..5,y0..3,z0..7, coefficients T^0..17
 terms=[(scale(power(x,2),3),6),(scale(mul(y,z),2),4),(add(scale(z,2),power(y,2)),8)]
 cols=[]
 for poly,n in terms:
  for i in range(n): cols.append(([0]*i+poly+[0]*18)[:18])
 return det([[cols[j][i] for j in range(18)] for i in range(18)])
def coeff(a,n):return a[n] if n<len(a) else 0

def parse():
 out=[]
 for line in (ROOT/'disc_proof.expected.txt').read_text().splitlines():
  if not line.startswith('r '):continue
  q=line.split(); r=int(q[1]); pair=int(q[3]);
  m=re.search(r'\bx \((.*?)\) y \((.*?)\) z \((.*?)\)',line)
  x,y,z=[tuple(map(int,v.split(','))) for v in m.groups()]
  out.append((r,pair,x,y,z))
 return out

def run():
 rows=parse(); assert len(rows)==24
 lines=[f'Python {sys.version.split()[0]} ({platform.platform()}); standard library only; F_13 arithmetic.','Input: 24 normalized residue tuples from copied disc_proof.log.','Reparameterization: T=u/r-1/(18r); X=r^4 x(T), Y=r^3 y(T), W=r^6(z(T)+y(T)^2/2).','For each row check X^3+W^2-Y^4/4=2r^12. Section coefficients are determined successively by degrees 10,9,8,6,4,0 for X²−Y³=A·XY+k·W+B·Y²+C·X+D·Y+F.']
 allok=True
 for r,pair,x0,y0,z0 in rows:
  x=shift_scale(x0,r,0);y=shift_scale(y0,r,0);z=shift_scale(z0,r,0)
  X=scale(x,pow(r,4,P));Y=scale(y,pow(r,3,P))
  W=scale(add(z,scale(power(y,2),pow(2,-1,P))),pow(r,6,P))
  lhs=add(sub(add(power(X,3),power(W,2)),scale(power(Y,4),pow(4,-1,P))),[-2*pow(r,12,P)])
  curve_ok=not lhs
  # triangular coefficient extraction, subtract each term's scalar multiple
  target=sub(power(X,2),power(Y,3)); rem=target[:]
  bases=[mul(X,Y),W,power(Y,2),X,Y,[1]]
  names=['A','k','B','C','D','F']; degrees=[10,9,8,6,4,0]; vals={}
  for name,b,d in zip(names,bases,degrees):
   c=coeff(rem,d)*pow(coeff(b,d),-1,P)%P
   vals[name]=c; rem=sub(rem,scale(b,c))
  section_ok=not rem
  detv=jacobian(x0,y0,z0)
  Y1=coeff(Y,1); X4=coeff(X,4); Y2=coeff(Y,2)
  ratio=Y1*pow(vals['k'],-1,P)%P if vals['k'] else None
  inv=vals['k']!=0
  allok &= curve_ok and section_ok and detv!=0 and inv and ratio==3
  lines.append(f'r={r:2} pair={pair} det={detv:2} curve={curve_ok} section={section_ok} A,k,B,C,D,F={tuple(vals[n] for n in names)} rem={rem} k_unit={inv} Y1/k={ratio} 2Y1/k+1={(2*ratio+1)%P if ratio is not None else None} X4,Y2={X4},{Y2}')
 lines.append(f'PASS all24={allok}; rows={len(rows)}; determinants units={all(jacobian(a,b,c)!=0 for _,_,a,b,c in rows)}; all k units and Y1/k=3={allok}')
 (ROOT/'finite_results.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 print('\n'.join(lines))
if __name__=='__main__':run()


