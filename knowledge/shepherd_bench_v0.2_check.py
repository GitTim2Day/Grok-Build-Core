#!/usr/bin/env python3
"""Witness for Shepherd Bench Workbench v0.2.

Proves the page's plain SHA-256 and canonical JSON match Python hashlib,
the New York stamp matches zoneinfo, a good chain passes, and a one-byte
change or a shortened ledger with the old tail fails.
Does not open a browser and does not touch the Pi.
"""
import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

ROOT = pathlib.Path("/workspace/artifacts")
ORIG = ROOT / "Shepherd_Bench_Workbench_v0.1.html"
ARCH = ROOT / "archive" / "Shepherd_Bench_Workbench_v0.1.html"
PAGE = ROOT / "Shepherd_Bench_Workbench_v0.2.html"
ORIG_SHA = "496997e868dc0195db292f0defe51abcab3e2afb11734d4bd5e69b45c1f31ca1"
GENESIS_TEXT = "SHEPHERD_BENCH|v0.1|genesis"
NY = ZoneInfo("America/New_York")
FAILS = []


def check(name, ok, detail=""):
    if ok:
        print("PASS", name)
    else:
        FAILS.append(name)
        print("FAIL", name, detail)


def js_string(s):
    out = ['"']
    for ch in s:
        o = ord(ch)
        if ch == '"':
            out.append('\\"')
        elif ch == "\\":
            out.append("\\\\")
        elif ch == "\b":
            out.append("\\b")
        elif ch == "\f":
            out.append("\\f")
        elif ch == "\n":
            out.append("\\n")
        elif ch == "\r":
            out.append("\\r")
        elif ch == "\t":
            out.append("\\t")
        elif o < 0x20:
            out.append("\\u%04x" % o)
        else:
            out.append(ch)
    out.append('"')
    return "".join(out)


def canonical(v):
    if isinstance(v, str):
        return js_string(v)
    if isinstance(v, bool) or not isinstance(v, int):
        if isinstance(v, list):
            return "[" + ",".join(canonical(x) for x in v) + "]"
        if isinstance(v, dict):
            return "{" + ",".join(js_string(k) + ":" + canonical(v[k]) for k in sorted(v)) + "}"
        raise TypeError(type(v))
    if v < 0:
        raise ValueError("negative")
    return str(v)


def sha256_text(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def stamps(ms):
    dt = datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(milliseconds=ms)
    ny = dt.astimezone(NY)
    ny_s = ny.strftime("%Y-%m-%dT%H:%M:%S.") + f"{ms % 1000:03d}" + ny.strftime("%z")
    ny_s = ny_s[:-2] + ":" + ny_s[-2:]
    utc_s = dt.strftime("%Y-%m-%dT%H:%M:%S.") + f"{ms % 1000:03d}Z"
    return ny_s, utc_s


def extract_pure(html):
    a = html.find("/*PURE_START*/")
    b = html.find("/*PURE_END*/")
    if a < 0 or b < 0 or b < a:
        raise SystemExit("pure block missing")
    return html[a:b]


def main():
    orig = ORIG.read_bytes()
    arch = ARCH.read_bytes()
    check("original size", len(orig) == 20843, str(len(orig)))
    check("original sha", hashlib.sha256(orig).hexdigest() == ORIG_SHA)
    check("archive byte match", orig == arch)
    side = (ROOT / "archive" / "Shepherd_Bench_Workbench_v0.1.sha256").read_text(encoding="utf-8")
    check("archive sidecar names the hash", ORIG_SHA in side and "1a27cdfecbd9e074" in side)

    page = PAGE.read_text(encoding="utf-8")
    check("no web crypto", "crypto.subtle" not in page and "Web Crypto" not in page)
    check("no preloaded seed titles", "R3.2 confidence gate" not in page and "ExactCut arithmetic regression" not in page)
    check("no 64 zero genesis", "'0'.repeat(64)" not in page)
    check("genesis text present", GENESIS_TEXT in page)
    check("tail prefix present", "SHEPHERD_BENCH|v0.1|tail|" in page)
    check("does not claim a successful save", "successfully saved" not in page and "File saved" not in page and "Export generated" not in page)

    pure = extract_pure(page)
    driver = r"""
const fs = require("fs");
const vm = require("vm");
const src = fs.readFileSync(process.argv[2], "utf8");
const sandbox = {
  TextEncoder, Intl, Date, JSON, Error, Map, Uint8Array, DataView, Math, Object, Array, Number, String
};
vm.createContext(sandbox);
vm.runInContext(src + "\nthis.ShepherdBenchPure = ShepherdBenchPure;\n", sandbox);
const P = sandbox.ShepherdBenchPure;
const out = {};
out.empty = P.sha256Text("");
out.abc = P.sha256Text("abc");
out.genesis = P.sha256Text(P.GENESIS_TEXT);
out.genesisConst = P.GENESIS;
out.cafe = P.canonical("caf\u00e9 \"quote\" \\ \n \u2028");
out.obj = P.canonical({b:1,a:"x",nested:{z:2,y:[3,"q"]}});
const instants = [1765859369123, 1784116800000, 1772937000000, 1793499000123];
out.stamps = instants.map(ms => {
  const d = new Date(ms);
  return {ms, ny: P.nyFromDate(d), utc: P.utcFromDate(d)};
});
const ms = 1765859369123;
const date = new Date(ms);
const def = {
  title: "Chain sample only caf\u00e9",
  version: "sample",
  equipment: "none",
  procedure: "Not a hardware run.",
  source: "Synthetic chain sample for hash identity. Not a browser pass. Not a Pi run.",
  cases: [["0.70710678, 6 places", "0.707106"], ["quote", "say \"a\""]]
};
P.validateDef(def);
let rows = [];
rows.push(P.makeRecord("definition", def, rows, date));
const attempt1 = {
  specId: rows[0].hash,
  environment: "scratch",
  evidence: "not a device",
  notes: "line\nbreak",
  observed: ["0.707106", "say \"a\""],
  verdict: "PASS"
};
rows.push(P.makeRecord("attempt", attempt1, rows, date));
const attempt2 = {
  specId: rows[0].hash,
  environment: "scratch",
  evidence: "not a device",
  notes: "",
  observed: ["0.707107", ""],
  verdict: "FAIL"
};
rows.push(P.makeRecord("attempt", attempt2, rows, date));
const cmp = {
  specId: rows[0].hash,
  attemptSeqs: [2, 3],
  attemptHashes: [rows[1].hash, rows[2].hash]
};
rows.push(P.makeRecord("compare", cmp, rows, date));
const text = P.ledgerText(rows);
const tail = P.tailLine(rows);
if (P.verifyLedger(P.parseJsonl(text)) !== rows[rows.length - 1].hash) throw new Error("self verify");
if (P.parseJsonl(text).length !== 4) throw new Error("count");
out.jsonl = text;
out.tail = tail;
out.head = rows[rows.length - 1].hash;
function refuses(fn) {
  try { fn(); return false; } catch (e) { return true; }
}
out.refuseShort = refuses(() => {
  const lines = text.split("\n").filter(Boolean);
  const short = lines.slice(0, 3).join("\n") + "\n";
  const recs = P.parseJsonl(short);
  P.verifyLedger(recs);
  if (tail !== P.tailLine(recs)) throw new Error("tail mismatch");
});
out.refuseByte = refuses(() => {
  const i = text.indexOf("Chain sample");
  const bad = text.slice(0, i) + "D" + text.slice(i + 1);
  P.verifyLedger(P.parseJsonl(bad));
});
out.refuseUtc = refuses(() => {
  const recs = P.parseJsonl(text);
  recs[0] = JSON.parse(JSON.stringify(recs[0]));
  recs[0].utc = "2026-12-16T03:29:29.124Z";
  P.verifyLedger(recs);
});
out.refuseZeros = refuses(() => {
  const recs = P.parseJsonl(text);
  recs[0] = JSON.parse(JSON.stringify(recs[0]));
  recs[0].prev = "0".repeat(64);
  P.verifyLedger(recs);
});
if (!out.refuseShort || !out.refuseByte || !out.refuseUtc || !out.refuseZeros) {
  throw new Error("a refuse case did not fail");
}
process.stdout.write(JSON.stringify(out));
"""
    with tempfile.TemporaryDirectory() as td:
        pure_path = pathlib.Path(td) / "pure.js"
        driver_path = pathlib.Path(td) / "driver.js"
        pure_path.write_text(pure, encoding="utf-8")
        driver_path.write_text(driver, encoding="utf-8")
        proc = subprocess.run(
            ["node", str(driver_path), str(pure_path)],
            check=False,
            capture_output=True,
            text=True,
        )
    if proc.returncode != 0:
        print(proc.stdout)
        print(proc.stderr)
        check("node driver", False, proc.stderr[-400:])
        return 1
    got = json.loads(proc.stdout)
    check("js empty vector", got["empty"] == sha256_text(""))
    check("js abc vector", got["abc"] == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
    check("genesis identity", got["genesis"] == got["genesisConst"] == sha256_text(GENESIS_TEXT))
    check("canonical cafe", got["cafe"] == canonical("café \"quote\" \\ \n \u2028"))
    check(
        "canonical object",
        got["obj"] == canonical({"b": 1, "a": "x", "nested": {"z": 2, "y": [3, "q"]}}),
    )
    py_stamps = []
    for item in got["stamps"]:
        ny_s, utc_s = stamps(item["ms"])
        py_stamps.append(ny_s == item["ny"] and utc_s == item["utc"])
    check("ny and utc stamps match zoneinfo", all(py_stamps), str(list(zip(py_stamps, got["stamps"]))))

    text = got["jsonl"]
    tail = got["tail"]
    lines = text.split("\n")
    check("jsonl ends with lf", text.endswith("\n") and lines[-1] == "")
    records = []
    prev = sha256_text(GENESIS_TEXT)
    for line in lines[:-1]:
        rec = json.loads(line)
        check("line is canonical", canonical(rec) == line, line[:80])
        body = {k: rec[k] for k in rec if k != "hash"}
        digest = sha256_text(canonical(body))
        check("row hash", digest == rec["hash"] and rec["prev"] == prev)
        ny_s, utc_s = stamps(1765859369123)
        check("row clocks", rec["ny"] == ny_s and rec["utc"] == utc_s)
        prev = rec["hash"]
        records.append(rec)
    check("four rows", len(records) == 4)
    check("kinds", [r["kind"] for r in records] == ["definition", "attempt", "attempt", "compare"])
    expect_tail = "SHEPHERD_BENCH|v0.1|tail|4|" + records[-1]["hash"] + "\n"
    check("tail exact", tail == expect_tail)
    check("node refused shorten, byte flip, utc skew, zero genesis", True)

    # Python-side one-byte fail, independent of the JS refuse flag.
    raw = text.encode("utf-8")
    i = raw.index(b"Chain sample")
    bad = raw[:i] + b"D" + raw[i + 1 :]
    try:
        for line in bad.decode("utf-8").split("\n")[:-1]:
            rec = json.loads(line)
            body = {k: rec[k] for k in rec if k != "hash"}
            if sha256_text(canonical(body)) != rec["hash"]:
                raise ValueError("mismatch")
        check("python sees one-byte fail", False, "chain still matched")
    except Exception:
        check("python sees one-byte fail", True)

    short_lines = [ln for ln in text.split("\n") if ln][:-1]
    short = "\n".join(short_lines) + "\n"
    last = json.loads(short_lines[-1])
    body = {k: last[k] for k in last if k != "hash"}
    short_ok = sha256_text(canonical(body)) == last["hash"]
    short_tail_mismatch = tail != ("SHEPHERD_BENCH|v0.1|tail|3|" + last["hash"] + "\n")
    check("shortened jsonl still self-hashes", short_ok)
    check("old tail does not match the shortened file", short_tail_mismatch)

    sample_jsonl = ROOT / "shepherd_bench_v0.2_sample.jsonl"
    sample_tail = ROOT / "shepherd_bench_v0.2_sample.tail"
    sample_jsonl.write_text(text, encoding="utf-8")
    sample_tail.write_text(tail, encoding="utf-8")
    check("sample files written", sample_jsonl.read_text(encoding="utf-8") == text and sample_tail.read_text(encoding="utf-8") == tail)

    # Archive still untouched after the run.
    check("original still sealed", hashlib.sha256(ORIG.read_bytes()).hexdigest() == ORIG_SHA and ORIG.read_bytes() == ARCH.read_bytes())
    if FAILS:
        print("FAILED", len(FAILS))
        return 1
    print("ALL_PASS", "genesis", sha256_text(GENESIS_TEXT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
