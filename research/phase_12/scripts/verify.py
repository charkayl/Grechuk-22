"""Standard library verification of witnesses, block coverage and nested counts. No writes."""
import csv
if not __debug__: raise SystemExit("Enable assertions")
from pathlib import Path
from math import isqrt,gcd,prod
base=Path(__file__).resolve().parents[1]
def read(name):
    with (base/f"checks/T38/{name}.csv").open(encoding='utf-8') as f:return list(csv.DictReader(f))
w=read("enriched")
pairs=set()
triples=set()
for row in w:
    x,y,u,v=map(int,(row[k] for k in ['x','y','u','v']))
    assert y>=0 and u+v==y*y and u*v==x**3-2 and abs(u)<=v
    D=y**4-4*x**3+8
    assert 0<isqrt(D)==v-u and (v-u)**2==D
    t=int(row['firstT'])
    assert (t-1)**12<int(row["H12"])==max(abs(x)**3,y**4)<=t**12
    assert prod(int(k) for k in row["factors"].split("*") if k)==abs(x**3-2)
    assert int(row["gcd"])==gcd(u,v)
    for j in {y,-y}:
        pairs.add((x,j))
        for z in {-u,-v}:
            assert z*z+j*j*z+x**3==2
            triples.add((x,j,z))
assert len(w)==157 and len(pairs)==313 and len(triples)==626
last=0
for b in read("weighted"):
    t=int(b["T"])
    s={(x,y) for x,y in pairs if abs(x)<=t**4 and abs(y)<=t**3}
    assert len(s)==int(b["N"]) and len(s)-last==int(b["newN"])
    assert 2*len(s)==int(b["triples"]) and len({(x,abs(y)) for x,y in s})==int(b["orbits"])
    assert len({x for x,y in s})==int(b['x']) and len({y for x,y in s})==int(b['signed_y'])
    for k,v in [('neg',-1),('zero',0),('pos',1)]:assert sum(((x>0)-(x<0))==v for x,y in s)==int(b[k])
    last=len(s)
assert last==249 and max(int(r['firstT']) for r in w)==160
small={(int(r["x"]),int(r["y"])) for r in csv.DictReader((base/"checks/T10/orbits.csv").open())}
assert small=={(x,abs(y)) for x,y in pairs if abs(x)<=10**4}
assert [int(b["T"]) for b in read("weighted")]==list(range(1,39))
def key(r):
    return tuple(r[k] for k in ("x","y","u","v","factors"))
assert sorted(map(key,w))==sorted(map(key,read("orbits")))
blocks=read("blocks")
cursor=-38**4
for block in blocks:
    assert int(block["min_x"])==cursor and int(block["x_count"])>0
    end=cursor+int(block["x_count"])
    assert sum(cursor<=int(row["x"])<end for row in w)==int(block["orbits"])
    cursor=end
assert cursor==38**4+1 and len(blocks)==64
assert sum(int(b["pairs"]) for b in blocks)==47377565
assert sum(int(b["mod16"]) for b in blocks)==12122454
print("Verified 157 orbits, 313 pairs, 626 triples, 38 boxes, T10 overlap and 64 block records.")
