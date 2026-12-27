#!/usr/bin/env python3
"""
pythonista_supervisory_core_2026-12-27.py
Smallest functioning supervisory core for Pythonista on iPhone 13 Pro.
GOSUB-style execution and RETURN. String path only. No float64.
ExactCut truncation toward zero. Local SVCT six-pillar token.
Offline continuity by default.
Write once. Verify independently. Reuse repeatedly.
Timothy H. Norman / Shepherd portable platform.
Stamp: 2026-12-27T10:38-05:00 America/New_York
"""

import hashlib
import json
import time
from datetime import datetime

# ---------------------------------------------------------------------------
# ExactCut: digit-by-digit left-to-right truncation toward zero.
# Permanent value is the truncated character string. No float64.
# Places is the parameter (default 6).
# ---------------------------------------------------------------------------
def exact_cut(source, places=6):
    if not isinstance(source, str):
        source = str(source)
    if not source:
        return "0"
    sign = ""
    body = source
    if body[0] in "+-":
        sign = body[0]
        body = body[1:]
    if "." not in body:
        body = body + ".0"
    integer_part, fractional_part = body.split(".", 1)
    kept = fractional_part[:places]
    result = integer_part + "." + kept
    if sign == "-":
        result = sign + result
    return result

# ---------------------------------------------------------------------------
# Local SVCT token: six pillars.
# content · context · data · time · semantics · validation
# Written as a single append-only line. Offline recovery from the file.
# ---------------------------------------------------------------------------
def svct_token(content, context, data, semantics, validation="VAL"):
    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = f"{content}|{context}|{data}|{now}|{semantics}|{validation}"
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    token = f"SVCT|1|{payload}|{digest}"
    return token

# ---------------------------------------------------------------------------
# GOSUB dispatcher. Numbered subroutines. RETURN to caller.
# Add new GOSUBs by extending the table. Each is independently testable.
# ---------------------------------------------------------------------------
GOSUB_TABLE = {}

def register_gosub(number, func):
    GOSUB_TABLE[number] = func

def gosub(number, *args):
    func = GOSUB_TABLE.get(number)
    if func is None:
        return "MISS: GOSUB not registered"
    return func(*args)

# Example registered subroutines (independently verifiable)
def gosub_1000_exact_cut_demo():
    source = "0.70710678"
    cut = exact_cut(source, 6)
    token = svct_token("exact_cut_demo", "pythonista_core", cut, "truncation_toward_zero")
    return cut, token

def gosub_2000_status():
    return "BRAIN ALERT LOW"

register_gosub(1000, gosub_1000_exact_cut_demo)
register_gosub(2000, gosub_2000_status)

# ---------------------------------------------------------------------------
# Supervisory loop. Smallest core. Attach more after independent verification.
# ---------------------------------------------------------------------------
def supervisory_core():
    print("Pythonista supervisory core 2026-12-27")
    print("GOSUB 2000 ->", gosub(2000))
    cut, token = gosub(1000)
    print("GOSUB 1000 ExactCut ->", cut)
    print("SVCT token ->", token)
    # Offline continuity: append token to local file
    with open("svct_local_tokens.jsonl", "a") as f:
        f.write(token + "\n")
    print("Token appended for offline recovery.")
    return "RETURN"

if __name__ == "__main__":
    supervisory_core()
