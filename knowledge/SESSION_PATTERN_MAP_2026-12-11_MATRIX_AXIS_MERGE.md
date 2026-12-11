# SESSION_PATTERN_MAP_2026-12-11_MATRIX_AXIS_MERGE

Timothy direction 2026-12-11: function axis and characteristic axis are the same thing. Merged into one coordinate per item.

## Axis values (31) with item counts

| Axis value | Count | Items |
|---|---|---|
| system spec | 1 | A01 |
| earned prototype | 1 | A02 |
| earned routine | 1 | A03 |
| readiness note | 1 | A04 |
| design awaiting review | 1 | A05 |
| shelf | 1 | A06 |
| time shelf | 1 | A07 |
| BASIC routine | 3 | A08 A09 A20 |
| verbatim skeleton | 1 | A10 |
| flagged port | 1 | A11 |
| other-seat asserted code | 1 | A12 |
| decision record | 1 | A13 |
| standing private path | 1 | A14 |
| sealed skill | 2 | A15 A28 |
| trigger rule | 1 | A16 |
| standing-down sub-agent | 1 | A17 |
| design stub | 1 | A18 |
| empty placeholder | 1 | A19 |
| asserted dry-run | 1 | A21 |
| publish-gate skeleton | 1 | A24 |
| queued item | 4 | A34 A35 A36 A37 |
| related brain leaf | 1 | A38 |
| active bot seat | 6 | B02 B03 B04 B05 B07 B08 |
| retired unverified seat | 2 | B01 B09 |
| group room | 1 | B06 |
| external voice agent | 1 | B10 |
| external seat plus command | 1 | B11 |
| edge device | 1 | B13 |
| voice sub-agent | 1 | B14 |
| transient executor | 1 | B17 |
| platform MCP connector | 18 | C01-C18 |

Total: 73 items. Empty axis cells: 0.

## Flagged cells (status claim vs physical state disagree)

- A19 empty placeholder: 0-byte files claiming 6/6 tests. Impossible cell. Do not treat as sealed code.
- A22 Wix: header claims 1360 bytes sha 0b0a1a9e...; disk 1958 bytes sha 92cb28d7.... CONFLICT. Do not pick one.
- A23 Vercel: header claims 1921 bytes sha d6db2c36...; disk 2192 bytes sha 2a3008b3.... CONFLICT. Do not pick one.
- A33 Box binary upload: quoted hash 63 hex chars, malformed. UNVERIFIED.
- B14 Hey Shepherd voice pilot: mail copy has stripped indents and corrupted OLLAMA_HOST. Do not run the copy.

## Pi-five verification cell (earned + Pi-verified) - EMPTY, actionable

- A08 seal-check.bas: 19/19 PASS box-tested. Pi run NOT done. Refuses kbld9/protected and svct_v20* paths. X31 5000-char guard.
- A09 kbl_phase1_medical_edge.bas: 28/28 PASS box-tested. Pi run NOT done. Same guards. Known defect X31 archived not applied.
- Recommended order: A08 first (boot-adjacent, runs every sitting), then A09.
- No sudo. Timothy validation required before run.

## Queued cheap-copies A34-A37 dependency rank

1. A35 boot check - boot runs every sitting, highest frequency
2. A34 Pi 5 OCR - follows A09 pattern
3. A36 Gmail hop Pi-local - follows A15 pattern
4. A37 brain control - depends on A08/A09 Pi verification landing first

Usage-estimate-first rule applies before each build (standing Build rule).

## Shelves

- GitHub: GitTim2Day/Grok-Build-Core knowledge/ (this file)
- Box: uploaded same content
- Notion: child under 40ac9bfe-3aff-817c-975a-eca59d3280fe
- Drive: gap, no upload tool from this seat
- Gmail: ledger hop draft to both addresses

Six-pillar SVCT: content context data time semantics validation.
Append-only. No bots started. No extra usage credits.

2026-12-11T12:35 America/New_York