"""Independent endpoint verification directly from Phi, without using ee.txt.
Python 3, standard library. Coefficient lists are in ascending order.
Print the certificate as JSON. This tiny finite-field interpolation is exact.
"""
import json
from math import prod

def add(*polys):
    return [sum(poly[i] for poly in polys if i < len(poly)) for i in range(max(map(len, polys)))]

def scale(a, s):
    return [s*t for t in a]

def mul(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c

def reduce_poly(a,p):
    a=[u%p for u in a]
    while a and a[-1]==0:
        a.pop()
    return a

def rem(a,b,p):
    a=reduce_poly(a,p)
    while len(a)>=len(b):
        d=len(a)-len(b)
        q=a[-1]*pow(b[-1],-1,p)%p
        for i,t in enumerate(b):
            a[d+i]-=q*t
        a=reduce_poly(a,p)
    return a

def resultant(a,b,p):
    """Res(a,b) from the Euclidean recursion over F_p."""
    a,b=reduce_poly(a,p),reduce_poly(b,p)
    if not a or not b:
        return 0
    n,m=len(a)-1,len(b)-1
    if m==0:
        return pow(b[0],n,p)
    if n<m:
        return (-1)**(m*n)*resultant(b,a,p)%p
    r=rem(a,b,p)
    return 0 if not r else ((-1)**(n*m)*pow(b[-1],n+1-len(r),p)*resultant(b,r,p))%p

def interp_weights(p,n):
    basis=[]
    for j in range(n):
        pol=[1]
        for i in range(n):
            if i!=j: pol=reduce_poly(mul(pol,[-i,1]),p)
        denominator=prod(j-i for i in range(n) if i!=j)%p
        basis.append(scale(pol,pow(denominator,-1,p)))
    return basis

def interpolate(basis,values,p):
    return [sum(poly[i]*y for poly,y in zip(basis,values))%p for i in range(len(basis))]

def disc_specialization(t,z,w,p):
    h=2+t  # h here denotes the BASE variable H
    f=[h*h-40*h-32,3*h*h-24*h,3*h*h,h*h]
    g=[(-1)**(i+1)*c for i,c in enumerate(f)]
    v=[-h-16,0,h]
    P=add(scale(g,(t*z)**3),scale(mul(v,v),12*h*(t*z)**2),
          scale(mul(v,f),48*h*t*z),scale(mul(f,f),64*h),scale(f,-64*w*t*t*z))
    assert len(P)==7 and P[-1]%p==64*pow(h,5,p)%p and P[-1]%p
    derivative=[i*a for i,a in enumerate(P) if i]
    return -resultant(P,derivative,p)*pow(P[-1],-1,p)%p

def verify(p,z):
    # P=(tau Z)^3 Phi. Its six-degree discriminant has degree <=50 in tau,
    # <=10 in W. Thus these interpolation node counts are sufficient.
    b_t,b_w=interp_weights(p,51),interp_weights(p,11)
    samples=[]
    for w in range(11):
        coefficients=interpolate(b_t,[disc_specialization(t,z,w,p) for t in range(51)],p)
        assert not any(coefficients[:16])
        scale_at_zero=pow(2,32+22,p)*pow(3,6,p)*pow(z,6,p)%p
        samples.append(coefficients[16]*pow(scale_at_zero,-1,p)%p)
    edge=reduce_poly(interpolate(b_w,samples,p),p)
    assert len(edge)==8
    a,b=edge,[i*t%p for i,t in enumerate(edge) if i]
    while b:
        a,b=b,rem(a,b,p)
    gcd=[c*pow(a[-1],-1,p)%p for c in a]
    assert gcd==[(-12)%p,12,1] and all((x*x+12*x-12)%p for x in range(p))
    return {"prime":p, "Z":z, "normalized_discriminant_tau16":edge,
            "monic_gcd":gcd,"infinity_multiplicity":8-(len(edge)-1)}
if __name__=="__main__":
    print(json.dumps([verify(53,7),verify(317,117)],indent=2))
