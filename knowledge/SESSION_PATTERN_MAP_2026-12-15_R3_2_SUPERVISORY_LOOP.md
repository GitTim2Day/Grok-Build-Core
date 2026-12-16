# SESSION_PATTERN_MAP_2026-12-15_R3_2_SUPERVISORY_LOOP

Seat stamp: 2026-12-15T20:52:39-05:00
Owner: Timothy H. Norman
His instruction: hang on to it.
Owner approval anchor, as he stated: 20:35 EST = 2026-12-16T01:35:00Z.
Status: specification approval. Not a cryptographic seal. Not evidence of implementation. No code installed, modified, executed, or tested on the Pi tonight. No original evidence overwritten.
Append-only successor to the December 15 R3.1 daily MAM. Not a rewrite of R3.1.
Sibling of SESSION_PATTERN_MAP_2026-12-15_R3_2_PROPOSED.md (SHA-256 ade7601ad7e2fdfef3e3ce6034f3719e030f561caa126242a64ccb37b4090e56). That file is the shorter negative-control record. This file is the supervisory loop. Neither replaces the other.
Cited mail 1a27c4a125735ec1 and 1a27b3a3b6fc7d7f were not fetched by this seat in this turn. Notion counts 73/76 stay unreconciled. Not merged.

## 1. Pattern match

Prior daily MAM (Gmail 1a27c4a125735ec1, read in full by the seat that wrote this record) documents R3.1 voice/keyboard functionality, integer arithmetic, six/eight-place ExactCut, malformed-input refusal, and wake-pause limitations. Its earlier foundation counts 40/40 (35 evidenced, 5 reported), integration 8/8, SVCT 64/64, signatures 8/8 are carried forward, not rerun. The wake-plus-command in one breath can be rejected by whole-string wake matching (the diamond case). Observed failure motivates routing repair, not an engine replacement.

Platform: Raspberry Pi 5, 8 GB. Resident BW BASIC. Vosk unchanged. Local Ollama and Piper.

## 2. Supervisory loop — owner sealed as proposed

0. Declare required accuracy/instrument floor, primary objective, authorized scope.
1. Receive new input.
2. Retain provenanced facts and relationships. Reset inherited assumptions and unverified conclusions.
3. Independently evaluate input against evidence. Prefer a directly expressible relationship if it is dimensionally consistent, within domain, and adequate for the required accuracy. Otherwise walk the hierarchy to the first adequate form. A candidate never exits before reconciliation and safety.
4. Reconcile against retained provenanced facts.
5. Independent Do No Harm veto: PASS / FAIL / HOLD / REFUSED. FAIL or unresolved risk refuses execution. HOLD flags human review with bounded reevaluation. The exact retry cap remains to be declared. Safety is not a weight. Mandatory safety events cannot be suppressed by KBLD.
6. PASS: execute only within authorized scope. Prefer exact, string, and ExactCut. Write only to information addresses. Protect reference cells. AI output is a candidate, not execution authority.
7. Read-back: record what was issued and confirm it independently. Distinguish accepted, refused, executing, completed, interrupted, unconfirmed. ACK is not completion.
8. Append the result and the provenance, including negative and interrupt outcomes.
9. Return to listening. Stop, or a higher-priority safety event, preempts safely. Peripheral awareness remains active without abandoning the primary objective. Independent real-time safety authority remains with the subordinate controller.

Other invariants: deterministic path before generative escalation. Verified local configuration before a generated self-description. All relevant considerations are evaluated independently. Evidence and consequences guide weighting only after the safety veto.

## 3. Three gates

Preserve R3.1 unchanged. Vosk streaming stays as-is. Do not replace the recognizer.

GOSUB 50100. Proposed two-second rolling token buffer. Locate the authorized wake phrase "Hey Shepherd" anywhere as a whole token sequence. Discard preceding ambient tokens from the command path. Extract only the following words, not the wake phrase. Retain raw diagnostic audio or recognition only when authorized. Three-second timeout from wake detection if the command does not begin. Separate bounded utterance completion after it begins. Partial hypotheses can change. Do not duplicate tokens or execute twice.

GOSUB 50200. Fixed deterministic verb table before Ollama. Match command intent, not an arbitrary substring. Proposed handlers: PRINT 20100, DISPLAY 20200, RECITE 20300, CALCULATE 20400, STOP 20500, PAUSE 20600. A negated action ("do not print") is REFUSED, never routed to print or to an AI fallback. Ambiguous intent is HOLD. Validate arguments, scope, and safety even on deterministic paths. STOP and PAUSE retain independent preemptive access.

GOSUB 50300. No deterministic verb match goes to the confidence gate for AI escalation. Protected State 0 threshold 0.85, owner confirmed non-negotiable. Missing, malformed, out-of-range, or below-threshold confidence fails closed. Never fabricate a confidence or default it to PASS. C >= 0.85 permits AI candidate generation only. Safety validation is still mandatory. Use exact decimal or integer-scaled comparison with explicit scaling. No rounding into acceptance. Confidence aggregation and Vosk final-result availability must be specified and tested. No assumption that a partial result contains confidence.

Address contract: 50000–59999 resident supervision. 20000-series subordinate handlers. State 0 and reference cells protected. No new dependency or model loading tonight.

The required cases named with the gate: missing, invalid, or out-of-range confidence REFUSED. 0.849 REFUSED. 0.850 and 0.851 PASS the confidence gate only. That pass is not execution.

## 4. Wednesday, December 16 bench plan — not started

Archive R3.1 and verify source hashes before modifications. Define states and transitions, confidence semantics, retry limits, negative intent, safe interruption, idempotent event IDs, and explicit timeout behavior. Test the deterministic router with recorded or raw recognition strings before connecting unchanged Vosk. Use identical authorized audio for patched Vosk and, only if needed, a Moonshine Small comparison. Moonshine for free-form dictation remains a candidate, not a command replacement. Whisper.cpp and Sherpa-ONNX Parakeet remain optional comparative candidates. Supplied cross-engine benchmark figures were not all verified or comparable.

Required cases and expected outcomes:

- Wake alone: return to listening after three seconds without a command.
- Ambient words, then wake and command. Wake plus question in one breath: only the post-wake command is routed.
- No authorized wake: no ordinary command executed.
- "Hey Shepherd, print an ASCII sphere": deterministic route once. Valid arguments and safety required.
- "Do not print": REFUSED. No print side effect and no fallback.
- Ambiguous intent: HOLD. Malformed arguments: no execution.
- Missing, invalid, or out-of-range confidence: REFUSED. 0.849 REFUSED. 0.850 and 0.851 PASS the confidence gate only.
- Duplicate or revised partials: no duplicate execution. Piper output: no unintended activation.
- STOP or PAUSE during evaluation or execution: independent safe preemption.
- Unsafe command or unauthorized reference-cell write: REFUSED.
- Unconfirmed read-back: record UNCONFIRMED, never COMPLETED.
- A direct relationship candidate still passes reconciliation, safety, and provenance.

Measure raw recognition, route, latency, exact outputs, confirmed side effects, RAM, CPU, and temperature as appropriate. Separate deterministic control tests from real speech variability. The threshold is intentionally sharp. Boundary tests verify the comparator, not acoustic robustness.

No promotion without actual terminal evidence, append-only test results, and a SHA-256 manifest.

## 5. Disposition

Owner sealed the proposed architecture at 20:35 EST. This is specification approval, not a cryptographic seal and not evidence of implementation. R3.1 prior demonstrated functionality is retained. R3.2 implementation, integration, confidence reliability, timeout optimization, speech benchmark, source-hash verification, and cryptographic seal are PENDING.

Sources, as stated in the record: owner's December 15 evening messages (07:56, 07:58, and 08:35 PM EST anchors); Claude review supplied by the owner; ChatGPT review and acceptance; earlier Gmail daily MAM 1a27c4a125735ec1; R3 terminal handoff 1a27b3a3b6fc7d7f (located, not reread). User approval is preserved. Implementation details proposed by ChatGPT are not verified results.

Summary: R3.2 sealed as proposed. Unchanged Vosk. Wake-slice, verb, and confidence prefilter under BASIC. Fail-closed negation and missing confidence. Independent safety veto. Confirmed append-only execution. Implementation and bench validation pending.

## Not waived

Do No Harm and REFLEX stay. The retry cap was not declared and is not invented here. A proposed handler number is not a routine.
