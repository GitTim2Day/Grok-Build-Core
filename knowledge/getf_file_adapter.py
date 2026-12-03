#!/usr/bin/env python3
"""
GETF_FILE + number-to-alphanumeric + direction conversion
Sealed 2026-12-03 for unified brain adapter (Python / C++ twin).
String path only. No float64. Direction-only arithmetic.
"""

from typing import Tuple
import os

def getf_file(path: str) -> str:
    """GETF(file) — member of GET family. Returns pure string content.
    No numeric conversion inside.
    """
    if not os.path.isfile(path):
        return ""
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()

def number_to_alphanumeric_direction(value) -> Tuple[str, int]:
    """Convert number (int/float/str) to (magnitude_string, direction).
    Direction is +1 or -1. Magnitude is positive alphanumeric string.
    Truncation (ExactCut) applied later on the magnitude string only.
    """
    s = str(value).strip()
    if not s:
        return "0", 1
    if s.startswith("-"):
        direction = -1
        magnitude = s[1:].lstrip("0") or "0"
    elif s.startswith("+"):
        direction = 1
        magnitude = s[1:].lstrip("0") or "0"
    else:
        direction = 1
        magnitude = s.lstrip("0") or "0"
    # Keep decimal if present; ExactCut handles truncation separately
    return magnitude, direction

def apply_direction(magnitude_str: str, direction: int) -> str:
    """Reapply direction after truncation. Returns signed string for display/output only.
    Internal path keeps them separate.
    """
    if direction == -1 and magnitude_str != "0":
        return "-" + magnitude_str
    return magnitude_str

# Example usage / self-test
if __name__ == "__main__":
    print("GETF self-test")
    print(number_to_alphanumeric_direction(-0.70710678))
    print(number_to_alphanumeric_direction(42))
    print(number_to_alphanumeric_direction(" -123.45 "))
    print("Done. String path only.")
