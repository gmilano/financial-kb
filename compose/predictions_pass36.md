---
industry: financial
region: Global
updated: 2026-12-15
---

# Pass 36 — sealed predictions (written BEFORE the first search)

**Plane under test: THE DUTY OF READING.** Sanctions screening (OFAC SDN, EU
consolidated, UN Security Council lists) and beneficial-ownership (UBO)
register consultation. Chosen because the previous pass of `legal` nominated
exactly this plane, by name, as the highest-value next target, and the reason
is a confound in this fleet's strongest law.

## The confound being attacked

`3041-R1` (and `gaming` c54 before it) measured: *within one interface, the
open tier follows the DESIRE and not the DUTY.*

- `gaming` c54: Apple login (want) vs Apple account-revocation (duty) = 791 : 1
- `legal` pass 41: WIPO read (want) vs WIPO deposit (duty) = 70 : 1

**In BOTH measurements the desire was a READ and the duty was a WRITE.** So the
law may not be about desire at all — it may be "reads attract code, writes do
not". The author of pass 41 declared this weakness himself. This plane
DISSOCIATES them: sanctions screening is a **duty that is discharged by
READING**. Nobody wants the SDN list; everybody must consult it.

| ID | Prediction | HIT frontier | FAIL frontier | Why it is worth losing |
|---|---|---|---|---|
| `36-P1` | **THE DECONFOUNDER.** If the law is about DESIRE, a reading-duty plane stays THIN. If it is really about READ-vs-WRITE, it comes out FAT. | Thin ⇒ desire-law survives: on-plane total **< 100 ★** | Fat ⇒ desire-law REFUTED, read/write explains both priors: on-plane total **≥ 500 ★** | Either way one of two laws dies. The 100–500 band is declared INDETERMINATE in advance, not reinterpreted after. |
| `36-P2` | OFAC has more open substrate than the EU and UN consolidated lists, because Treasury has shipped machine-readable `SDN.XML` longest. | OFAC-specific repos > EU+UN combined, by count | OFAC ≤ EU+UN | Tests whether *publishing a parseable file* is what grows a tier. |
| `36-P3` | The **UBO plane is THINNER than the sanctions plane**, because CJEU C-37/20 (2022-11-22) struck down public UBO access — the data stopped being readable. | UBO on-plane ★ < sanctions on-plane ★ | UBO ≥ sanctions | A natural experiment: the duty stayed, the READ was revoked. If the tier followed the read, it should have shrunk. |
| `36-P4` | The `curl -sI` channel alarm reproduces for a **3rd consecutive pass**: an invented handle returns a 200-shaped reply. | invented handle ⇒ 200 | invented handle ⇒ 404 | If it ever returns 404, the prohibition can be lifted. |
| `36-P5` | **Named mechanism, because the mechanism is the falsifiable part** (`P8` pattern, twice-burned): `ofac` is a CLEAN token (coined acronym, no homograph); `sanctions` is CONTAMINATED **by game/forum moderation penalties**, not by trade policy. | both halves right | either half wrong | Pass 40 and 41 each named the right culprit and the WRONG mechanism. Naming it up front is the only way to be caught. |
| `36-P6` | MIT identified by the **WORDS** cut is `1,020 B` / `fe2a9817987f` in ≥ 8 of 9 repos measured here — third industry, after `gaming` and `legal`. | ≥ 8/9 | ≤ 7/9 | Promotes a 2-industry regularity to a tool, or kills it. |
| `36-P7` | LATAM is **non-zero but DOCUMENTARY**: GAFILAT / COAF (BR) / UIF (MX) produce guidance, not repos. | ≥1 LATAM piece, and it is docs not code | zero, or real code | Pass 41 found LATAM empty on the WIPO plane. Predicting the *shape* of the presence, not just its existence. |
| `36-P8` | A **CJK census with a mandatory positive control first** finds ≥ 1 real repo on `反洗钱` (AML) that the Latin-alphabet censuses missed. | ≥1 new repo | 0 with green control | `legal` p41 found APAC "was not empty, it was in Korean". Tests whether that generalises. |

## Standing instrument rules carried in (not predictions — constraints)

1. `curl -sI` is **PROHIBITED as an existence gate**. Verdicts come from
   `git ls-remote --exit-code`. Controls (2 real / 2 invented) run BEFORE any
   verdict, not after.
2. `gh api repos/{owner}/{name}` is **DENIED by this session's scope** — all
   metadata via `search/repositories` with `repo:owner/name`.
3. **Every proportion ships with its absolute mass floor** and with the number
   under the alternative frontier (`3040-R5`, `3041-R2`).
4. **A zero without a positive control is a confession of blindness**, not a
   finding (`3041-R4`).
5. **`grep` this KB before publishing any census** (`3041-R3`): the most
   expensive error in 41 passes was counting as absent a repo the KB itself
   already cited 8 times.
6. Licences are read by **cloning and hashing the file**, never from API
   metadata.
7. Zero third-party code executed. Zero outward actions.

---

# SCORING — written after the measurements, against the sealed text above

**Seal:** `f2500cc81469a4d403a89261d3533b58d2687e12167e23372e4e8b4cc5211247`,
4,732 B, written `2026-12-15T16:34:01Z`, **before the first search of this pass**.
Re-verified with `cmp` against a copy held outside the repository after writing.

| ID | Verdict | Measured |
|---|---|---|
| `36-P1` | 🔴 **FAIL as sealed — and it is the headline** | On-plane core = **2,043 ★** (903 + 537 + 278 + 195 + 130). FAIL frontier was ≥ 500. **The desire-law is refuted on this plane; read-vs-write explains both priors.** Both frontiers agree; the declared indeterminate band (100–500) was never entered. |
| `36-P2` | ✅ **HIT, weakness declared** | `ofac` 852 vs `eu-sanctions` 179 + `un-sanctions` 137 = 316. 🔴 Token proxies, and `ofac` is prefix-contaminated (`36.9`) ⇒ **the ORDERING survives, the MAGNITUDE does not.** |
| `36-P3` | ✅ **HIT** | UBO top-12 ≈ **283 ★** vs sanctions **2,043 ★**, ≈ 7 : 1. **Mass floor: UBO head is 87 ★ and NOASSERTION.** |
| `36-P4` | ✅ **HIT, 3rd consecutive pass** | `curl -sI` ⇒ 200 for 2 real **and 2 invented**; `git ls-remote` 4/4 correct. |
| `36-P5` | 🔴 **FAIL in BOTH halves — inverted** | Predicted `ofac` clean / `sanctions` dirty-by-moderation. Measured **`ofac` dirty** (`ofact` = Open FACtory Twin 66 ★, `ofacebook` 22 ★) and **`sanctions` clean** (one contaminant, the boycott-divestment movement). **Real mechanism: short-acronym-as-PREFIX, not homograph.** |
| `36-P6` | 🔴 **FAIL as sealed, and it fixed the tool** | Whole-file words cut reproduced the inherited constant in **0 of 9**. Strip the copyright line first ⇒ **10 / 10 at exactly `1,020 B` / `fe2a9817987f`**. **MIT cannot be whole-file-invariant by construction; Apache-2.0 is invariant either way (2/2).** |
| `36-P7` | ⚠️ **PARTIAL — right that it is non-zero and unusable, wrong on the shape** | Predicted *documentary*. Measured **student coursework**: 32 repos, top-8 at 0–1 ★, **zero licences**. GAFILAT itself = **0** (its 2 hits are SVN mirror junk). |
| `36-P8` | ✅ **HIT on the letter, hollow in substance** | Korean `자금세탁` surfaced 3 on-plane repos invisible to the Latin censuses — **all NONE-licensed, 0–3 ★**. Japanese = **0 with a green control** (a measured zero). Chinese head was the **repo sponge** (`36.10`). |

**3 HIT · 2 PARTIAL/qualified · 3 FAIL. Not 8/8, which is the point.**

🥇 **Both of the predictions sealed as "worth losing" lost, and both produced the
pass's two corrections of method** — the licence-constant recipe (`36.6`) and the
token-hazard mechanism (`36.9`). **Third consecutive fleet-pass in which the
declared-perishable line, not the confident one, did the work.**

## Nomination for pass 37, sealed now

`36.3` refuted the desire-law **as stated**, but `36.4` raises a sharper
replacement: **the open tier tracks the desire of a THIRD PARTY who needs the
same bytes** (here, investigative journalism), while the duty-holder pays for the
reconciled view. **That hypothesis and read-vs-write make opposite predictions
about a reading duty with no activist constituency** — EMIR/MiFIR
transaction-reporting reference data, or ISO 20022 CBPR+ validation. **Nobody
campaigns for those bytes.** Third-party-desire ⇒ thin. Read-vs-write ⇒ fat.
**Run that plane next, and seal the frontier before searching.**
