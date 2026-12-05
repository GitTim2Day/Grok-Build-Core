"""Ratio gate. Shepherd-runnable. Stdlib only. No float64.

Both parts must already be positive magnitude strings: digits only, no sign,
no decimal point, no leading zero. Otherwise refuse. GCD does not run on a
refused pair. A remainder of zero inside Euclid is the stop, not a stored part.
The value returned is always two positive magnitude strings, or a refusal.
"""

from __future__ import annotations

import json
import random
from pathlib import Path


class RatioError(Exception):
    pass


class _Calls:
    gcd = 0
    div = 0


def reset_calls() -> None:
    _Calls.gcd = 0
    _Calls.div = 0


def is_positive_magnitude(value: object) -> bool:
    return magnitude_fault(value, "part") == ""


def magnitude_fault(value: object, side: str) -> str:
    if not isinstance(value, str):
        return side + " is not a string"
    if value == "":
        return side + " is empty"
    for ch in value:
        if ch < "0" or ch > "9":
            return side + " is not a digit string"
    if value == "0" or value[0] == "0":
        return side + " is not a positive magnitude"
    return ""


def _digit(ch: str) -> int:
    return ord(ch) - 48


def compare_digits(left: str, right: str) -> int:
    if len(left) != len(right):
        return -1 if len(left) < len(right) else 1
    if left == right:
        return 0
    return -1 if left < right else 1


def _strip(value: str) -> str:
    cut = value.lstrip("0")
    return cut if cut else "0"


def sub_digits(left: str, right: str) -> str:
    if compare_digits(left, right) < 0:
        raise RatioError("subtract underflows")
    width = len(left)
    padded = right.rjust(width, "0")
    out: list[str] = []
    borrow = 0
    for i in range(width - 1, -1, -1):
        diff = _digit(left[i]) - _digit(padded[i]) - borrow
        if diff < 0:
            diff += 10
            borrow = 1
        else:
            borrow = 0
        out.append(chr(diff + 48))
    if borrow != 0:
        raise RatioError("subtract underflows")
    return _strip("".join(reversed(out)))


def _append_digit(rem: str, ch: str) -> str:
    if rem == "0":
        return ch
    return rem + ch


def mod_digits(left: str, right: str) -> str:
    if not is_positive_magnitude(right):
        raise RatioError("modulus is not a positive magnitude")
    if compare_digits(left, right) < 0:
        return left
    rem = "0"
    for ch in left:
        rem = _append_digit(rem, ch)
        while compare_digits(rem, right) >= 0:
            rem = sub_digits(rem, right)
    return rem


def div_digits(left: str, right: str) -> str:
    _Calls.div += 1
    if not is_positive_magnitude(right):
        raise RatioError("divisor is not a positive magnitude")
    if left == "0":
        return "0"
    rem = "0"
    quot: list[str] = []
    for ch in left:
        rem = _append_digit(rem, ch)
        count = 0
        while compare_digits(rem, right) >= 0:
            rem = sub_digits(rem, right)
            count += 1
            if count > 9:
                raise RatioError("digit quotient overflow")
        quot.append(chr(count + 48))
    return _strip("".join(quot))


def gcd_digits(left: str, right: str) -> str:
    _Calls.gcd += 1
    if not is_positive_magnitude(left) or not is_positive_magnitude(right):
        raise RatioError("gcd refused a non-magnitude")
    guard = 0
    limit = (len(left) + len(right)) * 4 + 8
    while right != "0":
        guard += 1
        if guard > limit:
            raise RatioError("gcd did not shrink")
        nxt = mod_digits(left, right)
        if nxt != "0" and compare_digits(nxt, right) >= 0:
            raise RatioError("remainder did not shrink")
        left, right = right, nxt
    if not is_positive_magnitude(left):
        raise RatioError("gcd left the positive magnitudes")
    return left


def ratio_pair(left: object, right: object) -> dict[str, str]:
    faults = [magnitude_fault(left, "left"), magnitude_fault(right, "right")]
    reason = "; ".join(fault for fault in faults if fault)
    if reason:
        return {
            "status": "REFUSE",
            "left": left if isinstance(left, str) else "",
            "right": right if isinstance(right, str) else "",
            "reason": reason,
            "gcd_ran": "no",
            "gcd": "",
            "reduced_left": "",
            "reduced_right": "",
        }
    assert isinstance(left, str) and isinstance(right, str)
    got = gcd_digits(left, right)
    reduced_left = div_digits(left, got)
    reduced_right = div_digits(right, got)
    if not is_positive_magnitude(reduced_left) or not is_positive_magnitude(reduced_right):
        raise RatioError("reduction left the positive magnitudes")
    return {
        "status": "REDUCED",
        "left": left,
        "right": right,
        "reason": "",
        "gcd_ran": "yes",
        "gcd": got,
        "reduced_left": reduced_left,
        "reduced_right": reduced_right,
    }


DISPLAY = (
    ("37-to-0", "37", "0", "Public reduction would say 1:0. That step is not taken."),
    ("1-to-0", "1", "0", "Same refused class. 37 is not special."),
    ("5-to-0", "5", "0", "Same refused class."),
    ("0-to-37", "0", "37", "A count of none over 37 is not stored as a ratio part."),
    ("0-to-0", "0", "0", "Neither part is a positive magnitude."),
    ("37-to-74", "37", "74", "Both parts pass, then GCD runs. 37:74 becomes 1:2."),
    ("12-to-18", "12", "18", "12:18 becomes 2:3."),
    ("37-to-37", "37", "37", "37:37 becomes 1:1."),
    ("leading-zero", "037", "74", "A leading zero is not already canonical."),
    ("trailing-space", "37 ", "1", "No silent trim."),
    ("signed", "+37", "1", "A sign is not a direction flag on this leaf."),
    ("decimal", "37.0", "1", "A decimal point is not a magnitude string."),
    ("thousand-to-1", "1000", "1", "1000:1 stays 1000:1. GCD is 1."),
    ("10-to-15", "10", "15", "10:15 becomes 2:3."),
)


def display_rows() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for name, left, right, note in DISPLAY:
        got = ratio_pair(left, right)
        rows.append(
            {
                "id": name,
                "left": left,
                "right": right,
                "status": got["status"],
                "reason": got["reason"],
                "gcd_ran": got["gcd_ran"],
                "gcd": got["gcd"],
                "reduced_left": got["reduced_left"],
                "reduced_right": got["reduced_right"],
                "note": note,
            }
        )
    return rows


def _expect_refuse(left: object, right: object, reason_part: str) -> None:
    before = _Calls.gcd
    div_before = _Calls.div
    got = ratio_pair(left, right)
    if _Calls.gcd != before or _Calls.div != div_before:
        raise AssertionError("GCD ran on a refused pair")
    if got["status"] != "REFUSE" or got["gcd_ran"] != "no" or got["gcd"] != "":
        raise AssertionError("refusal shape " + json.dumps(got))
    if got["reduced_left"] != "" or got["reduced_right"] != "":
        raise AssertionError("refusal wrote a reduced pair")
    if reason_part not in got["reason"]:
        raise AssertionError(got["reason"])


def _expect_reduced(left: str, right: str, gcd: str, reduced_left: str, reduced_right: str) -> None:
    before = _Calls.gcd
    got = ratio_pair(left, right)
    if _Calls.gcd != before + 1:
        raise AssertionError("GCD did not run once")
    if got["status"] != "REDUCED" or got["gcd_ran"] != "yes":
        raise AssertionError("reduced shape")
    if got["gcd"] != gcd or got["reduced_left"] != reduced_left or got["reduced_right"] != reduced_right:
        raise AssertionError(json.dumps(got))
    if not is_positive_magnitude(got["reduced_left"]) or not is_positive_magnitude(got["reduced_right"]):
        raise AssertionError("reduced part not a positive magnitude")


def _t_zero_component_never_reduces() -> None:
    reset_calls()
    _expect_refuse("37", "0", "right is not a positive magnitude")
    _expect_refuse("1", "0", "right is not a positive magnitude")
    _expect_refuse("5", "0", "right is not a positive magnitude")
    _expect_refuse("0", "37", "left is not a positive magnitude")
    _expect_refuse("0", "0", "left is not a positive magnitude")
    _expect_refuse("00", "5", "left is not a positive magnitude")
    _expect_refuse("37", "00", "right is not a positive magnitude")
    thirty_seven = ratio_pair("37", "0")
    one = ratio_pair("1", "0")
    five = ratio_pair("5", "0")
    if not (thirty_seven["reason"] == one["reason"] == five["reason"]):
        raise AssertionError("nonzero-to-zero reasons diverged")
    if thirty_seven["reduced_left"] == "1" or thirty_seven["reduced_right"] == "0":
        raise AssertionError("37:0 was rewritten as 1:0")


def _t_no_silent_repair() -> None:
    reset_calls()
    _expect_refuse("037", "74", "left is not a positive magnitude")
    _expect_refuse("37 ", "1", "left is not a digit string")
    _expect_refuse(" 37", "1", "left is not a digit string")
    _expect_refuse("+37", "1", "left is not a digit string")
    _expect_refuse("-37", "1", "left is not a digit string")
    _expect_refuse("37.0", "1", "left is not a digit string")
    _expect_refuse("37e0", "1", "left is not a digit string")
    _expect_refuse("", "1", "left is empty")
    _expect_refuse("37", "", "right is empty")
    _expect_refuse("37:0", "1", "left is not a digit string")
    _expect_refuse("３７", "1", "left is not a digit string")


def _t_non_string() -> None:
    reset_calls()
    _expect_refuse(37, "1", "left is not a string")
    _expect_refuse("37", 0, "right is not a string")
    _expect_refuse(37.0, "1", "left is not a string")
    _expect_refuse(True, "1", "left is not a string")
    _expect_refuse(None, None, "left is not a string")


def _t_known_reductions() -> None:
    reset_calls()
    _expect_reduced("37", "74", "37", "1", "2")
    _expect_reduced("74", "37", "37", "2", "1")
    _expect_reduced("12", "18", "6", "2", "3")
    _expect_reduced("37", "37", "37", "1", "1")
    _expect_reduced("37", "1", "1", "37", "1")
    _expect_reduced("1", "1", "1", "1", "1")
    _expect_reduced("100", "25", "25", "4", "1")
    _expect_reduced("10", "15", "5", "2", "3")
    _expect_reduced("1000", "1", "1", "1000", "1")
    _expect_reduced("2", "4", "2", "1", "2")
    _expect_reduced("7", "3", "1", "7", "3")
    wide = "9" * 60
    _expect_reduced(wide, wide, wide, "1", "1")
    double = "246913578246913578"
    _expect_reduced("123456789123456789", double, "123456789123456789", "1", "2")


def _t_oracle_matches_string_path() -> None:
    import math

    reset_calls()
    rng = random.Random(37)
    pairs = [("9" * 80, "3" * 80)]
    for _ in range(40):
        pairs.append((str(rng.randrange(1, 10**30)), str(rng.randrange(1, 10**30))))
    for left, right in pairs:
        got = ratio_pair(left, right)
        oracle = math.gcd(int(left), int(right))
        if got["gcd"] != str(oracle):
            raise AssertionError("gcd oracle " + left + ":" + right)
        if got["reduced_left"] != str(int(left) // oracle):
            raise AssertionError("left oracle")
        if got["reduced_right"] != str(int(right) // oracle):
            raise AssertionError("right oracle")
        if got["gcd_ran"] != "yes":
            raise AssertionError("oracle pair skipped GCD")


def _t_display_rows_match_gate() -> None:
    reset_calls()
    rows = display_rows()
    if len(rows) != len(DISPLAY):
        raise AssertionError("display count")
    for row in rows:
        again = ratio_pair(row["left"], row["right"])
        for key in ("status", "reason", "gcd_ran", "gcd", "reduced_left", "reduced_right"):
            if row[key] != again[key]:
                raise AssertionError("display drift " + row["id"])
        if row["id"] == "37-to-0" and row["status"] != "REFUSE":
            raise AssertionError("37:0 was accepted")
        if row["id"] == "37-to-74" and row["reduced_left"] + ":" + row["reduced_right"] != "1:2":
            raise AssertionError("37:74 did not become 1:2")


def run_suite() -> tuple[int, int, list[str]]:
    tests = [
        _t_zero_component_never_reduces,
        _t_no_silent_repair,
        _t_non_string,
        _t_known_reductions,
        _t_oracle_matches_string_path,
        _t_display_rows_match_gate,
    ]
    passed = 0
    failures: list[str] = []
    for test in tests:
        try:
            test()
        except Exception as exc:  # noqa: BLE001 — suite records every failure
            failures.append(test.__name__ + ": " + type(exc).__name__ + ": " + str(exc))
        else:
            passed += 1
    return passed, len(failures), failures


def write_ts(rows: list[dict[str, str]], passed: int, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "passed": str(passed),
        "failed": "0",
        "cases": rows,
    }
    body = json.dumps(payload, sort_keys=True, indent=2, ensure_ascii=True, allow_nan=False)
    destination.write_text("export const ratioProof = " + body + "\n", encoding="utf-8")


if __name__ == "__main__":
    passed, failed, failures = run_suite()
    for line in failures:
        print("FAIL " + line)
    print("RESULT passes=" + str(passed) + " fails=" + str(failed))
    if failed != 0:
        raise SystemExit(1)
    rows = display_rows()
    write_ts(rows, passed, Path(__file__).resolve().parents[1] / "src" / "data" / "ratioProof.ts")
    shown = ratio_pair("37", "0")
    print("37:0 " + shown["status"] + " gcd_ran=" + shown["gcd_ran"] + " reason=" + shown["reason"])
    reduced = ratio_pair("37", "74")
    print("37:74 " + reduced["reduced_left"] + ":" + reduced["reduced_right"] + " gcd=" + reduced["gcd"])
