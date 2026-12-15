# SESSION_PATTERN_MAP_2026-12-14_DIRECTION_ADDRESS

Stamp: 2026-12-14T18:59:28-05:00
Trigger: 26 directions, one subtraction for the reverse address. The lookup is unnecessary.
Owner: Timothy H. Norman
Clock: America/New_York
Sibling of: SESSION_PATTERN_MAP_2026-12-14_ANGLE_SUM_UNIT.md (SHA-256 3446ddc1157b88f393eac7379d1626524f597be38cf91ab3b51f464d62cdb997) and SESSION_PATTERN_MAP_2026-12-14_RATIO_TIMES_UNIT.md (SHA-256 f74704b771b8f7f40b854e5ecf7ae2d6c888a6df214521bb0c55d5ad80c47d99). Not a merge. Not a CONNECTER. Not a new axis convention beyond the four names he indexed.

## What is established

Six axial directions are the endpoints of an octahedron. Distance template: 1 × unit. Squared length 1.

Twelve planar diagonals. Distance template: √2 × unit. Squared length 2.

Eight spatial diagonals, the corners of a cube. Distance template: √3 × unit. Squared length 3.

6 + 12 + 8 = 26.

With the center, 3³ = 27 addresses. The center is the origin. It is not a physical length of zero. The coordinate square-sum there is the reference, not a unit of length.

Addresses:

x, y, z each in {−1, 0, +1}

I = 9(x+1) + 3(y+1) + (z+1)

I runs from 0 through 26. Each of the 27 triples has one index. The center is x = y = z = 0, so I = 13.

## The reverse is a subtraction

The reverse of (x, y, z) is (−x, −y, −z).

I + I_reverse = 9(2) + 3(2) + 2 = 26.

I_reverse = 26 − I.

No search. No trigonometric evaluation. No second table.

The 26 directions form 13 pairs. The center reverses to itself: 26 − 13 = 13. It is not one of those 13 pairs.

His four rows, decoded by the formula. The names are his. +x is East, +y is North, +z is Up, because that is what these indexes are.

| Direction | (x, y, z) | Index | Reverse |
|---|---|---|---|
| Up | (0, 0, +1) | 14 | 12 |
| East | (+1, 0, 0) | 22 | 4 |
| Northeast | (+1, +1, 0) | 25 | 1 |
| Northeast and up | (+1, +1, +1) | 26 | 0 |

The minus sign is direction, not a negative physical length. He stated the floors as u ≥ λ_p and Δt ≥ t_p. Those floors are not re-derived here. A backward historical index is not backward physical travel through time.

## Routing, only when the grid is open

Three east, three north, three up.

Axial steps: |x| + |y| + |z| = 9.

Diagonal steps, passage permitted: max(|x|, |y|, |z|) = 3.

Steps not taken: 6. 6/9 = 2/3. His "66⅔ percent fewer" is that fraction.

Both counts are direct. An obstructed grid is not this result.

A coordinate outside {−1, 0, +1} still produces a number. x = 2 gives 31, which is not one of the 27 addresses. The three BASIC lines do not check that. Validation and permission sit around them, as he said.

## BASIC

```
100 REM ENCODE DIRECTION
110 I=9*(X+1)+3*(Y+1)+(Z+1)
120 R=26-I
130 RETURN
```

bwbasic is not on this seat. Those three assignment lines were checked as integers for his four rows and the center. This is not a Pi 5 run. Python and C++ parity was not run. He already marked runtime and parity as still to be tested.

## Where it sits

MAM question, unchanged and in front: can the relationship be expressed in a form that makes the algorithm unnecessary?

Here the algorithm that becomes unnecessary is the search for the reverse address. The relationship is 26 − I.

Traffic Director and SVCT Spatial Index are a proposed extension. They were not started. CONNECTERs were not run. This is not an adopted specification.

The six-direction axial index he named as the predecessor was not found in this workspace. It is not claimed as a located file.

## Validation

Script: artifacts/direction_address_check.py
SHA-256 db8f45d6ea113debdd088c69a02b4f259c3bc67623b4142f16e2e948245c8702
Size: 3963
Result: PASS
Covered: 27 unique addresses 0..26; reverse equals the negated triple for every address; families 6, 12, 8 with squared lengths 1, 2, 3; 13 pairs; center 13; his four rows; 3,3,3 routing 9 and 3 with fewer exactly 2/3; (5,0,0) and (5,3,1); encode(2,0,0) = 31 refused as an address.
No float. No trigonometric function. No lookup table.

## Not waived

Do No Harm and REFLEX are not deleted by a shorter route. A diagonal step that is not permitted does not get the max-count. An out-of-range triple is not an address.

## Open

bwbasic on Shepherd, not run. C++ parity, not run. CONNECTER wiring, not started. Obstructed routing, not claimed. The predecessor six-direction file, not located here.
