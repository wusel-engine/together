# Lack of settlers

What good players watch so that they never run out of carriers, in our words, and what a computer player can test. The build orders all say "check for it all the time".

| Rule | What a program can look at |
|---|---|
| Stones decide. When wood or stone breaks down, everything goes into repairing that and into homes, nothing else | income of boards and stones over the last minutes, not only the stock |
| Homes about to be finished get their stones first; other sites wait. Once they have them, back to normal | a home lacks material and free carriers are below the limit: hurry it, pause others |
| Homes become ready one after the other, not five at once with half their material | at most as many home sites as stones come in |
| Diggers and builders run out, too: no farms while homes wait to be levelled | sites without diggers or builders, homes first |
| Medium homes are the safe choice. Large ones give more people for the same material and room, but come late: only when planned well ahead | time until free carriers reach 0 against the time a large home takes |
| Already short: five to ten small homes beside some medium ones; they empty fastest | free carriers under about 10 and no home nearly ready |
| Jumps are foreseeable: the near rocks are used up and the next are far, fish travels from the coast to the mountain, a lot of industry gets ready in the same minute | before a step begins: people it needs, plus carriers for its goods |
| Build industry in steps, not all at once | split a stage when it needs more people than are free |
| A storage that is switched on for something that lies about everywhere takes up to 64 carriers at once | build and open it early, or only with 80 free carriers |

**For the plans:** before each stage, *people needed = workers of its buildings + about two carriers for each building*. If fewer are free, homes come first.
Our own computer players look only at the free carriers of the moment (`wants_people` in `needs.rs`), not at what the next stage will need.
Wanted by the founders: never fewer than 20 free, better 50.
