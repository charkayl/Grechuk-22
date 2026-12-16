from compute import *
def cube(n):
    sign=-1 if n<0 else 1
    n=abs(n);lo=0;hi=1<<((n.bit_length()+2)//3)
    while lo<hi:
        m=(lo+hi+1)//2
        if m**3<=n:lo=m
        else:hi=m-1
    return sign*lo if lo**3==n else None
P=None
for n in range(1,13):
    P=add(P,G)
    for tag,Q in [('G',P),('G+T',add(P,T))]:
        z,c=family(Q);u=triple(Q)[0]
        q=4*c/u
        ok=cube(q.numerator) is not None and cube(q.denominator) is not None
        hits=[(p,valuation(z,p)) for p in primes(1000) if valuation(z,p)%3]
        print(n,tag,'z_equals_U3',z==u,'4ratio/U3_cube',ok,'first_primes',hits[:3])
