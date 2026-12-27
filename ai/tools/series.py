#!/usr/bin/env python3
"""Several settings measured at once. Every match has each of them switched on on one side and off on the other, by a table
in which every setting meets every other one equally often. So every match counts for all of them.

  series.py plan <file> <level> [first number]   prints 16 lines for match.sh (one line, one match)
  series.py read <file> <level> [folder]         what each setting does to the soldiers after 60 minutes

<file> has up to 7 lines `name settings`, for example

  gold     gold_soon=1,gold_mines=150
  pioneers apart=1,stone_first=1

Play the plan, for example two matches at a time:  series.py plan my.txt 3 | xargs -L1 -P2 ./match.sh
"""
import glob, os, re, sys

MAPS = {"A": "JSHPIIH0", "B": "JSHTH5H0", "D": "JSHHVBT0", "F": "JSH48370"}
ARMY = re.compile(r"\s*(\d+) min own:\d(?:~(\S+))? (\w+) army: living (\d+)/(\d+)/(\d+)")


def settings(file):
    lines = [l.split() for l in open(file, encoding="utf-8") if l.strip() and l[0] != "#"]
    if not 1 <= len(lines) <= 7:
        sys.exit("one to seven settings")
    return [(l[0], l[1]) for l in lines]


def signs(i, n):
    """Row i of the 8 by 8 table of signs, without its first column; the second eight are its mirror."""
    row = [-1 if bin(i % 8 & c).count("1") % 2 else 1 for c in range(1, 8)][:n]
    return [-x for x in row] if i // 8 % 2 else row


def side(what, row):
    return ",".join(s for (_, s), x in zip(what, row) if x > 0) or "-"


def plan(file, level, first):
    what, letters = settings(file), "ABDF"
    for i in range(first, first + 16):
        row, m = signs(i, len(what)), letters[(i + i // 4) % 4]
        a, b = side(what, row), side(what, [-x for x in row])
        print(f"s{level}-{m}-{i} {a} {b} {level} {MAPS[m]} 61 {1000 + i}")


def soldiers(file, minute="60"):
    """{settings: [(level 1, level 2, level 3) of each player]}"""
    found = {}
    for line in open(file, encoding="utf-8", errors="replace"):
        m = ARMY.match(line)
        if m and m[1] == minute:
            found.setdefault(m[2] or "-", []).append(tuple(int(m[k]) for k in (4, 5, 6)))
    return found


def solve(rows, values):
    """Least squares, and what is left over."""
    n, k = len(rows), len(rows[0])
    a = [[sum(r[i] * r[j] for r in rows) + (1e-9 if i == j else 0) for j in range(k)] + [float(i == j) for j in range(k)] for i in range(k)]
    for c in range(k):
        p = max(range(c, k), key=lambda r: abs(a[r][c]))
        a[c], a[p] = a[p], a[c]
        a[c] = [x / a[c][c] for x in a[c]]
        for r in range(k):
            if r != c:
                a[r] = [x - a[r][c] * y for x, y in zip(a[r], a[c])]
    inverse = [r[k:] for r in a]
    b = [sum(inverse[i][j] * sum(r[j] * v for r, v in zip(rows, values)) for j in range(k)) for i in range(k)]
    left = [v - sum(x * y for x, y in zip(r, b)) for r, v in zip(rows, values)]
    s = (sum(x * x for x in left) / max(1, n - k)) ** 0.5
    return [(b[i], s * inverse[i][i] ** 0.5) for i in range(k)]


def read(file, level, folder):
    what, rows, every, own = settings(file), [], [], []
    for f in sorted(glob.glob(f"{folder}/s{level}-*.txt")):
        row = signs(int(f[:-4].rsplit("-", 1)[1]), len(what))
        got = soldiers(f)
        a, b = got.get(side(what, row), []), got.get(side(what, [-x for x in row]), [])
        if len(a) < 4 or len(b) < 4:
            continue  # (not at its end yet)
        mean = lambda players, of: sum(map(of, players)) / len(players)
        rows.append(row)
        every.append(mean(a, sum) - mean(b, sum))
        own.append(mean(a, lambda p: p[level - 1]) - mean(b, lambda p: p[level - 1]))
    print(f"{len(rows)} matches")
    # (with hardly more matches than settings the uncertainty itself is a guess)
    if len(rows) < len(what) + 3:
        sys.exit(f"at least {len(what) + 3} are needed to say how certain it is")
    for (name, text), (d, e), (o, f) in zip(what, solve(rows, every), solve(rows, own)):
        sure = "clear" if abs(d) > 2 * e else "may be chance"
        print(f"{name:12} all {d:+6.1f} +-{e:4.1f}   level {level} {o:+6.1f} +-{f:4.1f}   {sure:14} {text}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "plan":
        plan(a[1], int(a[2]), int(a[3]) if len(a) > 3 else 0)
    elif len(a) >= 3 and a[0] == "read":
        read(a[1], int(a[2]), a[3] if len(a) > 3 else "runs")
    else:
        sys.exit(__doc__)
