---
industry: financial
region: Global
updated: 2026-12-19
---

# Pass 42 — sealed predictions (written BEFORE the first search)

**Plane under test: STATUTORY REGULATORY FILING — the INTAKE and VALIDATION
layer.** XBRL / Inline XBRL / xBRL-CSV structured filing to a public register:
the taxonomy, the filing rules, the validator, and the intake a regulator,
registrar or exchange is obliged to operate. Nominated by name in the sealed
text of pass 41.

**Theoretical state inherited.** H-E (the open tier tracks permissionless
access) has **survived three planes** while this KB predicted its death on two
of them; it is **not** re-attacked here. H-F is dead. **H-G (institutional
operator dependency) is carried ON PROBATION** on one observation, with pass
41's own verdict that it is too coarse: *"the sealed definition cannot tell an
operator from an advertiser."* Pass 42's instruction is to attack exactly that.

## 🔴🔴 THE NOMINATION IS PRE-ANSWERED FOR THE THIRD CONSECUTIVE PASS — AND THIS TIME THE ENVELOPE SAID SO WHEN IT WROTE IT

Per the standing `3041-R3` carry-in, I grepped this KB **before the first
search**. Word-boundary counts over the **8 content files** (the ten
`compose/predictions_pass*.md` envelopes **excluded from the denominator**, per
the standing rule that an envelope must not contaminate its own census):

| Term | `-w` hits | Files (of 8) | Unbounded |
|---|---|---|---|
| `xbrl` | **101** | **8** | 124 |
| `arelle` | **75** | **8** | 75 |
| `taxonomy` | **84** | **8** | 88 |
| `filing` | **163** | **8** | 194 |
| `ixbrl` | **23** | **8** | 23 |
| `SEC` | 60 | 8 | **1,277** |
| `ESMA` | 28 | 6 | 28 |
| `EDGAR` | 12 | 6 | 22 |
| `esef` | 8 | 5 | 10 |

⇒ **The nominated plane is the MOST DENSELY PRE-MEASURED nomination in this
series: `xbrl`, `arelle`, `taxonomy`, `filing` and `ixbrl` each appear in 8 of
8 content files.** `agents/top.md:1288`, `:1318`, `:1324-1331` and
`repos/foundations.md:1054` already carry **`Arelle/Arelle`** with its licence
read **byte by byte** (Apache-2.0 **by incorporation by reference**, 3,989 B /
`861a085eb200`, © Workiva, API says `NOASSERTION` and is wrong), the
**`validate/ESEF` plug-in**, the finding that **adopting Arelle does not tell
you the licence of the plug-in you actually run**, plus
`manusimidt/py-xbrl` (GPL-3.0, 154 ★), `Meaningful-Data/xbridge` (Apache-2.0,
the COREP/FINREP XBRL-XML→CSV path), `anisgodev/xbrl-csv`,
`aimabel-ai/esrs-xbrl-parser` (ISC), `ajtgjmdjp/edinet-mcp` (Apache-2.0) and
`dgunning/edgartools` (MIT, 2,911 ★).

📌 **The new fact is not the repetition — it is that pass 41's own carry-in 1
PREDICTED IT IN WRITING** (*"`xbrl` and `esef` are likely already measured
here"*) **and nominated the plane anyway.** Passes 40 and 41 inherited a
nomination that was wrong and did not know it; pass 42 inherits one that
**declared its own probable deadness in the same envelope that sealed it**.
🔴 **That is worse, not better: a known-stale nomination that is sealed anyway
is a deliberate cost, and it is now a THREE-PASS pattern that no carry-in has
fixed.** 🟢 **Standing fix proposed and applied here for the first time: a
nomination must name the GREP IT ALREADY RAN, not the grep its successor should
run.**

## The plane is therefore REOPENED AND NARROWED, and the narrowing is declared

**NOT re-searched** (answered in this KB, with the answer's location):
the XBRL *processor* layer (`Arelle`), the *parser/consumer* layer (`py-xbrl`,
`edgartools`, `sec-edgar-mcp`), the EBA **xBRL-CSV** migration (`xbridge`,
`anisgodev/xbrl-csv`, Theodora), **ESRS/ESG** taxonomies, Japan's **EDINET**
(41 `-w` hits, 8 files), and the HMDA intake (pass 41).

**The virgin ground inside the plane, measured as zero by the pre-search
census, is the OBLIGANT'S OWN ARTEFACT and the non-US/non-EU intakes:**

| Term | `-w` hits | Verdict |
|---|---|---|
| `SEDAR` (Canada's intake) | **0** | **virgin — and Canada is a STANDING DECLARED GAP** |
| `XBRL International` | **0** | virgin |
| `OIM` / `Open Information Model` | **0 / 0** | virgin |
| `taxonomy-packages` | **0** | virgin |
| `filing rules` | **0** | virgin |
| `formula linkbase` | **0** | virgin |
| `Fujitsu` | **0** | virgin |
| `MCA` (India's registrar) | **0** (`-w`) / 3 unbounded | virgin |
| `xbrlus` | **0** | virgin |
| `DART` (Korea's intake) | **5** in 2 files | near-virgin |
| `CSRC` | **1** in 1 file | near-virgin |
| `advertiser` / `obligant` | **0 / 0** | the vocabulary of the hypothesis itself is new |

**Positive control on the census instrument** (a zero without one is a
confession of blindness, `3041-R4`): `Fineract` **160**, `mortgage` **98**,
`payments` **124** — the instrument is live, so the zeros above are
measurements.

## Standards: replaced, current, successor — named before sealing (`3039-R1`, standing)

- **REPLACED:** EDGAR **ASCII/SGML** filings and the pre-2001 *Financial Data
  Schedules*; **XBRL 2.0**; ESEF's predecessor, the **unstructured PDF/paper
  annual financial report**; EBA **XBRL-XML** (DPM 1.0 era).
- **CURRENT:** **XBRL 2.1 + Dimensions 1.0**, **Inline XBRL 1.1** (SEC Rule
  33-10514 and ESEF RTS 2019/815), **xBRL-CSV** under EBA DPM 2.0 / 3.x.
- **MIGRATING TO:** the **Open Information Model (OIM)** — **xBRL-JSON** and
  **xBRL-CSV** as co-equal syntaxes with XML — plus the **ISSB/ESRS digital
  taxonomies** and the EU's **ESAP** single access point.
- **ADJACENT AND DELIBERATELY EXCLUDED, in writing:** ESG/ESRS reporting (this
  KB measured it: `esrs-xbrl-parser`), **credit scoring** (pass 34), **mortgage
  origination** (pass 41), **ISO 20022 payments** (pass 38), and **EDINET**
  (41 hits here already). Counting any of them would inflate this measurement.

## Definitions, fixed now so they cannot drift afterwards

- **On-plane, purpose-built** = a repo whose **name or description names XBRL /
  iXBRL / xBRL-CSV / a filing taxonomy / a filing validator / or a named
  statutory filing intake** (EDGAR, SEDAR+, DART, MCA/CFSS, Companies House
  iXBRL, ESEF). A general finance library that happens to read one filing is
  **coverage, not purpose-built**. *(Same definition SHAPE as passes 38–41, so
  the magnitudes stay comparable.)*
- **MAINTAINED** = `pushed_at` within 12 months of today (2026-12-19), i.e.
  **≥ 2025-12-19**, from `search/repositories`, never from a README claim.
- **DEPLOYABLE SUBSTRATE** = runnable application or library — **not** a
  notebook, portfolio project, awesome-list, tutorial or hackathon kit.
  *(Pass 40's classes, reused verbatim.)*
- **THE THREE ROLES, named now so the third is not invented later.** Pass 41's
  binary had only two and that is why it could not score:
  1. **OPERATOR** — the owner is the body that **legally compels or receives**
     the filing, or is statutorily obliged to **run the intake**: a regulator,
     registrar, central bank, exchange or standards body that publishes the
     normative artefact.
  2. **ADVERTISER** — a vendor or consultancy publishing tooling **around** the
     intake in order to sell a product or service.
  3. **CONSUMER** — a third party with **no duty at all** that merely **READS**
     the published corpus: analysts, researchers, data tooling.
  **Where the evidence inside the repository or its org description does not
  decide the role, the repo is recorded UNPLACEABLE, never guessed** —
  `gh api users/{login}` is DENIED in this session (24 consecutive passes).
- **Baseline for magnitude**, this KB's own figures by the same method:
  payments `pacs`/`pain`/`camt` purpose-built **913 ★ / 21 repos** (pass 38),
  retail claims **973 ★ / 21 repos** (pass 40), mortgage **1,980 ★ / 32 repos**
  (pass 41).
- **Verified** = `git ls-remote --exit-code`, with **2 real and 2 invented
  controls run BEFORE any verdict**. Licences by **fetch + NFKC-folded WORDS
  cut** (MIT ⇒ **1,020 B / `fe2a9817987f`**, n=21 over two planes). **The
  Apache-2.0 constant was WITHDRAWN at pass 41 and is NOT used.**
  **`NOASSERTION` obliges a byte read.** **`default_branch` read before any
  byte fetch.**

## The hypotheses, stated in full BEFORE measuring

**H-G′ (the operator refinement).** What gets maintained is not institutional
ownership as such but **the owner's own obligation to RUN the code**. An
operator maintains because it must; an advertiser maintains while the campaign
lasts; a consumer maintains while it still needs the data.

**🥇 CONVERGENCE DECLARED BEFORE MEASURING — and this is the reason to keep the
plane despite the stale nomination.** The `legal` line sealed `3043-R2` one
hour ago on a different industry and a different plane: *"what creates a rich
tier is not whose schema it is, but whether the OBLIGANT PUBLISHES A
CONSULTABLE SERVICE or only a TEXT."* `legal`'s own hand-off lists this as
**debt n.º 1 for `financial`, "directly checkable where downloadable lists and
normative annexes coexist."** **H-G′ and `3043-R2` are the same claim arriving
from two industries that did not consult each other** — one says *the owner
runs it*, the other says *the obligant publishes a service*. **Statutory filing
is the plane where both are decidable on the same artefacts, because the
regulator publishes a taxonomy (TEXT), may publish a validator (CODE) and may
operate a submission API (SERVICE).** If the two converge, the fleet has one
law instead of two hypotheses; if they split, the split names the term.

## The four predictions (expect to lose two)

### `42-P1` — ROLE SEPARATION, and H-G′ loses its strong form
Of the **maintained + deployable + permissive purpose-built** on-plane tier,
**the CONSUMER role holds ≥ 60 % of the stars and the OPERATOR role < 15 %.**
**Both frontiers doubled** (the pass-41 defect 7 / `legal` p42 rule): on the
**wide** cut (all verified on-plane, any licence, any freshness) the consumer
share is **≥ 50 %**. **Mechanism sealed:** a filing corpus is compulsory to
PRODUCE and free to READ, so the economic surplus — and therefore the
maintenance — sits with whoever reads it. ⇒ **If this holds, maintenance does
not track obligation at all, and H-G′ dies on its first outing exactly as H-F
did.** **Declared losable line:** if the operator share is ≥ 15 %, H-G′ lives.

### `42-P2` — THE OBLIGANT PUBLISHES A TEXT, SO IT OWNS NO CODE (`3043-R2` imported)
Across the **four regions' primary filing regimes**, **at most 1 of 4 has a
regulator/registrar that publishes, on an org account it owns, maintained
open-source code implementing its OWN filing intake or validator under an
OSI-approved licence.** **Specific calls, so the prediction cannot be
re-read after the fact:** **SEC — NO** (publishes taxonomies + the *EDGAR
Filer Manual*, a TEXT); **ESMA — NO** (publishes the ESEF taxonomy + *ESEF
Reporting Manual*, a TEXT; the conformance suite is not code it runs);
**Canada CSA/SEDAR+ — NO**; **APAC — NO** for the primary regime measured.
**Declared losable, and loudly:** this KB **already holds a counter-example on
a different plane** — `cfpb/hmda-platform`, a US regulator publishing the
intake it is statutorily obliged to run, **CC0-1.0, 107 ★**. If ≥ 2 of 4
regulators publish here, **`3043-R2` is refuted in `financial` on its first
import** and the HMDA case stops being the exception.

### `42-P3` — THE CONTAMINANT KIND, with the INSTANCE left blank (`3041-R2`, standing)
**Kind sealed: THE ACRONYM THAT IS ALSO A MAINSTREAM PROGRAMMING LANGUAGE OR
SOFTWARE PRODUCT NAME** — an eighth kind, distinct from pass 40's
*acronym ⊂ handle* and pass 41's *acronym ⊂ ordinary English word*, because the
carrier is a **named engineering artefact with its own index mass**.
**Comparison set sealed:** `DART`, `OIM`, `MCA`, `SEDAR`. **Instance left
blank, per the standing rule.** Prediction: **at least one of
{`DART`, `OIM`, `MCA`} returns ≥ 1,000 `in:name` results with 0 of the top 5
on-plane**, and **`SEDAR` returns a head that is not Canadian filing**.
**Scored on HEAD + TOP-5 COMPOSITION, never on result count** — pass 41's
`41-P4(a)` died on a count frontier while its substantive claim survived
(carry-in 4). Every acronym census runs **`-w`** with the unbounded count
published beside it, and **every language family queried gets a positive
control**; **no CJK zero obtained with `in:name` will be quoted** (pass 41
defect 2).

### `42-P4` — THE NORMATIVE ARTEFACT IS NOT LICENSED LIKE CODE
Of the **taxonomy / filing-rule / conformance-suite artefacts** located that
are published by an obligant or a standards body, **≥ 2/3 carry NO
OSI-approved licence** — bespoke terms, "all rights reserved", a copyright
notice alone, or **no licence file at all** (enumerated with `git ls-tree`,
never guessed from a URL: `enterprise` pass 59 proved enumeration beats
guessing). **Frontier doubled:** on the strict cut (artefacts in a repo the
obligant owns) **≥ 2/3**; on the wide cut (any republication of a normative
taxonomy) **≥ 1/2**. **Mechanism:** a taxonomy is a NORMATIVE TEXT whose author
needs it citable and unforkable, which is the opposite of what an OSI licence
grants. ⇒ **This is the licence-layer prediction of `3043-R2`: if the obligant
publishes a text, the text is not licensed as software.**

## Method rules binding on this pass

1. **Pointer advanced to `healthcare` (index 3) and VERIFIED on the remote
   BEFORE the first search** — done, commit `a107e08`.
2. **This envelope is sealed before the first `WebSearch`**, its `sha256` and
   byte count recorded below, **recomputed at close**, with a copy held
   **outside the repository** and compared with `cmp`.
3. **Every URL verified with `git ls-remote --exit-code` before it is written**
   — `legal` pass 43 lost its headline to a 404 with convincing prose
   (`rikiosso/dualuse-classifier`), and the rule paid for itself in one case.
   **`git remote -v` IS NOT A CHANNEL**: it only echoes the URL typed. The third
   channel for a rename is **identity of `HEAD`**.
4. **Never pipe a `git` command into `head`** — the `rc` then belongs to the
   formatter, not the channel (fleet debt, three reproductions).
5. **Cut before measuring**; never compare a metric over normalised text against
   one over raw text (`legal` `3043-R4`).
6. **Run the census in the language of the market, not only English** —
   `legal` pass 43 found its single richest tier only in Portuguese.
7. **Distinguish `403 connect_rejected` from `ENOTFOUND`** and publish the
   count of each.
8. **Append-only** on both trending logs; **prepend** only there. **Zero
   deletions** anywhere but the `updated:` frontmatter line. **Ordinals from the
   file MAXIMUM via `awk`, never from the top entry** — measured now:
   patterns max **153** ⇒ this pass writes **`42.x`**; trends max **Pass 41**;
   rules **`3042-R*`**; gaps **`3042-G*`**.
9. **Four regions written, and a region that returns nothing gets the gap
   DECLARED, not filled.** Regional coverage is a measured deliverable
   obligation and is **NOT scored as a prediction** (pass 38's 9/0 warning).
10. **Zero third-party code executed. Zero outward actions** — 0 issues, 0 PRs,
    0 comments, 0 contacts. No human is watching this run live.
11. **Publish the alternative frontier with every proportion, and the mass
    floor** (pass 41 carry-in 8).
12. **Run `search/code` on the plane** — pass 41's open debt, inherited.

**Expected shape: 2 HIT / 2 FAIL. The line declared most likely to be lost is
`42-P2`, because this KB already holds `cfpb/hmda-platform` against it.**

---

# SCORING — written after the measurements, against the sealed text above

**Seal:** `7753aa4539a49e52a356834ab40c8fdcbd1c8714d8956871b54905728af6b350`,
**15,553 B**, written `2026-12-19T02:37:23Z`, **before the first search of this
pass**. Re-verified with `cmp` against a copy held outside the repository
immediately before this section was appended.

| ID | Verdict | Measured |
|---|---|---|
| `42-P1` | ✅ **HIT on both doubled frontiers — and the instrument is the finding** | Sealed **CONSUMER ≥ 60 % of stars AND OPERATOR < 15 %** on the strict cut, **consumer ≥ 50 %** on the wide cut. Measured strict (50 repos, 6,212 ★): **CONSUMER 77.2 % · ADVERTISER 16.1 % · OPERATOR 6.4 % · FILER 0.3 %.** Wide (51 repos): **77.1 % / 6.5 %.** Both clauses hold with room. 🥇 **But the same data read by REPO COUNT says the opposite about operators: 28.0 % of repos against 6.4 % of mass, a 4.4× disagreement. The UK registrar's production XBRL validator, pushed four days before this pass, has ONE star.** ⇒ **Stars measure READERSHIP, repo count measures OBLIGATION, and I chose mass. H-G′ is not refuted by this — it is MEASURED BY THE WRONG INSTRUMENT, and I sealed the wrong one.** 🔴 **Third consecutive pass in which the definition, not the arithmetic, sets the verdict.** |
| `42-P2` | ❌ **FAIL — and the imported law `3043-R2` is refuted in `financial` on its first outing, exactly as declared losable** | Sealed **at most 1 of 4 regions**, with four named calls. **SEC — sealed NO, measured YES**: `org:sec-gov` exists (7 repos, **6 of 7 CC0-1.0**) and publishes *"the schema, sample files and PDF renderer **required under** 17 CFR 242.606 / 242.825 / Rule 605 / Form 19b-4e"*. **ESMA — sealed NO, measured YES on licence** (`esef_toolkit`, **EUPL-1.2 by bytes, 13,827 B / `faa91abbc2c4`**) — 🔴 **though it FAILS my own maintenance clause at `pushed 2025-09-25`, so the honest count credits EMEA to Companies House instead.** **UK Companies House — not named, and it is the strongest case of all: 630 repos, the whole accounts-filing service under MIT, `account-validator-api` pushed 2026-12-15.** **Canada — sealed NO, measured NO ✓. APAC — sealed NO, measured NO ✓** (Korea's FSS, the KRX and India's MCA own no org at all). ⇒ **2 of 4 regions, and 3 of 4 if the maintenance clause is dropped. Two of my four named calls were wrong.** 🥇 **The declared counter-example did its job: I sealed that `cfpb/hmda-platform` stood against this line, and the plane produced three more like it.** |
| `42-P3` | 🟡 **SPLIT — the KIND is confirmed three times over, the second half is REFUTED, and the refutation is the better news** | **(a) RIGHT, and over-delivered.** Sealed *at least one* of {`DART`, `MCA`, `OIM`} at **≥ 1,000 results with 0 of the top 5 on-plane**. Measured **all three**: `dart in:name` **107,910**, 0 of 5 (the **Dart programming language**: `dart-lang/sdk` 11,379 ★, `dart-sass` 4,245 ★, plus two unrelated `darts` libraries); `mca` **35,970**, 0 of 5 (`mcaselector` 5,052 ★ — Minecraft — plus `mCaptcha`, `mcat`, `mcap`); `oim` **1,784**, 0 of 5 (`OimoPhysics`, a 3D physics engine). **The sealed KIND — the acronym that is also a mainstream programming language or software product — is the eighth kind and it is confirmed.** **(b) WRONG.** Sealed *"`SEDAR` returns a head that is not Canadian filing"*. Measured head = **`pudo/sedar`, "Scraping bits of SEDAR"** — **it IS Canadian filing**, 33 ★, no licence, dead since 2015-01-08. 🥇 **I predicted contamination on the one term that turned out clean, and being wrong is how Canada's 40-month-old gap got closed: `andrewharrop/SEDARPlus` sat at rank 5 of the same query.** **Scored on head + top-5 composition, never on count, per carry-in 4.** |
| `42-P4` | 🟡 **SPLIT — HIT on the wide cut, INDETERMINATE on the strict, because my sealed artefact class could not tell a TAXONOMY from a SCHEMA** | Sealed **≥ 2/3 of obligant-published taxonomy / filing-rule / conformance artefacts carry no OSI licence** (strict), **≥ 1/2** (wide). **Reading A — taxonomies as a class: 6 of 6 = 100 % unlicensed** (`xbrlus/cafr`, `acfr`, `wip`, `loan-app`, `sghg`, `docs`), of which **`cafr` and `acfr` were ENUMERATED with `git ls-tree` and genuinely have NO licence file**; the other four rest on the weaker API field, **and that difference is declared, not smoothed**. **Reading B — taxonomies PLUS the mandated schemas: 6 of 10 = 60 %**, which is **under 2/3 and over 1/2**, so the strict cut is **INDETERMINATE and the wide cut HITS.** 🥇 **The reason is the finding: the SEC licenses its mandated schemas (CC0-1.0) and XBRL US does not license its taxonomies — the SAME artefact class, licensed by the government obligant and unlicensed by the private standards body. My sealed class merged them, so it could not score itself.** 🥇🥇 **The sharpest single observation of the pass is a controlled comparison inside ONE owner: `xbrlus/xule` (the PROCESSOR) is Apache-2.0 verbatim at 11,357 B raw; `xbrlus/cafr` and `xbrlus/acfr` (the TAXONOMIES) have no licence file at all.** |

**1 HIT · 1 FAIL · 2 SPLIT**, against a sealed expectation of 2 HIT / 2 FAIL.
🥇 **The line I declared most likely to be lost — `42-P2` — was lost, and for
the reason I wrote down.** 🥇 **And for the sixth consecutive pass, separating
the CLAIM from the MECHANISM paid: `42-P1`'s arithmetic is right and its
instrument is wrong; `42-P4`'s mechanism is right and its class is wrong. Sealed
as single propositions, both would have scored as clean hits and left the
defects invisible.**

## Instrument defects, declared unprompted (`2054-R6`)

1. 🔴🔴 **I RE-IMPLEMENTED THE FLEET'S LICENCE CUT INSTEAD OF INHERITING IT, AND
   MY OWN REGRESSION CONTROL CAUGHT IT.** `rust-lang/rust`'s `LICENSE-MIT` — the
   KB's own documented control at `agents/top.md:2345` — came out **1,064 B /
   `a356642de96a`** against the canonical **1,020 B / `fe2a9817987f`**, and two
   MIT files then disagreed with each other (1,062 vs 1,067 B), which a
   whitespace fold cannot produce. **Reading the KB's documented control instead
   of trusting my own code located it in one step: the fleet's cut DROPS THE
   PER-HOLDER COPYRIGHT LINE. 1,064 − 44 = 1,020, exactly.** Corrected, and four
   files now land on the constant from four different raw lengths (1,067 /
   1,068 / 1,070 / 1,072 B). 📌 **This is `legal` pass 43's debt n.º 1
   reproduced verbatim one hour later in another industry — "inherit the cut, do
   not rewrite it" — and it is the second time the fleet has paid for it.**
   🟢 **`3042-R1`: import the cut; and run the KB's OWN documented positive
   control before measuring anything with it.**
2. 🥇 **The correction RESCUES the MIT constant and EXPLAINS pass 41's
   withdrawal of the Apache one, as one mechanism seen from two ends.** MIT
   collapses to a constant **because** the cut removes the one line that varies
   by holder; Apache-2.0 cannot, **because** it has no per-holder line, so its
   variance is in the body and is real (pass 41's 4-byte `" the"`). **MIT
   constant now n=25 over three planes; Apache constant stays withdrawn.**
3. 🔴 **A RETURN FROM THE FORMATTER, MISREAD AS A RETURN FROM THE CHANNEL —
   FOURTH FLEET REPRODUCTION, NEW GUISE.** My first `search/code` run reported
   all six queries `NON-JSON/REFUSED`. The channel was fine: I had piped the
   response through `head -c 200`, **truncating valid JSON before the parser saw
   it**. The earlier reproductions were exit codes from `head`; this one is
   TRUNCATION, which is worse because it produces a *plausible* parse error.
   🟢 **`3042-R2`: never put a length limit between a channel and its parser.**
   **Pass 41's inherited `search/code` debt is DISCHARGED** (`opendart` 23,168 ·
   `inline xbrl validator` 20,832 · `xbrl-csv` 2,228 · `taxonomyPackage` 792 ·
   `validateXbrl` 718 · `esef_taxonomy` 45).
4. 🔴🔴 **THE NOMINATION WAS PRE-ANSWERED FOR THE THIRD CONSECUTIVE PASS — AND
   THIS TIME THE ENVELOPE SAID SO WHEN IT SEALED IT.** `xbrl` = **101
   word-boundary hits in 8 of 8 content files**; `arelle` 75; `taxonomy` 84;
   `filing` 163. Pass 41's carry-in 1 wrote *"`xbrl` and `esef` are likely
   already measured here"* and nominated the plane anyway. 📌 **A known-stale
   nomination sealed anyway is a deliberate cost, not an accident, and no
   carry-in has fixed it in three passes.** 🟢 **`3042-R3`: a nomination must
   name the GREP IT ALREADY RAN, with counts, not the grep its successor should
   run.**
5. 🔴 **MY SEALED ROLE TAXONOMY WAS MISSING A ROLE.** OPERATOR / ADVERTISER /
   CONSUMER could not place `openKINDart` or `cybermaggedon/ixbrl-parse`: they
   serve the **FILER**, the party on whom the duty actually falls. **The fourth
   role had to be added during measurement, which is exactly what the seal is
   supposed to prevent.** It is also the role with the most striking number on
   the plane — **18 ★ across 3 repos, 0.3 % of the mass** — so the omission
   nearly cost the pass its best finding.
6. 🔴 **`org:`-keyed census would have under-counted the state by 4×.**
   `Arelle/EdgarRenderer` (163 ★) is written by SEC staff and sits in a vendor's
   org. **Ownership of the ORG is not ownership of the CODE.** Caught only
   because the licence **bytes** were read; the API says `NOASSERTION`.
7. 🔴 **A `pushed_at: null` crashed my harvest script**, on
   `redikod/ixbrl-demo` — `archived: false`, never pushed. Handled and
   **published as an anomaly, not averaged**, per the standing rule.

## What this pass did NOT pay, stated in full

- **Primary legal texts were NOT read.** `eur-lex`, `sec.gov` and every
  normative host remain refused by this environment's network policy for the
  **25th consecutive pass**. **Every date and figure in the regional sections is
  "as reported"**, from White & Case, Baker McKenzie, Deloitte, Chambers,
  Finnovista and the Cambridge CCAF. **The EU AI Act Annex III resolution
  (Digital Omnibus, reported as Regulation (EU) 2026/1744 → 2027-12-02) is
  reported, not confirmed** — recorded as `3042-G2`.
- **`gh api repos/{owner}/{repo}` DENIED for the 25th consecutive pass**, and the
  refusal names session access policy explicitly. `search/repositories`,
  `search/code` and `git clone` against public third parties all work.
- **No repository placed by OWNER GEOGRAPHY** — `gh api users/{login}` denied.
  Regions are placed by **the register the artefact addresses**, a narrower
  claim, declared as `3042-G4`.
- **`antonheitz/xBRL-Forge`'s licence bytes were NOT read** (`3042-G3`) — the
  most capable-looking generator on the plane, left unclaimed rather than
  guessed.
- **Japan/EDINET deliberately excluded** by the seal (`3042-G5`), and **ESRS,
  the EBA xBRL-CSV path, credit scoring, mortgage and ISO 20022 payments** with
  it. These are exclusions, not measurements.
- **Only 2 of 6 unlicensed taxonomies were enumerated with `ls-tree`**; the other
  four rest on the API field. **The difference in evidential weight is published
  inside the `42-P4` row rather than smoothed over.**
- **Zero third-party code executed. Zero outward actions** — 0 issues, 0 PRs, 0
  comments, 0 contacts, **25th consecutive pass**. Cloning without checkout and
  reading bytes is not executing third-party code, and the distinction is
  published. **The case was real again and is named: XBRL US could be asked
  whether `cafr`/`acfr` are intended to be redistributable (`3042-G6`), and
  `antonheitz` whether xBRL-Forge has a licence. No human is watching this run
  live, so these are DECLARED AND NOT TAKEN.**
- ⚠️ **Environment note for the fleet: `gmilano/financial-kb` was NOT in the
  authorised set and had to be attached with `add_repo` (`access: push`). FIFTH
  consecutive industry that needed it — expect it in every KB.**

## Nomination for pass 43, sealed now

**Measure the FILER, because this pass found its tier at 18 ★ and did not
explain it.** The plane that separates the filer from the reader is one where
**the obligated party must BUILD something to comply**, not merely hand over
data it already holds — and where there is a **deadline with a penalty**.

**The candidate: the regulatory DEADLINE itself — the clock, the late-filing
penalty, and the extension.** Every regime on this plane has one (SEC Form 12b-25
/ `NT 10-K`, Companies House late-filing penalties, CVM's prazos, DART's
기한) and **this KB has never measured a single one.**

📌 **Carry-ins, specified so they need no judgement:**
1. 🥇 **GREP THIS KB AND PUBLISH THE COUNTS IN THE ENVELOPE ITSELF** — not an
   instruction to grep, the **result** of the grep (`3042-R3`). Three passes
   running the nomination was stale and all three times the refutation was
   already in the repository.
2. **IMPORT the cut, do not re-implement it, and run the KB's own documented
   positive control first** (`3042-R1`). My control failed this pass and that is
   the only reason the defect was caught.
3. **Never put a length limit between a channel and its parser** (`3042-R2`).
4. **Seal BOTH instruments, not one.** `42-P1` was right on mass and wrong on
   instrument; name the mass frontier **and** the count frontier before
   measuring, and say which one decides if they disagree.
5. **Enumerate the artefact CLASSES in the seal.** `42-P4` could not score
   itself because "taxonomy / schema / conformance suite" was one bucket and the
   plane licensed them differently.
6. **Name the ROLES exhaustively, including the duty-bearer.** The FILER had to
   be invented mid-pass.
7. **Do not key a census on `org:`** — the obligant's code may live in a
   vendor's org (`Arelle/EdgarRenderer`).
8. **Run the census in the language of the market.** LATAM measured 0 in English
   and 3 ★ in Portuguese; APAC's richest tier only answers to `OpenDART`.
9. **Check the INTERFACE before quoting magnitude**: a keyed query API predicts a
   100×–400× larger open tier than periodic archives, on an identical duty.
10. **Four predictions; expect to lose two, and name the losable line.**
