from flint import fmpz_mpoly_ctx,fmpz_poly
from pathlib import Path
import sys,ast
R=fmpz_mpoly_ctx.get(['l','f','A'])
lines=Path(sys.argv[1]).read_text().splitlines()
Z=[R.from_dict({(2,0,0):2,(1,2,0):-1,(0,1,0):1})]+[R.from_dict({(i,t,0):v for i,t,v in ast.literal_eval(row.split(' ',2)[2])}) for row in lines if row.startswith('factor ')]
for G in Z:
    terms=G.to_dict()
    n=G.degrees()[0]
    C=[fmpz_poly([int(terms.get((i,j,0),0)) for j in range(G.degrees()[1]+1)]) for i in range(n+1)]
    g=C[0]
    for h in C[1:]:g=g.gcd(h)
    print('degrees',G.degrees(),'content',g,'specialize f=1',[(h.degree(),k) for h,k in fmpz_poly([h(1) for h in C]).factor()[1]])
    def ram():
        for p in [5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]:
            for t in range(p):
                if not (t**3-2)%p:continue
                q=fmpz_poly([h(t) for h in C]);d=q.derivative()
                for a in range(p):
                    if q(a)%p or d(a)%p:continue
                    e=fmpz_poly([h.derivative()(t) for h in C])(a)%p
                    b=d.derivative()(a)%p
                    if e*b%p:return p,t,a,int(e),int(b)
    print('p,f,l,Ff,Fll',ram())
