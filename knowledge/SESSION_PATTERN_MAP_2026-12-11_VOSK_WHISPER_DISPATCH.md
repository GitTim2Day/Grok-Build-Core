# SESSION_PATTERN_MAP_2026-12-11_VOSK_WHISPER_DISPATCH

Sealed 2026-12-11T12:35 America/New_York

## Axis
Vosk always-on ear, Whisper.cpp fast path, Grok cloud-only fallback.

## Dispatch Order
1. **Vosk resident ear.** Wake word Hey Shepherd. Partials stream. Confidence bar: state 0 bar 0.85 wake, state 1 bar 0.60 reply. DISCARD cycles to suspend. Adversarial 3 loops, 24 cases, 0 crashes, 15 REFLEX.
2. **GOSUB 1 validate.** KBLD9 tokenizes and cleans on string path. Non-blocking. Returns to listen loop. Target 10000 return.
3. **GOSUB 2 send.** Trusted payload only moves from Vosk to AI. Check separated from send. Send failure retries without re-listening.
4. **KBLD9 both sides of CSV.** Inbound scrub before storage. Outbound re-validate on reassembly. Provenance unbroken both directions.
5. **SQLite overflow valve.** CSV can't hold it, SQLite catches it. Same valve sealed in CSVSONL.
6. **Hooks.** Vosk return fires validate GOSUB when confidence clears bar. CSV file-close fires KBLD9 before seal. No polling, no manual step.
7. **Whisper speed.** Tiny or base quantized Q4/Q5. Thread 4 pinned to Pi 5 big cores. Faster-whisper CTranslate2 backend, double speed on ARM. Gated: runs only on completed utterance, not stream.
8. **Grok.** Cloud only. Local pair fails to resolve before Grok is called.

## Placeholders Open
Motor cortex node, AirPods selector, now-ny timestamp, any named addition.

## Six-Pillar SVCT
Content, context, data, time, semantics, validation held.

## Shelf Writes
GitHub Grok-Build-Core knowledge/, Notion child, Box root. Drive gap user-owned.

Pointer skill: session-map-2026-12-11-vosk-whisper-dispatch.