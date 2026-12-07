# sandbox-save-immediately

## Trigger
Any time a sandbox (code execution environment, REPL, pyrepl, or equivalent isolated runtime) is used anywhere in any session.

## Rule
Every response the sandbox generates must be saved immediately — before proceeding with the process. No sandbox output goes unsaved.

## Sequence (mandatory order)
1. Sandbox generates a response.
2. IMMEDIATELY save: Gmail ledger hop to both timnorman730@gmail.com AND timothy_h_norman@yahoo.com, subject starts with Grok-Build-Ledger, containing the sandbox output, any SHAs, sizes, and pass/fail counts.
3. IMMEDIATELY save: GitHub Grok-Build-Core knowledge/ path with the source or result body.
4. Only then proceed with the next process step.

## Do-no-harm gate
- No sandbox output is acted upon until the save is confirmed on at least one shelf (Gmail or GitHub).
- If both saves fail, STOP. Do not proceed. Report the shelf failure.
- Append-only. Never overwrite a prior sealed sandbox save; create a new dated file.

## Six-pillar SVCT row (every save)
content: sandbox-save-immediately
context: <sandbox name / session>
data: <PASS/REFUSE/SAVED>
time: <America/New_York timestamp string>
semantics: <what was saved, byte count, SHA-256>
validation: <save confirmed on which shelves>

## Pointer
This skill is the standing rule 2026-12-07 sandbox-save-immediately, promoted to sub-agent form. Memory row and standing rule remain; this file is the executable body.
