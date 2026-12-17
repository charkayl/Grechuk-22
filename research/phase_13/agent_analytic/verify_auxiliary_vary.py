from fractions import Fraction as F
from math import gcd
def Epoints(B):
    """First B positive multiples of (-1,1) on y^2=x^3-2x."""
    x,y=F(-1),F(1)
    for i in range(1,B+1):
        yield x,y/x
        if i==1:l=(3*x*x-2)/(2*y)
        else:l=(y-1)/(x+1)
        xx=l*l-x+1
        yy=l*(x-xx)-y
        x,y=xx,yy
        assert y*y==x**3-2*x
def check_fourth(s,p,q,i,A,B):
    r=s*s/(s*s-2)
    w=2*F(p,q)**3
    X=F(A,B)
    if i==1:Z=w-X+(2*r*w-1)*(X*X-1)/2
    elif i==2:Z=-w-1+2*r*w*(X+1)+w*(2*r*(2*r-3)*w-3*(2*r-1))*(X+1)**2/(2*(w+1))
    else:Z=w*X-1-(2*r-1)*w*(X*X-1)/2
    assert Z*Z==r*w*w*X**4-(2*r-1)*w*X**3+(2*r-3)*w*X+1-(r-1)*w*w
def check(rho,s,p,q,i,A,B):
    k=F(p,q)
    X=F(A,B)
    w=2*k**3
    r=s*s/(s*s-2)
    n=2*k*k*(X*X-1)/(w*X-1)
    assert n.denominator==1
    if i==1:Z=w-X+(2*r*w-1)*(X*X-1)/2
    elif i==2:Z=-w-1+2*r*w*(X+1)+w*(2*r*(2*r-3)*w-3*(2*r-1))*(X+1)**2/(2*(w+1))
    else:Z=w*X-1-(2*r-1)*w*(X*X-1)/2
    assert Z*Z==r*w*w*X**4-(2*r-1)*w*X**3+(2*r-3)*w*X+1-(r-1)*w*w
    y=rho*Z/(w*X-1)
    v=s*(1+k*n*X)
    u=v-y*y
    assert u*v==n**3+2
    if y.denominator==u.denominator==1:print('hit',s,p,q,i,n,u,y)
def run(H,J):
    for s,rho in Epoints(J):
        R=s.numerator**2
        S=R-2*s.denominator**2
        cs=[0,0,0]
        for q in range(1,H+1):
            Q=q**3
            for p in range(-H,H+1):
                if not p or gcd(p,q)>1:continue
                P=2*p**3
                D=4*R*(R-S)*P*P-4*R*S*P*Q+S*S*Q*Q
                E=4*R*R-8*R*S+S*S
                a=2*R*(2*R-3*S)*P-3*S*(2*R-S)*Q
                b=2*S*S*(P+Q)
                c=P*(R*b*b-S*a*a)
                f=(2*R-S)*Q*b*b+4*P*a*(R*b+S*a)
                for i,(A,B) in enumerate([(P*E+4*S*(2*R-S)*(P-Q),P*E),(D+4*(P-Q)*S*S*Q,D),(3*c+f,c)]):
                    num=2*p*p*q*(A*A-B*B)
                    den=B*(P*A-Q*B)
                    if not den:continue
                    if p==1 and q==1:
                        check_fourth(s,p,q,i,A,B)
                    if num%den: continue
                    cs[i]+=1
                    check(rho,s,p,q,i,A,B)
        print(s,cs,flush=True)
if __name__=='__main__':run(120,10)
