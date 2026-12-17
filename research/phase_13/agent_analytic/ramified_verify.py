"""Check elimination by the odd part of a single norm.  python-flint 0.9.0."""
from fractions import Fraction
from flint import fmpz_mpoly_ctx, fmpz_poly
R=fmpz_mpoly_ctx.get(['l','f','A','t'])
l,f,A,t=R.gens()
Z=0*l
I=1+Z
def mul(x,y):
    c=[Z]*5
    for i,X in enumerate(x):
        for j,Y in enumerate(y):
            c[i+j]=c[i+j]+X*Y
    return c[0]+2*c[3],c[1]+2*c[4],c[2]
def adj(x):
    a,b,c=x
    return a*a-2*b*c, 2*c*c-a*b, b*b-a*c
def det(x,y):
    return x[1]*y[2]-x[2]*y[1]
def cf(p,i,j=2):
    return R.from_dict({e[:j]+(0,)+e[j+1:]:v for e,v in p.to_dict().items() if e[j]==i})
def normalize(ps):
    G=ps[0]
    for p in ps[1:]:
        G=G.gcd(p)
    return [p//G for p in ps],G
def data(general=True):
    if general:
        alpha=(Z,I,l)
        norm=2*(1+2*l**3)
    else:
        alpha=(Z,Z,I)
        norm=4*I
    D=(f,-I,Z)
    Dn=f**3-2
    alpha2=mul(alpha,alpha)
    d=mul(alpha2,D)
    dA=d[0]+A,d[1],d[2]
    H=mul(mul(dA,dA),adj(D))
    g=4*Dn*det(d,adj(d))
    h=det(H,adj(d))
    w=4*norm**2*Dn*det(d,H)
    L=2*g*norm*Dn
    P=[(aa*g*Dn+aaD*g*A-2*hh*Dn)*norm for aa,aaD,hh in zip(alpha2,adj(D),(h,Z,Z))]
    Q=[v*g for v in mul(adj(alpha),adj(D))]
    # X+SY are formal coordinates of g^2 L(1+alpha Bt+(p-Bq) B^2t^2), S=gB.
    X=[p*g*w*t**2 for p in P]
    X[0]=X[0]+g**2*L
    Y=[u*g*L*t-w*q*t**2 for u,q in zip(alpha,Q)]
    # odd-S coefficient of N(X+SY) for S^2=gw.
    x,y,z=X; u,v,r=Y
    odd=3*(x*x-2*y*z)*u + 6*(y*y-x*z)*v + 6*(2*z*z-x*y)*r + g*w*(u**3+2*v**3+4*r**3-6*u*v*r)
    assert cf(odd,0,3)==0 and cf(odd,1,3)==0
    raw=[cf(odd,i,3) for i in range(2,7)]
    assert all(not a%(g*w) for a in raw)
    fs,scale=normalize([a//(g*w) for a in raw])
    f0,f1,f2,f3,f4=fs
    assert scale*2*Dn*f1 == -g**3*L**3*(norm*Dn+A*3*mul(alpha,adj(D))[0])
    assert scale*L*f0 == -g**3*L**3*3*Q[0]
    for i in (1,2):
        nd=norm**2*Dn
        assert Dn*(4*h*nd*d[i]+w*adj(d)[i])==g*nd*H[i]
    tr=lambda x:3*x[0]
    assert scale*f2==w*g**2*L*(tr(mul(P,Q))-tr(P)*tr(Q)-L*tr(mul(adj(alpha),Q)))
    assert scale*f3==w*g*L*(g*tr(mul(alpha,adj(P)))+w*tr(mul(alpha,adj(Q))))
    assert scale*f4==-w**2*(g*tr(mul(adj(P),Q))+w*mul(Q,adj(Q))[0])
    assert w.degrees()[2]==2
    if general:
        assert cf(w,2)==16*Dn*T1*N0**2
        assert cf(w,1)**2-4*cf(w,0)*cf(w,2)==-2048*(2*l*l-f)*R0*Dn**3*N0**4
    else:
        assert cf(w,2)==256*f*Dn
        assert cf(w,1)**2-4*cf(w,0)*cf(w,2)==-262144*(f**3+2)*Dn**3
    j=4*f0*f2-f1*f1
    U,V=8*f0*f0*f3-f1*j,64*f0**3*f4-j*j
    (U,V),scale2=normalize([U,V])
    for common in (g,scale,scale2):
        assert all(Dn*N0*R0%q==0 if general else Dn*(f**3+2)%q==0 for q in factors(common))
    return g,h,w,fs,U,V

def factors(p):
    return [a for a,n in p.factor()[1]]
def only(p,n):
    a=[v for v in factors(p) if v.degrees()[0]==n]
    assert len(a)==1
    return a[0]
def shift(U):
    d=U.degrees()[2]
    k=3*(1+l*f);m=(1+2*l**3)*(f**3-2)
    return sum(cf(U,i)*(A-m)**i*k**(d-i) for i in range(d+1))

N0=2*l**3+1
R0=4*l**6*f**3+8*l**6-24*l**5*f**2+36*l**4*f-32*l**3+6*l*l*f*f-f**3
T0=2*l*l-l*f*f+f
T1=4*l*l*f-4*l-f*f
T4=10*l*l*f**4+16*l*l*f-16*l*f**3+32*l-f**5-16*f*f

def rational_f(p):
    assert p and p.degrees()[0]==p.degrees()[2]==p.degrees()[3]==0
    raw=p.to_dict()
    g=fmpz_poly([int(raw.get((0,i,0,0),0)) for i in range(p.degrees()[1]+1)])
    roots=set()
    for q,e in g.factor()[1]:
        if q.degree()==1:
            roots.add(Fraction(-int(q[0]),int(q[1])))
    result={int(x) for x in roots}
    assert result==roots and result<={-1,0,2}
    return result

def all_f(label,S,H):
    roots=set()
    for q in factors(H):
        p=S.resultant(q,0)
        r=rational_f(p)
        print(label,q.degrees()[:2],p.degrees()[1],sorted(r),flush=True)
        roots.update(r)
    return roots

def check_ram(Ts):
    checks=[(5,0,0,1,4),(5,4,2,3,2),(31,6,16,23,26),(17,16,9,16,8),(11,1,9,8,8)]
    for F,(p,x,y,a,b) in zip(Ts,checks):
        # Hensel certificate via substitution f=x+X, l=y+Y.
        vals=[0,0,0,0]
        for (i,j,_,_),c in F.to_dict().items():
            c=int(c)
            vals[0]+=c*x**j*y**i
            if i: vals[1]+=c*x**j*i*y**(i-1)
            if j: vals[2]+=c*j*x**(j-1)*y**i
            if i>=2: vals[3]+=c*x**j*i*(i-1)*y**(i-2)
        assert [v%p for v in vals]==[0,0,a,b]
        assert (x**3-2)*a*b%p
        m=F.degrees()[0]
        d=F.to_dict()
        g=fmpz_poly([sum(int(c) for (j,*_),c in d.items() if i==j) for i in range(m+1)])
        assert g.degree()==m and [(u.degree(),e) for u,e in g.factor()[1]]==[(m,1)]
    print('all 5 ramification certificates and specializations f=1 checked',flush=True)

def mod13(H):
    P=[(a,1) for a in range(13)]+[(1,0)]
    xs=[(x,z) for x,z in P if not z or any((s*s+x**3-2)%13==0 for s in range(13))]
    assert len(xs)==10
    U,V=H.degrees()[:2]
    d=H.to_dict()
    for x,z in xs:
        for a,b in P:
            assert sum(int(c)*a**i*b**(U-i)*x**j*z**(V-j) for (i,j,_,_),c in d.items())%13
    print('T3 has no possible reduction mod 13:',len(xs)*len(P),'cases',flush=True)

def main():
    _,_,_,_,U,V=data(False)
    ex=U.resultant(V,2)
    assert ex.degrees()[1]==147 and rational_f(ex)=={0}
    print('exceptional chart, rational roots:',rational_f(ex),flush=True)
    g,h,w,fs,U,V=data()
    f0,f1,f2,f3,f4=fs
    res=U.resultant(V,2)
    assert res.degrees()==(282,174,0,0)
    T2,T3=only(res,12),only(res,36)
    assert T2.degrees()[:2]==(12,6) and T3.degrees()[:2]==(36,36)
    assert scalar_multiple(res,N0**20*R0**24*(f**3-2)**6*T0**10*T1*T2*T3*T4**4)
    print('res bidegree, T2/T3 term counts:',res.degrees()[:2],len(T2.to_dict()),len(T3.to_dict()),flush=True)
    check_ram([T0,T1,T2,T3,T4])
    mod13(T3)
    assert scalar_multiple(f0,T0*R0**4)
    assert scalar_multiple(f1,N0*R0**4*((1+2*l**3)*(f**3-2)+3*(1+l*f)*A))
    Z0=f1.resultant(f3**2-4*f2*f4,2)
    assert all_f('T0',T0,Z0)=={-1,0,2}
    VV=only(V,30)
    assert scalar_multiple(V,N0*R0**3*VV)
    u,v=shift(U),shift(VV)
    for a in [cf(u,0),cf(v,0),cf(v,1),cf(shift(w),0)]:
        assert not a%T4
    pu=(u-cf(u,0))//A
    pv=(v-cf(v,0)-A*cf(v,1))//(A**2)
    W=pu.resultant(pv,2)
    print('T4 shifted resultant',W.degrees(),flush=True)
    assert W.degrees()==(142,108,0,0)
    assert all_f('T4',T4,W)=={0,2}
    print('PASS; only T2 left here')

def scalar_multiple(p,q):
    assert p and q
    return p*q.leading_coefficient()==q*p.leading_coefficient()

if __name__=='__main__':
    main()
