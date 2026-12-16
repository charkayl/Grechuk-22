from fractions import Fraction as F
from math import isqrt

def add(p, q, a=0):
    if p is None:
        return q
    if q is None:
        return p
    x, y = map(F, p)
    u, v = map(F, q)
    if x == u and y == -v:
        return None
    m = (3*x*x+a)/(2*y) if x == u else (v-y)/(u-x)
    t = m*m-x-u
    return t, m*(x-t)-y

def mul(n, p, a=0):
    q = None
    while n:
        if n % 2:
            q = add(q, p, a)
        n //= 2
        if n:
            p = add(p, p, a)
    return q

def sqrt(n):
    if n >= 0:
        r = isqrt(n)
        if r*r == n:
            return r
    return None

def surf(p):
    x,y,z = p
    return z*z+y*y*z+x*x*x == 2

def integral(p):
    return all(F(c).denominator == 1 for c in p)

def y_curve(p):
    x,y,z = p
    return -x, z+F(y*y,2)
    
def from_y(q,y):
    X,Y = q
    return -X,y,Y-F(y*y,2)

def t_curve(p):
    x,y,t = p
    return -t*x,t*t*y
    
def from_t(q,t):
    X,Y = q
    return -X/t,Y/(t*t),t

def points(bound):
    for x in range(-bound,bound+1):
        product=x*x*x-2
        for a in range(1,isqrt(abs(product))+1):
            if product % a:
                continue
            b=product//a
            for sign in (1,-1):
                u,v=a*sign,b*sign
                y=sqrt(u+v)
                if y is not None:
                    yield x,y,-u
                    if u!=v:
                        yield x,y,-v

def check():
    p=(1,0,-1)
    assert surf(p) and mul(3,(1,0),-1)==(1,0)
    p=(-2,3,1)
    assert surf(p)
    assert from_t(mul(2,t_curve(p)),1)==(0,1,1)
    assert mul(6,t_curve(p)) is None

def search():
    found=False
    for p in points(500):
        x,y,t=p
        for ec,decode in ((y_curve(p),lambda q:from_y(q,y)),
                          (t_curve(p),lambda q:from_t(q,t))):
            for n in (2,3,5):
                r=mul(n,ec)
                if r is None:
                    continue
                q=decode(r)
                if not integral(q):
                    continue
                assert surf(q)
                if x!=q[0]:
                    torsion=any(mul(k,ec) is None for k in range(1,13))
                    print(p, n, tuple(map(int,q)), 'torsion' if torsion else 'non-torsion', flush=True)
                    if not torsion and abs(x)>=abs(q[0]):
                        found=True
                        return found
    return found

if __name__=='__main__':
    check()
    print('exact checks passed')
    print('non-torsion strict counterexample found:', search())
