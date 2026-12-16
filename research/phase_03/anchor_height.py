"""An exact bound for both numerator and denominator of any anchored rational h."""
import argparse
from math import gcd
from functools import reduce
from flint import fmpz_mpoly_ctx, nmod_poly


def bound_for(seed):
    x0,y0,z0=seed
    assert y0 and x0**3+y0*y0*z0+z0*z0==2
    ctx=fmpz_mpoly_ctx.get(('u','r','h'))
    u,r,h=ctx.gens()
    b=4*(2-h**3)
    aa=h**4+16*h
    def factor(v):
        return v**3+3*h*h*v*v+(3*h**4-24*h)*v+h**6-40*h**3-32
    f,s=factor(u),factor(r)
    g=-factor(-u)
    ell=r*r-aa-b*x0
    v=u*u-aa
    p=-s**3*g+3*s*s*ell*v*v-3*s*ell**2*v*f+ell**3*f*f-z0**2*b**3*s*f
    assert f*g==v**3-2*b**3
    assert f*p==2*b**3*s**3-(s*v-ell*f)**3-z0**2*b**3*s*f*f
    disc=p.discriminant(0)
    excluded=(h**3-2)**8*s**6*ell**6
    d,rem=divmod(disc,excluded)
    assert not rem and d*excluded==disc
    terms=d.terms()
    # Some flint versions expose an iterator.
    terms=list(terms)
    content=reduce(gcd,(int(a) for e,a in terms),0)
    rows=[(int(e[1]),int(e[2]),int(a)//content) for e,a in terms]
    n=max(i for i,j,a in rows)
    norm=sum(abs(a) for i,j,a in rows)
    norm_deriv=sum(i*abs(a) for i,j,a in rows)
    for prime in (101,103,107,109):
        for point in range(1,prime):
            coeff=[0]*(n+1)
            for i,j,a in rows:
                coeff[i]=(coeff[i]+(a%prime)*pow(point,j,prime))%prime
            e=nmod_poly(coeff,prime)
            if e.degree()==n and e.gcd(e.derivative()).degree()==0:
                bound=norm**(n-1)*norm_deriv**n
                return n,norm,norm_deriv,prime,point,bound
    raise ArithmeticError('no nonzero resultant witness')


if __name__=='__main__':
    arg=argparse.ArgumentParser()
    arg.add_argument('point',nargs=3,type=int)
    a=arg.parse_args()
    n,l,dl,p,t,b=bound_for(a.point)
    print('degree',n,'norm',l,'derivative norm',dl,'nonzero specialization',p,t,
          'bit length of denominator/numerator bound',b.bit_length())
