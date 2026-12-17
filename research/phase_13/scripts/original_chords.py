"""Exhaust rational two-step directions at infinity, given two distinct integral endpoints.
Use path reversal and simultaneous y sign. Both steps must move x."""
from pathlib import Path
from fractions import Fraction as F
import csv,sys,time,math,itertools
root=Path(__file__).resolve().parents[1]
from flint import fmpz_poly as Poly, fmpq_poly as QPoly
def valid(P):
    x,y,z=P
    return x**3+y*y*z+z*z==2
def mirror(P):
    x,y,z=P
    return x,-y,z
def prepare(P):
    x,y,z=P
    A=Poly([2*y*z,3*x*x,0,-y*y-2*z])
    B=Poly([z,0,3*x,-2*y,0,0,1])
    A2,B2,AB=A*A,B*B,A*B
    X=Poly([0,1])
    V=[B2,X*AB,AB,X**3*AB,X**2*A2,A2,X**3*A2]
    def paths(Q):
        l,m,n=[s-r for s,r in zip(Q,P)]
        W=sum(v*w for v,w in zip(V,[l**3+m*m*n,3*l*l,2*m*n,-m*m,3*l,n,-2*m]))
        if not W: raise RuntimeError((P,Q))
        for r,mu in QPoly(W).roots():
            a,b=int(r.numerator),int(r.denominator)
            if not a:continue
            aa=3*x*x*a*b*b+2*y*z*b**3-(y*y+2*z)*a**3
            bb=3*x*a*a*b**4+z*b**6-2*y*a**3*b**3+a**6
            if aa*bb==0:continue
            u=F(-aa,bb)
            C=tuple(p+u*v for p,v in zip(P,[a*b*b,b**3,-a**3]))
            assert valid(C)
            p,q,h=[s-r for s,r in zip(Q,C)]
            assert p**3+q*q*h==0
            if not p: continue
            v=p/q
            e,f=v.numerator,v.denominator
            k=q*u.denominator/f**3
            assert k.denominator==1 and math.gcd(int(k),u.denominator)==1
            assert (a*f-b*e)%u.denominator==0 and a*f!=b*e
            assert Q==tuple(x0+k*d/u.denominator for x0,d in zip(C,[e*f*f,f**3,-e**3]))
            yield [*P,*Q,a,b,e,f,u.numerator,u.denominator,k,mu,*C]
    return paths
def main():
    folder=root/'checks/T80'
    points=set()
    for x,y,u,v in list(csv.reader((folder/'T160_witness.csv').open()))[1:]:
        x,y,u,v=map(int,[x,y,u,v])
        assert u+v==y*y and u*v==x**3-2
        points.update(itertools.product([x],[y,-y],[-u,-v]))
    points=sorted(points)
    assert all(map(valid,points))
    t=time.monotonic();result=[];count=0
    for i,P in enumerate(points):
        fn=prepare(P)
        for Q in points[i+1:]:
            if (P,Q)>tuple(sorted([mirror(P),mirror(Q)])):continue
            result.extend(fn(Q));count+=1
    with (folder/'original_chords.csv').open('w',newline='') as out:
        w=csv.writer(out);w.writerow('x y z x1 y1 z1 a b e f c d k mu X Y Z'.split());w.writerows(result)
    print('points',len(points),'pairs after symmetry',count,'paths',len(result),'fractional',sum(r[11]>1 for r in result),'seconds',round(time.monotonic()-t,2))
    for r in result[:36]:print(*r)
if __name__=='__main__':main()
