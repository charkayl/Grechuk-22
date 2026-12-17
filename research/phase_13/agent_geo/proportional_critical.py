from flint import fmpq_poly
q=fmpq_poly([0,1])
class R:
    def __init__(self,n,d=1):
        self.n=fmpq_poly(n);self.d=fmpq_poly([d]) if isinstance(d,int) else fmpq_poly(d)
        g=self.n.gcd(self.d);self.n//=g;self.d//=g
    def __add__(x,y):
        if not isinstance(y,R):y=R([y])
        return R(x.n*y.d+y.n*x.d,x.d*y.d)
    __radd__=__add__
    def __neg__(x):return R(-x.n,x.d)
    def __sub__(x,y):return x+-y if isinstance(y,R) else x+(-y)
    def __mul__(x,y):
        if not isinstance(y,R):y=R([y])
        return R(x.n*y.n,x.d*y.d)
    __rmul__=__mul__
    def __truediv__(x,y):
        if not isinstance(y,R):y=R([y])
        return R(x.n*y.d,x.d*y.n)
    def __pow__(x,k):return R(x.n**k,x.d**k)
    def fact(x):return x.n.factor(),x.d.factor()
a=R(q**3+4,3*q*q)
s=R(9*q**4,4*(q**3-2))
L=-4*(a**3-2)
M=27*a**4-72*a
N=108*a*a
prod=(3*L*s*s+2*M*s+N)/(L*s*s)
print(prod.fact())
