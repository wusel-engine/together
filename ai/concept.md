# Concept: a computer player that plays the build orders of good players

27 December 2026. The founders' wish: first exactly the order of good players, each step as soon as it is possible, always a look at the settlers, always
measured with **UBO HGHG** (UBO's balance, rich mountains, most goods). This is where it stands and what comes next.

## Most of it is there already

The engine has computer players that are only data (`crates/wusel-mind`, its `lib.rs` explains the parts). A **plan** there is a list of stages, each with
buildings and how many of them there shall be. A stage ends when all of them are begun or have no place; the next begins at once. No minutes. Beside the plan there are **rules**
("when boards are below 5, then …") and, for whoever wants more, a script. Nobody has to compile anything to change a plan, and players can load the
same file in the game.

The three orders of [build-orders.md](build-orders.md) stand in `plans/` in this form, the Romans' in three sizes. `plans/make.py` writes the files; change the numbers there.

    cd engine && cargo build --release -p wusel-mind --example cup
    export CUP=$PWD/target/release/examples/cup
    cd ../ai/tools && ./plan.sh 0 romans && ./army.py runs/plan-romans-*.txt

plays a plan against our own computer players of the same tribe on the four maps, with UBO's numbers, and prints soldiers after an hour and buildings on the way.

## First numbers

Romans by a plan (level hard) against our own computer players (hard), UBO HGHG, peace all the time, maps A and B, each plan in four towns. Soldiers of level 3, in
brackets all soldiers with those of the start (24 to 30), on average:

| | 45 min | 60 min | 75 min |
|---|---|---|---|
| `romans` (small) | 22 (47) | **54 (94)** | 94 (161) |
| `romans-middle` | 4 (28) | 27 (55) | 68 (97) |
| `romans-full` (the order as it was told) | 0 (24) | 10 (37) | 57 (83) |
| our own | 13 (80) | 47 (136) | 105 (200) |

On two small maps of the game (Rush Puppy, Keep Smiling; four towns): small 47 (102) after 60 minutes, middle 29 (82), full 0 (24), ours 49 (120).

**Smaller numbers win**: the first 8 woodcutters, 3 farms and 2 bakeries, then at once 3 or 4 coal mines, a smith, gold and the barracks, and only then more of
everything. The small plan has as many soldiers of level 3 after an hour as our own; later ours is ahead, for it goes on growing.

These numbers are of the evening of 27 December, before two repairs (see "a stage that never ends"); four towns say little, see "Reading the numbers" in the README.

## In the game

In a room, a click on a computer player shows two choices: how strong it is, and what it builds ("Aufbau" in German): *Original*, *Modern*, *Römer-Test* small, medium and
large (all tribes), *Wiki-Test* and *Wiki-Mana-Test* (Vikings only). The tests are the plans of this folder, all of them experimental. They have the same people and goods at the start as our usual
computer player of that level, so the two can be compared in one match.

A recipe with `"only_plan": true` decides alone. Beside the plan the engine builds only towers for land, houses when people run short, and a stonecutter or
woodcutter when there is nothing left of the material. When the last stage is done, it goes on by itself as usual. (In the code: `dial::PLAN` in
`crates/wusel-game/src/ai/steer.rs`, `Besides` in `crates/wusel-mind/src/mind.rs`.)

- A stage is over as soon as everything in it is *begun* or has no place; what is still missing from earlier stages gets boards first.
- Tools for the next buildings are made ahead, but only as long as there is room at the toolsmith's (see below).
- The plans have houses only once and no storages: a computer player cannot tell a storage yet what to keep.

## What stopped the plans, and what helped

Three things stood in the way, each found by looking at one town minute by minute (`WUSEL_TRACE=5`):

- **The toolsmith's house holds eight tools, all kinds together.** When it is full he makes nothing, not even the scythe a farm waits for. So never keep
  a reserve of every tool; make what a building with a place waits for, and little else. Eighteen shovels before the first axe cost the first try ten minutes.
- **Coal mines before iron mines.** The first food feeds one or two mines for about half an hour. When the coal ends, there are no scythes, so no farms, so no
  bread, so no coal: the town stands still for good. Iron smelters rest at eight bars until there is a weaponsmith, or they eat the toolsmith's coal.
- **The barracks belongs to the first weaponsmiths**, not after the last mine of the block, or gold and bows lie about.

- **No new stonecutters where the rocks are used up** (from minute 30 on): each cost boards and stones and stood there for nothing. Now there is land with rocks first,
  and a second stone mine when there is bread.
- **A stage that never ends.** "Everything in it is begun" is never true for a fourth stonecutter when the last free pickaxe is kept for the first mines and there is no
  toolsmith yet: all Vikings with the Romans' plan stood still from minute 15 to the end. The same with a second weaponsmith while the first one lacks iron. Now a plan goes on
  without what lacks a tool nobody makes and, when hardly anything is being built, without what would have nothing to do. So look first whether a town stands still
  (`sites`, `planned`, boards that pile up) before you change any number.

## What to do, in this order

0. **Free ground for fields and trees** (`fields=1` in `skill.rs`, off until it is measured): farms count the free fields around a place, what is built later keeps away from farms and
   foresters, and the foot of the mountain stays for mines, smelters and smiths. Foresters plant as long as there is room (`plants=1`).
1. **Towers towards the mountain** from stage 2 on, so that no stage ends without its mine only because the land is not ours yet.
2. **Settlers before each stage** ([settlers.md](settlers.md)): people its buildings need plus carriers; if there are fewer, homes first.
3. **Blocks:** the food block close together, the industry close together near the mountain.
4. **Gold:** two mines at one vein ([mines.md](mines.md)); storages for gold and weapons at the barracks, and that a computer player tells them what to keep.
5. **Spells of the Vikings:** stone into iron bars, more game for the hunters. Count how often they are cast.
6. **Then** the mines earlier, other numbers and all the fine tuning. One change at a time, on all four maps, and again with other seeds.

One step is good when it brings more soldiers of level 3 after 60 minutes without losing more in all than it wins. The aims: 100, then 200, then 300.

A match of a good player as a recording (every match is saved as a replay) is worth more than any text: `--replay <file>` shows it, and the numbers minute by minute
stand on its page of statistics. `cargo run --release -p wusel-engine --example town -- <savegame>` lists what stands where in a savegame, and what was made until when.

## Who does what

- This folder and the plans: whoever works on them, straight in this repository.
- Changes of the engine (1 to 5): a branch and a pull request, as always, with the numbers before and after in its text.
- Which computer player becomes the default, and when: the founders.
