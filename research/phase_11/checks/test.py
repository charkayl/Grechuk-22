"""Exact finite checks only, no claim on unsampled points. Python 3.12."""
from math import isqrt,gcd
from fractions import Fraction as Q
from collections import defaultdict
from pathlib import Path
import json
def radical(n):
    n=abs(n)
    assert n
    r=1
    p=2
    while p*p<=n:
        if n%p==0:
            r*=p
            while n%p==0:n//=p
        p=3 if p==2 else p+2
    return r*n
def check():
    pts=set()
    for x in range(-600,601):
        A=x**3-2
        for d in range(1,isqrt(abs(A))+1):
            if A%d:continue
            for u in [d,-d,A//d,-(A//d)]:
                v=A//u
                if u+v<0:continue
                y=isqrt(u+v)
                if y*y==u+v:pts.update([(x,y,-u),(x,-y,-u)])
    groups=defaultdict(list)
    for x,y,z in sorted(pts):
        u,v,w=-z,z+y*y,2*z+y*y
        assert x**3+y*y*z+z*z==2 and u*v==x**3-2
        assert w*w+4*x**3==y**4+8 and (w-y*y)%2==0
        assert gcd(gcd(x,z),gcd(z+y*y,x*x))==1
        assert x**3-z*(-z-y*y)==2
        if not x*y*w:continue
        for k,s,A,a,g in [('x',x,x**3-2,Q(-u,v),gcd(u,v)),('y',y,y**4+8,Q(4*x**3,y**4+8),gcd(4*x**3,y**4+8))]+[(k,t,2-t*t,Q(x**3,2-t*t),gcd(x**3,2-t*t)) for k,t in [('z',z),('zz',-v)]]:
            b=a.denominator
            c=a.numerator
            assert c and b-c
            assert (1-a)==dict(x=Q(y*y,v),y=Q(w*w,y**4+8),z=Q(z*y*y,2-z*z),zz=Q(-v*y*y,2-v*v))[k]
            H=max(abs(c),b)
            base=2*A*(s if k in ('z','zz') else 1)
            def away(n):
                while (m:=gcd(n,base))>1:n//=m
                return abs(n)
            out1,out2=away(c),away(b-c)
            assert away(b)==1
            assert radical(out2)**2<=out2
            if k=='x':assert out1==1 and H*H*g*g>=abs(A)
            else:assert radical(out1)**3<=out1 and b*g==abs(A)
            if k in ('z','zz'):assert out2*abs(s)<=2*abs(b-c)
            groups[k,s,A].append(g)
    for (k,s,A),gs in groups.items():
        for g in gs:
            for j in gs:
                # L inequality (2) raised to a common power, with slack at 2
                assert g*j <= (abs(A)//radical(A))**(2 if k=='x' else 6)*(1 if k=='x' else 64)
    out=dict(x_range=[-600,600],solutions=len(pts),checked_groups=len(groups),max_partial_counts={k:max(len(v) for (j,s,A),v in groups.items() if k==j) for k in ('x','y','z','zz')},sample=sorted(pts))
    Path("checks/test.json").write_text(json.dumps(out,ensure_ascii=False,indent=1),encoding='utf8')
    print({k:v for k,v in out.items() if k!='sample'})
if __name__=='__main__':check()
