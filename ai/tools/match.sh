#!/usr/bin/env bash
# match.sh <name> <settings A> <settings B> [level 1-3] [map key] [minutes] [seed]
# One match of four computer players on a random map, two with settings A against two with settings B, played twice with
# the seats changed. Settings are `name=value,name=value` (the names are the fields in crates/wusel-game/src/ai/skill.rs);
# `-` means: as they are. What everybody has every five minutes goes to runs/<name>.txt.
#
#   CUP=…/target/release/examples/cup ./match.sh h-A-1 gold_soon=1 - 3 JSHPIIH0
set -euo pipefail
[ $# -ge 3 ] || { sed -n '2,7p' "$0"; exit 1; }
: "${CUP:?set CUP to the program: cargo build --release -p wusel-mind --example cup}"
name=$1 a=$2 b=$3 level=${4:-2} key=${5:-JSHPIIH0} minutes=${6:-61} seed=${7:-}
side() { if [ "$1" = - ]; then echo "own:$level"; else echo "own:$level~$1"; fi; }
[ "$a" != "$b" ] || { echo "both sides are the same"; exit 1; }
# (on this map players 1 and 3 begin beside each other, on the others 1 and 2)
case $key in JSHHVBT0) teams=1,3 ;; *) teams=1,2 ;; esac
export WUSEL_KEYS=$key WUSEL_TEAMS=${TEAMS:-$teams} WUSEL_PEACE=${PEACE:-60} WUSEL_TRACE=5
[ -z "$seed" ] || export WUSEL_SEED=$seed
mkdir -p "${RUNS:-runs}"
"$CUP" "$(side "$a")/0" "$(side "$b")/same" 1 100 "$minutes" "$level" "${GOODS:-3}" 2 > "${RUNS:-runs}/$name.txt" 2>&1 || {
  echo "$name: cup has stopped, ${RUNS:-runs}/$name.txt says why:"; grep -m1 -A1 panicked "${RUNS:-runs}/$name.txt" || tail -3 "${RUNS:-runs}/$name.txt"; exit 1; }
