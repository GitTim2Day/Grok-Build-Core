"""Ratio template times one common unit. Exact. No float. No sqrt on the hot path.

u = L_i / R_i
L_j = R_j * u

3-4-5 template R = (3, 4, 5). His unit: u = 7 -> 21, 28, 35.
5-12-13 is the other template he named. The cut-off name after "or" is not filled in.
"""

from fractions import Fraction

T345 = (3, 4, 5)
T51213 = (5, 12, 13)


def unit_from(length, coefficient):
    return Fraction(length) / Fraction(coefficient)


def dimension(coefficient, unit):
    return Fraction(coefficient) * Fraction(unit)


def from_known(template, known_index, length):
    u = unit_from(length, template[known_index])
    return u, tuple(dimension(r, u) for r in template)


def units_agree(template, known):
    """known: list of (index, length) for sides that are in hand."""
    units = [unit_from(length, template[index]) for index, length in known]
    return all(u == units[0] for u in units), units[0]


def main() -> None:
    # Template identity, once. Not repeated per scale.
    assert 3 * 3 + 4 * 4 == 5 * 5
    assert 9 + 16 == 25

    # His table. Common unit 7.
    u, sides = from_known(T345, 0, 21)
    assert u == 7
    assert sides == (21, 28, 35)
    assert unit_from(28, 4) == 7
    assert unit_from(35, 5) == 7
    assert dimension(3, 7) == 21
    assert dimension(4, 7) == 28
    assert dimension(5, 7) == 35
    # Audit only. The hot path did not square.
    assert 21 * 21 + 28 * 28 == 35 * 35

    # Prior example, restated as one unit. Long leg 12.
    u, sides = from_known(T345, 1, 12)
    assert u == 3
    assert sides == (9, 12, 15)

    # One known side is enough once the template is established.
    u, sides = from_known(T345, 2, 35)
    assert u == 7
    assert sides == (21, 28, 35)

    # Two known sides. Units equal -> member. Then the missing side is R*u.
    agree, u = units_agree(T345, [(0, 21), (1, 28)])
    assert agree and u == 7
    assert dimension(5, u) == 35

    # Unlike pair. Units differ. Do not emit a third side from this template.
    agree, _ = units_agree(T345, [(0, 3), (1, 5)])
    assert not agree
    assert unit_from(3, 3) != unit_from(5, 4)

    # Non-integer unit stays exact.
    u, sides = from_known(T345, 0, Fraction(3, 2))
    assert u == Fraction(1, 2)
    assert sides == (Fraction(3, 2), 2, Fraction(5, 2))

    # Same primitive, the other template he named. Not a search catalog.
    assert 5 * 5 + 12 * 12 == 13 * 13
    u, sides = from_known(T51213, 0, 10)
    assert u == 2
    assert sides == (10, 24, 26)
    agree, u = units_agree(T51213, [(0, 10), (1, 24)])
    assert agree and dimension(13, u) == 26
    # 10 and 24 are not a 3-4-5.
    agree, _ = units_agree(T345, [(0, 10), (1, 24)])
    assert not agree

    print("u=7 -> 21 28 35")
    print("long 12 -> u=3 -> 9 12 15")
    print("5-12-13 u=2 -> 10 24 26")
    print("unlike 3,5 refused")
    print("PASS")


if __name__ == "__main__":
    main()
