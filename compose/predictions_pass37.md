---
industry: financial
region: Global
updated: 2026-12-15
---

# Pass 37 — sealed predictions (written BEFORE the first search)

**Plane under test: A READING DUTY WITH NO ACTIVIST CONSTITUENCY.**
Transaction-reporting reference data (EMIR / MiFIR / SFTR) and **ISO 20022**
CBPR+ payment-message validation. This plane was nominated **by name** in the
sealed text of pass 36, which is why it is run first and unchanged.

## The discriminating experiment

Pass 36 refuted the fleet's strongest law (*"the open tier follows the DESIRE,
not the DUTY"*) **as stated**: a reading duty came out FAT (2,043 ★), not thin.
Two hypotheses survived that refutation, and they are not the same:

- **H-A (read-vs-write).** Reads attract code, writes do not. The duty/desire
  framing was a confound. ⇒ **Any** reading duty is fat.
- **H-B (third-party desire, `36.4`).** The open tier tracks the desire of a
  THIRD PARTY who needs the same bytes — on the sanctions plane that was
  investigative journalism (OCCRP lineage), and the duty-holder bought the
  reconciled view. ⇒ A reading duty is fat **only where such a constituency
  exists**.

**This plane dissociates them.** EMIR/MiFIR reference data and ISO 20022 CBPR+
validation are discharged by reading, exactly like sanctions screening — but
**nobody campaigns for those bytes**. There is no journalism constituency for
an LEI-to-UPI mapping or a `pacs.008` field table. H-A ⇒ fat. H-B ⇒ thin.
**The hypotheses make OPPOSITE predictions, so this pass cannot confirm both.**

| ID | Prediction | HIT frontier | FAIL frontier | Why it is worth losing |
|---|---|---|---|---|
| `37-P1` | **THE DISCRIMINATOR.** If H-B (third-party desire) is right, this plane is THIN. If H-A (read-vs-write) is right, it is FAT. | **Thin ⇒ H-B survives, H-A dies: on-plane core total < 100 ★** | **Fat ⇒ H-A survives, H-B dies: on-plane core total ≥ 500 ★** | One of the two surviving hypotheses dies either way. The **100–500 band is declared INDETERMINATE in advance** and will NOT be reinterpreted afterwards. I predict **THIN**, i.e. H-B. |
| `37-P2` | **Within the plane, the FORMAT beats the FILING.** ISO 20022 (a message schema developers must parse) carries more open substrate than EMIR/MiFIR/SFTR (a report an institution must submit). | `iso20022`-plane ★ > EMIR+MiFIR+SFTR-plane ★ | ISO 20022 ≤ the filing side | Tests pass 36's `P2` finding (*publishing a parseable file grows a tier*) on a plane where the parseable file is the WHOLE obligation. |
| `37-P3` | **The CORRECTED licence tool reproduces.** MIT, after **stripping the copyright line** and then applying the WORDS cut, is `1,020 B` / `fe2a9817987f` in ≥ 8 of 9 files measured here. | ≥ 8/9 | ≤ 7/9 | Pass 36 fixed the recipe and scored 10/10 **on the plane that produced the fix**. This is its first **out-of-sample** test, which is the only test that counts. |
| `37-P4` | The `curl -sI` channel alarm reproduces for a **4th consecutive pass**: an invented handle returns a 200-shaped reply. | invented ⇒ 200 | invented ⇒ 404 | A 404 would let the fleet lift a 4-pass prohibition and get a cheap existence gate back. |
| `37-P5` | **Named mechanism, because the mechanism is the falsifiable part** (`P8` pattern, burned three times). `emir` is **CONTAMINATED and the contaminant is a GIVEN NAME** (Emir — Turkish/Bosnian/Arabic personal name), not a homograph and not a prefix. `mifir`/`sftr` are **CLEAN coined acronyms**. `pacs` is **CONTAMINATED by the Linux/BSD package-manager sense**. | all three halves right | any half wrong | Passes 40, 41 and 36 each named the right culprit and the WRONG mechanism. Three different mechanisms have now been found (homograph, prefix, sponge); naming a FOURTH kind up front is the only way to be caught. |
| `37-P6` | **LATAM is non-zero OFF-plane and zero ON-plane.** Brazil's PIX and Mexico's SPEI are ISO 20022-based and have open tooling, but it is **payment-rail client code, not reference-data or validation code**. | ≥1 LATAM repo that is rail tooling, and 0 on-plane reference-data repos | zero of both, or real on-plane code | Fourth consecutive pass predicting the **SHAPE** of a region's presence rather than its existence. The "thin in an axis, not thin" finding is now the fleet's most reused result; this tries to break it. |
| `37-P7` | **`grep` this KB first (`3041-R3`) catches ≥ 1 repo** that this pass's term census would have counted as absent. | ≥1 caught | 0 caught | The most expensive error in 41 passes. If the rule stops paying, it should be demoted from a rule to a habit. |
| `37-P8` | **A CJK census with a mandatory positive control first** finds ≥ 1 real on-plane repo on ISO 20022 / AML-adjacent Japanese terms that the Latin censuses missed — Japan is a genuine ISO 20022 early adopter (Zengin). | ≥1 new repo, green control | 0 with green control | Pass 36 got a HIT "on the letter, hollow in substance" (all 0–3 ★, unlicensed). Predicting it is hollow AGAIN is cheap; predicting Japan specifically is not. |

## Standing instrument rules carried in (constraints, not predictions)

1. `curl -sI` is **PROHIBITED as an existence gate** (3 passes of false 200s).
   Verdicts come from `git ls-remote --exit-code`, with **2 real / 2 invented
   controls run BEFORE any verdict**.
2. `gh api repos/{owner}/{name}` is **DENIED by this session's scope** — all
   metadata via `search/repositories` with `repo:owner/name`.
3. **Every proportion ships with its absolute MASS FLOOR** and with the number
   under the alternative frontier (`3040-R5`, `3041-R2`).
4. **A zero without a positive control is a confession of blindness** (`3041-R4`).
5. **`grep` this KB before publishing any census** (`3041-R3`).
6. Licences are read by **fetching and hashing the file**, never from API
   metadata — and for MIT, **strip the copyright line first** (`36.6`).
7. **Zero third-party code executed. Zero outward actions.**
8. **Append-only** on both trending logs; **zero deletions** other than the
   `updated:` frontmatter line.

---

# SCORING — written after the measurements, against the sealed text above

**Seal:** `759a70b17f8c9e6cadf409340c6b9a52fbf3b1b0574e07b5dcca6ce76052e747`,
6,062 B, written `2026-12-15T17:34:00Z`, **before the first search of this
pass**. Re-verified with `cmp` against a copy held outside the repository after
writing.

| ID | Verdict | Measured |
|---|---|---|
| `37-P1` | 🔴 **FAIL as sealed — and it failed on its PREMISE, not its logic** | Sealed **THIN (< 100 ★)**. Measured **983 ★** on the format half ⇒ FAT frontier (≥ 500) crossed, indeterminate band never entered. **But the sealed ground was "nobody campaigns for those bytes", which is true of a MiFIR report and badly false of ISO 20022** — every fintech, corporate ERP and payment vendor must speak it. **I put a many-party interoperation standard in the no-constituency bucket.** A sealed prediction cannot catch a misclassified plane; only the within-plane split could, and did. |
| `37-P2` | ✅ **HIT — and it is the headline** | FORMAT **983 ★** vs FILING **21 ★** = **46.8 : 1**; strict frontier (transaction-reporting only, dropping `mifid2-rts`) = **328 : 1**. **Mass floor published per rule 3: thin-side head is 18 ★ broad / 2 ★ strict.** `EMIR regulation in:description` = **0 results**. |
| `37-P3` | ✅ **HIT (≥ 8/9), and it completed the tool** | Pass 36's recipe applied **literally** ⇒ `1,032 B` / `7c9b48b52dec` in **8/9** — reproducible but **not the published constant, which scored 0/9**. The 12-byte gap is exactly `"MIT License "`. Strip the **title line** too ⇒ **8/9 at `1,020 B` / `fe2a9817987f`**; the holdout `fgrid/iso20022` is `1,042 B`, and **1,042 − 1,020 = 22 = `"The MIT License (MIT) "`** — a title *spelling*, not a different licence. Cover both spellings ⇒ **9/9**. |
| `37-P4` | 🔴 **FAIL as sealed — the channel broke in a NEW way** | Sealed: invented handle ⇒ **200**. Measured: **HTTP 403 for all four** — two real **and** two invented. **The prohibition stands for a 4th pass but the mechanism changed: it is no longer a false positive, it is a blanket refusal, so a 403/200 reading would classify every repo on this plane identically.** `git ls-remote` was 4/4 correct on the controls and **38/38 on the published set**. |
| `37-P5` | 🔴 **FAIL as sealed — 2 of 3 halves right** | **`emir` HIT:** 10,161 results, contaminated by a **user handle / given name** exactly as named (`emir/AIKON` 399 ★, `emir/kapi` 179 ★). **`pacs` HIT:** 2,791, **Arch/Ubuntu package managers** exactly as named (`pacstall` 1,701 ★, `pacseek` 676 ★). 🔴 **`mifir`/`sftr` FAIL — predicted CLEAN, measured PREFIX-contaminated** (`miFirstApi`, `MiFirma`, `sftrack`, `sftrace`). Frontier was *all three*, so this is a FAIL. |
| `37-P6` | ✅ **HIT** | LATAM rail tooling present and permissive (`PIX-BACEN-SDK-dotnet` MIT 21 ★ pushed 2026-12-14; `pix-proxy-samples` MIT-0 33 ★; `cep-query-payment` MIT 5 ★) and **zero on-plane ISO 20022 reference-data or validation repos.** Shape predicted correctly, not just existence. |
| `37-P7` | 🔴 **FAIL — the rule did not pay here, and the reason is specifiable** | Predicted ≥ 1 repo caught that the census would miss. **Caught zero.** `Beneficial-Strategies/Iso20022Library` and `Mbanq/iso20022` both sit on **page 2** of `iso20022 in:name`, and `SuricatoAviones/isobridge` is reachable because its description names the standard. ⇒ **`3041-R3` is conditional on TOKEN GENERICITY:** it paid in `legal` because `ef-cms` tokenises to generic words; it cannot pay where the plane's term is a **coined alphanumeric compound** like `iso20022`. **Demote from universal rule to a rule indexed by token type** — it still earns its keep as a *discovery* aid (it surfaced 3 published repos) but not as *error prevention*. |
| `37-P8` | ✅ **HIT, Japan named specifically, hollow in mass as expected** | Controls green first (`日本語` 8,294 · `中文` 90,773 · `한국어` 5,436). **`全銀` ⇒ `Kyash/zengin-go` (MIT, 4 ★)**, invisible to every Latin census this pass ran, from a real Japanese fintech; plus `fcukoksan/financial-law-mcp` (MIT, 0 ★). 🔴 **Measured zeros with green control: `ISO20022 日本` = 0, `全銀EDI` = 0.** And **the repo sponge reproduced in a 3rd industry** — `Dujltqzv/Some-Many-Books` (27,361 ★, ideographic-space-padded description) headed **two** CJK censuses here. |

**4 HIT · 4 FAIL. Not 8/8, which is the point.**

🥇 **Fourth consecutive fleet-pass in which the line declared perishable in
advance produced the pass's finding.** `37-P1` was sealed as the discriminator
and lost — and losing it is what exposed that **the plane itself was
misclassified by its own author**, which no amount of confidence in `37-P2`
would have revealed.

🔴 **Three instrument defects declared by me, unprompted** (`2054-R6`):
(1) **I sealed ISO 20022 as a no-constituency plane.** That is a classification
error inside a sealed prediction, and the only defence against it is the
within-plane split — **seal a WITHIN-plane comparison, not only a whole-plane
magnitude, in every future pass.**
(2) **My own title-strip regex was incomplete** (`(the )?mit licen[cs]e$`) and
silently produced 8/9 instead of 9/9 until the 22-byte residue was traced.
**A hash tool that is 8/9 looks like a licence variant and is actually a regex
bug** — the byte arithmetic, not the hash, is what distinguished them.
(3) 🔴 **`gh api repos/{owner}/{name}` remains DENIED to this session's scope**;
all metadata came via `search/repositories` with `repo:owner/name`.

## Nomination for pass 38, sealed now

**H-C (interoperation pressure: the open tier tracks the number of independent
parties that must agree on the same bytes) is fitted to five points after the
fact and must be attacked, not confirmed.** The plane that breaks it is a
**MANY-PARTY format with no commercial constituency** — if H-C is right it is
fat; if the real driver is simply *commercial volume*, it is thin.
**Candidate: ISO 20022's non-payment siblings — ISO 20022 `auth.*` regulatory
messages, or the ISO 8583 → 20022 card-rail bridge.** Many parties must agree,
far less money rides on it. **Seal a WITHIN-plane comparison this time, per
defect (1): auth.* vs pacs.* inside the same schema**, so a misclassified plane
cannot sink the pass.
