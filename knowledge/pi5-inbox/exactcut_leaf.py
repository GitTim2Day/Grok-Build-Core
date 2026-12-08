#!/usr/bin/env python3
"""ExactCut leaf. Digit-by-digit left-to-right truncate toward zero.
No float64. Permanent value is the truncated string."""
import sys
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
    if len(sys.argv)<3:
        print("usage: exactcut_leaf.py NUMBER PLACES",file=sys.stderr); return 2
    num=sys.argv[1]; places=int(sys.argv[2])
    print(exact_cut(num,places))
    return 0
if __name__=="__main__": sys.exit(main() or 0)
