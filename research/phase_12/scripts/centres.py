"""Exact threshold search for rational moving centres. Python 3.10+."""
from pathlib import Path
from math import gcd, prod
from functools import cache
from bisect import bisect_left
from collections import Counter
import csv, json
base=Path(__file__).resolve().parents[1]/"checks/T38"
Y=38**2
rows=[r for r in csv.DictReader((base/'enriched.csv').open()) if int(r["firstT"])<=38]
def squaresupport(k):
    f=[];p=2
    while p*p<=k:
        if k%p==0:
            f.append(p)
            while k%p==0:k//=p
        p+=1
    if k>1:f.append(k)
    return f
def expand(r,ps,limit):
    if not ps:
        if r<=limit:yield r
        return
    p=ps[0]
    while r<=limit:
        yield from expand(r,ps[1:],limit)
        r*=p
def values(r):
    return [int(r["x"]),int(r["y"]),-int(r["u"]),-int(r["v"]),int(r["w"])]
bound=max(abs(s) for r in rows for s in values(r))
tab=[]
for r in range(1,Y+1):
    ps=squaresupport(r)
    if prod(ps)!=r:continue
    seq=sorted(expand(r,ps,(bound+1)*(Y//r)))
    tab.append((r,seq))
@cache
def find(s):
    if s==0:return (1,1,1,1)
    t=abs(s);sgn=1 if s>0 else -1
    best=Y+1;ans=None
    for r,seq in tab:
        if r>=best:break
        h=(best-1)//r
        for b in range(1,h+1):
            j=bisect_left(seq,b*t-h)
            while j<len(seq) and seq[j]<=b*t+h:
                a=b*t-seq[j]
                u=max(abs(a),b)*r
                if u<best and gcd(a,b)==1:
                    best=u;ans=(u,a*sgn,b,r)
                j+=1
    return ans
for s in range(-35,36):
    def rad(v):return prod(squaresupport(abs(v)))
    m=min(max(b,abs(a))*rad(b*s-a) for b in range(1,37) for a in range(-35,36) if b*s!=a and gcd(a,b)==1)
    assert find(s)[0]==m
summary=[];details=[]
names=['x','abs_y','z','z_prime','w']
for r in rows:
    t=int(r['firstT']);res=[]
    for name,s in zip(names,values(r)):
        hit=find(s)
        if hit:
            u,a,b,k=hit
            assert 0<b and b*s!=a and gcd(a,b)==1 and max(b,abs(a))*prod(squaresupport(abs(b*s-a)))==u
        else:u=a=b=k=None
        res.append(u or Y+1)
        details.append(dict(firstT=t,x=r["x"],y=r["y"],coordinate=name,value=s,budget=u,a=a,b=b,rad=k))
    summary.append((t,res))
with (base/"centres.csv").open("w",newline="") as file:
    wr=csv.DictWriter(file,fieldnames=list(details[0]));wr.writeheader();wr.writerows(details)
st=dict(max_budget=Y,max_coordinate=bound,tab_size=sum(len(a) for _,a in tab))
for lo in (0,10,20,30):
    xs=[(t,a) for t,a in summary if t>lo]
    st[f"firstT>{lo}"]=dict(n=len(xs),
           at_most_firstT=[sum(a[i]<=t for t,a in xs) for i in range(5)],
           at_most_firstT_squared=[sum(a[i]<=t*t for t,a in xs) for i in range(5)],
           any4_le_firstT=sum(min(a[:4])<=t for t,a in xs),
           any4_le_firstT_squared=sum(min(a[:4])<=t*t for t,a in xs))
print(st)
print([r for r in details if r["firstT"]>20 and r["budget"] and r["budget"]<=r["firstT"]][:6])
(base/'centres.json').write_text(json.dumps(st,indent=2),encoding="utf-8")
