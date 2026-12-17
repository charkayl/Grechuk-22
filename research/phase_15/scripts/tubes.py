"""Exact identities, a large CRT example, and a finite collision check. No third-party packages."""
if not __debug__: raise SystemExit("Enable Python assertions")
from fractions import Fraction as F
from math import gcd, isqrt
from itertools import product
from collections import Counter
assert __debug__
def check_formulas():
    # Residual polynomials: a grid larger than the degree in each variable
    for h,C,J in product(range(7),repeat=3):
        B=C-h
        A=F(-4*h,3)
        b=F(8*h*(h-9*C),27)
        L=F(4*h,81)*(-h*h+162*h*C+351*C*C+108*J)
        M=4*b*b-(B*B+4*J)*b-8*h
        for t in range(5):
            k=A*t+b
            assert 4*k*k+(3*t*t-6*B*t-B*B-4*J)*k+4*h*(t**3-2)==L*t+M
        J=F(h*h-162*h*C-351*C*C,108)
        assert 4*b*b-(B*B+4*J)*b-8*h==h*(F(32,729)*(h-9*C)**3-8)
    print('residual and degeneracy identities passed')
def cbrt(n):
    x=1<<((n.bit_length()+2)//3)
    while True:
        y=(2*x+n//x//x)//3
        if y>=x:return x
        x=y
def crt(a,m,b,n):
    assert gcd(m,n)==1
    return (a+m*((b-a)*pow(m,-1,n)%n))%(m*n)
def lift(x,c,f,df):
    assert f(x)%c==0
    y=x-c*(f(x)//c*pow(df(x),-1,c)%c)
    assert f(y)%(c*c)==0
    return y%(c*c)
def distance(s):
    y=isqrt(s)
    return min(s-y*y,(y+1)**2-s)
def sharp():
    # lambda=1/180, delta=1/3500. X=H^3240 so Z=H^2144.
    for m in [1,16*81*5*7*11]:
        H=10**12
        X=H**3240
        assert m**3500<=X
        U=X*H**18
        b=(9529*H//10000)//(15*m)*(15*m)
        P=1+2*b**3
        r=(-pow(b,-1,P))%P
        assert (r**3-2)%P==0 and P%(30*m)==1
        K=3*P
        c=(P**3+4)//5
        assert 102*H**9<100*c<106*H**9 and K**3+108==135*c
        rho=lift(6*pow(K,-1,c)%c,c,lambda x:x**3+2,lambda x:3*x*x)
        t0=lift(2*rho%c,c,lambda x:2-x**3-K*(x+rho),lambda x:-3*x*x-K)
        t0=crt(crt(t0,c*c,-1,6*m),c*c*6*m,r,P)
        M=c*c*6*m*P
        t=-cbrt(127*X*K//100)
        t+=(t0-t)%M
        q=(2-t**3)//K
        assert q*K==2-t**3 and 122*X*K < -100*t**3 < 132*X*K
        n,u=q-t,c*c*q
        v=(n**3+2)//u
        assert X<n<=2*X and U<u<=2*U and u*v==n**3+2
        assert (n-2)%m==(u-1)%m==(v-10)%m==0
        y=(2*n-t-c**4)//(2*c)
        j=v-u-y*y
        Z=H**2144
        assert 2*c*y==2*n-t-c**4 and Z//100<=j<=100*Z
        assert 4*c*c*j==3*t*t-6*c**4*t-c**8+4*K
        assert distance(v-u)==j
        print('sharp m',m,'X bits',X.bit_length(),'floor(10^6 Delta/Z)',10**6*j//Z)
def false():
    for m in [1,512*3*5*7*11]:
        H=10**12
        X=H**720
        U=H**724
        a=995*H//1000//(2*m)*(2*m)+1
        b=155*H//1000//(2*m)*(2*m)
        while gcd(a,b)>1:b+=2*m
        c=a*a+2*b*b
        assert 102*H*H<100*c<106*H*H
        rho=lift(a*pow(b,-1,c)%c,c,lambda x:x*x+2,lambda x:2*x)
        r=-cbrt(258*U//100)
        r+=(crt(rho,c*c,-2,2*m)-r)%(2*m*c*c)
        u=(2*c**6-r**3)//2
        n=(u-r)//(c*c)
        v=(n**3+2)//u
        assert X<n<=2*X and U<u<=2*U and u*v==n**3+2
        assert (n-7)%m==(u-5)%m==(v-69)%m==0
        assert distance(v-u)>H**72
        print('false m',m,'X bits',X.bit_length(),'Delta bits',distance(v-u).bit_length())
def collisions(X=512,U=544):
    samples=[(n,u) for n in range(X+1,2*X+1) for u in range(U+1,2*U+1) if (n**3+2)%u==0]
    for Q in [16,32,64,128,256]:
        rows=Counter()
        for q in range(Q+1,2*Q+1):
            cells=Counter((n%q,u%q) for n,u in samples)
            for n,u in samples:
                rows[n,u]+=cells[n%q,u%q]-1
        print('sample size',len(samples),'Q',Q,'max row sum',max(rows.values()),'total',sum(rows.values()))
if __name__=='__main__':
    check_formulas()
    sharp()
    false()
    collisions()
