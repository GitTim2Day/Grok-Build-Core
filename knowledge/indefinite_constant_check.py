"""Audit. The indefinite integral keeps C. A definite integral cancels it.

The two earlier checks stay: 0..3 of 11 - x^2 is 24, and 0..2 of 2 x^3 is 8.
n = -1 is refused. C is a constant, so its difference is zero.
"""

from fractions import Fraction


def term(x, m, n, k, b, c):
    if k not in (1, -1) or m < 0 or n == -1:
        raise ValueError("boundary not established")
    power = Fraction(k * m, n + 1) * (Fraction(x) ** (n + 1))
    return power + Fraction(b) * Fraction(x) + Fraction(c)


def definite(lo, hi, m, n, k, b, c):
    return term(hi, m, n, k, b, c) - term(lo, m, n, k, b, c)


def main() -> None:
    # C is present. Two different constants give the same definite value.
    assert definite(0, 3, 1, 2, -1, 11, 0) == 24
    assert definite(0, 3, 1, 2, -1, 11, 7) == 24
    assert definite(0, 2, 2, 3, 1, 0, 5) == 8
    assert definite(0, 2, 2, 3, 1, 0, -4) == 8

    # The constant's own difference is zero.
    assert (Fraction(7) - Fraction(7)) == 0

    # Carved indefinite value at x=3, with C kept, is not the definite 24.
    # 11*3 + (27 * -1)/3 + C = 33 - 9 + C = 24 + C
    assert term(3, 1, 2, -1, 11, 0) == 24
    assert term(3, 1, 2, -1, 11, 5) == 29

    refused = False
    try:
        term(1, 1, -1, 1, 0, 0)
    except ValueError:
        refused = True
    assert refused

    print("definite 24 and 8, C cancels")
    print("indefinite at 3 is 24+C")
    print("PASS")


if __name__ == "__main__":
    main()
