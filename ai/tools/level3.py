#!/usr/bin/env python3
"""Soldiers of level 3 (all) of each town at chosen minutes, average first, with the levers of each plan.  level3.py <minutes, 60,90> <file…>"""
import collections, re, sys
A = re.compile(r"\s*(\d+) min (\S+?):\d(~\S+)? (\w+) army: living (\d+)/(\d+)/(\d+)")
mins = [int(x) for x in sys.argv[1].split(",")]
d = collections.defaultdict(list)
for f in sys.argv[2:]:
    for l in open(f, errors="replace"):
        if m := A.match(l): d[m[2].split("/")[-1] + (m[3] or ''), m[4], int(m[1])].append((int(m[7]), int(m[5]) + int(m[6]) + int(m[7])))
for side, tribe in sorted({k[:2] for k in d}):
    out = []
    for t in mins:
        v = sorted(d.get((side, tribe, t), []), reverse=True)
        if v: out.append(f"{t}: {sum(a for a, _ in v)/len(v):.0f} ({sum(b for _, b in v)/len(v):.0f}) n={len(v)} [" + " ".join(f"{a}({b})" for a, b in v) + "]")
    print(f"{side:26}{tribe:9}", " | ".join(out))
