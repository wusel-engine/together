#!/usr/bin/env bash
# plan.sh <tribe> <plan>[~lever=value,…]…
# Plans (ai/plans/<plan>.json) against our own computer players of the same tribe, with UBO's numbers, rich mountains and the most goods ("UBO HGHG").
# Tribes: 0 Romans, 1 Vikings, 2 Mayans, 4 Trojans. The partner of each plays another tribe. Levers are the numbers in the engine's skill.rs.
#
#   export CUP=…/target/release/examples/cup
#   ./plan.sh 0 romans "romans~diggers=20,builders=22"        then: ./army.py runs/plan-romans*.txt
#
# From outside (as they stand if you say nothing):
#   KEYS="JSHPIIH0 JSHTH5H0 JSHHVBT0 JSHKFBH0"   maps        SEEDS="7 1234"   chance        LEVEL=3   1 to 3
#   MIN=61   minutes        PEACE=90   minutes of peace        JOBS=2   matches at a time        NUMBERS=-   the original's numbers
set -euo pipefail
[ $# -ge 2 ] || { sed -n '2,13p' "$0"; exit 1; }
: "${CUP:?set CUP to the program: cargo build --release -p wusel-mind --example cup}"
[ -x "$CUP" ] || { echo "no program at $CUP"; exit 1; }
here=$(cd "$(dirname "$0")" && pwd)
CUP=$(cd "$(dirname "$CUP")" && pwd)/$(basename "$CUP")
export tribe=$1 LEVEL=${LEVEL:-3} MIN=${MIN:-61} PEACE=${PEACE:-90} runs=${RUNS:-$PWD/runs} CUP
shift
mkdir -p "$runs"
[ "${NUMBERS:-}" = - ] && unset NUMBERS || export WUSEL_NUMBERS=${NUMBERS:-$here/ubo-hghg.txt}
cd "$here/../plans"
one() { # <plan[~levers]> <map> <seed>
  file=${1%%~*} levers=
  [[ $1 == *~* ]] && levers="~${1#*~}"
  case $2 in JSHHVBT0) teams=1,3 ;; *) teams=1,2 ;; esac
  WUSEL_SEED=$3 WUSEL_KEYS=$2 WUSEL_TEAMS=$teams WUSEL_PEACE=$PEACE WUSEL_TRACE=5 "$CUP" "plan:$file.json:$LEVEL$levers/$tribe" "own:$LEVEL/same" 1 100 "$MIN" "$LEVEL" 3 2 \
    > "$runs/plan-$1-$2-$3.txt" 2>&1 && echo "$1 $2 $3 done" || echo "$1 $2 $3 has stopped, see $runs/plan-$1-$2-$3.txt"
}
export -f one
for k in ${KEYS:-JSHPIIH0 JSHTH5H0 JSHHVBT0 JSHKFBH0}; do for p in "$@"; do for s in ${SEEDS:-7 1234}; do printf '%s %s %s\n' "$p" "$k" "$s"; done; done; done \
  | xargs -P "${JOBS:-2}" -L 1 bash -c 'one "$0" "$1" "$2"'
