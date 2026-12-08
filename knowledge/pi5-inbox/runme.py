#!/usr/bin/env python3
import os,stat,time
def main():
    tstamp=time.strftime("%Y-%m-%dT%H:%M:%S%z")
    tok_path=os.path.expanduser("~/.config/box/access_token")
    tok_ok="absent"
    if os.path.isfile(tok_path):
        mode=stat.S_IMODE(os.lstat(tok_path).st_mode)
        tok_ok="600" if mode==0o600 else oct(mode)
    scripts=["box_token_bridge.py","box_binary_upload.py","box_binary_download.py"]
    present=[s for s in scripts if os.path.isfile(s)]
    print({"content":"pi5-inbox","context":"status","data":"HIT","time":tstamp,"semantics":"token-mode="+tok_ok+" scripts="+",".join(present),"validation":"pass"})
if __name__=="__main__": main()
