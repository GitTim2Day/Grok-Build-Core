"""Angle-sum template is invariant. The unit is the only variable.

Euclidean identities he named, checked as integers. No inverse trig. No float.
The polygon sentence stopped at "with sides:". (n-2)*180 is the identity
that already gives his triangle 180 and his quadrilateral 360. It is not a new polygon.
"""

from fractions import Fraction


def interior_sum(n: int) -> int:
    if n < 3:
        raise ValueError("not a polygon")
    return (n - 2) * 180


def isosceles(vertex) -> tuple:
    vertex = Fraction(vertex)
    if not (0 < vertex < 180):
        raise ValueError("vertex not strictly between 0 and 180")
    base = (180 - vertex) / 2
    if base <= 0:
        raise ValueError("base not positive")
    if vertex + base + base != 180:
        raise AssertionError((vertex, base))
    return vertex, base, base


def main() -> None:
    # His listed sums. No side lengths enter.
    assert interior_sum(3) == 180
    assert interior_sum(4) == 360
    assert interior_sum(4) == interior_sum(4)
    # Square, rectangle, and any simple quadrilateral are the same angle sum.
    assert interior_sum(4) == 2 * interior_sum(3)

    # One diagonal. Two triangles. The sum does not ask how long the sides are.
    assert (4 - 2) * 180 == 360
    # Fan from one vertex of a convex n-gon: n-2 triangles.
    for n in (3, 4, 5, 6, 8):
        assert (n - 2) * interior_sum(3) == interior_sum(n)

    # Rectangle 6 by 8. Diagonal from the 3-4-5 template, u = 2. Not recomputed.
    width, height = 6, 8
    diagonal = 10
    assert 6 * 6 + 8 * 8 == 10 * 10
    assert interior_sum(3) == 180
    assert 2 * 180 == interior_sum(4)

    # Change only the unit. u = 7 is the table already sealed. Angles do not move.
    u = 7
    width2, height2, diagonal2 = 3 * u, 4 * u, 5 * u
    assert (width2, height2, diagonal2) == (21, 28, 35)
    assert interior_sum(3) == 180
    assert interior_sum(4) == 360

    # Isosceles vertex strictly between 0 and 180. Bases are determined.
    assert isosceles(90) == (90, 45, 45)  # square's diagonal triangle
    assert isosceles(60) == (60, 60, 60)
    v, b, _ = isosceles(7)
    assert v == 7 and b == Fraction(173, 2) and v + b + b == 180

    for bad in (0, 180):
        refused = False
        try:
            isosceles(bad)
        except ValueError:
            refused = True
        assert refused

    # A right triangle that is not isosceles still sums to 180
    # without measuring the acute angles.
    assert 3 * 3 + 4 * 4 == 5 * 5
    assert interior_sum(3) == 180

    print("triangle 180")
    print("quadrilateral 360")
    print("rectangle 6x8 diagonal 10; scaled u=7 -> 21x28 diagonal 35; sum unchanged")
    print("isosceles vertex 90 -> 45 45; vertex 7 -> 173/2 173/2")
    print("PASS")


if __name__ == "__main__":
    main()
