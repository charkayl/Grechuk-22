#!/usr/bin/env python3
"""Fixed-r rational search and bounded x0 reconstruction, Python stdlib only."""
from pathlib import Path
from fractions import Fraction
from math import gcd
import re, sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'canonical'))
import Canonical as C
P=13; B=10**20; N=P**40
LOG=Path(__file__).resolve().parents[1]/'lead'/'disc_proof.expected.txt'

def parse_hits():
 out={}
 pat=re.compile(r'r (\d+) pair (\d+) det (\d+) x \(([^)]*)\) y \(([^)]*)\) z \(([^)]*)\)')
 for line in LOG.read_text(encoding='utf-8').splitlines():
  m=pat.fullmatch(line.strip())
  if not m:continue
  r,b,det=map(int,m.group(1,2,3)); arrays=[]
  for s in m.group(4,5,6):arrays.append([int(v.strip()) for v in s.split(',')])
  out[r,b]=(det,*arrays)
 assert len(out)==24 and {r for r,b in out}==set(range(1,13))
 return out

def fmod(x,y,z,m):
 return C.F(x,y,z,m)
def build_jac(x,y,z):
 return C.jac(x,y,z,P)
def lift(rnum,rden,hit):
 det,x,y,z=hit
 origx,origy,origz=x[:],y[:],z[:]
 r0=rnum*pow(rden,-1,P)%P
 assert r0==next(k for k in range(1,13) if k==r0)
 x=x[:6];y=y[:4];z=z[:8]
 J=build_jac(x+[(-r0*r0)%P],y+[r0],z+[0,pow(r0,3,P)])
 assert C.determinant(J,P)==det and det!=0
 m=P
 # Initial rows are modulo P. Corrections lift m=13^k to 13^(k+1).
 for _ in range(39):
  M=m*P; rr=rnum*pow(rden,-1,M)%M
  xx=[v%m for v in x]+[(-rr*rr)%M]
  yy=[v%m for v in y]+[rr]
  zz=[v%m for v in z]+[0,pow(rr,3,M)]
  f=fmod(xx,yy,zz,M)
  assert len(f)<=19
  f += [0]*max(0,19-len(f)); f=f[:19]
  assert all(v%m==0 for v in f),(rnum,rden,m,f)
  rhs=[(-(v//m))%P for v in f[:18]]
  delta=C.solve(J,rhs,P)
  if delta is None:raise RuntimeError('Jacobian unexpectedly singular')
  x=[(v+m*delta[i])%M for i,v in enumerate(x)]
  y=[(v+m*delta[6+i])%M for i,v in enumerate(y)]
  z=[(v+m*delta[10+i])%M for i,v in enumerate(z)]
  m=M
 # Final full-coefficient verification, including T^18.
 rr=rnum*pow(rden,-1,N)%N
 xx=x+[(-rr*rr)%N]; yy=y+[rr]; zz=z+[0,pow(rr,3,N)]
 f=fmod(xx,yy,zz,N);f += [0]*max(0,19-len(f));f=f[:19]
 assert f==[0]*19,(rnum,rden,f)
 assert [v%P for v in xx]==origx and [v%P for v in yy]==origy and [v%P for v in zz]==origz
 return xx,yy,zz

def reconstruct(u,n,bound):
 # Enumerate every Euclidean remainder/coefficient pair; no convergent is skipped.
 r0,r1=n,u%n;t0,t1=0,1;found=set()
 def try_pair(rem,coef):
  if not coef:return
  num,den=rem,coef
  if den<0:num,den=-num,-den
  g=gcd(num,den);num//=g;den//=g
  if abs(num)<=bound and 1<=den<=bound and (num-u*den)%n==0:
   found.add((num,den))
 try_pair(r0,t0);try_pair(r1,t1)
 while r1:
  q=r0//r1;r0,r1=r1,r0-q*r1;t0,t1=t1,t0-q*t1
  try_pair(r1,t1)
 assert len(found)<=1,('uniqueness bound violated',found)
 return next(iter(found)) if found else None

def exact_rational_F(xs,ys,zs):
 # Coefficients are Fraction arrays, all polynomial operations over Q.
 def m(a,b):
  out=[Fraction(0)]*max(0,len(a)+len(b)-1)
  for i,v in enumerate(a):
   for j,w in enumerate(b):out[i+j]+=v*w
  return out
 def a(u,v):
  out=[Fraction(0)]*max(len(u),len(v))
  for i in range(len(out)):out[i]=(u[i] if i<len(u) else 0)+(v[i] if i<len(v) else 0)
  return out
 x3=m(m(xs,xs),xs);y2z=m(m(ys,ys),zs);z2=m(zs,zs)
 f=a(a(x3,y2z),z2);f[0]-=2
 return all(v==0 for v in f)

def main():
 hits=parse_hits();records=[];full=[]
 for aa,bb in [(0,1),(1,2),(-1,2),(B,B-1),(B-1,B)]:
  uu=(aa*pow(bb,-1,N))%N
  assert reconstruct(uu,N,B)==(aa//gcd(aa,bb),bb//gcd(aa,bb))
 print('RR_EUCLID_SELF_CHECK=PASS')
 # Each reduced positive a/b in 1..12 is used; the negative sign is covered by
 # the paired y/Vieta branches in the supplied 24 canonical residues.
 fractions=[(a,b) for a in range(1,13) for b in range(1,13) if gcd(a,b)==1]
 assert len(fractions)==91
 for a,b in fractions:
  r=a*pow(b,-1,P)%P
  for branch in (0,1):
   det,x0,y0,z0=hits[r,branch]
   x,y,z=lift(a,b,hits[r,branch])
   cand=reconstruct(x[0],N,B)
   exact=False
   if cand:
    allres=[reconstruct(v,N,B) for v in x[:6]+y[:4]+z[:8]]
    if all(v is not None for v in allres):
     coeff=[Fraction(v[0],v[1]) for v in allres]
     q=Fraction(a,b)
     qx=coeff[:6]+[-q*q]
     qy=coeff[6:10]+[q]
     qz=coeff[10:18]+[Fraction(0),q**3]
     exact=exact_rational_F(qx,qy,qz)
     if exact:full.append((a,b,branch,cand))
   records.append((a,b,r,branch,det,x[0],cand,exact))
 print('SUMMARY fractions=',len(fractions),'branches=',len(records),'modulus=13^40=',N,'bound=',B,'2B^2<N=',2*B*B<N,'x0 rational candidates=',sum(v[6] is not None for v in records),'full rational curves=',len(full))
 for a,b,r,branch,det,res,cand,exact in records:
  print('r=%d/%d (mod13 %d) branch=%d det=%d Hensel=PASS(F[0..18]=0 mod13^40) x0mod=%d candidate=%s full_FQ=%s'%(a,b,r,branch,det,res,'NONE' if cand is None else '%d/%d'%cand,'NO_X0_CANDIDATE' if cand is None else exact))
 if full:print('FULL_RATIONAL',full)
if __name__=='__main__':main()
