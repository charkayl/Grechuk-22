from cartier import *
from collections import Counter
import sys,json,hashlib
from pathlib import Path
from time import perf_counter
def orbits(n,m,ns):
    assert n in (1,2) and m in (1,2) or (n==2 and m==0)
    if ns:assert m==n
    mult=[u for u in range(1,169) if power(u,14)==1] if ns else range(1,13)
    # For n!=m we fix which end has order n. For n=m use inversion.
    actions=[(v,i) for v in mult for i in [1,5,8,12]]
    factors=[[M[i][power(v,j)] for j in range(n,-m-1,-1)] for v,i in actions]
    seen=set()
    def make():
        if ns:
            for x in range(1,169):
                for v in product(elts,repeat=n-1):
                    part=(x,)+v
                    for c in range(13):yield part+(c,)+tuple(C[e] for e in reversed(part))
        else:
            for x in range(1,13):
                for c in product(range(13),repeat=n+m):
                    if m==0 or c[-1]:yield (x,)+c
    for y in make():
        if y in seen:continue
        new={tuple(M[a][b] for a,b in zip(y,f)) for f in factors}
        if n==m:new|={c[::-1] for c in new}
        assert not new.intersection(seen)
        seen.update(new)
        yield (y,len(new))
    assert len(seen)==(168*169**(n-1)*13 if ns else 12*13**(n+m-1)*(12 if m else 13))
def test(mode):
    if mode=='full':
        for ns in (0,1):
            for Y,size in orbits(2,2,ns):
                yield size,run(Y,2,2,2,2,tau=ns,anti=True)
    if mode=='low':
        for ns in (0,1):
            for Y,size in orbits(1,1,ns):
                for a,b in [(1,1),(2,2)]:
                    yield size,run(Y,a,b,1,1,tau=ns)
        for Y,size in orbits(2,1,0):
            for b in (1,2):
                yield size,run(Y,2,b,2,1)
    if mode=='one':
        for Y,size in orbits(2,0,0):
            for b in (0,1,2):yield size,run(Y,2,b,2,0)
    if mode=='nolead':
        for ns in (0,1):
            for Y,size in orbits(2,2,ns):yield size,run(Y,2,2,2,2,tau=ns,anti=False)
def go(mode,pref):
    start=perf_counter()
    cnt={}
    with Path(pref+'_rows.jsonl').open('x') as f,Path(pref+'_hits.jsonl').open('x') as h:
        for size,r in test(mode):
            tag='-'.join(map(str,[r[k] for k in ('n','m','a','b','tau')]))
            v=cnt.setdefault(tag,Counter())
            r.update(size=size,tag=tag)
            print(json.dumps(r,sort_keys=True,separators=(',',':')),file=f)
            v.update(dict(orbits=1,raw=size,hits=len(r['hits']),projective=r['projective'],surviving=r['surviving'],free=r['free'],backchecks=r['backchecks']))
            v['dim_'+str(r['dimension'])]+=1
            for t in r['hits']:print(json.dumps(dict(tag=tag,**t),sort_keys=True),file=h,flush=True)
    data=dict(input=mode,counts=cnt,version=sys.version)
    for case in ['rows','hits']:
        data[case+'_hash']=hashlib.sha256(Path(pref+'_'+case+'.jsonl').read_bytes()).hexdigest()
    with Path(pref+'_summary.json').open('x') as s:json.dump(data,s,sort_keys=True,indent=1)
    print(json.dumps(data,sort_keys=True));print('seconds',perf_counter()-start)
if __name__=='__main__':go(sys.argv[1],sys.argv[2])
