from cartier import *
import json,sys
from pathlib import Path
from collections import Counter
def cases():
    for tau in (0,6):
        for c in (0,1,2,4):
            for e in range(1,7):
                d=e if tau==0 else M[e][W]
                Y=[d,M[4][d],c,M[2][d],M[3][d]] # -1/4 = 3
                yield dict(c=c,e=e,**run(Y,2,2,2,2,tau=tau,anti=True))
if __name__=='__main__':
    raw=list(cases())
    with Path(sys.argv[1]).open('x') as f:
        for item in raw:print(json.dumps(item,sort_keys=True),file=f)
    for tau in (0,6):
        ss=[a for a in raw if a['tau']==tau]
        print('tau',tau,'rows',len(ss),'dimensions',Counter(a['dimension'] for a in ss),
               'projective',sum(a['projective'] for a in ss),'anti+leading',sum(a['surviving'] for a in ss),
               'exact',sum(len(a['hits']) for a in ss))
    for a in raw:
        if a['hits']:print(a)
