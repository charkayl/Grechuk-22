"""Anchored symmetric quotient over Z_13 with a free seed parameter and rational reconstruction."""
from fractions import Fraction
from math import gcd
from sextic_reductions import mul
from quotient_residues import P

def add(*fs):
    return [sum(f[i] for f in fs if i<len(f)) for i in range(max(map(len,fs)))]


def scale(v,f):
    return [v*c for c in f]


def cover(seed,r,t,m):
    x0,y0,z0=seed
    inv=lambda u:pow(u,-1,m)
    T=[-2*r,3*r*r,2-r**3]
    L=[1,-3*r,3*r*r,2-r**3]
    def ev(f):
        return sum(c*t**i for i,c in enumerate(f))%m
    s=z0*inv(ev(L))%m
    k=z0*inv(ev(T)-x0)%m
    b=inv(k)
    poly=add(scale(inv(s),add(scale(r**3-2,L),scale(-3*r*r,T),[r**3+4])),
             scale(3*b,mul(T,T,m)),scale(-3*s*b*b,mul(T,L,m)),
             scale(s*s*b**3,mul(L,L,m)),scale(-s,L))
    return [c%m for c in poly],s,k


def residual(seed,v,m):
    r,t,g0,g1,q0,q1,q2=v
    f,s,k=cover(seed,r,t,m)
    g=[g0,g1,1]
    prod=mul(mul(g,g,m),[q0,q1,q2],m)
    return [(a-b)%m for a,b in zip(f,prod)]


def possibilities(seed):
    assert (seed[0]**3+seed[1]**2*seed[2]+seed[2]**2)==2
    for r in range(P):
        for t in range(P):
            try:
                f,s,k=cover(seed,r,t,P)
            except ValueError:
                continue
            for g0 in range(P):
                for g1 in range(P):
                    g=[g0,g1,1]
                    square=mul(g,g,P)
                    rest=f[:]
                    q=[0]*3
                    for j in (2,1,0):
                        q[j]=rest[4+j]
                        for i,c in enumerate(square):
                            rest[i+j]=(rest[i+j]-c*q[j])%P
                    if not any(rest):
                        yield [r,t,g0,g1,*q]


def normalized_residual(seed,v,m):
    r,t,g0,g1,q0,q1,q2,root=v
    f=residual(seed,v[:7],m)
    return f[1:]+[(seed[1]-(g0+g1*t+t*t)*root)%m,
                  (q0+q1*t+q2*t*t-root*root)%m]


def normalized_possibilities(seed):
    for v in possibilities(seed):
        for root in range(P):
            w=v+[root]
            if not any(normalized_residual(seed,w,P)):
                yield w

def inverse_jacobian(seed,v,equations=residual):
    base=equations(seed,v,P*P)
    cols=[]
    for j in range(len(v)):
        pert=v[:]
        pert[j]+=P
        diff=equations(seed,pert,P*P)
        cols.append([((w-u)% (P*P))//P for w,u in zip(diff,base)])
    rows=[list(row)+[int(i==j) for j in range(len(v))] for i,row in enumerate(zip(*cols))]
    for j in range(len(v)):
        idx=next((i for i in range(j,len(v)) if rows[i][j]),None)
        if idx is None:
            return None
        rows[j],rows[idx]=rows[idx],rows[j]
        u=pow(rows[j][j],-1,P)
        rows[j]=[(u*c)%P for c in rows[j]]
        for i in range(len(v)):
            if i!=j:
                u=rows[i][j]
                rows[i]=[(a-u*b)%P for a,b in zip(rows[i],rows[j])]
    return [row[len(v):] for row in rows]


def lift(seed,v,mat,n,equations=residual):
    m=P
    for i in range(1,n):
        f=equations(seed,v,m*P)
        assert all(y%m==0 for y in f)
        dx=[-sum(a*(b//m) for a,b in zip(row,f))%P for row in mat]
        v=[a+m*b for a,b in zip(v,dx)]
        m*=P
    assert equations(seed,v,m)==[0]*len(v)
    return v


def reconstruction(a,m,bound):
    # Extended Euclid: tests every possible fraction since 2*bound^2 < m.
    assert 2*bound**2<m
    u,v=m,a
    s,t=0,1
    while v>bound:
        q=u//v
        u,v=v,u-q*v
        s,t=t,s-q*t
    if t and abs(t)<=bound and gcd(v,t)==1 and gcd(t,m)==1 and (v-a*t)%m==0:
        return Fraction(v,t)
    return None


def cf_candidates(a,m,bound):
    # If numerator n satisfies n=a*d-j*m, the reduced j/d is a convergent of a/m.
    ou,ov,nu,nv=0,1,1,0
    old_error,error=a,-m
    x,y=a,m
    found=set()
    while y:
        q,z=divmod(x,y)
        ou,nu=nu,q*nu+ou
        ov,nv=nv,q*nv+ov
        old_error,error=error,q*error+old_error
        if nv>bound:
            break
        n=error
        if abs(n)<=bound and gcd(n,nv)==1:
            found.add(Fraction(n,nv))
        x,y=y,z
    return found


def singular_first_digit(seed,v,equations=residual):
    base=equations(seed,v,P*P)
    cols=[]
    for j in range(len(v)):
        w=v[:]
        w[j]+=P
        f=equations(seed,w,P*P)
        cols.append([((b-a)%(P*P))//P for a,b in zip(base,f)])
    rows=[list(row)+[-(base[i]//P)%P] for i,row in enumerate(zip(*cols))]
    piv=[]
    for j in range(len(v)):
        i=len(piv)
        k=next((k for k in range(i,len(v)) if rows[k][j]),None)
        if k is None:
            continue
        rows[i],rows[k]=rows[k],rows[i]
        u=pow(rows[i][j],-1,P)
        rows[i]=[u*b%P for b in rows[i]]
        for k in range(len(v)):
            if i!=k:
                u=rows[k][j]
                rows[k]=[(b-u*c)%P for b,c in zip(rows[k],rows[i])]
        piv.append(j)
    return 0 if any(row[-1] for row in rows[len(piv):]) else P**(len(v)-len(piv))


def analyse(seed,n,bound,normalized=True):
    equations=normalized_residual if normalized else residual
    initial=list(normalized_possibilities(seed) if normalized else possibilities(seed))
    regular=0
    rows=[]
    for v in initial:
        j=inverse_jacobian(seed,v,equations)
        if j is None:
            rows.append((v[0],v[1],'singular',singular_first_digit(seed,v,equations)))
            continue
        regular+=1
        full=lift(seed,v,j,n,equations)
        possible= reconstruction(full[0],P**n,bound)
        assert cf_candidates(full[0],P**n,bound) == (set() if possible is None else {possible})
        rows.append((v[0],v[1],full[0],str(possible)))
    return regular,rows


if __name__=='__main__':
    import sys
    from pathlib import Path
    sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'phase_02'))
    from experiments import canonical_points,direct_check,full_orbits
    canonical=canonical_points(400)
    assert canonical==direct_check(400)
    seeds=sorted(p for p in full_orbits(canonical) if p[1]>=0)
    assert len(canonical)==18 and len(seeds)==36 and len(full_orbits(canonical))==70
    total=regular=killed=0
    empty=[]
    for seed in seeds:
        reg,rows=analyse(seed,60,10**30)
        assert all((row[-1]==0 if row[2]=='singular' else row[-1]=='None') for row in rows)
        total+=len(rows)
        regular+=reg
        killed+=len(rows)-reg
        if reg==0:
            empty.append(seed)
        print(seed,'regular',reg,'total',len(rows))
        for row in rows:
            print(*row)
    print('initial',total,'regular',regular,'inconsistent mod 13^2',killed,'empty seeds',empty)
