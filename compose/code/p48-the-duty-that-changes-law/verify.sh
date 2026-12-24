#!/usr/bin/env bash
# Channel note measured in pass 48: `gh api repos/{owner}/{repo}` is DENIED for
# every repository not attached to this session, so stars / badge / default
# branch / pushed_at / archived are NOT reachable there. They ARE reachable via
# `search/repositories` with a `repo:` qualifier. `curl -sI` is 403 for
# everything (13th consecutive pass), so existence comes from `git ls-remote`.
set -uo pipefail
D="$(cd "$(dirname "$0")" && pwd)"
# raw.githubusercontent.com is CASE-SENSITIVE. The 13-spelling list used
# earlier in this pass lacked LICENSE.TXT (upper extension) and reported a
# FALSE ABSENCE for lballabio/QuantLib, which serves exactly that name.
# 22 spellings now. A probe that can invent an absence is worse than no probe.
SPELLINGS="LICENSE LICENSE.md LICENSE.txt LICENSE.TXT LICENSE.rst LICENCE LICENCE.md LICENCE.txt LICENCE.TXT License License.txt License.md license license.txt license.md COPYING COPYING.txt COPYING.TXT LICENSE-MIT LICENSE-APACHE NOTICE"
printf 'repo\texists\tstars\tbadge\tbranch\tpushed\tarch\tfile\tbytes_verdict\tbytes\tsha12\tnote\n'
for slug in "$@"; do
  if git ls-remote --exit-code "https://github.com/$slug" >/dev/null 2>&1; then exists=EXISTS; else exists=NO-SUCH-SLUG; fi
  meta=$(gh api -X GET search/repositories -f q="repo:$slug" \
         --jq '.items[0] | [(.stargazers_count|tostring),(.license.spdx_id // "NONE"),.default_branch,.pushed_at[0:10],(.archived|tostring)] | @tsv' 2>/dev/null)
  # A search 422 means the SLUG is not in the search index — it NEVER means the
  # repo is absent (pass 50 of `legal`, and OpenBB-finance/OpenBB here, which
  # ls-remote resolves and raw serves). Collapse it to a short token.
  case "$meta" in *'Validation Failed'*|'') meta=$'SEARCH-422\tSEARCH-422\tmain\t?\t?';; esac
  stars=$(echo "$meta"|cut -f1); badge=$(echo "$meta"|cut -f2)
  br=$(echo "$meta"|cut -f3);    pushed=$(echo "$meta"|cut -f4); arch=$(echo "$meta"|cut -f5)
  [ -z "$br" ] || [ "$br" = "null" ] && br=main
  found=""; cut=""
  for b in "$br" main master develop; do
    for f in $SPELLINGS; do
      # v2: fetch to a FILE, never to a shell variable. Command substitution
      # strips every trailing newline, which silently made each byte count
      # 1 short (Apache read 11,356 against a canonical 11,357) and would have
      # corrupted every cross-pass byte comparison in this KB.
      tmp=$(mktemp)
      if curl -sfL --max-time 20 -o "$tmp" "https://raw.githubusercontent.com/$slug/$b/$f" 2>/dev/null && [ -s "$tmp" ]; then
        found="$f@$b"; cut=$(python3 -I "$D/licence.py" < "$tmp"); rm -f "$tmp"; break 2
      fi
      rm -f "$tmp"
    done
  done
  [ -z "$found" ] && { found="NONE/22sp x4br"; cut=$'ABSENT\t0\t-\tno licence file at any spelling on any branch tried'; }
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$exists" "$stars" "$badge" "$br" "$pushed" "$arch" "$found" "$cut"
  sleep 2
done
