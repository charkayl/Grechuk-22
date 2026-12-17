"""Independent checks for the real-density model. Outputs are numerical approximations."""
import math
import csv
from pathlib import Path
from scipy.integrate import quad
from scipy.special import beta, betainc
hist = Path(__file__).resolve().parent.parent / "phase_13"
sigma = (0.42173135261+0.42173136621)/2
jp = 2*beta(1/3,1/2)/4**(1/3)
jm = 2*jp-2*quad(lambda y: quad(lambda x: 1/math.sqrt(y**4+4*x**3),1,math.inf)[0],0,1)[0]
cp = jp/6*8**(1/12)*beta(1/4,11/12)
print('Real J+, J-, corrections +, -',jp,jm,-cp,-2*cp)
print('Model slopes +,-, corrections +,-',jp*sigma,jm*sigma,-cp*sigma,-2*cp*sigma)
with (hist/'checks/T100/orbits.csv').open(encoding='utf-8-sig') as f:
    xy = [(int(r['x']),int(r['y'])) for r in csv.DictReader(f)]
assert len(xy)==359 and all(-10**8<=x<63045632 and y>=0 and math.isqrt(y**4+8-4*x**3)**2==y**4+8-4*x**3 for x,y in xy)
def predict(t,sign):
    a = (10**8 if sign<0 else 63045632)
    b = (t**4 if sign<0 else ((t**12+8)/4)**(1/3))
    def density(x):
        c = abs(4*(sign*x)**3-8)
        if sign<0:
            u = t**12/(t**12+c)
            return 0.5*c**(-1/4)*beta(1/4,1/4)*betainc(1/4,1/4,u)
        u = max(0,1-c/t**12)
        return 0.5*c**(-1/4)*beta(1/2,1/4)*betainc(1/2,1/4,u)
    return sigma*quad(density,a,b,epsabs=1.e-9,epsrel=1.e-11)[0] if b>a else 0
print("T known new- new+ total_conditional model full_real")
for t in (100,110,120,128,140,160,200):
    known = sum(1+(y>0) for x,y in xy if y<=t**3)
    neg,pos = [predict(t,s) for s in (-1,1)]
    print(t,known, *(f'{v:.6f}' for v in (neg,pos,known+pos+neg,sigma*(jp+jm)*t,sigma*((jp+jm)*t-3*cp))))
for p in (2,3,5,7,11,13):
    xyz = [(x,y,z) for x in range(p) for y in range(p) for z in range(p) if (x**3+y*y*z+z*z-2)%p==0 and any(c%p for c in (3*x*x,2*y*z,2*z+y*y))]
    print("p,#,x counts,y counts,w=0,uv=0,gcd",p,len(xyz),*[ [sum(t[j]==a for t in xyz) for a in range(p)] for j in (0,1)],sum((y*y+2*z)%p==0 for x,y,z in xyz),sum(z*(y*y+z)%p==0 for x,y,z in xyz),sum(y==z==0 for x,y,z in xyz))
from fractions import Fraction
P1 = Fraction(1)
mu = Fraction(7,6)
var = Fraction(2,9) + Fraction(1,4)
orbits = [(x, y) for x,y in xy if y<=10**6]
assert len(orbits)==290
g = [math.gcd(y*y, (math.isqrt(y**4+8-4*x**3)-y*y)//2) for x,y in orbits]
assert all((x**3-2)%(j*j)==0 for (x,y),j in zip(orbits,g))
print('g>1 in old orbits', sorted(v for v in g if v>1))
w = [int(x%2==0)+int(x%3==2) for x,y in orbits]
def local(p):
    if p%3==2: return 1,p*p
    r = 3*int(pow(2,(p-1)//3,p)==1)
    b=0
    if p%4==1:
        sq=[0]*p
        for u in range(p): sq[u*u%p]+=1
        ae=p-sum(sq[u*(u*u-2)%p] for u in range(p))
        b={0:0,1:-2,2:2}[ae%3]
    return r, p*p+p*(r-1)*(1+b)
for p in range(5,10001):
    if all(p%d for d in range(2,math.isqrt(p)+1)):
        r,n = local(p)
        if p<211:
            sq=[0]*p
            for i in range(p): sq[i*i%p]+=1
            assert n==sum(sq[(y**4+8-4*x**3)%p] for y in range(p) for x in range(p))
        P1*=Fraction(n-r,n)
        P = Fraction(r*(2*p-1),n)
        mu+=P
        var+=P*(1-P)
        for i,(x,y) in enumerate(orbits): w[i]+=int((x**3-2)%p==0)
    if p in (10,100,1000,10000):
        print('U P1_U theory mean,var empirical mean,var',p,float(P1),float(mu),float(var),sum(w)/len(w),sum(t*t for t in w)/len(w)-(sum(w)/len(w))**2)
assert Fraction(93748,100000)<P1-Fraction(3,10000-6)<P1<Fraction(93779,100000)
