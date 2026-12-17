"""Verify closed boxes, digest, triple identities, and all old orbits. Run with maxT."""
from pathlib import Path
import sys,csv,json,math,hashlib
from collections import Counter
root=Path(__file__).resolve().parents[1]
def right_edge(m):
    R={80:25821184,90:41418752,100:63045632}.get(m,m**4+1)
    assert 4*R**3>m**12+8
    return R
def read(m):
    assert 38<=m<=100
    d=hashlib.sha256((root/"scripts/search.c").read_bytes()).hexdigest()
    rows=sorted((json.loads(p.read_text()) for p in (root/"blocks").glob("*.json")),key=lambda z:z["lo"])
    for mod in [16,5]:
        allowed={x for x in range(mod) for y in range(mod) for z in range(mod) if not (z*z+y*y*z+x**3-2)%mod}
        assert not any((x%4==3 if mod==16 else x%5==4) for x in allowed)
    L=-m**4;R=right_edge(m);cur=L;points=[];stats=[0]*4
    for w in rows:
        if w['hi']<=L or w['lo']>=R: continue
        a,b=w["lo"],w["hi"]
        assert a==cur and a<b<=R and w["version"]==d and w["cut"]>=41
        assert len(w["hits"])==w["stats"][3]
        assert w["stats"][0]==sum((b-1-j)//20-(a-1-j)//20 for j in range(20) if j%4!=3 and j%5!=4)
        for x,y,u,v in w["hits"]:
            assert a<=x<b and y>=0 and u<v and 0<abs(u)<=v and u+v==y*y and u*v==x**3-2
            D=y**4-4*x**3+8
            assert D>0 and math.isqrt(D)**2==D and all(z*z+y*y*z+x**3==2 for z in (-u,-v))
            points.append((x,y,u,v))
        stats=[i+j for i,j in zip(stats,w["stats"])]
        cur=b
    assert cur==R and len(points)==len(set((x,y) for x,y,u,v in points))
    old=root.parent/"phase_12/checks/T38/orbits.csv"
    hist=sorted(tuple(map(int,row[:4])) for row in list(csv.reader(old.open(encoding="utf-8-sig")))[1:])
    assert sorted(pt for pt in points if abs(pt[0])<=38**4)==hist and len(hist)==157
    return sorted(points),stats
def small_primes(n):
    sieve=bytearray([1])*(n+1)
    for p in range(2,math.isqrt(n)+1):
        if sieve[p]:sieve[p*p::p]=bytes((n-p*p)//p+1)
    return [p for p in range(2,n+1) if sieve[p]]
def factor(n,primes):
    f=[]
    for p in primes:
        if p*p>n:break
        while n%p==0:n//=p;f.append(p)
    if n>1:f.append(n)
    return f
def write(path,head,data):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f);w.writerow(head.split());w.writerows(data)
def inside(pt,t):return abs(pt[0])<=t**4 and pt[1]<=t**3
def count(pts):return sum(1+(y>0) for x,y,u,v in pts)
def main(m):
    pts,stats=read(m);out=root/'checks'/f'T{m}';out.mkdir(exist_ok=True)
    write(out/'orbits.csv','x y u v',pts)
    hist=[];n0=0
    for t in range(1,m+1):
        s=[pt for pt in pts if inside(pt,t)]
        n=count(s);cx=len(set(pt[0] for pt in s));cy=len(set(j*pt[1] for pt in s for j in [1,-1]))
        neg,zero,pos=[count([p for p in s if (p[0]>0)-(p[0]<0)==i]) for i in [-1,0,1]]
        assert neg+zero+pos==n
        hist.append([t,n,n-n0,len(s),2*n,cx,cy,neg,zero,pos,round(5.86481816*t,6),round(n-5.86481816*t,6),round(5.865149186178507*t,6)])
        if t in [38,50,64,80,90,100]:print(hist[-1])
        n0=n
    assert hist[37][1]==249
    write(out/'counts.csv','T N increment orbits triples distinct_x signed_y x_negative x_zero x_positive model_approx difference old_truncation',hist)
    bound=[p for p in pts if inside(p,160)]
    assert count(bound)>=313
    write(out/'T160_witness.csv','x y u v',bound)
    lifted=[(x,y,i,j) for x,y,u,v in s for i,j in [(u,v),(v,u)]]
    edges=[]
    for a,y,u,v in lifted:
        if u>v:continue
        for b,z,r,w in lifted:
            if a!=b and v*r+u*w==3*a*a*b-a**3-4:
                g=b-a
                edges.append([a,y,u,v,b,z,r,w,math.lcm(abs(g)//math.gcd(g,r-u),abs(g)//math.gcd(g,w-v))])
    write(out/'edges.csv','a abs_y u v b abs_Y r w common_den',edges)
    primes=small_primes(2*m**3+2);enriched=[];omega=Counter()
    for x,y,u,v in s:
        assert v<=(2*m**3+2)**2
        f=factor(abs(u),primes)+factor(v,primes);assert math.prod(f)==abs(x**3-2)
        k=len(set(f));omega[k]+=1
        enriched.append([x,y,u,v,math.gcd(u,v),k,'*'.join(map(str,sorted(f))) or '1'])
    write(out/'enriched.csv','x y u v gcd omega factors',enriched)
    extra=[p for p in s if not inside(p,38)]
    def summary(t):
        return dict(orbits=len(t),N=count(t),noncoprime=sum(math.gcd(u,v)>1 for x,y,u,v in t),
            x_mod={q:[sum(x%q==r for x,y,u,v in t) for r in range(q)] for q in [4,5,7,13]},
            y_mod={q:[sum(y%q==r for x,y,u,v in t) for r in range(q)] for q in [4,5,7,13]})
    result=dict(T=m,x_interval_half_open=[-m**4,right_edge(m)],stats=stats,all_y_scanned=count(pts),bound160=count(bound),edges=len(edges),omega=dict(omega),full=summary(s),after38=summary(extra))
    (out/'stats.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(result)
if __name__=="__main__":main(int(sys.argv[1]))
