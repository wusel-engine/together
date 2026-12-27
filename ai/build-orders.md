# Build orders of good players

What experienced players build and in which order, told by the founders. It is an idea for the computer players, not a rule. Beside each
step stands what our computer players do today ([findings.md](findings.md)).

All of them are for **UBO's balance with rich mountains and the most goods at the start ("UBO HGHG")**. In every one: towers down to one man at once, tools and
settlers made all the time, new towers towards the mountain all the time, and always a look at the free carriers ([settlers.md](settlers.md)).

## The words

| Word | What it means |
|---|---|
| PT, peace time | Nobody may fight before that minute; thieves are mostly allowed. Often a second one for saboteurs and for land of the enemy |
| Metzel map | Nothing to level, more than enough of everything; mostly 60 minutes of peace |
| Buddel map | Small, the ground has to be levelled, rich mountains, many goods at the start; mostly 45 minutes, saboteurs from minute 75 |
| **HGHG** | A random map: the first two letters are the mountains, the last two the goods at the start; HG is "high goods", LG "low goods". So rich mountains and many goods, mostly 60 minutes. The usual way to play |
| **HGLG** | Rich mountains, few goods at the start, mostly 90 minutes, a slower beginning. **It needs an order of its own; none of these is for it** |

Such maps have 1024 fields and enough gold, coal and iron at everybody's place for about 400 soldiers of level 3 in an hour.

Each stands in `plans/` as a plan for the engine's data-driven computer players; [concept.md](concept.md) says how that works and what came out.

## 1. "HGHG", for experts, **Vikings only** (founders, 27 December 2026): `plans/vikings-mana.json`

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

## 2. Vikings with food instead of mana (a tester, 27 December 2026): `plans/vikings-food.json`

| Step | What |
|---|---|
| 1. Wood | 2 towers at the edge of the wood, 1 medium house at the best spot, woodcutters and foresters 2 to 1 as many as the trees allow, 1 stonecutter, 2 sawmills; then about 9 woodcutters and 4 to 5 foresters |
| 2. More wood, first tools | The first house is empty: down and up again. A third sawmill, 12 woodcutters, 6 foresters; the same with the second house. Meanwhile towers to the mountain, a second stonecutter, sites of iron smelter and toolsmith, built when the third house is ready |
| 3. First mines | Toolsmith ready: 1 iron and 1 coal mine, another house, one more sawmill, 2 more stonecutters |
| 4. Wood and stone in quantity | 21 woodcutters, 10 foresters, 8 sawmills, about 12 stonecutters with a storage for stone, the hunter of the start |
| 5. Food | 6 farms, 2 ranches, 2 mills, 2 waterworks, then 4 bakeries, a third waterworks, the butcher, a 7th farm. Meanwhile the mountain, gold mines and a storage for gold ore, as many fishers as the gold mines eat; woods in the way are cleared by 1 or 2 woodcutters, perhaps a 9th sawmill |
| 6. Heavy industry | 7 iron mines, 7 iron smelters, 14 to 16 coal mines, 12 gold smelters, 7 weaponsmiths |
| 7. Soldiers | Then 1 barracks with two storages, only level 3 |
| 8. Growing | In turns food, then mines and heavy industry |

## 3. Romans, the usual HGHG (founders, 27 December 2026): `plans/romans-full.json`

| Step | What |
|---|---|
| 1. Wood and stone | 3 towers towards wood and rocks, 1 medium house, 1 to 3 stonecutters at the rocks, first 2 to 4 woodcutters and 1 or 2 foresters, 1 sawmill |
| 2. More of both | The towers are ready: all but one down to one man. 8 woodcutters, 3 or 4 foresters, 3 sawmills, 4 stonecutters, a second medium house, a hunter where there is game |
| 3. First tools | Iron smelter and toolsmith; meanwhile the sites of 1 iron and 1 coal mine. Both ready: a third medium house, then the two mines |
| 4. Wood and stone in quantity | 12 woodcutters with their foresters, 4 sawmills, 2 more stonecutters; up to 16 woodcutters, 6 sawmills, 10 to 12 stonecutters |
| 5. Food, in this order | 7 farms; homes while the grain grows; 2 ranches, 3 waterworks, 2 mills, 5 bakeries, 1 butcher. Meanwhile the first gold mines and fishers; the gold goes into storages |
| 6. Heavy industry | More coal and iron mines; first 4 iron smelters, 8 gold smelters, 4 weaponsmiths, as far as the mines feed them |
| 7. Soldiers | A barracks with two storages (gold bars, weapons); level 3 as long as there are settlers |
| 8. Growing | 8 or 9 iron smelters, 12 gold smelters, 9 or 10 weaponsmiths and the mines for them. Then again 7 farms with all that follows, then mines and industry |

## What is different from ours

1. **Wood first, and much more of it**: about twice as many woodcutters as ours before the heavy industry begins, with half as many foresters. It fits what we
   measured (`cutters=12` is one of the few settings that helped level 3).
2. **The barracks late.** Ours come early because it brought more soldiers in all after 60 minutes, but only a third of them have level 3. What a late barracks does was
   never measured by itself.
3. **Spells for the economy.** Our own computer players (`own`) have none: `choose_spell` in `crates/wusel-game/src/ai/mil.rs` knows only spells of war and does
   nothing during peace. The ones that play a plan do: `crates/wusel-mind/src/s4/priests.rs` casts, between the fights, whatever brings most for its mana. Whether it turns
   stone into iron bars as often as this order wants was not measured. Probably the largest single step for level 3.
4. **Blocks with short ways**: food and mana as one group of buildings, then industry as one group. How long the ways are in our towns was never measured.
5. **Two storages at the barracks**, for gold and for weapons.

**The founders' word on it** (27 December): build it exactly in this order first and look what it brings; each step as soon as it is possible, not at a fixed
minute. Mines may come earlier than in the list where that pays. Always check for a lack of settlers.

**The same in all three:** wood and stone in quantity (16 to 21 woodcutters, 10 to 12 stonecutters) *before* the first farm; the whole food block at once and
close together; 4 to 6 gold smelters for 3 weaponsmiths; the barracks last.

Not known yet: how the last step goes on, the orders for Mayans and Trojans. A recorded match of a good player (its replay) would tell the minutes and the amounts.
