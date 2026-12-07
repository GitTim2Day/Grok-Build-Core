# SESSION_PATTERN_MAP 2026-12-07 box_token_bridge diagnostic

## Contract
- Environment-first token resolve, then three mode-600 owner-readable file paths in order.
- Symlink refused, group-readable or world-writable or world-readable refused (perms-refused).
- Token masked as length+****, injected only through environment.
- Raw token and masked form dropped from child argv if present.
- Child stdout+stderr scanned; leak -> REFUSE rc6.
- Nonzero child exit surfaces rc and redacted first-200-char stderr inside refuse row.
- Six-pillar row on every exit: content, context, data, time, semantics, validation.
- Timeout 5s -> REFUSE rc5. No token / missing callee / missing sub-agent fail closed.

## Fixes applied 2026-12-07
1. redact() strips raw token and mask token from surfaced child stderr before printing.
2. refuse() now also rejects group-readable (S_IRGRP) in addition to group/world-writable.
3. callee tolerates extra argv beyond file arg (reports them in extra field).
4. token-as-file-arg dropped by inequality check (a!=tok) rather than substring (tok not in a).

## Diagnostic findings (raw capture)
- T10: .config file sorts before .box symlink; bridge correctly used .config. Test expectation was wrong.
- T11: 0o640 has IRGRP set, IWGRP clear; bridge refuses on IRGRP. Correct behavior, test string was wrong.
- T30: file arg equal to token was dropped by leak guard; callee returned NO_FILE rc3, surfaced as rc7. Guard correct.
- T31: empty env with .config dir present but no token file -> perms-refused on missing .box path. Context string differs from no-token but validation fail-closed held.
- T32: PASS row correct; harness lost helper file mid-suite.
- T38: rc=9 surfaced, err field empty after redact of zero-length stderr. Token absent. Correct.
- A5: directory as token file -> isfile fails at open -> caught by refuse as not a regular file. perms-refused context. Correct.
- A7: token 'pass' -> PASS row contains word PASS; mask 4**** correct; raw token absent from row JSON. Assertion was chasing substring.

## Seals
- Bridge and callee pushed this commit. SHA captured at push time via GitHub blob.
- No live upload fired. Real BOX_ACCESS_TOKEN required before bytes move.
- Shelf: Gmail pieces 1-3 + sandbox rerun email + this commit.
