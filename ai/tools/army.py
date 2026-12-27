#!/usr/bin/env python3
"""Soldiers after an hour and buildings on the way, by side, tribe and minute, from the files of match.sh and plan.sh.  army.py <file…>"""
import collections, re, sys
A = re.compile(r"\s*(\d+) min (\S+?):\d(?:~\S+)? (\w+) army: living (\d+)/(\d+)/(\d+)")
B = re.compile(r"\s*(\d+) min (\S+?):\d(?:~\S+)? (\w+): \[.*?\] (.*?) \| (.*)")
KIN = {"cutters": 1, "foresters": 2, "sawmills": 3, "stone c.": 4, "bakeries": 10, "farms": 11, "iron m.": 15, "gold m.": 16, "coal m.": 17, "gold sm.": 19, "iron sm.": 20, "toolsm.": 21, "weapons.": 22, "barracks": 24, "home m": 41, "home L": 42, "towers": 46}
army, n, town = collections.defaultdict(list), collections.Counter(), collections.defaultdict(collections.Counter)
for f in sys.argv[1:]:
    for l in open(f, errors="replace"):
        if m := A.match(l):
            army[m[2].split("/")[-1], m[3], int(m[1])].append([int(m[4]), int(m[5]), int(m[6])])
        elif m := B.match(l):
            k = (m[2].split("/")[-1], m[3], int(m[1])); n[k] += 1
            for x in m[4].split():
                a, b = x.split(":"); town[k][int(a)] += int(b)
sides = sorted({k[:2] for k in army})
for s in sides:
    a = army.get((*s, 60)) or []
    if not a: continue
    t = [sum(x) for x in a]
    print(f"{s[0]:22} {s[1]:8} n={len(a)}  soldiers at 60: {sum(t)/len(t):6.1f} ({min(t)}-{max(t)})  L1/L2/L3 " + "/".join(f"{sum(x[i] for x in a)/len(a):.0f}" for i in range(3)))
for s in sides:
    print(s[0], s[1]); 
    for minute in (10, 20, 30, 45, 60):
        k = (*s, minute)
        if n[k]: print(f"  {minute:3}", " ".join(f"{name} {town[k][i]/n[k]:.1f}" for name, i in KIN.items()))
