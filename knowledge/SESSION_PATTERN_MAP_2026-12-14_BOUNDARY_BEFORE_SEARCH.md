# SESSION_PATTERN_MAP_2026-12-14_BOUNDARY_BEFORE_SEARCH

Stamp: 2026-12-14T21:37:39-05:00
Trigger: Establish the boundary of a valid solution before the search. Stop when the justified accuracy is reached.
Owner: Timothy H. Norman
Clock: America/New_York
Sibling of: SESSION_PATTERN_MAP_2026-12-14_DIRECTION_ADDRESS.md (SHA-256 5dae290bb99dfb153eef04236999bf17a3b6a82639d27b4158894ad059dc21d0). Not a merge. Not a coded dispatcher.

## Readings of the cut words

"ider" is read as "Consider." "trial ''" is read as "trial and error." "in ate" is read as "integrate." Those are the words that fit the sentence. The integral sentence itself stopped at "with a known error." No function, no interval, and no accuracy were named. They are not filled in.

## The order he stated

| Conventional | Relationship first |
|---|---|
| Generate numerous candidates | Establish valid mathematical boundaries |
| Test each candidate | Eliminate incompatible candidates upfront |
| Repeatedly adjust parameters | Derive parameters from existing relationships |
| Use predetermined computational precision | Establish necessary precision from measurement uncertainty |
| Recalculate previously solved relationships | Retrieve validated SVCT references |
| Continue until convergence | Stop when the justified accuracy is achieved |

This is the same MAM question in search form. Can the boundary make the candidate search unnecessary? If yes, do not generate the candidates the boundary already excludes. Do not recalculate a relationship a validated SVCT reference already holds. Do not keep going after the justified accuracy.

## Trapezoidal bound, not his missing example

For a smooth function on an interval of length L = b − a, with |f''(x)| ≤ M, the composite trapezoidal rule on n equal panels has some ξ where

E = − L h² / 12 · f''(ξ), h = L / n

so

|E| ≤ L³ M / (12 n²)

The necessary precision is the measurement accuracy ε, not a predetermined digit count. Require the bound ≤ ε, with L > 0, M ≥ 0, ε > 0:

n² ≥ L³ M / (12 ε)

Use the smallest integer n that satisfies that. One quadrature at that n. Stop. That is not "continue until convergence."

If M = 0, the second derivative does not ask for more panels. One panel is enough for this bound.

If ε is missing or not positive, the boundary is not established. Do not start the search.

The bound needs a real M. A function whose second derivative is not bounded does not get this shortcut. The bound is an upper limit, not the exact error, unless f'' is constant.

## Check, labeled as a check

Not the unfinished example. L = 2, M = 12, ε = 1.

n² ≥ 8. n = 2 gives |E| ≤ 2, which misses. n = 3 gives |E| ≤ 8/9, which holds. The count stops at 3. A fourth panel is not required by this bound.

Script: artifacts/boundary_before_search_check.py
SHA-256 38cd7456d17ccae3449f87a5895290910891d59c9ff0a9e17a370a9f4e7418d2
Size: 2741
Result: PASS
No float. The panel count is the smallest integer whose square meets the bound. It is not a repeated integration.

## Not waived

Do No Harm and REFLEX are not retired by a shorter search. An incompatible candidate stays out. A missing accuracy does not become a guess.

## Open

The function, the interval, and the accuracy in his sentence, not named. A second-derivative bound that has not been established, no shortcut. Coded dispatcher, only if he names it.
