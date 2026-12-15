---
industry: financial
region: Global
updated: 2026-12-15
---

# Pass 39 — sealed predictions (written BEFORE the first search)

**Plane under test: SECURITIES POST-TRADE SETTLEMENT.** ISO 20022 `sese.*`
(securities settlement) and `semt.*` (securities management / statements), plus
the T+1 settlement migration as the regulatory clock on top of it. This plane
was nominated **by name** in the sealed text of pass 38, so it is run first and
unchanged.

## Why this plane, and what it is supposed to kill

Pass 38 killed **H-C (interoperation pressure)** outright — `auth.*` has the
same many-party agreement structure as `pacs.*` and **0 ★** against 913 ★ — and
left **H-D (the open tier tracks the money)** standing on six points. The
sealed instruction was to **attack H-D on its MEASURE**, because "money" is
doing suspiciously much work.

Settlement is the plane that attacks it, because settlement is where the money
is **most extreme and the developer population is most tightly closed**:
quadrillions settle through CSDs annually, and essentially nobody can touch a
settlement message without being a CSD participant or its agent.

The rival hypothesis, stated in full **before** measuring:

- **H-D (commercial volume).** The open tier tracks **how much money rides on
  the bytes.** ⇒ settlement, the highest-value flow in finance, is **fat**.
- **H-E (permissionless access).** The open tier tracks **how many independent
  developers can touch the rail at all without a licence, membership or
  charter.** Money is incidental. ⇒ settlement is **thin**, because the rail is
  permissioned at the door.

H-E is *also* fitted after the fact, and I say so now rather than later: it was
constructed this pass to explain pass 38's wreckage (retail payments fat;
ISO 8583 fat because anyone can write a POS/switch emulator; `auth.*` empty
because only obligated institutions may file, and they buy vendors). **A
hypothesis fitted to five points is not evidence; it is a target.** What makes
this pass worth running is that **H-D and H-E point in OPPOSITE directions on
this plane**, which is the first time any pair in this KB has done so cleanly.

## Standing method fixes from pass 38, discharged here

Pass 38 scored **9 HIT / 0 FAIL** and recorded that as a **warning**: the
frontiers had been set where the author already knew the answer. Two binding
fixes follow it, and both are discharged in this envelope:

1. **Separability before magnitude** (pass 38 defect 1). `auth.*` was neither
   "comparable" nor "a desert" — it was **NON-SEPARABLE**, existing only as a
   subdirectory of payment libraries, and the sealed dichotomy had no slot for
   that. So `39-P1` asks whether on-plane substrate exists **as its own object**
   and is scored **before** any magnitude is quoted.
2. **Four predictions, not nine**, each with a frontier where I genuinely do
   not know the answer. Regional coverage is still **measured and published** as
   a deliverable obligation, but it is **NOT scored as a prediction this pass** —
   the LATAM axis line has HIT five consecutive times and re-sealing it would be
   exactly the padding the 9/9 warning names.

## Definitions, fixed now so they cannot drift afterwards

- **On-plane, purpose-built** = a repo whose **name or description names
  securities settlement / custody / CSD / `sese` / `semt` / T+1 specifically**.
  A general ISO 20022 library that happens to include `sese.*` in a full message
  catalogue is **coverage, not purpose-built**, and counts only to the
  separability test and the alternative frontier.
- **Baseline for magnitude** = pass 38's own measurement on the same KB by the
  same method: **`pacs`/`pain`/`camt` purpose-built = 913 ★ across 21 verified
  repos.** Using this KB's own prior number is what makes the ratio meaningful.
- **Verified** = `git ls-remote --exit-code`, with **2 real / 2 invented
  controls run BEFORE any verdict**. Licences are read by **fetching and
  hashing the file**, never from API metadata.

| ID | Prediction | HIT frontier | FAIL frontier | Why it is worth losing |
|---|---|---|---|---|
| `39-P1` | **SEPARABILITY, SCORED FIRST.** I predict `sese.*`/`semt.*` substrate is **NON-SEPARABLE** — it exists only inside general ISO 20022 message libraries and inside FIX/FpML tooling, with no repo built for settlement messaging as such. | **0 purpose-built repos at ≥ 10 ★** | **≥ 1 purpose-built repo at ≥ 10 ★** | This is the fix for pass 38's worst defect, run as a prediction instead of discovered by accident. If it FAILs, the plane has a separable object nobody in this KB has written down — which is a better outcome than my being right. |
| `39-P2` | **THE DISCRIMINATOR: H-D vs H-E, opposite directions on one plane.** I predict **H-E (thin)** — i.e. I predict the hypothesis this KB has carried for six points is WRONG. | **H-E survives: on-plane ★ < 10 % of the 913 ★ baseline (< 91 ★)** | **H-D survives: ≥ 50 % (≥ 457 ★)** | The **10–50 % band is declared INDETERMINATE in advance and will NOT be reinterpreted afterwards.** Settlement carries more money than any other flow in finance; if H-D is right at all, it is right here. |
| `39-P3` | **THE SPLIT INSIDE SETTLEMENT — the line most likely to die.** H-E predicts the open substrate for settlement is not absent but **DISPLACED**: it sits in DLT / tokenised-securities settlement, which is permissionless by construction, not in the CSD corner. H-D predicts no such split, since both sides carry institutional money. | **DLT-side on-plane ★ ≥ 5 × CSD-side on-plane ★** | **< 5 ×** | A second, independent cut at the same H-D/H-E split in the same pass. I do not know this number and the 5 × frontier is set where I cannot guess the side. **If `P2` and `P3` disagree, H-E is in trouble on its first outing — which is the point of running it the pass it is born.** |
| `39-P4` | **MECHANISM NAMED IN ADVANCE, all three halves** (the `P8` pattern has burned five passes; pass 38 named one right for the first time and still got a mechanism wrong inside a line that was not about mechanisms). **(a)** `semt` is contaminated by a **TURKISH HOMOGRAPH** — *semt* = district/quarter — making it the **SECOND Turkish instance** of the homograph kind after `emir`, i.e. a reproduction of an existing kind, not a sixth kind. **(b)** `sese` is contaminated by the **given-name / handle** kind. **(c)** `T+1` is **structurally unsearchable** because the index strips operator characters, so `t+1` and `t1` cannot address the concept at all. | **all three halves right** | **any half wrong** | Naming the kind *and* claiming it is a REPRODUCTION rather than a new kind is the risky form: a sixth kind would be the easy, unfalsifiable write-up. |

## Standing instrument rules carried in (constraints, not predictions)

1. `curl -sI` is **PROHIBITED as an existence gate** — 5 passes, now a blanket
   403. Existence comes from `git ls-remote --exit-code` with real/invented
   controls first.
2. `gh api repos/{owner}/{name}` is **DENIED by this session's scope** — all
   metadata via `search/repositories` with `repo:owner/name`.
3. **Every proportion ships with its absolute MASS FLOOR** and with the number
   under the alternative frontier (`3040-R5`, `3041-R2`).
4. **A zero without a positive control is a confession of blindness**
   (`3041-R4`).
5. **`grep` this KB before publishing any census** (`3041-R3`), indexed by token
   genericity (`37.7`) **and by suffix tokenisation** (pass 38 defect 2).
6. Licences read by **fetching and hashing**, title line in both spellings and
   copyright line stripped, then the WORDS cut (`36.6`, `37.3`, `38-P3`).
7. **Zero third-party code executed. Zero outward actions.**
8. **Append-only** on both trending logs; **zero deletions** other than the
   `updated:` frontmatter line.
9. **Separability before magnitude** (pass 38 defect 1) — discharged by `39-P1`.

---

# SCORING — written after the measurements, against the sealed text above

**Seal:** `2a5a2179af31c140132951dfdf6da4b13e02631de7f1fe9a44b45bf687d66415`,
7,951 B, written `2026-12-15T19:34:54Z`, **before the first search of this
pass**. Re-verified with `cmp` against a copy held outside the repository
immediately before this section was appended.

| ID | Verdict | Measured |
|---|---|---|
| `39-P1` | ❌ **FAIL — and the failure is the most useful result of the pass** | Sealed **NON-SEPARABLE** (0 purpose-built repos at ≥ 10 ★). Measured **2 above the frontier**: `pstodulka/swift-parser` **27 ★ MIT** (ISO 15022 parser) and `APshenkin/swift-mock` **10 ★ MIT** (ISO 15022 network emulator), inside a purpose-built side of **12 verified repos / 51 ★**. 🔴 **Cause, and it is mine: my sealed definition enumerated `sese` / `semt` / T+1 / custody / CSD and FORGOT ISO 15022 — the predecessor standard that still carries most securities settlement traffic today.** The plane is **separable**; `auth.*` was not. ⇒ **Two planes that both look "empty" from a magnitude figure have structurally different emptiness, and only the separability-first method distinguishes them.** The method fix from pass 38 paid by producing a FAIL on its first run, which is exactly what it was for. |
| `39-P2` | ✅ **HIT — H-D is dead** | Sealed **H-E (thin, < 10 % of the 913 ★ baseline)**. Measured **51 ★ / 913 ★ = 5.6 %**. **Securities settlement carries more value than any flow in finance and has one eighteenth of retail payments' purpose-built substrate.** 🔴 **Alternative frontier, published not reinterpreted:** counting coverage libraries that merely include `sese.*`/`semt.*` (`prowide-core` 296, `prowide-iso20022` 239, `yudaprama/iso20022` 33) gives **619/913 = 67.8 %**, which is **≥ 50 %, i.e. a clean H-D win.** **The verdict is decided by the purpose-built/coverage definition fixed before the data, and a reader who rejects that definition gets the opposite answer.** 🔴 **Mass floor: the whole CSD side is 51 ★, head 27 ★ — distrust any ratio built on it, including this one.** |
| `39-P3` | ✅ **HIT — robust under both frontiers** | Sealed **DLT-side ≥ 5 × CSD-side**. Measured **705 ★ (15 repos) vs 51 ★ (12 repos) = 13.8 ×**. Under the generous CSD reading (adding the MT↔MX translators, 84 ★): **8.4 ×**, still past the frontier. ⇒ **Settlement's open substrate is not absent, it is DISPLACED to the permissionless side of the same economic activity** — the prediction H-E makes and H-D has no reason to make. |
| `39-P4` | ❌ **FAIL — two of three halves wrong, and the real mechanism is duller than the one I invented** | **(a) WRONG.** I sealed `semt` as a **Turkish homograph**. The Turkish sense exists (`semt mahalle` = 24 results; `ayhanbaris/il-ilce-semt-mahalle-veritabani`, 28 ★) but is **nowhere near dominant**: the head of `semt in:name` (1,178) is **substring matching on `sem`** — `semtools` 1,894 ★, `semtag`, `SemTorch`, `SemTalk`, `semTools` (all *semantic*) — plus **`Semtech`, a company name** (164 results). **(b) WRONG on dominance.** I sealed `sese` as the **given-name/handle** kind; that is present (`Sese-Schneider`, 3 repos) but the head is **`RimoChan/sese-engine` 941 ★, a CJK transliteration (色色 = 51,459 results)**, plus AWS **SES** substring hits. **(c) RIGHT.** `t+1 in:name` = **0** and `t1 in:name` = **58,845** ⇒ **T+1 is structurally unaddressable as a census term.** 🔴 **Bonus contaminant neither half predicted: `semt.002 OR semt.017 OR semt.018` returns university module codes (`SEMTM0024_coursework`), so the dotted-identifier channel is dead for `semt` too** — whereas pass 38 found it worked for `auth.016`. |

**2 HIT · 2 FAIL — and this is the right shape**, against pass 38's 9/0 which
was recorded here as a warning that the frontiers had been set where the author
already knew the answer. **Both failures were failures of VOCABULARY, not of
arithmetic**, and both produced knowledge the hits did not.

## Three instrument defects, declared unprompted (`2054-R6`)

1. 🥇 **The sealed definition is now the dominant error source in this KB, twice
   running.** Pass 38's frontier could not express its answer; pass 39's
   definition **omitted the predecessor standard that carries the traffic**
   (ISO 15022) while enumerating the successor's message names. 📌 **Fix, stated
   so the next pass can execute it: before sealing any plane defined by a
   STANDARD, list the standard it REPLACED and the standard it is MIGRATING TO,
   and include both in the definition or exclude them in writing.**
2. 🔴 **A census head told me the wrong thing about contamination because I read
   the head and not the shape.** `semt`'s head is `sem`-substring, which I would
   have seen by comparing `semt in:name` (1,178) against `semtools`/`semtech`
   counts **before** theorising. I theorised first. 📌 **Count the candidate
   contaminants before naming the mechanism, not after.**
3. 🔴 **`gh api repos/{owner}/{name}` remains DENIED to this session's scope**,
   and this pass found the case where that hurts: **`openbq-org/OpenBB` (76,381 ★)
   is one character off `OpenBB-finance` and neither the direct endpoint (denied)
   nor `repo:OpenBB-finance/OpenBB` (HTTP 422) could clear it.** 🥇 **It was
   cleared by HEAD-commit identity** — old and new paths both at
   `97d575ea360144bafb71e986040f27f9df5d6cef`, repo dated 2020-12-20 ⇒ **rename,
   not squat.** **New standing instrument: HEAD-commit identity is the
   rename-vs-squat discriminator for a session with no direct metadata endpoint.**

## Licence constant — out-of-sample result and a specified fix

Recipe fixed in advance (strip title line in both spellings + copyright line,
then the WORDS cut): **`1,020 B` / `fe2a9817987f` in 10 of 11** MIT files
fetched. **The one miss is explained to the byte:**
`afrail-inc/afrx-security-token` measures **`1,028 B` / `9e06052eb381`** because
it uses **typographic quotes** — U+201C ×2 and U+201D ×2, 2 extra bytes each,
**8 bytes exactly** — where the canonical text uses ASCII `"`. ⇒ **The WORDS cut
is invariant to line rewrap and trailing whitespace but NOT to Unicode
punctuation substitution.** 📌 **Fix for pass 40, specified so it needs no
judgement: apply `unicodedata.normalize("NFKC", text)` and fold U+2018/19/1C/1D
to ASCII quotes before the cut; the prediction is 11/11.**

## Nomination for pass 40, sealed now

**H-E (the open tier tracks permissionless access) now stands on two tests in
one pass and must be ATTACKED, not confirmed.** The plane that breaks it is one
where **access is wide open and the substrate is nonetheless absent**, because
H-E has no account of that case. The candidate is **retail insurance** — in
particular **motor and home claims**: anyone may write an insurance quoting or
claims app, there is no membership at the door, consumer volume is enormous, and
**this KB has never measured it.** If H-E is right the substrate is fat; if it
is thin, then permissionless access is **necessary but not sufficient**, and the
missing term is something like *whether an outsider can obtain the DATA*, which
would be a genuinely third hypothesis rather than a patch.

📌 **Three binding carry-ins for pass 40, in order of how much they cost when
skipped:** (1) **per defect 1, name the replaced and successor standards of any
plane defined by a standard, in the sealed text**; (2) **per defect 2, count
candidate contaminants before naming a census mechanism**; (3) **per the licence
section, run the NFKC-folded WORDS cut and predict 11/11.** 📌 **Keep four
predictions. The 2/4 shape is the target, not the 9/0.**
