"""Allow all projected integer seeds from the given horizontal interval modulo swapping."""
from preimages import root,sys,csv,math,compute,time
def main(t,N):
    d=root/f'checks/T{t}'
    table=list(csv.reader((d/'enriched.csv').open(encoding='utf-8')))[1:]
    targets=[(int(r[0]),int(r[2]),int(r[3])) for r in table]
    seeds=set()
    for a in range(-N,N+1):
        f=a**3-2
        for r in range(1,math.isqrt(abs(f))+1):
            if f%r:continue
            for u in [r,-r]:
                v=f//u
                seeds.add((a,min(u,v),max(u,v)))
    found=[];start=time.monotonic()
    for a,U,V in sorted(seeds):
        paths=compute(a,U,V)
        for B,r,s in targets:
            for i,j in [(r,s),(s,r)]:
                found.extend(z for z in paths(B,i,j) if z[0]!=z[8] and z[3]!=z[8])
    with (d/f'projected_{N}.csv').open('w',newline='') as out:
        w=csv.writer(out);w.writerow('a U V B r s ft multiplicity b u v R S'.split());w.writerows(found)
    print('seeds',len(seeds),'sextics',len(seeds)*len(targets)*2,'two proper steps',len(found),'seconds',round(time.monotonic()-start,2))
    values=sorted(set((z[3],min(z[4:6])) for z in found))
    print('target orbits',len(values),values[:30])
    print('nonintegral intermediates',sum(any(q.denominator!=1 for q in z[8:11]) for z in found))
    for z in sorted(found,key=lambda a:abs(a[3]),reverse=True)[:8]:print(*z)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
