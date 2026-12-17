if not __debug__: raise SystemExit("Enable Python assertions")
import ctypes as c,hashlib,csv,json,time,sys,os,math
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from roots import primesieve,residue_count
base=Path(__file__).resolve().parents[1]
hist=base.parent/'phase_13'
B=10**7
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def records(name):
    """Read fresh scan files when available, otherwise the ordered public table."""
    folder=base/name
    if folder.is_dir():
        return lambda a,b: json.loads((folder/f'{a}_{b}.json').read_bytes())
    data={}
    for line in (base/(name+'.jsonl')).read_bytes().splitlines():
        row=json.loads(line)
        key=tuple(row[:2])
        if key in data: raise ValueError(key)
        data[key]=row
    return lambda a,b: data[a,b]

def intervals():
    lo,hi=0,200**4
    while hi>lo+1:
        mid=(lo+hi)//2
        if 4*mid**3>200**12+8:hi=mid
        else:lo=mid
    result=[]
    for a,b in [(-10**8,63045632),(-200**4,-10**8),(63045632,hi)]:
        result.append([(x,min(x+524288,b)) for x in range(a,b,524288)])
    return result[0],sorted(result[1]+result[2],key=lambda t:max(map(abs,t)))
def check_hits(hits,l,r):
    for x,y,u,v in hits:
        assert l<=x<r and 0<=y<=8000000 and u<v and abs(u)<=v
        assert u+v==y*y and u*v==x**3-2
        assert (v-u)**2==y**4-4*x**3+8
        for z in [-u,-v]:assert z*z+y*y*z+x**3==2
def old():
    with (hist/'checks/T100/orbits.csv').open(encoding='utf8') as f:
        return {tuple(map(int,row)) for row in list(csv.reader(f))[1:] if int(row[1])<=8000000}
def smooth(n,b=B):
    n=abs(n)
    for i in range(2,min(b,math.isqrt(n))+1):
        if i*i>n:break
        while n%i==0:n//=i
    return n<=b
def main():
    os.chdir(base)
    kernel=c.windll.kernel32
    kernel.SetPriorityClass(kernel.GetCurrentProcess(),64)
    file=base/'.build/roots'
    if not file.exists():file.write_bytes(bytes(primesieve(B)))
    assert digest(file).startswith('2dc84caa2b026b3f9300') and file.stat().st_size==664146*8
    print('roots',digest(file),flush=True)
    dll=c.CDLL(str(base/'.build/smooth.dll'))
    U,S,I=c.c_uint64,c.c_int64,c.c_uint32
    rt=(I*(664146*2)).from_buffer_copy(file.read_bytes())
    dll.scan.argtypes=[S,S,c.POINTER(I),I,c.POINTER(S),c.c_int,c.POINTER(U),I]
    ver=digest(base/'scripts/smooth.c')
    out=base/'blocks';out.mkdir(exist_ok=True)
    def work(pair):
        a,b=pair
        p=out/f'{a}_{b}.json'
        if not p.exists():
            t=time.perf_counter()
            buf=(S*(3*4096))();cnt=(U*4)()
            ret=dll.scan(a,b,rt,len(rt)//2,buf,4096,cnt,200)
            assert ret==0,(a,b,ret)
            hits=set()
            for i in range(cnt[3]):
                x,y,u=buf[3*i:3*i+3];hits.add((x,y,u,y*y-u))
            check_hits(hits,a,b)
            assert cnt[0]==residue_count(a,b)
            tmp=p.with_suffix('.tmp')
            tmp.write_text(json.dumps([a,b,ver,list(cnt),sorted(hits),round(time.perf_counter()-t,5)]),'utf8')
            os.replace(tmp,p)
        l,r,v,k,rows,sec=json.loads(p.read_bytes())
        assert (l,r,v)==(a,b,ver) and k[0]==residue_count(a,b)
        check_hits(rows,l,r)
        return set(map(tuple,rows))
    t=time.perf_counter()
    total=set()
    with ThreadPoolExecutor(max_workers=8) as pool:
        for i,group in enumerate(intervals()):
            for j in range(0,len(group),80):
                if Path('.build/pause').exists():return
                for data in pool.map(work,group[j:j+80]):total.update(data)
                print(i,min(j+80,len(group)),len(group),len(total),round(time.perf_counter()-t,2),flush=True)
            if i==0:
                assert total<=old()
                missing=old()-total
                assert all(not smooth(u) and not smooth(v) for x,y,u,v in missing)
                print('control missing',len(missing),flush=True)
    print('done',len(total|old()),flush=True)
if __name__=='__main__':
    assert __debug__
    main()
