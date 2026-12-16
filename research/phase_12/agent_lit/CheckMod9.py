"""Exhaustive coefficient checks in (Z/9Z)[t] for the tables in Mod9.md."""
class Poly(tuple):
    def __new__(cls, data):
        if isinstance(data,int):
            data = [data]
        data = [c % 9 for c in data]
        while data and not data[-1]:
            data.pop()
        return tuple.__new__(cls,data)
    def __add__(self, other):
        row=list(self)
        for i,y in enumerate(Poly(other)):
            if len(row)==i:
                row.append(0)
            row[i]+=y
        return Poly(row)
    __radd__=__add__
    def __neg__(self):
        return Poly(-x for x in self)
    def __sub__(self, other):
        return self+(-other)
    def __rsub__(self, other):
        return (-self)+other
    def __mul__(self, other):
        b=Poly(other)
        row=[0]*(len(self)+len(b))
        for i,x in enumerate(self):
            for j,y in enumerate(b):
                row[i+j]+=x*y
        return Poly(row)
    __rmul__=__mul__
    def __pow__(self,k):
        out=Poly(1)
        for i in range(k):
            out*=self
        return out
    def third(self):
        assert all(a%3==0 for a in self)
        return Poly(a//3 for a in self)
    def reduce(self):
        return Poly(a%3 for a in self)

def inv(x):
    return pow(x,-1,9)

t=Poly([0,1])
def check(a,U):
    f=(a**3-2)%9
    V=f*inv(U)%9
    h=3*a*a*inv(f)%9
    D0=(f*h*h*inv(4)-3*a)%9
    G0=(1+h*D0*inv(2))%9
    D=D0-f*t*t*inv(4)
    b=a+D
    u=U*(1+(h+t)*D*inv(2))
    v=V*(1+(h-t)*D*inv(2))
    R=U*((h+t)*inv(2)+t*inv(4*G0)+D0*D*inv(2*G0*f))
    S=V*((h-t)*inv(2)-t*inv(4*G0)+D0*D*inv(2*G0*f))
    assert u*v==b**3-2 and R*v+S*u==3*b**2
    assert not R.reduce() and not S.reduce()
    if a%3==0:
        c=1-t*t; ell=Poly(-1); m=t**3-t
        k={1:1,4:0,7:-1}[U]
        target=k*(1+t**6+t**12)-t**3+t**7+t**11
    else:
        c=t*t-1; ell=t; m=1-t*t
        k={1:0,4:-1,7:1}[U]
        target=k*(1+t**6+t**12)-t**3*(1+t**2+t**4+t**6)
    assert not (u*v-c**3).reduce()
    assert not (u+v-ell**3).reduce()
    assert not ((u-v)*u*v-m**3).reduce()
    x=m*R+u*ell
    y=m*S-v*ell
    result=((u+v)*m**3+(x+y)*(x*y-3*b*m*m)).third()
    assert result==target.reduce()
    if a%3==1 and U==1:
        def delta(H):
            X=R+u*H; Y=S-v*H
            return (u+v+(X+Y)*(X*Y-3*b)-(ell-m*H)**3).third()
        def order(g):
            return next(i for i,v in enumerate(g) if v)
        assert order(delta(t))==3
        for i in (-1,1):
            assert delta(i)==((ell-m*i)*(t-i)**6).reduce()
            assert order(delta(t+i*t*t))==2

for a in range(9):
    if a%3!=2:
        for U in (1,4,7):
            check(a,U)
print("18 cases verified over Z/9Z")
