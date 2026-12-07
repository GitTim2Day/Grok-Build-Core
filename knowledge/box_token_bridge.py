#!/usr/bin/env python3
import os,sys,json,stat,subprocess,time
def mask(t): return str(len(t))+"****"
def redact(text,tok):
    if not text or not tok: return text or ""
    out=text.replace(tok,"[REDACTED]")
    m=mask(tok)
    if m in out: out=out.replace(m,"[REDACTED]")
    return out
def pillar(src,status,detail="",masked=""):
    row={"content":"box_token_bridge","context":src,"data":status,"time":time.strftime("%Y-%m-%dT%H:%M:%S%z"),"semantics":detail,"validation":"fail-closed" if status!="PASS" else "pass"}
    if masked: row["token_masked"]=masked
    return json.dumps(row,sort_keys=True)
def refuse(p):
    try: st=os.lstat(p)
    except FileNotFoundError: return "missing"
    if stat.S_ISLNK(st.st_mode): return "symlink-refused"
    if st.st_mode & (stat.S_IWGRP|stat.S_IROTH|stat.S_IWOTH|stat.S_IRGRP): return "perms-refused"
    if not (st.st_mode & stat.S_IRUSR): return "not-owner-readable"
    return None
def resolve():
    t=os.environ.get("BOX_ACCESS_TOKEN")
    if t: return t,"env"
    for p in ("~/.config/box/access_token","~/.box/access_token","~/.local/share/box/access_token"):
        p=os.path.expanduser(p); w=refuse(p)
        if w=="missing": continue
        if w: return None,w
        t=open(p).read().strip()
        if t: return t,p
    return None,"no-token"
def main():
    if len(sys.argv)<2:
        print(pillar("cli","REFUSE","no-callee"),file=sys.stderr); return 2
    tok,src=resolve()
    if tok is None:
        print(pillar(src,"REFUSE","token-unavailable"),file=sys.stderr); return 3
    cal=sys.argv[1]; farg=sys.argv[2] if len(sys.argv)>2 else None
    if not os.path.isfile(cal):
        print(pillar(src,"REFUSE","callee-missing"),file=sys.stderr); return 4
    args=[a for a in ([farg] if farg else []) if a!=tok]
    env=os.environ.copy(); env["BOX_ACCESS_TOKEN"]=tok
    try: r=subprocess.run([sys.executable,cal]+args,env=env,capture_output=True,text=True,timeout=5)
    except subprocess.TimeoutExpired:
        print(pillar(src,"REFUSE","timeout"),file=sys.stderr); return 5
    out=(r.stdout or "")+(r.stderr or "")
    if tok in out or mask(tok) in out:
        print(pillar(src,"REFUSE","token-leak-detected",mask(tok)),file=sys.stderr); return 6
    if r.returncode!=0:
        err=redact(r.stderr or "",tok)[:200]
        print(pillar(src,"REFUSE","child-nonzero rc="+str(r.returncode)+" err="+err,mask(tok)),file=sys.stderr); return 7
    print(pillar(src,"PASS","exit-zero",mask(tok))); return 0
if __name__=="__main__": sys.exit(main() or 0)
