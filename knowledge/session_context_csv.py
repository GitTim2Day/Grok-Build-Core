"""Session context table. Append-only CSV. Stdlib only. No float64.

A row points at the work. It does not hold the work.
Columns: when, what, where, sha256, status, points_at
status is sealed, parked, or open.
A later row may point at an earlier when. No row is rewritten.
A line with no fields is not a row. It is named and left in place.
The file is not clean while that line remains. A commas line, a spaces
line, or a cut-off row refuses the file. Nothing is deleted.
"""

from __future__ import annotations

import csv
import os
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
    raw = path.read_bytes()
    if raw == b"":
        return []
    rows: list[dict[str, str]] = []
    text = raw.decode("utf-8")
    reader = csv.DictReader(text.splitlines())
    if reader.fieldnames is None or tuple(reader.fieldnames) != COLUMNS:
        raise ContextError("header")
    for raw in reader:
        row = {key: raw[key] if raw[key] is not None else "" for key in COLUMNS}
        _check_row(row, rows)
        rows.append(row)
    return rows


def slips(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    raw = path.read_bytes()
    if raw == b"":
        return []
    found: list[dict[str, str]] = []
    for number, line in enumerate(raw.decode("utf-8").splitlines(), start=1):
        if line == "":
            found.append({"line": str(number), "fields": "0"})
    return found


def clean(path: Path) -> bool:
    try:
        load(path)
    except ContextError:
        return False
    return slips(path) == []


def append(path: Path, row: dict[str, str]) -> None:
    prior = load(path)
    clean = {key: row[key] for key in COLUMNS}
    _check_row(clean, prior)
    existed = path.exists()
    before = path.read_bytes() if existed else b""
    try:
        with path.open("a", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
            if before == b"":
                writer.writeheader()
            writer.writerow(clean)
            handle.flush()
            os.fsync(handle.fileno())
    except Exception:
        if not existed:
            if path.exists():
                path.unlink()
        else:
            path.write_bytes(before)
            fd = os.open(path, os.O_RDONLY)
            try:
                os.fsync(fd)
            finally:
                os.close(fd)
        raise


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

    third = {
        "when": "2026-12-05T22:00:00-05:00",
        "what": "retry row",
        "where": "local",
        "sha256": "",
        "status": "open",
        "points_at": "",
    }
    before = path.read_bytes()
    real_writerow = csv.DictWriter.writerow

    def land_then_raise(self, rowdict):  # type: ignore[no-untyped-def]
        real_writerow(self, rowdict)
        raise OSError("write forced")

    csv.DictWriter.writerow = land_then_raise  # type: ignore[method-assign]
    raised = False
    try:
        try:
            append(path, third)
        except OSError as exc:
            raised = str(exc) == "write forced"
    finally:
        csv.DictWriter.writerow = real_writerow  # type: ignore[method-assign]
    check("write raise surfaces", raised)
    check("write raise keeps the prior bytes", path.read_bytes() == before)
    check("write raise keeps two rows", len(load(path)) == 2)
    append(path, third)
    check("retry after write raise", len(load(path)) == 3 and load(path)[2]["what"] == "retry row")

    fresh = root / "fresh.csv"
    csv.DictWriter.writerow = land_then_raise  # type: ignore[method-assign]
    fresh_raised = False
    try:
        try:
            append(fresh, third)
        except OSError as exc:
            fresh_raised = str(exc) == "write forced"
    finally:
        csv.DictWriter.writerow = real_writerow  # type: ignore[method-assign]
    check("new file write raise surfaces", fresh_raised)
    check("new file write raise leaves no file", not fresh.exists())
    append(fresh, third)
    check("retry creates one row", len(load(fresh)) == 1 and load(fresh)[0]["what"] == "retry row")

    torn = {
        "when": "2026-12-05T22:15:00-05:00",
        "what": "torn row",
        "where": "local",
        "sha256": "",
        "status": "open",
        "points_at": "",
    }
    torn_before = path.read_bytes()

    def land_partial(self, _rowdict):  # type: ignore[no-untyped-def]
        self.writer.writerow(["torn"])
        raise OSError("write forced")

    csv.DictWriter.writerow = land_partial  # type: ignore[method-assign]
    torn_raised = False
    try:
        try:
            append(path, torn)
        except OSError as exc:
            torn_raised = str(exc) == "write forced"
    finally:
        csv.DictWriter.writerow = real_writerow  # type: ignore[method-assign]
    check("torn write surfaces", torn_raised)
    check("torn write keeps the prior bytes", path.read_bytes() == torn_before)
    check("torn write still loads", len(load(path)) == 3)

    mutable = {
        "when": "2026-12-05T22:30:00-05:00",
        "what": "stable row",
        "where": "local",
        "sha256": "",
        "status": "open",
        "points_at": "",
    }
    append(path, mutable)
    mutable["what"] = "mutated"
    check("caller mutation is not the row", load(path)[-1]["what"] == "stable row")

    fourth = {
        "when": "2026-12-05T23:00:00-05:00",
        "what": "once",
        "where": "local",
        "sha256": "",
        "status": "open",
        "points_at": "",
    }
    calls = {"n": 0}

    def fail_twice(self, rowdict):  # type: ignore[no-untyped-def]
        calls["n"] += 1
        real_writerow(self, rowdict)
        if calls["n"] < 3:
            raise OSError("write forced")

    csv.DictWriter.writerow = fail_twice  # type: ignore[method-assign]
    raised_n = 0
    try:
        for _ in range(2):
            try:
                append(path, fourth)
            except OSError as exc:
                if str(exc) == "write forced":
                    raised_n += 1
        append(path, fourth)
    finally:
        csv.DictWriter.writerow = real_writerow  # type: ignore[method-assign]
    kept = [item for item in load(path) if item["when"] == fourth["when"]]
    check("two raises then one row", raised_n == 2 and len(kept) == 1 and kept[0]["what"] == "once")

    blank = root / "blank.csv"
    blank.write_bytes(b"")
    blank_row = {
        "when": "2026-12-05T23:30:00-05:00",
        "what": "from empty",
        "where": "local",
        "sha256": "",
        "status": "open",
        "points_at": "",
    }
    append(blank, blank_row)
    loaded = load(blank)
    check("empty file can be read after append", len(loaded) == 1 and loaded[0]["what"] == "from empty")
    check(
        "empty file gained a header",
        blank.read_text(encoding="utf-8").startswith("when,what,where,sha256,status,points_at\n"),
    )

    anchor = {
        "when": "2026-12-05T23:35:00-05:00",
        "what": "anchor",
        "where": "local",
        "sha256": "",
        "status": "open",
        "points_at": "",
    }
    prior_bytes = path.read_bytes()
    real_fsync = os.fsync
    fsync_state = {"n": 0}

    def fsync_once(fd: int) -> None:
        fsync_state["n"] += 1
        if fsync_state["n"] == 1:
            raise OSError("fsync forced")
        real_fsync(fd)

    os.fsync = fsync_once  # type: ignore[assignment]
    fsync_raised = False
    try:
        try:
            append(path, anchor)
        except OSError as exc:
            fsync_raised = str(exc) == "fsync forced"
    finally:
        os.fsync = real_fsync  # type: ignore[assignment]
    check("fsync raise surfaces", fsync_raised)
    check("fsync raise keeps the prior bytes", path.read_bytes() == prior_bytes)
    append(path, anchor)
    follower = {
        "when": "2026-12-05T23:40:00-05:00",
        "what": "follows the anchor",
        "where": "local",
        "sha256": "",
        "status": "open",
        "points_at": anchor["when"],
    }
    append(path, follower)
    rows_now = load(path)
    check(
        "next row can point at the retried anchor",
        rows_now[-1]["points_at"] == anchor["when"] and lookup_when(rows_now, anchor["when"])["what"] == "anchor",
    )
    held_bytes = path.read_bytes()
    dup_refused = False
    try:
        append(path, anchor)
    except ContextError as exc:
        dup_refused = str(exc) == "duplicate when"
    check("duplicate after retry is refused", dup_refused and path.read_bytes() == held_bytes)

    empty = root / "empty_retry.csv"
    empty.write_bytes(b"")
    empty_row = {
        "when": "2026-12-05T23:50:00-05:00",
        "what": "empty retry",
        "where": "local",
        "sha256": "",
        "status": "open",
        "points_at": "",
    }
    empty_state = {"n": 0}

    def fsync_empty(fd: int) -> None:
        empty_state["n"] += 1
        if empty_state["n"] == 1:
            raise OSError("fsync forced")
        real_fsync(fd)

    os.fsync = fsync_empty  # type: ignore[assignment]
    empty_raised = False
    try:
        try:
            append(empty, empty_row)
        except OSError as exc:
            empty_raised = str(exc) == "fsync forced"
    finally:
        os.fsync = real_fsync  # type: ignore[assignment]
    check("empty fsync raise still loads", empty_raised and empty.read_bytes() == b"" and load(empty) == [])
    append(empty, empty_row)
    empty_follow = {
        "when": "2026-12-05T23:55:00-05:00",
        "what": "follows empty",
        "where": "local",
        "sha256": "",
        "status": "parked",
        "points_at": empty_row["when"],
    }
    append(empty, empty_follow)
    empty_rows = load(empty)
    check(
        "empty retry accepts the next point",
        len(empty_rows) == 2 and empty_rows[1]["points_at"] == empty_row["when"] and empty_rows[0]["what"] == "empty retry",
    )

    def fsync_always(_fd: int) -> None:
        raise OSError("fsync forced")

    stuck = {
        "when": "2026-12-06T00:05:00-05:00",
        "what": "stuck",
        "where": "local",
        "sha256": "",
        "status": "open",
        "points_at": "",
    }
    stuck_before = path.read_bytes()
    os.fsync = fsync_always  # type: ignore[assignment]
    stuck_raised = False
    try:
        try:
            append(path, stuck)
        except OSError as exc:
            stuck_raised = str(exc) == "fsync forced"
    finally:
        os.fsync = real_fsync  # type: ignore[assignment]
    check("fsync that never returns keeps the prior bytes", stuck_raised and path.read_bytes() == stuck_before)
    append(path, stuck)
    check("the row after a dead fsync still lands", load(path)[-1]["what"] == "stuck")

    bad = root / "bad.csv"
    bad.write_text("nope\n", encoding="utf-8")
    bad_before = bad.read_bytes()
    bad_refused = False
    try:
        append(bad, blank_row)
    except ContextError as exc:
        bad_refused = str(exc) == "header"
    check("a bad header is not overwritten", bad_refused and bad.read_bytes() == bad_before)

    header = "when,what,where,sha256,status,points_at"
    first_line = "2026-12-06T01:00:00-05:00,first,local,,open,"
    second_line = "2026-12-06T01:01:00-05:00,second,local,,open,2026-12-06T01:00:00-05:00"
    slip_path = root / "slip.csv"
    slip_text = header + "\n" + first_line + "\n\n" + second_line + "\n"
    slip_path.write_text(slip_text, encoding="utf-8")
    slip_before = slip_path.read_bytes()
    slip_rows = load(slip_path)
    check(
        "blank line is not a row",
        len(slip_rows) == 2
        and slip_rows[0]["what"] == "first"
        and slip_rows[1]["points_at"] == slip_rows[0]["when"],
    )
    check("blank line is named", slips(slip_path) == [{"line": "3", "fields": "0"}])
    named = slips(slip_path)
    check("named blank is not clean", clean(slip_path) is False)
    check("naming does not rewrite the file", slip_path.read_bytes() == slip_before)
    append(
        slip_path,
        {
            "when": "2026-12-06T01:02:00-05:00",
            "what": "recovered",
            "where": "local",
            "sha256": "",
            "status": "open",
            "points_at": "2026-12-06T01:00:00-05:00",
        },
    )
    appended = slip_path.read_text(encoding="utf-8")
    check(
        "append leaves the blank and adds at the end",
        appended.startswith(slip_text)
        and appended.endswith("2026-12-06T01:02:00-05:00,recovered,local,,open,2026-12-06T01:00:00-05:00\n")
        and slips(slip_path) == [{"line": "3", "fields": "0"}]
        and len(load(slip_path)) == 3
        and clean(slip_path) is False,
    )

    comma_path = root / "commas.csv"
    comma_text = header + "\n" + first_line + "\n,,,,,\n" + second_line + "\n"
    comma_path.write_text(comma_text, encoding="utf-8")
    comma_before = comma_path.read_bytes()
    comma_refused = False
    try:
        load(comma_path)
    except ContextError as exc:
        comma_refused = str(exc) == "when required"
    check("commas line refuses the file", comma_refused and comma_path.read_bytes() == comma_before)
    check("commas line is not named as empty", slips(comma_path) == [] and clean(comma_path) is False)

    space_path = root / "spaces.csv"
    space_path.write_text(header + "\n" + first_line + "\n      \n" + second_line + "\n", encoding="utf-8")
    space_before = space_path.read_bytes()
    space_refused = False
    try:
        load(space_path)
    except ContextError as exc:
        space_refused = str(exc) == "when required"
    check("spaces line refuses the file", space_refused and space_path.read_bytes() == space_before)

    cut_path = root / "cut.csv"
    cut_path.write_text(header + "\n" + first_line + "\n2026-12-06T01:03:00-05:00,partial\n", encoding="utf-8")
    cut_before = cut_path.read_bytes()
    cut_refused = False
    try:
        load(cut_path)
    except ContextError as exc:
        cut_refused = str(exc) == "where required"
    check("cut-off row refuses the file", cut_refused and cut_path.read_bytes() == cut_before)

    plain = root / "plain.csv"
    append(
        plain,
        {
            "when": "2026-12-06T01:00:00-05:00",
            "what": "first",
            "where": "local",
            "sha256": "",
            "status": "open",
            "points_at": "",
        },
    )
    check("a file with no blank is clean", clean(plain) is True and slips(plain) == [] and clean(path) is True)

    named[0]["line"] = "99"
    named[0]["fields"] = "gone"
    check("a changed slip is not the file", slips(slip_path) == [{"line": "3", "fields": "0"}])

    pair = root / "pair.csv"
    pair_text = header + "\n\n" + first_line + "\n\n" + second_line + "\n"
    pair.write_text(pair_text, encoding="utf-8")
    check(
        "two blanks keep their own lines",
        slips(pair) == [{"line": "2", "fields": "0"}, {"line": "4", "fields": "0"}]
        and len(load(pair)) == 2
        and clean(pair) is False,
    )
    append(
        pair,
        {
            "when": "2026-12-06T01:04:00-05:00",
            "what": "after two",
            "where": "local",
            "sha256": "",
            "status": "open",
            "points_at": "2026-12-06T01:00:00-05:00",
        },
    )
    check(
        "append does not close either blank",
        pair.read_text(encoding="utf-8").startswith(pair_text)
        and slips(pair) == [{"line": "2", "fields": "0"}, {"line": "4", "fields": "0"}]
        and len(load(pair)) == 3,
    )

    both = root / "both.csv"
    both_text = header + "\n" + first_line + "\n\n,,,,,\n" + second_line + "\n"
    both.write_text(both_text, encoding="utf-8")
    both_before = both.read_bytes()
    both_refused = False
    try:
        append(
            both,
            {
                "when": "2026-12-06T01:05:00-05:00",
                "what": "should not land",
                "where": "local",
                "sha256": "",
                "status": "open",
                "points_at": "",
            },
        )
    except ContextError as exc:
        both_refused = str(exc) == "when required"
    check(
        "a commas line beside a blank still refuses",
        both_refused
        and both.read_bytes() == both_before
        and ",,,,," in both.read_text(encoding="utf-8")
        and slips(both) == [{"line": "3", "fields": "0"}],
    )
    check("a spaces line is not named as empty", slips(space_path) == [])

    bare = root / "bare.csv"
    bare.write_text(header + "\n\n", encoding="utf-8")
    check("header and a blank load no rows", load(bare) == [] and slips(bare) == [{"line": "2", "fields": "0"}] and clean(bare) is False)
    append(
        bare,
        {
            "when": "2026-12-06T01:06:00-05:00",
            "what": "first real",
            "where": "local",
            "sha256": "",
            "status": "open",
            "points_at": "",
        },
    )
    check(
        "the first real row does not eat the blank",
        slips(bare) == [{"line": "2", "fields": "0"}]
        and len(load(bare)) == 1
        and load(bare)[0]["what"] == "first real"
        and clean(bare) is False,
    )

    only = root / "only_blank.csv"
    only.write_bytes(b"\n\n")
    only_before = only.read_bytes()
    only_refused = False
    try:
        append(
            only,
            {
                "when": "2026-12-06T01:07:00-05:00",
                "what": "no",
                "where": "local",
                "sha256": "",
                "status": "open",
                "points_at": "",
            },
        )
    except ContextError:
        only_refused = True
    check(
        "a blank file with no header is not repaired",
        only_refused and only.read_bytes() == only_before and clean(only) is False,
    )

    held_slip = slip_path.read_bytes()
    os.fsync = fsync_always  # type: ignore[assignment]
    slip_fsync = False
    try:
        try:
            append(
                slip_path,
                {
                    "when": "2026-12-06T01:08:00-05:00",
                    "what": "during dead fsync",
                    "where": "local",
                    "sha256": "",
                    "status": "open",
                    "points_at": "2026-12-06T01:00:00-05:00",
                },
            )
        except OSError as exc:
            slip_fsync = str(exc) == "fsync forced"
    finally:
        os.fsync = real_fsync  # type: ignore[assignment]
    check(
        "a dead fsync keeps the named blank",
        slip_fsync and slip_path.read_bytes() == held_slip and slips(slip_path) == [{"line": "3", "fields": "0"}],
    )

    quoted = root / "quoted.csv"
    quoted_text = header + "\n" + first_line + '\n"","","","","",""\n'
    quoted.write_text(quoted_text, encoding="utf-8")
    quoted_before = quoted.read_bytes()
    quoted_refused = False
    try:
        load(quoted)
    except ContextError as exc:
        quoted_refused = str(exc) == "when required"
    check(
        "quoted empty cells are not a blank line",
        quoted_refused and quoted.read_bytes() == quoted_before and slips(quoted) == [],
    )
    one_quoted = root / "one_quoted.csv"
    one_quoted.write_text(header + "\n" + first_line + '\n""\n', encoding="utf-8")
    one_before = one_quoted.read_bytes()
    one_refused = False
    try:
        load(one_quoted)
    except ContextError as exc:
        one_refused = str(exc) == "when required"
    check("one quoted empty is not deleted", one_refused and one_quoted.read_bytes() == one_before and slips(one_quoted) == [])
    return passed


if __name__ == "__main__":
    import tempfile

    directory = tempfile.TemporaryDirectory()
    try:
        passed = run_suite(Path(directory.name))
    finally:
        directory.cleanup()
    print("RESULT passes=" + str(passed) + " fails=" + str(51 - passed))
    if passed != 51:
        raise SystemExit(1)
