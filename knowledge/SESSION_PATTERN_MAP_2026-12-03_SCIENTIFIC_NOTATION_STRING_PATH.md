# SESSION_PATTERN_MAP_2026-12-03_SCIENTIFIC_NOTATION_STRING_PATH

Standing 2026-12-03: Scientific notation is handled exclusively on the string path in all scientific domains (physics, math, compounding, chemistry, molecular biology, biological drug production).

- Mantissa is a character string, processed digit-by-digit left-to-right.
- ExactCut truncation toward zero is applied to the significant digits of the mantissa string.
- Exponent is an integer magnitude plus a separate direction flag (±1). No float64 is used to compute or store the exponent or mantissa.
- Permanent value is the truncated mantissa string + exponent magnitude + direction + provenance (six-pillar SVCT token preferred).
- Display reassembly is optional and temporary only.

This supersedes any float-based scientific notation handling. Matches ExactCut contract, 2026-11-16 direction-only arithmetic and exponent-turning-point rules. Banker's rounding remains isolated to money/financing only.

Six pillars: content · context · data · time · semantics · validation.

Ledger hop: 1a23ee43d92d1d16 (To both addresses, subject Grok-Build-Ledger Standing Scientific Notation String Path 2026-12-03).

America/New_York stamp at hop: 2026-12-03 21:31 EST.

Pointer skill: session-map-2026-12-03-scientific-notation-string-path.
Sibling of ExactCut, direction-only-arithmetic, exponent-turning-point. Not a merge.

MAM: pattern match (prior ExactCut + direction-only + exponent rules) → map → audit (consistent, no float64) → pattern map again (locked).
