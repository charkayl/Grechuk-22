"""Direct checks for Vertex_Exclusion.md from the exact polynomial input."""
from pathlib import Path
import sys
assert __debug__
sys.argv=['vertex_general.py','1']
source=(Path(__file__).parent/'vertex_general.py').read_text(encoding='utf8')
exec(source.split("show('U',U)")[0])
def v2(n):
    n=abs(int(n)); assert n
    return (n&-n).bit_length()-1
def terms(T,idx):
    return [(i,j,v2(c)) for (i,j,m),c in T.to_dict().items() if m==idx]
gu=U.gcd(V)
aU=U//gu
assert aU.degrees()==(21,15,4)
assert max(2*j+3*m for i,j,m in aU.to_dict())==30
for T,idx,level,j in [(aU,0,0,15),(w,0,5,8),(w,1,7,6),(w,2,4,5),(den,0,3,6)]:
    Z=terms(T,idx)
    assert min(v for i,t,v in Z)==level and max(t for i,t,v in Z)==j
    leaders=[(i,t) for i,t,v in Z if v==level]
    if idx!=1:assert leaders==[(0,j)]
    print(idx,'level',level,'max j',j,'minimum terms',leaders)
res=aU.resultant(V//gu,2)
fac={p.degrees()[:2]:p for p,k in res.factor()[1]}
T2,T3,T4=fac[12,6],fac[36,36],fac[2,5]
Z=terms(T2,0)
for k in (0,1):
    assert [(i,j) for i,j,v in Z if v-i-2*k*j<=-12-8*k]==[(12,4)]
for i,j,v in Z:
    assert 20-i-2*j>=0
    if (i,j) not in [(12,4),(10,5),(8,6)]:
        assert v+i-12+2*(20-i-2*j)>=2
    if i<8:assert v+4-i+4*(6-j)>0
print('edge',[(i,j,int(c)) for (i,j,m),c in T2.to_dict().items() if i+2*j==20])
assert all(3*v>=i and j<=36 for i,j,v in terms(T3,0))
assert (0,36,0) in terms(T3,0) and (36,36,12) in terms(T3,0)
assert all((i==0 and j==36) or v>0 for i,j,v in terms(T3,0))
assert all((i<36 or j==36 or v>12) for i,j,v in terms(T3,0))
print('T4',T4)
print('all coefficient checks passed')
