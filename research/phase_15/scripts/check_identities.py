"""Small independent arithmetic checks. Only the two finite certificates enter proofs."""
if not __debug__: raise SystemExit("Enable Python assertions")
from math import gcd,isqrt,exp,pi
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import hashlib,csv
assert __debug__
root=Path(__file__).resolve().parent.parent
def certificates():
    def lower(z):
        x=z*z
        c=8*x-2
        if c<0:return c/(1+x/16)**16
        if x>8:return F(0)
        return c*(1-x/64)**64
    bounds=[sum(min(lower(F(i*b*b,100)),lower(F((i+1)*b*b,100)))
               for b in range(1,6)) for i in range(7,50)]
    assert min(bounds)>F(4,25)
    small=[]
    for q in range(1,68):
        for p in range(1,93):
            if p==q or gcd(p,q)>1:continue
            g=4 if q%2==0 else 1
            B,r=divmod(4*p**4-8*p*p*q*q+q**4,g)
            assert r==0 and B%4==1
            if (p*p-q*q)*B>0 and abs(p*p-q*q)*B**4<=3888:small.append((p,q,B))
    assert small==[(1,2,-3)]
    for t in range(1,15):
        for m in range(-6,7):
            assert (720*t**6+552*m*t**3+122*m*m)**2-(24*t**3+11*m)**4-4*(36*t**4+12*m*t)**3==243*m**4
    print("kernel intervals",len(bounds),"homogeneous small",small)
@lru_cache(None)
def coeff(q):
    # a_q(D), indexed by D modulo 4q. Subtract all proper divisor layers.
    r=[0]*(4*q)
    for w in range(2*q):r[w*w%(4*q)]+=1
    for d in range(1,q):
        if q%d==0:
            row=coeff(d)
            for i in range(4*q):r[i]-=row[i%(4*d)]
    return r
def a(q,D):return coeff(q)[D%(4*q)]
def b(q,s):return a(q,4*s)
def arithmetic():
    for p in (3,5,7,11):
        for s in range(1,410):
            for q in range(1,17):
                assert (p*b(q,s//(p*p)) if s%(p*p)==0 else 0)==b(p*p*q,s)+(b(q,s) if s%p==0 and q%p else 0)
    for p in (5,7,11,13,17,19,23):
        for c in range(-2*p,2*p+1):
            for base in (sum(a(p*p,y**4+4*c) for y in range(p*p)),sum(a(p*p,4*c-4*x**3) for x in range(p*p))):
                # Second formula covers c=0 and c divisible by p as well.
                assert base==(p*p if c%(p*p)==0 else 0)-(p if c%p==0 else 0)
    for p in (5,11,17):
        q=p*p
        assert sum((n**3+2-u*u)%q==0 for n in range(q) for u in range(q))==q
    print("dilation, both axes and selected prime densities OK")
def gaussian():
    def f(t):return (8*pi*t*t-2)*exp(-pi*t*t)
    worst=0
    for D in range(1,513):
        if D%4>1:continue
        v=D**.5
        total=sum(a(q,D)*sum(f(j*j*q/v) for j in range(1,18)) for q in range(1,190))/v
        worst=max(worst,abs(total-int(isqrt(D)**2==D)))
    assert worst<1e-11
    print("floating point check only, D up to 512, error < 1e-11")
def witness():
    path=root/'checks/witnesses.csv'
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='cbf7afdeda34efa248bb06aabf6ec5ffc67c3761748f21d443462bb0df1c20f3'
    triples=set()
    for row in csv.DictReader(path.open(encoding='utf8')):
        x=int(row['x'])
        for y in {int(row['abs_y']),-int(row['abs_y'])}:
            for z in {int(row['z1']),int(row['z2'])}:
                assert x**3+y*y*z+z*z==2
                triples.add((x,y,z))
    pairs={(x,y) for x,y,z in triples}
    counts=[sum(abs(x)<=t**4 and abs(y)<=t**3 for x,y in pairs) for t in [38,100,120,140,160,200]]
    assert counts==[249,579,697,781,883,1099] and len(triples)==2198
    print(len(triples),"witness triples; pair counts in this list",counts)
if __name__=='__main__':
    certificates()
    arithmetic()
    gaussian()
    witness()
