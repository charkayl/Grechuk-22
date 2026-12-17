"""Moving seed norm/contact search. See Seeded_Contact.md for scope.
python -B scripts/norm_sieve.py qheight rbheight x u [x u ...]"""
from pathlib import Path
import ctypes as c,sys,math,time
from functools import lru_cache
from flint import fmpq as Q,fmpq_poly as P
root=Path(__file__).resolve().parents[1]
dll=c.CDLL(str(root/'.build'/('norm_sieve.dll' if sys.platform=='win32' else 'norm_sieve.so')))
allowed=dll.allowed
allowed.argtypes=[c.c_int64]*6
allowed.restype=c.c_uint64
def norm(a,b,d):
    return a**3+2*b**3+4*d**3-6*a*b*d
def exact(x,u,m,n,r,b):
    N=norm(1,m,n)
    g,h=x*r/2,-(x+r)/2
    a,d,e=1-2*m*n,2*n*n-m,m*m-n
    B=(d+g*a+2*h*e)/N+b*m
    C=b*n-(e+g*d+h*a)/N
    def image(A,v,o):
        return A+2*C*v-2*B*o,B*A-b*v,b*o-C*A
    X,Y,Z=image(Q(1),m,n)
    assert X+2*m*Z+2*n*Y==1 and m*X+Y+2*n*Z==g and n*X+m*Y+Z==h
    l1=2*r*B+2*(1-b);l2=2*r*(1+b)-4*C
    c=4*C-2*r*b;j=4*r*C-4*B;k=4*b-4*r*B
    l=l1+2*c*m+j*n;w=l2+2*k*n+j*m
    assert not r*r+2*B-2*r*C+l1*m+l2*n+c*m*m+j*m*n+k*n*n
    if not (c*w*w-j*w*l+k*l*l):return 'singular'
    t=P([0,1])
    A=P([k,j,c]);L=P([w,l])
    v=m*A-t*L;o=n*A-L
    X,Y,Z=image(A,v,o)
    assert r*r*A*A+2*(A*Y+v*X+2*o*Z)+2*r*(A*Z+v*Y+o*X)==0
    H=4*N*N*norm(X,Y,Z)+(r**3-2)*u*u*norm(A,v,o)
    if not H:return 'zero'
    a=H.coeffs()[::-1]
    if len(a)%2==0:return 'odd'
    a=[ai/a[0] for ai in a]
    f=[Q(1)]
    for i in range(1,len(a)//2+1):
        f.append((a[i]-sum(f[j]*f[i-j] for j in range(1,i)))/2)
    if P(f)**2!=P(a):return 'odd'
    print('CONTACT',x,u,m,n,r,b,'B,C',B,C,'A,L,H',A,L,H,flush=True)
    return 'hit'
def run(h,k,x,u):
    from collections import Counter
    start=time.perf_counter()
    assert (x**3-2)%u==0 and (x**3-2)//u+u>0 and math.isqrt((x**3-2)//u+u)**2==(x**3-2)//u+u
    rlist=[Q(i,j) for j in range(1,k+1) for i in range(-k,k+1) if math.gcd(i,j)==1]
    blist=[v for v in rlist if v]
    ps=[13,19,7,11,17,23,29,31,37,41,43]
    def mod(t,p):return int(t.p)*pow(int(t.q),-1,p)%p if int(t.q)%p else p
    residues={v:tuple(mod(v,p) for p in ps) for v in rlist}
    msk={p:[sum(1<<i for i,z in enumerate(blist) if residues[z][a]==t) for t in range(p+1)] for a,p in enumerate(ps)}
    allmask=(1<<len(blist))-1
    @lru_cache(maxsize=180000)
    def mask(p,m,n,r):
        if p in (m,n,r):return allmask
        w=allowed(x%p,u%p,p,m,n,r)
        if not w:return msk[p][p]
        if w+1==1<<p:return allmask
        z=msk[p][p]
        while w:
            lo=w&-w
            z|=msk[p][lo.bit_length()-1]
            w-=lo
        return z
    cnt=Counter(); nq=0
    for den in range(1,h+1):
        for i in range(-h,h+1):
            for j in range(-h,h+1):
                if math.gcd(den,i,j)!=1:continue
                m=Q(i,den);n=Q(j,den);nq+=1
                mn=[(p,mod(m,p),mod(n,p)) for p in ps]
                for r,rr in residues.items():
                    z=allmask
                    for (p,y,o),v in zip(mn,rr):
                        z&=mask(p,y,o,v)
                        if not z:break
                    while z:
                        w=z&-z
                        b=blist[w.bit_length()-1];z-=w
                        cnt[exact(x,u,m,n,r,b)]+=1
    print('trial',h,k,x,u,'qseeds',nq,'pairs',len(rlist)*len(blist),'tested',nq*len(rlist)*len(blist),'survived',cnt,'seconds',round(time.perf_counter()-start,3),flush=True)
if __name__=='__main__':
    assert __debug__ and len(sys.argv)%2==1
    h,k,*seeds=map(int,sys.argv[1:])
    for x,u in zip(seeds[::2],seeds[1::2]):run(h,k,x,u)
