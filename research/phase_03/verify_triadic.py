"""Second check of the 3-adic faces, units and residue table, using the audit copies."""
from fractions import Fraction
from pathlib import Path
import json
from flint import fmpz_poly

REF = Path(__file__).resolve().parent.parent / 'pell_audit' / 'reference'


def v(a):
    a = int(a)
    assert a
    return next(i for i in range(a.bit_length()+1) if a % 3**(i+1))


def load(name, index, exponent):
    raw = json.loads((REF/name).read_text())[index]['terms']
    rows = {}
    for i,j,a in raw:
        rows.setdefault(exponent*i,[0]*29)[j] += int(a)
    return {i:fmpz_poly(c) for i,c in rows.items()}


def hull(rows, m, sign=None):
    # Work in H. For m=0 put H=+/-1+9q. This contains the entire cube disk.
    data = {}
    for i,p in rows.items():
        poly = p(fmpz_poly([sign,9])) if sign is not None else p
        for j,a in enumerate(poly.coeffs()):
            if a:
                data[i,j] = (v(a)+3*m*j, int(a)//3**v(a))
    minima = {i:min(value for (r,t),(value,_) in data.items() if r==i) for i in rows}
    slopes = {Fraction(minima[l]-minima[r],r-l) for l in minima for r in minima if r>l}
    faces = []
    for q in sorted(slopes,reverse=True):
        least = min(b+i*q for i,b in minima.items())
        face = {key for key,(b,a) in data.items() if b+q*key[0]==least}
        columns = {i for i,j in face}
        if len(columns)<2:
            continue
        for x in (min(columns),max(columns)):
            assert sum(i==x for i,j in face)==1
        if sign is not None:
            assert all(j==0 for i,j in face)
        faces.append((q,face))
    return data,faces


def verify_ray(rows, m, direction, expected):
    data,faces = hull(rows,m)
    assert [q for q,_ in faces] == [q for q,dq in expected]
    active = []
    for (q,face),(_,dq) in zip(faces,expected):
        speeds = {key:3*direction*key[1]+dq*key[0] for key in data}
        # All points on a face move together and keep minimum speed.
        assert {speeds[key] for key in face} == {min(speeds.values())}
        attainable = {(h,c) for h in [1,-1] for c in [1,-1]
                      if sum(data[i,j][1]*c**i*h**j for i,j in face)%3==0}
        if attainable:
            active.append((q,dq,attainable))
    return active


def check():
    M = load('PellCriticalFactors.json',0,1)
    U = load('PellUniversalFactors.json',1,2)
    Q = Fraction
    for sign in [-1,1]:
        data,faces = hull(U,0,sign)
        for q,face in faces:
            if q.denominator==1:
                assert all(sum(data[i,j][1]*k**i for i,j in face)%3 for k in [1,-1])
    isolated = verify_ray(U,-1,0,[(0,0),(Q(-1,3),0),(-1,0),(Q(-5,2),0)])
    assert all(q.denominator!=1 for q,dq,pairs in isolated)
    plus_m = verify_ray(M,1,1,[(4,3),(-1,-1)])
    plus_u = verify_ray(U,1,1,[(1,1),(-4,-3)])
    minus_m = verify_ray(M,-2,-1,[(7,3),(6,3),(5,3),(Q(22,5),Q(9,5)),(2,1)])
    minus_u = verify_ray(U,-2,-1,[(0,0),(Q(-1,2),0),(Q(-4,5),Q(-3,5)),
                                 (-2,-1),(-4,Q(-3,2))])
    assert [x[0] for x in plus_m+plus_u]==[4,-4]
    assert [x[0] for x in minus_m]==[7,6,5,Q(22,5)]
    assert minus_m[-1][2]=={(1,1),(-1,-1)}
    # The edge of order -1/2 stays nonintegral on the entire ray.
    assert [q for q,dq,pairs in minus_u if dq or q.denominator==1]==[Q(-4,5),-4]
    print('Independent supporting faces on both rays and both unit disks agree.')

    # Evaluate the unexpanded polynomials at all residues. H ranges over nonzero
    # multiples of 27, with 243 representing zero. Denominators are removed exactly.
    for H in range(27,244,27):
        a = 3*H
        left = [(i,int(p(H))*a**i) for i,p in M.items()]
        right = [(i,int(p(H))*a**(56-i)) for i,p in U.items()]
        assert all(c%a==0 for i,c in left)
        assert all(c%(a*a)==0 for i,c in right)
        Bs = [b for b in range(243) if sum(c//a*b**i for i,c in left)%243==0]
        Js = [j for j in range(1,243,3) if sum(c//(a*a)*j**i for i,c in right)%243==0]
        assert Bs==[(187-5*H)%243] and Js==[109]
        assert (-8*Bs[0]*Js[0]*(H-2)-22+H)%243==0
    print('All nine H residues mod 243 give the same B,J,s formulas.')

    # Use elimination of T and z from the singular quotient as an independent
    # necessary condition for the 150 seeds, followed by an exact t check.
    from additional_anchors import canonical_points,full_orbits
    seeds = full_orbits(canonical_points(4000))
    hits = set()
    for x,y,z in seeds:
        for h in range(0,243,3):
            s = 22-h**3
            if ((x**3-2)*s*s+(h**3-2)*z*z+(-3*h*h*x+h**3+4)*s*z)%243:
                continue
            for t in range(243):
                if (x+2*h-3*h*h*t-(2-h**3)*t*t)%243:
                    continue
                if (z-s*(1+t*(x-h)))%243==0:
                    hits.add((x,y,z))
                    break
    assert hits=={(26,y,z) for y in [19,-19] for z in [-58,-303]}
    print('Alternative quotient-coordinate test gives exactly', sorted(hits))


if __name__=='__main__':
    check()
