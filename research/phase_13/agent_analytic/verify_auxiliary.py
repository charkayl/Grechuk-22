from pathlib import Path
import csv
from fractions import Fraction as F
from math import isqrt, gcd

def points():
    p=set()
    with Path('../checks/T90/T160_witness.csv').open() as f:
        for x,y,u,v in list(csv.reader(f))[1:]:
            x,y,u,v = map(int,[x,y,u,v])
            assert u+v == y*y and u*v == x**3-2
            for z in (-u,-v):
                p.add((-x,z,y))
    return sorted(p)




def opper(s,t,L):
    m,y=L[0]
    if L[0][0]==L[1][0] and y:
        y1= (8*t*m**3-3*(2*s*s+4)*m*m+t*(6*s-s**3))/(2*y)
    elif L[0][0]!=L[1][0]:
        y1=(L[1][1]-y)/(L[1][0]-m)
    else:return
    if L[1][0]==L[2][0]:
        if L[1][0]!=L[0][0]:return opper(s,t,[L[1],L[2],L[0]])
        if not y:return
        y2=(12*t*m*m-3*(2*s*s+4)*m-y1*y1)/(2*y)
    else:
        p,z=L[2]
        if p==m:return opper(s,t,[L[0],L[2],L[1]])
        y2=(z-y-y1*(p-m))/((p-m)*(p-L[1][0]))
    A=y2
    B=y1-A*(L[0][0]+L[1][0])
    C=y-B*m-A*m*m
    if 2*t==A*A:return
    M=(2*s*s+4+2*A*B)/(2*t-A*A)-sum(k[0] for k in L)
    Y=A*M*M+B*M+C
    d=M*t-s*s
    if not d:return M,Y,None
    n=(2*M*M-s*t)/d
    v=M*n+s
    yy=Y/d
    u=v-yy*yy
    assert u*v==n**3+2
    return M,Y,(n,u,yy)

def branches():
    counts=[0]*3
    hits=[0]*3
    for q in range(1,41):
        for p in range(-60,61):
            if not p or gcd(p,q)>1:continue
            h=F(p,q)
            s,t=F(2),h*h
            P,Q=p**3,q**3
            A=h**3
            for i in range(3):
                L0=(h,A-4)
                L1=(-h,-A-4)
                L2=(-h,A+4)
                L=[L0,L1,L1] if i==0 else [L0,L2,L2] if i==1 else [L1,L1,L1]
                M,Y,res=opper(s,t,L)
                n,u,y=res
                D=P*P-44*P*Q+146*Q*Q
                E=13*P*P-94*P*Q+170*Q*Q
                if i==0:
                    assert n==F(48*q*(7*P-24*Q),13*p**4)
                    assert y==F(-239*P+864*Q,13*P)
                if i==1:
                    assert n==F(8*p*p*q**4*(P*P-3*P*Q-2*Q*Q),(P*P-4*P*Q+2*Q*Q)*(P*P-2*P*Q+2*Q*Q))
                if i==2:
                    assert n==F(-2*q*(D-E)*((4*Q-P)*D-(P+4*Q)*E),p**4*D*E)
                if n.denominator==1:
                    counts[i]+=1
                    if y.denominator==1 and u.denominator==1:
                        hits[i]+=1
                        print('integer',i,h,n,u,y)
    print('Integer n only / all three',counts,hits)

def divisors(n):
    assert n>0
    out=[1]
    p=2
    while p*p<=n:
        u=1
        base=out.copy()
        while n%p==0:
            u*=p
            n//=p
            out.extend(t*u for t in base)
        p+=1
    if n>1:out.extend(t*n for t in out.copy())
    return out


def fixed(h):
    p,q=abs(h.numerator),h.denominator
    C=4*q*q*abs(16*q**6-p**6)
    out=set()
    t=h*h
    trials=0
    parts=(4,q*q,abs(4*q**3-p**3),4*q**3+p**3)
    ds={1}
    for part in parts:
        ds={d*e for d in ds for e in divisors(part)}
    assert max(ds)==C
    for div in sorted(ds):
        for J in (div,-div):
            trials+=1
            M,rem=divmod(J+8*q**4,p*p)
            if rem:continue
            n,rem=divmod(M*M-4*q*q*p*p,J)
            if rem:continue
            m=F(M,2*q*q)
            d=m*t-4
            assert n*d==2*m*m-2*t
            v=m*n+2
            if v.denominator!=1:continue
            R=(2*m*2-t*t)/d
            u=(4*m**3-32-12*d+t**3)/(d*d)
            assert n*n-m*u==R and n**3+2==u*v
            if u.denominator!=1:continue
            D=int(v-u)
            if D<0 or D!=isqrt(D)**2:continue
            out.add((n,int(u),isqrt(D)))
    return trials,sorted(out)


def nzero():
    pp=points()
    print('oriented points', len(pp))
    for n,u,y in pp:
        if n==0:continue
        v=u+y*y
        K=2*(2*u+v-4)
        if K<0 or isqrt(K)**2!=K:continue
        h=abs(F(isqrt(K),n))
        if h:
            trials,out=fixed(h)
            assert (n,u,y) in out
            print('n-zero',h,trials,out)
        else:
            print('n-zero',h,'degenerate',n,u,y)
def fixed_pair(B,S,T,parts,n0,n1):
    ds={1}
    for part in parts:
        pool=divisors(abs(part))
        ds={x*y for x in ds for y in pool}
    assert max(ds)==abs(2*B*S*(2*B**3*S**3-T**3))
    outs=set()
    for pos in ds:
        for den in (pos,-pos):
            J,rem=divmod(den+2*B*B*S*S,T)
            if rem:continue
            n,rem=divmod(J*J-2*B*S*T,den)
            if rem:continue
            m=F(J,2*B*B)
            s=F(S,B)
            t=F(T,B*B)
            d=m*t-s*s
            assert n*d==2*m*m-s*t
            v=m*n+s
            if v.denominator!=1:continue
            u=(4*m**3-4*s**3-6*d*s+t**3)/(d*d)
            assert n**3+2==u*v
            if u.denominator!=1:continue
            D=int(v-u)
            if D<0 or D!=isqrt(D)**2:continue
            outs.add((n,int(u),isqrt(D)))
    print('fixed pair',B,S,T,2*len(ds),sorted(outs))
    assert len(outs)==2 and {n0,n1}=={x[0] for x in outs}

def cross():
    pp=points()
    count=0
    mixed=[]
    tries=0
    sq=0
    out=[]
    for i,(n,u,y) in enumerate(pp):
        v=u+y*y
        if not n:continue
        for N,U,Y in pp[i+1:]:
            V=U+Y*Y
            if not N or n==N:continue
            count+=1
            B=2*((n-N)**2*(n+N)-(u-U)*(v-V))
            if B<0 or isqrt(B)**2!=B:continue
            sq+=1
            a=u*N*N-U*n*n
            b=-4*(N*N-n*n)
            c=2*(v*N*N-V*n*n)
            if a:
                disc=b*b-4*a*c
                assert disc==4*n*n*N*N*B
                ss={F(-b+sg*isqrt(disc),2*a) for sg in (-1,1)}
            elif b:ss={F(-c,b)}
            else:continue
            for s in ss:
                m,mp=(v-s)/n,(V-s)/N
                t=(u*s*s-4*s+2*v)/(n*n)
                assert t==(U*s*s-4*s+2*V)/(N*N)
                d=m*t-s*s
                dp=mp*t-s*s
                if not d*dp:continue
                from math import lcm
                B=lcm(s.denominator,m.denominator,mp.denominator)
                S0,T=int(s*B),int(t*B*B)
                assert t*B*B==T
                K=2*B**3*S0**3-T**3
                d1,d2=int(d*B**3),int(dp*B**3)
                g=gcd(d1,d2)
                a=[2*B*S0, g,d1//g,d2//g,K*g//(d1*d2)]
                assert a[0]*a[1]*a[2]*a[3]*a[4]==2*B*S0*K
                fixed_pair(B,S0,T,a,n,N)
                H=lambda z:2*t*z**4-(2*s*s+4)*z**3+t*(6*s-s**3)*z+(s*s-2)*s**3-t**3
                Y0=d*y
                Y1=dp*Y
                assert H(m)==Y0**2 and H(mp)==Y1**2
                if Y0 and Y1 and m!=mp:
                    for M,Mp,F0,F1 in [(m,mp,Y0,Y1),(mp,m,Y1,Y0)]:
                        for sgn in (-1,1):
                            tries+=1
                            result=opper(s,t,[(M,F0),(M,F0),(Mp,sgn*F1)])
                            if result and result[-1]:
                                n2,u2,y2=result[-1]
                                if all(a.denominator==1 for a in (n2,u2,y2)):
                                    mixed.append((n,N,s,t,n2,u2,y2))
                        h=Mp-M
                        a1=8*t*M**3-3*(2*s*s+4)*M*M+t*(6*s-s**3)
                        a2=12*t*M*M-3*(2*s*s+4)*M
                        Z=a1/(2*F0)
                        W=(a2-Z*Z)/(2*F0)
                        if abs(F0+h*Z+h*h*W)==abs(F1):
                            print('Triple',n,u,v,N,U,V,s,t,M,Mp)
                            out.append((M,Mp))
    print('cross',count,sq,len(out),'mixed',tries, mixed)

if __name__=='__main__':
    branches()
    nzero()
    cross()
