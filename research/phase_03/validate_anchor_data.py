"""Independent divisor enumeration and short-vector verification of the archived large residues."""
import json
from itertools import product
from math import isqrt
from pathlib import Path
from flint import fmpz,fmpz_mat
from anchor_height import bound_for
from anchor_lifts import (normalized_possibilities,normalized_residual,
                          inverse_jacobian,singular_first_digit)
from unbounded_anchors import integer,solve_local
from additional_anchors import ROOT,EXCEPTIONAL,canonical_points,full_orbits


def independently_enumerate():
    out=set()
    for x in range(-4000,4001):
        n=x**3-2
        factors=fmpz(abs(n)).factor()
        ds=[1]
        for p,e in factors:
            ds=[d*int(p)**i for d in ds for i in range(int(e)+1)]
        for d in ds:
            for u in [-d,d]:
                v=n//u
                if u+v<0:continue
                y=isqrt(u+v)
                if y*y==u+v:out.add((x,y,-u))
    return out


def shortest_square(residue,modulus):
    M=fmpz(modulus);R=fmpz(residue)
    red=fmpz_mat([[1,R],[0,M]]).lll()
    u,v=red[0,0],red[0,1]
    x,y=red[1,0],red[1,1]
    assert (v-R*u)%M==0 and (y-R*x)%M==0 and abs(u*y-v*x)==M
    # Exact Gauss reduction; correctness does not depend on numerical LLL tolerances.
    while True:
        if u*u+v*v>x*x+y*y:u,v,x,y=x,y,u,v
        norm=u*u+v*v
        dot=u*x+v*y
        if 2*abs(dot)<=norm: return norm
        q=(2*dot+norm)//(2*norm)
        x,y=x-q*u,y-q*v


def fixed_first_coordinate(row,seed):
    # Reconstruct the other seven unknowns from the saved h, instead of lifting h.
    P=13
    h=integer(int(row['h_hex'],16))
    initial=row['initial']
    vars_=list(map(integer,initial[1:]))
    f=normalized_residual(seed,initial,P*P)
    deriv=[]
    for j in range(1,8):
        w=initial[:];w[j]+=P
        other=normalized_residual(seed,w,P*P)
        deriv.append([((b-a)%(P*P))//P for a,b in zip(f,other)])
    choice=None
    for omitted in range(8):
        keep=[j for j in range(8) if j!=omitted]
        matrix=fmpz_mat([[col[i] for col in deriv] for i in keep])
        if int(matrix.det())%P:
            choice=keep;break
    assert choice is not None
    limit=P**row['exponent']; m=integer(P)
    while m<limit:
        mm=m*m
        w=[h%mm,*vars_]
        f=normalized_residual(seed,w,mm)
        assert all(not f[i]%m for i in choice)
        cols=[]
        for j in range(1,8):
            tmp=w[:];tmp[j]+=m
            vals=normalized_residual(seed,tmp,mm)
            cols.append([((vals[i]-f[i])%mm)//m for i in choice])
        dx=solve_local(cols,[-f[i]//m%m for i in choice],m)
        vars_=[a+m*b for a,b in zip(vars_,dx)]
        m=mm
    assert m==limit and not any(normalized_residual(seed,[h,*vars_],m))


def main():
    seeds=independently_enumerate()
    assert seeds=={s for s in full_orbits(canonical_points(4000)) if s[1]>=0}
    assert len(seeds)==76 and len(full_orbits(canonical_points(4000)))==150
    small_empty={s for s in seeds if s[0] in (-52,-2,0,26)}
    old_zero_y={s for s in seeds if s[1]==0}
    assert len(small_empty)==10 and len(old_zero_y)==2
    dyadic={s for s in seeds if s[0]%8==0 and s[1]%2 and s[2]%8==1}
    assert len(dyadic)==8
    for s in small_empty:
        assert all(not singular_first_digit(s,v,normalized_residual)
                   for v in normalized_possibilities(s))
    seen=set()
    branches=charts=0
    dyadic_checks=0
    bits=[];exponents=[]
    for name in ['anchor_unbounded.json','singular_unbounded.json','additional_anchors.json']:
        dataset=json.loads((ROOT/name).read_text())
        for d in dataset:
            s=tuple(d['seed'])
            assert s in seeds and s not in seen
            seen.add(s)
            assert {tuple(r['initial']) for r in d['rows']}=={tuple(v) for v in normalized_possibilities(s)}
            for row in d['rows']:
                v=row['initial']
                if 'status' in row:
                    assert not singular_first_digit(s,v,normalized_residual)
                elif 'chart' not in row:
                    assert inverse_jacobian(s,v,normalized_residual) is not None
            if 'norm' not in d:
                assert all(r['status']=='empty mod 169' for r in d['rows'])
                continue
            n=d['degree']
            bound=fmpz(d['norm'])**(n-1)*fmpz(d['derivative_norm'])**n
            assert bound.bit_length()==d['bound_bits']
            if s in dyadic:
                assert bound_for(s)==(n,int(d['norm']),int(d['derivative_norm']),
                                      d['prime'],d['specialization'],int(bound))
            bits.append(d['bound_bits'])
            for r in d['rows']:
                if 'status' in r:continue
                if 'chart' in r:
                    assert s in EXCEPTIONAL
                    charts+=len(r['chart'])
                for v in r.get('chart',[r]):
                    exp=v['exponent'];m=fmpz(13)**exp
                    rr=int(v['h_hex'],16)
                    assert 0<=rr<m and m>2*bound**2
                    assert shortest_square(rr,m)>2*bound**2
                    if s in dyadic:
                        assert 'chart' not in r
                        fixed_first_coordinate(v,s)
                        dyadic_checks+=1
                    exponents.append(exp)
                    branches+=1
    assert seen==seeds-small_empty-old_zero_y
    print('76 nonnegative-y seeds, 150 signed seeds; disjoint certificate coverage',len(seen),10,2)
    print('short-vector certificates',branches,'on exceptional charts',charts)
    print('bound bits',min(bits),max(bits),'exponents',sorted(set(exponents)))
    assert (branches,charts,dyadic_checks)==(142,6,14)
    print('all 14 surviving branches after dyadic screening rechecked with h fixed at full precision')


if __name__=='__main__':
    main()
