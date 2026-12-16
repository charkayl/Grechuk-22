"""Check the PARI certificate with rational polynomials, using only FLINT arithmetic."""
import json
from pathlib import Path
from flint import fmpq, fmpq_poly, fmpz_poly

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / 'algebraic_sextic.json').read_text())
BASE = fmpq_poly(DATA['base'])
C = fmpq_poly([0, 1])


def field(vector):
    assert len(vector) == 28
    return fmpq_poly([fmpq(x) for x in vector])


def sturm_count(poly, a, b):
    chain = [poly, poly.derivative()]
    while chain[-1].degree() > 0:
        remainder = -(chain[-2] % chain[-1])
        if not remainder:
            break
        chain.append(remainder / abs(remainder.leading_coefficient()))
    def changes(t):
        values = [p(t) for p in chain]
        signs = [v > 0 for v in values if v]
        return sum(x != y for x, y in zip(signs, signs[1:]))
    assert poly(a) and poly(b)
    return changes(a) - changes(b)


def evaluate(poly, arg):
    value = fmpq_poly([])
    for a in reversed(poly):
        value = (value * arg + a) % BASE
    return value


def main():
    archive = ROOT.parent / 'phase_01'
    def fiber(name, index):
        terms = json.loads((archive / name).read_text())[index]['terms']
        values = [0] * 29
        for i, j, a in terms:
            values[i] += int(a)
        return fmpz_poly(values)
    f = fiber('PellCriticalFactors.json', 0)
    u = fiber('PellUniversalFactors.json', 1)
    assert BASE == f
    for polynomial in (f, u):
        assert polynomial.degree() == 28
        factors = polynomial.factor()[1]
        assert len(factors) == 1 and factors[0][1] == 1
    w = field(DATA['w'])
    assert not evaluate(u.coeffs(), w)
    print('Both degree-28 specializations irreducible; U(w,1) = 0 in Q[c]/f.')
    assert {row[2] for row in DATA['intervals']} == {-1, 1}
    for lo, hi, sign in DATA['intervals']:
        a, b = fmpq(lo), fmpq(hi)
        assert a < b and sturm_count(BASE, a, b) == 1
        assert sturm_count(w, a, b) == 0 and w(a) * sign > 0
        print('Sturm check', a, b, 'sign', sign)
    square = list(map(field, DATA['square']))
    quotient = list(map(field, DATA['quotient']))
    q0, q1, q2 = quotient
    assert square[2] == 1 and q2 and (q1*q1 - 4*q0*q2) % BASE
    # Use the ORIGINAL surface in t. The difference has degree at most 9.
    # k^2 = w. The product z*y^2 equals L(t)*Phi(-2t-3)/8.
    for t in range(10):
        v = -2*t-3
        phi = (evaluate(square, v)**2 * evaluate(quotient, v)) % BASE
        ell = (1-t)**3+2*t**3
        x = -2 + 3*t + t*t - 8*C*ell
        assert not ((64*C**2*w*ell**2 + ell*phi/8 + x**3 - 2) % BASE)
    assert q2 == 64*C**3
    print('Separable quadratic; all 10 evaluation identities on the surface proved exactly.')


if __name__ == '__main__':
    main()
