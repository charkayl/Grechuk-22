"""All rational tangent paths from fixed seeds to recorded integral target points."""
from pathlib import Path
import csv,sys,math,json,time
from collections import Counter
from fractions import Fraction as F
root=Path(__file__).resolve().parents[1]
from flint import fmpz_poly as Poly
def square(x):
    if x<0:return None
    u,v=map(math.isqrt,[x.numerator,x.denominator])
    if F(u*u,v*v)==x:return F(u,v)
def compute(a,U,V):
    f=a**3-2
    assert f==U*V
    X=Poly([0,1])
    m=4*f
    A=a**4+16*a-X*X
    f0=A**3+4*m**3
    f1=-3*m*A*A
    f2=V*(m**3+8*f*(3*a*a-X)*(A-m*a))
    f3=U*(m**3+8*f*(3*a*a+X)*(A-m*a))
    def paths(B,r,s):
        assert r*s==B**3-2
        H=f0+B*f1+r*f2+s*f3
        assert int(H[6])==-1
        for h,mu in H.roots():
            h=int(h);b=F(a**4+16*a-h*h,m)
            u=U+F(3*a*a+h,2*V)*(b-a)
            v=V+F(3*a*a-h,2*U)*(b-a)
            assert u*v==b**3-2 and b**3+4-3*b*b*B+v*r+u*s==0
            C=B-b
            if C: sol=[((r-u)/C,(s-v)/C)]
            else:
                assert (r,s)==(u,v)
                d=square(3*b*(8-b**3))
                if d is None:continue
                sol=[((3*b*b+j)/(2*v),(3*b*b-j)/(2*u)) for j in sorted({-d,d})]
            for R,S in sol:
                assert R*v+S*u==3*b*b and B==R*S-2*b and r==u+R*C and s==v+S*C
                yield [a,U,V,B,r,s,h,mu,b,u,v,R,S]
    return paths
def main(t):
    d=root/f'checks/T{t}'
    rows=list(csv.reader((d/'enriched.csv').open(encoding='utf-8')))[1:]
    seed=[(int(r[0]),int(r[2]),int(r[3])) for r in rows]
    table=[];start=time.monotonic()
    for a,U,V in seed:
        paths=compute(a,U,V)
        for B,r,s in seed:
            table.extend(paths(B,r,s));table.extend(paths(B,s,r))
    with (d/'paths.csv').open('w',newline='') as out:
        w=csv.writer(out);w.writerow('a U V B r s ft multiplicity b u v R S'.split());w.writerows(table)
    print('inputs',len(seed),'ordered pairs',2*len(seed)**2,'rational paths',len(table))
    real=[z for z in table if z[0]!=z[8] and z[3]!=z[8]]
    growth=[z for z in real if abs(z[0])<abs(z[3])]
    print('two proper steps',len(real),'x grows',len(growth),'different targets',len(set((z[3],min(z[4:6])) for z in growth)))
    for z in real[:16]:print(*z)
    print('seconds',round(time.monotonic()-start,2))
if __name__=='__main__':main(int(sys.argv[1]))
