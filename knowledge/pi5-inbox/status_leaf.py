#!/usr/bin/env python3
import os,stat,socket,time
def main():
    tstamp=time.strftime("%Y-%m-%dT%H:%M:%S%z")
    tok=os.path.expanduser("~/.config/box/access_token")
    mode="absent"
    if os.path.isfile(tok):
        m=stat.S_IMODE(os.lstat(tok).st_mode)
        mode="600" if m==0o600 else oct(m)
    host=socket.gethostname()
    print({"content":"edge-status","context":host,"data":"HIT","time":tstamp,"semantics":"token-mode="+mode,"validation":"pass"})
if __name__=="__main__": main()
