from sieve import *
from itertools import product
def coeff(a,i):return int(a[i]) if 0<=i<len(a) else 0
def vseries(U,A,d,n):
    V=np.zeros(n+1,dtype=np.int64);V[0]=2*pow(d,3,p)%p
    rhs=pad(np.r_[np.zeros(4,dtype=np.int64),A],n+1)
    rhs=(rhs-4*pad(power(U,3),n+1))%p
    for j in range(1,n+1):
        V[j]=(rhs[j]-sum(int(V[i])*int(V[j-i]) for i in range(1,j)))*pow(int(2*V[0]),-1,p)%p
    return V
def residual(U,A,L,d,j):
    V=vseries(U,A,d,j)
    D=np.arange(j+1,dtype=np.int64)
    au=mul(A,U)
    auprime=mul(A,np.arange(len(U))*U)
    uaprime=mul(U,np.arange(len(A))*A)
    rhs=( (8-20*pow(3,-1,p))*coeff(au,j)-coeff(auprime,j)+pow(3,-1,p)*coeff(uaprime,j))
    # auprime = A * (v U'), uaprime = U * (v A')
    lr=L[::-1]  # L_i stored at index i-1; reversed starts L16
    return (rhs-coeff(mul(lr,V),j))%p
def rank(x,y,k,full=False):
    xx=power(x,2);yy=power(y,3)
    ds=(range(0,8),range(0,6),range(0,12)) if full else (range(1,8),range(1,6),range(1,12))
    cols=[(xx,12,i) for i in ds[0]]+[(yy,-4,i) for i in ds[1]]+[(k,2,i) for i in ds[2]]
    rows=range(24) if full else range(1,24)
    M=np.array([[coef*coeff(poly,r-i)%p for poly,coef,i in cols] for r in rows],dtype=np.int64)
    return len(cols)-len(nullspace(M))
def recover(y,G,L,d):
    A=G[::-1].copy()
    U=np.zeros(9,dtype=np.int64);U[0]=-d*d%p
    for j in range(1,8):
        res=residual(U,A,L,d,j)
        U[j]=-res*pow((-2*pow(3,-1,p)-j)%p,-1,p)%p
    for z in range(p):
        U[8]=z
        if residual(U,A,L,d,8):continue
        V=vseries(U,A,d,12)
        x=U[::-1].copy();k=V[::-1].copy()
        check=(4*power(x,3)+pad(power(k,2),25)-pad(power(y,4),25))%p
        check[0]=(check[0]-8)%p
        if check.any():continue
        # Verify L defined by D=t d/dt
        ltrue=(pad(mul(k,np.arange(len(x))*x),21)-2*pow(3,-1,p)*pad(mul(x,np.arange(len(k))*k),21))%p
        if any(ltrue[i]!= (L[i-1] if 1<=i<=16 else 0) for i in range(21)):continue
        yield x,k
def main():
    specs=main_sieve()
    priority=[d for d in range(1,13) if d in {(-pow(a,4,p))%p for a in range(1,13)}]
    priority+= [d for d in range(1,13) if d not in priority]
    for y,G,N in specs:
      for d in priority:
        target=(-2*pow(3*d,-1,p))%p
        for cs in product(range(p),repeat=len(N)):
          L=np.array(cs,dtype=np.int64)@N%p
          if L[-1]!=target:continue
          for x,k in recover(y,G,L,d):
            r=rank(x,y,k)
            print('candidate',r,'full',rank(x,y,k,True),'d',d,'x',x.tolist(),'y',y.tolist(),'K',k.tolist(),flush=True)
            if r==23:return 0
    print('No rank23 found',flush=True)
    return 1
from sieve import main as main_sieve
if __name__=='__main__':raise SystemExit(main())
