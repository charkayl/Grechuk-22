"""Small cross-checks for the stage comparison, using only Python's standard library."""
from fractions import Fraction as Q
from math import prod


def convolution(a, b, p=None):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c if p is None else [x % p for x in c]


def det_mod(rows, p):
    rows = [[v % p for v in row] for row in rows]
    result = 1
    for j in range(len(rows)):
        pivot = next((i for i in range(j, len(rows)) if rows[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            rows[pivot], rows[j] = rows[j], rows[pivot]
            result = -result
        a = rows[j][j]
        result = result*a % p
        for i in range(j+1, len(rows)):
            scale = rows[i][j] * pow(a, -1, p) % p
            rows[i] = [(x-scale*y) % p for x, y in zip(rows[i], rows[j])]
    return result % p


def contact():
    # Eight inputs exceed each of the degrees of the compared coordinate polynomials.
    for n in (Q(i, 2) for i in range(8)):
        h = 6*n
        y = (h**3-478)/26
        x = h*(y-1)/9
        z = (-y*y-16*y+44)/27
        assert (x,y,z) == ((72*n**4-168*n)/13, (108*n**3-239)/13,
                           (676-27*(4*n**3-5)**2)/169)
        assert x**3+z*(z+y*y) == 2
    p = 13
    cubes = {u**3 % p for u in range(p)}
    table = []
    for b,r in [(1,r) for r in range(p)] + [(0,1)]:
        w2 = (r**4+8*b**4) % p
        if not any(w*w % p == w2 for w in range(p)):
            continue
        k = (3*w2*w2-256*b**8) % p
        value = 2*r*(k-4*(r**4-8*b**4)*w2) % p
        assert b*k % p == 0 and value not in cubes
        table.append((b,r,value))
    points = {(x,y) for x in range(p) for y in range(p) if (y*y-x**3+2*x) % p == 0}

    def plus(a,b):
        if a is None or b is None:
            return b if a is None else a
        x,y = a
        u,v = b
        if u == x and (y+v) % p == 0:
            return None
        m = ((3*x*x-2)*pow(2*y,-1,p) if a == b else (v-y)*pow(u-x,-1,p)) % p
        w = (m*m-x-u) % p
        return w, (m*(x-w)-y) % p

    g,t = (12,12),(0,0)
    assert plus(g,g) == (12,1) and plus((12,1),t) == (2,2)
    subgroup = {plus(a,b) for a in [None,g,plus(g,g)] for b in [None,t]}
    assert len(points)+1 == 18 and len(subgroup) == 6 and subgroup-{None} <= points
    print("contact: eight rational identity evaluations, primitive table", table)
    print("E(F13) size 18, image size 6")


def local_pell():
    p = 13
    h = [-8,0,1]
    h3 = convolution(convolution(h,h,p),h,p)
    x,y,z = [8,0,11,0,10,0,9], [0,9,0,7,0,10,0], [5,0,10,0,1,0,1]
    x2,y2,z2 = (convolution(a,a,p) for a in (x,y,z))
    terms = [convolution(x2,x,p), convolution(y2,z,p), convolution(z2,h3,p),
             convolution(convolution(h3,h3,p),h3,p)]
    assert all((a+b+c-2*d) % p == 0 for a,b,c,d in zip(*terms))
    assert (x[0]-h3[0]) % p == y[0] == (z[0]+h3[0]) % p == 0
    partials = [[3*v for v in x2], [2*v for v in convolution(y,z,p)],
                [2*v+w for v,w in zip(convolution(z,h3,p),y2)]]
    rows = [[poly[n-j] if 0 <= n-j < len(poly) else 0
             for poly in partials for j in range(7)] for n in range(19)]
    rows.extend([[int(j == k) for j in range(21)] for k in [7,14]])
    assert det_mod(rows,p) == 5
    print("local Pell: 19 coefficients, seed and Jacobian determinant 5 verified")


def other_legacy_claims():
    # The discriminant of E(s)-q Z(s) is quadratic in q.
    for q in (0, 1, 2):
        a = 11232 + 432*q
        b = -50544 - 1080*q
        c = 57122 - q
        assert b*b-4*a*c == 1168128*(q-1)*(q+10)
    for k in range(7):
        assert (k**18-6016*k**12-2424832*k**6+131072) % 7
        assert (k**24-3222*k**18-941031*k**12-228096*k**6-442368) % 7

    def signed_cube(n):
        high = 1
        while high**3 < abs(n):
            high *= 2
        low = 0
        while low < high:
            mid = (low+high)//2
            if mid**3 < abs(n):
                low = mid+1
            else:
                high = mid
        if low**3 == abs(n):
            return low if n >= 0 else -low
        return None

    starts = {}
    for z in range(-36, 37):
        if not z or 36 % z:
            continue
        multiple = 3*abs(2-z*z)
        for y in range(1, multiple+1):
            if multiple % y:
                continue
            x = signed_cube(2-z*z-z*y*y)
            if x is None:
                continue
            slope = Q(-3*x*x, 2*z*y)
            x2 = -2*x-z*slope*slope
            if x2.denominator == 1:
                starts[x,y,z] = x2,-y-slope*(x2-x),z
    assert starts == {(0,1,-2):(0,-1,-2), (0,1,1):(0,-1,1), (-2,3,1):(0,1,1)}
    print("factor rescaling, linear quotient exclusion and all integral doubling starts verified")


def degree_nine():
    admissible = set()
    for x in range(6,9):
        for y in range(1,10):
            for z in range(1,10):
                if (y == 9) == (z == 9):
                    continue
                terms = [3*x, 2*y+z, 2*z]
                if terms.count(max(terms)) > 1:
                    admissible.add((x,y,z))
    assert admissible == {(6,b,9) for b in range(1,5)} | {(7,6,9),(7,9,3),(8,9,6)}
    print("degree-nine pole profiles verified")


def trim(poly):
    while poly and not poly[-1]:
        poly.pop()
    return poly


def gcd_mod(a,b,p):
    a,b = trim(a[:]), trim(b[:])
    while b:
        while len(a) >= len(b):
            d = len(a)-len(b)
            c = a[-1]*pow(b[-1],-1,p) % p
            for i,v in enumerate(b):
                a[d+i] = (a[d+i]-c*v) % p
            trim(a)
        a,b = b,a
    return [c*pow(a[-1],-1,p) % p for c in a] if a else []


def quartic_discriminant(coef,p):
    # Coefficients descend; resultant(F,F') / leading term. Quartic sign is +.
    derivative = [(4-i)*coef[i] for i in range(4)]
    rows = [[0]*i + coef + [0]*(2-i) for i in range(3)]
    rows += [[0]*i + derivative + [0]*(3-i) for i in range(4)]
    return det_mod(rows,p)*pow(coef[0],-1,p) % p


def select_example(p):
    # k=2, (a,b,c,d)=(0,1,0,-19). Coefficients are those of 8F.
    nodes = [i for i in range(p) if (2-i**3) % p][:13]
    if len(nodes) < 13:
        return None
    vals = []
    for t in nodes:
        e = (2-t**3) % p
        coeff = [511, 6*t-2424, 2888-1024*e-12*t*t, 2424*e, 512*e*e]
        vals.append(quartic_discriminant(coeff,p)*pow(e*e,-1,p) % p)
    poly = [0]*13
    for i,t in enumerate(nodes):
        basis = [1]
        others = nodes[:i]+nodes[i+1:]
        for u in others:
            basis = convolution(basis,[-u,1],p)
        c = vals[i]*pow(prod(t-u for u in others),-1,p)
        poly = [(v+c*w) % p for v,w in zip(poly,basis)]
    assert all(sum(a*t**j for j,a in enumerate(poly)) % p == v for t,v in zip(nodes,vals))
    derivative = [j*poly[j] % p for j in range(1,len(poly))]
    return trim(poly),gcd_mod(poly,derivative,p)


def split_anchor_slice():
    p, k = 13, 3
    nodes = list(range(p))
    bases = []
    for t in nodes:
        basis = [1]
        others = [u for u in nodes if u != t]
        for u in others:
            basis = convolution(basis, [-u, 1], p)
        inv = pow(prod(t-u for u in others), -1, p)
        bases.append([v*inv % p for v in basis])

    def odd_degree(poly):
        # Below characteristic p, the successive degree drops count roots
        # of multiplicity at least 1, 2, 3, ... . Their alternating sum counts odd roots.
        distinct = []
        while len(poly) > 1:
            deriv = [(j*poly[j]) % p for j in range(1,len(poly))]
            common = gcd_mod(poly, deriv, p)
            distinct.append(len(poly)-len(common))
            poly = common
        return sum(distinct[::2])-sum(distinct[1::2])

    invk = pow(k, -1, p)
    excluded = 0
    survivors = []
    for a in nodes:
        for b in range(1,p):
            for c in nodes:
                d = -37-a-c
                w = (a*invk-c-k**3) % p
                leading = (w*w-b*b*invk**3) % p
                if not leading:
                    excluded += 1
                    continue
                poly = [0]*13
                for t,basis in zip(nodes,bases):
                    e = 2-t**3
                    v = -(a*t+d)
                    coef = [leading, 2*v*w+b*b*(3*t*invk**2+1),
                            v*v+2*k**3*w*e-3*b*b*t*t*invk,
                            (2*k**3*v-b*b)*e,k**6*e*e]
                    value = quartic_discriminant(coef,p)*pow(e*e,-1,p) % p
                    poly = [(x+value*y) % p for x,y in zip(poly,basis)]
                assert len(trim(poly[:])) == 13
                degree = odd_degree(poly)
                if degree <= 4:
                    survivors.append((a,b,c,degree))
    assert excluded == 312
    assert survivors == [(1,3,1,4),(1,10,1,4)]
    print("split anchor k=3 mod 13: 2028 triples, 312 leading degeneracies,",
          len(survivors), "survive among 1716 good triples")
    print("survivors (a,b,c,odd degree):", survivors)


def anchor_residue(modulus, nodes, k, a, b, c):
    """Interpolate D_12 for the fixed seed (1,0,1) over a prime or prime-square ring."""
    d = -1-3*k-3*k*k-a-c
    invk = pow(k, -1, modulus)
    w = (a*invk-c-k**3) % modulus
    leading = (w*w-b*b*invk**3) % modulus
    result = [0]*13
    for t in nodes:
        e = 2-t**3
        v = -a*t-d
        aa = leading
        bb = 2*v*w+b*b*(3*t*invk**2+1)
        cc = v*v+2*k**3*w*e-3*b*b*t*t*invk
        dd = (2*k**3*v-b*b)*e
        ee = k**6*e*e
        # Classical quartic invariants; this route has no nonunit pivot divisions.
        i = (12*aa*ee-3*bb*dd+cc*cc) % modulus
        j = (72*aa*cc*ee+9*bb*cc*dd-27*aa*dd*dd-27*bb*bb*ee-2*cc**3) % modulus
        val = (4*i**3-j*j)*pow(27*e*e,-1,modulus) % modulus
        others = [u for u in nodes if u != t]
        basis = [1]
        for u in others:
            basis = convolution(basis, [-u,1], modulus)
        scale = val*pow(prod(t-u for u in others),-1,modulus)
        result = [(x+scale*y) % modulus for x,y in zip(result,basis)]
    return result


def verify_split_ramification():
    p = 13
    residue = anchor_residue(p,range(13),3,1,3,1)
    assert residue == [11,3,3,7,3,7,1,5,12,7,3,0,1]
    g = [10,2,10,1,1]
    assert gcd_mod(residue,[i*residue[i] % p for i in range(1,13)],p) == g
    divisor = convolution(g,g,p)
    remaining = residue[:]
    quotient = [0]*5
    for i in reversed(range(5)):
        quotient[i] = remaining[i+8]
        for j,c in enumerate(divisor):
            remaining[i+j] = (remaining[i+j]-quotient[i]*c) % p
    assert not any(remaining)
    assert gcd_mod(g,quotient,p) == [1]
    assert gcd_mod(quotient,[i*quotient[i] % p for i in range(1,5)],p) == [1]
    assert sum(c*2**i for i,c in enumerate(g)) % p == 0
    # At T=2 compute both F and the partial derivative fixing z.
    k,a,b,c,d,t = 3,1,3,1,-39,2
    invk = pow(k,-1,p)
    w = a*invk-c-k**3
    v,e,ep = -a*t-d,2-t**3,-3*t*t
    coeff = [k**6*e*e,(2*k**3*v-b*b)*e,v*v+2*k**3*w*e-3*b*b*t*t*invk,
             2*v*w+b*b*(3*t*invk**2+1),w*w-b*b*invk**3]
    partial_t = [2*k**6*e*ep,-2*k**3*a*e+(2*k**3*v-b*b)*ep,
                 -2*a*v+2*k**3*w*ep-6*b*b*t*invk,-2*a*w+3*b*b*invk**2]
    assert [x % p for x in coeff] == convolution([7,0,1],[7,0,1],p)
    assert [x % p for x in partial_t] == [1,12,8,2]
    partial_zz = [j*(j-1)*coeff[j] % p for j in range(2,5)]
    assert gcd_mod([7,0,1],partial_t,p) == gcd_mod([7,0,1],partial_zz,p) == [1]
    print("four simple roots with residual quartic",quotient,
          "and two distinct simple ramification points above T=2")
    mod17 = anchor_residue(17,[t for t in range(17) if (2-t**3) % 17][:13],3,1,3,1)
    assert gcd_mod(mod17,[i*mod17[i] % 17 for i in range(1,13)],17) == [1]


if __name__ == "__main__":
    contact()
    local_pell()
    other_legacy_claims()
    degree_nine()
    for p in [13,17,19,23,29,31,37]:
        hit = select_example(p)
        if hit and len(hit[0]) == 13 and hit[1] == [1]:
            print("asymmetric example: p =",p,"degree-12 coefficients low to high",hit[0],"gcd = 1")
            break
    else:
        raise AssertionError("no squarefree witness for the selected example")
    split_anchor_slice()
    verify_split_ramification()
