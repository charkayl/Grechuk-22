import numpy as np
from itertools import product
from collections import Counter
p=13
def mul(a,b):return np.convolve(a,b)%p
def pad(a,n):return np.pad(a[:n],(0,max(0,n-len(a))))
def power(a,n):
    b=np.array([1],dtype=np.int64)
    for _ in range(n):b=mul(b,a)
    return b
def nullspace(M):
    M=M.copy()%p; piv=[];h=0
    for c in range(M.shape[1]):
        ix=np.flatnonzero(M[h:,c])
        if not len(ix):continue
        i=h+int(ix[0]);M[[h,i]]=M[[i,h]]
        M[h]=M[h]*pow(int(M[h,c]),-1,p)%p
        f=M[:,c].copy();f[h]=0
        M=(M-f[:,None]*M[h])%p
        piv.append(c);h+=1
        if h==M.shape[0]:break
    free=[c for c in range(M.shape[1]) if c not in piv]
    N=np.zeros((len(free),M.shape[1]),dtype=np.int64)
    for i,c in enumerate(free):
        N[i,c]=1
        for j,k in enumerate(piv):N[i,k]=-M[j,c]%p
    return N
def main():
    counts=Counter(); specs=[]
    for a,b,c,d0 in product(range(p),repeat=4):
        y=np.array([d0,c,b,a,0,1],dtype=np.int64)
        G=power(y,4);G[0]=(G[0]+8)%p
        g=power(G,10)
        mat=np.zeros((16,16),dtype=np.int64)
        for j in range(1,17):
            for i in range(1,17):
                k=13*j-i
                if 0<=k<len(g):mat[j-1,i-1]=g[k]
            mat[j-1,j-1]=(mat[j-1,j-1]-5)%p
        N=nullspace(mat);counts[len(N)]+=1
        if len(N) and np.any(N[:,-1]):
            specs.append((y,G,N))
    print('nullities',counts,'L16 possible',len(specs),flush=True)
    return specs
if __name__=='__main__': main()
