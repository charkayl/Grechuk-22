"""Run after run.ps1. All counting and substitution use Python integers."""
import csv, json, math, collections, sys
from pathlib import Path
from scipy.integrate import quad
from scipy.special import beta
root=Path(__file__).resolve().parents[1]/'checks'
T=int(sys.argv[1]) if len(sys.argv)>1 else 38
out=root/f'T{T}'
def read(path):
    with path.open(encoding="utf-8") as f:return list(csv.DictReader(f))
def save(path,rows):
    with path.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def freq(a):return dict(sorted(collections.Counter(a).items()))
def leg(a,p):return (pow(a,(p-1)//2,p)+1)%p-1
def sqrtp(a,p):
    assert leg(a,p)==1
    s=(p-1)&(1-p);q=(p-1)//s
    z=2
    while leg(z,p)!=-1:z+=1
    c=pow(z,q,p);v=pow(a,(q+1)//2,p);b=pow(a,q,p)
    while b!=1:
        h=2
        while pow(b,h,p)!=1:h*=2
        assert h<s
        t=pow(c,s//(2*h),p)
        s=h;c=t*t%p;v=v*t%p;b=b*c%p
    assert (v*v-a)%p==0
    return v
def coeff(p):
    if p%3==2:return 0
    d=2 if pow(2,(p-1)//3,p)==1 else -1
    if p%4==3:return d
    u=2+4*pow(sqrtp(3,p),-1,p)
    if leg(u,p)!=1:return d
    x=sqrtp(u,p)
    return d*(1+2*leg(x**3-2*x,p))
def local(B=2000000):
    sieve=bytearray([1])*(B+1);prod=2/3;li=[];ap=[]
    for p in range(2,B+1):
        if not sieve[p]:continue
        if p*p<=B:sieve[p*p::p]=bytes((B-p*p)//p+1)
        if p<5:continue
        a=coeff(p)
        if p<=5000:
            trace=-sum(leg(x**3-2*x,p) for x in range(p))
            b=next(j for j in (-2,0,2) if (trace-j)%3==0)
            assert a==(sum(1 for x in range(p) if (x**3-2)%p==0)-1)*(1+b)
        if p<=151:
            count=sum(1+leg(y**4-4*x**3+8,p) for x in range(p) for y in range(p))
            assert count==p*p+a*p
        if p<=200:ap.append([p,a])
        prod*=1+a/p
        if p<=13 or len(li)==0 or p>li[-1][0]*1.7:li.append([p,prod])
    li.append([B,prod])
    return prod,li,ap
def arch():
    a=4**(1/3)
    plus=2*beta(1/3,.5)/a
    minus=6/a*quad(lambda u:1/math.sqrt(1+u**3),0,a)[0]+6*quad(lambda u:u**(-.25)/math.sqrt(1+4*u**3),1,math.inf)[0]
    # Independent split at |X|=Y^(4/3), rescale Y by |X|^(3/4) on the second piece
    assert abs(minus-6*quad(lambda u:1/math.sqrt(1+4*u**3),0,1)[0]-8*quad(lambda u:1/math.sqrt(4+u**4),0,1)[0])<1e-8
    # Full y with |x|<=T^4
    minusfull=math.sqrt(2)*beta(.25,.25)
    plusfull=math.sqrt(2)*beta(.25,.5)
    return dict(pos=plus,neg=minus,pos_allY=plusfull,neg_allY=minusfull)
def box(rows,t):
    return [r for r in rows if abs(r[0])<=t**4 and r[1]<=t**3]
def signed(r):return 1+int(r[1]>0)
def count(rows):return sum(map(signed,rows))
def trial(s):
    d=1;i=2
    while i*i<=s:
        if s%i==0:
            d*=i
            while s%i==0:s//=i
        i+=1
    return d*s
def main():
    data=read(out/'orbits.csv')
    l=[]; enriched=[]
    for r in data:
        x,y,u,v=map(int,(r[k] for k in ('x','y','u','v')))
        f=list(map(int,filter(bool,r['factors'].split('*'))))
        assert math.prod(f)==abs(x**3-2) and abs(u)<=v and y>=0 and u+v==y*y and u*v==x**3-2
        assert (v-u)**2==y**4-4*x**3+8 and u!=v
        for z in (-u,-v):assert z*z+y*y*z+x**3==2
        t=1
        while t**4<abs(x) or t**3<y:t+=1
        l.append((x,y,u,v))
        enriched.append(dict(**r,radA=math.prod(set(f)),omega=len(set(f)),gcd=math.gcd(u,v),squarefree=int(len(set(f))==len(f)),firstT=t,H12=max(abs(x)**3,y**4),w=v-u))
    assert len(set(l))==len(l)==len(set(r[:2] for r in l))
    blocks=read(out/'blocks.csv')
    totals={k:sum(int(b[k]) for b in blocks) for k in ('x_count','pairs','mod16','orbits')}
    ix=-T**4
    for b in blocks:
        assert int(b['min_x'])==ix;ix+=int(b['x_count'])
    assert ix==T**4+1 and totals['orbits']==len(l)
    small=min(T,9);vmax=small**3
    brute={(x,y) for x in range(-small**4,small**4+1) for y in range(vmax+1) if (d:=y**4-4*x**3+8)>=0 and math.isqrt(d)**2==d}
    assert brute=={r[:2] for r in box(l,small)}
    assert (T<10 or 2*count([r for r in l if abs(r[0])<=5000])==158)
    prod,li,ap=local();j=arch()
    table=[];last=0
    for t in range(1,T+1):
        b=box(l,t);n=count(b)
        row=dict(T=t,N=n,newN=n-last,triples=2*n,orbits=len(b),x=len({r[0] for r in b}),abs_y=len({r[1] for r in b}),signed_y=len({s*r[1] for r in b for s in (-1,1)}),neg=count([r for r in b if r[0]<0]),zero=count([r for r in b if r[0]==0]),pos=count([r for r in b if r[0]>0]),N_allY=count([r for r in l if abs(r[0])<=t**4]),N_over_T=round(n/t,5),prediction=round(t*(j['pos']+j['neg'])*prod,5))
        last=n;table.append(row)
    save(out/'weighted.csv',table); save(out/'enriched.csv',sorted(enriched,key=lambda a:int(a["H12"])))
    final=[r for r in enriched if r['firstT']<=T]
    for m,c in ((4,12),(9,72)):
        assert sum((x**3+z*z+y*y*z-2)%m==0 for x in range(m) for y in range(m) for z in range(m))==c
    ans=dict(bounds=T,brute_force_T=small,all_y=totals,weighted=table[-1],arch=j,prime_truncations=li,coeffs=ap,
             weighted_profiles={k:freq(r[k] for r in final) for k in ('omega','gcd','squarefree')},
             large_orbits=sorted(final,key=lambda r:-r["H12"])[:4],
             slope=prod*(j["pos"]+j["neg"]),all_y_slope=prod*(j["pos_allY"]+j["neg_allY"]))
    (out/'stats.json').write_text(json.dumps(ans,indent=2,ensure_ascii=False,default=float),encoding="utf-8")
    print({k:v for k,v in ans.items() if k not in ('prime_truncations','coeffs','large_orbits')});print(li[-4:])
    for a in table:
        if a["T"]%5==0 or a["T"]==T:print(a)
if __name__=='__main__': main()
