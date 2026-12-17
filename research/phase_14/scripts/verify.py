"""Standalone witness and digest check. Run with ordinary Python 3.10+."""
from pathlib import Path
import csv, hashlib, math, json, sys
root=Path(__file__).resolve().parents[1]
def sha(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()
def verify():
    if not __debug__: raise SystemExit("Enable Python assertions")
    for name,proof in [('Counting_Predictions.md','prereg.txt'),('Second_Predictions.md','prereg2.txt')]:
        assert sha(root/name).upper() in (root/'checks'/proof).read_text(encoding='utf-8')
    directory=root/'checks/final'
    f=directory/'witnesses.csv'
    assert sha(f)=='cbf7afdeda34efa248bb06aabf6ec5ffc67c3761748f21d443462bb0df1c20f3'
    pairs=set(); triples=set(); orbits=set()
    with f.open(encoding='utf-8',newline='') as g:
        for row in csv.DictReader(g):
            x,y,u,v,z,z2=map(int,(row[k] for k in ['x','abs_y','u','v','z1','z2']))
            assert y>=0 and (x,y) not in orbits and abs(x)<=200**4 and y<=200**3
            assert u<v and u+v==y*y and u*v==x**3-2 and (z,z2)==(-u,-v)
            assert int(row['gcd'])==math.gcd(u,v)
            assert (v-u)**2==y**4+8-4*x**3
            orbits.add((x,y))
            for yy in {y,-y}:
                pairs.add((x,yy))
                for zz in [z,z2]:
                    assert zz**2+yy**2*zz+x**3==2
                    triples.add((x,yy,zz))
    assert (len(orbits),len(pairs),len(triples))==(550,1099,2198)
    with (directory/'counts.csv').open(encoding='utf-8',newline='') as g: counts=list(csv.DictReader(g))
    assert len(counts)==200
    for t,row in enumerate(counts,1):
        b=[x for x,y in pairs if abs(x)<=t**4 and abs(y)<=t**3]
        assert (t,len(b),sum(x<0 for x in b),b.count(0),sum(x>0 for x in b))==tuple(int(row[k]) for k in ['T','N','neg','zero','pos'])
        assert row['status']==('exact' if t<=100 else 'lower')
        if t in [38,100,120,140,160,200]:print('verified signed witnesses at',t,len(b))
    assert len({x for x,y in pairs})==549
    print('all 550 orbits, 1099 pairs, 2198 triples verified. No completeness inferred.')
if __name__=='__main__':verify()
