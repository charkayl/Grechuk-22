from fractions import Fraction as F
from pathlib import Path

def ec_add(P,Q,a,b):
    if P is None: return Q
    if Q is None: return P
    x,y=P; X,Y=Q
    if x==X and y==-Y: return None
    if P==Q:
        if y==0: return None
        m=(3*x*x+a)/(2*y)
    else: m=(Y-y)/(X-x)
    z=m*m-x-X
    return z,m*(x-z)-y

def ec_mul(P,n,a,b):
    if n<0: return ec_mul((P[0],-P[1]),-n,a,b)
    R=None
    while n:
        if n&1: R=ec_add(R,P,a,b)
        P=ec_add(P,P,a,b); n//=2
    return R

def step_x(P,n):
    x,y,z=P; A=-z; B=-z*y
    Q=ec_mul((A,B),n,x**3-2,0)
    if Q is None: return None
    A,B=Q
    if A==0: return None
    return (x,B/A,-A)

def step_zprime(P,n):
    x,y,z=P; t=-z-y*y
    A=-t*x; B=t*t*y
    Q=ec_mul((A,B),n,0,t**3*(2-t*t))
    if Q is None or t==0: return None
    A,B=Q
    x2=-A/t; y2=B/(t*t)
    return (x2,y2,-y2*y2-t)

def valid(P):
    x,y,z=P
    return z*z+y*y*z+x**3==2

def vp11(q):
    def v(n):
        n=abs(int(n))
        if n==0: return 'infinity'
        e=0
        while n%11==0: e+=1; n//=11
        return e
    return v(q.numerator)-v(q.denominator)

def vals(P):
    x,y,z=P
    return tuple(vp11(a) for a in (x,y,z,-z-y*y))

p0=tuple(map(F,(-7,8,-69)))
p1=step_x(p0,3)
p2=step_zprime(p1,3)
assert valid(p0) and valid(p1) and valid(p2)
lines=[
 'Exact word: (-7,8,-69) --[3] on x--> P1 --[3] on zprime--> P2',
 'P0 = '+repr(p0),
 'P1 = '+repr(p1),
 'P2 = '+repr(p2),
 'v11 (x,y,z,zprime) P0 = '+repr(vals(p0)),
 'v11 (x,y,z,zprime) P1 = '+repr(vals(p1)),
 'v11 (x,y,z,zprime) P2 = '+repr(vals(p2)),
 'surface equation exact checks: '+repr((valid(p0),valid(p1),valid(p2)))]
Path('two_hop_exact.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))

