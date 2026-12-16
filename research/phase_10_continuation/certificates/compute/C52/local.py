from math import gcd,isqrt
import sympy as S
import csv
mods=[16,27]+[p for p in range(3,44,2) if all(p%d for d in range(2,isqrt(p)+1))]
with open('local.csv','w',newline='') as f:
 out=csv.writer(f);out.writerow(['modulus','r','s','q','residual'])
 for m in mods:
  hit=next(((r,s,q) for s in range(1,m) if gcd(s,m)==1 for q in range(1,m) if gcd(q,m)==1 for r in range(m) if (2*r**3+3*r*s*s-2*q*q*s**3-1)%m==0),None)
  print(m,hit)
  assert hit
  r,s,q=hit;out.writerow([m,r,s,q,(2*r**3+3*r*s*s-2*q*q*s**3-1)%m])
t=S.symbols('t');r=S.Function('r')(t);s=S.Function('s')(t);q=S.Function('q')(t)
f=2*r**3+3*r*s**2-2*q**2*s**3
print('derivative',S.expand(S.diff(f,t)))
r0,s0,q0=S.symbols('r0 s0 q0')
print('R>S: 3R=2Q+3S, 2r0^3=2q0^2*s0^3; r0/s0 positive')
print('R=S,Q=0: leading 2r0^3+3r0*s0^2-2q0^2*s0^3=0; r0/s0 positive')
print('R<S impossible by degrees; R=S,Q>0 impossible; R>S requires R-S even and Q=3(R-S)/2')
print('R=S=0,Q=0 all constant; R>S includes S=0')
print('derivative signs: +6r²r\' +3s²r\' +6rs s\' −4q s³q\' −6q²s²s\'=0')
