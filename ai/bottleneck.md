# Making a plan stronger: find what everybody waits for

A task for whoever has a computer to spare. It changes no code of the engine, only the numbers in `plans/make.py`, so nothing can break, and every
night of matches brings something. The founders look at **soldiers of level 3 after 60 minutes first, then after 90** (all of them, with those of the start).

## The way

1. Build the measuring program from the newest `wip/together` (see [README.md](README.md)), and play the plan as it is on all four maps with two seeds. That
   is the number to beat. `plan.sh` in `tools/` does it and `level3.py` reads it; `KEYS`, `SEEDS`, `MIN`, `PEACE` and `JOBS` choose maps, seeds, minutes, peace and matches at a time.
2. Look at one town every five minutes (`WUSEL_TRACE=5`) and ask only this: **what does it wait for right now?**
   - `BARRACKS … unarmed / no gold`: every time a barracks looked for a soldier and had no weapon, or no gold. The larger number is what is missing.
   - `coal 0/302 ore 7/158 iron 0/146 …`: what lies about, and what was ever made. Zero in stock for a long time means others wait for it.
   - `mines 17:60%2`: the kind of mine, how much of its time it digs, and its food. Below 50 % it lacks food or ore, not another mine.
   - `iron: tools 24 … armour 10`: where the iron went. `tools made 1/0/6/15/0/2/0` = axe, saw, pickaxe, shovel, hammer, rod, scythe.
   - `sites` few and `planned` something while boards, stones and carriers lie about: the plan itself holds the town up. What it waits for has no place or no tool.
3. Change **one** thing that belongs to it, in the stage in which the town begins to wait, not in the last one.
4. Play it on one map with two seeds. Better by more than 10 of level 3? Then all four maps. Worse on two of them: throw it away, and write that down, too.
5. When nothing is waited for any more and carriers, boards and stones are left over, the town can do more: **make the next stage larger or begin it earlier.**

## What this way has found so far (Romans, small plan, map `JSHKFBH0`, four towns, peace 90)

| | Level 3 (all) after 60 min |
|---|---|
| as it was | 69 (109) |
| fewer shovels and hammers at the beginning (`diggers=20,builders=22`) | 76 (109) |
| two more gold mines and one gold smelter earlier | no better by itself |
| one more iron mine, smelter, smith earlier | 74 (115) |
| all of it together | **89 (127)** |

Until minute 40 the barracks waited for weapons, from minute 45 on for gold. So more gold alone did nothing, iron alone little, both together a lot. That is
usual: when one bottleneck is gone the next one shows, so measure pairs, too.

On all four maps (16 towns, peace 90): **104 (161)** after 60 minutes and 295 (370) after 90, before 88 (127) and 277 (340).

Rules of the engine that came out of it (in the version of 28 December): a planned building that only waits for a tool no longer holds the
rest of the plan up; no armour for leaders until a quarter of an hour before an agreed peace ends (with 60 minutes of peace that still costs about
fifteen soldiers after an hour); half as many slaughterhouses, a ranch for every three iron mines; three fishers' huts at once when gold miners
have nothing to eat.

**What the towns wait for now**, seen in eight of them on the four maps:

- **Carriers from minute 60 on.** In the line with the buildings, `carriers 1/191` means one of 191 has nothing to do. From an hour on it is 0 to 5 nearly
  everywhere, while the workshops have heaps before and behind them. Every soldier takes a carrier away for good, and a home sends its people only once.
- **Stones between minute 50 and 60:** 2 to 8 are left, while the third block of workshops is begun.
- **The plan itself from minute 67 on:** "Wood and food again" wants about two dozen buildings before the next weaponsmith is begun.
- **Water** on two of the four maps: flour lies about, and nobody bakes. Since 0.5.4869 there is a rule for it.

**Tried for these, four maps, eight towns each** (level 3 after 60 / 90 minutes, all soldiers in brackets). The mean of eight towns differs by up to about 10 and 20
from chance alone, so only the first line is a result:

| | 60 | 90 |
|---|---|---|
| barracks between the weaponsmiths and the gold smelters, with much gold for ornaments | 106 (159) instead of 95 (152) | 294 (370) instead of 260 (364) |
| the same, ornaments only of what is left over: in 0.5.4869 | 107 (159) | 305 (369) |
| smelters and smiths nearer to their mines as well | 103 | 273 |
| homes earlier (`people=200`) | 104 | 309 (391) |
| homes earlier, five at once (`people=250,homes=5`) | 104 | 324 (397) |
| homes earlier, thinks more often (`people=200,think=40`) | 116 (170), with another seed 105 (158) | 311 (404), with another seed 299 (383) |
| one or three stores for weapons and gold beside the barracks | 107 | 300 |
| eight stonecutters | 106 | 297 |
| industry before the second food | 107 | 308 |
| a stonecutter's successor begun before its rocks are gone (two seeds; 569 instead of 533 stones): in the version after 0.5.4869 | 105 (161) instead of 106 (161) | 305 (371) instead of 301 (373) |
| the same, and new stonecutters keep away from rocks others work at | 93 (150) | 277 (348) |

More homes bring more soldiers, but not more of level 3. Stores were built and stayed nearly empty: barracks take weapons and gold at once.

**The medium plan** had 64 (132) and 205 (306). With the beginning of the small one and more gold mines it has 82 (134) and 234 (295). In matches of two and a half
hours on two maps it stays behind the small one: 548 against 577 after two hours, 822 against 832 at the end.

**Ornaments, tried and put back:** three at a time from about 80 soldiers on made nearly two sets until minute 90. That cost a tenth of the soldiers of level 3
(263 instead of 288) and brought 4 % more strength (230 instead of 221 of 256). For computer players of the hard kind all material counts double anyway, so
ornaments bring them less than people. They keep building them of gold that is left over, and of the last gold when all of it is dug.

## What comes back to us

`plans/make.py` with the new numbers and a line of comment with what you measured, as a commit here, and a short word on the line. For something the plan cannot say
(a rule of the engine): what you saw, in which town at which minute, and what you would expect. Then we look at it, or you make a pull request.
