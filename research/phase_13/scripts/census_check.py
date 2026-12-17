"""Independent spot checks and direct lower-bound certificate. Does not load search.dll.
Default needs only Python. Use --refactor for block endpoint samples and all hit x."""
from pathlib import Path
import csv,json,sys,hashlib,math,itertools
from collections import defaultdict
root=Path(__file__).resolve().parents[1]
assert __debug__
base=root/'checks/T100'
def rows(name):
    with (base/name).open(encoding='utf8') as f:return [tuple(map(int,r[:4])) for r in list(csv.reader(f))[1:]]
def recon(x,y):
    D=y**4-4*x**3+8
    assert D>0 and y>=0
    w=math.isqrt(D)
    assert w*w==D and not (w-y*y)%2
    zz=tuple((a*w-y*y)//2 for a in [1,-1])
    for z in zz:assert z*z+y*y*z+x**3-2==0
    return zz
P=rows('orbits.csv')
assert len(P)==len(set(p[:2] for p in P))
direct=set();triples=set()
for x,y,u,v in P:
    zs=recon(x,y)
    assert (-u,-v)==zs
    for yy in [-y,y]:
        direct.add((x,yy))
        triples.update((x,yy,z) for z in zs)
assert len(triples)==2*len(direct)
for t in [38,50,64,80,90,99,100,110,120,128,160]:
    S={(x,y) for x,y in direct if abs(x)<=t**4 and abs(y)<=t**3}
    Z={p for p in triples if p[:2] in S}
    if t in (100,160):
        assert S=={(x,b*y) for x,y,u,v in rows('enriched.csv' if t==100 else 'T160_witness.csv') for b in [1,-1]}
    print('witnesses',t,len(S),len(Z),'edge',sum(abs(x)==t**4 or abs(y)==t**3 for x,y in S))
if '--refactor' not in sys.argv:sys.exit(0)
from flint import fmpz
expected=defaultdict(set)
for x,y,u,v in P:expected[x].add(y)
sample=set(expected);reported=len(sample)
blocks=0
for f in (root/'blocks').glob('*.json'):
    data=json.loads(f.read_bytes())
    a,b=data['lo'],data['hi']
    if a<-(100**4) or b>63045632:continue
    blocks+=1
    sample.update([a,b-1])
    digest=hashlib.sha256(f'Grechuk-22/{a}/{b}'.encode()).digest()
    for j in (0,8,16,24):sample.add(a+int.from_bytes(digest[j:j+8],'big')%(b-a))
assert blocks==1252
tests=0
for x in sorted(sample):
    n=x**3-2
    fs=fmpz(abs(n)).factor()
    assert all(p.is_prime() and e>0 for p,e in fs) and math.prod(int(p)**e for p,e in fs)==abs(n)
    found=set()
    for choice in itertools.product(*(range(e+1) for p,e in fs)):
        a=math.prod(int(p)**j for (p,e),j in zip(fs,choice))
        for z in [a,-a]:
            tests+=1
            y2=-n//z-z
            if y2>=0 and math.isqrt(y2)**2==y2:found.add(math.isqrt(y2))
    assert found==expected[x],(x,found,expected[x])
print('independent refactor',blocks,'blocks',reported,'hit x',len(sample),'sampled x',tests,'signed divisors, exact match')
