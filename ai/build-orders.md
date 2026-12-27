# Build orders of good players

What experienced players build and in which order, told by the founders. It is an idea for the computer players, not a rule. Beside each
step stands what our computer players do today ([findings.md](findings.md)).

## 1. "HGHG", for experts, **Vikings only** (founders, 27 December 2026)

Every tribe needs an order of its own: this one lives on the spells of the Vikings (stone becomes iron bars, more game), which the others do not have.
Right: our computer players, hard, Vikings.

**All the time:** towers down to one man at once. A house that has given its people is torn down and built again. There are always
enough houses under way that some carriers are free.

| Step | What | Our computer players |
|---|---|---|
| 1. Wood | 2 towers at the edge of the wood, 1 medium house, woodcutters and foresters 2 to 1, as many as the trees allow, 1 stonecutter, 2 sawmills. Then up to 9 woodcutters and 4 to 5 foresters | 6 woodcutters at minute 10, 9 at minute 25 (both tribes): boards are what everything waits for |
| 2. More wood, first tools | A third sawmill, 12 woodcutters and 6 foresters. Meanwhile towers towards the mountain, a second stonecutter, sites of an iron smelter and a toolsmith; both are built when the third house is ready | the toolsmith comes at minute 27 (both tribes) |
| 3. First mines | Toolsmith ready: 1 iron mine, 1 coal mine, another house, a fourth sawmill, 2 more stonecutters | 2 coal and 2 iron mines, 4 sawmills, 3 stonecutters at minute 30 |
| 4. Wood and stone in quantity | 21 woodcutters and 10 foresters, 8 sawmills; at the same time about 12 stonecutters and a storage for stone; the hunter of the start | 9 sawmills, but only 4 stonecutters at minute 60 |
| 5. Food and mana | 4 farms, 2 mills, 4 bakeries, 2 beekeepers with what belongs to them for the mead, 3 small temples, 3 waterworks, all close together. Then 1 gold smelter, the large temple, some fishers for the gold mines | 5 farms, 3 bakeries at minute 60 |
| 6. Heavy industry | Up to 7 gold smelters, 4 weaponsmiths, more stonecutters; the coal and gold mines while the ground of the large houses is levelled | 3 gold smelters, 2 weaponsmiths, 1 gold mine at minute 60 |
| 7. Soldiers | The barracks **only now**, with a storage for gold bars and one for weapons beside it. Only level 3. The priests turn the stone in the storage into iron bars again and again, so the smiths never wait | the barracks at minute 20 to 22 |
| 8. Growing | 3 hunters side by side as a source of meat (the spell for more game keeps it going), 5 to 6 iron mines, 7 iron smelters, more weaponsmiths, 10 to 12 gold smelters. Then another block of food and mana, then mines and industry again | never reached |

## What is different from ours

1. **Wood first, and much more of it**: about twice as many woodcutters as ours before the heavy industry begins, with half as many foresters. It fits what we
   measured (`cutters=12` is one of the few settings that helped level 3).
2. **The barracks late.** Ours come early because it brought more soldiers in all after 60 minutes, but only a third of them have level 3. What a late barracks does was
   never measured by itself.
3. **Spells for the economy.** Our computer players have none: `choose_spell` in `crates/wusel-game/src/ai/mil.rs` knows only spells of war and does nothing
   during peace. Turning stone into iron bars, more game and the like would be new code (`crates/wusel-game/src/spells.rs` has the spells
   themselves). Probably the largest single step for level 3.
4. **Blocks with short ways**: food and mana as one group of buildings, then industry as one group. How long the ways are in our towns was never measured.
5. **Two storages at the barracks**, for gold and for weapons.

**The founders' word on it** (27 December): build it exactly in this order first and look what it brings; each step as soon as it is possible, not at a fixed
minute. Mines may come earlier than in the list where that pays. Always check for a lack of settlers.

Not known yet: which goods and which map it is meant for, how the end of step 8 goes on, and the orders for Romans, Mayans and Trojans.
