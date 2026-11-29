# SESSION_PATTERN_MAP_2026-11-29_SCOMA_MQTT_SWITCH

**Stamp:** 2026-11-29T13:33:18-05:00 America/New_York  
**HIT:** Switch SCOMA keep-alive from 196 Hz eMeet tone to local MQTT.  
**VAL:** Script written, SHA sealed.  
**MISS:** shelves pending this hop. Ledger 1a22896c9ecdafd5.  
**OPEN:** Run on shepherd after mosquitto start + paho-mqtt install.  

## Script
- Path: artifacts/scoma_mqtt_keepalive.py
- Size: 1791 bytes
- SHA-256: 11289733c41f18b3cc8d2b5ce49a80ecac2049490b8197119c6f32e446a846f8
- Broker: Mosquitto 127.0.0.1:1883 (already built on shepherd)
- Topics: shepherd/scoma/keepalive (publish every 240 s), shepherd/scoma/status (subscribe)
- Fail-closed, local only, Do No Harm.

## Sibling
Of SESSION_PATTERN_MAP_2026-11-28_SCOMA.md (tone path). Not a merge.  
Tone path remains available; MQTT is the switch under test.

## Next
Email hop to timnorman730@gmail.com and timothy_h_norman@yahoo.com, then shelves.
