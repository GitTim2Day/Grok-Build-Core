#!/usr/bin/env python3
"""Thin edge watcher. Polls edge-inbox, runs new .py files, posts result to edge-results.
Uses existing box_token_bridge for auth. Fail-closed. No token in results."""
import os,sys,json,time,subprocess,urllib.request
INBOX="445104316282"
RESULTS="445101143424"
SEEN=os.path.expanduser("~/.local/share/box/edge-seen.json")
def token():
    p=os.path.expanduser("~/.config/box/access_token")
    if not os.path.isfile(p): return None
    return open(p).read().strip()
def list_folder(fid,tok):
    req=urllib.request.Request("https://api.box.com/2.0/folders/"+fid+"/items?limit=100",
        headers={"Authorization":"Bearer "+tok})
    with urllib.request.urlopen(req) as r: return json.load(r).get("entries",[])
def download(fid,tok,path):
    req=urllib.request.Request("https://api.box.com/2.0/files/"+fid+"/content",
        headers={"Authorization":"Bearer "+tok})
    with urllib.request.urlopen(req) as r, open(path,"wb") as f: f.write(r.read())
def upload_result(name,content,tok):
    boundary="----EdgeResult"+os.urandom(6).hex()
    attrs=json.dumps({"name":name,"parent":{"id":RESULTS}}).encode()
    body=(b"--"+boundary.encode()+b"\r\nContent-Disposition: form-data; name=\"attributes\"\r\n\r\n"+attrs+b"\r\n"
          b"--"+boundary.encode()+b"\r\nContent-Disposition: form-data; name=\"file\"; filename=\""+name.encode()+b"\"\r\n\r\n"+content+b"\r\n"
          b"--"+boundary.encode()+b"--\r\n")
    req=urllib.request.Request("https://upload.box.com/api/2.0/files/content",data=body,
        headers={"Authorization":"Bearer "+tok,"Content-Type":"multipart/form-data; boundary="+boundary})
    with urllib.request.urlopen(req) as r: return r.read()
def main():
    tok=token()
    if not tok: print("NO_TOKEN",file=sys.stderr); return 2
    seen=set()
    if os.path.isfile(SEEN):
        try: seen=set(json.load(open(SEEN)))
        except: pass
    items=list_folder(INBOX,tok)
    new=[e for e in items if e["id"] not in seen and e["name"].endswith(".py")]
    for e in new:
        path="/tmp/edge-"+e["id"]+".py"
        download(e["id"],tok,path)
        r=subprocess.run([sys.executable,path],capture_output=True,text=True,timeout=30)
        out=(r.stdout or "")+(r.stderr or "")
        upload_result(e["name"]+".result.txt",out.encode(),tok)
        seen.add(e["id"])
        print("processed",e["name"])
    os.makedirs(os.path.dirname(SEEN),exist_ok=True)
    json.dump(list(seen),open(SEEN,"w"))
    return 0
if __name__=="__main__": sys.exit(main() or 0)
