#!/usr/bin/env python3
"""Real Box upload callee. Speaks Box API 2.0 upload endpoint.
Fail-closed: no token = exit 2, no file = exit 3, HTTP error = exit 4.
Never prints the token. Never fires without BOX_ACCESS_TOKEN in env.
"""
import os,sys,json,urllib.request,urllib.error

API="https://upload.box.com/api/2.0/files/content"

def main():
    tok=os.environ.get("BOX_ACCESS_TOKEN")
    if not tok:
        print("NO_TOKEN",file=sys.stderr); return 2
    if len(sys.argv)<2:
        print("NO_FILE",file=sys.stderr); return 3
    path=sys.argv[1]
    if not os.path.isfile(path):
        print("MISSING",file=sys.stderr); return 4
    parent=sys.argv[2] if len(sys.argv)>2 else "0"
    name=os.path.basename(path)
    boundary="----BoxBoundary"+str(int(time.time()))
    attrs=json.dumps({"name":name,"parent":{"id":parent}}).encode()
    with open(path,"rb") as f: data=f.read()
    parts=[]
    parts.append(b"--"+boundary.encode()+b"\r\nContent-Disposition: form-data; name=\"attributes\"\r\n\r\n"+attrs+b"\r\n")
    parts.append(b"--"+boundary.encode()+b"\r\nContent-Disposition: form-data; name=\"file\"; filename=\""+name.encode()+b"\"\r\nContent-Type: application/octet-stream\r\n\r\n"+data+b"\r\n")
    parts.append(b"--"+boundary.encode()+b"--\r\n")
    body=b"".join(parts)
    req=urllib.request.Request(API,data=body,method="POST")
    req.add_header("Authorization","Bearer "+tok)
    req.add_header("Content-Type","multipart/form-data; boundary="+boundary)
    try:
        with urllib.request.urlopen(req,timeout=30) as resp:
            out=json.loads(resp.read().decode())
            print(json.dumps({"status":"uploaded","file_id":out.get("entries",[{}])[0].get("id"),"name":name,"bytes":len(data)}))
            return 0
    except (urllib.error.HTTPError,urllib.error.URLError) as e:
        code=getattr(e,"code",0)
        print("HTTP_ERROR",code,file=sys.stderr); return 4
    except Exception as e:
        print("ERR",type(e).__name__,file=sys.stderr); return 5

if __name__=="__main__":
    import time
    sys.exit(main() or 0)
