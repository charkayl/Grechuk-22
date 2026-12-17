"""Unrestricted direction classification at (0,1,1) and (0,-1,1)."""
if not __debug__: raise SystemExit("Enable Python assertions")
from math import isqrt
from secant import abc, exact


def units():
    found = []
    for i in range(56):
        for j in range(22):
            for k in range(25):
                if i**3+18*j**3+12*k**3-18*i*j*k == 1:
                    found.append((i, j, k))
    assert found == [(1, 0, 0), (55, 21, 24)]
    # theta^2=3 beta, beta^2=2 theta, theta*beta=6
    i, j, k = found[1]
    assert (i-18*k+18*j, j-3*i+6*k, k+3*i-9*j) == (1, 0, 0)
    print('unit box', found)


def principal():
    P = (0, 1, 1)
    lines = []
    for b in range(1, 100):
        bound = (3+isqrt(4*b+13))//2
        assert bound <= 12
        for n in range(-bound, bound+1):
            if 3*n == b:
                continue
            for e in [-1, 1]:
                cube = b**3-n*b*b+e
                assert abs(cube) < 110**3
                for a in range(-109, 110):
                    if a**3 != cube:
                        continue
                    d = (a, b, n-b)
                    assert abc(P, d) == (e, n*n, 3*n-b)
                    hit = exact(P, d)
                    if hit:
                        lines.append((d, hit))
    for c in range(-3, 4):
        d = (1, 0, c)
        hit = exact(P, d)
        if hit:
            lines.append((d, hit))
    print('all A!=0 through', P, 'including flex')
    for d, hit in lines:
        print(d, hit)
    assert len(lines) == 4


if __name__ == '__main__':
    assert __debug__
    units()
    principal()
