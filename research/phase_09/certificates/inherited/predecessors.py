"""List all unordered-by-label incoming points for any one integral target. Python >=3.10.
Exact arithmetic, naive trial division. No complexity or runtime guarantee beyond termination.
"""
import sys,json,math
from fractions import Fraction as R
def height(s):
    return 1 if s is None else max(abs(s.numerator),s.denominator)
def add(p,q,a):
    if p is None:return q
    if q is None:return p
    u,v=p;x,y=q
    if u==x and v==-y:return None
    l=(3*u*u+a)/(2*v) if p==q else (y-v)/(x-u)
    r=l*l-u-x
    return (r,l*(u-r)-v)
def neg(p):return None if p is None else (p[0],-p[1])
def sqrt_z(n):
    if n<0:return []
    d=math.isqrt(n)
    if d*d!=n:return []
    return [d,-d] if d else [0]
def chart(kind,S):
    x,y,z=map(R,S)
    if kind=='x':return (-z,-z*y)
    if kind=='y':return (-4*x,4*(2*z+y*y))
    t=z if kind=='z' else -z-y*y
    return (-t*x,t*t*y)
def valid(P):
    x,y,z=P
    return x**3+y*y*z+z*z==2
def incoming(Q):
    if len(Q)!=3 or not all(type(i)==int for i in Q) or not valid(Q):raise ValueError('integral surface target required')
    x,y,z=Q
    A=x**3-2
    ans=[]
    for kind,t in [('x',x),('y',y),('z',z),('zp',-z-y*y)]:
        short=kind=='x'
        a=R(A if short else 0)
        c=R(A if short else 16*(y**4+8) if kind=='y' else t**3*(2-t*t))
        def h(p):
            if p is None:return 1
            return height(p[0]**(2 if short else 3)/c)
        def pts():
            if short:
                for f in range(1,math.isqrt(abs(A))+1):
                    if A%f:continue
                    for u in sorted({f,-f,A//f,-(A//f)}):
                        for yy in sqrt_z(u+A//u):yield (x,yy,-u)
                return
            D=R(y**4+8,4) if kind=='y' else R(2-t*t)
            lim=(16*46656)**4*729*h(target)**3
            hi=1
            while hi**36*D.denominator**12<=lim*abs(D.numerator)**12:hi*=2
            for j in range(-hi,hi+1):
                if kind=='y':
                    for w in sqrt_z(y**4+8-4*j**3):
                        if (w-y*y)%2==0:yield (j,y,(w-y*y)//2)
                else:
                    for ty in sqrt_z(t*(2-t*t-j**3)):
                        yy=R(ty,t)
                        yield (j,yy,t if kind=='z' else -t-yy*yy)
        target=chart(kind,Q)
        lower,upper=(1024,64) if short else (16*46656,729)
        for P in pts():
            assert valid(P)
            p=chart(kind,P)
            if not short and h(p)**12>lower**4*upper*h(target)**3:continue
            assert p[1]**2==p[0]**3+a*p[0]+(0 if short else c)
            v=p; seen=set();j=0
            while v not in seen and h(v)**3<=lower:
                seen.add(v);v=add(v,v,a);j+=1
            torsion=v in seen
            targets=[(False,target)]
            if short:targets.append((True,add(target,(R(0),R(0)),a)))
            if torsion:
                orbit=[None];q=p
                while q is not None:orbit.append(q);q=add(q,p,a)
                for shift,tgt in targets:
                    if tgt in orbit:
                        ans.append([kind,list(map(str,P)),shift,dict(residue=orbit.index(tgt),modulus=len(orbit))])
            else:
                # n^2 log(H(v)^3/lower) <= 4^j log(H(target)^3*upper)
                n=2;q=add(p,p,a)
                cutoff=(h(target)**3*upper)**(4**j)
                while h(v)**(3*n*n)<=lower**(n*n)*cutoff:
                    for shift,tgt in targets:
                        for k,w in ((n,q),(-n,neg(q))):
                            if w==tgt:ans.append([kind,list(map(str,P)),shift,dict(n=k)])
                    q=add(q,p,a);n+=1
    return ans
if __name__=='__main__':
    if len(sys.argv)==4:
        Q=tuple(map(int,sys.argv[1:]))
        print(json.dumps(dict(target=Q,edges=incoming(Q)),sort_keys=True))
    else:
        out=[]
        for P in ((8,7,-15),(301,330,-108649),(-2,3,1),(0,1,1),(1,0,1),(-7,8,-69)):
            edges=incoming(P)
            out.append(dict(target=P,edges=edges))
        assert not out[0]['edges'] and not out[1]['edges']
        assert any(entry[0]=='z' and entry[1]==['-2','3','1'] and entry[3]==dict(residue=2,modulus=6) for entry in out[3]['edges'])
        print(json.dumps(out,sort_keys=True))
