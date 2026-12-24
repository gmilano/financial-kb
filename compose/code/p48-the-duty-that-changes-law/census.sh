#!/usr/bin/env bash
# Repo census with an explicit denominator per probe.
# Prints: <count> TAB <probe> TAB <top repo> TAB <stars> TAB <what it is>
# A zero is published as a zero; it is a measurement, not a gap in the script.
set -uo pipefail
for q in "$@"; do
  out=$(gh api -X GET search/repositories -f q="$q" -f sort=stars -f per_page=3 \
        --jq '[.total_count, (.items[0].full_name // "-"), (.items[0].stargazers_count // 0), (.items[0].description // "-" | .[0:70])] | @tsv' 2>/dev/null)
  [ -z "$out" ] && out=$'ERR\t-\t0\t-'
  printf '%s\t%s\n' "$q" "$out"
  sleep 2
done
