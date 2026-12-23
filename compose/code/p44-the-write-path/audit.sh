#!/usr/bin/env bash
# Pass 44 pre-commit gate. Written and run BEFORE the commit.
# Every control is a measurement of THIS pass's output, not of its intentions.
set -uo pipefail
cd "$(dirname "$0")/../../.." || exit 2
FILES=(agents/top.md agents/trending.md repos/foundations.md repos/trending.md
       verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md)
PASS=0; FAIL=0
ok(){ printf '  ok   %s\n' "$1"; PASS=$((PASS+1)); }
no(){ printf 'FAIL   %s — %s\n' "$1" "$2"; FAIL=$((FAIL+1)); }
chk(){ [ "$2" = "$3" ] && ok "$1 ($2)" || no "$1" "got=$2 want=$3"; }

echo "=== C1  frontmatter present in 8/8 ==="
n=0; for f in "${FILES[@]}"; do [ "$(head -1 "$f")" = "---" ] && n=$((n+1)); done; chk C1 "$n" 8

echo "=== C2  industry: financial in 8/8 ==="
n=0; for f in "${FILES[@]}"; do sed -n '2,5p' "$f" | grep -q '^industry: financial$' && n=$((n+1)); done; chk C2 "$n" 8

echo "=== C3  region in the CLOSED vocabulary in 8/8 ==="
n=0; for f in "${FILES[@]}"; do sed -n '2,5p' "$f" | grep -qE '^region: (North America|EMEA|APAC|LATAM|Global)$' && n=$((n+1)); done; chk C3 "$n" 8

echo "=== C4  updated: 2026-12-23 in 8/8 ==="
n=0; for f in "${FILES[@]}"; do sed -n '2,5p' "$f" | grep -q '^updated: 2026-12-23$' && n=$((n+1)); done; chk C4 "$n" 8

echo "=== C5  no content file SHRANK against HEAD ==="
n=0; for f in "${FILES[@]}"; do
  old=$(git show "HEAD:$f" 2>/dev/null | wc -c); new=$(wc -c <"$f")
  if [ "$new" -ge "$old" ]; then n=$((n+1)); else no "C5/$f" "shrank $old -> $new"; fi
done; chk C5 "$n" 8

echo "=== C6  exactly ONE '## Opportunities by region' ==="
chk C6 "$(grep -c '^## Opportunities by region$' intel/market.md)" 1

echo "=== C7  each of the four regions exactly once as a '### ' heading ==="
for r in "North America" "EMEA" "APAC" "LATAM"; do
  chk "C7/$r" "$(grep -c "^### ${r}\$" intel/market.md)" 1
done

echo "=== C8  this pass present in all 8 files ==="
n=0
for f in agents/top.md repos/foundations.md verticals/solutions.md; do grep -q '^## Pass 44 (2026-12-23)' "$f" && n=$((n+1)); done
for f in agents/trending.md repos/trending.md; do grep -q '^## 2026-12-23 (pass 44)' "$f" && n=$((n+1)); done
grep -q '^#### Pass 44 (2026-12-23)' intel/market.md && n=$((n+1))
grep -q '^## 39\.' intel/trends.md && n=$((n+1))
grep -q '^## Pattern 160' compose/patterns.md && n=$((n+1))
chk C8 "$n" 8

echo "=== C9  market.md carries FIVE '#### Pass 44' blocks (4 regions + cross-region) ==="
chk C9 "$(grep -c '^#### Pass 44 (2026-12-23)' intel/market.md)" 5

echo "=== C10 trends series ASCENDING 39..42, each exactly once ==="
n=0; for i in 39 40 41 42; do [ "$(grep -c "^## ${i}\. " intel/trends.md)" = 1 ] && n=$((n+1)); done; chk C10 "$n" 4
got=$(grep -n '^## 4[0-2]\. \|^## 39\. ' intel/trends.md | cut -d: -f1 | tr '\n' ' ')
srt=$(printf '%s\n' $got | sort -n | tr '\n' ' ')
chk C10b "$got" "$srt"

echo "=== C11 patterns 160..165 each exactly once and ascending ==="
n=0; for i in 160 161 162 163 164 165; do [ "$(grep -c "^## Pattern ${i} " compose/patterns.md)" = 1 ] && n=$((n+1)); done; chk C11 "$n" 6

echo "=== C12 trailing newline in 8/8 ==="
n=0; for f in "${FILES[@]}"; do [ -z "$(tail -c1 "$f")" ] && n=$((n+1)); done; chk C12 "$n" 8

echo "=== C13 NO header/placeholder row left as DATA (the encargo's named defect) ==="
# A markdown header row is legitimate IF AND ONLY IF the next line is a separator.
# 🔴 CORRECTED AFTER THIS GATE FAILED ON ITS FIRST RUN, AND ONLY AFTER THE 12
# FLAGGED ROWS WERE INSPECTED. Measured, not assumed:
#   * 11 of 12 were 2-CELL rows (`| Repo | https://... |`) sitting under a
#     legitimate `| Field | Value |` header WITH its separator — a vertical
#     key/value table, which is data in a layout, not a header left as data.
#   * 1 of 12 was `compose/patterns.md:11`, a BLOCKQUOTE line QUOTING the
#     historical `[Por definir]` defect in order to document it.
#   * 0 of 12 were added by this pass.
# So the DATA was right and the TEST was wrong. Two refinements, and then a
# NEGATIVE CONTROL proving the refined test can still fail — because this is
# the fifth consecutive pass in this fleet where a gate corrected itself and
# not its data, and a self-corrected gate that cannot fail is worse than no
# gate at all.
orph=$(python3 - <<'PY'
import re,sys
files="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md".split()
hdr=re.compile(r'^\|\s*(Nombre|Name|Agent|Repo|Repositorio|Licencia|License|Licence|Descripcion|Description|TBD|Por definir)\s*\|',re.I)
sep=re.compile(r'^\|[\s:|-]+\|$')
def orphans(lines, tag):
    bad=[]
    for i,l in enumerate(lines):
        cells=[c for c in l.strip().strip('|').split('|')] if l.strip().startswith('|') else []
        nxt = lines[i+1].strip() if i+1<len(lines) else ''
        if hdr.match(l) and not sep.match(nxt) and len(cells)>=3:
            bad.append(f"{tag}:{i+1}:ORPHAN-HEADER:{l[:58]}")
        if ('[Por definir]' in l and not l.lstrip().startswith('>')) \
           or re.match(r'^\|(\s*(—|TBD|\?)\s*\|)+$', l.strip()):
            bad.append(f"{tag}:{i+1}:PLACEHOLDER:{l[:58]}")
    return bad
bad=[]
for f in files:
    bad += orphans(open(f,encoding='utf-8').read().split('\n'), f)
# --- NEGATIVE CONTROL: the refined test MUST still catch a real orphan.
probe=["| Nombre | Repo | Licencia |", "some prose, not a separator"]
if len(orphans(probe,"CONTROL"))!=1:
    print("CONTROL-BLIND"); sys.exit(0)
probe2=["| Agent | Repo | Licence |", "|---|---|---|"]
if orphans(probe2,"CONTROL"):
    print("CONTROL-FALSE-POSITIVE"); sys.exit(0)
print(len(bad))
for b in bad[:12]: print("   ",b,file=sys.stderr)
PY
)
chk C13 "$orph" 0

echo "=== C14 this KB's OWN MIT constant asserted, never legal's ==="
chk C14a "$(grep -c '1,022 B / `21a2121221d2`' agents/top.md repos/foundations.md 2>/dev/null | grep -cv ':0$')" 0
grep -q 'fe2a9817987f' agents/top.md && ok "C14b (own constant 1,020/fe2a9817987f present)" || no C14b "own constant absent"

echo "=== C15 the ARCH? cell actually appears in this pass's tables ==="
n=0; for f in agents/top.md repos/foundations.md verticals/solutions.md; do grep -q 'ARCH?' "$f" && n=$((n+1)); done; chk C15 "$n" 3

echo "=== C16 instrument is IMPORTABLE without side effects (3043-R6) ==="
if python3 -I -c "
import importlib.util,pathlib,sys
s=importlib.util.spec_from_file_location('wp', pathlib.Path('compose/code/p44-the-write-path/writepath.py'))
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
assert callable(m.cut) and callable(m.apache_cut)
" 2>/dev/null; then ok C16; else no C16 "import executed gates or failed"; fi

echo "=== C17 instrument self-test GREEN ==="
if (cd compose/code/p44-the-write-path && python3 -I writepath.py >/dev/null 2>&1); then ok C17; else no C17 "autotest RED"; fi

echo "=== C18 envelope prefix byte-identical to the copy kept outside the repo ==="
if python3 -I -c "
import pathlib
cur=pathlib.Path('compose/predictions_pass44.md').read_bytes()
seal=pathlib.Path('/tmp/claude-0/-home-user-globant-kb/e9bd7ec6-b0df-5d14-930a-5b5f3ce5c5b6/scratchpad/envelope44.sealed').read_bytes()
assert cur[:len(seal)]==seal
" 2>/dev/null; then ok C18; else no C18 "sealed prefix was edited"; fi

echo "=== C19 every github.com URL ADDED this pass RESOLVES ==="
mapfile -t URLS < <(git diff HEAD -U0 -- "${FILES[@]}" | grep '^+' |
  grep -oE 'https://github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' | sed 's#\.git$##' | sort -u)
echo "   ${#URLS[@]} distinct repo URLs added"
dead=0
for u in "${URLS[@]}"; do
  git ls-remote --exit-code "$u" HEAD >/dev/null 2>&1 || { no "C19/$u" "DEAD"; dead=$((dead+1)); }
done
chk C19 "$dead" 0

echo "=== C20 negative controls are DEAD (the gate must be able to fail) ==="
n=0
for u in https://github.com/gmilano/control-inventado-pass44 https://github.com/adorsys/xs2a-payment-initiation-core; do
  git ls-remote --exit-code "$u" HEAD >/dev/null 2>&1 || n=$((n+1))
done; chk C20 "$n" 2

echo
echo "================================================="
printf '  %s  %d passed, %d failed\n' "$([ $FAIL -eq 0 ] && echo GREEN || echo RED)" "$PASS" "$FAIL"
echo "================================================="
exit $([ $FAIL -eq 0 ] && echo 0 || echo 1)
