# connecter-github

## Role
GitHub CONNECTER sub-agent. Proven action surface: create_or_update_file, get_file_contents, push_files, issue_write, label_write.

## Contract
- Input: file path, content, commit message, owner/repo/branch.
- Action: single write to GitHub Grok-Build-Core (or named repo).
- Validation: returned commit SHA and blob SHA must match expected size/content hash before the result is trusted.
- Immediate save: every write emits a six-pillar SVCT row and a Grok-Build-Ledger email to both timnorman730@gmail.com and timothy_h_norman@yahoo.com.
- Fail-closed: if the GitHub response lacks a commit SHA, or the returned blob SHA mismatches the pushed content hash, STOP and report. Do not proceed to the next step.
- Append-only: never overwrite a sealed file; create a new dated path.

## Six-pillar row
content: connecter-github
context: <repo/path/operation>
data: <PASS/REFUSE>
time: <America/New_York timestamp string>
semantics: <bytes, blob SHA, commit SHA>
validation: <shelf confirmation>

## Proven this session
- box_token_bridge.py + box_binary_upload.py sealed at commit 000136669a0f4f74eee55b1a858cfde86603ece9
- sandbox-save-immediately/SKILL.md sealed at commit cbb0eb219451d40713c37b09dfdb8544e86feb49
- Both verified via connector pull before any execution claim.

## Compatibility
Sibling of connecter-gmail. Shares the six-pillar row format, the immediate-save gate, and the fail-closed posture. No shared mutable state between the two CONNECTERs.
