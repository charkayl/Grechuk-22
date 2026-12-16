"""Certificate for a fixed F_13 polynomial exclusion. Pure Python, no CAS.

Coefficients of polynomials are in increasing order. The degree partitions,
normalization, and completeness proof are in Mathematical_Relationships.md.
"""
from itertools import product

P = 13
ONE = (1, 0, 0)
THETA = (0, 1, 0)
ZERO = (0, 0, 0)
K = list(product(range(P), repeat=3))
SQUARES = {i*i % P for i in range(P)}
INV_TWO = pow(2, -1, P)


def add(a, b):
    return tuple((x+y) % P for x,y in zip(a,b))


def scale(k, a):
    return tuple(k*x % P for x in a)


def mul(a, b):
    u,v,w = a
    x,y,z = b
    return ((u*x+2*v*z+2*w*y) % P, (u*y+v*x+2*w*z) % P,
            (u*z+v*y+w*x) % P)


def frob(a):
    return a[0], 3*a[1] % P, 9*a[2] % P


def inv(a):
    cofactor = mul(frob(a), frob(frob(a)))
    norm = mul(a, cofactor)
    assert norm[1:] == (0,0) and norm[0]
    return scale(pow(norm[0], -1, P), cofactor)


def norm_polynomial(poly):
    result = [ONE]
    for _ in range(3):
        nxt = [ZERO]*(len(result)+len(poly)-1)
        for i,a in enumerate(result):
            for j,b in enumerate(poly):
                nxt[i+j] = add(nxt[i+j], mul(a,b))
        result = nxt
        poly = [frob(a) for a in poly]
    assert all(a[1:] == (0,0) for a in result)
    return [a[0] for a in result]


def leading_reps(degree):
    covered, reps = set(), []
    for k in range(1,P):
        if k not in covered:
            reps.append(k)
            covered.update(k*pow(u,degree,P) % P for u in range(1,P))
    return reps


def polynomial_product(a, b):
    result = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            result[i+j] += x*y
    return [v % P for v in result]


def factor_complement(x, monic):
    f = [(-v) % P for v in polynomial_product(polynomial_product(x,x),x)]
    f[0] = (f[0]+2) % P
    out = [0]*(len(f)-len(monic)+1)
    for i in reversed(range(len(out))):
        out[i] = f[i+len(monic)-1] % P
        for j,v in enumerate(monic):
            f[i+j] -= out[i]*v
    assert all(v % P == 0 for v in f)
    return out


def values(poly):
    return [sum(v*pow(t,i,P) for i,v in enumerate(poly)) % P for t in range(P)]


def is_square(poly):
    while poly and poly[-1] == 0:
        poly.pop()
    if not poly:
        return True
    if len(poly) % 2 == 0 or poly[-1] not in SQUARES:
        return False
    m = (len(poly)-1)//2
    root = [0]*(m+1)
    root[m] = next(i for i in range(1,P) if i*i % P == poly[-1])
    inv2 = pow(2*root[m],-1,P)
    for k in range(1,m+1):
        mid = sum(root[m-j]*root[m-k+j] for j in range(1,k))
        root[m-k] = (poly[2*m-k]-mid)*inv2 % P
    return polynomial_product(root,root) == poly


def test_pair(x, divisor):
    other = factor_complement(x,divisor)
    dvals, evals = values(divisor), values(other)
    for u in range(1,P):
        v = pow(u,-1,P)
        if any((v*e-u*d) % P not in SQUARES for d,e in zip(dvals,evals)):
            continue
        size = max(len(other),len(divisor))
        gap = [0]*size
        for i,e in enumerate(other):
            gap[i] += v*e
        for i,d in enumerate(divisor):
            gap[i] -= u*d
        if is_square([c % P for c in gap]):
            raise AssertionError(("unexpected solution",x,divisor,u))


def cubic_side(degree):
    count = 0
    for a in K:
        if a[1:] == (0,0):
            continue
        a2 = mul(a,a)
        powers = [ONE,a,a2]
        for _ in range(3,6):
            powers.append(mul(powers[-1],a))
        det = pow((a[1]*a2[2]-a[2]*a2[1]) % P,-1,P)
        divisor = norm_polynomial([scale(-1,a),ONE])
        for lead in leading_reps(degree):
            for mid in (range(P) if degree == 5 else (0,)):
                rhs = THETA
                if degree != 2:
                    rhs = add(rhs,scale(-lead,powers[degree]))
                rhs = add(rhs,scale(-mid,powers[3]))
                b = (rhs[1]*a2[2]-rhs[2]*a2[1])*det % P
                c = (a[1]*rhs[2]-a[2]*rhs[1])*det % P
                low = (rhs[0]-b*a[0]-c*a2[0]) % P
                if degree == 2:
                    if b or c != lead:
                        continue
                    x = [low,b,c]
                elif degree == 3:
                    if c:
                        continue
                    x = [low,b,c,lead]
                else:
                    x = [low,b,c,mid,0,lead]
                count += 1
                test_pair(x,divisor)
    return count


def quartic_side():
    count = 0
    for lead in leading_reps(4):
        shift = scale(pow(lead,-1,P),THETA)
        for s in K:
            s2 = mul(s,s)
            reciprocal = inv(s) if s != ZERO else None
            for p in range(P):
                total = add((p,0,0),s2)
                if s == ZERO:
                    candidates = ((0,u,add(total,scale(-1,u))) for u in K)
                else:
                    def quadratics():
                        for q in range(P):
                            diff = scale(q,reciprocal)
                            u = scale(INV_TWO, add(total, scale(-1, diff)))
                            v = scale(INV_TWO, add(total, diff))
                            yield q, u, v
                    candidates = quadratics()
                for q,u,v in candidates:
                    r = add(mul(u,v),shift)
                    if r[1:] != (0,0):
                        continue
                    x = [lead*r[0] % P,lead*q % P,lead*p % P,0,lead]
                    divisor = norm_polynomial([u,s,ONE])
                    count += 1
                    test_pair(x,divisor)
    return count


if __name__ == "__main__":
    assert pow(2,4,P) == 3 and 2 not in SQUARES
    assert mul(mul(THETA,THETA),THETA) == (2,0,0)
    assert {u**3 % P for u in range(P)} == {0,1,5,8,12}
    for root in ([0], [1, 2, 8], [4, 0, 3, 2, 0, 6, 1]):
        square = polynomial_product(root, root)
        assert is_square(square[:])
        if len(root) > 1:
            assert not is_square([2 * v % P for v in square])
    expected_counts = [0, 26, 504, 9360, 28392]
    for d, expected in enumerate(expected_counts, start=1):
        if d == 1:
            count = 0
        elif d == 4:
            count = quartic_side()
        else:
            count = cubic_side(d)
        assert count == expected, (d, count, expected)
        print(f"degree {d}: {count} normalized polynomial/factor pairs, zero square gaps",flush=True)
