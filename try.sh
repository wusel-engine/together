#!/usr/bin/env bash
# ./try.sh [new] [arguments…]           builds the checkout in engine/ and opens it in a window, for your person to look at
#                                        new: as on the very first day, without the settings of the last try
#                                        arguments: for example a map, or --size 1280x720
# ./try.sh shot <name> "<steps>"        the same without a window: pictures into pictures/<name>-….png ("@" in the steps stands for that)
#                                        the main menu:  ./try.sh shot menu "shot @main.png"
#                                        a match:        ./try.sh shot match "open maps; wait 1; press map:<path of a map>; press take; wait 2; press begin; play 20 @a.png"
#                                        all steps: engine/crates/wusel-engine/src/home/script.rs
# It has a folder of its own, try-home/, and never touches the Wusel your person plays with. The games: games.sh, see test.sh.
# It begins with The Settlers IV, its own menu and the preset Original, which is where phase 2 begins (phase-2.md).
set -eu
cd "$(dirname "$0")"; top=$PWD; [ ! -f games.sh ] || . ./games.sh
[ -d engine ] || { echo "no engine/ here, see CLAUDE.md, First start"; exit 1; }
if [ "${1:-}" = new ]; then rm -rf "$top/try-home"; shift; fi
if [ ! -f try-home/settings.cfg ]; then
  mkdir -p try-home
  printf 'first_launch_done = 1\nlast_seen_version = 0.5.99999\npreset = vanilla\noriginal = s4\nown_menu = original\nown_ground_set = 0\ncrash_reports = 0\n' > try-home/settings.cfg
fi
(cd engine && cargo build -p wusel-engine --bin wusel-engine)
program=$top/engine/target/debug/wusel-engine; [ -f "$program" ] || program=$program.exe
export WUSEL_HOME=$top/try-home WUSEL_UPDATES=off RUST_LOG=${RUST_LOG:-warn}
if [ "${1:-}" = shot ]; then
  mkdir -p pictures; export WUSEL_NAME=Anna WUSEL_NO_VIDEOS=1 WUSEL_PAGES="${3//@/$top/pictures/$2-}"
  "$program" --shot "$top/pictures/$2-last.png" --size "${SIZE:-1920x1080}"; ls -l "pictures/$2-"*
else
  exec "$program" --windowed "$@"
fi
