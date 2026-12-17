"""Direct local check for the triple distribution.  No symbolic packages needed."""
from collections import Counter
from itertools import product
from math import gcd


def norm(a,b,c):
    return a**3+2*b**3+4*c**3-6*a*b*c


def verify(m):
    residues = range(m)
    counts = Counter()
    primitive = 0
    units = 0
    for a,b,c in product(residues,repeat=3):
        u = norm(a,b,c)%m
        if gcd(u,m)==1:
            units += 1
        # (a+b*theta+c*theta^2)*(x+y*theta+z*theta^2) = n+theta.
        rows = (b,a,2*c),(c,b,a)
        for k in range(3):
            i,j=(k+1)%3,(k+2)%3
            det = (rows[0][i]*rows[1][j]-rows[0][j]*rows[1][i])%m
            if gcd(det,m)==1:
                break
        else:
            continue
        primitive += 1
        inv = pow(det,-1,m)
        for t in residues:
            coeffs = [0,0,0]
            coeffs[k]=t
            x,y=1-rows[0][k]*t,-rows[1][k]*t
            coeffs[i]=(x*rows[1][j]-y*rows[0][j])*inv%m
            coeffs[j]=(y*rows[0][i]-x*rows[1][i])*inv%m
            h,l,w=coeffs
            n=(a*h+2*c*l+2*b*w)%m
            v=norm(h,l,w)%m
            assert (u*v-n**3-2)%m==0
            counts[n,u,v]+=1
    wanted={(n,u,v) for n,u,v in product(residues,repeat=3) if (u*v-n**3-2)%m==0
            and gcd(u,v,m,6)==1}
    expected=units//sum(gcd(x,m)==1 for x in residues)
    assert set(counts)==wanted
    assert set(counts.values())=={expected}
    assert primitive*m==len(wanted)*expected
    print(m,primitive,len(wanted),expected)


if __name__ == '__main__':
    print('modulus primitive_alphas triples common_multiplicity')
    for modulus in (2,3,4,8,9,16,27,32,5,7,11,13,25,31,49):
        verify(modulus)
