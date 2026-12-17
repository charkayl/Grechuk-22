from flint import fmpz_mpoly_ctx
R=fmpz_mpoly_ctx.get(['l','f'])
l,f=R.gens()
z=l*0
O=z+1
D=(f,-O,z)
def mul(x,y):
    r=[z,z,z]
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            k=i+j
            r[k%3]+=a*b*(2 if k>=3 else 1)
    return tuple(r)
def adj(x):
    a,b,c=x
    return (a*a-2*b*c,2*c*c-a*b,b*b-a*c)
def norm(x):return mul(x,adj(x))[0]
def cross(x,y):return x[1]*y[2]-x[2]*y[1]
for a in [(z,O,l),(z,z,O)]:
    d=mul(mul(a,a),D)
    Dstar=adj(D)
    H=[mul(mul(d,d),Dstar),tuple(2*v for v in mul(d,Dstar)),Dstar]
    w=[4*norm(d)*cross(d,h) for h in H]
    print('leading:',w[2].factor())
    print('discriminant:',(w[1]**2-4*w[0]*w[2]).factor())
