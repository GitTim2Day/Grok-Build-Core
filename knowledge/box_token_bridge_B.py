#!/usr/bin/env python3
import os,sys,json,stat,subprocess,time,hashlib
CHAIN=os.path.join(os.path.dirname(os.path.abspath(__file__)),"bloom_B.jsonl")
def mask(t): return str(len(t))+"****"
def redact(t,tok):
    if not t or not tok: return t or ""
    return t.replace(tok,"[REDACTED]").replace(mask(tok),"[REDACTED]")
def append(prev,rc_mag,direction,src,detail,masked):
    payload=json.dumps({"prev":prev,"rc_mag":rc_mag,"direction":direction,"src":src,"detail":detail,"masked":masked},sort_keys=True,separators=(",",":"))
    ch=hashlib.sha256(payload.encode()).hexdigest()
    with open(CHAIN,"a") as f: f.write(json.dumps({"prev":prev,"rc_mag":rc_mag,"direction":direction,"src":src,"detail":detail,"masked":masked,"cell_hash":ch})+chr(10))
    return ch
def refuse(p):
    try: st=os.lstat(os.path.expanduser(p))
    except FileNotFoundError: return "missing"
    if stat.S_ISLNK(st.st_mode): return "symlink"
    if st.st_mode&(stat.S_IWGRP|stat.S_IROTH|stat.S_IWOTH|stat.S_IRGRP): return "perms"
    return None
def resolve():
    t=os.environ.get("BOX_ACCESS_TOKEN")
    if t: return t,"env"
    for p in ("~/.config/box/access_token","~/.box/access_token","~/.local/share/box/access_token"):
        w=refuse(p)
        if w=="missing": continue
        if w: return None,w
        t=open(os.path.expanduser(p)).read().strip()
        if t: return t,p
    return None,"no-token"
def main():
    if len(sys.argv)<2: return 2,-1
    tok,src=resolve()
    if tok is None: return 3,-1
    cal=sys.argv[1]; farg=sys.argv[2] if len(sys.argv)>2 else None
    if not os.path.isfile(cal): return 4,-1
    args=[a for a in ([farg] if farg else []) if a!=tok]
    env=os.environ.copy(); env["BOX_ACCESS_TOKEN"]=tok
    try: r=subprocess.run([sys.executable,cal]+args,env=env,capture_output=True,text=True,timeout=5)
    except subprocess.TimeoutExpired: return 5,-1
    out=(r.stdout or "")+(r.stderr or "")
    if tok in out or mask(tok) in out: return 6,-1
    prev="0"*64
    if os.path.isfile(CHAIN):
        for line in open(CHAIN):
            if line.strip(): prev=json.loads(line)["cell_hash"]
    if r.returncode!=0:
        append(prev,r.returncode,-1,src,redact(r.stderr or "",tok)[:120],mask(tok)); return 7,-1
    append(prev,0,1,src,"exit-zero",mask(tok)); return 0,1
if __name__=="__main__":
    rc,d=main(); sys.exit(rc)
