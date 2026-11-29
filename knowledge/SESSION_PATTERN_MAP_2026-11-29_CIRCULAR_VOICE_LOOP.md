# SESSION_PATTERN_MAP_2026-11-29_CIRCULAR_VOICE_LOOP

**Stamp:** 2026-11-29T15:23-0500  
**Seat:** cloud (for shepherd transfer)  
**HIT:** English circular loop written  
**VAL:** script sealed, piper path matches confirmed which piper  
**MISS:** none on this seat  
**OPEN:** run on shepherd; Vosk model path verify; device card for arecord if needed

## Script
- Path: /workspace/artifacts/voice_loop_circular_en.py
- SHA-256: bab7bbaefa8bc2696b9a2008c09588a567fc0174d8ad757b3b62c27a1de4b108
- Size: 3030

## Behavior
- Circular until close phrase
- 12 o'clock dispatcher: wake ("hey shepherd"), pause, close ("good night" / "that's all for the day")
- English transcript core only
- Piper via confirmed /home/shepherd/.local/bin/piper + pw-play
- Fail-closed on empty or non-ASCII

## Transfer
scp or copy to shepherd, then:
python3 voice_loop_circular_en.py

## Sibling
voice_loop_vosk_piper.py (skeleton). Not a merge.

Ledger hop: 1a22988bac62991a
