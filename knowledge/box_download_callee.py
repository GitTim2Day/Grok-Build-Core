#!/usr/bin/env python3
"""box_download_callee.py — Box download callee for bridge B.
Resolves token (env first, then three mode-600 local paths), GETs
/files/{id}/content, follows the 302 to the temp download URL,
writes bytes locally, fail-closes on every missing piece.
Emits one six-pillar bloom cell per run. Token never stored.
"""
import json, hashlib, os, stat, sys, time, urllib.request, urllib.error

TOKEN_PATHS = [
    os.path.expanduser("~/.config/box/access_token"),
    os.path.expanduser("~/.box/access_token"),
    os.path.expanduser("~/.local/share/box/access_token"),
]

def mask(tok):
    return str(len(tok)) + "****" if tok else "none"

def resolve_token():
    t = os.environ.get("BOX_ACCESS_TOKEN")
    if t:
        return t, "env"
    for p in TOKEN_PATHS:
        try:
            st = os.lstat(p)
            if stat.S_ISLNK(st.st_mode):
                continue
            if st.st_mode & 0o007:
                continue
            with open(p) as f:
                t = f.read().strip()
            if t:
                return t, p
        except Exception:
            continue
    return None, None

def bloom_cell(content, context, data, semantics, validation, prev_hash=""):
    payload = {"content": content, "context": context, "data": data,
               "time": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
               "semantics": semantics, "validation": validation,
               "prev_hash": prev_hash}
    canon = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    h = hashlib.sha256(canon.encode()).hexdigest()
    return h, canon

def download(file_id, dest_path):
    tok, src = resolve_token()
    if not tok:
        h, c = bloom_cell("box_download_callee", "no-token", "REFUSE",
                          "token unresolved", "fail-closed")
        return {"rc": 2, "direction": -1, "hash": h, "cell": c, "msg": "no token"}
    if not file_id:
        h, c = bloom_cell("box_download_callee", src, "REFUSE",
                          "missing file id", "fail-closed", )
        return {"rc": 3, "direction": -1, "hash": h, "cell": c, "msg": "no file id"}
    url = "https://api.box.com/2.0/files/%s/content" % file_id
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + tok})
    try:
        resp = urllib.request.urlopen(req, timeout=30)
        final_url = resp.geturl()
        body = resp.read()
        if len(body) == 0:
            h, c = bloom_cell("box_download_callee", src, "REFUSE",
                              "empty body", "fail-closed")
            return {"rc": 5, "direction": -1, "hash": h, "cell": c, "msg": "empty"}
        with open(dest_path, "wb") as f:
            f.write(body)
        h, c = bloom_cell("box_download_callee", src, "PASS",
                          "downloaded %d bytes to %s" % (len(body), dest_path),
                          "pass")
        return {"rc": 0, "direction": 1, "hash": h, "cell": c,
                "msg": "ok %d bytes" % len(body), "file_id": file_id}
    except urllib.error.HTTPError as e:
        h, c = bloom_cell("box_download_callee", src, "REFUSE",
                          "http %s" % e.code, "fail-closed")
        return {"rc": 4, "direction": -1, "hash": h, "cell": c,
                "msg": "http %s" % e.code}
    except Exception as e:
        h, c = bloom_cell("box_download_callee", src, "REFUSE",
                          "network error", "fail-closed")
        return {"rc": 6, "direction": -1, "hash": h, "cell": c, "msg": str(e)[:80]}

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("usage: box_download_callee.py <file_id> <dest_path>")
        sys.exit(1)
    r = download(sys.argv[1], sys.argv[2])
    print(json.dumps(r))
    sys.exit(0 if r["rc"] == 0 else 1)
