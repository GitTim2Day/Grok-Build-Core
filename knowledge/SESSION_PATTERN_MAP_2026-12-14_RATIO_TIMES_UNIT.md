# SESSION_PATTERN_MAP_2026-12-14_RATIO_TIMES_UNIT

Stamp: 2026-12-14T18:25:20-05:00
Trigger: The ratio is the template. The unit is the variable. Put Ratio × Unit = Dimension on the MAM gate.
Owner: Timothy H. Norman
Clock: America/New_York
Sibling of: SESSION_PATTERN_MAP_2026-12-14_EFFICACIOUS_EQUIVALENT.md (SHA-256 24ede5a358a65d9575449cabf634e65b3a9dce8b8f93923f06d0dae069b6abd1) and SESSION_PATTERN_MAP_2026-12-14_RELATIONSHIP_BEFORE_ALGORITHM.md (SHA-256 99c9a177d8adb75b1870a21f57b717cc1280bf94e8dbc733573290015771b819). Not a merge. Not a new triangle law.

## What he corrected into

The ratio is the template. The unit is the variable.

For a right triangle in the 3–4–5 family:

a = 3u, b = 4u, c = 5u

u = a/3 = b/4 = c/5

Establish that one common unit from whichever side is known. Every other dimension is its coefficient times that unit.

## His table

Common unit u = 7

| Coefficient | Unit | Dimension |
|---|---|---|
| 3 | 7 | 21 |
| 4 | 7 | 28 |
| 5 | 7 | 35 |

Audit only, not the hot path: 21² + 28² = 35². The hot path is 3×7, 4×7, 5×7.

## Primitive

u = L_i / R_i

L_j = R_j × u

Ratio × Unit = Dimension.

Any established proportional geometry. Not only 3–4–5. Another template he named: 5–12–13, so u = L/5 = L/12 = L/13 on the matching side. The name after "or" was not in the message. It is not filled in here.

## How this sits on the earlier gate

The question stays in front: Can the relationship be expressed in a form that makes the algorithm unnecessary?

For a proportional template, that form is this primitive, and it is asked before a more expensive algorithm:

1. Establish the ratio template once.
2. Extract the common unit from one known side.
3. Multiply by the required coefficient.
4. Keep the exact relationship.
5. Do not take a root, a power, a trigonometric value, or an iteration to produce a side the template already determines.

One known side, template already established: one division, then one multiply per missing side. The division is not repeated.

The earlier long-leg example is this primitive. Known b = 12, template 3–4–5. u = 12/4 = 3. a = 3×3 = 9. c = 5×3 = 15. Same numbers. One unit, reused.

If a second known side is in hand, extract its unit too. The units must be the same. Legs 21 and 28 both give u = 7, so the hypotenuse is 5×7 = 35. Legs 3 and 5 give u = 1 and u = 5/4. They are not this template. No third side is emitted from it.

A unit that is not an integer stays exact. Short leg 3/2 gives u = 1/2 and sides 3/2, 2, 5/2. No float.

5–12–13, same primitive, not a catalog and not a search. u = 2 gives 10, 24, 26. Those two legs do not agree on a 3–4–5 unit. The template has to be the one that fits. A template is not forced.

Where the coefficient itself is not rational, the primitive still extracts one unit and multiplies by that coefficient once. It does not become an integer triple. The isosceles right triangle remains 1 : 1 : √2. u is the leg. The hypotenuse is u×√2, and the root is not re-derived per scale.

## KBLD9

Stated preliminary gate, not a coded dispatcher. Establish the ratio once. Extract the unit. Multiply the coefficient. Preserve the exact value. Roots, powers, trigonometry, and iteration come after this primitive, and only for what the template does not already decide.

## Validation

Script: artifacts/ratio_times_unit_check.py
SHA-256 e77fa6693572ce4dba0c1f7c47a7d564203226f131fe87403100793f769491a2
Size: 2881
Result: PASS
Covered: template identity 9+16=25; u=7 → 21, 28, 35; each side returns u=7; long leg 12 → u=3 → 9, 12, 15; two-side agreement and the unlike pair 3, 5 refused; Fraction u=1/2; 5–12–13 at u=2 → 10, 24, 26, and those legs refused as 3–4–5.
No float. No square root on the hot path.

## Not waived

Do No Harm and REFLEX are not algorithms this primitive may delete. Correctness still applies to the unit and the coefficient. An unlike pair is not forced into a template.

## Miss kept visible

Hop 1a276ddf00f55c7d said "Full map follows" and then did not carry the full efficacious-equivalent file. I was responsible for that too. That file's SHA-256 and size in the hop match the GitHub object (size 4901). This hop carries this map. The unnamed template after 5–12–13 is not guessed.

## Open

Coded KBLD9 dispatcher, only if he names it. Shepherd copy, not done. The second ratio template, not named.
