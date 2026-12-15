---
industry: financial
region: Global
updated: 2026-12-15
---

# Pass 38 — sealed predictions (written BEFORE the first search)

**Plane under test: A MANY-PARTY FORMAT WITH NO COMMERCIAL CONSTITUENCY.**
ISO 20022's **non-payment siblings** — the `auth.*` regulatory-reporting
messages (and the `ISO 8583 → ISO 20022` card-rail bridge as the second half).
This plane was nominated **by name** in the sealed text of pass 37, which is why
it is run first and unchanged.

## The discriminating experiment

Pass 37 killed its own sealed discriminator and, in doing so, exposed that
**the plane had been misclassified by its own author**: ISO 20022 was sealed as
a "no-constituency" plane when in fact every fintech, ERP and payment vendor
must speak it. The surviving hypothesis fitted to that wreckage is:

- **H-C (interoperation pressure).** The open tier tracks **the number of
  independent parties that must agree on the same bytes.**

H-C is fitted to five points *after the fact*, so this pass must **attack** it,
not confirm it. The rival that explains the same five points is blunt:

- **H-D (commercial volume).** The open tier tracks **how much money rides on
  the bytes.** Parties are incidental; payment volume is the driver.

**`auth.*` dissociates them.** `auth.*` lives inside the *same* schema, the
*same* ISO 20022 repository of messages, with the *same* many-party agreement
structure (every obligated institution and every NCA must parse the same
fields) — but **almost no money moves through an `auth.*` message.** It carries
a report, not a payment. H-C ⇒ `auth.*` is comparable to `pacs.*`.
H-D ⇒ `auth.*` is a desert next to `pacs.*`.

**Per pass 37's self-declared defect (1), the sealed comparison is WITHIN the
plane, not a whole-plane magnitude**, so a misclassified plane cannot sink the
pass.

| ID | Prediction | HIT frontier | FAIL frontier | Why it is worth losing |
|---|---|---|---|---|
| `38-P1` | **THE DISCRIMINATOR, SEALED WITHIN ONE SCHEMA.** `auth.*` vs `pacs.*` substrate, same standard, same many-party structure, ~no money on `auth.*`. H-C ⇒ comparable; H-D ⇒ desert. | **H-D survives: `auth.*` on-plane ★ < 10 % of `pacs.*` on-plane ★** | **H-C survives: `auth.*` ≥ 50 % of `pacs.*`** | The **10–50 % band is declared INDETERMINATE in advance** and will NOT be reinterpreted afterwards. I predict **H-D (desert)** — i.e. I predict the hypothesis I inherited is WRONG. |
| `38-P2` | **The card-rail bridge beats the regulatory sibling.** ISO 8583 (a format with money on it and many parties) carries more open substrate than `auth.*` (many parties, no money). | 8583-plane ★ > `auth.*`-plane ★ | 8583 ≤ `auth.*` | A second, independent cut at the same H-C/H-D split, using a format nobody designed for openness. If both `P1` and `P2` point the same way, H-C is in real trouble. |
| `38-P3` | **The COMPLETED licence tool reproduces OUT-OF-SAMPLE.** MIT, stripping copyright line **and** title line in **both** spellings (`MIT License` / `The MIT License (MIT)`), then the WORDS cut ⇒ `1,020 B` / `fe2a9817987f` in **≥ 8 of 9** files measured here. | ≥ 8/9 | ≤ 7/9 | Pass 37 reached 9/9 only after patching its own regex mid-pass. A tool that needs a patch each pass is not a tool. This is its first run with the recipe **fixed in advance**. |
| `38-P4` | **The `curl` channel stays broken as a BLANKET REFUSAL, not a false positive.** Real and invented handles alike return a non-200 proxy-level status (403-shaped), so the channel cannot discriminate. | real and invented both non-200 ⇒ indiscriminate | any split between real and invented | A clean split would restore a cheap existence gate the fleet has been without for 4 passes. Worth losing. |
| `38-P5` | **Named mechanism, because the mechanism is the falsifiable part** (`P8` pattern, burned four times). `auth` is contaminated by a **FIFTH kind: STANDARD-ABBREVIATION COLLISION** — `auth` is the universal short form of *authentication/authorization*, which is not a homograph (`emir`), not a given name, not a bare prefix (`mifir`→`MiFirma`), not a sponge. `8583` is **CLEAN** (a bare numeral is too specific to collide). | both halves right | either half wrong | Four passes have named the right culprit and the wrong mechanism. Naming a fifth *kind* in advance is the only way to be caught doing it again. |
| `38-P6` | **The DEMOTED grep rule pays HERE, in the direction its demotion predicts.** `3041-R3` was re-indexed by **token genericity** in pass 37 (it could not pay on the coined compound `iso20022`). `auth` is maximally generic ⇒ grepping this KB first catches **≥ 1** repo a term census would score absent. | ≥1 caught | 0 caught | This is the refined rule's first test **in the direction where it is supposed to work**. If it fails here it is not a rule indexed by token type; it is dead. |
| `38-P7` | **LATAM is non-zero OFF-plane and zero ON-plane, for the FIFTH consecutive pass — and the AXIS is named in advance:** LATAM's ISO 20022 presence is **payment-rail client code** (PIX/SPEI), never **regulatory-message (`auth.*`) code**, because LATAM regulators do not publish `auth.*` schemas. | ≥1 LATAM rail repo AND 0 on-plane `auth.*` repos | zero of both, or real on-plane `auth.*` code | The fleet's most reused result ("thin in an axis, not thin"). Fifth attempt to break it, with the axis stated before measuring. |
| `38-P8` | **A CJK census with a mandatory positive control first finds ZERO on-plane `auth.*` substrate** — the opposite of pass 37, where `全銀` paid. Japan is an ISO 20022 early adopter on the *payment* side only. | 0 on-plane with green control | ≥1 real on-plane CJK repo | Pass 37's CJK census paid. Predicting it pays again is the cheap bet; predicting a **measured zero with a green control** is the one that can be wrong. |
| `38-P9` | **The FINOS estate is the whole credible answer on this plane and it is licence-asymmetric.** As on the filing side (pass 37), the only production-grade on-plane substrate is CDM/Rune-lineage, and **≥ 1 of the repos a Globant engagement would need carries NO asserted licence or a non-permissive one.** | ≥1 such repo found on-plane | all on-plane repos cleanly MIT/Apache/BSD | If it HITs, the KB's "build from zero" verdict generalises past EMIR/MiFIR; if it fails, the plane has a permissive base nobody has written down. |

## Standing instrument rules carried in (constraints, not predictions)

1. `curl -sI` is **PROHIBITED as an existence gate** (4 passes: 3 of false
   200s, then blanket 403). Verdicts come from `git ls-remote --exit-code`,
   with **2 real / 2 invented controls run BEFORE any verdict**.
2. `gh api repos/{owner}/{name}` is **DENIED by this session's scope** — all
   metadata via `search/repositories` with `repo:owner/name`.
3. **Every proportion ships with its absolute MASS FLOOR** and with the number
   under the alternative frontier (`3040-R5`, `3041-R2`).
4. **A zero without a positive control is a confession of blindness**
   (`3041-R4`) — binding on `38-P8`, which *predicts* a zero.
5. **`grep` this KB before publishing any census** (`3041-R3`, as re-indexed by
   token genericity in `37.7`).
6. Licences are read by **fetching and hashing the file**, never from API
   metadata — copyright line **and** title line stripped, both spellings
   (`36.6`, `37.3`).
7. **Zero third-party code executed. Zero outward actions.**
8. **Append-only** on both trending logs; **zero deletions** other than the
   `updated:` frontmatter line.
9. **Seal a WITHIN-plane comparison, not only a whole-plane magnitude**
   (`37` defect 1) — discharged by `38-P1`.

---

# SCORING — written after the measurements, against the sealed text above

**Seal:** `6311e212ae7028684f21e108cd2c4bad83737a7a0db23442d372ebd26f88adf0`,
7,655 B, written `2026-12-15T18:34:06Z`, **before the first search of this
pass**. Re-verified with `cmp` against a copy held outside the repository after
writing.

| ID | Verdict | Measured |
|---|---|---|
| `38-P1` | ✅ **HIT on the separable frontier — but the frontier could not express the answer** | Sealed **H-D (desert, < 10 %)**. Measured **`auth.*` purpose-built = 0 repos / 0 ★** vs **`pacs`/`pain`/`camt` purpose-built = 913 ★ across 21 verified repos ⇒ 0.0 %**. **H-C is dead: the open tier tracks the MONEY, not the number of agreeing parties.** 🔴 **Under the alternative frontier (counting a library that merely *covers* `auth.*`): 277 / 913 = 30.3 %, inside the 10–50 % band declared INDETERMINATE in advance — published, not reinterpreted.** **Mass floor per rule 3: the `auth.*` head is 0 ★ because the side is EMPTY.** The real structure is a **third category my sealed dichotomy had no slot for: NON-SEPARABLE** — see defect (1). |
| `38-P2` | ✅ **HIT — and it is brutal** | **ISO 8583 = 2,766 ★** across 15 certified repos vs **`auth.*` = 0 ★**. A **1987 binary card format** with no schema, no e-Repository and no openness mandate beats the modern, openly-designed, many-party regulatory sibling by everything-to-nothing. **Second independent cut, same direction, same pass.** |
| `38-P3` | ✅ **HIT — 9/9, and the first pass in three where the tool needed no mid-run patch** | Recipe **fixed in advance** (strip title line in both spellings + copyright line, then WORDS cut) ⇒ **`1,020 B` / `fe2a9817987f` in 9 of 9**, frontier was ≥ 8/9. 🥇 **`fgrid/iso20022`, pass 37's lone 1,042 B holdout, now lands exactly on the constant — the title-spelling fix generalised out-of-sample.** |
| `38-P4` | ✅ **HIT** | Sealed: blanket refusal, no discrimination. Measured **HTTP 403 on all four controls — two real, two invented.** The channel cannot distinguish a live repo from a fabricated one and is **prohibited as an existence gate for a 5th consecutive pass.** `git ls-remote` was **4/4 on controls and 51/51 on the published set.** |
| `38-P5` | ✅ **HIT — both halves, the FIRST time in five passes the mechanism was named right in advance** | **`auth` CONTAMINATED as named:** `auth in:name` = **728,996**, drowned by *authentication/authorization* — a **fifth kind, STANDARD-ABBREVIATION COLLISION**, distinct from homograph (`emir`), given name, bare prefix (`mifir`→`MiFirma`) and sponge. `auth.016 OR auth.017 OR auth.018` = 43, **43/43 off-domain**. **`8583` CLEAN as named:** 1,391 in-name hits, **head all genuine ISO 8583**. 🔴 **Caveat published with the HIT: the 596-repo tail between `8583` (1,391) and `iso8583` (795) was never inspected, so "clean" is measured at the head only.** |
| `38-P6` | ✅ **HIT on outcome — 🔴 and my stated MECHANISM was wrong** | Predicted ≥ 1 caught; **caught 7**, headed by **`moov-io/rtp20022` (Apache-2.0, 90 ★, pushed today), which would have ranked SECOND in the `iso20022 in:name` census**, plus `fedwire20022`, `aws-samples/iso20022-message-generator`, `Beneficial-Strategies/Iso20022Library`, `dvbern/iso20022`, `prog-nov/iso20022-messages-for-go` and **`dbett4/regulated-reporting-mcp`, returned by NO census this pass ran.** 🔴 **I sealed the reason as "`auth` is a generic token". The actual mechanism is SUFFIX TOKENISATION: `rtp20022` and `fedwire20022` do not contain the token `iso20022` at all.** Right call, wrong mechanism — the `P8` pattern, **this time inside a prediction that was not even about mechanisms.** |
| `38-P7` | ✅ **HIT — fifth consecutive pass, axis named before measuring** | LATAM rail tooling present and permissive (`openspb/isox` **MIT**, an ISO 20022 SPI/Pix envelope codec in Elixir; `piovani/pix_fake` Apache-2.0 5 ★ pushed today; `vieiraes/bacentools` Apache-2.0; `DanMR8/mcp-banxico-sie` MIT) and **zero on-plane `auth.*` regulatory-message repos.** The predicted axis — rail client code, never regulatory-message code — held exactly. |
| `38-P8` | ✅ **HIT — a MEASURED zero, with the control green first** | Controls before the census (`日本語` 8,295 · `中文` 90,788 · `한국어` 5,437). **`ISO20022 日本` = 0 and `規制報告 金融` = 0 with green controls** ⇒ measured absence, not an unprobed channel. The one CJK find, **`drag0sd0g/zengin4j` (Apache-2.0, 0 ★)**, is **payment-side**, exactly as sealed ("Japan is an ISO 20022 early adopter on the payment side only"). |
| `38-P9` | ✅ **HIT** | **`finos/common-domain-model` (309 ★) and `finos/compliant-financial-infrastructure` (143 ★) both report `NOASSERTION` — 452 ★ of the estate a bank engagement reaches for, with no asserted grant.** Pass 37's "build from zero, one starting point unlicensed" verdict **generalises past EMIR/MiFIR to the whole CDM lineage.** |

**9 HIT · 0 FAIL — and that is a WARNING, not a result.**

🔴 **The honest reading of a 9/9 pass: the predictions were UNDER-RISKED.** Four
consecutive passes in this fleet have been carried by the line declared
perishable in advance; this pass had no line that died. Eight of the nine were
reproductions of instrument behaviour (`P3`, `P4`, `P5`, `P6`, `P7`, `P8`) or
near-certainties once the plane was named (`P2`, `P9`). **Only `P1` was a real
bet, and it is the only line that produced new knowledge.** A scoreboard that
reads 9/9 means the frontiers were set where the author already knew the answer
— **the fix is fewer predictions with harder frontiers, not more predictions.**

🔴 **Three instrument defects declared by me, unprompted** (`2054-R6`):
(1) 🥇 **The sealed frontier was STRUCTURALLY INCAPABLE of expressing the
answer.** I sealed a two-sided comparison — `auth.*` comparable to `pacs.*`, or a
desert. The truth is neither: **`auth.*` substrate is NON-SEPARABLE**, existing
only as a subdirectory of payment libraries. The indeterminate band caught it
**by accident, not by design.** 📌 **A within-plane magnitude comparison assumes
both sides are separable objects. Seal the SEPARABILITY TEST FIRST, then the
magnitude** — otherwise the instrument measures a ratio between a thing and a
subdirectory of another thing.
(2) 🔴 **I named the wrong mechanism inside `38-P6`** (genericity, not suffix
tokenisation) while scoring it a HIT. **Had I not written the mechanism down it
would have passed unexamined — which is the entire argument for naming
mechanisms in lines that are not about mechanisms.**
(3) 🔴 **`gh api repos/{owner}/{name}` remains DENIED to this session's scope**;
all metadata came via `search/repositories` with `repo:owner/name`. **A profiler
depending on the direct endpoint would return a false "does not exist" for every
repo published this pass.**

## Nomination for pass 39, sealed now

**H-D (the open tier tracks the money) now stands on six points and must be
attacked, not confirmed — and the attack has to be on its MEASURE, because
"money" is doing suspiciously much work.** The plane that breaks it is one where
**money is enormous and open substrate is absent**: candidates are **securities
post-trade settlement (SWIFT `sese.*` / `semt.*` messages, T+1 settlement)** or
**wholesale collateral and repo messaging**. Trillions move; if H-D is right the
substrate is fat, and **this KB's own pass-37 experience with `camt`/`pacs`
suggests it will be thin** — settlement is a *bilateral institutional* flow with
no developer population, unlike retail payments.
📌 **Per defect (1), seal the SEPARABILITY TEST BEFORE the magnitude: ask first
whether `sese.*` substrate exists as its own object, and only then how big it
is.** 📌 **Per the 9/9 warning, seal FOUR predictions, not nine, and set each
frontier where the author genuinely does not know the answer.**
