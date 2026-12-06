"""Session context table. Append-only CSV. Stdlib only. No float64.

A row points at the work. It does not hold the work.
Columns: when, what, where, sha256, status, points_at
status is sealed, parked, or open.
A later row may point at an earlier when. No row is rewritten.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

COLUMNS = ("when", "what", "where", "sha256", "status", "points_at")
STATUSES = ("sealed", "parked", "open")
_WHEN = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}-\d{2}:\d{2}$")
_SHA = re.compile(r"^[0-9a-f]{64}$")
_DANGER = ("=", "+", "-", "@")


class ContextError(Exception):
    pass


def _text(value: object, field: str, allow_empty: bool) -> str:
    if not isinstance(value, str):
        raise ContextError(field + " must be a string")
    if "\n" in value or "\r" in value:
        raise ContextError(field + " must be one line")
    if value.startswith(_DANGER):
        raise ContextError(field + " must not start with a sheet formula mark")
    if value.strip() == "":
        if allow_empty:
            return ""
        raise ContextError(field + " required")
    return value


def _tokens(text: str) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    piece = ""
    for ch in text:
        if ch.isalnum():
            piece += ch
        else:
            if piece != "":
                token = piece.casefold()
                if token not in seen:
                    seen.add(token)
                    out.append(token)
                piece = ""
    if piece != "":
        token = piece.casefold()
        if token not in seen:
            out.append(token)
    return out


def _check_row(row: dict[str, str], prior: list[dict[str, str]]) -> None:
    if tuple(row.keys()) != COLUMNS:
        raise ContextError("columns")
    when = _text(row["when"], "when", False)
    if _WHEN.match(when) is None:
        raise ContextError("when")
    _text(row["what"], "what", False)
    _text(row["where"], "where", False)
    sha = _text(row["sha256"], "sha256", True)
    status = _text(row["status"], "status", False)
    points = _text(row["points_at"], "points_at", True)
    if status not in STATUSES:
        raise ContextError("status")
    if sha != "" and _SHA.match(sha) is None:
        raise ContextError("sha256")
    if status == "sealed" and sha == "":
        raise ContextError("sealed requires sha256")
    if points != "":
        if _WHEN.match(points) is None:
            raise ContextError("points_at")
        if points == when or not any(item["when"] == points for item in prior):
            raise ContextError("points_at missing")
    if any(item["when"] == when for item in prior):
        raise ContextError("duplicate when")


def load(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    rows: list[dict[str, str]] = []
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None or tuple(reader.fieldnames) != COLUMNS:
            raise ContextError("header")
        for raw in reader:
            row = {key: raw[key] if raw[key] is not None else "" for key in COLUMNS}
            _check_row(row, rows)
            rows.append(row)
    return rows


def append(path: Path, row: dict[str, str]) -> None:
    prior = load(path)
    clean = {key: row[key] for key in COLUMNS}
    _check_row(clean, prior)
    new_file = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        if new_file:
            writer.writeheader()
        writer.writerow(clean)


def lookup_when(rows: list[dict[str, str]], when: str) -> dict[str, str]:
    for row in rows:
        if row["when"] == when:
            return dict(row)
    raise ContextError("when not found")


def lookup_token(rows: list[dict[str, str]], token: str) -> list[dict[str, str]]:
    if not isinstance(token, str) or token.strip() == "":
        raise ContextError("token")
    want = token.casefold()
    found = []
    for row in rows:
        hay = _tokens(row["what"] + " " + row["where"] + " " + row["status"])
        if want in hay:
            found.append(dict(row))
    return found


def _expect(condition: bool, name: str) -> None:
    if not condition:
        raise AssertionError(name)


def run_suite(root: Path) -> int:
    path = root / "context.csv"
    passed = 0

    def check(name: str, condition: bool) -> None:
        nonlocal passed
        _expect(condition, name)
        passed += 1

    append(
        path,
        {
            "when": "2026-12-05T18:06:15-05:00",
            "what": "map sealed",
            "where": "email 1a24875a06e803e6",
            "sha256": "6ec12abaf4ccfbddff5b6ea6da156269fd8f0c47b07a34c185383dee0a7b6f52",
            "status": "sealed",
            "points_at": "",
        },
    )
    append(
        path,
        {
            "when": "2026-12-05T20:08:41-05:00",
            "what": "Drive gap closed",
            "where": "email 1a248e5fda5eb198",
            "sha256": "4e0f768d5b78a0f661c150988e16f8645a5912ed9a113da759bcdade5443282f",
            "status": "sealed",
            "points_at": "2026-12-05T18:06:15-05:00",
        },
    )
    rows = load(path)
    check("two rows", len(rows) == 2)
    check("first row unchanged", rows[0]["what"] == "map sealed")
    check("points at the earlier when", rows[1]["points_at"] == rows[0]["when"])
    check("token finds the close", lookup_token(rows, "Drive")[0]["status"] == "sealed")
    check("where token finds the mail", lookup_token(rows, "1a248e5fda5eb198")[0]["when"] == rows[1]["when"])
    refused = 0
    for bad in (
        {"when": "2026-12-05T20:08:41-05:00", "what": "dup", "where": "x", "sha256": "a" * 64, "status": "sealed", "points_at": ""},
        {"when": "2026-12-05T21:00:00-05:00", "what": "no hash", "where": "x", "sha256": "", "status": "sealed", "points_at": ""},
        {"when": "2026-12-05T21:00:01-05:00", "what": "bad point", "where": "x", "sha256": "", "status": "parked", "points_at": "2026-12-05T21:00:00-05:00"},
        {"when": "not-a-time", "what": "bad when", "where": "x", "sha256": "", "status": "open", "points_at": ""},
        {"when": "2026-12-05T21:00:02-05:00", "what": "=cmd", "where": "x", "sha256": "", "status": "open", "points_at": ""},
    ):
        try:
            append(path, bad)
        except ContextError:
            refused += 1
    check("five bad rows refused", refused == 5)
    check("file still two rows", len(load(path)) == 2)
    return passed


if __name__ == "__main__":
    import tempfile

    directory = tempfile.TemporaryDirectory()
    try:
        passed = run_suite(Path(directory.name))
    finally:
        directory.cleanup()
    print("RESULT passes=" + str(passed) + " fails=" + str(7 - passed))
    if passed != 7:
        raise SystemExit(1)
