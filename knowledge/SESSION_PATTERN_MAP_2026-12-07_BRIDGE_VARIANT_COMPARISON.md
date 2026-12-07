# Bridge Variant Comparison 2026-12-07

Three variants, 19/19 each, zero leaks.

- A: negative rc + string adapter (magnitude x -1). Codes wrap to 252/253. Killed by direction-only rule.
- B: positive magnitude + direction flag. CHOSEN. Real exit codes, direction in cell, OS-visible.
- C: pure string tokens PASS/REFUSE. Clean but always exits 0, breaks shell supervisors.

B sealed as production: knowledge/box_token_bridge_B.py
A and C retained as specialized tools, not deleted.
