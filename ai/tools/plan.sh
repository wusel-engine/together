#!/usr/bin/env bash
# plan.sh <plan> <tribe> [level 1-3] [minutes]
# A plan (ai/plans/<plan>.json) against our own computer players of the same tribe, on the four maps with UBO's numbers, rich mountains and
# the most goods ("UBO HGHG"). Tribes: 0 Romans, 1 Vikings, 2 Mayans, 4 Trojans. The partner of each plays another tribe.
#
#   CUP=…/target/release/examples/cup ./plan.sh romans 0        then: ./army.py runs/plan-romans-*.txt
#
# NUMBERS=- plays with the original's numbers, JOBS=4 more maps at a time.
set -euo pipefail
[ $# -ge 2 ] || { sed -n '2,8p' "$0"; exit 1; }
: "${CUP:?set CUP to the program: cargo build --release -p wusel-mind --example cup}"
here=$(cd "$(dirname "$0")" && pwd)
export plan=$1 tribe=$2 level=${3:-3} minutes=${4:-61} runs=${RUNS:-$PWD/runs} CUP
mkdir -p "$runs"
[ "${NUMBERS:-}" = - ] && unset NUMBERS || export WUSEL_NUMBERS=${NUMBERS:-$here/ubo-hghg.txt}
cd "$here/../plans"
one() {
  case $1 in JSHHVBT0) teams=1,3 ;; *) teams=1,2 ;; esac
  WUSEL_KEYS=$1 WUSEL_TEAMS=$teams WUSEL_PEACE=60 WUSEL_TRACE=5 "$CUP" "$plan.json:$level/$tribe" "own:$level/same" 1 100 "$minutes" "$level" 3 2 \
    > "$runs/plan-$plan-$1.txt" 2>&1 && echo "$plan $1 done" || echo "$plan $1 has stopped, see $runs/plan-$plan-$1.txt"
}
export -f one
printf '%s\n' JSHPIIH0 JSHTH5H0 JSHHVBT0 JSH48370 | xargs -P "${JOBS:-2}" -I{} bash -c 'one {}'
