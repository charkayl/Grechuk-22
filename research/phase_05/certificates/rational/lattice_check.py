"""Check every x0 residue by exact Gauss reduction, independent of continued fractions."""
from math import gcd
from pathlib import Path
import re,sys
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def norm(a):return dot(a,a)
def minvec(s,N):
    a,b=(N,0),(s,1)
    while True:
        if norm(b)<norm(a):a,b=b,a
        if 2*abs(dot(a,b))<=norm(a):break
        t=(2*dot(a,b)+norm(a))//(2*norm(a))
        b=b[0]-t*a[0],b[1]-t*a[1]
    assert abs(a[0]*b[1]-a[1]*b[0])==N and norm(a)<=norm(b)
    assert all((u-s*v)%N==0 for u,v in (a,b))
    return a
def run(filename):
    N=13**40
    got={}
    for line in Path(filename).read_text().splitlines():
        if not line.startswith('r='): continue
        a,b,r,h,s=map(int,re.match(r'r=(\d+)/(\d+) \(mod13 (\d+)\) branch=(\d+).*?x0mod=(\d+)',line).groups())
        assert 0<=s<N and (a-b*r)%13==0 and (a,b,h) not in got
        u,v=minvec(s,N)
        got[a,b,h]=norm((u,v))
        assert got[a,b,h]>2*10**40
        print(a,b,h,u,v,got[a,b,h])
    assert set(got)=={(a,b,h) for a in range(1,13) for b in range(1,13) if gcd(a,b)==1 for h in (0,1)}
    print('PASS',len(got),'minimum squared length',min(got.values()))
if __name__=='__main__':run(sys.argv[1] if len(sys.argv)>1 else 'RationalSearch.raw.txt')
