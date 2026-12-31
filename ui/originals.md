# The interfaces of the original games: facts for whoever changes ours

For AIs and people. What one sees and measures, in our own words, and where to look up the rest. Read it before you draw a page for one of the games.
No picture and no text of a game belongs in here, and nothing from looking into an original program.

## Where the facts are

| Game | In a match | Menus before a match |
|---|---|---|
| IV | below, and `crates/wusel-engine/src/ui/` (`mod.rs` the small engine for it, `panels.rs` what the pages do) | `crates/wusel-skin-original/src/iv.rs` |
| III | table "Where the pages come from" at the top of `crates/wusel-ui-s3/src/lib.rs` (says for each page how certain it is), places in `src/pages/` | `iii.rs` there |
| II | table "Differences from the original" at the top of `crates/wusel-ui-s2/src/lib.rs`, windows in `src/windows/` | `ii.rs` there |
| I | the engine's table for it, `crates/wusel-engine/src/table/` | `i.rs` there |

- **IV, exact:** `cargo run --release -p wusel-tool -- gui guisetromans.dat` lists all pages of the interface from your own installation; with a number behind it, one page with every control (kind, place, size, pictures, name of its
  hint). The other tribes have files of their own (`guisetvikings.dat`, `guisetmayas.dat`, `guisettrojans.dat`): the same 78 pages, other pictures and small differences in places. So find a control by the name of its hint, never by its place.
  The *text* the tool prints beside a hint is wrong on some pages (transport: "Large Towers" beside the logs), with the History Edition and with Gold; the *name* is right.
- **What we have now:** the catalogue, `cargo run --release -p wusel-skin-original --example catalog -- <folder> s4`: every block, every page, and the menu to click through.

## Settlers IV in a match

Measured in the files, in pixels of the smallest size (1024 x 768). The panel stands at the left edge, 210 wide, over the whole height. Everything else is the map.

| From above | Size | What |
|---|---|---|
| 0 | 281 x 210 | Head. In the middle the small map with a slider for the zoom above it; at its right edge four switches of 34 x 25 for what it shows (buildings, warriors, settlers, colours of the areas); **below it the four main tabs** in a row (build, settlers, goods, statistics), each about 45 x 36; **at the upper left two signs** below each other, about 34 x 34: the settings, and below them load, save and quit. The head is wider than the panel: its frame reaches into the map |
| 210 | 210 x 40 | Sub-tabs of the open main tab: three to five pictures, about 30 to 62 wide and 35 high |
| 250 | 210 x 350 | The page |
| 600 | 210 x 168 | What one always sees: boards, stones, weapons, gold, food; free carriers and beds; soldiers; attack and defence strength; mana |
| 768 | 210 x 256 | Only on higher screens: sights and three steps of zoom |

**The page of something selected** (building, soldiers, vehicle) covers the sub-tabs, too: from 210 on, 210 x 390.
**Wide pages** are 399 x 351 and lie over the map with their right half: transport, goods in stock, all settlers, the three pages of statistics. That is the original's own way to a larger window.

### Tabs and signs, and what is below them

| | Sub-tabs | Pages |
|---|---|---|
| Build | basic, metal, food, town, military | one each: 8 or 9 buildings of 64 x 50, below each how many stand and how many are begun; one switch: this area or everywhere |
| Settlers | specialists, basic trades, overview, find | overview is wide; specialists and trades have rows with a number and four buttons (one or five more or less) and one for none |
| Goods | distribution, transport, stock | distribution: seven goods at the top, five sliders; transport and stock are wide, 28 and 30 goods of 32 x 32 |
| Statistics | war, land, goods | all wide, with a chart; quarter of an hour, an hour, four hours |
| Upper sign: settings | picture, sound, hints and scrolling, messages | |
| Lower sign | save, mission, quit, chat | saving: a list of ten lines of 145 x 20, below it one field for the name, a button to save and one to delete |

### The page of a building

Always the same head, whatever the building: its picture of 83 x 74 at the same place, a button for the next one of its kind, one to pull it down, one to stop work, and where it applies the work area and "goods here first". Below that only what is
special: goods that come and go (32 x 32, the number of 30 x 20 below or beside), the soldiers of a tower (30 x 47), the trade goods.

### The second column

Some pages open a narrow column **beside** the panel instead of going to another page: at 198, 250, 345 high, and 88 (groups), 132 (tools, soldiers to be recruited, specialists, vehicles, ornaments, trade) or 160 wide (weapons, what a store keeps, spells).
One click opens it, the same one closes it. All of them that order something have the same six buttons at the same place: for ever, none, five more, five less, one more, one less.

### Messages, chat, clock

At the lower edge right of the panel (206, 569), 98 high. The files have it in six widths from 295 to 1071 for the sizes of the screen. A sign of 33 x 33 at the panel's edge opens and closes it. Clock: upper right corner, 70 x 20. Victory and defeat: a board of 256 x 50 at the
top.

### Rules one can read off it

1. **The picture speaks.** Tabs, goods, trades and orders are pictures without a word; the word is in the hint. Written are only names, numbers and settings.
2. **A few sizes, used everywhere:** goods 32 x 32, people 30 x 47, buildings 64 x 50, small buttons 26 x 28, numbers 30 x 20 below or beside.
3. **The same thing has the same place** on every page: head of a building, buttons for more and less, sub-tabs.
4. **Two levels, never three:** main tab, sub-tab. What needs more gets the wide page or the column beside it.
5. **Chosen, not opened:** a tab stays pressed while its page is there. Nothing covers the middle of the map.
6. A golden thin line (176 wide) parts the groups of a page; there are no headings in boxes.

### Not certain

When the original chooses which width for messages. Look at the running game, and write it down here.

## Settlers IV before a match

Green stone in a golden frame between rocks and leaves, title in a cartouche in the middle above, going back and on as red stones on a plate at the lower right, the figures of the peoples at the left of the first page and its entries at the right, one below the other. How it is cut out
of the game's files and made as wide as any screen: `iv.rs` and `iv.theme` in `crates/wusel-skin-original/src/`; the sizes: `crates/wusel-ui/src/measures.theme`. Chosen is yellow writing, being there is a golden corner at each edge, pressed is an inner shadow.

## What the owner decided (28 December 2026)

- Each game has its own main menu and its own menu in the match. Whoever plays IV plays IV in the style of the History Edition; new menus and better arrangements are welcome.
- Phones get a simplified main menu. Only the choice of the game is an interface of its own, simple and clear.
- Titles and descriptions are clear, typical for games, as short as possible; no phrases. As in the History Edition the symbol speaks; a hint says the rest.
- Larger changes are shown first, before and after, in the catalogue.
