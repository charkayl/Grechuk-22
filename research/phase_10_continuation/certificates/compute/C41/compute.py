from fractions import Fraction as F
from math import isqrt
G=(F(-1),F(-1))
T=(F(0),F(0))
def add(P,Q):
    if P is None: return Q
    if Q is None: return P
    x,y=P; u,v=Q
    if x==u and y==-v: return None
    s=(3*x*x-2)/(2*y) if P==Q else (v-y)/(u-x)
    z=s*s-x-u
    return z,s*(x-z)-y
def triple(P): return add(add(P,P),P)
def family(P):
    U,V=P
    r=V/U; z0=-U; H=2*z0+r*r
    B=-2*r*z0/H
    A=-(B*B+2*r*B+z0)/H
    M=-A*(A+1); L=-(2*A*B+2*A*r+B)
    d=-L/M
    z=z0+B*d+A*d*d
    return -z,-A/(M*M)
def valuation(n,p):
    if not n: return None
    a=abs(n.numerator); b=n.denominator; v=0
    while a%p==0: a//=p; v+=1
    while b%p==0: b//=p; v-=1
    return v
def primes(N):
    return [p for p in range(5,N+1) if all(p%d for d in range(2,isqrt(p)+1)) and p%3==1 and pow(2,(p-1)//3,p)!=1]
def main():
    ps=primes(1000)
    print('p eligible <=1000',ps,flush=True)
    P=None
    for n in range(1,251):
        P=add(P,G)
        for tag,Q in [('G',P),('G+T',add(P,T))]:
            R=triple(Q)
            if R is None or Q is None: print('exception',n,tag); continue
            if n<=12:
                z,ratio=family(Q)
                U=R[0]
                print('n',n,tag,'minus_z/U3',z/U,'minus_A/M2',ratio,
                      'equal',z==U,'ratio_equal',z/U==ratio,flush=True)
                hits=[(p,valuation(z,p)) for p in ps if valuation(z,p)%3!=0]
                print('first obstruction primes',hits[:5],flush=True)
            else:
                z=R[0]
            v=valuation(z,13)
            if v%3==0:
                print('PASS13',n,tag,'valuation',v,flush=True)
    print('done',flush=True)
if __name__=='__main__': main()
