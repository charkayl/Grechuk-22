#!/usr/bin/env python3
"""Exact sparse coefficient equations for Grechuk 22 polynomial/Laurent maps."""
from fractions import Fraction as Q
from itertools import product
import json
import math
import platform
import sys

# Polynomials in t are ascending lists of Fractions. Generic coefficient equations
# use sparse monomials: a sorted tuple of variable names, with repetitions allowed.
def trim(p):
    p=list(map(Q,p))
    while p and p[-1]==0: p.pop()
    return p
def add(a,b):
    n=max(len(a),len(b)); return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)])
def scale(a,c): return trim([Q(c)*x for x in a])
def mul(a,b):
    if not a or not b:return []
    o=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):o[i+j]+=x*y
    return trim(o)
def divmodp(a,b):
    a=trim(a); b=trim(b)
    if not b: raise ZeroDivisionError
    q=[Q(0)]*max(0,(len(a)-len(b)+1))
    while len(a)>=len(b) and a:
        k=len(a)-len(b); c=a[-1]/b[-1]; q[k]=c
        for i,v in enumerate(b):a[k+i]-=c*v
        a=trim(a)
    return trim(q),a
def powp(a,n):
    r=[Q(1)]
    for _ in range(n):r=mul(r,a)
    return r
def rat_sqrt(x):
    if x<0:return None
    a,b=math.isqrt(x.numerator),math.isqrt(x.denominator)
    return Q(a,b) if a*a==x.numerator and b*b==x.denominator else None
def square_root(p):
    """Return rational polynomial square root or None; exact and zero-safe."""
    p=trim(p)
    if not p:return []
    v=next(i for i,c in enumerate(p) if c)
    if v%2:return None
    p=p[v:]; c=rat_sqrt(p[0])
    if c is None:return None
    # choose either root; recursively solve coefficient n in q^2.
    q=[c]
    for n in range(1,(len(p)-1)//2+1):
        coeff=p[n] if n<len(p) else Q(0)
        for i in range(1,n): coeff-=q[i]*q[n-i]
        q.append(coeff/(2*c))
    q=trim(q)
    return [Q(0)]*(v//2)+q if mul(q,q)==p else None

def merge(dst, mono, c):
    dst[mono]=dst.get(mono,0)+c
    if not dst[mono]:del dst[mono]
def product_series(a,b):
    out={}
    for i,ai in a.items():
        for j,bj in b.items():
            for ma,ca in ai.items():
                for mb,cb in bj.items():merge(out.setdefault(i+j,{}),tuple(sorted(ma+mb)),ca*cb)
    return out
def cube_series(a):return product_series(product_series(a,a),a)
def equations(bounds):
    # bounds maps coordinate x/y/z to inclusive exponent interval.
    X={i:{(f"x_{i}",):1} for i in range(bounds['x'][0],bounds['x'][1]+1)}
    Y={i:{(f"y_{i}",):1} for i in range(bounds['y'][0],bounds['y'][1]+1)}
    Z={i:{(f"z_{i}",):1} for i in range(bounds['z'][0],bounds['z'][1]+1)}
    out=cube_series(X)
    for k,terms in product_series(product_series(Y,Y),Z).items():
        for m,c in terms.items():merge(out.setdefault(k,{}),m,c)
    for k,terms in product_series(Z,Z).items():
        for m,c in terms.items():merge(out.setdefault(k,{}),m,c)
    merge(out.setdefault(0,{}),(),-2)
    lo=min(out);hi=max(out)
    return {str(k):[[list(m),c] for m,c in sorted(out.get(k,{}).items())] for k in range(lo,hi+1)}

def nine_cases():
    degrees=[(6,b,9) for b in range(1,5)]+[(7,6,9),(7,9,3),(8,9,6)]
    return {f"degree9_{i+1}":{'degrees':list(d),'bounds':{v:[0,d[j]] for j,v in enumerate('xyz')},'equations':equations({v:(0,d[j]) for j,v in enumerate('xyz')})} for i,d in enumerate(degrees)}
def twelve_cases():
    orders=[(4,2,6),(4,3,6),(5,6,3),(6,6,6)]
    return {f"degree12_{i+1}":{'pole_orders':list(d),'bounds':{v:[-d[j],d[j]] for j,v in enumerate('xyz')},'equations':equations({v:(-d[j],d[j]) for j,v in enumerate('xyz')}),'descent':'x_-i=conj(x_i), y_-i=conj(y_i), z_-i=conj(z_i); x_0,y_0,z_0 in Q; F_-i=conj(F_i)'} for i,d in enumerate(orders)}

def verify_laurent_reflection(cases=None):
    """Check coefficient equations reflect under exponent negation/conjugation."""
    cases=cases or twelve_cases()
    for name,case in cases.items():
        eq=case['equations']
        for k,terms in eq.items():
            reflected=[]
            for monomial,coeff in terms:
                rm=sorted(v.rsplit('_',1)[0]+'_'+str(-int(v.rsplit('_',1)[1])) for v in monomial)
                reflected.append([rm,coeff])
            if sorted(reflected)!=sorted(eq[str(-int(k))]):
                raise AssertionError(f'Laurent descent mismatch: {name}, exponent {k}')
    return True
def template(b=Q(1),c=Q(0),lam=Q(-1)):
    b,c,lam=map(Q,(b,c,lam)); den=b**3-2*c**3
    if not den:raise ValueError('b^3-2c^3 must be nonzero')
    # r=(b²t-ct²+4bc²)/den
    r=trim([4*b*c*c/den,b*b/den,-c/den])
    P=trim([-2*b**3-4*c**3,-6*b*c,0,1])
    # Verify P | (2-r^3), exact remainder.
    quotient,remainder=divmodp(add([Q(2)],scale(powp(r,3),-1)),P)
    if remainder:raise ArithmeticError('P does not divide 2-r^3')
    return P,r,quotient
def y2_poly(b,c,lam,q):
    P,r,quotient=template(b,c,lam); q=trim(q); lam=Q(lam)
    # (2-r^3)/(lam P) - (3r²q+3rPq²+P²q³)/lam - lam P
    first=scale(quotient,1/lam)
    middle=add(add(scale(mul(powp(r,2),q),3),scale(mul(mul(r,P),powp(q,2)),3)),mul(powp(P,2),powp(q,3)))
    return add(add(first,scale(middle,-1/lam)),scale(P,-lam))

def verify_example():
    P,r,_=template(1,0,-1)
    assert P==[-2,0,0,1] and r==[0,1]
    Y2=y2_poly(1,0,-1,[0,0,0,0,1])
    # At alpha=0, Y2's required residue is 13*theta/2; more importantly
    # the full original identity follows from y²=Y2 and x=r+Pq,z=lambda P.
    q=[0,0,0,0,1]; x=add(r,mul(P,q)); z=scale(P,-1)
    assert add(add(powp(x,3),mul(Y2,z)),add(powp(z,2),[Q(-2)]))==[]
    assert square_root([Q(1),0,0,0,1]) is None
    assert square_root([Q(1),2,1])==[Q(1),Q(1)]
    verify_laurent_reflection()
    return {'example':'b=1,c=0,lambda=-1,q=t^4','P':[str(v) for v in P],'r':[str(v) for v in r],'Y2_coefficients':[str(x) for x in Y2], 'original_identity':'verified exactly'}

def main():
    if len(sys.argv)>1 and sys.argv[1]=='--selftest':
        print(json.dumps(verify_example(),indent=2)); return 0
    payload={'schema':'grechuk22-sparse-coefficient-equations-v1','equation':'x^3+y^2*z+z^2-2=0','variables':'x_i,y_i,z_i','nine_degree_cases':nine_cases(),'twelve_degree_laurent_cases':twelve_cases(),'template_7_9_3':{'P':'t^3-6bc t-2b^3-4c^3','r':'(b^2 t-c t^2+4bc^2)/(b^3-2c^3)','z':'lambda P','x':'r+P q, deg(q)=4','Y2':'(2-r^3)/(lambda P)-(3r^2q+3rPq^2+P^2q^3)/lambda-lambda P','square_test':'square_root() uses exact Q coefficients; verify Y2 by recomputing original equation'},'metadata':{'python':platform.python_version(),'generator':'grechuk22_v.py','sparse_term_encoding':'[monomial-variable-name-array, integer coefficient]','equation_index':'exponent string; empty monomial denotes constant'}}
    with open('equations.json','w',encoding='utf-8') as f:json.dump(payload,f,separators=(',',':'),ensure_ascii=False)
    print('wrote equations.json: 8 degree-9 families, 4 degree-12 Laurent families; no search performed')
    print(json.dumps(verify_example(),indent=2)); return 0
if __name__=='__main__':sys.exit(main())






