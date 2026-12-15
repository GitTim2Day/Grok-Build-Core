"""Reconcile the numbers stated in the 2026-12-15 journals.

This is not a Pi 5 run. It does not prove tests 001-008.
It checks the coordinate identities the geometry journal already printed.
"""

from fractions import Fraction


def main() -> None:
    # 009 / 010. Five points. N * (P - start) = i * (end - start). No division.
    start = (2, 3, 4)
    end = (10, 15, 20)
    points = (
        (2, 3, 4),
        (4, 6, 8),
        (6, 9, 12),
        (8, 12, 16),
        (10, 15, 20),
    )
    n = 4
    delta = tuple(end[k] - start[k] for k in range(3))
    assert delta == (8, 12, 16)
    assert len(points) == 5
    for i, p in enumerate(points):
        left = tuple(n * (p[k] - start[k]) for k in range(3))
        right = tuple(i * delta[k] for k in range(3))
        assert left == right

    # 011. Both formulas, common denominator 3.
    a = (1, 2, 3)
    b = (3, 4, 5)
    n = 3
    expect = ((3, 6, 9), (5, 8, 11), (7, 10, 13), (9, 12, 15))
    for i in range(n + 1):
        basic = tuple(n * a[k] + i * (b[k] - a[k]) for k in range(3))
        worker = tuple((n - i) * a[k] + i * b[k] for k in range(3))
        assert basic == worker == expect[i]
        # The coordinate is the numerator over N. No float.
        assert all(Fraction(basic[k], n) * n == basic[k] for k in range(3))

    # 012. Reverse parameter is N-i. The journal's 1-based index is N-i+1.
    forward = list(expect)
    rev = []
    for i in range(n + 1):
        one_based = n - i + 1
        assert one_based - 1 == n - i
        rev.append(forward[one_based - 1])
    assert rev == list(reversed(forward))
    assert rev != forward

    # 013. Closed (1,1),(4,1),(4,5),(1,1).
    verts = ((1, 1), (4, 1), (4, 5), (1, 1))
    assert verts[0] == verts[-1]
    sides = []
    for i in range(3):
        dx = verts[i + 1][0] - verts[i][0]
        dy = verts[i + 1][1] - verts[i][1]
        sides.append(dx * dx + dy * dy)
    assert sides == [9, 16, 25]
    assert 9 + 16 == 25
    shoelace = 0
    for i in range(3):
        shoelace += verts[i][0] * verts[i + 1][1]
        shoelace -= verts[i][1] * verts[i + 1][0]
    assert abs(shoelace) == 12

    # Reported arithmetic of 006-R1 and 008. Not a terminal replay.
    assert 9 * 7 == 63
    assert 63 + 1 == 64

    # 3-D example named for later, not test 014.
    tri = ((1, 1, 2), (1, 2, 1), (2, 1, 1))
    def d2(p, q):
        return sum((p[k] - q[k]) ** 2 for k in range(3))
    assert d2(tri[0], tri[1]) == d2(tri[0], tri[2]) == d2(tri[1], tri[2]) == 2
    u = tuple(tri[1][k] - tri[0][k] for k in range(3))
    v = tuple(tri[2][k] - tri[0][k] for k in range(3))
    cross = (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )
    assert cross != (0, 0, 0)

    print("010 invariant holds")
    print("011 numerators match both formulas")
    print("012 reverse matches")
    print("013 sides 9 16 25 twice-area 12")
    print("3d example squared-sides 2 not collinear")
    print("PASS reconcile only")


if __name__ == "__main__":
    main()
