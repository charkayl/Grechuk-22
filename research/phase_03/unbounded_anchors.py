"""Certify absence of rational anchored h using an absolute coefficient bound and Newton doubling."""
import argparse
import json
import sys
from pathlib import Path
try:
    from gmpy2 import mpz as integer
except ImportError:
    integer=int
from anchor_height import bound_for
from anchor_lifts import (P, mul, add, scale, normalized_possibilities, inverse_jacobian,
                         normalized_residual, singular_first_digit, reconstruction, cf_candidates)


def cleared(seed,v,m):
    x,y,z=seed
    r,t,g0,g1,q0,q1,q2,w=v
    r2=r*r%m
    r3=r2*r%m
    T=[-2*r,3*r2,2-r3]
    L=[1,-3*r,3*r2,2-r3]
    def evaluate(f):
        a=0
        for b in reversed(f):
            a=(a*t+b)%m
        return a
    l=evaluate(L)
    n=(evaluate(T)-x)%m
    J=add(scale(r3-2,L),scale(-3*r2,T),[r3+4])
    gg=mul([g0,g1,1],[g0,g1,1],m)
    c=add(scale(pow(l,3,m),J),scale(3*n*l*l%m,mul(T,T,m)),scale(-3*n*n*l%m,mul(T,L,m)),
          scale(pow(n,3,m),mul(L,L,m)),scale(-z*z*l%m,L),scale(-z*l*l%m,mul(gg,[q0,q1,q2],m)))
    return [a%m for a in c[1:]]+[(y-(g0+g1*t+t*t)*w)%m,(q0+q1*t+q2*t*t-w*w)%m]


def solve_local(columns,rhs,m):
    rows=[list(row)+[b] for row,b in zip(zip(*columns),rhs)]
    for j in range(len(rows)):
        i=next(i for i in range(j,len(rows)) if rows[i][j]%P)
        rows[i],rows[j]=rows[j],rows[i]
        u=pow(rows[j][j],-1,m)
        rows[j][j:]=[(u*a)%m for a in rows[j][j:]]
        for i,row in enumerate(rows):
            if i!=j:
                c=row[j]
                row[j:]=[(a-c*b)%m for a,b in zip(row[j:],rows[j][j:])]
    return [row[-1] for row in rows]


def doubled_lift(seed,v,bound,equations=cleared,original=None):
    m=integer(P)
    v=list(map(integer,v))
    exponent=1
    need=2*bound*bound
    while m<=need:
        mm=m*m
        f=equations(seed,v,mm)
        assert all(b%m==0 for b in f)
        rhs=[-b//m%m for b in f]
        cols=[]
        for j in range(len(v)):
            w=v[:]
            w[j]+=m
            vals=equations(seed,w,mm)
            cols.append([((b-a)%mm)//m for a,b in zip(f,vals)])
        correction=solve_local(cols,rhs,m)
        v=[a+m*c for a,c in zip(v,correction)]
        m=mm
        exponent*=2
    assert not any(equations(seed,v,m))
    if original is not None:
        v=original(v)
    assert not any(normalized_residual(seed,v,m))
    v[0]%=m
    candidate=reconstruction(v[0],m,bound)
    assert cf_candidates(v[0],m,bound)==(set() if candidate is None else {candidate})
    return exponent,v[0],candidate


def certificate(seed):
    n,l,dl,prime,point,bound=bound_for(seed)
    rows=[]
    for v in normalized_possibilities(seed):
        if inverse_jacobian(seed,v,normalized_residual) is None:
            lifts=singular_first_digit(seed,v,normalized_residual)
            if lifts:
                raise ArithmeticError(('surviving singular class',seed,v,lifts))
            rows.append(dict(initial=v,status='empty mod 169'))
            continue
        exp,h,candidate=doubled_lift(seed,v,bound)
        rows.append(dict(initial=v,exponent=exp,h_hex=hex(h),
                         candidate=None if candidate is None else str(candidate)))
    return dict(seed=seed,degree=n,norm=str(l),derivative_norm=str(dl),prime=prime,
                specialization=point,bound_bits=bound.bit_length(),rows=rows)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('point',nargs='*',type=int)
    parser.add_argument('--all',action='store_true')
    parser.add_argument('--save',action='store_true')
    args=parser.parse_args()
    root=Path(__file__).resolve().parent
    if args.all:
        sys.path.insert(0,str(root.parent/'phase_02'))
        from experiments import canonical_points,full_orbits
        seeds=sorted(p for p in full_orbits(canonical_points(400))
                     if p[1]>0 and p[0] not in (-52,-2,0,26))
    else:
        if len(args.point)!=3:
            parser.error('provide x y z, or --all')
        seeds=[tuple(args.point)]
    certs=[]
    for seed in seeds:
        cert=certificate(seed)
        certs.append(cert)
        candidates=[row['candidate'] for row in cert['rows'] if row.get('candidate') is not None]
        print(seed,'bound bits',cert['bound_bits'],'surviving rational h',candidates,flush=True)
        if args.save:
            dest=root/('anchor_unbounded.json' if args.all else 'anchor_unbounded_example.json')
            part=dest.with_suffix('.partial')
            part.write_text(json.dumps(certs,separators=(',',':'))+'\n',encoding='utf-8')
            part.replace(dest)
