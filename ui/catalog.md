# The catalogue of the interface

Founder's order of 28 December 2026, important, **before** the installation (theme 0). For development only: no player sees it. One page that shows every building block of our interface, by itself,
in the look of each game, and says in a few lines how to add one in the original's style.

## What it is for

Who changes a menu sees at once which block exists already, where else it is used and what it looks like in I, II, III and IV. Nothing is drawn twice, nothing looks different on two pages.

## What it shows

1. **The menus in front of a match** (`crates/wusel-ui`, pages in `crates/wusel-menu`): every block, every state (usual, chosen, pressed, locked, focus), in the look of I, II, III, IV and in ours.
2. **Every page of the menu** once per look, with sample data.
3. **The interface in a match**: first IV (`crates/wusel-engine/src/ui/`), later III (`wusel-ui-s3`), II (`wusel-ui-s2`) and I.

Below every block: its name in the code as `[name]`, the file, which pages use it, and one line what it is for.

## How a block gets in by itself

No list kept by hand. What is there already:

| | Where | |
|---|---|---|
| Content of a page | `enum Body`, `crates/wusel-ui/src/page.rs` | 9: items, pick, options, search, people, party, story, explain, own |
| Single blocks | `enum Kind`, `crates/wusel-ui/src/node.rs` | about 30: switch, slider, choice, field, rows, table, chart, … |
| Pages | `KINDS`, `crates/wusel-menu/src/menu.rs` | 59 |
| Looks | `trait Skin`, `crates/wusel-ui/src/skin.rs` | the original games: `wusel-skin-original/src/{i,ii,iii,iv}.rs` with a `.theme` each |
| Sample data | `wusel_menu::sample` | every page can be drawn without a game |

Proposal: one function that gives an example for each `Kind` and each `Body`, with a `match` without `_`. Then a new block without an example does not compile, and the catalogue is always complete. The
program is an example like `pictures`: `cargo run -p wusel-skin-original --example catalog -- out/catalog`. It writes the pictures and one HTML page with a switch for the look; the originals' pictures come from the
installation of whoever runs it.

**The page with the originals' graphics stays on your own machine**: never into a repository, a release or the website. What goes into the repository is the program that makes it.

## How to extend, to be written into the page itself

Short, one box each, with the file to open:

- **a new block**: when none of the present ones fits (first look at the catalogue); its content in `Kind`, its looks only through the theme, no colour or size in the code;
- **a new page**: content only (`Page`, `Body`), never a word about looks; a game may arrange it in its own way (`Skin::arrange`);
- **a sign or a picture in the original style**: which file of the game it comes from (`wusel-skin-original/src/art.rs`, `stuff.rs`), how a missing one is put together from the original's own pieces (frame, stone,
  letters), and what is not allowed: tracing or shipping an original picture;
- **sizes**: each game's own, those of IV from the History Edition ([guidelines.md](guidelines.md), 2).

## Finished when

- every `Kind`, `Body` and page is there in four looks, without a list kept by hand;
- a new block without an example does not compile (try it once);
- it takes about a minute to make, and the four boxes above are enough to add a block without asking.

Then a pull request to the engine, only the example program, the sample function and one paragraph in `AGENTS.md`. Begin with the menus of IV and show them to the founder before the other three.
