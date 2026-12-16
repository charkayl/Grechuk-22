INPUT=["-0.5474703569268828","-0.5542702208392346","1.5793520479994738","-2.314733582814482","-0.19027190852104658","0.323709181988491","1.2747920630485836","-2.1162744791322137","0.7745137035417934","0.15604149536611622","1.3081550365226173","-0.8922414034726224","1.4108496527548093","-4.6632106829411235","7.190372706429669","-4.418514478321839","-0.7192220230874722","-2.9691859179656643","9.744089216800429","-7.138463028960414","-1.448765814197399","-0.24769355704327373","3.824376189145751"]
import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[k]="1"
import sys,mpmath as m,sympy as S
from sympy.polys.matrices import DomainMatrix
print(sys.version,m.__version__,S.__version__)
m.mp.dps=70
z=list(map(m.mpf,INPUT))
def cv(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b): c[i+j]+=u*v
    return c
def calc(z):
    x=[0]+list(z[:7])+[-1]; y=[1]+list(z[7:12]); h=[-3]+list(z[12:])+[-2]
    xx=cv(x,x); yy=cv(y,y); yyy=cv(yy,y)
    xxx=cv(xx,x); yyyy=cv(yyy,y); hh=cv(h,h)
    f=[4*xxx[i]-(yyyy[i] if i<len(yyyy) else 0)+hh[i] for i in range(1,24)]
    gs=[[12*v for v in xx],[-4*v for v in yyy],[2*v for v in h]]
    J=m.matrix(23,23); col=0
    for g,inds in zip(gs,(range(1,8),range(1,6),range(1,12))):
        for j in inds:
            for i in range(1,24):
                if 0<=i-j<len(g): J[i-1,col]=g[i-j]
            col+=1
    return m.matrix(f),J
for _ in range(6):
    f,J=calc(z); dz=m.lu_solve(J,f); z=[a-b for a,b in zip(z,dz)]
f,J=calc(z)
print("residual",m.nstr(m.norm(f,m.inf),8))
ss=[m.nstr(v,48) for v in z]
print("center",ss,flush=True)
from fractions import Fraction as R
zz=list(map(R,ss))
x=[0]+zz[:7]+[-1]; y=[1]+zz[7:12]; h=[-3]+zz[12:]+[-2]
xx=cv(x,x); yy=cv(y,y); yyy=cv(yy,y)
xxx=cv(xx,x); yyyy=cv(yyy,y); hh=cv(h,h)
f=S.Matrix([S.Rational(4*xxx[i]-(yyyy[i] if i<len(yyyy) else 0)+hh[i]) for i in range(1,24)])
cols=[]
for g,inds in zip(([12*v for v in xx],[-4*v for v in yyy],[2*v for v in h]),(range(1,8),range(1,6),range(1,12))):
    for j in inds: cols.append([S.Rational(g[i-j]) if 0<=i-j<len(g) else 0 for i in range(1,24)])
J=S.Matrix(cols).T
I=DomainMatrix.from_Matrix(J).to_field().inv().to_Matrix()
norm=lambda M:max(sum(abs(v) for v in M.row(i)) for i in range(M.rows))
invnorm=norm(I); eta=norm(I*f); radius=S.Rational(1,10**35)
l1=lambda v:sum(abs(S.Rational(a)) for a in v)
L=24*(l1(x)+7*radius)*49+12*(l1(y)+5*radius)**2*25+2*121
print("invnorm <=",S.ceiling(invnorm))
print("eta <",S.ceiling(eta*10**45),"/ 10^45")
print("L <=",S.ceiling(L))
print("contraction <",S.ceiling(invnorm*L*radius*10**10),"/ 10^10")
print("selfmap",bool(eta+invnorm*L*radius**2/2<=radius),"contract",bool(invnorm*L*radius<1))
assert I*J==S.eye(23) and invnorm<=2622 and eta<S.Rational(1,10**45) and L<=21106
assert invnorm*L*radius<1 and eta+invnorm*L*radius**2/2<radius and abs(y[5])>radius
