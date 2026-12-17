"""Interval evaluation of the full singular series using Artin L values.
Work from the phase directory. Requires python-flint 0.9.0, no network."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/'agent_analytic')]
from flint import arb as R,arb_poly as Poly,ctx
from verify_density import primes,gaussian,ap,arch
ctx.dps=95
classes=(1,5,7,11)
def polys(p,g):
    d=2 if p%3==1 and pow(2,(p-1)//3,p)==1 else -int(p%3==1)
    a=ap(p,g)
    f=[1,-d,1 if d else -1]
    if p%12==1:
        b=a//d-1
        assert b in (-2,0,2)
        l=[1,-d*b,d+b*b,-d*b,1]
    elif p%12==5:l=[1,0,0,0,1]
    elif p%12==7:l=[1,0,d,0,1]
    else:l=[1,0,-2,0,1]
    assert -f[1]-l[1]==a
    return a,f,l
def localint(poly,p):
    v=0
    for t in poly:v=v*p+t
    return v
def coeffs(n,flist):
    # Formal division by the local denominator, ascending powers of each p
    a=[0]*(n+1);a[1]=1
    for p,f in flist:
        if p>n:break
        if p*p>n:
            if f[1]:
                for k in range(1,n//p+1):a[p*k]=-f[1]*a[k]
            continue
        pp=[(p**i,f[i]) for i in range(1,len(f)) if f[i] and p**i<=n]
        for t in range(p,n+1,p):
            a[t]=-sum(c*a[t//d] for d,c in pp if t%d==0)
    return a
def weights():
    # degree 159 plus the extra x for V1. See Singular_Series.md.
    g=R.const_euler()
    A=[];B=[];C=[R(1)];D=[R(0)];E=[R(0)];F=[R(0)]
    s=R(1);h=-2*g
    for j in range(160):
        if j>0:
            s/=j*j;h+=R(2)/j
            E.append(-s*(h+R(1)/j)/j);F.append(s/j)
        A.append(s*h);B.append(-s)
        C.append(-s*(h+R(1)/(j+1))/(j+1));D.append(s/(j+1))
    A,B,C,D,E,F=map(Poly,(A,B,C,D,E,F))
    def calc(x):
        assert R('0.005')<x<1200
        z=x.log()
        return A(x)+B(x)*z,C(x)+D(x)*z,E(x)+F(x)*z+(z+2*g)**2/2+R.pi()**2/6
    return calc
def thetaL(d,aa):
    scale=(R(108).sqrt()/(2*R.pi()) if d==1 else R(6912)/(2*R.pi())**2)
    calc=weights()
    th,total=R(0),R(0)
    for n,c in enumerate(aa):
        if not c:continue
        x=R(n)/scale
        if d==1:
            f=v1=(-x).exp();v0=x.expint(1)
        else:f,v1,v0=calc(x)
        th+=c*f
        total+=c*(v1/n+v0/scale)
    # Bounds uniform for N=200 (d=1), N=200000 (d=2).
    th+=R(0,'1e-14')
    assert th>0 or th<0  # functional equation must have sign +1
    total+=R(0,'1e-14')
    assert total>0
    print(d,'theta(1)',th.str(17),'L(1)',total.str(17),flush=True)
    return total
def product(B):
    assert B>=2000000
    ok=primes(B);g=gaussian(B,ok)
    f2=[];f4=[];corr=R(2)/3
    # U[r] tracks sum of n^-2-weighted prime powers p^k = r mod 12,
    # removing all k>=1 for primes p through B.
    characters=[(1,1,1,1),(1,-1,1,-1),(1,1,-1,-1),(1,-1,-1,1)]
    initial=[R(2).zeta(R(j)/12)/144 for j in classes]
    L2=[sum(j*v for j,v in zip(ch,initial)) for ch in characters]
    for p in range(5,B+1):
        if not ok[p]:continue
        a,f,l=polys(p,g)
        corr*=R((p+a)*localint(f,p)*localint(l,p))/p**7
        if p<=200:f2.append((p,f))
        if p<=200000:f4.append((p,l))
        ix=classes.index(p%12)
        for j,ch in enumerate(characters):L2[j]*=1-R(ch[ix])/(p*p)
    print('corrector',corr.str(20),flush=True)
    u=[sum(ch[i]*value.log() for ch,value in zip(characters,L2))/4 for i in range(4)]
    assert all(x>0 for x in u)
    print('prime tails',*[x.str(13) for x in u],flush=True)
    # Quadratic log coefficient at p=1 mod 12 is between -21 and +1.
    # The three other coefficients are respectively -1, -1, -3.
    mid=-10*u[0]-u[1]-u[2]-3*u[3]
    radius=11*u[0]+R(100)/B**2
    tail=mid+R(0,radius.upper())
    print('correction log tail',tail.str(13),flush=True)
    value=thetaL(1,coeffs(200,f2))*thetaL(2,coeffs(200000,f4))*corr
    s=value*tail.exp()
    def ball(interval):
        a,b=[R(x.numerator)/x.denominator for x in interval]
        return a.union(b)
    J=sum(ball(y) for y in arch())
    print('main without corr tail',value.str(18),'J',J.str(18))
    for tag,m in [('S',s),('model',s*J)]:
        print(tag,'lower',m.lower().str(22),'upper',m.upper().str(22))
if __name__=='__main__':product(int(sys.argv[1]) if len(sys.argv)>1 else 2000000)
