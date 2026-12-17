"""Exact coefficient tests by interpolation, and the mod 5 calculation."""
from math import gcd
from fractions import Fraction as F


def data(h):
    H=276119
    A=353736+3528*H**2*h**2
    B=553350+3608*H**2*h**2
    c=16002*h+272*H**2*h**3
    N=H**2-2*A**2+4*A*H*c**2
    V=H**3+6*A**2*H+8*A**3*c**2
    C=2*V-4*c*c*B**3
    assert 2*c*c*H**3 == 2*A**3+3*A*H**2-B**3
    assert 451*A-441*B == -306*H
    assert N*H**2 == (2*A*A+H**2)**2-2*A*B**3
    assert V*(V-4*c*c*B**3) == N**3+2*B**6
    assert C*C == 4*N**3+((2*c)**4+8)*B**6
    a,b,t = F(A,H), F(B,H), F(34*H*h,441)
    assert b == F(451,441)*a + F(34,49)
    assert c == t*(a-F(9,17))
    assert t*t == (1-F(451,441)**3/2)*(a-F(353736,H))
    return N,C


if __name__ == "__main__":
    assert gcd(276119,553350) == 1
    assert gcd(276675,1804*276119**2) == 1
    assert 451**2 + 2*306**2 == 390673
    # Identities have degree at most 24 after taking differences.
    for h in range(25):
        N,C=data(h)
        if 1 <= h <= 4:
            assert N%5 == 3 and C%5 == (2 if h in (1,4) else 0)
            residues=[(q**4-6*N*q*q+4*C*q-3*N*N)%5 for q in range(5)]
            assert 0 not in residues
            print(h,N%5,C%5,residues)
    print("identities of degrees <=24 verified at 25 distinct values")
