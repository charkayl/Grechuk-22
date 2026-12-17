"""Exact checks of selected constants in XIII.15–17."""
from fractions import Fraction as F
from pathlib import Path
import csv,math
for n,d,l,g in [(3,2,F(4,3),F(1,12)),(4,8,F(5,4),F(1,20)),(3,5,F(6,5),F(3,20)),(4,15,F(29,24),F(3,40))]:
    M=n*math.comb(d+n-1,n-1)-(n-2)*(math.comb(d-4+n-1,n-1) if d>=4 else 0)
    wt=sorted(l*j+c for j in range(50) for c in (0,2*n) for _ in range(math.comb(j+n-2,n-2)))
    assert wt[M-1]<l*50 and sum(wt[:M])>M*(d+2*n-4) and (n-1)*l+n*g==n-g
    print('n d M W cutoff tau',n,d,M,sum(wt[:M]),M*(d+2*n-4),g/n)
a,b=F(-1),F(1)
for j in range(2,45):
    m=3*a*a/(2*b) if j==2 else (b-1)/(a+1)
    c=m*m-a+1
    a,b=c,m*(a-c)-b
    assert b*b==a**3+2
    if j in [34,44]:
        y=3 if j==34 else 7
        def mod(t):return t.numerator*pow(t.denominator,-1,y**4)%y**4
        u,v=mod(-a),mod(2*b)
        x=u if 2*u<y**4 else u-y**4
        assert v*v+4*x**3==8+y**4
        print('multiple x y w',j,x,y,v)
for h in range(-4,5):
    for k in range(1,5):
        for a in range(-5,6):
            A,B,C,D=4*k*k,h*h,-2*a*h,a*a-8*k*k
            disc=B*B*C*C-4*A*C**3-4*B**3*D-27*A*A*D*D+18*A*B*C*D
            assert disc==16*k*k*(2*h**6-a**3*h**3+72*a*h**3*k*k-27*k*k*D**2)
pth=Path(__file__).resolve().parents[1]/'checks/T80/T160_witness.csv'
for row in list(csv.reader(pth.open()))[1:]:
    x,p,u,v=map(int,row)
    if p%24==13 and all(p%i for i in range(2,math.isqrt(p)+1)):
        assert (u-v)**2+4*x**3==p**4+8
        print('witness x p abs_w',x,p,abs(v-u))
