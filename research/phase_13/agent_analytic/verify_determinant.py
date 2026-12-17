"""Direct checks for Auxiliary_Determinant.md, using Python 3 integer arithmetic."""
from math import isqrt
from random import Random


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i:
            continue
        for d in (i, n // i) if i*i != n else (i,):
            yield d
            yield -d


def check_algebra():
    rng = Random(227)
    ctr = 0
    for n in range(-90, 91):
        for u in divisors(abs(n**3 + 2)):
            v = (n**3 + 2)//u
            for m in (0, n*n//u, rng.randrange(-10, 11)):
                r, s = n*n - m*u, v - m*n
                t, e = divmod(r*r + 2*n, u)
                assert e == 0
                d = m*t - s*s
                assert d != 0
                assert n*r + 2 == s*u and n*s - m*r == t and n*t - r*s == 2*m
                assert -u*u*d == r**3 - 2*n**3 + 6*n*r + 4
                assert n*d == 2*m*m - s*t and r*d == 2*m*s - t*t
                assert v*d == 2*m**3 - s**3
                assert u*d*d == 4*m**3 - 4*s**3 - 6*d*s + t**3
                assert (v-u)*d*d == (2*d-4)*m**3+(4-d)*s**3+6*d*s-t**3
                k = rng.randrange(-8, 9)
                assert d+3*k*t-3*k*k*r+k**3*u == (m+k)*(t-2*k*r+k*k*u)-(s-k*n)**2
                ctr += 1
    print('Algebra cases', ctr)


def check_branch(bound):
    ctr, out = 0, []
    for a in range(-bound, bound+1):
        f = 2*a*a + 1
        for b in divisors(f):
            ctr += 1
            m = f//b
            n, u, v = m*m - 2*a*b, m**3 - 8*a**3 - 6*a + 2*b**3, m**3 - 4*a**3
            assert u*v == n**3+2
            r = n*n - m*u
            assert v - m*n == 2*a and r*r+2*n == 2*b*u
            D = v-u
            assert D == 2*(2*a**3+3*a-b**3)
            if D < 0 or isqrt(D)**2 != D:
                continue
            y = isqrt(D)
            assert y % 2 == 0 and a % 2
            c = y//2
            assert abs(b) % 8 == 3 and abs(m) % 8 == 1
            assert (c*c-a) % b == 0 and (2*c**4+1) % (b*b) == 0
            assert (-n)**3+u*(u+y*y)==2
            out.append((a,b,m,-n,y,u))
    print('Branch cases', ctr, 'bound', bound)
    print('a b m x abs_y z')
    for row in out: print(*row)


if __name__ == '__main__':
    check_algebra()
    check_branch(3500)
