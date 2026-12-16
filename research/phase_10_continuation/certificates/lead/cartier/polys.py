from cartier import *
from pathlib import Path
import sys,json
from itertools import product
from collections import Counter

def reduce_y(Y):
    return min(tuple(M[b][M[pow(t,len(Y)-j-1,13)][v]] for j,v in enumerate(Y)) for t in range(1,13) for b in (1,5,8,12))
def canonical(n):
    rays=set()
    for lc in (range(1,13)):
        for c in product(range(13),repeat=n-1):
            Y=(lc,0)+c
            if lc==1 or n==3 and lc in (2,4):
                rays.add(reduce_y(Y))
    return sorted(rays)
if __name__=='__main__':
    pref=sys.argv[1]
    counts={}
    with open(pref+'_rows.jsonl','x') as raw,open(pref+'_hits.jsonl','x') as hits:
        for n in (2,3,4):
            Ys=canonical(n)
            for a in ([3,4] if n>=3 else [2,3,4]):
                tag=str(n)+'-'+str(a)
                total=Counter()
                for Y in Ys:
                    r=run(Y,a,0,n,0)
                    r.update(tag=tag)
                    print(json.dumps(r,sort_keys=True),file=raw)
                    total.update({x:r[x] for x in ('projective','free','surviving','backchecks')})
                    total['dim'+str(r['dimension'])]+=1
                    total['rows']+=1
                    total['hits']+=len(r['hits'])
                    for t in r['hits']:print(json.dumps(dict(tag=tag,**t),sort_keys=True),file=hits)
                counts[tag]=dict(total)
    with open(pref+'_summary.json','x') as f:json.dump(counts,f,indent=1)
    print(counts)
