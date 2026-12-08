# Box Token Bridge CONNECTER

Proven live on shepherd (Raspberry Pi 5) 2026-12-07.

## Purpose
Resolve a Box access token from environment or mode-600 local file, inject it only through the environment to a child process, and run either the upload or download callee. Fail-closed. Token never appears in cells, logs, or argv. Mask only (length + ****).

## Call shape
```bash
python3 box_token_bridge.py box_binary_upload.py /path/to/file
python3 box_token_bridge.py box_binary_download.py FILE_ID /path/to/output
```

## Token resolution order
1. BOX_ACCESS_TOKEN environment variable
2. ~/.config/box/access_token (mode 600, owner-only)
3. ~/.box/access_token
4. ~/.local/share/box/access_token

Symlinks and group/other-readable files are refused.

## Proven results
- Upload: PASS (file ID 2640208245446)
- Download: PASS (same file retrieved)
- Token source: ~/.config/box/access_token
- Mask observed: 32****

## Files
- knowledge/box_token_bridge.py
- knowledge/box_binary_upload.py
- knowledge/box_binary_download.py

Sibling of other CONNECTER entries. Not a merge.
