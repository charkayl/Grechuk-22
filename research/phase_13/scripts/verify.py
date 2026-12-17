"""Standard library, read-only. Verification of the block records and integer witnesses."""
from pathlib import Path
import csv,hashlib,json,sys,math
root=Path(__file__).resolve().parents[1]
def signature(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def extended_check(m, R, expected, base, allrows):
    folder=root/'checks'/f'T{m}'
    def read_rows(name):
        return [tuple(map(int,z[:4])) for z in list(csv.reader((folder/name).open(encoding='utf-8')))[1:]]
    assert 4*R**3>m**12+8
    cur=-m**4; triples=[]; nblocks=0; version=signature(root/'scripts/search.c')
    for rec in allrows:
        a,b=rec['lo'],rec['hi']
        if b<=-m**4 or a>=R:continue
        assert a==cur and a<b<=R and rec['version']==version and rec['cut']==220000
        assert rec['stats'][3]==len(rec['hits'])
        assert rec['stats'][0]==sum((b-1-r)//20-(a-1-r)//20 for r in range(20) if r%4!=3 and r%5!=4)
        for x,y,u,v in rec['hits']:
            assert a<=x<b and y>=0 and u<v and u+v==y*y and u*v==x**3-2
            d=y**4-4*x**3+8; w=math.isqrt(d)
            assert w==v-u>0 and w*w==d and (w-y*y)%2==0
            for z in [(w-y*y)//2,(-w-y*y)//2]:assert z*z+y*y*z+x**3==2
            triples.append((x,y,u,v))
        cur=b;nblocks+=1
    assert cur==R and len(set(p[:2] for p in triples))==len(triples)
    pts=sorted(triples)
    assert pts==read_rows('orbits.csv') and set(base)<=set(pts)
    def box(t):return [p for p in pts if abs(p[0])<=t**4 and p[1]<=t**3]
    def size(orb):return len({(x,e*y) for x,y,u,v in orb for e in [-1,1]})
    assert box(160)==read_rows('T160_witness.csv') and box(m)==read_rows('enriched.csv')
    counts=list(csv.DictReader((folder/'counts.csv').open(encoding='utf-8')))
    assert len(counts)==m
    for t,row in enumerate(counts,1):
        tpts=box(t)
        assert int(row['T'])==t and int(row['N'])==size(tpts) and int(row['orbits'])==len(tpts)
    for t,n in expected.items():
        assert size(box(t))==n
        print(f'T{m} scan',t,'=' if t<=m else '>=',n)
    print('verified blocks',nblocks,'orbits',len(pts))
def check():
    def read(p):
        return [tuple(map(int,z[:4])) for z in list(csv.reader(p.open(encoding='utf-8')))[1:]]
    pts=read(root/'checks/T80/orbits.csv')
    rows=sorted((json.loads(p.read_text()) for p in (root/'blocks').glob('*.json')),key=lambda v:v['lo'])
    bound=-80**4;allpts=[]
    for w in rows:
        if w['hi']<=-80**4 or w['lo']>=25821184:continue
        assert w['lo']==bound and w['hi']>bound and w['version']==signature(root/'scripts/search.c')
        assert w['stats'][3]==len(w['hits'])
        bound=w['hi'];allpts.extend(map(tuple,w['hits']))
    assert bound==25821184 and 4*bound**3>80**12+8 and sorted(allpts)==pts
    assert len(pts)==len(set((x,y) for x,y,u,v in pts))
    for x,y,u,v in pts:
        assert y>=0 and u<v and u+v==y*y and u*v==x**3-2 and (u-v)**2==y**4-4*x**3+8
        for z in [-u,-v]:assert z*z+y*y*z+x**3==2
    def box(t):return [p for p in pts if abs(p[0])<=t**4 and p[1]<=t**3]
    for t,n in [(38,249),(50,313),(64,381),(80,455),(90,499),(100,515),(128,557),(160,569)]:
        s=box(t)
        assert sum(1+int(y!=0) for x,y,u,v in s)==n
        print('T80 scan',t,'=' if t<=80 else '>=',n)
    assert box(160)==read(root/'checks/T80/T160_witness.csv')
    assert box(80)==read(root/'checks/T80/enriched.csv')
    extended_check(90,41418752,{38:249,50:313,64:381,80:455,90:529,100:557,128:615,160:629},pts,rows)
    extended_check(100,63045632,{38:249,50:313,64:381,80:455,90:529,100:579,110:613,120:643,128:657,160:681},read(root/'checks/T90/orbits.csv'),rows)
    assert len(rows)==1252
    totals=[sum(b['stats'][j] for b in rows) for j in range(4)]
    assert totals==[97827379,1609805227,92562699,359]
    assert totals==json.loads((root/'checks/T100/stats.json').read_bytes())['stats']
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    check()
