# What we found

All numbers after 60 minutes of peace on the four maps (README.md), many goods at the start, Romans against Vikings, average of a player. A "match" is
one run of `match.sh`: eight players, both seats. `±` is one standard error: twice as much is needed before a difference means anything. The other tribes have a section of their own below.

## Where the three levels stand

Trained soldiers without those of the start; 16 players each. "Before" is the same program with the new rules switched off, "now" the state
of the night to 27 December.

| | before | now | of its own level now | fewest / most now |
|---|---|---|---|---|
| Hard | 51 | **97** | 34 of level 3 | 42 / 127 |
| Normal | 68 | **97** | 45 of level 2 | 48 / 143 |
| Easy | 55 | **73** | 70 of level 1 | 41 / 111 |

It came from: the barracks at minute 20 to 22 instead of 35 to 39, stonecutters and woodcutters first, two travelling woodcutters, a mine as
soon as smelters and smiths wait, houses planned by the number of buildings, small towers inside the land torn down, more diggers and builders.
Romans do better than Vikings (hard 110 against 84): Vikings need more wood and have none left over for longer.

Since then castles and large towers get more than one man, normal and hard begin with a manned large tower, and a second barracks may be built.
These three together are **no gain in soldiers**: hard 8 matches, 117 against 123 without them (-5 ±5, start troop included). They were wanted for other
reasons. Normal and easy were not measured with exactly these three.

## What holds the economy back, in the order of time

1. **Boards, minute 5 to 40.** Logs in store are 0 from minute 5 to 25, boards under 5 until 40. A woodcutter brings 0.7 to 1 log a minute;
   there are 6 at minute 10 and 9 at 25. The first 70 boards go into woodcutters' houses (32), homes (15 to 20, while 60 carriers stand idle),
   stonecutters (8), food (6), mines (1 to 3). Smelters, smiths and mines come late because of boards, not because of missing ore: until minute
   35 there are 12 to 32 coal and 12 ore lying about.
2. **Food, minute 30 to 45.** 167 to 222 pieces are made in the hour. From minute 30 to 45 the stores hold 3 to 10 pieces for 6 to 7 mines. The
   first bread comes at about minute 30, only two fishing rods are there at the start, and the toolsmith comes at 27. Iron mines go without
   food for 40 to 50 % of the time, stone mines for 70 to 80 %, coal mines for only 20 %: of those there are too few (1 at minute 15, 2 at 30, 4 at 60).
3. **Gold, from minute 30 on.** 1100 to 1600 gold lies in a player's own mountains from minute 15 on, but the first gold mine stands at minute 30 to 40 and its
   smelter at 35 to 45. That gives 35 to 80 bars in the hour, and one soldier of level 3 takes 2. **200 of level 3 need about 400 bars.**
4. **Carriers.** At minute 45 17 of 40 hard players had 3 or fewer free ones. The best players had such moments, too, so it is not what
   decides.
5. **Stones** hold sites back near the end (22 stones, 57 boards at minute 60).

What a barracks waits for: normal from minute 30 on for a weapon 37 to 62 % of the time, and as often it has the weapon but no gold; hard has no gold
65 to 89 % of the time. A second barracks trains nobody as long as that is so.

## What each lever did

`name=value` as in `skill.rs`. "All" is the difference in all soldiers, "own" in those of the level's own kind.

| Setting | Level | Matches | All | Own | |
|---|---|---|---|---|---|
| `gold_soon=1,gold_mines=150` ¹ | normal | 12 | 0.0 ±3.9 | **+9.4** | the best one for normal: level 2 instead of level 1 |
| the same ¹ | hard | 12 | -1.7 ±5.1 | +3.6 | |
| `first_gold=30` | normal | 12 | +5.3 ±4.1 | +6.7 | hard has it already |
| `racks=1` ¹ weapons wait for gold | hard | 12 | **-13.4 ±5.4** | +3.6 | clearly worse |
| `racks=1` ¹ | normal | 12 | +2.1 ±4.1 | +4.6 | |
| large tower at the start | hard / normal | 12 / 12 | +7.7 ±5.4 / -0.5 ±4.1 | -0.3 / +2.6 | in |
| up to 3 / 2 barracks | hard / normal | 12 / 12 | +3.5 ±5.4 / +1.8 ±4.1 | -0.8 / +0.9 | in |
| `folk=5` five people more | hard | 12 | +4.5 ±5.4 | -1.9 | not in |
| `stone_waits=1` ¹ bread for stone mines last | hard / normal | 12 / 12 | +0.4 ±5.4 / -3.0 ±4.1 | -2.7 / -3.1 | not in |
| `apart=1,stone_first=1` ¹ pioneers | hard / normal | 12 / 12 | -0.5 ±5.4 / +1.5 ±4.1 | -3.5 / +1.5 | not in |
| `cutters=12` ¹ | hard | 60 and 34 | | +3.4 ±1.3 and +6.0 ±2.0 | more woodcutters: level 3 gains in two series |
| `enough=12` | hard | the same | | +2.1 and +1.9 | |
| `forges=2` ¹, `pioneers=8`, `gold=100` | hard | the same | | -5.5, -1.6 to -4.5, -2.5 | worse |
| `late_stone=1` ¹ no stone mine early | hard | 34 | -7.8 ±5.2 | -1.8 | worse |
| `iron_eats=1` ¹ fish for iron mines | hard | 34 | +9 | -3.1 | more level 1, fewer level 3 |

¹ not in the engine, only on branches of the maintainer: ask on the line. The others are there.

Without effect or worse, so nobody has to try it again: no early mill and bakery (-8), an early toolsmith and more fishers (the food comes before a mine eats
it, and the iron is missing for weapons), 50 diggers, more homes (+10 at first, -1 in 60 matches). **Turning single numbers
does not lead to 200.** The next step needs another order of building.

## Without a plan fewer levers are better (29 December, comes with the second version of that day)

Many levers were made for the Romans' plan. Tried one by one on the tribes without a plan, 17 of them brought nothing or did harm: `think`, `enough`, `economy`, `sites`, `wood`,
`rocks`, `plants`, `fields`, `geologists`, `open_woods`, `first_gold`, `people`, `mines`, `crew`, `begins_large`, `saves_up`, `clearers`. All 17 off against the player of before, both in
the same match, two a side, four maps, many goods, peace all the time. Level 3 (all), start included:

| hard | after 60 minutes: before | now | after 90 minutes: before | now |
|---|---|---|---|---|
| Mayans | 33 (111) | **44 (142)** | 137 (247) | **203 (342)** |
| Trojans | 31 (120) | **46 (163)** | 154 (272) | **170 (334)** |
| Vikings | 38 (115) | 28 (162) | 151 (247) | 147 (344) |

On normal, all soldiers after 60 and 90 minutes: Mayans 105 and 310 → 152 and 387, Trojans 107 and 279 → 113 and 313, Vikings 126 and 315 → 124 and 270.

In war (hard, 30 minutes of peace, 150 minutes in all, four matches each) the Vikings without the levers lost all four, the Mayans two, the Trojans one. So:

- **Mayans and Trojans play without the 17 on normal and hard.** Vikings, Romans, easy and "Classic" are as they were. Which way somebody plays is settled when the match begins and saved.
- The Romans' plan needs the levers: without them 62 instead of 77 of level 3 after 60 minutes, 210 instead of 274 after 90.
- Eight more levers taken off as well (diggers, foresters, barracks, reserve, pioneers, homes, ...) were worse in every match: they stay.
- Open: why the Vikings with more soldiers lose in war (fewer of level 3 after an hour is the first guess). Four matches are a hint, no proof.

## Our buildings and the table of aims

The table of aims has stages of a town, not minutes. Our hard Romans are at its stage "tools" at minute 30 and near "start" at minute 60. Hard is counted with today's
rules (16 players of each tribe), normal and easy with those of the night before (8 each).

| Romans | aim: tools | start | A | B | C | hard, minute 30 | hard, 60 | normal, 60 | easy, 60 |
|---|---|---|---|---|---|---|---|---|---|
| stonecutters | 8 |  | 10 |  | 12 | 4.9 | 6.0 | 6.4 | 5.6 |
| sawmills | 5 |  | 6 |  | 7 | 3.1 | 7.2 | 6.5 | 4.0 |
| grain farms |  | 5 | 8 | 11 | 14 | 2.2 | 4.9 | 4.4 | 4.0 |
| mills |  | 1 | 2 |  | 3 | 1.1 | 2.1 | 1.4 | 1.2 |
| bakeries |  | 3 | 5 | 6 | 8 | 1.2 | 2.8 | 2.8 | 1.6 |
| waterworks |  | 2 | 3 | 4 | 5 | 1.1 | 3.9 | 3.1 | 2.9 |
| ranches |  | 2 | 3 | 4 | 5 | 0.7 | 1.8 | 1.9 | 1.4 |
| butchers |  | 1 |  | 2 |  | 0.3 | 1.1 | 1.1 | 1.0 |
| fishers | 2 | 4 | 6 | 8 | 10 | 2.2 | 3.8 | 3.8 | 3.9 |
| **coal mines** | 2 | 6 | 12 | 16 | 20 | 2.0 | 4.8 | 3.8 | 3.4 |
| iron mines | 1 | 3 | 5 | 8 | 10 | 2.1 | 3.9 | 2.9 | 2.4 |
| **gold mines** | 2 | 6 | 12 | 18 | 24 | 0.8 | 2.2 | 1.6 | 1.8 |
| gold smelters |  | 4 | 8 | 12 | 16 | 0.6 | 3.2 | 2.1 | 1.8 |
| iron smelters | 1 | 3 | 5 | 7 | 8 | 1.6 | 3.5 | 2.4 | 2.1 |
| weaponsmiths |  | 3 | 6 | 8 | 10 | 1.5 | 2.9 | 2.4 | 2.0 |
| barracks |  |  | 1 | 2 | 3 | 0.9 | 1.2 | 1.0 | 1.0 |
| carriers | 120 | 220 | 320 | 420 | 520 | 99 | 167 | 126 | 102 |

| Vikings | aim: start | 1 | 2 | hard, minute 30 | hard, 60 | normal, 60 | easy, 60 |
|---|---|---|---|---|---|---|---|
| stonecutters | 8 | |  | 3.2 | 3.8 | 3.9 | 1.9 |
| sawmills | 7 | |  | 4.0 | 8.8 | 7.0 | 4.2 |
| grain farms | 4 | 8 | 12 | 1.8 | 4.6 | 5.0 | 4.5 |
| bakeries | 2 | 4 | 6 | 1.0 | 2.5 | 2.1 | 1.6 |
| fishers | 3 | 6 | 9 | 1.9 | 3.8 | 3.6 | 3.6 |
| **coal mines** | 6 | 12 | 16 | 2.1 | 3.7 | 3.0 | 2.6 |
| iron mines | 4 | 6 | 8 | 1.7 | 2.0 | 2.4 | 2.6 |
| **gold mines** | 6 | 12 | 18 | 0.5 | 1.4 | 1.1 | 1.5 |
| gold smelters | 4 | 8 | 14 | 0.2 | 2.8 | 2.2 | 1.4 |
| iron smelters | 3 | 5 | 8 | 1.1 | 2.9 | 2.4 | 2.0 |
| weaponsmiths | 2 | 5 | 8 | 1.1 | 1.9 | 2.1 | 2.0 |
| barracks | | 1 | 2 | 1.0 | 1.2 | 1.0 | 1.0 |
| carriers | 220 | 420 | 620 | 63 | 155 | 106 | 95 |

So at minute 60 we have as many sawmills and iron smelters as "start" asks for, but only **a quarter to a third of the gold mines, 60 to 80 % of the coal
mines** and 75 % of the carriers. Our second barracks comes at 4 weaponsmiths, the table's at 6 to 8.
