# What is open, in this order

0. **The build order of good players**, exactly as it stands in [build-orders.md](build-orders.md), for the Vikings, as a computer player of its own beside ours: the
   founders' wish of 27 December. Measure it against ours before anything below; much of it may be answered by that.

1. **Gold for normal.** `gold_soon=1,gold_mines=150`: the first gold mine and smelter are begun as soon as the first barracks is, and three mines
   for two smelters. 9 soldiers more of level 2 at the same number in all (12 matches). Its test is too strict as it is (mine and
   smelter after half an hour: with the most goods 3 of 3 players, with middle ones 1 of 3, with the fewest none): ask for the most
   goods only, or for a later minute. Together with `first_gold=30` for normal (+5 in all, +7 of level 2) it was never measured.
2. **Boards in the first quarter of an hour.** Everything else waits for them. Tried and good for level 3: more woodcutters first
   (`cutters=12`). Not tried: fewer homes while 60 carriers stand idle, foresters early, sawmills only as many as get logs.
3. **Food before minute 30.** Farms, mill and bakery so early that the first bread is there when the third mine opens. Making them later is worse,
   more fishers alone do not help.
4. **Mines and gold for hard.** 200 soldiers of level 3 need about 400 bars; today it is 35 to 80. The table of aims has 6 gold mines and 6 coal mines at the
   beginning, we have 1 and 2 at minute 30. Only after 2 and 3, otherwise the mines stand still. Towers and pioneers should go for mountains
   with gold and coal in time.
5. **The three new things together** (more men in castles, the large tower at the start, more barracks): hard -5 ±5 in 8 matches. The men in castles were never measured
   alone (`garrison=0` is without), and whether a second barracks should wait for 6 smiths instead of 4 is open.
6. **Bread for stone mines last, pioneers that keep out of a coming tower's land and go for stones** (`stone_waits`, `apart`, `stone_first`): written and
   tested, -5 ±9 on hard in 4 matches, nothing for normal. Wanted by players for how it looks; measure again before it goes in.
7. **Hard with a few more people at the start**: 5 more gave +4.5 ±5.4, so nothing certain. The number is in
   `crates/wusel-match/src/ai.rs` (`Head::HARD`), and the text `page-ai-s4-text` names it in all languages.
8. **No room for the large tower at the start**: on our maps all players got it. On a map without room the first tower they build should be a large one instead; that is not
   written yet.
9. **Vikings** (84 against 110 of the Romans): wood. The other tribes: look at them at all.
10. **The last iron bar.** A tool needs iron. A town whose only iron mine lacks a miner and that has no bar left never gets out of that again: we saw one with
    4 soldiers after an hour, because all five bars had become weapons. Since 27 December what is ordered in the same moment is counted (`hands_left` in
    `needs.rs`), and it has not happened again. The safe way is not written: while a coal or iron mine waits for its pickaxe, the next bar is the toolsmith's.
11. **War.** Only peace was measured. Attack and defence after minute 60, with the soldiers they have now, is new ground.

Two tests in `crates/wusel-game/tests/ai.rs` hang on whether a town finds room, for a castle and for the first barracks. They allow for some bad luck, the
first not for much: its three further matches, played by themselves, brought no castle by minute 40. If one goes red after a harmless change, play the match
with more seeds before you look for a fault.

The code for 1, 2 (`cutters`), 5 and 6 is on branches of ours that are not in the engine. Ask for them on the line before you write them again.
