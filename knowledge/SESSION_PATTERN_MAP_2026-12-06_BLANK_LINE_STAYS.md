# SESSION_PATTERN_MAP_2026-12-06_BLANK_LINE_STAYS

Sitting 2026-12-06T19:42:00-05:00 America/New_York.
Sibling of the session-context rollback, not a merge. The spine was not changed.

## Pattern

A line with no fields is not a row. It still has a place. That place is the only fact it has.

## Map

- load returns the good rows. A point across the blank still resolves.
- slips names the line, 1-based, and fields "0".
- clean is false while that name remains.
- append adds at the end. The blank stays. Line 3 stays line 3.
- A commas line, a spaces line, a cut-off row, and a row of quoted empty cells refuse the whole file. They are not turned into blanks, not turned into nan or null, and not deleted.
- A commas line beside a blank still refuses the append. The blank stays named.
- A dead fsync restores the prior bytes, blank included.
- A header with one blank under it accepts the first real row and does not eat the blank.
- Blank lines and no header are not repaired.
- Changing the named slip in memory does not change the file.
- Moving blanks to the bottom was considered the same sitting and refused. Line 3 would stop being line 3. The place would be lost. Every append would rewrite the file. Commas lines and old rows would still be there.

## Code

spine/session_context_csv.py
SHA-256 6c79f42b54eb2ad9dead93e0d3189d5447097d078671003d16c0ee74038f08de
size 25281
artifacts/session_context_csv.py matches.
artifacts/drive_check_session_context_csv.py matches.
Suite 51 passed, 0 failed, twice on the seat, then once on each copy.
The 51 is the whole suite, not 51 new checks.

## Miss

The check that changes the named slip used the name before it was saved. The suite died before the assertion. The name was saved. The suite was started over. I was responsible for that too.

## Audit

Pass B. The spine still refuses a blank line as a chain break. This map does not loosen that. Bottom-reassignment is recorded as refused, not left open. No row was deleted. No field was cleared to null. The copies match the seat by diff, not by a second reading of the rule.

## Open

Shepherd copy not done. He handles Shepherd.

Six pillars: content, context, data, time, semantics, validation.
