"""Integer certificates for Sharp_Audit.md. Python standard library only."""
if not __debug__: raise SystemExit("Enable Python assertions")
from math import gcd, isqrt


def mul(a, b):
    z = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            z[i+j] += x*y
    return z


def check_H():
    p = 109
    assert all(p % k for k in range(2, isqrt(p)+1))
    F = [-1, 6, -12, 10]
    H = mul(mul(F, F), [x*(13-6*i) for i, x in enumerate(F)])
    H[6] += 108

    def rem(a, b):
        a = [x % p for x in a]
        while a and not a[-1]:
            a.pop()
        while len(a) >= len(b):
            u = a[-1]*pow(b[-1], -1, p) % p
            for i, t in enumerate(b):
                a[i-len(b)] = (a[i-len(b)]-u*t) % p
            while a and not a[-1]:
                a.pop()
        return a

    def power(x, e):
        out = [1]
        while e:
            if e % 2:
                out = rem(mul(out, x), H)
            x = rem(mul(x, x), H)
            e //= 2
        return out

    print("H", H)
    assert power([0, 1], p**9) == [0, 1]
    a, b = H, power([0, 1], p**3)
    b[1] -= 1
    while b:
        print("Euclidean divisor", b)
        a, b = b, rem(a, b)
    assert a == [55]


def crt(classes):
    r, m = 0, 1
    for y, k in classes:
        r += m*((y-r)*pow(m, -1, k) % k)
        m *= k
    assert all((r-y) % k == 0 for y, k in classes)
    return r, m


def sixth_root(n):
    a, b = 0, 1 << ((n.bit_length()+5)//6)
    while b-a > 1:
        t = (a+b)//2
        if t**6 <= n:
            a = t
        else:
            b = t
    return a


def check_new(beta100, tau100):
    # X=2^12000, lambda=1/200, beta=beta100/100, tau=tau100/100.
    X = 1 << 12000
    U = X << 60
    bound_d = 1 << (120*beta100)
    g = isqrt(isqrt((104*bound_d << 30)//100))
    while g % 2 or not g % 3:
        g -= 1
    c = g**4 + 3
    D = isqrt(bound_d)
    while gcd(D, 6*c) != 1:
        D -= 1
    d = D**2
    assert d <= bound_d and gcd(c, 6*d) == 1
    lift = g*D**3
    assert (lift**4+3*d**6) % c == 0
    lift -= (lift**4+3*d**6)*pow(4*lift**3, -1, c)
    H0, step = crt([(lift, c*c), (c**6, d**3), (5, 6)])
    start = (c*c*d**4) << (240*tau100-12000)
    H = start+(H0-start) % step
    assert start <= H <= 8*start and (H**4+3*d**6) % (c*c) == 0
    mod = c**3
    L0 = H*H*pow(d**4, -1, mod) % mod

    def F(L):
        r = (L-d*d*L**3)*pow(4*H, -1, mod) % mod
        u = (-3*r**3)*pow(L**3, -1, mod) % mod
        return (H+2*d**6*u-3*d**4*r) % mod

    assert F(L0) % (c*c) == 0
    L1 = (L0-F(L0)*2*H*pow(3*d**4, -1, c)) % mod
    assert F(L1) == 0
    residue, step = crt([(L1, mod), (pow(d, -1, H), H), (1, 2), (-H, 3)])
    center = -sixth_root(64*H**3*c*c*13*X//(30*d**8))
    L = center+(residue-center) % step
    assert L < 0 and (L**3-2*c**6*(4*H)**3) % 3 == 0
    K = (L**3-2*c**6*(4*H)**3)//3
    assert (L-3*d*d*K) % (4*H) == 0
    r = (L-3*d*d*K)//(4*H)
    assert (2*c**6-r**3) % K == 0
    u = (2*c**6-r**3)//K
    assert (d*d*u-r) % (c*c) == 0
    n = (d*d*u-r)//(c*c)
    assert (n**3+2) % u == 0
    v = (n**3+2)//u
    assert X < n <= 2*X and U < u <= 2*U
    J = H+2*d**6*u-3*d**4*r-c**6
    assert J % (2*c**3*d**3) == 0
    y = J//(2*c**3*d**3)
    s = v-u
    j = s-y*y
    assert y > 0 and 0 < j < y and isqrt(s) == y
    goal = 1 << (7860-720*beta100)
    assert goal//1000 < j < 1000*goal
    scale = (c*c) << (120*tau100)
    assert scale < r < 5*scale
    print("beta*100", beta100, "tau*100", tau100,
          "bit lengths n,u,abs(j)", n.bit_length(), u.bit_length(), (-j).bit_length())


if __name__ == '__main__':
    assert __debug__
    check_H()
    for B in [0, 1]:
        for T in [50, 53]:
            check_new(B, T)
    print('verified')
