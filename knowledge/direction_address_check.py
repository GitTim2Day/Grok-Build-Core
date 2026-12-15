"""26-direction address. Integer only. No trig. No lookup table.

I = 9*(x+1) + 3*(y+1) + (z+1), with x,y,z in {-1,0,+1}.
Reverse is 26-I. That is the relationship. It is not a search.

Center I=13 reverses to itself. It is the origin address, not a physical length of zero.
bwbasic is not on this seat. The three BASIC lines are checked as integer arithmetic only.
"""

NAMES = {
    (0, 0, 1): "Up",
    (1, 0, 0): "East",
    (1, 1, 0): "Northeast",
    (1, 1, 1): "Northeast and up",
}


def encode(x: int, y: int, z: int) -> int:
    return 9 * (x + 1) + 3 * (y + 1) + (z + 1)


def decode(i: int):
    if i < 0 or i > 26:
        raise ValueError("not one of the 27 addresses")
    a, rest = divmod(i, 9)
    b, c = divmod(rest, 3)
    return a - 1, b - 1, c - 1


def family(x: int, y: int, z: int) -> str:
    n = (x != 0) + (y != 0) + (z != 0)
    if n == 0:
        return "origin"
    if n == 1:
        return "axial"
    if n == 2:
        return "planar"
    return "spatial"


def main() -> None:
    seen = {}
    counts = {"origin": 0, "axial": 0, "planar": 0, "spatial": 0}
    pairs = set()
    for x in (-1, 0, 1):
        for y in (-1, 0, 1):
            for z in (-1, 0, 1):
                i = encode(x, y, z)
                assert decode(i) == (x, y, z)
                assert 0 <= i <= 26
                assert i not in seen
                seen[i] = (x, y, z)
                r = 26 - i
                assert decode(r) == (-x, -y, -z)
                counts[family(x, y, z)] += 1
                if (x, y, z) != (0, 0, 0):
                    pairs.add(tuple(sorted((i, r))))
                # Squared length keeps the family exact. No square root.
                d2 = x * x + y * y + z * z
                if family(x, y, z) == "axial":
                    assert d2 == 1
                elif family(x, y, z) == "planar":
                    assert d2 == 2
                elif family(x, y, z) == "spatial":
                    assert d2 == 3
                else:
                    assert d2 == 0

    assert len(seen) == 27
    assert set(seen) == set(range(27))
    assert counts == {"origin": 1, "axial": 6, "planar": 12, "spatial": 8}
    assert 6 + 12 + 8 == 26
    assert len(pairs) == 13
    assert encode(0, 0, 0) == 13
    assert 26 - 13 == 13

    # His four rows. Names decode from the indexes he gave.
    expect = {
        "Up": (14, 12, (0, 0, 1)),
        "East": (22, 4, (1, 0, 0)),
        "Northeast": (25, 1, (1, 1, 0)),
        "Northeast and up": (26, 0, (1, 1, 1)),
    }
    for name, (i, rev, xyz) in expect.items():
        assert NAMES[xyz] == name
        assert encode(*xyz) == i
        assert 26 - i == rev
        assert decode(rev) == tuple(-v for v in xyz)

    # BASIC lines, integer path, his four rows and the center.
    for x, y, z in ((0, 0, 1), (1, 0, 0), (1, 1, 0), (1, 1, 1), (0, 0, 0)):
        i = 9 * (x + 1) + 3 * (y + 1) + (z + 1)
        r = 26 - i
        assert r == 26 - encode(x, y, z)

    # Outside {-1,0,+1} the formula still emits a number. It is not an address.
    assert encode(2, 0, 0) == 31
    refused = False
    try:
        decode(31)
    except ValueError:
        refused = True
    assert refused

    # Unobstructed grid. Axial count versus diagonal count.
    def n_axial(x, y, z):
        return abs(x) + abs(y) + abs(z)

    def n_diagonal(x, y, z):
        return max(abs(x), abs(y), abs(z))

    assert n_axial(3, 3, 3) == 9
    assert n_diagonal(3, 3, 3) == 3
    fewer = 9 - 3
    assert fewer == 6
    assert fewer * 3 == 9 * 2  # 6/9 = 2/3 exactly
    assert n_axial(5, 0, 0) == 5 and n_diagonal(5, 0, 0) == 5
    assert n_axial(5, 3, 1) == 9 and n_diagonal(5, 3, 1) == 5

    print("addresses 27 pairs 13 center 13")
    print("families 6 12 8")
    print("Up 14->12 East 22->4 Northeast 25->1 NE-up 26->0")
    print("route 3,3,3 axial 9 diagonal 3 fewer 2/3")
    print("bwbasic not run")
    print("PASS")


if __name__ == "__main__":
    main()
