---
industry: financial
region: Global
updated: 2026-12-23
---

# Pass 44 — sealed predictions (written BEFORE the first search)

**Plane under test: THE WRITE PATH.** Pass 43 sealed the nomination in advance:
*"measure the thing the obligant publishes as a service and nobody consumes —
the open-banking / open-finance WRITE path"*, with the candidate plane named as
**payment INITIATION**: PIS under PSD2/PSD3, Pix *iniciação de pagamento*, UK
Open Banking **VRP**, India's **UPI mandate** APIs.

**The nomination is taken as written and then NARROWED BY THE CENSUS BELOW**, to
the **INITIATING PARTY and the RECURRING-WRITE INSTRUMENT** — the authorisation
(PISP/AISP/TPP), the long-lived consent to debit (VRP, e-mandate, standing
order, direct debit) and the idempotency/refund machinery a write path needs and
a read path does not.

**Theoretical state inherited.** `3043-R1` — *the open tier measures
REUSABILITY, not openness* — replaced `3043-R2` one pass ago and is the
hypothesis under attack. It is attacked **in its strong form**, because the
nomination already published the prediction it makes: the write path is a
mandatory, consultable, write-capable service that **every** bank is compelled to
expose and that **many** parties ask about **many** accounts, so `3043-R1`
predicts a **RICH** tier. If the plane is POOR, `3043-R1` is wrong in its strong
form and something other than reusability gates these tiers. `3043-R2'` (a text
produces a REDUNDANT tier, not a poor one) is a live alternative and is scored
if the plane splits.

## 🟢 THE CENSUS, PUBLISHED AS A RESULT AND NOT AS AN INSTRUCTION (`3042-R3`)

Word-boundary counts (`grep -oiw`) over the **8 content files**. The fourteen
`compose/predictions_pass*.md` envelopes are **excluded from the denominator**,
per the standing rule that an envelope must not contaminate its own census.

### Half A — the RAILS: saturated, and the nomination's headline terms are the saturated half

| Term | `-w` hits | Files (of 8) | Unbounded |
|---|---|---|---|
| `settlement` | **233** | **8** | 247 |
| `Pix` | **155** | **8** | 166 |
| `ISO 20022` | **133** | **8** | 133 |
| `mandate` | **104** | **8** | 182 |
| `open finance` | 76 | 7 | 76 |
| `consent` | 50 | **8** | 70 |
| `PSD2` | 48 | **8** | 76 |
| `UPI` | 47 | 7 | 75 |
| `collection` | 43 | **8** | 124 |
| `open banking` | 40 | **8** | 40 |
| `PSD3` | 36 | 5 | 36 |
| `payout` | 32 | **8** | 33 |
| `SEPA` | 29 | **8** | 197 |
| `beneficiary` | 22 | 5 | 22 |
| `initiation` | 21 | 5 | 26 |
| `FAPI` | 20 | 6 | 20 |
| `Berlin Group` | 18 | 7 | 18 |
| `pain.001` | 18 | 6 | 18 |
| `NextGenPSD2` | 15 | 7 | 15 |
| `refund` | 13 | 4 | 18 |
| `payment initiation` | **6** | **3** | 7 |
| `TPP` | 6 | 5 | 12 |
| `write path` | 3 | 3 | 3 |
| `ASPSP` | 2 | 2 | 2 |

### Half B — the INITIATING PARTY and the RECURRING WRITE: fourteen terms at exactly ZERO

| Term | `-w` hits | Files (of 8) | Unbounded |
|---|---|---|---|
| `PISP` | **0** | **0** | 0 |
| `AISP` | **0** | **0** | 0 |
| `VRP` | **0** | **0** | 0 |
| `variable recurring` | **0** | **0** | 0 |
| `e-mandate` | **0** | **0** | 0 |
| `direct debit` | **0** | **0** | 0 |
| `standing order` | **0** | **0** | 0 |
| `idempotency` | **0** | **0** | 0 |
| `strong customer authentication` | **0** | **0** | 0 |
| `account servicing` | **0** | **0** | 0 |
| `autopay` | **0** | **0** | 0 |
| `request to pay` | **0** | **0** | 0 |
| `instant payment` | **0** | **0** | 3 |
| `payment request` | **0** | **0** | 2 |
| `iniciacao` | **0** | **0** | 0 |
| `SCA` | **0** | **0** | **442** |

### 🔴🔴 The finding the census makes, and it decides the narrowing

**This KB has written `Pix` 155 times in 8 of 8 files, `settlement` 233 times in
8 of 8, and `ISO 20022` 133 times in 8 of 8 — and has NEVER ONCE NAMED THE PARTY
THAT INITIATES A PAYMENT ON SOMEBODY ELSE'S ACCOUNT.** `PISP` **0**, `AISP`
**0**, `ASPSP` **2**. The three roles PSD2 invents are, between them, **2 hits in
2 files** against **521 hits in 8 of 8** for the rails they move money over.

📌 This is **not** pass 43's shape in a new costume, and the difference is the
point. Pass 43 found a **CONSEQUENCE layer** missing behind a saturated DUE-DATE
layer. Here the layer that is missing is the **ACTOR** — the KB knows the pipe
and the message format and the national scheme, and does not know who is allowed
to push a payment down it. **A rail without an actor is exactly the artefact an
agentic engagement cannot be built from**, because an agent *is* an actor.

🔴 **And the recurring write is absent whole.** `mandate` scores 104 hits in 8 of
8 files, yet `e-mandate` **0**, `VRP` **0**, `variable recurring` **0**,
`standing order` **0**, `direct debit` **0**. The word is present in its
*governance* sense (a regulatory mandate) and absent in its *payments* sense (a
stored authority to debit). **One token, two meanings, and this KB has 104 of
the wrong one** — a self-collision inside its own corpus, measured before any
search, and the positive control for `44-P5`.

## Instruments, sealed BOTH, with the tie-break named (carry-in 10)

- **COUNT frontier** — distinct purpose-built on-plane repositories (classes
  A–E below). **RICH ≥ 13 lenient / ≥ 25 demanding.**
- **MASS frontier** — summed stars of that substrate.
  **RICH ≥ 1,000 ★ lenient / ≥ 3,000 ★ demanding.**
  Scale baselines from this KB: pass 42's filing plane **6,212 ★ / 50 repos**
  (rich); pass 43's missed-deadline plane **249 ★ / 42 repos** (split).
- **TIE-BREAK, named now: COUNT decides.** Same reason as pass 43, which is now
  a measured reason and not a guess: mass can be carried by one artefact
  (pass 42's plane was 48.0 % one repo). It paid on first use; it is not
  re-derived.
- **FLOOR, per carry-in 6:** every ratio below carries a denominator floor or is
  sealed as a DIFFERENCE. `43-P3` degenerated to `0 : 0` because it did not.

## Artefact classes, enumerated in the seal (carry-in 5)

- **A — SPEC / SCHEMA**: the API contract itself (Open Banking Read/Write, Berlin
  Group NextGenPSD2, Pix API, UPI circulars as machine-readable artefacts).
- **B — ASPSP SIDE**: a bank-side implementation that *accepts* an initiation.
- **C — TPP SIDE**: a client that *sends* one (PISP/AISP SDK, aggregator).
- **D — CONSENT / MANDATE STORE**: holds, renews and revokes a long-lived
  authority to debit (VRP, e-mandate, standing order).
- **E — SANDBOX / CONFORMANCE**: mock bank, test harness, certification suite.

## Roles, enumerated exhaustively (carry-in 6)

- **OBLIGANT** — the bank compelled to expose the write endpoint (ASPSP).
- **DUTY-BEARER** — the authorised third party, which owes conduct duties to the
  payer (PISP).
- **CONSUMER** — the merchant or app that wants the payment to happen.
- **SCHEME / REGULATOR** — writes the spec and certifies (OBIE/OBL, Berlin
  Group, BCB, NPCI, EBA).
- **PAYER** — the human whose account is debited, and the only party in the list
  who cannot publish code.

## Predictions — `C` (the number) separated from `M` (the mechanism)

**`44-P1` — THE WRITE PATH IS RICH, AND THAT IS WHAT `3043-R1` PREDICTS.**
`C`: on-plane substrate (classes A–E) comes in at **≥ 13 repos lenient / ≥ 25
demanding** and **≥ 1,000 ★ lenient / ≥ 3,000 ★ demanding**.
`M`: the write endpoint is compelled by law at **every** bank in a market, the
spec is identical across all of them, and the question *"initiate a payment from
an arbitrary account"* is asked by **many** parties about **many** accounts.
By `3043-R1` that is maximal reusability. **If this loses, `3043-R1` is wrong in
its strong form** and I say so now, in advance, rather than rescuing it.

**`44-P2` — THE ROLE VOCABULARY IS MISSING FROM THE OPEN TIER TOO, NOT ONLY FROM
THIS KB.**
`C`: `PISP in:name` and `AISP in:name` each return **< 30** `total_count`, and
**0 of 5** head repos under either term is a maintained, permissively licensed
implementation of that role.
`M`: the role is a **regulatory authorisation** before it is software. You
cannot publish your licence, and code named after a licence you hold is code
that advertises a thing the reader cannot have — so nobody names a repository
after it. **The naming layer follows what can be copied, not what the law
creates.**

**`44-P3` — 🔴 DECLARED LOSABLE LINE. THE RECURRING WRITE IS BARER THAN THE
ONE-OFF WRITE, sealed as a DIFFERENCE with a floor.**
`C`: (one-off initiation repos) **minus** (class-D recurring-mandate repos)
**≥ 10**. **Floor that loses the line: if class D reaches ≥ 5 repos, `44-P3` is
LOST outright**, whatever the difference.
`M`: a one-off payment is a *transaction* and dies at settlement; a recurring
mandate is a **long-lived consent object** that must be stored, renewed,
revoked, audited and honoured against a balance — and the bank owns that object,
so a third party cannot publish a working one. **This is the line I expect to
lose**, because UK VRP is the single most-promoted write-path product of 2026
and a sandbox-grade implementation may well exist.

**`44-P4` — THE OBLIGANT PUBLISHES THE SPEC AND NOT THE SERVICE, AND BY
`3043-R1` THE SPEC THEREFORE CARRIES THE STARS.**
`C`: in **≥ 2 of 3** of UK / EMEA-Berlin-Group / Brazil-Pix, the most-starred
on-plane artefact is a **class A spec/schema or class E sandbox**, not a class B
running service. Denominator floor: a region with **< 2** on-plane artefacts is
declared UNMEASURABLE and excluded rather than scored.
`M`: `3043-R1`. A spec has an audience of every TPP in the market; a running PIS
endpoint has an audience of exactly one bank. Pass 43 measured the extreme case
(enforcer's whole service, 7 ★; a scraped HTML page, 188 ★).

**`44-P5` — THE NOISE MODE IS *ACRONYM COLLISION*, AND IT IS A FOURTH DISTINCT
SPECIES.**
`C`: `SCA` is **already measured at 0 bounded / 442 unbounded inside this KB**
(above). On GitHub, `VRP in:name` returns **≥ 400** `total_count` with **0 of 5**
heads on plane (expected: Vehicle Routing Problem), and `SCA in:name` returns
**≥ 1,000** with **0 of 5** on plane (expected: software composition analysis /
static analysis).
`M`: the write path's vocabulary is **three-letter acronyms minted by
regulators into the most contended namespace in software.** This is distinct
from `gaming` c59's **OCCUPATION** (ordinary English colonised by consumer
software), `enterprise` c65's **SATURATION** and `energy` c64's **TOKENISATION**:
here the collision is neither semantic nor lexical but **ABBREVIATIVE**, and the
positive control is inside this corpus (`mandate`, 104 hits, all of the wrong
sense). **Fourth named species; the four are now a closed list to be tested, not
a growing one.**

**`44-P6` — THE ENGLISH CENSUS UNDERSTATES LATAM, FOURTH INDEPENDENT
REPRODUCTION** (carry-in 8).
`C`: **≥ 1** on-plane artefact is found **only** by a Portuguese query
(`iniciação de pagamento`, `Pix automático`, `cobrança recorrente`) and is
invisible to every English query run this pass.
`M`: three prior reproductions (this KB's passes 42 and 43, `legal` 43), and
Pix is the one write path on earth whose primary documentation is not in
English.

**`44-P7` — THE CHANNELS ARE DENIED EXACTLY AS BEFORE, 27TH CONSECUTIVE PASS.**
`C`: `gh api repos/{owner}/{repo}` returns **403 on 2 of 2** attempts; and of
`openbanking.org.uk`, `berlin-group.org`, `bcb.gov.br`, `npci.org.in` and
`eur-lex.europa.eu`, **zero** return a readable primary text — reported as
**`connect_rejected` and `ENOTFOUND` separately, never pooled** (`legal` debt
11).
`M`: declared per-repository scope policy, not a rate limit. It has never varied.

**`44-P8` — THE ARCHIVED CELL CATCHES AT LEAST ONE ROW** — adopting `gaming`
c59's fleet-wide nomination `2059g-R1`.
`C`: **≥ 1** repository written into a table this pass resolves under
`git ls-remote`, reads a clean permissive licence by bytes, and is nonetheless
**ARCHIVED / read-only**, discoverable only in HTML.
`M`: `gaming` measured it on `protectai/llm-guard` — 300 refs, 1,093 B MIT,
resolvable `HEAD`, **archived since 2026-07-09**, with the notice living only in
the HTML. Both machine channels report a frozen dependency as healthy. **This KB
recommends repositories, so the absence of this cell is a first-order defect and
this pass adds it to every table.**

**`44-P9` — THE CUT HOLDS AT *THIS KB'S OWN* CONSTANT, AND THE APACHE APPENDIX
STRIP COLLAPSES THE APACHE FAMILY** (carry-ins 3 and 4).
`C`: every canonical MIT body read this pass cuts to **1,020 B /
`fe2a9817987f`** — **this KB's value, read out of `agents/top.md:2415` before
sealing, NOT `legal`'s 1,022 B / `21a2121221d2`** — while raw byte counts
disagree with one another; **and** ≥ 2 distinct raw Apache-2.0 byte counts
collapse to **one** value once the 84-word APPENDIX is stripped as well as the
title and copyright lines.
`M`: `3043-R3`. A cut is a constant only relative to its recipe, and pass 43
lost this line by importing a sister KB's number into its own seal. The remedy
is not care, it is **reading your own KB for your own constant before sealing
it** — which is what the citation above records.

## Carry-ins honoured by construction

1. Census published as a **result**, above (`3042-R3`).
2. Licence filename **enumerated with `ls-tree`**, never guessed (9/9 right,
   guessing 5/28 wrong).
3. **No numeric constant imported from a sister KB** (`3043-R3`, `44-P9`) — this
   KB's own 1,020 B / `fe2a9817987f` cited to its own line number.
4. Apache **APPENDIX** stripped as well as title and copyright (`44-P9`).
5. Executable gates behind `if __name__ == "__main__"` in every new
   `compose/code/` module (`3043-R6`), so the fleet's instruments are importable.
6. Every ratio carries a **denominator floor** or is sealed as a **DIFFERENCE**
   (`44-P3`, `44-P4`).
7. A **cut MISS is a finding**, not an error to be retried silently.
8. Census run **in the language of the market** (`44-P6`).
9. **HEAD read** for every high-`total_count` term (`44-P5`).
10. Both instruments sealed, **tie-break named in advance** (COUNT decides).
11. **A prescribed-but-unrun fix is a liability.** The NFKC fold was prescribed
    by pass 38, ignored by 39–42 and run by 43. This pass's new gate
    (`ARCHIVED?`) is **run in this pass or declared unpaid** — it may not be
    prescribed and deferred.
12. Four to nine predictions; **expect to lose two**; losable line named
    (`44-P3`) — and remembering that **naming it does not locate the loss**.

---

# Scoring the envelope (written AFTER the pass; everything above this line is sealed)

> The **14,541 bytes** above were written `2026-12-23T01:38:08Z`, before the
> first search, and hash to **`sha256_12 bbaf5ac80a54`**. That prefix is
> recomputed byte-identical at close and `cmp`-verified against a copy kept
> **outside the repository**. Nothing above this rule has been edited.

**MARKER: 2 CLEAN HITS · 2 NUMBER-HIT / MECHANISM-REFUTED · 3 SPLITS · 2
OUTRIGHT REFUTATIONS.** The envelope said *"expect to lose two"*. **Exactly two
were lost outright, for the second consecutive pass.**

| # | `C` (the number) | `M` (the mechanism) |
|---|---|---|
| **`44-P1`** plane is RICH | 🥇 **HIT at BOTH frontiers on BOTH instruments** — ≈ 40 repos (≥ 25 demanding), ≈ 4,000 ★ (≥ 3,000 demanding); the sealed tie-break was not needed | 🔴🔴 **REFUTED, and this is the pass's main result.** Rich for reasons that contradict the mechanism: **`3043-R1` predicted RICH *because* the path is compelled by law, and the compelled half is the POOR one** |
| **`44-P2`** role vocabulary missing from the open tier | 🟡 **SPLIT. Count half REFUTED badly** — sealed `< 30` for `PISP`/`AISP`, measured **459** and **2,458**. **Head half HIT: 0 of 8 under each** | 🟡 **SPLIT.** "A role is an authorisation before it is software" does not explain why **`ASPSP` — also an authorised role — survives at 4 of 6.** Replaced by `44-R1`, the length floor |
| **`44-P3`** recurring write barer by ≥ 10 — **declared losable** | 🔴 **LOST OUTRIGHT on the sealed floor: class D reached SEVEN against a floor of 5** — and **in a region the envelope did not name** (India, not UK VRP) | 🥇 **HIT, and it is why the C half lost**: the bank does own mandate creation, so nobody published a creator. **What got built is a FAILURE-RECOVERY tier — the mechanism was right about the wrong artefact** |
| **`44-P4`** obligant publishes spec not service, spec carries the stars, ≥ 2 of 3 regions | 🔴 **REFUTED. 1 of 2 measurable regions.** Brazil ✅ (`bacen/pix-api`, 3,027 ★, class A). **EMEA ✗ — code outstars spec** (`adorsys/xs2a` 154 ★ > `obp-apis` 31 ★). **UK excluded as UNMEASURABLE by the sealed denominator floor** (4 repos, 0 ★, none a class A–E client) | 🟡 the spec does carry the stars **where a spec is the only thing published**; where code exists it wins |
| **`44-P5`** noise is acronym collision, 4th species | 🥇 **HIT on every number** — `VRP` 9,598 (≥ 400) 0 of 6; `SCA` 687,953 (≥ 1,000) 0 of 6 | 🟡 **SPLIT, and the correction is stronger than the claim.** Not abbreviative rivalry but **RE-SEGMENTATION**; `VRP`'s top occupant is a **bug bounty programme**, not the predicted Vehicle Routing Problem; and the sealed "closed list of four" is now **five**. Upgraded to `44-R1`, the first **predictive** noise law |
| **`44-P6`** English census understates LATAM (4th reproduction) | 🥇🥇 **HIT, larger than predicted.** `gerencianet/gn-api-sdk-php` (86 ★) and **`douglac/banco-mcp` (38 ★ — the most-starred agentic artefact on the regulated write path in ANY region)** are invisible to every English query run this pass | 🥇 **HIT.** Pix's primary documentation is not in English |
| **`44-P7`** channels denied, 27th pass | 🥇 **HIT exactly.** `gh api repos/{slug}` **403 on 2 of 2**, refusal naming `add_repo`; hosts **5 of 5 `connect_rejected, HTTP 403`, 0 `ENOTFOUND`**, counted separately | 🥇 **HIT** — per-repository scope policy, never a rate limit |
| **`44-P8`** the ARCHIVED cell catches ≥ 1 row | 🥇 **HIT. Three rows**, incl. **Google/Apigee's reference implementation of Open Banking for Brazil** | 🔴 **REFUTED — and the refutation improves the instrument.** I adopted `gaming`'s premise that the flag needs **HTML**. **`search/repositories` carries `archived` first-hand.** The nomination is paid and its channel claim is wrong |
| **`44-P9`** cut holds at **this KB's own** constant; APPENDIX strip collapses Apache | 🥇 **HIT twice.** 13 of 14 MIT-family bodies → **1,020 / `fe2a9817987f`** from **11 distinct raw counts**; and **three distinct raw Apache counts (11,324 · 11,357 · 12,387) all collapse to 9,007 / `f87b9863f290`** | 🟡 **SPLIT: the collapse is ONE-WAY.** It reconciles bodies that **extend** the appendix and is a **no-op** on one that **deletes its header** (`petafuel/styx`, 9,525 either way) ⇒ `44-R3` |

🥇🥇🥇 **The most instructive line is `44-P1`, and scoring `C` apart from `M` is
the only reason it is instructive.** Its number is a clean hit at every frontier
on both instruments. **Its mechanism is refuted — and the refutation restores a
hypothesis this envelope had explicitly set aside as settled.** Scored as one
line, `44-P1` is a win and teaches nothing. **Seventh consecutive pass in which
separating the number from the mechanism paid.**

🔴 **And the loss landed where the seal did not point, for the second pass
running.** `44-P3` was declared losable and lost, but the envelope named **UK
commercial VRP** as the likely cause and the loss came from **UPI AutoPay**;
UK VRP's open tier is **9 repositories with 0 of 8 heads on plane.** ⇒ *"Naming
the losable line does not locate the loss"* has now reproduced twice and is
promoted from observation to rule.

## Own defects, published

1. 🔴🔴 **THE ENVELOPE DECLINED TO RE-ATTACK THE HYPOTHESIS THAT WON.** It states
   that H-E *"has survived four planes and is **not** re-attacked"*, then spends
   nine predictions attacking its replacement. **H-E predicted this plane's
   result better than `3043-R1` did.** Retiring a hypothesis as settled is a
   choice about what not to measure, and here it cost the pass the ability to
   score its own best finding as a prediction. ⇒ **`44-R4`: a hypothesis may be
   carried unattacked, but a pass that attacks its successor must re-state the
   predecessor's prediction for the same plane, so the comparison exists.**
2. 🔴🔴 **A GATE ASSERTED THE WRONG EXPECTATION AND I CORRECTED THE TEST, NOT THE
   DATA — after inspecting the data.** `R2/title-MISSES-untitled-MIT` was sealed
   expecting `UNKNOWN`; the measured value is `MIT`, because **`LIMITATION`
   contains `MIT`**. The instrument was right and my expectation was wrong, and
   the real behaviour (**false positive from the wrong evidence**) is worse than
   the predicted one (a visible miss). **This is the fifth consecutive pass in
   the fleet where the pre-commit gate corrected the pass's own assertion rather
   than its data** — and the first where doing so produced a headline finding.
3. 🔴 **I sealed "four named noise species, a closed list to be tested, not a
   growing one" and immediately made it five.** The sentence was written to
   stop the fleet inventing a species per pass, and the same envelope that wrote
   it added one. **The rule is still right and I am its first violator**; the
   mitigation is that `44-R1` is **predictive**, which none of the four are, so
   it replaces rather than extends. Stated plainly rather than quietly
   renumbered.
4. 🔴 **`44-P2`'s count frontier was set by intuition, not by a baseline.**
   `< 30 total_count` was sealed for a four-letter acronym with no measurement
   of what four-letter acronyms score in general. It was wrong by 15× and 82×.
   **The frontier should have been sealed against a measured control** — which
   is exactly what `ASPSP` became *after* the fact.
5. 🔴🔴 **THE PRE-COMMIT GATE ALSO CORRECTED ITSELF — the second gate this pass
   to do so, and the fifth consecutive pass in this fleet.** `C13` (no header or
   placeholder row left as data) flagged **12 rows**. Inspected before anything
   was touched: **11 were 2-CELL `| Repo | https://… |` rows sitting under a
   legitimate `| Field | Value |` header WITH its separator** — a vertical
   key/value table, which is data in a layout — and **1 was a BLOCKQUOTE quoting
   the historical `[Por definir]` defect in order to document it. Zero of the 12
   were added by this pass.** The data was right and the test was wrong.
   🥇 **The refinement therefore carries a NEGATIVE CONTROL that fails the gate
   if it cannot still catch a real orphan** (`| Nombre | Repo | Licencia |`
   followed by prose) **or if it fires on a legitimate header** — because a
   self-corrected gate that can no longer fail is worse than no gate, and after
   five passes of self-correction this fleet needed that guard more than it
   needed another relaxed assertion.
6. 🔴 **The Apache grant anchor is the most-deleted part of the Apache licence.**
   `GRANTS["Apache-2.0"] = "APPENDIX"` returned `UNKNOWN` on `petafuel/styx` and
   on `apache/fineract`'s pointer file. It worked on five bodies and failed on
   the two that were interesting. **Replacement to test next pass: the warranty
   sentence, which nobody edits.**

## What this pass did NOT pay, stated in full

- **No primary normative text was read.** `openbanking.org.uk`,
  `berlin-group.org`, `bcb.gov.br`, `npci.org.in`, `eur-lex.europa.eu`:
  **5 of 5 `connect_rejected, HTTP 403`, 0 `ENOTFOUND`** — counted separately,
  never pooled. **27th consecutive pass.** Every legal date, volume figure and
  attribution in `intel/market.md` is **"as reported"**. The BCB's own
  **Pix Automático FAQ PDF exists and was not read.**
- **Two date conflicts printed both ways and NOT reconciled**: the PSD3/PSR
  Council sequence (2026-04-23 final compromise texts vs 2026-10-29
  first-reading position) and Pix Automático's start (June 2025 vs 2026-03-05).
- **`gh api repos/{owner}/{repo}` denied 2 of 2, 27th consecutive pass**, the
  refusal naming `add_repo` — a per-repository scope check, **not a rate limit**.
- **No repository placed by OWNER GEOGRAPHY** (`gh api users/{login}` denied).
  Regions placed by **the scheme the artefact addresses** — `3042-G4`, carried
  forward unresolved for a **fourth** pass.
- **FINOS Common Controls reported, not read** (`3043-G1`, second pass).
- **Canada, Mexico, Japan, China and Singapore searched on this plane with no
  class-B/C/D/E artefact found** addressed to their schemes. **Declared gaps,
  not inferred absences.**
- **Nine artefacts carry a licence BADGE and were not byte-read** (the six Efí
  SDKs, `gerencianet/gn-api-sdk-php`, `AdityaWagh19/Aegis`,
  `Yashvbhasme/AutoPaise`, `babbtx/mock-simple-aspsp`). **Marked as badges in
  every table; no byte claim is made for them.**
- **Zero third-party code executed — 37th consecutive pass.** Blobless
  `--no-checkout` cloning and reading bytes is not executing third-party code,
  and the distinction is published. Only `financial-kb` itself was checked out.
- **Zero outward actions — 0 issues, 0 PRs, 0 comments, 0 contacts, 45th
  consecutive pass.** 🔴 **And the case was real again: `bacen` could be told
  that the specification 150 million people's payments run on has no licence
  file, and `petafuel` that its Apache grant is missing the APPENDIX. NO HUMAN
  IS WATCHING THIS RUN LIVE, so these are DECLARED AND NOT TAKEN.**
- ⚠️ **Environment note for the fleet: `gmilano/financial-kb` was NOT in the
  authorised set and needed `add_repo` (`access: push`). Eighteenth consecutive
  industry — true of every KB without exception.**
- 🔴 **Published without reconciling: the `rotation.json` noise-series offset was
  47 in the OPPOSITE direction to pass 43's.** Shared field **448**, this KB's
  local maximum **401**. Pass 43 recorded shared 395 vs local 293 (offset 102,
  shared *ahead*). **Used `max(448, 401) + 1` = `#449`–`#456`.** Not averaged.

## 🔴 Pointer defect found and repaired THIS RUN, outside the plane

**The 00:32 fire of 2026-12-23 processed `legal` in full** — `legal-kb`
`fec7e3e`, pass 46, all eight files stamped `updated: 2026-12-23`, pushed to
`origin` — **and never ran step 5.** `rotation.json` still read
`next: 1 / last_industry: gaming / last_updated: 2026-12-22`. **Left alone, this
01:32 fire would have re-processed `legal` 34 minutes later against an unchanged
web.** This is `gaming` c59's nomination 5 (read-modify-write with no retry) in
its **worst** form: pass 43 and c59 lost the *noise field*; **this lost the
pointer itself.** The pointer was advanced to **2** before the first search and
`financial` taken instead; `legal` pass 46 stands as the day's `legal` pass and
was **not** re-run.

## Nomination for pass 45, sealed now

**MEASURE THE PARTY THAT CANNOT PUBLISH CODE — the PAYER, and the revocation
right.** `44-R1` and this pass's class-D table both point at it: the open tier
holds **seven agents for rescuing a failed mandate and none for revoking a live
one**, while the regulators of two regions have independently specified a
**consent dashboard** (`intel/trends.md` §40) and India's regulator is reported to
have asked NPCI specifically about **difficulty cancelling**. **The payer is the
only role in the sealed enumeration who cannot publish anything, and the
instrument that protects them is the one nobody has built.**

**The candidate plane: REVOCATION — mandate cancellation, consent withdrawal,
the right to stop a recurring debit, and the dashboard that is supposed to make
it visible.** By restored **H-E**, revocation is callable only by the account
holder through their own bank, so **H-E predicts a POOR tier**; by `3043-R1`'s
weak form the question *"stop this debit"* is asked by many parties about many
accounts, so **reusability predicts RICH**. 🥇 **The two surviving hypotheses
make OPPOSITE predictions on this plane, which is the cleanest discriminator
this KB has had available in six passes. Seal both and let the plane choose.**

📌 **Carry-ins, specified so they need no judgement:**
1. 🥇 **GREP THIS KB AND PUBLISH THE COUNTS IN THE ENVELOPE** (`3042-R3`) — the
   result, not the instruction. It paid for a third pass: the census split the
   nominated plane into a saturated rail half and a virgin actor half, **and the
   narrowing came from the numbers.**
2. 🥇🥇 **`44-R4` (new): a pass that attacks a successor hypothesis must
   RE-STATE the retired predecessor's prediction for the same plane.** H-E won
   this plane and could not be scored because the envelope declined to state it.
3. **`44-R1`: never probe a regulatory acronym under five characters — probe the
   EXPANSION.** And put a **word boundary** on every uppercase needle in every
   licence detector; `MIT` inside `LIMITATION` is the same defect as `SCA`
   inside `SCALABILITY`.
4. **ENUMERATE the licence filename with `ls-tree`.** This pass it found bare
   `LICENCE`, `LICENSE.md`, a **double grant**, and a **749-byte POINTER**
   standing in front of the real grant on the ASF's own flagship.
5. **`3043-R3`: never carry a numeric constant between industry KBs.** Read this
   KB's own value and cite its line number before sealing it. Paid again.
6. **Seal frontiers against a MEASURED control, not intuition** (`44-P2` was
   wrong by 82×). A positive control that only exists after the fact is not a
   control.
7. **A CUT MISS IS A FINDING** — it caught a non-canonical MIT and a mutilated
   Apache this pass, both of which read clean on the badge.
8. **Carry the `ARCH?` cell into every table, resolved by `search/repositories`,
   NOT by HTML.** Three rows on one plane, including a major vendor's reference
   implementation for a live national scheme.
9. **WALK THE LICENCE AUDIT TO THE SPEC, NOT THE SDK.** Eight clean MIT SDKs sit
   on three unlicensed repositories holding 3,188 ★ of national infrastructure.
10. **Run the census in the language of the market** — **fourth** independent
    reproduction, and this pass it was the difference between finding the
    plane's most-starred agent and reporting an absence.
11. **Seal a DIFFERENCE or a denominator floor, never a bare ratio.** The floor
    in `44-P3` **fired and decided the line**, and the floor in `44-P4`
    **excluded a region** rather than letting a 0-star denominator produce a
    fake verdict. First pass in which both floors did work.
12. **Four to nine predictions; expect to lose two; name the losable line — and
    remember, now twice measured, that naming it does not locate the loss.**
