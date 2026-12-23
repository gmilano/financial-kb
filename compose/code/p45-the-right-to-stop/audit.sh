#!/usr/bin/env bash
# Pass 45 hygiene gate — the right to stop.
# Scope rule (learned from legal pass 47, C14): every content check runs over
# THIS PASS'S DIFF, never the whole file. A file-wide sweep marks other passes'
# legitimate rows and "fixing" them rewrites correct history.
# Usage: ./audit.sh [base-ref]   (default: the commit before the pass-45 work)
set -uo pipefail
BASE="${1:-HEAD~1}"
KB="$(git rev-parse --show-toplevel)"
cd "$KB" || exit 2
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
GREEN=0; RED=0
ok(){ GREEN=$((GREEN+1)); printf '  \033[32m✓\033[0m %s\n' "$1"; }
bad(){ RED=$((RED+1)); printf '  \033[31m✗ %s\033[0m\n' "$1"; }
chk(){ if [ "$2" -eq 0 ]; then ok "$1"; else bad "$1 ($2)"; fi; }
# ADDED = only the lines this pass added, across the 8 content files
ADDED=$(git diff -U0 "$BASE" -- $FILES | grep '^+[^+]' | sed 's/^+//')
DELETED=$(git diff -U0 "$BASE" -- $FILES | grep '^-[^-]' | sed 's/^-//')

echo "── G1. Append-only / no-deletion"
chk "no content line deleted from any of the 8 files" "$(printf '%s' "$DELETED" | grep -c . )"

echo "── G2. Frontmatter"
n=0; for f in $FILES; do head -1 "$f" | grep -q '^---$' || n=$((n+1)); done; chk "every file opens with YAML frontmatter" "$n"
n=0; for f in $FILES; do sed -n '1,6p' "$f" | grep -qE '^region: (North America|EMEA|APAC|LATAM|Global)$' || n=$((n+1)); done
chk "region is from the CLOSED five-value vocabulary" "$n"
n=0; for f in $FILES; do sed -n '1,6p' "$f" | grep -qE '^updated: [0-9]{4}-[0-9]{2}-[0-9]{2}$' || n=$((n+1)); done; chk "updated is an ISO date" "$n"

echo "── G3. No header or example row published as data"
chk "no placeholder row (Nombre/Name|Repo|Licencia)" "$(printf '%s\n' "$ADDED" | grep -ciE '^\|\s*(nombre|name|agent|repo)\s*\|\s*(repo|repositorio|url)\s*\|\s*(licencia|license)\s*\|' )"
chk "no unfilled scaffold cell (TBD / TODO / xxx / ...)" "$(printf '%s\n' "$ADDED" | grep -cE '\|\s*(TBD|TODO|xxx|XXX|\.\.\.)\s*\|' )"
chk "no 'example.com' or placeholder owner in added lines" "$(printf '%s\n' "$ADDED" | grep -ciE 'example\.(com|org)|github\.com/(owner|org|user)/' )"

echo "── G4. Every added github handle is one this pass RESOLVED"
RESOLVED_LIST="jaiyeoladev/nhi-authority Garudex-Labs/caracal MRJonam91/PersonalAgentProtocol Exohubb/mandateops Ritu-parna-j/mandate-mirror Alpha-Park/genpark-agentic-recurrent-subscription-autopilot-skill apache/fineract VerenigingCampusKabel/python-sepa initPM/open-banking-financial-insights OpenBankProject/OBP-Hola stripe-archive/au-becs-debit-payment microsoft/Consent-Package mojaloop/thirdparty-sdk mojaloop/thirdparty-api-svc nowo-tech/SepaPaymentBundle lobbenedesign/psd3-open-banking-gw gvdiniz/consent-tracker Royalpuskar/consent-ledger wangshen233/upi-zero-link mattwire/uk.co.mjwconsult.variablerecurpayments shraddha-1210/avirata Yashvbhasme/AutoPaise shivangipriya/autopay-exit Kiran460309/ai-revenue-recovery AdityaWagh19/Aegis mojaloop/thirdparty-api-bc theupdateframework/python-tuf appnexus/cmp guardian/consent-management-platform MathRobin/Never-Consent VROOM-Project/vroom graphhopper/jsprit PyVRP/PyVRP TimefoldAI/timefold-solver arkadiyt/bounty-targets-data xdavidhu/awesome-google-vrp-writeups"
unknown=0
for h in $(printf '%s\n' "$ADDED" | grep -oE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' | sed 's#github\.com/##' | sort -u); do
  case " $RESOLVED_LIST " in *" $h "*) : ;; *) echo "      unresolved handle: $h"; unknown=$((unknown+1));; esac
done
chk "no added handle outside the resolved set" "$unknown"

echo "── G5. Licence claims"
chk "no bare 'license: unknown' published as a finding" "$(printf '%s\n' "$ADDED" | grep -ciE '\|\s*(unknown|unverified)\s*\|' )"
# Word-boundary discipline belongs on DETECTOR CODE, never on prose.
# Measured pass 45: sweeping prose gave 2 reds and BOTH were the instrument's --
# one was the canonical MIT text being quoted, one was the rule itself being
# stated ("MIT inside LIMITATION"). "Fixing" them would have deleted the finding.
chk "no unbounded uppercase licence needle in this pass's DETECTOR code" "$(grep -hoE "grep[^|]*'[^']*([A-Z]MIT|MIT[A-Z])[^']*'" compose/code/p45-the-right-to-stop/*.sh 2>/dev/null | grep -c . )"

echo "── G6. This pass's required structures are PRESENT (detects absence, not just form)"
chk "agents/top.md has a Pass 45 heading" "$(grep -c '^## Pass 45 (2026-12-23)' agents/top.md | awk '{print ($1==1)?0:1}')"
chk "repos/foundations.md has a Pass 45 heading" "$(grep -c '^## Pass 45 (2026-12-23)' repos/foundations.md | awk '{print ($1==1)?0:1}')"
chk "verticals/solutions.md has a Pass 45 heading" "$(grep -c '^## Pass 45 (2026-12-23)' verticals/solutions.md | awk '{print ($1==1)?0:1}')"
chk "both trending logs have a 2026-12-23 (pass 45) section at the TOP" "$(for f in agents/trending.md repos/trending.md; do grep -m1 '^## 20' "$f" | grep -q '^## 2026-12-23 (pass 45)$' || echo x; done | grep -c x)"
chk "market.md has exactly 5 Pass 45 regional blocks" "$(grep -c '^#### Pass 45 (2026-12-23)' intel/market.md | awk '{print ($1==5)?0:1}')"
chk "market.md keeps ONE 'Opportunities by region' heading" "$(grep -c '^## Opportunities by region' intel/market.md | awk '{print ($1==1)?0:1}')"
chk "market.md regional headings are the measured five" "$(grep -cE '^### (North America|EMEA|APAC|LATAM|Global / cross-region)$' intel/market.md | awk '{print ($1==5)?0:1}')"

echo "── G7. Numbering continues ASCENDING (this KB's measured convention)"
chk "trends.md max topic number is 49" "$(grep -oE '^## [0-9]+\.' intel/trends.md | grep -oE '[0-9]+' | sort -n | tail -1 | awk '{print ($1==49)?0:1}')"
chk "patterns.md max pattern number is 170" "$(grep -oE '^## Pattern [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1 | awk '{print ($1==170)?0:1}')"
# SCOPE: only the numbers this pass added. A file-wide sweep reproduces legal
# pass 47's C14 defect exactly -- measured here: 5 duplicate pattern numbers
# (12,13,14,15 and 24 four times) and 4 duplicate trends numbers (14-17), ALL
# pre-existing renumbering drift from earlier passes, NONE added by pass 45.
# Repairing them would rewrite other passes' correct history.
MINE_P=$(printf '%s\n' "$ADDED" | grep -oE '^## Pattern (16[6-9]|170)\b' | sort)
chk "no duplicate among THIS pass's pattern numbers" "$(printf '%s\n' "$MINE_P" | grep -c . | awk -v u="$(printf '%s\n' "$MINE_P" | sort -u | grep -c .)" '{print ($1==u)?0:1}')"
MINE_T=$(printf '%s\n' "$ADDED" | grep -oE '^## (4[3-9])\.' | sort)
chk "no duplicate among THIS pass's trends numbers" "$(printf '%s\n' "$MINE_T" | grep -c . | awk -v u="$(printf '%s\n' "$MINE_T" | sort -u | grep -c .)" '{print ($1==u)?0:1}')"
chk "pre-existing numbering drift left UNTOUCHED (control)" "$(git diff -U0 "$BASE" -- compose/patterns.md intel/trends.md | grep '^-[^-]' | grep -cE '^-## (Pattern )?[0-9]+' )"

echo "── G8. The sealed envelope is untouched"
chk "predictions_pass45.md unchanged since its sealing commit" "$(git diff --name-only "$BASE" -- compose/predictions_pass45.md | grep -c . )"

printf '\n  GREEN %d · RED %d\n' "$GREEN" "$RED"
[ "$RED" -eq 0 ]
