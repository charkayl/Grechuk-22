"""Exact integer checks for IV.1 and for the auxiliary U projection.
Run with Python 3.11+ and no -O. No third-party imports. Writes JSON to stdout.
All polynomial coefficient lists in the output start with the constant term.
"""
from collections import defaultdict
from fractions import Fraction
from math import comb, gcd, isqrt
from pathlib import Path
import json
from verify_discriminant import mul, scale, add

DATA=Path(__file__).resolve().parent/"inputs"

def terms(name,count):
    factors=json.loads((DATA/name).read_text(encoding="utf8"))
    (rows,)=[f["terms"] for f in factors if len(f["terms"])==count]
    d={(i,j):int(a) for i,j,a in rows}
    assert len(d)==count and all(d.values())
    return d
def val(a,p):
    assert a
    n=0
    while a%p==0:
        a//=p
        n+=1
    return n
def shift_two(d):
    out=defaultdict(int)
    for (i,j),a in d.items():
        for k in range(j+1):
            out[28-i,k]+=a*comb(j,k)*2**(j-k)
    return {ij:a for ij,a in out.items() if a}
def faces(d,vertices,sign,units):
    """Every monomial is on or above each lower oriented supporting line."""
    edges=[]
    for (i,j),(k,l) in zip(vertices,vertices[1:]):
        n=k-i
        difference=lambda x,y: sign*((y-j)*n-(x-i)*(l-j))
        assert n>0 and min(difference(x,y) for x,y in d)==0
        divisor=gcd(n,l-j)
        step=n//divisor
        edge=[d.get((i+n*t//divisor,j+(l-j)*t//divisor),0) for t in range(divisor+1)]
        edges.append({"from":[i,j],"to":[k,l],"step":step,"edge_coefficients":edge})
    for vertex in vertices:
        a=abs(d[vertex])
        for p in units:
            a//=p**val(a,p)
        assert a==1,(vertex,a)
    return edges
def special_ray(d,vertices,p,sign,first):
    """Affine support-gap test for m=sign*(first+t) with all integers t>=0."""
    speeds={ij:sign*3*ij[1] for ij in d}
    base={ij:val(a,p)+first*speeds[ij] for ij,a in d.items()}
    for (i,j),(k,l) in zip(vertices,vertices[1:]):
        for weights in (base,speeds):
            for (x,y),v in weights.items():
                assert (k-i)*(v-weights[i,j]) >= (x-i)*(weights[k,l]-weights[i,j])
    for i,j in vertices:
        tied=[(x,y) for x,y in d if x==i and base[x,y]==base[i,j]]
        if len(tied)>1:
            assert p==7 and sign==first==1 and i==0 and {y for x,y in tied}=={18,19}
            assert all(sum((d[x,y]//7**val(d[x,y],7))*pow(u,3*y,7)
                           for x,y in tied)%7 for u in range(1,7))
    return [[i,val(d[i,j],p),j] for i,j in vertices]
def det(matrix):
    """Integer Bareiss determinant, including row pivoting."""
    a=[row[:] for row in matrix]
    prev=sgn=1
    for i in range(len(a)-1):
        if not a[i][i]:
            other=next((r for r in range(i+1,len(a)) if a[r][i]),None)
            if other is None:
                return 0
            a[other],a[i]=a[i],a[other]
            sgn=-sgn
        for r in range(i+1,len(a)):
            for c in range(i+1,len(a)):
                t=a[r][c]*a[i][i]-a[r][i]*a[i][c]
                assert t%prev==0
                a[r][c]=t//prev
        prev=a[i][i]
    return sgn*a[-1][-1]
def resultant_Z(a,b):
    m,n=len(a)-1,len(b)-1
    return det([[0]*i+list(reversed(a))+[0]*(n-i-1) for i in range(n)]+
               [[0]*i+list(reversed(b))+[0]*(m-i-1) for i in range(m)])
def same_ratio(a,b):
    q=Fraction(a[-1],b[-1])
    assert len(a)==len(b) and all(x==q*y for x,y in zip(a,b))
    return q
def main():
    m=terms("PellCriticalFactors.json",385)
    u=terms("PellUniversalFactors.json",509)
    m0=[(0,1),(1,0),(28,9)]
    mi=[(0,5),(14,19),(19,22),(28,25)]
    u0=[(0,18),(27,0),(28,2)]
    ui=[(0,28),(13,28),(18,26),(27,20),(28,19)]
    shifted=shift_two(m)
    table={"M_zero":faces(m,m0,1,[2,3,13]),"M_inf":faces(m,mi,-1,[2,3,13]),
           "U_zero":faces(u,u0,1,[2,3,7]),"U_inf":faces(u,ui,-1,[2,3]),
           "M_at_two":faces(shifted,[(0,16),(14,2),(20,0),(28,0)],1,[2,3,13])}
    c0=scale([0]+mul([-32,-40,1],[-32,-40,1]),-3)
    assert all(m.get((0,j),0)==(c0[j] if j<len(c0) else 0) for j in range(26))
    assert all(m.get((28,j),0)==(2**92*13**3*comb(16,j-9)*(-2)**(25-j) if 9<=j<=25 else 0)
               for j in range(26))
    table["p13_M_pos"]=special_ray(m,[(0,1),(1,0),(25,8),(28,9)],13,1,1)
    table["p13_M_neg"]=special_ray(m,[(0,5),(14,19),(19,22),(25,24),(28,25)],13,-1,1)
    table["p7_U_pos"]=special_ray(u,[(0,18),(6,14),(27,0),(28,2)],7,1,1)
    a=[-3407872,8323072,-1159168,276480,-4032,6192,243]
    b=[0,3407872,-622592,245760,-24576,-192]
    norm=add(mul(a,a),scale(mul(b,b),-3))
    e1=table["M_at_two"][0]["edge_coefficients"]
    scalar=same_ratio(e1,mul([52,20,1],norm))
    assert scalar==2**63
    e2=table["M_at_two"][1]["edge_coefficients"]
    scalar2=same_ratio(e2,[-67108864,-147456,27])
    assert scalar2.numerator in (-2**37*3**10,2**37*3**10) and scalar2.denominator==1
    assert 147456**2+4*27*67108864 == 3*(6*2**14)**2
    last=925371817751
    res=resultant_Z(a,b)
    assert abs(res)==2**126*3**5*13**2*53*317*last
    assert last%12==11 and all(last%k for k in range(2,isqrt(last)+1))
    roots={}
    for p,r in [(53,7),(317,117)]:
        roots[p]=[x for x in range(p) if all(sum(c*pow(x,j,p) for j,c in enumerate(f))%p==0 for f in (a,b))]
        assert roots[p]==[r]
    table["norm"]={"A":a,"B":b,"first_scalar":int(scalar),"second_scalar":int(scalar2),
                   "resultant":res,"largest_factor_proved_prime_through":isqrt(last),"exceptional_common_roots":roots}
    print(json.dumps(table,indent=2))
if __name__=="__main__":
    main()
