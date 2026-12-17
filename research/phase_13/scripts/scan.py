"""Block scan, run from any directory. Windows x86-64. Python 3.12."""
import ctypes as c, hashlib, time, json, csv, sys, math, os, random, argparse
from array import array
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
root=Path(__file__).resolve().parents[1]
dll=c.CDLL(str(root/".build/search.dll"))
U,I,S=c.c_uint64,c.c_uint32,c.c_int64
dll.scan.argtypes=[S,S,I,c.POINTER(I),I,c.POINTER(S),I,c.POINTER(U)]
dll.testmul.argtypes=[c.POINTER(U),c.c_int]
def verify_arithmetic():
    r=random.Random(2277);mask=(1<<64)-1
    tests=[]
    for e in range(20,82):
        for _ in range(80):
            n=r.randrange(1<<(e-1),1<<e)|1
            tests.append([n&mask,n>>64,r.getrandbits(64),r.getrandbits(64)])
    buf=(U*(4*len(tests)))(*(x for row in tests for x in row))
    assert dll.testmul(buf,len(tests))==1
    for i,(l,h,a,b) in enumerate(tests):
        n=h<<64|l
        x=a*b%n;y=n-x
        inv=pow(1<<(96 if n>>63 else 64),-1,n)
        for _ in range(5):x,y=y,x*y*inv%n
        assert (buf[4*i+3]<<64|buf[4*i+2])==y
    print("Montgomery checks",len(tests),flush=True)
def cubic_roots(p):
    if p in (2,3):return [2%p]
    if p%3==2:return [pow(2,(2*p-1)//3,p)]
    if pow(2,(p-1)//3,p)!=1:return []
    h,m=1,p-1
    while m%3==0:m//=3;h*=3
    g=2
    while pow(g,(p-1)//3,p)==1:g+=1
    t=pow(g,m,p);w=pow(t,h//3,p)
    z=pow(2,pow(3,-1,m),p)
    for _ in range(h//3):
        if pow(z,3,p)==2:return sorted([z,z*w%p,z*w*w%p])
        z=z*t%p
    raise ValueError(p)
def primesieve(cut):
    flags=bytearray([1])*(cut+1); rr=array("I")
    for p in range(2,cut+1):
        if not flags[p]:continue
        if p*p<=cut:flags[p*p::p]=bytes((cut-p*p)//p+1)
        rs=cubic_roots(p)
        assert len(set(rs))==len(rs) and all((z**3-2)%p==0 for z in rs)
        assert len(rs)==(1 if p%3!=1 else 3*int(pow(2,(p-1)//3,p)==1))
        if p<=2000:assert sorted(rs)==[i for i in range(p) if (i**3-2)%p==0]
        for z in rs:rr.extend([p,z])
    print('sieve',cut,len(rr)//2,hashlib.sha256(rr).hexdigest()[:20],flush=True)
    return (I*len(rr))(*rr)
def residue_count(lo,hi):
    return sum((hi-1-r)//20-(lo-1-r)//20 for r in range(20) if r%4!=3 and r%5!=4)
def block(lo,hi,cut,table):
    tic=time.perf_counter()
    entries=(S*(3*4096))();count=(U*4)()
    ret=dll.scan(lo,hi,cut,table,len(table)//2,entries,4096,count)
    if ret:raise RuntimeError((lo,hi,ret))
    assert count[0]==residue_count(lo,hi)
    pts=[]
    for i in range(count[3]):
        x,y,u=entries[3*i:3*i+3];v=y*y-u
        assert lo<=x<hi and y>=0 and abs(u)<=v and u!=v
        assert u*v==x**3-2 and (v-u)**2==y**4-4*x**3+8
        pts.append([x,y,u,v])
    return dict(lo=lo,hi=hi,cut=cut,stats=list(count),hits=pts,seconds=round(time.perf_counter()-tic,5))
def main():
    a=argparse.ArgumentParser()
    a.add_argument('--threads',type=int,default=4)
    a.add_argument('--cut',type=int,default=220000)
    a.add_argument('--maxT',type=int,default=50)
    a.add_argument('--bench',action='store_true')
    a.add_argument('--posmax',type=int)
    args=a.parse_args()
    assert 1<=args.threads<=8 and 1<=args.maxT<=100 and 41<=args.cut<=2000000
    verify_arithmetic()
    roots=primesieve(args.cut)
    if args.bench:
        for x in (0,-2085136,5200000,-16600000,40500000,-99999999):
            row=block(x,x+65536,args.cut,roots)
            print(x,row['stats'],row['seconds'],flush=True)
        return
    directory=root/"blocks";directory.mkdir(exist_ok=True)
    step=131072
    version=hashlib.sha256((root/'scripts/search.c').read_bytes()).hexdigest()
    def part(task):
        lo,hi=task;path=directory/f"{lo}_{hi}.json"
        if path.is_file():
            rec=json.loads(path.read_text())
            assert rec["version"]==version and (lo,hi)==(rec["lo"],rec["hi"])
            return 0
        rec=block(lo,hi,args.cut,roots);rec['version']=version
        temp=path.with_suffix('.partial')
        temp.write_text(json.dumps(rec,separators=(',',':'))+'\n',encoding="utf-8")
        os.replace(temp,path)
        print(lo,hi,*rec['stats'],rec['seconds'],flush=True)
        return 1
    tasks=[]
    for sign in (1,-1):
        start=0 if sign==1 else 1
        last=(args.posmax if sign==1 and args.posmax is not None else args.maxT**4)+1
        edges={start,last}
        edges.update(k**4+1 for k in (38,50,64,80,100) if start<k**4+1<last)
        edges.update(range(step,last,step))
        for i,j in zip(sorted(edges),sorted(edges)[1:]):
            tasks.append((i,j) if sign>0 else (1-j,1-i))
    tasks.sort(key=lambda pair:max(map(abs,pair)))
    tic=time.perf_counter()
    with ThreadPoolExecutor(max_workers=args.threads) as pool:
        jobs=[pool.submit(part,t) for t in tasks]
        try:
            done=sum(job.result() for job in as_completed(jobs))
        except BaseException:
            for j in jobs:j.cancel()
            raise
    print('finished',done,len(tasks),round(time.perf_counter()-tic,2))
if __name__=='__main__':main()
