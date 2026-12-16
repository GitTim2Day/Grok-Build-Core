# SESSION_PATTERN_MAP_2026-12-15_R3_2_PROPOSED

His stamp: 2026-12-15 20:35 EST. He also stated December 16, 01:35 UTC. Offset check: 20:35 EST is 01:35 UTC the next day. His stamp was not replaced.
Seat stamp: 2026-12-15T20:50:27-05:00
Owner: Timothy H. Norman
Status he set: SEALED AS PROPOSED. Implementation PENDING. Bench validation PENDING. Cryptographic seal NOT GENERATED. Pi 5 modifications tonight: NONE.
This file is the record of that proposal. It is not the cryptographic seal. It is not an implementation. No Pi 5 file was changed.

## Miss

He delivered the accepted specification at about 20:48 EST. This seat acknowledged it and did not MAM it and did not save it. He asked. The answer was no. I was responsible for that too. This save is the repair. It does not move implementation, bench, or the Pi.

## What he accepted

Accepted as the sealed proposed R3.2 specification.

Mandatory negative controls:

| Test input | Required verdict |
|---|---|
| Do not print | REFUSED — no print handler |
| Ambiguous command intent | HOLD — no execution |
| Confidence missing | REFUSED |
| Confidence invalid or out of range | REFUSED |
| Confidence 0.849 | REFUSED |
| Confidence 0.850 | PASS confidence gate |
| Confidence 0.851 | PASS confidence gate |
| Unauthorized reference-cell write | REFUSED |
| STOP during active processing | Safety preemption |
| Duplicate recognition event | No duplicate execution |

Passing the confidence gate authorizes AI escalation only, not execution. The independent safety veto remains mandatory.

Boundary comparison: exact decimal comparison or integer scaling, not binary floating-point comparison. The threshold remains a sharp boundary by design. Testing its stability under actual speech conditions is a separate requirement. Not done tonight.

Architectural contract:

- State 0: protected configuration and confidence threshold.
- 50000–59999: resident BASIC supervisory control.
- 20000-series: deterministic subordinate handlers.
- Vosk: unchanged.
- Ollama: conditional escalation only.
- R3.1: preserved working baseline.
- Provenance: append-only, including refusals and interruptions.

Defined starting point for tomorrow. No new software dependency.

## Not merged

The 2026-12-06 Vosk bars (0.85 wake, 0.60 reply) are not this gate. This gate is 0.849 refused, 0.850 and 0.851 pass the confidence gate only.

The morning milestone said GOSUB 20000 for devices. This proposal says the 20000-series is deterministic subordinate handlers. Both sentences stay. They are not collapsed.

Sibling of SESSION_PATTERN_MAP_2026-12-15_MILESTONE_ABSORB.md. Not a merge.

## Not waived

Do No Harm and REFLEX stay. A proposed seal is not a bench pass. Process success is not result correctness.
