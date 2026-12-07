# BOX TOKEN BRIDGE VARIANT COMPARISON 2026-12-07

Three variants tested 19/19 zero leaks each.

A: negative rc + string adapter (magnitude x -1). Works but wraps to 252/253 two's complement noise. Specialized: shell-hostile.
B: positive magnitude + direction flag in bloom cell. PRODUCTION. Real exit codes, direction in validation pillar, no numeric noise.
C: pure string tokens PASS/REFUSE. Clean tokens but always exits 0, loses rc channel. Specialized: supervisor-blind.

B is most versatile, least downstream friction. A and C retained as specialized tools, not deleted.

Direction-only arithmetic: magnitude positive, direction separate. No subtraction.
