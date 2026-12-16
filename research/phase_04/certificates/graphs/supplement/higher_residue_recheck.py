from itertools import product

from quartic_residue_recheck import derivative, gcd, multiply


def quotient(dividend, divisor, prime, inverses):
    remainder = dividend[:]
    result = [0] * (len(dividend) - len(divisor) + 1)
    inverse = inverses[divisor[-1]]
    for shift in reversed(range(len(result))):
        factor = remainder[shift + len(divisor) - 1] * inverse % prime
        result[shift] = factor
        if factor:
            for i, coefficient in enumerate(divisor):
                remainder[i + shift] = (remainder[i + shift] - factor * coefficient) % prime
    assert not any(remainder)
    return result


def odd_degree_and_zero(poly, common, prime, inverses):
    odd_degree = 0
    odd_zero = False
    remaining = quotient(poly, common, prime, inverses)
    multiplicity = 1
    while len(remaining) > 1:
        shared = gcd(remaining, common, prime, inverses)
        exact = quotient(remaining, shared, prime, inverses)
        if multiplicity % 2:
            odd_degree += len(exact) - 1
            odd_zero |= exact[0] == 0
        remaining = shared
        common = quotient(common, shared, prime, inverses)
        multiplicity += 1
    if len(common) > 1:
        assert not any(coefficient for i, coefficient in enumerate(common) if i % prime)
        root = common[::prime]
        repeated = gcd(root, derivative(root, prime), prime, inverses)
        root_odd_degree, root_odd_zero = odd_degree_and_zero(root, repeated, prime, inverses)
        odd_degree += root_odd_degree
        odd_zero |= root_odd_zero
    return odd_degree, odd_zero


def scan(prime, degree, even):
    roots = [a for a in range(1, prime) if pow(a, 3, prime) == 1]
    leads = [a for a in range(1, prime) if a == min(a * root % prime for root in roots)]
    inverses = [0] + [pow(a, -1, prime) for a in range(1, prime)]
    examined = high_gcd = 0
    survivors = []
    for lead in leads:
        for tail in product(range(prime), repeat=degree):
            f = [*tail, lead]
            poly = [-4 * x % prime for x in multiply(multiply(f, f, prime), f, prime)]
            poly[0] = (poly[0] + 8) % prime
            fixed_power = 2 if even else 4
            poly[fixed_power] = (poly[fixed_power] + 1) % prime
            common = gcd(poly, derivative(poly, prime), prime, inverses)
            examined += 1
            if 3 * degree - 2 * (len(common) - 1) > 2:
                continue
            high_gcd += 1
            odd, odd_zero = odd_degree_and_zero(poly, common, prime, inverses)
            total_odd = 2 * (odd - odd_zero) if even else odd
            print(f'  f={f} gcd_degree={len(common)-1} odd={total_odd}', flush=True)
            if total_odd <= 2:
                survivors.append(f)
    print(f'p={prime} d={2*degree if even else degree} even={even} leads={leads} '
          f'examined={examined} high_gcd={high_gcd} survivors={survivors}', flush=True)


def certify_exceptions():
    prime = 5
    inverses = [0] + [pow(a, -1, prime) for a in range(1, prime)]
    cases = (
        ([3, 0, 0, 0, 3, 0, 1], [0, 0, 4, 0, 1, 0, 1, 0, 1], [2, 0, 1]),
        ([3, 0, 0, 0, 3, 0, 4], [0, 0, 1, 0, 1, 0, 4, 0, 1], [3, 0, 1]),
    )
    for f, g, Q in cases:
        D = [-4 * x % prime for x in multiply(multiply(f, f, prime), f, prime)]
        D[0] = (D[0] + 8) % prime
        D[4] = (D[4] + 1) % prime
        monic_D = [x * inverses[D[-1]] % prime for x in D]
        assert monic_D == multiply(multiply(g, g, prime), Q, prime)
        gcd_gQ = len(gcd(g, Q, prime, inverses)) - 1
        gcd_gf = len(gcd(g, f, prime, inverses)) - 1
        assert gcd_gQ == gcd_gf == 0
        print(f'monic_D certificate: f={f}, g={g}, Q={Q}, '
              f'gcd_gQ_degree={gcd_gQ}, gcd_gf_degree={gcd_gf}', flush=True)




if __name__ == '__main__':
    scan(5, 6, False)
    scan(5, 7, False)
    scan(13, 3, True)
    certify_exceptions()
