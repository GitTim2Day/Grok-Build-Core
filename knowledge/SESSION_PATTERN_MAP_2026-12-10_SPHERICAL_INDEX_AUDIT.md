# SESSION PATTERN MAP 2026-12-10 SPHERICAL INDEX AUDIT

Stamp: 2026-12-10T07:40:28-05:00 America/New_York
Pointer: session-map-2026-12-10-spherical-index-audit
Sibling of medical-dicom and kbld-gosub-primitives. Not a merge.
Six pillars: content · context · data · time · semantics · validation

## HIT

This sitting confirmed DICOM/.dcm as KBL Pipeline Phase 1 medical imaging, then did not write a diagnostic model. The runnable edge pieces named at the start were voxel/spherical indexing, Shepherd clean, and the provenance/audit chain. Full diagnostic models stay out of scope for Pi 5 and the A15.

medical-dicom was loaded. Its body still names pydicom, MONAI, and nnU-Net. That body is not the edge contract. The edge override is: no volume decode, no segmentation, no cloud, fail-closed.

GOSUB_DICOM_HEADER_GATE was named at 2026-12-09T00:00:16-05:00 and not written. A tag-validation review followed. An empty send did not authorize the gate. The next explicit order was the spherical index, then the audit chain, then a comparison of the three results.

## Tag review (not code)

improved_validator.py is a float64 cube gate. It quarantines non-finite cells, passes finite cells through EV2, keeps resonance as a diagnostic, and hashes those bytes. It is not a DICOM tag gate. DIVERSITY_FAIL 0.90 is not ported onto tags. One required miss is REFUSE.

Part 10 requires the DICM marker. Group 0002 Type 1: (0002,0000) (0002,0001) (0002,0002) (0002,0003) (0002,0010) (0002,0012). Unknown transfer syntax stops the parse. Type 2 empty is legal and is not filled with zero. Pixel bytes (7FE0,0010) are not read. Group 0010 and other direct identifiers are checked for presence, VR, and VM only. The audit line stores tag, VR, length, and SHA-256, not the value. EV2 does not run on header strings.

## What was run

Sealed calls only for bounds, spherical coordinates, and the hash:

- gosub_validate_bounds
- gosub_spherical_coords (theta, phi already truncated toward zero at 6 places)
- gosub_provenance_hash (previous hash plus canonical row, no wall-clock in the digest)

The 60-degree index is a cut on those truncated angles. It does not replace the sealed GOSUBs. Sector and polar band are half-open 60-degree bins. The south pole (phi = pi) closes band 2. Shell is trunc(r) toward zero. Shell 0 is refused. Radius 0 is refused. No stored zero.

Bounds in micro-radians: 0, 1047197, 2094395, 3141592, 4188790, 5235987, 6283185.

## The three

| Case | Coords | Status | Sector | Band | Shell | r | theta | phi | Reason |
|---|---|---|---|---|---|---|---|---|---|
| eq-x | 1, 0, 0 | PASS | 0 | 1 | 1 | 1.000000 | 0.000000 | 1.570796 | |
| sec-1 | 1, 2, 0 | PASS | 1 | 1 | 2 | 2.236067 | 1.107148 | 1.570796 | |
| origin | 0, 0, 0 | REFUSE | | | | | | | below-MinRadius |

Canonical rows:

- eq-x|PASS|1|0|0|1.000000|0.000000|1.570796|0|1|1|
- sec-1|PASS|1|2|0|2.236067|1.107148|1.570796|1|1|2|
- origin|REFUSE|0|0|0|||||||below-MinRadius

Chain:

- eq-x genesis 7e4583b65464fdad71005b57abcbce1d58ba7ee7963004c26b7ba379f8245a0c
- sec-1 8f4d0a77480183bb13de82ef3029a38dccb42af75b69341d0cbcf169164ea462
- origin 78d011309d102c16ba2471aaa9e133915263d7cbf6751437a49886a11ba9ea56

Chain verify: PASS. Second pass: same three hashes. One-digit sector change on sec-1: link-1-hash FAIL.

Checked and not part of the three:

- south (0, 0, -1) PASS sector 0 band 2 shell 1
- neg-x (-1, 0, 0) PASS sector 3 band 1 shell 1 (180 degrees opens the next sector)
- nan REFUSE invalid-coord-NaN-Inf-or-type

Script SHA-256 1c16013b377d6d67ed107d15ab0d50772b4959fa42baec3bfde498f6be5801f5 size 6268.
Run output SHA-256 9e5927affc2024141aedc1e1f674a61c0ff0bad04aa71b6dc039ed629345b7e1 size 883.
Re-run on 2026-12-10 matched the 2026-12-09 result. ALL GREEN.

## AUDIT

Pattern match, then map, then this audit, then the map again.

- The November 30 clock inside the opening paste was not used as live.
- The header gate stayed unwritten until a yes. The empty send was not a yes. That hold is not a miss.
- The three compared here are three index cases under one chain. They are not Shepherd clean, and they are not the header gate. If "the three" meant index, clean, and audit, the clean leg is still open. It was not invented on this save.
- No PHI. Synthetic coordinates only. No diagnosis. No pixel array.
- BASIC twin not written. Python calls the sealed primitives.
- medical-dicom was not edited. The edge override is recorded here, not patched into that skill.
- MinRadius on the origin is the sealed numeric floor (r = 0). These inputs are voxel-index units, not a claim that the coordinates are meters.

## MISS

None material on the run. The open clean-leg reading is recorded above and left open.

## OPEN

- GOSUB_DICOM_HEADER_GATE still unwritten.
- Shepherd clean not run.
- BASIC twin not written.
- Wire onto shepherd only when named. He handles Shepherd.

## VAL

Produce, re-run, tamper, re-run. Chain holds. Tamper fails closed. Refusal is chained. No token was invented for the origin.
