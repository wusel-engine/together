#!/usr/bin/env python3
"""How many buildings of each kind the players have, by tribe and minute, from the files match.sh writes.

  towns.py <settings> <file…>     for example  towns.py - runs/*.txt     (-: those that play as they are)
"""
import collections, re, sys

KINDS = {"woodcutters": 1, "foresters": 2, "sawmills": 3, "stonecutters": 4, "waterworks": 5, "fishers": 6, "butchers": 8, "mills": 9, "bakeries": 10,
         "grain farms": 11, "ranches": 12, "stone mines": 14, "iron mines": 15, "gold mines": 16, "coal mines": 17, "gold smelters": 19, "iron smelters": 20,
         "toolsmiths": 21, "weaponsmiths": 22, "barracks": 24, "small towers": 46, "large towers": 47, "castles": 48}
LINE = re.compile(r"\s+(\d+) min own:\d(?:~(\S+))? (\w+): \[.*?\] (.*?) \| .*carriers (\d+)/(\d+)")

if len(sys.argv) < 3:
    sys.exit(__doc__)
sums, players = collections.defaultdict(collections.Counter), collections.Counter()
for name in sys.argv[2:]:
    for line in open(name, encoding="utf-8", errors="replace"):
        m = LINE.match(line)
        if not m or (m[2] or "-") != sys.argv[1] or int(m[1]) not in (15, 30, 45, 60):
            continue
        at = (m[3], int(m[1]))
        players[at] += 1
        for kind, n in (x.split(":") for x in m[4].split()):
            sums[at][int(kind)] += int(n)
        sums[at]["free"] += int(m[5])
        sums[at]["all"] += int(m[6])
if not players:
    sys.exit("no player with these settings in these files")
at = sorted(players)
print(f"{'':14}", *(f"{tribe[:4]:>4} {minute}" for tribe, minute in at))
print(f"{'players':14}", *(f"{players[a]:7}" for a in at))
for name, kind in [*KINDS.items(), ("carriers", "all"), ("free carriers", "free")]:
    print(f"{name:14}", *(f"{sums[a][kind] / players[a]:7.1f}" for a in at))
