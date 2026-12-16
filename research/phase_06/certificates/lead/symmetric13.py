"""Direct check of the symmetric full-degree F_13 locus. No old representatives or imports."""
from itertools import product
p=13
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,s in enumerate(a):
        for j,t in enumerate(b):c[i+j]+=s*t
    return [x%p for x in c]
def test():
    constants= [(e,h)for e,h in product(range(p),repeat=2) if (2-e**3+10*h**4)%13==0]
    print('pairs (e,h)',constants)
    checked=0
    hits=[]
    for e,h in constants:
        for a,c,f in product(range(13),repeat=3):
            X=[e,c,a,-1];Y=[h,f,1]
            U=mul(mul(X,X),X)
            V=mul(Y,Y);V=mul(V,V)+[0]
            A=[(10*v-u)%p for u,v in zip(U,V)]
            A[0]=(A[0]+2)%p
            assert A[0]==0 and A[9]==1
            B=A[1:]
            # B(t)=(t^4+s3*t^3+s2*t^2+s1*t+s0)^2
            s3=7*B[7]%p
            s2=7*(B[6]-s3*s3)%p
            s1=7*(B[5]-2*s3*s2)%p
            s0=7*(B[4]-2*s3*s1-s2*s2)%p
            L=[s0,s1,s2,s3,1]
            checked+=1
            if mul(L,L)==B:hits.append((X,Y,L))
    print('all normalized tuples',13**5,'passing constant term',checked,'hits',hits)
    assert checked==len(constants)*13**3 and not hits
if __name__=='__main__':test()
