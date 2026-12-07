# Vosk Confidence Bar GOSUB 1000

State 0 (suspended/wake): bar 0.85
State 1 (session/reply): bar 0.60
Below bar: DISCARD, cycle to suspend.

## Adversarial Results
- Loop 1: happy path, 0 failures
- Loop 2: range guards, 2 failures caught
- Loop 3: identity check type(state) is int
- Final: 24 cases, 0 crashes, 15 REFLEX

## Open
- C++/Python twins not written
- Thresholds placeholders pending live Vosk log
- Heredoc to shepherd pending

Pointer skill: session-map-2026-12-06-vosk-confidence-bar