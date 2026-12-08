#!/usr/bin/env python3
"""Thin edge watcher. Polls edge-inbox, runs new .py files, posts six-pillar result to edge-results.
Do No Harm gate before run. Fail-closed. No token in results."""
import os,sys,json,time,subprocess,urllib.request,hashlib
INBOX="445104316282"
RESULTS="445101143424"
SEEN=os.path.expanduser("~/.local/share/box/edge-seen.json")
REFUSE_PATTERNS=[b"os.system",b"subprocess",b"sudo",b"rm -rf",b"BOX_ACCESS_TOKEN",b"print(open",b"eval(",b"exec("]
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
def harm_check(path):
    data=open(path,"rb").read()
    for p in REFUSE_PATTERNS:
        if p in data: return p.decode()
    return None
def six_pillar(name,status,detail,host):
    tstamp=time.strftime("%Y-%m-%dT%H:%M:%S%z")
    row={"content":"edge-watcher","context":host,"data":status,"time":tstamp,"semantics":name+":"+detail,"validation":"fail-closed" if status!="PASS" else "pass"}
    row["cell_hash"]=hashlib.sha256(json.dumps(row,sort_keys=True).encode()).hexdigest()
    return json.dumps(row,sort_keys=True).encode()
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
    host=os.uname().nodename
    seen=set()
    if os.path.isfile(SEEN):
        try: seen=set(json.load(open(SEEN)))
        except: pass
    items=list_folder(INBOX,tok)
    new=[e for e in items if e["id"] not in seen and e["name"].endswith(".py")]
    for e in new:
        path="/tmp/edge-"+e["id"]+".py"
        download(e["id"],tok,path)
        bad=harm_check(path)
        if bad:
            pillar=six_pillar(e["name"],"REFUSE","harm-pattern:"+bad,host)
            upload_result(e["name"]+".result.txt",pillar,tok)
            seen.add(e["id"])
            print("refused",e["name"],bad)
            continue
        r=subprocess.run([sys.executable,path],capture_output=True,text=True,timeout=30)
        out=(r.stdout or "")+(r.stderr or "")
        status="PASS" if r.returncode==0 else "REFUSE"
        pillar=six_pillar(e["name"],status,"rc="+str(r.returncode)+" out="+out[:180],host)
        upload_result(e["name"]+".result.txt",pillar,tok)
        seen.add(e["id"])
        print("processed",e["name"],status)
    os.makedirs(os.path.dirname(SEEN),exist_ok=True)
    json.dump(list(seen),open(SEEN,"w"))
    return 0
if __name__=="__main__": sys.exit(main() or 0)
