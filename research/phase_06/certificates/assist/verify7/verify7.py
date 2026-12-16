#!/usr/bin/env python3
"""Independent F_7 checks for checkpoint 02.

Standard-library-only polynomial arithmetic; no imports from project scripts.
Polynomials are coefficient lists in increasing degree order.
"""
from itertools import product, combinations

p = 7

def trim(a):
    a = [x % p for x in a]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a

def add(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])

def scale(a, c):
    return trim([c*x for x in a])

def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return trim(out)

def power(a, n):
    out = [1]
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n >>= 1
    return out

def is_square_poly(g):
    """Return one square root if g is a polynomial square over F7; else None."""
    g = trim(g)
    if g == [0]:
        return [0]
    m = len(g)-1
    if m % 2:
        return None
    n = m//2
    roots = [r for r in range(p) if r*r % p == g[m] % p]
    for lead in roots:
        if lead == 0:
            continue
        w = [0]*(n+1)
        w[n] = lead
        inv2lead = pow(2*lead, -1, p)
        for j in range(n-1, -1, -1):
            degree = n+j
            known = 0
            for i in range(j+1, n+1):
                k = degree-i
                if j < k <= n:
                    known += w[i]*w[k]
            w[j] = ((g[degree] if degree < len(g) else 0)-known)*inv2lead % p
        if mul(w, w) == g:
            return trim(w)
    return None

def rhs(x, y):
    # W^2 = 2 - x^3 + y^4/4 in F_7; inverse(4)=2.
    return add(add([2], scale(power(x, 3), -1)), scale(power(y, 4), 2))

def poly_tuple(a, n):
    return tuple((a[i] if i < len(a) else 0) % p for i in range(n))

def enum_xy(degx, degy):
    """For (2,1),(4,1),(4,2): x_(d-1)=0, x_d=+/-1, y exact degree."""
    xfree = [i for i in range(degx) if i != degx-1]
    yfree = list(range(degy))
    for leadx in (1, p-1):
        for lowx in product(range(p), repeat=len(xfree)):
            x = [0]*(degx+1)
            x[degx] = leadx
            for i,v in zip(xfree, lowx):
                x[i] = v
            for lowy in product(range(p), repeat=degy):
                for leady in range(1,p):
                    y = list(lowy) + [leady]
                    yield trim(x), trim(y)

def check_low_types():
    results=[]
    for dx,dy in ((2,1),(4,1),(4,2)):
        pairs=0; hits=[]
        for x,y in enum_xy(dx,dy):
            pairs += 1
            w=is_square_poly(rhs(x,y))
            if w is not None:
                # Explicitly substitute back, not merely trust the root routine.
                assert mul(w,w)==rhs(x,y)
                hits.append((x,y,w))
        results.append((dx,dy,pairs,hits))
    return results

def check_62():
    pairs=0; hits=[]
    # x(t)=a6*t^6+a4*t^4+a2*t^2+a0, a6=-s^2 != 0.
    # y(t)=eps*t^2+a1*t+a0, eps in {+1,-1}.
    neg_squares=sorted({(-s*s) % p for s in range(1,p)})
    for a6 in neg_squares:
        for a4,a2,a0 in product(range(p), repeat=3):
            x=[a0,0,a2,0,a4,0,a6]
            for eps in (1,p-1):
                for a1,b0 in product(range(p), repeat=2):
                    y=[b0,a1,eps]
                    pairs += 1
                    w=is_square_poly(rhs(x,y))
                    if w is not None:
                        assert mul(w,w)==rhs(x,y)
                        hits.append((trim(x),trim(y),w))
    return pairs,hits,neg_squares

def rank_and_minor(matrix):
    a=[row[:] for row in matrix]
    rows=len(a); cols=len(a[0])
    rank=0; pivots=[]
    for col in range(cols):
        pivot=next((r for r in range(rank,rows) if a[r][col] % p),None)
        if pivot is None:
            continue
        a[rank],a[pivot]=a[pivot],a[rank]
        inv=pow(a[rank][col] % p,-1,p)
        a[rank]=[(v*inv)%p for v in a[rank]]
        for r in range(rows):
            if r != rank and a[r][col] % p:
                factor=a[r][col] % p
                a[r]=[(a[r][j]-factor*a[rank][j])%p for j in range(cols)]
        pivots.append(col); rank+=1
        if rank==rows: break
    # Search row selections for a visible 7x7 certificate when applicable.
    certificate=None
    if cols == 7 and rank == 7:
        for chosen in combinations(range(rows),7):
            det=det_mod([[matrix[r][c] % p for c in range(cols)] for r in chosen])
            if det:
                certificate=(chosen,det)
                break
    return rank,pivots,certificate

def det_mod(m):
    a=[row[:] for row in m]
    n=len(a); det=1
    for c in range(n):
        r=next((r for r in range(c,n) if a[r][c]%p),None)
        if r is None: return 0
        if r!=c:
            a[r],a[c]=a[c],a[r]
            det=(-det)%p
        pivot=a[c][c]%p
        det=det*pivot%p
        inv=pow(pivot,-1,p)
        for rr in range(c+1,n):
            factor=a[rr][c]*inv%p
            for j in range(c,n):
                a[rr][j]=(a[rr][j]-factor*a[c][j])%p
    return det%p

def coeff(a,k):
    return a[k] % p if k < len(a) else 0

def tangent_matrix(P,Q,L):
    p2=power(P,2)
    cols=[scale(p2,3), scale([0]+p2,3), scale(power(Q,3),-1)]
    for j in range(4):
        cols.append(scale(([0]*j+L),2))
    return [[coeff(col,i) for col in cols] for i in range(8)]

def check_candidates():
    examples=[
        ([3,5,1,6],[5,1,1],[2,3,4,3,1]),
        ([6,6,3,6],[2,4,1],[0,6,3,0,1]),
    ]
    out=[]
    for P,Q,L in examples:
        P,Q,L=trim(P),trim(Q),trim(L)
        x=[0]*(2*len(P)-1)
        y=[0]*(2*len(Q)-1)
        for j,v in enumerate(P): x[2*j]=v
        for j,v in enumerate(Q): y[2*j]=v
        x,y=trim(x),trim(y)
        w=[0]*(2*len(L))
        for j,v in enumerate(L): w[2*j+1]=v
        w=trim(w) # u*L(u^2)
        lhs=add(add(power(x,3),power(w,2)),scale(power(y,4),-2))
        assert lhs == [2], (lhs,P,Q,L)
        M=tangent_matrix(P,Q,L)
        rank,pivots,certificate=rank_and_minor(M)
        out.append((P,Q,L,poly_tuple(w,10),rank,pivots,certificate,M))
    return out

if __name__ == '__main__':
    print('FIELD F_7; inverse(4)=2')
    for dx,dy,n,hits in check_low_types():
        print(f'case ({dx},{dy}): pairs={n}; square_hits={len(hits)}')
        for hit in hits: print('  HIT',hit)
    n,hits,leadset=check_62()
    print(f'case (6,2): pairs={n}; allowed_leading_x={leadset}; square_hits={len(hits)}')
    for hit in hits: print('  HIT',hit)
    for ix,(P,Q,L,W,rank,pivots,cert,M) in enumerate(check_candidates(),1):
        print(f'candidate {ix}: P={P} Q={Q} L={L} W={W}')
        print(f'  tangent_rank={rank}; pivots={pivots}; minor_rows={cert[0]}; determinant_mod7={cert[1]}')
        print('  tangent_matrix_rows=',M)



