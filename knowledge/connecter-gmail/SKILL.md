# connecter-gmail

## Role
Gmail CONNECTER sub-agent. Proven action surface: gmail_send_message (direct send, triggers phone notification).

## Contract
- Input: subject (must start Grok-Build-Ledger), body, to (both timnorman730@gmail.com and timothy_h_norman@yahoo.com).
- Action: single direct send via gmail_send_message. Drafts are fallback only when direct send is unavailable.
- Validation: returned message_id must be non-empty. If send returns an error or empty id, STOP.
- Immediate save: the Gmail send IS the save for GitHub-originated content; when GitHub is the origin, the Gmail hop is the ledger record. When sandbox is the origin, both Gmail and GitHub saves are mandatory.
- Fail-closed: never use a draft when a direct send was available — that is a miss per standing 2026-12-07 email send-path rule.
- Append-only: each hop is a new message; never edit a sent ledger hop.

## Six-pillar row
content: connecter-gmail
context: <subject/thread>
data: <PASS/REFUSE>
time: <America/New_York timestamp string>
semantics: <message_id, recipient count>
validation: <send confirmed>

## Proven this session
- Ledger hop 1a251fd8b63e94a9 (bridge verified bodies)
- Ledger hop 1a251feb189bc175 (sandbox-save-immediately skill)
- Both sent direct to both addresses, message_ids returned.

## Compatibility
Sibling of connecter-github. Shares the six-pillar row format, the immediate-save gate, and the fail-closed posture. Outbound-only; reading/searching Yahoo mail stays on Outlook per standing rule.
