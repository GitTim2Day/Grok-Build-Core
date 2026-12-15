"""Reconcile numbers stated in the 2026-12-15 milestone mail.

Not a Pi 5 rerun. Not a replay of the terminals. No source files were in the mail.
"""

from fractions import Fraction


def twice_area_from_squares(a2, b2, c2):
    """16 area^2 = 4 a^2 b^2 - (c^2 - a^2 - b^2)^2. Returns twice area if it is an integer."""
    sixteen = 4 * a2 * b2 - (c2 - a2 - b2) ** 2
    assert sixteen % 4 == 0
    area2 = Fraction(sixteen, 16)
    # twice area, squared, is 4 * area^2
    four_t2 = 4 * area2
    return sixteen, area2, four_t2


def address(x, y, z):
    return x + 4 * (y - 1) + 16 * (z - 1)


def main() -> None:
    # 014 reported squared sides and twice-area.
    cases = {
        "scalene right": ((9, 16, 25), 12),
        "isosceles right": ((9, 18, 9), 9),
        "isosceles acute": ((16, 13, 13), 12),
        "isosceles obtuse": ((36, 10, 10), 6),
        "scalene acute": ((16, 18, 10), 12),
        "scalene obtuse": ((25, 17, 2), 5),
        "degenerate": ((2, 2, 8), 0),
    }
    for name, ((a2, b2, c2), twice) in cases.items():
        # Use the largest square as c^2 for the cosine identity.
        squares = sorted((a2, b2, c2))
        sixteen, area2, four_t2 = twice_area_from_squares(squares[0], squares[1], squares[2])
        assert four_t2 == twice * twice
        if name == "degenerate":
            assert sixteen == 0
        if name.endswith("right"):
            assert squares[0] + squares[1] == squares[2]
        if "acute" in name:
            assert squares[0] + squares[1] > squares[2]
        if "obtuse" in name:
            assert squares[0] + squares[1] < squares[2]

    # 015. Equilateral squared edges 2. 4 area^2 = 3.
    sixteen, area2, _ = twice_area_from_squares(2, 2, 2)
    assert sixteen == 12
    assert 4 * area2 == 3

    # 016. Edge squared 8. a * sqrt(2) = sqrt(16) = 4, so a^3 * sqrt(2) = 8 * 4 = 32.
    # V = 32/12 = 8/3. Six times that volume is 16.
    assert 8 * 4 == 32
    assert Fraction(32, 12) == Fraction(8, 3)
    assert Fraction(8, 3) * 6 == 16

    # 017. Eight reference tetrahedra, r=3, each r^3/6 = 27/6, total 36. Not a sphere.
    assert Fraction(27, 6) * 8 == 36
    assert Fraction(27, 6) != Fraction(1)  # placeholder so the sphere formula stays symbolic

    # Quadrant and octant identities, coefficients only. pi is not evaluated.
    # triangle r^2/2 = 2 r^2/4. Residual coefficient (pi - 2)/4.
    # tetra r^3/6. Residual coefficient (pi - 1)/6.
    r = 3
    assert Fraction(r * r, 2) == Fraction(2 * r * r, 4)
    assert Fraction(r ** 3, 6) == Fraction(27, 6)

    # 020. Doubled offsets {-3,-1,1,3}. Counts 8, 24, 24, 8.
    offsets = (-3, -1, 1, 3)
    counts = {3: 0, 11: 0, 19: 0, 27: 0}
    for x in offsets:
        for y in offsets:
            for z in offsets:
                counts[x * x + y * y + z * z] += 1
    assert counts == {3: 8, 11: 24, 19: 24, 27: 8}
    assert 8 + 24 + 24 + 8 == 64
    assert 8 * 64 == 512

    # 4x4x4 addresses. Corners are the eight combinations of {1,4}.
    corners = []
    for x in (1, 4):
        for y in (1, 4):
            for z in (1, 4):
                corners.append(address(x, y, z))
    assert sorted(corners) == [1, 4, 13, 16, 49, 52, 61, 64]
    assert address(4, 1, 1) == 4
    assert address(1, 2, 1) == 5
    assert [address(i, i, i) for i in (1, 2, 3, 4)] == [1, 22, 43, 64]
    assert len(corners) == 8
    assert 64 - 8 == 56

    # Exact integers named in the milestone.
    assert 9999 * 9999 == 99980001
    assert 2 ** 53 == 9007199254740992
    assert 2 ** 53 + 1 == 9007199254740993
    assert (2 ** 53 + 1) * 1 == 9007199254740993
    assert 9 * 7 == 63
    assert 6 * 7 == 42

    # ExactCut example: 9 significant figures cut to 8 by dropping the extra digit.
    working = "2.66666666"
    cut = "2.6666666"
    assert working[:-1] == cut
    assert len(working.replace(".", "")) == 9
    assert len(cut.replace(".", "")) == 8

    # Precision-selection counts. Exact fractions, not the printed percents.
    assert Fraction(30, 45) == Fraction(2, 3)
    assert Fraction(33, 45) == Fraction(11, 15)
    assert Fraction(7, 8) == Fraction(7, 8)

    print("014 seven cases match the squared-side identity")
    print("015 4 area^2 = 3")
    print("016 6 volume = 16")
    print("017 eight tetrahedra total 36")
    print("addresses 4 protected, 5 information, diagonal 1 22 43 64")
    print("99980001 and 2^53+1 exact")
    print("PASS reconcile only")


if __name__ == "__main__":
    main()
