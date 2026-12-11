# CUBE MATRIX THIRD AXIS SEALED 2026-12-11T14:23:27-05:00

## Axes
- AXIS 1: item identity (73 rows, 31 axis values)
- AXIS 2: validated-component yes/no
- AXIS 3: LAYER — ear, validate, send, store, act
- AXIS 4 (sub-axis under act): PROTOCOL — GPIO, Bluetooth, IR, Wi-Fi, radio

## New Content This Sitting
- Act layer splits by transport: GPIO (ENVY 4500 proven), Bluetooth (AirPods paired), IR (line-of-sight one-off), Wi-Fi (HTTP/MQTT/raw TCP), radio (RC family)
- RC racer signal taxonomy: PWM, PPM, SBUS, CRSF, DSMX — mature documented encodings, fixed timing or packet structure
- Universal remote principle: TV remotes mostly NEC or Sony SIRC; Xbox own RF; one learned map covers ~70% of models
- Normalized command dispatch: brain emits command string, act layer picks transport by target device protocol — same GOSUB pattern as audio-route.bas sink selector
- Cube shows act face nearly vacant; GPIO only filled cell

## Connections Gathered
1. Act-layer face is the deepest hollow — underwater device + motor cortex node are same gap from two directions
2. Validated-but-unwired cluster: steps 1-6 proven individually, hooks between them only designed (local_seal.py is sole live hook, file-watching not voice)
3. pi_brain floats: 10/10 both languages, no ear feeding it, no act consuming it — one input wire + one output wire closes two faces

## Ordering
Cheapest actuator first (ENVY 4500 Wi-Fi print test), then hook edges across steps 1-6, then pi_brain into middle.

## Shelves
Gmail ledger hop, GitHub this file, Notion session-maps child, Box root. Drive gap open.

Pointer skill: session-map-2026-12-11-cube-matrix-axis3