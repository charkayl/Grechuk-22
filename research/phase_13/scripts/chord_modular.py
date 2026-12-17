"""Independent root obstruction for original chords. Work directly with projective
intermediate coordinates. No integer polynomial factorization on the main set."""
import sys,csv,time,math
from pathlib import Path
from itertools import combinations
root=Path(__file__).resolve().parents[1]
def directions(P,p):
    x,y,z=P
    x%=p;y%=p;z%=p
    def output(a,b):
        g=(a*b*b,b**3,-a**3)
        l,m,n=g
        v=(3*x*x*l+2*y*z*m+(2*z+y*y)*n)%p
        d=(3*x*l*l+z*m*m+2*y*m*n+n*n)%p
        return ((d*x-v*l)%p,(d*y-v*m)%p,(d*z-v*n)%p,d)
    return [output(a,1) for a in range(p)]+[output(1,0)]
def intersect(Ps,Q,p):
    x,y,z=Q
    x%=p;y%=p;z%=p
    for i,j,k,d in Ps:
        if ((x*d-i)**3+(y*d-j)**2*(z*d-k))%p==0:return True
    return False
def endtest(P,Q):
    from flint import fmpz_poly as F
    X=F([0,1])
    x,y,z=P
    t=(X,F([1]),-X**3)
    l,m,n=t
    a=3*x*x*l+2*y*z*m+(2*z+y*y)*n
    b=3*x*l*l+z*m*m+2*y*m*n+n*n
    i,j,k=[(u-v)*b+a*w for u,v,w in zip(Q,P,t)]
    poly=i**3+j**2*k
    assert poly
    for r,mu in poly.factor()[1]:
        if r.degree()!=1:continue
        v,u=-int(r[0]),int(r[1])
        if not v:continue
        def ev(h):return sum(int(c)*v**i*u**(h.degree()-i) for i,c in enumerate(h))
        if not ev(a) or not ev(b) or not ev(i):continue
        raise AssertionError((P,Q,r,mu))
def main():
    t=time.monotonic()
    pts=set()
    for r in list(csv.reader((root/'checks/T80/T160_witness.csv').open()))[1:]:
        x,y,u,v=map(int,r)
        for z in (-u,-v):
            for l in (y,-y):pts.add((x,l,z))
    pts=sorted(pts)
    # No quotient by mirror. Reversing a path preserves admissibility.
    pairs={i:list(range(i+1,len(pts))) for i in range(len(pts)-1)}
    n=len(pts)*(len(pts)-1)//2
    print('all pairs',n,flush=True)
    for p in range(7,251):
        if any(p%d==0 for d in range(2,math.isqrt(p)+1)):continue
        nxt={}
        for i,group in pairs.items():
            dr=directions(pts[i],p)
            keep=[j for j in group if intersect(dr,pts[j],p)]
            if keep:nxt[i]=keep
        count=sum(map(len,nxt.values()))
        print('p',p,'removed',n-count,'remain',count,flush=True)
        n=count;pairs=nxt
        if n<500: break
    for i,group in pairs.items():
        for j in group:endtest(pts[i],pts[j])
    print('zero confirmed; factored residual',n,'seconds',round(time.monotonic()-t,2))
if __name__=='__main__':main()
