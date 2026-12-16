# SESSION_PATTERN_MAP_2026-12-15_SHEPHERD_BENCH_WORKBENCH

Map written 2026-12-15T22:41:13-05:00. America/New_York. Sibling of the Shepherd bench notes. Not a merge with the R3.1 checklist or ExactCut maps.

Six pillars: content · context · data · time · semantics · validation.

## Pattern match

The sitting started from a status note about `Shepherd_Bench_Workbench_v0.1.html`. The note said the page was an offline operator console, that synthetic tests had passed, and that a browser had not been launched. The file was not in this workspace. The first reading was of the note only.

Useful portion kept: one offline HTML page, four jobs (define, observe, compare, preserve), append-only SHA-256 chain, hardware off, CONNECTER off, nothing published, Pi untouched. The console is not the brain. Python, BW BASIC, and C++ stay the brain.

Not kept: the table line that said browser testing was already done. Browser storage is scratch, not evidence. `crypto.subtle` does not run on a `file://` page.

Done line, eight steps, unchanged:

1. The HTML opens on the A15. No network except loopback, and only if plain `file://` cannot hash.
2. One test is defined, two observations are entered, one comparison is saved as its own row.
3. Each commit offers one JSONL line. The line holds New York time as text, the kind, the payload, the previous hash, and this row's hash.
4. The first row's previous hash is SHA-256 of the exact text `SHEPHERD_BENCH|v0.1|genesis`.
5. Python `hashlib` recomputes the chain and matches.
6. One changed byte fails and stops.
7. Browser scratch is cleared. The page comes back empty. Loading the JSONL plus the separate tail file restores the chain.
8. The Pi is still untouched.

Added and locked this sitting:

- UTF-8, no BOM. One JSON object, keys sorted, no extra whitespace. SHA-256 covers those bytes only, not the LF. The file uses LF between rows. Python and the page must hash the same bytes.
- A download offer is not a saved file.
- A second one-line tail file holds the row count and the last row hash. Shortening the JSONL while leaving the old tail must fail. Rewriting both files is not stopped.
- One instant only. Stored primary is New York time with a numeric offset, as text. UTC `Z` is derived from that same instant. If they differ, the row is refused. UTC is not the anchor.

## Map

| File | Role | SHA-256 | Bytes |
|---|---|---|---|
| Shepherd_Bench_Workbench_v0.1.html | Original. Write-protected. Working copy and `artifacts/archive/` match. | `496997e868dc0195db292f0defe51abcab3e2afb11734d4bd5e69b45c1f31ca1` | 20843 |
| Gmail `1a27cdfecbd9e074` | Same original, attached. Tue 15 Dec 2026 22:22:59 -0500. To timnorman730+ai@gmail.com only. | same | 20843 |
| Shepherd_Bench_Workbench_v0.2.html | Revision. Not the archive. | `1190479b44ecefa761a6c276e5039e6fd8157b22d4b78bbf34199ac3f22ec94c` | 34198 |
| shepherd_bench_v0.2_check.py | Witness. Second run ALL_PASS. | `6a3e9d95c4b4c690f60900cc9503b7be42fd98e0e564d5d15b1ac0e489a491b1` | 11246 |
| shepherd_bench_v0.2_sample.jsonl | Math sample only. Not a browser pass. Not a Pi run. | `313e2668aec6749479f91226c0c3790fe04735ac4c60e59b8c397eeef72f7758` | 1922 |
| shepherd_bench_v0.2_sample.tail | Tail for that sample. | `1f4f0d1677e7087d9a54ac88017710064757366e972519e8d398eae826db2aaa` | 92 |

Genesis text: `SHEPHERD_BENCH|v0.1|genesis`
Genesis SHA-256: `4f57158a9654ed2d5ef35489bc7d7b20deecf15c779d521364c45b072c04937c`
Tail line: `SHEPHERD_BENCH|v0.1|tail|<count>|<head>\n`
Scratch key in the browser: `shepherd-bench-v0.2`. The v0.1 scratch key is not read.

Claims checked against the Gmail bytes, not against the paste alone:

| Claim | Result |
|---|---|
| Web Crypto on line 31 | Exact |
| Genesis is 64 zero characters, lines 22 and 37 | Exact |
| Three example definitions preloaded, lines 24–28 and 57 | In the file |
| Comparison displayed, kinds only `definition` and `attempt` | In the file |
| Export is one pretty JSON document | In the file. No JSONL. |
| A synthetic test record | ABSENT |
| Text that the export was successfully saved | ABSENT. The line says the export was generated. |

v0.2 keeps the four jobs. It removes the preloaded examples. Comparison becomes a ledger row only when the operator appends one. Each commit offers one JSONL row. The tail is a separate download. The page does not say the file was saved.

## Audit

MISS. The first review treated the status note as the object. The file was not here. I was responsible for that too. Corrected by reading Gmail `1a27cdfecbd9e074` and hashing the attachment. Size and SHA-256 matched the claim. Line quotes 22, 31, and 37 matched exactly. The other quoted lines matched the same bytes.

MISS. The witness script failed its first run. Three causes: Node `const` did not leak out of `eval`; the check treated the words "was saved" inside the sentence "does not mean a file was saved" as a success claim; Python escaped U+2028 and current `JSON.stringify` does not. I was responsible for that too. The escape rule is now "match `JSON.stringify`": controls below U+0020 are escaped, U+2028 and U+2029 stay UTF-8. Second run: ALL_PASS. Original bytes were still the archive hash after that run.

Not a miss: steps 5 and 6 of the done line were witnessed by that second run. Python saw the one-byte fail. A shortened JSONL still self-hashes, and the old tail does not match it.

OPEN, not passed: steps 1, 2, and 7. No A15 browser was launched from this seat. Chromium on this seat was not used. Do not call the workbench complete.

OPEN: step 8 is held. The Pi was not touched. Hardware execution is off. CONNECTER is off. Nothing was published as a site.

Drive has no upload tool from this seat. Box, GitHub, Notion, and Gmail are the shelves used for this hop. A Drive id is not claimed.

The sample JSONL is a hash-identity fixture. Its source line says it is not a browser pass and not a Pi run. Do not promote it.

## Remap

The contract above is the contract. No further feature until the eight steps have been seen on the A15. After that, a Pi copy is still a separate yes. The original v0.1 file stays the archive. v0.2 does not replace those bytes.

Clocks fetched this sitting, America/New_York, not reused from memory: 22:13:01, 22:13:19, 22:16:42, 22:20:27, 22:20:50, 22:21:54, 22:24:10, 22:24:59, 22:27:16, 22:29:29, 22:37:26, 22:40:32, and this map's write stamp 22:41:13. All 2026-12-15 EST.
