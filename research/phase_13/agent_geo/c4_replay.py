"""Small characteristic certificate for the finite minimal discriminant test."""
from collections import Counter
p=13
class R(tuple):
    def __new__(cls,a):
        if type(a)==int:a=[a]
        xs=[v%p for v in a]
        while xs and xs[-1]==0:xs.pop()
        return tuple.__new__(cls,xs)
    def __add__(self,o):
        a=R(o);l=[0]*max(len(self),len(a))
        for f in (self,a):
            for i,v in enumerate(f):l[i]+=v
        return R(l)
    __radd__=__add__
    def __neg__(self):return R(-i for i in self)
    def __sub__(self,o):return self+-R(o)
    def __rsub__(self,o):return -self+o
    def __mul__(self,o):
        o=R(o);l=[0]*(len(self)+len(o))
        for i,v in enumerate(self):
            for j,w in enumerate(o):l[i+j]+=v*w
        return R(l)
    __rmul__=__mul__
    def __pow__(self,e):
        t=R(1)
        for _ in range(e):t=t*self
        return t
    def diff(self):return R(i*v for i,v in enumerate(self) if i>0)
    def rem(self,b):
        a=self
        while len(a)>=len(b):a=a-R([0]*(len(a)-len(b))+[a[-1]*inv(b[-1])])*b
        return a
def inv(a):return pow(a,-1,p)
def gcd(a,b):
    while b:a,b=b,a.rem(b)
    return a
def forms(a,U):
    t=R([0,1]);f=(a**3-2)%p;V=f*inv(U)%p;h=3*a*a*inv(f)%p
    D0=(f*h*h*inv(4)-3*a)%p;G0=(1+h*D0*inv(2))%p
    D=D0-f*inv(4)*t*t;b=a+D
    u=U*(1+(h+t)*D*inv(2));v=V*(1+(h-t)*D*inv(2))
    r=U*((h+t)*inv(2)+t*inv(4*G0)+D0*D*inv(2*G0*f))
    s=V*((h-t)*inv(2)-t*inv(4*G0)+D0*D*inv(2*G0*f))
    assert u*v==b**3-2 and r*v+s*u==3*b*b
    w3=-(u-v)*u*v
    w2=-(r+s)*u*v+(u-v)*(s*u-r*v)
    w1=(r+s)*(s*u-r*v)+(u-v)*(r*s-3*b)
    w0=u+v+(r+s)*(r*s-3*b)
    c4=16*(w2*w2-3*w1*w3)
    assert c4==144*b*(b**3*u*v+2*(u-v)**2)
    disc=w2**2*w1**2-4*w3*w1**3-4*w2**3*w0-27*w3**2*w0**2+18*w3*w2*w1*w0
    assert len(c4)==15 and len(disc)==25
    return c4,disc,w3
if __name__=="__main__":
    results=Counter()
    for a in range(13):
        for U in range(1,13):
            g,d,w=forms(a,U)
            f=g;s=[]
            for i in range(3):
                f=f.diff();g=gcd(g,f);s.append(len(g)-1)
            results[tuple(s)]+=1
            if len(g)>1:print("fourfold",a,U,g)
    print(results)
