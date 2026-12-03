#!/usr/bin/env python3
"""
https_post.py
Stdlib HTTPS POST. JSON or plain text body. Returns response string.
No sudo. No external packages. String path only. No float64.
"""
import urllib.request
import ssl
import json

def https_post(url: str, body: str, content_type: str = "application/json",
               timeout: int = 20, extra_headers: dict = None) -> str:
    ctx = ssl.create_default_context()
    data = body.encode("utf-8")
    headers = {
        "User-Agent": "Pi5-Brain/1.0 (shepherd)",
        "Content-Type": content_type,
        "Content-Length": str(len(data))
    }
    if extra_headers:
        headers.update(extra_headers)
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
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
    if len(sys.argv) < 3:
        print("USAGE: https_post.py <url> <json-or-text-body>")
        raise SystemExit(1)
    print(https_post(sys.argv[1], sys.argv[2]))
