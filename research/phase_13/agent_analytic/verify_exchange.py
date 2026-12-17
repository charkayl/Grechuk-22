"""Exact rational checks for Matrix_Exchange.md. Python standard library only."""
from fractions import Fraction as F


def val2(n):
    assert n != 0
    low = lambda k: (k & -k).bit_length() - 1
    return low(n.numerator) - low(n.denominator)


class Quadratic:
    """A+B*e for e^2=y^2*e+2."""
    y = F(8)

    def __init__(self, a, b=0):
        if isinstance(a, Quadratic):
            self.a, self.b = a.a, a.b
        else:
            self.a, self.b = F(a), F(b)

    def __eq__(self, other):
        other = Quadratic(other)
        return self.a == other.a and self.b == other.b

    def __add__(self, other):
        other = Quadratic(other)
        return Quadratic(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Quadratic(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        other = Quadratic(other)
        return Quadratic(self.a * other.a + 2 * self.b * other.b,
                         self.a * other.b + self.b * other.a + self.y**2 * self.b * other.b)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Quadratic(other)
        conjugate = Quadratic(other.a + self.y**2 * other.b, -other.b)
        norm = other * conjugate
        assert norm.b == 0 and norm.a != 0
        return self * conjugate * (1 / norm.a)

    def __pow__(self, degree):
        assert degree in (2, 3)
        return self*self if degree == 2 else self*self*self


def recover(m, s, t):
    d = m*t - s*s
    assert d != 0
    return (2*m*m - s*t)/d, (2*m**3 - s**3)/d


def check_seeds():
    for y, n, u, S, R in ((8, 7, 5, 2, -6), (32, 1759, 73263, 0, -16),
                          (64, -161, -2193, 16, -20)):
        assert u*(u+y*y) == n**3 + 2
        assert R**3 == 2*(S**3 + 6*S - 2*y*y)
        N, V = recover(F(S*S+2, R), F(S), F(R))
        assert V*(V-y*y) == N**3 + 2
        if y == 8:
            assert N == n and V == -u
        if y == 32:
            assert N == F(1, 4*2**4)
        print(f"seed y={y}, T has n={N}, v={V}")


def check_orbit():
    n, W, y = F(7), F(74), Quadratic.y
    e = Quadratic(0, 1)
    Delta = 2*e-y*y
    c = Delta-y*y
    b = (e-2)/(-6)
    for j in range(6):
        assert val2(n) == -2*j
        assert W*W == 4*n**3 + y**4 + 8
        assert c*b**3 == (-W-Delta)/2
        slope = 6*n*n/W
        mu = W - slope*n
        N = slope*slope/4 - 2*n
        W1 = slope*N + mu
        z0 = -(mu-Delta)*b/(2*n)
        v = (W+y*y)/2
        u = v-y*y
        V = (W1+y*y)/2
        assert c*z0**3 == (v-e)*(V-e)
        r = 1/z0.b
        s = -z0.a/z0.b
        m = (v-s)/n
        a = n*n-m*u
        t = (a*a+2*n)/u
        d = m*t-s*s
        assert r**3 == 4-2*d
        assert recover(m, s, t) == (n, v)
        assert recover(t/r, s, r*m) == (N, V)
        assert val2(N) == -2*(j+1)
        if j == 0:
            print(f"first exchange m={m}, s={s}, t={t}, r={r}, d={d}, n1={N}, W1={W1}")
        print(f"step {j+1}, n denominator bits={N.denominator.bit_length()}, v2(n)={val2(N)}")
        b = (-mu-Delta)/(2*c*b**2)
        assert c*b**3 == (-W1-Delta)/2
        n, W = N, W1


if __name__ == "__main__":
    check_seeds()
    check_orbit()
