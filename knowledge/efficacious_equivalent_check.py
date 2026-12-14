"""3-4-5 exploit path. Exact ratios only. No square root. No float.

Establishment (once): (3k)^2 + (4k)^2 = (5k)^2 cancels, for k > 0, to 9 + 16 = 25.
Hot path: one direct multiplier. The square is not recalculated.
"""

from fractions import Fraction

MULTIPLIER = {
    ("short", "long"): Fraction(4, 3),
    ("short", "hyp"): Fraction(5, 3),
    ("long", "short"): Fraction(3, 4),
    ("long", "hyp"): Fraction(5, 4),
    ("hyp", "short"): Fraction(3, 5),
    ("hyp", "long"): Fraction(4, 5),
}


def divide_first(known: int, numerator: int, denominator: int) -> int:
    if known % denominator != 0:
        raise ValueError("divisor does not divide; refuse float")
    return (known // denominator) * numerator


def member(short: int, long: int) -> bool:
    return 4 * short == 3 * long


def order_legs(p: int, q: int):
    if member(p, q):
        return p, q
    if member(q, p):
        return q, p
    return None


def hypotenuse(p: int, q: int) -> int:
    ordered = order_legs(p, q)
    if ordered is None:
        raise ValueError("not a 3-4-5 member")
    short, long = ordered
    # Both (short/3)*5 and (long/4)*5 are the same integer.
    # Hot path evaluates one. The example uses the long leg.
    chosen = divide_first(long, 5, 4)
    audit = divide_first(short, 5, 3)
    if chosen != audit:
        raise AssertionError((chosen, audit))
    return chosen


def main() -> None:
    assert 9 + 16 == 25
    for k in (1, 2, 3, 4, 7, 25):
        assert (3 * k) ** 2 + (4 * k) ** 2 == (5 * k) ** 2
        short, long, hyp = 3 * k, 4 * k, 5 * k
        assert divide_first(short, 4, 3) == long
        assert divide_first(short, 5, 3) == hyp
        assert divide_first(long, 3, 4) == short
        assert divide_first(long, 5, 4) == hyp
        assert divide_first(hyp, 3, 5) == short
        assert divide_first(hyp, 4, 5) == long
        assert hypotenuse(short, long) == hyp
        assert hypotenuse(long, short) == hyp

    # His example. 12 is the long leg. (12/4)*5 = 15. Short leg is 9.
    assert divide_first(12, 5, 4) == 15
    assert divide_first(12, 3, 4) == 9
    assert member(9, 12)
    assert hypotenuse(9, 12) == 15
    assert 9 * 9 + 12 * 12 == 15 * 15  # audit only, not the hot path

    # Positive scale that is not an integer. Still one ratio. No root.
    k = Fraction(1, 2)
    a, b, c = 3 * k, 4 * k, 5 * k
    assert a * a + b * b == c * c
    assert a * Fraction(5, 3) == c
    assert b * Fraction(5, 4) == c
    assert b * Fraction(3, 4) == a

    # Unlike pair. Cross-multiply fails. No hypotenuse is emitted.
    refused = False
    try:
        hypotenuse(3, 5)
    except ValueError:
        refused = True
    assert refused
    assert 4 * 3 != 3 * 5

    assert len(MULTIPLIER) == 6
    print("example long=12 c=(12/4)*5=15 short=9")
    print("scale_cancel 9+16=25")
    print("unlike 3,5 refused")
    print("PASS")


if __name__ == "__main__":
    main()
