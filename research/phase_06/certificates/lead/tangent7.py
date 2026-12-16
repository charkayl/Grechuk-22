"""Pure F7 verification of the obstruction, independent of algebra packages."""
from itertools import permutations,product
from seven import mul
def rem(f,L):
    assert L[-1]==1
    f=f+[0]*max(4-len(f),0)
    for i in range(len(f)-1,3,-1):
        c=f[i]
        for j in range(5):f[i-4+j]=(f[i-4+j]-c*L[j])%7
    return f[:4]
def det(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0]))%7
for P,Q,L in (([3,5,1,6],[5,1,1],[2,3,4,3,1]),([6,6,3,6],[2,4,1],[0,6,3,0,1])):
    PP=mul(P,P);QQ=mul(Q,Q)
    F=mul(PP,P);G=[0]+mul(L,L);D=mul(QQ,QQ)+[0]
    assert [(u+v-2*w)%7 for u,v,w in zip(F,G,D)]==[2]+[0]*9
    a=rem([3*t for t in PP],L)
    b=rem([0]+a,L)
    c=rem([-t for t in mul(QQ,Q)],L)
    print(P,Q,L,'columns',a,b,c,'det',det(a,b,c))
    assert det(a,b,c)==6
