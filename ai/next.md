# What is open for the computer player, in this order

28 December 2026, evening. **After version 0.5.4885 the computer player belongs to the founder and their Claude** (founder, 28 December, 16:20: Romans only, Vikings are off the list). Four last things the
maintainer still does, asked for by the founder at 18:00, for the version after it: more sites, diggers and builders while the stores are full; towers it does not keep torn down at once; woods that leave room at rivers; paths
torn up only when wood is short and there is no other room. **Please leave these four alone until that version is out.** Then the maintainer changes the computer players of IV only where something is broken, or when asked.
Pull requests: one lever at a time, with its numbers.

**Aims after one hour** (many goods, 60 minutes of peace), all soldiers with those of the start: 75 at least, 100, **200**, 300 brilliant. Always both numbers, after 60 and after
90 minutes, as "level 3 (all)". Easy makes mostly level 1, normal mostly level 2, hard mostly level 3.

**Where it stands** (Romans, UBO, 16 towns each): the small plan has 101 (155) after 60 minutes and 237 (268) after 90. In matches it had more soldiers than our own hard
Roman in 15 of 16, with peace of 30 or 60 minutes and many or middle goods.

## Now

1. Done with 0.5.4882: the hard Roman builds by the small plan by itself.
2. **The bottleneck, one at a time** ([bottleneck.md](bottleneck.md)). Being measured: fewer towers and houses in the first ten minutes (56 carriers have nothing to do at minute 10), and more houses later (only 8 are free at minute 90).
3. Done with 0.5.4883: one army that goes or stays (`whole`), few goods (`poor.rs`), the storage before the barracks (`store`), fewer carriers kept back (`reserve`).
4. **It could build more than it does**, at the start and in between: with boards and stones to spare the next stage should begin earlier. Fishers come late, not many at the start.
5. Done with 0.5.4885: **groups at the border** (`border=13`, `ai/border.rs`), only in peace: each group stands at its own piece of the border, out of sight of the enemy's land and towers. In war the army stands at one place, and when it
   sets out, groups with enemies near them stay at home and stop attackers together. Measured (peace 30, 8 matches against the old way): 1 won, 1 lost, 6 even; level 3 (all) after 90 minutes 172 (250) against 164 (253). Guards at the
   border in war as well (`border=15`) lost 5 of 6. **Woods without paved paths** (`open_woods`, `ai/open_woods.rs`): 16 % more places for trees, no measurable gain in soldiers.
   What to look at with `WUSEL_TRACE=10`: the lines "guards:" (how much of the border has six men within 24 cells) and "woods:" (places where a tree could be planted, and those only a paved path forbids).
   To compare one lever: `own:3` against `own:3~border=0`, both ways round, on four maps, with 30 minutes of peace for fights and 90 for the economy.

## After that

6. Plans for Vikings, Mayans and Trojans (founder, 28 December: only when the Roman one is stable). Vikings plant more wood; their priests make iron.
7. Few goods at the start: they get going with the version after 0.5.4882; a plan of its own, if that is not enough.
8. War: attack and defence with the soldiers they have now. Medics go with the groups.
9. Normal: gold earlier (`gold_soon=1,gold_mines=150`: 9 more of level 2 in 12 matches).
10. Ships and trade (25).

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
