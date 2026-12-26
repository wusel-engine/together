#!/usr/bin/env bash
# ./test.sh [filter]    builds the checkout in engine/ as our own test builds are and runs all its tests with your games.
#                       filter: only crates whose name has this in it, for example  ./test.sh wusel-game
# Where the games are: put the lines you need into games.sh beside this file (it stays on your computer):
#   export WUSEL_DATA='C:/Program Files (x86)/Ubisoft/Ubisoft Game Launcher/games/thesettlers4'     Settlers IV
#   export WUSEL_DATA_S1=… WUSEL_DATA_S2=… WUSEL_DATA_S3=…                                          Settlers I, II, III
# Without them the tests that need a game skip themselves. The games are only read.
# Everything is written to logs/<commit>.txt; at the end stands what failed.
set -u
cd "$(dirname "$0")" || exit 1; top=$PWD; mkdir -p logs; [ ! -f games.sh ] || . ./games.sh
[ -n "${WUSEL_DATA:-}" ] || echo "(no games.sh: only the tests that need no game)"
cd engine || { echo "no engine/ here, see CLAUDE.md, First start"; exit 1; }
commit=$(git rev-parse --short HEAD); [ -z "$(git status --porcelain)" ] || commit=$commit-changed
log=$top/logs/$commit${1:+-$1}.txt
export WUSEL_UPDATES=off WUSEL_OPTIMISED=1 CARGO_INCREMENTAL=0 RUST_LOG=error
what=(--workspace --exclude wusel-engine-android --exclude wusel-warpzone-android)
if [ -n "${1:-}" ]; then what=(); for d in crates/*"$1"*; do what+=(-p "$(basename "$d")"); done; fi
start=$(date +%s)
cargo test --release "${what[@]}" --lib --bins --tests --no-fail-fast \
  --config profile.release.overflow-checks=true --config profile.release.debug-assertions=true \
  --config 'profile.release.package."*".overflow-checks=false' --config 'profile.release.package."*".debug-assertions=false' > "$log" 2>&1
code=$?
echo "commit $commit, $(uname -s) $(uname -m), $(( ($(date +%s) - start) / 60 )) minutes, exit $code, log: $log"
grep -E '^error(\[|:)' "$log" | sort | uniq -c | head -20
echo "passed: $(grep -cE '^test .* \.\.\. ok$' "$log"), failed:"
grep -E '^test .* \.\.\. FAILED$' "$log" | sort -u
grep -E "panicked at" -A3 "$log" | head -60
exit $code
