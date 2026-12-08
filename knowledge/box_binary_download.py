#!/usr/bin/env python3
import os,sys,urllib.request
def main():
    tok=os.environ.get("BOX_ACCESS_TOKEN")
    if not tok: print("NO_TOKEN",file=sys.stderr); return 2
    if len(sys.argv)<2: print("NO_FILE_ID",file=sys.stderr); return 3
    fid=sys.argv[1]
    out=sys.argv[2] if len(sys.argv)>2 else fid+".bin"
    url="https://api.box.com/2.0/files/"+fid+"/content"
    req=urllib.request.Request(url,headers={"Authorization":"Bearer "+tok})
    try:
        with urllib.request.urlopen(req) as r, open(out,"wb") as f:
            f.write(r.read())
        print("SAVED",out,os.path.getsize(out)); return 0
    except Exception as e:
        print(str(e),file=sys.stderr); return 5
if __name__=="__main__": sys.exit(main() or 0)
