---
industry: financial
region: Global
updated: 2026-12-24
---

# Sealed envelope — pass 46 (2026-12-24)

> **Written BEFORE the first search of this pass and committed before it.**
> `cmp`-verified byte-identical at close. Scored in `intel/trends.md`.
> Plane nominated by pass 45: **DELEGATION-TO-AN-AGENT** — who is liable when an
> autonomous agent initiates or cancels a payment it was authorised to make.

## 0. Theoretical state inherited, both hypotheses re-stated (rule `44-R4`)

- **H-E (survived five planes; wrongly pronounced dead twice):** the open tier
  tracks **permissionless access**. ⇒ For this plane H-E does **not** predict a
  single verdict, because the plane has **two halves with opposite access
  properties** — see `46-P1`. That is the whole design of this envelope.
- **`3043-R1` (weak form only, per pass 44):** the open tier measures
  **reusability**; reusability is necessary, permissionless callability is the
  gate. Pass 45 refuted it on the revocation plane and instructed pass 46 to
  **re-state or drop it, not quietly carry it.** 🔵 **Re-stated and narrowed
  here:** on this plane `3043-R1` predicts a rich tier for *both* halves, since
  "who owes whom after an agent paid" generalises across schemes as much as
  "what was the agent allowed to do". **If the two halves diverge, `3043-R1`
  cannot explain the divergence and H-E can.**

## 1. Pre-search census — run and committed before the first search (`3042-R3`)

Word-boundary, case-insensitive, over the 8 content files:

| Needle | Hits | Files |
|---|---|---|
| `delegated authentication` | **0** | 0/8 |
| `liability shift` | **0** | 0/8 |
| `non-human identity` | **0** | 0/8 |
| `strong customer authentication` | **0** | 0/8 |
| `gross negligence` | **0** | 0/8 |
| `chain of custody` | **0** | 0/8 |
| `delegated authority` | 1 | 1/8 |
| `who is liable` | 1 | 1/8 |
| `apportion*` | 2 | 2/8 |
| `Agent Payments Protocol` | 2 | 1/8 |
| `authorised push payment` | 4 | 4/8 |
| `NHI` | 4 | 3/8 |
| `agentic commerce` | 5 | 3/8 |
| `APP scam` | 5 | 4/8 |
| `agent identity` | 8 | 6/8 |
| `SCA` | 8 | 5/8 |
| `principal` | 12 | 5/8 |
| `delegation` | 14 | 5/8 |
| `unauthorised/unauthorized` | 17 | 4/8 |
| `agent-initiated` | 20 | 5/8 |
| `AP2` | 38 | 5/8 |
| `attribution` | 62 | **8/8** |
| `x402` | 64 | 7/8 |
| **`delegat*`** | **69** | **8/8** |
| **`liab*`** | **99** | **8/8** |
| `mandate` | 217 | **8/8** |
| **`settlement` (control)** | **238** | **8/8** |
| **`Pix` (control)** | **212** | **8/8** |

### 🥇🥇🥇 `46-P0` — stated as a CENSUS FINDING, not a prediction, because it is already known

Pass 45's census found its plane at **0/8 on nine of nine probes** and the lemma
count would have called the plane *uncovered* — correctly. This plane's two head
lemmas, **`liab*` (99, 8/8)** and **`delegat*` (69, 8/8)**, sit at the controls'
own saturation and would call the plane **covered**. Both readings are wrong, and
the reason is the same: **the lemma is not the plane.** The 52 `liab*` hits in
`intel/market.md` and `intel/trends.md` were **read, not counted** (`leg-3047-R1`),
and carry **six referents**:

1. 🔴 **The limitation-of-liability clause of an open source licence** —
   `trends.md:3025, 7136, 7428, 7437, 7444, 7451, 9518, 9845, 9852`,
   `market.md:4249, 9710`. **The single largest referent.**
2. **Balance-sheet liability** — money owed, not responsibility borne:
   `market.md:972`, `trends.md:2095` (CDIC deposit liability tables).
3. **Statutory liability of the firm** — ECOA disparate impact, FCRA accuracy:
   `market.md:144, 159, 232, 305, 310, 319, 1428, 2202`.
4. **Fraud-loss allocation between PSPs** — APP scams, PSD3/PSR:
   `market.md:3427, 3429, 3451, 3453, 4050, 4072, 5992, 6013, 11588, 11632`.
5. **Dormant-asset reclaim liability** — `trends.md:2207`.
6. ✅ **This plane — an agent's transaction** — `market.md:12230, 12242`, and
   `trends.md:9939, 9942` **which are pass 45's nomination text, i.e. my own
   words, not a measurement.**

⇒ **Of ~52 read hits, 2 are on-plane and both are one-line asides inside the
pass-38 card-rail block. Under 4 %.** 🥇 **And the largest single referent is
this KB's own audit instrument** — 45 passes of reading licence bytes have
written "limitation of liability" into every file, so **the KB manufactures the
very lemma it would use to test its coverage of this plane.** A census that
counts is not merely uninformative here; it is **self-contaminating**.

🥇 **`delegat*` is captured too, and by a legislative instrument:** at 8/8 it is
overwhelmingly the EU's **delegated acts / Delegated Regulation** (`patterns.md:
2998, 3072, 6451-6478`, `trending.md:1274, 1311`) — *power delegated by a
legislature to a commission*, not *authority delegated by a payer to a program*.
**Two head lemmas, two different captors, one from the method and one from the
law.**

## 2. Predictions — frontiers sealed, with the discriminator stated first

| id | Prediction | Sealed frontier | Survival condition for the other side |
|---|---|---|---|
| **`46-P1`** | 🥇🥇🥇 **THE DISCRIMINATOR — THE AUTHORISATION/ALLOCATION SPLIT, MEASURED THE SAME DAY WITH THE SAME METHOD.** Split this one plane in two and census each half separately: **(A) authorisation proof** — artefacts that prove *what an agent was permitted to do* (mandate formats, signed intent, agent identity, delegated credentials, AP2/x402). **(B) loss allocation** — artefacts that compute or record *who bears the loss* when an agent-initiated payment goes wrong (apportionment, dispute-for-agent, reimbursement, recourse). I predict **A outweighs B by at least 20:1 in stars**, because A is **publishable by anyone** and B is **adjudicated only by a scheme, a court or a regulator**. ⇒ **H-E, tested on an INTERNAL contrast rather than against a baseline carried from another pass.** | **A : B ≥ 20 : 1** | **A : B ≤ 5 : 1 refutes it**, and a comparable B tier would mean loss allocation is being built in the open — which would refute H-E on its own plane. **5:1–20:1 is declared INDETERMINATE NOW and will NOT be reinterpreted afterwards.** |
| **`46-P2`** | **Asymmetric denominator floor, declared asymmetric on purpose.** `46-P1` is **VOID** unless **≥ 5** half-A repositories have their licence bytes read. Half **B is permitted to measure zero** — that is the prediction — but only if **≥ 6 distinct B needles** are run and each is recorded with its count. **An unprobed absence scores VOID, not a hit.** | **A ≥ 5 verified; B ≥ 6 needles recorded** | Fewer than 5 in A ⇒ the plane is reported unmeasurable, not poor. |
| **`46-P3`** | **STRUCTURE, not presence (`leg-3047-R7`). The captor is predicted BY NAME before searching:** GitHub's `liability` index is held by **accounting / balance-sheet** code (ledgers, proof-of-reserves-**liabilities**, actuarial reserving), not by responsibility-for-an-act. The KB already holds one specimen — `BitMEX/proof-of-reserves-liabilities` (`trends.md:7335`). | **≥ 50 % of the first 20 `liability` hits are accounting/ledger/actuarial or legal-document tooling, and 0 of 20 are agent liability** | **< 30 % ⇒ the word is NOT captured** and the probe is usable unmodified. |
| **`46-P4`** | **The acronym floor at FOUR characters (`44-R1` was measured at three).** Pass 38 reported `PISP in:name` → **459 repos, 0 of 8 heads an actual payment-initiation service provider**, and Clifford Chance's answer to this entire plane is *"apply existing **PISP** rules"*. I predict the floor **holds at 4 characters**: re-run returns a majority off-topic. | **`PISP` majority off-topic, reproducing pass 38** | A clean `PISP` tier refutes the floor at 4 characters and makes the lawyers' answer searchable. |
| **`46-P5`** | **Regional structure.** **At least 3 of 4 regions have NO agent-specific payment-liability instrument at all**, and where something exists it is a **scheme rule or a soft plan**, never a statute in force. | **≥ 3 of 4 regions empty; 0 regions with an in-force agent-liability statute** | **Any** in-force statute naming an AI agent as a liable or protected party refutes it. |
| **`46-P6`** | 🔴 **THE NAMED LOSABLE LINE. LATAM inverts the frame — for the sixth time.** Pass 45 won this line by predicting a *duty* and finding a duty **plus the only published carve-out on earth**. I predict LATAM's contribution here is again **a concrete operational fact rather than a liability rule** — Pix Automático / Pix by Approximation mechanics — and that **Brazil writes no agent-liability allocation whatsoever**. | **LATAM = mechanics, no allocation rule** | A Brazilian or Mexican instrument allocating loss for an agent-initiated payment refutes it. |
| **`46-P7`** | **A cut miss is a finding (14th consecutive carry-in).** Reading licence bytes will surface **≥ 1** repository whose badge and bytes disagree, or whose grant is non-canonical / mutilated. | **≥ 1 mismatch** | Zero across ≥ 10 licences read would be this KB's first clean sweep. |
| **`46-P8`** | 🥇🥇 **CONVERT A SECONDARY CLAIM INTO A PRIMARY READ — the cheap, high-value carry-in pass 45 asked for.** Pass 38 asserted from commentary that **AP2 puts dispute resolution out of scope**. `raw.githubusercontent.com` is one of the two hosts this session's network policy admits. I predict the **AP2 specification's own bytes** state a scope exclusion for dispute/liability, and that **no open spec on this plane assigns loss to a named party**. | **AP2 spec text excludes dispute/liability in its own bytes** | AP2 text that **does** allocate loss refutes it and rewrites `market.md:12242`. |

**Named losable line: `46-P6`.** Three passes running, naming the losable line has
not located the loss. **`46-P1` is the frontier I expect to be judged on**, and
unlike pass 45 it **cannot be won by an empty plane**: if both halves are empty
the ratio is undefined and `46-P2` voids the test. That is the lesson of `45-R8`
built into the instrument instead of written after it.

## 3. Method commitments (carried in, so they need no judgement later)

1. **Enumerate the licence filename with `ls-tree`**, then **read the bytes and
   cut them to the LAST clause** (`45-R2`). Never the badge.
2. **Suppress any licence verdict below 900 B** (`leg-3049`, anchored ladder v3) —
   a short file may be a pointer, not a grant.
3. **Word boundary on every uppercase needle** — `MIT` inside `LIMITATION`.
4. **Resolve every handle** with `git ls-remote --symref --exit-code`, including
   **≥ 2 invented control slugs that must be refused**.
5. **`ARCH?` cell in every table**, resolved by `search/repositories`, not HTML.
6. **Per-region searches, and write the gap down when a region returns nothing.**
7. **Count `connect_rejected` separately from `ENOTFOUND`** — never pool them.
8. **A search-engine claim is not a finding** — a repo is real only once
   `ls-remote` resolves it (`legal` pass 49 caught a fabricated 878★ repo this way).

**Seal:** the `sha256` of this file is recorded in the commit that adds it, which
is pushed **before the first search**.
