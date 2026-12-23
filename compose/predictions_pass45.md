---
industry: financial
region: Global
updated: 2026-12-23
---

# Sealed envelope — pass 45 (2026-12-23)

> **Written BEFORE the first search of this pass and committed before it.**
> `cmp`-verified byte-identical at close. Scored in `intel/trends.md`.
> Plane nominated by pass 44: **REVOCATION** — mandate cancellation, consent
> withdrawal, the right to stop a recurring debit, and the consent dashboard
> that is supposed to make it visible.

## 0. Theoretical state inherited, both hypotheses RE-STATED (rule `44-R4`)

Pass 44 closed with a rule it wrote against itself: *a pass that attacks a
successor hypothesis must RE-STATE the retired predecessor's prediction for the
same plane.* Both are therefore stated here, in advance, with their predictions
for this plane:

- **H-E (retired, then restored; survived four planes):** the open tier tracks
  **permissionless access**. Revocation is callable only by the account holder
  through their own bank — the most permissioned call on the write path.
  ⇒ **H-E predicts a POOR tier.**
- **`3043-R1` (the replacement):** the open tier measures **REUSABILITY**, not
  openness. *"Stop this debit"* is asked by many parties about many accounts and
  the artefact generalises across schemes. ⇒ **`3043-R1` predicts a RICH tier.**

🥇 **The two surviving hypotheses make OPPOSITE predictions on this plane.**
That is why pass 44 nominated it. This envelope does not hedge between them.

## 1. Pre-search census, published as counts, not as a claim (`3042-R3`)

Word-boundary, case-insensitive, over the 8 content files, run and committed
**before the first search**:

| Needle | Hits | Files |
|---|---|---|
| `consent withdrawal` | **0** | **0/8** |
| `withdraw consent` | **0** | **0/8** |
| `mandate cancellation` | **0** | **0/8** |
| `cancel a/the mandate` | **0** | **0/8** |
| `stop payment` | **0** | **0/8** |
| `stop the debit` | **0** | **0/8** |
| `unsubscribe` | **0** | **0/8** |
| `cancel subscription` | **0** | **0/8** |
| `right to cancel` | **0** | **0/8** |
| `direct debit` | 1 | 1/8 |
| `standing order` | 1 | 1/8 |
| `variable recurring` | 5 | 4/8 |
| `consent dashboard` | 5 | 5/8 |
| `e-mandate` | 7 | 6/8 |
| `revocation` | 9 | 4/8 |
| `revoke*` | 14 | 5/8 |
| `VRP` | 17 | 7/8 |
| `opt-out` | 5 | 3/8 |
| `chargeback` | 61 | 7/8 |
| **`settlement` (control)** | **238** | **8/8** |
| **`Pix` (control)** | **202** | **8/8** |

🔴 **The census splits the plane in half, and the halves are not equally
virgin.** The **dashboard** half is already written (`consent dashboard` 5/8,
pass 44 trend 40). The **act of revoking** half is at **0/8 on nine of nine
probes** against two controls at 8/8.

🥇 **And the SENSE check (`leg-3047-R1`, imported from `legal` pass 47) changes
the reading of the only non-zero lemma.** The 23 `revoke*`/`revocation` hits were
READ, not counted. They carry **four distinct referents at three layers**:

1. **Institution** — a supervisor revoking a bank's *licence* (CIBanco/CNBV; 5 hits)
2. **Public** — a court revoking *public read access* (CJEU/UBO register; 6 hits)
3. **Account** — a platform revoking a *user account* (Apple, `gaming` c54; 3 hits)
4. **Mandate** — a payer revoking *their own standing authority* (≈5 hits, every
   one of them a one-line aside inside a pass-38 or pass-44 block)

⇒ **`45-P0` (stated as a finding of the census, not a prediction): fewer than a
quarter of this KB's `revocation` hits are this plane's revocation.** Counting
the lemma would have declared the plane covered. It is not.

## 2. Predictions — frontiers sealed with MEASURED controls and floors

Baselines, read from this KB and cited by line rather than carried between
industries (`3043-R3`): pass 44 measured the write-path tier at **≈ 4,000 ★
across ≈ 40 purpose-built repositories, 75.7 % of the mass in one repository**
(`repos/trending.md` pass-44 block). That is this pass's denominator.

| id | Prediction | Sealed frontier | Survival condition for the other side |
|---|---|---|---|
| **`45-P1`** | 🥇🥇🥇 **THE DISCRIMINATOR.** Purpose-built on-plane revocation repositories (mandate cancellation, consent revocation, consent dashboard; verified, deduplicated, `ARCH?` resolved) carry **less than 10 % of the write-path mass** ⇒ **H-E.** | **< 400 ★** | **`3043-R1` SURVIVES at ≥ 2,000 ★ (≥ 50 %).** **400–2,000 ★ is declared INDETERMINATE NOW and will NOT be reinterpreted afterwards.** |
| **`45-P2`** | **Denominator floor, so a thin tier cannot be faked.** If fewer than **5** on-plane repositories verify at all, `45-P1` is **VOID**, not won: an absence is not a measurement of H-E. | **≥ 5 repos required** | Fewer than 5 ⇒ `45-P1` scores **VOID**, and the plane is reported as unmeasurable rather than poor. |
| **`45-P3`** | **STRUCTURE, not presence (`leg-3047-R7`).** The open tier that *does* surface under `revocation` will be **credential/token/certificate** revocation, not payment revocation — the same homograph capture `legal` measured on `legal hold`. | **≥ 60 % of the first 20 `revocation` search hits are OAuth / PKI / X.509 / JWT** | **< 40 % ⇒ the word is NOT captured**, and the probe is usable as-is. |
| **`45-P4`** | **The acronym floor fires again (`44-R1`).** `VRP` (3 chars) returns a majority of non-finance results; the **expansion** `variable recurring payments` returns a usable tier. | **`VRP` majority off-topic** | A clean `VRP` tier refutes the floor at 3 characters. |
| **`45-P5`** | **Regional structure.** At least **two** of the four regions specify a revocation right or consent dashboard in an instrument, and **zero** regions have an open implementation of one. | **≥ 2 specify, 0 implement** | **Any** open, maintained consent-dashboard implementation refutes it and closes pass 44 trend 40. |
| **`45-P6`** | **India keeps the only mandate tier.** Pass 44 found the one recurring-mandate tier on earth is Indian; I predict the **cancellation/revocation** code sits in the same place, i.e. the head on-plane repo by stars is Indian or UK, not US. | **head repo = IN or UK** | A US or EU head repo refutes it. |
| **`45-P7`** | 🔴 **LATAM inverts the frame — the losable line, named in advance.** `legal` measured LATAM inverting its presupposed pattern **five** times. I predict LATAM's instrument here is a duty of **immediate cancellation on request** (a fact), not a dashboard (a surface). | **LATAM = cancellation duty, no dashboard** | A LATAM consent **dashboard** mandate refutes it. |
| **`45-P8`** | **A cut miss is a finding (carry-in 7).** Reading licence bytes will surface **at least one** repository whose badge and bytes disagree, or whose grant is non-canonical/mutilated. | **≥ 1 mismatch** | Zero mismatches across ≥ 10 licences read would be the first clean sweep in this KB's history. |

**Named losable line: `45-P7`.** Twice measured now, naming the losable line does
not locate the loss — so `45-P1`'s frontier is the one I expect to be judged on,
and I am stating plainly that I expect **H-E to win this plane** and I have
predicted H-E's death wrongly twice before.

## 3. Method commitments (carried in, so they need no judgement later)

1. **Enumerate the licence filename with `ls-tree`** on a blobless,
   checkout-less clone; then **read the bytes and cut them**. Never the badge.
2. **Word boundary on every uppercase needle** — `MIT` inside `LIMITATION`.
3. **Resolve every handle** with `git ls-remote --symref --exit-code`, and
   include **at least two invented control slugs** that must be refused.
4. **`ARCH?` cell in every table**, resolved by `search/repositories`, not HTML.
5. **Run the census in the language of the market** (fifth reproduction).
6. **Per-region searches, and write the gap down when a region returns nothing.**
7. **Walk the licence audit to the SPEC, not the SDK.**
8. **Fabricate defects against a throwaway copy** and prove each gate control
   catches one; a gate that has never caught a planted defect is not a gate.

**Seal:** `sha256` of this file is recorded in the commit that adds it, which is
pushed **before the first search**.
