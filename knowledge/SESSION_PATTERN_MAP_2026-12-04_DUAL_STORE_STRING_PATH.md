# SESSION_PATTERN_MAP_2026-12-04_DUAL_STORE_STRING_PATH

America/New_York 2026-12-04 19:24 EST

## Summary of alternative contributions

Dual-store design for Pi 5 / BW BASIC string path:

- **Alphanumeric store**: complete String$ rows retained as-is. Six-pillar SVCT provenance. Bidirectional index.

- **Numbers-only store**: pure numeric intake → immediate ExactCut truncation to string$ (digit-by-digit left-to-right, toward zero, no float64). Stores truncated string + six-pillar row only. Keeps OEIS and pure numeric series free of float contamination while preserving full string length and provenance.

Both under shared bidirectional index. Aligns with ExactCut, direction-only arithmetic, six-pillar SVCT, Tim’s Tables.

## Reflection notes

Numbers path for clean ratio/OEIS spines. Alphanumeric for flexible complete rows. Wire into brain_control.bas GOSUB as needed.

Pointer skill candidate: session-map-2026-12-04-dual-store-string-path
