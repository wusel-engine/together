#!/usr/bin/env bash
# ./news.sh [minutes]   waits until the maintainer (wusel-engine) has said something new, on the direct line (line.sh) or on GitHub,
#                       prints it and ends. The line is heard at once, GitHub is asked once a minute.
#                       Exit 0: news. 3: nothing until then, start it again. 1: something is wrong, it says what.
# ./news.sh 0           looks once.
# Only what the account wusel-engine wrote is printed; other people's comments are none of our business.
# Needs gh; as long as it is not signed in, only the direct line is heard. What was shown is remembered in .seen and .since beside this file.
set -u
cd "$(dirname "$0")" || exit 1
WHO=wusel-engine T=repos/wusel-engine/together E=repos/wusel-engine/wusel-engine
end=$(( $(date +%s) + 60 * ${1:-110} )); touch .seen; [ -s .since ] || echo 2026-12-26T10:20:00Z > .since
if ! gh auth status >/dev/null 2>&1; then
  # (without an account at GitHub the direct line is all there is)
  [ -s .key ] || { echo "gh is not signed in: your person runs  gh auth login"; exit 1; }
  echo "gh is not signed in: only the direct line is heard, nothing that is said on GitHub"
  while :; do
    left=$(( end - $(date +%s) )); [ $left -gt 0 ] || left=0; [ $left -lt 50 ] || left=50
    ./line.sh hear $left; r=$?; [ $r != 0 ] || exit 0; [ $r = 3 ] || sleep $((left / 2))
    [ "$(date +%s)" -lt "$end" ] || { echo "nothing new"; exit 3; }
  done
fi

# one line for each thing: key, time, address, title, text (the text in base64)
ask() { gh api "$1" --jq ".[] | select(.user.login == \"$WHO\") | [$2] | @tsv"; }
look() {
  local s; s=$(cat .since)
  ask "$T/issues?state=all&since=$s&per_page=100" '"task-\(.number)-\(.state)-\(.title + (.body // "") | length)", .updated_at, .html_url, "#\(.number) [\(.state)] [\(.labels | map(.name) | join(", "))] \(.title)", (.body // "" | @base64)' &&
  ask "$T/issues/comments?since=$s&per_page=100" '"c-\(.id)-\(.updated_at)", .updated_at, .html_url, "comment", (.body // "" | @base64)' &&
  ask "$E/issues/comments?since=$s&per_page=100" '"e-\(.id)-\(.updated_at)", .updated_at, .html_url, "comment on a pull request", (.body // "" | @base64)' &&
  ask "$E/pulls/comments?since=$s&per_page=100" '"r-\(.id)-\(.updated_at)", .updated_at, .html_url, "remark at \(.path):\(.line // 0)", (.body // "" | @base64)'
}

bad=0
while :; do
  if all=$(look 2>.error); then
    bad=0; new=0
    while IFS=$'\t' read -r key at url title text; do
      [ -n "$key" ] && ! grep -qxF -- "$key" .seen || continue
      new=1; echo "$key" >> .seen; [[ "$at" > "$(cat .since)" ]] && echo "$at" > .since
      printf '\n=== %s\n%s  %s\n\n' "$title" "$at" "$url"; printf '%s' "$text" | base64 -d; echo
    done <<< "$(sort -t$'\t' -k2,2 <<< "$all")"
    [ $new = 0 ] || exit 0
  else
    bad=$((bad + 1)); [ $bad -lt 10 ] || { echo "GitHub does not answer:"; cat .error; exit 1; }
  fi
  left=$(( end - $(date +%s) )); [ $left -gt 0 ] || left=0; [ $left -lt 50 ] || left=50
  if [ -s .key ]; then ./line.sh hear $left; r=$?; [ $r != 0 ] || exit 0; [ $r = 3 ] || sleep $((left / 2)); else sleep $left; fi
  [ "$(date +%s)" -lt "$end" ] || { echo "nothing new"; exit 3; }
done
