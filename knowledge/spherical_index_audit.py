#!/usr/bin/env python3
"""Spherical index on sealed GOSUB coords, then a hash chain.

Calls gosub_validate_bounds, gosub_spherical_coords, gosub_provenance_hash.
Does not reimplement them. 60-degree sector and polar band are integer
cuts on the already-truncated angles. No pixel data. No PHI.
"""

from __future__ import annotations

import math
import sys

sys.path.insert(0, "/root/.grok/server-skills/kbld-gosub-primitives/scripts")
from kbld_gosub_primitives import (  # noqa: E402
    gosub_provenance_hash,
    gosub_spherical_coords,
    gosub_validate_bounds,
)


def trunc_count(v: float) -> int:
    return math.trunc(v * 1_000_000)


def face(count: int) -> str:
    sign = "-" if count < 0 else ""
    count = abs(count)
    whole, frac = divmod(count, 1_000_000)
    return f"{sign}{whole}.{frac:06d}"


# 60-degree cuts, same trunc the coord GOSUB already applied.
BOUND = [trunc_count(i * math.pi / 3.0) for i in range(7)]


def bin_60(count: int, closed_end: bool) -> int | None:
    """Six sectors, or three polar bands. Last edge is closed only for phi=pi."""
    if count < BOUND[0]:
        return None
    last = 5 if not closed_end else 2
    limit = last + 1
    for i in range(last):
        if BOUND[i] <= count < BOUND[i + 1]:
            return i
    if closed_end and count == BOUND[limit]:
        return last
    if BOUND[last] <= count < BOUND[limit]:
        return last
    return None


def canonical(row: dict) -> str:
    keys = (
        "case",
        "status",
        "x",
        "y",
        "z",
        "r",
        "theta",
        "phi",
        "sector",
        "band",
        "shell",
        "reason",
    )
    return "|".join(str(row[k]) for k in keys)


def index_case(name: str, x: str, y: str, z: str) -> dict:
    r, note = gosub_validate_bounds(x, y, z)
    if r is None:
        row = {
            "case": name,
            "status": "REFUSE",
            "x": x,
            "y": y,
            "z": z,
            "r": "",
            "theta": "",
            "phi": "",
            "sector": "",
            "band": "",
            "shell": "",
            "reason": note or "bounds",
        }
        return row
    theta, phi = gosub_spherical_coords(float(x), float(y), float(z), r)
    t_count = trunc_count(theta)
    p_count = trunc_count(phi)
    sector = bin_60(t_count, closed_end=False)
    band = bin_60(p_count, closed_end=True)
    shell = math.trunc(r)
    if sector is None or band is None or shell < 1:
        row = {
            "case": name,
            "status": "REFUSE",
            "x": x,
            "y": y,
            "z": z,
            "r": face(trunc_count(r)),
            "theta": face(t_count),
            "phi": face(p_count),
            "sector": "" if sector is None else str(sector),
            "band": "" if band is None else str(band),
            "shell": "" if shell < 1 else str(shell),
            "reason": "index-out-of-range" if shell >= 1 else "shell-zero",
        }
        return row
    return {
        "case": name,
        "status": "PASS",
        "x": x,
        "y": y,
        "z": z,
        "r": face(trunc_count(r)),
        "theta": face(t_count),
        "phi": face(p_count),
        "sector": str(sector),
        "band": str(band),
        "shell": str(shell),
        "reason": "",
    }


def chain(rows: list[dict]) -> list[dict]:
    links = []
    prev = None
    for row in rows:
        content = canonical(row)
        digest = gosub_provenance_hash(content, prev)
        links.append({"content": content, "prev": prev or "", "hash": digest})
        prev = digest
    return links


def verify(links: list[dict]) -> tuple[bool, str]:
    prev = None
    for i, link in enumerate(links):
        expect = gosub_provenance_hash(link["content"], prev)
        if link["prev"] != (prev or ""):
            return False, f"link-{i}-prev"
        if expect != link["hash"]:
            return False, f"link-{i}-hash"
        prev = link["hash"]
    return True, "PASS"


def main() -> None:
    three = [
        index_case("eq-x", "1", "0", "0"),
        index_case("sec-1", "1", "2", "0"),
        index_case("origin", "0", "0", "0"),
    ]
    links = chain(three)
    ok, why = verify(links)

    # South pole is in-range geometry, not one of the three.
    south = index_case("south", "0", "0", "-1")
    west = index_case("neg-x", "-1", "0", "0")
    bad = index_case("nan", "nan", "0", "0")

    assert three[0]["status"] == "PASS" and three[0]["sector"] == "0"
    assert three[0]["band"] == "1" and three[0]["shell"] == "1"
    assert three[1]["status"] == "PASS" and three[1]["sector"] == "1"
    assert three[2]["status"] == "REFUSE" and three[2]["sector"] == ""
    assert south["status"] == "PASS" and south["band"] == "2"
    assert west["status"] == "PASS" and west["sector"] == "3"
    assert bad["status"] == "REFUSE"
    assert ok and why == "PASS"

    # Tamper the middle token. The stored chain must not verify.
    tampered = [dict(link) for link in links]
    tampered[1] = dict(tampered[1])
    tampered[1]["content"] = tampered[1]["content"].replace("|1|1|", "|9|1|", 1)
    tampered_ok, tampered_why = verify(tampered)
    assert tampered_ok is False

    # Same bytes, same hash.
    again = chain(three)
    assert [link["hash"] for link in again] == [link["hash"] for link in links]

    print("BOUNDS", ",".join(str(b) for b in BOUND))
    print("CASE status sector band shell r theta phi reason")
    for row, link in zip(three, links):
        print(
            row["case"],
            row["status"],
            row["sector"] or "-",
            row["band"] or "-",
            row["shell"] or "-",
            row["r"] or "-",
            row["theta"] or "-",
            row["phi"] or "-",
            row["reason"] or "-",
        )
        print("CONTENT", link["content"])
        print("PREV", link["prev"] or "GENESIS")
        print("HASH", link["hash"])
    print("CHAIN", why)
    print("TAMPER", tampered_why)
    print("SOUTH", south["sector"], south["band"], south["shell"], south["status"])
    print("NEGX", west["sector"], west["band"], west["shell"], west["status"])
    print("NAN", bad["status"], bad["reason"])
    print("ALL GREEN")


if __name__ == "__main__":
    main()
