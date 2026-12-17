if not __debug__: raise SystemExit("Enable Python assertions")
from sweep import *
from array import array
from itertools import chain
def chunks():
    for a in range(10000001,2000000001,25000000):
        yield a,min(2000000001,a+25000000)
SZ=524288
def jobs():
    left=-200**4;right=1007936840
    assert 4*right**3>200**12+8>=4*(right-1)**3
    boxes=[(i,min(i+SZ,right)) for i in range(left,right,SZ)]
    return sorted([boxes[i:i+128] for i in range(0,len(boxes),128)],key=lambda q:max(-q[0][0],q[-1][1]))
def version():
    return digest(base/'scripts/bucket.c')+digest(base/'scripts/smooth.c')
def run():
    os.chdir(base)
    assert __debug__
    kernel=c.windll.kernel32
    kernel.SetPriorityClass(kernel.GetCurrentProcess(),64)
    dll=c.CDLL(str(base/'.build/bucket.dll'))
    U,S,I=c.c_uint64,c.c_int64,c.c_uint32
    ptr=c.POINTER(I)
    dll.scan.argtypes=[S,S,ptr,I,c.POINTER(S),c.c_int,c.POINTER(U),I]
    dll.gen.argtypes=[I,I,ptr,I,ptr,I,c.POINTER(U)]
    dll.group.argtypes=[S,S,ptr,I,ptr,I,ptr]
    t=time.perf_counter()
    out=base/'bigblocks';out.mkdir(exist_ok=True)
    cache=base/'.build/primes';cache.mkdir(exist_ok=True)
    ver=version()
    def path(pair):return out/('%d_%d.json'%pair)
    def paused():return (base/'.build/pause2').exists()
    todo=[group for group in jobs() if any(not path(pair).is_file() for pair in group)]
    if not todo:return
    flags=bytearray(45000);pr=[]
    for i in range(2,len(flags)):
        if flags[i]:continue
        pr.append(i)
        for j in range(i*i,len(flags),i):flags[j]=1
    small=(I*len(pr))(*pr)
    def build(ab):
        a,b=ab;f=cache/(str(a)+'.bin')
        meta=f.with_suffix('.json')
        if not meta.exists():
            arr=(I*4000000)();cnt=(U*2)()
            k=dll.gen(a,b,small,len(pr),arr,2000000,cnt)
            assert k>=0,(a,b,k)
            f.write_bytes(memoryview(arr).cast('B')[:8*k])
            meta.write_text(json.dumps([a,b,ver,digest(f),k,*cnt]),'utf8')
        raw=f.read_bytes()
        x,y,v,s,k,n,h=json.loads(meta.read_bytes())
        assert (x,y,v,s,8*k)==(a,b,ver,hashlib.sha256(raw).hexdigest(),len(raw))
        return raw,[x,y,s,k,n,h]
    with ThreadPoolExecutor(max_workers=8) as pool:
        pieces=[];manifest=[]
        for raw,data in pool.map(build,chunks()):
            pieces.append((I*(len(raw)//4)).from_buffer_copy(raw));manifest.append(data)
        print('roots built',sum(m[3] for m in manifest),'primes',sum(m[4] for m in manifest),round(time.perf_counter()-t,2),flush=True)
        (base/'checks/prime_manifest.json').write_text(json.dumps(manifest,indent=1),'utf8')
        sm=base/'.build/roots'
        if not sm.exists():sm.write_bytes(bytes(primesieve(B)))
        assert digest(sm)=='2dc84caa2b026b3f9300a77669880b3b267dac1de67451102e7eef5d1709c221'
        raw=sm.read_bytes();nr=len(raw)//8
        cap=180000;arr=(I*(128*cap*2))()
        for gindex,group in enumerate(todo):
            if paused():return
            assert 1<=len(group)<=128 and 0<group[-1][1]-group[0][0]<=128*(1<<19)
            counts=(I*128)()
            for part in pieces:
                ret=dll.group(group[0][0],group[-1][1],part,len(part)//2,arr,cap,counts)
                assert ret==0,(ret,max(counts))
            def partjob(j):
                p=path(group[j]);a,b=group[j]
                if p.exists():return 0
                num=nr+counts[j];rt=(I*(2*num))()
                c.memmove(rt,raw,len(raw))
                c.memmove(c.byref(rt,len(raw)),c.byref(arr,8*j*cap),8*counts[j])
                buf=(S*(3*4096))();cnt=(U*4)()
                ret=dll.scan(a,b,rt,num,buf,4096,cnt,200)
                assert ret==0 and cnt[0]==residue_count(a,b),(ret,a,b)
                hits=set()
                for i in range(cnt[3]):
                    x,y,u=buf[3*i:3*i+3];hits.add((x,y,u,y*y-u))
                check_hits(hits,a,b)
                tmp=p.with_suffix('.tmp')
                tmp.write_text(json.dumps([a,b,ver,list(cnt),sorted(hits),counts[j]]),'utf8')
                os.replace(tmp,p)
                return len(hits)
            n=sum(pool.map(partjob,range(len(group))))
            print(gindex+1,len(todo),group[0][0],group[-1][1],n,max(counts),round(time.perf_counter()-t,2),flush=True)
if __name__=='__main__':run()
