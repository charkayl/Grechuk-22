"""D=t*d/dt. Exact lead implementation of X.15, every polynomial is stored high to low."""
from field13 import *
from functools import lru_cache

def descend(v,top,tau,sign=1):
    if not tau:return all(z<13 for z in v)
    assert len(v)==2*top+1
    return all(v[top+j]==M[sign*power(tau,j)%13][C[v[top-j]]] for j in range(top+1))
@lru_cache(None)
def basis(Q,R,tau):
    """Sparse exponent/coefficient list for L. tau=0 denotes split."""
    if not tau:return [[(j,1)] for j in range(Q,-R-1,-1)]
    assert Q==R and Q>=0
    B=[[(0,W)]]
    for j in range(1,Q+1):
        B.append([(j,1),(-j,-power(tau,j)%13)])
        B.append([(j,W),(-j,M[power(tau,j)][W])])
    return B
def eigenspace(G,g,h,Q,R,tau):
    if Q+R<0:return []
    pol=pot(G,10)
    bases=basis(Q,R,tau);n=len(bases)
    rows=[]
    for j in range(-max(R,(10*h+R)//13), max(Q,(10*g+Q)//13)+1):
        row=[]
        for terms in bases:
            z=0
            for k,c in terms:
                z=A[z][M[c][elt(pol,10*g+k-13*j)]]
                if k==j:z=S[z][M[5][C[c]]]
            row.append(z)
        if tau:rows.extend([[e%13 for e in row],[e//13 for e in row]])
        else:
            assert max(row)<13
            rows.append(row)
    return kernel(rows,n)
def Lcoord(w,Q,R,tau):
    V=[0]*(Q+R+1)
    for a,terms in zip(w,basis(Q,R,tau)):
        for j,c in terms:V[Q-j]=A[V[Q-j]][M[a][c]]
    return V
def generator(a,g,g0,l0):
    assert (6*a-g)%13 and g0 and l0
    return M[M[(g-6*a)*I[6]%13][g0]][I[l0]]
def verify(XX,KK,Y,G,L,a,b,n,m,tau):
    if not (descend(XX,2*a,tau) and descend(KK,3*a,tau)):return False
    f=poly(KK,KK);f2=pot(XX,3)
    assert len(f)==len(f2)
    if any(A[v][M[4][u]]!=elt(G,i-6*a+4*n) for i,(v,u) in enumerate(zip(f,f2))):return False
    DX=[M[(2*a-i)%13][x] for i,x in enumerate(XX)]
    DK=[M[(3*a-i)%13][k] for i,k in enumerate(KK)]
    L2=[S[v][M[5][u]] for v,u in zip(poly(KK,DX),poly(XX,DK))]
    assert all(e==elt(L,i-6*a+4*n) for i,e in enumerate(L2))
    return True

def restore(Y,G,L,a,b,n,m,tau,counters):
    """a>0, b=0 if regular at zero. n,m upper and lower y pole orders, including zero."""
    g=4*n;h=4*m
    r=generator(a,g,G[0],L[0])
    s=generator(b,h,G[-1],N[L[-1]]) if b else 0
    gap=6*a-g
    U=[N[M[r][r]]];V=[M[2][power(r,3)]]
    limit=2*(a+b)
    def rec(j):
        if j>limit:
            if not descend(U,2*a,tau):return
            F=pot(U,3)
            K=V[:]
            for i in range(j,3*(a+b)+1):
                right=S[elt(G,i-gap)][M[4][elt(F,i)]]
                z=M[I[M[2][K[0]]]][S[right][prod_at(K,K,i)]]
                K.append(z)
            if b and K[-1]!=M[2][power(s,3)]:return
            counters['backchecks']+=1
            if verify(U,K,Y,G,L,a,b,n,m,tau):
                yield {'Y':Y,'X':U[:],'K':K,'L':L,'r':r,'s':s}
            return
        right=S[elt(G,j-gap)][M[4][prod_at(poly(U,U),U,j)]]
        k0=M[I[M[2][V[0]]]][S[right][prod_at(V,V,j)]]
        left=prod_at(L,V+[k0],j)
        rhs=0
        for l in range(j):
            e=(2*a-g*I[3]-l+(j-l)*I[3])%13
            rhs=A[rhs][M[M[e][elt(G,j-l)]][U[l]]]
        mult=M[(g*I[6]-a-j)%13][G[0]]
        fixed=(N[M[s][s]] if b and j==limit else None)
        if mult:
            z=M[I[mult]][S[left][rhs]]
            if fixed is not None and z!=fixed:return
            values=(z,)
        elif rhs!=left:
            return
        elif fixed is not None:
            values=(fixed,)
        else:
            counters['free']+=1
            values=elts if tau else range(13)
        for z in values:
            U.append(z);V.append(S[k0][M[M[3][r]][z]])
            yield from rec(j+1)
            U.pop();V.pop()
    yield from rec(1)
def counter():
    return dict(projective=0,surviving=0,free=0,backchecks=0)
def run(Y,a,b,n,m,tau=0,anti=False):
    assert 6*a>4*n and (b==m==0 or 6*b>4*m)
    assert len(Y)==n+m+1 and descend(Y,n,tau)
    G=pot(Y,4);G[4*n]=A[G[4*n]][8]
    assert G[0] and (not b or G[-1])
    g=4*n;h=4*m
    Q=g-a;R=h-b if b else -1
    assert (6*a-g)%13 and (not b or (6*b-h)%13)
    ker=eigenspace(G,g,h,Q,R,tau)
    report=dict(Y=Y,a=a,b=b,n=n,m=m,tau=tau,anti=anti,dimension=len(ker),basis=ker,hits=[],**counter())
    if len(ker)>5:raise RuntimeError((Y,a,b,n,m,tau,'unexpected kernel size',len(ker)))
    for w0 in projective(ker):
        report['projective']+=1
        L=Lcoord(w0,Q,R,tau)
        assert descend(L,Q,tau,-1)
        if not L[0] or (b and not L[-1]):continue
        r=generator(a,g,G[0],L[0])
        if anti:
            assert b and n==m==2
            s=generator(b,h,G[-1],N[L[-1]])
            if A[M[Y[0]][s]][M[Y[-1]][r]]!=0:continue
        report['surviving']+=1
        # x -> zeta*x, k -> +/- k scales L by any member of mu_6, the squares of F13*.
        for e in (1,2):
            report['hits'].extend(restore(Y,G,sc(L,e),a,b,n,m,tau,report))
    return report
