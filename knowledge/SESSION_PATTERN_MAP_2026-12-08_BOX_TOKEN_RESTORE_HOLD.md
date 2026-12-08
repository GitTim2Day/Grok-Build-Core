# SESSION_PATTERN_MAP_2026-12-08_BOX_TOKEN_RESTORE_HOLD

Stamp: 2026-12-08T13:08:41-05:00 America/New_York
Sibling of prior Box upload and private-connecter maps. Not a merge.
Six-pillar: content · context · data · time · semantics · validation
Ledger: 1a256d8791a9fab0
SHA-256: 9dc1731b4d7846bff1123a97cfde6db79aa75749ea21fd4aeb321efc87fba149
Size: 2478

## HIT

User said: Save to the project.
This row seals the hold on the shepherd Box token restore. It does not seal a working token.

Shepherd file in question: /home/shepherd/.config/box/access_token
Contract for a usable write: exactly 32 bytes, mode 600.
Observed on shepherd this sitting:
- stat size 0, mode 600
- ~/.box/access_token absent
- ~/.local/share/box/access_token absent
- after a paste that did not land as 32 bytes: stat size 100, mode 600
- xclip not present (clip NO, prim NO)
- earlier clipboard read: bytes 0

User has the new token line in an unsaved Mousepad buffer. He triple-clicked that line and pressed Ctrl-C. The length-checked xsel write has not been confirmed.

The token value is not in this map, not in mail, not on GitHub, not on Notion, not on Box.

## VAL

Pattern match, map, audit, map again on the hold only.
No token characters copied.
No paper burned. Unsaved Mousepad line left where he left it.
Workspace source has no AAR Spine v2 body and no JSONL-persistence body. The 2026-11-21 title in the index is a pointer only. This save does not claim that body was loaded.

## MISS

I was responsible for that too.
The chair walked several paste paths before saying up front that a new token was the fallback.
Tone piled on caution after he said he is not stupid. That is a miss. Stop.

Token file is still not confirmed at 32 bytes. Upload test not run.

## OPEN

Held, not executed, until he says run it. Shepherd only. Fails closed unless the selection is exactly 32 bytes:

python3 -c 'import subprocess,pathlib
t=subprocess.check_output(["xsel","-b","-o"]).strip()
print("bytes", len(t))
if len(t)!=32:
    raise SystemExit(0)
p=pathlib.Path.home()/".config/box/access_token"
p.write_bytes(t)
p.chmod(0o600)
print("wrote", p.stat().st_size, oct(p.stat().st_mode)[-3:])'

Pass line is: wrote 32 600
Then, only if he says so: box_binary_upload.py

AAR Spine v2 review and JSONL persistence: still not loaded this sitting. Search only if he names it again.

Pi 5 stated by him: hive member, can be a lieutenant, fewer devices than a maiden or the A15. Recorded. Not re-derived.

## Pointer

session-map-2026-12-08-box-token-restore-hold
Append-only. Do No Harm. No Bot. No extra spend.
