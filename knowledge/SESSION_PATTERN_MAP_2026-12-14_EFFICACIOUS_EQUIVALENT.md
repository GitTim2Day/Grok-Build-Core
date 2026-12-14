# SESSION_PATTERN_MAP_2026-12-14_EFFICACIOUS_EQUIVALENT

Stamp: 2026-12-14T18:22:28-05:00
Trigger: Revised MAM gate. Select the most computationally efficacious exact equivalent. Do not only preserve the relationship.
Owner: Timothy H. Norman
Clock: America/New_York
Sibling of: SESSION_PATTERN_MAP_2026-12-14_RELATIONSHIP_BEFORE_ALGORITHM.md (SHA-256 99c9a177d8adb75b1870a21f57b717cc1280bf94e8dbc733573290015771b819). Not a merge. Not a new triangle law.

## Correction he named

He was treating the relationship as something to preserve rather than something to actively exploit.

Establishment happens once. After that, the hot path is the multiplier. The square is not recalculated. The square root is not taken.

## Scale identity, already established

For any positive scale factor k:

(3k)^2 + (4k)^2 = (5k)^2

Divide by k^2:

9 + 16 = 25

The relationship does not depend on k. There is no reason to recalculate a square root to scale this triangle.

## Direct multipliers

Ratios already seated: sin θ = 3/5, cos θ = 4/5, tan θ = 3/4. The cells he left blank are those ratios, arranged as one multiply from the known side. Divide first when the divisor divides the known integer.

| Known dimension | Required dimension | Direct multiplier | Divide-first on an integer member |
|---|---|---|---|
| Short leg | Long leg | 4/3 | (a/3)×4 |
| Short leg | Hypotenuse | 5/3 | (a/3)×5 |
| Long leg | Short leg | 3/4 | (b/4)×3 |
| Long leg | Hypotenuse | 5/4 | (b/4)×5 |
| Hypotenuse | Short leg | 3/5 | (c/5)×3 |
| Hypotenuse | Long leg | 4/5 | (c/5)×4 |

One known side selects one row. Stop. Do not form the other sides unless they are the required dimension.

## Membership, then one path

Positive legs. His ordered test, a the short-leg candidate and b the long-leg candidate:

4a = 3b

If the caller has not ordered the legs, the same test is tried once the other way (4b = 3a). That is orientation, not a second relationship. If neither equality holds, this gate does not emit a hypotenuse.

If it holds:

c = 5a/3 = 5b/4

Those two are the same value. The hot path evaluates one of them. It does not evaluate both, and it does not square either leg.

When both legs are integers and both divisors divide, the single path used here is the one in his example, the long leg: (b/4)×5. The short-leg formula is an audit witness, not a second hot-path evaluation.

## His example

Known long leg 12.

c = (12/4)×5 = 15

Short leg = (12/4)×3 = 9

Check, audit only: 4×9 = 3×12, and 9²+12² = 15². The hot path did not use those squares.

No square roots, no trigonometric functions, no floating-point, no iteration.

A positive non-integer scale stays on an exact ratio. k = 1/2 gives sides 3/2, 2, 5/2. Hypotenuse = (3/2)×(5/3) = 5/2. Still no root.

An unlike pair fails the cross-multiply. Legs 3 and 5: 4×3 ≠ 3×5. No hypotenuse is emitted. They are not forced into this family.

## What does not move

The isosceles right triangle still has c² = 2a². Its hypotenuse is not a rational multiplier of the leg. That exact squared form stays until a numerical length is required. This exploit path is the 3–4–5 case, where the third side is rational.

Arbitrary square roots and trigonometric values still cannot always be reduced to rationals. Where an exact equivalent exists, use it. Where it does not, keep the symbolic relationship and defer approximation until the instrument's accuracy requires a number.

## Revised MAM gate

The question from the sibling map stays in front:

Can the relationship be expressed in a form that makes the algorithm unnecessary?

Added, his revision: do not stop at identifying an equivalent relationship. Select the most computationally efficacious exact equivalent available for the given inputs.

Establish equivalence once. Reuse it indefinitely. One known input takes one multiplier.

That selection is the KBLD9 preliminary gate's second clause. It is stated. It is not a coded dispatcher.

Same scope he already named: mathematics, memory addressing, token retrieval, network routing, signal processing, and validation.

The least expensive computation is the one whose result has already been established by the relationship, taken by the cheapest exact path still in hand.

## Validation

Script: artifacts/efficacious_equivalent_check.py
SHA-256 58edc2dee71248e53e9437f297163932ddffc87dd7331bf81dc6be34a6c2ed97
Size: 2916
Result: PASS
Covered: scale cancel 9+16=25; six multipliers on k = 1,2,3,4,7,25; unordered legs; example 12 → 15 and 9; Fraction k = 1/2; unlike legs 3 and 5 refused.
No float. No sqrt.

## Not waived

Do No Harm and REFLEX are not algorithms this question may delete. Correctness still applies to the multiplier that remains.

## Open

Coded KBLD9 dispatcher, only if he names it. Shepherd copy, not done. The short Box file from the sibling seal (2654742714354, 2649 bytes) is still not that seal.
