"""SVCT AAR spine. Append-only. Shepherd-runnable. Stdlib only. No float64 stored.

Hash preimage covers prev_hash, tags, target_hash, and the rest of the cell
body (index, kind, data). allow_nan=False. Head checkpoint is a separate file.
"""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
from pathlib import Path

GENESIS = "GENESIS"
PROVENANCE_KEYS = (
    "lot_id",
    "recipe_rev",
    "material_batch",
    "pdk_version",
    "wafer_id",
    "signoff",
)
KINDS = ("record", "archive", "reload-gate", "observer")
TECHNICAL_KINDS = ("record", "reload-gate")


class SpineError(Exception):
    pass


def canonical(obj: object) -> str:
    return json.dumps(
        obj,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
        allow_nan=False,
    )


def digest(preimage: str) -> str:
    if not isinstance(preimage, str):
        raise SpineError("preimage must be a string")
    return hashlib.sha256(preimage.encode("utf-8")).hexdigest()


def _reject_number(value: object, where: str) -> None:
    if isinstance(value, bool) or isinstance(value, int) or isinstance(value, float):
        raise SpineError("number refused at " + where)


def _require_text(value: object, where: str) -> str:
    _reject_number(value, where)
    if not isinstance(value, str) or value.strip() == "":
        raise SpineError("text required at " + where)
    return value


def _digit_count(value: object, where: str) -> str:
    text = _require_text(value, where)
    if text != "0" and (text[0] == "0" or any(ch < "0" or ch > "9" for ch in text)):
        raise SpineError("digit count refused at " + where)
    if any(ch < "0" or ch > "9" for ch in text):
        raise SpineError("digit count refused at " + where)
    return text


def _require_tags(tags: object) -> list[str]:
    if tags is None:
        return []
    if not isinstance(tags, list):
        raise SpineError("tags must be a list")
    seen: set[str] = set()
    out: list[str] = []
    for i, tag in enumerate(tags):
        text = _require_text(tag, "tags[" + str(i) + "]")
        if text in seen:
            raise SpineError("duplicate tag")
        seen.add(text)
        out.append(text)
    return out


def _require_data(data: object) -> dict:
    if not isinstance(data, dict):
        raise SpineError("data must be an object")
    out: dict = {}
    for key, value in data.items():
        name = _require_text(key, "data key")
        if name in PROVENANCE_KEYS:
            out[name] = _require_text(value, name)
            continue
        _reject_number(value, name)
        if isinstance(value, str):
            if value == "":
                raise SpineError("empty string refused at " + name)
            out[name] = value
            continue
        if isinstance(value, list):
            items: list[str] = []
            for i, item in enumerate(value):
                items.append(_require_text(item, name + "[" + str(i) + "]"))
            out[name] = items
            continue
        raise SpineError("data value refused at " + name)
    return out


def role_of(cell: dict) -> str:
    if cell["kind"] != "record":
        return cell["kind"]
    if any(key in cell["data"] for key in PROVENANCE_KEYS):
        return "manufacturing"
    return "general"


def _body(index: str, prev_hash: str, tags: list[str], target_hash: str, kind: str, data: dict) -> dict:
    return {
        "data": data,
        "index": index,
        "kind": kind,
        "prev_hash": prev_hash,
        "tags": tags,
        "target_hash": target_hash,
    }


def _seal(body: dict) -> tuple[dict, str]:
    preimage = canonical(body)
    cell = dict(body)
    cell["hash"] = digest(preimage)
    return cell, preimage


class Spine:
    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.head_path = Path(str(self.path) + ".head")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_bytes(b"")
            self._write_head(GENESIS, "0")
        self.cells = self._read_verified()

    def append(self, data: dict, tags: list[str] | None = None, target_hash: str = "") -> dict:
        if target_hash != "":
            _require_text(target_hash, "target_hash")
            if self._find(target_hash) is None:
                raise SpineError("target missing")
        return self._append(
            _require_data(data),
            _require_tags(tags),
            target_hash,
            "record",
        )

    def archive(self, target_hash: str, reason: str = "problem", tags: list[str] | None = None) -> dict:
        _require_text(target_hash, "target_hash")
        if self._find(target_hash) is None:
            raise SpineError("archive target missing")
        if tags is None:
            tags = ["performance-eval"]
        return self._append(
            {"reason": _require_text(reason, "reason")},
            _require_tags(tags),
            target_hash,
            "archive",
        )

    def reload_gate(self, timestamp: str, rules_loaded: list, missing_count: str) -> dict:
        if not isinstance(rules_loaded, list):
            raise SpineError("rules_loaded must be a list")
        data = {
            "missing_count": _digit_count(missing_count, "missing_count"),
            "rules_loaded": rules_loaded,
            "timestamp": _require_text(timestamp, "timestamp"),
        }
        return self._append(_require_data(data), ["standing-rules-reload-gate"], "", "reload-gate")

    def observe(self, target_hash: str, layman: str) -> dict:
        _require_text(target_hash, "target_hash")
        target = self._find(target_hash)
        if target is None:
            raise SpineError("observer target missing")
        if target["kind"] not in TECHNICAL_KINDS:
            raise SpineError("observer target must be a technical cell")
        data = {
            "layman": _require_text(layman, "layman"),
            "source_hash": target_hash,
        }
        return self._append(data, ["observer"], target_hash, "observer")

    def is_archived(self, target_hash: str) -> bool:
        return any(
            cell["kind"] == "archive" and cell["target_hash"] == target_hash
            for cell in self.cells
        )

    def rediscover(self, tag: str) -> list[dict]:
        _require_text(tag, "tag")
        found: list[dict] = []
        for cell in self.cells:
            if cell["kind"] == "archive" and tag in cell["tags"]:
                found.append(
                    {
                        "archive_hash": cell["hash"],
                        "reason": cell["data"]["reason"],
                        "target_hash": cell["target_hash"],
                    }
                )
        return found

    def verify(self) -> None:
        self.cells = self._read_verified()

    def tip(self) -> str:
        if not self.cells:
            return GENESIS
        return self.cells[-1]["hash"]

    def _find(self, cell_hash: str) -> dict | None:
        for cell in self.cells:
            if cell["hash"] == cell_hash:
                return cell
        return None

    def _append(self, data: dict, tags: list[str], target_hash: str, kind: str) -> dict:
        if kind not in KINDS:
            raise SpineError("kind refused")
        prev = self.tip()
        index = str(len(self.cells) + 1)
        body = _body(index, prev, tags, target_hash, kind, data)
        cell, _preimage = _seal(body)
        line = canonical(cell) + "\n"
        before = self.path.read_bytes()
        with self.path.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(line)
            handle.flush()
            os.fsync(handle.fileno())
        after_prefix = self.path.read_bytes()[: len(before)]
        if after_prefix != before:
            raise SpineError("prior bytes changed")
        self.cells.append(cell)
        self._write_head(cell["hash"], str(len(self.cells)))
        return json.loads(canonical(cell))

    def _write_head(self, tip_hash: str, count: str) -> None:
        payload = tip_hash + "\n" + count + "\n"
        temporary = self.head_path.with_suffix(self.head_path.suffix + ".tmp")
        temporary.write_bytes(payload.encode("utf-8"))
        os.replace(temporary, self.head_path)

    def _read_verified(self) -> list[dict]:
        raw = self.path.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf") or b"\r" in raw:
            raise SpineError("line ending refused")
        text = raw.decode("utf-8")
        if text != "" and not text.endswith("\n"):
            raise SpineError("final newline required")
        lines = text.split("\n")[:-1] if text else []
        cells: list[dict] = []
        prev = GENESIS
        for line in lines:
            if line == "":
                raise SpineError("blank line")
            try:
                parsed = json.loads(line)
            except json.JSONDecodeError as exc:
                raise SpineError("line is not json") from exc
            if not isinstance(parsed, dict) or "hash" not in parsed:
                raise SpineError("cell shape")
            stored = parsed["hash"]
            if not isinstance(stored, str):
                raise SpineError("hash must be a string")
            body = {key: value for key, value in parsed.items() if key != "hash"}
            _reject_loaded(body)
            preimage = canonical(body)
            if digest(preimage) != stored:
                raise SpineError("hash mismatch")
            if canonical(parsed) != line:
                raise SpineError("line is not canonical")
            if body["prev_hash"] != prev:
                raise SpineError("chain break")
            if body["index"] != str(len(cells) + 1):
                raise SpineError("index break")
            if body["kind"] not in KINDS:
                raise SpineError("kind refused")
            cells.append(parsed)
            prev = stored
        if not self.head_path.exists():
            raise SpineError("head checkpoint missing")
        head = self.head_path.read_text(encoding="utf-8")
        expect = prev + "\n" + str(len(cells)) + "\n"
        if head != expect:
            raise SpineError("head checkpoint mismatch")
        return cells


def _reject_loaded(body: dict) -> None:
    for key in ("data", "index", "kind", "prev_hash", "tags", "target_hash"):
        if key not in body:
            raise SpineError("missing " + key)
    _require_data(body["data"])
    _require_text(body["index"], "index")
    _digit_count(body["index"], "index")
    _require_text(body["kind"], "kind")
    _require_text(body["prev_hash"], "prev_hash")
    _require_tags(body["tags"])
    if body["target_hash"] != "":
        _require_text(body["target_hash"], "target_hash")


def build_demo(path: str | Path) -> Spine:
    spine = Spine(path)
    spine.append({"note": "process cell with no lot"}, tags=["process"])
    made = spine.append(
        {
            "lot_id": "LOT-TERAFAB-001",
            "pdk_version": "PDK-A",
            "recipe_rev": "REV-7",
        },
        tags=["terafab", "compounding"],
    )
    problem = spine.append({"note": "etch drift held for later review"}, tags=["process"])
    spine.archive(problem["hash"], reason="problem", tags=["performance-eval"])
    spine.reload_gate(
        "2026-12-05T17:45:00-05:00",
        [
            "append-only",
            "hash-covers-prev-tags-target",
            "allow-nan-false",
            "external-head",
            "no-float64",
            "shepherd-pure-python",
        ],
        "0",
    )
    spine.observe(
        made["hash"],
        "This is a locked notebook. The manufacturing line names the lot, the recipe revision, and the process rules. Later lines can point at it. They do not rewrite it.",
    )
    return spine


def proof_of(spine: Spine) -> dict:
    cells = []
    for cell in spine.cells:
        body = {key: value for key, value in cell.items() if key != "hash"}
        cells.append(
            {
                "data": cell["data"],
                "hash": cell["hash"],
                "index": cell["index"],
                "kind": cell["kind"],
                "preimage": canonical(body),
                "prev_hash": cell["prev_hash"],
                "role": role_of(cell),
                "tags": cell["tags"],
                "target_hash": cell["target_hash"],
            }
        )
    return {
        "cells": cells,
        "count": str(len(cells)),
        "rediscovered": spine.rediscover("performance-eval"),
        "tip": spine.tip(),
    }


def run_suite() -> tuple[int, int, list[str]]:
    tests = [
        _t_empty,
        _t_general_then_chain,
        _t_manufacturing_role,
        _t_prior_bytes,
        _t_terafab_and_archive_roundtrip,
        _t_float_nan_int_bool,
        _t_canonical_nan,
        _t_empty_provenance,
        _t_archive_guards,
        _t_reload_gate,
        _t_digit_counts,
        _t_observer,
        _t_tamper_line,
        _t_tamper_head,
        _t_truncate_chain,
        _t_hash_covers_fields,
        _t_duplicate_tag,
        _t_blank_and_head_missing,
        _t_unicode,
        _t_observe_archive_refused,
        _t_signoff_only,
        _t_reload_disk,
        _t_no_float_in_tree,
        _t_deterministic,
        _t_two_archives_order,
        _t_archive_not_cleared,
        _t_dangling_record_target,
        _t_swapped_lines,
        _t_no_archived_flag,
        _t_head_is_external,
        _t_crlf,
        _t_missing_final_newline,
        _t_rules_shape,
        _t_empty_layman_reason,
        _t_index_base,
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


def _fresh() -> tuple[tempfile.TemporaryDirectory, Spine]:
    directory = tempfile.TemporaryDirectory()
    return directory, Spine(Path(directory.name) / "spine.jsonl")


def _t_empty() -> None:
    directory, spine = _fresh()
    try:
        spine.verify()
        assert spine.tip() == GENESIS
        assert spine.cells == []
        assert spine.head_path.read_text(encoding="utf-8") == "GENESIS\n0\n"
    finally:
        directory.cleanup()


def _t_general_then_chain() -> None:
    directory, spine = _fresh()
    try:
        first = spine.append({"note": "kb"}, tags=["kb"])
        second = spine.append({"note": "next"})
        assert role_of(first) == "general"
        assert first["index"] == "1"
        assert first["prev_hash"] == GENESIS
        assert second["prev_hash"] == first["hash"]
        assert "lot_id" not in first["data"]
        spine.verify()
    finally:
        directory.cleanup()


def _t_manufacturing_role() -> None:
    directory, spine = _fresh()
    try:
        general = spine.append({"note": "plain"})
        made = spine.append({"lot_id": "L1", "recipe_rev": "R1"})
        assert role_of(general) == "general"
        assert role_of(made) == "manufacturing"
        assert role_of(spine.cells[0]) == "general"
    finally:
        directory.cleanup()


def _t_prior_bytes() -> None:
    directory, spine = _fresh()
    try:
        spine.append({"note": "one"})
        before = spine.path.read_bytes()
        spine.append({"note": "two"})
        assert spine.path.read_bytes().startswith(before)
        assert spine.cells[0]["data"] == {"note": "one"}
    finally:
        directory.cleanup()


def _t_terafab_and_archive_roundtrip() -> None:
    directory, spine = _fresh()
    try:
        made = spine.append(
            {"lot_id": "LOT-TERAFAB-001", "recipe_rev": "REV-7", "pdk_version": "PDK-A"},
            tags=["terafab"],
        )
        problem = spine.append({"note": "etch drift"}, tags=["process"])
        before = spine.path.read_bytes()
        target_hash = problem["hash"]
        assert spine.is_archived(target_hash) is False
        archived = spine.archive(target_hash, reason="problem", tags=["performance-eval"])
        assert spine.path.read_bytes().startswith(before)
        assert problem["hash"] == target_hash
        assert spine.cells[1]["hash"] == target_hash
        assert "archived" not in spine.cells[1]
        assert spine.is_archived(target_hash) is True
        assert spine.is_archived(made["hash"]) is False
        found = spine.rediscover("performance-eval")
        assert found == [
            {
                "archive_hash": archived["hash"],
                "reason": "problem",
                "target_hash": target_hash,
            }
        ]
        assert spine.rediscover("absent") == []
        assert made["data"]["lot_id"] == "LOT-TERAFAB-001"
        assert made["data"]["recipe_rev"] == "REV-7"
        assert made["data"]["pdk_version"] == "PDK-A"
        assert "wafer_id" not in made["data"]
    finally:
        directory.cleanup()


def _t_float_nan_int_bool() -> None:
    directory, spine = _fresh()
    try:
        before = spine.path.read_bytes()
        for bad in (1.0, float("nan"), float("inf"), 1, True, False):
            try:
                spine.append({"note": bad})
            except SpineError:
                pass
            else:
                raise AssertionError("accepted " + repr(bad))
        assert spine.path.read_bytes() == before
        assert spine.cells == []
    finally:
        directory.cleanup()


def _t_canonical_nan() -> None:
    try:
        canonical({"a": float("nan")})
    except ValueError:
        return
    raise AssertionError("allow_nan did not fire")


def _t_empty_provenance() -> None:
    directory, spine = _fresh()
    try:
        try:
            spine.append({"lot_id": ""})
        except SpineError:
            pass
        else:
            raise AssertionError("empty lot accepted")
        try:
            spine.append({"lot_id": ["A"]})
        except SpineError:
            pass
        else:
            raise AssertionError("list lot accepted")
        assert spine.cells == []
    finally:
        directory.cleanup()


def _t_archive_guards() -> None:
    directory, spine = _fresh()
    try:
        try:
            spine.archive("missing")
        except SpineError:
            pass
        else:
            raise AssertionError("missing archive accepted")
        cell = spine.append({"note": "keep"})
        try:
            spine.archive(cell["hash"], reason="")
        except SpineError:
            pass
        else:
            raise AssertionError("empty reason accepted")
        assert spine.is_archived(cell["hash"]) is False
    finally:
        directory.cleanup()


def _t_reload_gate() -> None:
    directory, spine = _fresh()
    try:
        first = spine.append({"note": "before"})
        first_hash = first["hash"]
        gate = spine.reload_gate("2026-11-21T11:24:00-05:00", ["append-only"], "0")
        assert spine.cells[0]["hash"] == first_hash
        assert gate["kind"] == "reload-gate"
        assert gate["data"]["missing_count"] == "0"
        assert isinstance(gate["data"]["missing_count"], str)
        assert gate["data"]["rules_loaded"] == ["append-only"]
        assert gate["tags"] == ["standing-rules-reload-gate"]
        spine.append({"note": "after"})
        assert spine.cells[0]["hash"] == first_hash
        assert spine.cells[1]["hash"] == gate["hash"]
    finally:
        directory.cleanup()


def _t_digit_counts() -> None:
    directory, spine = _fresh()
    try:
        spine.reload_gate("2026-11-21T11:24:00-05:00", [], "0")
        for bad in ("01", "-1", "1.0", "1e2", "", " "):
            try:
                spine.reload_gate("2026-11-21T11:24:00-05:00", [], bad)
            except SpineError:
                pass
            else:
                raise AssertionError("accepted " + bad)
        assert len(spine.cells) == 1
    finally:
        directory.cleanup()


def _t_observer() -> None:
    directory, spine = _fresh()
    try:
        made = spine.append({"lot_id": "L9", "note": "technical"})
        try:
            spine.observe("missing", "plain words")
        except SpineError:
            pass
        else:
            raise AssertionError("missing observer accepted")
        seen = spine.observe(made["hash"], "A plain sentence about the lot line.")
        assert seen["target_hash"] == made["hash"]
        assert seen["data"]["source_hash"] == made["hash"]
        assert "lot_id" not in seen["data"]
        assert seen["data"]["layman"] == "A plain sentence about the lot line."
        spine.verify()
    finally:
        directory.cleanup()


def _t_tamper_line() -> None:
    directory, spine = _fresh()
    try:
        spine.append({"note": "locked"})
        raw = bytearray(spine.path.read_bytes())
        raw[2] = raw[2] ^ 1
        spine.path.write_bytes(raw)
        try:
            spine.verify()
        except SpineError:
            return
        raise AssertionError("tampered line verified")
    finally:
        directory.cleanup()


def _t_tamper_head() -> None:
    directory, spine = _fresh()
    try:
        spine.append({"note": "locked"})
        spine.head_path.write_text("GENESIS\n0\n", encoding="utf-8")
        try:
            spine.verify()
        except SpineError:
            return
        raise AssertionError("tampered head verified")
    finally:
        directory.cleanup()


def _t_truncate_chain() -> None:
    directory, spine = _fresh()
    try:
        spine.append({"note": "one"})
        spine.append({"note": "two"})
        lines = spine.path.read_text(encoding="utf-8").splitlines()
        spine.path.write_text(lines[0] + "\n", encoding="utf-8")
        try:
            spine.verify()
        except SpineError:
            return
        raise AssertionError("truncated chain verified")
    finally:
        directory.cleanup()


def _t_hash_covers_fields() -> None:
    body = _body("1", GENESIS, ["a"], "", "record", {"note": "n"})
    base, _pre = _seal(body)
    changed_tags, _ = _seal(_body("1", GENESIS, ["b"], "", "record", {"note": "n"}))
    changed_prev, _ = _seal(_body("1", "other", ["a"], "", "record", {"note": "n"}))
    changed_target, _ = _seal(_body("1", GENESIS, ["a"], "abc", "record", {"note": "n"}))
    changed_data, _ = _seal(_body("1", GENESIS, ["a"], "", "record", {"note": "m"}))
    assert len({base["hash"], changed_tags["hash"], changed_prev["hash"], changed_target["hash"], changed_data["hash"]}) == 5


def _t_duplicate_tag() -> None:
    directory, spine = _fresh()
    try:
        try:
            spine.append({"note": "n"}, tags=["a", "a"])
        except SpineError:
            pass
        else:
            raise AssertionError("duplicate tag accepted")
    finally:
        directory.cleanup()


def _t_blank_and_head_missing() -> None:
    directory, spine = _fresh()
    try:
        spine.append({"note": "n"})
        spine.path.write_text("\n", encoding="utf-8")
        try:
            spine.verify()
        except SpineError:
            pass
        else:
            raise AssertionError("blank line verified")
        spine2_dir = tempfile.TemporaryDirectory()
        try:
            path = Path(spine2_dir.name) / "spine.jsonl"
            path.write_text("", encoding="utf-8")
            try:
                Spine(path)
            except SpineError:
                pass
            else:
                raise AssertionError("missing head accepted")
        finally:
            spine2_dir.cleanup()
    finally:
        directory.cleanup()


def _t_unicode() -> None:
    directory, spine = _fresh()
    try:
        spine.observe(
            spine.append({"note": "source"})["hash"],
            "Plain words with a degree mark 45\u00b0.",
        )
        spine.verify()
        text = spine.path.read_text(encoding="utf-8")
        assert "\\u00b0" in text
        again = Spine(spine.path)
        assert again.cells[-1]["data"]["layman"].endswith("\u00b0.")
    finally:
        directory.cleanup()


def _t_observe_archive_refused() -> None:
    directory, spine = _fresh()
    try:
        cell = spine.append({"note": "problem"})
        archived = spine.archive(cell["hash"])
        try:
            spine.observe(archived["hash"], "should not attach")
        except SpineError:
            pass
        else:
            raise AssertionError("observer on archive accepted")
    finally:
        directory.cleanup()


def _t_signoff_only() -> None:
    directory, spine = _fresh()
    try:
        cell = spine.append({"signoff": "RPh"})
        assert role_of(cell) == "manufacturing"
    finally:
        directory.cleanup()


def _t_reload_disk() -> None:
    directory, spine = _fresh()
    try:
        spine.append({"note": "disk"})
        tip = spine.tip()
        again = Spine(spine.path)
        assert again.tip() == tip
        assert again.cells[0]["data"]["note"] == "disk"
    finally:
        directory.cleanup()


def _t_no_float_in_tree() -> None:
    directory = tempfile.TemporaryDirectory()
    try:
        spine = build_demo(Path(directory.name) / "spine.jsonl")
        _walk(spine.cells)
        _walk(proof_of(spine))
    finally:
        directory.cleanup()


def _walk(value: object) -> None:
    if isinstance(value, bool) or isinstance(value, int) or isinstance(value, float):
        raise AssertionError("number stored: " + repr(value))
    if isinstance(value, str):
        return
    if isinstance(value, list):
        for item in value:
            _walk(item)
        return
    if isinstance(value, dict):
        for key, item in value.items():
            _walk(key)
            _walk(item)
        return
    raise AssertionError("type stored: " + type(value).__name__)


def _t_deterministic() -> None:
    left_dir, left = _fresh()
    right_dir, right = _fresh()
    try:
        left.append({"note": "same"}, tags=["kb"])
        right.append({"note": "same"}, tags=["kb"])
        assert left.tip() == right.tip()
    finally:
        left_dir.cleanup()
        right_dir.cleanup()


def _t_two_archives_order() -> None:
    directory, spine = _fresh()
    try:
        first = spine.append({"note": "a"})
        second = spine.append({"note": "b"})
        spine.archive(first["hash"], reason="problem", tags=["performance-eval"])
        spine.archive(second["hash"], reason="problem", tags=["performance-eval"])
        found = spine.rediscover("performance-eval")
        assert [row["target_hash"] for row in found] == [first["hash"], second["hash"]]
    finally:
        directory.cleanup()


def _t_archive_not_cleared() -> None:
    directory, spine = _fresh()
    try:
        cell = spine.append({"note": "stay"})
        spine.archive(cell["hash"])
        spine.append({"note": "later"})
        assert spine.is_archived(cell["hash"]) is True
    finally:
        directory.cleanup()


def _t_dangling_record_target() -> None:
    directory, spine = _fresh()
    try:
        try:
            spine.append({"note": "points"}, target_hash="not-a-cell")
        except SpineError:
            pass
        else:
            raise AssertionError("dangling target accepted")
    finally:
        directory.cleanup()


def _t_swapped_lines() -> None:
    directory, spine = _fresh()
    try:
        spine.append({"note": "one"})
        spine.append({"note": "two"})
        lines = spine.path.read_text(encoding="utf-8").splitlines()
        spine.path.write_text(lines[1] + "\n" + lines[0] + "\n", encoding="utf-8")
        try:
            spine.verify()
        except SpineError:
            return
        raise AssertionError("swapped lines verified")
    finally:
        directory.cleanup()


def _t_no_archived_flag() -> None:
    directory, spine = _fresh()
    try:
        cell = spine.append({"note": "x"})
        spine.archive(cell["hash"])
        assert "is_archived" not in spine.cells[0]
        assert spine.is_archived(cell["hash"]) is True
    finally:
        directory.cleanup()


def _t_head_is_external() -> None:
    directory, spine = _fresh()
    try:
        spine.append({"lot_id": "L", "recipe_rev": "R", "pdk_version": "P"})
        head = spine.head_path.read_text(encoding="utf-8")
        assert "lot_id" not in head
        assert head.count("\n") == 2
    finally:
        directory.cleanup()


def _t_crlf() -> None:
    directory, spine = _fresh()
    try:
        spine.append({"note": "n"})
        spine.path.write_bytes(spine.path.read_bytes().replace(b"\n", b"\r\n"))
        try:
            spine.verify()
        except SpineError:
            return
        raise AssertionError("crlf verified")
    finally:
        directory.cleanup()


def _t_missing_final_newline() -> None:
    directory, spine = _fresh()
    try:
        spine.append({"note": "n"})
        spine.path.write_bytes(spine.path.read_bytes().rstrip(b"\n"))
        try:
            spine.verify()
        except SpineError:
            return
        raise AssertionError("missing newline verified")
    finally:
        directory.cleanup()


def _t_rules_shape() -> None:
    directory, spine = _fresh()
    try:
        try:
            spine.reload_gate("2026-11-21T11:24:00-05:00", "append-only", "0")  # type: ignore[arg-type]
        except SpineError:
            pass
        else:
            raise AssertionError("string rules accepted")
        try:
            spine.reload_gate("2026-11-21T11:24:00-05:00", [""], "0")
        except SpineError:
            pass
        else:
            raise AssertionError("empty rule accepted")
    finally:
        directory.cleanup()


def _t_empty_layman_reason() -> None:
    directory, spine = _fresh()
    try:
        cell = spine.append({"note": "n"})
        try:
            spine.observe(cell["hash"], "")
        except SpineError:
            pass
        else:
            raise AssertionError("empty layman accepted")
        try:
            spine.archive(cell["hash"], reason=" ")
        except SpineError:
            return
        raise AssertionError("blank reason accepted")
    finally:
        directory.cleanup()


def _t_index_base() -> None:
    directory, spine = _fresh()
    try:
        spine.append({"note": "a"})
        spine.append({"note": "b"})
        assert [cell["index"] for cell in spine.cells] == ["1", "2"]
    finally:
        directory.cleanup()


def _write_ts(proof: dict, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(proof, sort_keys=True, indent=2, ensure_ascii=True, allow_nan=False)
    destination.write_text("export const spineProof = " + payload + "\n", encoding="utf-8")


if __name__ == "__main__":
    passed, failed, failures = run_suite()
    for line in failures:
        print("FAIL " + line)
    print("RESULT passes=" + str(passed) + " fails=" + str(failed))
    if failed != 0:
        raise SystemExit(1)
    demo_dir = Path(__file__).resolve().parent / "demo"
    for stale in (demo_dir / "spine.jsonl", demo_dir / "spine.jsonl.head"):
        if stale.exists():
            stale.unlink()
    demo = build_demo(demo_dir / "spine.jsonl")
    demo.verify()
    _write_ts(proof_of(demo), Path(__file__).resolve().parents[1] / "src" / "data" / "spineProof.ts")
    print("TIP " + demo.tip())
    print("COUNT " + str(len(demo.cells)))
