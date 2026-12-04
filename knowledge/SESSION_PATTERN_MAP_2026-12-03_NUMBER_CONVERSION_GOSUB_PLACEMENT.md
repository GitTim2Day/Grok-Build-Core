# SESSION_PATTERN_MAP_2026-12-03_NUMBER_CONVERSION_GOSUB_PLACEMENT

America/New_York: 2026-12-03T21:13:00-05:00

Standing rule locked:

Number conversion (string ↔ number for calculation or emit) occurs only inside the GOSUB or the immediate leaf designed for that specific use. Not further upriver.

Authoritative permanent value remains the truncated string (digit-by-digit left-to-right, toward zero, no float64 in the permanent path).

Conversion is temporary and local. The result is re-truncated before it is written into any token, next-stage record, or output payload.

Modular substitution applies: a better numeric method replaces only that one GOSUB; nothing upstream changes.

HIT: Agreed. VAL: Matches ExactCut / string-path contracts. MISS: none material. OPEN: sensor adjustment; exact output-band GOSUB numbers when named.

Sibling of ExactCut, truncate-toward-zero, direction-only-arithmetic. Not a merge.

Ledger hop: 1a23ed4b4ef884b6

Notion: 42cc9bfe-3aff-81f7-b027-c366af20d611

Six-pillar: content · context · data · time · semantics · validation
