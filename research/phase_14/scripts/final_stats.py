if not __debug__: raise SystemExit("Enable Python assertions")
from big import jobs,version
from sweep import records as block_reader,base,old,check_hits,residue_count
import stats,json,inspect
stats.out=base/'checks/final'
stats.out.mkdir(exist_ok=True)
def collect_big():
    v=version();records=0;hits=set();read=block_reader('bigblocks')
    for group in jobs():
        for a,b in group:
            l,h,ver,c,rows,add=read(a,b)
            assert (a,b,v,c[0])==(l,h,ver,residue_count(a,b))
            check_hits(rows,l,h);hits.update(map(tuple,rows));records+=1
    print('blocks and smooth orbits',records,len(hits))
    assert stats.collect()<=hits
    return hits
def thresholds(sm,prev,small):
    data=[]
    for t in [38,100,120,140,160,200]:
        for b in [220000,10**7,10**8,500000000,10**9,2000000000]:
            box={p for p in sm|prev if stats.inbox(p,t)}
            a={p for p in box if small[p]<=b}
            data.append([t,b,stats.number(a),stats.number(a|(prev&box)),stats.number(a-prev)])
    stats.save('cutoffs','T B smooth combined new_x',data)
if __name__=='__main__':
    assert __debug__
    stats.main(collect_big(),2000000000,thresholds)
