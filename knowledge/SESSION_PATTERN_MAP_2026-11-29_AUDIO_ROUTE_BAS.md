# SESSION_PATTERN_MAP_2026-11-29_AUDIO_ROUTE_BAS

Sitting 2026-11-29T20:59 America/New_York · audio-route.bas device leaf sorter · HIT bwbasic run on shepherd Pi 5 returned ROUTE:default AIRPODS_PRESENT:0 EMEET_OK:1 JBL_OK:0 · VAL three GOSUBs (1000 AirPods, 2000 eMeet, 3000 JBL) + 9000 route decision live and correct · miss AirPods and JBL sinks not present in pactl at run time · open wire SINK$ into Piper voice loop when named.

## Content
audio-route.bas — device leaf sorter for Pi 5 shepherd.
GOSUB 100 entry.
Returns AIRPODS_PRESENT, EMEET_OK, JBL_OK.
Route decision sets SINK$ to AirPods | JBL | default.
EMEET_OK informational this pass.
Observed run: eMeet present, no AirPods/JBL sinks, fell to default.

## Context
Called before Vosk and before Piper.
Sibling of voice-seat circular loop and device-leaves-expansion.
English core remains unaltered; this is outer leaf detection only.

## Data
File on shepherd: ~/audio-route.bas
Run: bwbasic ~/audio-route.bas
Output:
ROUTE:default
AIRPODS_PRESENT: 0
EMEET_OK: 1
JBL_OK: 0

## Time
2026-11-29T20:59 America/New_York

## Semantics
Presence detection via pactl sinks and v4l2-ctl.
Fail-closed to default when no preferred sink.
No float64. Integer flags only.

## Validation
HIT observed clean run matching contract.
VAL three GOSUBs and route decision correct.
MISS none on logic; sinks simply absent at that moment.
OPEN wire into live voice loop only if named.

Six-pillar SVCT: content · context · data · time · semantics · validation
Pointer skill session-map-2026-11-29-audio-route-bas
Sibling of device-leaves and voice-seat maps, not a merge.
Ledger hop 1a22a2e6c09a5ef6
