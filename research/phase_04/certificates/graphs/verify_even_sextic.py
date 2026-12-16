"""Check the two sextic reductions at 5 and the full even-sextic histogram at 13.

Coefficients are stored in increasing order. The program needs only Python's
standard library and does not read input files.
"""

from collections import Counter
from itertools import product


def trim(coefficients):
    while coefficients and coefficients[-1] == 0:
        coefficients.pop()
    return coefficients


def multiply(left, right, prime):
    if not left or not right:
        return []
    answer = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            answer[i + j] = (answer[i + j] + x * y) % prime
    return trim(answer)


def divide(dividend, divisor, prime):
    remainder = trim([a % prime for a in dividend])
    quotient = [0] * max(0, len(remainder) - len(divisor) + 1)
    inverse_lead = pow(divisor[-1], -1, prime)
    while len(remainder) >= len(divisor):
        shift = len(remainder) - len(divisor)
        coefficient = remainder[-1] * inverse_lead % prime
        quotient[shift] = coefficient
        for i, value in enumerate(divisor):
            remainder[shift + i] = (remainder[shift + i] - coefficient * value) % prime
        trim(remainder)
    return trim(quotient), remainder


def gcd(left, right, prime):
    while right:
        left, right = right, divide(left, right, prime)[1]
    inverse_lead = pow(left[-1], -1, prime)
    return [a * inverse_lead % prime for a in left]


def derivative(coefficients, prime):
    return trim([i * coefficients[i] % prime for i in range(1, len(coefficients))])


def discriminant_polynomial(f, target_exponent, prime):
    cube = multiply(multiply(f, f, prime), f, prime)
    result = [(-4 * coefficient) % prime for coefficient in cube]
    result[0] = (result[0] + 8) % prime
    result[target_exponent] = (result[target_exponent] + 1) % prime
    return trim(result)


def monic_square_root(square, prime):
    if (len(square) - 1) % 2 or square[-1] != 1:
        return None
    degree = (len(square) - 1) // 2
    root = [0] * degree + [1]
    inverse_two = pow(2, -1, prime)
    for exponent in range(2 * degree - 1, degree - 1, -1):
        current_square = multiply(root, root, prime)
        root[exponent - degree] = (square[exponent] - current_square[exponent]) * inverse_two % prime
    return root if multiply(root, root, prime) == square else None


def verify_factorizations_at_five():
    prime = 5
    expected = {
        1: ([0, 0, 4, 0, 1, 0, 1, 0, 1], [2, 0, 1]),
        4: ([0, 0, 1, 0, 1, 0, 4, 0, 1], [2, 0, 4]),
    }
    for leading_coefficient, wanted in expected.items():
        f = [3, 0, 0, 0, 3, 0, leading_coefficient]
        discriminant = discriminant_polynomial(f, 4, prime)
        witnesses = []
        for constant, linear in product(range(prime), repeat=2):
            quadratic = [constant, linear, discriminant[-1]]
            quotient, remainder = divide(discriminant, quadratic, prime)
            if remainder:
                continue
            g = monic_square_root(quotient, prime)
            if g is not None:
                witnesses.append((g, quadratic))
        assert witnesses == [wanted]
        g, quadratic = witnesses[0]
        assert gcd(f, g, prime) == gcd(g, quadratic, prime) == [1]
        print(f"p=5 lc(f)={leading_coefficient} g={g} Q={quadratic} gcd(f,g)=gcd(g,Q)=1")


def odd_root_count_below_characteristic(polynomial, prime):
    """The alternating differences of degrees count the odd multiplicities."""
    assert 0 < len(polynomial) <= prime
    degree_sum = 0
    sign = 1
    while len(polynomial) > 1:
        repeated = gcd(polynomial, derivative(polynomial, prime), prime)
        degree_sum += sign * (len(polynomial) - len(repeated))
        sign = -sign
        polynomial = repeated
    return degree_sum


def verify_histogram_at_thirteen():
    prime = 13
    histogram = Counter()
    for leading_coefficient in range(1, prime):
        for constant, linear, quadratic in product(range(prime), repeat=3):
            cubic = [constant, linear, quadratic, leading_coefficient]
            polynomial = discriminant_polynomial(cubic, 2, prime)
            assert len(polynomial) == 10
            multiplicity_at_zero = next(i for i, value in enumerate(polynomial) if value)
            odd_nonzero = odd_root_count_below_characteristic(polynomial, prime) - multiplicity_at_zero % 2
            histogram[2 * odd_nonzero] += 1
    assert sum(histogram.values()) == (prime - 1) * prime**3
    assert histogram == {6: 24, 10: 174, 14: 2562, 18: 23604}
    print(f"p=13 even sextics={sum(histogram.values())} geometric odd-root histogram={dict(sorted(histogram.items()))}")


if __name__ == "__main__":
    verify_factorizations_at_five()
    verify_histogram_at_thirteen()