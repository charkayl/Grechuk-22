if not __debug__: raise SystemExit("Enable Python assertions")
from sweep import records,base as r, digest, check_hits, intervals,old,residue_count
import math,csv,json,itertools
from collections import Counter
out=r/'checks'
def save(name,head,rows):
    with (out/(name+'.csv')).open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f);w.writerow(head.split());w.writerows(rows)
def factors(n):
    n=abs(n);assert n
    ret=[];p=2
    while p*p<=n:
        while n%p==0:n//=p;ret.append(p)
        p=3 if p==2 else p+2
    if n>1:ret.append(n)
    return ret
def number(S):return sum(1+(y!=0) for x,y,u,v in S)
def inbox(p,T):return abs(p[0])<=T**4 and p[1]<=T**3
def collect():
    assert __debug__
    core=digest(r/'scripts/smooth.c')
    smooth=set(); read=records('blocks')
    for a,b in sorted(sum(intervals(),[])):
        l,h,v,c,rows,sec=read(a,b)
        assert (l,h,v,c[0])==(a,b,core,residue_count(a,b))
        check_hits(rows,l,h)
        smooth.update(map(tuple,rows))
    return smooth
def main(sm=None,cutoff=10**7,callback=None):
    if sm is None:sm=collect()
    prev=old()
    points=sorted(prev|sm);data=[];small={};omega={}
    for p in points:
        x,y,u,v=p;check_hits([p],-200**4,200**4+1)
        fu,fv=factors(u),factors(v)
        assert math.prod(fu+fv)==abs(x**3-2)
        small[p]=min(max(fu or [1]),max(fv or [1]))
        assert (p in sm)==(small[p]<=cutoff)
        omega[p]=len(set(fu+fv))
        data.append([*p,-u,-v,int(p in prev),int(p in sm),small[p],math.gcd(u,v),omega[p],'*'.join(map(str,fu)) or '1','*'.join(map(str,fv)) or '1'])
    assert len(points)==len(set(p[:2] for p in points))
    save('witnesses','x abs_y u v z1 z2 old smooth min_Pmax gcd omega factors_u factors_v',data)
    def stats(S):
        return [number(S),len(S),*[number([p for p in S if (p[0]>0)-(p[0]<0)==k]) for k in (-1,0,1)],number(set(S)&prev),number(set(S)&sm),number([p for p in S if small[p]<=220000])]
    last=0;summary=[];dist={};shells=[]
    for t in range(1,201):
        S=[p for p in points if inbox(p,t)]
        n=number(S)
        row=[t,'exact' if t<=100 else 'lower',*stats(S),n-last,round(n/t,6),round(n/t**.5,6)]
        summary.append(row);last=n
        if t in [38,50,64,80,90,100,120,140,160,200]:
            print(*row)
            W=[p for p in S if not inbox(p,shells[-1][0] if shells else 0)]
            shells.append([t,*stats(W)])
            d=dist[t]={}
            for name,sub in [('all',S),('shell',W)]:
                d[name]=dict(omega=dict(Counter(omega[p] for p in sub)),noncoprime=sum(math.gcd(u,v)>1 for x,y,u,v in sub),
                    x_mod={q:[sum(x%q==k for x,y,u,v in sub) for k in range(q)] for q in [4,5,7,13]},
                    y_mod={q:[sum(y%q==k for x,y,u,v in sub) for k in range(q)] for q in [4,5,7,13]},
                    by_height=dict(Counter('x' if abs(x)**3>=y**4 else 'y' for x,y,u,v in sub)),
                    abs_u_over_v_bins=dict(Counter(min(9,10*abs(u)//v) for x,y,u,v in sub)),
                    x_repeats={x:k for x,k in Counter(p[0] for p in sub).items() if k>1},y_repeats={y:k for y,k in Counter(p[1] for p in sub).items() if k>1})
    save('counts','T status N orbits neg zero pos old smooth smooth220k witness_increment N_div_T N_div_sqrtT',summary)
    save('shells','T N orbits neg zero pos old smooth smooth220k',shells)
    (out/'stats.json').write_text(json.dumps(dist,indent=1),'utf8')
    if callback:callback(sm,prev,small)
    relations(points)
def relations(points):
    tangents=[];secants=set()
    triples=[(x,sy,z) for x,y,u,v in points for sy in {y,-y} for z in [-u,-v]]
    for a,y,u,v in points:
        for x,j,k,l in points:
            for b,c in [(k,l),(l,k)]:
                if a!=x and v*b+u*c==3*a*a*x-a**3-4:tangents.append([a,y,u,v,x,j,b,c])
    save('tangents','a y u v x Y U V',tangents)
    for P,Q in itertools.combinations(triples,2):
        x,y,z=P;d,e,f=(j-i for i,j in zip(P,Q))
        if not d:continue
        C=d**3+e**2*f;B=3*x*d*d+z*e*e+2*y*e*f+f*f
        if not C or not B or B==-2*C:continue
        if any(B*t%C for t in [d,e,f]):continue
        R=tuple(i-t-B*t//C for i,t in zip(P,[d,e,f]))
        if R in [P,Q]:continue
        a,b,c=R;assert c*c+b*b*c+a**3==2
        secants.add(tuple(sorted([P,Q,R])))
    save('secants','x1 y1 z1 x2 y2 z2 x3 y3 z3',[(*P,*Q,*R) for P,Q,R in sorted(secants)])
    print('tangents',len(tangents),'secants',len(secants),'outside',sorted({P for line in secants for P in line}-set(triples))[:10])
if __name__=='__main__':main()
