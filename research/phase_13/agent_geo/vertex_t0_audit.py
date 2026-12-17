import sys
from flint import fmpz_poly
sys.argv=['vertex_general.py','1']
src=open('../scripts/vertex_general.py',encoding='utf8').read().split("show('U',U)")[0]
exec(src)
T0=2*l*l-l*f*f+f
Z0=f1.resultant(f3*f3-4*f2*f4,2)
for H,k in Z0.factor()[1]:
    ans=T0.resultant(H,0)
    assert ans
    d=ans.to_dict()
    p=fmpz_poly([d.get((0,i,0),0) for i in range(ans.degrees()[1]+1)])
    roots=[(int(q[0]),int(q[1])) for q,e in p.factor()[1] if q.degree()==1]
    print(H.degrees()[:2],p.degree(),roots)
