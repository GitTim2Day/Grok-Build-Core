#!/usr/bin/env python3
"""
https_get.py
Stdlib HTTPS GET. Returns body as string or ERROR string.
No sudo. No external packages. String path only. No float64.
"""
import urllib.request
import ssl

def https_get(url: str, timeout: int = 15) -> str:
    ctx = ssl.create_default_context()
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Pi5-Brain/1.0 (shepherd)"}
    )
    try:
        with urllib.request.urlopen(req, context=ctx, timeout=timeout) as resp:
            raw = resp.read()
            try:
                return raw.decode("utf-8")
            except UnicodeDecodeError:
                return raw.decode("latin-1", errors="replace")
    except Exception as e:
        return f"ERROR {type(e).__name__}: {e}"

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("USAGE: https_get.py <url>")
        raise SystemExit(1)
    print(https_get(sys.argv[1]))
