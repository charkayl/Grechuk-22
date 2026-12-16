"""Verify the single historical M fibre H=13 modulo 17, then the E witness."""

import ast
import json
from collections import defaultdict
from pathlib import Path

AUDIT = Path(__file__).resolve().parent
INPUTS = AUDIT.parent / "inputs"
P, H = 17, 13


def trim(values):
    while values and not values[-1]:
        values.pop()
    return values


def field_add(a, b):
    result = a + [0] * max(0, len(b) - len(a))
    for i, coefficient in enumerate(b):
        result[i] = (result[i] + coefficient) % P
    return trim(result)


def field_scale(a, scalar):
    return trim([scalar * coefficient % P for coefficient in a])


def remainder(a, b, multiply, subtract, inverse):
    result = a[:]
    pivot_inverse = inverse(b[-1])
    while len(result) >= len(b):
        shift = len(result) - len(b)
        factor = multiply(result[-1], pivot_inverse)
        for i, coefficient in enumerate(b):
            result[i + shift] = subtract(result[i + shift], multiply(factor, coefficient))
        trim(result)
    return result


def field_product(a, b, modulus):
    if not a or not b:
        return []
    product = [0] * (len(a) + len(b) - 1)
    for i, left in enumerate(a):
        for j, right in enumerate(b):
            product[i + j] = (product[i + j] + left * right) % P
    return remainder(product, modulus, lambda x, y: x * y % P,
                     lambda x, y: (x - y) % P, lambda x: pow(x, -1, P))


def power(a, exponent, multiply):
    result = [1]
    while exponent:
        if exponent & 1:
            result = multiply(result, a)
        a = multiply(a, a)
        exponent >>= 1
    return result


def term_product(a, b):
    result = defaultdict(int)
    for (i, j), left in a.items():
        for (k, l), right in b.items():
            result[i + k, j + l] += left * right
    return {powers: coefficient % P for powers, coefficient in result.items() if coefficient % P}


def parse_terms(node):
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return {(0, 0): node.value % P}
    if isinstance(node, ast.Name):
        return {"h": {(0, 0): H}, "c": {(1, 0): 1}, "y": {(0, 1): 1}}[node.id]
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return {powers: -coefficient % P for powers, coefficient in parse_terms(node.operand).items()}
    if isinstance(node, ast.BinOp):
        left = parse_terms(node.left)
        if isinstance(node.op, ast.Pow):
            exponent = ast.literal_eval(node.right)
            assert type(exponent) is int and 0 <= exponent <= 14
            product = {(0, 0): 1}
            for _ in range(exponent):
                product = term_product(product, left)
            return product
        right = parse_terms(node.right)
        if isinstance(node.op, ast.Mult):
            return term_product(left, right)
        if isinstance(node.op, (ast.Add, ast.Sub)):
            sign = 1 if isinstance(node.op, ast.Add) else -1
            for powers, coefficient in right.items():
                left[powers] = (left.get(powers, 0) + sign * coefficient) % P
            return left
    raise ValueError(ast.dump(node))


def main():
    cert = json.loads((AUDIT / "irreducibility-certificate.json").read_text(encoding="utf-8"))
    assert (cert["prime"], cert["H"]) == (P, H)
    (entry,) = json.loads((INPUTS / "PellCriticalFactors.json").read_text(encoding="utf-8"))
    assert len(entry["terms"]) == 385
    modulus = [0] * 29
    for i, j, coefficient in entry["terms"]:
        modulus[i] = (modulus[i] + int(coefficient) * pow(H, j, P)) % P
    assert modulus == cert["coefficients"] and modulus[-1] == 16

    def multiply(a, b):
        return field_product(a, b, modulus)

    def inverse(a):
        result = power(a, P**28 - 2, multiply)
        assert multiply(a, result) == [1]
        return result

    generator = [0, 1]
    assert power(generator, P**28, multiply) == generator
    for j in (4, 14):
        inverse(field_add(power(generator, P**j, multiply), field_scale(generator, -1)))

    expr = ast.parse((INPUTS / "ee.txt").read_text(encoding="utf-8").strip().replace("^", "**"),
                     mode="eval")
    coefficients = [[0] * 15 for _ in range(9)]
    for (c_degree, w_degree), value in parse_terms(expr.body).items():
        coefficients[w_degree][c_degree] = value
    ew = trim([trim(value) for value in coefficients])
    dew = trim([field_scale(value, i) for i, value in enumerate(ew) if i])
    assert (len(ew), len(dew)) == (9, 8)

    a, b = ew, dew
    degrees = [len(a) - 1, len(b) - 1]
    while b:
        a, b = b, remainder(a, b, multiply,
                            lambda x, y: field_add(x, field_scale(y, -1)), inverse)
        degrees.append(len(b) - 1)
    assert degrees == [8, 7, 6, 5, 4, 3, 2, 1, -1]
    w = field_scale(multiply(a[0], inverse(a[1])), -1)
    fixed = {j: power(w, P**j, multiply) == w for j in (4, 14, 28)}
    assert fixed == {4: False, 14: False, 28: True}

    print("p, H:", P, H)
    print("M mod p: degree 28, leading coefficient 16, irreducible")
    print("Euclidean degrees (-1 denotes zero):", degrees)
    print("w coefficients, ascending:", w + [0] * (28 - len(w)))
    print("Frobenius fixed:", fixed)


if __name__ == "__main__":
    main()

