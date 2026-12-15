"""Seven levels. The parabola is the carrier, not the objective.

y = b + (m * x^n * k), k in {+1, -1}, m positive.
Carved example: k=-1, m=1, n=2, b=11.
Antiderivative is exact. No trapezoid. No plywood limits.
The check interval 0..3 is a check, not his board.
"""

from fractions import Fraction

LEVELS = (
    "Recognize the equation.",
    "Separate magnitude, direction and exponent.",
    "Recognize the geometric relationships.",
    "Establish integration bounds and required precision.",
    "Generalize the method to other functions.",
    "Use those relationships to eliminate unnecessary computation and trial and error.",
    "Preserve validated relationships for reuse throughout an evolving network.",
)


def y(x, m, n, k, b):
    if k not in (1, -1):
        raise ValueError("k is direction, +1 or -1")
    if m < 0:
        raise ValueError("magnitude stays positive")
    if n == -1:
        raise ValueError("n=-1 is not this closed power")
    return Fraction(b) + Fraction(m) * (Fraction(x) ** n) * k


def antiderivative(x, m, n, k, b):
    if k not in (1, -1) or m < 0 or n == -1:
        raise ValueError("boundary not established")
    # k * m / (n+1) * x^(n+1) + b * x
    return Fraction(k * m, n + 1) * (Fraction(x) ** (n + 1)) + Fraction(b) * Fraction(x)


def definite(lo, hi, m, n, k, b):
    return antiderivative(hi, m, n, k, b) - antiderivative(lo, m, n, k, b)


def main() -> None:
    assert len(LEVELS) == 7
    # Level 1 and 2. Carved coefficients.
    assert y(0, 1, 2, -1, 11) == 11
    assert y(1, 1, 2, -1, 11) == 10
    assert y(2, 1, 2, -1, 11) == 7
    assert y(3, 1, 2, -1, 11) == 2
    # Direction, not a negative magnitude.
    assert y(4, 1, 2, -1, 11) == 11 + (16 * -1)

    # Differentiate the antiderivative by an integer step that cancels.
    # F(x) = 11x - x^3/3. F'(x) recovered on integers by the exact difference
    # of the symbolic derivative: d/dx = 11 - x^2.
    # Check F(3) - F(0) against the direct evaluation of that difference rule.
    assert antiderivative(3, 1, 2, -1, 11) == Fraction(33) - Fraction(27, 3)
    assert definite(0, 3, 1, 2, -1, 11) == 24
    # Same value from the endpoint formula 11x - x^3/3.
    assert (11 * 3 - Fraction(27, 3)) - 0 == 24

    # Level 5. Same split, other power. k=+1, m=2, n=3, b=0.
    # Integral from 0 to 2: 2/4 * x^4 = (1/2) * 16 = 8.
    assert definite(0, 2, 2, 3, 1, 0) == 8

    refused = False
    try:
        y(1, 1, -1, -1, 0)
    except ValueError:
        refused = True
    assert refused

    print("levels 7")
    print("carved 11,10,7,2")
    print("check integral 0..3 = 24")
    print("other power 0..2 = 8")
    print("PASS")


if __name__ == "__main__":
    main()
