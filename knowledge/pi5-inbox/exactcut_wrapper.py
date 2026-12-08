#!/usr/bin/env python3
"""Thin wrapper so the watcher can exercise the ExactCut leaf.
Calls the sealed contract: 0.70710678 places=6. No subprocess."""
def exact_cut(s, places):
    if not s: return ""
    sign=""
    if s[0] in "+-":
        sign=s[0]; s=s[1:]
    if "." not in s:
        return sign+s
    whole,frac=s.split(".",1)
    frac=frac[:places]
    return sign+whole+"."+frac
def main():
    print(exact_cut("0.70710678",6))
    return 0
if __name__=="__main__": sys.exit(main() or 0)
