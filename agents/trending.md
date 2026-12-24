---
industry: financial
region: Global
updated: 2026-12-24
---

# Financial AI Agents — Trending Log

> **APPEND-ONLY.** Newest dated section at the top; everything below it is
> history and must not be rewritten.

## 2026-12-24 (pass 48)

**Plane: THE DUTY THAT CHANGES LAW — AI Act art. 19(2) and art. 26(6) ¶2, the
financial-sector carve-out.** Carried in from `legal` pass 50, which nominated
it for `financial` by name. Sealed envelope `00ddb2ea205d`, **6,008 B**,
committed and pushed as **`fe2804b` before the first search**.
**Scorecard: 5 HIT · 1 REFUTED · 1 PARTIAL · 1 VOID.**

### 🥇🥇🥇 The carve-out multiplies the duty by ten, and the instrument was deleted from the text

`48-P1` ✅ and `48-P2` ✅ together. Art. 19(2) **names no instrument** — it says
only "Union financial services law". What that resolves to for an investment
firm is **5 years, extensible to 7 on request, capped at 7** (ESMA, on MiFID II
art. 16(7) / DR 2017/565), against the AI Act's **6 months**.

⇒ **"We comply with the AI Act" is false for a regulated financial client**, and
false in the dangerous direction: the carve-out is not relief, it is a
**tenfold-longer duty wearing the word "exemption".**

🔑 **And the instrument used to be named.** An ECB opinion on the draft shows
art. 19(2) once referred to **credit institutions regulated by Directive
2013/36/EU**. It was **named in the draft and de-specified in the final text** —
the fourth time this fleet has found that *the word changed before the norm did*
(`legal`: `operador`, `usuario`, `provider`).

### 🥇🥇 `48-P5` ❌ REFUTED — and the one repo that refutes it is the find of the pass

I sealed **0** repositories for a retention-clock mapper. There is **exactly
one**: [`aryanpatel142006/shredsafe`](https://github.com/aryanpatel142006/shredsafe)
— *"Defensible disposal for financial advisors: AI-classified retention, Macie
risk scoring, and a tamper-evident audit log on AWS (Bedrock, Macie, Lambda,
**S3 Object Lock**)."*

**0 stars. Created 2026-10-05. Last pushed 2026-10-05 — the same day. No licence
file at 22 spellings across 4 branches.**

⇒ The artefact exists, is **exactly** on-plane, and is **unusable**: an
unlicensed repository grants nothing. **For the fourth consecutive pass in this
KB, the refuted line is the one that produced the headline.**

🔑 **Unplanned cross-KB corroboration:** its stack names **S3 Object Lock**, the
very mechanism `legal` p50 measured (`50-L4`) as having no open layer — 3 repos,
0–1 stars, **none licensed**. Two KBs arrived at that mechanism from opposite
directions and measured the same void. **The mechanism that stops a retention
duty from being quietly defeated has no reusable implementation on earth.**

### 🔴 `48-P6` ✅ (16th consecutive) — four badge↔bytes disagreements, scored only after the denominator closed

Pass 47's new defect class was *scoring before the denominator closes*. Not
repeated: all **19** repositories were read first, then scored.

1. **`intuitem/ciso-assistant-community`** (4,817 ★) — badge `NOASSERTION`;
   `LICENSE.md` is **965 B of per-directory licence map**: AGPLv3 for most of
   the tree, **MIT** for one n8n node directory, and the whole top-level
   `enterprise/` directory under the **intuitem Commercial Software License**,
   which *"requires a valid contract between the licensee and intuitem."*
   🔑 **Here the badge's abstention is CORRECT and a single-verdict read is
   wrong.** My own v5.1 detector returned a flat **`MIT`** — the first licence
   name it reached. **An open-core trap that reads as permissive.**
2. **`apache/fineract`** (2,754 ★) — badge `Apache-2.0`, **no `LICENSE` file**;
   two grants, `LICENSE_SOURCE` (12,315 B) and `LICENSE_RELEASE` (12,387 B).
3. **`lballabio/QuantLib`** (7,964 ★) — badge `NOASSERTION`; **BSD-3-Clause**
   with **no title anywhere in the file**, behind a 205-line copyright roster.
4. **`LetzCodeLuxembourg/k8s-eu-audit`** (12 ★) — badge `NOASSERTION`; `LICENSE`
   is **747 B**, the Apache *application notice*, not the 11,357 B grant.
   **Verdict SUPPRESSED: the grant is not in the repository.**

### 🔴 Three defects in my own instruments, all caught BEFORE publication

Pass 47's defects surfaced *after* a green run. This pass they surfaced *during*
construction, which is the improvement — but only because the cases were real
repositories and not imagined ones.

| # | Defect | Consequence had it shipped |
|---|---|---|
| 1 | Byte counts taken through `$(curl …)` — **command substitution strips every trailing newline** | Apache read **11,356** against a canonical **11,357**. **Every cross-pass byte comparison in this KB would have been off by one.** Fixed: fetch to a file. |
| 2 | Spelling probe lacked **`LICENSE.TXT`** (upper extension); `raw` is **case-sensitive** | Published a **FALSE ABSENCE** for `QuantLib`. Now 22 spellings. **A probe that can invent an absence is worse than no probe.** |
| 3 | Title ladder returned the **first name it reached** in a multi-licence prose file | Reported `ciso-assistant` as **MIT** when one subtree is **proprietary**. v5.2 adds `MULTI-PROSE`. |

**Honest limit, stated:** defect 1 was found only because `TradingAgents` is
canonical to the byte and the number *looked* wrong. **Without a known-value
control in the batch, an off-by-one is invisible.**

### `48-P7` ✅ — the unlicensed, re-tested under the corrected probe

`shredsafe` (0 ★) and `apache/fineract` (no `LICENSE` at any spelling). And
pass 47's claim re-tested under all 22 spellings: **`bitcoin-core/guix.sigs`
(410 ★) still has no licence file** — **`47-P8` confirmed, not corrected.**

### `48-P8` ✅ — DORA has the open tier; MiFID and CRD have none

| Instrument | Probe | Repos | Head |
|---|---|---|---|
| **DORA** | `dora compliance` | **410** | `intuitem/ciso-assistant-community`, 4,817 ★ |
| **DORA** | `dora register of information` | 35 | a 1 ★ spreadsheet dump |
| **MiFID II** | `mifid` | 153 | `bwbadger/mifid2-rts`, 18 ★, **last pushed 2018-06-17** |
| **MiFID II** | `mifid record keeping` | **0** | — |
| **CRD** | `crd` | 10,382 | 🔴 `cert-manager` — **Kubernetes Custom Resource Definitions** |

⇒ **A filing with a published machine taxonomy grows an open tier; an
internal-governance duty does not.** And **the only executable form of the
MiFID II RTS on GitHub has not been touched in eight and a half years.**

### 🔑 `48-R1` — THE ACRONYM-LENGTH FLOOR, fourth confirmation, and this plane is wholly below it

`44-R1` predicts a regulatory acronym under five characters cannot be used as a
probe. On this plane **all three core acronyms fail at once**:

| Acronym | Means here | Repos | What actually captures it |
|---|---|---|---|
| `roi` | **R**egister **o**f **I**nformation (DORA) | 32,764 | **Return On Investment** — `openlit`, AI-ROI observability |
| `crd` | **C**apital **R**equirements **D**irective | 10,382 | **Custom Resource Definition** — `cert-manager`, Kubernetes |
| `worm` | **W**rite **O**nce **R**ead **M**any | 17,599 | **the wormhole** — `magic-wormhole`, 23,177 ★ |

⇒ **The artefact, the regime and the storage mode that this duty runs on are
all named by sub-five-character acronyms, and all three are occupied.** This is
not bad luck: **a plane whose entire vocabulary is acronymic is structurally
unsearchable**, and that is a property worth knowing before a studio budgets
discovery time on it.

### Series at close

**Pattern 178–183 · trend 59–63 · pass 48 · noise `#487`–`#496`.**
Noise published from `max(rotation.json field financial = 456, local maximum
read in the files = #486) + 1` — **the field alone would have re-emitted 31
already-used ids.** Envelope `00ddb2ea205d` (6,008 B), sealed `fe2804b`,
`cmp`-verified byte-identical at close. **19 repositories byte-read** against a
floor of 5; **19/19 URLs verified**; **0 orphan headers and 0 filler rows.**

## 2026-12-24 (pass 47)

**Plane: THE DEFECTIVE PRODUCT — Directive (EU) 2024/2853, which makes software a
product, transposition due 9 December 2026 (fifteen days ago).** Carried in by
pass 46 as `3046-G3`, "highest-value single carry-in". Sealed envelope
`2ce47cc216a7`, **8,220 B**, committed and pushed as `b9aca95` before the first
search. **Scorecard: 5 HIT · 2 REFUTED · 1 VOID.**

### 🥇🥇🥇 The same qualifier, the opposite consequence — and it refutes my own sealed prediction

`47-P5` predicted the PLD's disclosure duty would be **unconditional**, and that
this would show `legal` pass 50's "EMEA conditions the duty to tenancy" headline
to be a property of the AI Act rather than of EMEA. **It is refuted.** Article
9(1) reads:

> the defendant is required to disclose **relevant evidence that is at the
> defendant's disposal**

That is the same species of qualifier as AI Act art. 26(6) and art. 19(1)
(*"to the extent such logs are under their control"*). ⇒ `legal` pass 50 is
**reinforced across a second, independent EMEA instrument**, not refuted.

🔑 **But the refutation bought something the hit never would have.** The two
qualifiers are identical and their consequences are **opposite**:

| | AI Act art. 19(1) / 26(6) | PLD art. 9(1) + 10(2)(a) |
|---|---|---|
| Qualifier | "under their control" | "at the defendant's disposal" |
| You do not have the log | duty does not reach it | **defectiveness is presumed** |
| Sanction | administrative **penalty** | **you lose the claim** |

⇒ **Under the AI Act, not having the evidence is an ANSWER. Under the PLD, not
having it is a LOSS.** The same missing log file is a fine under one EMEA
instrument and the entire case under the other. And recital 42 closes the escape:
evidence includes documents the defendant must **create *ex novo*** by compiling
or classifying material already at its disposal — so "I never generated that
report" is not a defence either.

🔴 **Primary text NOT read at source.** `eur-lex.europa.eu` `ENOTFOUND` (**39th
consecutive pass**), and the two reproduction hosts that carry the article text,
`pld.digiphile.law` and `policywindow.org`, are **also `ENOTFOUND`**. The art. 9(1)
wording above is quoted consistently by two independent reproductions via search
extract. **Recorded as secondary.** `47-P5` is scored REFUTED on that basis; it
would have scored VOID had the wording not been quoted verbatim anywhere.

### 🥇🥇🥇 `47-P1` ✅ — H-E confirmed, and `3043-R1` is refuted a THIRD time and is now DROPPED

| Half | Frontier (sealed) | Measured | Verdict |
|---|---|---|---|
| **A — claimant-side** (prove a product was defective) | **< 150 ★** | **≈ 0 ★ of on-plane tooling** | ✅ |
| **B — producer-side** (retain your own traceability) | **≥ 3,000 ★** | **67,110 ★ in the top 6 of `sbom` alone** | ✅ |

H-E said the halves must diverge because their access properties are opposite:
half B is callable by anyone on their own artefact, half A only by an injured
party through a court. **They diverge by more than four orders of magnitude.**
`3043-R1` predicted RICH on both, because "prove this product was defective" is
the most *reusable* question this KB has ever put to it. **Per the envelope's own
instruction, `3043-R1` is DROPPED, not re-stated a fourth time.**

**Denominator floor honoured:** the asymmetric floor required ≥ 5 repositories
with licence **bytes** read before half A's emptiness could count as a
measurement. **12 repositories, 13 licence artefacts.** Not VOID.

### 🥇🥇 A NEW CAPTOR SPECIES: the probe word is owned by LICENCE AND TERMS-OF-SERVICE BOILERPLATE

`47-P3` ❌ **REFUTED on the number** — I sealed **< 60** repositories and
predicted insurance or e-commerce capture. Measured: **115**, and the captor is
neither industry.

| ★ | Repo | What it actually is |
|---|---|---|
| 87 | `Rastaman4e/-1` | NiceHash platform **Terms of Use** text |
| 36 | `mdxedia/Awsome-Cash` | **Website Terms of Service** text |
| 26 | `NestieGuilas/Marketing-Platform-` | **Google Analytics Terms of Service** |
| 9 | `frankmalcolmkembery/GNU-GENERAL-PUBLIC-LICENSE-Version-3-...` | **a copy of the GPL** |

⇒ **`product liability` is a phrase that lives in warranty disclaimers, so the
repositories that "match" it are dumps of legal boilerplate — including licence
files themselves.** Every prior captor this fleet has recorded was an adjacent
*industry* (hardware, k8s, DevOps, a Bee Movie script). **This one is the
paperwork.** The sub-clause "the head is not finance" held; the mechanism and the
number did not. Scored REFUTED, and the species is the finding.

### 🔴 `47-P7` ✅ (15th consecutive) — three badge↔bytes disagreements, and I nearly scored it REFUTED on a partial denominator

1. **`virattt/ai-financial-agent`** (2,046 ★) — badge `NOASSERTION`, and its
   `LICENSE` is **552 B**: not the Apache grant (11,357 B) but the **Apache
   APPLICATION NOTICE**, the boilerplate meant for source-file headers. Its
   copyright line reads **"Copyright 2024 Vercel, Inc."** — a holder who is not
   the author, inherited from a template. **Verdict SUPPRESSED: the grant is not
   in the repository.** Reproduces `foundations.md:162` on a new repo and adds the
   holder mismatch. Last push **2025-08-19 — 16 months stale.**
2. **`openbq-org/OpenBB`** (76,924 ★) — badge `NOASSERTION`, bytes Apache-2.0 at
   **11,476 B = canonical 11,357 + 119 B of prepended custom header**. The header
   is *why* the badge abstains.
3. **`aboutcode-org/scancode-toolkit`** (2,710 ★) — badge `NOASSERTION`, and at
   root there is **no `LICENSE` at any spelling**, only `NOTICE` (2,333 B).
   🔑 **The licence-detection tool has no licence file at its own root.**

🔴 **Method note, published against myself:** after the first batch of 6 I had
**one** disagreement and wrote `47-P7` down as REFUTED, breaking a 14-pass
streak. The streak was intact; **my denominator was not finished.** Scoring a
prediction before its denominator closes is its own defect class, and it is new.

### `47-P8` ✅ — the unlicensed head, and the control that proves it is an absence

**`bitcoin-core/guix.sigs` (410 ★)** — head of `release attestation`, **no
licence file at any of 13 root spellings on `main` or `master`.** Confirmed as a
real absence rather than an unreachable repo by an **independent** check:
`git ls-remote` resolves it (`EXISTS`) while an invented slug does not.

### Series at close

**Pattern P175–P177 · trend 55–58 · pass 47 · noise `#472`–`#486`.**
Envelope `2ce47cc216a7` (8,220 B), sealed `b9aca95`, `cmp`-identical at close.
**5 HIT · 2 REFUTED · 1 VOID** — and for the third consecutive pass in this KB
the refuted line is the one that produced the headline.

## 2026-12-24 (pass 46)

**Plane: DELEGATION-TO-AN-AGENT — who is liable when an autonomous agent initiates
or cancels a payment it was authorised to make.** Sealed envelope `24253b5c17d5`,
**11,155 B**, committed before the first search (`49fd825`) and `cmp`-verified
byte-identical at close. Plane nominated by pass 45.

### 🥇🥇🥇 The discriminator was REFUTED, and that is the pass

| Half | Repos | Stars | Sealed | Measured |
|---|---|---|---|---|
| **A — authorisation proof** | 16 | **≈ 1,398 ★** | — | — |
| **B — adjudication / allocation** | 21 | **≈ 7,414 ★** | — | — |
| **Ratio A : B** | | | **≥ 20 : 1** | 🔴 **0.19 : 1** |

❌ **`46-P1` REFUTED**, inverted two orders of magnitude from the sealed frontier.
🔴 **99.5 % of half B is ONE repository** (`internet-court/internet-court-skill`,
**7,380 ★**); without it B is **34 ★ across 20 repos** and the ratio is **41 : 1**,
a clean hit. **The most extreme single-repo concentration this KB has measured**
(pass 44's write path was 75.7 %).

### 🥇🥇🥇 The refutation CONFIRMS H-E and kills the axis that produced it

`internet-court` adjudicates — but its own README says the skill *"lists the
judges as equals and **has no default**; the two agents pick one."* **It
standardises the CHOICE OF FORUM and allocates no loss to anybody.** Its named
judges are **GenLayer, Kleros and UMA** — crypto arbitration.

⇒ **The real cut is not authorisation vs allocation. It is ACCESS:** private
adjudication between consenting agents is **permissionless** (7,414 ★);
**regulated-payment loss allocation is permissioned and measures ZERO** —
`AI agent liability allocation` returns **0 repositories**, and
`unauthorized agent transaction reimbursement` returns **1, which is spam**.
**H-E survives a sixth plane; `3043-R1`, refuted a second time, is DROPPED.**

### 🥇🥇 The three-tier Apache taxonomy: `sha256` proves identity, never equivalence

Word-by-word diffs against the thrice-reproduced `c71d239df917` form:
**byte-identical** (`a-comm-evidence-protocol`, `a2a-x402`, + `syft`/`OpenLineage`
from `legal` p49) · **REFLOWED** (`atlas` 11,347 B — line wrapping only, **zero
words changed**) · 🔴 **REWORDED** (`attestix` 10,777 B — **three word-level
departures, one inside §4(d)**, appendix stripped and filled in).
**Byte length calls `atlas` and `attestix` equally non-standard and `sha256` says
all three differ; only a WORD DIFF separates the safe one from the altered one.**

### 🔴 A licence file CHANGED under this KB, and the control proves it is the subject not the instrument

`agents/top.md:3357` recorded `attestix` at **10,766 B `8640a127d492`** and
`:3380` recommended it to banks. It now reads **10,777 B `d9b2113bf02c`**.
`atlas`, measured the same day, **reproduces its recorded `447e21005671`
exactly.** ⇒ **Real drift in the subject.** Composition of the +11 B is an honest
gap (`3046-G1`) — the old bytes were not retained.

### 🥇🥇 `apache/fineract` has NO `LICENSE` FILE — it has FIVE licence artefacts, and source ≠ release

Enumerated with `ls-tree` on a blobless clone after a 7-spelling root probe
returned **nothing**:

| Artefact | Bytes | sha256-12 |
|---|---|---|
| `APACHE_LICENSETEXT.md` | 749 | `1420334db7dc` (**suppressed, < 900 B**) |
| **`LICENSE_SOURCE`** | **12,315** | `7e3b13f42d05` |
| **`LICENSE_RELEASE`** | **12,387** | `c86b4df35bc4` |
| `NOTICE_SOURCE` | 169 | `058cce5d20dc` |
| `NOTICE_RELEASE` | 357 | `25ed2574396d` |

🔵 **Pass 45 already closed `3034-G3` with the filenames — this is NOT a new
discovery and is not published as one.** What is new: 🔴 **the two manifests are
DIFFERENT FILES — `LICENSE_SOURCE` 12,315 B `7e3b13f42d05` vs `LICENSE_RELEASE`
12,387 B `c86b4df35bc4`, +72 B; `NOTICE_SOURCE` 169 B vs `NOTICE_RELEASE` 357 B,
+188 B.** Pass 45 found *which files exist*; **pass 46 finds that their contents
disagree.** Fork the source and `LICENSE_SOURCE` governs; ship a release and
`LICENSE_RELEASE` does. 🔴 **And my own 7-spelling harness returned "NO LICENCE"
on Apache's flagship — a measured false negative of this pass's own instrument,
caught by method commitment 1.**

### `46-P7` ✅ (14th consecutive) — four badge↔bytes disagreements

1. `internet-court` — badge **`NOASSERTION`**, bytes **MIT + an explicit carve-out**:
   *"This MIT license applies ONLY to the Internet Court–authored parts… It does
   NOT apply to anything under `vendored/`."* **One repo, N licence regimes** —
   `legal` p49's `arc-kit` law reproduces, and here the vendored set spans **33
   consortium members**.
2. `attestix` — badge Apache-2.0, bytes **reworded**.
3. `mojaloop/pisp-project` — **756 B, verdict SUPPRESSED by ladder v3.** The gate
   fired on real data for the second consecutive fleet pass.
4. `apache/fineract` — badge Apache-2.0, **no `LICENSE` file at all**.

### 🔴 The spam captor reproduces across industries

`legal` pass 49 named **SPAM-OCCUPIED** as a fifth probe-failure mode. Here
`agent payment liability` returns **10 repos** whose entire star mass is
**NiceHash terms of service (87 ★)** and **Google Analytics ToS pasted into a
repo (26 ★)**. **A plane can be simultaneously empty of code and occupied by
boilerplate with stars.**

### 🥇 `46-P3` ✅ with a captor the envelope did not anticipate

Of the first 20 `liability` hits: **13 of 20 (65 %)** are accounting/ledger/
actuarial or legal-document tooling, **0 of 20** are agent liability. But **6 of
20 are penetration-testing and malware tools** whose README carries a *liability
disclaimer* (`fluxion`, `HackerExploit-v2`, `WH-BotNet`, `default-creds`,
`oddsandendpoints-scripts`, `BuckshotRoulette`'s *"General Release of Liability"*).

🔑 **Unifying law, and it explains this KB's own census contamination:
`liability` appears most often where someone is DISCLAIMING it, not where someone
is BEARING it.** Captor #1 in the pre-search census was the **limitation-of-liability
clause of an open source licence** — 45 passes of licence auditing wrote the lemma
into all 8 files. **Same mechanism, two corpora.**

### 🔴 `46-R2` — the gate failed its adversarial test on the first run, 4th consecutive fleet pass

`compose/code/p46-the-word-diff/` ships the word-diff gate **with** its
adversarial suite: 2 controls + **6 planted defects**, offline. 🔴 **The POSITIVE
CONTROL failed first run** — reflowing a licence returned `SUPPRESSED` instead of
`REFLOWED`, because the compact surrogate reference dropped below the 900 B floor
once its whitespace was collapsed. **The control was testing the floor instead of
the reflow.** Fixed, and the failure is kept on the record: **the floor is
evaluated on raw bytes before anything else, so for genuinely short grants this
gate answers "unjudged", never "safe".**

**Verified on real bytes, reference = `c71d239df917`:** `a2a-x402` → `IDENTICAL`
· `atlas` → `REFLOWED` (**10 B differ, 0 words**) · `attestix` → `REWORDED`
(**3 departures, each named, including §4(d)'s `those`→`any`**) ·
`mojaloop/pisp-project` → `SUPPRESSED` (756 B). **All four published verdicts
reproduce from the tool.**

### Series at close

**Pattern P171–P174 · trend 50–54 · pass 46.** Envelope `24253b5c17d5`
(11,155 B), sealed `49fd825`, `cmp`-identical at close.
**Scorecard: 7 HIT · 1 REFUTED** — and per `45-R8` the one refutation is the only
line that taught anything. **This envelope was built so it COULD be refuted
(`46-P2`'s asymmetric floor makes an empty plane score VOID, not a win), and it
was.**

## 2026-12-23 (pass 45)

**Plane: REVOCATION — mandate cancellation, consent withdrawal, the right to stop
a recurring debit.** Sealed envelope `741f455a87ab`, **8,144 B**, committed
before the first search. Plane nominated by pass 44 because the two surviving
hypotheses make **opposite** predictions on it.

### 🥇🥇🥇 The verdict: H-E wins, `3043-R1` is refuted on this plane, and the margin is not close

| Hypothesis | Sealed prediction | Frontier | Measured | Verdict |
|---|---|---|---|---|
| **H-E** — the open tier tracks **permissionless access** | **POOR** (revocation is callable only by the account holder, through their own bank) | **< 400 ★** | **≈ 157 ★ across ~30 repos = 3.9 % of the write-path baseline** | ✅ **CONFIRMED** |
| **`3043-R1`** — the open tier measures **REUSABILITY** | **RICH** ("stop this debit" is asked by many parties about many accounts, and generalises across schemes) | **≥ 2,000 ★** | same 157 ★ | ❌ **REFUTED** |

The 400–2,000 ★ band was declared **INDETERMINATE in the envelope** and did not
have to be used: the measurement came in at **157 ★**, an order of magnitude
below the lower frontier. **Denominator floor honoured** — 15 repositories had
their licence bytes read, against a floor of 5, so this is a measurement and not
an absence dressed up as one.

🔑 **Why it matters more than a scoreboard line:** `3043-R1` was this KB's
*replacement* hypothesis, adopted one pass ago after H-E was retired. It has now
lost on the plane chosen specifically to discriminate between them. **H-E has
survived five planes and been wrongly pronounced dead twice.**

### 🥇🥇🥇 The finding that reframes the plane: the agents being built revoke AI AUTHORITY, not payment mandates

**552 ★ vs 1 ★**, same method, same day:

- **Agent-authority revocation** — `jaiyeoladev/nhi-authority` (**321 ★**,
  Apache-2.0), `Garudex-Labs/caracal` (**229 ★**, Apache-2.0),
  `MRJonam91/PersonalAgentProtocol` (2 ★, Apache-2.0). Computing what an AI
  agent may *still do* after its authority is withdrawn.
- **Payment-mandate revocation** — `Exohubb/mandateops` (**1 ★**, MIT), and then
  nothing with a star on it.

**A payment mandate has been legally revocable in the EU since PSD2 art. 64. An
AI agent's authority was not a category two years ago.** The open tier for the
new problem is already **three and a half times** the open tier for the old duty.

### 🔴 Five authors built the SAME agent in weeks, and it is the merchant's agent

`shraddha-1210/avirata` ("silent mandate death recovery"), `Yashvbhasme/AutoPaise`,
`shivangipriya/autopay-exit`, `Kiran460309/ai-revenue-recovery`,
`AdityaWagh19/Aegis` — all UPI AutoPay, all about a mandate that **failed**, all
chasing it back. **None of them cancels a mandate on the payer's request.**
🔴 **And all five have NO licence file at any root spelling**, enumerated with
`ls-tree` — so none is adoptable regardless of merit.

⇒ **The demand asymmetry, stated plainly: the market is building for lost revenue
(the merchant's loss) and not for stopping a debit (the payer's right).** Both
are the same API call in opposite directions.

### 🥇🥇 `45-R2` — ANCHOR THE LICENCE CUT TO THE LAST CLAUSE, NEVER THE FIRST

Two "short" licences this pass, identical at the head, opposite in meaning:

- `Garudex-Labs/caracal` — Apache-2.0 at **11,345 B**, −13 B, decomposed exactly:
  −1 B leading blank line, **−11 B because the appendix placeholder was FILLED
  IN as the licence instructs**, −1 B trailing newline. **Short because
  COMPLIANT.**
- `Ritu-parna-j/mandate-mirror` — MIT at **687 B**, ending at
  `WITHOUT WARRANTY OF ANY KIND.` **The entire limitation-of-liability clause is
  deleted.** Grant intact, indemnity gone. **Short because MUTILATED.**

🔴 **A truncated MIT is worse than no licence**: no licence stops a studio, this
one invites it in with the liability shield removed. Pass 43's trend 37 said the
cut "detects mutilated licences" — **it detects shortness, which is not the same
thing, and this pass separates them.**

## 2026-12-23 (pass 44)

**Plane: THE WRITE PATH — payment initiation.** Sealed envelope `bbaf5ac80a54`,
**14,541 B**, written `2026-12-23T01:38:08Z` before the first search and
`cmp`-verified byte-identical at close. The pass-43 nomination named this plane
and predicted it **RICH**; the pre-search census then split it, and the
narrowing came from the numbers rather than from the instruction.

🔴 **The census finding that decided the narrowing: this KB had written `Pix`
155 times in 8 of 8 files, `settlement` 233 times in 8 of 8 and `ISO 20022` 133
times in 8 of 8 — and had NEVER ONCE NAMED THE PARTY THAT INITIATES A PAYMENT ON
SOMEBODY ELSE'S ACCOUNT.** `PISP` **0**, `AISP` **0**, `ASPSP` **2**. The three
roles PSD2 invented score **2 hits in 2 files** between them, against **521 hits
in 8 of 8** for the rails they move money over. **The KB knew the pipe, the
message format and the national scheme, and did not know who is allowed to push
a payment down it. A rail without an actor is the one artefact an agentic
engagement cannot be built from, because an agent IS an actor.**

### 🥇🥇🥇 The finding that splits the plane in two, and the halves share no code

| Half | Head artefact | ★ | Licence | Pushed |
|---|---|---|---|---|
| **Unregulated agentic write path** | `x402-foundation/x402` | **6,882** | **Apache-2.0** | **2026-12-22** |
| **Regulated bank write path** | `bacen/pix-api` (a SPEC) | 3,027 | 🔴 **NO LICENCE FILE** | 2026-12-18 |
| — its most-starred actual CODE | `adorsys/xs2a` | 154 | 🔴 **AGPL-3.0** | 2026-07-20 |
| — the UK, whose cVRP went live 2026-06-02 | 4 repos | **0 ★** | — | — |

**`x402-foundation/x402` by itself outweighs the entire regulated write-path
open tier (≈ 4,000 ★, of which 75.7 % is one unlicensed central-bank spec).**
The protocol no financial regulator authored beats, single-handedly, every piece
of open code written for the one that fifteen years of European payments law
compelled into existence. **x402 moved to a Linux Foundation-hosted foundation
in July 2026; AP2 v0.2 (28 April 2026) added "Human Not Present" payments and
moved to the FIDO Alliance.**

⇒ **`3043-R1` IS REFUTED IN ITS STRONG FORM, AND ITS OWN ANCESTOR BEATS IT.**
`3043-R1` says the open tier measures **reusability** — many parties asking the
same question about many accounts. By that rule the regulated write path should
be the richest surface in finance: every bank in Europe is *compelled* to expose
it and the spec is identical across all of them. It is poor. **H-E — "the open
tier tracks permissionless access" — which this KB had retired as settled after
four planes, predicts the measured split exactly.** You cannot call a PISP
endpoint without an FCA or BaFin authorisation, which makes the regulated write
path the **least** permissionless surface in finance; x402 is an HTTP header
anyone can implement. 📌 **Compulsion by law does not create an open tier.
Callability without authorisation does.**

### 🥇🥇 Two brand-new MIT agents advertise the absence of the write path as a feature

`intel/trends.md` §3 has recorded for several passes that *"every
permissively-licensed open-banking agent asset found here is read-only by
design"*. Until today that was an inference from reading code. **It is now a
self-report, twice, from unrelated authors:**

| Repo | Created | Licence (BY BYTES) | Its own description |
|---|---|---|---|
| https://github.com/quisharoo/open-banking-mcp | **2026-11-15** | **MIT**, 1,086 → cut **1,020 / `fe2a9817987f`** | *"A local, **read-only** MCP server that lets your AI agent read your own bank"* |
| https://github.com/razvangirgiz/bilan | **2026-12-05** | **MIT**, 1,075 → cut **1,020 / `fe2a9817987f`** | *"Local-first, **read-only** multi-currency Open Banking ledger & universal MCP"* |

**Five weeks apart, two authors, the same restriction stated in the shop
window.** And the hole is exact: **`payment initiation agent
created:>2026-11-01` returns `total_count: 0`** — not one repository created in
the last seven weeks names both halves of this plane.

### 🥇 The recurring-write agents are all Indian, and they exist to handle FAILURE

Seven class-D artefacts, six created **September–December 2026**, and **five of
the seven exist to handle a mandate that already failed** — "retry sequencer",
"silent mandate death", "recovery engine". Reported NPCI figures put top-ten
banks at ~**1.8 bn UPI e-mandate transactions in July 2026**, ~**3×** the 585 mn
a year earlier, with ~**70 % failing**, mostly for want of funds at the moment
the mandate fires. **A tripling volume with a majority-failure rate produces
seven recovery agents and no initiation library.** Table and licences in
`verticals/solutions.md`.

### 🥇🥇 `44-R1` — THE ACRONYM-LENGTH FLOOR, the first noise law that PREDICTS

| Probe | Chars | `total_count` | On plane | Namespace owner |
|---|---|---|---|---|
| `SCA in:name` | 3 | **687,953** | **0 of 6** | `scalability`, `scan`, `scalar`, `scala` |
| `VRP in:name` | 3 | **9,598** | **0 of 6** | Google **V**ulnerability **R**eward **P**rogram (1,715 ★) first, Vehicle Routing Problem third |
| `AISP in:name` | 4 | **2,458** | **0 of 8** | **AI**+`sp` |
| `PISP in:name` | 4 | **459** | **0 of 8** | **Pi**+`sp` — Raspberry Pi tooling, all eight |
| `ASPSP in:name` | **5** | **33** | **4 of 6** | **the plane keeps it** |

**The mechanism is RE-SEGMENTATION, not acronym rivalry** — the token is
absorbed as a substring of a longer ordinary word or brand. **Fifth named noise
species and the first that is predictive**: `energy` c64 measured TOKENISATION,
`enterprise` c65 SATURATION, `gaming` c59 OCCUPATION, pass 43 here
SELF-DEVOURING VOCABULARY, and **none of the four tells you in advance whether a
probe will work. This one does, from the character count.** The envelope sealed
`VRP` as lost to the Vehicle Routing Problem and it is lost to a **bug bounty
programme** first, so the species is right and the occupant was wrong.

🥇 **And the same defect was found inside this pass's own licence detector.**
A gate asserted the title anchor would **miss** an untitled MIT body. **It fires
instead — because the MIT grant says `without limitation`, and `LIMITATION`
contains `MIT`.** A false positive reached by the wrong evidence is worse than a
miss, because a miss is visible in the output. **`MIT` inside `LIMITATION` and
`SCA` inside `SCALABILITY` are one phenomenon**, and this KB had been carrying
them as two unrelated defects.

### 🔴 The legal answer to agentic payments is a role nobody can search for

A **Clifford Chance** roundtable note (August 2026) argues agent-initiated
payments need **no new liability regime** — only *"application of existing
**PISP** rules to a new authorisation mechanism."* **This KB had written `PISP`
zero times in zero files, and `PISP in:name` returns 459 repositories of
Raspberry Pi tooling.** ⇒ **The answer the lawyers give is a role that neither
this knowledge base nor GitHub's index can name.** Meanwhile the loss allocation
that *is* settled runs the other way: the **Visa Rules** of **18 April 2026**
reportedly hold a cardholder answerable for an agent's actions *"as if the
Cardholder initiated the Transaction"*, with **no agent-specific dispute
condition**; **AP2 puts dispute resolution out of scope**; **HM Treasury's
14 July 2026 plan** recommends a trust framework covering agent-transaction
liability. ⚠️ All secondary-grade — **5 of 5 primary hosts refused**
(`connect_rejected, HTTP 403`; **0 `ENOTFOUND`**, counted separately).

### 🎯 Envelope marker and what it cost

**9 predictions · 2 clean hits · 2 number-hit-mechanism-refuted · 3 splits ·
2 outright refutations.** The
envelope said *"expect to lose two"* and **exactly two were lost outright**, for
the second consecutive pass. The **declared losable line `44-P3` was indeed
lost** — and **in a region the envelope did not name**, so *"naming the losable
line does not locate the loss"* **reproduces for a second consecutive pass and
is now a rule rather than an observation.** Full scoring in
`compose/predictions_pass44.md`.

🔴 **The most instructive loss is `44-P1`.** Its number is a **HIT** on both
sealed instruments and its **mechanism is refuted**: the plane is rich, and rich
for reasons that contradict the mechanism predicted. **Scored as one line it
would have been a win and would have taught nothing.** Seventh consecutive pass
in which separating `C` from `M` paid.

## 2026-12-19 (pass 43)

**Plane: THE MISSED DEADLINE — the late-filing penalty, the extension that stops
the clock, and the cure.** Sealed envelope `90d67f64ac90`, **12,405 B**, written
`2026-12-19T03:35:38Z` before the first search. The pass-42 nomination said
"measure the DEADLINE"; the pre-search census found `deadline` at **252
word-boundary hits in 8 of 8 content files** and `late filing`, `due date`,
`12b-25`, `cure period`, `tolling`, `safe harbor` and nine more at **exactly
zero** — so the plane was **narrowed in the envelope to the consequence layer**,
not re-searched. 🔴 **`penalty` scores 18 hits and NOT ONE of them is in a file
that holds an artefact** (`agents/top.md` 0, `repos/foundations.md` 0,
`repos/trending.md` 0, `verticals/solutions.md` 0, `compose/patterns.md` 0).

### 🥇🥇🥇 The finding that inverts how this KB has read tier richness for 42 passes

**Companies House — the ENFORCER — publishes its entire late-filing penalty
machinery as open source: 11 repositories, every one MIT by bytes, 7 stars in
total.** ANBIMA — which publishes nothing but **an HTML page of bank holidays** —
has **14 independent repositories and 188 stars** built to scrape it.

**The obligant that published the most got the smallest tier, and the obligant
that published the least got the largest.** `3043-R2`, which `legal` sealed one
pass ago as *"tier follows whether the obligant publishes a consultable SERVICE
or only a TEXT"*, is **refuted and inverted on this plane**.

The replacement is `3043-R1`: **the open tier measures REUSABILITY, not
openness.** Code whose audience is many duty-bearers asking the *same* question
("when is the next business day in Brazil?") accumulates stars. Code whose only
possible user is the enforcer itself — *pay your fine, appeal your fine, request
your extension* — cannot accumulate anything, however permissively it is
published, because it has an audience of one.

And the corollary, `3043-R2'`, which matters commercially: **a TEXT does not
produce a POOR tier, it produces a REDUNDANT one.** ANBIMA's page has no API, so
**nine parties each wrote the same scraper** — in Python, R, Java, Clojure,
Elixir and one hand-maintained JavaScript array. Companies House published the
running service, so **nobody wrote a client at all.** ⇒ **A rich open tier can
be evidence of obligant FAILURE, and a poor one evidence of obligant SUCCESS.
Do not read "rich substrate" as "good plane to build on" without asking which.**

### New this week on the consequence plane

- 🥇🥇 **[`companieshouse/lfp-extensions-prototype`](https://github.com/companieshouse/lfp-extensions-prototype)
  — 1 ★, MIT by bytes (1,105 B → 1,020 B / `fe2a9817987f`), branch `master`.**
  **The instrument that STOPS the clock, in open source.** The envelope
  predicted class B (extension) would be bare. It is not bare; it has one star.
  🔴 **This row nearly did not exist: a six-name licence probe reported "no
  licence file" and `ls-tree` found `LICENCE.txt` — British spelling *and*
  `.txt`, a combination the probe never tried. See the method note below.**
- 🥇 **[`companieshouse/penalty-payment-api`](https://github.com/companieshouse/penalty-payment-api)
  — 1 ★, MIT (1,072 B → 1,020 B), pushed 2026-12-17, two days before this pass.**
  The UK registrar's live backend for *collecting the fine it levied*. With
  [`penalty-payment-web`](https://github.com/companieshouse/penalty-payment-web)
  (2 ★) and
  [`penalty-payment-error-reporter`](https://github.com/companieshouse/penalty-payment-error-reporter)
  (1 ★) it is a complete, running, MIT payment rail for a statutory penalty.
- 🥇 **[`companieshouse/lfp-appeals-api`](https://github.com/companieshouse/lfp-appeals-api)
  (1 ★, MIT, 2026-10-28) + [`lfp-appeals-frontend`](https://github.com/companieshouse/lfp-appeals-frontend)
  (1 ★, MIT, 2026-12-09).** The CURE class, class E, and the only
  implementation of a statutory appeal workflow in open source anywhere.
  📌 `lfp-appeals-frontend` spells its file **`LICENCE`**, its three siblings
  spell it `LICENSE`, and the five prototypes spell it `LICENCE.txt`. **One org,
  three spellings, 11 repos.**
- 🥇🥇 **[`wilsonfreitas/python-bizdays`](https://github.com/wilsonfreitas/python-bizdays)
  — 96 ★, MIT **but ABRIDGED**, pushed 2026-11-23** — the single largest
  artefact on the plane, and **invisible to every English-language query run
  this pass.** With [`R-bizdays`](https://github.com/wilsonfreitas/R-bizdays)
  (59 ★, no SPDX) it is **155 ★ that `business day calendar holiday finance`
  returned not one of.** The token that finds it is `bizdays`, a Brazilian
  coinage. ⚠️ **Licence caveat, measured not assumed:** its MIT text cuts to
  **960 B**, 60 B short of the constant, and `difflib` locates the gap exactly —
  the ten words *"COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER"*
  **are missing from the warranty disclaimer.** It is MIT-shaped with a damaged
  liability clause. Treat as adoptable only with counsel's sign-off.
- **[`qinisolabs/bizdays`](https://github.com/qinisolabs/bizdays) — 1 ★,
  Apache-2.0 (11,336 B → 10,056 B / `bc84cb6435e7`), pushed 2026-06-22.**
  *"Verified business-day math for AI agents: holidays + per-country weekends,
  not guesses."* **The only artefact on the plane that names agents as its
  consumer**, and it exists because somebody noticed an agent will confidently
  invent a settlement date. The most directly adoptable agentic row here.
- **[`danfry1/bizdate`](https://github.com/danfry1/bizdate) — 1 ★, MIT
  (1,020 B / `fe2a9817987f`), pushed 2026-12-14.** TypeScript business days,
  market calendars, day-count conventions **and exact interest** — the only
  artefact that spans class A and class C in one package.
- **[`Crane-lupert/us_sec_form_nt_late_filing_xs`](https://github.com/Crane-lupert/us_sec_form_nt_late_filing_xs)
  — 0 ★, MIT, 2026-10-11** and
  **[`SmileMiata/sec-10k-nt-filing-event-dataset`](https://github.com/SmileMiata/sec-10k-nt-filing-event-dataset)
  — 0 ★, MIT, 2026-09-17.** Lateness read as *alpha*: an `NT 10-K` body mined
  for a forward restatement signal. 🔴 **The entire North American presence on
  this plane is these two repos and zero stars between them** — against a
  regime whose extension form the whole world knows by number.
- **[`julianlaycock/aifmd-toolkit`](https://github.com/julianlaycock/aifmd-toolkit)
  — 1 ★, Apache-2.0 (10,778 B → 9,531 B / `23c5c3b17859`), 2026-03-12.** AIFMD II
  CLI: sanctions screening, LEI validation **and filing-deadline tracking** —
  class D, EMEA.
- **[`CrmLeaf/epfo-penalty-calculator`](https://github.com/CrmLeaf/epfo-penalty-calculator)
  — 0 ★, MIT, 2026-08-14.** Interest under s.7Q and damages under s.14B on
  delayed Indian provident-fund deposits. **The only true class-C penalty
  CALCULATOR with a verified permissive licence on the plane**, and it is 0 ★.
- **[`Sreenivas-Sadhu-Prabhakara/roc-mca-llp-filing-deadline-penalty`](https://github.com/Sreenivas-Sadhu-Prabhakara/roc-mca-llp-filing-deadline-penalty)
  — 0 ★, MIT, pushed 2026-12-18 — YESTERDAY.** India's MCA filing calendar with
  penalties: AOC-4, MGT-7, DIR-3 KYC, DPT-3. 🔴 **`MCA ROC filing due date India
  AOC-4 MGT-7` returns `total_count: 0` — a query naming four of this repo's own
  form numbers does not find it.** Another `search/repositories` false negative,
  the defect `agents/top.md` documents; it was found under `late filing penalty`.
- **[`86hc-compliance/awesome-hong-kong-corporate-compliance`](https://github.com/86hc-compliance/awesome-hong-kong-corporate-compliance)
  — 5 ★, MIT, 2026-10-18.** Statutory filing calendar for Hong Kong. The APAC
  class-A head, and the whole of APAC on this plane is **3 repos / 5 ★**.

### 🔴 Method correction this pass earned the hard way — a licence probe must not guess

A six-name probe (`LICENSE`, `LICENSE.md`, `LICENCE`, `license`, `LICENSE.txt`,
`COPYING`) reported **`NO-LICENCE-FILE` for five Companies House repositories**.
`git ls-tree -r` found **`LICENCE.txt` in 5 of 5 on the first try**, and all
five read **1,105 B → 1,020 B / `fe2a9817987f`, canonical MIT**.

📌 **The probe tried both spellings and both extensions and still missed their
CROSS PRODUCT.** Pass 42 documented the case-sensitivity version of this defect
(`bacen/pix-api`, `readme.md` vs `README.md`); this is the same defect wearing a
different hat, and the general fix is not a longer guess list — **it is to stop
guessing: enumerate with `ls-tree`.** Enumeration was run on 9 repos this pass
and was right 9 times; guessing was wrong 5 times out of 28.

🔴 **Had the guess been trusted, this log would have published "the only
extension instrument in open source is unlicensed" — the exact inverse of the
truth, about the single most interesting artefact on the plane.**

Enumeration also found what no probe would have asked for:
**[`TechnoOptics/legal-data`](https://github.com/TechnoOptics/legal-data) carries
`LICENSE-CODE` (MIT) *and* `LICENSE-DATA` (CC BY 4.0)** — **two licences split by
ARTEFACT TYPE**, where the API reports one value. US statutes of limitations
across 51 jurisdictions: the code is vendorable, the data is attribution-bound.
**Six repositories were confirmed to have no licence file anywhere in the tree**,
including `miradulo/isda_daycounters` (27 ★, the most-starred ISDA day-count
implementation in existence) — **enumerated, not assumed, and therefore not
adoptable.**

## 2026-12-19 (pass 42)

**Plane: statutory regulatory filing — the INTAKE and VALIDATION layer** (XBRL /
iXBRL / xBRL-CSV). Sealed envelope `7753aa4539a4`, **15,553 B**, written
`2026-12-19T02:37:23Z` before the first search. **Nominated by pass 41 and found
PRE-ANSWERED: `xbrl` = 101 word-boundary hits in 8 of 8 content files. Plane
REOPENED AND NARROWED to the intake layer, not re-searched.**

### New this week on the filing plane

- 🥇🥇 **[`Arelle/EdgarRenderer`](https://github.com/Arelle/EdgarRenderer) —
  163 ★, Apache-2.0 BY BYTES (3,206 B / `8c51bb2d3293`), branch `master`.** Its
  licence file says it was *"created by staff of the U.S. Securities and
  Exchange Commission"* under 17 U.S.C. 105. **The renderer behind every
  interactive-data filing on EDGAR is open source and lives in a THIRD PARTY'S
  ORG.** API reports `NOASSERTION` and is wrong. **At 163 ★ it outranks every
  repo in `org:sec-gov`.**
- 🥇 **[`companieshouse/account-validator-api`](https://github.com/companieshouse/account-validator-api)
  — 1 ★, MIT (1,072 B → 1,020 B / `fe2a9817987f`), pushed 2026-12-15.** The UK
  registrar's own XBRL validation backend, four days before this pass. Part of
  a **630-repo** org that publishes its entire running filing service:
  `accounts-filing-web` (2026-12-17), `accounts-filing-api` (2026-11-18),
  `company-accounts.api.ch.gov.uk`, `company-accounts-library` (2026-10-26).
  **One star for the thing the regulator actually runs.**
- 🥇 **[`European-Securities-Markets-Authority/esef_toolkit`](https://github.com/European-Securities-Markets-Authority/esef_toolkit)
  — 9 ★, EUPL-1.2 by bytes (13,827 B / `faa91abbc2c4`).** ESMA owns a GitHub
  org and publishes ESEF tooling. **OSI-approved but RECIPROCAL — do not vendor.**
- **[`xbrlus/xule`](https://github.com/xbrlus/xule) — 38 ★, Apache-2.0, raw
  11,357 B = `apache/.github` VERBATIM, pushed 2026-11-03.** An open XBRL
  processor for business **rules**. The most adoptable operator artefact found.
- **[`greedo/python-xbrl`](https://github.com/greedo/python-xbrl) — 235 ★,
  Apache-2.0.** **Closes a gap this KB named in writing**: `repos/foundations.md:364`
  listed `py-xbrl` (GPL-3.0) as "the most capable parser, not because it is safe
  to vendor." There is a permissive alternative with 79 more stars.
- **[`nKiNk/openKINDart`](https://github.com/nKiNk/openKINDart) — 5 ★,
  Apache-2.0, pushed 2026-12-16.** The **only maintained FILER-SIDE agent on the
  entire plane**: writes DART `.dsd` / KIND `.ksd` disclosure files and validates
  the financial statements. The duty-bearer's tool exists exactly once.
- **[`andrewharrop/SEDARPlus`](https://github.com/andrewharrop/SEDARPlus) — 6 ★,
  MIT (1,070 B → 1,020 B / `fe2a9817987f`).** 🥇 **CANADA — the standing gap,
  carried open since pass 39, is CLOSED BY MEASUREMENT.** Programmatic access to
  the CSA's SEDAR+. ⚠️ **Dormant 40 months. The honest finding is "one artefact,
  unmaintained", not "covered."**
- **[`eddmpython/dartlab`](https://github.com/eddmpython/dartlab) — 233 ★,
  Apache-2.0, pushed 2026-12-12.** Korean DART **and** SEC EDGAR in one schema —
  the only cross-register library on the plane.
- **[`chrisryugj/korean-dart-mcp`](https://github.com/chrisryugj/korean-dart-mcp)
  — 133 ★, MIT.** 83 OpenDART endpoints behind 15 MCP tools.
- **[`cyanheads/secedgar-mcp-server`](https://github.com/cyanheads/secedgar-mcp-server)
  — 12 ★, Apache-2.0, pushed 2026-12-15.** The permissive US counterpart to the
  AGPL `sec-edgar-mcp` (388 ★) this KB already carries.

### The role census — four roles, and the fourth was not in the seal

| Role | Repos | ★ | Mass | Repos |
|---|---|---|---|---|
| CONSUMER | 26 | **4,797** | **77.2 %** | 52.0 % |
| ADVERTISER | 7 | 1,000 | 16.1 % | 14.0 % |
| OPERATOR | 14 | 397 | 6.4 % | **28.0 %** |
| **FILER** | 3 | **18** | **0.3 %** | 6.0 % |

🥇 **The legally obligated party holds 0.3 % of the mass. The party with no duty
holds 77 %.** And **the operator's repo share (28 %) is 4.4× its mass share
(6.4 %)** — regulators write plenty of code nobody stars. ⇒ **Stars measure
readership, repo count measures obligation, and the instrument decides the
verdict.**

### Noise series `#395`–`#401` — index collisions, head read not assumed

`noise_series_next` taken as `max(shared 395, local 293+1)` = **395**.
🔴 **The local/shared offset was 102 and is published.**

| # | Term | `in:name` | On-plane in top 3 | Occupant |
|---|---|---|---|---|
| `#395` | `ESEF` | **180** | **3 of 3** | 🥇 **CLEAN** — `trr266/esef-website` (9 ★), ESMA's toolkit, `trr266/ESEF.jl` |
| `#396` | `DFP` | 3,743 | **0 of 3** | `dfply` (892 ★, a dplyr clone), `DFPlayer` (584 ★, iOS audio), `dfps` (419 ★, Android refresh rate). **Brazil's *Demonstrações Financeiras Padronizadas* loses to an audio player** |
| `#397` | `ITR` | 14,333 | **0 of 3** | 🥇 `iTransformer` (2,260 ★). **SPECIES NEW TO THIS KB: two countries' statutory filing acronyms collide on the same three letters** — Brazil's *Informações Trimestrais* and India's *Income Tax Return* (genuinely at rank 3, `karanb192/itr-wala`) — **and the index awards it to a neural network architecture** |
| `#398` | `CFSS` | 559 | **0 of 3** | `cloudflare/cfssl` (**9,540 ★**). 🥇 **The head EXCEEDS its own `total_count` by 17×, by substring** — reproducing `legal` pass 43's `ITAR`/`ITArticles` anomaly in a second industry |
| `#399` | `DERA` | 5,786 | **0 of 3** | `derailed_benchmarks` (3,063 ★), raindrop removal, deraining. **The SEC's own Division of Economic and Risk Analysis loses to Rails benchmarks** |
| `#400` | `iXBRL` | **61** | **3 of 3** | 🥇 **The cleanest term in the series**, head `Arelle/ixbrl-viewer` |
| `#401` | `SIRS` | 1,848 | **0 of 3** | an infrared small-target dataset (268 ★) and a Limbus Company macro |

📌 **The law this series has been looking for, now measured with a sign: the two
terms with 3-of-3 on-plane heads are the two SMALLEST counts (61 and 180), and
every term above 500 returned 0 of 3. A HIGH count reliably predicts
contamination; a LOW count predicts nothing on its own. Count is informative in
exactly ONE direction** — which is why pass 41's carry-in 4 was right to forbid
it as a *cleanliness* frontier while leaving it usable as a *contamination*
warning.

### Homonyms inside this KB itself

Run `-w` with the unbounded count beside it, per pass 41 defect 3.
**`SEC` = 60 `-w` hits but 1,277 unbounded** — a **21× contamination ratio**,
the worst this KB has measured, because `sec` is a substring of `second`,
`section`, `security` and `securities`, **all of them plane vocabulary**.
`MCA` = **0 `-w` / 3 unbounded**. `10-K` and `financial reporting` = **0 and 0**,
so the plane's most ordinary English phrase appears nowhere in a 2.7 MB KB
about financial services.

## 2026-12-18 (pass 41)

**Plane: US residential mortgage origination and servicing.** Sealed envelope
`c7448a58fe51`, 13,329 B, written before the first search.

### New this week on the mortgage plane

- 🥇 **[`cfpb/hmda-platform`](https://github.com/cfpb/hmda-platform) — 107 ★,
  CC0-1.0, pushed 2026-12-18 (TODAY), branch `master`.** The US regulator's own
  HMDA submission backend, under a **public-domain dedication**. Sister repos
  pushed within the week: `cfpb/hmda-frontend` (17 ★, 2026-12-17). **The most
  adoptable asset measured on this plane, and a regulator published it.**
- **[`apache/fineract-loan-origination`](https://github.com/apache/fineract-loan-origination)
  — 20 ★, Apache-2.0, pushed 2026-12-17, branch `main`.** The only *maintained
  permissive purpose-built* origination component in existence at any size.
- **[`leduykhuong-daniel/agentic-los`](https://github.com/leduykhuong-daniel/agentic-los)
  — 10 ★, Apache-2.0, pushed 2026-12-16.** Agentic LOS on
  LangChain/LangGraph/LangFuse + RAG. Individually owned.
- **[`confluentinc/workshop-mortgage-underwriting-agentic-system`](https://github.com/confluentinc/workshop-mortgage-underwriting-agentic-system)
  — 40 ★, Apache-2.0, pushed 2026-12-09.** Agentic underwriting **workshop**.
- **[`rh-ai-quickstart/multi-agent-loan-origination`](https://github.com/rh-ai-quickstart/multi-agent-loan-origination)
  — 20 ★, Apache-2.0, pushed 2026-11-04.** Red Hat quickstart, inquiry →
  underwriting.

### 🔴 Licence correction that would have entered this KB as a false positive

**[`larsiusprime/openavmkit`](https://github.com/larsiusprime/openavmkit) — 101 ★,
pushed 2026-12-17.** The API reports **`NOASSERTION`**. The bytes (1,122 B,
`a7f2551b9507`) read *"dual-licensed … AGPL-3.0 … Commercial License"* plus a
**CLA to sign via DocuSeal**. ⇒ **Not permissively adoptable.** Eighth
consecutive pass in which reading `default_branch` before fetching bytes avoided
a 404, and the second in which `NOASSERTION` concealed copyleft rather than
absence.

### Gaps this pass

- **Agentic servicing: nothing.** `"mortgage servicing"` = **89 results, head
  8 ★**; `"loan servicing"` = **553, head 9 ★**.
- **APAC, measured in CJK for the first time** (see the channel defect in
  `intel/trends.md`): Japan **71 results / head 7 ★**, Korea **11 / head 4 ★**
  (`digitalwooribank/API_Loan_House_Mortgage`, bank-published, dead 2021),
  China `房贷` **347 but head-contaminated**. **Thin by measurement, not by
  blindness.**
- **Canada: absent again.** No Canadian mortgage-AI repo or OSFI material
  surfaced. **Inherited gap, declared not quietly dropped.**


## 2026-12-15 (pass 40)

**Plane: retail insurance claims (motor/home).** Sealed envelope
`f420e1225498`, 10,378 B, written before the first search.

**New on-plane agentic assets this pass (all verified PRESENT):**

- `anandapurva55/agentic-claims-adjudication-aws` — **285 ★, MIT**, pushed
  **2026-12-14**. Multi-agent motor claims adjudication (Bedrock, Strands,
  QLoRA, RAG, MCP, AgentCore memory, guardrails, HITL). **Was already cited in
  this KB and is now measured: it is 71.8 % of the agentic mass on this plane.**
- `martaldsantos/agentic-ai-hack` — **68 ★, MIT**, Azure multi-agent challenges
  built on insurance claim processing workflows.
- `viczommers/Tempus-Cura` — 4 ★, MIT, agentic claims + appointment workflow.
- `SANKETBARDE/FNOL_Claim_Extraction` and `Rakshitha-a18/llm-fnol-assistant` —
  2 ★ each, unlicensed. **The entire FNOL agent population is ≤ 2 ★.**

**General-finance agentic tier re-measured today** (context, off-plane):
`TauricResearch/TradingAgents` **126,415 ★ Apache-2.0** (pushed 2026-12-13;
corroborates the 124,800 ★ reported on 2026-12-04 — consistent growth, so the
secondary source checks out), `AI4Finance-Foundation/FinGPT` **21,813 ★ MIT**
(pushed today), `AI4Finance-Foundation/FinRobot` **8,585 ★ Apache-2.0** (pushed
today), `virattt/ai-financial-agent` 2,046 ★ NOASSERTION (stale 2025-08-19).

🔴 **A trending list said "foundation model, trending" about a repo that has not
moved in eight months.** `shiyu-coder/Kronos` measures **49,412 ★ MIT but last
push 2026-04-13**. **Star mass is not activity; this KB records both columns for
exactly this reason.**

🔴 **`OpenBB-finance/OpenBB` returns HTTP 422 to `repo:owner/name` again** —
second consecutive pass, same failure, so it is a stable property of this
session's scope and not a transient.

## 2026-12-15 (pass 39)

**Plane: securities post-trade settlement** — ISO 20022 `sese.*`/`semt.*`, the
ISO 15022 estate underneath it, and the T+1 clock on top. Nominated **by name**
in pass 38's sealed text and run unchanged.

**The agent news on this plane is that there is none, and it is now measured.**
Front-office agent mass certified this pass: **366,558 ★** across 8 repos
(`TradingAgents` 126,414 Apache-2.0 · `OpenBB` 76,381 · `ai-hedge-fund` 65,128
MIT · `qlib` 51,092 MIT · `FinGPT` 21,813 MIT · `FinRL` 17,313 MIT · `FinRobot`
8,585 Apache-2.0 · `agents-for-openbb` 417 MIT). **Post-trade agent mass: 0 ★.**
No agent in any licence names settlement, custody, CSD reconciliation, fails
prediction or corporate actions.

**New this week on the settlement side, such as it is:**

- `Nishit-Fin/equity-settlement-recon` (MIT, 1 ★) — **created 2026-12-01**,
  three-way reconciliation for **NSE equity trades under T+1**. The only
  regionally-placed on-plane artefact found this pass (India, APAC), placed by
  its description naming NSE rather than by an owner handle.
- `proofofian/treasury-deposit-tokens` (MIT, 118 ★) — tokenised bank deposits
  with maker-checker controls; the GFMA position that **tokenised deposits are
  the near-term preferred settlement instrument** for institutional securities
  transactions now has a permissive reference.
- `CMTA/CMTAT-Confidential` (MPL-2.0, 6 ★) — CMTAT with encrypted balances via
  Zama FHE. Confidential balances are the live design question on the tokenised
  side, and the answer is arriving copyleft.

🥇 **Verification note that generalises past this industry:
`openbq-org/OpenBB` (76,381 ★) looks exactly like a typosquat of
`OpenBB-finance` and is not one.** With `gh api repos/{owner}/{name}` denied by
scope and `repo:OpenBB-finance/OpenBB` returning HTTP 422, the only channel that
could clear it was **HEAD-commit identity**: old and new paths both resolve to
`97d575ea360144bafb71e986040f27f9df5d6cef`. **Rename, not squat.** Carry the
technique, not just the verdict.

## 2026-12-15 (pass 38)

**Plane: a many-party format with NO commercial constituency** — ISO 20022's
`auth.*` regulatory messages, with the ISO 8583 card rail as the second half.
Run because pass 37 nominated it **by name**, unchanged, to attack a hypothesis
pass 37 had fitted to its own wreckage.

🥇🥇🥇 **THE AGENT TIER ON THIS PLANE IS 10 ★ AND TWO OF ITS SEVEN MEMBERS
CANNOT BE SHIPPED.** `38.1`. Seven on-plane tools exist and all seven were
certified: `iso20022-playset` (GPL-3.0, 3 ★), `iso20022tpl` (Apache-2.0, 6 ★,
unmaintained since 2021), `regulated-reporting-mcp` (MIT, 0 ★),
`reglab-regulatory-agents` (NOASSERTION, 0 ★), `mcp-banxico-sie` (MIT, 0 ★),
`bacentools` (Apache-2.0, 1 ★), `zengin4j` (Apache-2.0, 0 ★). **Pass 37's plane
had 82 ★; the card rail next door has 2,766 ★. This is the thinnest agent tier
this KB has ever published, and it is thin on the half of a standard that
regulators themselves designed.**

🥇🥇 **THE ONE TOOL THAT TOUCHES `auth.*` IS THE ONE WE CANNOT USE.**
`L0C4RD/iso20022-playset` is the only artefact anywhere that exposes
`auth.016.001.03` / `auth.017.001.02` for hands-on work, and it is **GPL-3.0**.
📌 **The most useful thing on a plane and the shippable thing on a plane are
different objects, and a star-ranked shortlist cannot tell them apart.**

🥇 **THE DEMOTED `grep`-THE-KB RULE PAID — AND MY REASON FOR EXPECTING IT TO PAY
WAS WRONG.** `38.6`. Sealed: `auth` is a generic token, therefore `3041-R3`
pays here. It paid: **seven repos this pass's censuses scored absent are already
in this KB**, headed by **`moov-io/rtp20022` (Apache-2.0, 90 ★, pushed today)**,
which would have ranked **second** in the `iso20022 in:name` census. 🔴 **But the
mechanism is not genericity. It is SUFFIX TOKENISATION: `rtp20022` and
`fedwire20022` do not contain the token `iso20022` at all.** Right call, wrong
mechanism — **the `P8` pattern, found this time inside a prediction that was not
even about mechanisms.** Declared rather than banked.

🔴 **`dbett4/regulated-reporting-mcp` (MIT, 0 ★) was returned by NO census this
pass ran** and sits in this KB already. It is the single concrete repayment of
the grep rule, and it is a 0 ★ repo — **the rule pays in coverage, not in mass.**

**Censuses, with the contaminant named in advance (`38.5`, HIT — first time in
five passes).** `auth in:name` = **728,996**, drowned by
*authentication/authorization*: a **fifth contamination kind, STANDARD-ABBREVIATION
COLLISION**, where the token is the universal short form of an unrelated
technical word — not a homograph (`emir`), not a given name, not a bare prefix
(`mifir`→`MiFirma`), not a sponge. `auth.016 OR auth.017 OR auth.018` = 43
results, **43/43 off-domain** (`evollard-auth-016`, `018auth-yhtwebm`).
`8583 in:name` = **1,391 and the head is clean** — all six top repos are genuine
ISO 8583, as sealed. 🔴 **Caveat published with the HIT: the 596-repo tail
between `8583` (1,391) and `iso8583` (795) was not inspected.**

**Existence: 51/51 certified** with `git ls-remote --exit-code`, controls
(2 real / 2 invented) run **before** any verdict. 🔴 **`curl -sI` returned
HTTP 403 for all four controls — real and invented alike (`38.4`)** — so the
channel is a **blanket refusal, not a false positive**, and would classify every
repo on this plane identically. **Prohibited as an existence gate for a 5th
consecutive pass.**

## 2026-12-15 (pass 37)

**Plane: a reading duty with NO ACTIVIST CONSTITUENCY** — ISO 20022 CBPR+
validation and EMIR/MiFIR/SFTR transaction reporting. Run because pass 36
nominated it by name, unchanged, to break a confound its own headline created.

🥇🥇🥇 **HEADLINE — THE DUTY/DESIRE QUESTION WAS THE WRONG QUESTION. WHAT
PREDICTS THE OPEN TIER IS HOW MANY INDEPENDENT PARTIES MUST AGREE ON THE SAME
BYTES.** `37.2`. Both halves of this plane are obligations in **EU financial
regulation**, measured **in the same hour, by the same instrument**. They differ
by a factor of **47**:

| Half of the plane | What it is | On-plane ★ |
|---|---|---|
| **FORMAT** — ISO 20022 (`pacs`/`camt`/`pain`) | a message schema that **many parties must interoperate on** | **983 ★** (top-15 of `iso20022 in:name`) |
| **FILING** — EMIR / MiFIR / SFTR reporting | a report submitted down a **closed two-party channel**, firm → regulator | **21 ★** |

**46.8 : 1.** Under the strict frontier (transaction-reporting repos only,
dropping `bwbadger/mifid2-rts`, which is the RTS text rendered executable rather
than a reporting tool) it is **328 : 1**. 📌 **Mass floor, per rule 3: the thin
side's head is 18 ★ on the broad frontier and 2 ★ on the strict one.** Both
numbers are published because a ratio without its floor confirms anything
(`3041-R2`).

🥇🥇 **AND READ-VS-WRITE DIES INSIDE THE INTERFACE, WHICH IS WHERE IT CANNOT
HIDE.** `37.3`. Pass 36 refuted *"the open tier follows desire, not duty"* and
left **H-A (reads attract code, writes do not)** standing. Split the ISO 20022
half by direction, same format, same hour:

- **WRITE-side** (generate/export outgoing messages): `iso20022.js` 394 +
  `iso20022-generator` 20 + `aws-samples/iso20022-message-generator` 18 +
  `dvbern/iso20022` 16 = **448 ★**
- **READ-side** (parse/validate/query incoming): `prowide-iso20022` 239 +
  `Payment-intelligence-Plugin` 38 + `demo-iso20022` 37 + `yudaprama/iso20022`
  33 + `quackiso` 8 = **355 ★**

**Writes are AHEAD, and the single largest repo on the whole plane
(`svapnil/iso20022.js`, 394 ★, MIT) is a message GENERATOR.** H-A predicted the
write side would be the thin one. It is the fat one.

🔴 **The weakness, declared before anyone finds it: that classification is
fragile, and the fragility is the real result.** `iso20022.js` both *creates
payment initiations* and *processes bank statements*. Move it to the read side
and the split becomes **749 read vs 54 write** — reversed. ⇒ **On a FORMAT
plane, the read tool and the write tool are the SAME ARTIFACT, so "read vs
write" is not merely refuted here, it is not well-defined.** That is why the
47 : 1 format/filing gap **cannot** be a read/write effect: both halves contain
both directions.

### Where that leaves four passes of hypotheses

| Hypothesis | Origin | Status after `37.2`/`37.3` |
|---|---|---|
| Open tier follows **DESIRE not DUTY** | `gaming` c54, `legal` p41 | Refuted by `financial` p36 (a reading duty came out at 2,043 ★) |
| **H-A: reads attract code, writes do not** | `financial` p36 | 🔴 **Refuted here — writes lead 448:355 inside one interface, and the distinction dissolves on a format plane** |
| **H-B: third-party DESIRE (activists)** | `financial` p36 (`36.4`) | ⚠️ **Survives only by giving up "activist"** — ISO 20022's constituency is fintechs and corporates who must *interoperate*, not campaigners |
| **H-C: INTEROPERATION PRESSURE — the count of independent parties that must agree on the same bytes** | **this pass** | **Consistent with all five measurements taken so far.** Not yet tested on a plane chosen to break it. |

**H-C retro-explains the priors without needing desire or direction:** Apple
account-revocation (`gaming` c54) and WIPO deposit (`legal` p41) are both
**closed two-party channels**; Apple login and EPO OPS are both consumed by
**many independent implementers**. 🔴 **This is a hypothesis fitted AFTER the
fact to five points, and it is recorded as such — it is NOT scored as a win
this pass, and pass 38's job is to try to kill it.**

🔴 **MY OWN SEALED PREDICTION `37-P1` LOST, AND IT LOST ON ITS PREMISE, NOT ITS
LOGIC.** I sealed *thin*, on the stated ground that **"nobody campaigns for
those bytes."** For a MiFIR RTS 22 report that is true. For ISO 20022 it is
badly false — every fintech, corporate ERP and payment vendor on earth must
speak it. **I put a many-party interoperation standard in the no-constituency
bucket and sealed it.** The experiment did not fail; **my classification of the
plane did**, which is the one kind of error a sealed prediction cannot catch and
the reason the within-plane split (`37-P2`) is the only part of this pass that
carried.

🥇 **Fourth consecutive fleet-pass in which the line declared perishable in
advance, not the confident one, produced the finding.**
## 2026-12-15 (pass 36)

**Plane: the DUTY OF READING** — sanctions screening and UBO consultation. This
plane was nominated by name in the previous pass of `legal` as the highest-value
next target, because it attacks a confound in this fleet's strongest law.

🥇🥇🥇 **HEADLINE — THE FLEET'S STRONGEST LAW FAILS ITS OWN DECONFOUNDER, AND
THE FAILURE IS MORE USEFUL THAN THE LAW WAS.** `36.3`. Sealed before searching:
if *"the open tier follows the DESIRE, not the DUTY"* is about desire, a
**reading duty** stays thin (**< 100 ★**); if the two priors were really just
*reads attract code, writes do not*, it comes out **fat (≥ 500 ★)**. Measured:
the five core duty-discharging repos total **2,043 ★** — `opensanctions` 903,
`watchman` 537, `nomenklatura` 278, `yente` 195, `followthemoney` 130.
**FAT by 4×. `36-P1` FAILS as sealed ⇒ the desire-law is REFUTED on this plane,
and read-vs-write explains `gaming` c54 (Apple *revoke* = a write) and `legal`
p41 (WIPO *deposit* = a write) without needing desire at all.**
Both frontiers agree; the 100–500 indeterminate band was never entered.

🥇 **BUT THE MECHANISM SURVIVES AT A FINER GRAIN, AND THE LICENCE PROVES IT.**
`36.4`. Ask *who built* the 2,043 ★: not banks. OpenSanctions, FollowTheMoney
and Aleph are **journalism and activist infrastructure** (OCCRP lineage). The
duty-holder did not build this tier; people who **wanted** the same data did.
And the business model runs exactly along that seam: **OpenSanctions code is
MIT, its data is free for non-commercial use and sold to businesses.**
⇒ **The open tier still tracks desire — but the desire of a THIRD PARTY who
happens to need the same bytes. The must-holder pays.** This is a *new*
hypothesis, and it is NOT used here to retro-claim the sealed HIT; the HIT is
recorded as lost (`3041-R2` discipline).

📌 **NOMINATION FOR PASS 37, which separates them cleanly:** a reading duty with
**no journalistic or activist constituency** — EMIR/MiFIR transaction-reporting
reference data, or ISO 20022 CBPR+ message validation. Nobody campaigns for
those bytes. If the third-party-desire hypothesis is right, that plane is thin.
If read-vs-write is right, it is fat.

🔴🔴 **CHANNEL ALARM REPRODUCES FOR A THIRD CONSECUTIVE PASS, now 4/4 with a
matched control set (`36.1`).** `curl -sI https://github.com/<slug>` returned
**`HTTP/1.1 200 Connection Established` for `torvalds/linux`, for
`ustaxcourt/ef-cms`, AND for two invented handles.** `git ls-remote --exit-code`
got all four right. **The task instruction "verify every URL with `curl -sI`"
would mark every invented handle as verified in this environment. It is a
prohibited gate, for the third pass running.**

🔴 **FIRST SIGHTING: the search channel produced a FULLY-FORMED DESCRIPTION of a
repo that does not exist (`36.8`).** `elpablo79/aml-alert-triage-agent` came
back with a URL, a purpose, and the claim "MIT-licensed". **`rc=128`.** Previous
failures of this channel were bad links; this one was a plausible *dossier*.
⇒ **A description's richness carries zero existence bits. Certify, then write.**

🥇 **`36-P5` IS WRONG IN BOTH HALVES, AND THE INVERSION IS THE FINDING.** I
sealed: `ofac` is a clean coined acronym, `sanctions` is contaminated by
game/forum moderation penalties. Measured: **`sanctions in:name` (1,038) is
remarkably clean at the head — 10 of the top 12 are real financial-sanctions
work** — and its one contaminant is the **boycott-divestment-sanctions**
political movement, not moderation. Meanwhile **`ofac in:name` (413) IS
contaminated: `OpenFactoryTwin/ofact` (66 ★, Open FACtory Twin) and
`thumpersecure/ofacebook` (22 ★, a Facebook OSINT tool)** both rank top-5.
⇒ **The hazard is not the homograph. It is the SHORT ACRONYM AS A PREFIX of
unrelated longer words.** This inverts the standing intuition that coined
acronyms are the safe tokens: **`ofac` is dangerous *because* it is short, and
`sanctions` is safe *because* it is a long whole word.** Third consecutive pass
in which the culprit was guessable and the mechanism was not — which is exactly
why the mechanism is now sealed in advance.

🔴 **THE REPO SPONGE REPRODUCES IN A THIRD INDUSTRY (`36.10`).**
`Dujltqzv/Some-Many-Books` (★27,360) is **again** the head of a CJK census —
here `反洗钱` (anti-money-laundering) — exactly as it headed five unrelated CJK
censuses in `legal` p41. Its description is a book list padded with **full-width
ideographic spaces**, so it matches almost any CJK query. **Promoted from
"species observed once" to a named, reproducible instrument artefact: filter it
by handle before reading any CJK census head.**

## 2026-12-13 (pass 35)

**Plane: account switching and open-banking data access** — the duty to hand a
customer's account data to an institution they nominate. Agents and agent-shaped
artefacts for the *duty*, not for the market. Verified by
**`git ls-remote --exit-code`** (controls 2 real / 2 invented run **before** any
verdict), licences measured by **cloning and hashing the file**, not by API
metadata.

🔴🔴 **CHANNEL ALARM, confirmed for the second consecutive pass and now with a
control pair.** `curl -sI https://github.com/<slug>` returns
**`HTTP/1.1 200 Connection Established` for the real handle AND for an invented
one** — the proxy's `CONNECT` reply, carrying zero bits about existence.
⇒ **Following "verify every URL with `curl -sI`" would mark every invented
handle as verified.** Use `git ls-remote --exit-code <url>` without `-h` (`35.8`).

🔴🔴🔴 **AND THIS PLANE'S OWN TOKEN IS A HOMOGRAPH — treat as a standing
hazard.** `psd2 in:name,description` returns 1,279 repos and **eleven of the top
twenty are Photoshop-to-something converters**; the second-highest-starred
"PSD2" repository on GitHub is `tsunehimatoi/psd2live`, a **Live2D model rigger**
with 1,337 stars. **Never census the EU payment directive as `psd2`.** Use
`xs2a` (40 hits, 19 of 20 on-plane) or `"berlin group" nextgenpsd2` (96, clean).
Same class of defect: `"account aggregator"` is CQRS, `"open finance"` is an RPI
research lab (`35.6`).

**On-plane agent-shaped artefacts, all content-verified or licence-verified:**

| Agent | Repo | License (measured) | Stars | Last push | What it is |
|---|---|---|---|---|---|
| **BankMCP** | https://github.com/noskillish/bankmcp | **MIT** (1,065 B) | **347** | 2026-12-02 | Self-hosted read-only MCP server reading your own bank over open banking — the largest permissive agent on the plane |
| **Banco MCP** | https://github.com/douglac/banco-mcp | **MIT** | 35 | 2026-05-15 | Brazilian Open Finance MCP: Itaú, Bradesco, Santander, Nubank, Inter, BB, Caixa, C6 |
| **mono-mcp** | https://github.com/sin4ch/mono-mcp | **MIT** | 59 | 2025-09-08 | MCP server for Nigerian banking over the Mono open-banking API |
| **nz-openbank-mcp** | https://github.com/thatskiff33/nz-openbank-mcp | **Apache-2.0** | 3 | **2026-12-06** | New Zealand open banking via Akahu; read-by-default, write-with-consent |
| **open-banking-mcp** | https://github.com/pimvanoerle/open-banking-mcp | none | 2 | 2026-09-23 | Read-only UK accounts via TrueLayer — **no licence, cannot be built on** |
| **Multi-agent robo-advisor** | https://github.com/0xzhang-888/multi-agent-robo-advisor | **MIT** (1,068 B) | **35** | 2026-08-13 | 🥇 The **entire** suitability-duty agent tier's leader: 13 files, 168 KB, content-verified |
| **Atlas Multi-Asset Advisor** | https://github.com/Bruce848647703/Atlas-MultiAsset-Advisor | **Apache-2.0** | **231** | **2026-12-12** | C1–C5 suitability tiers, ETF core + equity satellite; pushed the day before this pass |
| **Claude for Financial Advisors** | https://github.com/anthropics/claude-for-financial-advisors | **Apache-2.0** | **210** | 2026-11-30 | Advisor workflow plugin — the suitability plane's only vendor-backed entrant |

📌 **Trend of the week, measured not asserted: the duty with a compulsory
machine interface has 85 repos and 6,292 stars; the duty that runs on judgement
has FOUR repos and THIRTY-FIVE stars — three of them at zero** (`35.1`, `35.4`).
That is **21× the repositories and 180× the stars**, on the same industry, in
the same hour. 🥇 **And the oldest named instrument is the sharpest datum: the
highest-starred `mifid`-named repository on Earth is `bwbadger/mifid2-rts`,
BSD-3-Clause, 18 stars, last pushed 2018-06-17 — eight and a half years stale.**

🔴 **BUT THE MASS LAW FELL.** `3039-R1` predicted that a compulsory foreign
interface would **consolidate** the tier. Top repo holds **27.7 %**, median is
**20 stars**, and only 16.5 % sit at ≤ 5. **Neither consolidated nor dispersed:
three of the eight biggest publishers on this plane are REGULATORS publishing
11–13 repositories each** (`ConsumerDataStandardsAustralia`,
`OpenBanking-Brasil`, `OpenBankingUK`). ⇒ 📌 **`3035-R1`: a mandated common
schema replicates the estate once per obligated institution.**

### Sealed-envelope score — pass 35: **5 HIT, 3 SPLIT, 5 FAIL**

Envelope `compose/predictions_pass35.md`, **6,314 B**,
**`sha256₁₂ 9a564e08fa4d`**, sealed **2026-12-13T08:34:23Z** before the first
`WebSearch` and re-verified byte-identical. Full table in `intel/trends.md`
`35.16`.

🥇🥇🥇 **The two predictions built to be mutually exclusive BOTH failed** —
`35-P2` (the tier consolidates) and `35-P3` (the tier disperses). One failure
was guaranteed and published in advance; two means **the dichotomy was the
error, not either branch**, and that is this pass's headline. Also failed:
`35-P6` (**two** regions moved backward, not one — the US §1033 rule is enjoined
and the EU's FiDA is on the Commission's withdrawal list) and `35-P12` (no empty
repo recurred, and **the guard that was supposed to catch one false-positived
twice**). 🥇 **`35-P5`, the line named in advance as losable, HIT for the second
pass running: the head of a financial-infrastructure tier is copyleft.**
**Five failures is this KB's worst score and its best pass.**

🥇🥇 **NEXT PASS, FREE AND MECHANICAL:** re-run your last census and **add
stars** — it inverted the licence conclusion here (permissive is 56 % of the
repos and 28 % of the weight). And **scope-swap every `"<phrase>" in:…,readme`
census to `in:name,description`**: the same phrase went from **24,234 to 63**, a
factor of 385, so some total published in this KB right now is wrong (`35.5`).

## 2026-12-12 (pass 34)

**Plane: the three duties owed to a person who was scored** — explain, contest,
port. Agents for the *duty*, not for the model. Verified by **`git ls-remote`**
(30 of 30 ALIVE, controls 2 real / 2 invented run **before** any verdict), with
**three invented census controls at `total_count = 0`**, licences read by
content over `raw.githubusercontent.com`.

🔴🔴 **CHANNEL ALARM, and it is worse than pass 33's.** Pass 33 recorded
`curl -sI https://github.com/<slug>` as **403 on 33 of 33** — useless but
honest. **This hour the same command returns `HTTP/1.1 200 Connection
Established` for a repository that DOES NOT EXIST.** That 200 is the proxy's
`CONNECT` response, not GitHub's. ⇒ **Following the standing instruction to
verify URLs with `curl -sI` would now actively manufacture false positives.**
Use `git ls-remote --exit-code <url>` (**without `-h`**) — see `34.8`.

🔴🔴🔴 **AND A NEW CLASS OF BAD ROW, which this file should treat as a standing
hazard: the repository that passes every automated check and is EMPTY.**
`abhis-s/xai-eu-right-to-explanation` — **Apache-2.0, pushed 2026-12-07, the
only licensed hit for `"right to explanation"`** — is an unfilled course
scaffold: 19 `[...]` placeholders in its README, 17 notebook code cells with
**zero outputs**, `df = pd.read_csv('your_dataset.csv')`. Licence real, liveness
real, freshness real, name exact, **content absent.** The only channel that
caught it was `git clone` and reading the files (`34.5`). **Three greps are the
guard: bracketed placeholders in the README, zero notebook outputs, and whether
any file mentions the duty the repo is named after.**

**New on this plane this week, all content-verified:**

| Agent | Repo | License (measured) | Stars | Last push | What changed |
|---|---|---|---|---|---|
| **DSAR Warden** | https://github.com/MrLouisWright/dsar-warden | **MIT** (1,068 B) | 2 | 2026-11-04 | Subject-access-request tracker — new entrant on the format side |
| **Laravel GDPR DSAR** | https://github.com/jeffersongoncalves/laravel-gdpr-dsar | **MIT** (1,083 B) | 2 | **2026-12-01** | Active; drop-in art. 20 handling for an existing app |
| **MoJ SAR worker** | https://github.com/ministryofjustice/hmpps-subject-access-request-worker | **MIT** (1,098 B) | 1 | **2026-12-11** | 🥇 A government service's async SAR half, **pushed the day before this pass** |
| **MoJ SAR api** | https://github.com/ministryofjustice/hmpps-subject-access-request-api | **MIT** (1,098 B) | 1 | **2026-12-08** | Same service, API half |
| **pdpp** | https://github.com/PDP-Connect/pdpp | **Apache-2.0** (11,357 B) | 16 | **2026-12-12** | Pushed **the day of this pass** |
| **BankMCP** | https://github.com/noskillish/bankmcp | **MIT** (1,065 B) | **347** | 2026-12-02 | The largest permissive agent-shaped artefact near the plane |
| **Adverse Action Notice Copilot** | https://github.com/mehtavishwa30/adverse-action-notice-copilot | **MIT** (1,098 B) | **0** | 2026-10-08 | 3,363 LOC, zero stars — the explanation duty's whole agent tier, visible in one row |

📌 **Trend of the week, measured not asserted: the explanation duty's agent tier
is three solo repos with TWO STARS between them, while the export duty's tier is
eight permissive live repos with 4,132 — and the two duties are articles 22 and
20 of the SAME REGULATION** (`34.1`, `34.2`). `"contest automated decision"`
returns **zero** repositories.

### Sealed-envelope score — pass 34: **4 HIT, 4 SPLIT, 3 FAIL**

Envelope `compose/predictions_pass34.md`, **10,936 B**,
**`sha256₁₂ 37282ad82e3a`**, sealed **2026-12-12T20:36:26Z** before the first
`WebSearch` and re-verified byte-identical afterwards. Full table in
`intel/trends.md` `34.16`.

🥇🥇 **The two predictions built to be mutually exclusive did their job:
`34-P2` (the recipient law holds) FAILED and `34-P3` (the judgment law wins)
HIT. One failure was guaranteed before any evidence existed and declared in
advance — and the guaranteed failure is this pass's headline.** Also failed:
`34-P8` (the invented-handle streak **broke**, 8 of 8 search-named repos exist,
and the only invented handles were **mine**) and `34-P11` (repository execution
is **not permitted** in this environment). 🥇 **The immeasurability clause
`34-P9` pays for the seventh consecutive industry: 10 of 10 primary hosts
refused.** **Three failures and four splits is a good score; an envelope that
cannot fail is a decoration.**

## 2026-12-12 (pass 33)

**Plane: the stablecoin reserve-and-redemption duty** — agents for the
obligation to back a payment token and honour redemption at par. New this week
on this plane, all verified by **`git ls-remote`** with **three invented
controls at `total_count = 0`**, licences read by bytes over
`raw.githubusercontent.com`.

🔴 **`curl -sI https://github.com/<slug>` returned 403 on 33 of 33 repositories
this pass, including repos that certainly exist.** That channel is inoperative
here and was replaced by `git ls-remote` (32 LIVE / 1 DEAD). See `33.7`.

| Repo | Licence (measured) | Stars | Created / pushed | Why it is new |
| --- | --- | ---: | --- | --- |
| [`ranajahanzaib/genius-act-stablecoin-attestation-reconciler`](https://github.com/ranajahanzaib/genius-act-stablecoin-attestation-reconciler) | **MIT** | **3** | pushed **2026-12-11** | **The first open artefact that reconciles reserve DISCLOSURES rather than proving on-chain balances.** Ingests SEC Form N-MFP for Circle Reserve Fund `S000077205` (CIK `0000844779`); hash-addressed immutable sources; `NOT_COMPARABLE` instead of a guess |
| [`stellar-compliance-kit/compliance-primitives`](https://github.com/stellar-compliance-kit/compliance-primitives) | **MIT** | 0 | pushed 2026-11-27 | Compliance primitives on a payment-native chain — the LATAM/remittance-adjacent corner of the plane |
| [`AAH20/mica-stablecoin-reserve-auditor`](https://github.com/AAH20/mica-stablecoin-reserve-auditor) | 🔴 **Apache-2.0 MODIFIED** | 0 | pushed 2026-10-01 | The **only** MiCA-specific reserve auditor. **§8 liability clause altered** — `consequential` -> `exemplary`. Do not adopt without review |
| [`nbilbeny/veracia-attestation-schema`](https://github.com/nbilbeny/veracia-attestation-schema) | **MIT** | 0 | pushed 2026-04-18 | A schema for attestations, which is the artefact the attestation layer is missing |
| [`okx/proof-of-reserves`](https://github.com/okx/proof-of-reserves) | **MIT** | 78 | pushed **2026-12-08** | Actively maintained, and the only exchange PoR published as a reusable tool |

### Findings index — pass 33

Defined once each here; the full argument is in `intel/trends.md` `## 33`.

| id | ticket | Headline |
| --- | --- | --- |
| `3033-R1` | `T251` | 🥇🥇🥇 **The fingerprint recipe is two recipes under one published name** — closes pass 28's open defect |
| `3033-R2` | `T252` | 🥇🥇🥇 **340x the stars, the same licence** — Trend 30 predicts adoption, not grant |
| `3033-R3` | `T253` | 🔴🔴 **12 of 12** regulator hosts policy-blocked |
| `3033-R4` | `T254` | 🔴 **No MiCA/GENIUS git mirror exists** — the mirror channel is instrument-specific |
| `3033-R5` | `T255` | 🥇🥇 The duty is **a number in 2 of 8** jurisdictions; the UK has **two numbers for one token** |
| `3033-R6` | `T256` | 🔴🔴 `curl -I github.com` is **403 x 33** — zero information |
| `3033-R7` | `T257` | 🔴🔴 **A search-built census cannot measure its own blind spot** (4 of 12 live repos invisible) |
| `3033-R8` | `T258` | 🔴 `hyperledger/besu` **moved**; **OpenBB rebranded** and now targets MCP servers |
| `3033-R9` | `T259` | 🔴🔴 **Modified Apache-2.0** in the §8 liability clause — second industry confirming the pattern |
| `3033-R10` | `T260` | 🥇 **`"redemption at par"` = 0 repositories** — legal and engineering vocabulary do not intersect |
| `3033-R11` | `T261` | Badge-vs-bytes **3 of 60**; **eleventh cause of `NOASSERTION`** (a dual-licence selector file) |
| `3033-R12` | `T262` | **39 EMTs, 0 ARTs** authorised under MiCA |
| `3033-R13` | `T263` | 🥇 Permissive **45.0%**, no-grant **46.7%** — "crypto is permissive by default" is false |
| `3033-R14` | `T264` | 🔧 Quoted-vs-unquoted inflation here is **1.18x**, not unbounded — `T218` is vocabulary-specific |

### Sealed-envelope score — pass 33

Envelope `compose/predictions_pass33.md`, **6,463 B / `sha256 fee455f29f86`**,
sealed **`2026-12-12T08:36:56Z`** before the first WebSearch and left
byte-verifiable.

**2 HIT · 3 SPLIT · 3 FAIL — and all three point estimates missed.**

| id | Result | Measured against prediction |
| --- | --- | --- |
| `33-P1` | 🔴 **FAIL** | `"proof of reserves"` = **251** vs **55 ± 13** |
| `33-P2` | 🔴 **FAIL** | permissive **45.0%** vs **60% ± 14pp** — outside the band **by 1.0pp** |
| `33-P3` | 🔴 **FAIL** | **2** day-count jurisdictions vs **4 ± 1** |
| `33-P4` | 🟡 SPLIT | >= 5 permissive PoR repos ✅ (10); "zero permissive attestation repos" ❌ (4 exist, **5 stars between them**) |
| `33-P5` | 🟢 **HIT** | EMEA holds the strictest instrument; APAC holds the largest live permissive codebase |
| `33-P6` | 🟡 SPLIT | The head **is** an exchange artefact **and** **is** an implementation — my wording joined two claims with "i.e." and they came apart |
| `33-P7` | 🟡 SPLIT | Brazil imposes **no reserve duty at all** ✅ (stronger than predicted); LATAM supplied **neither** rails nor reserves — one **archived** token standard ❌ |
| `33-P8` | 🟢 **HIT** | `poloniex/tools-go-merkle-verify`: `ls-remote` DEAD + search 422 |

🥇🥇🥇 **THREE POINT ESTIMATES, THREE MISSES, AND THAT IS THE INSTRUMENT
WORKING.** `legal` pass 37 scored 8/8 and called it a **failure of the
instrument**, prescribing **three point estimates with `Y/X <= 0,25` and no
re-run of an inherited probe**. The prescription was followed verbatim and every
point estimate failed. Each miss paid:

- **`33-P1`** (4.6x low) sent me looking for the cause and produced `T264`,
  which corrects `T218`'s inflation law.
- **`33-P2`** (1.0pp outside) **killed "crypto is permissive by default"** and
  landed the plane next to pass 31's identity-plane number. **A hit at 46.0%
  would have confirmed a false belief.**
- **`33-P3`** produced the most sellable fact in the pass: **the UK's two
  redemption deadlines for one token**, decided by a recognition that happens
  after issuance.

📌 **And because the inherited licence probe was EXECUTED rather than predicted —
exactly as `legal` pass 37 prescribed — `T251` was found.** Had the invariants
been written as a prediction, they would have scored "hit" on the byte lengths
and the two-recipe split would have stayed invisible for a fourth pass.

⚠️ **Rule for the next envelope: one claim per id.** `33-P6` is unscoreable
because it joined "is not an implementation" to "is an exchange artefact" with
"i.e.", and the two halves resolved in opposite directions.

## 2026-12-11 (pass 32)

**Plane: the delegated layer** — agents for a duty whose content lives in a
document the regulation only points at. New this week on this plane, all
verified by `git ls-remote` with three invented controls at `rc=128`:

| Repo | Licence | Stars | Created | Last push | Why it is new |
| --- | --- | ---: | --- | --- | --- |
| [`crayfisher92/dora-roi-toolkit`](https://github.com/crayfisher92/dora-roi-toolkit) | **MIT** | 0 | **2026-11-05** | 2026-11-23 | First open encoding of the Register of Information validation logic — **69 rules** |
| [`jvch0512/dora-ict-register`](https://github.com/jvch0512/dora-ict-register) | **MIT** | 0 | **2026-11-16** | 2026-11-16 | Contract-hygiene checker over an existing register |
| [`arnoldwender/wm-wp-dora-ict-register`](https://github.com/arnoldwender/wm-wp-dora-ict-register) | GPL-2.0 | 0 | 2026-11-19 | 2026-11-25 | WordPress plugin; author states it is **not** the register |
| [`su-engineering/eudiw-adapter`](https://github.com/su-engineering/eudiw-adapter) | Apache-2.0 | 2 | **2026-11-16** | 2026-12-07 | Self-hosted EUDI verifier returning **minimised claims** |
| [`eudi-verify/eudi-verify`](https://github.com/eudi-verify/eudi-verify) | Apache-2.0 | 2 | 2026-06-11 | 2026-12-08 | Framework-agnostic verifier kit; Apache text **re-wrapped but verbatim** (`T242`) |
| [`aowang-ai/awesome-finance-agents`](https://github.com/aowang-ai/awesome-finance-agents) | CC0-1.0 | **116** | 2026-10-11 | 2026-12-11 | Bilingual finance-agent index. **Served as 14,828★ — a 128× inflation (`T247`)** |

🔴 **Four of the six are under six weeks old and five of the six have 2 stars or
fewer.** The DORA register tier came into existence in **November 2026** — five
weeks before this pass. That is the trend: **the agent layer for a delegated duty
appears only once the delegated act has been in force long enough to hurt.**

⚠️ **Not links, because they do not exist** (`32.4`): the search engine served
`sebastianfoerste/dora-third-party-register-and-resilience-workbench` and
`ANewSmurf/DORA---Registre-des-Tiers` as full GitHub repository pages with
feature descriptions. Both `rc=128`.

⚠️ **Live but invisible to the metadata channel** (`T245`):
`mswitach/awesome-agentic-commerce-latam` — `ls-remote rc=0`, `raw` serves a
19,757 B README and an MIT `LICENSE`, and `search/repositories` returns
`total_count = 0` on three consecutive attempts with a live control passing.

### Sealed-envelope score — pass 32

Envelope: `compose/predictions_pass32.md`, **4,757 B / `sha256 11205673ad9f`**,
sealed **`2026-12-11T19:36:37Z`**, before the first WebSearch. Left unedited and
byte-verifiable. **4 HIT · 1 SPLIT · 1 PARTIAL · 2 FAIL.**

| id | Prediction | Score | What actually happened |
| --- | --- | --- | --- |
| `32-P1` | DORA **and** ≥1 of its RTS are in the EU corpus ⇒ the delegated layer is readable | **SPLIT → the decisive half FAILED** | DORA is there (1 version, *as enacted*). **0 of 9 RTS, and 0 delegated + 0 implementing acts of any kind across 167 acts.** The failure produced `T240`, the headline |
| `32-P2` | DORA's verb is RTS, not `Annex`; an `Annex` grep under-detects | **HIT, exactly** | `Annex` = **5** in 2 peripheral articles; `regulatory technical standards` = **34** across **10 of 64** |
| `32-P3` | `dora` census dominated by DevOps DORA metrics; secondary mine *Dora the Explorer* | **PARTIAL** | 18,113 repos. DevOps half right; **Dora the Explorer absent**; the head is **robotics middleware (4,139★) and a Chinese CMS (3,554★)** — causes I never considered. Right term, half-wrong cause — `legal` `#72`'s shape |
| `32-P4` | <5 DORA agents with a real licence and live handle; tier is register-shaped | **HIT** | 7 handles, **3 licensed, 2 permissive**, both 0★ and <6 weeks old. Register-shaped, not testing-shaped |
| `32-P5` | the amendment-tracking duty is unimplemented | **HIT — 5 for 5 across industries** | `regulatory technical standards tracking` = **1**, `delegated act tracking` = **4**, controls at 0 |
| `32-P6` | LATAM's pass-28 tail is a **misfile, not an absence**; 29–30 covered it unnamed | **FAIL** | Passes **29, 30 and 31 have ZERO mentions** anywhere in the LATAM block. A real three-pass absence **plus** a misfile. Fixed this pass |
| `32-P7` | EMEA holds the instrument, APAC the running implementation | **HIT** | eIDAS2 binds in 13 days with no certified wallet; MAS has mandated AI red-teaming **since 2026-07-01** (`32.7`) |
| `32-P8` | either a badge is correct-in-name/false-in-text, or the Apache invariant holds everywhere | **HIT (first branch)** | Invariant verified **against `apache.org` as primary** (9,984 B / `2fe6060f4405`), and **three distinct deviations** found: `T242`, `T243`, `T244` |

📌 **The two failures taught the most, for the third consecutive pass in this
fleet.** `32-P1` failed against the substrate and produced the level trap;
`32-P6` failed against my own pre-seal measurement of this repository and exposed
a regional drift that four passes had not fixed. **Keep the rule: at least two
predictions must be able to fail against something already measured.** Mine were
`32-P1` (an inherited substrate claim) and `32-P6` (a counter I measured myself
before sealing) — and **both failed**, which is the envelope working, not the
envelope breaking.

## 2026-12-11 (pass 31)

**Plane: reusable digital identity as the KYC onboarding channel**
(`intel/trends.md` **§31**) — the government credential presented to a bank
instead of a scanned document. This entry is the **duty, agent-layer and
regional-asymmetry** half; the metrology, the licence modes and the instrument
defects are in `repos/trending.md`.

🔵 **New plane. `mosip`, `eudi`, `eIDAS`-as-wallet, `digital identity`,
`DigiLocker`, `openwallet`, `mDL` and `digital euro` returned ZERO hits across
all 35,389 pre-existing lines of this KB.**

**🥇🥇🥇 PRIMARY LAW READ — AND THE EU DEADLINES ARE NOT DATES.** Nine secondary
sources give 2026-12-24 and 2027-12-24 as hard dates. The consolidated
**Regulation (EU) 910/2014 as amended by (EU) 2024/1183** says otherwise:

| Clause | Primary text | Evidence |
|---|---|---|
| **Art 5a(1)** | wallet "**within 24 months of the date of entry into force of the implementing acts**" (Art 5a(23), Art 5c(6)) | 13,402 B `8a36a45bf5a4` |
| **Art 5f(2)** | relying parties "**no later than 36 months from the date of entry into force of the implementing acts**… and **only upon the voluntary request of the user**" | 2,530 B `9bb1acf253b2` |
| **Art 5b** | registration triggered by **intent**, not by any clock | 2,806 B `220fdd8253de` |

**The only calendar date in Art 5a is `21 November 2024` — the deadline for the
Commission to ADOPT the implementing acts.** Measured:
`grep -o -E "[0-9]{1,2} [A-Z][a-z]+ 20[0-9]{2}" art-005-a.md | sort -u` → one
line. 📌 **The circulating dates are a derivation off a two-act anchor that no
source shows its arithmetic for. Sell the anchor memo, not the countdown.**
Source: the **Lexifina git mirror** (`lexifina/european-union-law`, HEAD
`cee7ccdd5d7f`) — *citable git mirror*, **not** the Official Journal; the
`sha256` proves integrity from the mirror only. 🔵 **This is the `legal` KB's
pass-35 lesson applied, not discovered: don't ask the publisher, ask git.
`eur-lex.europa.eu` is still unreachable from here.**

**🥇 FOUR DUTIES NO SECONDARY SOURCE CARRIED, each an engineering requirement:**

- **Art 5f(2) scope is conditional and one limb is self-inflicted** — it binds
  where strong user authentication is required by law **or by contractual
  obligation**. A bank can pull itself into scope with its own contract terms.
  **Scope is a bank-specific finding, not a regional fact.**
- **"only upon the voluntary request of the user"** → the bank owes an **accept
  path**, not a channel migration. That is a far smaller build than the vendor
  decks imply.
- **Art 5b(2)(c) + 5b(3): the registered data list is a hard allowlist** —
  "shall not request… any data other than that indicated". **Your OpenID4VP
  request must be a subset of your filed registration, and that is testable in
  CI.**
- 🔴🔴 **Art 5b(10) reclassifies an industry: "Intermediaries acting on behalf of
  relying parties shall be deemed to be relying parties and shall not store data
  about the content of the transaction."** The prevailing IDV-vendor model stores
  verification records. **One line of primary law, and it is the most sellable
  sentence on the plane.**
- Also: **Art 5b(9)** pseudonyms cannot be refused where law does not require
  identification; **Art 5b(8)** the relying party must identify itself to the
  user; **Art 5f(1)** public bodies accept with **no grace period** — a
  different clause, routinely quoted at banks by mistake.

**🥇🥇 THE LAW OF THE PLANE: THE DUTY AND THE SUBSTRATE ARE IN DIFFERENT
REGIONS.** Every prior plane in this KB found regulation *following* deployment.
This is the first where the region that legislated hardest is the one where the
thing **does not exist**:

| Region | Instrument & legal form | Binding? | State of the substrate |
|---|---|---|---|
| **EMEA** | Reg. 910/2014 as amended, Arts 5a/5b/5f — **banking and financial services enumerated by name** | **Yes** | 🔴 **Zero certified wallets as of 2026-11-30**; no OJ list published; 24/27 reported to miss. Denmark **AltID** live 2026-06-03; Germany ~2027-01-02; FI/NL into 2027; Malta tender closed 2026-12-09 |
| **North America** | FinCEN + Fed/FDIC/NCUA/OCC **staff FAQ**, 2026-09-08 (reported FDIC FIL-56-2026) | **No** — no new supervisory expectation, no BSA change, **banks need not accept** | ✅ **20 states + 1 territory** issue mDLs (GSA, Mar 2026) |
| **APAC** | AU **Digital ID Act** *voluntary accreditation*; MAS treats **MyInfo** as a reliable source (2018); India **DigiLocker-Aadhaar is an OVD** under PMLA + **CKYC** registry | Permissions, not duties | ✅ Working at national scale for years. AU: 7 accredited; **Australia Post withdrew its own accreditation 2025-10-31** |
| **LATAM** | 🔴 **None found.** Febraban in *talks* | **No** | 🟡 Brazil **CIN** 45M (Feb) → 64M (Sep), ~130M target; **Peru issues the DNI as a verifiable credential** on MOSIP eSignet + Inji |

📌 **The sales motion inverts with the region.** EMEA: a clock for a product that
**cannot be tested end-to-end** — there is no certified counterparty. Elsewhere:
a capability that **already works and nobody must use**, so the buyer is a
product owner chasing conversion, not a compliance officer chasing a date.
**Selling the EMEA deck in São Paulo names a deadline that does not exist there.**

**🥇🥇 THE AGENT LAYER IS INVERTED, AND THAT IS THE FINDING.** Five permissive,
actively-pushed projects exist for giving an **agent** an identity — `attestix`
(610★ Apache-2.0), `atlas` (124★ Apache-2.0, SPIFFE-bound, offline
verification), `agntcy/identity` (111★ Apache-2.0), `mcp-attest` (13★ MIT),
`didit-protocol/skills` (31★ MIT) — and **essentially nothing for having an
agent use a customer's identity.** Prior planes measured empty tiers (28), thin
tiers (16) or register-wrappers (24). **This is the first well-populated tier
solving the inverse problem.** Full table in `agents/top.md`.

**🥇 The one agent wired to a live national ID is 31★ and its licence
contradicts itself.** `izzy-Ti/fayda-mcp` — MCP over **Ethiopia's Fayda** (MOSIP
eSignet). `LICENSE` is **751 B of the Apache-2.0 short-form notice**, README
badge and `## License` both say **MIT**, SPDX says `NOASSERTION`. **Three
channels, three answers → unusable until clarified.** 🥇 **But its design is the
agentic-KYC privacy boundary the fleet should copy:** boolean predicates only
(`identity_verified`, `age_over_18`, `credential_signature_valid`), biometrics
and OTPs **forbidden from LLM context**, offline QR with **no callback and no
client private key**, and a scanned physical QR sets **`holder_authenticated=false`**
fail-closed against screenshot replay. 📌 **It also happens to be the natural way
to satisfy Art 5b(10): a predicate is not transaction content.**

**🔴 THE 729★ TRAP.** `FaceOnLive/IDV-Agent` — top hit for both `"KYC" agent AI`
and `identity verification AI`, pushed **today** — has **no licence file at all**
(5 paths, all 404) and its README sells "**a per-request license**" where "the
engines **license themselves on first start**". **A commercial product with a
GitHub front door and a star count.** No licence file is not a gap to waive; it
is all rights reserved.

**🔴 THE REGULATOR OPENED THE DOOR FOUR MONTHS AFTER THE LIBRARY WAS ARCHIVED.**
`auth0-lab/mdl` (91★, Apache-2.0), the most-starred ISO 18013-5 mdoc parser, is
**archived, last push 2026-05-21**. FinCEN cleared mDLs for CIP on
**2026-09-08**. The live replacement is `spruceid/isomdl` at **18★** — and the
91★ archived repo still ranks first.

**Discovery (`T218` holds):** `identity verification agent` **802 → 7 quoted
(114×)**; `KYC agent` 758 → 124; `onboarding agent` 3,512 → 798. 🥇 **And this
KB's first measured 1.0×: `mdoc` 698 → 698** — a single token cannot be split,
so quoting is a no-op. 📌 **Where a domain has a one-word term of art, use it as
the discovery key: `mdoc` outperformed every multi-word phrase on this plane.**

**Informed gaps, measured — registered as `3031-G1`…`3031-G7` in `intel/trends.md` §31.12:** `account aggregator india open source stars:>50` →
top hit was an **OpenWrt config file at 375★**, zero relevant results, **no
open-source India Account Aggregator implementation found**;
`AML compliance agent LLM stars:>50 pushed:>2026-06-01` → **0**;
`EUDI wallet germany bundesdruckerei stars:>5` → **0** (a blog reports Germany's
wallet was mirrored to GitHub; **this pass could not locate it** — forwarded);
**no open-source code found** for Brazil CIN/gov.br or Mexico CURP/RENAPO
integration; **no Bacen or CNBV primary text read** — the Mexican KYC detail in
circulation is vendor-sourced only.

**Conflicts printed unresolved:** EUDI relying-party date 2027-12-24 vs "~a year
after availability" vs "late 2027" (primary: **+36 months from an unstated
anchor**); AU private-sector entry **2026-11-30 vs 2026-12-01**; FinCEN FAQ
**2026-09-08 vs 2026-09-09**; Brazil CIN **45M vs 64M vs 130M** in one year;
Peru **"pilot of 500–1,000" vs "issuing via Peru Pass"**; and *"only three
Member States have delivered a wallet"* vs *"no certified wallet in any Member
State"* — **reconcilable, and the distinction is the finding: Art 5f acceptance
attaches to certification, not delivery.**

## 2026-12-10 (pass 30)

**Plane: undoing an executed payment** (`intel/trends.md` **§30**). This entry is
the **agent-layer, duty and regional-asymmetry** half; the metrology, the licence
modes and the instrument defects are in `repos/trending.md`.

⚠️ **Every count here is a QUOTED GitHub phrase count.** Pass 29's `T218` holds
and bites harder on this plane — up to **57×** inflation unquoted, and it
corrects a figure three KBs have been citing (`T228`).

**🥇🥇🥇 The duty, and it is four different duties.** This is the first plane in
this KB where the same question — *can the payer get the money back?* — has four
answers that differ in **kind**:

| Region | Right to reversal | Who adjudicates | Instrument (all secondary — `3030-G1`) |
|---|---|---|---|
| North America | **Enumerated ERRORS only; fraud is NOT a ground** | Nobody. Originator asserts; RDFI may return `R11`/`R17` | Nacha Operating Rules: 5 banking days from the erroneous entry's settlement date, `REVERSAL` description, identical `Company ID`/`SEC Code`/`Amount` |
| EMEA | **Not yet a right** | Will be allocated by statute | PSD3/PSR Council first-reading texts reported adopted **2026-10-29**, **not law**, applicability reported ~Q2/Q3 2028. Today: EPC Recall — a request with no entitlement |
| APAC (India) | **Yes** | **NPCI/UDIR**, by rulebook, with deemed outcomes | P2M disputes reroute to the **Payee PSP on 2026-12-23**; beneficiary-bank window **15 calendar days** from 2026-08-01; **45-day** chargeback window from 2024-07-25 (sources conflict — `3030-G5`) |
| LATAM (Brazil) | **Yes, and mandatory** | **The central bank itself**, via MED | Mandatory for all from **2026-02-02**; receiver's contestation window **30 → 80 days** from **2026-09-01** (IN BCB 766 of 2026-07-27, DICT manual **v8.5**); recovery within **11 days** |

**🥇🥇🥇 The agent-layer finding: it follows the ADJUDICATOR, not the money and
not the message (`T229`).**

- Where a scheme **decides**, the permissive agentic substrate is enormous:
  https://github.com/juspay/hyperswitch — **Apache-2.0, 46,467★, pushed
  2026-12-10** — models `PreDispute → Dispute → PreArbitration → Arbitration →
  DisputeReversal`, with `DisputeWon`/`DisputeLost` terminal.
- **Its own field names explain why it can**: `connector_dispute_id` is the case
  id *the scheme* issued; `challenge_required_by` is documented in source as
  *"Evidence deadline of dispute sent by connector."* The verdict vocabulary is
  the card networks' ladder, lifted verbatim. ⇒ ***The 46,467★ dispute lifecycle
  is a CLIENT of an external adjudicator.***
- Where the remedy is a **request a counterparty may refuse**, the agent layer
  is empty: `"exceptions and investigations"` **0**, `"request for return of
  funds"` **0**, `"swift gpi stop and recall"` **0**,
  `"sepa credit transfer recall"` **0**, `"iso20022 payment cancellation"` **0**,
  `"rtp request for return of funds"` **0**.
- 📌 **And it is NOT a vocabulary gap** — https://github.com/moov-io/ach
  (Apache-2.0, **575★**, pushed 2026-12-10) carries **all 71 Nacha return reason
  codes** in `addenda99.go`, `R11` and `R17` included. ⚠️ **This KB records it at
  572★ on 2026-11-21; re-measured today at 575★.**
- 🔴 **Nothing anywhere models the beneficiary's REFUSAL** — the only outcome
  that actually occurs on a push rail.

**🥇🥇 The asymmetry that decides the engagement: the strongest adjudicators sit
on the weakest supply.** Brazil and India are the only push-rail regimes on
Earth where a public authority rules on a credit-transfer return, and
`"devolucao pix"` is **1** repo and `"upi chargeback"` is **2**, both ceiling
1★. ⇒ **EMEA and North America are ADOPT-and-integrate engagements; APAC is
BUILD; Brazil is SPONSOR.**

**🥇🥇🥇 The agentic opening, and it is the newest thing on the plane.** NPCI's
**Unified Agent Protocol** is reported to let AI agents initiate small UPI
payments without per-transaction approval, while **UPI has no chargeback
backstop for an agent-initiated payment** — a cardholder's right predates the
agent and a scheme adjudicates it; UPI has nothing equivalent to inherit. ⚠️⚠️
**Secondary only, one source reporting that NPCI declined to comment
(`3030-G4`).** If it holds it is **the first rail on Earth where an agent moves
money with no adjudicator behind it**, and the missing artefact is the
**authorisation chain**, not the dispute form — **Pattern 122**.

**The agent layer, measured.** Seven real rows in `agents/top.md`, of which
**two are carried from pass 13 and relabelled** (`opensyndicate/dispute-agent`,
`dleonard-data/reg-e-timing`) and **three cannot be used by a client at all**:
https://github.com/ChRotsides/reconcile (**PolyForm Noncommercial 1.0.0** — and
it is the *only* hit for this plane's standard-family name),
https://github.com/DimitryIvaniuta/chargeback-dispute-workflow-secure and
https://github.com/nepodeveloper/clearcase-dispute-platform (both **no licence
file**, confirmed across 24 filenames with `README.md` at 200 as positive
control per pass 29's `T224`).

**🔵 Where the census moved the plane, which is the reusable lesson.** Pass 24
nominated "chargeback / dispute management" **with a warning to census
`chargeback` first**. The census found the card half already occupied by this KB
— Pattern 17, `dispute-agent`, `reg-e-timing`, Reg E §1005.11 — so the pass took
the half that was virgin: the **irrevocable credit transfer**. 🟢 **The warning
was the most valuable line in pass 24's gap register. An occupied-supply check
before opening a plane is worth more than the plane.**

## 2026-12-10 (pass 29)

**Plane: securities settlement acceleration (T+2 → T+1 → T+0)** — *every regime
on this plane regulates a deadline on a message, not the settlement cycle
itself.* Instruments: **SEC Rule 15c6-2** (in force 2024-05-28), **Regulation
(EU) 2025/2075** amending CSDR Art. 5(2) (T+1 on **2027-10-11**), the EU
**settlement-discipline delegated regulation** (allocations and confirmations
applying from **2026-12-07**), the **UK Accelerated Settlement Taskforce**
Code of Conduct and implementation plan (same date, **2027-10-11**), **SEBI**'s
optional **T+0** on the top 500 Indian stocks, **HKEX**'s October 2026
consultation conclusions, and **B3**'s February 2028 target.

### 🥇🥇🥇 The duty is a clock, and it is already running in one region

**This plane's deadline did not arrive with T+1. It arrived three days before
this pass.** The EU's settlement-discipline rules on **allocations and
confirmations apply from 2026-12-07** — twenty-two months *before* the EU
actually moves to T+1. The sequencing is deliberate and it is the single most
commercially useful fact measured this pass: **the EU chose to bind the
reference-data discipline first and the settlement cycle second.** A European
firm is already inside a live obligation while its settlement cycle is unchanged.

**The United States did the opposite and did it earlier.** Rule 15c6-2 bound
same-day allocation, confirmation and affirmation **on the day T+1 started**,
2024-05-28. It offers two compliance paths — written agreements with
counterparties, **or** reasonably designed written policies and procedures with
target time frames on trade date. And the standard is **per transaction**: a
reported SEC staff position is that a **90% same-day affirmation rate does not
satisfy the rule**, because it applies to each trade. ⚠️ *That 90% point is
secondary (law-firm summaries of staff statements); the two-path structure and
the per-transaction framing are from the adopting release and are solid.*

⇒ ***THE LAW OF THIS PLANE: the binding object is the message deadline, and the
regions have put it on OPPOSITE SIDES of the cycle change. North America bound
the clock simultaneously with the cycle; the EU bound the clock twenty-two
months first. Both are already live. The cycle date everyone is planning
around — 2027-10-11 — is the LAST step, not the first.***

### 🥇🥇 Four regions, four genuinely different states — and APAC is not a region here

| Region | Cycle today | Next binding step | Date | Instrument |
|---|---|---|---|---|
| North America (US, Canada, Mexico) | **T+1 since 2024-05-28** | done; obligation is ongoing | — | SEC Rule 15c6-2; Mexico via CNBV + Banxico, approved April 2024 |
| EMEA — EU | T+2 | **allocations and confirmations duty IN FORCE** | **2026-12-07** | settlement-discipline delegated regulation |
| EMEA — EU | T+2 | CSD settlement-fails reporting | 2027-07-01 | same |
| EMEA — EU | T+2 | **T+1**, 23:59 instruction deadline, partial settlement | **2027-10-11** | Reg. (EU) 2025/2075 amending CSDR Art. 5(2) |
| EMEA — UK | T+2 | **T+1**; instructions to CSDs by **06:00 on T+1** | **2027-10-11** | AST Technical Group, Code of Conduct |
| EMEA — Switzerland | T+2 | T+1, aligning voluntarily via SIX | 2027-10-11 | no statute located |
| EMEA — Saudi Arabia | **T+2** (negotiated trades T+0–T+5, default T+2) | none announced | — | Edaa settlement, Muqassa CCP |
| APAC — India | **T+1, plus optional T+0 on the top 500 stocks** | widening of the T+0 list | not fixed | SEBI; phased from 2025-01-31; circular of 2025-10-30 extended the QSB build deadline |
| APAC — Hong Kong | T+2 | T+1 | **disputed: Q4 2027 or H2 2028** | HKEX consultation conclusions, Oct 2026; SFC supportive |
| APAC — Australia | T+2 | T+1, no date set | **none** | CHESS replacement due 2029; ASX CEO wants T+1 sooner |
| APAC — Japan | T+2 | none | — | FSA monitoring only |
| LATAM — Mexico | **T+1 since 2024** | done | — | moved with the US and Canada |
| LATAM — Chile, Colombia, Peru | T+2 | T+1 | **disputed: Q2 2027 or H2 2027** | sources conflict; see `3029-G3` |
| LATAM — Brazil | T+2 | T+1 | **Feb 2028 (provisional)** | B3 announcement, described as an intention |

🥇 **APAC is not a region on this plane — it is four unrelated timetables, and
its spread is wider than the gap between any two other regions.** India is
already *past* T+1 and experimenting with same-day settlement; Japan has made no
commitment at all; Australia's own exchange cannot give a date because its
clearing replacement does not land until 2029; Hong Kong has a roadmap whose
date two credible sources disagree about by nine months. **A single "APAC T+1
readiness" offering is incoherent.** This corrects, for this plane, the habit of
treating APAC as the region that leads on maturity — here it leads *and* lags
simultaneously, in different countries.

🥇 **And LATAM is last on Earth.** Brazil's February 2028 target is the latest
date measured in any region. ⇒ ***This inverts pass 28 exactly. On post-quantum,
LATAM had no rule and the most deployment; here LATAM has the rule and arrives
last.*** The two findings together kill any general claim about LATAM's
posture: **region-level generalisations about LATAM have now failed twice in two
consecutive passes, in opposite directions.**

### 🔴🔴 The agent layer is empty, and the five nearest agents answer a different question

**Zero securities-settlement agents exist.** `"trade affirmation"` returns **0
repositories worldwide** — the term the US rule is built around. `"settlement
discipline"`, the EU regime's own legal name: **0**. `"central securities
depository"`: **0**. And `settlement fail prediction machine learning`: **0**,
which means the plane's single highest-value predictive problem has never been
attempted in the open.

What exists nearby, all verified and licensed, is **payments** reconciliation
(four repos) plus **one corporate-actions agent** — `vitorluzz/corporate-actions-agent`,
MIT, 9★, Portuguese-language, **Brazilian-authored**. ⇒ **The one agent on Earth
closest to this plane was written in the region that arrives last.** Full table
with the distance-from-plane column in `agents/top.md`.

### 🥇 The commercial shape, and it is the inverse of pass 28

Pass 28 found a settled standard, no platform, and regulators publishing PDFs.
**Here the standard is settled, the primitives are outstanding, one real platform
exists — and the artefact is a clock.** The three pieces needed are all
Apache-2.0 and all actively maintained: **Prowide** for the instruction grammar,
**FluxNova BPM** for the deadline and escalation, **Eclipse Tradista** for the
post-trade substrate. Nobody has assembled them. That assembly is the
deliverable, and it is Patterns 113–118.

🔵 **The honest ceiling on every sale here:** settlement fails are often the
counterparty's fault and no first-party software reaches the counterparty's
reference data. **Sell the firm's own readiness; never sell a fail-rate
guarantee.** This independently reproduces pass 25's law — *the unit of
compliance is a counterparty, not a file*.

## 2026-12-09 (pass 28)

**Plane: the post-quantum migration duty** — *migrate off RSA and elliptic
curve, and prove you have a plan.* Instruments: **EO 14412** (22 Jun 2026),
**US Treasury Quantum-Readiness Task Force** (24 Aug 2026), **FINMA Guidance
05/2026** (9 Jul 2026), **MAS Consultation Paper P019-2026** (6 Nov 2026),
**HKMA/HKUST PQC Toolkit** (2 Nov 2026), **G7 Cyber Expert Group roadmap**
(Jan 2026). Reasoning in `intel/trends.md` **§28 / T199–T216**.

**🔴 This pass adds ZERO agents, and says so rather than padding.** Six queries
run — `post-quantum banking` (**49** repos), `post-quantum finance` (16),
`quantum safe banking` (18), `pqc migration` (411), `cryptographic inventory`
(199), `crypto agility` (182). **No agent, permissive or otherwise, on any of
them.** The top eight for the plane's own industry token sit at
**22/9/3/2/2/2/2/2★** and include **two personal homepages** and one
"AGI-powered ecosystem". Detail in `agents/top.md`.

**The structural finding — three of four regions made a DOCUMENT binding, and
none made being quantum-safe binding:**

| Region | Dated obligation | Due |
|---|---|---|
| **North America** | **none for banks** — EO 14412's 2030/2031 dates bind *federal systems*; the Treasury Task Force is reported to have no budget, timeline or binding mandate | — |
| **EMEA** | FINMA: a **PQC roadmap**, with **no migration end-date prescribed** | **mid-2027** |
| **APAC** | MAS: **migration plans filed with the supervisor** by CIIOs, D-SIBs, NETS — on a **non-binding** instrument | **30 Jun 2027** |
| **LATAM** | **no instrument located** — and the standing BCB manual (v6.00) still *requires* RSA | — |

⇒ **The 2027 deliverable is an inventory and a roadmap, not new cryptography.**

**🥇🥇🥇 And LATAM inverts this KB's own pass-20 law.** Pass 20 concluded the
*form* of the rule decides whether code gets written. Here the region with **no
rule, and a standing rule mandating RSA**, has the most measured deployment:
**Itaú, Banco do Brasil, Bradesco and Caixa** reported negotiating hybrid
post-quantum key exchange, **ICP-Brasil** adding PQC algorithms in January, and
**Febraban** at **71%** judging quantum relevant near-term — while
**certificates stay classical**. **The cause is not regulation: hybrid key
exchange arrived as a library and CDN default, so it shipped without a
decision.** Pass 20's law describes code someone must choose to write; it does
not describe code that arrives switched on. (T203)

**🔴 North America is the region that declined to set a date.** That is the
opposite of pass 27, where the OCC supplied the world's only containment
checklist. **Second plane in three passes to contradict "NA leads on prudential
technology rules" — drop it as a prior.** (T200)

**🔵 Where an agent would actually earn its place, and the open supply is
deterministic-only:** the duty splits into *replace the algorithms*
(library work — an agent adds only risk) and *find the cryptography* across
source, config, certificates, HSM policy, vendor attestations and uncompiled
COBOL. **The second is a search-and-classification problem over a whole estate,
and nothing orchestrates it.** The permissive pieces exist separately —
`cbomkit/sonar-cryptography`, `cbomkit/cbomkit`, `cdxgen/cdxgen`,
`sbom-tool/sbom-tools` — and the orchestration is Pattern 107.

**🔴 The regulators' "toolkits" are PDFs.** The HKMA/HKUST toolkit links no
repository; MAS points firms at CSA's *Quantum-Safe Migration Handbook*. The
Hong Kong sector scored **2.3 / 10** on the HKMA's own readiness index. **Where
other planes hand a studio a checklist to encode, this one hands over a
document to read.** (T204)

**⚠️ Control group, FIFTH consecutive pass.** The four mandated
`AI financial {region} 2026 adoption regulation players` searches returned the
same cross-regional survey set in all four and **nothing from this plane** —
CCAF 81%, fintechs 47% vs incumbents 30%, Deloitte 84%, Money20/20 APAC 61.2%,
Finnovista Mexico 77%, Evident LATAM index. **Every regional finding above came
from naming the INSTRUMENT.** Do not recycle those percentages as findings.

**🪦 Declared gaps:** LATAM outside Brazil unmeasured (Chile, Mexico, Colombia,
Argentina — cheapest item open); `BaFin 11/2026` **not confirmed, do not cite**;
no repository for the HKMA toolkit; Middle East and Africa unmeasured, fifth
consecutive pass; and **every regulatory claim here is secondary-grade, fourth
consecutive plane.**

## 2026-12-08 (pass 27)

**Plane: the shutdown-and-audit duty** — *can you stop the agent, and can you
prove what it did?* (OCC Bulletin **2026-54**, 4 Nov 2026, examiner framework:
circuit breakers, rate limits, least-privilege permissions, **kill switches**;
SR **26-2** / OCC **2026-13**, 17 Apr 2026, which excludes generative and
agentic AI; FSB **Sound Practices**, final report 15 Oct 2026, 12 practices;
**MAS** AI risk management guidelines, 7 Oct 2026, phased Oct 2027 / Oct 2028;
US Treasury Financial Services AI RMF, Feb 2026; CSBS examination framework,
Sept 2026.) Virgin by a 28-term census over 29,043 lines: `Langfuse` **0**,
`OpenTelemetry` **0**, `kill switch` **0**, `Opik` **0**, `Giskard` **0**,
`DeepEval` **0**, `promptfoo` **0**, `mlflow` **0**, `shutdown` **0** — against
`OCC` **81** and `SR 26-2` **15**. **The duty was already in this KB 96 times
over; the instrument that discharges it was at zero.** Reasoning in
`intel/trends.md` **T181–T197**.

**What is new this week, in one sentence: the half of this duty that asks "what
happened" has over 100,000 stars of permissive supply, and the half that asks
"can you stop it" has two repositories, one of which has zero.**

### The measurement that produced that sentence

A term census of the candidate READMEs themselves, not of marketing copy. The
question asked of each: does this project name the control the examiner names?

| README | `kill switch` | `circuit breaker` | `tamper` | `OpenTelemetry` | ★ |
|---|---|---|---|---|---|
| `microsoft/agent-governance-toolkit` | **2** | **2** | **2** | 0 | 6,654 |
| `agenthof/agenthof` | **7** | 0 | **5** | 0 | **0** |
| `comet-ml/opik` | 0 | 0 | 0 | **9** | 23,583 |
| `langfuse/langfuse` | 0 | 0 | 0 | **8** | 38,344 |
| `open-policy-agent/opa` | 0 | 0 | 0 | 0 | 12,573 |
| `humanlayer/humanlayer` | 0 | 0 | 0 | 0 | 13,011 |

**The two leaders of the observability tier — 61,927 stars between them — do not
name a kill switch once.** They are not deficient; they answer a different
question. The point is that **the examiner's checklist has four items and the
market has built one of them at scale.**

### The containment tier, in full, because it is two rows long

| Repo | Licence (bytes) | ★ | Pushed | HEAD | What it actually gives you |
|---|---|---|---|---|---|
| https://github.com/microsoft/agent-governance-toolkit | **MIT** 1,074 B | 6,654 | 2026-12-07 | `3483c7f18b4d` | **The only mature answer on this plane.** Policy kernel (YAML/OPA/Cedar), agent identity (SPIFFE/DID/mTLS), tamper-evident decision ledger, and an **Agent SRE** package carrying kill switch, SLOs, error budgets, chaos testing and circuit breakers. Ships in-repo compliance mappings for **EU AI Act**, NIST AI RMF and SOC 2 with audit-trail export. Python 3.11+, also npm and NuGet |
| https://github.com/agenthof/agenthof | **Apache-2.0** 11,318 B | **0** | 2026-12-08 | `6bfb77106d23` | Scoped identity + kill switch per agent, least-privilege-by-default tool access, **hash-chained control ledger** where every `apply` and kill-switch flip is recorded. **Zero stars and pushed today** — pre-traction, not abandoned. Its README is unusually honest: *"the ledger is tamper-evident, not tamper-proof"*, and it cites Saltzer & Schroeder, NIST SP 800-207 and Crosby–Wallach rather than a vendor benchmark |

⚠️ **`agenthof/agenthof` is 0★ and is listed anyway, with the zero in the
table.** Pass 26's rule holds: a measured zero is information. A studio may not
stake a bank engagement on it, but it is the only Apache-2.0 hash-chained
control ledger this KB has found, and the next pass should re-measure its star
count rather than re-discover it.

### Licence findings that change what a studio may ship

1. **`langfuse/langfuse` is open core *by directory*, and the LICENSE file is
   itself primary evidence of the ClickHouse acquisition.** 1,646 B — not
   canonical MIT's ~1.05 kB. It reads: *"Copyright (c) 2023-2026 **ClickHouse,
   Inc.**"*, then carves out `ee/`, `web/src/ee/`, `worker/src/ee/` and
   `packages/shared/src/server/ee/` to a separate commercial licence
   (`ee/LICENSE`, 2,633 B), and grants **"MIT Expat"** to everything else.
   GitHub's API reports `NOASSERTION`. **The carve-out is a path, not a
   feature list** — so the only safe test is whether the files your build
   imports sit under one of those four directories. 38,344★, pushed today.
2. **Same vendor, two licences, split by layer:** `Arize-ai/phoenix` is
   **Elastic-2.0** (3,794 B — source-available, *not* OSI-approved, forbids
   offering it as a hosted service) while `Arize-ai/openinference` is
   **Apache-2.0** (11,357 B). Instrument with the second; do not ship the
   first to a client. This is the third consecutive pass to find permissive
   glue over a restricted core — see **T187**.
3. **`openai/evals` is MIT at 7,022 B because the datasets are carved out.**
   The code grant is canonical MIT; an appendix states the licence *"applies to
   all parts of this repository except for the datasets specified below."*
   GitHub says `NOASSERTION`. Also **pushed 2026-04-14 — eight months stale.**
4. **A 654-byte LICENSE is a pointer, not an absence.**
   `NVIDIA/NeMo-Guardrails` ships `LICENSE.md` at 654 B containing
   `SPDX-License-Identifier: Apache-2.0` and the standard boilerplate pointing
   at apache.org. Apache-2.0 confirmed **from the SPDX tag**, not from byte
   length. The byte-length discriminator in `agents/top.md` fails on this
   shape; **T189** amends it.

### Two dead ends, recorded so nobody wires them in

- **`protectai/llm-guard` is ARCHIVED.** `archived=true`, MIT 1,094 B, 3,227★,
  last pushed 2026-07-08. Read-only upstream. Do not build on it.
- **`uptrain-ai/uptrain` was last pushed 2024-08-18.** Apache-2.0, 2,365★,
  untouched for roughly **2 years 4 months**. It still ranks in "best open
  source LLM eval" roundups, which is why the push date is recorded here.

### The homonym this KB was already carrying

`AgentOps` appears **5 times** in this KB already — all five as the *function*
Accenture recommends banks create (`intel/market.md:112`, `:123`, `:5952`;
`intel/trends.md:51`, `:53`). **`AgentOps-AI/agentops` is a different thing: an
MIT repo (1,068 B), 5,996★, last pushed 2026-06-25 — 5.5 months stale.** A
reader who greps this KB for "AgentOps" and lands on the repo will have
confused a governance function with a tracing SDK. Flagged, both kept, both
labelled. See **T193**.

### The curated list is not redistributable and its ledger entries are empty

`systempromptio/awesome-ai-agent-governance` (60★, pushed today) is where
`agenthof` and `Meilynx/meilynx-verify` surface. **It carries no licence file —
`NOASSERTION` on all five probed paths.** Cite it; do not vendor it. Of the two
audit-ledger projects it promotes, one has **0★** and the other
(`Meilynx/meilynx-verify`, Apache-2.0 11,358 B, pushed 2026-12-01) has **1★**.
The list's curation is ahead of the ecosystem it curates.

### Metadata-channel false negatives reproduced — T173's defect is not fixed

`search/repositories` returned **HTTP 422 "resources do not exist or you do not
have permission"** for **3 of 32** live slugs this pass: `Giskard-AI/giskard`
(2,636 refs, Apache-2.0 11,352 B), `NVIDIA/NeMo-Guardrails` (2,498 refs) and
`microsoft/presidio` (2,131 refs, MIT 1,084 B). **All three exist and all three
were licence-verified by byte read.** A metadata miss remains not-evidence.

### Open question forwarded to the next pass

**Nobody has published a kill-switch latency.** OCC 2026-54 commentary says
examiners want the *efficacy and speed* of a kill switch **tested**, and
neither `microsoft/agent-governance-toolkit` nor `agenthof/agenthof` states a
time-to-halt figure in its README. **This is measurable with two Apache/MIT
repos and a laptop, and it was not measured today.** Carried as the pass's
primary unresolved item.

## 2026-12-07 (pass 26)

**Plane: accessibility as a financial-services duty** (EAA / Directive (EU)
2019/882 Annex I — consumer banking services and self-service terminals;
EN 301 549; BFSG; BCRA "A" 7517/2022; ADA Title III; e-MAG; KWCAG 2.1;
JIS X 8341-3). Virgin by a 24-term census over 27,610 lines (`WCAG` **0**,
`axe-core` **0**, `ATM` **0**, `2019/882` **0**). Reasoning in `intel/trends.md`
**T166–T179**.

**What is new this week, in one sentence: the agent layer on this plane is the
largest this KB has measured and it is growing on a duty whose measuring stick
is not yet cited.**

- 🥇 **`Community-Access/accessibility-agents` — 466★, MIT, pushed 2026-12-07
  (the day of this pass).** WCAG 2.2 AA review as Agent Skills **plus an edit
  gate**. The gate is the novelty: it refuses a change rather than reporting on
  it later. **The strongest permissive pick on the plane.**
- ⛔ **`ctoldigital/axuse` — 819★, pushed 2026-11-03, and it is NOT usable by a
  consultancy.** The API reports `NOASSERTION`; the file is **PolyForm
  Noncommercial 1.0.0** (4,666 B / `1745b3b09051`). **The most popular artefact
  on the plane is the one Globant may not bill against** (**T169**). `PolyForm`
  and `Noncommercial` were both at **0** occurrences in this KB before today.
- **`mgifford/ACCESSIBILITY.md` — 86★, MIT, pushed 2026-12-07.** Not a scanner:
  an `ACCESSIBILITY.md` convention deliberately shaped after `AGENTS.md`, so a
  coding agent inherits a repository's accessibility decisions. **The cheapest
  adoption on this list, and the only one aimed at the criteria automation
  cannot reach.**
- **`ginader/born-accessible-ui` — 14★, Apache-2.0.** Agent Skill **plus a
  Playwright/axe-core verification loop** — write, check, repair. **The only row
  that closes the loop, and the only Apache-2.0 agent found.**
- **`priyankark/a11y-mcp` — 53★, MPL-2.0, pushed 2026-12-06.** axe-based MCP
  audits; copyleft wrapper over a copyleft engine.
- **`squirrelscan/squirrelscan` — 344★, MIT** and **`Muhnad/a11y-checker` —
  117★, MIT** (copyright line dates to **2016**: a pre-LLM scanner retrofitted
  for agents).
- ⚠️ **`ericovirgy/agentic-web-check` — 3★, MIT — catalogued for its edge, not
  its size.** 43 checks for whether **an AI agent** can use a website, which is
  *not* whether a human with assistive technology can. **It overlaps
  accessibility in semantics and diverges on everything sensory. It is not an
  EAA control and must not be sold as one.**
- 🟡 **`zivtech/accessibility-skills` — 16★, GPL-3.0.** Planner/critic/auditor
  skills — **the best architecture on the plane** (an explicit critic stage is
  the right shape for non-automatable criteria) and **copyleft: take the design,
  not the code.**

**Supply measurement (T171): `accessibility mcp server` 826 · `a11y agent` 404 ·
`wcag mcp` 298 · `axe-core accessibility agent` 86. Against ONE travel-rule
messaging agent in pass 25. 826 : 1 — and the discriminator is testability, not
market size or regulatory pressure.**

⚠️ **And the counterweight, which belongs in the same breath: automated coverage
of WCAG criteria is reported at 13–31%, against a widely-quoted 57% that
measures issues BY VOLUME and is dominated by colour contrast (T172). The agent
layer is abundant and structurally cannot certify compliance.**

⚠️ **Region: all rows `Global`. NOT ONE agent implements a national technical
reference** — no ONTI 6/19, e-MAG, NTC 5854, KWCAG 2.1 or JIS X 8341-3.
**Declared gap, not silence.**

## 2026-12-06 (pass 25)

**Plane: the crypto travel rule** — FATF Recommendation 16 for virtual assets,
IVMS 101, Regulation (EU) 2023/1113, Part 7A of the UK MLRs. Virgin on a
**15-term census over 26,397 lines** before any search (`FATF` 0, `VASP` 0,
`IVMS` 0, `TRISA` 0, `travel rule` 0, `originator` 0, `beneficiary` 0, …).

### The agent-tier finding: one agent on the plane, and it will not start without its vendor's platform

**`tvcuong1802/agentic-star-fatf-travel-rule-vasp-compliance-check-agent`**
(**MIT**, 1,068 B / `be1056662503` → canonical `fe2a9817987f`, 0★, 2026-09-25)
is the **only** travel-rule agent found. It validates one transfer instruction
against **R.16 and Japan's amended Payment Services Act**, field by field, and
is admirably explicit about what it does *not* do (no sanctions screening, no
risk scoring, no release decision).

⛔ **And it does not run standalone.** It requires SoftBank's **AGENTIC STAR**
platform and raises `PlatformRequired` at start-up, with "no fallback or
degraded mode". **An MIT licence on code that cannot execute without a
proprietary runtime.** Its owner published **80 of 88 repositories on a single
day** — farm detector 3/3, and on opening the rows it is a **sliced commercial
catalogue** (`FIN-C2-041`, "Cat 2"), not a reputation farm.

### Where the agents actually are: one control to the left

| Agent | Repo | Licence (verified) | ★ | Pushed | Control |
|---|---|---|---|---|---|
| Sanctions screening MCP | https://github.com/cyanheads/sanctions-screening-mcp-server | **Apache-2.0** 11,317 B / `7915fc5b0477` (`APPENDIX`=1; −40 B from canonical, benign — T164) | 4 | 2026-11-26 | Screening — OFAC + EU + UK + UN consolidated |
| Sanctions list screening MCP | https://github.com/mambalabsdev/mcp-sanctions-list-screening | **MIT** 1,067 B / `ea71547badb9` → canonical | 0 | **2026-12-04** | Screening — OFAC, UN, EU |
| Crypto compliance intelligence MCP | https://github.com/apifyforge/crypto-compliance-intelligence-mcp | **MIT** 1,067 B / `8e7d7c588c53` → canonical | 0 | 2026-03-21 | Screening + wallet/counterparty context |
| Fraud investigator (LangGraph, HITL) | https://github.com/ahmeraza/fraud-ai-investigator | **MIT** 1,078 B / `360a264f546f` → canonical | 0 | 2026-05-24 | Exception handling — documented human decision |
| OpenKYCAML platform | https://github.com/Lazy-Jack-Ltd/OpenKYCAML | **Apache-2.0** 11,357 B / `c71d239df917`, byte-identical to canonical | 1 | 2026-10-11 | Claims IVMS 101 superset over TRISA/TRP/OpenVASP — **claim unverified** |

⇒ ★★★ **The mechanism (T163): the agent layer forms where the task is
UNILATERAL and the reference data is PUBLISHED — because a developer can test a
screening agent alone and cannot test a counterparty-messaging agent alone.**
`sanctions screening mcp` returns **79** repositories; travel-rule messaging
agents number **one**. **Testability, not difficulty, predicts whether an agent
gets written.** For a studio this is the actionable split: **build the screening
half speculatively, sell the messaging half as an integration.**

### Two homonyms that make this plane nearly unsearchable

`travel rule mcp` → **27 results, all tourism** (hotel booking, trip planners).
`vasp mcp server` → the **Vienna Ab initio Simulation Package**, a DFT physics
code. The precise term `ivms101` → **12 results, almost all real**. **Census
with the instrument's name, never the duty's** (T162).

## 2026-12-06 (pass 24)

**Plane: beneficial ownership / UBO registers** — the EU AMLR/AMLD6 central
registers and BORIS, the US Corporate Transparency Act and its **permanent
repeal**, the UK PSC register under ECCTA, and the LATAM/APAC map. Nominated by
pass 23 as "the cleanest remaining plane" and confirmed virgin by a 29-term
census over 24,982 lines (`beneficial owner` 0, `BODS` 0, `Open Ownership` 0,
`ownership graph` 0, `corporate registry` 0, `Transparenzregister` 0, …), with
all six non-zero anchors attributed to pass 23's own nomination text or to the
already-catalogued GLEIF/FollowTheMoney stack.

**The headline, and it is a within-jurisdiction measurement rather than a view:
publication recruits code; a duty does not.** The UK gives the cleanest natural
experiment the fleet has produced, because one registrar ran both instruments
under one statute inside fourteen months:

| Companies House, same registry, same statute (ECCTA 2023) | Instrument | Repos measured 2026-12-06 |
|---|---|---|
| Identity verification — mandatory 2025-11-18, **7M+ existing officers**, criminal offence to breach | a **duty** | `companies house identity verification` **4** · `ECCTA identity verification` **1** |
| PSC register — free monthly **full bulk snapshot** | a **publication** | `companies house psc` **28** · `companies house bulk data` **8**, plus 2 independent MCP servers (35★ MIT, 31★ AGPL) and the registrar's own MIT SDK (1,490 refs) |

Jurisdiction, language, legal system and market size are all held constant.
**This refines T137** ("a disclosure *duty* recruits no code; a *format* does"):
the UK prescribes **no** BO format at all and still holds the world's richest
supply, so the active ingredient is not the format — it is the **published
corpus**. See T144.

**🔴 And the prediction I made from that, falsified in the same pass — which is
the more useful half.** The naive law "public access recruits code" predicts
supply in **Nigeria**, which runs **Africa's first public BO register** (CAC,
launched 2023, full-economy scope, **4M+ companies**, structured data published
publicly **with an API**). Measured: `nigeria CAC beneficial ownership` **0**,
`nigeria company registration API` **0**. **Publication is necessary and not
sufficient.** The repair, measured across eight registries: what recruits code
is a **bulk corpus**, not an **API tap**. A tap answers a question; a corpus
supports a product. See T145 — and note this independently confirms pass 23's
T142 (Brazil publishing an entire population as open data) on a different plane.

**🔴 The US deleted the artefact, and the deletion cost nothing because nothing
was ever there.** FinCEN's final rule of **2026-08-11, effective 2026-08-14**,
permanently exempts **all** domestic reporting companies *and* US persons,
making permanent the 2025-03-26 interim final rule. The Corporate Transparency
Act reached roughly 32 million entities under civil and criminal penalty.
Supply measured across the mandate's entire life:
`beneficial ownership information report FinCEN` returns **exactly one
repository in all of GitHub** — `jerkean2139/fincen-compliance-tool`, **0★,
created 2026-03-02, pushed 2026-03-02** (same day, never touched again),
**no licence file** (absence proven). **One abandoned unlicensed repo for a
criminal-penalty duty on 32 million filers.** The surviving obligation is the
CDD Rule on financial institutions — the KYC *demand* did not die, only the
register did. See T146.

**The agent wave is four days old.** Four of the seven agent repos on this plane
were pushed between **2026-12-02 and 2026-12-04**: `aicayzer/companies-house-mcp`
(MIT, 35★), `ENTIA-IA/entia-mcp-server` (MIT, Spain BORME + GLEIF),
`apier-no/apier-mcp` (MIT, Norway Brreg, **exposes signing authority** —
`signaturrett`/`prokura`, the control question most registers hide), and
`kavisszeto/mini-company-verification-tool` (MIT). Plus
`StephenAbbott/opencheck` (MIT, 27★) pushed **2026-12-05**. **Every one wraps a
register that publishes openly; none wraps FinCEN.**

**🇨🇳 A fleet gap closed in passing:** `ballcheung/china-company-check-mcp`
(**MIT**, 4★, 2026-07-03) is an MCP server and agent skill over the **official
GSXT/SAMR** mainland-China registry. The fleet has recorded China as unreached
for ten consecutive passes; on this plane it is reached, measured and
permissively licensed.

**Licence findings this pass, all byte-measured with the canonical positive
control (`apache/.github` = 11,357 B / `c71d239df917`) in the same run:**
**11 of 11 MIT bodies are true canonical MIT** (1,020 B / `fe2a9817987f`) —
but **three only after fixing a blind spot in this KB's own MIT filter**, which
drops lines equal to `MIT License` and therefore lets `The MIT License` and
`The MIT License (MIT)` survive and fake a +16 B / +22 B delta (T148).
Open Ownership **splits its licence by layer** — permissive standard, AGPL
register (T147). Apache-2.0 exists in **at least three byte-lengths**, and
legal 27's closing-line test false-positives on one of them (T149).


## 2026-12-05 (pass 23)

**Plane: retail investment product disclosure — the PRIIPs KID, the European
PRIIPs Template (EPT/EMT), the UK's CCI product summary, the US N-1A risk/return
summary and Brazil's lâmina.** Virgin before this pass by a 15-term census over
23,744 lines (`PRIIPs` 0, `KID` 0, `EPT` 0, `EMT` 0, `prospectus` 0,
`cost disclosure` 0, …). `HMDA` 14 and `FCRA` 5 were attributed first and both
adjacent planes excluded as occupied.

**The headline, and it is a measurement rather than a view: the UK abolished the
prescribed format and the open-source supply for the replacement regime is
exactly zero.** FCA PS25/20 (2025-12-08) replaced the PRIIPs KID and UCITS KIID
with a "product summary", effective 2026-04-06 and mandatory 2027-06-08,
**removing the prescribed templates, page limits and formatting**.
`consumer composite investments` → **0 repos in all of GitHub**, `UCITS KIID` →
**0**, while `PRIIPs` — which still has a prescribed format — returns **20**.
A disclosure *duty* recruits no code; a disclosure *format* does. See T137.

**And a prediction of this KB's own that failed, which is the more useful half.**
North America has the strongest artefact on the plane (Form N-1A Items 2–4
tagged in Inline XBRL since release 33-10514, plus the SEC's public Risk/Return
Summary Data Sets). Predicted: richest supply. **Measured: `risk return summary
XBRL` 0, `N-1A XBRL` 0, `open-end fund taxonomy XBRL` 0.** The cause is
`dgunning/edgartools` (MIT, **2,911★**, pushed 2026-12-03) and `Arelle/Arelle`
(pushed **2026-12-05**) — the generic toolchain absorbed it. ⇒ **Supply follows
the format's *bespokeness*, not its machine-readability.** T138 amends T19.

### New this week — permissive, bytes verified

- **`org-regit-io/regit-covariance`** — **Apache-2.0** (11,357 B /
  `c71d239df917`, byte-identical to canonical), Rust, **5★**, pushed 2026-10-02.
  The most-starred repo on the plane, and **it exists to contradict the
  prescribed methodology**: Marchenko–Pastur + Ledoit–Wolf producing an
  "independent second opinion against the prescribed PRIIPs methodology". A repo
  shape this KB had not recorded — not a wrapper around a register (T23), but an
  **adversarial second opinion against a prescribed formula**.
- **`CaptorAB/findatex-schemas`** — **MIT**, 1,082 B / `ce4ae09ece0e` →
  normalised **1,028 B**, and the **+8 B is exactly four curly quotes**
  (2× U+201C, 2× U+201D, zero ASCII `"`). Word-for-word canonical MIT. Pushed
  2026-11-12. **Default branch is `master`.** Schemas for the FinDatEx templates.
- **`karlkauc/fund-data-converter`** — **MIT** (1,066 B / `adb74fbd1628` →
  constant), pushed 2026-11-11. Conversion between FinDatEx template formats.
- **`monoid-gmbh/kid-annexes`** (4★) and **`monoid-gmbh/kid`** (3★) — **MIT**,
  byte-identical licences (1,068 B / `5b7926bb37a8`), pushed 2026-06-07. Haskell
  + Futhark implementation of the RTS (EU) 2017/653 annex methodology.
  **The author's README declares it work in progress with "gaps and probably
  errors"** — quote that before proposing it.

### Not recommended, recorded to save the next pass the search

- 🔴 **`karlkauc/findatex-validator`** — functionally the best thing on the plane
  (a FinDatEx validator, 199 refs, pushed 2026-11-30) and **licence-blocked**.
  README claims Apache-2.0 in **three** places; `LICENSE` is **11,268 B /
  `5fcf4ec6c692`, −89 B, with altered operative text in §4 and §9** — §9's
  express right to *charge a fee for* support is deleted. Not Apache-2.0. The
  API's `NOASSERTION` is correct. Worth one upstream issue.
- **No licence file, each proved with 12 filename variants on the correct default
  branch:** `toseg1/priips-kid` (the only KID-PDF *extraction* tool found),
  `icarusmagnus/dic-parser` (pushed 2026-12-04),
  `Vixtoe/priips-kid-data-quality` (pushed 2026-12-03), `malteheissel/PRIIPs`.
- **`yasmine1235-git/compliance-open-source`** — AGPL-3.0, excluded by licence
  rule. **`QuantLandi/healthcare-phoenix-case`** — `NOASSERTION` and a homonym.

### Instrument correction from my own run, declared

I first recorded "no licence file, 12 variants" for `CaptorAB/findatex-schemas`
by probing **`main`**. Its default branch is **`master`** and the file is there;
the API's MIT claim was right and my absence was wrong. **Read `default_branch`
from the search payload before any licence probe.** A 12-variant sweep on the
wrong branch yields a confident false negative.

## 2026-12-05 (pass 22)

**Plane: operational resilience & ICT third-party risk — the DORA Register of
Information, APRA's MSP register and the critical-third-party regimes.** Virgin
before this pass by a census run with `-w` over all eight files (22,774 lines)
*before* searching: `register of information` 0, `CPS 230` 0, `critical third` 0,
`business continuity` 0, `concentration risk` 0, `operational resilience` 2.
`DORA` returned 30 raw hits and **every one of the 30 was read**: all are
background selling-context inside other planes (Art. 9(10) folding AI risk into
ICT risk, "drops straight into the DORA third-party register the client must
produce anyway"). The KB had *named* the register as a by-product nine times and
never once researched it.

**This pass was chosen to run the test that pass 21 registered.** T127/T128
formulated a two-sided law: *a dated obligation produces permissive code only
when it also produces a machine-readable artefact and a counterparty obliged to
ingest it.* The Sharia plane was the negative case (prose standards, no
ingestor, zero permissive code). The DORA Register of Information is the
positive case with every precondition present. **The law survives, and gains a
third precondition — see T133.**

**Agents found this pass — 8 permissive, every licence read as bytes, not
trusted to the API:**

| Agent | Repo | Licence | Measured | What it does | Region |
|---|---|---|---|---|---|
| Theodora | https://github.com/philippru/theodora | Apache-2.0 | 54 files, 35 src, 804 KB | RoI generate **and** validate in xBRL-CSV; `agent/` module does extract → reconcile → remediate; optional Arelle cross-check | EMEA |
| EvidenceOS | https://github.com/veera-vsn/EvidenceOS | Apache-2.0 | 230 files, 73 src, 2.4 MB | RoI evidence & validation copilot | EMEA |
| dora-compliance-mcp | https://github.com/CSOAI-ORG/dora-compliance-mcp | MIT | 60 files, 11 src, 696 KB | Exposes DORA (Reg. EU 2022/2554) tooling over MCP — ICT risk, incident, register | EMEA |
| Albatross | https://github.com/Chikimonki/Albatross | MIT | 8 Lua files, 11 total, 60 KB | Incident classification (RTS 2024/1772), Art. 19 timeline 4h/72h/30d, RoI xBRL-CSV generator, vendor SBOM ingest | EMEA |
| BCP / op-res agent | https://github.com/genkidesu7/agentic-star-financial-institution-operational-resilience-business-continuity-agent | MIT | 42 files, 34 src, 240 KB | Q&A agent over business-continuity-plan and operational-resilience methodology | Global |
| dora-ict-register | https://github.com/jvch0512/dora-ict-register | MIT | 27 files, 3 src, 160 KB | Checks an RoI for missing exit plans and audit rights | EMEA |
| second-line-financial-services | https://github.com/anotb/second-line-financial-services | MIT | 503 files, **435 .md**, 2 src | Claude plugin/skills library for second-line work: GRC, regulatory change, model risk. A **prose skills library, not a program** — table it as such | Global |
| Audit-Agent | https://github.com/iuriikogan/Audit-Agent | Apache-2.0 (appendix stripped) | 2★ | Event-driven multi-agent compliance platform for CRA **and** DORA | EMEA |

**Do not use, and the reason is the licence file, not the repo:**

- `https://github.com/ToolOracle/registeroracle` — advertises 10 MCP tools for the
  Art. 28 register. Its `LICENSE` is **214 bytes** that say "MIT License" and then
  grant only *"permission ... to any person obtaining a copy of this software"*
  followed by the AS-IS clause. **The enumerated grant verbs — use, copy, modify,
  merge, publish, distribute, sublicense, sell — are absent.** It is not MIT. The
  GitHub API calls it NOASSERTION, which is right for once.
- `https://github.com/Jannes96/ICTSupplyChainMapper` — 73 files, 49 src, German,
  genuinely substantive on ICT **subcontracting chains** (the hardest part of the
  register). **No licence file at all.** Unusable, and the only German-language
  repo on the plane.

**Counted and placed:** of the ~20 repos on this plane, the language census is
**English + German 1 + French 1, and Spanish 0 / Portuguese 0 / Japanese 0** —
see T134.

## 2026-12-04 (pass 21)

**Plane: Sharia-compliance — the AAOIFI contract and accounting layer.** Virgin
before this pass by a census run on all eight files *before* searching:
`murabaha` 0, `ijara` 0, `musharaka` 0, `mudaraba` 0, `zakat` 0, `halal` 0,
`waqf` 0, `qard` 0, `salam` 0, `istisna` 0, `shariah` 0. Frontier declared:
**not** takaful (already measured empty) and **not** Islamic deposit insurance
(IADI/IFSB anchor already held).

**New this week — 10 real agents, and 10 is the honest count.** Four usable in a
proprietary deliverable, and that is the number that matters:

| Agent | Licence | Stars | Push |
| --- | --- | --- | --- |
| [Ashmaawyy/Sanad-Fintech-Sharia-Compliance-Automation](https://github.com/Ashmaawyy/Sanad-Fintech-Sharia-Compliance-Automation) | Apache-2.0 | 1★ | 2026-10-11 |
| [goww7/halalterminal-claude-skills](https://github.com/goww7/halalterminal-claude-skills) | Apache-2.0 + NOTICE | 5★ | 2026-10-20 |
| [adelaparras/arbitrum-shariah-settlement-engine](https://github.com/adelaparras/arbitrum-shariah-settlement-engine) | MIT | 2★ | 2026-11-06 |
| [goww7/halal-discord-bot](https://github.com/goww7/halal-discord-bot) | MIT | 0★ | 2026-07-31 |
| [mahmut808/aaoifi-shariah-compliance-engine](https://github.com/mahmut808/aaoifi-shariah-compliance-engine) | **AGPL-3.0** | 2★ | 2026-10-05 |
| [Abdelhai1/Shariah-Compliance-Advisor](https://github.com/Abdelhai1/Shariah-Compliance-Advisor) | **none** | 10★ | 2025-05-10 |
| [canggihpw/sharia-skills](https://github.com/canggihpw/sharia-skills) | **none** | 0★ | 2026-10-20 |
| [alanyoungcy/shariahcompliance](https://github.com/alanyoungcy/shariahcompliance) | **none** | 0★ | 2026-10-11 |
| [MohammedChakerBaaziz/AAOIFI-Standard-Extractor-Agents](https://github.com/MohammedChakerBaaziz/AAOIFI-Standard-Extractor-Agents) | **none** | 1★ | 2025-11-04 |
| [msa1979msa/Ameen-AI](https://github.com/msa1979msa/Ameen-AI) | NOASSERTION | 1★ | 2026-07-06 |

**The week's finding: nine of ten screen, none reports.** Every agent answers
"is this permissible?" — the question with no deadline and no filing. None
produces an AAOIFI **FAS** disclosure, and FAS 45/46/47 take effect for periods
beginning on or after **1 January 2026**. See T127–T128.

**Most-starred is a trap twice over.** The top agent by stars
(`Shariah-Compliance-Advisor`, 10★) is **unlicensed and 19 months stale**. The
top repo on the plane's flagship term `sukuk` (14★, MIT) is
`code-423n4/2025-11-sukukfi` — a **Code4rena audit contest**, not a product.

**Dead slug, deliberately unlinked.** `AhmedTElKodsh/Mushir-Sharia-Bot` was
returned by web search with a full description and is 404 on `git ls-remote`.

## 2026-12-04 (pass 20)

**Plane: post-hoc APP scam reimbursement — who bears the loss on a payment the
victim authorised.** The census before opening it returned effectively zero:
`authorised push payment` 0, `Pix MED` 0, `Confirmation of Payee` 0, `Zelle` 0,
and the single `scam` hit was this KB's own gap register naming the plane as a
candidate.

**What is new this week in the agent tier:** five permissive agents exist, and
the best-architected one ships **declared-fictional legal citations**.

| Agent | Licence (bytes / sha) | ★ | What it does |
| --- | --- | --- | --- |
| `portable-genai/app-fraud-interdiction` | Apache-2.0 (11,344 B / `cc3aebda6996`) | 0 | Deterministic APP interdiction with citation per result and human routing. Markets keyed `{"SG","AU"}` — the two conduct-based regimes, not the UK |
| `junekashif/Kreaton` | MIT (1,069 B / `5f87aea61aac`) | 0 | UPI/India APP and mule-chain corpus with adversarial evaluation; reimbursement modelled as a **coefficient**, not a rule |
| `BernaBilmez/FraudShield` | MIT (1,069 B / `8ae8d95f4729`) | 0 | Four files; explainable APP-scam scoring |
| `KaranSinghBisht/meigi` | MIT (label only) | 2 | Confirmation of Payee for stablecoins and agents (prevention, adjacent) |
| `anandh8x/payeelock` | Apache-2.0 (label only) | 0 | Confirmation of Payee for signed Arc payment requests (prevention, adjacent) |

**Six more resolve and carry no licence at all** — `five-business-days` (the
only one aimed at the UK reimbursement duty itself), `Shil03/Scam-decision-app`,
`0xdevabir/FraudLens`, `devika1402/authorised-push-payment`,
`Rizwanul-Abidin-Asim/verifiedcall`, `zeedar1992/northbridge-app-scam-shield`.
Reference only; not forkable into a client deliverable.

**The week's trend, stated as a rule (T118):** the agent tier tracks the *form*
of the allocation rule. Conduct-based regimes (SG, AU) produced a citation
engine; the mechanical UK regime produced **zero** allocation code, because
"divide by two, cap at £85,000" is arithmetic and the engineering value moves
upstream to interdiction.

**Trap of the week, and it is the most authoritative-looking repo on the plane:**
`dwp/confirmation-of-payee` — UK government owner, British-spelled `LICENCE.txt`
(1,105 B / `036ee2496d4e`), Crown copyright 2014 — is an **unmodified GOV.UK
Prototype Kit instance** (`package.json` name `govuk-prototype-kit`) with zero
Confirmation of Payee content. Licence-defect tier 14: the licence describes the
scaffold, not the repo.

## 2026-12-02 (pass 19)

**Plane: dormant accounts and unclaimed property — the money whose owner cannot
be found.** Virgin before this pass: a 20-term census returned 19 at exactly
zero (`NAUPA`, `UDGAM`, `Dormant Assets`, `Reclaim Fund`, `DEA Fund`, `UFAA`,
`valores a receber`, `SVR`, `unclaimed property`, `dormant account`, `dormant
deposit`, `escheat`, `holder report`, `due diligence letter`, `abandoned
property`, `inactive account`, `lost account`, `mylostaccount`, `unclaimed
money`, `unclaimed balances`), the single hit being pass 18's own nomination of
this plane.

**New this week on this plane — six agents, zero grants.** Every repository
below resolves with `git ls-remote` and was opened with a blob-less clone. Not
one has a licence file anywhere in its tree.

| Agent | Shape | Licence | Last commit |
|---|---|---|---|
| https://github.com/RonKat2008/escheat-agent | 1,656 files; versioned per-state rule packs `rules/{CA,DE,TX}.json` + `rules/history/DE/2026.10.0-draft.json`; `docs/naupa-format.md`; replica state portals. Hackathon entry, synthetic data | **NONE** | 2026-11-09 |
| https://github.com/eakarsu/ai-unclaimed-property-escheat-compliance | React/Express/Postgres/OpenRouter compliance app | **NONE** | 2026-10-23 |
| https://github.com/MAKaminski/Reclaimed | Georgia claimant representative; statutory guardrails (O.C.G.A. § 44-12-239.2) as runtime invariants with statute-citing tests | **NONE** | 2026-09-21 |
| https://github.com/rohanpradyumna/naupa2-report-standards-skill | Agent *skill*, not an agent: `SKILL.md` + a bundled NAUPA spec PDF. Reference/checklist, not a generator | **NONE** | 2026-09-25 |
| https://github.com/stevenhallen/unclaimedproperty | Rails API over California's unclaimed-property search | **NONE** | 2013-06-10 |
| https://github.com/mathieu-clement/california-claimit | Python scraper, CA claim status | **NONE** | 2022-03-12 |

**The new mechanism, and it is the inverse of a rule this KB already had.**
Passes 17-18 established *read the package manifest before declaring a licence
gap*, because the grant sometimes lives only there (`Cargo.toml`, `pom.xml`, R
`DESCRIPTION`). Followed here, it returns the opposite. `escheat-agent` and
`Reclaimed` both **have** a `package.json`; both were read; both say
`"private": true` with **no `license` field**. `private: true` is npm's
publish-blocker and an absent `license` field conventionally means
`UNLICENSED`. **The manifest is present, was read, and affirmatively
withholds** — a grant declined in a conventional place, not a grant hidden in an
unconventional one. Recorded as form 8 in this KB's licence-evidence ladder.

**Probe defect found and fixed mid-pass — and it is systematic on this plane.**
The first run reported licence files for `escheat-agent` and `unclaimedproperty`.
Wrong: the ladder regex contained `notice`, which matched **source files**
(`src/lib/outreach/notice.ts`, `app/models/notice.rb`,
`src/app/(app)/approvals/NoticeItems.tsx`). On the dormant-money plane *notice*
is the central domain noun — the statutory due-diligence notice — so this
collision is guaranteed here and invisible elsewhere. Corrected ladder, anchored
to a path segment and end-of-name:
`(^|/)(licen[cs]e|copying|unlicense)([.-][a-z0-9]+)?$`. Had it not been caught,
two repositories with no grant would have been tabled as licensed — the
header-as-data error class arriving through a new door.

**Not tabled, deliberately:** `CEOFOUNDER/test` resolves and a roundup described
it as holding NAUPA fixtures. Opened; it is a scratch repository. A live URL is
not a finding.

**Agent tier verdict:** nothing enters a permissive table this pass, because
nothing qualifies. Six real repositories, zero usable, and the only lawful use
of all six is as specification and prior art.

## 2026-12-02 (pass 18)

**Plane: the depositor file — deposit insurance payout and bank resolution.**

- **The agent tier for this plane is empty, and structurally so.** No agent,
  MCP server or framework addresses deposit-insurance payout, single customer
  view production, FDIC Part 370 output files or resolution data submission.
  Fourth measured-empty agent tier on this KB (after passes 14, 15, 16). The
  cause is not immaturity: the artefact is produced **once**, by a bank that is
  failing, for **one** reader. Nobody builds an agent for a one-shot artefact.
- **Four generic agent-layer entries verified by bytes** and tabled in
  `agents/top.md` as the layer you compose, explicitly *not* as agents for this
  plane: `Algiras/agentum-skills` (MIT, 1,088 B `225d5e078c0b`, 2026-11-18),
  `motherduckdb/mcp-server-motherduck` (MIT, 1,067 B `4e3ebcc3d8c2`,
  2026-11-11), `dbett4/regulated-reporting-mcp` (MIT, 1,069 B `fb7f4d7cd700`,
  2026-09-13) and `MammothGrowth/dbt-cli-mcp` (MIT, 1,071 B `ee6184bcff5b`,
  2025-04-16, dormant ~20 months). **Four is what exists; four is what was
  tabled.**
- **One agent design worth copying, not depending on:**
  `regulated-reporting-mcp` gates **writes behind explicit confirmation by
  default**. For an agent that can touch a regulatory submission, that is the
  correct default and it is rarer than it should be.
- ★ **Form 8 — the first false-positive licence mechanism in eighteen passes.**
  `wdavalos/compliance-intelligence-mcp` has **5,815 files with
  `node_modules/` committed and no licence of its own**; the only licence
  documents in its tree belong to vendored `@apify/*` dependencies
  (Apache-2.0, 11,355 B, `3034918b01d6`). A tree-walking scanner reports
  **Apache-2.0 for a repository whose author granted nothing.** Forms 6 and 7
  were false negatives — a real grant hidden from the scanner. This is the
  inverse, and the inverse is the more dangerous direction. **Rule: a licence
  document speaks only for the directory it governs; confirm the file is at the
  root and not under `node_modules/`, `vendor/`, `third_party/` or
  `thirdParty/`.**
- **Rejected and recorded so it is not re-trusted:** `ereezyy/proofchain-mcp`
  is a three-file stub (`README.md`, `index.js`, `package.json`), no licence.
- **The agentic opportunity on this plane is not the payout.** It is the
  **standing data-quality duty** that precedes it: every one of the eight
  regimes measured this pass obliges a bank to keep depositor data fit to
  produce on demand, and three of them (US, Canada, Australia) require periodic
  *testing or attestation* that it is. A monitoring agent that runs the
  jurisdiction's own validation continuously, against production, is the
  buildable product — not an agent that pays depositors.

## 2026-12-02 (pass 17)

### New this week — the generic finance-agent surface is saturated; the new agents were found by naming the *duty*

The mandated roundup queries returned **FinRobot, FinGPT, OpenBB,
virattt/ai-financial-agent, virattt/dexter, shiyu-coder/Kronos, LangAlpha,
FinceptTerminal, HKUDS Vibe-Trading, anthropics/financial-services, FinRL and
awesome-finance-agents** — and a case-insensitive census shows **all twelve are
already in this KB**, in 2–6 files each. Recorded as a **reconfirmation, not a
finding**: after seventeen passes the generic finance-agent query has marginal
value **zero** for this KB. Every new row below came from searching the
**obligation** (AEOI: FATCA / CRS / DAC8 / CARF), not the industry.

**Plane this week: cross-border automatic exchange of tax information.** Virgin
by census before opening (`carf` 0, `aeoi` 0, `automatic exchange` 0,
`common reporting` 0, `dac2` 0, `tax residence` 0, `8966` 0, `form 1042` 0,
`e-financeira` 0, `mcaa` 0). **CARF collection and DAC8 both began 1 January
2026**, so the duty is eleven months old.

| Agent | Repo | Licence (bytes / sha256-12) | Note |
|---|---|---|---|
| AgentTax MCP | https://github.com/AgentTax/agenttax-mcp | MIT 1,082 / `6ea3db2db30e` | Tax liability + compliance status as MCP tools; **answers come from the hosted agenttax.io API** — a client, not an engine |
| GoodVat MCP | https://github.com/goodvat/mcp-server-goodvat | MIT 1,064 / `5a1881426976` | UK/EU VAT, US sales tax, India GST knowledge + **live VIES VAT-number lookup** |
| taxfill-mcp | https://github.com/Ryanczj0306/taxfill-mcp | MIT 1,296 / `c43a3ddd430f` | Guided intake + deterministic form fill + **mandatory verification gate**; the gate is the reusable idea |
| MX Fiscal MCP | https://github.com/OrtaMarco/mx-fiscal-mcp-server | MIT 1,067 / `259063913eeb` | RFC/CURP/CLABE/NSS validation, CFDI 4.0, SAT catalogues — **the only LATAM national-identifier agent in 17 passes** |
| ITR MCP | https://github.com/panchasarapavan/itr-mcp | MIT 1,079 / `148d241598db` | Indian ITR assembly; reconciliation, tax and capital-gains engines are **`not_implemented`** |
| Regulated-AI compliance MCP | https://github.com/uchit/mcp-regulated-ai-compliance | **Two grants in one file** 12,227 / `6828b74db122` | EU AI Act/APRA/NIST/ISO 42001 as 6 tools + 53 resources — **dataset is CC BY 4.0, not Apache-2.0** |

Six rows, six licence files read by bytes. **All six are MCP servers** — the
AEOI agent layer that exists is a tool surface over a deterministic
calculation, not an autonomous agent.

### 🔴 The week's licence headline: both failure directions, on one plane

- **False positive.** `uchit/mcp-regulated-ai-compliance` shows an "Apache 2.0"
  badge and a canonical opening line. The file is **870 bytes larger** than
  canonical and, after `END OF TERMS AND CONDITIONS`, adds a **`DATASET LICENSE
  (separate from code)`** section putting `src/data/**` under **CC BY 4.0 with
  attribution to a named individual**. For an MCP knowledge server **the
  dataset is the product.** This is the mirror of legal pass 22's sleuthkit
  false negative (ten grants reported as "unlicensed"): same cause — *the
  scanner read a name, not the bytes* — opposite direction, different remedy.
- **Wrong source.** A roundup called `Invaro/opentax-engine` AGPL-3.0. The file
  reads **`Business Source License 1.1`** (6,151 / `3d788bd570ab`) —
  source-available, **production use barred** until a per-version Change Date.
  Its sibling `christianbowie/openaccountants` genuinely *is* AGPL-3.0
  (34,523 / `0d96a4ff68ad`). The roundup conflated two projects on opposite
  sides of the open-source line.

### ★ Cross-KB calibration — and the first *size collision*

**11,325 B `cb5e8e7e5f4a`** and **11,357 B `c71d239df917`**, both recorded in
legal pass 22, were re-measured byte-identically here (`amouat/xsd-validator`
and three HMRC repos). And the collision: `openaccountants` is **34,523 B
`0d96a4ff68ad`** while **34,523 B `8486a10c4393`** is already in this KB from
pass 16 (`Lunyn-HFT/lunary`). Same licence name, same size, different file.

### Stop line for this plane

An AEOI report is a statement to a tax authority about a named person's foreign
tax residence, and residence is a **due-diligence judgment on self-certification
evidence**, not a lookup. **The agent assembles, validates and explains; a
named, accountable human certifies and submits.** No pattern in this KB lets an
agent file, and none lets residence be inferred from an address field — that is
exactly the inference the self-certification form exists to displace.

## 2026-12-02 (pass 16)

### New this week — the accusation layer is empty and the plumbing layer is abundant, inside one obligation

Plane this pass: **market-abuse surveillance and the market-microstructure
data plane** — spoofing, layering, wash trading, quote stuffing and the
order-book reconstruction underneath them. Not transaction reporting
(MiFIR/EMIR, held by pass 6), not AML (held by pass 2), not payments.

Virgin by anchor census **before** searching, over 16,513 lines of this KB,
with word boundaries: `market abuse` 0, `spoofing` 0, `wash trading` 0,
`quote stuffing` 0, `momentum ignition` 0, `best execution` 0, `front-running`
0, `order book` 0, `limit order book` 0, `ITCH` 0, `OUCH` 0, `VPIN` 0,
`order flow` 0, `toxicity` 0, `market microstructure` 0, `STOR` 0, `SEBI` 0,
`BSM` 0, `MC²D` 0, `PFUTP` 0, `NBBO` 0, `Reg NMS` 0, `SMARTS` 0, `Actimize` 0,
`Eventus` 0, `Steeleye` 0. Declared **not** virgin instead of resold:
`QuickFIX` 27 (already tabled, and its licence already correctly read as the
2,096-byte QuickFIX Software License 1.0 — this pass does not re-table it),
`OpenBB` 28, `EMIR` 18, `CVM` 14, `FINRA` 3, `CAT reporting` 1.

**The finding: the layer split is total, and it sits inside one duty.** The
same surveillance obligation needs two layers. One is abundant and permissive;
the other does not exist.

The **plumbing** layer — order-book reconstruction and market-data parsing —
is permissive, maintained and well adopted:

| Repo | Licence (bytes, sha256-12) | ★ | Forks | Pushed |
|---|---|---|---|---|
| https://github.com/Crypto-toolbox/HFT-Orderbook | MIT (1,072 `1d9b1b228924`) | 1,392 | 310 | 2026-11-26 |
| https://github.com/Kautenja/limit-order-book | MIT (1,073 `f9d7389616b3`) | 315 | 72 | 2026-10-19 |
| https://github.com/brprojects/Limit-Order-Book | MIT (1,074 `095576619fc7`) | 224 | 58 | 2024-06-12 |
| https://github.com/adwhit/itchy-rust | MIT (1,055 `a27a0edc59e3`) | 50 | 15 | 2025-01-07 |
| https://github.com/bbalouki/itchcpp | MIT (1,096 `d08e5db6abff`) | 17 | 5 | 2026-11-08 |

The **accusation** layer — the detectors that name a manipulation — tops out at
**eight stars**, across ten distinct query formulations:

| Repo | Licence (bytes, sha256-12) | ★ | Pushed | Note |
|---|---|---|---|---|
| https://github.com/RaySatish/Market-Surveillance-System | MIT (1,074 `809aee97d3f4`) | 8 | 2026-08-02 | Spark pipeline, wash trading + pump-and-dump |
| https://github.com/nitishabharathi/Washtrade-Detection | MIT (1,073 `9843e7ba6d58`) | 7 | 2020-05-18 | Dynamic programming; **unmaintained ~5.5 yrs** |
| https://github.com/tejaspandya9598/lob-market-manipulation-detection | MIT (1,069 `364cf5657ea5`) | 0 | 2026-10-02 | Isolation-Forest on L2 |
| https://github.com/anandQuant/L3-Order-Flow-Visualizer-Spoofing-Detection-Engine | MIT (1,069 `ad891367d5ad`) | 0 | 2026-11-01 | L3 visualiser |
| https://github.com/Rohan5commit/trade-surveillance-ai | MIT (1,062 `047b1a7727f7`) | 1 | 2026-02-25 | Has a "demo mode" |

Five real rows, five real licences, all read by bytes. **They are
portfolio projects, not substrate.** Their own descriptions say so — "demo",
"case study", "prototype", "synthetic order-book". Several siblings carry no
licence file at all (`Amir-Aref/market-abuse-surveillance`,
`adhirajpuri25/trade-surveillance`: 10 names × 2 branches, all 404).

**Why the asymmetry is structural, not a curation gap.** A surveillance
detector's output is an **accusation about a named person** that becomes
evidence. The calibrated thresholds *are* the product, so the vendors
(Nasdaq SMARTS, NICE Actimize, Eventus, Steeleye) do not publish them; and no
bank can defend to a regulator a threshold it inherited from a zero-star
repository. This refines the KB's own rule from pass 15 and from legal pass 21:
publishing the *format* is necessary but not sufficient — here not even the
format is the binding constraint. **What is unpublishable is the judgement.**

### The inversion: on this plane the supervisors are the ones building the AI

New, and it holds across two regions:

- **India (SEBI).** Secondary reporting describes SEBI using AI across
  surveillance and investigation, acting against a JPMorgan unit **six days**
  after its systems flagged activity in a newly launched closing-auction
  mechanism. In the Jane Street matter it applied the **existing PFUTP**
  framework rather than creating a separate algorithmic-manipulation offence.
  A SEBI executive director said in September 2026 that AI should *assist*
  regulators rather than lead supervision.
- **Brazil (BSM, B3's market supervisor).** A BSM study reports **41 alert and
  ranking processes, 60 algorithms and 63 standardised queries, of which 11 use
  machine learning and AI**; one ML model **cut false positives by 50%**, and
  one AI tool cut an investor-behaviour analysis **from four hours to one**.
  BSM operates **MC²D**, continuous monitoring fed by standardised submissions
  from participating institutions.

**The engagement consequence is the opposite of the usual one.** Where the
supervisor owns the detection capability, the member firm's work is on the
*feed and the response* — submitting conformant data to MC²D, and answering a
BSM or SEBI alert with reconstructed order-book evidence. Selling detection
into those markets is selling against the regulator's own stack.

### Licence forensics — the twelfth form, and it defeats both naive greps at once

**The untitled MIT.** `adwhit/itchy-rust` carries a 1,055-byte LICENSE
(`a27a0edc59e3`) that the GitHub API labels `MIT`. The file **never contains
the word MIT**: `grep -oE '\bMIT\b'` returns **0**. A loose `grep -ci mit`
returns 2, and both hits are `LIMITED` and `limitation`/`permit`. So the loose
test gives a **false positive** (right answer, wrong reason) and the
word-boundary test gives a **false negative** — *both naive tests fail on the
same file, in opposite directions*, exactly the shape of legal pass 21's
zero-byte LICENSE. **Rule: identify a grant by the body of its permission
text, never by the presence of its name.** Twelve forms now: absence,
abbreviation, metadata-only, outside-root, three-in-one, damaged body,
template-without-holder, delegation-to-a-404, seven-in-one-of-155-KB,
grant-in-the-README, zero-byte file, and **untitled**.

**Rust dual-licensing masks the better option — second fleet confirmation.**
`truefix-labs/truefix` carries **both** `LICENSE-MIT` (1,069 B
`16131726f7fd`) and `LICENSE-APACHE` (11,342 B `633629358516`). The API
reports **only `Apache-2.0`**, hiding the MIT option, which is the better one
for a deliverable. Legal pass 21 found this identical pattern in
`legalize-kr/legalize-pipeline`; it is now confirmed in a second industry, and
the `LICENSE-*` name rule earns its place.

**`NOASSERTION` meaning "no terms at all" — second confirmation, now at 120★.**
`mkipnis/DistributedATS` (120★, 28 forks, a FIX-based multi-matching-engine
CLOB) returns `{"key":"other","spdx_id":"NOASSERTION","url":null}`. No licence
file at 10 names × 2 branches, nor at 5 further paths; its README is 10,903
bytes and contains **no** occurrence of `licens`, `copyright`, `apache`, `gpl`
or `mit`. Default copyright therefore applies: **all rights reserved, not
usable.** Stated with the limit legal pass 21 demanded: the repository
contents API is **not readable from this session**, so this is *no terms
located*, not *proven absent*.

## 2026-12-01 (pass 15)

### New this week — the LC document-checking agent cluster, and it is the youngest permissive cluster this KB has found

Plane this pass: **trade finance digitisation and electronic transferable
records** — the documentary layer (letter of credit, bill of lading, UCP 600
discrepancy checking), not securities trading and not payments messaging.

Virgin by anchor census **before** searching, over 15,372 lines of this KB:
`MLETR` 0, `bill of lading` 0, `eBL` 0, `ETDA` 0, `letter of credit` 0,
`factoring` 0, `forfaiting` 0, `DCSA` 0, `supply chain finance` 0, `CSDR` 0,
`ICC DSI` 0. Declared **not** virgin instead of resold: `ISO 20022` 64 (the
payments-messaging plane is held — this pass does not touch it),
`settlement` 14, `corporate actions` 4. The two `trade finance` hits are a
use-case word inside the Hyperledger Fabric row of `verticals/solutions.md`
and a "not for single-institution builds" caveat in `compose/patterns.md`:
the phrase was present, the plane was not.

**The cluster.** Eight repos implement UCP 600 / letter-of-credit document
checking. Six are permissive and **all six were pushed in the last eight
weeks**; two pushed on the day of this pass. Every licence below is a
byte-read from `raw.githubusercontent`, not an API label.

| Agent / repo | Licence (bytes, sha256-12) | Stars | Pushed | Lang | What it does |
|---|---|---|---|---|---|
| [PerryLink/dsh-lc-doc-check](https://github.com/PerryLink/dsh-lc-doc-check) | Apache-2.0 (11,338 B `476c9e32fbd5`) | 3 | 2026-12-01 | TypeScript | Checks an LC document set against UCP 600: document types, copy counts, deadlines, discrepancy list. Chinese-language UI, aimed at export documentation clerks and bank international-business desks |
| [trafttt1-crypto/danzhitong](https://github.com/trafttt1-crypto/danzhitong) | MIT (1,061 B `2108bb0ba8a1`) | 4 | 2026-10-11 | Python | Encodes UCP 600 + ISBP as **60 executable rules** checked one by one against the document set. Flask + DeepSeek. The only repo here that treats the rulebook as data rather than as a prompt |
| [portable-genai/trade-finance-checker](https://github.com/portable-genai/trade-finance-checker) | Apache-2.0 (11,343 B `0000378f6d11`) | 0 | 2026-11-27 | Python | LC-versus-UCP-600 discrepancy detection across the whole document set |
| [hpratik2004/tradecheck-ai](https://github.com/hpratik2004/tradecheck-ai) | MIT (1,075 B `51ed650bc82d`) | 0 | 2026-11-26 | HTML | Checks shipment documents and **suggests** HS codes for a customs broker to review — the scope line is in the repo's own description |
| [jeonghoheo/lc-checker](https://github.com/jeonghoheo/lc-checker) | MIT (1,067 B `49de9aa202ea`) | 0 | 2026-11-13 | TypeScript | Extracts fields from an **MT700** LC and pre-checks them. The only one anchored on the SWIFT message rather than on the PDF |
| [Alpha-Park/genpark-…-discrepancy-curator-skill](https://github.com/Alpha-Park/genpark-agentic-commerce-cross-border-letter-of-credit-discrepancy-curator-skill) | **MIT** (642 B `9eaa00de058a`) — API label says `NOASSERTION` | 0 | 2026-10-20 | Python | UCP 600 documentary-LC compliance auditing packaged as an agent skill |

Unlicensed in the same cluster, so **not** deliverable:
[junesong685/lc-verifier](https://github.com/junesong685/lc-verifier)
(pushed 2026-12-01) and
[komalkashyaprana/UCP600Compliance](https://github.com/komalkashyaprana/UCP600Compliance)
(2026-06-29) — no licence file on 2 branches × 10 filename spellings.

### Three findings worth carrying forward

**1. `NOASSERTION` resolved to MIT again, and the 642-byte MIT is a new size.**
The GenPark skill's API label is `NOASSERTION`; the file is a complete MIT
grant at **642 B** — the shortest MIT this KB has byte-read. Running total of
what that one label has meant across recent passes: BSL-1.1, "all rights
reserved", vendor-proprietary, LGPL, and now MIT twice. The label is not a
prior, in either direction.

**2. The agent layer is permissive and the *standard* it implements is not.**
Six permissive implementations check a rulebook (UCP 600) that is ICC
copyright, against a data standard that is either unlicensed
([FIATA/eFBL](https://github.com/FIATA/eFBL), below) or paywalled
(ISO 5909:2026, CHF 204). The code can be shipped; the specification it
conforms to cannot be redistributed with it. For a client engagement that
means the conformance text is a **procurement line item**, not a dependency
you can vendor.

**3. The domain homonym, and this one is inside the same industry.**
`trade finance` as a GitHub query returns **algorithmic trading**:
QuantConnect/Lean (22,810★), machine-learning-for-trading (22,173★),
backtesting.py, vectorbt. Prior passes in this fleet caught metaphor
appropriation across industries (AI-agent observability borrowing "fleet" and
"tachograph"). This is narrower and harder: "trade" means *securities
trading* and *documentary trade* in the **same industry**, so an
industry-scoped filter does not help and `\b` word boundaries do not either.
Only the description read separates them.

## 2026-12-01 (pass 14)

### New this week — the agent tier on this plane is empty, and that is the finding

Plane this pass: **catastrophe and natural-peril loss modelling for insurance**
(exposure → hazard → vulnerability → loss → reinsurance/capital). Control-grepped
virgin before searching, on anchor names and not only topic words:
`oasislmf` 0, `openquake` 0, `climada` 0, `ktools` 0, `exceedance` 0, `OED` 0,
`nat cat` 0, `flood model` 0, `earthquake` 0, `treaty` 0, `retrocession` 0,
`cat bond` 0, `exposure data` 0, `Lloyd's` 0, `GFDRR` 0, `rdl-standard` 0.

Two neighbours were checked by anchor and **excluded the obvious plane**:
`os-climate` 97 / `physrisk` 44 means the climate-portfolio layer is held, and
`casact` 52 across twelve named repos means the **reserving** layer is held
(`chainladder-python`, `reinspy`, `tryangle`, `PCDM`, `FASLR` all already
tabled). Two fragment traps were caught and discarded rather than read as
coverage: `Solvency` 61 is almost entirely **in**solvency from pass 12, and
`ILS` 60 is *details*/*utils*/*fails*.

**There is no open-source catastrophe-modelling AI agent. Zero rows below,
stated rather than padded.** Queries run: `InsurAgent flood insurance`
(**zero results, not merely zero relevant**), `underwriting agent langgraph`,
`insurance underwriting multi-agent LLM`, `climate risk agent LLM`,
`cat modelling copilot`, plus a global web leg. Everything returned fell into
exactly three classes:

| Class of result | What it actually was | Why it is not a finding |
|---|---|---|
| Credit/loan underwriting agents | `SayamAlt/AI-Credit-Underwriting-Engine-using-FastMCP-LangGraph` (Apache-2.0, 6★), `leduykhuong-daniel/agentic-los` (Apache-2.0, 10★), `shadrach-tayo/underwriting-agent` (MIT, 1★) | Lending, not peril. That axis is **held in depth** by this KB (scorecardpy, optbinning, toad) and decides whether to lend, not what a windstorm costs |
| 0–2★ coursework | `manyavangimalla/Urth-Agent` (0 licence, 2★), `diegomerchanm/catastrophes-climatiques-rag` (MIT, 0★), `GowriSankarTatipathi/Aurora-BindOS` (MIT, 0★) | No calibration, no event set, no licence discipline. A RAG notebook over climate PDFs is not a cat model |
| arXiv papers with no released code | 2607.11999 (an eight-component "AI insurance stack" blueprint that *proposes* cat-modelling AI risk), 2609.37454 (LangGraph multi-agent commercial P&C underwriting, **synthetic scenarios** by the authors' own admission), 2602.00456 (underwriting-agent benchmark), 2511.02119 InsurAgent (LLM agent simulating an individual's flood-insurance purchase) | Proposals and benchmarks, not artefacts. Nothing to clone |

One result from the benchmark paper is worth carrying even though no code
shipped: among open models it reports **DeepSeek-V3.1 and Qwen3-Coder-480B as
competitive**, and that models **hallucinate domain-specific information even
when given tool and data access**. On a plane whose outputs enter a regulatory
rate filing, that last clause is the whole reason the agent tier should stay
empty for now.

### Why the tier is empty here, when it was merely ungrantable on the collections plane

Pass 12 (N79) found a decision tier that was *popular and unlicensed*. This is a
different emptiness: the **framework** tier is abundant, permissive and pushed
within days (see `repos/trending.md` this pass), while the agent tier does not
exist at all. The reason is that a cat model's output is a number that goes into
a **filed rate**, and the filing names the model and version. An agent that
cannot be named and versioned in a filing has nowhere to sit. The composable
surface on this plane is therefore the **pipeline**, not the conversation —
which is why pass 14's patterns (41–43) wire frameworks and schemas, and none
of them puts a language model on the critical path to a loss number.

## 2026-11-30 (pass 13)

### New this week — the retirement agent tier is three artefacts wide, and the most interesting one refuses to call a model

Plane this pass: **retirement income and decumulation** (accumulation adequacy →
decumulation → longevity risk → pension-system reform). Control-grepped virgin
before searching: `retirement` 0, `longevity` 0, `decumulation` 0, `AFORE` 0,
`AFP` 0, `glide path` 0, `target date` 0, `IORP` 0, `401k` 0, `TSP` 0,
`safe withdrawal` 0. The two non-zero neighbours were checked by **anchor name**,
not topic word, exactly as pass 12 instructed: `lifelib` 6, `actuarial` 57,
`mortality` 14 — so the **life-contingency layer is held** and only the
*system* layer was open.

**Three real agent-tier artefacts exist on this plane. Three rows below, and
that is the whole tier — no padding.**

| Agent | Repo | Licence (bytes) | ★ | Pushed | Region | What it actually is |
|---|---|---|---|---|---|---|
| policyengine-claude | https://github.com/PolicyEngine/policyengine-claude | **MIT** (1,068 B, `2e0cef308ff9`) | 31 | 2026-11-21 | Global | Claude integration over PolicyEngine's tax-benefit microsimulation. The **adapter is MIT; the rules engine it drives is AGPL-3.0** — see the licence-boundary note below. |
| projectionlab-mcp | https://github.com/Backroads4Me/projectionlab-mcp | **MIT** (1,066 B, `cdd5a9f6420d`) | 10 | 2026-11-29 | North America | MCP server to "read and safely edit your retirement plan from any MCP-compatible AI assistant". The plan it edits lives in **ProjectionLab, a proprietary SaaS**. The agent surface on retirement planning exists only as a wrapper around a closed product. |
| irs-taxpayer-mcp | https://github.com/dma9527/irs-taxpayer-mcp | **MIT** (1,063 B, `223d8b4ffa9a`) | 15 | 2026-11-24 | North America | 45 MCP tools + local CLI for deterministic US individual tax estimates, TY2024–TY2026. Its own README states it **"never calls a model"** and is **"not filing software"**. |

### The finding worth carrying forward: an MCP server that never calls a model

`irs-taxpayer-mcp` is the sharpest design artefact this plane returned. It
presents an **agent interface** (45 MCP tools) over a **deterministic, model-free
computation**, and says so in its own description. Two written refusals are
baked into its framing — it does not call a model, and it is not filing
software.

This is the first artefact in this KB where the *agent* layer and the
*decision* layer have been deliberately separated by the author, and it is the
shape to copy whenever an answer is arithmetically determined by statute.
A retirement benefit, a contribution cap, a Roth catch-up threshold and an RMD
are all **computed, not inferred** — so the model's job is to collect inputs and
explain output, never to produce the number. Pattern **P38** records this.

### Licence boundary: the rules engine is AGPL, the adapters are MIT

Measured across the two orgs that own this plane's rule logic, and it is a
clean split, not a scatter:

| Artefact | Role | Licence (byte-verified) |
|---|---|---|
| `PolicyEngine/policyengine-us` | US member-level benefit + tax rules | **AGPL-3.0** (34,519 B, `127c562a1168`) |
| `PolicyEngine/policyengine-uk` | UK rules | **AGPL-3.0** (API SPDX) |
| `PolicyEngine/policyengine-canada` | Canada rules | **AGPL-3.0** (API SPDX) |
| `PolicyEngine/policyengine-core` | rules engine core | **AGPL-3.0** (API SPDX) |
| `openfisca/openfisca-core` | rules engine core | **AGPL-3.0** (API SPDX) |
| `PolicyEngine/policyengine-claude` | agent adapter | **MIT** (1,068 B) |
| `PolicyEngine/policyengine-taxsim` | TAXSIM-format adapter | **MIT** (1,059 B, `3cce59481a9a`) |
| `PolicyEngine/microdf` | survey-weighted dataframe helper | **MIT** (1,066 B, `9a3fc6210848`) |

**Every artefact that encodes statutory member-level rules is AGPL-3.0. Every
adapter around it is MIT.** The boundary falls exactly at the rules engine —
which is the valuable part. Consequence for Globant stated plainly in
`intel/market.md`: on this plane you may wrap, you may not embed.

### Measured absences in the agent tier — written down so nobody re-runs them

- **No licensed retirement- or pension-specific agent exists** beyond the three
  rows above. `retirement agent LLM` returned `pravinva/superannuation-agent-multi-country`
  (1★, Python, 2026-01-17) with **no licence file of any name** — the N79 shape
  again, on a second plane.
- `financial advisor agent` is **contaminated by generic stock-pickers**: top hit
  `iiinkston/Multi-agent_financial_advisor` 83★ **unlicensed**, then
  `dx-corp/orbit-agent` MIT 34★ and `DiLiuNEUexpresscompany/LLM-Based-Multi-Agent-Stock-Analysis-and-Investment-Advisor`
  MIT 26★ — both **investment selection, not retirement income**. Accumulation
  advice is not decumulation advice and the queries do not separate them.
- The four **mandated global legs** returned **zero new unheld agents** for the
  thirteenth consecutive pass (FinRobot / FinGPT / OpenBB / Kronos /
  Vibe-Trading / LangAlpha / awesome-finance-agents all already held).
  **P210 holds 53-for-53.** The only two genuinely unheld names the global legs
  surfaced at all were `virattt/ai-financial-agent` and
  `zhangzf1119/financial-intelligence-system`, both **investment research**, both
  off this plane.

## 2026-11-29 (pass 12)

### New this week — the post-default agent tier, and it is the first tier this KB has found that is popular and ungrantable

The AI-collections decision tier exists, is actively developed through 2026, and
**not one artefact in it carries a licence.** Probed for `LICENSE`, `LICENSE.md`,
`LICENSE.txt`, `COPYING`, `LICENCE` and `license`:

| Asset | Licence | Stars | Last commit | Region |
|---|---|---|---|---|
| [`LogicMason5/AI-Native-Collections-Platform`](https://github.com/LogicMason5/AI-Native-Collections-Platform) | **none** | 23 | 2026-05-19 | Unplaced |
| [`code-1705/ResolveAI`](https://github.com/code-1705/ResolveAI) | **none** | 6 | 2026-08-31 | Unplaced |
| [`SukhendraRompally/lending-recovery-agent`](https://github.com/SukhendraRompally/lending-recovery-agent) | **none** | 3 | 2026-06-01 | Unplaced |

Every prior empty tier in this log was empty of *interest* — 0★ repos nobody
used. This one is empty of *permission* while being used. **A star ranking puts
the ungrantable artefact first, so run the licence probe before the star
filter.**

### What is grantable instead — register clients and a regulator's own estate

Seven MIT and four CC0-1.0 assets, all licences read by bytes from
`raw.githubusercontent.com`, all URLs resolved by `ls-remote` after writing:

| Asset | Licence | Stars | Last commit | Region |
|---|---|---|---|---|
| [`cfpb/hmda-platform`](https://github.com/cfpb/hmda-platform) | **CC0-1.0** | 107 | 2026-11-25 | North America |
| [`cfpb/proxy-methodology`](https://github.com/cfpb/proxy-methodology) | **CC0-1.0** | 75 | 2024-04-11 | North America |
| [`cfpb/amortize`](https://github.com/cfpb/amortize) | **CC0-1.0** | 59 | 2025-11-12 | North America |
| [`cfpb/debt-collection-files`](https://github.com/cfpb/debt-collection-files) | **CC0-1.0** | 16 | 2021-11-22 | North America |
| [`NDelventhal/InsolvencyAnnouncementsGer`](https://github.com/NDelventhal/InsolvencyAnnouncementsGer) | MIT | 9 | 2022-01-16 | EMEA |
| [`Nolpak14/getregdata`](https://github.com/Nolpak14/getregdata) | MIT | 8 | 2026-11-27 | EMEA |
| [`AsisTeam/isir`](https://github.com/AsisTeam/isir) | MIT | 4 | 2021-12-07 | EMEA |
| [`joenobody25/bankruptcy-discharge-screener`](https://github.com/joenobody25/bankruptcy-discharge-screener) | MIT | 1 | 2026-03-08 | North America |
| [`openbankruptcyproject/1328f-org`](https://github.com/openbankruptcyproject/1328f-org) | MIT | 1 | 2026-09-25 | North America |
| [`datadmon/uk-insolvency-monitor`](https://github.com/datadmon/uk-insolvency-monitor) | MIT | 0 | 2026-11-10 | EMEA |
| [`baverstockj/IRR_Demo`](https://github.com/baverstockj/IRR_Demo) | MIT | 0 | 2025-09-02 | EMEA |

### The pattern in the week's movement — the agent shape is a register wrapper again, but the register is national

Trend 23 in `intel/trends.md` recorded that "the new agent shape is a wrapper
around a register, not a worker." This plane confirms it and adds the limiting
term: **the register here is *national*, so the wrapper cannot accumulate.**
Five EMEA clients, five different jurisdictions, top star count **9**. Compare
the automotive VIN tier — one global register, top artefact **332★**. Same
openness, opposite supply (N78).

### A regulator published 321 repositories and this KB had it at zero for eleven passes

`org:cfpb`, CC0-1.0 throughout. Eleven passes of financial research enumerated
foundations and standards bodies and never a **supervisor** (N83). **CC0 is more
permissive than MIT — it waives attribution — and is silently excluded by an
`MIT OR Apache OR BSD` filter.**

### Two cautions recorded this week

- **An MIT SEO farm at org scale.** `org:openbankruptcyproject` is **240
  repositories**, mostly MIT, many pushed in one batch on 2026-09-25 — and
  roughly 18 of 20 inspected are consumer content sites, `HTML` in GitHub's
  language field. **Two** contain software. An org's repo count is not an
  ecosystem size (N80).
- **A duplicate caught by licence digest.** `joenobody25/bankruptcy-discharge-screener`
  and `openbankruptcyproject/bankruptcy-discharge-screener` serve `LICENSE` at
  byte-identical **1,056 B / `1126322e2cc8`** — one project, the Python tool and
  its site, which would have been tabled as two findings (N81).


## 2026-11-29 (pass 11)

### New this week — the open-finance agent tier, first appearance in this log

Seven MIT agentic assets, all byte-verified, all added to `agents/top.md` this
pass. The tier is young and small: largest is 336★, four of the seven are under
60★, and the newest is three weeks old.

| Asset | Licence | Stars | Last commit | Region |
|---|---|---|---|---|
| [`noskillish/bankmcp`](https://github.com/noskillish/bankmcp) | MIT | 336 | 2026-10-22 | EMEA |
| [`codespar/mcp-dev-latam`](https://github.com/codespar/mcp-dev-latam) | MIT | 278 | 2026-09-27 | LATAM |
| [`tomfunk/fungible`](https://github.com/tomfunk/fungible) | MIT | 114 | 2026-11-20 | North America |
| [`elcukro/bank-mcp`](https://github.com/elcukro/bank-mcp) | MIT | 55 | 2026-02-23 | EMEA |
| [`plaid/ai-coding-toolkit`](https://github.com/plaid/ai-coding-toolkit) | MIT | 35 | 2026-10-15 | North America |
| [`cver-me/EU-Open-Banking-MCP`](https://github.com/cver-me/EU-Open-Banking-MCP) | MIT | 3 | 2026-11-20 | EMEA |
| [`Borelli-7/berlin-group-spec-mcp-g`](https://github.com/Borelli-7/berlin-group-spec-mcp-g) | MIT | 0 | 2026-11-07 | EMEA |

### The pattern in the week's movement, and it is a boundary not a trend

Three of the seven are independently authored personal-banking MCP servers, and
all three route through the **same commercial regulated aggregator** (Enable
Banking; `cver-me` also offers TrueLayer for the UK). The permissive layer stops
where a regulatory authorisation starts: PSD2 account access needs an authorised
TPP and a licence to operate cannot be forked. Expect new entrants in this tier
to keep landing on the same boundary — that is the thing to watch, and it will
not move until a regulator changes it.

### A vendor published an MIT agent toolkit, and the scope is narrower than the headline

`plaid/ai-coding-toolkit` (2026-10-15) is Plaid's own MIT repository: local MCP
tools for mock-data generation and documentation search, plus product guides.
It accelerates building **against** Plaid; it does not reduce the dependency on
Plaid. First instance in this KB of a dominant financial-data aggregator
shipping agent tooling permissively, and worth watching as a template other
aggregators may copy.

### Not recommended, recorded to save the next pass the search

- [`craigdsouza/account-aggregator-india-mcp`](https://github.com/craigdsouza/account-aggregator-india-mcp)
  — the only India Account Aggregator MCP server found. **No licence file at
  root**, byte-verified. 0★.
- [`apelabs-dev/hermes-finance`](https://github.com/apelabs-dev/hermes-finance)
  — AGPL-3.0, 102★, active 2026-11. Copyleft, outside the permissive set.
- [`Borelli-7/berlin-group-spec-mcp-g`](https://github.com/Borelli-7/berlin-group-spec-mcp-g)
  is in the table above **with a warning**: its README states the shipped corpus
  is *entirely synthetic* and marked `authority: test`. The engine is real, the
  content is not.

### Counter-measurement worth keeping

FINOS/LF's 2026 survey reports **64%** of respondents at organisations already
running agentic AI in production. This KB measures the permissive agentic layer
on open-finance rails at **seven MIT repositories, largest 336★**. Agentic AI is
in production in financial services; agentic AI on open-finance rails is not.

## 2026-11-28 (pass 10)

### New this week — the sustainable-finance plane, first time in this log

Opened **sustainable finance, climate risk and ESG regulatory reporting**.
Seventeen control terms (`climate`, `carbon`, `ESRS`, `ISSB`, `TCFD`, `PCAF`,
`financed emissions`, `Arelle`, `OS-Climate`, `physrisk`, `green bond`,
`scope 3`, `double materiality`, `EFRAG`, `greenhouse`, `taxonomy alignment`,
`sustainable finance`) returned **zero** across the nine live files.

### Agent rows added — seven, median 1 star

| Agent | Repo | Licence | ★ | Pushed | Note |
|---|---|---|---|---|---|
| OSC transformer-based extractor | https://github.com/os-climate/osc-transformer-based-extractor | Apache-2.0 | 1 | 2026-11-23 | Transformer extraction of ESG datapoints from report text |
| OSC transformer presteps | https://github.com/os-climate/osc-transformer-presteps | Apache-2.0 | 1 | 2026-11-23 | PDF → JSON preprocessing feeding the extractor |
| OSC rule-based extractor | https://github.com/os-climate/osc-rule-based-extractor | Apache-2.0 | 0 | 2026-11-23 | Deterministic KPI extraction, to run before any model |
| ESRS XBRL parser | https://github.com/aimabel-ai/esrs-xbrl-parser | ISC | 12 | 2024-12-17 | Only permissive ESRS-specific parser located; dormant ~24 months |
| ESG compliance agent skills | https://github.com/vaquarkhan/esg-compliance-agent-skills | MIT | 2 | 2026-09-05 | Sustainability-reporting pipeline as a skill set |
| AgentSustain | https://github.com/jeremylongworth-source/AgentSustain | MIT | 1 | 2026-10-09 | Sustainability skillsets for agents |
| ESG intelligence assistant | https://github.com/bunyamin-polat/esg-intelligence-assistant | MIT | 0 | 2026-11-28 | Source-grounded extraction/Q&A over ESG reports; created today |

The platform under them is 262★ (`Arelle`) and 72★ (`physrisk`). A two-orders-
of-magnitude gap between platform and agent is the same configuration the
automotive data-space plane measured, and it points the same way: **adopt the
platform, build the agent.**

### The headline, and it is a regulatory one — the duty moved from the issuer to the bank

Three of four regions cut corporate sustainability-reporting duties in 2026
**while simultaneously hardening the prudential duty on banks**:

| Region | Issuer duty | Bank / prudential duty |
|---|---|---|
| EMEA | **Retreat** — Omnibus I, Directive (EU) 2026/470 | **Harden** — EBA/GL/2025/01 from 11-Jan-2026 |
| LATAM | **Retreat** — CVM Res. 244, 29-May-2026 | **Harden** — Resolução BCB 586, 4-Sep-2026, ISSB-aligned |
| APAC | **Harden** — AASB S2, SSBJ | **Harden** — MAS transition guidelines, Mar-2026 |
| NA | **Retreat** — SEC rescission proposed | **Retreat** — 90 FR 51756, 18-Nov-2025 |

**This creates the commercial opening, and it is a scissors.** EBA Pillar 3
templates require counterparty Scope 1/2/3 and financed-emissions intensity by
sector — at the same moment Omnibus removed the reporting duty from ~80–90% of
those very counterparties. The bank must now **estimate what it is no longer
entitled to be given.** That is an extraction-and-proxy problem, which is
exactly the agent layer above, and exactly why the surviving half of
OS-Climate is the extraction and physical-risk half.

### Not recommended, recorded to save the next pass the search

- `databricks-industry-solutions/csrd_assistant` (16★) — **proprietary.** Databricks-platform-locked, no derivative works, confidential, auto-terminating with mandatory deletion. The most-starred CSRD artefact and it is unbillable.
- `callmepartario/og-csrd` (31★) — most-starred CSRD-*named* repo, **no licence file**.
- `EasyESEF-Max/iXBRL-for-ESRS` (7★) — no licence file.
- `Open-Earth-Foundation/CityCatalyst` (AGPL-3.0, 45★) — maintained, but copyleft.
- `os-climate/ITR` (15★) — **archived 2026-07-10**, along with 63 siblings.

### Defect of this log's own probe — the freshest signal was a tombstone

Twenty-odd `os-climate` repos share `pushed_at = 2026-07-10`. That commit is
`Mark repository as archived in README`. **A `pushed_at` ranking puts an
archived repo above a quietly-maintained one.** From this pass on, query
`archived:false` as a qualifier; it is one call and it outranks every
freshness heuristic in this KB.

## 2026-11-25 (pass 9)

**Theme of the week: the most mature permissive asset in financial services is
a library of pricing models, and this KB had never listed it. The commercial
rule it has published for four passes — "adopt the parser, build the decision"
— is wrong as stated, and this is the correction.**

### New this week — the valuation plane, first time in this log

`lballabio/QuantLib` (**BSD-3-Clause, 7,804★, pushed 2026-11-25** — the day of
this pass, latest tag `v1.44`) is the de facto standard open-source
quantitative finance library. Around it: `OpenSourceRisk/Engine` (ORE, Modified
BSD, 831★, XVA and exposure analytics built on QuantLib, 21 release tags) and
`OpenGamma/Strata` (Apache-2.0, `v2.9.4`, Java, **independent of QuantLib**).

**Why it is the most important row added in nine passes.** A pricing model is
not a file format. It is a judgment — a stochastic process, a calibration
choice, a discounting convention, all three contested between desks. This KB's
law said permissive supply clusters on formats and is absent from decisions,
and the commercial instruction that followed was *adopt the parser, build the
decision*. QuantLib is a decision layer with 7,804★, a BSD grant and a commit
from this morning. **The law was measuring the wrong property.**

The property that actually predicts supply is a **publishable oracle**:
something that decides correctness outside any one institution, on a fixture
small enough to ship in the repository. A file format has one (the bytes
conform or they do not). **So does a pricing model** — closed-form solutions
for the simple cases plus a regression suite that prices one instrument. Both
get libraries. See `intel/trends.md` Trend 30.

### The counter-case, measured in the same pass, which is what makes it falsifiable

Regulatory capital has a **published formula** (BCBS 279, CRR2, FRTB), is
multi-party, and is parsed rather than queried — it satisfies every clause this
KB had. Supply:

| Plane | Best permissive asset | ★ | Note |
|---|---|---|---|
| ISDA SIMM | `meenmo/ISDA_SIMM` MIT | 32 | v2.3–2.6 |
| SA-CCR | `henrik-lauritsen-ch/SACCR-BCBS279` MIT | 2 | plus `danielep71/K-SACCR` MPL-2.0, 1★ |
| SA-CCR (R) | `sa-ccr/SACCR` **GPL-3.0** | 7 | copyleft |
| FRTB | `frtb-net/FRTB` **AGPL-3.0** | 13 | **the only FRTB calculator found** |
| ISDA's own SIMM reference | `Sleto/OpenSIMM` Apache-2.0 | 0 | **untouched since 2015-03-08** |

**The formula is publishable; the fixture is not.** You cannot check an FRTB
charge against a closed form — only against *this bank's trading book under
this regulator's national discretions*, and that cannot ship in a repository.
**That is the second half of the clause, and it is what divides QuantLib
(7,804★) from FRTB (13★, AGPL) despite both being pure judgment on published
mathematics.**

### The other judgment plane that is not empty — and it is APAC's

Credit scorecards: `scorecardpy` (MIT, 814★), `optbinning` (Apache-2.0, 538★),
`toad` (MIT, 529★), `scorecardpipeline` (MIT, 266★),
`eddyzzl/marvis-risk-agent` (MIT, **397★**, pushed 2026-11-10, a credit-risk
agent for model development and validation). Monotonic binning, information
value and weight-of-evidence are **checkable on a public dataset** — a
publishable oracle, so the judgment became shareable.

**Three of the four libraries are APAC-authored** (`scorecardpy`'s description
is `评分卡`; `toad` is the ESC Team's). First plane in this KB where the
*judgment* layer has a regional centre of gravity, and it is neither North
America nor Europe.

### Agent rows added

`anthropics/financial-services` (Apache-2.0, **41,511★**, 2026-11-12),
`AI4Finance-Foundation/FinRobot` (Apache-2.0, 8,478★),
`ginlix-ai/LangAlpha` (Apache-2.0, 2,346★, pushed today),
`TauricResearch/Trading-R1` (Apache-2.0, 781★, pushed today, sibling of
TradingAgents already in the top set).

**Flagged copyleft at scale:** `Fincept-Corporation/FinceptTerminal` —
**AGPL-3.0**, **34,209★**, pushed 2026-11-19. Thirty-four thousand stars on a
network-copyleft analytics terminal. Do not link it into a client platform.

**Index tier gains a licence:** `aowang-ai/awesome-finance-agents` is
**CC0-1.0** (111★), where `moov-io/awesome-fintech` and
`wilsonfreitas/awesome-quant` (30,903★) have **no licence file at all**. An
index is not a dependency either way, but CC0 means the *list itself* can be
ingested into a KB like this one, and the other two cannot.

### Two defects in this log's own licence probe, both reproducible

**A copyright roster breaks the line count.** Pass 5 replaced the byte-band
rule with a line-count rule. QuantLib's `LICENSE.TXT` is **239 lines** against
a BSD-3 band of ≈28 — **8.5× out** — because 180 of those lines are
contributor copyright attributions before the grant. GitHub says
`NOASSERTION`. A count-driven gate would have rejected a 7,804★ BSD-3 library.

**A body grep for `GNU AFFERO` matches GPL-3.0.** `FinancePy-Org/FinancePy`
(3,239★): **GPL-3.0**, 673 lines, and the body names Affero three times because
**§13 is titled "Use with the GNU Affero General Public License"**. Line counts
cannot separate them either — GPL-3 ≈ 673, AGPL-3 ≈ 660, **13 lines apart**.
Only the **first non-blank line** discriminates, confirmed against
FinceptTerminal's genuine `GNU AFFERO GENERAL PUBLIC LICENSE` title.

**This is the expensive confusion**: GPL-3.0 versus AGPL-3.0 decides whether a
hosted deployment triggers source disclosure. Corrected probe in
`compose/patterns.md`, Pattern 24 addendum 2.

### Not recommended, recorded to save the next pass the search

- **MISMO (US mortgage) — a real absence, and this log must stop reaching for
  the zero-trap.** 363 results, nearly all collisions (`mismo` is Spanish for
  "same"). The only mortgage-relevant repos are `matmill5/MISMO` (**AGPL-3.0**,
  5★) and a tool dead since **2021**. This KB has overturned three apparent
  gaps by changing vocabulary; **this one survived the correction.** A measured
  absence is a finding.
- **`ultibi` does not exist.** Three slugs, 0 refs each; only two unlicensed
  doc repos dead since 2023. Caught because the slug came from recall, not from
  a search result.
- **`mit-dci/opencbdc-tx`** — MIT, 931★, co-copyright *MIT DCI and the Federal
  Reserve*, and **no push in 20 months**. Reference architecture, not a
  dependency.
- **`corep` / `finrep` as queries**: unusable. `corep` returns `nodejs/corepack`
  (3,856★). The EBA plane was found under **`eba taxonomy`**:
  `Meaningful-Data/xbridge`, Apache-2.0, pushed **16:34 UTC today**.

## 2026-11-25 (pass 8)

**Theme of the week: the Bank for International Settlements shipped an agentic
AI framework under Apache-2.0, and official statistics grew an MCP layer in
ninety days.**

### New this week — the statistical data plane, first time in this log

`bis-med-it/marco-BIS` (Apache-2.0, 89★, pushed 2026-11-12) is **MaRCo@BIS, the
MAcroeconometric Research Companion**, released by the BIS as a public good
alongside BIS Working Paper no 1395 (Lombardi, Park and Perez-Cruz, 2026). It
is a skill framework that drives a coding agent through a 7-stage
macroeconometric workflow with human confirmation at every decision, where
each choice states its source and the agent is instructed to flag named
anomalies — price puzzle, explosive root, weak instrument — before they reach
the results. Three parts: skills as plain Markdown, a reference Python library
with **more than 1,000 tests**, and a dictionary of canonical paper
specifications with worked replications verifiable by
`pytest tests/test_replications_smoke.py --runslow`.

**Why it is the most useful thing in this log:** for seven passes this KB has
argued that the deterministic layer belongs outside the model and that every
figure must cite its source. That argument now has a reference implementation
published by the central banks' own bank, permissively licensed, with a
regression suite. It is a citation, not an opinion.

### The MCP layer on official statistics — nine servers, mostly under a month old

| Server | Licence | ★ | Pushed | Region |
|---|---|---|---|---|
| https://github.com/lzinga/us-gov-open-data-mcp | MIT | 113 | 2026-11-02 | North America |
| https://github.com/ondata/istat_mcp_server | MIT | 24 | 2026-11-22 | EMEA |
| https://github.com/orhoncan/tuik-mcp | **no licence file** | 16 | 2026-09-20 | EMEA |
| https://github.com/Aryan-Jhaveri/mcp-statcan | MIT | 8 | 2026-11-06 | North America |
| https://github.com/cyanheads/oecd-mcp-server | Apache-2.0 | 5 | 2026-11-16 | Global |
| https://github.com/cyanheads/imf-mcp-server | Apache-2.0 | 4 | 2026-11-13 | Global |
| https://github.com/scka-de/ecb-mcp | MIT | 4 | 2026-03-31 | EMEA |
| https://github.com/felipegambettadesouza6-jpg/open-economics | MIT | 2 | 2026-09-12 | LATAM |
| https://github.com/hanlulong/openecon-data | **AGPL-3.0** | 95 | 2026-11-21 | Global |

Star counts are low — eight of the nine are under 120 — and this KB's standing
rule applies: **on an institutional plane, stars measure audience, not
maturity.** A server wrapping one publisher's SDMX endpoint is a small, bounded
artefact; it does not need a thousand stars to be correct.

**The licence split is the part to act on.** Seven of the eight
single-institution servers are MIT or Apache-2.0; the multi-source aggregators
(`Equibles` 248★, `openecon-data` 95★) are AGPL-3.0, because aggregating across
publishers *is* their product. `fred-mcp-server` (135★, AGPL-3.0) is a
single-source exception, so this is a tendency with a named counterexample, not
a law. Compose the permissive per-publisher servers; do not link an AGPL
aggregator into a client codebase.

### Counter-trend, and it is a five-figure one

`ValueCell-ai/valuecell` (Apache-2.0, **11,068★**) is a community multi-agent
platform for financial applications whose last push was **2026-03-09** — more
than eight months stale. Not archived, not deprecated, simply stopped, while
carrying more stars than every repo in the table above combined. §9 of
`intel/trends.md` holds: in this industry, star count and liveness are close to
uncorrelated, which is why every row in this log carries a push date.

### Not recommended, recorded to save the next pass the search

`figi` (403 results) produced no permissive library with traction: the best is
`svyatov/sec_id` (MIT, **8★**), then `philaris/figir` (4★) and a GPL-3.0 R
wrapper last touched in **2016**. FIGI is an open standard with a free
OpenFIGI API, and **where the authority runs a free public API the lookup is a
network call rather than a parse, so no library accretes.** Build the
identifier resolver against the API; do not wait for a library.

---

## 2026-11-25 (pass 7)

**Theme of the week: the actuarial profession has been shipping code all along,
under a licence nobody in this KB had priced, and the insurance interchange
standard that should have produced libraries produced none because reading it
costs money.**

### New this week — the actuarial plane, first time in this log

| Asset | Repo | Licence (read) | Stars | Push | Why it is here |
|---|---|---|---|---|---|
| chainladder-python | https://github.com/casact/chainladder-python | **MPL-2.0** (373 L) | 292 | 2026-11-23 | Flagship of the **Casualty Actuarial Society**. Pushed two days ago. Zero prior mentions in this KB |
| JuliaActuary (3 repos) | https://github.com/JuliaActuary/ActuaryUtilities.jl · https://github.com/JuliaActuary/FinanceModels.jl · https://github.com/JuliaActuary/FinanceCore.jl | **MIT** | 44 / 44 / 3 | **2026-11-25** | Three pushes dated the day of this pass. An actively developed MIT actuarial stack |
| lifelib | https://github.com/lifelib-dev/lifelib | **MIT** (20 L) | 229 | 2026-11-23 | Life actuarial models. Org pushed on 23rd, 24th **and 25th** |
| agentic claims adjudication | https://github.com/anandapurva55/agentic-claims-adjudication-aws | **MIT** (20 L) | 23 | 2026-11-23 | Multi-agent motor-claims adjudication, full stack |
| turkactuary-mcp | https://github.com/afsharid/turkactuary-mcp | **Apache-2.0** (201 L) | 3 | 2026-11-20 | Türkiye insurance regulation + actuarial calc over MCP. Continues pass 6's "register wrapped in MCP" shape into a new sector and a new country |
| ai-insurance-ops | https://github.com/adamblansett/ai-insurance-ops | **MIT** (20 L) | 0 | 2026-11-24 | Self-hosted AI insurance ops (policy intake, claims triage, coverage verification). **0 stars, published yesterday** — logged as a dated sighting, not a recommendation |
| awesome-finance-agents | https://github.com/aowang-ai/awesome-finance-agents | **CC0-1.0** (120 L, 7,047 B) | 111 | 2026-11-24 | Bilingual curated index of open-source finance agents; reported at **#1 on Trendshift in mid-November 2026**. CC0 on a *list* — an **index, not a dependency**, exactly as this KB classed `moov-io/awesome-fintech` |

### What did NOT appear, measured and written down

- **ACORD**: 37 results, best relevant hit 8 stars and unlicensed, last push
  2017. `AL3 insurance` → **0 results**. Cause established from ACORD's own
  terms: membership/programme-gated access. See the third clause in
  `agents/top.md`.
- **Solvency II**: `Solvency II SCR` → 21 results; best 10 stars, no licence,
  last push **2018**. The top hits for bare `solvency` are crypto
  *proof-of-solvency* repos — a vocabulary collision, not a finding.
- **IFRS 17**: 124 results; best `Systemorph/IFRS17CalculationEngine` at 35
  stars, last push 2024-04, **and no readable licence file on any branch**.
  `lifelib-dev/IFRS17CalculationEnginePython` is **archived**.
- **Takaful** (Islamic insurance): 355 results, best relevant **4 stars**. An
  informed gap, not an opportunity — see the monopoly-format reasoning this KB
  applied to SPED and CFDI.

### Correction to this log's method, found this week

A licence probe that reads **body markers in precedence order** reported nine
`casact` repositories as AGPL-3.0. Every one is **MPL-2.0**: MPL §1.12 defines
"Secondary License" by naming the GNU GPL, LGPL *and* AGPL, so a later marker
overwrites the earlier correct one. Pass 6 had already published this
correction; this pass reproduced the failure by ignoring it. **Read the title
line. Use body markers only to confirm.**

Second correction, new: **a `NOASSERTION` badge can mean the licence file's
first line is the project name.** `MortalityTables.jl` and
`LifeContingencies.jl` are plain MIT under a two-line project header. 81 stars
of permissive code would have been discarded.

## 2026-11-25 (pass 6)

**Theme of the week: the register arrives wrapped in MCP, and the licence on
the wrapper is not the licence on the register.**

### New this week — four MCP servers over a source of truth, all published in the last 3 weeks

The shape changed. Earlier passes of this KB found agents that *performed*
financial work (dispute triage, three-way match, reconciliation). This week's
new arrivals mostly wrap a **register, rulebook or calculation** so an agent
can query it and cite the answer.

| Asset | Repo | Licence | Stars | Pushed | What it wraps |
|---|---|---|---|---|---|
| FINOS AI Governance Framework MCP | https://github.com/finos/aigf-mcp-server | Apache-2.0 | 10 | 2026-11-09 | The FINOS AI governance framework — risks and mitigations become tool calls instead of a PDF |
| GLEIF LEI MCP server | https://github.com/olgasafonova/gleif-mcp-server | MIT | 8 | 2026-11-20 | The GLEIF legal-entity register — counterparty identity as a tool call |
| risk-calculation-mcp | https://github.com/mselcukozturk/risk-calculation-mcp | MIT | 0 | 2026-11-23 | IRB and standardised risk weights, RWA, capital ratios |
| motiva | https://github.com/apognu/motiva | MIT | 16 | 2026-11-23 | The OpenSanctions matching/scoring API, reimplemented |

Why it matters more than the star counts suggest: an agent that *computes* a
risk weight is a model the client must validate; an agent that *asks a register
and cites the answer* is an integration. The second is reviewable, and in this
industry reviewable is the constraint that binds.

### Also new this week

| Asset | Repo | Licence | Stars | Pushed | Note |
|---|---|---|---|---|---|
| sieve-aml | https://github.com/AbgarSim/sieve-aml | MIT | 16 | 2026-11-16 | Screening across 35+ official lists, nightly DB refresh + dashboard |
| CDM Object Builder | https://github.com/finos/cdm-object-builder | Apache-2.0 | 13 | 2026-11-23 | Build/validate ISDA CDM trade objects — the executable side of the CDM |
| K-CVA | https://github.com/danielep71/K-CVA | **MPL-2.0** | 1 | 2026-11-24 | EU CRR3 CVA-risk regulatory capital. Weak copyleft — design reference only |

### Correction to this log's own method, found this week

`danielep71/K-CVA` was initially recorded as **AGPL** by this KB's licence
probe. It is **MPL-2.0**. MPL-2.0's Exhibit B names the GNU GPL, LGPL and AGPL
as secondary-licence options, so a body-wide grep for `GNU AFFERO` matches a
weak-copyleft licence and mislabels it as strong. The probe now reads the
licence name from the **first non-blank line**. Full corrected line table in
`agents/top.md`.

This is the second consecutive pass in which this KB's own licence gate was
found defective against a real repository, and both defects biased the same
direction: **a genuinely usable asset gets downgraded.** That is the expensive
failure, not the harmless one.

### Measured this week, and it closes a question three passes old

Searching for agents in capital-markets regulatory reporting returns almost
nothing — `MiFIR transaction reporting` = 2 results, `EMIR trade reporting` = 6
with a 1-star best, `CAT reporter FINRA` = **0**. Previous passes would have
logged that as "the stream dried up". It is not. These formats are specified to
the field; what they lack is a **second reader**. One-way submissions to a
single regulator that does not republish the data produce no open source, ever.
Full statement of the rule and its falsifiable prediction in `agents/top.md`.

So the correct read of a quiet week in this plane is not drought. It is that
the plane was never going to be populated, and the engagement sits beside the
submission rather than inside it.
## 2026-11-22 (pass 5)

Pass theme: **the plane where money is disputed, reported and booked.** Pass 3
added agents that move money; pass 4 added agents that read the rail file.
Neither touched what happens afterwards. A term census over all eight files
before this pass returned **twelve zeroes**: `chargeback`, `general ledger`,
`accounts payable`, `accounts receivable`, `three-way`, `dunning`,
`loan servicing`, `mortgage`, `interchange`, `card issuing`, `CECL`,
`cash forecast`.

### New agent rows — five, all byte-verified, and the star counts are the finding

| Agent | Licence | Stars | What it does |
|---|---|---|---|
| `opensyndicate/dispute-agent` | MIT (1,076 B) | 1 | Chargeback triage by reason code, representment evidence assembly |
| `dleonard-data/reg-e-timing` | MIT (1,071 B) | 1 | Regulation E §1005.11 dispute clocks as institution-configurable testable code |
| `zovo-one/mcp-three-way-match` | MIT (1,071 B) | 0 | MCP server for invoice / PO / goods-receipt matching |
| `sebastienrousseau/reconcile-mcp` | Apache-2.0 | 1 | MCP server reconciling `camt.053` against expected `pain.001` |
| `ajtgjmdjp/edinet-mcp` | Apache-2.0 | 20 | Japan EDINET XBRL parser **and MCP server** |

**Four of five are under two stars.** Recorded as design references and
prototyping seeds, not dependencies — the `virattt/dexter` rule, applied for
maturity rather than licence.

### The finding: supply follows the file format, not the decision

Twenty-one searches, split by whether the work has a byte-level spec. Where
one exists the top repo is mature and permissive (`ledger/ledger` 6,078★
BSD-3, `moov-io/iso8583` 539★ Apache-2.0, `josemmo/einvoicing` 180★ MIT,
`moov-io/metro2` 130★ Apache-2.0). Where the work is a judgement, nothing
clears a hobby project (three-way match 1★, dunning 1★, chargeback
representment 1★, cash forecasting 7★, `chart of accounts agent LLM posting`
**0 results**, and the top IFRS 9 repo has 135★ and **no licence file**).

Result count predicts nothing: `Metro 2 credit reporting` returns 10 results
and a 130-star library; `cash flow forecasting treasury` returns 47 and
nothing usable. Full tables in `agents/top.md`; stated as trend #19.

**Consequence for every engagement in this KB: adopt the parser, build the
decision.**

### Counter-check against this KB's own "the flow has dried up" trend

`moov-io/ach-test-harness` (17★) and `moov-io/bai2` (27★) are deeply
back-office, barely starred and both production-grade — because both have
specs. So low star counts in this plane do not mean immaturity, and the
drought this KB has reported three passes running is again partly a
**vocabulary artefact**: querying `financial agent` never reaches a library
named after a FinCEN form.

### Measured a third time: the zero-result trap

`BSA SAR suspicious activity report filing` → **0 results**. `moov-io/fincen`
builds exactly those forms, has 36 stars and was pushed two days ago. Same
shape as the legal KB's P31 (`LEDES legal billing` = 6 results and excludes
the only usable asset). **A single-digit `total_count` is a symptom of a bad
query far more often than evidence of an empty category.** Re-run as
`{standard-or-agency-name} + {artefact noun}` before writing "measured gap".

## 2026-11-22 (pass 4)

Pass theme: **the plane where the money moves had no agents in this KB at all.**
Pass 3 (eleven hours earlier) added agentic *payment protocols* — agents that
move money. This pass adds the layer underneath: agents that **read the file the
bank sends and close the books against it**.

### The survey finding that reframes the whole catalogue

The Cambridge CCAF *2026 Global AI in Financial Services Report* (628
institutions, vendors and regulators across 151 jurisdictions):

| Finding | Figure |
|---|---|
| Firms adopting AI at some level | 81% |
| Reporting advanced adoption | 40% |
| Fintechs vs incumbents, advanced adoption | 47% vs 30% |
| **Top-five AI use cases that are back-office functions** | **4 of 5** |
| Top perceived risk: data privacy and protection | 73% |
| Large institutions finding AI value hard to measure | 76% |

**Four of the top five use cases are back-office, and before this pass the
agents catalogue had zero back-office reconciliation rows.** The KB has been
indexing where AI is *interesting* while the industry spends where AI is
*boring*. Deloitte's March 2026 figure for at least moderate agentic adoption in
financial services is 21%, slightly **below** the cross-industry average — so
the gap is not that finance is ahead on agents, it is that finance is spending
on operations.

### New rows — the back-office and message tier

Seven agents added to `agents/top.md`, every licence read byte-for-byte. The
highest-leverage one is the least impressive on paper:
`sebastienrousseau/bankstatementparser-mcp` (Apache-2.0, **3 stars**) exposes
BAI2, MT940, camt.053 and OFX parsing as an **MCP server**. Three stars, and it
is the difference between an agent that reasons over structured transactions and
one that guesses at a PDF.

`FoundrySoftHQ/agent-for-accounting` (MIT, 5 stars) is worth reading for its
design statement rather than its code: *reconcile a month of bank and ledger
CSVs and see only the lines that need a decision.* That is the correct
architecture for this entire plane and it is the same one the legal KB arrived
at independently — **rules do the arithmetic, the model handles the exception,
a human decides.**

### Traction here is low, and the reason is structural — second confirmation

The legal KB (pass 8) found that the revenue plane of a law firm had an order of
magnitude less social signal than contract review, because *people who bill
hours do not browse GitHub*. Measured again here, in a second industry:

| Plane | Representative asset | Stars |
|---|---|---|
| Trading agents | TradingAgents | ~123,000 |
| Payment message layer (14 repos, combined) | — | ~2,700 |
| Back-office reconciliation agents (7 repos, combined) | — | ~66 |
| Verification of Payee (entire world, 2 repos) | — | **0** |

**This is now a cross-industry regularity, not a finance observation.** A
discovery process ranked by stars will find the operator plane last in every
industry, and that is the plane with the budget. Any KB in this family that has
spent three passes concluding "nothing new is being built" should test the
claim against the vocabulary of its clients' operations before believing it.

### Correction carried from `repos/trending.md`

Pass 3's advice *"do not start an ISO 20022 build here"*, derived from one
archived repository, is withdrawn. Fourteen permissive, maintained message-layer
repositories, 0 archived. Details and the licence tiers 6 and 7 that came with
them are in `repos/trending.md` and `repos/foundations.md`.

---

## 2026-11-22

Pass theme: **a category, not a catalogue refresh.** Twenty-four hours is below
this catalogue's noise floor, so nothing here is a star-count story. What
changed is that the KB gained a tier it did not have, and learned why it did not
have it.

### The metric that replicated and the conclusion that did not

`finance AI agent created:>2026-08-01 stars:>=80` returned `total_count: 4` on
2026-11-21 and returns **the same 4 repositories** today: `open-net-worth`
(660), `fzn0x/idx` (235), `kingdee/lingee-bench` (190),
`Yunfan-Wang/Scalable-Agentic-Market-Simulator` (83). A clean replication.

It is still blind to more than 15,000 stars of permissive, actively-maintained
financial agent infrastructure, because none of it says "finance AI agent". See
`intel/trends.md` §13.

### New tier — agentic payment and commerce protocols

All measured 2026-11-22; licences read byte-for-byte.

| Agent / protocol | Repo | License | Stars | Created | Last push |
|---|---|---|---|---|---|
| x402 | https://github.com/x402-foundation/x402 | Apache-2.0 | 6,820 | 2025-02-21 | 2026-11-20 |
| AP2 | https://github.com/google-agentic-commerce/AP2 | Apache-2.0 | 3,283 | 2025-05-30 | **2026-06-17** |
| Solana Pay | https://github.com/solana-foundation/pay | MIT | 1,810 | 2021-10-19 | 2026-11-09 |
| ACP | https://github.com/agentic-commerce-protocol/agentic-commerce-protocol | Apache-2.0 | 1,609 | 2025-09-29 | 2026-07-18 |
| AgentKit | https://github.com/coinbase/agentkit | Apache-2.0 (571 B, by reference) | 1,359 | — | 2026-11-10 |
| a2a-x402 | https://github.com/google-agentic-commerce/a2a-x402 | Apache-2.0 | 572 | — | 2026-11-11 |
| AgentPay SDK | https://github.com/worldliberty/agentpay-sdk | MIT | 460 | — | 2026-11-16 |
| Trusted Agentic Commerce | https://github.com/forter/trusted-agentic-commerce-protocol | MIT | 180 | — | 2026-07-08 |
| agent-payment-node | https://github.com/nuanu-ai/agent-payment-node | MIT | 73 | — | 2026-11-19 |
| agentcash-router | https://github.com/Merit-Systems/agentcash-router | MIT | 32 | — | 2026-07-20 |
| awesome-agentic-payments | https://github.com/bitrefill/awesome-agentic-payments | CC0-1.0 | 27 | — | 2026-06-29 |

**Divergence worth acting on:** AP2 is the protocol everyone cites for
authorisation and its repository has been silent for five months, while x402 —
twice the stars — was pushed two days ago. Google's org has one other repo and
it is active (`a2a-x402`), so the organisation is working; the AP2 reference
repository is not where.

### Also newly recorded

| Agent | Repo | License | Stars | Last push | Why it is here |
|---|---|---|---|---|---|
| Claude for Financial Services | https://github.com/anthropics/financial-services | Apache-2.0 | **41,441** | 2026-11-12 | Ten named workflow agents, five of them back-office (GL Reconciler, Month-End Closer, Statement Auditor, Valuation Reviewer, KYC Screener). The KB has argued "pitch the back office" since 2026-11-09 and had nothing to point at |
| agent-safe-pipeline | https://github.com/decionis/agent-safe-pipeline | Apache-2.0 | 661 | 2026-11-21 | Authorization gateway in front of every agent action. The enforcement point this KB kept recommending in prose |
| CloddsBot | https://github.com/alsk1992/CloddsBot | MIT | 3,123 | 2026-11-13 | Autonomous trading agent across prediction markets and 1,000+ venues. Front-office counterweight, recorded not recommended |

### Hard exclusion, measured

| Asset | Repo | Finding |
|---|---|---|
| Visa Trusted Agent Protocol | https://github.com/visa/trusted-agent-protocol | `LICENSE.md` is 398 B and grants nothing — it points at the Visa Developer Center Terms of Use. **Not open source.** 223 stars, no push since 2025-10-28. A file in the right place with the right name and the wrong content |

### Drift on the existing top set, for the record

TradingAgents 123,393 (+90), Kronos 48,059 (+24, still no push since
2026-04-13), ccxt 44,950 (+10), qlib 50,481 (+26), Vibe-Trading 38,652 (+31,
pushed 2026-11-21), FinGPT 21,661 (+66), hummingbot 21,337 (+19), FinRL 17,158
(+6), ai-hedge-fund 64,796 (+16), FinRobot 8,461 (+4). OpenBB not measurable —
`search/repositories` false negative again, `git ls-remote` confirms live.

**New staleness flag:** `virattt/dexter` (27,988) has not been pushed since
2026-09-23. The previous pass recommended chasing the maintainer for a LICENSE
file; that advice is downgraded — there may be nobody to chase.

## 2026-11-21

Measured with three channels (`search/repositories` for metadata, `git ls-remote`
for existence, byte-exact LICENSE read over `raw.githubusercontent.com`). Method
and its three measured blind spots are in `agents/top.md`.

### Movers — only what actually moved

| Agent | Repo | License | Stars 2026-11-21 | Prior (2026-11-09) | Change |
|---|---|---|---|---|---|
| TradingAgents | https://github.com/TauricResearch/TradingAgents | Apache-2.0 | 123,303 | 121.5k | +~1.8k in 12 days |
| Vibe-Trading | https://github.com/HKUDS/Vibe-Trading | MIT | 38,621 | 37.9k | +~0.7k |
| Kronos | https://github.com/shiyu-coder/Kronos | MIT | 48,035 | 47.4k | +~0.6k, but **last push 2026-04-13** — stars rising on a cold repo |
| ccxt | https://github.com/ccxt/ccxt | MIT | 44,940 | 44.8k | +~0.1k |
| qlib | https://github.com/microsoft/qlib | MIT | 50,455 | 50.2k | +~0.3k |

Twelve days of drift across the top set is **under 2% on every row**. The large
moves this KB recorded in its 2026-11-09 pass (Vibe-Trading +21.0k over four
months) were real; the top of this market has since gone quiet.

### Newly recorded this pass

| Agent | Repo | License | Stars | Region | Why it is here |
|---|---|---|---|---|---|
| BankMCP | https://github.com/noskillish/bankmcp | MIT | 327 | EMEA | First PSD2 asset in this KB with real traction. Self-hosted, read-only, agent reads actual bank accounts over Enable Banking |
| idx | https://github.com/fzn0x/idx | MIT | 234 | APAC | Indonesian market (IDX/IHSG) terminal analysis. Created after 2026-08-01 and already at 234 stars |
| gen-fraud-graph | https://github.com/SantanderAI/gen-fraud-graph | Apache-2.0 | 296 | Global | Bank-authored synthetic fraud **graph** generator. Permissive, and it unblocks AML testing without customer data |
| lingee-bench | https://github.com/kingdee/lingee-bench | Apache-2.0 | 190 | APAC | Kingdee's enterprise benchmark for whether agents deliver business value — an evaluation harness, not an agent |
| open-net-worth | https://github.com/open-net-worth-ai/open-net-worth | AGPL-3.0 | 610 | Global | Self-hosted personal-finance assistant. Pushed 2026-11-21; fastest-moving new asset found. **AGPL** |
| accountant24 | https://github.com/machulav/accountant24 | Apache-2.0 | 70 | Global | Personal-finance agent over any LLM including local models |

### The new-asset flow is dry, and that is the finding

`finance AI agent created:>2026-08-01 stars:>=80` returns **`total_count: 4`**
for the whole world over nearly four months. Those four are `open-net-worth`,
`idx`, `lingee-bench` and an unlicensed market simulator.

So the six rows above are not evidence of a boom — they are **discovery debt
being paid down**. Four of them existed before this pass and the KB had not
found them. The distinction matters for cadence: an hourly pass cannot
manufacture new assets at roughly one qualifying repo a month. What pays per
pass is verification, correction and gap-closing, and this log should be read
as a record of measurement, not of market velocity.

### Full-KB URL sweep: 3 repos in the history below have been deleted

All 66 unique `github.com/<owner>/<repo>` URLs in this KB were checked by
`git ls-remote` ref count this pass. **63 resolve; 3 return zero refs and no
longer exist:**

| Repo (as recorded in history below) | Status 2026-11-21 |
|---|---|
| https://github.com/Devsinfin/bank-churn-random-forest | **Deleted** — 0 refs |
| https://github.com/sammygallant214/CryptoDesk-ai | **Deleted** — 0 refs |
| https://github.com/skstmdals1-ctrl/bybit-dashboard | **Deleted** — 0 refs |

The history below is **not being rewritten** — that is the point of an
append-only log, and the rows stay as the record of what was true when they were
written. This section is the correction layer.

All three came from the automated 0-star intake of 2026-07-02, and all three were
re-verified as existing on 2026-11-09. **Three of those eight repos vanished
within about four and a half months.** That is the empirical case for the
2026-11-09 decision to demote unlicensed single-author repos out of the curated
set: in this corner of the distribution, "it resolves today" has a measured
half-life. It also sets the honest expectation for the 0-star rows this pass
*did* adopt (`open-banking-io/mcp-server`, `OpenFin8/openfin8-br`,
`StrategicProjects/pixbr`) — they were adopted on verified licence and function
match, and each needs re-checking rather than assuming.

### License-hygiene findings

- **Dexter (27,975 stars) declares MIT in its README and files no LICENSE.**
  Eleven filename and case variants probed across three branches, all 404,
  with `README.md` and `package.json` returning 200 as controls, and no
  `license` field in `package.json`. Earlier rotation notes recorded this asset
  as plain "MIT" — that was never filed. Full treatment in `agents/top.md`.
- **`bacen/pix-api` (3,010 stars) carries an Apache-2.0 badge and no LICENSE
  file.** Same category, different source: Brazil's central bank.
- **SPDX `NOASSERTION` meant Apache-2.0 in both cases where it appeared**
  (OpenBB 11,476 B, OpenFin8:BR 12,066 B — canonical Apache text with copyright
  lines prepended). Do not discard a row on `NOASSERTION` without opening it.

### Correction to this KB's own prior record

Earlier rotation history recorded **OpenBB as AGPL-3.0** across three separate
cycles. Measured today, byte by byte: `LICENSE` is 11,476 B, opening
"Copyright (c) 2021-2026 OpenBB Inc. All files in this repository are licensed
under the Apache License, Version 2.0" followed by the canonical Apache text,
with no carve-out. **OpenBB is Apache-2.0.** The 2026-11-09 revision had this
right; the older rotation notes did not.

### Model-side signal

No change measured this pass. **GLM 5.3 Flash (MIT)** remains the highest
open-weight score on Vals AI Finance Agent v2 as of 2026-09-23 at **57.9%**;
Ant Group's **Ling 3.0 Flash Fin** is a finance-continued-pretrain of Ling 3.0
Flash. Still not permissive: **MiniMax M3.1 Flash** (MiniMax Community
License), **Kimi K3** (own license).

## 2026-11-09

Measured directly off each repository page on 2026-11-09 (GitHub API is
proxy-blocked in this environment; existence confirmed with `git ls-remote`).

### Movers

| Agent | Repo | License | Stars 2026-11-09 | Prior reading | Change |
|---|---|---|---|---|---|
| Vibe-Trading | https://github.com/HKUDS/Vibe-Trading | MIT | 37.9k | 16.9k (2026-07-02, this KB) | **+21.0k, more than doubled in ~4 months** |
| TradingAgents | https://github.com/TauricResearch/TradingAgents | Apache-2.0 | 121.5k | "over 80k" (third-party roundup, 2026) | **+~40k vs the figure still being republished** |

### Newly recorded this pass

| Agent | Repo | License | Stars | Why it is here |
|---|---|---|---|---|
| Kronos | https://github.com/shiyu-coder/Kronos | MIT | 47.4k | Foundation model for market series rather than text; flagged on GitHub trending in April 2026 and has kept climbing |
| ai-hedge-fund | https://github.com/virattt/ai-hedge-fund | MIT | 64.6k | Also flagged in the April 2026 trending snapshot; now one of the largest finance-agent repos |
| qlib | https://github.com/microsoft/qlib | MIT | 50.2k | RD-Agent addition pushes it from quant platform into agentic research automation |
| OpenBB | https://github.com/OpenBB-finance/OpenBB | Apache-2.0 | 75.3k | Repositioned explicitly for "analysts, quants and **AI agents**" |

### Model-side signal

- **GLM 5.3 Flash (MIT)** — highest open-weight score on Vals AI Finance Agent v2
  as of 2026-09-23, at **57.9%**.
- **Ling 3.0 Flash Fin** (Ant Group) — finance-continued-pretrain of Ling 3.0 Flash.
- Not permissive, despite appearing in finance comparisons: **MiniMax M3.1 Flash**
  (MiniMax Community License), **Kimi K3** (own license).

### Reclassified, not deleted

The ten repos recorded on 2026-07-02 (history below) were re-verified on
2026-11-09. **Seven still resolve; three have disappeared** — deleted, renamed or
made private since July:

| Gone as of 2026-11-09 | Was recorded as |
|---|---|
| https://github.com/sammygallant214/CryptoDesk-ai | MIT, 0 stars |
| https://github.com/Devsinfin/bank-churn-random-forest | `?` license, 0 stars |
| https://github.com/skstmdals1-ctrl/bybit-dashboard | `?` license, 2 stars |

Of the seven that survive, five still carry 0–6 stars and three still have no
identifiable license (`?`). The history rows are left exactly as recorded — that
is the point of a dated log — but **three of the ten are now dead links, and
nothing in that 2026-07-02 set belongs in a curated catalogue.** All ten have
been kept out of `agents/top.md`.

This is the concrete argument for verifying before writing: a 0-star repo
harvested by an automated pass has roughly a one-in-three chance of not existing
four months later.

### Gaps this pass

- No new **EMEA-origin** or **LATAM-origin** financial agent repos surfaced.
  The trending set is overwhelmingly US and China/HK-origin. Recorded as an
  informed gap rather than left to look like coverage.
- GitHub's own trending page could not be filtered by topic through this
  environment; trending signal here is reconstructed from dated third-party
  snapshots (April 2026 and October 2026 `agents-radar` issues) plus direct
  measurement, so it is a *monthly-resolution* signal, not weekly.

---

# History

*Everything below is preserved from earlier passes. Do not rewrite.*

*Column labels in the section below were normalised from Spanish to the
canonical English headers on 2026-11-09 so the compiler reads them as headers
rather than ingesting `Nombre` as an entity. **No data row was altered.***


## 2026-07-02

> Última actualización: 2026-07-02

| Agent | License | Description | Stars |
|--------|----------|-------------|-------|
| [Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) | MIT | "Vibe-Trading: Your Personal Trading Agent" | 16.9k |
| [CryptoDesk-ai](https://github.com/sammygallant214/CryptoDesk-ai) | MIT | Build an AI desktop trading co-pilot for secure, simulation-first crypto analysi | 0 |
| [open-bank-oss](https://github.com/JiRaska/open-bank-oss) | Apache-2.0 | Cloud-native, open-source retail banking platform reference implementation (Kotl | 6 |
| [Fundo](https://github.com/Rahilralu/Fundo) | ? | Fundo is a college event payment platform that eliminates the chaos of collectin | 0 |
| [split-checkout](https://github.com/PremaanshVyas/split-checkout) | MIT | Pay for one order with two cards: multi-card payment orchestration on Airwallex | 0 |
| [bank-churn-random-forest](https://github.com/Devsinfin/bank-churn-random-forest) | ? | Random Forest classifier predicting bank customer churn — full-sample vs half-sa | 0 |
| [auditLens](https://github.com/SashaEee/auditLens) | MIT | Deep-research LLM agent + RAG platform for internal bank-product audit — cited r | 0 |
| [clawock](https://github.com/KCNyu/clawock) | ? | Multi-agent LLM analysis on a real HK + US stock portfolio: a bull-vs-bear debat | 4 |
| [bybit-dashboard](https://github.com/skstmdals1-ctrl/bybit-dashboard) | ? | Bybit TensorAI Dashboard | 2 |
| [lumen-core-public](https://github.com/robertashworth1986-debug/lumen-core-public) | MIT | Institutional quant AI + autonomous trading, built solo in a van for 3 kids. Pat | 2 |

---
*Pipeline automático — se actualiza cada hora.*
