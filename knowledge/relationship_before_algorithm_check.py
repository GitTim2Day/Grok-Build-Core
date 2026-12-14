"""Relationship-before-algorithm checks. Fractions only. No float64."""
from fractions import Fraction

HIERARCHY = (
    "Identity and equivalence",
    "Direct algebraic reduction",
    "Integer ratios",
    "Geometric relationships",
    "Symbolic roots and exponents",
    "Precomputed relationships",
    "Precision-bounded numerical approximation",
    "Iterative computation",
    "Justified exhaustive enumeration",
)


def triangle_345(k):
    k = Fraction(k)
    if k <= 0:
        raise ValueError("scale must be positive")
    a, b, c = 3 * k, 4 * k, 5 * k
    if a * a + b * b != c * c:
        raise AssertionError("squares failed")
    if Fraction(a, c) != Fraction(3, 5):
        raise AssertionError("sin ratio moved")
    if Fraction(b, c) != Fraction(4, 5):
        raise AssertionError("cos ratio moved")
    if Fraction(a, b) != Fraction(3, 4):
        raise AssertionError("tan ratio moved")
    return a, b, c


def isosceles_keep_square(a):
    a = Fraction(a)
    if a <= 0:
        raise ValueError("leg must be positive")
    c2 = 2 * a * a
    if c2 != 2 * a * a:
        raise AssertionError("square relation moved")
    if Fraction(c2, a * a) != 2:
        raise AssertionError("scale changed c^2/a^2")
    return c2


def main():
    scales = (1, 2, 5, Fraction(7, 5), 25)
    for k in scales:
        a, b, c = triangle_345(k)
        print(f"345 k={k} sides={a},{b},{c} ratios=3/5,4/5,3/4")
    for a in (1, 5, Fraction(3, 2)):
        c2 = isosceles_keep_square(a)
        print(f"isosceles a={a} c^2={c2} kept_square=1")
    if len(HIERARCHY) != 9:
        raise AssertionError("hierarchy length")
    if not HIERARCHY[0].startswith("Identity"):
        raise AssertionError("priority 1")
    if not HIERARCHY[2].startswith("Integer"):
        raise AssertionError("priority 3")
    if not HIERARCHY[4].startswith("Symbolic"):
        raise AssertionError("priority 5")
    if not HIERARCHY[8].startswith("Justified"):
        raise AssertionError("priority 9")
    # 3 and 5 as the two legs do not share a unit (1 vs 5/4). Not a 3-4-5.
    # Squares are still required. 9+25=34. Do not force the rational triple.
    unit_from_three_side = Fraction(3, 3)
    unit_from_five_as_four_side = Fraction(5, 4)
    if unit_from_three_side == unit_from_five_as_four_side:
        raise AssertionError("unlike legs were treated as one unit")
    if 3 * 3 + 5 * 5 != 34:
        raise AssertionError("sum of squares")
    print("unlike_legs_same_unit=0 sum_of_squares=34")
    print("HIERARCHY", len(HIERARCHY))
    print("PASS")


if __name__ == "__main__":
    main()
