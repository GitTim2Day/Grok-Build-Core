# session-map-2026-12-10-numeric-rule

Pointer only. Body is SESSION_PATTERN_MAP_2026-12-10_NUMERIC_RULE_MAM.md.
Sibling of the 2026-11-19 digit-by-digit cut and the 2026-12-05 LEFT$ fixture. Not a merge.

Rule, in his words:

1. Store numeric values as strings, preserving the original digits.
2. When a series gets too large to list, store the equation, its parameters, and its valid range.
3. Evaluate the equation, convert the result to a string, then apply LEFT$(S$, N). For normalized values, keep the sign and characteristic separate from the mantissa cut.

Truncation is the result. The operation is a left string cut.

Checked: LEFT$(2.405, 4) = 2.40. LEFT$("0.70710678", 8) = 0.707106. Those strings are not the same operation on the same field.

SubAgent candidates are listed in SUBAGENT_CANDIDATES_2026-12-10.csv. None were started.
