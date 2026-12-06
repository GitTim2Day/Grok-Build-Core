"""Name index for a GitHub tree. Both directions. Stdlib only. No float64.

Forward: token -> paths. Reverse: path -> tokens.
GitHub code search is not the authority. An incomplete or empty search
must not be reported as absence while this index has the tree.
"""

from __future__ import annotations

import json
from pathlib import Path


def _tokens(path: str) -> list[str]:
    if not isinstance(path, str) or path.strip() == "":
        raise ValueError("path must be a non-empty string")
    seen: set[str] = set()
    out: list[str] = []
    for raw in path.replace("\\", "/").split("/"):
        if raw == "" or raw == ".":
            continue
        parts = [raw]
        if "." in raw:
            stem, _dot, _suffix = raw.rpartition(".")
            if stem != "":
                parts.append(stem)
        piece = ""
        for ch in raw:
            if ch.isalnum():
                piece += ch
            else:
                if piece != "":
                    parts.append(piece)
                    piece = ""
        if piece != "":
            parts.append(piece)
        for part in parts:
            token = part.casefold()
            if token not in seen:
                seen.add(token)
                out.append(token)
    if not out:
        raise ValueError("path produced no tokens")
    return out


def build_index(paths: list[str], tree_sha: str) -> dict:
    if not isinstance(tree_sha, str) or tree_sha.strip() == "":
        raise ValueError("tree_sha required")
    if not isinstance(paths, list) or not paths:
        raise ValueError("paths required")
    forward: dict[str, list[str]] = {}
    reverse: dict[str, list[str]] = {}
    for path in paths:
        tokens = _tokens(path)
        reverse[path] = tokens
        for token in tokens:
            bucket = forward.get(token)
            if bucket is None:
                forward[token] = [path]
            elif path not in bucket:
                bucket.append(path)
    return {"tree_sha": tree_sha, "forward": forward, "reverse": reverse}


def lookup_token(index: dict, token: str) -> list[str]:
    if not isinstance(token, str) or token.strip() == "":
        raise ValueError("token required")
    found = index["forward"].get(token.casefold(), [])
    return list(found)


def lookup_path(index: dict, path: str) -> list[str]:
    found = index["reverse"].get(path)
    if found is None:
        raise KeyError(path)
    return list(found)


def resolve(index: dict | None, query: str, search_incomplete: bool, search_hits: list[str]) -> dict:
    if index is None:
        return {"status": "REFUSE", "source": "none", "paths": []}
    paths = lookup_token(index, query)
    if search_incomplete or search_hits == []:
        if paths:
            return {"status": "HIT", "source": "index", "paths": paths}
        return {"status": "ABSENT", "source": "index", "paths": []}
    if paths:
        return {"status": "HIT", "source": "both", "paths": paths}
    return {"status": "SEARCH_ONLY", "source": "github-search", "paths": list(search_hits)}


def dumps(index: dict) -> str:
    return json.dumps(index, sort_keys=True, ensure_ascii=True, allow_nan=False)


def _expect(condition: bool, name: str) -> None:
    if not condition:
        raise AssertionError(name)


def run_suite() -> tuple[int, int]:
    paths = [
        "knowledge/svct_aar_spine.py",
        "knowledge/ratio_gate.py",
        "knowledge/SESSION_PATTERN_MAP_2026-12-05_GCD_RETIRE_RATIO_GATE.md",
    ]
    index = build_index(paths, "tree-sha-1")
    passed = 0

    def check(name: str, condition: bool) -> None:
        nonlocal passed
        _expect(condition, name)
        passed += 1

    check("forward stem", lookup_token(index, "ratio_gate") == ["knowledge/ratio_gate.py"])
    check("forward case", lookup_token(index, "RATIO_GATE") == ["knowledge/ratio_gate.py"])
    check("reverse round trip", "ratio_gate" in lookup_path(index, "knowledge/ratio_gate.py"))
    check(
        "every token points back",
        all(
            path in lookup_token(index, token)
            for path, tokens in index["reverse"].items()
            for token in tokens
        ),
    )
    incomplete = resolve(index, "svct_aar_spine", True, [])
    check("incomplete search does not erase a hit", incomplete["status"] == "HIT" and incomplete["source"] == "index")
    absent = resolve(index, "nephron", True, [])
    check("real absence is absence", absent["status"] == "ABSENT" and absent["source"] == "index")
    refused = resolve(None, "ratio_gate", True, [])
    check("no index refuses", refused["status"] == "REFUSE")
    both = resolve(index, "ratio_gate", False, ["knowledge/ratio_gate.py"])
    check("agreement keeps both", both["status"] == "HIT" and both["source"] == "both")
    truncated = paths[:1]
    short = build_index(truncated, "tree-sha-short")
    check("truncated tree cannot see the later name", lookup_token(short, "ratio_gate") == [])
    check("full tree can", lookup_token(index, "ratio_gate") != [])
    raw = dumps(index)
    check("stored json has no bare nan", "NaN" not in raw)
    return passed, 11


if __name__ == "__main__":
    passed, total = run_suite()
    print("RESULT passes=" + str(passed) + " fails=" + str(total - passed))
    if passed != total:
        raise SystemExit(1)
    fixture = build_index(
        ["knowledge/svct_aar_spine.py", "knowledge/ratio_gate.py"],
        "local-fixture",
    )
    Path(__file__).resolve().parent.joinpath("github_bidirectional_index_fixture.json").write_text(
        dumps(fixture) + "\n",
        encoding="utf-8",
    )
