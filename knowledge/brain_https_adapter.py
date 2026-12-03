#!/usr/bin/env python3
"""
brain_https_adapter.py
Brain-facing wrapper. Returns one string the BASIC side can PRINT or store.
GOSUB-callable via subprocess or direct import.
No sudo. No external packages. String path only. No float64.
"""
from https_get import https_get
from https_post import https_post

def brain_get(url: str) -> str:
    return https_get(url)

def brain_post(url: str, json_body: str) -> str:
    return https_post(url, json_body)

if __name__ == "__main__":
    # Quick self-test (no network required for import)
    print("ADAPTER READY")
    print("brain_get('https://example.com') returns string")
    print("brain_post(url, json_string) returns string")
