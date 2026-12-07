# GOSUB SKELETON: RED-TEAM VALIDATION CYCLE
Sitting 2026-12-07 America/New_York

Designed in voice, simulated in code, sealed to shelves.
Simulation: ALL CHECKS PASSED. Drift rollback confirmed. Hard gate confirmed. Self-audit caught 1 named gap (GOSUB 3000 empty-return = timeout branch, already covered).

## GOSUB MAP

### GOSUB 1000 ENTRY GATE
- Input: session or artifact to test
- IF six-pillar row (content, context, data, time, semantics, validation) incomplete -> REFUSE, do not proceed
- ELSE pass to 2000

### GOSUB 2000 REGRESSION PASS
- Re-run entire prior chain from the top, not just the last fix
- Checkpoint: hash each prior step's output before re-run
- IF any prior step's output hash changed during mitigation -> ROLLBACK to last known-good state, do not compound on drifted base
- Each step is IF-THEN: pass continues, fail branches to GOSUB 9000

### GOSUB 3000 ADVERSARIAL SPAWN
- Separate context, no access to worker's self-assessment
- Fed only: original request, diff, acceptance criteria
- IF returns nothing within timeout window -> MISS (silent verifier worse than noisy), not a pass
- IF returns findings -> pass to 4000

### GOSUB 4000 CLASSIFY
- IF finding produces a failing test -> label PROVED
- IF finding cannot produce failing test -> label REASONED with file and line
- Fixes nothing

### GOSUB 5000 MITIGATION LOOP
- Fix the finding
- Unconditional jump back to GOSUB 2000 (never to 3000) so regression always re-validates before another attack round

### GOSUB 6000 SEAL
- SHA-256 on artifact
- Six-pillar row appended
- Ledger hop fired
- HARD GATE: IF any PROVED finding still open -> SEAL REFUSED, no override flag
- ELSE seal

### GOSUB 7000 SELF-AUDIT (red-team of control flow)
- Fires before first real test cycle and after every structural change
- At every branch ask three questions: empty return? late return? wrong-but-confident return?
- IF any answer is silence or default-continue -> GAP: name it, add IF-THEN
- Schedule-forced, not memory-dependent

### GOSUB 9000 HALT-AND-REPORT
- Terminal branch for any regression failure

## SIMULATION RESULTS
- 1000 PASS (all six pillars)
- 2000 PASS x2 (hash match), ROLLBACK on drift (stepA changed)
- 3000 FINDINGS returned (not silent)
- 4000 1 REASONED finding classified
- 5000 FIX-THEN-JUMP-2000
- 6000 SEALED (no PROVED open); SEAL-REFUSED when PROVED auth-bypass left open
- 7000 1 GAP found: GOSUB 3000 empty-return branch was silent -> named as timeout branch, already covered

## BORROWED SKILLS TO INTEGRATE
- dmoka/skills adversarial-tester (break the suite, PROVED/REASONED labels)
- githubevents/build-once-run-on-any-agent proof-agent (worker cannot verify own work)
- heymegabyte/agent-skills tdd-and-verification (15-family 450-item policy, 300s CI gate)
All run INSIDE the GOSUB control skeleton, not freelancing.

Pointer skill: session-map-2026-12-07-gosub-skeleton-red-team
Six-pillar SVCT: content context data time semantics validation
Append-only. No Bot. Local-first.

Open: paste into Grok Build on Shepherd, run first cycle, thin append row captures which GOSUB caught the first real miss.