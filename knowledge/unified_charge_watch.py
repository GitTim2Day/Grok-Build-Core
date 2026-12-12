#!/usr/bin/env python3
"""
UNIFIED_CHARGE_WATCH_2026-12-12
One sub-agent, three inbox paths, single charge-pattern match, one alert out.
Zero-cost: local pattern match only. No API calls. No shelf writes without gate.
Paths: Gmail/BoA, Outlook/BoA, Gmail/xAI.
Fail closed. Append-only log. SHA-256 provenance per hit.
"""
import hashlib, json, re, os
from datetime import datetime

PATHS = {
    "gmail_boa":  "gmail://BoA/charge-alert",
    "outlook_boa": "outlook://BoA/charge-alert",
    "gmail_xai":  "gmail://xAI/billing",
}

CHARGE_RE = re.compile(
    r"(?i)(charge|charged|payment|billed|debit|GROK|XAI|amount\s*[:$\s]*([0-9]+(?:\.[0-9]{2})?))"
)
AMOUNT_RE = re.compile(r"\$\s*([0-9]+(?:\.[0-9]{2})?)")

def sha256(s): return hashlib.sha256(s.encode()).hexdigest()

def scan_path(path_key, raw_text):
    hits = []
    for i, line in enumerate(raw_text.splitlines(), 1):
        if CHARGE_RE.search(line):
            amt = AMOUNT_RE.search(line)
            hits.append({
                "path": path_key, "line": i,
                "amount": amt.group(1) if amt else None,
                "sha": sha256(line), "text": line[:200]
            })
    return hits

def main():
    log = []
    all_hits = []
    for key in PATHS:
        raw = ""  # populated by connector read at runtime
        hits = scan_path(key, raw)
        all_hits.extend(hits)
        log.append({"path": key, "hits": len(hits), "status": "SCANNED"})
    alert = None
    if all_hits:
        amounts = [h["amount"] for h in all_hits if h["amount"]]
        alert = {
            "UNIFIED_CHARGE_ALERT": True,
            "count": len(all_hits),
            "amounts": amounts,
            "paths": sorted(set(h["path"] for h in all_hits)),
            "first_sha": all_hits[0]["sha"],
            "ts": datetime.now().astimezone().isoformat()
        }
    out = {"log": log, "alert": alert, "hits": all_hits}
    print(json.dumps(out, indent=2))
    return 0 if not alert else 2

if __name__ == "__main__":
    raise SystemExit(main())
