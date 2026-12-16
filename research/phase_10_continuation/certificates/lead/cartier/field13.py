"""Exact arith. F13^2, element a+13b denotes a+b*w, w^2=2. Lists in descending order."""
from itertools import product
p=13
elts=range(169)
W=13
A=[[((x+y)%13)+13*((x//13+y//13)%13) for y in elts] for x in elts]
M=[[((x*y+2*(x//13)*(y//13))%13)+13*((x//13*y+x*(y//13))%13) for y in elts] for x in elts]
C=[x%13+13*((-(x//13))%13) for x in elts]
N=[M[12][x] for x in elts]
S=[[A[x][N[y]] for y in elts] for x in elts]
I=[0]+[M[x].index(1) for x in range(1,169)]
def power(x,n):
    if n<0:assert x!=0;x=I[x];n=-n
    v=1
    while n:
        if n&1:v=M[v][x]
        x=M[x][x];n>>=1
    return v
def poly(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            m=M[x]
            for j,y in enumerate(b,i):c[j]=A[c[j]][m[y]]
    return c
def pot(a,n):
    r=[1]
    while n:
        if n&1:r=poly(r,a)
        n>>=1
        if n:a=poly(a,a)
    return r
def sc(a,z):return [M[z][q] for q in a]
def elt(a,i):return a[i] if 0<=i<len(a) else 0
def prod_at(a,b,i):
    z=0
    for j in range(max(0,i+1-len(b)),min(i+1,len(a))):
        z=A[z][M[a[j]][b[i-j]]]
    return z
def submod(x,y,c):
    return [(a-c*b)%13 for a,b in zip(x,y)]
def kernel(mat,n):
    v=[r[:] for r in mat]
    pivots=[]
    for j in range(n):
        i=len(pivots)
        k=next((s for s in range(i,len(v)) if v[s][j]),None)
        if k is None:continue
        v[i],v[k]=v[k],v[i]
        r=[M[I[v[i][j]]][e] for e in v[i]]
        for k,row in enumerate(v):
            if row[j]:v[k]=submod(row,r,row[j])
        v[i]=r;pivots.append(j)
    out=[]
    for j in range(n):
        if j in pivots:continue
        w=[0]*n;w[j]=1
        for row,b in zip(v,pivots):w[b]=(-row[j])%13
        out.append(w)
    return out
def projective(basis):
    # Each line in F13^m once with first nonzero free coordinate 1.
    for i,b in enumerate(basis):
        for v in product(range(13),repeat=len(basis)-i-1):
            w=b
            for j,a in enumerate(v,i+1):
                if a:w=submod(w,basis[j],-a)
            yield w
def atrev(poly,top,power_):
    return elt(poly,top-power_)
if __name__=='__main__':
    for x in elts:
        assert power(x,13)==C[x] and C[C[x]]==x and A[x][N[x]]==0
        if x:assert M[x][I[x]]==1
    print('pair operations and inverse/Frobenius identities OK')
