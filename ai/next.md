# What is open for the computer player, in this order

28 December 2026. The maintainer does number 1. As soon as that is released, the founder and their Claude take over, from number 2 on; the maintainer then changes the computer players of IV only where something is broken, or when asked.

**Aims after one hour** (many goods, 60 minutes of peace), all soldiers with those of the start: 75 at least, 100, **200**, 300 brilliant. Always both numbers, after 60 and after
90 minutes, as "level 3 (all)". Easy makes mostly level 1, normal mostly level 2, hard mostly level 3.

**Where it stands** (Romans, UBO, 16 towns each): the small plan has 101 (155) after 60 minutes and 237 (268) after 90. In matches it had more soldiers than our own hard
Roman in 15 of 16, with peace of 30 or 60 minutes and many or middle goods.

## Now

1. Done with 0.5.4882: the hard Roman builds by the small plan by itself.
2. **The bottleneck, one at a time** ([bottleneck.md](bottleneck.md)). Being measured: fewer towers and houses in the first ten minutes (56 carriers have nothing to do at minute 10), and more houses later (only 8 are free at minute 90).
3. **A storage beside the barracks** (founder, 28 December): good players do it like that: gold smelters, then a storage that keeps gold and weapons, then the barracks right beside it, and the barracks
   close together. Built, comes with the version after 0.5.4882: as soon as 14 boards and 14 stones can be spared, before the barracks, for gold and weapons only.
4. **It could build more than it does**, at the start and in between: with boards and stones to spare the next stage should begin earlier. Fishers come late, not many at the start.
5. **Border guards in groups** (backlog 24), and never into the land of an allied computer player.

## After that

6. Plans for Vikings, Mayans and Trojans (founder, 28 December: only when the Roman one is stable). Vikings plant more wood; their priests make iron.
7. Few goods at the start: they get going with the version after 0.5.4882; a plan of its own, if that is not enough.
8. War: attack and defence with the soldiers they have now. Medics go with the groups.
9. Normal: gold earlier (`gold_soon=1,gold_mines=150`: 9 more of level 2 in 12 matches).
10. Paths in the forester's wood (backlog 21), ships and trade (25).

## Decided

- No squad leaders for our own computer players (28 December): without them as many soldiers after an hour, a few more after 90 minutes.
- Fish goes to the gold mines, bread to coal, meat to iron; the others only when there is nothing else.
- Never fewer than 20 free carriers, better 50. No strikers at the start.
- Small towers are down to one man; more only near a border where an enemy builds.
- Pioneers free what is needed, above all stones; the land at a mountain hangs together.
- A hunter's hut goes when no game is left in the largest possible area.
- Late in a match 4 to 6 woodcutters clear forest for good.
- Always measured with UBO, looked at with Vanilla too, on at least three maps, better four.

Two tests in `crates/wusel-game/tests/ai.rs` hang on whether a town finds room, for a castle and for the first barracks. If one goes red after a harmless change, play the
match with more seeds before you look for a fault.
