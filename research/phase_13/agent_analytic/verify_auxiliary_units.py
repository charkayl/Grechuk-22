"""Exact bounded search for the unit lemmas in Quartic_Auxiliary.md."""
def candidates(d,a):
    bound=int(0)
    out=[]
    for i in range(a+1):
        low=max(i-2,0)**3
        high=(i+2)**3
        while d*bound**3<low:
            bound+=1
        j=bound
        sel=[]
        while d*j**3<=high:
            sel.append(j)
            j+=1
        out.append(sel)
    return out

for d,unit in [(6,(109,60,33)),(12,(9073,3963,1731))]:
    a=(unit[0]+3*unit[1]+9*unit[2]+2)//3
    J=candidates(d,a)
    K=candidates(d*d,a)
    ans=[]
    for i in range(a+1):
        for j in J[i]:
            for k in K[i]:
                if i**3+d*j**3+d*d*k**3-3*d*i*j*k==1:
                    ans.append((i,j,k))
    print(d,a,ans)
    assert ans==[(1,0,0),unit]
    i,j,k=unit
    inv=(i*i-d*j*k,d*k*k-i*j,j*j-i*k)
    assert inv==({6:(1,-6,3),12:(-107,33,6)})[d]
