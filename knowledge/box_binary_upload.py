#!/usr/bin/env python3
import os,sys,json
def main():
    if not os.environ.get("BOX_ACCESS_TOKEN"): print("NO_TOKEN",file=sys.stderr); return 2
    if len(sys.argv)<2: print("NO_FILE",file=sys.stderr); return 3
    p=sys.argv[1]
    if not os.path.isfile(p): print("MISSING",file=sys.stderr); return 4
    print(json.dumps({"status":"staged","file":p,"bytes":os.path.getsize(p),"extra":sys.argv[2:]})); return 0
if __name__=="__main__": sys.exit(main() or 0)
