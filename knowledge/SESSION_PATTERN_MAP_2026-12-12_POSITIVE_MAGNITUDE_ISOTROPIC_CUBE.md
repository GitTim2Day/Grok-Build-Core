# SESSION_PATTERN_MAP_2026-12-12_POSITIVE_MAGNITUDE_ISOTROPIC_CUBE

**Stamp:** 2026-12-12T00:26:00-05:00 America/New_York  
**Sitting:** Positive-magnitude isotropic cube / direction-only lattice / helix trains  
**HIT:** Outline proposal + Build prompt sealed on yes to seal-the-night.  
**VAL:** Email hop first, then reachable shelves.  
**MISS:** none material on the proposal.  
**OPEN:** Build execution of the skeleton when named.  

## Core locks from this sitting
- Three identical axes. All cell values are positive truncated digit strings only (ExactCut toward zero on positive magnitude). No float64. No negatives stored in cells.
- Direction is an explicit flag only (+1 or −1) on steps/links. Canonical: positive magnitude + direction flag. Subtraction eliminated as primitive.
- Projections: horizontal, vertical, multi-direction diagonals as uniform unit positive steps. Pole-free great-circle equivalents.
- Zigzag → helix by cycling positive steps across axes with rotating direction flags. Double helix = two phase-offset chains.
- Extension: add row/column/layer = extend axis length + append positive data only.
- Six-pillar provenance. Fail-closed. Edge (Pi 5 / A15) local only.

## Build prompt (ready to paste)
```
Build a minimal positive-magnitude isotropic cube for discrete no-float connections.

Requirements (strict):
- Three identical axes. All cell values are positive truncated digit strings only (ExactCut toward zero on the positive magnitude). No float64, no negative numbers stored in cells.
- Direction is an explicit flag only (+1 or -1) carried on steps/links, never inside cell values. Canonical operation: positive magnitude + direction flag.
- Support uniform projections: horizontal, vertical, and multi-direction diagonals as unit positive steps.
- Implement zigzag-to-helix: cycling positive steps across the three axes with rotating direction flags. Include a double-helix pair offset by a constant step count.
- Extension: adding a row/column/layer appends only positive data and increases axis length.
- Six-pillar provenance on every cell or link. Fail-closed. Edge-compatible (Pi 5 / A15 constraints, local only, no cloud).
- Deliver: short Python skeleton + matching BW BASIC fragment, a tiny example cube (8³ or smaller), one helix walk, one double-helix, and a validation that confirms all stored values stay positive and truncation is toward zero on magnitude first.

Use string path throughout. Do not introduce floating-point intermediates. Output the code and a one-page contract summary.
```

## Sibling notes
Sibling of direction-only-arithmetic (2026-11-16), ExactCut, and prior SVCT helical wave maps. Not a merge.

Pointer only. Body is this map + the prompt.  
SHA-256: 962b3310896bcd58ad17c79f59b8133b3d6c7da2e10be40c135205a0196d9658
Ledger hop: 1a268b7c365f5d4f
EOF
