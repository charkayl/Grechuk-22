"""Exact spot checks for Irving_AP, Irving_Phase, Irving_Cubic.
Run with python -B verify_irving.py. The estimates themselves are in the proofs.
"""
from fractions import Fraction as F
from math import gcd
from random import Random


def check_ap(rng):
    trials = 0
    for _ in range(2000):
        a, b, c = rng.randrange(11, 400), rng.randrange(1, 8), rng.randrange(1, 60)
        q, C, B = a**3 - 2*b**3, b*b-a*c, 2*c*c-a*b
        E = 2*a*a*c+4*b*c*c-4*a*b*b
        u = a**3+2*b**3+4*c**3-6*a*b*c
        assert C*E == -a*b*u-B*q
        M = 6*rng.randrange(1, 51)
        if min(u, q) < 2 or gcd(q, M*C*(a*a+b*c)) > 1 or gcd(u, M) > 1:
            continue
        r = rng.randrange(M)
        k = (-B*pow(C, -1, u)) % u
        assert (q*k-E) % u == 0 and (k**3+2) % u == 0
        n = r + M*((k-r)*pow(M, -1, u) % u)
        z = F(n, M*u)
        v = -F((E-r*q)*pow(u, -1, M*q), M*q) + F(E, M*q*u)
        w = F(-((E-r*q)*pow(u*q, -1, M)), M)+F(a*b*pow(C*M, -1, q),q)+F(E,M*q*u)
        assert (z-v).denominator == (z-w).denominator == 1
        trials += 1
    return trials


def check_cubic(rng):
    trials = 0
    for _ in range(500):
        b, c = rng.randrange(3000, 4000), rng.randrange(1000, 1100)
        d = b**3 - 2*c**3
        if gcd(6*b*c,d) > 1:
            continue
        R = b**2*pow(c,-1,d) % d
        m = 4*d//5
        while gcd(m*(3*m*R-c),d)>1:
            m += 1
        t = (R-c*pow(m,-1,d)) % d+80*d
        P = c*t*t+b*b*t-4*b*c*c
        u = t**3-6*b*c*t+2*b**3+4*c**3
        assert gcd(u,d)==1 and (m*u+P) % d == 0
        assert (u-(t-R)**2*(t+2*R)) % d == 0
        assert (P-c*(t-R)*(t+2*R)) % d == 0
        n = (m*u+P)//d
        assert (n**3+2) % u == 0
        trials += 1
    return trials


def check_special():
    for b in range(1,1000):
        t = b*(20_000_000+b)+1
        u = t**3-2*b**3
        n = (u-t)//b
        assert u == n*b+t and (n**3+2) % u == 0
        assert 4*b**3*((n**3+2)//u-u)-(2*u-3*t-b**3)**2 == 3*t*t-6*b**3*t-b**6-4
        c = t*t-b
        U = 4*c**3-6*t*c+2*t**3+1
        B = 2*c**2-t
        assert B**3-2*b**3 == (2*c**3-t**3)*U and B**2-c*U == b*(1-2*t*c)
        assert ((U-B)//b)**3 % U == U-2


def check_exponents():
    d = F(1,321)
    xi = (1+2*d)*(3-F(1,14)+d/2)/3+7*d/2
    assert 1-xi-3*d/2 > F('0.00162')
    assert 7*d/4 < 2*d-F('.0005')
    assert (1+2*d)/6 - F('18.5')*d-F('.0005') > F('.109')
    assert 9*d+6*F('16.5')*d+F('.0075') < F('.344')
    for lam in d, 2*d:
        omega = (1+lam)/3
        assert lam/2+omega-F('.4') < -F('.06')
        assert omega-F('.3')-7*d-F('.0001') > F('.012')
        floor4 = -F('.3')+5*lam/2
        assert floor4 > -F('.293') and floor4+F('.0183')+21*d < -F('.200')
        assert omega-lam-7*d-F('.005') > F('.302')
        assert F('.095')+3*lam/2+21*d < F('.170')


if __name__ == '__main__':
    rng = Random(220013)
    print("AP CRT tests",check_ap(rng))
    print("Cubic congruence tests",check_cubic(rng))
    check_special()
    print("Cubic special and sextic identity tests",999)
    check_exponents()
    print("Exponent checks passed")
