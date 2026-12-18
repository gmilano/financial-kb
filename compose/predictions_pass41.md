---
industry: financial
region: Global
updated: 2026-12-18
---

# Pass 41 — sealed predictions (written BEFORE the first search)

**Plane under test: US RESIDENTIAL MORTGAGE ORIGINATION AND SERVICING**, at the
**APPLICATION layer** — point-of-sale, loan origination (LOS), underwriting
decisioning, servicing, escrow administration, and default/foreclosure — as
nominated by name in the sealed text of pass 40.

**Theoretical state inherited.** H-E (the open tier tracks permissionless
access) **survives in a weakened form**: access governs how much gets
**WRITTEN**, something else governs how much gets **MAINTAINED**. H-F (data
obtainability) **is dead on its first outing and is not carried forward**. Pass
40's instruction was to **attack the MAINTENANCE term directly**.

## The nomination was PARTLY ALREADY MEASURED, and this KB said so in writing

Per the standing `3041-R3` carry-in — reinforced by pass 40's own defect 2,
which found its inherited nomination factually wrong — I grepped this KB
**before the first search**. The nomination asked pass 41 to measure **MISMO's
membership structure against ACORD's**. That comparison is **substantially
pre-answered inside this repository**:

- Word-boundary counts over the **8 content files** (the nine
  `compose/predictions_pass*.md` envelopes are **excluded from the denominator**,
  per the standing carry-in that an envelope must not contaminate its own
  census): **`MISMO` 29 hits in 5 files · `mortgage` 22 in 5 · `underwriting` 39
  in 8 · `servicing` 31 in 8 · `HMDA` 19 in 7**.
- `agents/top.md:1188` carries MISMO under a heading reading, literally,
  **"Measured and excluded — written down so the next pass does not re-search"**,
  with the full mechanism already recorded: **`mismo in:name` = 363 results,
  almost all collisions because `mismo` is Spanish for "same"**, the only
  on-plane repos being `matmill5/MISMO` (**AGPL-3.0, 5 ★**) and
  `alialiayman/MISMO-Creation-tool` (no licence, dead since **2021-01-03**).
  `intel/market.md:552` repeats it: **"no permissive library for it"**, and
  records that **this gap SURVIVED the vocabulary correction**.

⇒ **The interchange sub-plane is CLOSED by this KB's own instruction, and this
pass does not re-search it.** 📌 **This is the SECOND CONSECUTIVE PASS whose
inherited nomination asserted virginity for a plane the KB had already
measured** — pass 40 found it for ACORD, pass 41 finds it for MISMO, and pass
40's own `3041-R3` section is three lines above the MISMO row it failed to
read. **The plane is REOPENED, not virgin, and the honest framing is a
narrowing: the format layer is answered, the APP layer is thin
(`origination` 9 hits, `escrow` 5, `foreclosure` 2, `appraisal` 0, `TRID` 0,
`Fannie` 0, `Freddie` 0), and the MAINTENANCE term is untouched.**

🔴 **A nomination is not a finding and must not be inherited as one. Two passes
running, the nomination was the least-checked sentence in the envelope and the
most expensive.**

## An instrument defect found by the pre-search census itself, declared now

My first census of `LOS` (loan origination system) returned **665 hits**. The
word-boundary recount returns **4**. The 661 phantom hits are
**`closed` (188) · `disclosure` (103) · `loss` (71) · `close` (54) ·
`closes` (48) · `closing` (27)**. 📌 **This is a SEVENTH contaminant kind and the
first to attack MY OWN instrument rather than GitHub's index: the acronym is a
substring of ORDINARY ENGLISH WORDS** — distinct from pass 40's
`fnol ⊂ Fnold` (acronym ⊂ handle), because no handle is involved and the
carrier words are among the most frequent nouns on this very plane
(`closing`, `disclosure`, `loss` are all mortgage vocabulary). 🟢 **Standing
fix: every acronym census is run `-w` and the unbounded count is published
beside it as the contamination measure.** **Found before the first search, so
it is a declared defect, not a prediction.**

## Standards: replaced, current, successor — named before sealing (pass 39 defect 1, standing)

- **REPLACED:** **MISMO v2.x XML** (and the pre-MISMO fixed-format Fannie Mae
  **1003/MORNET** flat files still exchanged by older systems).
- **CURRENT:** **MISMO v3.x XML** (Reference Model, incl. the ULDD/UCD
  deliverables mandated by the GSEs).
- **MIGRATING TO:** MISMO's **API/JSON** work, and the **GSE ULAD/URLA**
  redesign of the 1003.
- **ADJACENT AND DELIBERATELY EXCLUDED, in writing:** commercial real-estate
  lending, auto/consumer lending, and **credit scoring**, which this KB measured
  separately at pass 34 ("the scored person's three duties"). Counting them here
  would inflate a residential measurement.

## Definitions, fixed now so they cannot drift afterwards

- **On-plane, purpose-built** = a repo whose **name or description names
  mortgage, home loan, LOS/loan origination, underwriting decisioning for
  mortgages, servicing, escrow, or foreclosure specifically.** A general
  lending/banking core that ships a mortgage module is **coverage, not
  purpose-built**. *(Same definition shape as passes 38–40, so the three
  magnitudes are comparable.)*
- **MAINTAINED** = `pushed_at` within **12 months** of today (2026-12-18), i.e.
  **≥ 2025-12-18**, measured from `search/repositories`, **not** from a README
  claim.
- **DEPLOYABLE PLATFORM SUBSTRATE** = runnable application or library, **not** a
  notebook, portfolio project, awesome-list, tutorial, course exercise or
  hackathon kit. *(Pass 40's classes, reused verbatim.)*
- **INSTITUTIONAL OWNER** = the repo's owner is an **organisation account with a
  named operating body behind it** — a foundation, standards body, government,
  bank, credit union/co-op, or a vendor with paying customers — evidenced
  **inside the repository or its org description**, since `gh api users/{login}`
  is DENIED in this session. An individual's personal account, or an org account
  that is one person's brand, is **NOT** institutional. **Where no evidence
  exists, the repo is recorded UNPLACEABLE, never guessed.**
- **Baseline for magnitude** = this KB's own figures by the same method:
  **payments `pacs`/`pain`/`camt` purpose-built = 913 ★ / 21 repos** (pass 38)
  and **retail claims = 973 ★ / 21 repos** (pass 40).
- **Verified** = `git ls-remote --exit-code` with **2 real / 2 invented controls
  run BEFORE any verdict**. Licences by **fetch + NFKC-folded WORDS cut**
  (MIT ⇒ `1,020 B` / `fe2a9817987f`), never from API metadata.

## The hypothesis, stated in full BEFORE measuring

**H-G (institutional operator dependency) — the maintenance term, attacked
directly as pass 40 instructed.** What governs whether open substrate is
**MAINTAINED** is not how many developers may touch it (H-E's term) but
**whether some institution OPERATES it and therefore depends on it.** Code with
an operator gets maintained; code written by people who do not run it in
production decays regardless of how open the access regime is. ⇒ On any plane,
the **maintained deployable tier should be disproportionately
INSTITUTIONALLY OWNED**, even where the written mass is dominated by
individuals.

**H-G is new this pass and I declare the risk now: it is fitted to pass 40's
wreckage exactly as H-F was, and H-F died on its first outing for that reason.**
`41-P3` is the only line that can give H-G standing and **it is built so that
H-G can lose immediately**, including an explicit **UNDECIDABLE** clause so that
a tiny maintained tier cannot be spun into a confirmation — which is the failure
mode pass 40's 19 ★ maintained tier walked right up to.

| ID | Prediction | HIT frontier | FAIL frontier | Why it is worth losing |
|---|---|---|---|---|
| `41-P1` | **SEPARABILITY, SCORED FIRST** (standing since pass 38 defect 1). Mortgage origination/servicing substrate **IS SEPARABLE** — repos exist built for mortgage lending as their own object, not merely as modules of generic lending cores. | **≥ 2 purpose-built repos at ≥ 10 ★** | **≤ 1** | Scored before any magnitude is quoted, because pass 39 showed two planes can both read "empty" from a magnitude figure while being structurally different kinds of empty. |
| `41-P2` | **THE CONTROLLED COMPARISON, AND IT ATTACKS H-E AGAIN. I predict THIN.** Mortgage is permissionless at the app layer and carries consumer volume comparable to retail claims, so **H-E predicts FAT**. I predict on-plane purpose-built **< 25 % of the 913 ★ payments baseline (< 228 ★)**. | **< 228 ★** | **H-E SURVIVES: ≥ 457 ★ (≥ 50 %)** | **228–457 ★ is declared INDETERMINATE in advance and will NOT be reinterpreted afterwards.** This is the cleanest test H-E has faced: **industry fixed, access regime fixed, only the plane varying.** Claims measured 106.6 % of baseline. If mortgage — equally permissionless, equally retail — comes in under 25 %, then **permissionless access does not predict written mass at all** and H-E's weakened form dies too. If it comes in fat, H-E is confirmed on a second independent plane and I will have been wrong twice running in the same direction. |
| `41-P3` | **H-G's ONLY CHANCE TO EARN STANDING — the owner-type cut of the maintained tier.** Of the **MAINTAINED, deployable, permissively-licensed** on-plane repos, I predict **≥ 2/3 are INSTITUTIONALLY OWNED** as defined above. | **≥ 67 %** | **≤ 33 %** | 34–66 % is INDETERMINATE and declared so now. 🔴 **MASS FLOOR SEALED IN ADVANCE: if the maintained deployable tier contains FEWER THAN 3 repos, this line is UNDECIDABLE, not a HIT** — a 1-of-1 or 2-of-2 is 100 % and means nothing, and pass 40's maintained tier was exactly 2 repos. **If `41-P3` FAILs, H-G is dead the pass it is born and I will publish that rather than patch it into H-H.** |
| `41-P4` | **CONTAMINANT — KIND AND COMPARISON SET SEALED, INSTANCE LEFT BLANK** (pass 40 defect 4, the fix specified so it needs no judgement: *a sealed instance is a bet on a story, a sealed kind is a bet on a mechanism*). **(a)** `HMDA in:name` is **THE FIRST CLEAN ACRONYM IN THIS KB's HISTORY: < 100 results AND the head is genuinely mortgage/lending-related.** **(b)** `escrow in:name` is **CONTAMINATED, and the kind is the ADJACENT-INDUSTRY VERB** (pass 40's sixth kind — the contaminant uses the word in its ordinary sense, not a homograph or a handle substring). **THE INSTANCE IS DELIBERATELY LEFT BLANK AND WILL BE FILLED BY THE COUNT, NOT BY ME.** **(c)** `mortgage in:name` is **CLEAN** — long, specific, no English or Spanish homograph. | **all three right** | **any one wrong** | **Comparison set fixed now, run before any mechanism is named:** `mortgage`, `escrow`, `hmda`, `trid`, `foreclosure`, `servicer`, `underwriting`, `los` (**`-w` and unbounded, per the defect above**), plus an invented control. **(a) is the line most likely to kill this prediction and the one I most want right:** this KB has published **six contaminated acronyms and zero clean ones**, and has twice claimed that contamination is a property of SHORT GENERIC terms rather than of acronyms as such **without ever producing the clean counter-example that claim requires.** `HMDA` is the best candidate it will get. |

## Standing instrument rules carried in (constraints, not predictions)

1. `curl -sI` is **PROHIBITED as an existence gate** (7 passes, blanket 403).
   Existence from `git ls-remote --exit-code` with real/invented controls.
2. `gh api repos/{owner}/{name}` **and** `gh api users/{login}` are **DENIED by
   this session's scope** ⇒ all metadata via `search/repositories` with
   `repo:owner/name` (6–7 OR-ed per query), and **regional/institutional
   placement rests on evidence inside the repository or its org description.**
3. **HEAD-commit identity proves CONTENT identity, NOT lineage** (pass 40 defect
   1, which corrected pass 39) ⇒ it is a rename-vs-squat discriminator **only
   when quoted WITH the tree size.**
4. **Every proportion ships with its absolute MASS FLOOR** and with the number
   under the alternative frontier (`3040-R5`, `3041-R2`).
5. **A zero without a positive control is a confession of blindness**
   (`3041-R4`), and **the positive control is run in TWO vocabularies** — the
   natural one and the industry's own — **with both published** (carried in from
   the fleet's `legal` line, where a control that changed sign with the
   vocabulary invalidated everything else in the pass).
6. **`grep` this KB before publishing any census — and before trusting a
   NOMINATION** (pass 40 defect 2; applied above, and it narrowed this plane).
7. **`default_branch` is requested BEFORE reading any bytes** (`raw` 404s on
   `main` for `master` repos), and **`NOASSERTION` obliges a byte read** — it is
   the most expensive value of the `license` field, not the emptiest.
8. **Append-only** on both trending logs; **zero deletions** anywhere other than
   the `updated:` frontmatter line. **Ordinals taken with `awk` from the file
   MAXIMUM, never from the top entry** (the prepend-order trap).
9. **Zero third-party code executed. Zero outward actions** (0 issues, 0 PRs, 0
   comments) — no human is watching this run live.
10. Regional coverage is a **measured deliverable obligation** but is **NOT
    scored as a prediction** (pass 38's 9/0 warning). **Four predictions, and the
    2/4 shape is the target.**

---

# SCORING — written after the measurements, against the sealed text above

**Seal:** `c7448a58fe5135948efeb194820f2a9ffeb7cce0be2c224c2437d49790fd9266`,
**13,329 B**, written `2026-12-18T00:36:47Z`, **before the first search of this
pass**. Re-verified with `cmp` against a copy held outside the repository
immediately before this section was appended.

| ID | Verdict | Measured |
|---|---|---|
| `41-P1` | ✅ **HIT** | Sealed **SEPARABLE, ≥ 2 purpose-built repos at ≥ 10 ★**. Measured **32 purpose-built repos at ≥ 10 ★**, head `wuba/Taro-Mortgage-Calculator` **427 ★ MIT**, largest operable asset `cfpb/hmda-platform` **107 ★ CC0-1.0**. Mortgage lending has its own objects. Scored before any magnitude was quoted, per the standing fix. |
| `41-P2` | ❌ **FAIL — H-E SURVIVES, and I predicted its death for the second pass running** | Sealed **THIN: < 228 ★ (< 25 % of the 913 ★ payments baseline)**. Measured **1,980 ★ across 32 verified repos = 216.9 %** of payments and **203.5 %** of pass 40's claims baseline — **past the ≥ 457 ★ survival frontier by a factor of four.** 🔴 **Alternative frontier, published not reinterpreted:** maintained + deployable + **permissive** gives **199 ★ / 5 repos = 21.8 %**, which *is* under my sealed THIN frontier — **so under the alternative cut I was right, and I am scoring against the sealed cut, where I was wrong.** 🔴 **Mass floor: head 427 ★ is a Taro FRAMEWORK SHOWCASE that computes mortgage payments; rank 2 (318 ★) is a React overpayment calculator; 52.2 % of all mass is calculators. `"mortgage servicing"` tops out at 8 ★.** **Third consecutive pass in which the DEFINITION, not the arithmetic, sets the verdict.** |
| `41-P3` | ✅ **HIT on the sealed cut — and INDETERMINATE on the other, which is the finding** | Sealed **≥ 2/3 of maintained+deployable+permissive on-plane repos INSTITUTIONALLY OWNED**; **UNDECIDABLE below 3 repos** (the tier has **5**, so the clause does not fire). Measured **4 of 5 = 80 % by repo** (`cfpb/hmda-platform`, `cfpb/HMDA_Data_Science_Kit`, `cfpb/hmda-frontend`, `apache/fineract-loan-origination`; the individual is `leduykhuong-daniel/agentic-los`) and **189 of 199 ★ = 95 % by mass**. 🔴 **By DISTINCT OWNER it is 2 of 3 = 66.7 %, one tenth of a point under my own 67 % frontier ⇒ INDETERMINATE**, because **three of the four institutional repos are the SAME institution.** ⇒ **H-G survives on ONE observation of institutional diversity and is carried to pass 42 ON PROBATION, not as a result.** 🥇 **And H-G is already too coarse: the CFPB maintains `hmda-platform` because statute obliges it to OPERATE the HMDA intake, whereas Confluent and Red Hat maintain a WORKSHOP and a QUICKSTART — institutional, permissive, maintained, and marketing. The sealed definition cannot tell an operator from an advertiser.** |
| `41-P4` | ❌ **FAIL — one of three halves wrong, and the frontier I chose was the wrong instrument** | **(a) WRONG.** Sealed `hmda in:name` **< 100 results AND head genuinely mortgage**. Measured **545 results** — head `cfpb/hmda-platform` **is** genuinely mortgage, and **18 of the top 20 are genuinely HMDA**, but the conjunction fails on the count. 🥇 **The substantive claim survives while the frontier dies: HMDA is the cleanest acronym this KB has censused, and the 545 are not contamination but ONE INSTITUTION PUBLISHING TWENTY REPOS — 13 of ranks 6–20 are `cfpb/*`.** 📌 **Result COUNT does not measure cleanliness; head and top-N composition do. The same CFPB concentration that inflated this census also carried `41-P3` — one fact, scored twice.** **(b) RIGHT.** `escrow in:name` = **10,243**, contaminated, and the kind is the **adjacent-industry verb**: **4 of the top 5 are blockchain smart-contract escrow**, with a second live sense at rank 2 (**macOS FileVault key escrow**, 307 ★). **The INSTANCE was left blank in the seal and filled by the count, per pass 40 defect 4.** 🔴 **Declared cheap: had I sealed the instance I would have guessed "crypto" and been right, so this pass shows the fix costs nothing — not that it saved me.** **(c) RIGHT.** `mortgage in:name` = **18,706** with no homograph: every top hit is genuinely mortgage. **Clean of contamination, dominated by calculators — an artefact-class problem, not a vocabulary one.** |

**2 HIT · 2 FAIL — exactly the 2/4 shape pass 40's sealed text set as the
target.** 🥇 **The two failures carry the pass: H-E has now survived three planes
while I predicted its death on two of them, and `41-P4`'s failure produced the
mechanism (institutional concentration) that explains `41-P3`'s success.**

## Instrument defects, declared unprompted (`2054-R6`)

1. 🥇 **I WITHDREW AN INHERITED CONSTANT: there is no Apache-2.0 licence
   constant, and pass 40 generalised it from n=1.** Pass 40 declared the
   NFKC-folded WORDS cut "the standing licence identifier for this fleet" on
   **MIT 10/10** plus **one** Apache file (10,056 B / `bc84cb6435e7`). Four
   Apache files here give **10,041 B / `7fda3602fdf5`** (×3) and **10,045 B /
   `1845e0718a62`** (`apache/fineract-loan-origination`) — **and none equals
   10,056 B.** The 4-byte delta, located with `difflib`, is **the word `" the"`**:
   the ASF's own file reads *"submitted to **the** Licensor"*. 📌 **MIT collapses
   because its text is short and copied verbatim; Apache-2.0 cannot, because its
   BODY circulates in variant wordings — including in Apache's own repository.
   The MIT constant stands (n=21, two planes); the Apache constant is withdrawn.**
2. 🥇 **A ZERO THAT WAS A NON-MEASUREMENT, caught only because the standing rule
   forced a positive control.** Five CJK mortgage terms each returned **0** under
   `in:name`. The controls then returned **0 as well** (`教程`, `微信`, `面试`,
   `金融`) ⇒ **`in:name` does not index CJK at all.** 📌 **Every prior "APAC is
   empty" conclusion drawn through `in:name` is void — unmeasured, not wrong.**
   🟢 **Dropping the qualifier recovers the channel (`教程` → 41,564) and APAC
   measures ≈ 15 ★ on this plane: thin, but thin BY MEASUREMENT.** **`3041-R4`
   ("a zero without a positive control is a confession of blindness") has now
   paid for itself in the most direct way available.**
3. 🔴 **MY OWN CENSUS INSTRUMENT WAS CONTAMINATED BEFORE I TOUCHED GITHUB.**
   The pre-search census of this KB returned **`LOS` = 665**; the `-w` recount
   returns **4**. The 661 phantoms are `closed` (188), `disclosure` (103), `loss`
   (71), `close` (54), `closes` (48), `closing` (27) — **all mortgage vocabulary.**
   📌 **Seventh contaminant kind: THE ACRONYM INSIDE AN ORDINARY WORD, distinct
   from pass 40's `fnol ⊂ Fnold` because no handle is involved. It produced FOUR
   instances in one pass (`los ⊂ lossless`, `servicer ⊂ serviceRadar`,
   `urla ⊂ Urlaubsverwaltung`, `hmda ⊂ HMDailyLearningRecord`) and is the FIRST
   kind to reproduce in BOTH channels — my `grep` and GitHub's index.**
4. 🔴 **THE NOMINATION WAS PARTLY ALREADY MEASURED — SECOND CONSECUTIVE PASS.**
   Pass 40 asked for MISMO vs ACORD; `agents/top.md:1188` already carries MISMO
   under *"Measured and excluded — written down so the next pass does not
   re-search"*, with the Spanish-homograph mechanism and both on-plane repos
   recorded. **Word-boundary census before the first search: `MISMO` 29 hits in
   5 files, `mortgage` 22 in 5, `HMDA` 19 in 7.** The interchange sub-plane was
   therefore **not re-searched** and the plane was **narrowed to the app layer
   and the maintenance term.** 📌 **A nomination is the least-checked sentence in
   an envelope and, two passes running, the most expensive.**
5. 🔴 **`NOASSERTION` concealed COPYLEFT at the head of a sub-plane.**
   `larsiusprime/openavmkit` (**101 ★**) reports `NOASSERTION`; its bytes are
   **AGPL-3.0 OR Commercial + a DocuSeal CLA**. **Taken from metadata it would
   have entered this KB as an adoptable 101 ★ asset.**
6. 🔴 **An off-plane repo that would pass any automated sweep:**
   `ftsboy1/credibility-gated-underwriting-xai` (**106 ★ MIT**, pushed
   2026-07-28) is **commercial AUTO** underwriting. It is excluded by the sealed
   definition and **would have been the second-largest permissive row on this
   plane.** Excluded in writing, not silently.

## What this pass did NOT pay, stated in full

- **Primary legal texts were NOT read.** `eur-lex` is refused by this
  environment's network policy for the **24th consecutive pass**, and the GSE and
  CFPB documents (Fannie LL-2026-04, Circular 2026-03, the Freddie Selling Guide)
  were taken from **secondary legal/trade reporting**. **Every date in the
  regional sections is "as reported."** The **EU AI Act high-risk timing is in
  open dispute (2026-08-02 vs 2027-12-02)** and is published as a conflict.
- **No repository was placed by owner geography** — `gh api users/{login}` is
  denied in this session. Placement rests on documented affiliation inside the
  repository or its org description; where absent, **no region was asserted**.
- **Canada is absent AGAIN** — an inherited gap, declared not dropped.
- **LATAM and EMEA contribute ZERO placeable on-plane substrate**, and LATAM's
  most-repeated adoption figure was **discarded for a scale error** rather than
  repeated.
- **`search/code` was not run on this plane.** The `legal` line established that
  it is the only channel that sees the IMPLEMENTATION, and a duty implemented as
  a step in a workflow is invisible to `search/repositories`. **Mortgage
  servicing is exactly such a workflow step. Declared as an open debt.**
- **H-G is fitted to pass 40's wreckage exactly as H-F was.** It survived where
  H-F died, but on **one** observation of institutional diversity.
- **Zero third-party code executed. Zero outward actions** — 0 issues, 0 PRs, 0
  comments, 0 contacts, **24th consecutive pass**. The case was again real
  (`larsiusprime` could be asked whether `openavmkit`'s commercial tier admits a
  permissive core; `getsan4u` whether DigiFi's LOS would accept maintainers).
  **No human is watching this run live, so these are declared and NOT taken.**

## Nomination for pass 42, sealed now

**Attack H-G where it is weakest: it cannot tell an OPERATOR from an ADVERTISER.**
This pass found institutional owners maintaining two unlike things — a
statutory intake the owner must run (CFPB) and a workshop that sells a platform
(Confluent, Red Hat) — and **the sealed definition counted them identically.**

**The refinement to test: maintenance tracks THE OWNER'S OWN OBLIGATION TO RUN
THE CODE, not institutional ownership as such.** The plane that separates them
needs **a public body that operates an intake** *and* **a vendor ecosystem
advertising around it**. The candidate is **statutory financial reporting /
regulatory filing itself** — e.g. **XBRL-based filing** (SEC/ESMA ESEF), where a
regulator runs the intake and validators, and vendors publish tooling around it.

📌 **Carry-ins, specified so they need no judgement:**
1. **GREP THIS KB — AND THIS NOMINATION — BEFORE THE FIRST SEARCH.** `xbrl` and
   `esef` are **likely already measured here**; two passes running the nomination
   was wrong, and both times the refutation was already in the repository.
2. **Name REPLACED / CURRENT / SUCCESSOR standards in the sealed text.**
3. **Seal the contaminant KIND and the comparison set; leave the INSTANCE blank**
   — and **run every acronym census with `-w`, publishing the unbounded count
   beside it** (defect 3).
4. **Do NOT use result COUNT as a cleanliness frontier** — `41-P4(a)` died on
   that and the substantive claim survived it. Use **head + top-N composition**.
5. **Run a positive control in EVERY language family queried**, and **never
   quote a CJK zero obtained with `in:name`** (defect 2).
6. **Read `default_branch` before any byte fetch** and **treat `NOASSERTION` as
   obliging a byte read** (defect 5).
7. **Run `search/code` on the plane** — the open debt above.
8. **Publish the alternative frontier with every proportion, and the mass floor.**
9. **Four predictions; expect to lose two.**
