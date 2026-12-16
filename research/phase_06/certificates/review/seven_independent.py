"""Independent enumeration for the F7 part of the nonic obstruction.

Run with: python seven_independent.py
Square tests use packed integer products and do not import the lead implementation.
"""

from itertools import product


PRIME = 7
FIELD = range(PRIME)
SQUARES = {value * value % PRIME for value in FIELD}
DIGIT_BITS = 24
DIGIT_MASK = (1 << DIGIT_BITS) - 1


def pack(coefficients):
    # Even a coefficient in a fourth power is at most 6**4 * 7**3,
    # so no product used below carries between 24-bit fields.
    return sum(
        coefficient << (DIGIT_BITS * index)
        for index, coefficient in enumerate(coefficients)
    )


def coefficient(packed, index):
    return (packed >> (DIGIT_BITS * index)) & DIGIT_MASK


def evaluate(coefficients, point):
    return sum(
        value * point**index
        for index, value in enumerate(coefficients)
    ) % PRIME


def square_root(coefficients):
    degree = max(
        (index for index, value in enumerate(coefficients) if value),
        default=-1,
    )
    if degree < 0:
        return (0,)
    if degree % 2 or coefficients[degree] not in SQUARES:
        return None

    root_degree = degree // 2
    root = [0] * (root_degree + 1)
    root[root_degree] = next(
        value for value in range(1, 4)
        if value * value % PRIME == coefficients[degree]
    )
    inverse = pow(2 * root[root_degree], -1, PRIME)
    for index in range(root_degree - 1, -1, -1):
        partial_square = pack(root)**2
        target_index = root_degree + index
        known = coefficient(partial_square, target_index)
        root[index] = (coefficients[target_index] - known) * inverse % PRIME

    exact_square = pack(root)**2
    if all(
        coefficient(exact_square, index) % PRIME == value
        for index, value in enumerate(coefficients)
    ):
        return tuple(root)
    return None


def x_candidates(x_degree, y_degree):
    if (x_degree, y_degree) == (6, 2):
        for leading in (3, 5, 6):
            for constant, quadratic, quartic in product(FIELD, repeat=3):
                yield (constant, 0, quadratic, 0, quartic, 0, leading)
    elif x_degree == 6:
        for lower in product(FIELD, repeat=5):
            yield (*lower, 0, 6)
    else:
        for leading in (1, 6):
            for lower in product(FIELD, repeat=x_degree - 1):
                yield (*lower, 0, leading)


def y_candidates(x_degree, y_degree):
    if (x_degree, y_degree) == (6, 2):
        return [(constant, 0, leading) for constant in FIELD for leading in (1, 6)]
    if x_degree == 6:
        return [(*lower, 0, 1) for lower in product(FIELD, repeat=3)]
    return [
        (*lower, leading)
        for lower in product(FIELD, repeat=y_degree)
        for leading in range(1, PRIME)
    ]


def count_case(x_degree, y_degree):
    all_y = y_candidates(x_degree, y_degree)

    # For each (point, x(point)) use a bitset of acceptable y candidates.
    acceptable = [[0] * PRIME for _ in FIELD]
    for index, y in enumerate(all_y):
        for point in FIELD:
            y_term = 2 * evaluate(y, point)**4
            for x_at_point in FIELD:
                if (2 - x_at_point**3 + y_term) % PRIME in SQUARES:
                    acceptable[point][x_at_point] |= 1 << index

    y_fourths = [pack(y)**4 for y in all_y]
    all_indices = (1 << len(all_y)) - 1
    max_degree = max(3 * x_degree, 4 * y_degree)
    total = passed = 0
    hits = []
    for x in x_candidates(x_degree, y_degree):
        total += len(all_y)
        mask = all_indices
        for point in FIELD:
            mask &= acceptable[point][evaluate(x, point)]
            if not mask:
                break
        passed += mask.bit_count()
        if not mask:
            continue

        x_cubed = pack(x)**3
        while mask:
            bit = mask & -mask
            index = bit.bit_length() - 1
            mask -= bit
            y_fourth = y_fourths[index]
            residual = tuple(
                (
                    (2 if exponent == 0 else 0)
                    - coefficient(x_cubed, exponent)
                    + 2 * coefficient(y_fourth, exponent)
                ) % PRIME
                for exponent in range(max_degree + 1)
            )
            root = square_root(residual)
            if root is not None:
                hits.append((x, all_y[index], root))

    print((x_degree, y_degree), total, passed, len(hits), flush=True)
    if (x_degree, y_degree) == (6, 4):
        for hit in hits:
            print(hit, flush=True)


if __name__ == "__main__":
    for degrees in ((2, 1), (4, 1), (4, 2), (4, 3), (6, 2), (6, 4)):
        count_case(*degrees)
