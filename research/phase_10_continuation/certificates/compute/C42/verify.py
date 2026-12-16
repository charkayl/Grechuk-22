from itertools import zip_longest
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%13
    return c
def power(a,n):
    b=[1]
    for _ in range(n):b=mul(b,a)
    return b
def coeff(a,i):return a[i] if 0<=i<len(a) else 0
def rank(M):
    M=[r[:] for r in M];h=0; piv=[]
    for j in range(len(M[0])):
        i=next((i for i in range(h,len(M)) if M[i][j]%13),None)
        if i is None:continue
        M[h],M[i]=M[i],M[h]
        inv=pow(M[h][j],-1,13)
        M[h]=[x*inv%13 for x in M[h]]
        for i in range(h+1,len(M)):
            f=M[i][j]
            M[i]=[(a-f*b)%13 for a,b in zip(M[i],M[h])]
        piv.append(j);h+=1
        if h==len(M):break
    return h,piv
x=[11,0,0,0,3,0,0,0,10]
y=[0,3,0,0,0,1]
k=[1,0,0,0,1,0,0,0,6,0,0,0,11]
d=4
assert x[8]==-d*d%13 and k[12]==2*d**3%13
res=[(4*a+b-c-(8 if i==0 else 0))%13 for i,(a,b,c) in enumerate(zip_longest(power(x,3),power(k,2),power(y,4),fillvalue=0))]
print('residual coefficients',res)
assert not any(res)
for full in [False,True]:
    ds=(range(8),range(6),range(12)) if full else (range(1,8),range(1,6),range(1,12))
    cols=[(power(x,2),12,i) for i in ds[0]]+[(power(y,3),-4,i) for i in ds[1]]+[(k,2,i) for i in ds[2]]
    M=[[c*coeff(a,r-i)%13 for a,c,i in cols] for r in (range(24) if full else range(1,24))]
    h,piv=rank(M)
    print('shape',len(M),len(cols),'rank',h,'pivots 0-based',piv)
    assert h==len(M)
print('seed',x[0],y[0],k[0])
