#!/usr/bin/env python3
import os,sys,json,urllib.request
def main():
    tok=os.environ.get("BOX_ACCESS_TOKEN")
    if not tok: print("NO_TOKEN",file=sys.stderr); return 2
    if len(sys.argv)<2: print("NO_FILE",file=sys.stderr); return 3
    p=sys.argv[1]
    if not os.path.isfile(p): print("MISSING",file=sys.stderr); return 4
    boundary="----BoxFormBoundary"+os.urandom(8).hex()
    attrs=json.dumps({"name":os.path.basename(p),"parent":{"id":"0"}}).encode()
    with open(p,"rb") as f: data=f.read()
    body=(
        b"--"+boundary.encode()+b"\r\n"
        b'Content-Disposition: form-data; name="attributes"\r\n\r\n'+attrs+b"\r\n"
        b"--"+boundary.encode()+b"\r\n"
        b'Content-Disposition: form-data; name="file"; filename="'+os.path.basename(p).encode()+b'"\r\n'
        b"Content-Type: application/octet-stream\r\n\r\n"+data+b"\r\n"
        b"--"+boundary.encode()+b"--\r\n"
    )
    req=urllib.request.Request(
        "https://upload.box.com/api/2.0/files/content",
        data=body,
        headers={"Authorization":"Bearer "+tok,"Content-Type":"multipart/form-data; boundary="+boundary}
    )
    try:
        with urllib.request.urlopen(req) as r:
            print(r.read().decode()); return 0
    except Exception as e:
        print(str(e),file=sys.stderr); return 5
if __name__=="__main__": sys.exit(main() or 0)
