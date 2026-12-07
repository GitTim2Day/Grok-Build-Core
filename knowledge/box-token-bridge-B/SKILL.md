# box-token-bridge-B

**Status:** SEALED 2026-12-07. Production bridge.
**Source:** knowledge/box_token_bridge_B.py (GitHub GitTim2Day/Grok-Build-Core)
**Contract:** positive magnitude return codes, direction flag in bloom cell, token masking, fail-closed.

## Purpose
Resolve a Box access token from environment or local files, inject it into a child process environment only, redact any token echo from child output, and append one six-pillar bloom cell per run.

## Token Resolution Order (stop on first hit)
1. Environment variable BOX_ACCESS_TOKEN
2. ~/.config/box/access_token
3. ~/.box/access_token
4. ~/.local/share/box/access_token

## Refusal Conditions (fail-closed, direction -1)
- Symlink at token path: refused
- Group-readable or world-readable/writable: refused
- File missing across all sources: no-token
- Callee script missing: callee-missing
- Token appears in child stdout/stderr: token-leak-detected
- Child timeout (5s): timeout
- Child nonzero exit: child-nonzero, stderr redacted

## Bloom Cell (append-only JSONL)
- prev_hash, rc_mag (positive), direction (+1 pass / -1 refuse), src, detail, masked (length+****), cell_hash
- Hash covers all fields; chain is tamper-evident
- External head checkpoint required to catch full forward rewrite

## Do-No-Harm Gate
- No live Box upload fires without explicit human authorization
- Token never written to disk, logs, or bloom cells — masked form only
- Sandbox-save-immediately rule: every response saved to GitHub + Gmail before proceeding

## Specialized Siblings (not production)
- bridge_A_neg_adapter.py: negative rc + string adapter (magnitude x -1)
- bridge_C_string_tokens.py: pure PASS/REFUSE string tokens, always exits 0

## Validation
19/19 cases, zero leaks, all three variants compared 2026-12-07.
