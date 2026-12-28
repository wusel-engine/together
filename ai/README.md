# The computer players of Settlers IV

What was measured until 27 December 2026, how to measure it again, and what is open. The rules are in the engine:
`crates/wusel-game/src/ai/`. The numbers that make the three levels differ stand in `skill.rs` there, each with a sentence.

- [findings.md](findings.md): what holds the economy back, what helped and what did not, our buildings against the table of aims
- [next.md](next.md): the open points in order
- [wishes.md](wishes.md): what the founders and testers want, and what of it is in
- [build-orders.md](build-orders.md): what good players build in which order, beside what ours do
- [concept.md](concept.md): a computer player that builds by such an order: how it works, the numbers so far, what comes next
- [bottleneck.md](bottleneck.md): **a task to take:** how to make a plan stronger, step by step
- [mines.md](mines.md): how mines dig, how much ore there is, two gold mines at one vein
- [settlers.md](settlers.md): how many people each building needs
- `plans/`: the orders as files the engine plays; `make.py` there writes them
- `tools/`: `match.sh` plays, `series.py` compares, `towns.py` counts buildings, `plan.sh` plays plans against ours, `army.py` and `level3.py` print the soldiers. They need bash (Git Bash on Windows) and Python 3.

## Aims

Soldiers after 60 minutes, of the level's own kind (easy level 1, normal level 2, hard level 3), without those of the start:
**75 at least, 100, 200, 300.** Now, all kinds together: hard 97, normal 97, easy 73. Of its own kind hard has about 30.

## Two ways to let them play

**`cup`** is for measuring: two sides on the same map, one hour of peace, every number on paper.

    cd engine && cargo build --release -p wusel-mind --example cup
    export CUP=$PWD/target/release/examples/cup
    cd ../ai/tools && ./match.sh first homes=4 - 3 JSHPIIH0 61 7

That is one match on map A at level 3 with seed 7: two players with `homes=4` against two as they are, played twice with the seats
changed, so eight players in all. It writes `runs/first.txt`. If `cup` knows no `WUSEL_KEYS`, your copy of the engine is from before the evening of
27 December: fetch `wip/together`. All words of `cup` are explained at the top of `crates/wusel-mind/examples/cup.rs`.
It finds the game like the engine does; if not, load your `games.sh` first (`WUSEL_DATA`).

**`--play <minutes>`** is the player's own program without a window, to see that a match runs to its end, with a recording to watch:

    wusel-engine RD_JSHPIIH0.s4world --play 60 --computers 3 --seed 7 --record match.wuselreplay --statistics match.json --home <empty folder>

Its numbers cannot be compared with those of `cup`: everybody plays against everybody, tribes are drawn, there is no peace and there are
fewer goods at the start. The statistics count all soldiers, not their levels. (`AGENTS.md` of the engine, "--play".)

## The four maps

Four players, 1024 fields, much land, rich mountains, mirrored; much like the maps tournaments are played on. The keys are
those of the game's own random maps, so nobody has to send a file.

| | Key | First side | What it is |
|---|---|---|---|
| A | `JSHPIIH0` | players 1, 2 | typical |
| B | `JSHTH5H0` | 1, 2 | much mountain |
| D | `JSHHVBT0` | **1, 3** | much gold |
| F | `JSH48370` | 1, 2 | much coal and iron, few rocks |

Partners begin beside each other; `match.sh` knows who that is. `JRHH2RJ0` (960) is an extra one with little wood and few rocks.

## Reading the numbers

- `army: living 109/0/2` in a match's file: soldiers of level 1, 2 and 3 alive at that minute, **with** those of the start (hard about 30,
  normal and easy about 25). Then weapons and gold that wait, beds and carriers, barracks, smiths, mines (coal/iron/gold).
- **One match says nothing.** Nearly the same settings on both sides differed by -25 to +17 soldiers from match to match. Eight matches
  still leave about ±5, sixteen about ±4. Believe a difference when it is twice its uncertainty, and then measure it once more with other
  seeds: a first "+10" of ours was pure chance.
- Always play all four maps, at the level you mean: what helps normal can harm hard.
- Several ideas at once cost no more matches than one: `series.py plan` switches up to seven settings by a table, `series.py read` tells
  them apart.

      printf 'homes homes=4\nfish fish=84\n' > my.txt
      ./series.py plan my.txt 3 | xargs -L1 -P2 ./match.sh && ./series.py read my.txt 3

- One match of an hour takes 2 to 4 minutes on a quiet computer with 8 cores or more, and much longer when others run beside it.
- Look at a match before you believe a table: `towns.py` prints how many buildings of each kind stand at minute 15, 30, 45 and 60.

## Rules for a change

- Easy stays easy: slow, small towers, mostly level 1. The classic computer players and the campaigns are not touched.
- A new number in `skill.rs` has a value in `USUAL` that changes nothing; then only the level it helps gets another one.
- What must not come back: soldiers on strike at the start, two towers at one spot, towers for land one has already, an empty castle,
  houses with nothing to do. The tests in `crates/wusel-game/tests/ai.rs` and `crates/wusel-match/tests/gifts.rs` watch most of it; they need the
  game's files.
- If a change makes one level better and another one worse, say so with the numbers.
