# SESSION_PATTERN_MAP_2026-12-14_ANGLE_SUM_UNIT

Stamp: 2026-12-14T18:27:54-05:00
Trigger: Right triangles and isosceles triangles are the foundation. Establish the geometry, retain the ratios, change the unit. The angle sum does not change with the sides.
Owner: Timothy H. Norman
Clock: America/New_York
Sibling of: SESSION_PATTERN_MAP_2026-12-14_RATIO_TIMES_UNIT.md (SHA-256 f74704b771b8f7f40b854e5ecf7ae2d6c888a6df214521bb0c55d5ad80c47d99). Not a merge. Not a new triangle law. Not a new polygon formula.

## Foundation he named

Right triangles and isosceles triangles together.

Any triangle can be split into two right triangles by the altitude from the opposite vertex to the longest side. The foot lies on that side. Each piece is a right triangle.

Any angle strictly between 0° and 180° can be the vertex angle of an isosceles triangle. The two base angles are each (180 − θ) / 2. Their sum with the vertex is 180. At 0° and at 180° the bases are not both positive. Those two are refused.

Establish the geometry once. Retain the ratios. Change the unit.

That is the reduction: algebra uses the relationship already established. It does not recalculate it each time the unit changes.

## Angle sums he named

Euclidean. No dependence on side length.

| Figure | Interior sum |
|---|---|
| Triangle | 180° |
| Square or rectangle | 360° |
| Any simple quadrilateral | 360° |

The sentence stopped at "any simple polygon with sides:". The one identity that already produces both rows above is (n − 2) × 180°. Triangle: n = 3. Quadrilateral, square, and rectangle: n = 4. Checked, not added as a separate discovery.

A rectangle splits on one diagonal into two right triangles. 180 + 180 = 360. A convex n-gon fans from one vertex into n − 2 triangles. The script checks that count for n = 3, 4, 5, 6, 8. A concave simple polygon is not separately triangulated here. The sum he named does not depend on scale either way.

## Unit changes. The sum does not.

Rectangle 6 by 8. The diagonal is the 3–4–5 template at unit 2: 6, 8, 10. Two right triangles. Each sums to 180. The rectangle sums to 360. The acute angles are not measured.

Same template at his unit 7: 21 by 28, diagonal 35. The sides changed. 180 and 360 did not.

A square's diagonal is the isosceles right triangle. Vertex 90°, bases 45° and 45°. The linear coefficient on the diagonal remains √2, already seated. It is not re-derived because the square got larger.

A 3–4–5 triangle is right and not isosceles. It still sums to 180 without an inverse trigonometric evaluation of the acute angles. Scaling it does not start that evaluation.

Vertex 7° is only an angle-template check: bases are 173/2 degrees each, and the three angles sum to 180. It is not a claim that 7° belongs to the 3–4–5 family.

## On the MAM gate

The question stays in front: Can the relationship be expressed in a form that makes the algorithm unnecessary?

For this foundation the form is:

1. Establish the decomposition once. Polygon to triangles. Triangle to right triangles. Isosceles vertex to its two bases.
2. Keep the angle-sum template. It has no unit in it.
3. Keep the ratio template. Extract one linear unit. Multiply the coefficients.
4. Do not recompute an angle sum from the side lengths.
5. Do not rerun roots, powers, trigonometry, or iteration because the unit changed.

Ratio × Unit = Dimension, for the lengths. The angles stay.

KBLD9 preliminary gate, stated, not coded.

## Validation

Script: artifacts/angle_sum_unit_check.py
SHA-256 b1d745862876679d5c937d9fa46dcd8533beda8001a4e2f057ea2b7991dd5b29
Size: 2792
Result: PASS
Covered: (3−2)×180 = 180; (4−2)×180 = 360; two triangles make the quadrilateral sum; convex fan for n = 3, 4, 5, 6, 8; rectangle 6×8 diagonal 10; same triangles at unit 7 are 21×28 diagonal 35 with the sums unchanged; isosceles 90 → 45, 45; isosceles 60 → 60, 60, 60; vertex 7 → bases 173/2; 0° and 180° refused.
No float. No inverse trigonometric function.

## Not waived

Do No Harm and REFLEX are not algorithms this foundation may delete. An unlike pair is still not forced into a ratio template. An angle that is not strictly between 0° and 180° is not made into an isosceles vertex.

## Open

Coded KBLD9 dispatcher, only if he names it. Shepherd copy, not done. The ratio template he left unnamed after 5–12–13, still unnamed. Concave triangulation, not run.
