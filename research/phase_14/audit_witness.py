if not __debug__: raise SystemExit("Enable Python assertions")
import hashlib, json, csv, math
from pathlib import Path
base=Path(__file__).resolve().parent
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
core=digest(base/'scripts/smooth.c')
rows=set()
last=-200**4

def check(x,y,u,v):
    assert 0<=y<=200**3 and u<v and v-u>0
    assert u+v==y*y and u*v==x**3-2
    assert (v-u)**2==y**4+8-4*x**3
    assert all(x**3+z**2+y*y*z==2 for z in (-u,-v))
    assert (x**3-2)%math.gcd(u,v)**2==0
chunks=[]
folder=base/'blocks'
records=((f.read_bytes() for f in folder.glob('*.json')) if folder.is_dir()
         else (base/'blocks.jsonl').read_bytes().splitlines())
for raw in records:
    l,r,h,c,rr,dt=json.loads(raw)
    assert h==core and 0<r-l<=524288 and c[3]>=len(rr)
    chunks.append((l,r))
    for x,y,u,v in rr:
        assert l<=x<r
        check(x,y,u,v)
        rows.add((x,y))
for l,r in sorted(chunks):
    assert l==last
    last=r
assert 4*last**3>200**12+8>=4*(last-1)**3
print('source,blocks,end,orbits',core,len(chunks),last,len(rows))
with (base.parent/'phase_13/checks/T100/orbits.csv').open(encoding='utf-8-sig') as f:
    for rr in csv.DictReader(f):
        x,y,u,v=map(int,rr.values())
        if y<=200**3:
            check(x,y,u,v)
            rows.add((x,y))
print('T n_orbits n_signed nneg nzero npos')
for t in (100,120,140,160,200):
    ts=[(x,y) for x,y in rows if abs(x)<=t**4 and y<=t**3]
    print(t,len(ts),sum(1+(y>0) for _,y in ts),*[sum(1+(y>0) for x,y in ts if (x>0)-(x<0)==i) for i in (-1,0,1)])
assert 0x202021202030213==sum(1<<i for i in {a*a%64 for a in range(64)})
assert all((x**3+y*y*z+z*z-2)%m for m,res,m0 in ((16,3,4),(5,4,5)) for y in range(m) for z in range(m) for x in range(res,m,m0))
import sys
if '--cache' not in sys.argv: sys.exit(0)
from struct import iter_unpack
B=10**7
file=base/'.build/roots'
roots=iter(iter_unpack('<II', file.read_bytes()))
sieve=bytearray([1])*(B+1)
k=0
first=[]
for p in range(2,B+1):
    if not sieve[p]: continue
    if p*p<=B:sieve[p*p::p]=bytes(1+(B-p*p)//p)
    n=1 if p%3!=1 else (3 if pow(2,(p-1)//3,p)==1 else 0)
    if n and len(first)<20: first.append(p)
    seen=set()
    for j in range(n):
        q,r=next(roots)
        assert p==q and 0<=r<p and (r**3-2)%p==0 and r not in seen
        seen.add(r)
        k+=1
assert next(roots,None) is None
assert math.prod(first)>200**12+2
print('root table, count, min product',digest(file),k,math.prod(first))
