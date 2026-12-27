# Mines and ores

How mines work in the engine, what lies in the mountains, and what follows for the computer players. The research of the player Phottor (2023: how a mine
digs, where the ores of random maps come from, two gold mines at one vein) was compared with the engine on 27 December 2026: **both say the same.**

## How a mine digs

- It reaches **64 cells** around the point it stands on, about four steps in each direction, whatever its working area looks like.
- One meal gives **10 attempts** if it is the food it likes best, **2** with any other. Best: bread for coal and stone, meat for iron and sulfur, fish for gold.
- Each attempt looks at one of the 64 cells by chance. No ore of its kind there: nothing. Otherwise it depends on how much is left in the cell:
  4 or more always gives one, 3 in 75 %, 2 in 50 %, 1 in 25 % of the cases. What is found is taken out of the cell.
- So the yield is simply **the cells with its ore among the 64**, not how much lies in each of them. Rich cells only last longer.
- The computer players dig by the same rules since they play fair; the classic ones have the original's advantages (`ai_bonus_level` in
  `crates/wusel-game/src/production.rs`).

| Ore | Cells of one vein | Finds per attempt with the whole vein in reach |
|---|---|---|
| Coal | 48 | 75 % |
| Iron | 24 | 37 % |
| Gold | 18 | 28 % |
| Sulfur | 24 | 37 % |
| Stone | 24 | 37 % |

(16 cells each for the coal, iron and stone beside a start.) With rich mountains every cell holds 15, so a gold vein has 270 gold.

## How much there is on a map

Cells of the mountains that hold any ore:

| Map | With ore |
|---|---|
| Random map of the original, little / middle / much | 15 % / 19 % / 28 % (calculated from its rule) |
| The multiplayer maps that come with the game | 39 % in the middle, from 16 to nearly 100 % |
| Our own generator, as it is set | about 53 % (`ore_cover`, `richness` and `vein_size` change it) |

"The ores look sparse" is right for random maps by key, and it is right as in the original. Tournament maps and HGHG mean **much**.

Checked on 27 December 2026 with the original's own map editor, which also makes maps by key: nine keys of all sizes, each laid beside ours. Starts, coasts and
the shape of the land are the same. Mountains, rivers and veins are not cell for cell: the editor differs there from the game itself, too, whose generator ours follows
(one key can be compared with pictures of the game's own map, and there every vein is in its place). The amount of ore is the same within about ten percent on large maps, to
either side; on tiny maps chance weighs more.

## Two gold mines at one vein

A gold mine never finds more than 28 %. But a vein is only five cells wide and a mine reaches nine, so **two mines, sometimes three, can stand so that each
of them has the whole vein in reach**. Each then digs as if it were alone: twice the gold in the same time for the same vein, paid with twice the
fish. The vein is empty in half the time, which hardly matters within an hour. Phottor drew for every tribe how the two sites lie beside each other; the rule behind the
drawings is all a program needs: count the cells within the 64 for each possible site, and take the two sites that do not overlap and lose the fewest.

**Our computer players avoid exactly this.** `digs_up` in `crates/wusel-game/src/ai/needs.rs` counts a cell that another mine of the same kind already
reaches at a small part of its worth (15 gold: 3 instead of 47). That spreads the mines, which is right for coal, where a second vein is
always near, and probably wrong for gold: gold is what level 3 waits for ([findings.md](findings.md)), and there are few veins.

To try, as one setting: for gold, a cell counts in full for a second mine as long as 4 or more is left for each. Measure bars and soldiers of level 3 at minute 60.
