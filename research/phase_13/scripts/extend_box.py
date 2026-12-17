"""Incremental exact x blocks after T=80. Idle priority on Windows. Merge only on request."""
import os,sys,ctypes,time,hashlib,json,threading
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import scan
root=scan.root
queue=root/'.build'/'extended'
pause=root/'.build'/'pause_scan'
step=131072
def cut(t):
    return next(k for k in range(step,t**4+step+1,step) if 4*k**3>t**12+8)
def blocks(t):
    assert t in [90,100] and cut(80)==25821184
    out=[]
    for z in (90,100):
        if z>t:break
        for lo,hi in [(cut(z-10),cut(z)),(-z**4,-((z-10)**4))]:
            pts=[lo,*range((lo//step+1)*step,hi,step),hi]
            out.extend(zip(pts,pts[1:]))
    return sorted(out,key=lambda t:max(map(abs,t)))
def main(t,merge,threads):
    if not __debug__:raise RuntimeError("Do not use -O")
    queue.mkdir(exist_ok=True)
    tasks=blocks(t)
    version=hashlib.sha256((root/'scripts/search.c').read_bytes()).hexdigest()
    def paths(a,b):
        name=f'{a}_{b}.json'
        return root/'blocks'/name,queue/name
    def check(a,b,path):
        rec=json.loads(path.read_text())
        assert rec['version']==version and rec['lo']==a and rec['hi']==b
        assert rec['stats'][0]==scan.residue_count(a,b) and len(rec['hits'])==rec['stats'][3]
        for x,y,u,v in rec['hits']:
            assert a<=x<b and 0<=y and u<v and 0<abs(u)<=v and y*y==u+v and u*v==x**3-2
    if merge:
        clean=[]
        for a,b in tasks:
            dest,temp=paths(a,b)
            check(a,b,dest if dest.exists() else temp)
            if dest.exists() and temp.exists():assert dest.read_bytes()==temp.read_bytes()
            if not dest.exists():clean.append((dest,temp))
        for dest,temp in clean:
            with dest.open('xb') as f:f.write(temp.read_bytes())
        print('verified',len(tasks),'merged',len(clean))
        return
    assert not pause.exists(),pause
    import ctypes.wintypes as w
    k=ctypes.WinDLL('kernel32',use_last_error=True)
    k.GetCurrentProcess.restype=w.HANDLE
    k.SetPriorityClass.argtypes=(w.HANDLE,w.DWORD)
    if not k.SetPriorityClass(k.GetCurrentProcess(),0x40):raise ctypes.WinError()
    print('T',t,'blocks',len(tasks),'x',sum(b-a for a,b in tasks),'threads',threads,'idle',flush=True)
    start=time.monotonic()
    table=scan.primesieve(220000)
    scan.verify_arithmetic()
    stop=threading.Event()
    def part(row):
        a,b=row
        if stop.is_set() or pause.exists():
            stop.set()
            return 0
        dest,temp=paths(a,b)
        if dest.exists() or temp.exists():
            check(a,b,dest if dest.exists() else temp)
            return 0
        rec=scan.block(a,b,220000,table)
        rec['version']=version
        pending=temp.with_suffix('.partial')
        pending.write_text(json.dumps(rec,separators=(',',':'))+'\n',encoding='utf-8')
        check(a,b,pending)
        os.replace(pending,temp)
        print(a,b,*rec['stats'],rec['seconds'],flush=True)
        return 1
    with ThreadPoolExecutor(max_workers=threads) as pool:
        jobs=[pool.submit(part,s) for s in tasks]
        try:done=sum(j.result() for j in as_completed(jobs))
        except BaseException:
            stop.set()
            raise
    print('stopped' if stop.is_set() else 'finished',done,len(tasks),round(time.monotonic()-start,2),flush=True)
if __name__=='__main__':
    main(int(sys.argv[1]),'--merge' in sys.argv,6)
