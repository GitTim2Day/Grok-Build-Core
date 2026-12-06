#!/usr/bin/env python3
"""pi_brain.py — unified brain control, string-path truncation, life-first reflex.
Pure Python 3, stdlib only. Permanent values are strings; no float64 retained.
"""

PLACES = 6  # named place count for truncate-toward-zero

def exact_cut(value_str, places=PLACES):
    """Digit-by-digit left-to-right truncate toward zero. No float64."""
    s = value_str.strip()
    if not s:
        return ""
    sign = ""
    if s[0] in "+-":
        sign = s[0]
        s = s[1:]
    if "." not in s:
        # integer: append decimal + named zeros (contract: 100 -> 100.000000)
        return sign + s + "." + "0" * places
    whole, frac = s.split(".", 1)
    frac = frac[:places]
    if len(frac) < places:
        frac = frac + "0" * (places - len(frac))
    if not whole:
        whole = "0"
    return sign + whole + "." + frac

def brain_cycle(sensor_value, threat=False):
    """Sense -> Gate -> Reflex -> Plan -> Motor(placeholder) -> Return ALERT LOW."""
    log = []
    raw = str(sensor_value)
    log.append("SENSE: " + raw)
    if threat:
        log.append("GATE: LIFE THREAT DETECTED")
        log.append("REFLEX: HOLD — verbal warning issued, no further steps")
        return "HOLD", log
    log.append("GATE: CLEAR")
    log.append("REFLEX: CLEAR")
    cut = exact_cut(raw)
    log.append("PLAN: truncated=" + cut)
    log.append("MOTOR: PLACEHOLDER (no actuation)")
    log.append("RETURN: ALERT LOW")
    return "ALERT LOW", log

def run_suite():
    cases = [
        ("0.70710678", False, "0.707106"),
        ("12.3456789", False, "12.345678"),
        ("-.5", False, "-0.500000"),
        ("0.5", False, "0.500000"),
        ("100", False, "100.000000"),
        ("", False, ""),
        ("   ", False, ""),
        (".", False, "0.000000"),
        ("1.23456789", False, "1.234567"),
        ("-0.70710678", False, "-0.707106"),
    ]
    results = []
    for raw, threat, expected in cases:
        status, log = brain_cycle(raw, threat=threat)
        got = ""
        for line in log:
            if line.startswith("PLAN: truncated="):
                got = line.split("=", 1)[1]
        ok = (got == expected) and (status == ("HOLD" if threat else "ALERT LOW"))
        results.append((raw, expected, got, ok, status))
    return results

if __name__ == "__main__":
    for raw, exp, got, ok, status in run_suite():
        print(("PASS" if ok else "FAIL"), repr(raw), "->", repr(got), "expected", repr(exp), status)
