if not __debug__: raise SystemExit("Enable Python assertions")
from array import array
import hashlib, ctypes as c
I=c.c_uint32
def cubic_roots(p):
    if p in (2,3):return [2%p]
    if p%3==2:return [pow(2,(2*p-1)//3,p)]
    if pow(2,(p-1)//3,p)!=1:return []
    h,m=1,p-1
    while m%3==0:m//=3;h*=3
    g=2
    while pow(g,(p-1)//3,p)==1:g+=1
    t=pow(g,m,p);w=pow(t,h//3,p)
    z=pow(2,pow(3,-1,m),p)
    for _ in range(h//3):
        if pow(z,3,p)==2:return sorted([z,z*w%p,z*w*w%p])
        z=z*t%p
    raise ValueError(p)
def primesieve(cut):
    flags=bytearray([1])*(cut+1); rr=array("I")
    for p in range(2,cut+1):
        if not flags[p]:continue
        if p*p<=cut:flags[p*p::p]=bytes((cut-p*p)//p+1)
        rs=cubic_roots(p)
        assert len(set(rs))==len(rs) and all((z**3-2)%p==0 for z in rs)
        assert len(rs)==(1 if p%3!=1 else 3*int(pow(2,(p-1)//3,p)==1))
        if p<=2000:assert sorted(rs)==[i for i in range(p) if (i**3-2)%p==0]
        for z in rs:rr.extend([p,z])
    print('sieve',cut,len(rr)//2,hashlib.sha256(rr).hexdigest()[:20],flush=True)
    return (I*len(rr))(*rr)
def residue_count(lo,hi):
    return sum((hi-1-r)//20-(lo-1-r)//20 for r in range(20) if r%4!=3 and r%5!=4)
