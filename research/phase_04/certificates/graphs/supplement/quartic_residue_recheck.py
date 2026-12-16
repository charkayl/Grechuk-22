from itertools import product


def multiply(left, right, prime):
    result = [0] * (len(left) + len(right) - 1)
    for i, left_coeff in enumerate(left):
        for j, right_coeff in enumerate(right):
            result[i + j] += left_coeff * right_coeff
    return [coefficient % prime for coefficient in result]


def trim(poly):
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def derivative(poly, prime):
    return trim([i * poly[i] % prime for i in range(1, len(poly))])


def gcd(left, right, prime, inverses):
    while right:
        if len(right) == 1:
            return [1]
        inverse = inverses[right[-1]]
        remainder = left[:]
        for shift in range(len(left) - len(right), -1, -1):
            factor = remainder[shift + len(right) - 1] * inverse % prime
            if factor:
                for i in range(len(right) - 1):
                    remainder[i + shift] = (remainder[i + shift] - factor * right[i]) % prime
        left, right = right, trim(remainder[:len(right) - 1])
    return left


def count_odd(poly, repeated, prime, inverses):
    assert len(poly) - 1 < prime
    count, sign = 0, 1
    while len(poly) > 1:
        count += sign * (len(poly) - len(repeated))
        poly, sign = repeated, -sign
        if len(poly) > 1:
            repeated = gcd(poly, derivative(poly, prime), prime, inverses)
    return count


def scan(prime, degree):
    cube_roots_of_one = [a for a in range(1, prime) if pow(a, 3, prime) == 1]
    leading_representatives = [
        a for a in range(1, prime)
        if a == min(a * root % prime for root in cube_roots_of_one)
    ]
    inverses = [0] + [pow(a, -1, prime) for a in range(1, prime)]
    examined = 0
    high_gcd = []
    exact_candidates = []
    for lead in leading_representatives:
        for tail in product(range(prime), repeat=degree):
            f = [*tail, lead]
            cube = multiply(multiply(f, f, prime), f, prime)
            poly = [-4 * a % prime for a in cube]
            poly[0] = (poly[0] + 8) % prime
            poly[4] = (poly[4] + 1) % prime
            repeated = gcd(poly, derivative(poly, prime), prime, inverses)
            repeated_degree = len(repeated) - 1
            examined += 1
            if 3 * degree - 2 * repeated_degree > 2:
                continue
            high_gcd.append((f, repeated_degree))
            if 3 * degree < prime:
                odd = count_odd(poly, repeated, prime, inverses)
                print(f'  f (ascending)={f}, gcd_degree={repeated_degree}, odd={odd}')
                if odd <= 2:
                    exact_candidates.append(f)
            else:
                print(f'  f (ascending)={f}, gcd_degree={repeated_degree}')
    print(f'p={prime} d={degree} leading_representatives={leading_representatives}')
    print(f'  examined={examined} high_gcd={len(high_gcd)}')
    if 3 * degree < prime:
        print(f'  exact_candidates={len(exact_candidates)}')
        assert not exact_candidates


if __name__ == '__main__':
    scan(13, 3)
    scan(13, 4)
    scan(7, 5)

