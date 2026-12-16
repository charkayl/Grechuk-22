"""F7 direct independent enumerator. Python 3, standard library only."""
from itertools import product
T=range(7)
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return [x%7 for x in c]
def at(a,t):
    r=0
    for c in reversed(a):r=(r*t+c)%7
    return r
def root(F):
    n=len(F)-1
    while n>=0 and not F[n]:n-=1
    if n<0:return [0]
    if n%2 or F[n] not in (1,2,4):return None
    s=n//2
    a=[0]*(s+1)
    a[s]={1:1,2:3,4:2}[F[n]]
    inv=pow(2*a[s],-1,7)
    for i in range(s-1,-1,-1):
        a[i]=(F[s+i]-sum(a[j]*a[s+i-j]for j in range(i+1,s)))*inv%7
    return a if mul(a,a)==F[:n+1] else None
def polys(d,j):
    # all coefficients below leading, except x_(d-1) fixed zero by translation
    # for d=2,4: use representatives +/-1 for the d-th powers
    # for d=6 and j=4: impose the centered full model
    # for d=6 and j=2: bivariate relation requires x=P(y)
    if d==6 and j==2:
        for v in T:
            for lead in (1,6): # y quadratic up to squares after centering
                y=[v,0,lead]
                for A in (3,5,6): # x leading coefficient is negative square
                    for e,c,a in product(T,repeat=3):yield [e,0,c,0,a,0,A],y
        return
    if d==6:
        for a in product(T,repeat=5):
            for b in product(T,repeat=3):yield list(a)+[0,6],list(b)+[0,1]
        return
    for lead in (1,6):
        for a in product(T,repeat=d-1):
            for m in range(1,7):
                for b in product(T,repeat=j):yield list(a)+[0,lead],list(b)+[m]
def check(d,j):
    # F = (z+y^2/2)^2 = 2-x^3+y^4/4. Cache point-value masks.
    def cube(x):return tuple((-at(x,i)**3+2)%7 for i in T)
    def fourth(y):return tuple(2*at(y,i)**4%7 for i in T)
    def mask(a):return sum(1<<(7*i+(q-v)%7) for i,v in enumerate(a) for q in (3,5,6))
    def bits(b):return sum(1<<(7*i+w) for i,w in enumerate(b))
    seenX={};seenY={};total=passes=hits=0
    for x,y in polys(d,j):
        X,Y=tuple(x),tuple(y)
        if X not in seenX:seenX[X]=mask(cube(x))
        if Y not in seenY:seenY[Y]=bits(fourth(y))
        total+=1
        if seenX[X]&seenY[Y]:continue
        passes+=1
        A=mul(x,mul(x,x)); B=mul(y,y); B=mul(B,B)
        F=[0]*max(len(A),len(B));F[0]=2
        for i,v in enumerate(A):F[i]=(F[i]-v)%7
        for i,v in enumerate(B):F[i]=(F[i]+2*v)%7
        w=root(F)
        if w is not None:
            hits+=1
            print('hit',d,j,x,y,w)
    print('degree',d,j,'tested',total,'value sieve',passes,'squares',hits,flush=True)
if __name__=='__main__':
    for d,j in ((2,1),(4,1),(4,2),(4,3),(6,2),(6,4)):check(d,j)
