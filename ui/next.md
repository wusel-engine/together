# What is open for the menus and the interface of IV

28 December 2026. For the founder's Claude: the founder decides, you draw and let them try, the maintainer builds what is clear at once. Rules: [guidelines.md](guidelines.md),
options: [options-iv.md](options-iv.md), facts about the originals: [originals.md](originals.md). First a picture or a page to click through, code after the founder's yes.

**This list is handed over (28 December): menus and interface of IV are yours from now on.** What the maintainer had begun is finished and comes with release 0.5.4882: the tabs, goods and statistics of the
original again; the lower sign opens the menu, the computer the settings; a right click on the small map shows it large; one black window for messages and chat, × and larger beside each other in its corner, the
line for writing always there in multiplayer; clear letters with a dark edge; the statistics over the running match with strength first; "Gebäude" for every building; hints only after 0.7 seconds.
After that the maintainer only repairs faults there and says so before.

**First: the catalogue of the interface** ([catalog.md](catalog.md)), before the installation (#12). Then the points below, in the order the founder says.

## To draw and try

1. **Saving in a wide window** (founder, 28 December): as wide as the lobby, with the plain list of the Gold Edition: names below each other, one field for the name, save, load, delete. The settings and
   everything else of that kind go into the computer. The menu behind the lower sign then only has the ways out: go on, give up, leave. Begin with [draft/match-menu.html](draft/match-menu.html): open it in a
   browser, everything can be clicked, the colours are placeholders. Still to be decided there: where saving is opened (the draft: a line in the computer, and F5 as a quick way), and whether loading asks first.
2. **Larger menus where they help** (founder: "größere Menüs wie dieses hier, dort wo sinnig"): the model is the goods window of the original, 400 x 330 on green stone: four rows, a fine line between them, the
   number below each picture. Candidates: saving, settings, the group overview. Not: a building's panel.
3. **Numbers**: which letter they have below goods and in the statistics. Three to compare, each at 1024 x 768 and 1920 x 1080: the original's, ours in bold with a dark edge (now), a narrow one.
4. **Order of the tools** in the toolsmith's list. Now it is the original's. A proposal by need: axe, saw, pickaxe, hammer, shovel, rod, scythe. One switch or none: the founder says.
5. **Hints as a question at the first start**: "Where shall hints stand? At the pointer (as proposed) / at the lower right." One question, two pictures, no more. What is important stands in the interface itself; hints only explain.
6. **Giving up in multiplayer**: today: menu, leave, give up. The founder also thinks of the chat, e.g. a line "/aufgeben" that asks once. Draw both.
7. **Profile: the founder said yes to the draft** (28 December: "top, passt"). [draft/profile.html](draft/profile.html): picture and name, numbers for each game, the last matches, three achievements the player picks. Please make it
   the page in the game, in the style of IV. What it can show today comes from `crates/wusel-menu/src/pages/online.rs` and `crates/wusel-menu/src/world.rs`; what is missing there, write into the pull request as a list and I fill it. Whoever has no
   account sees the page with the numbers of this device.
8. **My friends** (founder, the same minute): draw and build it to match the profile. The data is there (`online::friends` in `crates/wusel-engine/src/online.rs`): name, online or not, what they play, the match they are in with
   map and places (only with a "Join" when their version fits: `FriendRoom::playable`), requests to and from us, our own code. Order: who plays and can be joined, who is online, the rest. A press on a name opens the profile.
   At most: name, one line what they do, one button. Adding goes with a name or a code in one field. There is no picture of a friend in the data yet: say if you want it, then I ask for it at the service.

## Words

As the founder proposed, still to be confirmed. The same word everywhere, in both our texts:
Gebäude (never Haus) · Wohnhaus · Baustelle · Träger · Arbeiter · Soldat Stufe 1 bis 3 · Waren · Lagerplatz · Arbeitsbereich · Effizienz · Kampfkraft · Gruppe.
"Free settlers" are all carriers without the reserve that is set, every place shows this same number. It is the original's: carriers on their way with goods count as well (seen in 16 pictures of the original: always all minus
the reserve, whatever they do).

## How to look at it

    wusel-engine <map> --shot out.png --size 1920x1080 --center X,Y      # a picture without a window
    WUSEL_DEBUG_CLICKS="40,300;r60,40"      # clicks before the picture; r: with the right button
    WUSEL_DEBUG_HOVER="120,400"             # the pointer rests there
    WUSEL_DEBUG_CONTEXT=BUILDING_SAWMILL    # opens this building's panel
    cargo run -p wusel-menu --example pictures -- out/ result paper de      # pages of our own menu with sample data

The panel is `crates/wusel-engine/src/ui/`: `match_page.rs` (menu of the match), `news.rs` (messages and chat), `panels.rs` (all pages of the panel), `told.rs` (the "?"). A picture with the game's graphics never goes
into this repository: post it on Discord, or say how to make it.
