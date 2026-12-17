"""Find pairs of true integer points whose third secant point is on x=0."""
from csv import DictReader
from fractions import Fraction
from itertools import combinations
from math import lcm
from pathlib import Path


def load_points(path):
    points = set()
    with path.open(encoding="utf-8-sig", newline="") as source:
        for row in DictReader(source):
            x, y, u, v = (int(row[name]) for name in ("x", "y", "u", "v"))
            assert u * v == x**3 - 2 and u + v == y**2
            if x:
                for signed_y in {y, -y}:
                    points.update((x, signed_y, -factor) for factor in {u, v})
    return sorted(points)


def branch_chords(points):
    for first, second in combinations(points, 2):
        x, y, z = first
        X, Y, Z = second
        denominator = X - x
        if not denominator:
            continue
        a = X * y - x * Y
        b = X * z - x * Z
        if b * (a**2 + b * denominator) != 2 * denominator**3:
            continue
        A, B = Fraction(a, denominator), Fraction(b, denominator)
        leading = x**3 + (y - A)**2 * (z - B)
        assert leading
        correction = B * (y**2 + 2 * z) + 2 * A * y * z + z**2 - 6
        assert 1 + correction / leading == Fraction(X, x)
        yield first, second, A, B, lcm(A.denominator, B.denominator)


def add(left, right):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    X, Y = right
    if x == X:
        if y == -Y:
            return None
        slope = (3 * x**2 - 2) / (2 * y)
    else:
        slope = (Y - y) / (X - x)
    result_x = slope**2 - x - X
    return result_x, slope * (x - result_x) - y


def moving_centres(points, cutoff):
    """Test signed small multiples of (2,2), allowing a point outside the sample."""
    generator = Fraction(2), Fraction(2)
    torsion = Fraction(0), Fraction(0)
    centre = None
    for index in range(1, cutoff + 1):
        centre = add(centre, generator)
        for torsion_index, point in enumerate((centre, add(centre, torsion))):
            U, V = point
            b = 2 / U
            for a in {V / U, -V / U}:
                denominator = lcm(a.denominator, b.denominator)
                for x, y, z in points:
                    leading = x**3 + (y - a)**2 * (z - b)
                    if not leading:
                        continue
                    correction = b * (y**2 + 2 * z) + 2 * a * y * z + z**2 - 6
                    if not correction:
                        continue
                    ratio = 1 + correction / leading
                    result = x * ratio, a + ratio * (y - a), b + ratio * (z - b)
                    if not all(value.denominator == 1 for value in result):
                        continue
                    X, Y, Z = (int(value) for value in result)
                    assert X**3 + Y**2 * Z + Z**2 == 2
                    yield (index, torsion_index), (x, y, z), (X, Y, Z), a, b, denominator


if __name__ == "__main__":
    source = Path(__file__).resolve().parents[1] / "checks/T80/orbits.csv"
    points = load_points(source)
    found = list(branch_chords(points))
    print(f"points={len(points)}, matches={len(found)}")
    for first, second, A, B, denominator in found:
        print(first, second, str(A), str(B), denominator)
    forward = list(moving_centres(points, 18))
    print(f"forward_centres=18, matches={len(forward)}")
    for index, source, target, A, B, denominator in forward:
        print(index, source, target, str(A), str(B), denominator)
