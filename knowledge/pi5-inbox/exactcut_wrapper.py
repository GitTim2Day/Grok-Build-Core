#!/usr/bin/env python3
"""Thin wrapper so the watcher can exercise the ExactCut leaf.
Calls the sealed contract: 0.70710678 places=6."""
import subprocess,sys,os
def main():
    leaf=os.path.join(os.path.dirname(os.path.abspath(__file__)),"exactcut_leaf.py")
    if not os.path.isfile(leaf):
        leaf="/tmp/exactcut_leaf.py"
    r=subprocess.run([sys.executable,leaf,"0.70710678","6"],capture_output=True,text=True)
    print(r.stdout.strip())
    return r.returncode
if __name__=="__main__": sys.exit(main() or 0)
