---
industry: financial
region: Global
updated: 2026-12-24
---

# Foundational Repositories — Financial Services

> The layer *under* the agents: pricing, risk, market data, backtesting and
> ledgers. These are the libraries a studio engagement stands on.
> Verification method, including the three channel defects measured this pass,
> is documented in `agents/top.md` — read it before trusting a license here.

## Pass 48 (2026-12-24) — the substrate under the duty that changes law: this industry's two flagships both hide their grant, and one ships TWO

**Both headline findings of this pass are in the substrate, not in the agents.**
The two most load-bearing repositories in open-source finance —
`apache/fineract` (the core banking system this KB's `verticals/solutions.md`
is built around) and `lballabio/QuantLib` (the pricing library under
effectively every open valuation stack) — **both answer `NOASSERTION` or
disagree with their badge, and neither serves a file named `LICENSE`.**

### 🥇🥇🥇 `apache/fineract` ships two different licences, and the difference decides your engagement

**No file named `LICENSE` at 22 spellings across 4 branches.** What it serves
instead, measured by bytes:

| File | Verdict | Bytes | `sha256-12` | Exceptions clause |
|---|---|---|---|---|
| `LICENSE_SOURCE` | Apache-2.0 | **12,315** | `7e3b13f42d05` | *"The exceptions for **source** release are as follows"* — then **one named dependency**: jQuery v1.7/v1.7.1, MIT, with its URL |
| `LICENSE_RELEASE` | Apache-2.0 | **12,387** | `c86b4df35bc4` | *"The exceptions for **binary** release are as follows"* — **no enumeration at all** |
| `APACHE_LICENSETEXT.md` | 🔴 Apache **NOTICE only**, 749 B `1420334db7dc` | 749 | — | the per-file header boilerplate, **not a grant** |

**The 72-byte delta is the whole finding.** `LICENSE_RELEASE` replaces the named
dependency list with a pointer:

> This product bundles third party jars and resource files that are released
> under licenses other than the Apache License, Version 2.0 … You can find
> details of all third party licenses in the **"licenses" directory (if the
> "generateLicenseReport" Gradle task has been run)**.

⇒ **The source tree tells you exactly which non-Apache code you are taking (one
MIT library). The binary tells you only that such code exists — and the list
does not exist until someone runs a Gradle task.** The enumeration duty moves
from the publisher to the consumer at the moment you stop forking source and
start shipping a build.

🔑 This is this KB's **Trend 47** ("the grant is a function of WHICH ARTEFACT you
take") in its sharpest form yet: same project, same grant family, **and the
project says so in two filenames.** For a bank engagement the consequence is
concrete — *if nobody runs `generateLicenseReport`, the artefact you deploy has
no licence manifest at all.*

### 🥇🥇 `lballabio/QuantLib` — a titleless grant behind a 205-line roster, and a probe that invented an absence

| | Measured |
|---|---|
| Badge | **`NOASSERTION`** |
| File | **`LICENSE.TXT`** — upper-case extension |
| Bytes | **9,081 B**, `sha256-12 54b0f99424bf` |
| Verdict | **BSD-3-Clause**, by **clause structure** |
| Structure | **205 non-empty lines of copyright holders**, then the three BSD conditions and the AS-IS disclaimer |
| Title | 🔴 **none — the file never names its own licence anywhere** |

🔴 **This repository broke this pass's own instrument twice, and both defects
are published against me.** (1) The 13-spelling probe used earlier in the pass
had `LICENSE.txt` but **not `LICENSE.TXT`**, and `raw.githubusercontent.com` is
**case-sensitive** — so it reported a **FALSE ABSENCE** for the most important
pricing library in open finance. The list is now **22 spellings**. (2) The
title-anchored detector returned `UNKNOWN`, correctly refusing to guess, because
**there is no title to anchor on.** v5.3 adds a clause-structure fallback that
**labels its verdict `TIER=structure`** so a reader can always tell a title-read
from a structure-read.

**A probe that can invent an absence is worse than no probe**, because this KB
publishes absences as findings. Re-tested against pass 47's own absence claim:
`bitcoin-core/guix.sigs` (410 ★) **still has no licence file under all 22
spellings** — so **`47-P8` is confirmed, not corrected.**

### The verified substrate

| Repo | Licence (badge) | Licence (BYTES) | ★ | Pushed | Role on this plane |
|---|---|---|---|---|---|
| https://github.com/pandas-dev/pandas | BSD-3-Clause | **BSD** 1,634 B `9850f6b5bdef` | 50,917 | 2026-12-24 | the frame every retention report is assembled in |
| https://github.com/ccxt/ccxt | MIT | **MIT** 1,068 B `1086fddb6d40` | 45,363 | 2026-12-24 | market connectivity; the source of the records that must be retained |
| https://github.com/hyperledger/fabric | Apache-2.0 | **Apache-2.0** 11,358 B `c6596eb7be85` (+1 B) | 16,799 | 2026-12-23 | append-only substrate — the closest open analogue to a WORM store |
| https://github.com/lballabio/QuantLib | ⚠️ `NOASSERTION` | **BSD-3-Clause** 9,081 B `54b0f99424bf` (structure tier) | 7,964 | 2026-12-24 | valuation; the model whose logs the duty attaches to |
| https://github.com/quantopian/pyfolio | Apache-2.0 | **Apache-2.0** 11,347 B `3f4281d997a6` (**−10 B**) | 6,455 | **2023-12-23** | performance attribution. ⚠️ **3 years stale** |
| https://github.com/apache/fineract | Apache-2.0 | 🔴 **no `LICENSE`; two grants** (above) | 2,754 | 2026-12-24 | the core banking system itself |

**Six foundational repositories, all verified, all byte-read**, against the
brief's floor of five.

### 🔑 The Apache-2.0 badge spans 1,040 bytes

Across the repositories read this pass, one badge value — `Apache-2.0` — covers
files from **11,347 B** (`pyfolio`, ten bytes *under* canonical) to **12,387 B**
(`fineract`'s `LICENSE_RELEASE`), with **11,357 B** (`TradingAgents`) canonical
to the byte, **11,358** (`fabric`), **11,476** (`OpenBB`) and **11,552**
(`FinRobot`) between them. **The badge names a family, never a file.** Only the
bytes distinguish a canonical grant from a grant with 1,030 B of bundled
third-party terms appended to it.

## Pass 47 (2026-12-24) — the substrate under the defective product: the evidence a producer must disclose is generated by tools nobody built for liability

**The PLD's art. 9 disclosure duty attaches to evidence "at the defendant's
disposal". The substrate that produces that evidence already exists, is permissive
and is maintained — but every piece of it was built for supply-chain SECURITY, not
for liability.** That mismatch is the engagement.

### The evidence substrate — verified, permissive, maintained

| Repo | Licence (badge) | Licence BYTES | ★ | Role under art. 9 |
|---|---|---|---|---|
| https://github.com/aquasecurity/trivy | Apache-2.0 | 11,357 B `c71d239df917` | 41,357 | The widest-deployed SBOM generator; also `NOTICE` 137 B `aed9bc6dab87` |
| https://github.com/anchore/syft | Apache-2.0 | 11,357 B `c71d239df917` | 10,122 | SBOM as a library, embeddable in CI |
| https://github.com/DependencyTrack/dependency-track | Apache-2.0 | 11,357 B `b40930bbcf80` | 4,665 | The standing component register — a disclosure you can serve |
| https://github.com/RetireJS/retire.js | Apache-2.0 | **11,344 B `2ff18fa9f273`** | 4,238 | Known-vulnerable JS detection (**canonical − 13 B**) |
| https://github.com/e-m-b-a/emba | GPL-3.0 | **35,144 B `8778fd73149f`** | 3,818 | Firmware analysis — 🔴 **copyleft, read before vendoring** |
| https://github.com/aboutcode-org/scancode-toolkit | **NOASSERTION** | `NOTICE` **2,333 B `9049f9f2fca9`**; **no `LICENSE` at root** | 2,710 | Licence/copyright/dependency scanning |

**Six rows, six real repositories, six licence artefacts read as bytes.**
🔑 **Five are permissive; `emba` is GPL-3.0 and is flagged, not padded into the
permissive set.**

### 🥇🥇 Four lengths for one licence, and one length for two different files

The six Apache-2.0 artefacts above span **four distinct byte lengths** —
11,357 / 11,476 / 11,552 / 11,344 / 10,862 — and **two of the 11,357 B files are
not the same file**. The complete delta between them is **four bracket
characters** in the Appendix (`[yyyy]` vs `{yyyy}`). ⇒ **Neither length nor hash
is a licence identity on its own.** Full diff in `repos/trending.md`.

### 🔴 The licence-detection toolkit has no licence file at its own root

`aboutcode-org/scancode-toolkit` — the project whose purpose is *"detects
licenses, copyrights, dependencies by scanning code"* — serves **no `LICENSE`,
`LICENCE`, `COPYING` or `LICENSE.txt` at root on `main` or `master`**, only a
2,333 B `NOTICE` that recites Apache-2.0. GitHub's badge abstains (`NOASSERTION`)
and is **correct to**. This is `apache/fineract`'s pattern (pass 45–46) in a
second, unrelated project: **the grant is real but it is not where any automated
reader looks.**

### 🔴 The substrate the PLD actually needs does not exist

| What art. 9 + art. 10 require | Open substrate located |
|---|---|
| Assemble evidence **relevant to a defect claim** | **none** |
| Create documents ***ex novo*** by compiling material at your disposal (recital 42) | **none** |
| Respond to a court disclosure order under proportionality + trade-secret limits | **none** |
| Rebut a presumption of defectiveness (art. 10(5)) | **none** |

⇒ **An SBOM is an inventory, not a defect narrative.** Every tool above answers
*"what is in this product"*; art. 9 asks *"what do you hold that bears on whether
it was defective"*, and art. 10(2)(a) makes a non-answer fatal. **Nothing open
bridges inventory to narrative.** Stated as a measurement: five probes, zero
adoptable repositories (`#476`, `#480`, `#482`, `#484`, `#485`).

### Anomalies, published without averaging or resolving

- **`bitcoin-core/guix.sigs`** (410 ★) — **no licence file at 13 root spellings**
  on either branch; existence independently confirmed by `ls-remote`.
- **`shiyu-coder/Kronos`** (**50,637 ★**, MIT, 1,062 B `acb2d194d378`) — the
  largest finance-native model repository measured by this KB, and **last pushed
  2026-04-13**. Its slug was reached only after `NeoQuasar/Kronos` returned 422;
  **the 422 proved nothing about existence** (see `repos/trending.md`).
- **`minio/minio`** AGPL-3.0 at **34,523 B `0d96a4ff68ad`** — byte-identical to
  the values recorded independently by `legal` p50 and `gaming` c63. **Third KB,
  same four values.**

## Pass 46 (2026-12-24) — the substrate under delegation, and Apache's own flagship has five licence artefacts instead of one

> The layer under *"who answers for what the agent did"*: the protocol specs that
> carry the mandate, the cores that hold the account, and the arbitration
> platforms the open tier actually routes to. **Licences enumerated with `ls-tree`
> then read as bytes**, verdicts suppressed below 900 B; method and this pass's
> **four** instrument findings are in `agents/top.md` — **read it before trusting
> a licence here.**

### The protocol substrate — this is where half A's mass really lives

| Repo | Licence (bytes) | ★ | ARCH? | Region | Why it is foundational |
|---|---|---|---|---|---|
| [`google-agentic-commerce/AP2`](https://github.com/google-agentic-commerce/AP2) | **Apache-2.0**, 11,359 B `b1d2870f1a00` — 🔴 **first line EMPTY** | **3,311** | active, pushed 2026-12-23 | Global | The mandate chain: Checkout Mandate + Payment Mandate + Receipts. **The canonical authorisation-proof artefact.** |
| [`google-agentic-commerce/a2a-x402`](https://github.com/google-agentic-commerce/a2a-x402) | **Apache-2.0**, 11,357 B `c71d239df917` — **byte-identical to 3 other projects** | 576 | active, pushed 2026-12-23 | Global | x402 extension bringing crypto payments to A2A |
| [`apache/fineract`](https://github.com/apache/fineract) | 🔴 **NO `LICENSE` FILE — five artefacts, see below** | **2,751** | active, pushed 2026-12-23, branch `develop` | Global | The core banking platform. Holds the account the agent spends from. |
| [`kleros/kleros-v2`](https://github.com/kleros/kleros-v2) | **MIT**, 1,063 B `5a6e80b540a1`, canonical | 83 | active, pushed 2026-12-23, branch `dev` | EMEA | **A named judge in `internet-court`'s own table** — deployed decentralised arbitration |
| [`mojaloop/pisp-project`](https://github.com/mojaloop/pisp-project) | ⚠️ **756 B — VERDICT SUPPRESSED (ladder v3)**, `c655d345b00f`, badge `NOASSERTION` | 9 | **stale: pushed 2026-02-15**, branch `master` | Global | The only repo on earth named for the PISP role the lawyers say answers this plane |
| [`iamonuwa/kanon`](https://github.com/iamonuwa/kanon) | **Apache-2.0**, 11,348 B `c69c581d1b0a` | 4 | active | Global | Conformance test vectors + reference verifier for x402 mandates — **the substrate's test suite** |

🔴 **Three of six are not on `main`** (`develop`, `dev`, `master`) — `P10`-class
finding, **12th consecutive**.

### 🥇🥇 `apache/fineract`: the grant is a function of WHICH ARTEFACT YOU TAKE

A 7-spelling root probe (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`,
`COPYING`, `LICENSE-MIT`, `LICENSE-APACHE`) returned **HTTP 404 on all seven**.
`ls-tree` on a blobless clone found **five**:

| Artefact | Bytes | sha256-12 | Governs |
|---|---|---|---|
| `APACHE_LICENSETEXT.md` | 749 | `1420334db7dc` | ⚠️ **suppressed, < 900 B — a header, not a grant** |
| **`LICENSE_SOURCE`** | **12,315** | `7e3b13f42d05` | **the source tree you fork** |
| **`LICENSE_RELEASE`** | **12,387** | `c86b4df35bc4` | **the release artefact you ship** |
| `NOTICE_SOURCE` | 169 | `058cce5d20dc` | attribution, source |
| `NOTICE_RELEASE` | 357 | `25ed2574396d` | attribution, release |

🔵 **CREDIT WHERE IT IS DUE — THIS IS NOT A DISCOVERY.** Pass 45 already closed
`3034-G3` with exactly this: *"`apache/fineract` serves `LICENSE_SOURCE` and
`LICENSE_RELEASE`, not `LICENSE`"* (`intel/market.md`, gap register pass 45).
**Re-deriving that and calling it new is the error this KB corrected in its last
commit before this pass.** What pass 46 adds, and only this:

🔴 **The two manifests are DIFFERENT FILES, measured: `LICENSE_SOURCE` 12,315 B
`7e3b13f42d05` vs `LICENSE_RELEASE` 12,387 B `c86b4df35bc4` — +72 B, different
hash. And `NOTICE_SOURCE` 169 B vs `NOTICE_RELEASE` 357 B — +188 B.** Pass 45
established *which filenames exist*; **pass 46 establishes that their CONTENTS
disagree.** ⇒ **A Globant engagement that forks Fineract and ships a built release
is governed by TWO different manifests, and which one applies depends on which
artefact the client receives.** Practical rule: **for any ASF project read
`LICENSE_*` and `NOTICE_*`, never `LICENSE` — and diff the two.**

### 🔴 The substrate under *allocation* does not exist — stated as a measurement, not an impression

`46-P2` required **≥ 6 distinct half-B needles**, each recorded. All six:

| Needle | Total repos | Head of the tier |
|---|---|---|
| `agentic commerce dispute resolution` | 24 | `internet-court` 7,380 ★, then **5 ★** |
| `agent escrow adjudication` | 26 | `internet-court`, then **2 ★** |
| `agent transaction dispute` | 51 | 🔴 captured: head is **NiceHash ToS, 87 ★** |
| `agent payment liability` | **10** | 🔴 **entirely spam**; first real repo **1 ★** |
| `agent payment recourse` | **5** | 🔴 **every one at 0 ★** |
| **`AI agent liability allocation`** | 🔴 **0** | **nothing exists** |

⇒ **The floor is honoured and the absence is therefore a MEASUREMENT: there is no
open substrate for allocating loss on an agent-initiated payment.** The nearest
thing — `harpd-dev/agent-transaction-audit-schema` (4 ★, MIT 1,062 B
`4f4d42c88bc3`) — normalises x402/MPP/AP2 into one audit record and **assigns
loss to nobody.** It records; it does not allocate. **That is the whole plane in
one repository.**

### 🥇 Three MIT pairs: same byte length, different hash

| Bytes | Repo A | Repo B |
|---|---|---|
| **1,067** | `zalando-incubator/agentic-identity-broker` `3baf0ed60987` | `vbkotecha/agentcourt-api` `7e88df950f1d` |
| **1,070** | `daydreamsai/lucid-agents` `fdab513d2b71` | `Adwaith-R-Nair/Praman` `4b48b7548576` |
| **1,078** | `Stellar-Policy-Pay/contracts` `b559815591a1` | `Rkaaaa404/veripact` `93ddbc01d14c` |

**Three independent pairs in one pass.** `legal` pass 49's law — *length does not
identify the form* — is now **replicated three times over in a single census**,
and the cause is visible: the copyright line differs in length while the grant is
identical. ⇒ **Confirms the converse too: within MIT, equal length does NOT imply
equal text, and unequal hash does NOT imply unequal rights.** Only the word diff
decides — see `compose/code/p46-the-word-diff/`.

## Pass 45 (2026-12-23) — the substrate under revocation, and the ASF flagship's grant turns out to be a function of WHICH ARTEFACT YOU TAKE

> The layer under "stop this debit": mandate files, consent services and the
> core systems that hold a standing instruction. Verification method, including
> this pass's **three** instrument findings, is in `agents/top.md` — **read it
> before trusting a licence here.** Licence filenames **enumerated with
> `ls-tree`**, bodies **read byte by byte and cut at the LAST clause** (`45-R2`).

### The verified substrate — 11 rows

| Repo | Licence (bytes read) | ★ | `ARCH?` | Why it is the substrate for revocation |
|---|---|---|---|---|
| `github.com/apache/fineract` | **Apache-2.0** — ⚠️ **`LICENSE_SOURCE` 12,315 B *and* `LICENSE_RELEASE` 12,387 B. There is no `LICENSE`.** | ~1.4k | active | The core system that actually holds a standing instruction. Mandates live here or nowhere |
| `github.com/VerenigingCampusKabel/python-sepa` | **MIT**, 1,090 B (`LICENSE.md`) | 23 | active | Parses and builds **SEPA Direct Debit** and credit-transfer files — the mandate as a document |
| `github.com/initPM/open-banking-financial-insights` | **MIT**, 1,067 B | 17 | active | Open-banking aggregation prototype that simulates the consent surface end to end |
| `github.com/OpenBankProject/OBP-Hola` | **AGPL-3.0**, **34,523 B** (header at byte 20) | 13 | active | Java/Spring reference for exercising open-banking consent flows against a bank API |
| `github.com/stripe-archive/au-becs-debit-payment` | **MIT**, 1,101 B | 12 | 🔴 **archived** | AU BECS **direct debit mandate** collection — the reference for a real national DD mandate |
| `github.com/microsoft/Consent-Package` | 🥇 **DOUBLE GRANT: `LICENSE` = MIT (1,141 B), `LICENSE_DOCS` = CC-BY-SA-4.0 (20,138 B)** | 2 | active | Developer-focused consent-management platform sample — the closest thing to a reusable consent store |
| `github.com/mojaloop/thirdparty-sdk` | 🔴 **Apache-2.0 BY APPLICATION NOTICE — `LICENSE.md` is 616 B and contains no licence text** | 1 | active | **The only scheme-grade third-party (PISP) consent lifecycle implementation on earth** |
| `github.com/mojaloop/thirdparty-api-svc` | 🔴 same 616 B notice pattern | 1 | active | Mojaloop Third Party API service v1 — account linking, consent grant and revocation |
| `github.com/nowo-tech/SepaPaymentBundle` | **MIT**, 1,067 B | 1 | active | Symfony bundle: IBAN validation and SEPA **mandate** management |
| `github.com/lobbenedesign/psd3-open-banking-gw` | **MIT**, 1,065 B | 1 | active | Gateway with an explicit **PSD3/PSR consent lifecycle** — the only repo naming PSD3 and meaning it |
| `github.com/gvdiniz/consent-tracker` · `github.com/Royalpuskar/consent-ledger` | **MIT**, 1,056 B · **MIT**, 1,077 B | 1 · 1 | active | Consent records with expiry and revocation policy — the primitive, at toy scale |

### 🥇🥇🥇 Gap `3034-G3` is CLOSED, and the answer is a licence state this fleet has never recorded

Pass 44 reported: *"`apache/fineract` serves no licence file at **7 root
spellings** on `develop`, though its badge reads Apache-2.0."* It guessed seven
filenames and got seven 404s. **One `ls-tree` enumeration answers it:**

```
LICENSE_RELEASE   LICENSE_SOURCE   NOTICE_RELEASE   NOTICE_SOURCE
```

**There is no file called `LICENSE`. There are two, and they are different
documents.** Both carry the canonical Apache-2.0 body and then diverge by
**exactly 72 B**, measured with `diff`:

- `LICENSE_SOURCE` (12,315 B) — *"The exceptions for **source** release are as
  follows"* → names **jQuery v1.7 under MIT**, bundled in the API docs
- `LICENSE_RELEASE` (12,387 B) — *"The exceptions for **binary** release are as
  follows"* → *"third party jars … You can find details of all third party
  licenses in the `licenses` directory **(if the `generateLicenseReport` Gradle
  task has been run)**"*

⇒ 🥇🥇🥇 **`45-R4`: THE GRANT IS A FUNCTION OF THE ARTEFACT YOU TAKE, NOT OF THE
PROJECT.** Clone the source and you are under one exception list; take the
binary and you are under another, **whose contents do not exist until you run a
build task.** A studio that vendors a Fineract *release* cannot enumerate its own
third-party obligations without running Gradle first.

🔑 **And the counterfactual is measured, not asserted: 7 guesses → 0 files;
1 enumeration → 4 files.** This is the strongest evidence the fleet has for
"enumerate, never guess", and it closes a gap that stood for an industry pass.

### 🥇🥇 The Mojaloop state — `legal`'s 11th licence state, independently reproduced in a second industry

`mojaloop/thirdparty-sdk/LICENSE.md` is **616 B** and reads, in full, as a
copyright line plus *"made available … under the Apache License, Version 2.0 …
You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0"*.

**It is the Apache APPLICATION NOTICE, not the Apache licence.** `legal` pass 47
found this once (`mayan-edms`, 585 B) and called it the fleet's 11th licence
state. **This is an independent reproduction in a different industry, on a
different foundation's flagship** — so it is a *pattern*, not an artefact of one
project. Both are **decidable and permissive**; both read `NOASSERTION` to the
machine channel.

⇒ **`45-R5`: when `LICENSE*` is under ~1,000 B and names a licence by URL, the
project is permissive and the classifier is blind. Size plus a URL is a
SIGNATURE, not an absence.** And the consequence here is sharp: **the only
scheme-grade consent-and-revocation implementation in open source is Apache-2.0
and every automated tool will tell a studio its licence is unknown.**

### 🔴 Correction to a figure this KB inherited from `legal`: AGPL-3.0 has no canonical byte count

`legal` pass 47 published AGPL-3.0 at **35,140 B**, then corrected it to
**34,519 B** (`archivematica`) vs **35,140 B** (`courtlistener`), a 621 B spread.
**This pass adds a third independent value: `OBP-Hola` = 34,523 B**, with the
`GNU AFFERO GENERAL PUBLIC LICENSE` header at **byte 20**.

**34,519 · 34,523 · 35,140** — three files, three sizes, one SPDX id, and the
two closest differ by **4 bytes**. ⇒ **The byte count MARKS and never DECIDES,
and a 4-byte difference is indistinguishable from a trailing newline.** Any gate
that asserts a licence from its size is asserting from noise.

## Pass 44 (2026-12-23) — the substrate under payment initiation, and the licence fork that decides every engagement on it

> Nothing in this KB can **move** money without this layer, and in 43 passes it
> had never been measured. Before this pass `PISP`, `AISP`, `VRP`,
> `variable recurring`, `e-mandate`, `direct debit`, `standing order`,
> `idempotency` and `account servicing` each scored **0 word-boundary hits in 0
> of 8 content files**, against `settlement` **233 in 8 of 8**.
> Verification method, including this pass's three instrument findings, is in
> `agents/top.md` — **read it before trusting a licence here.**

**Sealed instruments, and both say RICH.** COUNT **≈ 40 distinct purpose-built
on-plane repositories** (frontier: ≥ 13 lenient / ≥ 25 demanding). MASS
**≈ 4,000 ★** (frontier: ≥ 1,000 / ≥ 3,000). The envelope named COUNT as the
tie-break and it is not needed — the two instruments agree for the first time in
three passes.

🔴 **And the mass instrument is degenerate anyway, worse than the case that
caused the tie-break to be sealed.** `bacen/pix-api` alone is **3,027 ★ = 75.7 %
of the plane's entire mass.** Pass 42's plane was 48.0 % one repo and that was
judged enough to make mass untrustworthy. **This is half again as concentrated.**
⇒ Report the plane as RICH **by count**, and treat its star mass as a statement
about one repository in Brasília.

### 🥇🥇🥇 The head of the write path is a central bank's API specification, and it has NO LICENCE

| Repo | Licence (BY BYTES) | ★ | `ARCH?` | Branch | Region | Role on the plane |
|---|---|---|---|---|---|---|
| https://github.com/bacen/pix-api | 🔴 **NO LICENCE FILE IN TREE** — `ls-tree` enumerated **5 entries at HEAD** and none is a licence under any spelling | **3,027** | F | `master` | LATAM | **A · SPEC.** The API of the Brazilian instant-payment arrangement, published by the **Banco Central do Brasil**. **The most-starred artefact on the write path anywhere on earth, by 20×** |

**The single most important licence fact this KB has recorded about payments
infrastructure: the specification that 150 million Brazilians' payments run
through is published on GitHub with no grant of any kind.** Not `NOASSERTION`,
not a custom licence, not a government dedication — **no file**. Proved by
enumeration over the whole tree, not by guessing nine filenames.

📌 **What that means for a studio, stated plainly:** you may read it, and you
have no written permission to redistribute it. Every Pix client in the table
below has copied structure out of it. **This is the largest unpriced legal
exposure on the plane and nobody downstream is flagging it** — the eight SDKs
built on it all ship clean MIT grants of their own, which says nothing about the
spec they encode.

### 🥇🥇 The EMEA substrate is real, maintained, and COPYLEFT at the head

| Repo | Licence (BY BYTES) | ★ | `ARCH?` | Branch | Class | Role in a build |
|---|---|---|---|---|---|---|
| https://github.com/adorsys/xs2a | 🔴 **AGPL-3.0** — 34,523 → cut **33,449 B / `beb168f408de`** | **154** | F | **`support-22.x`** | B/C | **The reference NextGenPSD2 XS2A implementation.** The most-starred piece of *code* (as against spec) on the regulated plane |
| https://github.com/adorsys/XS2A-Sandbox | 🔴 **AGPL-3.0** — byte-identical, **33,449 B / `beb168f408de`** | 81 | F | **`support-14.x`** | E | PSD2-compatible **banking system emulator** — a whole mock ASPSP to develop against |
| https://github.com/bankproxy/bankproxy | 🔴 **AGPL-3.0** — byte-identical, **33,449 B / `beb168f408de`** | 10 | F | `main` | C | *"Access bank transactions **and initiate payments** with a unified HTTP API."* One of only two artefacts on the plane whose description claims the write path |
| https://github.com/petafuel/styx | ⚠️ **Apache-2.0, MUTILATED** — 10,763 B, **no `APPENDIX:` line**, cut **9,525 B / `e95aadc7eaa9`** vs canonical 10,056 / `bc84cb6435e7` | 22 | F | `main` | C | Berlin Group NextGenPSD2 **client**. The most capable permissive TPP-side artefact found |
| https://github.com/TBCBank/TBC.OpenBanking.Jws | ⚠️ **MIT, NON-CANONICAL** — 1,124 → cut **1,063 B / `d81be8908a89`**, 43 B over this KB's constant | 16 | F | `master` | A/C | JWS message signing for Open Banking. **Georgian bank, pushed 2026-12-10 — the most recently maintained permissive artefact on the plane** |
| https://github.com/diegojfer/js-nextgen-psd2 | **MIT** — 1,090 → **cut 1,020 B / `fe2a9817987f`** ✓ | 8 | F | `master` | C | Berlin Group NextGenPSD2 JS implementation |
| https://github.com/OpenBankingToolkit/openbanking-aspsp | **Apache-2.0** — 11,357 → cut 10,056 / `bc84cb6435e7` ✓ canonical | 8 | F | `master` | **B** | **ForgeRock's ASPSP side** — a bank-side implementation that *accepts* an initiation. **One of two class-B artefacts in existence on this plane** |
| https://github.com/openbankingproject-ch/obp-apis | ⚠️ **CC-BY-4.0 by badge; bytes read 17,068 B → cut 16,807 / `da9bbd28dd78`, matching NO software-licence grant phrase** | 31 | F | `master` | A | Swiss Open Banking community APIs. **A documentation licence on an API spec — not a software grant** |
| https://github.com/tuatarapl/polish-api-aspsp-mock | **MIT** — `LICENSE.md`, 1,057 → **cut 1,020 B / `fe2a9817987f`** ✓ | 2 | F | **`develop`** | E | Mock ASPSP exposing the **Polish API** interface |
| https://github.com/babbtx/mock-simple-aspsp | NO LICENCE badge (bytes unread — no grant to claim) | 4 | F | — | E | Mock Open Banking ASPSP API server |

🔴🔴 **THE LICENCE ADVISORY FOR THIS PLANE, AND IT IS THE WHOLE ADVISORY:
EMEA's write-path substrate is 245 ★ of AGPL-3.0 against 62 ★ of permissive, and
the three AGPL bodies are BYTE-IDENTICAL to one another.** `adorsys/xs2a` (154),
`XS2A-Sandbox` (81) and `bankproxy` (10) are three unrelated organisations
shipping **the same 34,523-byte AGPL file**, cut to the same
`beb168f408de`. ⇒ **There is no permissive reference implementation of European
payment initiation.** A studio that starts from the reference inherits AGPL-3.0
across a network-served payment service, which is the single worst place in a
stack to inherit it. **The permissive tier is a signer, a JS client and a
mutilated Apache client — useful parts, not a platform.**

📌 **Exactly the shape pass 39 measured for tokenised securities** (*"there is no
permissive reference implementation of a regulated security token"*, T-REX
GPL-3.0 / CMTAT MPL-2.0). **Second independent reproduction, on an unrelated
plane, of the law that the REFERENCE implementation of a regulated European
instrument is copyleft while its periphery is permissive.**

### 🥇 LATAM: eight MIT SDKs, a mock, an auth server, and the agent layer

| Repo | Licence (BY BYTES) | ★ | `ARCH?` | Class | Role in a build |
|---|---|---|---|---|---|
| https://github.com/OpenBanking-Brasil/mock-api | 🔴 **NO LICENCE FILE IN TREE** (`ls-tree`: 8 entries) | 91 | F | E | Docker image of the Open Banking Brasil mock API — **the conformance substrate, unlicensed** |
| https://github.com/OpenBanking-Brasil/specs-seguranca | 🔴 **NO LICENCE FILE IN TREE** (`ls-tree`: 35 entries) | 70 | F | A | The **security** specifications of Open Banking Brasil. **Also unlicensed** |
| https://github.com/gerencianet/gn-api-sdk-php | MIT badge (bytes unread) | 86 | F | C | PHP SDK for Pix charge issuance — found **only** in Portuguese |
| https://github.com/douglac/banco-mcp | **MIT** — 1,066 → **cut 1,020 / `fe2a9817987f`** ✓ | 38 | F | C | **Open Finance MCP** for Itaú, Bradesco, Santander, Nubank, Inter |
| https://github.com/efipay/sdk-php-apis-efi | MIT badge (bytes unread) | 37 | F | C | Efí Pay Pix SDK — **PHP**. One of six sibling SDKs |
| https://github.com/ranierimazili/o2b2-auth-server | **MIT** — 1,070 → **cut 1,020 / `fe2a9817987f`** ✓ | 10 | F | **B** | *"The open Open Banking Brasil project"* — **the second and last class-B artefact on the plane** |
| https://github.com/efipay/sdk-python-apis-efi | MIT badge | 20 | F | C | Efí Pay Pix SDK — Python |
| https://github.com/efipay/sdk-dart-apis-efi | MIT badge | 9 | F | C | Efí Pay Pix SDK — Dart |
| https://github.com/efipay/sdk-java-apis-efi | MIT badge | 6 | F | C | Efí Pay Pix SDK — Java |
| https://github.com/efipay/sdk-ruby-apis-efi | MIT badge | 5 | F | C | Efí Pay Pix SDK — Ruby |
| https://github.com/efipay/sdk-dotnet-apis-efi | MIT badge | 5 | F | C | Efí Pay Pix SDK — .NET |

⚠️ **The two Open Banking Brasil repositories that the whole Brazilian
conformance process depends on carry NO LICENCE FILE EITHER.** Three of the
plane's four most-starred LATAM artefacts — `bacen/pix-api` (3,027),
`mock-api` (91), `specs-seguranca` (70) — are **unlicensed by enumeration**.
**3,188 ★ of Brazilian payment infrastructure with no grant between them.** That
is not an oversight pattern this KB has seen anywhere else: in every prior plane
the unlicensed artefacts were hobby repos, not the national standard.

### 🔴 The archived rows — the new `ARCH?` cell earning its place immediately

**Three repositories that resolve under `ls-remote`, read a clean permissive
licence by bytes, and are read-only.** Every machine channel this KB used before
today would have printed them as healthy dependencies.

| Repo | Licence (BY BYTES) | ★ | Why it mattered |
|---|---|---|---|
| https://github.com/apigee/openbanking-br | **Apache-2.0**, 11,357 → 10,056 / `bc84cb6435e7` ✓ canonical | 22 | **Google/Apigee's reference implementation of Open Banking for Brazil — ARCHIVED.** A major vendor's reference for a live national scheme, frozen |
| https://github.com/mateusjunges/laravel-pix | **MIT**, 1,070 → **cut 1,020 / `fe2a9817987f`** ✓ | **115** | The most-starred Pix *library* (as against spec). **Archived; last push 2021-12-14** |
| https://github.com/apiplaybook/open-banking-brasil | **MIT** at **`LICENCE`** — British spelling, 1,132 → **cut 1,020 / `fe2a9817987f`** ✓ | 39 | Archived 2021. **Found only because the filename was ENUMERATED** — a nine-name guess list that includes `LICENSE` and `LICENCE.txt` but not bare `LICENCE` misses it, which is pass 43's exact defect |

🥇 **`44-P8` is paid and `gaming`'s premise is corrected in the same pass.** The
nomination asked for an `ARCHIVED?` cell resolved **by HTML**, because
`ls-remote` and the licence bytes both report a frozen repo as healthy. True —
and **`search/repositories` carries `archived` first-hand and is not denied
here.** The cell costs one API field, not an HTML fetch.

### What was searched and NOT found — declared, because silence looks like coverage

- 🔴 **The UK — the one market whose commercial write path went LIVE this year —
  has an open tier of FOUR repositories and ZERO stars.**
  `open banking uk payment initiation api` → `total_count: 4`, every one at
  **0 ★**: `api-evangelist/open-banking-uk`, `api-evangelist/bud-co`,
  `api-evangelist/yapily` (third-party **API profiles**, not clients) and
  `Velocity-BPA/n8n-nodes-truelayer` (`NOASSERTION`). **Commercial VRP went live
  2 June 2026 and open source has not followed it.**
- 🔴 **`variable recurring payments` → `total_count: 9`, and 0 of 8 heads is a
  UK VRP artefact** — they are WooCommerce and CiviCRM subscription plugins. The
  one closest to the plane, `mattwire/…variablerecurpayments`, is **archived
  since 2019**.
- 🔴 **No class-D (consent/mandate store) artefact exists for EUROPE at all.**
  Class D is **entirely Indian**, and it is listed in `verticals/solutions.md`.
- **No artefact placed by OWNER GEOGRAPHY** — `gh api users/{login}` is denied.
  Regions are placed by **the scheme the artefact addresses**, the narrower
  claim (`3042-G4`, carried forward unresolved for a fourth pass).
- **`gh api repos/{owner}/{repo}` denied 2 of 2, 27th consecutive pass**, and the
  refusal text names `add_repo` as the remedy — **a per-repository scope check,
  not a rate limit.** `search/repositories`, `search/code`, `git ls-remote` and
  blobless `git clone` all work. **A metadata miss is not evidence.**

## Pass 43 (2026-12-19) — the layer under every deadline: business days, holidays and day counts

> Nothing in this KB can compute *when* an obligation falls due without this
> layer, and in 42 passes it had never been measured. **`day count` scored 0
> word-boundary hits in 8 of 8 content files** before this pass; `holiday
> calendar` scored 0 as well.

**23 repositories, 238 ★ — 95.6 % of the entire missed-deadline plane's mass
sits in this one class.** It is the commons under the consequence layer: every
duty-bearer in a market needs the *same* answer to *"is Monday a business
day in São Paulo?"*, so the code gets written once and starred by everyone.

### 🥇🥇 The head of this layer is Brazilian, and an English-language census cannot see it

| Repo | Licence (BY BYTES) | ★ | Role in a build |
|---|---|---|---|
| https://github.com/wilsonfreitas/python-bizdays | ⚠️ **MIT, ABRIDGED — 1,090 → 960 B / `9dc28778eb0c`** | **96** | **The reference business-day engine.** Calendars defined declaratively, vectorised `bizdays`/`adjust_next`/`adjust_previous`, ships the **ANBIMA** Brazilian banking calendar (2001-2078). The most-starred artefact on the plane |
| https://github.com/wilsonfreitas/R-bizdays | 🔴 **92 B pointer file — UNCLASSIFIED, do not vendor** | 59 | The R sibling, pushed **2026-12-14**. Same calendar model. Its `LICENSE` is 92 bytes: a pointer, not a grant (pass 34's `POINTER_LICENCE_MAX` = 400 B catches it) |
| https://github.com/miradulo/isda_daycounters | 🔴 **NO LICENCE FILE (`ls-tree` enumerated, 5 names + whole tree)** | 27 | ISDA day-count conventions with year-fractions. **The most-starred day-count implementation in existence and it cannot be adopted.** Last pushed 2020-08-25 |
| https://github.com/ianliu/feriados-anbima | **GPL-3.0**, 35,141 → 34,035 B | 16 | Fetches Brazilian bank holidays from **ANBIMA's official page**. Reciprocal — do not vendor |
| https://github.com/JuliaFinance/DayCounts.jl | **MIT variant**, 1,124 → **1,088 B** / `5686e3bb884a` | 12 | Day-count convention calculations for Julia. API says `NOASSERTION` **and is wrong** — the bytes are MIT |
| https://github.com/olejnikk/bizdays | **MIT**, 1,074 → 1,020 B / `fe2a9817987f` | 5 | Java business-day and working-time calculator. **The clean-licence JVM option** |
| https://github.com/inohan77/bizdays-toolkit | **MIT**, 1,085 → 1,020 B / `fe2a9817987f` | 2 | Business-day calendars with timezone handling, pushed **2026-12-18** |
| https://github.com/org-regit-io/regit-daycount | **Apache-2.0**, 10,778 → 9,531 B / `23c5c3b17859` | 2 | **Rust** day-count conventions **and** business-day calendars, ISDA + ICMA, pushed 2026-11-23 |
| https://github.com/Zaneham/rpg-dateutil | **Apache-2.0**, 10,762 → 9,531 B / `23c5c3b17859` | 2 | Business days, ISO weeks and day counts **for ILE RPG IV on IBM i**. The only mainframe-native row in this KB |
| https://github.com/qinisolabs/bizdays | **Apache-2.0**, 11,336 → 10,056 B / `bc84cb6435e7` | 1 | Business-day math **built for AI agents** — holidays plus per-country weekends. See `agents/top.md` |
| https://github.com/danfry1/bizdate | **MIT**, 1,067 → 1,020 B / `fe2a9817987f` | 1 | TypeScript: business days, market calendars, day counts **and exact interest**. Pushed **2026-12-14**. The only artefact spanning the calendar and the penalty |
| https://github.com/moshejs/day-count | **MIT**, 1,068 → 1,020 B / `fe2a9817987f` | 1 | 30/360, 30E/360, ACT/360, ACT/365F, ACT/ACT ISDA & ICMA. Small, clean, current |
| https://github.com/MeetThePatel/day_count_conventions.rs | **MIT**, 1,067 → 1,020 B / `fe2a9817987f` | 1 | Rust day-count conventions |
| https://github.com/igorgbr/bizdays | **MIT**, 1,072 → 1,020 B / `fe2a9817987f` | 1 | **Elixir**, with the ANBIMA calendar 2001-2078 |
| https://github.com/mchudgins/bizdays | **MIT**, 1,069 → 1,020 B / `fe2a9817987f` | 1 | Go calendar calculations. Dormant since 2017 but MIT and tiny |
| https://github.com/mgfacioli/br-market-calendar | ⚠️ **MIT, ABRIDGED — 991 → 937 B / `a59ade20c1a2`** | 0 | Brazilian market calendar utilities. API says `NOASSERTION`; the bytes say MIT **with the sublicensing grant removed** |
| https://github.com/felipao7/feriados-anbima | **MIT**, 1,072 → 1,020 B / `fe2a9817987f` | 0 | The one ANBIMA scraper with a clean canonical MIT file |
| https://github.com/lsevero/feriados-anbima | **EPL-2.0** by bytes, 14,197 → 13,919 B | 0 | Clojure. OSI-approved, weakly reciprocal — read before vendoring |
| https://github.com/philss/feriados-anbima | 🔴 **NO LICENCE FILE (enumerated)** | 1 | Elixir |
| https://github.com/MaisDennis/feriadosBrasilArray | 🔴 **NO LICENCE FILE (enumerated)** | 5 | Brazilian bank holidays to 2078 as a hand-maintained JS array |

**20 rows. 12 are MIT/Apache-2.0 by bytes and carry 21 ★ between them; the four
largest artefacts (96, 59, 27, 16 ★ = 198 ★, 83 % of the class) are abridged,
a pointer, unlicensed and GPL-3.0 respectively.**

🔴 **Adoptability and mass are anti-correlated in this class.** A studio
filtering on licence first keeps 12 of 20 repos and loses 83 % of the proven
engineering. The practical answer is `olejnikk/bizdays` (JVM),
`org-regit-io/regit-daycount` (Rust), `danfry1/bizdate` (TypeScript) or
`moshejs/day-count` — all clean, all small — with **`python-bizdays` read as the
specification** rather than vendored.

### 🥇🥇🥇 Nine implementations of one scraper, and what that actually measures

**`feriados-anbima` exists nine times**: `ianliu` (GPL-3.0, 16 ★), `philss`
(Elixir, no licence), `lsevero` (Clojure, EPL-2.0), `felipao7` (MIT),
`gsilvasouza`, `tioguil` (Java), `DjalmaGodinho`, plus `MaisDennis`'s
hand-maintained array (5 ★) and `igorgbr`'s Elixir port of the calendar.
**Nine parties wrote the same scraper, in six languages, against one HTML page.**

ANBIMA publishes **a page**. It has no API. So the open tier reimplemented it
nine times and accumulated **188 ★ / 14 repos** of LATAM calendar substrate.

Set that against Companies House, which publishes its **entire running penalty
and appeals service** as 11 MIT repositories — and has **7 ★** and **zero
third-party clients**.

> **`3043-R1` — the open tier measures REUSABILITY, not openness.**
> **`3043-R2'` — a TEXT does not produce a POOR tier; it produces a REDUNDANT
> one. A SERVICE suppresses that tier entirely.**
>
> ⇒ **A rich open tier can be evidence that the obligant FAILED to publish a
> service, and a poor one evidence that it succeeded.** For a studio this
> reverses the usual read: nine competing scrapers is not a healthy ecosystem,
> it is nine teams paying for one missing endpoint.

This **refutes `3043-R2` as `legal` sealed it one pass ago** (*"tier follows
whether the obligant publishes a consultable SERVICE or only a TEXT"*) — on this
plane the service produced the poor tier and the text produced the rich one —
and it answers `legal`'s open question about whether the absorber class needs a
third category. **It does not: `3043-R1` covers it.** An insurer's schema is
written by a party that sells it, so its audience is one and its tier is zero —
which is exactly what `surety bond` (62 results, head a 1 ★ smart contract from
2018) and `fidelity bond insurance open source` (**`total_count: 0`**) measure.

### Gaps on this layer, measured not assumed

- **No permissive ISDA day-count library with traction.** The 27 ★ head is
  unlicensed; the licensed alternatives are 1-2 ★ each. Enumerated, not guessed.
- **No business-day calendar for any LATAM market except Brazil.** `calendario
  fiscal` and the Spanish-language queries returned one unlicensed repo
  (`4rozzas/calendario-fiscal`, pushed 2026-12-13). **Mexico, Colombia, Chile
  and Argentina were searched and have no open market calendar.**
- **No holiday calendar published BY any financial regulator as data.**
  ANBIMA's page, which nine repos scrape, **could not be read in this
  environment either** — `www.anbima.com.br` returns
  `connect_rejected, HTTP 403`. The redundancy finding rests on the nine
  repositories, not on the page; stated so the evidence is not overclaimed.

## The gap this KB named on 2026-11-09 is now closed

The prior revision ended with: *"There is no permissively-licensed open source
general-ledger or core-banking library with real traction in this set… the
honest answer after this pass is that Formance is the main candidate and its
license could not be verified. This is a genuine gap, not an omission."*
`repos/trending.md` carried it as **Unresolved**, blocked on license
verification, explicitly forwarded to the next pass.

**Resolved today: `formancehq/ledger` is MIT.** 1,083 bytes, canonical MIT text,
identical on `HEAD`, `main` and `master`. 1,482 stars, pushed 2026-11-21 — today.
`search/repositories` now also reports `MIT`.

**The gap was a measurement artefact, not a fact about the world.** The prior
pass probed `github.com/formancehq/ledger/blob/main/LICENSE` — a *web* path,
which this environment's proxy answers with 403/404 regardless of truth — and
correctly refused to guess. The fix is one channel change: probe
`raw.githubusercontent.com/<slug>/HEAD/LICENSE`, which discriminates 200 from
404 correctly. Any gap in any industry KB of the form "license could not be
verified" should be re-run against raw before it is believed.

Do not confuse it with **`formancehq/stack`** (533 stars, SPDX `NOASSERTION`,
pushed 2026-11-10), which is the broader distribution and a separate licensing
question. The ledger is the MIT part.

## Quant, risk, market data and ledgers — 11 verified permissive

| Repo | License | Stars | Last push | Role in a build |
|---|---|---|---|---|
| https://github.com/ranaroussi/yfinance | Apache-2.0 | 25,900 | active | Market data from Yahoo! Finance. Fastest path to a working price feed for a prototype; **not** a licensed data source for production |
| https://github.com/stefan-jansen/machine-learning-for-trading | MIT | 21,921 | 2026-11-18 | The reference ML-for-trading codebase: data sourcing, feature engineering, strategy evaluation, deep-learning and RL chapters as runnable notebooks. The teaching layer under every model in this KB |
| https://github.com/tigerbeetle/tigerbeetle | Apache-2.0 | 17,411 | 2026-11-11 | Financial transactions database built for mission-critical safety and performance. Double-entry primitives at high throughput — the ledger of record under a payments or wallet build |
| https://github.com/goldmansachs/gs-quant | Apache-2.0 | 14,000 | active | Python toolkit for quantitative finance from Goldman Sachs. Derivatives pricing, risk and portfolio analytics with institutional conventions |
| https://github.com/TA-Lib/ta-lib-python | BSD-2-Clause | 12,400 | active | Python wrapper for TA-Lib. 150+ technical indicators — the standard feature-generation layer for a trading model |
| https://github.com/lballabio/QuantLib | BSD-3-Clause | 7,700 | active | The reference open source library for derivatives pricing, term structures, curve bootstrapping and day-count conventions |
| https://github.com/robertmartin8/PyPortfolioOpt | MIT | 6,200 | active | Portfolio optimization: classical efficient frontier, Black-Litterman, Hierarchical Risk Parity |
| https://github.com/dcajasn/Riskfolio-Lib | BSD-3-Clause | 4,600 | active | Portfolio optimization with a much wider risk-measure set (CVaR, CDaR, drawdown-based) than PyPortfolioOpt |
| https://github.com/skfolio/skfolio | BSD-3-Clause | 2,600 | active | Portfolio optimization, factor models and risk management built on scikit-learn — drops into an existing sklearn pipeline |
| https://github.com/stefan-jansen/zipline-reloaded | Apache-2.0 | 2,000 | active | Maintained fork of Zipline. **This is the backtesting engine to use**, not the original. Apache-2.0 re-verified byte-exact at 11,347 B after `search/repositories` falsely reported it missing |
| https://github.com/formancehq/ledger | MIT | 1,482 | 2026-11-21 | **Newly verified.** Programmable open source core ledger for fintech: a ledger *library and service* a team can embed, as opposed to TigerBeetle's storage engine or Fineract's full application. Closes the gap named above |

Eleven rows, all MIT / Apache-2.0 / BSD, all maintained.

## Compliance and fraud data tooling — new this pass

| Repo | License | Stars | Last push | Role in a build |
|---|---|---|---|---|
| https://github.com/SantanderAI/gen-fraud-graph | Apache-2.0 | 296 | 2026-10-01 | Synthetic fraud **graph** generator for benchmarking, published by Santander. Permissive, bank-authored, and it solves the first blocker on every AML engagement: you cannot test a fraud agent on real customer data. Generates the topology, not just rows |
| https://github.com/kingdee/lingee-bench | Apache-2.0 | 190 | 2026-11-06 | Enterprise benchmark that evaluates whether AI agents deliver business value, from Kingdee (China). APAC-authored; useful as an evaluation harness when a client asks for proof rather than a demo |

## Payments and compliance infrastructure — new 2026-11-22

The KB had pricing, risk, market data, backtesting and ledgers. It had **no
payments rails and no sanctions screening**, which is what an engagement at a
bank, a PSP or a wallet actually touches first. All five rows are Apache-2.0,
all were read byte-for-byte today, and four of the five were pushed this week.

| Repo | License | Stars | Last push | Role in a build |
|---|---|---|---|---|
| https://github.com/moov-io/watchman | Apache-2.0 | 524 | **2026-11-22** | **Sanctions and watchlist screening** against OFAC SDN, consolidated and non-SDN lists, EU and UK lists, with fuzzy name matching over an HTTP API. Pushed today. This is the piece of an AML stack that is hardest to justify building and easiest to drop in |
| https://github.com/moov-io/ach | Apache-2.0 | 572 | 2026-11-21 | Reader, writer and validator for **NACHA ACH files** — the US batch payment rail. Turns a format that is normally a vendor dependency into a library |
| https://github.com/moov-io/fed | Apache-2.0 | 131 | 2026-11-20 | Lookup service over the **FedACH and Fedwire participant directories**: routing number to institution, with search. The small unglamorous dependency every US payment build needs |
| https://github.com/blnkfinance/blnk | Apache-2.0 | 598 | 2026-11-18 | **Double-entry ledger for wallets, balances and reconciliation**, API-first. Sits between TigerBeetle (storage engine) and Fineract (full application) alongside `formancehq/ledger`, with wallet/multi-currency modelling as its emphasis |
| https://github.com/tazama-lf/frms-coe-lib | Apache-2.0 | 5 | 2026-11-01 | Shared library of the Tazama fraud-risk platform (see `verticals/solutions.md`): typed message contracts, database and NATS plumbing. Only interesting if you are building *into* Tazama, in which case it is mandatory |

**On `moov-io` as an organisation.** It is the main open source payments
ecosystem in the United States and it is permissive throughout. One caution
measured on 2026-11-22: **`moov-io/iso20022` is ARCHIVED** (78 stars, last push
2023-01-12).

> **Correction, same day, pass 4.** The sentence that followed this measurement
> in the pass-3 revision — *"the one Moov repo you would most want is the one
> that is frozen. Do not start an ISO 20022 build there."* — was withdrawn
> within the day. The archive fact is correct; the conclusion drawn from it was
> not. See **The payment message layer** below. `moov-io` itself is much larger
> than the four repos listed above: `moov-io/iso8583` (539 stars, pushed
> 2026-11-22) and `moov-io/paygate` (133) were never in this KB.

### Byte-checksum refinement — whitespace, measured

`repos/trending.md` and `agents/top.md` carry a byte-count checksum for licence
identification (MIT ≈ 1.05–1.1 kB, Apache-2.0 ≈ 11,358 B with appendix /
10,173 B without). Two rows this pass sat **34 bytes under** canonical Apache
and would have been flagged: `x402-foundation/x402` and `coinbase/x402`, both
11,324 B.

Diffed against a known-canonical file (`moov-io/watchman`, 11,357 B) with
leading whitespace normalised, **the difference is zero**. The 33–34 bytes are
leading indentation on the heading lines, nothing else; both grants are
verbatim Apache-2.0.

**Rule change:** a byte count within ~50 B of a canonical length is a
*whitespace* question, not a licence question, and the comparison that settles
it is `diff <(sed 's/^[[:space:]]*//' candidate) canonical`. Reserve the
"appended terms" reading — the NVIDIA case recorded in the gaming KB — for
counts that are **above** canonical, where bytes have genuinely been added.
Three byte-count sizes now have three different meanings: below canonical means
whitespace, above canonical means added terms, far below canonical (≈400–800 B)
means a grant by reference or, as with `visa/trusted-agent-protocol`, no grant
at all.

## The payment message layer — a dead end this KB wrote, reopened the same day

**This is the third consecutive finding of the same shape, and the first time
this KB made the error itself rather than inheriting it.**

One section above, this file celebrates closing its largest named gap by
discovering that the AML platform it said did not exist was filed under
*financial crime risk management*. Eleven hours later, the same pass's own
conclusion — *"Do not start an ISO 20022 build there"* — was found to generalise
one archived repository into a dead category.

ISO 20022 tooling is not scarce, frozen or immature. It is mature, permissive,
actively maintained, and it is filed **under the names of the messages**
(`pain.001`, `camt.053`, `pacs.008`, `MT940`, `BAI2`) rather than under the name
of the standard. This is the P31 rule from the legal KB — *the industry word is
a filter, not a clarification* — confirmed in a fourth industry: `ISO 20022
agent LLM` returns **1** repository worldwide, while `camt.053` returns **154**
and `pain.001` returns **223**.

Every row below was verified on 2026-11-22: existence by `git ls-remote`,
licence read byte-for-byte from `raw.githubusercontent.com`, metadata by
`search/repositories`. **0 of 14 archived.**

| Repo | License (bytes read) | Stars | Last push | Role in a build |
|---|---|---|---|---|
| https://github.com/prowide/prowide-iso20022 | Apache-2.0 (11,357) | 240 | 2026-11-20 | **The direct replacement for the archived Moov repo.** Business model and parser for *all* ISO 20022 message definitions. Java, 99 forks, pushed two days ago. This single row retires the "do not start here" verdict |
| https://github.com/moov-io/iso8583 | Apache-2.0 (10,243) | 539 | **2026-11-22** | **The card rail**, and the single largest absence this census found. Marshal and unmarshal ISO 8583 — the message format behind card authorisation everywhere. Pushed today, 168 forks |
| https://github.com/moov-io/iso8583-connection | Apache-2.0 (10,246) | 121 | 2026-11-20 | Connection handling for ISO 8583: binary framing, message matching, idle handling. The part teams underestimate after the codec works |
| https://github.com/moov-io/paygate | Apache-2.0 (11,357) | 133 | 2026-11-20 | ACH origination as a RESTful service, so the application never learns the NACHA file layout. The service-shaped companion to `moov-io/ach` |
| https://github.com/sebastienrousseau/bankstatementparser | **Apache-2.0 OR MIT** (dual) | 64 | 2026-11-18 | One parser across **CAMT, pain.001, MT940/MT942, OFX/QFX, BAI2, CSV and PDF**. The broadest single-dependency answer to "ingest whatever the bank sends" |
| https://github.com/sebastienrousseau/pain001 | Apache-2.0 (11,061) | 49 | 2026-11-18 | Generates **and validates** pain.001 v03–v12 and pain.008 from CSV, SQLite or JSON — credit-transfer and direct-debit *initiation* files |
| https://github.com/sebastienrousseau/askiso | Apache-2.0 (10,173) | 1 | 2026-11-19 | Validator, linter and converter for pacs.008, pain.001 and camt.053 against the schemas. New and unproven; listed because validation-as-a-step is the scarce piece |
| https://github.com/sebastienrousseau/bankstatementparser-mcp | Apache-2.0 (10,287) | 3 | 2026-11-18 | The same parser exposed **as an MCP server** — the shortest path from a bank file to an agent that can read it |
| https://github.com/wolph/mt940 | BSD-3-Clause (1,490) | 106 | 2026-11-16 | MT940 statement parser, Python, 58 forks. Twelve years old and pushed last week |
| https://github.com/viafintech/camt_parser | MIT (1,082) | 23 | 2026-11-11 | camt.052 / camt.053 / camt.054 parser, Ruby, by viafintech GmbH (Berlin) |
| https://github.com/ministryofjustice/bai2 | MIT (1,128) | 30 | 2026-03-01 | **BAI2** parser and writer, Python. Copyright **HM Government (Ministry of Justice Digital & Technology)** — a government department maintaining a bank-file parser in the open, which is a provenance argument a bank's procurement team understands |
| https://github.com/inisos/bank4j | MIT (1,076) | 20 | 2026-06-13 | Generates ISO 20022 payment-initiation XML, with IBAN and BIC validation. Java |
| https://github.com/RiverFinancial/nacha | Apache-2.0 (11,357) | 18 | 2026-03-12 | NACHA file generation and parsing in Elixir, for a stack that is not Go |
| https://github.com/quickfix-j/quickfixj | **Custom — see note** (2,096) | 1,161 | **2026-11-22** | The de-facto open FIX engine: 679 forks, pushed today. Securities-side counterpart to everything above. **Its licence is not Apache or MIT — read the note before shipping** |

### Why this layer is worth more than its star counts

The whole table is ~2,700 stars, less than a fiftieth of what this KB's trading
agents carry. It is also the layer where a bank's **money and its regulatory
exposure actually move**, and the Cambridge CCAF 2026 survey puts the ratio
plainly: **four of the top five AI use cases in financial services are
back-office functions.** A KB whose discovery metric is star counts will
systematically under-weight exactly the work the client is funding.

These repos are also *deterministic components*, which is their second
advantage. A pain.001 either validates against the schema or it does not. That
makes them the correct substrate for the `MODELS READ, RULES DECIDE` rule this
KB family inherited from the legal pass: the agent interprets the exception, the
parser decides the format, and nothing about the decision is probabilistic.

### Two licence tiers this KB had not catalogued

`intel/trends.md` §14 records five tiers of licence evidence. Two more were
measured this pass, both on high-traction repositories, and both invisible to
GitHub's classifier (it reports `NOASSERTION` for each):

**Tier 6 — a specification licence, not a software licence.**
`finos/common-domain-model` (296 stars, 142 forks) ships a 16,142-byte
**Community Specification License 1.0**. It is a standards-body instrument with
patent and contribution commitments, written for a *specification*. It is not
OSI-approved and does not read like a code grant. Treat an implementation of the
spec and a copy of the spec as two different legal objects.

**Tier 7 — permissive with an advertising obligation.**
`quickfix-j/quickfixj` (1,161 stars, pushed today) ships the 2,096-byte
**QuickFIX Software License, Version 1.0**. It is BSD-4-clause-shaped, and
clause 3 is the one that matters commercially:

> *"The end-user documentation included with the redistribution, if any, must
> include the following acknowledgment: 'This product includes software
> developed by quickfixengine.org'"*

Clauses 4 and 5 further forbid using the QuickFIX name to endorse a derived
product or calling a derived product "QuickFIX". **Nothing here blocks
commercial use**, but it is not the drop-in that "permissive" implies: it adds a
documentation deliverable to every client handover and it is the classic
GPL-incompatible advertising clause. A KB row reading "QuickFIX/J, permissive"
would be true and would still have set a delivery team up to miss an obligation.

**Both tiers share one lesson:** `NOASSERTION` is not a licence finding, it is
the classifier declining to answer. Every `NOASSERTION` row in every industry KB
needs the file opened.

## Flagged — real repos, but do not start here

| Repo | License | Stars | Why flagged |
|---|---|---|---|
| https://github.com/freqtrade/freqtrade | **GPL-3.0** | 57,113 | Very much alive (pushed 2026-11-19) and the largest crypto trading bot in open source, with 50+ exchange integrations. **GPL-3.0 makes it a licensing decision, not a default**: fine for a self-hosted client deployment, a problem for a proprietary derivative. Ranked by stars it would be the second-largest asset in this KB, which is exactly why its license needs stating loudly |
| https://github.com/stefanoamorelli/sec-edgar-mcp | **AGPL-3.0** | 388 | MCP server that lets agents read SEC filings directly — functionally the cleanest US-filings grounding tool found. AGPL reaches across the network boundary, so hosting it as a service for a client triggers source obligations. Note the slug: `sec-edgar/sec-edgar-mcp` does **not** exist |
| https://github.com/google/tf-quant-finance | Apache-2.0 | 5,600 | **ARCHIVED.** "This library is no longer maintained and has been archived." A 2026-07-02 revision of this KB listed it as the top foundational repo; that recommendation stays withdrawn |
| https://github.com/quantopian/zipline | Apache-2.0 | 20,200 | **Effectively stale.** README says it "is not a community-led project" and maintainers "may not attend to your pull request, issue, or direct mention in months, or even years." Install docs still target Python 2.7 / 3.5 / 3.6. Use `stefan-jansen/zipline-reloaded` |

## Still genuinely open — stated, not padded

- **~~No permissive, high-traction agentic AML/transaction-monitoring
  platform.~~ CLOSED 2026-11-22 — it exists and it is Apache-2.0.** The gap was
  real as *stated* and wrong as *searched*: the queries used "AML" and
  "transaction monitoring", and the platform that fills it calls itself a
  **financial crime risk management (FRMS)** system. **Tazama**
  (https://github.com/tazama-lf, a Linux Foundation project) is a complete
  real-time fraud and AML transaction-monitoring platform — rules engine,
  typology processor, case management, rule studio, Mojaloop adapter — under
  Apache-2.0, with 25+ repos pushed within the last week. Full write-up,
  including a licence-filing defect in three of its runtime repos, is in
  `verticals/solutions.md`. `jube-home/aml-fraud-transaction-monitoring`
  (AGPL-3.0, 116 stars) is no longer the only maintained option, and
  `moov-io/watchman` (Apache-2.0, above) covers the sanctions-screening half.
  **What stays open is traction, not licence:** Tazama's busiest repo has 57
  stars. This is now a "will the client accept a low-star LF project" decision,
  which is a completely different conversation from "nothing permissive exists".
- **No permissive SEPA or Pix payment-*initiation* agent — narrowed 2026-11-22
  (pass 4), and the narrowing is the useful part.** Reading is solved in both
  regions (BankMCP and the open-banking.io MCP for PSD2; the BACEN spec for
  Pix). The gap as previously written conflated two different things. **File
  construction is solved and permissive**: `sebastienrousseau/pain001`
  (Apache-2.0) and `inisos/bank4j` (MIT) both build valid pain.001
  initiation messages today. What is open is the **bank-connected** leg —
  authenticating to an ASPSP and submitting. That asymmetry is a product
  decision across the space rather than an accident: read-only is what a bank
  approves first. Stated this way the gap is a *fundable integration*, not a
  missing category.
- **No permissive Verification of Payee (VoP) implementation with traction —
  new, measured, and the strongest EMEA opening in this file.** VoP has been
  **mandatory for euro-area payment service providers since 9 October 2025**
  under the Instant Payments Regulation: a payee name-match returned within five
  seconds, on standard *and* instant transfers. A `verification of payee VoP
  SEPA` search returns **`total_count: 2` worldwide** —
  `softvasco/payee-match` (MIT, 1,068 B, 0 stars, pushed 2026-11-21, .NET, EPC
  VOP scheme, explainable close-match handling) and
  `untitledfinancial/dpx-compliance-public` (BSD-3-Clause, 0 stars). A
  compliance obligation already in force across the euro area, carrying a hard
  latency budget, with two zero-star repositories against it. Compare the AML
  gap that took three passes to close: this one is open **by measurement, in the
  direction that matters** — the demand is legally mandated and dated, and the
  supply is empty.

---
*Re-verified and extended 2026-11-22 **pass 4** (same-day pass 3; prior passes
2026-11-21, 2026-11-09). Pass 3 added a payments-and-compliance infrastructure
tier (5 permissive rows) and closed the AML/transaction-monitoring gap with
Tazama. **Pass 4 reopened pass 3's own ISO 20022 dead end** — 14 permissive
message-layer rows, 0 archived, every licence read by bytes — catalogued licence
evidence tiers 6 and 7 (Community Specification License; QuickFIX advertising
clause), narrowed the SEPA-initiation gap to its bank-connected leg, and opened
a new measured gap on Verification of Payee.*

---

## The servicing and reporting backbone — new 2026-11-22 (pass 5)

Passes 3 and 4 catalogued the rails that **carry** money: ACH, ISO 8583,
ISO 20022, Pix, `pain.001`, `camt.053`. This pass catalogues the plane where
money is **disputed, reported and booked** — and it was empty. A term census
across all eight files before this pass:

| Term | Occurrences before this pass |
|---|---|
| `chargeback` | 0 |
| `general ledger` | 0 |
| `accounts payable` / `accounts receivable` | 0 / 0 |
| `three-way` match | 0 |
| `dunning` | 0 |
| `loan servicing` / `mortgage` | 0 / 0 |
| `interchange` / `card issuing` / `EMV` / `tokeniz` | 0 / 0 / 0 / 0 |
| `CECL` / `IFRS 9` / `stress test` | 0 / 0 / 0 |
| `cash forecast` / `FP&A` | 0 / 0 |
| `XBRL` | 1 (prose, no repo) |

Twelve zeroes. This is the fourth consecutive pass in this KB, and the fifth
across the KB family, to find that **the catalogue was built from the
vocabulary of the product and never from the vocabulary of the client's
ledger.** The remedy each time is the same and costs one pass.

### Moov's unlisted two-thirds — twelve Apache-2.0 repos, all live

`moov-io` has 60 repositories. Before this pass the KB listed seven of them.
Every repo below is Apache-2.0, byte-verified, **not archived**, and pushed
within the last four days.

| Repo | License | Stars | Forks | Last push | What it is |
|---|---|---|---|---|---|
| https://github.com/moov-io/metro2 | Apache-2.0 | 130 | 59 | 2026-11-22 | **Metro 2 consumer credit-history reporting.** The file format every US lender must send to Equifax/Experian/TransUnion. FCRA accuracy liability attaches to this file |
| https://github.com/moov-io/fincen | Apache-2.0 | 36 | 20 | 2026-11-20 | **FinCEN BSA E-Filing forms.** SAR and CTR construction — the filing end of every AML programme this KB already covers on the detection end |
| https://github.com/moov-io/imagecashletter | Apache-2.0 | 78 | 64 | 2026-11-20 | X9 Image Cash Letter / Check 21. Cheques are not dead in US commercial banking |
| https://github.com/moov-io/bai2 | Apache-2.0 | 27 | 12 | 2026-11-20 | BAI2 and X9.121 BTR3 cash-management balance reporting — reader, writer **and validator**. The corporate-treasury statement format |
| https://github.com/moov-io/x12 | Apache-2.0 | 23 | 8 | 2026-11-21 | ASC X12 EDI reader/writer. Remittance advice (820/835) and enrolment |
| https://github.com/moov-io/achgateway | Apache-2.0 | 86 | 49 | 2026-11-22 | Distributed, fault-tolerant ACH operations gateway — the service layer above `moov-io/ach` |
| https://github.com/moov-io/ach-test-harness | Apache-2.0 | 17 | 11 | 2026-11-20 | **Programmatic ACH returns, NOC/corrections and reconciliation scenarios.** A test rig for the failure paths, which is where servicing agents actually break |
| https://github.com/moov-io/rtp20022 | Apache-2.0 | 90 | 17 | 2026-11-20 | ISO 20022 for TCH Real Time Payments, in Go. **Live, 90 stars** |
| https://github.com/moov-io/fedwire20022 | Apache-2.0 | 12 | 9 | 2026-11-21 | ISO 20022 Fedwire. Supersedes `moov-io/wire` (archived — the FAIM format was deprecated July 2025) |
| https://github.com/moov-io/pinblock | Apache-2.0 | 17 | 9 | 2026-11-21 | PIN block management and security — ISO 9564 |
| https://github.com/moov-io/dukpt | Apache-2.0 | 17 | 11 | 2026-11-20 | ANSI X9.24 DUKPT key management. With `pinblock` and `iso8583`, this is the card-acceptance cryptography plane |
| https://github.com/moov-io/cadeft | Apache-2.0 | 11 | 6 | 2026-11-20 | **Canadian Payments Association CPA-005, 1464-byte EFT file** |

### Canada: the twice-measured gap, closed

`intel/market.md` records Canada as a gap searched across two passes that
"produced ~nothing both times", with the instruction to target OSFI by name.
The instruction was right about the method and wrong about the layer: the
Canadian asset is not a regulator document, it is `moov-io/cadeft`, a
**parser for the CPA-005 EFT file every Canadian direct-deposit and
pre-authorised-debit batch is written in.** It has 11 stars, so no regional
query would ever surface it; it is reachable only by enumerating an org that
the KB already trusted for one repo in seven.

**Generalisable:** when a region has been searched twice and returned nothing,
stop searching by region and **enumerate the orgs the KB already cites.** A
national payment format is maintained by whoever maintains the other national
payment formats, not by someone who tags their repo with the country.

### `moov-io/fincen` and the zero-result trap, measured a third time

Two functional queries run this pass:

| Query | `total_count` |
|---|---|
| `BSA SAR suspicious activity report filing` | **0** |
| `chart of accounts agent LLM posting` | **0** |

A zero that looks like proof the category does not exist. `moov-io/fincen`
builds **exactly** BSA E-Filing forms, has 36 stars and was pushed two days
ago. It is invisible to the query because a library that implements FinCEN
forms is named after the agency, not after the sentence a consultant would
write. This is the same failure the legal KB published as P31 (`LEDES legal
billing` = 6 results and excludes the only usable asset) and it has now been
measured in a second industry.

**Single-digit `total_count` is a symptom of a bad query far more often than
evidence of an empty category.** Before writing down "measured gap", re-run as
`{standard-or-agency-name} + {artefact noun}`: `FinCEN form`, `Metro 2
report`, `BAI2 statement`, `X12 remittance`.

## The ledger and books tier — new 2026-11-22 (pass 5)

The KB had transaction ledgers (`tigerbeetle`, `formancehq/ledger`,
`blnkfinance/blnk`). It had no **accounting** ledger — the double-entry book
of record with a chart of accounts, which is what every reconciliation,
close and audit agent has to post into.

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| https://github.com/ledger/ledger | **BSD-3-Clause** | 6,078 | 2026-11-21 | The original plain-text double-entry engine, C++. See the licence correction below |
| https://github.com/bex-co/beancount-io | MIT | 748 | 2026-11-22 | Plain-text double-entry, MIT at 1,078 B. Readme positions it explicitly for **AI agents** as well as humans — a text-file book of record is trivially diffable, reviewable and git-versioned, which is the audit trail an agent needs by construction |
| https://github.com/zhang-accounting/zhang | Apache-2.0 | 200 | 2026-11-22 | Beancount-compatible double-entry in Rust, with a server and web UI. Apache-2.0 verified at 11,357 B |
| https://github.com/manusimidt/py-xbrl | GPL-3.0 | 154 | 2026-11-09 | XBRL/iXBRL parser. **GPL-3.0 at 35,148 B — a licensing decision, not a default.** Listed because it is the most capable parser in the category, not because it is safe to vendor |

### Licence correction — `ledger/ledger` is BSD-3-Clause, not unlicensed

GitHub reports `NOASSERTION` for a 6,078-star repository. The file is at
`LICENSE.md`, 1,492 B, and opens:

> `Copyright (c) 2003-2025, John Wiegley.  All rights reserved.`
> `Redistribution and use in source and binary forms, with or without`
> `modification, are permitted provided that the following conditions are met:`

That is verbatim BSD-3-Clause, inside the 1.5 kB BSD band this KB already
records. **Fully permissive and usable.** This is the fourth consecutive pass
in which `NOASSERTION` resolved to a genuine permissive grant, and the first
in which the cause was simply the `.md` extension on the filename.

### The byte-count rule this KB published yesterday is wrong — use line count

`repos/foundations.md` (pass 4) sets: *"Apache-2.0 ≈ 11,358 B with appendix /
10,173 B without"*, and *"a byte count within ~50 B of a canonical length is a
whitespace question"*. Two repos found this pass break it:

| Repo | LICENSE bytes | Lines | `APPENDIX` present? | Truth |
|---|---|---|---|---|
| `moov-io/fincen` | 10,246 | **201** | **yes** | Full Apache-2.0, left-aligned |
| `moov-io/pinblock` | 10,246 | **201** | **yes** | Full Apache-2.0, left-aligned |
| `ajtgjmdjp/edinet-mcp` | 10,179 | **176** | **no** | Apache-2.0 with the appendix removed |
| `moov-io/metro2` | 11,357 | 201 | yes | Full Apache-2.0, canonical indentation |

`fincen` at 10,246 B sits **67 bytes** from `edinet-mcp` at 10,179 B. Under
the published rule both read as "Apache without appendix" — and the ~1,100 B
gap from canonical is far outside the ±50 B whitespace tolerance, so
`fincen` would instead have been flagged as a suspect or truncated grant and
the asset demoted. It is a complete, verbatim Apache-2.0; the entire 1,111 B
difference is the leading indentation on 201 lines.

**Rule change, and it is cheaper than the one it replaces:** identify a
licence by **line count plus a marker grep**, not by bytes. Line count is
invariant to indentation; byte count is not.

| Licence | Lines | Marker to grep |
|---|---|---|
| MIT | **21** | `Permission is hereby granted, free of charge` |
| Apache-2.0, full | **201** | `APPENDIX: How to apply the Apache License` |
| Apache-2.0, appendix stripped | **176** | `Licensed under the Apache License` and no `APPENDIX` |
| BSD-3-Clause | ~28 | `Redistribution and use in source and binary forms` |
| LGPL-3.0 | **187** | `GNU LESSER GENERAL PUBLIC LICENSE` |
| GPL-3.0 | ~674 | `GNU GENERAL PUBLIC LICENSE` + `Version 3` |
| AGPL-3.0 | ~661 | `GNU AFFERO GENERAL PUBLIC LICENSE` |

Measured this pass: MIT = 21 lines in 3 of 3 readings across unrelated repos
(1,067 / 1,071 / 1,078 B — a 11 B spread). Apache full = 201 lines in 4 of 4
(10,246 / 11,357 / 11,357 / 11,444 B — a **1,198 B** spread, 11.7%). The byte
count varies by two orders of magnitude more than the line count does.

Byte counts keep their one remaining job: a count **above** canonical means
text was added, and that text must be read.

**Copy this correction to every industry KB.** Pattern 9 (the licence-hygiene
CI gate) ships the byte-band logic as a runnable script in eight KBs; the
band check should become a line check with a marker grep. The failure mode it
prevents is the expensive direction — silently dropping a genuinely permissive
asset.

## Regulatory and statutory reporting — new 2026-11-22 (pass 5)

Filing is the one agent workload with a **hard external deadline, a machine-checkable
output and a named regulator** — the strongest possible shape for a first
engagement, and the KB had one prose mention of XBRL and no repo.

| Repo | License | Stars | Last push | Region | Note |
|---|---|---|---|---|---|
| https://github.com/kanedata/ixbrl-parse | MIT | 72 | 2026-10-16 | EMEA | iXBRL extraction in Python. The format UK statutory accounts are filed to Companies House and HMRC in |
| https://github.com/matthelmer/edinet-tools | MIT | 59 | 2026-10-13 | APAC | Japan's EDINET disclosures, **42 document types parsed as typed Python objects** |
| https://github.com/ajtgjmdjp/edinet-mcp | Apache-2.0 | 20 | 2026-10-26 | APAC | EDINET XBRL parser **and MCP server** — a Japanese filing corpus already wired for agents |
| https://github.com/josemmo/einvoicing | MIT | 180 | 2026-11-07 | EMEA | Read and create **EN 16931**-compliant European electronic invoices. MIT at 1,124 B |
| https://github.com/num-num/ubl-invoice | MIT | 143 | 2026-11-03 | EMEA | UBL and **Peppol BIS** documents in PHP. MIT at 1,070 B |
| https://github.com/SimansoftMZ/SAF-T | MIT | 8 | 2026-10-19 | EMEA | .NET generator for SAF-T (Standard Audit File for Tax). Mozambique/Portugal lineage; the OECD format adopted across Portugal, Poland, Norway, Angola |
| https://github.com/arnobotha/IFRS9-SICR-Definitions-Logit | MIT | 8 | 2026-01-22 | EMEA | R codebase behind a peer-reviewed article on defining SICR events under IFRS 9. **Research code, not a product** — the only permissive IFRS 9 asset found |

### `OpenPeppol/peppol-bis-invoice-3` — licence not determinable, stated as such

158 stars, 5.2 MB, pushed 2026-11-06, `git ls-remote` resolves. Every root-path
probe returns 404 across `master`, `main`, `release-3` and `gh-pages`:
`README.md`, `readme.md`, `index.md`, `LICENSE`, `LICENSE.md`, `LICENCE`,
`license.txt`, `NOTICE`.

Under this KB's own rule, absence is "measured" only when a control file in the
same repo returns 200. **No control file returned 200, so absence is not
measured** — and this is a fifth channel defect worth recording: when a
repository keeps no files at its root, `raw.githubusercontent.com` cannot
distinguish "no licence file" from "nothing at this path". Treat as the
normative Peppol BIS 3 specification, **read-only, do not vendor**; build
against `josemmo/einvoicing` or `num-num/ubl-invoice`, both of which carry a
filed MIT licence.

### The measured gap: LATAM's accounting plane

Searched this pass with the region's own vocabulary, not translated US terms:

| Query | `total_count` | Best result |
|---|---|---|
| `SPED ECD contabil` | 6 | `nfephp-org/sped-ecd` — **LGPL-3.0** (8,851 B / 187 lines, GitHub said `NOASSERTION`), 4 stars, last push 2024-07-01 |
| `contabilidad electronica SAT XML` | 3 | `albertotrece/sat` — GPL-2.0, 19 stars, last push **2015** |

**This is an informed gap, and it is the inverse of the region's payments
picture.** LATAM is the best-tooled region in this KB for payment rails —
`bacen/pix-api` is a central bank's own spec repo at 3,010 stars, and the
CNAB/boleto layer is live. For the *accounting* file the same company must
file — Brazil's SPED/ECD, Mexico's contabilidad electrónica — there is one
copyleft library two years stale and one abandoned in 2015. The mandate is
older and more universal than Pix; the open-source supply is absent.

Do not read this as "build a LATAM SPED parser". Read it with the EMEA rows
above: EN 16931, Peppol and SAF-T are **multi-country formats with one
implementation each**, which is why permissive libraries exist for them.
SPED and CFDI are single-country formats, so the addressable developer
population for a shared library is one country wide, and the work has gone
into commercial fiscal-emitter products instead. The same conclusion the
legal KB reached about porting LEDES to LATAM applies: **the format does not
transfer, the semantics do.**

---

## Pass 6 (2026-11-25) — FINOS enumerated, and the capital-markets message layer

This KB has cited "FINOS" 19 times across its files and **had never enumerated
the organisation.** `legend` and `perspective` appeared once each;
`FDC3`, `morphir`, `waltz`, `rune-dsl`, `tracdap` and `open-reg-tech-us-lcr`
appeared **zero** times. FINOS has **194 repositories**.

This is the `moov-io` lesson from pass 5 repeating exactly: that pass found
moov-io had 60 repos while the KB listed seven, and closed the gap by
enumerating the org rather than querying by topic. **Rule, now measured twice
in the same KB: when a KB cites an organisation by name, enumerate it. The
citation is evidence the org matters and evidence nobody has listed it.**

Channel note: `GET /orgs/{org}/repos` returns 403 in this session
("sessions are bound to their configured repositories"), but
`search/repositories?q=org:finos` works and paginates. That is the same channel
that rendered moov-io's 60 repos in pass 5.

### Foundational repositories added this pass — 12 rows, all verified

Existence by `git ls-remote`, licence by line count **and title line** (see the
pass-6 corrections in `agents/top.md`), metadata as of 2026-11-25.

| Repo | Licence | Stars | Pushed | Why it is foundational |
|---|---|---|---|---|
| https://github.com/finos/legend | Apache-2.0 | 1,558 | 2026-11-25 | Goldman Sachs' data modelling and governance platform, FINOS-hosted: model a financial domain once, generate the stores, APIs and lineage from the model |
| https://github.com/quickfix-j/quickfixj | QuickFIX Software License 1.0 (BSD-derived, 45 lines) | 1,161 | 2026-11-24 | The reference FIX engine on the JVM, actively committed. **Custom permissive licence — review before redistribution** |
| https://github.com/finos/architecture-as-code | Apache-2.0 | 471 | 2026-11-25 | Architecture expressed as a machine-checkable model (CALM schema) — lets a controls review run against the architecture, not a diagram of it |
| https://github.com/prowide/prowide-core | Apache-2.0 | 296 | 2026-11-19 | Model and parsers for **all** SWIFT MT (FIN) messages |
| https://github.com/prowide/prowide-iso20022 | Apache-2.0 | 240 | 2026-11-20 | Business model and parser for **all** ISO 20022 messages — the second implementation that makes a differential oracle possible |
| https://github.com/da4089/simplefix | MIT | 255 | 2026-06-01 | FIX protocol for Python — the pragmatic choice when the FIX work sits beside a Python analytics stack |
| https://github.com/finos/morphir | Apache-2.0 | 219 | 2026-11-25 | Business logic as a portable intermediate representation: write a rule once, generate it into several runtimes, and keep it readable by a reviewer |
| https://github.com/finos/TimeBase-CE | Apache-2.0 | 132 | 2026-11-25 | High-performance time-series store built for market data |
| https://github.com/finos/traderX | Apache-2.0 | 110 | 2026-11-25 | A complete reference trading application across many services — the realistic integration sandbox for a capital-markets agent |
| https://github.com/finos/vuu | Apache-2.0 | 63 | 2026-11-25 | View server + HTML5 UI for large, fast-updating tabular data — the blotter layer |
| https://github.com/finos/tracdap | Apache-2.0 | 58 | 2026-11-22 | Data and analytics platform **built for regulated environments**: immutable model/data versioning with reproducibility as a platform property, not a convention |
| https://github.com/finos/rune-dsl | Apache-2.0 | 50 | 2026-11-25 | Grammar and code generators behind the ISDA CDM — **this** is the code, the 297-star `common-domain-model` is the specification |

### `finos/tracdap` is the repo this KB has been describing for three passes without naming

Pass 5 concluded that NA, EMEA and APAC arrive at an AI assurance deficit by
three different routes and converge on **one deliverable: a control and
evidence layer**. It then had nothing permissive to point at.

`tracdap` is that thing, Apache-2.0, pushed three days ago: a platform whose
design premise is that in a regulated environment every model run must be
reproducible from immutable, versioned inputs. The evidence is produced by the
platform rather than assembled afterwards by whoever is preparing for the
examiner. For an engagement whose sale is "we can show the regulator how this
decision was reached", starting here is a materially shorter path than building
lineage onto a general ML stack.

Pair it with `finos/morphir` for the rule itself and the combination answers
both halves of a model-risk question: *what was the rule* (a readable IR, not
Python someone has to trust) and *what exactly ran* (an immutable, versioned
execution record).

### Regulation as code — and a real repo behind it

`finos/open-reg-tech-us-lcr` (Apache-2.0, 17★, pushed 2026-10-30) is the **US
Liquidity Coverage Ratio expressed as executable code** in Morphir. This is
the thing the phrase "regulation as code" usually gestures at without a
repository attached — searching `regulation as code Morphir` returns exactly
**one** result, an unlicensed workshop repo, so this plane is invisible to
topic queries and only reachable by enumerating FINOS.

Place it carefully. 17 stars and 23 forks is a **reference implementation**,
not a dependency: note that forks exceed stars, which is the signature of a
repo people copy and adapt rather than import. That is the correct way to use
it — read how a named US regulation is decomposed into testable functions,
then do the same for the client's rule under the client's data.

Contrast with what the open market offers for the same job: `Basel capital
calculation` returns 13 results whose best is a 4-star 2019 project;
`liquidity coverage ratio` returns 19 whose best permissive entry has 1 star.
The only serious permissive artefact in the regulatory-calculation plane is the
one inside a foundation.

### Counterparty identity — the reference-data layer the KB was missing

Every one of this KB's reconciliation, screening and reporting patterns needs
to answer "who is this counterparty", and the KB had no entry for it.

| Repo | Licence | Stars | Pushed | Role |
|---|---|---|---|---|
| https://github.com/WebOfTrust/vLEI | Apache-2.0 | 40 | 2026-10-15 | Open specifications for GLEIF's verifiable LEI — cryptographically verifiable legal-entity identity |
| https://github.com/ggravlingen/pygleif | MIT | 23 | 2026-11-24 | Python client for the GLEIF LEI register |
| https://github.com/opensanctions/followthemoney | MIT | 122 | 2026-11-20 | The entity/relationship data model underneath the whole OpenSanctions stack — usable on its own as a counterparty graph schema |
| https://github.com/opensanctions/nomenklatura | MIT | 274 | 2026-11-24 | Entity resolution and deduplication across FollowTheMoney streams |
| https://github.com/opensanctions/rigour | MIT | 74 | 2026-11-23 | Cleaning and validation for names, languages and identifiers — the unglamorous layer every screening false-positive traces back to |

The LEI is a **many-to-many identifier by construction** — issued by one body,
consumed by every counterparty — and the law in `agents/top.md` predicts
permissive tooling for it. It is there. Meanwhile `entity resolution KYC`
returns 10 results of which the two most complete are **AGPL-3.0** and the rest
are zero-star coursework: the *judgement* layer above the identifier is empty
again, exactly as predicted.

**Licence discipline, restated because this is where it bites:** every MIT row
in the OpenSanctions block covers **code only**. The data those tools load is
CC BY-NC 4.0 and parts of it cannot be licensed at all. See the data-trap
section in `agents/top.md`.

## Pass 7 (2026-11-25) — the actuarial method layer: an institutional ecosystem this KB had at zero

Census before research: `chainladder` 0, `casact` 0, `lifelib` 0, `actuarial` 1.
This is the largest single block of previously-unrecorded foundational code the
KB has added, and it is **not** a set of hobby projects — two of the four owners
are the profession's own bodies.

**Why it was missing:** every prior probe used the sector noun. None of these
repositories contains the word *insurance* in its name. See the naming rule in
`agents/top.md` pass 7.

### The owners, enumerated (the channel that worked: `search/repositories` with `org:`)

| Org | Repos | Dominant licence | Alive? |
|---|---|---|---|
| `casact` — **Casualty Actuarial Society** | 45 | **MPL-2.0** | Yes; flagship pushed 2026-11-23 |
| `JuliaActuary` | 16 | **MIT** | Yes; three repos pushed **2026-11-25**, the day of this pass |
| `lifelib-dev` | 12 | **MIT** | Yes; pushed 2026-11-23/24/25 |
| `actuarialopensource` | 18 | mostly **none** | No; newest push 2025-06-08 |

### P&C / general insurance — loss reserving and pricing

| Repo | Licence (read, title line + lines) | Stars | Last push | What it does |
|---|---|---|---|---|
| https://github.com/casact/chainladder-python | **MPL-2.0** (373 L, 16,724 B) | 292 | 2026-11-23 | The reference **loss-reserving** library: development triangles, chain ladder, Bornhuetter-Ferguson, Cape Cod, Mack and bootstrap stochastic reserving. Maintained by the Casualty Actuarial Society. This is the single most important repo added this pass |
| https://github.com/casact/FASLR | **GPL-3.0** (673 L, 35,130 B) | 60 | 2026-10-16 | Free Actuarial System for Loss Reserving — a GUI over the reserving workflow. **Strong copyleft: reference only** |
| https://github.com/casact/PCDM | **MPL-2.0** (373 L, 16,724 B) | 40 | 2022-06-22 | **Property & Casualty Data Model** — a published open data model for P&C. Dormant since 2022 but it is a *schema*, which ages far better than code |
| https://github.com/casact/tryangle | **MPL-2.0** (373 L, 16,724 B) | 30 | 2023-06-11 | Machine-learning reserving: automatic selection of development factors. Dormant |
| https://github.com/casact/reinspy | **MPL-2.0** (373 L, 16,724 B) | 9 | 2026-05-07 | **Reinsurance** structures in Python. Low stars, but it is the only maintained permissive reinsurance code found |
| https://github.com/casact/actsim | **Apache-2.0** (200 L, 11,341 B) | 11 | 2026-09-28 | Actuarial simulation. **The one fully permissive `casact` repo** — worth knowing when MPL is a procurement obstacle |
| https://github.com/casact/rp-bnn-claims | **MPL-2.0** (373 L, 16,724 B) | 17 | 2023-02-15 | Bayesian neural networks for individual claims reserving — CAS research paper code |
| https://github.com/mages/ChainLadder | **GPL (>= 2)**, declared in `DESCRIPTION`; **no `LICENSE` file** | 93 | 2026-08-13 | The original **R** chain-ladder package, on CRAN since 2008. Still maintained. Copyleft — **reference and oracle, not a dependency** |

### Life, annuity and mortality

| Repo | Licence (read) | Stars | Last push | What it does |
|---|---|---|---|---|
| https://github.com/lifelib-dev/lifelib | **MIT** (20 L, 1,074 B) | 229 | 2026-11-23 | Life actuarial models — savings, term life, annuity, universal life, plus economic and asset models. Built on `modelx`. **The most-starred permissive life-actuarial library** |
| https://github.com/franciscogarate/pyliferisk | **GPL-3.0** (673 L, 35,120 B) | 127 | 2026-11-11 | Life contingencies: commutation functions, annuities, assurances, from standard mortality tables. Actively maintained but **copyleft** |
| https://github.com/JuliaActuary/LifeContingencies.jl | **MIT** (26 L, 1,350 B) — API reports `NOASSERTION`; see the project-name cause in `agents/top.md` | 46 | 2026-10-30 | Life contingencies and insurance/annuity valuation in Julia |
| https://github.com/JuliaActuary/MortalityTables.jl | **MIT** (26 L, 1,349 B) — API reports `NOASSERTION` | 35 | 2026-10-25 | Standard **mortality and disability tables** with a common interface. The table-loading problem solved once |
| https://github.com/JuliaActuary/ActuaryUtilities.jl | **MIT** (18 L, 1,058 B) | 44 | **2026-11-25** | Duration, convexity, present value, IRR, risk measures. Pushed the day of this pass |
| https://github.com/JuliaActuary/FinanceModels.jl | **MIT** (20 L, 1,115 B) | 44 | **2026-11-25** | Yield curves, bootstrapping, discounting, asset modelling |
| https://github.com/JuliaActuary/EconomicScenarioGenerators.jl | **MIT** (20 L, 1,115 B) | 16 | 2026-10-25 | **Economic scenario generation** — the input every stochastic reserving and capital model needs, and the piece clients most often buy |
| https://github.com/JuliaActuary/ExperienceAnalysis.jl | **MIT** (20 L, 1,115 B) | 11 | 2026-10-25 | Exposure calculation for experience studies — the unglamorous step that decides whether a mortality study is correct |
| https://github.com/actuarialopensource/benchmarks | **MIT** (20 L, 1,087 B) | 16 | 2025-06-08 | Cross-implementation **benchmarks** of actuarial projections across Python/Julia/R/JAX. Dormant, but it is the nearest thing this plane has to a correctness oracle |

### The licence posture, stated plainly — it is not the MIT/Apache set

This KB's standing brief is to prefer MIT / Apache-2.0 / BSD. **The P&C
actuarial profession standardised on MPL-2.0**, and that is not a detail to
gloss:

- **MPL-2.0 is file-level copyleft.** Linking into a proprietary product is
  permitted; the obligation attaches to the **MPL-licensed files themselves** —
  modify one of those files and that file's source must be made available. It
  is materially weaker than GPL and materially stronger than MIT.
- **The practical consequence for an engagement:** `chainladder-python` can sit
  inside a commercial deliverable, provided the client's changes to
  *chainladder's own files* are published. **Wrap it, do not patch it** — call
  it across a boundary and keep client logic in separate, client-owned files,
  and the copyleft never reaches the client's IP. This is the same posture this
  KB already records for `openMF/web-app` in `verticals/solutions.md`.
- **The clean escape hatches, if counsel refuses MPL entirely:**
  `casact/actsim` (Apache-2.0), the whole of `JuliaActuary` (MIT) and
  `lifelib` (MIT). A **life** engagement can be done entirely under MIT. A
  **P&C reserving** engagement cannot avoid MPL without reimplementing chain
  ladder — which is a published method, so reimplementation is lawful and
  about two weeks of work, and `mages/ChainLadder` plus
  `actuarialopensource/benchmarks` give two independent oracles to test it
  against. **That is a real, costed choice to put in front of a client, not a
  blocker.**

### Pattern note — the differential oracle applies here, and better than usual

Pass 5's rule, *check whether a second permissive implementation exists before
writing a validator*, is satisfied twice over on this plane: chain-ladder
reserving exists in **Python (`casact/chainladder-python`, MPL-2.0)**, **R
(`mages/ChainLadder`, GPL)** and **Julia (`JuliaActuary/ChainLadder.jl`, MIT,
6 stars, dormant 2022)**, and `actuarialopensource/benchmarks` exists expressly
to compare them. Reserving is **arithmetic on a triangle** — given the same
triangle and the same method, the answers must agree to rounding. That makes it
one of the few judgment-adjacent workloads in this KB with a free correctness
oracle. See Pattern 22.

## Pass 8 (2026-11-25) — the SDMX layer: the inbound data format, and the licence is set by the institution

The plane: **SDMX (Statistical Data and Metadata eXchange, ISO 17369)** — the
published format in which central banks, statistical offices and
international financial institutions exchange macro and reference data. Every
IFRS 9 ECL scenario, every stress test, every treasury forecast and every
macro-grounded agent reads this data. The KB had **zero** rows on it.

### How big the installed base is, and which version matters

From the **BIS Irving Fisher Committee, IFC Report 17, "SDMX adoption and use
of open source tools"** (February 2025): SDMX is implemented by **about eight
tenths of respondents**, up from two thirds ten years earlier. An **SDMX Pulse**
newsletter (June 2026) breaks the versions down among central banks as
**SDMX 2.1 — 59%, SDMX 2.0 — 35%, SDMX 3.0 — 6%**, with around two thirds of
the rest planning to migrate to 3.0.

Two engineering consequences, and they point in opposite directions:

1. **Build against 2.1.** 94% of the installed base is on SDMX 2.x. The
   library to lead with is the one whose README says *"any SDMX 2.1 REST
   API"* — `ondata/opensdmx`. A 3.0-only client addresses 6% of publishers.
2. **The migration is the engagement.** Two thirds of non-adopters plan to move
   to 3.0, and `cyanheads/imf-mcp-server` is already SDMX 3.0 — ahead of the
   installed base. A client's 2.1→3.0 migration is a dated, scoped,
   machine-verifiable piece of work, which is exactly the shape this KB's
   pass-5 corollary says produces a defensible number in week one.

The IFC report figure is **February 2025** and the version split is a
**newsletter, not a survey** — both are cited here as what they are.

### Core SDMX libraries — 13 rows, all verified by `ls-remote` and licence read

| Repo | Licence (verified, method in `agents/top.md`) | ★ | Last push | Note |
|---|---|---|---|---|
| https://github.com/ondata/opensdmx | MIT (20 lines) | 58 | 2026-11-25 | **Lead with this.** Python CLI + library for *any* SDMX 2.1 REST API: Eurostat, ISTAT, OECD, ECB, World Bank |
| https://github.com/dr-leo/pandaSDMX | Apache-2.0 (176 lines) | 135 | **2023-12-28** | Most-starred Python SDMX client and **dormant ~2 years** — see successor below |
| https://github.com/khaeru/sdmx | Apache-2.0 (176 lines) | *unmeasured* | — | The live `sdmx1` package; successor to pandaSDMX. **Star count unmeasured — see channel note** |
| https://github.com/eblondel/rsdmx | **GPL (>= 2)** via `DESCRIPTION` | 111 | 2026-10-01 | Most-starred **R** SDMX reader, and **copyleft** — a deliverable that embeds it inherits GPL |
| https://github.com/amattioc/SDMX | **EUPL-1.2** (286 lines) | 99 | 2026-04-13 | "SDMX Connectors" — Java core with Excel/R/Python/MATLAB bindings. Copyleft |
| https://github.com/bis-med-it/pysdmx | Apache-2.0 (**14-line short-form**, BIS copyright) | 32 | 2026-11-25 | **The BIS's own** "opinionated Python SDMX library", pushed today |
| https://github.com/bis-med-it/sdmx-rest4js | Apache-2.0 (14-line short-form) | 16 | 2026-09-16 | JavaScript client for SDMX services |
| https://github.com/bis-med-it/gingado | Apache-2.0 (200 lines) | 41 | 2026-11-19 | BIS machine-learning library for economics and finance |
| https://github.com/bis-med-it/FMR-releases | Apache-2.0 (175 lines) | 4 | 2026-11-24 | Release channel for the **Fusion Metadata Registry** — see `verticals/solutions.md` |
| https://github.com/bis-med-it/sdmx-blockchain | Apache-2.0 (200 lines) | 3 | 2026-11-04 | Research: permissioned registry for SDMX metadata and restricted datasets |
| https://github.com/clojure-finance/ecbjure | Apache-2.0 (201 lines) | 20 | 2026-07-08 | ECB data from Clojure — FX, EURIBOR, €STR, HICP |
| https://github.com/worldbank/metadata-editor | MIT (20 lines) | 278 | 2026-11-20 | **World Bank**: edit, validate and manage DDI Codebook microdata metadata |
| https://github.com/sdmx-twg/sdmx-rest | **No licence file** (404 on 3 names × 3 refs) | 146 | 2026-09-11 | **The specification itself** — see the spec-licence note below |

### The per-publisher client layer, placed by region — 11 rows

This is the layer that makes the plane regionally actionable: one client per
statistical authority, and the licence is **the institution's, not the
language's**.

| Publisher | Repo | Licence (verified) | ★ | Last push | Region |
|---|---|---|---|---|---|
| Eurostat (community) | https://github.com/rOpenGov/eurostat | **BSD-2-Clause** (`DESCRIPTION`) | 257 | 2026-09-24 | EMEA |
| Eurostat (official) | https://github.com/eurostat/restatapi | **EUPL** (`DESCRIPTION`) | 36 | 2026-10-09 | EMEA |
| ILO (UN agency) | https://github.com/ilostat/Rilostat | **BSD-2-Clause** (`DESCRIPTION`) | 40 | 2026-11-24 | Global |
| OECD | https://github.com/expersso/OECD | **CC0** (`DESCRIPTION`) | 147 | 2025-08-08 | Global |
| INEGI (Mexico) | https://github.com/Eflores89/inegiR | **CC0** (`DESCRIPTION`) | 54 | 2026-10-15 | LATAM |
| Banco de México | https://github.com/Eflores89/banxicoR | **CC0** (`DESCRIPTION`) | 11 | 2026-10-15 | LATAM |
| ABS (Australia), R | https://github.com/MattCowgill/readabs | **MIT** (`DESCRIPTION`) | 114 | 2026-05-15 | APAC |
| ABS (Australia), Python | https://github.com/bpalmer4/readabs | MIT (20 lines) | 9 | 2026-11-24 | APAC |
| e-Stat (Japan), R | https://github.com/UchidaMizuki/jpstat | **MIT** (`DESCRIPTION`) | 15 | 2026-07-21 | APAC |
| e-Stat (Japan), R | https://github.com/yutannihilation/estatapi | **MIT** (`DESCRIPTION`) | 23 | **2020-04-12** | APAC — dormant, use `jpstat` |
| Banxico CEP (payments) | https://github.com/cuenca-mx/cep-python | MIT | 20 | 2026-09-22 | LATAM |

### The finding this plane produces: the licence is a function of the institution

Across the two tables above, grouped by owner:

| Institution | Licence posture | Usable by a studio? |
|---|---|---|
| **BIS** (Bank for International Settlements) | **Apache-2.0**, uniformly, across all 11 repos | **Yes, fully** |
| **World Bank** | **MIT** | **Yes, fully** |
| **ILO** (UN) | **BSD-2-Clause** | **Yes, fully** |
| **Eurostat** | **EUPL-1.1/1.2**, near-uniformly across 95 repos | **Copyleft — isolate it** |
| **SDMX-TWG** (the standards body) | **No licence at all** on the specifications | Map, not merchandise |
| Mexican agencies (community clients) | **CC0** — public domain | Yes, and freer than MIT |

**"It comes from a statistical authority" predicts nothing about the licence.**
Two international institutions headquartered 300 km apart — the BIS in Basel
and Eurostat in Luxembourg — have opposite defaults: Apache-2.0 against
EUPL-1.2. This is the legal KB's EMEA finding (*the state publishes code, MIT*)
split in two: **in the statistical layer the European Commission publishes
code under a European copyleft licence, while the bank for central banks
publishes under a US permissive one.** The practical rule is per-publisher
verification, every time, because the default varies by legal culture rather
than by sector, language or ecosystem.

**EUPL-1.2 deserves its own line**, being new to this KB. It is an OSI-approved
**copyleft** licence published by the European Commission in 23 languages, with
a compatibility list permitting relicensing to specified copyleft licences. It
is not MIT-equivalent and it is not a blocker either — it is a reciprocal
licence that has to be *architecturally isolated* exactly as pass 5's
Pattern 18 prescribes for country-specific format libraries: keep it out of the
core, behind an interface, so the obligation stays with the component.

**CC0 also deserves a caution.** `expersso/OECD`, `inegiR` and `banxicoR`
declare CC0 — a public-domain dedication, *freer* than MIT. It is unambiguously
usable, with one known gap relative to Apache-2.0: **CC0 contains no express
patent grant** (and explicitly does not license patent rights). For a data
client that is close to immaterial; it is worth a line in a client's
third-party register rather than a change of plan.

### The spec body publishes the standard and licenses nothing

`org:sdmx-twg` is 16 repositories holding the actual SDMX standard —
`sdmx-rest` (146★), `sdmx-json` (56★), `sdmx-ml` (13★), `sdmx-csv` (13★),
`sdmx-im` (the information model, 8★), `vtl` (15★) — and **every one reports no
licence**, confirmed by direct fetch across `main`/`master`/`develop`. The one
exception is `sdmx-twg/semver` (CC0-1.0), which is versioning guidance rather
than the standard.

This is pass 6's **spec ≠ code** class in its cleanest instance yet: the
specification repos are the most-starred things on the plane and are **not
software and not licensed**, while the implementations beside them (`pysdmx`,
`opensdmx`, `rsdmx`) are properly licensed software. It also means the plane's
most important asset — the SDMX standard — is readable at no cost and with no
membership, satisfying pass 7's third clause, which is precisely why the
implementation population is healthy.

> **Depend on `opensdmx` or `pysdmx`. Cite `sdmx-twg`. Never vendor it.**

### Channel note — `search/repositories` is not an existence oracle

`khaeru/sdmx` is the live successor to the dormant `pandaSDMX` (PyPI package
`sdmx1`, with a `conda-forge/sdmx1-feedstock` present and BSD-3 licensed).
`gh api search/repositories -f q='repo:khaeru/sdmx'` returns **`total_count:
0`**, while `git ls-remote` resolves the repository and
`raw.githubusercontent.com` serves its `LICENSE` (Apache-2.0, 176 lines,
10,173 B). **A `repo:` query returning zero does not mean the repository is
absent.** Its star count is recorded above as *unmeasured* rather than guessed.
This reinforces the standing channel rule: **`ls-remote` is the only reliable
existence channel**; `search/repositories` is a metadata channel that can be
silently incomplete.

---

## Pass 9 (2026-11-25) — the valuation stack, and the two repos that bridge a proprietary format

### The QuantLib stack — foundational, and absent from this KB until now

`QuantLib` appeared twice in prose across all eight files before this pass and
had no row anywhere. It is the single most widely depended-on open-source
library in financial services.

| Repo | Licence | ★ | Last push | Refs | Why it is foundational |
|---|---|---|---|---|---|
| https://github.com/lballabio/QuantLib | BSD-3-Clause (239-line `LICENSE.TXT`: 180-line copyright roster + verbatim 3-clause grant) | 7,804 | 2026-11-25 | 2,532 | Term structures, instruments, pricing engines, calibration, Monte Carlo. Latest tag `v1.44`. **Pushed to on the day of this pass** |
| https://github.com/lballabio/QuantLib-SWIG | same grant | 405 | 2026-11-25 | 826 | Official Python/Java/C#/R bindings — the only supported route for a non-C++ stack |
| https://github.com/OpenSourceRisk/Engine | Modified BSD (`license.txt`, 29 lines, 1,627 B) | 831 | 2026-09-15 | 248 | ORE: XVA, exposure simulation, sensitivities, capital analytics on top of QuantLib. 21 release tags, latest `v1.8.9.1` |
| https://github.com/OpenGamma/Strata | Apache-2.0 (`LICENSE.txt`, 201 lines, 11,357 B) | not measurable | tag `v2.9.4` | 3,029 | Java market-risk and analytics library. **Independent of QuantLib** — which is what makes a differential oracle possible |
| https://github.com/FinancePy-Org/FinancePy | **GPL-3.0** (673 lines, 35,148 B) | 3,239 | 2026-11-24 | 284 | Python derivatives pricing. Listed for completeness and **excluded from build-on**: copyleft |

**The licence spread in this plane is the whole decision.** Two BSD, one
Apache-2.0, one GPL-3.0 — and the GPL-3.0 one is the most convenient to install
(`pip install financepy`) and the second most starred. A team reaching for the
easiest import lands on copyleft. This is the clearest case in the KB for
running the Pattern 24 licence probe **before** the prototype, not after.

**`ORE` version numbering, measured, because the project's own communications
read like a conflict.** `opensourcerisk.org` and LSEG's posts describe "ORE
v15", "v16", "v17" and "the 15th release of Open Source Risk Engine", while the
repository's tags run `v1.8.6.1 … v1.8.9.1`. The repo carries **21 non-peeled
tags**, so the public numbering is a **release count, not a version string**.
Both readings are measured; no contradiction. Cite the tag when pinning a
dependency and the count never.

### `org:OpenSourceRisk` enumerated — snapshot 2026-11-25

Per the standing rule (when a plane looks thin, enumerate the org rather than
re-query the topic). Eight repos:

| Repo | Licence | ★ | Last push |
|---|---|---|---|
| `OpenSourceRisk/Engine` | Modified BSD | 831 | 2026-09-15 |
| `OpenSourceRisk/ORE-SWIG` | NOASSERTION | 60 | **2024-06-14** |
| `OpenSourceRisk/Dashboard` | NOASSERTION | 51 | **2016-11-14** |
| `OpenSourceRisk/Tools` | no licence file | 7 | 2025-02-23 |
| `OpenSourceRisk/QuantLib-SWIG` | NOASSERTION | 3 | 2026-09-11 |
| `OpenSourceRisk/explORE` | Apache-2.0 | 1 | 2026-02-19 |
| `OpenSourceRisk/QuantLibAddIn` | no licence file | 0 | 2026-10-12 |
| `OpenSourceRisk/OpenSourceRisk.github.io` | no licence file | 0 | 2026-09-15 |

**The useful negative: the Python binding is the stale part.** `ORE-SWIG` has
not been pushed since **2024-06-14** while `Engine` is current to September
2026. A Python-first engagement on ORE inherits an 18-month-old binding against
a moving C++ core. `lballabio/QuantLib-SWIG` (pushed the day of this pass) does
not have this problem — so **a Python ORE engagement is a binding-maintenance
commitment, and a Python QuantLib engagement is not.** That is a scoping fact
worth more than the star counts.

### The corporate-actions bridge — two MIT repos, three weeks old, and they prove the law

The ISO 15022 plane is empty (2 results, both 0★, both unlicensed, one dead
since 2017 — see `agents/top.md`). What exists instead is the **boundary**:

| Repo | Licence | ★ | Last push | What it does |
|---|---|---|---|---|
| https://github.com/roberts-rudzitis/mt564-bridge | MIT (20 lines, 1,073 B) | 1 | 2026-11-01 | **MT564 → ISO 20022 `seev.031` converter with XSD validation and conversion reports** |
| https://github.com/roberts-rudzitis/mt564-lens | MIT (20 lines, 1,073 B) | 1 | 2026-11-01 | Generator of **synthetic** SWIFT MT564 corporate-action messages — test fixtures without touching a live SWIFT feed |

Both resolve (2 refs each — single-author, single-branch, three weeks old).
**Recorded as design references and prototype seeds, not dependencies**, per
the maturity rule this KB applies to 0–1★ assets.

**Why they matter out of all proportion to one star each.** Open-source work on
a proprietary message format does not implement the format — it **converts out
of it into the published one**, and it builds its own fixtures because the real
messages cannot be redistributed either. That is clause 3 of this KB's law
observed in motion rather than inferred from a star count. For any custody or
asset-servicing engagement, the architectural implication is immediate: **do
not build on MT564; build on `seev.031` and treat MT564 as an inbound edge.**
The target format is published, has a schema, and can be validated in CI.

Also present and recorded for completeness:
`wdorninger/ddb_mt564-releases` (prebuilt DuckDB extension binaries for MT564,
no licence file, 2026-11-13) — **binaries without a licence, excluded.**

### EBA supervisory reporting — the plane `corep` could not find

| Repo | Licence | ★ | Last push | What it does |
|---|---|---|---|---|
| https://github.com/Meaningful-Data/xbridge | Apache-2.0 (200 lines, 11,356 B) | 10 | 2026-11-25 | **XBRL-XML → XBRL-CSV converter for EBA taxonomies** — the COREP/FINREP filing path. 129 refs |
| https://github.com/michelecirelli30-ai/eba-dpm-taxonomy-explorer | no licence file | 0 | 2026-11-23 | EBA Data Point Model and taxonomy explorer. Two days old, unlicensed — noted, not listed |
| https://github.com/bojaruniec/eba_taxonomy | MIT | 0 | 2026-08-10 | No description; 0★ |

`xbridge` was pushed at **16:34 UTC on the day of this pass**. At 10★ it is
invisible to every thematic query this KB has run, and it sits exactly on the
EBA's own 2026 migration from XBRL-XML to XBRL-CSV — a mandated format change
with a deterministic, machine-checkable output. **This is the best-shaped
EMEA filing asset found since `kanedata/ixbrl-parse`,** and it is placed under
EMEA in `intel/market.md`.

### Credit-scorecard libraries — the judgment plane that is not empty

| Repo | Licence | ★ | Last push | Refs |
|---|---|---|---|---|
| https://github.com/ShichenXie/scorecardpy | MIT | 814 | 2026-07-28 | 27 |
| https://github.com/guillermo-navas-palencia/optbinning | Apache-2.0 | 538 | 2026-11-22 | 194 |
| https://github.com/amphibian-dev/toad | MIT | 529 | 2026-06-16 | 112 |
| https://github.com/eddyzzl/marvis-risk-agent | MIT | 397 | 2026-11-10 | 129 |
| https://github.com/itlubber/scorecardpipeline | MIT | 266 | 2026-09-05 | 24 |
| https://github.com/jstephenj14/Monotonic-WOE-Binning-Algorithm | MIT | 118 | 2022-10-26 | 13 |
| https://github.com/boredbird/woe | MIT | 255 | **2019-10-29** | — |

Six live permissive implementations of the same judgment. **Three
independent ones (`optbinning`, `scorecardpy`, `toad`) make a differential
oracle possible on binning and WOE** — see `compose/patterns.md` Pattern 31.

### CBDC — permissive, Federal-Reserve-co-copyrighted, and dormant

| Repo | Licence | ★ | Last push |
|---|---|---|---|
| https://github.com/mit-dci/opencbdc-tx | MIT (`COPYING`, 21 lines, 1,139 B) | 931 | **2025-03-20** |
| https://github.com/mit-dci/opencbdc-tctl | NOASSERTION | 9 | **2024-08-08** |
| https://github.com/mit-dci/opencbdc-ui | NOASSERTION | 3 | **2024-09-03** |
| https://github.com/mit-dci/opencbdc-js | NOASSERTION | 2 | **2024-05-18** |
| https://github.com/mit-dci/terraform-aws-opencbdc-tctl | NOASSERTION | 7 | **2023-06-07** |

`opencbdc-tx`'s licence header reads *"Copyright (c) 2021 MIT (Digital Currency
Initiative) and the Federal Reserve"* — **an MIT grant co-held by a US central
bank**, which is a licence-provenance tier this KB has not recorded before
(pass 8's finding was that the institution sets the licence; here two
institutions co-set a permissive one).

**And the whole organisation is dormant.** Nothing in it has been pushed for
**20 months**; the satellites have been still for two years. 931★ on a
transaction processor for a hypothetical general-purpose CBDC, and no
maintenance. **Recorded as a reference architecture, explicitly not a
dependency.** For any CBDC or instant-settlement conversation it is the best
available public description of a two-phase-commit retail payment core — read
it, cite it, do not link it.

### Channel notes — unchanged except where stated

- `search/repositories` with `q='repo:<slug>'` and `q='org:<name>'`: **works**,
  and was again the channel that paid (eight ORE repos, twelve `lballabio`
  repos in two calls).
- **`OpenGamma` returns HTTP 422 for both `repo:` and `org:` queries** while
  `ls-remote` resolves 3,029 refs and `raw.githubusercontent.com` serves its
  licence. Sixth measured instance of a search false negative on a live repo.
  Strata's star count is recorded as **not measurable**, not guessed.
- `git ls-remote`: the only reliable existence channel. **27 of 28 new slugs
  resolved; the one that did not was `ultibi`, and it does not exist.**
- `raw.githubusercontent.com/<slug>/HEAD/<path>`: works. **Three new filename
  tiers this pass: `LICENSE.TXT`, `license.txt`, `COPYING`.** Add all three to
  every probe.
- `curl -sI github.com/<slug>`: **403 for everything, sixth consecutive pass.**

## Pass 10 (2026-11-28) — `org:os-climate` enumerated, and 71% of it is a graveyard

**The single most important measurement of this pass: of the 90 repositories in
`org:os-climate`, 64 are ARCHIVED and 26 are live.**

This estate is the financial sector's climate-analytics commons — FINOS-hosted
since the June 2024 merger — and this KB had never named a single repo in it.

### The tombstone problem: `pushed_at` pointed at the funeral

Twenty-odd os-climate repos share the exact push date **2026-07-10**, which on
a freshness sort looks like maintenance four months ago. It is not. A
depth-3 clone of `os-climate/ITR` returns:

```
2026-07-10 | Juan Estrella        | Merge pull request #610 from os-climate/archive-followup/mark-archived-...
2026-07-10 | pre-commit-ci[bot]   | Chore: pre-commit.ci automated update
2026-07-10 | Juan Estrella        | Mark repository as archived in README
```

**The push date *is* the archival commit.** This is a third dormancy class and
it is worse than the other two, because the signal inverts:

| Class | `pushed_at` vs mainline | What the freshness signal tells you |
|---|---|---|
| Plain abandonment | both old and they agree | Correct: it is dead |
| Divergence | `pushed_at` newer than mainline | Misleading: looks alive, mainline is stale |
| **Tombstone (new)** | `pushed_at` recent, and that commit is the archive notice | **Inverted: the freshest signal is proof of death** |

**NEW FLEET-WIDE RULE, and it is cheaper than every other liveness probe this
KB runs: query the `archived` field, and let it outrank `pushed_at`.**
`gh api -X GET search/repositories -f q='org:<org> archived:false'` costs one
call and one qualifier. A `pushed_at` sort ranks an archived repo **above** a
quietly-maintained one, so every freshness ranking this KB has ever produced
without the flag is suspect where an estate has been swept.

### What died — do not build on any of these

| Repo | Licence | ★ | Status |
|---|---|---|---|
| https://github.com/os-climate/ITR | Apache-2.0 | 15 | **ARCHIVED** — the Implied Temperature Rise tool, a flagship OS-Climate deliverable |
| https://github.com/os-climate/ITR-examples | Apache-2.0 | 1 | **ARCHIVED** — UI and examples for the above |
| https://github.com/os-climate/ITR_api | Apache-2.0 | 0 | **ARCHIVED** |
| https://github.com/os-climate/witness-core | Apache-2.0 | 18 | **ARCHIVED** — highest-starred archived item after the Hub |
| https://github.com/os-climate/aicoe-osc-demo | Apache-2.0 | 11 | **ARCHIVED** — the end-to-end ETL/training demo |
| https://github.com/os-climate/osc-ingest-tools | Apache-2.0 | 7 | **ARCHIVED** |
| https://github.com/os-climate/crrf-det | Apache-2.0 | 6 | **ARCHIVED** — PDF/table extraction with visual layout analysis |
| https://github.com/os-climate/corporate_data_extraction | Apache-2.0 | 5 | **ARCHIVED** |
| https://github.com/os-climate/financial-entity-cleaner | Apache-2.0 | 4 | **ARCHIVED** — entity matching, licence file holds "Copyright 2021 BNP Paribas" |
| https://github.com/os-climate/esg-matching | Apache-2.0 | 3 | **ARCHIVED** |
| https://github.com/hyperledger-labs/blockchain-carbon-accounting | Apache-2.0 | 220 | **ARCHIVED** — the most-starred carbon-accounting repo on GitHub, and it is dead |

Also archived and additionally copyleft: `elyra-plotly-notebook`,
`iris-notebook`, `corporate-data-pipeline-notebook`, all GPL-3.0. The whole
data-ingest wing went with it — `DERA-ingest-pipeline`, `EPA_FRS-`,
`EPA_GHGRP-`, `gleif-data-pipeline`, `wri-gppd-`, `rmi-utility-transition-hub-`,
`essd-`, `iso3166-`, `US_CENSUS-`, `carbon-intensity-pipeline`,
`physical_risk_data_pipeline`.

### What survived — the physical-risk cluster, and it is the whole investable story

All licences below were **byte-read**, not taken from a badge. All were
resolved live by `git ls-remote --symref`.

| Repo | Licence (bytes, sha256_12) | ★ | Pushed | Role |
|---|---|---|---|---|
| https://github.com/os-climate/physrisk | Apache-2.0 (11,356 B `43070e2d4e53`) | 72 | 2026-11-27 | **The physical climate risk calculation engine.** The anchor of the plane |
| https://github.com/os-climate/hazard | Apache-2.0 (11,356 B `43070e2d4e53`) | 15 | 2026-11-23 | Onboarding and derivation of climate hazard models — the inputs physrisk consumes |
| https://github.com/os-climate/physrisk-ui | Apache-2.0 | 10 | 2026-11-11 | React UI for the physical-risk tool |
| https://github.com/os-climate/osc-physrisk-financial | Apache-2.0 (11,357 B `58d1e17ffe51`) | 3 | 2026-11-23 | **Financial valuation of physical risk** — the step that turns a hazard into a number a bank can book |
| https://github.com/os-climate/physrisk-api | Apache-2.0 (11,356 B `43070e2d4e53`) | 3 | 2026-11-23 | Hosts physrisk as a service; the FastAPI reference |
| https://github.com/os-climate/osc-physrisk-metadata | Apache-2.0 **via 23-byte REUSE pointer** (target 11,357 B `58d1e17ffe51`) | 0 | 2026-11-23 | Metadata, schema and standardisation for physical-risk data |
| https://github.com/os-climate/PCAF-sovereign-footprint | Apache-2.0 (11,356 B `43070e2d4e53`) | 2 | 2026-11-23 | PCAF sovereign-footprint work. **Default branch `master`** |
| https://github.com/os-climate/sostrades-core | Apache-2.0 | 12 | 2026-10-26 | System-of-systems modelling core (SoSTrades, Capgemini origin) |
| https://github.com/os-climate/OS-Climate-Community-Hub | Apache-2.0 | 133 | 2026-11-23 | Most-starred in the org, and it is a **collaboration space, not code** |

Supporting and live: `sostrades-webapi` (7★), `sostrades-webgui` (5★),
`sostrades-ontology` (5★), `sostrades-dev-tools` (0★),
`osc-trino-acl-dsl` (4★), `devops-common` (0★), `data-platform-demo` (3★),
`physrisk-crop` (0★, pushed 2024-06-26 — live-but-quiet, not archived).

### The outside-the-org foundations, all byte-verified

| Repo | Licence (bytes) | ★ | Pushed | Note |
|---|---|---|---|---|
| https://github.com/Arelle/Arelle | Apache-2.0 **by reference** (3,989 B `861a085eb200`, Workiva) | 262 | 2026-11-27 | The end-to-end open XBRL platform; ships a `validate/ESEF` plug-in. **Default branch `master`.** API reports NOASSERTION — it is wrong |
| https://github.com/bloomberg/climate-credit-risk | Apache-2.0 (11,357 B) | 3 | 2026-02-02 | **A vendor publishing method, not product**: assessing climate risks of a large credit portfolio, from Bloomberg, permissively |
| https://github.com/aimabel-ai/esrs-xbrl-parser | ISC (745 B, The Climate Action Agency AB) | 12 | 2024-12-17 | The only permissive ESRS-specific parser located. ISC is a new licence family for this KB — functionally MIT/BSD-2 equivalent |
| https://github.com/openccf/openccf-data-model | CC0-1.0 (7,047 B) | 12 | 2026-08-14 | Interoperable model for exchanging corporate carbon footprints. **Public-domain dedication, and a data model — not software** |
| https://github.com/JohnAdders/climate_narrative | MIT (1,121 B) | 4 | 2023-04-17 | Climate narrative/scenario tool. Dormant ~44 months; cite, do not depend |

### Flagged, not hidden — a licence the API asserts and the bytes do not show

`CLIMAAX/crabook` (21★, pushed 2026-11-10, **not** archived) is reported
Apache-2.0 by `search/repositories`, but **no licence file was located at nine
probed paths** on `main` (`LICENSE`, `.txt`, `.md`, `.rst`, `LICENCE.md`,
`COPYING.txt`, `docs/LICENSE`, `LICENSE-Apache`, `LICENSE-APACHE`).

This is the **inverse** of the NOASSERTION problem: the API asserts a grant the
byte-read cannot confirm. Recorded as **asserted-by-API, not byte-verified**.
It is a Climate Risk Assessment *Handbook* — methodology to read, not a
dependency to vendor — so the unresolved grant costs nothing here. It would
cost a great deal in a library.

### Unlicensed and therefore unusable, named so nobody re-searches

- `callmepartario/og-csrd` (31★) — **the most-starred CSRD-named repo found, and it has no licence file.**
- `EasyESEF-Max/iXBRL-for-ESRS` (7★, last push 2024-06-26) — no licence file.
- `Open-Earth-Foundation/CityCatalyst` (AGPL-3.0, 45★) — real and maintained, but AGPL: a licensing decision before a technical one, and a hard stop for hosted delivery.

### Channels — three, still non-equivalent, and one is newly fenced

| Channel | What it answered | Behaviour this pass |
|---|---|---|
| `gh api search/repositories` | SPDX id, stars, `pushed_at`, **`archived`** | Works for any org, including `org:os-climate`. **`archived:true/false` is the new cheapest liveness qualifier** |
| `raw.githubusercontent.com` | the licence bytes | Worked on every repo tried, including repos outside the session's scope |
| `git ls-remote --symref` | liveness, default branch, renames | 16/16 resolved; control slug correctly refused |
| `gh api repos/<owner>/<repo>` | — | **403 outside the session's authorised set.** Direct repo reads are fenced while `search/` is not — do not conclude a repo is missing from a 403 |

Default branches: **2 of 18 measured are not `main`** — `Arelle/Arelle` on
`master` and `os-climate/PCAF-sovereign-footprint` on `master`. Both carry
their grant.

**Instrument limit discovered at the verification gate, and it matters:
`git ls-remote` returns a live HEAD for an ARCHIVED repository.** All 39 repo
addresses written this pass resolved, including all 11 archived ones. Archival
is not deletion, so **liveness and maintenance are orthogonal measurements**:
`ls-remote` answers *does this exist and on what branch*, and only the
`archived` flag answers *may I depend on it*. A KB that verifies URLs with
`ls-remote` alone will publish a graveyard with every link working.

## Pass 11 (2026-11-29) — the open-finance standards estate, enumerated by jurisdiction

Five jurisdictions enumerated by `org:`, plus the global oracle reached by name
on GitLab. Every licence below was read **byte-by-byte** through a blobless
shallow clone, because `gh api repos/*` and `raw.githubusercontent.com` are
both closed to this session and the API's label is wrong for three of the
repositories in this plane.

### The global oracle — MIT, alive, and not on GitHub

| Repo | Licence (byte-verified) | Refs | Last commit | What it is |
|---|---|---|---|---|
| [`gitlab.com/openid/conformance-suite`](https://gitlab.com/openid/conformance-suite) | MIT (`LICENSE.txt`, 25 L / 1,319 B, © 2019-2020 OpenID Foundation) | 25,237 | 2026-11-28 | The OpenID Foundation certification suite — the engine behind FAPI certification and, through it, UK, Brazilian and Australian open-finance certification. The single most important asset in this plane |

Its first non-empty line is `This software is provided 'as is' with no
support.` — a disclaimer, not a title. See the amended licence rule in
`agents/top.md`. **It is on GitLab**, so every `org:`/`search` channel this KB
uses missed it; it was found by name with `git ls-remote`.

### United Kingdom — Open Banking Limited (`org:OpenBankingUK`, 16 repos)

| Repo | Licence (byte-verified) | Stars | Last commit | Notes |
|---|---|---|---|---|
| [`OpenBankingUK/conformance-suite`](https://github.com/OpenBankingUK/conformance-suite) | MIT (`LICENSE.md`, 15 L / 1,068 B) | 24 | 2026-11-18 | The Functional Conformance Tool. Runs as a Docker image; v1.11.0 targets UK standard v4.0.1. **Licensed and alive** |
| [`OpenBankingUK/directory-api-specs`](https://github.com/OpenBankingUK/directory-api-specs) | MIT (`LICENSE`, 21 L / 1,069 B) | 25 | 2026-10-02 | Directory (participant registry) API specifications |
| [`OpenBankingUK/conformance-dcr`](https://github.com/OpenBankingUK/conformance-dcr) | MIT (`LICENSE.md`, 15 L / 1,068 B) | 2 | 2026-05-20 | Dynamic Client Registration conformance tool. Byte-identical licence house style to the main suite |
| [`OpenBankingUK/read-write-api-specs`](https://github.com/OpenBankingUK/read-write-api-specs) | **No licence file at root** (439 refs; root holds only `.gitignore`, `README.md`, `changelog.md`, `dist`, `gen-diagrams.sh`, `uml-diagrams`) | 110 | 2026-10-20 | The actual Read/Write API specifications — **the most-starred repo in the org and the one you may not redistribute** |
| [`OpenBankingUK/knowledge-base-pub`](https://github.com/OpenBankingUK/knowledge-base-pub) | MIT (API-asserted, not byte-verified) | 7 | 2026-11-17 | Published knowledge base |

**The UK shape:** the tool that decides correctness is MIT; the specification it
decides against is unlicensed. A v2 of the suite is reported in progress in a
separate Python repository (`conformance-suite-v2`) — **not verified this
pass.**

### Australia — Consumer Data Right, and the broadest grant measured anywhere

`org:ConsumerDataStandardsAustralia` (20 repos) and `org:ConsumerDataRight`
(7 repos). Australia is the only jurisdiction where the specification, the
reference implementations and the test tooling are **all** permissively
licensed by the same public body.

| Repo | Licence (byte-verified) | Stars | Last commit | Notes |
|---|---|---|---|---|
| [`ConsumerDataStandardsAustralia/standards`](https://github.com/ConsumerDataStandardsAustralia/standards) | **MIT** — `LICENCE.md` (British spelling), 10 L / 1,183 B, © 2018 Data61. API says `NOASSERTION`/`other` | 343 | 2025-12-18 | The CDR standard. Grant text: *"all specifications and downloadable reference applications are subject to this MIT Open Licence"* — **it covers the specifications** |
| [`ConsumerDataStandardsAustralia/standards-staging`](https://github.com/ConsumerDataStandardsAustralia/standards-staging) | **MIT** — same `LICENCE.md`, byte-identical (10 L / 1,183 B) | 2 | 2026-10-29 | Staging branch of the standard; 707 refs. Proves the British spelling is house convention, not an accident |
| [`ConsumerDataRight/mock-register`](https://github.com/ConsumerDataRight/mock-register) | MIT (`LICENSE`, 21 L / 1,082 B) | 27 | 2026-10-15 | Mock CDR Register |
| [`ConsumerDataRight/mock-data-holder`](https://github.com/ConsumerDataRight/mock-data-holder) | MIT (`LICENSE`, 20 L / 1,081 B) | 20 | 2026-10-15 | Mock data holder (the bank side) |
| [`ConsumerDataRight/mock-data-recipient`](https://github.com/ConsumerDataRight/mock-data-recipient) | MIT (`LICENSE`, 21 L / 1,082 B) | 15 | 2026-10-15 | Mock accredited data recipient (the fintech side) |
| [`ConsumerDataRight/authorisation-server`](https://github.com/ConsumerDataRight/authorisation-server) | MIT (`LICENSE`, 20 L / 1,081 B) | 8 | 2026-10-15 | Reference authorisation server |
| [`ConsumerDataRight/mock-solution-test-automation`](https://github.com/ConsumerDataRight/mock-solution-test-automation) | MIT (API-asserted) | 1 | 2026-10-06 | Shared test-automation library for the mock solutions |
| [`ConsumerDataStandardsAustralia/mock-data-holder-java`](https://github.com/ConsumerDataStandardsAustralia/mock-data-holder-java) | MIT (API-asserted) | 13 | 2025-02-28 | Java data holder, for shops that will not run .NET |
| [`ConsumerDataStandardsAustralia/standards-testing`](https://github.com/ConsumerDataStandardsAustralia/standards-testing) | MIT (`LICENSE`, 21 L / 1,090 B) | 5 | 2026-08-28 | Conformance test suites for the standard |
| [`ConsumerDataStandardsAustralia/product-comparator-demo`](https://github.com/ConsumerDataStandardsAustralia/product-comparator-demo) | MIT (API-asserted) | 40 | 2026-08-04 | Product-comparison reference app; most-starred of the reference set |
| [`ConsumerDataStandardsAustralia/validation-prototype`](https://github.com/ConsumerDataStandardsAustralia/validation-prototype) | **MIT** — `LICENSE`, 22 L / 1,146 B, holder CSIRO with ABN. API says `NOASSERTION` | 9 | 2019-03-18 | Dead since 2019. Listed only because it demonstrates named cause #10 |

The five `ConsumerDataRight/*` mock repositories were all pushed
**2026-10-15 within about 80 minutes** — released as a coordinated set, not
drifting independently. That is the single best signal of maintenance in this
plane.

### India — Account Aggregator (`org:Sahamati`, 22 repos)

| Repo | Licence (byte-verified) | Stars | Last commit | Notes |
|---|---|---|---|---|
| [`Sahamati/rahasya`](https://github.com/Sahamati/rahasya) | Apache-2.0 (201 L / 11,357 B) | 15 | 2024-10-18 | Reference implementation of the AA ECDH crypto layer. The one piece of AA cryptography you can legally embed |
| [`Sahamati/certification-framework`](https://github.com/Sahamati/certification-framework) | Apache-2.0 (201 L / 11,357 B) | 9 | 2025-05-27 | **The oracle, licensed.** AA certification framework — embeddable in a delivered assurance product |
| [`Sahamati/account-aggregator-standards`](https://github.com/Sahamati/account-aggregator-standards) | **No licence file at root** (root: `.github`, `.gitignore`, `CODE_OF_CONDUCT.md`, `readme.md`, `schemas`, `specs`, `utils`) | 32 | 2022-12-01 | The core standard. Schemas and specs present, no grant |
| [`Sahamati/security-standards`](https://github.com/Sahamati/security-standards) | Apache-2.0 (API-asserted) | 7 | 2021-12-01 | Security standards for AA participants |
| [`Sahamati/fiu-data-governance`](https://github.com/Sahamati/fiu-data-governance) | Apache-2.0 (API-asserted) | 9 | 2023-06-04 | Data-governance guidance for Financial Information Users |
| [`Sahamati/awesome-aa`](https://github.com/Sahamati/awesome-aa) | CC0-1.0 (API-asserted) | 21 | 2021-09-20 | Index of the AA ecosystem. A **content** licence, not a code licence — see the spec-vs-code-vs-data note from pass 6 |

**The India shape:** guidelines and reference code are Apache-2.0; the standard
itself is unlicensed. Staleness is real — nothing in the permissive set has
been touched in over a year — so propose it as a *starting point you will
maintain*, never as a live upstream.

### Brazil — Open Finance Brasil (`org:OpenBanking-Brasil`, 35 repos, 33 unlicensed)

| Repo | Licence (byte-verified at root) | Stars | Refs | Last push |
|---|---|---|---|---|
| [`OpenBanking-Brasil/openapi`](https://github.com/OpenBanking-Brasil/openapi) | **No licence file of any name** | 29 | 378 | 2025-12-19 |
| [`OpenBanking-Brasil/conformance`](https://github.com/OpenBanking-Brasil/conformance) | **No licence file of any name** | 5 | 2,037 | 2026-11-27 |
| [`OpenBanking-Brasil/specs-seguranca`](https://github.com/OpenBanking-Brasil/specs-seguranca) | **No licence file of any name** | 69 | 409 | 2024-04-30 |
| [`OpenBanking-Brasil/mock-api`](https://github.com/OpenBanking-Brasil/mock-api) | **No licence file of any name** | 91 | 10 | 2024-01-09 |

Four of four probed, all genuinely unlicensed — this is **not** a detection
artefact like Australia's. `conformance` was pushed two days before this pass
with 2,037 refs: a living, intensively maintained estate with no grant of
rights. The only licensed repositories in the org are immaterial
(`fin_search`, MIT, 8★; `suporte`, MIT, 1★, dead since 2021).

Outside the official org, and small but real:
[`zdzcode-projects/ZDZCode.OpenFinanceBrasil.Domain`](https://github.com/zdzcode-projects/ZDZCode.OpenFinanceBrasil.Domain)
(MIT, 6★, 2023-08) is a .NET domain model for OFB, and
[`ciro-maciel/awesome-open-finance-brasil`](https://github.com/ciro-maciel/awesome-open-finance-brasil)
(CC0-1.0, 2026-11) is a current index. Neither is a substitute for a licensed
specification.

### EMEA implementation stack — Berlin Group / NextGenPSD2

| Repo | Licence (byte-verified) | Stars | Last commit | Notes |
|---|---|---|---|---|
| [`adorsys/xs2a`](https://github.com/adorsys/xs2a) | **AGPL-3.0** (661 L / 34,523 B, title line `GNU AFFERO GENERAL PUBLIC LICENSE`) | 154 | 2026-07-20 | The reference XS2A (NextGenPSD2) implementation. Copyleft — hosting it carries a source-publication obligation |
| [`adorsys/open-banking-gateway`](https://github.com/adorsys/open-banking-gateway) | AGPL-3.0 (API-asserted) | 344 | 2026-01-09 | Most-starred PSD2 gateway in the plane, and copyleft |
| [`adorsys/XS2A-Sandbox`](https://github.com/adorsys/XS2A-Sandbox) | AGPL-3.0 (API-asserted) | 81 | 2026-07-17 | Full sandbox around the XS2A stack |
| [`adorsys/xs2a-connector-examples`](https://github.com/adorsys/xs2a-connector-examples) | **Apache-2.0** (201 L / 11,344 B) | 17 | 2025-02-22 | The permissive exception in an otherwise AGPL estate — connector examples you *can* adapt into closed work |
| [`adorsys/keycloak-config-cli`](https://github.com/adorsys/keycloak-config-cli) | Apache-2.0 (API-asserted) | 1,227 | 2026-11-24 | Not open-finance-specific, but it is how you declaratively configure the FAPI-compliant Keycloak you will end up running. Most-starred and most-alive asset from this vendor |
| [`petafuel/styx`](https://github.com/petafuel/styx) | Apache-2.0 (190 L / 10,763 B) | 22 | 2022-03-02 | Berlin Group aggregation middleware. Permissive but **stale ~4 years** |
| [`diegojfer/js-nextgen-psd2`](https://github.com/diegojfer/js-nextgen-psd2) | MIT (21 L / 1,090 B) | 8 | 2022-06-08 | Small JS NextGenPSD2 client. Permissive, stale, useful as a reading aid |

### Measured and excluded — recorded so no later pass re-recommends them

| Repo | Finding |
|---|---|
| [`wso2/ob-conformance-suite`](https://github.com/wso2/ob-conformance-suite) | Apache-2.0 **byte-verified** (201 L / 11,357 B) — and **last commit 2018-11-12, dead eight years.** A web search surfaced it as a current Apache-licensed option; it is not one |
| [`openbankingnigeria/api`](https://github.com/openbankingnigeria/api) | Apache-2.0, 24★ — **dead since 2019-01.** The EMEA-Africa datapoint: licensed, then abandoned |
| `BahrainOpenBankingFramwork/SwaggerCode` | 1★, unlicensed, 2024-03. Gulf supply is effectively absent (note the typo in the org name, which is theirs) |
| `OpenBankingUK/reference-applications`, `tpp-onboarding-application` | **Archived.** Carry recent-looking metadata; the archived flag is the truth. This KB's fleet-wide `archived:false` rule applies |

### Channel notes — one addition and one correction

- **Blobless shallow clone is now the byte-verification channel of record** for
  this fleet: `git clone --depth 1 --filter=blob:none --no-checkout`, then
  `git ls-tree --name-only HEAD` to find the licence filename and
  `git show HEAD:<file>` to read it. It works where `gh api repos/*` returns
  403 and `raw.githubusercontent.com` returns 404, it costs almost nothing, and
  it is the only channel here that returns real file bytes.
- **Match the licence filename case-insensitively and allow the British
  spelling.** A probe matching only `LICENSE*` would have discarded 343★ of
  MIT-licensed national standard as unlicensed. Use
  `grep -iE '^(licen[sc]e|copying)'`.
- `org:` against a non-existent organisation returns **HTTP 422**, not an empty
  set — usable as a weak non-existence signal.

## Pass 12 (2026-11-29) — the register-reach law, and three traps the licence got right

### N78 — the register-tier supply law gets its scaling term, and it is geography

This KB established (automotive plane, N69) that **open source reaches exactly
as far as the free public register reaches and stops at the paywall.** That law
predicted *which tiers* would be populated. It did not predict *how much*. This
pass supplies the missing term, and it is not openness:

**The open-source population at the register tier scales with the register's
geographic reach, not with how open it is.**

Measured, two planes, same openness, opposite supply:

| Plane | Register topology | Permissive artefacts | Top star count |
|---|---|---|---|
| Vehicle identity (automotive) | **One** global free register (NHTSA vPIC) behind **one** global standard (ISO 3779) | 7 | **332★** |
| Insolvency / post-default (this plane) | **~50** national registers, **no common schema** | 6 located, 3 of them unlicensed | **9★** |

**Mechanism.** Stars accumulate on an artefact a stranger can reuse. A VIN
decoder is reusable by everyone on earth; a Czech ISIR client is reusable inside
one jurisdiction. The addressable population of each register client is one
country, so effort fragments across fifty registers and **no artefact reaches
escape velocity.** Both planes are equally "open" — the difference is entirely
reach.

**Consequence for Globant, and it inverts the usual advice.** On a
register-fragmented plane you cannot adopt, you must build — but the build is
*small* (a register client is a few hundred lines, and six already exist as
worked examples). **The deliverable is the common schema across registers,
which is the thing nobody has published.** See P36.

**Falsifier, pre-registered and then tested.** A cross-jurisdiction
insolvency-register aggregation library with >100★ would refute this. I searched
for one — `insolvency register`, `bankruptcy court data`, `companies house
insolvency` — and the entire returned population is single-jurisdiction clients
at 0–9★. **The falsifier's artefact does not exist.** If a future pass finds
one, N78 is wrong and the constraint is something else.

### N79 — the decision tier has zero *licences*, not zero *stars*

A genuinely new shape of empty tier. See the table in `agents/top.md`: the three
AI-collections platforms carry 23★, 6★ and 3★ and **none of them has a licence
file of any name.** Every previous empty tier in this KB was empty of *interest*
(0★ repos nobody used). This one is empty of *permission* while being actively
used. The practical rule: **run the licence probe before the star filter, not
after** — a star ranking puts the ungrantable artefact at the top.

### N80 — an MIT-licensed SEO domain farm at org scale: the first trap that is dangerous *because* the licence is right

`org:openbankruptcyproject` returns **240 repositories**, overwhelmingly **MIT**,
many pushed in a single batch on **2026-09-25**. Of 20 inspected, roughly 18 are
consumer-facing content sites — `whatischapter7.org`, `minnesotabankruptcy.org`,
`cantpaymybills.com`, `creditcardforgiveness.org`, `divorceanddebt.org`,
`stlouisbankruptcymill.com`, `prosedebtors.org`, `section1328.org`. **Two**
contain software: `bankruptcy-discharge-screener` and `1328f-org`.

Every prior trap recorded in this KB was either a **false negative** (something
real that search hid: rename-422, silent-empty-result,
satellites-instead-of-the-body, package-name-is-not-an-address,
foundation-org-under-counts-the-foundation) or a **vocabulary collision**
(something irrelevant that matched the words). This is the first **false
positive at org scale**, and the licence, the freshness and the org structure
are all *genuine*. Only the software is absent.

**What caught it:** GitHub's `language` field — `HTML` across the board. **Rule
added: an org's repo count is not an ecosystem size. Sample the languages before
you believe the count.**

### N81 — the digest whitelist caught a *duplicate*: first use for detection rather than clearance

`joenobody25/bankruptcy-discharge-screener` and
`openbankruptcyproject/bankruptcy-discharge-screener` serve `LICENSE` at
**byte-identical 1,056 B / `1126322e2cc8`.** N65 built the digest whitelist to
*clear* a grant without a prose read, and N74 used it that way across four
industries. Here identical digests revealed that two separately-discovered
search hits are **one project** — the Python tool (`joenobody25`, 2026-03-08,
no language set) and its HTML site (`openbankruptcyproject`, 2026-09-11) — which
would otherwise have been tabled as two independent findings and inflated a
two-artefact tier to three.

**New use: run the digest across the candidate set *before* tabling, not only
against the whitelist.** On a thin plane, a single duplicate is a 50% error.

### N82 — two canonical CC0 texts, and CC0 belongs on the permissive list this KB works to

| Digest | Bytes | First non-blank line | Seen on |
|---|---|---|---|
| `a2010f343487` | 7,048 | `Creative Commons Legal Code` | `cfpb/debt-collection-files`, `cfpb/hmda-platform`, `cfpb/proxy-methodology` |
| `5537d4d10b76` | 6,554 | `CC0 1.0 Universal` | `cfpb/amortize` |

Both are genuine **CC0-1.0**; the long form carries the `Creative Commons Legal
Code` preamble and the short form does not. **T89 ("length is not identity")
holds again** — and the whitelist now has its first CC0 pair, a third licence
family after MIT and Apache.

**The substantive point: CC0 is a public-domain dedication — strictly *more*
permissive than MIT, because it does not even require attribution — and it is
absent from the MIT/Apache/BSD brief this KB works to.** For a US federal agency
it is the default, because US Government works are not copyrightable
domestically and CC0 is how the agency makes that explicit for everyone else.
**A permissive-licence filter spelled `MIT OR Apache-2.0 OR BSD` silently
excludes every US federal publisher.**

### N83 — a federal consumer regulator has published 321 repositories, and this KB had it at zero for eleven passes

`org:cfpb` = **321 repositories, CC0-1.0 throughout.** KB grep before this pass:
`cfpb/` 0, `github.com/cfpb` 0, `hmda` 0, `proxy-methodology` 0.

**Why eleven passes missed it.** This KB's org enumeration has targeted
**standards bodies and foundations** — `org:finos` (pass 6, 194 repos),
`org:os-climate` (pass 10, 90 repos), and in pass 11 five national open-finance
orgs by jurisdiction (`ConsumerDataStandardsAustralia`, `OpenBankingUK`,
`Sahamati`, `OpenBanking-Brasil`, `adorsys`). **A supervisor is a third kind of
publisher and it was never on the list.**

**Rule added: enumerate the supervisor's own org, not only the standards body's.**
Sixth shape of search false absence in this KB.

Live and substantial in that estate, sampled by stars and push date:

| Repo | ★ | Language | Pushed | Note |
|---|---|---|---|---|
| https://github.com/cfpb/consumerfinance.gov | 331 | Python | 2026-11-24 | The agency's live Django site |
| https://github.com/cfpb/hmda-platform | 107 | Scala | 2026-11-25 | The HMDA submission backend |
| https://github.com/cfpb/proxy-methodology | 75 | Stata | 2024-04-11 | BISG fair-lending proxy method |
| https://github.com/cfpb/amortize | 59 | JavaScript | 2025-11-12 | Amortisation calculation |
| https://github.com/cfpb/debt-collection-files | 16 | — | 2021-11-22 | Model validation notice, branch `gh-pages` |

Much of the remaining estate is deprecated or generic Django/Wagtail tooling
(`django-flags` 302★, `wagtail-flags` 91★, `open-source-checklist` 702★ last
pushed 2019). **Count the org, then sample it** — the same discipline N80
demands, applied to a publisher whose output is real.

### N84 — branch names: a third shape

`cfpb/debt-collection-files` defaults to **`gh-pages`**. N66 recorded `master`
alongside `main`; this is the first `gh-pages` default in this KB. Of 11 tabled
register-tier artefacts, **5 are on `master`, 5 on `main`, 1 on `gh-pages`.**
Never assume `main` when constructing a raw URL.

### N85 — vocabulary collisions, including a new trap shape: the eponym

| Query | What it actually returns | Shape |
|---|---|---|
| `npl` | `nplayer` (1,398★), `nplusone` (1,069★), `PlugNPlay-Modules` (5,152★), `NPLRuntime` — "Neural Parallel Language" (273★), and `NPL` as a misspelling of NLP. **Zero** real non-performing-loan repos | Acronym unusable as a query |
| `dunning` | **Ted Dunning, the statistician**: `influxdata/tdigest` (151★) and `welch/tdigest` (75★) implement "Ted Dunning's t-digest" | 🔴 **EPONYM — a new shape.** A surname that is also a domain term |
| `collections agent` | "collection" as in awesome-list: `awesome-design-md` (129,741★), `awesome-claude-code` (59,041★), `500-AI-Agents-Projects` (40,873★) | Polysemy; a 129k★ top hit for a collections query |
| `arrears` | Malaysian school-fee software (`Program-Tunggakan-SPP`), rental arrears, wage arrears | Right word, wrong domain |
| `bankruptcy` | `openrct2-wealth-override-studio` (56★) — a RollerCoaster Tycoon money cheat | Game economy |
| `affordability assessment` | A URL shortener; an online exam platform | Consultant vocabulary |

The eponym trap is distinct from the two already recorded: the **word-fragment**
traps (`ACES` → interfaces/replaces/data spaces) and the **case-folding** trap
(`grep -i VIN` → dri**vin**g/mo**vin**g). A surname cannot be fixed by casing or
word boundaries — only by reading the hits. **Inspect the matches, never the
count**, for the sixth consecutive pass.

### N86 — the short-query rule, and the honest distinction it preserved

`debt collection AI` (3 terms) returned a tier in which **no artefact has a
licence**. `debt collection` (2 terms) returned `cfpb/debt-collection-files`
(CC0) — a real, government-published artefact the longer query hid. And
`loan recovery` (2 terms) surfaced `DavieObi/Smart-Loan-Recovery-System` (MIT
55★), the plane's highest-starred permissive repo.

But the rule has a limit worth recording: **shortening `npl` is impossible** —
it is already one term and it is pure collision. The short-query rule assumes
the terms are *words*. For an acronym, the fix is the opposite: **expand it**
(`non-performing loans`), not shorten it.

### Method note — `gh api repos/*` is scope-gated; `search/repositories` and the git proxy are not

Direct `gh api repos/{owner}/{repo}` returned *"GitHub access to this repository
is not enabled for this session"* for all 14 candidates. Three substitutes work
and were used for every row in this pass:

1. **Metadata** — `gh api -X GET search/repositories -f q='repo:owner/name'`
   returns stars, SPDX id, push date, archived flag and language.
2. **Licence bytes** — `curl https://raw.githubusercontent.com/{repo}/{branch}/LICENSE`
   resolves, so a licence can still be read by bytes and digested. `curl
   github.com` remains 403 (seventh consecutive pass).
3. **Existence and default branch** — `git ls-remote --symref {url} HEAD`.

**Record this: the byte-level licence discipline survives the API scope gate,
and the raw host is the route.**

## Pass 13 (2026-11-30) — the pension-system stack, and the licence boundary that falls on the rules engine

**Plane:** retirement income and decumulation — the *system* layer, not the
mortality-maths layer. The axis distinction matters and is stated before the
tables because it is what makes this pass non-redundant:

> **HELD (do not re-probe):** life contingencies and mortality mathematics —
> `lifelib-dev/lifelib` MIT 229★, `franciscogarate/pyliferisk` GPL-3.0 127★,
> `JuliaActuary/LifeContingencies.jl` MIT 46★. These price **a liability given
> mortality**.
>
> **WORKED THIS PASS:** pensions **as a system** — whether a member will have
> enough, how the money is drawn down, and how a national scheme's rules compose.
> Different question, different artefacts, different licences.

### Tier 1 — CC0 macro and microsimulation models (the layer Globant can actually own)

These are the overlapping-generations and tax-benefit models used to analyse
pension and social-security reform. **CC0 is a public-domain dedication,
strictly more permissive than MIT** (it waives even attribution) — and note that
three of these report `NOASSERTION` to the GitHub API, so an SPDX filter drops
them. Licences byte-read from `raw.githubusercontent`.

| Repo | Licence (bytes / digest) | ★ | Pushed | Branch | Region | What it is |
|---|---|---|---|---|---|---|
| https://github.com/PSLmodels/Tax-Calculator | **CC0-1.0** (1,299 B, `a9d0c8f1c8b6`) — API says `NOASSERTION` | 324 | 2026-11-22 | `master` | North America | US federal individual income and payroll tax microsimulation. The payroll leg is the **Social Security contribution base**. |
| https://github.com/PSLmodels/OG-Core | **CC0-1.0** (7,047 B, `3853e2a78a24`) | 87 | 2026-11-23 | `master` | Global | **Overlapping-generations general-equilibrium core** — the standard apparatus for pension and social-security reform analysis. Country-agnostic. |
| https://github.com/PSLmodels/CGE | **CC0-1.0** (7,047 B, `3853e2a78a24`) | 40 | 2024-07-17 | `master` | Global | Computable general equilibrium model. Stale since 2024 — noted, not hidden. |
| https://github.com/PSLmodels/OG-USA | **CC0-1.0** (7,047 B, `3853e2a78a24`) | 32 | 2026-11-13 | `master` | North America | OG-Core calibrated to the United States. |
| https://github.com/PSLmodels/OG-UK | **CC0-1.0** (1,283 B, `4f912966df21`) — API says `NOASSERTION` | 8 | 2026-10-09 | `main` | EMEA | OG-Core calibrated to the United Kingdom. |
| https://github.com/codeforboston/anypia-js | **CC0-1.0** (1,288 B, `4be54a1fffa1`) — API says `NOASSERTION` | 5 | 2021-03-11 | `master` | North America | JS port of SSA's **ANYPIA** benefit calculator. Civic-tech volunteers dedicating to the public domain *so the regulator might adopt it* — see `repos/trending.md`. Stale 2021. |

### Tier 2 — MIT adapters around an AGPL rules engine

**🔴 The licence boundary on this plane falls exactly at the rules engine.**
Every artefact encoding statutory member-level pension/benefit rules is
**AGPL-3.0**; every adapter around it is **MIT**. The adapters are genuinely
reusable; the rules are not embeddable.

| Repo | Licence (bytes / digest) | ★ | Pushed | Branch | Region | Role |
|---|---|---|---|---|---|---|
| https://github.com/PolicyEngine/policyengine-taxsim | **MIT** (1,059 B, `3cce59481a9a`) | 19 | 2026-11-30 | `main` | Global | TAXSIM-format adapter — lets PolicyEngine answer in the format academic tax research already consumes. |
| https://github.com/PSLmodels/ParamTools | **MIT** (1,067 B, `bdddb2808578`) | 19 | 2025-05-15 | `master` | Global | Parameter validation / versioning for policy models. **The reason a reform scenario is reproducible.** |
| https://github.com/PolicyEngine/microdf | **MIT** (1,066 B, `9a3fc6210848`) | 16 | 2026-11-30 | `main` | Global | Survey-weighted dataframes — distributional results without hand-rolling weights. |

> **Rejected from this tier, byte-confirmed AGPL-3.0:**
> `PolicyEngine/policyengine-us` 179★ (34,519 B `127c562a1168`),
> `openfisca/openfisca-core` 252★, `PolicyEngine/policyengine-uk` 53★,
> `policyengine-core` 22★, `policyengine-canada` 20★, `policyengine-ng` 3★,
> `vlki/openfisca-czechia` 3★. Also **`openfisca/openfisca-france` 320★ with no
> licence file of any name** — the largest unlicensed artefact on this plane.

### Tier 3 — MIT actuarial cashflow engines (adjacent to the held layer, stated as such)

These two were at **zero** in this KB's control grep and are genuine, fresh, MIT
modelling engines. **Honest placement: they sit in the life-contingency layer
that `lifelib` already holds, not in the virgin pension-system layer.** Tabled
because they are distinct engines with distinct APIs, not because the layer was
empty.

| Repo | Licence (bytes / digest) | ★ | Pushed | Branch | Region | What it is |
|---|---|---|---|---|---|---|
| https://github.com/acturtle/cashflower | **MIT** (1,055 B, `3d95837865d7`) | 64 | 2026-10-12 | `main` | Global | Python framework for actuarial cash-flow models. Standalone — no `modelx` dependency, unlike `lifelib`. |
| https://github.com/lewisfogden/heavylight | **MIT** (1,068 B, `1889c50884aa`) | 16 | 2026-08-31 | `main` | Global | Lightweight actuarial modelling framework for Python. |

### Tier 4 — placed national artefacts

**Method note on region, carried from pass 12 and it applies with equal force
here: the region of a scheme-specific artefact is the SCHEME'S jurisdiction, not
the author's address.** EPF = Malaysia, INSS = Brazil, AFP = Chile, NINO = UK,
II pillar = Estonia.

| Repo | Licence (bytes / digest) | ★ | Pushed | Branch | Region | Scheme / what it is |
|---|---|---|---|---|---|---|
| https://github.com/wichtounet/swr-calculator | **MIT** (1,085 B, `1db54d6af5be`) | 74 | 2026-11-12 | `master` | North America | Safe-withdrawal-rate calculator in C++. **Highest-starred genuinely on-plane permissive artefact found.** |
| https://github.com/TulevaEE/onboarding-service | **MIT** (1,062 B, `faa376f15681`) | 33 | **2026-11-30** | `master` | EMEA | **Estonia — the production backend of Tuleva, a real member-owned pension fund cooperative.** Pushed today. The closest thing to an open pension-administration system that exists; see `verticals/solutions.md`. |
| https://github.com/Sergey-Bar/Penny | **MIT** (1,066 B, `81dff2bda995`) | 29 | **2026-11-30** | `main` | EMEA | Israel — local-first household money app with **tax and pension tools**, Hebrew-first RTL, syncs 18 Israeli banks. Pushed today. |
| https://github.com/JoeRegnier/retiree-plan | **MIT** (1,096 B, `6e3fd4940648`) | 19 | 2026-11-23 | `main` | North America | **Canada** — self-hosted retirement planning, explicitly built to match advisor-gated commercial software. |
| https://github.com/thepensionsregulator/govuk-frontend-aspnetcore-extensions | **MIT** (1,059 B, `33967a2f3aa9`) | 18 | 2026-11-27 | **`develop`** | EMEA | UK — **the pension supervisor's own** GOV.UK frontend extensions. Frontend, not pension logic. |
| https://github.com/dwp/nino-format-validation | **MIT** (1,098 B, `2e2c8197e127`) | 11 | 2022-12-15 | `master` | EMEA | UK — **National Insurance Number validation**, i.e. the UK pension **identity key**. Small, stale, and the one piece of real domain logic in DWP's 636 repos. |
| https://github.com/grahamstark/ScottishTaxBenefitModel.jl | **MIT** (1,068 B, `32dfb2b57e34`) | 8 | 2026-11-29 | `master` | EMEA | UK/Scotland — tax-benefit microsimulation in Julia. **The only permissive member-level rules engine found on this plane.** |
| https://github.com/engineerinvestor/monteplan | **Apache-2.0** (10,767 B, `4c40ae3a75a3`) | 5 | 2026-11-07 | `main` | North America | Monte Carlo decumulation planner. |
| https://github.com/neimaciel/previdenciario-inss | **MIT** (1,066 B, `fc6359252d46`) | 5 | 2026-07-02 | `main` | LATAM | **Brazil — INSS** social-security benefit calculations. |
| https://github.com/rpmunoz/afp_chile | **MIT** (1,073 B, `e463a3a8f80f`) | 4 | 2020-12-16 | `master` | LATAM | **Chile — AFP** fund analysis. Stale 2020, and the reform has since rewritten the system it models. |
| https://github.com/Beliavsky/RetirementSpending | **Unlicense** (1,210 B, `906b3f5f542b`) | 3 | 2026-02-23 | `main` | North America | Retirement spending models in Fortran. Public-domain equivalent. |
| https://github.com/dcaddick/retirement-simulator | **Apache-2.0** (11,344 B, `036adb66c448`) | 3 | 2026-11-02 | `main` | North America | Browser retirement simulator. |
| https://github.com/GarrickBee/kwsp-calculator | **MIT** (1,063 B, `8100bcd83625`) | 2 | 2023-09-27 | `main` | APAC | **Malaysia — EPF/KWSP** contribution calculator. Stale 2023. |
| https://github.com/Kaoriefly/TDF-Design | **MIT** (1,065 B, `3f75f1ff841d`) | 2 | 2024-08-15 | `main` | APAC | **China — target-date fund design**: equity glide curve from human capital + Ibbotson + risk parity. **The only permissive worked glide-path example that exists.** Stale 2024. |
| https://github.com/Rxyxs/chile-pension-fund-switching-cost | **MIT** (1,067 B, `bda7d14921fb`) | 1 | 2026-10-19 | `main` | LATAM | **Chile** — cost of switching between AFP funds. Directly relevant to Ley 21.735's biennial portfolio tender. |
| https://github.com/open-source-modelling/ranking_aus_super | **MIT** (1,077 B, `303926468081`) | 1 | 2026-10-26 | `main` | APAC | **Australia** — ranking of superannuation funds. |

### Measured absences — write down, do not re-run

- **No open-source pension administration platform exists.** The nearest thing
  on earth is `TulevaEE/onboarding-service` — one small country's single
  cooperative. `pension fund management` returns 0–19★ and almost nothing
  licensed; `pension administration` returns no platform at all.
- **No permissive target-date / glide-path library exists at any star level.**
  Best: `Kaoriefly/TDF-Design` MIT **2★, stale 2024**. `glide path` as a query is
  a **total collision** (spam repos and a 3D glider game). This is the exact
  artefact Chile's Ley 21.735 mandates from **1 April 2027**.
- **No permissive pension ALM artefact has a single star.** Best:
  `chirindaopensource/distributionally_robust_asset_liability_management` MIT **0★**.
- **No permissive member-level rules engine outside Scotland.** The one
  exception is `ScottishTaxBenefitModel.jl` (MIT, 8★); every other
  jurisdiction's rules are AGPL-3.0 or unlicensed.
- **No LATAM-origin pension artefact above 5★, and the most on-plane one is
  copyleft** — `cpatrickalves/simprev` GPL-3.0 4★ (Brazilian RGPS projection).
  `joaofranciscocp/BRASMOD` (Brazil microsimulation) has **no licence file**.
- **No pension artefact from any APAC jurisdiction above 2★ that is permissive.**
  India's `npsnav` is the region's largest at 32★ and it is **AGPL-3.0**.
- **No pension-dashboard or pension-tracking implementation, open or otherwise**,
  despite a UK statutory connection deadline that passed on **31 October 2026**
  and an EU recommendation issued **20 November 2025**. The supervisor that
  administers the UK regime publishes **15 MIT repositories of web frontend and
  zero pension logic**.
- The four **mandated global legs** returned **zero new unheld repos** (13th
  consecutive pass). The ERP/CRM leg returned the same generic set every pass
  gets — OFBiz, Huly, Krayin, ERPNext, Dolibarr — and **no pension-specific
  permissive ERP exists**. **P210 holds 53-for-53.**

---

## Pass 14 (2026-12-01) — the catastrophe-modelling foundation stack

Every licence below was read **byte-for-byte** from `raw.githubusercontent`
after resolving the default branch with `ls-remote --symref`; every URL was
re-resolved after writing. The four-layer permission gradient that organises
this plane is set out in `repos/trending.md` this pass.

### Layer 1 — the engine and framework (BSD, build on this)

| Repo | ★ | Licence (bytes / digest) | Lang | Pushed | Branch | What it is |
|---|---|---|---|---|---|---|
| https://github.com/OasisLMF/OasisLMF | 174 | BSD-3-Clause (1,530 B / `6d9ed30bf300`) | Python | 2026-11-30 | `main` | The reference implementation of the Oasis Loss Modelling Framework — model execution, financial module, CLI. The anchor of the whole plane |
| https://github.com/OasisLMF/OasisPlatform | 47 | BSD-3-Clause (1,534 B / `b7f93b56d77e`) | Python | 2026-11-28 | `main` | The API/server deployment of Oasis — Kubernetes-oriented, multi-model, job orchestration |
| https://github.com/OasisLMF/OasisPiWind | 34 | **BSD-2-Clause** (1,335 B / `5ba4d224aba4`) | Python | 2026-11-26 | `main` | The worked reference model (probabilistic wind). The canonical example of how a model plugs into Oasis |
| https://github.com/OasisLMF/ktools | 29 | BSD-3-Clause (1,494 B / `238e5389059b`) | C++ | 2026-09-28 | **`develop`** | The C++ computational kernels Oasis calls — ground-up loss, financial module. Branch is `develop`, not `main` |
| https://github.com/OasisLMF/OasisUI | 18 | BSD-3-Clause (1,530 B / `6d9ed30bf300`) | R | 2026-11-28 | `main` | Shiny front end for the platform |
| https://github.com/OasisLMF/OasisModels | 6 | BSD-3-Clause (1,517 B / `1c0b7c65e232`) | Python | 2026-11-30 | `main` | Model repository scaffolding |

### Layer 2 — the data vocabulary (CC0 / CC-BY-SA, build on this)

| Repo | ★ | Licence | Lang | Pushed | Branch | What it is |
|---|---|---|---|---|---|---|
| https://github.com/OasisLMF/ODS_OpenExposureData | 86 | **Split grant, README-only**: schema + docs **CC0-1.0**, code/SQL/tools **BSD-3**. No LICENSE file exists | TSQL | 2026-09-17 | `main` | Open Exposure Data (OED) + Open Results Data (ORD) — the industry schema for insurance exposure and model results. Governance moved from NASDAQ to Oasis |
| https://github.com/GFDRR/rdl-standard | 24 | CC-BY-SA-4.0 (20,138 B / `c84e2c7bb60b`) | Python | 2026-11-25 | **`1.0`** | The **World Bank/GFDRR Risk Data Library Standard** — a schema for hazard, exposure, vulnerability and loss datasets |
| https://github.com/GFDRR/rdl-stac | 0 | Apache-2.0 (11,357 B / `86d3f3a95c32`) | — | 2025-11-11 | `main` | STAC profile for RDL, for cataloguing risk datasets |
| https://github.com/sr-murthy/oedtools | 3 | BSD-3-Clause (1,523 B / `b73d92dfc423`) | Python | 2020-05-19 | `master` | OED schema validation and column introspection. **Stale since 2020** and the only open OED validator there is |

### Layer 3 — reinsurance and treaty pricing (BSD/MIT, build on this)

This layer is **distinct from reserving**, which this KB already holds across
twelve `casact/*` repos (`chainladder-python`, `reinspy`, `tryangle`, `PCDM`,
`FASLR`). Reserving answers *what do we owe on claims already incurred*; these
answer *what does this treaty structure cost*.

| Repo | ★ | Licence (bytes / digest) | Lang | Pushed | What it is |
|---|---|---|---|---|---|
| https://github.com/gpitt71/gemact-code | 33 | BSD-3-Clause (1,569 B / `9e2036d2003f`) | HTML/Python | 2026-07-29 | GEMAct — aggregate loss distributions, excess-of-loss and stop-loss structures, risk measures |
| https://github.com/ProteusLLP/proteusllp-actuarial-library | 11 | MIT (1,100 B / `15e46a51ff96`) | Python | **2026-12-01** | General actuarial library; pushed the day of this pass |
| https://github.com/pythactuary/rippy | 7 | MIT (1,067 B / `956b641a219e`) | Python | 2025-03-18 | Reinsurance pricing — layer and programme modelling |
| https://github.com/rdj09/pyre | 4 | MIT (1,105 B / `4548fcb322c7`) | Python | 2026-11-03 | Reinsurance structures in Python |

### Layer 4 — permissive satellites of copyleft projects

| Repo | ★ | Licence | Pushed | Note |
|---|---|---|---|---|
| https://github.com/GFDRR/caribbean-rooftop-classification | 22 | MIT (1,116 B / `a2af80ec2fa2`) | 2026-01-17 | Rooftop material/type classification from imagery — **the one permissive LATAM-placed artefact on the plane**, and rooftop type is a direct vulnerability input |
| https://github.com/CLIMADA-project/climada-snippets | 0 | MIT (1,088 B / `8e5a76e2fc3a`) | 2026-10-29 | Worked examples; MIT even though CLIMADA itself is GPL-3.0 |
| https://github.com/CLIMADA-project/climada-dsge-cotedivoire | 0 | Apache-2.0 (11,357 B / `86d3f3a95c32`) | 2026-10-21 | Macro-economic coupling case study, Apache-2.0 inside a GPL org |

### Reference only — read the science, do not link the code

`CLIMADA-project/climada_python` 500★ **GPL-3.0**;
`gem/oq-engine` (OpenQuake) 473★ **AGPL-3.0**;
`CLIMADA-project/climada_petals` 41★ GPL-3.0;
`GFDRR/thinkhazard` 46★ GPL-3.0; `GFDRR/CCDR-tools` 35★ GPL-3.0;
`gem/gem_taxonomy` 14★ AGPL-3.0; `IDF-RMSG/DisasterRiskPooling` GPL-3.0.
These are the scientifically authoritative artefacts on the plane and the two
largest are the two most-starred things on it. Treat them as **published
method**, the way pass 12 treated `cfpb/proxy-methodology`, not as dependencies.

### Commercially barred — NonCommercial, named so nobody vendors them by accident

`gem/global_exposure_model` 31★, `gem/global_vulnerability_model` 10★ and
`gem/risk-profiles` 27★ are all **CC-BY-NC-SA-4.0**, byte-identical at
20,848 B / `5d4469701edb`, and GitHub reports all three merely as
`NOASSERTION`. GEM's own product page states commercial use **requires a
specific licence agreement**. `OasisLMF/UCLFitter` 6★ is **also**
CC-BY-NC-SA-4.0 (20,851 B / `1a6599373e73`) — a NonCommercial repo sitting
inside a BSD-3 org, so an org-level licence assumption fails exactly on the
repo that bars commercial use. `zhu-xlab/GlobalBuildingAtlas` says **"MIT
License with Commons Clause Restriction"** at 1,913 B.

### Unlicensed — live code, no grant

`OasisLMF/OasisEvaluation` 14★, `OasisLMF/ODS_OpenResultsData` 6★,
`OasisLMF/ODS_Tools` 4★ (**and PyPI `ods-tools` 5.0.11 carries no licence
metadata either**), `IDF-RMSG/CatRiskTools` 0★, `gem/treq-riesgo-urbano` 8★
(GitHub claims CC-BY-SA-4.0; no licence file exists under 8 probed names).

### Measured absences — write down, do not re-search

- **No open-source catastrophe-modelling AI agent exists.** Five GitHub query
  families and a web leg; detail in `agents/top.md` this pass.
- **No commercially usable global vulnerability / damage-function dataset
  exists.** Exposure is solved commercially (Microsoft Building Footprints ODbL;
  **OpenBuildingMap** ODbL v1.0 with occupancy, height and floor area; Google
  Open Buildings 2.5D Temporal, dual-licensed, covering LATAM/Caribbean, Africa,
  South and SE Asia). **None ships damage functions.** This is the sharpest open
  gap on the plane.
- **No cross-vendor cat-model result comparison harness.** `OasisEvaluation`
  exists for exactly this and carries no licence.
- **The Insurance Development Forum's `IDF-RMSG` org holds 2 repositories**, one
  unlicensed and one GPL-3.0 — the CatRiskTools "catalogue" is a website. An
  org's repo count is not an ecosystem size (N80), confirmed again by sampling
  the `language` field.
- **No LATAM-origin permissive artefact except** `GFDRR/caribbean-rooftop-classification`;
  the one Spanish-language GEM artefact (`treq-riesgo-urbano`) is unlicensed.

### The mandated global legs, 14th consecutive pass

The four mandated global legs returned **zero new unheld repos** again —
FinRobot, FinGPT, OpenBB, Kronos, LangAlpha, Vibe-Trading and
`awesome-ai-in-finance` are all already held or generic, and the ERP/CRM leg
returned the identical generic set (OFBiz, Odoo, Dolibarr, ERPNext, Tryton,
opentaps) with **no insurance-specific permissive ERP in existence**.
**All 21 artefacts tabled this pass came from plane-specific org enumeration and
domain vocabulary** — `org:OasisLMF`, `org:GFDRR`, `org:CLIMADA-project`,
`org:gem`, `org:IDF-RMSG`, plus `reinsurance python`, `OED exposure insurance`
and `hazard vulnerability exposure loss`. **P210 holds 54-for-54.**


## Pass 15 (2026-12-01) — the electronic-trade-documents foundation stack

Plane: **trade finance digitisation and electronic transferable records**.
Every licence below is a byte-read from `raw.githubusercontent` with sha256,
after resolving the branch and probing 2 branches × 10 filename spellings.
`archived` is the GitHub repository flag read per repo, not inferred from the
push date — and on this plane it is the single most important column.

### Layer 1 — the title-transfer substrate (Apache-2.0, but mostly switched off)

| Repo | Licence (bytes, sha256-12) | Stars / forks | Pushed | State |
|---|---|---|---|---|
| https://github.com/TradeTrust/tradetrust-website | Apache-2.0 (11,368 B `ba8a3bc2d14a`) | 18 / 48 | 2026-12-01 | **LIVE** — TradeTrust reference implementation; the one actively maintained open eBL artefact located this pass |
| https://github.com/Open-Attestation/token-registry | Apache-2.0 (11,356 B `43070e2d4e53`) | 14 / 28 | 2024-06-21 | **ARCHIVED** — the eBL title-transfer smart contracts themselves |
| https://github.com/Open-Attestation/oa-verify | Apache-2.0 (11,369 B `27d7813f0864`) | 7 / 23 | 2025-09-19 | **ARCHIVED** — document verification library |

### Layer 2 — the carrier/platform data standards (Apache-2.0, two of three archived)

| Repo | Licence (bytes, sha256-12) | Stars / forks | Pushed | State |
|---|---|---|---|---|
| https://github.com/dcsaorg/DCSA-Code-Lists | Apache-2.0 (11,356 B `43070e2d4e53`) | 0 / 0 | 2026-10-12 | **LIVE** — source of truth for DCSA's official code lists |
| https://github.com/dcsaorg/DCSA-EBL | Apache-2.0 (11,345 B `1608d42f4f3e`) | 5 / 5 | 2022-07-29 | **ARCHIVED** |
| https://github.com/dcsaorg/DCSA-Edocumentation | Apache-2.0 (11,356 B `43070e2d4e53`) | 4 / 0 | 2023-11-03 | **ARCHIVED** — Booking + eBL |

### Layer 3 — the 2026 newcomers (permissive, 0★, each solving one MLETR property)

| Repo | Licence (bytes, sha256-12) | Pushed | Lang | Why it is here |
|---|---|---|---|---|
| https://github.com/vishnugovind10/cargo-anchor | Apache-2.0 (10,759 B `7c551cfd3495`) | 2026-08-01 | TypeScript | Deterministic **uniqueness and divergence enforcement** — the singularity-of-control property MLETR requires and that is hardest to assert in code |
| https://github.com/mystiquemide/CargoDeed | Apache-2.0 (11,357 B `58d1e17ffe51`) | 2026-12-01 | TypeScript | Post-quantum eBL: ML-DSA-87-signed title and title transfer |
| https://github.com/xpallares1987-ai/Atlas-Logistics | MIT (1,088 B `0fa9f97667ac`) | 2026-12-01 | TypeScript | Freight-forwarding platform carrying a DCSA eBL title-transfer and MLETR endorsement-chain module (2★) |
| https://github.com/TrusTrove/TrusTrove-contract | MIT (1,065 B `8f9bbf0b4eb2`) | 2026-12-01 | Rust | SME trade-finance protocol on Stellar. 16★ / **186 forks** — read the forks as farming, not adoption |

### Layer 4 — reference and teaching only (Apache-2.0, do not mistake for a product)

| Repo | Licence (bytes, sha256-12) | Stars / forks | Pushed | What it actually is |
|---|---|---|---|---|
| https://github.com/HyperledgerHandsOn/trade-finance-logistics | Apache-2.0 (11,336 B `fe8bf94762a2`) | 194 / **1,453** | 2026-03-29 | LC + proof-of-shipment on Hyperledger Fabric. Highest-starred genuine artefact on the plane, but it is the companion repo to a book — the 1,453 forks are **coursework**, not deployments |
| https://github.com/ac12644/Smart-Bank-LC-Workflow | MIT (1,072 B `ee6f85b28e8d`) | 10 / 4 | 2023-08-13 | **ARCHIVED** — LC smart-contract workflow |

### Unlicensed — live code, no grant, and one of them is the plane's flagship standard

| Repo | Licence state | Stars | Pushed | Note |
|---|---|---|---|---|
| https://github.com/FIATA/eFBL | **No licence file AND no grant in the README** | 22 | 2026-03-25 | The FIATA electronic House Bill of Lading data standard, UN/CEFACT MMT-based. **Most-starred genuine artefact on the plane and not deliverable.** See the warning below |
| https://github.com/Smart-Contract-Modelling-uOttawa/SymboleoAC-ISO5909 | **No licence file** | 0 | 2026-07-23 | Formalises ISO 5909:2026 eBL as an executable Symboleo contract — the most interesting unlicensed thing here |
| https://github.com/hdezhi/CLEARBL | **No licence file** | 0 | 2026-10-02 | CLEAR-BL: control, encumbrance and release protocol for eBL |
| https://github.com/smeneguz/portus | **No licence file** | 0 | 2026-03-27 | eBL protocol on IOTA |
| https://github.com/itlogilink/blockchain_bl | **No licence file** | 0 | 2026-11-05 | Indonesian-language eBL prototype (Laravel) explicitly targeting the MLETR properties — uniqueness, exclusive control, integrity |
| https://github.com/Une-education/trade-oracle-mcp | **No licence file** | 0 | 2026-11-25 | Deterministic MCP server for EU/US/PRC customs tariffs (TARIC) |
| https://github.com/TradeTrust/documentation | **No licence file** | 2 | 2026-11-26 | docs.tradetrust.io source |
| https://github.com/adelaparras/eu-logistics-compliance-resources | **No licence file** | 2 | 2026-11-06 | Curated EU logistics digitalisation regulatory material |

### 🔴 The warning: "published as open source" is a claim about intent, not a grant

Secondary sources describe FIATA's eFBL data standard as made *"available
through its GitHub repository as open source for software providers and
industry stakeholders to implement."* The repository carries **no licence
file** — probed on `main` and `master` across `LICENSE`, `LICENSE.md`,
`LICENSE.txt`, `LICENCE`, `LICENCE.md`, `License`, `license`, `COPYING`,
`LICENSE-APACHE` and `NOTICE` — and its README contains **no licence,
copyright, permission or terms-of-use line at all** (grepped case-insensitively
for `licen[cs]`, `copyright`, `open source`, `permission`, `terms of use`:
zero hits).

This is the **inverse** of the rescue case a sister KB recorded, where a
94-star repo with no LICENSE file turned out to carry a complete MIT grant in
README lines 60–66 and was therefore usable. The remedy "check the README"
worked there and **fails here**. The lesson is the calibration, not the
remedy: reading the README is a test with a hit rate, not a guarantee, and a
missing grant stays missing until a rights-holder supplies one. For an
engagement, eFBL conformance is reachable by **implementing the published
schema from the specification**, not by vendoring this repository.

### Byte-control observations

Seven Apache-2.0 files on this plane, **six distinct hashes**: 10,759 /
11,336 / 11,338 / 11,343 / 11,345 / 11,356 (×3) / 11,357 / 11,368 / 11,369 B.
The 11,356 B `43070e2d4e53` triple is byte-identical across
`Open-Attestation/token-registry`, `dcsaorg/DCSA-Code-Lists` and
`dcsaorg/DCSA-Edocumentation` — two different organisations. None of these
match the 11,358 B `cfc7749b96f6` Apache-2.0 that sister KBs recorded as
canonical across five repos and two industries, so **that canonical chain does
not extend onto this plane**. The `cargo-anchor` file is ~600 B shorter than
its siblings and still a valid Apache-2.0 grant (appendix trimmed).

Six MIT files, **six distinct hashes**, sizes 642 → 1,088 B. The 642 B
`9eaa00de058a` grant is the shortest MIT this KB has read and it is complete
(permission clause and warranty disclaimer both present). Neither label nor
byte count identifies a grant — only the title line plus holder line plus hash.

### Measured absences — write down, do not re-search

- **`eFTI freight electronic information` as a GitHub query returns literally
  nothing.** Not "nothing good" — an empty result set. The EU's electronic
  freight transport information regime has an authority-side acceptance duty
  dated 9 July 2027 and **no open-source implementation layer whatsoever**.
- No open-source implementation of the **DCSA PINT** (platform-to-platform
  transfer) standard was located; the five platforms that implemented
  interoperability v2 in June 2026 are all proprietary.
- `DCSA bill of lading API` as a query: empty.
- No open-source **MLETR jurisdiction/enactment tracker** was found, although
  UNESCAP and the ICC Digital Standards Initiative are cited as running one as
  a web resource.

### The mandated global legs, 15th consecutive pass

Ran `top open source AI agents financial 2026 github MIT`, `github trending
financial AI 2026`, `open source platform financial ERP CRM MIT Apache` and
`AI financial industry trends 2026`, plus the four regional legs. The global
agent/trending legs again returned **aggregator and SEO listings** rather than
repositories — FinGPT, FinRobot, OpenBB, `virattt/ai-financial-agent`,
`anthropics/financial-services` — all of which this KB already holds from
earlier passes, with licences stated only by the aggregators and not by the
repos. The ERP/CRM leg returned Apache OFBiz, ERPNext (GPL-3.0), Dolibarr,
Flectra (GPL-3.0) and Gauzy (AGPL-3.0): general business suites, none of them
a trade-documents system. **Nothing tabled this pass came from the four global
legs.** All 30 artefacts came from plane-specific vocabulary — `bill of
lading`, `electronic bill of lading`, `MLETR`, `UCP600`, `letter of credit`,
`tradetrust`, `org:dcsaorg`, `org:Open-Attestation`, `trade document AI agent
customs` — probed under **both** `sort=stars` and `sort=updated`.

## Pass 16 (2026-12-02) — the market-microstructure foundation stack

The surveillance plane's foundations are **not** the detectors (see
`agents/top.md`: the accusation tier tops out at 8★). They are the order-book
and market-data layer, which is permissive and maintained.

### Tier 1 — permissive, adopted, usable as substrate

| Repo | Licence (bytes, sha256-12) | ★ | Forks | Pushed | Role |
|---|---|---|---|---|---|
| https://github.com/Crypto-toolbox/HFT-Orderbook | MIT (1,072 `1d9b1b228924`) | 1,392 | 310 | 2026-11-26 | Limit order book (WK Selph design), C + Python |
| https://github.com/Kautenja/limit-order-book | MIT (1,073 `f9d7389616b3`) | 315 | 72 | 2026-10-19 | Header-only C++ LOB, price-time priority, C API |
| https://github.com/da4089/simplefix | MIT (1,036 `508a77d2e7b5`) | 255 | 66 | 2026-06-01 | FIX message encode/decode in Python |
| https://github.com/brprojects/Limit-Order-Book | MIT (1,074 `095576619fc7`) | 224 | 58 | 2024-06-12 | Low-latency LOB + matching engine, C++ |
| https://github.com/adwhit/itchy-rust | MIT (1,055 `a27a0edc59e3`) | 50 | 15 | 2025-01-07 | NASDAQ ITCH parser, Rust. **See licence note** |
| https://github.com/bbalouki/itchcpp | MIT (1,096 `d08e5db6abff`) | 17 | 5 | 2026-11-08 | TotalView-ITCH 5.0 parser, C++ |
| https://github.com/truefix-labs/truefix | **MIT OR Apache-2.0** (1,069 `16131726f7fd` / 11,342 `633629358516`) | 10 | 0 | 2026-08-13 | Rust FIX engine, claims QuickFIX/J parity |

Seven repos, seven grants read by bytes. Together they cover the whole
plumbing path: **wire format (FIX/ITCH) → book reconstruction → replay.**

> **Licence note — `adwhit/itchy-rust` is the twelfth licence form in this
> fleet's register: the *untitled MIT*.** The 1,055-byte LICENSE
> (`a27a0edc59e3`) is a genuine MIT permission body, and the GitHub API labels
> it `MIT`, but **the file never contains the word "MIT"** —
> `grep -oE '\bMIT\b'` returns 0. A loose `grep -ci mit` returns 2, both from
> `LIMITED` and `limitation`/`permit`. The loose test is a false positive and
> the word-boundary test is a false negative: **both fail on the same file in
> opposite directions.** Identify a grant by its permission body, never by its
> name.

### Tier 2 — copyleft: usable, but only out of process

| Repo | Licence (bytes, sha256-12) | ★ | Pushed | Why it is Tier 2 |
|---|---|---|---|---|
| https://github.com/nautechsystems/nautilus_trader | **LGPL-3.0** (7,651 `ee907919ec88`) | 31,972 | 2026-12-01 | Production-grade Rust event-driven trading engine. LGPL: linking is manageable, modification is not |
| https://github.com/yt-feng/VPIN | **AGPL-3.0** (32,341 `2fe22e66f66e`) | 105 | 2026-04-30 | The order-flow-toxicity reference. **Network clause reaches a hosted surveillance desk** |
| https://github.com/markuskimius/catviewer | **GPL-2.0** (17,984 `edaef632cbb6`) | 0 | 2026-10-14 | Consolidated Audit Trail file viewer — the only real CAT tool found |
| https://github.com/Lunyn-HFT/lunary | **AGPL-3.0** (34,523 `8486a10c4393`) | 41 | 2026-02-10 | ITCH parser; AGPL rules it out where `itchcpp` (MIT) does the same job |
| https://github.com/mbattyani/sub-25-ns-nasdaq-itch-fpga-parser | **GPL-3.0** (35,149 `3972dc9744f6`) | 97 | 2021-03-25 | FPGA ITCH parser, sub-25 ns. Research reference; stale |

`nautilus_trader` at **31,972★ / 4,390 forks, pushed 2026-12-01** is by far
the largest asset on this plane and the most likely thing a client already
runs. Its LGPL-3.0 is workable for *use* and hostile to *forking*: treat it as
a dependency, never as a codebase to modify in a deliverable.

### Tier 3 — not usable, and one of them looks usable

| Repo | State | ★ | Forks |
|---|---|---|---|
| https://github.com/mkipnis/DistributedATS | **No terms located — treat as all rights reserved** | 120 | 28 |
| https://github.com/jcape/cat-refdata | No licence file (10 names × 2 branches) | 0 | 0 |
| https://github.com/Sankartk/market-microstructure | No licence file (10 names × 2 branches) | 0 | 0 |

`mkipnis/DistributedATS` is the trap: a FIX-based multi-matching-engine CLOB
exchange at **120★ / 28 forks**, which the GitHub API describes as
`{"key":"other","spdx_id":"NOASSERTION","url":null}` — a label that *suggests
terms exist*. None were located: no licence file at 10 names × 2 branches nor
at 5 further paths, and a 10,903-byte README containing no occurrence of
`licens`, `copyright`, `apache`, `gpl` or `mit`. **Default copyright applies.**
Stated with the limit legal pass 21 required: the contents API is not readable
from this session, so this is *no terms located*, **not** *proven absent*.

### Method

27 URLs probed, **27 resolved** with `git ls-remote`, zero dead. 22 grants read
by bytes (23 licence files; `truefix` carries two). Queries were
single-concept, per legal pass 21's rule that a long AND-restrictive GitHub
query returning zero is a bad query rather than a gap: `Consolidated Audit
Trail`, `limit order book C++`, `ITCH parser nasdaq`, `VPIN order flow
toxicity`, `wash trading detection`, `spoofing detection order book`,
`market abuse surveillance`, `trade surveillance`, `FIX protocol python`,
`exchange matching engine open source`.

## Pass 17 (2026-12-02) — the AEOI foundations, and the first plane where *both* sides of the pipe are open source

AEOI has two sides: the **filer** (a financial institution building an XML
return) and the **authority** (a tax administration registering filers and
receiving files). In sixteen prior passes this KB has usually found one side
open and the other closed. Here **both** are open — and, measured, the two
governments chose *opposite* licensing instruments.

### The authority side — HMRC publishes its production CRS/FATCA service

| Repo | Role in the service | Licence | Bytes / sha256-12 |
|---|---|---|---|
| https://github.com/hmrc/crs-fatca-registration | Registration backend for the CRS/FATCA service | Apache-2.0 | 11,357 / `c71d239df917` |
| https://github.com/hmrc/crs-fatca-registration-frontend | Registration UI | Apache-2.0 | 11,356 / `c5accbbd8546` |
| https://github.com/hmrc/crs-fatca-manual-submission | Manual file submission path | Apache-2.0 | 11,357 / `c71d239df917` |
| https://github.com/hmrc/crs-fatca-fi-management | Financial-institution record management | Apache-2.0 | 11,357 / `c71d239df917` |

Four repositories, one service, four licence files read by bytes. This is the
**actual running code of a G7 tax authority's AEOI onboarding journey**, under
a licence Globant can build on without reciprocity.

### T93 — four repos in one government org, one declared licence, and one of them differs

The four sizes above are **11,357 / 11,356 / 11,357 / 11,357**. Three share sha
`c71d239df917`; `crs-fatca-registration-frontend` is sha `c5accbbd8546`, one
byte smaller. `cmp -l` and `diff` locate the whole divergence:

1. The appendix boilerplate brackets are **`{}`** where the other three use
   **`[]`** — four bytes changed, **size-neutral**.
2. The file **has no trailing newline**: the siblings end `License.\n`, the
   frontend ends `License.` — `diff` prints `\ No newline at end of file`, and
   `od -c` confirms the missing `\n`. **That one byte is the entire size
   difference.**

Both divergences sit **inside the non-operative appendix** ("How to apply the
Apache License to your work"), so the grant is identical and nothing here is a
legal problem. That is exactly why it is worth recording: it is a **clean
control** for the measurement method. Legal pass 22 found MISP and TheHive at
*identical* byte counts with different shas (a moved newline inside the AGPL
appendix). Here, inside **one organisation's own four-service deployment**, the
same text drifts again. A licence-identity check built on `(name, size)` sees
three files where there are two variants; a check built on sha sees two
variants and then has to read them to learn the difference is cosmetic.
**Hash to detect drift, read to decide whether it matters.** Both steps.

### The filer side — the IRS ships its own FATCA preparation tool, and dedicates it

| Repo | Role | Licence | Bytes / sha256-12 |
|---|---|---|---|
| https://github.com/IRSgov/IDES-Data-Preparation-Java | Official IRS tool: packages, signs and encrypts FATCA XML for the IDES gateway | **CC0-1.0** | 6,555 / `36ffd9dc085d` |
| https://github.com/IRSgov/IDES-Data-Preparation-Dot-Net | The same tool for .NET | **CC0-1.0** | 6,555 / `36ffd9dc085d` |
| https://github.com/rante-corporation/FatcaValidator | Offline validation of FATCA v2.0.1 and OECD CRS v2.0 **and v3.0** against bundled official schemas; CLI binary + .NET library | MIT | 1,074 / `1b42f4116dfd` |
| https://github.com/Tathevik/fatca | PHP: converts bank client data to an IDES-submittable FATCA file | **CC0-1.0** | 6,854 / `fe68f0a01935` |
| https://github.com/berkehanbudak1-byte/fatca-crs-kontrol | Single-HTML offline FATCA/CRS customer **pre-check**: sorts self-certification answers into reasonable / manual-review / not-reasonable and lists documents to request | MIT | 1,076 / `e98ec243971a` |
| https://github.com/backmarket-oss/dac7 | Builds, validates and **GnuPG-encrypts** the French DGFiP DAC7 platform-operator XML from flat JSON | **Apache-2.0 + Etalab-2.0, split by directory** | see T95 |
| https://github.com/ConductionNL/shillinq | Contains the only OECD **CbC XML v2.0** country-by-country report generator located | **EUPL-1.2** | 13,716 / `d84525829e2a` |

The two IRS repositories carry **byte-identical** licence files (6,555 B sha
`36ffd9dc085d`).

### T94 — the US federal grant question, answered the opposite way from the legal KB

Legal pass 22 recorded `USEPA/COC` — the US EPA's own chain-of-custody tool —
as **live with no licence file under 8 names × 3 branches**, and insisted that
17 U.S.C. §105 (US Government works are not subject to domestic copyright) is
**not a grant**, because it says nothing about the work outside the United
States and nothing about contributors.

The IRS answered the same question the other way. `IDES-Data-Preparation-Java`
and `-Dot-Net` each carry an explicit **CC0 1.0 Universal** dedication — 6,555
bytes of operative text whose first line is `CC0 1.0 Universal` and whose third
is `Statement of Purpose`. CC0 does what §105 cannot: it is an **affirmative,
worldwide, irrevocable** waiver with a **fallback licence** if a waiver is
ineffective in some jurisdiction.

So, measured and placed: **two agencies of one government, two opposite
practices.** The EPA relies on statute and silence; the IRS publishes a grant.
The engineering consequence is blunt — *the IRS tool is safe to vendor into a
client deliverable anywhere in the world, and the EPA tool is not.* **Do not
generalise from "US federal" to "public domain": check the repository.**

Second, smaller finding in the same family: `Tathevik/fatca` is **also CC0**,
at **6,854 B sha `fe68f0a01935`** — 299 bytes larger than the IRS file and a
different sha. `diff` returns 146 lines. Both are CC0 1.0; the IRS file opens
`CC0 1.0 Universal` / `Statement of Purpose`, the other opens `CC0-1.0` /
the Creative Commons "NOT A LAW FIRM" preamble. **Two CC0 1.0 files, 146 lines
of difference, same grant.** The lesson holds for the permissive end of the
spectrum, not just for Apache and AGPL.

### T95 — the grant partitioned by directory, reproduced in a second industry, with a government open-data licence inside

`backmarket-oss/dac7` carries **four** licence files:

| Published path | Licence | Bytes / sha256-12 |
|---|---|---|
| `LICENSE.md` (root) | **Not a grant — a Markdown map** (`# Licenses`) | 922 / `c5f027b74bf6` |
| `cli/LICENSE.md` | Apache-2.0 | 11,307 / `13ab8e999fe9` |
| `schemas/LICENSE.md` | **Etalab Open Licence 2.0** | 6,706 / `4eef97f9166b` |
| `examples/LICENSE.md` | **Etalab Open Licence 2.0** | 6,706 / `4eef97f9166b` |

The root file is 922 bytes of prose that *assigns licences by directory*: the
Python code under `cli/` is Apache-2.0, while the schemas and examples are
"taken or adapted from documents issued by Direction Générale des Finances
Publiques, in its *Cahier des charges DPI-DAC7, Revenus 2025, v1.6*" and are
released under **Etalab-2.0**. The two Etalab files are byte-identical.

This is **legal pass 22's Form 7 — "the grant is not in a file, it is in a
map"** — independently reproduced in a second industry, and in a far more
benign form: 4 paths and 3 regimes rather than sleuthkit's ~22 globs across 10.
But the *actionable* part is new and is the reason it matters here:

**The unfree-ish layer is the layer you are obliged to ship.** You cannot
validate a DAC7 return without the DGFiP schemas, and those schemas are not
Apache-2.0. Etalab Open Licence 2.0 is permissive and explicitly declared
compatible with CC-BY, ODC-BY and the UK OGL — but it carries an **attribution
duty with a time dimension**: an acknowledgement of authorship naming the
Grantor **and the date of the last update** of the Information. So a client
deliverable embedding these schemas must carry a DGFiP attribution that states
*which version and date* of the *Cahier des charges* it was built from.

Pass 15 of this KB found a plane where **the specification was the unfree
layer**. This is the inverse and the better case: the specification *is* free,
but under a **national government open-data licence that no SPDX-only pipeline
models**, and with an obligation that is a *provenance statement* rather than a
copyleft trigger. Record the version and date at build time — retrofitting it
later means re-deriving which schema revision you shipped.

### T96 — the appendix-stripped Apache, and the appendix filled in with someone else's name

Two more Apache-2.0 variants, both structurally new to this KB's inventory:

- **`itplr-kosit/validator` — 10,173 B sha `a6cba85bc92e`, 176 lines.** Against
  the 11,325 B canonical it is **1,152 bytes and 26 lines shorter**, and `diff`
  shows exactly why: the entire **`APPENDIX: How to apply the Apache License to
  your work`** block is **absent**, plus a title-indentation difference. Every
  previously recorded Apache variant differed by whitespace; this one is missing
  a whole block. It is still Apache-2.0 — the appendix is non-operative — so
  this is the case where **size-based detection fails safely**.
- **`backmarket-oss/dac7` `cli/LICENSE.md` — 11,307 B sha `13ab8e999fe9`.**
  `diff` against canonical shows the appendix is **present and filled in**:
  `Copyright 2025 Jung SAS` where the template reads
  `Copyright {yyyy} {name of copyright owner}`. The variant was created by
  *completing* the template, not by reformatting it.

The second one carries a practical warning that the first does not. The named
entity is **Jung SAS** — *not* Back Market, whose org publishes the repository.
The appendix copyright line is the one place in a copied Apache `LICENSE` where
a **wrong legal entity can be asserted silently**, because it is the one line
nobody reads and every tool ignores. When Globant forks an Apache-2.0 project,
that line is either corrected or deleted. Nothing in between.

**Apache-2.0 variant inventory after this pass — 10 distinct files.** Legal
pass 22 recorded six (11,325 / 11,341 / 11,343 / 11,357 / 11,358 / 11,365).
This pass adds four: **10,173** (appendix absent), **11,307** (appendix filled,
`Jung SAS`), **11,356** (no trailing newline, `{}`), **12,227** (composite, with
a second CC BY 4.0 grant — see `agents/top.md` T91).

### T97 — the only CbCR generator found is EUPL-1.2, and that is a compose hazard

Country-by-country reporting is the one AEOI-adjacent regime for which **no
standalone open-source XML generator was located**. The closest is inside
`ConductionNL/shillinq`, which renders the OECD **CbC XML v2.0** layout through
a `CbcXmlDocument` class — and the containing application is **EUPL-1.2**
(13,716 B sha `d84525829e2a`).

EUPL-1.2 is **copyleft**, with a compatibility list permitting relicensing to
named licences (GPL, AGPL, MPL, EPL and others) — Apache-2.0 and MIT are **not**
on it in the outbound direction. So the one available CbCR generator cannot be
lifted into a permissively-licensed client deliverable. The route, if a client
needs CbCR, is the one legal pass 22 used for the IPL/CPL core of sleuthkit:
**do not vendor it — run it as a separate process and talk schema across the
boundary.**

Incidental observation, recorded because it is a licence-detection trap in its
own right: shillinq's **default branch is not `main`** and the repository also
vendors an Anthropic skill directory containing its own `LICENSE.txt` and
`NOTICE` under `.claude/skills/`. A recursive licence scan of this repo returns
files that describe a **vendored tool**, not the project.

### Generic XML validation substrate — adoptable, and not FATCA-specific

| Repo | Licence | Bytes / sha256-12 | Note |
|---|---|---|---|
| https://github.com/sissaschool/xmlschema | MIT | 1,131 / `de71695b2db6` | Python XSD validation + data conversion; the practical substrate for a Python AEOI builder |
| https://github.com/itplr-kosit/validator | Apache-2.0 (appendix absent) | 10,173 / `a6cba85bc92e` | XML Schema **+ Schematron** engine, ships **no rules** — you supply the AEOI business rules |
| https://github.com/amouat/xsd-validator | Apache-2.0 | 11,325 / `cb5e8e7e5f4a` | Thin Java XSD wrapper |
| https://github.com/NCAR/crux | **BSD-3-Clause titled "CRUX License"** | 2,902 / `486a3e3b33fb` | Java CLI XML Schema + Schematron validator |

Schematron matters on this plane: AEOI failures are mostly **business-rule**
failures (a TIN absent where the schema permits absence but the regime does
not), which XSD cannot express and Schematron can.

### T98 — "CRUX License" is BSD-3-Clause, and its licence file points outward for further terms

`NCAR/crux` returns `CRUX License` as its first line — no SPDX identifier, no
recognisable licence name. Read in full, the three numbered conditions and the
all-caps disclaimer are **BSD-3-Clause verbatim**, with the UCAR copyright
substituted and the title replaced. So the grant is BSD-3-Clause and a scanner
keying on the title line records an unknown bespoke licence. **This is legal
pass 22's "Form 6 — the canonical name of the document, not of the file",
rotated: here the *file* name is conventional and the *document title* is not.**

The more consequential half is the last third of the file, which is **not part
of the BSD text at all**: a table headed "The CRUX source code contains the
following contributions as unmodified dependencies", listing **Saxon HE**
(Saxonica), JUnit, Apache Commons Lang, Xerces, XML Resolver, Apache Ant and
**ISO Schematron XSLT** (Rick Jelliffe / Academia Sinica) — each with a "Source
Link for Additional Terms".

A new form, and it is the friendly one: **the licence file discloses that the
distributed artifact carries other parties' terms, and sends you elsewhere to
read them.** It does not grant those terms and does not claim to. Saxon HE in
particular is Saxonica's own release and not BSD. So `crux` is safe to *use*
and requires a dependency-terms review before it is *redistributed* —
and, usefully, its own licence file is what tells you so. Contrast legal pass
22's Volatility License, where the licence file reached *outward* to capture
your orchestrator; this one reaches outward to **warn** you.

### Measured absences — searched and empty

- **No open-source CARF or DAC8 return builder was located.** Every CARF/DAC8
  hit was a commercial compliance vendor or an explainer. The regime whose
  obligations began **1 January 2026** has, eleven months in, **no open filer
  tooling** — while FATCA, a 2014 regime, has four projects and an official
  government tool. Supply lags the duty by roughly a decade.
- **No open-source AEOI self-certification / due-diligence platform.** The only
  artifact in that space is `fatca-crs-kontrol`, a single HTML file whose own
  README calls it a pre-check and not legal advice, first committed November
  2026. Its rules are a *summary* that the repo itself says needs expert
  verification.
- **Two repos in this plane carry no licence file at all**, and neither is
  adoptable — usable only as a specification of the form:
  `zmokiem-ui/MDES-XML-Studio` (CRS/FATCA/CbCR test-XML generator with official
  XSDs bundled, licence-shaped file absent from the entire tree) and
  `jongho-han/fatca-crs` (self-described prototype; **its default branch is an
  AI-session branch**, `claude/laughing-bardeen-2fpbhh` — a provenance signal
  worth noting before anyone treats it as a maintained project).
- **No standalone CbCR generator** — see T97.

### Method

**25 GitHub URLs re-resolved with `git ls-remote` at publication time: 25 live,
0 dead**, with four negative controls confirmed dead (`hmrc/crs-fatca-reporting`,
`IRSgov/IDES-Data-Preparation`, `backmarket-oss/dac8`, `NCAR/crux-validator`)
and one renamed-sibling catch (`IRSgov/IDES-Data-Preparation-Net` dead while
`IRSgov/IDES-Data-Preparation-Dot-Net` lives). **22 licence files read by bytes**
on file — size, `sha256`-12 and first non-blank line — never over a pipe.

Licence discovery used legal pass 22's cheap instrument,
`git clone --depth 1 --filter=blob:none --no-checkout` followed by
`git ls-tree -r HEAD --name-only | grep -iE 'licen[cs]e|copying|notice'`, which
lists licence files **without downloading blobs**. It is what found dac7's four
paths and MDES-XML-Studio's zero. Default branches were resolved with
`git ls-remote --symref` rather than assumed — `master` for four of these repos
and an AI-session branch for one, so an assumption of `main` would have
produced four spurious "no licence" results. `curl -sI` against github.com
remains useless (it returns the proxy's CONNECT 200).

## Pass 18 (2026-12-02) — the depositor-file foundation stack, and the plane that breaks this KB's own supply clause

The plane: **deposit insurance payout and bank resolution** — the file a failing
bank must hand its deposit insurer so that depositors can be paid. Virgin on
this KB before this pass, by case-insensitive census across all eight files
*before* opening it: `SCV` 0 hits, `Part 370` 0, `CDIC` 0, `DGSD` 0, `DICJ` 0,
`DICGC` 0, `IPAB` 0, `FGC` 0, `bail-in` 0, `resolution authority` 0,
`deposit insurance` 0, `single customer view` 0.

### The supply clause this KB has repeated since pass 5 does not hold here

The clause, as written in pass 6: *open source follows the file that more than
one party must read.* The depositor file satisfies every visible condition. Two
parties must read it — the bank writes it, the insurer consumes it. It has a
legal deadline. It is prescribed field by field. It exists in at least eight
jurisdictions.

**And the open-source supply is zero.** Searched and measured empty: no payout
engine, no SCV generator, no Part 370 output-file writer, no DGSD aggregation
library, under any licence, permissive or copyleft. The only GitHub hits for
"single customer view" are an insurance-sector portfolio project
(`ElliottFairhall/securelife-database`) and a core-insurance platform
(`aposin/openinsuranceplatform`) — neither is deposit protection.

**The refinement the clause needs, and it is the finding of this pass:** the
file must be read repeatedly by more than one party **in normal operation**.
The depositor file is submitted *once*, by an institution that is ceasing to
exist, to a counterparty it will never deal with again. No recurring exchange,
so no community, so no parser. ISO 20022 has thousands of readers on both sides
every day; a Part 370 output file has one reader, once, ever. That asymmetry
predicts where else to expect nothing, and it is a sharper tool than the
original clause.

### What the stack actually is

Because no domain library exists, the foundation for this plane is the
**generic layer the domain file is assembled from**: probabilistic record
linkage (the real technical core — aggregating accounts to one depositor
without a shared key) and file-shape validation (proving the emitted file
matches a prescribed schema before a regulator rejects it).

Every row below was verified this pass: existence by `git ls-remote`, licence
by **bytes read from the repository tree** (size + sha256-12), last commit by
`git log -1` on a blobless clone. No star counts are claimed — `gh api` is
denied for repositories outside this session.

| Repo | Licence (bytes, sha256-12) | Last commit | Why it is on this plane |
|---|---|---|---|
| https://github.com/moj-analytical-services/splink | **MIT** (1,076 B, `b985d2c0fca6`) | 2026-11-30 | Fellegi–Sunter probabilistic linkage at scale, multiple SQL backends (DuckDB, Spark, Athena). **Published by the UK Ministry of Justice** — the same state whose regulator invented the 24-hour SCV deadline. The single most apt asset on this plane |
| https://github.com/dedupeio/dedupe | **MIT** (1,118 B, `b56e9035c983`) | 2025-07-28 | Active-learning dedup and linkage; trains on human-labelled pairs, which maps onto the "reasonable steps to ensure SCV accuracy" duty in PRA rule 12.8 |
| https://github.com/J535D165/recordlinkage | **BSD-3** (1,499 B, `2418e3a4fda0`) | 2023-07-20 | Indexing, comparison and classification toolkit. Dormant ~29 months, but it is a *method* library, which ages better than a product |
| https://github.com/anhaidgroup/py_entitymatching | **BSD-3** (1,486 B, `6e1caf0004d0`) | 2024-02-07 | Academic end-to-end entity-matching pipeline (blocking → matching → evaluation). Useful as the evaluation harness, not the runtime |
| https://github.com/Bergvca/string_grouper | **MIT** (1,075 B, `49a43f6d7e27`) | 2026-07-26 | TF-IDF cosine similarity over strings at scale; the cheap first-pass blocker ahead of splink |
| https://github.com/rapidfuzz/RapidFuzz | **MIT** (1,092 B, `f34ccdffdff5`) | 2026-12-01 | C++-backed fuzzy string metrics. The permissive replacement for the GPL-era fuzzywuzzy lineage |
| https://github.com/seatgeek/thefuzz | **MIT** (1,064 B, `ae7c790614bb`) | 2025-03-03 | The relicensed successor to fuzzywuzzy. Named here because the *old* name is still GPL in many dependency trees — check which one you actually have |
| https://github.com/great-expectations/great_expectations | **Apache-2.0** (11,357 B, `b40930bbcf80`) | 2026-11-17 | Declarative data-quality suites. **Default branch is `develop`, not `main`** — pin accordingly in CI |
| https://github.com/unionai-oss/pandera | **MIT** (1,071 B, `142d0a4e2b2a`) | 2026-11-24 | Typed dataframe schemas. The closest thing to a compile-time check on a prescribed output file |
| https://github.com/frictionlessdata/frictionless-py | **MIT** (1,097 B, `5f9048803ee2`) | 2026-11-24 | Table Schema / Data Package validation. Fits the pipe-delimited flat-file world Part 370 actually lives in |
| https://github.com/duckdb/duckdb | **MIT** (1,072 B, `075c33400ffc`) | 2026-12-02 | In-process analytical engine; splink's default backend. Lets a 2-million-account aggregation run without a cluster |
| https://github.com/dbt-labs/dbt-core | **Apache-2.0** (11,343 B, `aaec0fc491a8`) | 2026-12-02 | Versioned, tested SQL transformations — the audit trail a regulator asks for when it asks how a field was derived |
| https://github.com/awslabs/deequ | **Apache-2.0** (11,358 B, `cfc7749b96f6`) | 2026-09-16 | Spark-scale data-quality constraints for banks already on Spark |
| https://github.com/capitalone/datacompy | **Apache-2.0** (11,357 B, `58d1e17ffe51`) | 2026-12-01 | Dataframe comparison with human-readable diff reports. **Published by a bank** — reconciliation between a re-run and a prior submission is exactly the Part 370 iterative-resubmission problem |
| https://github.com/dedupeio/csvdedupe | **MIT** (1,180 B, `de243def9525`) | 2020-03-31 | CLI wrapper over dedupe. Dormant ~6.7 years; listed for completeness, **do not start here** |

Fifteen permissive repositories, all verified alive and read by bytes.

### Flagged — real, measured, and not permissive

| Repo | Licence (bytes, sha256-12) | Last commit | The problem |
|---|---|---|---|
| https://github.com/sodadata/soda-core | **Elastic License 2.0** (3,804 B, `572dca2c34e2`) | 2026-12-02 | **Not open source, and routinely assumed to be.** Read verbatim this pass: *"You may not provide the software to third parties as a hosted or managed service, where the service provides users with access to any substantial set of the features or functionality of the software"*, plus a bar on circumventing the licence-key functionality. For a services company that builds **and operates** a client's reporting platform, that first limitation is the one that bites. Keep it out of the permissive tier |
| https://github.com/zinggAI/zingg | **AGPL-3.0** (34,523 B, `8486a10c4393`) | 2026-12-02 | Capable Spark-native entity resolution, but AGPL reaches a hosted service. `python/LICENSE` was checked for a split grant and is the **identical sha** — a duplicate, not a second regime. Measured and declared, not a finding |
| https://github.com/kosukeimai/fastLink | **GPL(>= 3)** — declared only in `DESCRIPTION` (1,508 B, `4ec39b50b81b`) | 2023-11-17 | **No licence file anywhere in the tree.** A ladder of conventional filenames returns nothing and an SPDX scanner marks it unlicensed; the grant is in the R package manifest, spelled `License: GPL(>= 3)` (no space before the parenthesis). splink's own paper credits fastLink as its R predecessor — so the method's origin is GPL while splink is MIT |

## Pass 19 (2026-12-02) — the owner-resolution stack, and six MIT files that are not the same file

On the dormant-money plane the agent tier is six unlicensed repositories
(`agents/top.md`). The foundation tier is the opposite: deep, permissive and
maintained. The reason is that **the hard problem on this plane is not the
file, it is the person.** A holder does not fail its escheat obligation because
it cannot write a fixed-width record; it fails because it cannot decide whether
*R. Gonzales, 14 Oak St* and *Roberto Gonzalez, 14 Oak Street Apt 2* are one
owner, and because the statutory notice went to an address nobody lives at.
That is record linkage and address hygiene, and both are well served.

### Verified permissive — 8 repositories, measured by bytes

Every licence below was read as a file from the repository tree
(`git cat-file` over a `--filter=blob:none` clone), not inferred from a badge.
Size is `wc -c` on the file; the hash is the first 12 hex of its sha256.

| Repo | Licence (bytes, sha256-12) | Last commit | Why it is on this plane |
|---|---|---|---|
| https://github.com/openvenues/libpostal | **MIT** (1,078 B, `ec06571cf67b`) | 2025-12-06 | C library for parsing and normalising street addresses, trained on OpenStreetMap. The piece that decides whether two addresses are one address. Statistical, not a regex table, and it handles non-US forms — which matters the moment the plane leaves the US |
| https://github.com/datamade/usaddress | **MIT** (2,123 B, `151548d98dab`) | 2025-08-07 | CRF-based US address parser into labelled components. The right granularity for a due-diligence mailing: it tells you *which* part is missing |
| https://github.com/datamade/probablepeople | **MIT** (2,123 B, `151548d98dab`) | 2025-05-15 | Parses **person and company names** into components, and distinguishes a person from a company. Directly the NAUPA owner-name problem: `OWNER_LAST_NAME` cannot be filled from a string you have not segmented |
| https://github.com/moj-analytical-services/splink | **MIT** (1,076 B, `b985d2c0fca6`) | 2026-11-30 | Probabilistic record linkage at scale (DuckDB/Spark backends), Fellegi-Sunter with unsupervised EM. Already tabled in this KB for other planes; re-measured here and unchanged. The owner-matching engine of choice |
| https://github.com/dedupeio/dedupe | **MIT** (1,118 B, `b56e9035c983`) | 2025-07-28 | Active-learning dedupe/linkage. Its labelling loop is the honest fit where a human reviewer must sign off on a match — which, on this plane, they must |
| https://github.com/J535D165/recordlinkage | **BSD-3-Clause** (1,499 B, `2418e3a4fda0`) | 2023-07-20 | Classical linkage toolkit with comparison/indexing primitives. Useful as the **independent second opinion** in a differential oracle. Oldest commit in the set — tabled for the oracle role, not as a platform |
| https://github.com/rapidfuzz/RapidFuzz | **MIT** (1,092 B, `f34ccdffdff5`) | 2026-12-01 | Fast string distance (Levenshtein, Jaro-Winkler, token set). The cheap blocking/scoring layer under the above |
| https://github.com/jamesturk/jellyfish | **MIT** (1,067 B, `684bda4f0009`) | 2026-10-15 | Phonetic coding (Soundex, Metaphone, NYSIIS, Match Rating) plus distances. Phonetics is what catches the transcription-era misspellings that dominate genuinely old dormant records |

All eight resolve, all eight are permissive, and the two copyleft traps a
services company would expect here were checked and are **not** present in this
set: `zinggAI/zingg` (AGPL) was already flagged by pass 18 and is deliberately
excluded.

### Six MIT files, six different files — a new cause for this KB's own rule

This KB has an established rule: **the pair (label, size) does not identify a
file; the sha identifies the file and not the grant.** Prior passes proved it
with a leading blank line (Apache-2.0, `1d0 < $`) and with a moved line break
(two AGPL files at 34,520 B exactly, different shas). This pass reproduces it in
a third way, with **MIT** across seven repositories:

| Bytes | sha256-12 | Repos |
|---|---|---|
| 1,067 | `684bda4f0009` | jellyfish |
| 1,076 | `b985d2c0fca6` | splink |
| 1,078 | `ec06571cf67b` | libpostal |
| 1,092 | `f34ccdffdff5` | RapidFuzz |
| 1,118 | `b56e9035c983` | dedupe |
| 2,123 | `151548d98dab` | **usaddress AND probablepeople — byte-identical** |

Six distinct shas across seven repositories, and one byte-identical pair.

**The 2,123 B outlier's cause was measured, not guessed.** It is almost exactly
double a normal MIT, and the reason is that **the permission paragraph and the
warranty disclaimer appear twice in the file**, under a single title and a
single copyright line (`Copyright (c) 2014 The Atlanta Journal Constitution`).
The body is duplicated wholesale. An SPDX scanner still answers "MIT", and
correctly — but any heuristic that classifies by size would read 2,123 B as a
different licence class, and the duplication has been **propagated byte-for-byte
across two repositories**.

So the rule gains a third cause: a licence file of the same name and the same
licence can differ by **a blank line, a moved line break, or a duplicated
body.** Only the sha settles it.

**RapidFuzz carries two copyright lines** — `Max Bachmann (2020-present)` and
`Adam Cohen (2011)` — the fuzzywuzzy lineage preserved inside an MIT grant. The
label is MIT; the attribution obligation covers two holders, not one.

### Self-calibration — 4 for 4 against this KB's own earlier records

Four of the eight repositories above were already measured in earlier passes of
this same KB, on other planes. They were re-measured independently this pass
without consulting the prior figures, and then compared:

| Repo | This pass | Already in KB | Match |
|---|---|---|---|
| splink | MIT 1,076 B `b985d2c0fca6` | MIT 1,076 B `b985d2c0fca6` | ✅ |
| RapidFuzz | MIT 1,092 B `f34ccdffdff5` | MIT 1,092 B `f34ccdffdff5` | ✅ |
| dedupe | MIT 1,118 B `b56e9035c983` | MIT 1,118 B `b56e9035c983` | ✅ |
| recordlinkage | BSD-3 1,499 B `2418e3a4fda0` | BSD-3 1,499 B `2418e3a4fda0` | ✅ |

**4/4 exact, on size and on hash.** Pass 22 of the legal KB established that a
prior record of this KB's own is a usable calibration pattern; this is the first
time it has been run as a deliberate four-way check, and the method is stable.
New to the KB this pass: `684bda4f0009` (jellyfish), `ec06571cf67b` (libpostal),
`151548d98dab` (usaddress + probablepeople).

### Rename and death controls, run on purpose

A probe that only ever returns LIVE is not measuring anything. Controls:

| Probed | Result | What it shows |
|---|---|---|
| `dedupeio/usaddress` | **DEAD** | Renamed. `datamade/usaddress` is LIVE — the live one is tabled above |
| `dedupeio/probablepeople` | **DEAD** | Renamed. `datamade/probablepeople` is LIVE |
| `dedupeio/parserator` | **DEAD** | No live successor located under that name |
| `dedupeio/dedupe` | **LIVE** | **The control that matters:** the same owner is live for this repo and dead for the three above. The org did not simply move — it moved *some* repositories. Resolving an owner is not enough; resolve every address |
| `NAUPAIII/{NAUPAIII,naupa-iii,spec,.github,naupa3-spec}` | **5 × DEAD** | See the NAUPA III note in `repos/trending.md`. An org name appeared in a search listing; no repository resolves under five plausible names |

**8 of 13 addresses probed this pass are live; 5 are dead.** Every URL written
above was re-resolved with `git ls-remote` at the time of writing.

### What is deliberately NOT in this tier

- **No NAUPA writer, validator or holder-report generator**, because none exists
  under a licence. The only candidate is inside an unlicensed repository and is
  recorded in `agents/top.md`, not here.
- **No death-register matcher.** The US Social Security Death Master File is a
  paid NTIS product with a certification requirement, not an open dataset, and
  no open equivalent was located for any of the nine jurisdictions on this
  plane. Matching against death records is a real step in dormant-account
  servicing and its data layer is **closed everywhere measured**.
- **No NCOA / change-of-address layer.** USPS NCOALink is licensed through
  certified vendors. An open address *parser* exists (above); an open address
  *forwarding* dataset does not.

## Pass 20 (2026-12-04) — the APP-scam reimbursement foundations: the substrate is a detection platform, because the allocation layer does not exist

On this plane there is no foundational repo for the duty itself. What exists is
a detection-and-case substrate you build the duty on top of. That is a finding,
not a shortfall of searching — see T118 in `intel/trends.md` for why a
mechanical allocation rule never produces an allocation library.

### The foundations, verified 2026-12-04

| Repo | Licence | ★ | Pushed | Why it is foundational for this plane |
| --- | --- | --- | --- | --- |
| https://github.com/tazama-lf/frms-coe-lib | Apache-2.0 | 5 | 2026-12-02 | Shared library of the Tazama platform: typed message contracts, database and NATS plumbing. Mandatory if you build *into* Tazama, uninteresting otherwise. Pushed two days before this pass |
| https://github.com/tazama-lf/case-management-system | Apache-2.0 | 12 | 2026-11-20 | **The tier the plane needs and no plane-specific repo supplies.** A reimbursement claim is a case: queue, workflow, evidence, outcome. Part of the Tazama 4.0 line |
| https://github.com/portable-genai/app-fraud-interdiction | Apache-2.0 (11,344 B / `cc3aebda6996`) | 0 | 2026-11-30 | The only permissive duty-evidence engine located. Hexagonal, deterministic core, citation per result, policy numbers in `rulepacks/*.yaml`. Ships **declared-fictional** instruments |
| https://github.com/junekashif/Kreaton | MIT (1,069 B / `5f87aea61aac`) | 0 | 2026-09-12 | 147 files. A labelled APP/mule corpus generator with adversarial evaluation and release gates — the **test substrate** this plane otherwise lacks, since no bank will hand over real scam data |
| https://github.com/BernaBilmez/FraudShield | MIT (1,069 B / `8ae8d95f4729`) | 0 | 2026-08-02 | Four files. Useful as a reference for explainable scoring, not as a base |

**Five repos. Two carry real traction (5★ and 12★) and both are Tazama; the
other three are zero-star individual work.** That distribution is the plane.

### The supply clause, tested again and holding with the retail refinement

This KB's clause — *open source follows the file more than one party must
read* — needs retail 19's added condition: **only where no free incumbent-blessed
tool occupies the entry tier, and where the channel is open.** On this plane:

- **UK:** the "file" is a reimbursement decision that only the two PSPs and the
  regulator see. There is no multi-party artefact at all, and the regulator
  publishes aggregate dashboards rather than a format. **No artefact, no
  supply** — consistent.
- **Singapore / Australia:** the artefact is a duty-compliance case put to a
  third party (MAS/IMDA allocation, AFCA determination). Multi-party, written,
  contested — **and this is the only leg with a permissive engine.** Consistent.
- **Brazil:** MED 2.0 is an inter-PSP message flow inside the Pix rails. The
  rails are closed to anyone who is not a participant, so the channel fails the
  retail test. **Format partly public, channel unreachable, supply nil.**
  Fourth plane in the fleet where the channel, not the format, is the binding
  constraint.

### Negative controls, and a dead address under a live owner

Three deliberate controls were resolved at publish time and all three are
correctly dead: `gmilano/this-repo-does-not-exist-control`,
`dwp/app-scam-reimbursement-control` (real owner, invented repo) and
**`tazama-lf/Tazama`** — a plausible capitalisation under an owner whose other
repos are live. Pass 19's rule reproduces: **resolving the owner is not
resolving the address.**

## Pass 21 (2026-12-04) — the Sharia-compliance foundations: one permissive API platform with nobody on it, and two small repos that are genuinely good

Twelve real rows across three tiers. The tiering matters more than the count,
because the three tiers have three different failure modes.

### Tier 1 — the only permissive platform attempt: Islamic Open Finance™

Eight repos in the `Islamic-Open-Finance` org, five Apache-2.0. This is the
most substantial permissive asset on the plane and **it has zero stars on every
single repo and has not been touched since May 2026.**

| Repo | Licence | Stars | Last push | Contents |
| --- | --- | --- | --- | --- |
| [Islamic-Open-Finance/iof-openapi](https://github.com/Islamic-Open-Finance/iof-openapi) | Apache-2.0 (**reflowed**, 9671 B / 69 lines) | 0★ | 2026-05-09 | `spec/openapi.yaml`, **71353 B, OpenAPI 3.1.0**. Measured: **43 paths, 59 operations**. Ships `examples/murabaha-contract.json` |
| [Islamic-Open-Finance/iof-sdk-python](https://github.com/Islamic-Open-Finance/iof-sdk-python) | Apache-2.0 | 0★ | 2026-05-09 | Typed Python SDK against that spec |
| [Islamic-Open-Finance/iof-sdk-typescript](https://github.com/Islamic-Open-Finance/iof-sdk-typescript) | Apache-2.0 | 0★ | 2026-05-09 | Typed TypeScript SDK |
| [Islamic-Open-Finance/iof-helm-charts](https://github.com/Islamic-Open-Finance/iof-helm-charts) | Apache-2.0 | 0★ | 2026-04-19 | Helm charts for self-hosting (BYOC) |
| [Islamic-Open-Finance/iof-devtools](https://github.com/Islamic-Open-Finance/iof-devtools) | Apache-2.0 | 0★ | 2026-04-19 | Developer CLI: login, run API requests, generate SDK code |
| [Islamic-Open-Finance/iof-mock](https://github.com/Islamic-Open-Finance/iof-mock) | Apache-2.0 | 0★ | 2026-04-19 | **ARCHIVED by its own README** — superseded by a demo server in the main app repo |

**★ The claim does not survive measurement, and this is the tier-1 finding.**
The org advertises **"109 Shariah-native rails, 142+ routes"** and describes the
SDKs as *"AAOIFI + IFSB compliant"*. The published spec contains **43 paths and
59 operations**, not 142 routes. Its Shariah vocabulary, counted across all
71353 B: `murabaha` **5**, `zakat` **3**, and **zero** occurrences of `ijarah`,
`musharakah`, `mudarabah`, `sukuk`, `takaful`, `tawarruq`, `salam`, `istisna`,
`qard` and `wakala`. **Two of eleven contract types are named at all.** So what
exists is a competent generic open-banking surface with murabaha attached, not
a Shariah-native standard — and the words "AAOIFI + IFSB compliant" are the
project's own, with no FAS or IFSB reference anywhere in the artefact. Usable
as a starting skeleton; **not citable to a client as an AAOIFI-conformant API**.

### Tier 2 — two small permissive repos that are better than their star count

| Repo | Licence | Stars | Last push | Why it earns a row |
| --- | --- | --- | --- | --- |
| [FaiyazEnayet/sukuklab](https://github.com/FaiyazEnayet/sukuklab) | MIT (1070 B) | 2★ | **2026-12-03** | **The best permissive technical asset on this plane.** Julia. `src/` holds `curve.jl`, `curve_risk.jl`, `quote_risk.jl`, `marketdata.jl`, `numerics.jl`, `reports.jl`. Verified functions include `_bullet_price`, `_cashflow_dprice_dyield`, `_curve_price_at`, `_bisect_zero`, `_check_bump_shock` — real fixed-income analytics: pricing, yield derivatives, curve risk, bump shocks. Pushed the day before this pass |
| [sayyadirfanali/murabaha](https://github.com/sayyadirfanali/murabaha) | MIT (1073 B) | 0★ | 2026-11-16 | **Lean 4 formalisation of a Murabaha contract.** `Murabaha/Model.lean` + `Murabaha/Theorems.lean`, verified in the tree: `def WellFormed`, `def PriceInvariant`, and theorems `run_preserves`, `scheduledTotal_le_price`, `priceInvariant_init`, `penaltyInvariant_init`, `late_iff_behind`. `scheduledTotal_le_price` is a **machine-checked proof that the payment schedule can never exceed the agreed sale price** — i.e. no riba creep, proved rather than asserted. Nothing else in this KB, on any plane, does this |

### Tier 3 — permissive but adjacent, or permissive but thin

| Repo | Licence | Stars | Last push | Honest classification |
| --- | --- | --- | --- | --- |
| [abdessamadbettal/Falah](https://github.com/abdessamadbettal/Falah) | MIT | **168★** | 2026-11-19 | The most-starred MIT repo in the whole space — and it is a **consumer devotional app** (Quran, Hadith, prayer times, Qibla, Tafseer) that happens to include a Zakat tool. Not institutional finance. Listed so nobody mistakes its star count for plane traction |
| [mrabdussalam/zakat-calculator](https://github.com/mrabdussalam/zakat-calculator) | MIT | 30★ | 2026-02-25 | Zakat calculator. Real, permissive, maintained-ish; a personal-wealth tool, not a bank system |
| [syakirinpahimi/tawarruq-system](https://github.com/syakirinpahimi/tawarruq-system) | MIT (1071 B) | 0★ | 2026-08-09 | Tawarruq transaction system with an explicit **four-step commodity workflow** — the bank buys a commodity, then sells it on. Encodes the actual contract mechanics. APAC-authored |
| [wahidyankf/open-sharia-enterprise](https://github.com/wahidyankf/open-sharia-enterprise) | MIT (1072 B, read from bytes) | — | live | Self-described **Phase 0, pre-alpha, "no timelines"**. Carries an MIT LICENSE. Included because it is the only declared attempt at an open Sharia *enterprise* platform; carries no capability today |
| [omeraslanw/Fuzzy-Logic-Application-About-Bank-Customer-Relation-in-Participation-Banking](https://github.com/omeraslanw/Fuzzy-Logic-Application-About-Bank-Customer-Relation-in-Participation-Banking) | MIT | 3★ | 2026-01-30 | Fuzzy inference system for risk in participation banking (the Turkish term for Islamic banking) |

### ★ Instrument finding: `search/repositories` is not a liveness test, and it gave 2 false deads out of 3

This pass tried to verify eight slugs through the search API and then
independently through `git ls-remote`. The two disagreed:

| Slug | `search/repositories` | `git ls-remote` | Truth |
| --- | --- | --- | --- |
| `anaytullahbhabha-lgtmw/awesome-islamic-finance` | empty result | **LIVE** | live, but unindexed |
| `wahidyankf/open-sharia-enterprise` | **HTTP 422** "do not exist or you do not have permission" | **LIVE** | live, but unindexed |
| `wkigenyi/fineract` | empty result | **LIVE** | live — a **fork**, and search excludes forks by default |
| `AhmedTElKodsh/Mushir-Sharia-Bot` | HTTP 422 | DEAD | genuinely 404 |

**Three of four slugs that the search API declared missing or unsearchable are
alive.** The 422 message conflates "does not exist" with "is not indexed", and
forks are silently absent. A pass that treated search as liveness would have
dropped two real repos and kept believing one dead one was merely unindexed.
**`git ls-remote` is the only liveness authority; the search API is a metadata
source only.** This corrects the method inherited from enterprise 36, which had
only established that per-repo `GET /repos/{owner}/{repo}` is 403-blocked in
this session — the recovery path it recommended (search) turns out to lie in the
other direction. Combined rule: **metadata from search, liveness from
`ls-remote`, licence bytes from `git clone --depth 1`.**

### Licence-metadata defect #14 for this KB: the REFLOWED CANONICAL (a false negative)

`Islamic-Open-Finance/iof-openapi` carries a LICENSE of **9671 B in 69 lines**.
The canonical Apache-2.0 is **11358 B in 201 lines**. Read in full, the text is
genuine Apache-2.0 — same preamble, same nine sections, same appendix — with
every paragraph unwrapped into one long line. **The licence is fine; the bytes
are wrong.** Every byte-, size- or hash-keyed licence matcher — including this
fleet's own — reports it as modified or unknown and escalates it to a human.

This inverts defects #1–#13. All thirteen earlier defects were labels claiming
**more** permission than the text granted (the NOTICE that added a telemetry
obligation in retail, the NOTICE that subtracted scope in enterprise 36). **#14
is the first where the bytes are suspicious and the licence is clean** — a false
negative, not a false positive. Operationally: reflowing is not modification,
so treat it as Apache-2.0, **but normalise whitespace before hashing** or this
class of repo will keep costing legal review it does not need.

Calibration anchored, so the fleet stops re-deriving it:
**Apache-2.0 canonical = 11358 B, md5 `3b83ef96387f`** (confirmed against
`goww7/halalterminal-claude-skills`); **AGPL-3.0 canonical = 34523 B, md5
`eb1e647870ad`** (confirmed against `mahmut808/aaoifi-shariah-compliance-engine`).
Both are the widely published values. Enterprise 36 recorded Apache-2.0 as
11357 B and an AGPL hash of `0d96a4ff68ad`; the sizes differ by one byte and the
hash convention was not recorded with it, so **those two figures should not be
used for comparison across passes** — the values above are stated with their
hash function named so they can be.

**And MIT is explained, with five independent data points in one pass.**
Observed MIT sizes: 1070 B (`sukuklab`), 1071 B (`tawarruq-system`), 1072 B
(`open-sharia-enterprise`), 1073 B (`murabaha`), 1110 B
(`arbitrum-shariah-settlement-engine`). Five repos, five sizes, strictly
ordered by the length of the copyright line. This independently confirms
enterprise 36's explanation: **the only variable in MIT is the copyright
holder, so size is a function of the holder's name length. Size discriminates
nothing in MIT — hash or nothing.**

**★ Empirical proof of why the hash, not the size — and it comes from this KB's
own history.** A sweep of the existing files at QA time found **three different
byte counts all described as canonical Apache-2.0**: `OpenGamma/Strata` recorded
at "201 lines, 11,357 B — canonical with appendix" (`verticals/solutions.md`),
`Meaningful-Data/xbridge` at "200 lines, 11,356 B", and this pass's measurement
of `goww7/halalterminal-claude-skills` at **11358 B**. All three are unmodified
Apache-2.0; they differ only in trailing newline and final-line handling.
Enterprise 36's "11.357 B" is a fourth point in the same cluster.

So **Apache-2.0 size varies by ±2 B across copies nobody has touched**, which
means a size-keyed matcher cannot even separate pristine copies from each other,
let alone pristine from modified. Together with defect #14 (the reflowed
9671 B copy that is also unmodified in substance), the conclusion is firm:
**for Apache-2.0, size is noise. Use md5 `3b83ef96387f` on whitespace-normalised
content, or read the file.** This is not a correction of the earlier rows — they
measured honestly — it is the explanation of why their numbers disagree.

## Pass 22 (2026-12-05) — the operational-resilience foundations: two stacks that have never been wired to each other

The layer under this plane is not one stack but two, and they were built by
different worlds for different reasons. Full measurements in
`repos/trending.md` for 2026-12-05.

**Stack 1 — the filing stack.** Purpose-built for the DORA register, EU-shaped,
small repos, young, mostly MIT/Apache.

| Repo | Licence | Measured | Role |
|---|---|---|---|
| https://github.com/Arelle/Arelle | Apache-2.0 | 265★, branch **`master`** | Reference XBRL processor; the oracle the better RoI tools cross-check against |
| https://github.com/anisgodev/xbrl-csv | Apache-2.0 | 25 files, 17 src | Java library to write/read/check xBRL-CSV report packages |
| https://github.com/plusultra-tools/dora-roi-validator | MIT | 13 files, 8 src | Preflight running the 116 ESA checks |
| https://github.com/manea/doracheck | MIT | 51 files, 16 src | 15-template relational auditor + ISO 17442 LEI |
| https://github.com/kakoullig-hue/dora-lei-check | MIT | 21 files, 15 src | GLEIF LEI check, offline |
| https://github.com/afkzonagroup/roster | **AGPL-3.0** | 139 files, 80 src | The most complete: CLI + library + web app + GitHub Action + Docker |
| https://github.com/DORA-QA/dora-register-quality-analyst | **EUPL-1.2** | 332 files, 189 src | Register-quality analysis against EBA taxonomy 4.0 |
| https://github.com/mjtpena/fabric-app-third-party-register | MIT | 234 files, 77 src | Critical-function→provider mapping on Microsoft Fabric |
| https://github.com/albertoomarino/AI-Agent-TPRM | BSD-2-Clause | — | Vendor-reliability scoring from financial signals |

**Stack 2 — the testing stack.** Built by cloud-native SRE culture, large,
mature, Apache-2.0 throughout, and it knows nothing about finance.

| Repo | Licence | Stars | Last push |
|---|---|---|---|
| https://github.com/Netflix/chaosmonkey | Apache-2.0 | 17,297★ | **2025-01-06 — frozen** |
| https://github.com/chaos-mesh/chaos-mesh | Apache-2.0 | 8,009★ | 2026-12-04 |
| https://github.com/litmuschaos/litmus | Apache-2.0 | 5,752★ | 2026-12-02 |
| https://github.com/chaostoolkit/chaostoolkit | Apache-2.0 | 2,036★ | 2026-10-05 |
| https://github.com/usnistgov/OSCAL | **US public domain** | 981★ | 2026-12-03 |

**The licence routing a studio must get right here, because the best repo is the
most restrictive one.** `afkzonagroup/roster` is the most functional
implementation on the plane and it is **AGPL-3.0** — the GitHub API reported it
as NOASSERTION, so a scanner-driven procurement check would have waved it
through. Running it as an internal batch job is fine; exposing it as a service
to a client's users triggers AGPL §13 network copyleft over the whole service.
`DORA-QA/...` is EUPL-1.2, reciprocal but with an EU-law compatibility list.
**The permissive route is Theodora (Apache-2.0) + `anisgodev/xbrl-csv`
(Apache-2.0) + Arelle (Apache-2.0), and it is a complete route** — generate,
write the package, validate against the reference processor, with nothing
copyleft in the chain.

**One caveat measured inside the clone, not read off the README:** Theodora's
`spec/its/`, `spec/dpm/` and `spec/validation/` directories contain only
`.gitkeep` files. **The EBA taxonomy and DPM artefacts are not bundled** — the
client must supply them. That is almost certainly a redistribution decision, not
an omission, and it means "runs locally and reproducibly" requires one manual
provisioning step the README does not foreground.

## Pass 23 (2026-12-05) — the retail-disclosure foundations: the substrate is a spreadsheet template owned by a private consortium

The layer under this plane is not a library. It is **the European PRIIPs
Template (EPT)** and its MiFID sibling (**EMT**), maintained by **FinDatEx** — an
industry consortium, not a regulator — and **distributed as Excel files** (named
source: EPT v2.1 dated 2022-09-23, which added UK PRIIPs content; v2.0 of
February 2022). The documented workflow is **manufacturer produces EPT →
distributor or KID-service consumes it and renders the consumer PDF**.

**There is no official reference implementation.** `git ls-remote` on an invented
`findatex/ept-reference-impl` and `esma/priips-kid-generator` both return
**DEAD** (negative controls). `European PRIIPs Template` as a repository query
returns **0**. The foundations are therefore third-party, recent, and tiny.

### The real foundational repos — 5 permissive, all verified by bytes

| Repo | Licence (bytes) | ★ | Language | Pushed | Why it is foundational |
|---|---|---|---|---|---|
| https://github.com/CaptorAB/findatex-schemas | **MIT** 1,082 B / `ce4ae09ece0e` → 1,028 B (+8 B curly quotes, canonical word-for-word) | 2 | — | 2026-11-12 | **The schema layer.** Machine-readable definitions of the FinDatEx templates — the thing the Excel files should have been. Default branch is **`master`** |
| https://github.com/monoid-gmbh/kid-annexes | **MIT** 1,068 B / `5b7926bb37a8` → constant | 4 | Haskell / Futhark | 2026-06-07 | **The methodology layer.** Implements the RTS (EU) 2017/653 annex calculations; GPU Monte-Carlo in Futhark |
| https://github.com/monoid-gmbh/kid | **MIT** → constant | 3 | Haskell | 2026-06-07 | Category 2 and 3 KID engine (Cornish-Fisher + Monte-Carlo), plus a certified payoff language from Annenkov & Elsman, PPDP'18. Author declares it incomplete |
| https://github.com/org-regit-io/regit-covariance | **Apache-2.0**, 11,357 B / `c71d239df917` — byte-identical to canonical | 5 | Rust | 2026-10-02 | **The statistical-challenge layer.** Marchenko–Pastur + Ledoit–Wolf against the prescribed SRI recipe. Every algorithm traced to a citable paper |
| https://github.com/karlkauc/fund-data-converter | **MIT** 1,066 B / `adb74fbd1628` → constant | 0 | — | 2026-11-11 | Conversion between FinDatEx template formats — the plumbing between manufacturer and distributor |

### The generic substrate that makes the North American arm need nothing

The United States mandates **Inline XBRL** tagging of Form N-1A Items 2–4 (Rule
405 of Regulation S-T; Inline XBRL from release 33-10514, 2018-06-28), and the
SEC publishes the **Mutual Fund Prospectus Risk/Return Summary Data Sets**. The
foundations for that are **already general-purpose and already permissive**:

| Repo | Licence | ★ | Pushed |
|---|---|---|---|
| https://github.com/dgunning/edgartools | MIT (API) | 2,911 | 2026-12-03 |
| https://github.com/Arelle/Arelle | Apache-2.0 **by reference** (`LICENSE.md` 3,990 B / `0ab43a73de0e`, © Workiva) | 265 | **2026-12-05** |

⇒ This is the whole mechanism of **T138**: `risk return summary XBRL` → **0**,
`N-1A XBRL` → **0**, `open-end fund taxonomy XBRL` → **0**, because a 2,911-star
MIT toolchain already reads the file. **A mandated generic format recruits no
domain-specific foundation.**

### Declared gap, in writing, so the next pass can nominate it

**The EPT/EMT field-level specification was not read.** The field lists live in
FinDatEx's Excel distributions; the figures above (version numbers, dates, the
manufacturer→distributor workflow) are **named-source search results, not primary
reads**. `findatex.eu` was not fetched. **Reading one EPT workbook and writing
down its field list would be the single highest-value hour on this plane**, and
it is the obligatory first step for whoever retakes it — exactly the role
`site/js/engine/hasan.js` played for the legal KB's insolvency plane.
## Pass 24 (2026-12-06) — the beneficial-ownership foundations: a real standard with a real ecosystem, and the licence is split by layer

**Unlike pass 23, this plane has genuine foundations.** Where retail disclosure
rested on a private consortium's Excel workbook, beneficial ownership rests on
**BODS — the Beneficial Ownership Data Standard**, maintained by **Open
Ownership** (a non-profit, not a regulator), with a 40-repository ecosystem
around it. `beneficial ownership data standard` returns **37** repositories and
`BODS beneficial ownership` **35**.

**The structural fact a studio must know before quoting: Open Ownership splits
its licence by layer, deliberately and consistently.** The **standard and
everything an adopter would build with** is permissive (Apache-2.0 / MIT /
BSD-3-Clause). The **running register and its ingestion pipelines** are
**AGPL-3.0**. Four AGPL bodies measured in this pass are byte-identical at
**34,523 B / `8486a10c4393`**. This is not sloppiness — it is a coherent
position, and it is the licence-routing decision at the centre of Pattern 89.
See T147.

**And the headline caveat: the register itself is gone.**
`openownership/register` — the demonstration transnational register over UK,
Denmark, Slovakia and Armenia data — is **`archived: true`**, created 2020-03-19,
**last pushed 2024-10-30**, 20★, AGPL-3.0. The public Open Ownership Register was
closed on **2024-11-29** (named source), and the repository's archive flag is
first-hand corroboration. **The standard outlived the register.** The datasets
remain downloadable and the tooling remains maintained, so the foundations are
usable — but anyone planning to "just point at the Open Ownership Register" is
planning against something that no longer runs.

### The foundational repos — 11 verified by bytes, 8 permissive

| Repo | Licence (bytes) | ★ | Layer | Pushed | Why it is foundational |
|---|---|---|---|---|---|
| https://github.com/openownership/data-standard | **Apache-2.0 for the schema, GFDL-1.3 for the prose** — single compound `LICENSE`, 31,729 B / `bae3fbd3b6be` | 85 | The standard | 2026-11-10 | **The plane's centre of gravity**, 427 refs. Its `LICENSE` is a Markdown document that splits the grant by artefact: `### Schema` → Apache-2.0 by reference, `### Documentation` → GNU Free Documentation License 1.3. **Build on the schema; do not relicense the prose.** GitHub reports `NOASSERTION` and is right to (T150) |
| https://github.com/openownership/visualisation-tool | **Apache-2.0** 10,173 B / `a6cba85bc92e` (appendix-stripped variant, grant intact) | 29 | Presentation | 2026-03-29 | The ownership-structure visualisation library — the one piece of UI nobody should rewrite. Permissive, and the most reusable asset in the org for a client-facing build |
| https://github.com/openownership/bods-dev-handbook | **Apache-2.0** 10,173 B / `a6cba85bc92e` | 6 | Guidance | 2026-04-03 | Schema-development guidance. Matters because BODS versioning (0.3 → 0.4) is the main integration hazard on this plane |
| https://github.com/openownership/register-sources-bods | **Apache-2.0** **11,357 B / `c71d239df917`** (exact canonical) | 1 | Library | 2024-08-05 | Designed for inclusion as a library against **any** BODS data source. This is the correct starting point for a bespoke register — and its licence body reproduces the fleet's Apache constant to the byte |
| https://github.com/openownership/register-ingester-psc | **Apache-2.0** **11,357 B / `c71d239df917`** (exact canonical) | 2 | Ingestion | 2024-07-17 | Ingests the UK Companies House PSC bulk data. The reference implementation for the only corpus on the plane that actually recruits code (T144) |
| https://github.com/openownership/bodsanalysis | **MIT** 1,070 B → norm **1,020 B / `fe2a9817987f`** (canonical) | 13 | Analysis | 2026-03-27 | Notebooks and code for analysing BODS-published data. The fastest route from "we have the corpus" to "we have findings" |
| https://github.com/openownership/bodsld | **MIT** 1,074 B → norm **1,020 B / `fe2a9817987f`** (canonical) | 4 | Mapping | 2026-03-06 | Maps BODS 0.4 to RDF. The bridge to graph reasoning, which is what UBO work is (ownership chains, circularity, control through nominees) |
| https://github.com/openownership/indonesia-bods-mapping | **MIT** 1,098 B → norm **1,020 B / `fe2a9817987f`** (canonical, once the title line is handled — T148) | 3 | Mapping | 2026-05-03 | Worked example mapping **Indonesia's** BO API to BODS. The only APAC-specific foundation found on the plane, and the template for any new-country mapping. Default branch is **`master`** |
| https://github.com/openownership/bods-uk-psc-pipeline | **AGPL-3.0** 34,523 B / `8486a10c4393` | 5 | Pipeline | 2026-04-13 | Produces BODS v0.4 statements from UK Companies House PSC and company data. **Functionally the most valuable repo on the plane and copyleft** — which is precisely the routing problem Pattern 89 solves |
| https://github.com/openownership/bods-gleif-pipeline | **AGPL-3.0** 34,523 B / `8486a10c4393` | 3 | Pipeline | 2025-02-25 | Produces BODS statements from the GLEIF database — the join between this plane and the LEI stack this KB already holds |
| https://github.com/openownership/lib-cove-bods | **AGPL-3.0 by incorporation by reference** — 990 B / `34689e350b15`, **notice only, licence text absent** | 1 | Validation | 2026-03-27 | Checks data against BODS from the command line. Its `LICENSE` is the standard AGPL *notice*, not the licence text — a valid grant, but confirm it with counsel before shipping. Default branch **`master`**. See T151 |

### Proven absences on this plane — four repos with no grant at all

Each absence was tested with 5 filename variants **and** a second-path control on
the same branch, so these are the repository's absence and not the instrument's:

| Repo | ★ | Branch | Control that proved the branch resolves | Consequence |
|---|---|---|---|---|
| https://github.com/OpenDataServices/cove | 46 | **`live`** | `.gitignore` = 200 | **The upstream of `lib-cove-bods` ships no licence** while its downstream ships the AGPL notice. The highest-starred unlicensed repo on the plane |
| https://github.com/openownership/bodsdata | 16 | `main` | `README.md` = 200 | Data-analysis tooling for BODS publications; unusable in a client deliverable as-is |
| https://github.com/openownership/bodsriskdetection | 8 | `main` | `README.md` = 200 | The RDF risk-and-compliance proof-of-concept — i.e. the closest thing to this plane's agentic use case, with no grant |
| https://github.com/cloudbadal007/ubo-detection-system | 5 | `master` | `README.md` = 200 | Claims graph reasoning and agent memory; see `agents/top.md` |

**Note for whoever retakes this plane:** `openownership/bodsdata` and
`bodsriskdetection` are Open Ownership's own repositories and the organisation
licenses almost everything else explicitly. **Opening an issue asking for a
grant on those two is a cheap, high-value action** — pass 23 attempted exactly
this upstream route on `findatex-validator` and, measured today, it did not
land (T152 note). This one has a better prior, because the publisher is a
transparency non-profit whose other 30 repositories carry licences.

## Pass 25 (2026-12-06) — the crypto travel-rule foundations: a complete permissive stack exists, and the one thing it cannot give you is a counterparty

**This plane has the best-stocked permissive foundation layer this KB has found
since the quant stack.** Where pass 23 rested on a private consortium's Excel
workbook and pass 24 split its licence by layer, the travel rule has a **full
MIT protocol stack under one owner**: wire protocol, data model, node,
directory and test harness. **Seventeen MIT bodies were byte-read this pass and
all seventeen are word-for-word canonical MIT** (T156). There is no
licence-routing dilemma here at all.

**The constraint is architectural, not legal.** Every component below is yours
to fork; **none of them makes you compliant**, because the duty is discharged
only when a *second* VASP receives the data. The directory row is the real gate:
it issues the **mTLS certificates** without which a node has nobody to talk to
(T154).

### Layer 1 — the TRISA stack (one owner, 11 repos, 10/11 licensed, no 100-cut)

| Repo | Licence (bytes → word-sequence) | ★ | Layer | Pushed | Why it is foundational |
|---|---|---|---|---|---|
| https://github.com/trisacrypto/trisa | **MIT** 1,088 B / `4e20b717d4b0` → **`fe2a9817987f`** | 51 | **Protocol + reference impl** | 2026-01-05 | **The anchor of the plane.** The protocol-buffer definitions in `proto/` and the Go reference implementation in `pkg/`. **IVMS 101 has been integrated into this source tree since 2020-06-01.** Highest-starred repo on the plane by 3.4× |
| https://github.com/trisacrypto/envoy | **MIT** 1,088 B / `1552af3fb786` → **`fe2a9817987f`** | 15 | **Node** | **2026-11-30** | **The deployable.** A self-hostable TRISA node exposing a **REST/JSON API over IVMS 101**, and — the detail that matters — it speaks **both TRISA and TRP**, so it is the one component that straddles the two main networks. Its README warns "development is happening rapidly". **Now owned and stewarded by the OpenVASP Association** (press release ~Oct 2026) |
| https://github.com/trisacrypto/directory | **MIT** 1,086 B / `564976e4a5b2` → **`fe2a9817987f`** | 9 | **Directory / PKI** | 2026-09-23 | The **Global TRISA Directory Service**: VASP registration, discovery and **mTLS certificate issuance**. ⚠️ **This repo is the membership gate of T154 — open code that administers a closed network.** You can run it; you cannot self-grant reachability to other members |
| https://github.com/trisacrypto/ivms101 | **MIT** 1,068 B / `f0a5f99609f6` → **`fe2a9817987f`** | 1 | **Data model** | **2026-12-02** | The IVMS 101 data model broken out as a **standalone 42 KB Go library** — the smallest, most reusable unit on the plane, and the cheapest way to add IVMS validation to an existing system. **Pushed four days before this pass**; its licence is the newest, `Copyright (c) 2026 trisacrypto` |
| https://github.com/trisacrypto/testnet | **MIT** 1,086 B / `735a0310dd50` → **`fe2a9817987f`** | 4 | **Test harness** | 2026-01-05 | ★ **Quietly the most strategically important row in this table.** T163 shows agents form only where a developer can test alone; a testnet is the *only* way to exercise a bilateral duty without a real counterparty. **If a studio builds anything on this plane, this is the dependency that makes it buildable** |

### Layer 2 — the competing networks and the alternative data-model stack

| Repo | Licence (bytes) | ★ | Pushed | Why it is foundational |
|---|---|---|---|---|
| https://github.com/Global-Travel-Rule/IVMS101-Protocols | **MIT** 1,075 B / `827abb5711e4` → **`fe2a9817987f`** | 1 | 2026-11-12 | IVMS 101 protocol definitions for the **Global Travel Rule (GTR)** network — the second network's data layer, and the reason a node must be network-agnostic |
| https://github.com/Global-Travel-Rule/pii-matching-tools | **MIT** 1,075 B / `827abb5711e4` → **`fe2a9817987f`** | 3 | 2026-10-21 | The **name/PII matching** layer — the hardest unsolved problem in travel-rule operations (two VASPs must agree that two spellings are one person). Highest-starred repo in its org |
| https://github.com/Global-Travel-Rule/encryption-tools | **MIT** 1,075 B / `827abb5711e4` → **`fe2a9817987f`** | 0 | 2025-11-13 | Payload encryption helpers for GTR. Oldest repo in the org; included because PII-at-rest is a hard requirement of every regime in `intel/market.md` |
| https://github.com/sumsub/gtr-gateway | **MIT** 1,078 B / `cf2a38bdce7b` → **`fe2a9817987f`** | 0 | 2026-10-09 | **A vendor's perimeter component, and an unusually honest one.** Handles only what cannot leave the VASP: GTR authentication with the VASP's own credentials, **Ed25519 PII encryption with the VASP's own key**, and egress from the VASP's own IPs. Its README states that Sumsub **retains** all payload-building, matching, rules and dashboard logic. **Excellent reference for the trust boundary; not a substitute for the engine** |
| https://github.com/OpenVASP/openvasp-specification | **MIT** 1,064 B / `a285af682fab` → **`fe2a9817987f`** | 5 | **2020-06-08** | The original OpenVASP specification. ⚠️ **Last pushed over six years ago** while the code its association now stewards was pushed 2026-11-30 — **the spec is frozen and the implementation is alive** (T158). Read it for the model, not for currency |
| https://github.com/epam/openvasp-java-client | **MIT** 1,064 B / `264ef008d1eb` → **`fe2a9817987f`** | 6 | 2023-06-14 | **The only JVM client on the plane**, from EPAM. Highest-starred OpenVASP implementation. Stale but permissive — the starting point for a Java-shop engagement, of which there are many in banking |
| https://github.com/OpenVASP/openvasp-contracts | **MIT** 1,063 B / `7e73d11f5ba2` → **`fe2a9817987f`** | 5 | 2023-05-07 | On-chain contracts for the original OpenVASP discovery model. **Smallest MIT body measured this pass at 1,063 B** — and still word-identical canonical MIT, which is the whole point of T156 |
| https://github.com/tomalaerts-dev/pacs.crypto | **CC0-1.0** 7,048 B / `a2010f343487` (`CC0 1.0 Universal`, `without restriction`=0) | 7 | 2026-10-29 | **The plane's attempt to put crypto transfers into an ISO 20022 `pacs`-shaped message** — i.e. to make a crypto transfer look like a payment to existing bank infrastructure. Conceptually the most interesting repo here. ⛔ **CC0 expressly withholds patent and trademark rights (line 104): treat as a SCHEMA/DOCUMENT, and do not assume it is "more permissive than MIT" — on patents it is less (T157)** |
| https://github.com/TravelRule/Schema | **MIT** 1,067 B / `5fb3d1a28d74` → **`fe2a9817987f`** | 0 | 2026-09-15 | Message schema from a third, smaller network effort (`TravelRule`, 4 repos, **4/4 licensed**) |
| https://github.com/TravelRule/Api | **MIT** 1,067 B / `5fb3d1a28d74` → **`fe2a9817987f`** | 0 | 2026-09-15 | Its API surface. ⚠️ **Licence file is byte-identical to the row above** (same 12-char sha) — the expected within-org case, and a useful positive control for the `sha`-identity test that `legal` 28's T149 posed |
| https://github.com/TravelRule/Attestation-Registry | **Apache-2.0** 11,357 B / `c71d239df917` — **byte-identical to canonical**, `APPENDIX`=1 | 0 | 2026-09-16 | The only **Apache-2.0** component in that org, i.e. the only one carrying an express patent grant — and it is the *attestation registry*, which is the patent-exposed part. Someone chose deliberately |
| https://github.com/CoKeeps/travel-rule-sdk | **MIT** 1,081 B / `6b17b6cc0ef0` → **`fe2a9817987f`** | 0 | **2026-11-30** | A client SDK, pushed the same day as `envoy`. 0★ and 1,007 KB; listed as evidence that the wave is current, **not** as a production dependency |

**Seventeen foundational rows across two layers, every URL resolved with
`git ls-remote` on the day of writing, every licence read as bytes and verified
by content.** Floor for this file is five; this plane carries seventeen.

### The licence-file clustering, and why the right aggregation differs by owner

`legal` 28's T155 established that N repos sharing one licence `sha256` are **one
opinion, not N**. Applying that here splits the three orgs apart:

| Owner | Repos measured | Distinct licence `sha256` | Reading |
|---|---|---|---|
| `Global-Travel-Rule` | 4 (`IVMS101-Protocols`, `pii-matching-tools`, `encryption-tools`, `compliance-tools`) | **1** — all four **1,075 B / `827abb5711e4`** | **One file, cloned.** Four repos, one licensing decision |
| `TravelRule` | 3 MIT (`Schema`, `Api`, `Screening-service`) | **1** — all three **1,067 B / `5fb3d1a28d74`** | **One file, cloned.** Its 4th repo, `Attestation-Registry`, is the deliberate Apache-2.0 exception |
| `trisacrypto` | 5 (`trisa`, `envoy`, `directory`, `ivms101`, `testnet`) | **5** — `4e20b717d4b0`, `1552af3fb786`, `564976e4a5b2`, `f0a5f99609f6`, `735a0310dd50` | **Five distinct files**, differing by copyright year (2021/2024/2026) and holder string (`TRISA` vs `trisacrypto`) |

⇒ **Two of the three owners cloned one file across everything; the third wrote a
fresh one per repository.** ⚠️ **Consequence for the method: you cannot decide
per-organisation how many licence files to read. `trisacrypto` proves per-repo
variation is real, which is exactly why `legal` 28's T149 requires the probe list
to be exhausted IN EVERY REPO** — and `Global-Travel-Rule` proves that doing so
will often return the same bytes four times. **Group by `sha256` when counting
opinions; probe per repo when establishing facts.**

### Layer 3 — real repos with **no grant**, and one archived

**Listed so no one re-discovers them as findings.** Each resolves; none is
usable in client work without contacting the author.

| Repo | API licence | ★ | Pushed | Status |
|---|---|---|---|---|
| https://github.com/codevasp-lab/IVMS101 | **NOASSERTION** | 2 | 2026-09-30 | "IVMS101 Guide for developers" — 3,834 KB of **documentation**, created 2024-02-14. The most-starred unlicensed artefact on the plane; a guide, not a library |
| https://github.com/s-bhole/ivms101-java-validator | **NOASSERTION** | 1 | 2026-08-04 | A **4 KB** Java validator. Created and last pushed the same day. Interesting only because it is the one thing a JVM shop would want and it has no grant |
| https://github.com/ComplyRail/complyrail-app | **NOASSERTION** | 0 | 2026-11-29 | **On-chain travel rule for Stellar anchors** — a Soroban contract with a VASP registry and thresholds. The only on-chain enforcement attempt found. No grant |
| https://github.com/OpenVASP/ovips | **NOASSERTION** | 1 | 2024-01-15 | OpenVASP improvement proposals — **the association's own process repo, unlicensed**, which is half of why its hygiene is 2/4 (T158) |
| https://github.com/notabene-id/openvasp-node-client | MIT | 1 | 2021-03-25 | **`archived: true`.** A commercial vendor's abandoned OpenVASP client. Recorded as the plane's one dead permissive artefact |

## Pass 26 (2026-12-07) — the accessibility foundations: the engines are copyleft, the wrappers are permissive, and the criteria themselves are not open source at all

**This plane inverts pass 25's licence picture exactly.** The travel rule gave a
**full MIT protocol stack under one owner** with no routing dilemma and an
architectural constraint instead. Accessibility gives the opposite: **a licence
routing problem at the centre and no architectural constraint at all** — every
engine below runs standalone on a laptop.

**The structural finding is that the permissive licence sits on the glue.** Two
independent project families, measured by bytes:

- **`dequelabs/axe-core` is MPL-2.0** and is the detection engine behind most of
  the agent layer in `agents/top.md`.
- **`pa11y/pa11y` is LGPL-3.0.**
- **`veraPDF/veraPDF-library` is GPL-3.0 per the API while `veraPDF/veraPDF-rest`
  is MIT** — copyleft engine, permissive REST wrapper, same organisation.

==> **An ingestor that records the licence of the repository it found records
MIT and is wrong about the deliverable.** The MIT governs the integration; the
thing that decides whether a control passed is copyleft (**T168**).
**GENERALISATION: on any plane whose valuable artefact is a RULE ENGINE, expect
the engine to be copyleft and the integration permissive — the permissive
licence lands on the part that is cheap to rewrite.**

🟢 **The actionable half: three permissive engines genuinely exist, so the
copyleft route is a choice rather than a necessity.** Lighthouse (Apache-2.0,
31,332★), IBM `equal-access` (Apache-2.0) and Microsoft
`accessibility-insights-web` (MIT) are all real and maintained. **A studio that
needs to ship a detector inside a client deliverable should route to these three
deliberately, not inherit axe-core by accident through a wrapper.**

| Repo | Licence (bytes) | ★ | Layer | Pushed | Why it is foundational |
|---|---|---|---|---|---|
| https://github.com/dequelabs/axe-core | **MPL-2.0** 15,921 B / `af175b9d96ee` — the **plain-text variant**; grant proven identical to canonical MPL at ladder **S3** (`5d0e91148e60`, 2,344 tok) | **7,991** | The engine | 2026-12-07 | **The centre of gravity of the entire plane.** Nearly every agent row in `agents/top.md` is a wrapper over this. Its 804-byte shortfall against the canonical MPL file is **decorative ASCII rules, not a modified grant** (**T178**). **Weak, file-level copyleft: a studio may ship it unmodified; modifying the MPL files themselves triggers disclosure of those files** |
| https://github.com/GoogleChrome/lighthouse | **Apache-2.0** 11,358 B / `cfc7749b96f6`, grant body canonical at **S1** (`59d8f0ba87ad`, 1,413 tok) | **31,332** | The engine (permissive) | 2026-12-04 | **The permissive detector a studio should reach for first.** Ships an accessibility category built on axe rules but is itself Apache-2.0 and already present in most CI estates. ⚠️ Its accessibility score is a **weighted subset**, not a WCAG conformance statement — do not hand a client a Lighthouse number as evidence |
| https://github.com/IBMa/equal-access | **Apache-2.0** 11,362 B / `9da592e47301` — **placeholder filled** (`Copyright 2020 International Business Machines`); grant body canonical at **S1**, identical to Lighthouse | 789 | The engine (permissive) | 2026-11-13 | IBM's accessibility checker engine and rule set — **the only enterprise-grade permissive ALTERNATIVE rule set to axe-core**, which matters because two independent rule sets disagreeing is the cheapest signal that a finding is real. Its `LICENSE` is the worked example behind **T167**: four deviations, **+4 B**, grant intact |
| https://github.com/microsoft/accessibility-insights-web | **MIT** 1,092 B / `46fd53997e81` — opens with a Microsoft copyright preamble, canonical MIT at ladder **S3** (`d39f4bb1c6e7`, 162 tok) | 964 | Tooling (permissive) | 2026-12-02 | Microsoft's accessibility tooling, including **guided manual assessments** — which is precisely the 69–87% of criteria the automated engines cannot reach (**T172**). **The most under-rated row here: it is the only foundational repo that structures HUMAN judgement**, and that is the scarce deliverable on this plane |
| https://github.com/pa11y/pa11y | **LGPL-3.0** 7,651 B / `da7eabb7bafd` | **4,610** | The engine (copyleft) | 2026-11-16 | The long-standing CI-first accessibility runner, and the second-most-cited engine in the literature after axe. **LGPL-3.0: usable as a linked/invoked tool, hazardous to vendor into a proprietary deliverable.** Run it as an external process; do not bundle it |
| https://github.com/w3c/wcag | **NOASSERTION, correctly** — `LICENSE.md` is **155 B** / `7a3ad7d36b88` and is a **POINTER** to the W3C Document License, not a grant | 1,540 | The criteria | 2026-12-07 | **The normative success criteria themselves — and they are not open source.** The file contains one sentence and a URL. ⚠️ **Cite the criteria, apply them freely, and do NOT ship the specification prose inside a client deliverable.** This is the case that proves `NOASSERTION` carries no information in either direction (**T170**) |
| https://github.com/veraPDF/veraPDF-library | **GPL-3.0 per API; NO LICENCE FILE LOCATED** across 16 probed names, with `README.md` = 200 as channel control | 354 | Document validation | 2026-12-06 | **The industry-supported PDF/A and PDF/UA validator** — the reference implementation for whether a bank statement is a tagged, accessible document. **Copyleft and byte-unverified: catalogue, do not derive** (**T179**) |
| https://github.com/veraPDF/veraPDF-rest | **MIT** 1,080 B / `649c4c96f880` | 30 | Document validation (wrapper) | 2026-11-27 | **The second instance of the wrapper/engine split, and the usable escape hatch.** MIT REST services over the GPL-3.0 validator: a studio can ship its own client against this interface and run the engine as a separate service. **This is the architecture the licence split forces, and it is a legitimate one** |
| https://github.com/lucasm/barra-acessibilidade-emag | **MIT** 1,069 B / `39e5c4da3300` | 4 | Regional reference (LATAM) | **2021-08-12** | **The best Brazilian e-MAG asset found, and it is five years stale.** An accessibility bar implementing the Brazilian federal government's e-MAG standard. **Recorded as the measured ceiling of the LATAM layer, not as a recommendation** (**T175**) — the honest finding is that the region with the only supervisor-enforced mandate has nothing current to fork |
| https://github.com/manuelfernandezdg/accesibilidadColor | **MIT** 1,074 B / `b8fc92afea32` | 2 | Regional reference (EMEA/LATAM, Spanish) | 2026-08-28 | A dependency-free static contrast evaluator in Spanish. **Catalogued for one reason: it is the highest-starred Spanish-language accessibility tool found in a `total_count` of 5**, against 826 in English. **A 2★ repo is the top of a regional layer — that is the finding** |

**Ten rows, all ten re-resolved live by `git ls-remote <url> HEAD` at
publication time, nine of ten byte-read** (`veraPDF-library` is the declared
exception and the reason is recorded, not glossed).

⚠️ **The scarcity measurement that frames the whole layer:** the query
`banking core open source accessibility` returns a `total_count` of **1**, and
the single row is a 0★ abandoned project. **No open-source core-banking platform
advertises accessibility conformance** — including `apache/fineract` (2,713★),
whose own licence file could not be located at 16 probed names (**T179**).
**For a bank, the accessible surface is the front end, and the front end of the
leading open-source banking stack — `openMF/web-app`, 406★ — is MPL-2.0**
(16,725 B / `1f256ecad192`, canonical at S3), **i.e. the one layer where a
studio would do its accessibility work is the copyleft one.**

## Pass 27 (2026-12-08) — the shutdown-and-audit foundations: the schema matters more than the platform, and it has 704 stars

The layer under the agent-governance tier is not a platform. It is a **wire
format and a store**. Get those two right and the platform above them becomes
replaceable; get them wrong and every evidence file a bank produces is
vendor-shaped and non-comparable.

### The foundation nobody stars

| Repo | Licence (bytes) | ★ | Pushed | HEAD | Why it is the base layer |
|---|---|---|---|---|---|
| https://github.com/open-telemetry/semantic-conventions | **Apache-2.0** 11,357 B | **704** | 2026-12-08 | `40623ff489bd` | Holds the **GenAI semantic conventions**: the vendor-neutral field names for an agent trace — the span kinds, the tool-call attributes, the model and token fields. **This is the measuring stick of the whole plane.** Two banks that agree here produce comparable evidence files; two banks that each adopt a vendor's schema do not. 704 stars against 38,344 for one consumer of it |
| https://github.com/traceloop/openllmetry | **Apache-2.0** 11,357 B | 7,567 | 2026-12-08 | `28d4d5ab024f` | The emission SDK for the conventions above. OTel-native, so the trace survives a change of backend — the licence-risk hedge that matters most on a seven-year retention obligation |
| https://github.com/Arize-ai/openinference | **Apache-2.0** 11,357 B | 1,360 | 2026-12-08 | `26cfda5805bd` | The second permissive instrumentation family. **Apache-2.0 while its sibling platform `Arize-ai/phoenix` is Elastic-2.0** — the licence boundary runs between the instrumentation and the UI, which is the opposite of pass 26's finding and is recorded in **T187** |
| https://github.com/comet-ml/opik | **Apache-2.0** 11,391 B | 23,583 | 2026-12-08 | `8c8644704b63` | **The store.** Fully Apache-2.0 including the backend, with no open-core carve-out on the tracing engine, so a client can be handed the whole deployment. The self-hosted build ships without user management — plan for the bank's own IdP, which it was going to insist on anyway |
| https://github.com/mlflow/mlflow | **Apache-2.0** 11,382 B | 29,138 | 2026-12-08 | `1c775ee0b9c9` | The **model-risk artefact store a bank already runs.** Registry, lineage, versioned artefacts, plus GenAI tracing. On this plane its value is political as much as technical: a validator who already opens MLflow for a scorecard will open it for an agent |
| https://github.com/temporalio/temporal | **MIT** 1,152 B | 24,946 | 2026-12-08 | `fb7a4a1f6902` | The **durable-execution substrate**. Persisted step history turns "reconstruct the decision from logs" into "replay the workflow", which is a materially stronger evidentiary claim |
| https://github.com/microsoft/presidio | **MIT** 1,084 B | metadata **422** — 2,131 refs | — | `b8b8a41f943e` | The **redaction layer between the trace and the retention period.** Without it, satisfying the audit duty creates a data-protection liability of the same size |

**Seven rows, seven byte-verified licences, seven live HEADs, and all seven
MIT or Apache-2.0.**

### The licence amendment this pass forced on the method

`agents/top.md` documents a byte-length discriminator (MIT ≈ 1.05–1.1 kB,
Apache-2.0 ≈ 11.35 kB, AGPL-3.0 ≈ 34.5 kB). **Three shapes defeated it today,
and all three are now named so the next pass does not re-derive them:**

1. **The SPDX pointer.** `NVIDIA/NeMo-Guardrails` ships `LICENSE.md` at **654
   B** — too short for Apache by a factor of 17 — containing
   `SPDX-License-Identifier: Apache-2.0` plus the standard "Licensed under the
   Apache License, Version 2.0" paragraph and a URL. **Apache-2.0 confirmed from
   the tag, not the length.** Rule added: read the first 400 bytes before
   judging on size.
2. **The directory-scoped hybrid.** `langfuse/langfuse` at **1,646 B** is
   MIT-length-ish and is *not* MIT: it grants "MIT Expat" to everything outside
   four named `ee/` directories and routes those to a 2,633 B commercial
   licence. **Length put it in the MIT band; reading it did not.**
3. **The carve-out appendix.** `openai/evals` at **7,022 B** is canonical MIT
   for ~1.05 kB and then excludes the bundled datasets. **Code MIT, data not.**

In all three cases GitHub's API reported `NOASSERTION` or nothing at all. **The
byte-length channel is a triage filter, not a verdict** — it was being used as a
verdict, and **T188/T189** record the correction.

### What is NOT in scope, recorded so a later pass does not re-derive it

- **There is no finance-vertical foundation on this plane.** Searched for an
  open-source bank model-risk-management framework covering AI agents; what came
  back was **arXiv method papers** (a POMDP-based validation framework for
  agentic systems, June 2026; evidence-graded maturity models; agent-runtime
  governance-evidence benchmarks) and **horizontal tooling**. Not one released
  codebase targets a financial supervisor's instrument. **Declared gap, not
  silence.**
- **No kill-switch latency figure exists in any README in this file.** OCC
  2026-54 commentary says examiners want the speed tested. Measurable here with
  permissive repos alone; **not measured this pass.**
- **The retention question is untouched.** Nothing in this stack states a
  retention policy that matches a bank's records schedule. Presidio reduces the
  exposure; it does not answer how long a hash-chained ledger must be kept, or
  by whom.

## Pass 28 (2026-12-09) — the post-quantum migration stack, and the licence chain that does not reach the bottom

**Why these repos.** FINMA 05/2026 wants a PQC roadmap by mid-2027, MAS
P019-2026 wants migration plans filed by 30 Jun 2027, and the US Treasury's
Quantum-Readiness Task Force is organised around vendor exposure. All three ask
for the same two artefacts: **an inventory of what cryptography a bank runs**,
and **a path to ML-KEM / ML-DSA**. The repos below are the entire permissive
supply for both, and **none of them is financial** — see `intel/trends.md`
**T205**: the industry token `post-quantum banking` returns 49 repositories
whose best result is an "AGI-powered ecosystem" at 22 stars.

⚠️ **Fingerprint recipe, named because the fleet's was not (T215):** every
`fingerprint` below is **`tr -d '[:space:]' | sha256sum | cut -c1-12`**, which
is the recipe recovered from legal's published anchors. **The fingerprints in
this file's older rows reproduce under no method tested (≈90 combinations over
three rows) and are UNVERIFIED — do not compare them with these.**

### The algorithm layer — what actually implements ML-KEM and ML-DSA

| Repo | Licence (bytes, `sha256`-nospace-12) | ★ | Last push | What it is |
|---|---|---|---|---|
| https://github.com/openssl/openssl | **Apache-2.0** 10,175 B `26a80964959b` | 31,674 | 2026-12-09 | The default TLS stack of the industry. ML-KEM hybrid groups arrived in **3.5**; anything on 3.0.x cannot negotiate PQC at all, which is the single most common blocker in an estate. **Appendix removed from its Apache text — see T216** |
| https://github.com/open-quantum-safe/liboqs | **MIT** 1,324 B `3a71f8e0c8eb` — badge **NOASSERTION** | 3,223 | 2026-12-09 | The broad-coverage PQC library and the one every integration reaches for. **Its own LICENSE warns that vendored subfolders are licensed differently** — that warning is why the badge is NOASSERTION (T206) |
| https://github.com/open-quantum-safe/oqs-provider | **MIT** 1,169 B `a8d7ee681d98` | 530 | 2026-12-08 | OpenSSL 3 provider exposing liboqs algorithms. **The lowest-friction way to put PQC under software that already speaks OpenSSL** without changing the application |
| https://github.com/pq-code-package/mlkem-native | **Apache-2.0 OR ISC OR MIT** 16,119 B `90b1ee155bef` — badge **NOASSERTION** | 282 | 2026-12-07 | ML-KEM (FIPS 203). **The named successor to PQClean** and a *disjunctive* grant — strictly more permissive than MIT (T207) |
| https://github.com/pq-code-package/mldsa-native | **Apache-2.0 OR ISC OR MIT** 16,152 B `2b147145565d` — badge **NOASSERTION** | 147 | 2026-12-07 | ML-DSA (FIPS 204). The signature half, and the half **nobody has deployed** — Brazil's banks moved key exchange and left certificates classical (T203) |
| https://github.com/pq-code-package/slhdsa-c | multi-grant 13,441 B `f988aafd44a4` — badge **NOASSERTION** | 17 | 2026-12-06 | SLH-DSA (FIPS 205), the hash-based signature fallback. 17 stars: **the conservative option is also the least-exercised code** |
| https://github.com/aws/aws-lc | composite 20,338 B `3d58c5762824` — badge **NOASSERTION** | 893 | 2026-12-09 | AWS's BoringSSL fork with ML-KEM, FIPS-validated branches. The 20 kB LICENSE is a **concatenation** (BoringSSL + OpenSSL + ISC heritage): read it before vendoring |
| https://github.com/aws/aws-lc-rs | **ISC AND (Apache-2.0 OR ISC)** 11,085 B `484140d23c12` | 698 | 2026-12-08 | Rust bindings. Note the **conjunction**: you satisfy ISC *and* one of the pair — the only AND-grant in this census |
| https://github.com/bcgit/bc-java | **MIT** 1,171 B `b1fb4a1fbe85` | 2,721 | 2026-12-06 | Bouncy Castle. **The realistic PQC path for a bank's JVM estate** — core banking, payment switches and HSM clients are Java, and this is where ML-KEM reaches them |
| https://github.com/cloudflare/circl | **BSD-3-Clause** 3,028 B `bbb963263f1e` — badge **NOASSERTION** | 1,771 | 2026-11-20 | Cloudflare's Go crypto library; hybrid KEX primitives, production-exercised at CDN scale |
| https://github.com/randombit/botan | **BSD-2-Clause** 1,311 B `5d394e03f302` | 3,368 | 2026-12-09 | C++ library with PQC support and a long audit history. ⚠️ **Its licence file is `license.txt`, lower-case** — a case-blind probe reports it absent |
| https://github.com/rustls/rustls | **Apache-2.0 / MIT / ISC** 286 B `4830bf4ef525` — badge **NOASSERTION** | 7,971 | 2026-12-08 | Memory-safe TLS with X25519MLKEM768. **The 286-byte LICENSE is a POINTER, not an absence** — T189's rule at a third of the size it was measured on |

🔴 **The upstream of this entire layer is retired.** `PQClean/PQClean` — **954★,
archived, last push 2026-08-04, SPDX NONE** — carries a **Retirement Notice**
and **has no top-level licence file at any of 18 probed paths**, with
`README.md` returning 200 in the same repo as the control. Its grants live per
scheme directory. **Cite the `pq-code-package` successors above, never
PQClean.** Full chain in **T208**.

🔴 **And one copyleft trap on this plane:** `katzenpost/hpqc` (29★, hybrid PQC
in Go) is **AGPL-3.0, 34,520 B `510e20da7765`, byte-identical to
`nextcloud/server`'s `COPYING`** — verbatim AGPL, verified by `cmp`. It will
not go into proprietary bank code. It is listed so a later pass does not
rediscover it as a permissive option.

### The inventory layer — the artefact the regulators actually made due

| Repo | Licence (bytes, `sha256`-nospace-12) | ★ | Last push | What it is |
|---|---|---|---|---|
| https://github.com/cdxgen/cdxgen | **Apache-2.0** 11,357 B `a049d520f910` | 1,151 | 2026-12-07 | The most-used CycloneDX BOM generator, and the practical entry point to a CBOM. ⚠️ Its Apache text has the **appendix brackets changed `[]`→`{}`** — identical bytes, words *and* lines to canonical, different content (**T216**) |
| https://github.com/cbomkit/cbomkit | **Apache-2.0** 11,365 B `b42beaedf240` | 192 | 2026-12-08 | **The toolset that produces a Cryptography Bill of Materials.** This is the closest thing on the plane to the regulator-facing deliverable. ⚠️ **Slug moved twice: `IBM/` → `PQCA/` → `cbomkit/`; the stale paths still resolve in git and 422 in the API (T209)** |
| https://github.com/cbomkit/sonar-cryptography | **Apache-2.0** 11,365 B `b42beaedf240` | 110 | 2026-12-08 | SonarQube plugin that **detects cryptographic usage in source**. The discovery half of the inventory, and it plugs into a scanner banks already run in CI |
| https://github.com/CycloneDX/specification | **Apache-2.0** 11,341 B `d441ae35eb47` | 593 | 2026-12-07 | The CBOM/SBOM standard itself. **The CBOM is a CycloneDX document type** — so the inventory format is settled, which is unusual this early in a duty |
| https://github.com/CycloneDX/cyclonedx-python-lib | **Apache-2.0** 11,357 B `ddacef491153` | 122 | current | Models and serialisation for building CycloneDX documents programmatically. **Canonical Apache-2.0 anchor, reproduced from three owners (T216)** |
| https://github.com/sbom-tool/sbom-tools | **MIT** 1,067 B `9765b95d7725` | 276 | current | Semantic SBOM/CBOM **diff** and quality scoring. The piece that turns one inventory into *evidence of progress* against a mid-2027 roadmap |

🔴 **`IBM/CBOM` (125★, Apache-2.0 11,357 B `ddacef491153`) is a DIFFERENT repo
from `IBM/cbomkit`, not an old path for it** — HEAD `09fbe5781bfa`, 27 refs,
**last push 2025-09-17, stale by fifteen months.** The two are a near-homonym
pair and a roundup saying "IBM's CBOM tooling" does not distinguish them (T210).

### What is NOT in scope on this plane, recorded so a later pass does not re-derive it

- **No financial-specific repo exists.** 49 results for `post-quantum banking`,
  top eight measured at 22/9/3/2/2/2/2/2 stars, two of them personal
  homepages (T205).
- **The regulators' own "toolkits" are documents.** The HKMA/HKUST PQC Toolkit
  (2 Nov 2026) links no repository; CSA's Quantum-Safe Migration Handbook, which
  MAS points firms at, is a handbook (T204, G28-3).
- **Two GitHub "PQC toolkits" surfaced by search are five days old**:
  `0-to-1-Labs/post-quantum-toolkit` (**0★**, Apache-2.0 11,358 B
  `ddacef491153`, created 2026-12-04) and
  `HuffmanMainNode/Huffman-Cryptographic-Readiness-Kit` (**1★**, Apache-2.0
  10,334 B `878f2b8ba99d`, created 2026-12-04). **Recorded as existing, not as
  usable.**
- **`open-quantum-safe/oqs-demos`** (189★, 2026-11-17) has **no licence file**
  over 6 paths with a README control of 200 — useful as reference
  configurations, not as code to ship.

## Pass 29 (2026-12-10) — the settlement foundations: excellent, permissive in substance, and six of the best report no licence at all

**Plane: securities settlement acceleration.** The layer under the (absent)
agents is the strongest this KB has measured on any plane. The problem is not
quality or availability — it is that **the metadata filter Globant uses to find
permissive code is blind here**, and the reason is measurable.

### The messaging layer — where a settlement instruction actually lives

A settlement instruction is an ISO 15022 `MT54x` or an ISO 20022 `sese.*`
message. Both message families have a mature, permissive, actively maintained
Java implementation from the same publisher.

| Repo | License | Stars | Push | Licence file, measured first-party | Verdict |
|---|---|---|---|---|---|
| [prowide/prowide-core](https://github.com/prowide/prowide-core) | Apache-2.0 | 296 | 2026-12-03 | `LICENSE.txt` **11,358 B / 1,581 w / 202 l / `ddacef491153`** | **Verbatim Apache-2.0.** SWIFT MT (FIN) — this is the ISO 15022 layer |
| [prowide/prowide-iso20022](https://github.com/prowide/prowide-iso20022) | Apache-2.0 | 240 | 2026-11-27 | `LICENSE.txt` **11,357 B / 1,581 w / 201 l / `ddacef491153`** | **Verbatim Apache-2.0.** Full ISO 20022 business model and parser |
| [svapnil/iso20022.js](https://github.com/svapnil/iso20022.js) | MIT | 395 | 2026-09-30 | `LICENSE` **1,073 B**, invariant **`244c9ed9d8b2`** | **Verbatim MIT.** TypeScript; payment-initiation oriented, not securities |
| [moov-io/iso20022](https://github.com/moov-io/iso20022) | Apache-2.0 | 78 | **2023-01-12** | not re-measured this pass | **Dormant ~4 years.** Recorded, not recommended |

🥇 **The two Prowide bodies differ by exactly one byte, and that single byte
closes an ambiguity this fleet has carried for passes.** `prowide-core` is
11,358 B over 202 lines; `prowide-iso20022` is 11,357 B over 201 lines; the
whitespace-collapsed fingerprint is **identical** (`ddacef491153`). Stripping
one leading newline from the first makes it **byte-identical** to the second —
proven constructively, not inferred. **The fleet's "Apache-2.0 = 11,357–11,358 B"
is not two variants. It is one file plus or minus a leading newline.** Full
derivation in `intel/trends.md` **T220**.

### The domain-model layer — and the licence that is not a software licence

| Repo | GitHub says | Actually carries | Stars | Push | Measured |
|---|---|---|---|---|---|
| [finos/common-domain-model](https://github.com/finos/common-domain-model) | `NOASSERTION` | **Community Specification License 1.0** | 304 | 2026-12-09 | `LICENSE.md` 16,142 B / 2,295 w / 98 l / `6752157dc9c2` |
| [finos/FDC3](https://github.com/finos/FDC3) | `NOASSERTION` | **Community Specification License 1.0** | 276 | 2026-12-09 | `LICENSE.md` 16,129 B / 2,293 w / 99 l / `05d44d90e9fa` |

🔴🔴 **The CDM is the ISDA / ISLA / ICMA post-trade domain model, and its licence
says in its own purpose clause: *"It is not intended for source code."*** The
project's README nevertheless states that *"underlying code assets are released
under the Community Specification License 1.0"* — while the same README's
`## License` section says only that *"Specifications in the repository are
subject to"* it. **Three consequences a studio must handle, none of them
blocking, all of them checkable:**

1. **The patent grant is opt-in, not automatic.** §2.1.3 extends it *only* to
   licensees who have performed one of three affirmative acts: ship the licence
   in the source root, ship it in the documentation, or open a pull request to
   the specification's notices file. **Apache-2.0 §3 grants patents on receipt;
   this does not.** A client that implements the CDM and performs none of the
   three acts has **no patent licence**. That is one line on a build checklist
   and nobody is selling it.
2. **Attribution is required for derivative works of the model, and explicitly
   *not* required for implementations** (§1.2). Forking the model files and
   building against them are different obligations.
3. **Your licence depends on which version you pin.** `NOTICE.md` records that
   versions **before 4.0.0** are under the **ISDA CDM™ License**, not this one.
   See **T221** — this is the eleventh licence mode in the fleet's catalogue.

### The execution and risk layer — four repos, four bespoke licences, zero SPDX

| Repo | GitHub says | Actually carries | Stars | Push | Measured | Substance |
|---|---|---|---|---|---|---|
| [quickfix/quickfix](https://github.com/quickfix/quickfix) | `NOASSERTION` | QuickFIX Software License 1.0 | 2,020 | 2026-05-20 | 2,073 B / 282 w / 45 l / `4939dfb02c28`; holder `Oren Miller`, 2001-2020 | **BSD-4-Clause-like.** §3 advertising clause |
| [quickfix-j/quickfixj](https://github.com/quickfix-j/quickfixj) | `NOASSERTION` | same licence, different holder | 1,164 | 2026-12-07 | 2,096 B / 284 w / 45 l / `a1471b7909fb`; holder `quickfixengine.org`, 2001-2005 | Same obligations |
| [quickfixgo/quickfix](https://github.com/quickfixgo/quickfix) | `NOASSERTION` | same licence, CRLF throughout | 905 | 2026-12-08 | 2,144 B / 284 w / 46 l / `b32976f19e80`; holder `quickfixengine.org`, **`2001-`** (no end year) | Same obligations |
| [OpenSourceRisk/Engine](https://github.com/OpenSourceRisk/Engine) | `NOASSERTION` | bespoke, BSD-3-Clause in substance | 844 | 2026-12-02 | **`license.txt`** 1,628 B / 241 w / 30 l / `32ac27b80a11`; holders Quaternion Risk Management Ltd (2016-2020) and Acadia Inc (2021) | **BSD-3-Clause clauses, paraphrased text** |

🥇🥇 **Six of this plane's eight highest-starred repositories report
`NOASSERTION`, and not one of them is unlicensed.** Every one carries a real,
permissive, redistributable grant — written in prose SPDX cannot match. **A
licence screen that filters on `license.spdx_id ∈ {MIT, Apache-2.0, BSD-*}`
rejects the entire execution layer of the securities market.** Details and the
family comparison are in **T223**.

🔴 **Two obligations Apache-2.0 and MIT do not impose, which a client deliverable
must carry:**
- **QuickFIX §3** requires that **end-user documentation** include the
  acknowledgment *"This product includes software developed by
  quickfixengine.org"* (or that it appear in the software itself). This is the
  BSD advertising clause. It is a deliverable-level obligation, not a
  source-level one, and it is routinely missed.
- **QuickFIX §4/§5** forbid using the QuickFIX name to endorse a derived product
  and forbid naming a derived product "QuickFIX", absent written permission —
  which the clause says to request from `ask@quickfixengine.org`. ⚠️ **On the
  C++ engine the recorded rights holder is a named individual (`Oren Miller`),
  not the address the clause routes you to.** Flagged as a due-diligence item,
  not as an obstacle.

### The workflow layer — a six-repo family, split licences, and the name that is not a repo

A secondary roundup named "FINOS Fluxnova" as a post-trade orchestration
platform. **There is no repository at `finos/fluxnova`** (see **T225**). There
is a family, and its licence is split by component:

| Repo | License | Stars | Push | Role |
|---|---|---|---|---|
| [finos/fluxnova-bpm-platform](https://github.com/finos/fluxnova-bpm-platform) | Apache-2.0 | 119 | 2026-12-09 | BPMN/DMN engine — the workflow core |
| [finos/fluxnova-modeler](https://github.com/finos/fluxnova-modeler) | **MIT, verbatim (`244c9ed9d8b2`)** | 32 | 2026-12-09 | BPMN/DMN/Forms modelling UI |
| [finos/fluxnova-control-center](https://github.com/finos/fluxnova-control-center) | Apache-2.0 | 15 | 2026-12-09 | Operations and monitoring |
| [finos/fluxnova-docs-manual](https://github.com/finos/fluxnova-docs-manual) | `NOASSERTION` | 13 | 2026-12-09 | Documentation sources |
| [finos/fluxnova-examples](https://github.com/finos/fluxnova-examples) | Apache-2.0 | 8 | 2026-12-09 | Reference workflows |
| [finos/fluxnova-plugins](https://github.com/finos/fluxnova-plugins) | Apache-2.0 | 3 | 2026-12-09 | Extensions |

🔵 **`fluxnova-modeler`'s licence file carries two copyright lines —
`Camunda Services GmbH` 2015-2025 and `FINOS` 2025-present — and it is a
verbatim MIT.** It is also the single repository that broke the fleet's MIT
equality probe and led to the probe's replacement; see **T219**. The family was
created in **October–November 2025**, which makes it the newest serious workflow
substrate available to this plane.

### Nine repos, measured, that are purpose-built for settlement — and the ceiling

| Repo | License | Stars | Created | Push |
|---|---|---|---|---|
| [Mirzabaig313/PaperTrade-India](https://github.com/Mirzabaig313/PaperTrade-India) | MIT, verbatim | 19 | 2026-07-01 | 2026-12-05 |
| [Dpk376/PostTradeClearingPlatform](https://github.com/Dpk376/PostTradeClearingPlatform) | MIT, verbatim | 5 | 2026-04-01 | 2026-06-25 |
| [Nishit-Fin/equity-settlement-recon](https://github.com/Nishit-Fin/equity-settlement-recon) | MIT, verbatim | 1 | 2026-12-01 | 2026-12-01 |
| [paras1234-eng/ssi-validation-engine](https://github.com/paras1234-eng/ssi-validation-engine) | MIT, verbatim | 1 | 2025-06-30 | 2025-06-30 |
| [iaamirx/settlement-process-mining](https://github.com/iaamirx/settlement-process-mining) | **none** | 1 | 2026-09-27 | 2026-09-27 |
| [noxinsun-source/settle-recon](https://github.com/noxinsun-source/settle-recon) | MIT, verbatim | 0 | 2026-09-27 | 2026-09-27 |
| [shushengfuqin/settlementInstruction](https://github.com/shushengfuqin/settlementInstruction) | MIT, verbatim | 0 | 2026-02-15 | 2026-02-15 |
| [jontymayhew/quantum-settlement-optimisation](https://github.com/jontymayhew/quantum-settlement-optimisation) | MIT, verbatim | 0 | 2026-09-24 | 2026-09-24 |
| [hyperledger-labs/xcsi](https://github.com/hyperledger-labs/xcsi) | Apache-2.0 | 0 | 2020-07-07 | **2022-04-13** |

**Nine rows. Ceiling 19★, and that one is a paper-trading simulator.** Eight of
nine were created in 2025 or 2026; `xcsi` is the only institutionally-hosted one
and it has been dead for nearly four years. ⚠️ **Every MIT above was confirmed
verbatim by the holder-invariant fingerprint `244c9ed9d8b2`, 10 of 10, with four
negative controls** — not by trusting `license.spdx_id`.

## Pass 30 (2026-12-10) — the reversal foundations: the return-code layer is complete, permissive and alive, and the layer above it is one abandoned Go library

**The one-line version of this pass's supply picture:** everything needed to
*express* a payment return exists under Apache-2.0 and was pushed today;
everything needed to *run* one is either dead since 2022, noncommercially
licensed, or absent. The gap on this plane is not vocabulary. It is lifecycle.

### The return-code layer — complete, permissive, and pushed the day of this pass

| Repo | Licence (measured) | ★ | Pushed | Lang | What it gives this plane |
|---|---|---|---|---|---|
| https://github.com/moov-io/ach | Apache-2.0 | 575 | 2026-12-10 | Go | **All 71 Nacha return reason codes** in `addenda99.go` — `R01`–`R47`, `R50`–`R53`, `R61`–`R77`, `R80`–`R85`. Includes **R11** and **R17**, the codes an RDFI uses to return an *improper reversal*. Reader, writer and validator for ACH files |
| https://github.com/juspay/hyperswitch | Apache-2.0 (11,358 B; body 9,129 B / `59d8f0ba87ad`) | 46,467 | 2026-12-10 | Rust | Dispute and refund cores (`core/disputes.rs`, `core/refunds.rs`, `api_models/src/disputes.rs`), evidence blocks, connector webhooks |

⚠️ **Correction to this KB's own figure:** `moov-io/ach` is recorded at **572★
on 2026-11-21** (line 74 of this file). Re-measured today: **575★, pushed
2026-12-10.** The repo is not merely alive, it is active.

🔵 **The probe that found the R-codes is worth copying.** `returnCodes.go`,
`returnCode.go` and `return.go` all return **404**; the codes live in
`addenda99.go`, because in the Nacha file format a return *is* an addenda
record. **Guessing the filename from the concept fails here; the format decides
the filename.** Positive control: `batch.go` and `file.go` both 200.

### The message layer — one family, four message ids, and an abandoned ceiling

| Repo | Licence (measured) | ★ | Pushed | Lang | Message coverage |
|---|---|---|---|---|---|
| https://github.com/prog-nov/iso20022-messages-for-go | Apache-2.0 (11,358 B; body 9,129 B / `59d8f0ba87ad`) | 13 | **2022-07-25** | Go | `pacs.004`, `camt.029`, `camt.056`, `camt.087` — the whole reversal family. **The ceiling of this plane, and dead for over four years** |
| https://github.com/prog-nov/iso20022-struct-go | Apache-2.0 (11,357 B; body 9,129 B / `59d8f0ba87ad`) | 8 | **2022-07-25** | Go | Go structs for `pain.001`, `pacs.002`, `pacs.004` and others |
| https://github.com/prog-nov/addon-iso20022 | Apache-2.0 (11,357 B; body 9,129 B / `59d8f0ba87ad`) | 6 | **2022-07-25** | Go | Addon message elements for the above |
| https://github.com/sebastienrousseau/camt-exceptions | Apache-2.0 badge, **text altered** (10,287 B) | 1 | 2026-12-09 | Python | **camt.056** generation, XSD-valid. The only *living* implementation of the Exceptions & Investigations family |
| https://github.com/Beneficial-Strategies/Iso20022Library | MIT (1,066 B, holder `Jeff Ward`) | 12 | 2026-11-12 | C# | ISO 20022 payments messaging in C# |
| https://github.com/Mbanq/iso20022 | Apache-2.0 (11,362 B; body 9,129 B / `59d8f0ba87ad`) | 6 | 2025-07-30 | Python | Generates **Fedwire and FedNow** payment messages |
| https://github.com/SuricatoAviones/isobridge | Apache-2.0 (11,357 B; body 9,129 B / `59d8f0ba87ad`) | 1 | 2026-11-17 | Java | Converts between **ISO 8583 and ISO 20022** by declarative YAML — the card-to-push bridge, and the only repo that sits across both halves of this plane |
| https://github.com/dvbern/iso20022 | **Apache-2.0 in substance**, `NOASSERTION` badge, Markdown-reformatted (body 9,180 B / `f354dd6275bb`) | 16 | 2026-08-19 | Java | Exports `pain` payment orders. Swiss origin |
| https://github.com/socrates8300/k2payments | AGPL-3.0 (34,020 B; normative body 31,637 B / `f518e81b7974`) | 2 | 2026-08-12 | Rust | Payment message processing runtime on `mx20022`. **Copyleft — flag before any client build** |
| https://github.com/amirizalrahmat0799/instant-transfer-switch | MIT (1,078 B, holder `Ahmad Amirizal Rahmat`) | 0 | 2026-10-20 | Java | DuitNow-style real-time interbank switch routing ISO 20022 `pacs` messages. APAC-shaped |

**Ten real rows.** 🔴 **The ceiling of the reversal-message family is 13★ and it
has not been touched since 2022-07-25.** The three `prog-nov` repos are the only
projects that cover `pacs.004`, `camt.029`, `camt.056` and `camt.087` together,
they are properly Apache-2.0, and they are abandoned. **Everything newer covers
one message, not the family.**

### 🥇🥇 Licence metrology — pass 29's fingerprints replicate on eight new files, and one of them has a false-positive mode

**Both instruments were run, because `legal` pass 34 nominated its arithmetic
model and pass 29 had already retired it in favour of a fingerprint. Pass 29's
instrument stands; full reasoning in `intel/trends.md` `T230`.**

**MIT — `T219`'s fingerprint, 4/4 verbatim.** Normalise the title, delete every
`^Copyright…$` line, strip all whitespace, SHA-256[:12]:

| Repo | Raw bytes | Holder | Chars | Fingerprint |
|---|---|---|---|---|
| https://github.com/Beneficial-Strategies/Iso20022Library | 1,066 | `Jeff Ward` | 869 | **`244c9ed9d8b2`** |
| https://github.com/krishyaa06/prism-payroute | 1,072 | `Soumya Bhandare` | 869 | **`244c9ed9d8b2`** |
| https://github.com/amirizalrahmat0799/instant-transfer-switch | 1,078 | `Ahmad Amirizal Rahmat` | 869 | **`244c9ed9d8b2`** |
| https://github.com/mendesalexandre/pix-sicredi | 1,082 | `Alexandre Teixeira Mendes` | 869 | **`244c9ed9d8b2`** |

🔵 **`legal`'s corrected arithmetic also lands 4/4 at residue 0, so its
correction — subtract the holder NAME, not the copyright LINE — is confirmed in
a second industry. It stays retired anyway:** all four files here are
single-holder ASCII with a single year, which is precisely the easy case pass 29
showed the arithmetic survives.

**Apache-2.0 — `ddacef491153` / 8,641 chars, whole file collapsed: 5 of 8
canonical.** `prog-nov/iso20022-struct-go`, `prog-nov/addon-iso20022`,
`prog-nov/iso20022-messages-for-go`, `SuricatoAviones/isobridge` and
`juspay/hyperswitch`. 🔵 **`T220` confirmed without re-deriving it:
`hyperswitch` and `iso20022-messages-for-go` are 11,358 B against the others'
11,357 B and the fingerprints are identical — the leading newline, exactly as
pass 29 proved.**

### 🥇🥇🥇 The three Apache deviations, each isolated to one cause — and only two of them matter

**(a) `Mbanq/iso20022` DEVIATES and is instructedly correct.** Collapsed 8,646
chars / `3ce77ec6df41`, +5. The +5 is one word-level opcode **inside the
appendix**:

```
canonical appendix : [yyyy] [name of copyright owner]
Mbanq's appendix   : [2025] [BAAS Corporation d/b/a Mbanq]
```

**Cut at `APPENDIX: How to apply` and the two normative bodies are
byte-identical** — collapsed **7,717 chars / `c3716932c584`** for both. ⇒ 🥇🥇🥇
**The appendix is a form the licence tells the licensor to fill in, so a
whole-file fingerprint reports every compliant publisher as a deviation.**
🟢 **Division of labour, and it settles the two recipes this fleet now carries:
cut at the appendix to adjudicate the GRANT (7,717 / `c3716932c584`, or
9,129 B / `59d8f0ba87ad` under `legal`'s normalisation — same body, two
recipes); use the whole file only to DETECT that something changed
(8,641 / `ddacef491153`), then diff to learn whether the change was in the
appendix (lawful) or the body (not).** See `T231`.

**(b) `sebastienrousseau/camt-exceptions` DEVIATES in the BODY, and that is the
one that matters.** Apache-2.0 badge, 10,287 B, collapsed 8,190 chars /
`ea453aa19ac4`, **no `APPENDIX` header anywhere**. Exactly two opcodes against
canonical: an inserted `the` inside **§1's definition of *Contribution***
(*"submitted to the Licensor"* for *"submitted to Licensor"*), and the appendix
boilerplate filled in with `Copyright 2026 Sebastien Rousseau` and inlined with
the header deleted (+556 B). ⇒ 🔴 **The second opcode is Mbanq's lawful act; the
first is not. §4 of Apache-2.0 requires the licence to be retained, and a body
that does not match cannot be certified from the SPDX id** — which the API, the
badge and the repo page all give as `Apache-2.0`. See `T232`.

⚠️ **Defect found in `legal`'s `3034-R3` recipe: it cuts at `APPENDIX: How to
apply`, and when the appendix is ABSENT a naive implementation falls through and
hashes the whole file**, producing a number that is not comparable with the body
anchor. 🟢 **Detect the missing marker and report it as a shape, not a length.**

**(c) `dvbern/iso20022` DEVIATES because of its file extension.** `NOASSERTION`
badge, `LICENSE.md`, 10,234 B, collapsed 8,614 chars / `57e1b013aa1d`. Under
`legal`'s body normalisation it is 9,180 B and decomposes exactly:

```
9129  canonical normative body (59d8f0ba87ad)
 +36  nine section headings promoted to "###"
 -16  the four "(a) (b) (c) (d)" sub-clause markers of section 4, converted to Markdown list syntax
 +22  the leading "## License Information" heading
  +9  three ``` code fences
----
9180  measured  ->  residue 0
```

⇒ **Confirms pass 29's `T223` mode with a cause `T223` did not contain:** its
six `NOASSERTION` cases were bespoke texts and specification licences, where the
classifier declined because the text really was non-standard. **Here the text is
canonical and the classifier declined because of Markdown chrome on a `.md`
file.** 📌 **Add `LICENSE.md` plus a Markdown stripper to the fleet's licence
reader — this is a 16★ European payments library that is adoptable and whose
repo page says nothing.** See `T233`.

### 🔴 The second PolyForm Noncommercial in this KB, on the only repo that names this plane's standard family

`ChRotsides/reconcile` (0★, pushed 2026-11-07) reports `NOASSERTION`; its
`LICENSE` (5,275 B, collapsed 4,445 chars / `0bc9d757dc7e`) is **PolyForm
Noncommercial License 1.0.0** — research and noncommercial use only, commercial
use by separate agreement with the author. A **712 B** author preamble carries a
`Required Notice` clause and a third-party data carve-out naming
`FinRCA-AI-Bench`; the licence text proper is 4,563 B / `6b2cfa8a776c`.

**Not a new mode — pass 26's `T169` already found PolyForm on
`ctoldigital/axuse` (819★, 4,666 B / `1745b3b09051`).** ⚠️ **And the two do not
reconcile: 103 B unexplained after the preamble is removed, because `axuse`'s
file was not re-fetched this pass (`3030-G12`). Declared, not explained away.**

⇒ 🔴 **The commercial point: the one project in the world that names the ISO
20022 message family built for this plane cannot be used by Globant or a
client.** 📌 **Of the three `NOASSERTION` repos measured this pass, two hide a
usable permissive grant and one hides a prohibition.** See `T234`.

### What is NOT in scope on this plane, recorded so a later pass does not re-derive it

- **Core ledgers and double-entry** (`formancehq/ledger`, `blnkfinance/blnk`,
  `apache/fineract`) are already in this file and are *not* reversal
  infrastructure: posting a compensating entry is bookkeeping, not a recall.
- **Reconciliation engines** were searched and are a different plane:
  `"open source reconciliation engine finance"` returns **1** repo (0★, MIT,
  https://github.com/Naresh-Paturi-Community/openrecon).
- **Fraud scoring** is well supplied and already covered by this KB; it predicts
  the loss, it does not undo the payment.

## Pass 31 (2026-12-11) — the reusable-identity foundations: the bank side is Apache-2.0 all the way down

**Plane:** reusable digital identity as the KYC onboarding channel
(`intel/trends.md` **§31**). This is the layer under the agents: the credential
formats, the OpenID4VC protocol implementations, and the **verifier / relying-party
services a bank actually deploys**.

🥇🥇 **The headline for a studio: a bank on this plane is a *relying party*, and
every relying-party component in the EU reference implementation is
Apache-2.0.** The only copyleft part of the EU stack is the **citizen wallet
app** (EUPL-1.2), which a bank has no reason to fork. **The licence objection to
an EUDI programme does not survive contact with the repository list** (`§31.4`).

⚠️ **The licence-byte rule at the top of this file does not hold here.** Genuine
Apache-2.0 files on this plane measure **eleven distinct lengths, 9,424–11,402 B**
(`§31.9`). Lengths and digests below are **evidence of what was read**, not
classifiers. The working test is `grep -c "END OF TERMS AND CONDITIONS"` plus a
head match on `Apache License.*Version 2\.0`.

### Permissive — the relying-party (bank-side) stack

| Repo | Licence (bytes · `sha256`) | Stars | Pushed | Role in a build |
|---|---|---|---|---|
| https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint | Apache-2.0 · 9,425 B `30251107b551` | 69 | 2026-12-10 | 🥇 **The relying-party endpoint — this is the bank's component.** Backend REST service acting as Verifier/RP trusted end-point. Start here, not at the wallet |
| https://github.com/eu-digital-identity-wallet/eudi-srv-pid-issuer | Apache-2.0 · 9,425 B `30251107b551` | 43 | 2026-12-10 | PID/**mDL** issuer micro-service per OpenID4VCI. Use it as the test counterparty while **no certified wallet exists** (`§31.3`) |
| https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-openid4vp-kt | Apache-2.0 · 9,425 B `30251107b551` | 37 | 2026-12-08 | OpenID4VP (presentation) in Kotlin — the protocol the Art 5b(3) data allowlist is enforced on |
| https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-openid4vci-kt | Apache-2.0 · 9,425 B `30251107b551` | 48 | 2026-12-09 | OpenID4VCI (issuance) in Kotlin |
| https://github.com/eu-digital-identity-wallet/eudi-web-verifier | Apache-2.0 | 38 | 2026-12-08 | Web front end for the verifier endpoint — a demo harness for a client workshop |
| https://github.com/openwallet-foundation/multipaz | Apache-2.0 · 11,358 B `cfc7749b96f6` | 305 | 2026-12-10 | **The credential SDK with the broadest reach** — mdoc/mDL and digital credentials, Linux Foundation governance. The APAC/NA counterpart to the EU libs |
| https://github.com/openwallet-foundation/acapy | Apache-2.0 · 11,402 B `177aa43a6265` | 495 | 2026-12-08 | **The most-starred permissive project on the plane.** Server-side agent framework for decentralised identity (non-mobile). Paired: `acapy-vc-authn-oidc` (157★, Apache-2.0) puts **VC authentication behind OIDC** — the shortest path from a wallet to an existing bank IdP |
| https://github.com/walt-id/waltid-identity | Apache-2.0 · 11,357 B `c71d239df917` | 332 | 2026-12-11 | Issue / hold / verify, explicitly positioned for **eIDAS 2**. Community edition is the Apache-2.0 tier of a commercial product — check feature boundaries before architecting on it |
| https://github.com/procivis/one-core | Apache-2.0 · 11,340 B `d3685c06c1d8` | 163 | 2026-12-04 | Issue, hold and verify with **eIDAS 2.0, ISO 18013-5 mdocs, IETF SD-JWT VC, OID4VC and W3C VCs** in one core. The widest standards surface measured on the plane |
| https://github.com/spruceid/isomdl | **Apache-2.0 OR MIT** · `LICENSE-APACHE` 11,357 B + `LICENSE-MIT` 1,077 B, declared in `Cargo.toml` | 18 | 2026-12-04 | 🥇 **The only live ISO 18013-5 (mdoc) implementation** — and therefore the library for the **North America mDL duty** (`§31.7`). Rust. ⚠️ It has **no `LICENSE` file**, so this KB's single-path probe reports "no licence found" on the most permissive repo on the plane (`§31.8`) |
| https://github.com/spruceid/ssi | Apache-2.0 · 11,357 B `58d1e17ffe51` | 266 | 2026-12-10 | Core decentralised-identity library (Rust). Same byte length as `waltid-identity`, **different digest** — see the metrology note below |
| https://github.com/Sphereon-Opensource/OID4VC | Apache-2.0 · 11,347 B `640f3b74b93e` | 93 | 2026-07-03 | TypeScript OID4VC modules for **issuers, holders and RPs**. The JS/TS alternative to the Kotlin EU libs |
| https://github.com/facenox/face-antispoof-onnx | Apache-2.0 · 11,347 B `9df8ad985dda` | 286 | 2026-10-15 | 🥇 **The only cleanly-licensed, alive, four-channel-clean liveness repo found in a 52-repo cluster** (`§31.5`). ONNX packaging of Minivision's Silent-Face-Anti-Spoofing, credited in its README. **Its 1,867★ Apache-2.0 parent has been dead since 2023-10-03 and still outranks it** |
| https://github.com/openeudi/core | Apache-2.0 · 10,772 B `1c84f00d35c6` | **1** | 2026-10-21 | Framework-agnostic **TypeScript SDK for EUDI age and identity verification over OpenID4VP** — i.e. it targets exactly the relying-party gap. ⚠️ **1 star, not an official Commission project.** Listed because the gap is real, flagged because the project is unproven |

### Copyleft and mixed — usable, but the layer decides

| Repo | Licence | Stars | Note |
|---|---|---|---|
| https://github.com/mosip/esignet | **MPL-2.0** · 16,725 B `1f256ecad192` | 44 | OIDC authentication service for national-scale verification. **File-level copyleft: integrating is fine; modifying and shipping its files is the part legal clears.** The LATAM/APAC/Africa substrate |
| https://github.com/mosip/inji-wallet | **MIT** · 1,093 B `fa668fc3547b` | — | The MOSIP holder wallet. **MIT — the mirror image of the EU split** (`§31.4`) |
| https://github.com/eu-digital-identity-wallet/eudi-app-android-wallet-ui | **EUPL-1.2** · 13,961 B `7fe97aa18fcf` | 245 | The citizen wallet prototype. **The only copyleft component in the EU stack, and a bank does not need it** |
| https://github.com/facex-engine/facex | Apache-2.0 top level · 11,358 B `cfc7749b96f6` — **but a `CC BY-NC-SA 4.0` notice on the detector header** per its own README | 356 | 🔴 **Mixed licence with a non-commercial component.** The carve-out is identified and therefore excludable — but it must be excluded. Its README also declines to pin an immutable training-data snapshot |

### 🔴 Archived — two of them, and both matter

| Repo | Stars | Last push | Why it matters |
|---|---|---|---|
| https://github.com/auth0-lab/mdl | 91 | **2026-05-21** · `archived: true` | The most-starred ISO 18013-5 mdoc parser, **archived four months before FinCEN told US banks they may read an mDL for CIP** (`§31.7`). Still ranks first |
| https://github.com/openwallet-foundation/sd-jwt-js | 83 | **2026-11-04** · `archived: true` | 🔴 **The OpenWallet Foundation's JavaScript SD-JWT implementation is archived** — and **SD-JWT VC is a credential format the EUDI stack depends on.** For TS/JS work use `Sphereon-Opensource/OID4VC` or `openeudi/core`; for JVM use the EU libs |

### 🔴🔴 Metrology: licence length fails in BOTH directions, measured on one plane in one day

This KB has used byte length to classify licences for ten passes. This plane
breaks it twice, in opposite ways:

- **Same text, different length.** `eudi-srv-wallet-provider` (9,424 B
  `e5ed8489a947`) vs `eudi-srv-verifier-endpoint` (9,425 B `30251107b551`).
  `cmp` → *"EOF on wp.lic after byte 9424, in line 132"*; `diff` → `\ No newline
  at end of file`. **Identical licence text; one trailing newline; two digests.**
- **Different bytes, same length.** `openwallet-foundation/sd-jwt-js` (11,357 B
  `c71d239df917`, 201 lines) vs `spruceid/ssi` (11,357 B `58d1e17ffe51`, 201
  lines). `diff` shows `ssi` has **a leading blank line added and the trailing
  newline removed** — two edits that cancel to the same byte count. **Same
  length, same line count, different bytes, identical licence.**

📌 **So length over-merges and digests over-split, on the same plane, in the same
hour.** The replacement test was run against all four files and passes all four:

```sh
grep -c "END OF TERMS AND CONDITIONS" LICENSE   # >= 1
head -3 LICENSE | grep -cE "Apache License"     # >= 1
```

🔵 **Cross-KB corroboration, offered as a fingerprint fact:** Apache-2.0 at
**11,357 B with `sha256` prefix `c71d239df917`** is the same file the `legal` KB
recorded for `ZongziForu/cn-law-hub` at `HEAD`, and it appears here on both
`openwallet-foundation/sd-jwt-js` and `walt-id/waltid-identity`. **That digest
is a widely-shared canonical variant, not a repo-specific fact — do not treat a
digest match as evidence of a shared origin.**

### Probe-path correction (affects every future pass)

`spruceid/isomdl` proves the licence channel can produce a **false negative**:
the grant is `Apache-2.0 OR MIT`, and the files are `LICENSE-APACHE` and
`LICENSE-MIT` with the declaration in `Cargo.toml`. **Add to the probe:**

1. `LICENSE-APACHE`, `LICENSE-MIT`, `LICENSE-BSD` (the Rust dual-licence
   convention), and
2. the **package manifest** — `Cargo.toml`, `package.json`, `pyproject.toml`,
   `pom.xml` — whose `license` field is a first-class declaration.

## Pass 32 (2026-12-11) — the substrate under a delegated obligation, and two licence constants instead of one

**What this pass needed from the foundation layer:** a corpus that can answer
*"what did this rule say on day D"* for a financial obligation whose content sits
in a Commission Delegated Regulation. The answer is that the corpus exists, is
excellent, and **does not hold the delegated layer at all** (`T240`). That is a
foundation-layer fact, so it belongs here as well as in `intel/trends.md`.

### The legal substrate

| Repo | Licence (measured) | Stars | Branch | Last push | What it is |
| --- | --- | ---: | --- | --- | --- |
| [`lexifina/global-law`](https://github.com/lexifina/global-law) | **CC0-1.0** (`LICENSE.md`, 935 B) | 2,506 | `main` | 2026-12-11 | One git history per country's law. **1,117 corpora** in `manifest.json` — independently reproducing `legal` pass 36's count exactly |
| [`lexifina/european-union-law`](https://github.com/lexifina/european-union-law) | NOASSERTION | **0** | `main` | 2026-12-10 | **The EU corpus is a submodule in a separate repo**, which `global-law` mounts at `european-union/union/acts`. One file per article, one commit per amending act |

🔴 **Structural fact worth more than its star count: the EU law that `global-law`
exposes is not in `global-law`.** `manifest.json` gives
`"url": "https://github.com/lexifina/european-union-law.git"`. A reader who
clones `global-law` without submodules has the index and none of the EU text, and
**the repo that holds the actual EU law has zero stars** — so every discovery
signal points at the wrapper, not the content.

### What the EU corpus holds, measured not assumed

From `european-union/union/acts` in `manifest.json`, read 2026-12-11:

- `acts: 10070`, `coverage: "10070 acts, 10627 dated versions from 1001-01-01 to 2026-11-02"`
- `history: "in-force"`, `record_to: 2026-11-03`, `checked_on: 2026-11-03`
- the index table in its `README.md` lists **167** act folders

⚠️ **This retires an inherited figure (`T249`).** `legal` pass 36 recorded
`european-union/union/acts` as holding *"the AI Act consolidated + 44.631 acts in
force"*. **`44631` appears nowhere in `manifest.json`, and no corpus in the file
has that act count** (the largest is `romania/national/acts` at 539,414; the sum
across all 1,117 corpora is 1,129,790). The EU figure is **10,070**. I did not
reconcile where 44,631 came from and I am not guessing — the number to carry
forward is 10,070, with the date it was read.

### DORA in the corpus — present, and thinner than it looks

| Folder | Act | Versions | History (verbatim from the index) |
| --- | --- | ---: | --- |
| `dora/` | Regulation (EU) 2022/2554 | **1** | `as enacted, in force 2023-01-16` |

**One version, "as enacted".** The corpus's own headline capability —
point-in-time retrieval — **does not apply to DORA**, because there is only one
version to retrieve. A studio that promises "DORA as it stood on date D" from
this substrate is promising something the data cannot do.

And the nine RTS/ITS that carry DORA's actual content are **absent, all nine**:

| Searched in the EU corpus index | Occurrences |
| --- | ---: |
| `2024/1502`, `2024/1772`, `2024/1773`, `2024/1774` | **0** each |
| `2025/301`, `2025/302`, `2025/532`, `2025/1190` | **0** each |
| `2024/2956` (Register of Information ITS) | **0** |
| any `Commission Delegated Regulation` | **0** |
| any `Commission Implementing Regulation` | **0** |

🥇 **Zero delegated and zero implementing acts of any kind across 167 indexed
acts.** Also absent: **Regulation (EU) 2024/1183** (the amending act that created
eIDAS2) and **Regulation (EU) 2026/1744** (the Digital Omnibus, which moved the AI
Act's own Annex III date). eIDAS `910/2014` and the AI Act are present; **the
instruments that changed them are not.** Full reasoning in `T240`.

### Licence metrology — the Apache recipe needed a second constant

This pass re-ran both fleet constants on new files and **verified the Apache one
against primary source**: `apache.org/licenses/LICENSE-2.0.txt` is reachable from
this environment (HTTP 200, **11,358 B raw**) and normalises to exactly
**9,984 B / `2fe6060f4405`**. The inherited constant is correct.

**But one constant cannot answer both questions a studio asks.** See `T242`:

| Question | Normalisation | Constant |
| --- | --- | --- |
| *Is this file the canonical Apache file?* | strip `\r`; cut `TERMS AND CONDITIONS` → `END OF TERMS AND CONDITIONS`, **excluding** the 27-byte end marker | **9,984 B / `2fe6060f4405`** |
| *Is the grant verbatim regardless of wrapping?* | the above, then `' '.join(t.split())` | **9,028 B / `efc42672d5e2`** ← **new this pass** |

Measured across six Apache files:

| File | Canonical? | Verbatim? | Verdict |
| --- | --- | --- | --- |
| `apache.org` (primary) | 9,984 / `2fe6060f4405` | 9,028 / `efc42672d5e2` | reference |
| `TauricResearch/TradingAgents` | ✅ same | ✅ same | canonical |
| `su-engineering/eudiw-adapter` | ✅ same | ✅ same | canonical |
| `a-sit-plus/wallet-relying-party` | ✅ same | ✅ same | canonical |
| `eudi-verify/eudi-verify` | ❌ 9,984 / **`c703fc2d634a`** | ✅ `efc42672d5e2` | **re-wrapped, grant intact** |
| `eu-digital-identity-wallet` ×2 | ❌ 9,323 / `319758b90fed` | ❌ 9,015 / `f33f80f43729` | **degraded transcription** (`T243`) |

🔴 **`eudi-verify` is the case that proves the second constant is required: the
same length (9,984 B), a different hash, and identical words.** Had I stopped at
the inherited recipe I would have published "modified Apache licence" about a
file whose grant is verbatim. The handoff's canal 5 (*word-diff against
`apache.org`*) is the right follow-up and it returned clean — **so the correct
verdict is non-canonical whitespace, not a modified licence.** This is the same
wrap problem the handoff found in MIT (`slaw` at 18 columns vs `mike` at 19);
**it occurs in Apache too, and the published Apache recipe had no defence
against it until now.**

MIT re-verified on five files: **4 of 5 at 1,020 B / `fe2a9817987f`**
(`FinGPT`, `dora-roi-toolkit`, `dora-ict-register`, `Claude-Skills-GRC`), across
four distinct raw sizes (1,068–1,086 B). The fifth is `T244` and is not MIT at all.

### Platform and ERP substrate, re-verified

| Repo | Licence | Stars | Branch | Last push | Note |
| --- | --- | ---: | --- | --- | --- |
| [`apache/fineract`](https://github.com/apache/fineract) | Apache-2.0 | 2,719 | **`develop`** | 2026-12-11 | Core banking; emits business events over Kafka/JMS |
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | Apache-2.0 | 1,182 | **`trunk`** | 2026-12-11 | The **live** OFBiz. See `T248` |
| [`frappe/erpnext`](https://github.com/frappe/erpnext) | **GPL-3.0** | 42,084 | `develop` | 2026-12-11 | Copyleft — forking it ships your changes |
| [`hcengineering/platform`](https://github.com/hcengineering/platform) | **EPL-2.0** | 28,310 | `develop` | 2026-11-09 | Huly. **Roundups call this Apache-2.0; it is EPL-2.0** — weak copyleft with a patent clause |
| [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | MIT | 24,336 | **`2.2`** | 2026-12-11 | The only genuinely permissive CRM of the four |
| [`finos/morphir`](https://github.com/finos/morphir) | Apache-2.0 | 221 | `main` | 2026-12-02 | Business logic as data — the FINOS piece that fits a rules-from-RTS pattern |
| [`finos/common-domain-model`](https://github.com/finos/common-domain-model) | **NOASSERTION** | 306 | `master` | 2026-12-11 | `LICENSE.md` is 16,142 B and non-standard; read it before adopting |

⚠️ **Five of the seven are not on `main`** (`develop` ×3, `trunk`, `2.2`,
`master`). On this plane the branch field is not a detail: four of these are the
substrate a DORA or identity engagement would actually fork.

### Probe-path note, extending the pass-19 correction

`raw.githubusercontent.com` returns **HTTP 200** from this environment for repos
that are **not attached to the session**, where `gh api repos/{owner}/{repo}/...`
is refused (`T250`). That is how every licence file, the `manifest.json`
(1,781,271 B) and all 64 DORA articles in this pass were read. **Add it to the
probe as the content channel of record;** `gh api search/repositories` stays the
metadata channel, and `git ls-remote` the existence channel — and see `T245`,
because those two channels **disagree** on at least one live repo.

## Pass 33 (2026-12-12) — the reserve-and-redemption substrate: the issuer's own contract is permissive and the auditor's tool is not

**Plane: the duty to back a payment token with reserves and honour redemption at
par.** Full argument in `intel/trends.md` `## 33`. Licences **byte-verified** by
content over `raw.githubusercontent.com` (8 filename spellings x 2 branches),
**not** read off the badge — this pass measured a **3-in-60** badge-vs-bytes
disagreement rate with errors in **both** directions (`T261`).

🔴 **Verification-channel correction, and it applies to every row in this
file.** `curl -sI https://github.com/<slug>` returned **HTTP 403 on 33 of 33**
repositories, including `apache/fineract`. **It cannot verify anything here.**
The discriminating channels are **`git ls-remote`** (32 LIVE / 1 DEAD this pass)
and **`raw.githubusercontent.com`**. See `33.7` / `T256`.

### The foundational layer for this plane, verified 2026-12-12

| Repo | Licence (measured) | Stars | Branch | Last push | Why it is foundational |
|---|---|---|---|---|---|
| https://github.com/circlefin/stablecoin-evm | **Apache-2.0 CANONICAL** (11,357 B -> **9,984 B / `2fe6060f4405`**) | **815** | `master` | 2026-08-12 | 🥇 **The actual USDC contract suite — the issuer-side substrate of the entire plane, published permissively by the issuer that the EBA just designated the EU's first significant EMT.** Start here for any token-side work; note the licence lives on `master` |
| https://github.com/binance/zkmerkle-proof-of-solvency | **MIT** 1,064 B (content-verified 2/3 markers) | **204** | `main` | 2026-11-23 | **The plane's largest live reusable codebase**: a complete zk-SNARK solvency prover for a centralised exchange. The cryptographic half of the duty, finished and permissive |
| https://github.com/summa-dev/summa-solvency | **MIT** file (`LICENSE-MIT@master`, 1,137 B) — badge says Apache-2.0 | 99 | `master` | 2024-08-26 | Halo2 zk proof-of-solvency: Rust prover + Solidity verifier contracts. **Licence splits by file and the badge reports one half** — a `T261` case |
| https://github.com/ElementsProject/reserves | **CC0-1.0** 7,049 B | 50 | `master` | 2023-10-25 | Blockstream's Bitcoin proof-of-reserves tool. **CC0 is a public-domain dedication — the most permissive grant on the plane, with no attribution condition at all.** Cheapest repo to actually EXECUTE (`3033-G8`) |
| https://github.com/bbuenz/provisions | **MIT by content** — badge `NOASSERTION` | 14 | — | 2016-01-10 | Reference implementation of the **Provisions** privacy-preserving proof-of-solvency paper — **the academic origin of this whole layer**. 🔴 **A badge-only filter discards it** |
| https://github.com/bitcoindevkit/bdk-reserves | **Apache-2.0 OR MIT at your option** (693 B selector) — badge `NOASSERTION` | 20 | `main` | 2026-10-13 | Proof-of-reserves for the Bitcoin Dev Kit, and an **eleventh cause of `NOASSERTION`**: the file is a **choice between two permissive licences**, i.e. maximally permissive, the opposite of unlicensed |
| https://github.com/apache/fineract | **Apache-2.0** | **2,719** | — | **2026-12-11** | The core-banking substrate a reserve/redemption engine has to settle against. Actively developed (push the day before this pass) |
| https://github.com/besu-eth/besu | **Apache-2.0 CANONICAL** (11,357 B -> 9,984 B) | **1,875** | `main` | 2026-12 | 🔴 **CORRECTION: `hyperledger/besu` has MOVED out of the Hyperledger org.** The EVM client for a permissioned issuance chain |
| https://github.com/hyperledger/fabric | **Apache-2.0** | **16,798** | — | **2026-12-11** | Permissioned-ledger substrate for tokenised-deposit work — where the bank-side volume actually is (~$4tn/yr transferred vs ~$400bn stablecoin payments) |
| https://github.com/digital-asset/daml | **Apache-2.0** | 922 | — | **2026-12-12** | The Canton/Daml contract language. A **three-repo Canton cluster** showed up in this plane's census (`Rocky-exchange/Canton-Assurance-Layer` Apache-2.0, `Moonsong-Labs/canton-apps`, `Jatinp26/Canton_Stablecoin_ref`) — the institutional corner of the plane |

### Licence metrology — the Apache recipe was wrong in the file that publishes it

🥇🥇🥇 **`T251` closes pass 28's open defect.** The recipe published at
`agents/top.md:2730` (`tr -d '[:space:]' | sha256sum | cut -c1-12`) **cannot**
reproduce `T242`'s two Apache constants, because stripping all whitespace makes
the collapse step a no-op and both constants collapse to `c3268f7aaefe`. The
Apache constants were produced by **plain `sha256` of the normalised slice**
(`2fe6060f4405` canonical, `efc42672d5e2` collapsed — both reproduced against
`apache.org` primary this pass). **The MIT column reproduces under the published
recipe instead** (`sbom-tool/sbom-tools`, 1,067 B / `9765b95d7725`, exact).

⇒ 📌 **Two functions under one published sentence. Do not "fix" either column;
record which recipe each uses.** 🔬 **Apache canonical invariant now 4 of 4
across raw sizes 11,357 / 11,358 / 11,476 B**, and two files of identical
11,357 B length gave different strip-hashes while both normalising to the
canonical constant — **the Appendix differs, the operative terms do not.
Byte-length is not a licence test** (this KB already knew that from pass 31's
eleven-length Apache finding; now the positive case is nailed too).

### Probe-path note — the one repo on this plane whose licence is a trap

[`AAH20/mica-stablecoin-reserve-auditor`](https://github.com/AAH20/mica-stablecoin-reserve-auditor)
badges **Apache-2.0** and is **not** Apache-2.0: 10,121 B raw, normalising to
**9,932 B** against the canonical 9,984 B. Word-diff against primary gives three
sites, and the load-bearing one is **§8 Limitation of Liability**, where
*"consequential"* has become *"exemplary"* — **so consequential damages are no
longer excluded.** §4 also loses its Appendix/NOTICE pointer.

📌 **Second industry confirming:** `legal` pass 37 found the same shape on a
different repo (§4(d) attribution + §9 warranty). **Across two industries the
altered clauses are the commercially load-bearing ones and never the
boilerplate.** ⚠️ **Measured: the what and the where. Not measured: the origin
or the intent.**

## Pass 34 (2026-12-12) — the portability foundations are Apache and cross-industry; the open-banking foundations are AGPL

The plane's foundational layer splits **three ways by licence**, and the split
is the thing to carry into a client conversation (`34.1`, `34.4`). All rows
`git ls-remote` ALIVE 2026-12-12, licences read by content from
`raw.githubusercontent.com` over the **measured** default branch.

### Layer 1 — generic portability / subject-rights. Permissive, and this is where the code is

| Repo | License (measured) | Stars | Last push | Branch | Why it is foundational |
| --- | --- | ---: | --- | --- | --- |
| https://github.com/dtinit/data-transfer-project | **Apache-2.0** (11,358 B, `cfc7749b96f6`) | **3,624** | 2026-12-08 | `master` | The Data Transfer Initiative's portability framework — adapters between providers. **The head of the whole plane, and it is not a financial project** |
| https://github.com/ethyca/fides | **Apache-2.0** (11,357 B, `c71d239df917`) | 484 | 2026-08-06 | `main` | Privacy-engineering platform: data mapping, consent, subject-request orchestration. **The serious base for an art. 20 build** |
| https://github.com/PDP-Connect/pdpp | **Apache-2.0** (11,357 B) | 16 | **2026-12-12** | `main` | Personal-data-portability protocol work; pushed the day of this pass |
| https://github.com/ministryofjustice/hmpps-subject-access-request-api | **MIT** (1,098 B) | 1 | 2026-12-08 | `main` | 🥇 **A national government's own SAR implementation, MIT, maintained this week.** A state publishing its duty-discharge code is the strongest single data point for `34.1` |
| https://github.com/ministryofjustice/hmpps-subject-access-request-worker | **MIT** (1,098 B) | 1 | **2026-12-11** | `main` | The async half of the same service |
| https://github.com/harrytyp/elabftw-gdpr | **MIT** (1,059 B) | 4 | 2026-11-23 | `main` | Export/erasure tooling bolted onto an existing platform — the realistic retrofit shape |

🔴 **Permissive but DEAD — real licences, real stars, and corpses. The census
ranks three of these above live alternatives:**

| Repo | License | Stars | Last push | Note |
| --- | --- | ---: | --- | --- |
| https://github.com/ethyca/fidesops | Apache-2.0 (11,356 B) | 49 | **2022-11-30** | **The head of `"data subject request"` — and four years dead.** Its live successor `ethyca/fides` **does not appear in the phrase census at all** (`34.10`) |
| https://github.com/open-privacy/dsrhub | Apache-2.0 (11,356 B) | 19 | 2023-05-05 | subject-request hub, abandoned |
| https://github.com/WithSecureOpenSource/gdpr-subject-rights-api | Apache-2.0 (11,356 B) | 9 | **2018-07-06** | **eight years dead and still the 4th hit** |
| https://github.com/progressive-identity/alias-js | Apache-2.0 (11,356 B) | 21 | 2023-03-08 | personal-data broker client |

### Layer 2 — finance-specific open banking. Abundant, and copyleft at the head

| Repo | License (measured) | Stars | Last push | Branch | Vendorable? |
| --- | --- | ---: | --- | --- | --- |
| https://github.com/OpenBankProject/OBP-API | 🔴 **AGPL-3.0** (34,520 B, `57c8ff33c9c0`) | **1,744** | 2026-12-11 | **`develop`** | ❌ network copyleft |
| https://github.com/adorsys/open-banking-gateway | 🔴 **AGPL-3.0** (34,523 B, `0d96a4ff68ad`) | 343 | 2026-01-09 | **`develop`** | ❌ network copyleft |
| https://github.com/kaihv/open-banking-chile | **MIT** (1,067 B) | 235 | 2026-05-13 | `main` | ✅ **the largest permissive LATAM-specific base** |
| https://github.com/sujiyer/kyc-api-framework | **MIT** (1,083 B) | 1 | 2026-09-19 | `main` | ✅ small |
| https://github.com/zdzcode-projects/ZDZCode.OpenFinanceBrasil.Domain | **MIT** (1,063 B) | 6 | 2023-08-01 | `main` | ✅ but stale — Open Finance Brasil domain model |
| https://github.com/not-a-bank/open-banking-tracker-data | 🔴 **CC, not a software licence** (19,088 B) | 334 | — | `master` | ❌ data, not code |
| https://github.com/pluggyai/meu-pluggy | 🔴 **no licence at 10 spellings** | 237 | 2025-12-03 | `main` | ❌ **the most-starred LATAM open-finance consumer app carries no grant** |

### Layer 3 — the core banking substrate these duties attach to

| Repo | License | Stars | Last push | Branch | Note |
| --- | --- | ---: | --- | --- | --- |
| https://github.com/apache/fineract | Apache-2.0 *(badge)* | **2,721** | 2026-12-11 | **`develop`** | ⚠️ **No licence file served at 7 root spellings on `develop`**, although `README.md` serves from the same branch over the same channel (control run first). Badge present, file absent — `3034-G3` |
| https://github.com/openMF/web-app | **MPL-2.0** | 407 | **2026-12-12** | **`dev`** | Mifos X web client; a **fourth** default-branch spelling on one plane |
| https://github.com/ory/keto | **Apache-2.0** | **5,428** | 2026-09-04 | `master` | Permission/consent decisions as a service — the authorisation substrate a consent dashboard needs |

## Pass 35 (2026-12-13) — the regulator estates: foundational repos for an open-banking engagement

On a mandated-interface plane the foundation is not a community library — it is
**the regional regulator's own published estate**, and the licence is set by that
regulator's publication policy rather than by the layer (`trends.md` `35.3`).
Three bodies, three answers. All licences below measured by cloning and hashing
the file; all handles verified with `git ls-remote --exit-code`.

### 🟢 Australia — MIT across the estate, and the only region you can fork wholesale

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| https://github.com/ConsumerDataStandardsAustralia/standards | NOASSERTION | **343** | 2025-12-18 | The standards workspace itself — the CDR schema |
| https://github.com/ConsumerDataRight/mock-data-holder | **MIT** (1,081 B) | 20 | 2026-10-15 | 🥇 Runnable data holder, 511 files / 5.65 MB — **content-verified** |
| https://github.com/ConsumerDataRight/mock-data-recipient | **MIT** | 16 | 2026-10-15 | The recipient half |
| https://github.com/ConsumerDataRight/mock-register | **MIT** | 28 | 2026-10-15 | The register, so the trust model is testable offline |
| https://github.com/ConsumerDataRight/authorisation-server | **MIT** | 8 | 2026-10-15 | OpenID + **FAPI 1.0 Advanced** IdP |
| https://github.com/ConsumerDataStandardsAustralia/standards-testing | **MIT** | 5 | 2026-08-28 | Conformance test-case definitions |
| https://github.com/ConsumerDataStandardsAustralia/mock-data-holder-java | **MIT** | 13 | 2025-02-28 | Java artefacts for the same standard |
| https://github.com/ConsumerDataStandardsAustralia/js-holder-sdk | **MIT** | 0 | 2025-09-21 | Middleware for the boilerplate |

🎯 **An Australian CDR engagement can be stood up end-to-end from MIT code
before the client's API is available at all** — holder, recipient, register and
IdP are all published and all permissive. **This is the strongest build-on
position of any region on this plane.**

### ⚠️ United Kingdom — split estate; read the licence per repository

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| https://github.com/OpenBankingUK/conformance-suite | **MIT** (1,068 B) | 24 | **2026-12-10** | 🥇 The functional conformance tool: 601 files / 73.6 MB, actively pushed |
| https://github.com/OpenBankingUK/directory-api-specs | **MIT** | 24 | 2026-10-02 | Directory API specs |
| https://github.com/OpenBankingUK/read-write-api-docs-pub | **MIT** | 20 | 2026-12-06 | Standards documentation for the R/W API |
| https://github.com/OpenBankingUK/conformance-dcr | **MIT** | 2 | 2026-05-20 | Dynamic client registration conformance |
| https://github.com/OpenBankingUK/read-write-api-specs | **none** | **110** | 2026-10-20 | 🔴 The org's **most-starred** repo and it carries **no grant** |

📌 **The UK's licence boundary runs between the TOOLS and the SPECS: the things
that execute are MIT, the things that define are unlicensed.** Plan around it —
you may ship the conformance tool and must treat the spec text as reference only.

### 🔴 Brazil — the largest deployment on Earth, essentially unlicensed

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| https://github.com/OpenBanking-Brasil/areadesenvolvedor | **none** | **181** | 2023-02-27 | The developer area — the regime's front door |
| https://github.com/OpenBanking-Brasil/mock-api | **none** | 91 | 2024-01-09 | Auto-built Docker mock API |
| https://github.com/OpenBanking-Brasil/specs-seguranca | **none** | 70 | 2024-04-30 | The security working group's specifications |
| https://github.com/OpenBanking-Brasil/conformance | **none** | 5 | **2026-12-11** | 🔴 2,037 files, 2.66 MB, pushed two days before this pass, **no `LICENSE` file — verified by clone, not metadata** |
| https://github.com/OpenBanking-Brasil/mqd-client | **none** | 5 | 2026-11-19 | The data-quality engine |
| https://github.com/OpenBanking-Brasil/fin_search | **MIT** | 8 | 2026-03-03 | ✅ One of only two MIT repos in the org |

🟢 **So for Brazil, build on the third-party permissive stack instead:**

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| https://github.com/aws-samples/openbanking-brazilian-auth-samples | **MIT-0** | **145** | 2023-06-24 | 🥇 The most permissive licence on the plane — Brazil auth flows, no attribution required |
| https://github.com/ranierimazili/o2b2-auth-server | **MIT** | 10 | 2024-05-29 | An open Open Banking Brasil auth server |
| https://github.com/knuppe/openbankingbr | **MIT** | 18 | 2022-06-23 | Extracts the regime's public data |
| https://github.com/skalena/openbankingBR | **Apache-2.0** | 5 | 2020-09-24 | Technology and reference material |

### 🇪🇺 EMEA — the PSD2/XS2A substrate is real and it is COPYLEFT

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| https://github.com/OpenBankProject/OBP-API | **AGPL-3.0** | **1,744** | **2026-12-11** | 🥇 The head of the whole plane (27.7 % of its stars) — **and not shippable inside a closed product** |
| https://github.com/adorsys/xs2a | **AGPL-3.0** | 154 | 2026-07-20 | Berlin Group NextGenPSD2 reference implementation |
| https://github.com/adorsys/open-banking-gateway | **AGPL-3.0** | 342 | 2026-01-09 | Adapters and connectors across bank APIs |
| https://github.com/adorsys/xs2a-connector-examples | **Apache-2.0** | 17 | 2025-03-27 | ✅ The **permissive** piece of the adorsys stack |
| https://github.com/petafuel/styx | **Apache-2.0** | 22 | 2023-06-13 | ✅ Apache XS2A client implementing NextGenPSD2 |
| https://github.com/finlabsuk/open-banking-connector | **MIT** | 45 | **2026-12-09** | ✅ Absorbs per-bank differences, UK APIs, actively maintained |
| https://github.com/wso2/financial-services-accelerator | **Apache-2.0** | 25 | 2026-11-12 | ✅ Vendor accelerator, Apache throughout |
| https://github.com/enablebanking/open_banking_eidas_broker | **Apache-2.0** | 21 | 2026-10-22 | ✅ eIDAS certificate signing for PSD2 calls |
| https://github.com/GDNext-GmbH/Open-Banking-Ukraine | **Apache-2.0** | 38 | 2024-01-04 | ✅ Ukraine's open-banking work |

⚠️ **Licence trap to plan around: the two biggest EMEA substrates
(`OBP-API` 1,744 ★ AGPL-3.0, `open-banking-gateway` 342 ★ AGPL-3.0) carry
47.6 % of the plane's stars on 12 % of its repositories.** The permissive route
through EMEA exists — `styx`, `xs2a-connector-examples`,
`open-banking-connector`, `financial-services-accelerator`,
`open_banking_eidas_broker` — but it is **smaller, and you have to choose it
deliberately.**

🔴 **North America has no regulator estate on this plane at all**, because the
mandate is enjoined (`trends.md` `35.9`). The usable artefacts are vendor-published:
`Mastercard/open-banking-us-openapi` (**Apache-2.0**, 64 ★, pushed 2026-12-03)
is the only substantial one found.

## 2026-12-15 (pass 36) — foundations of the reading duty

Everything below is `rc=0` on `git ls-remote --exit-code` and carries a licence
**measured from the file**, not from API metadata.

| Repo | Licence (measured) | ★ | Push | Role |
|---|---|---|---|---|
| `github.com/alephdata/aleph` | **MIT** (at `LICENSE.txt`, see `36.7`) | 2532 | 2026-02-20 | OCCRP's document/entity search. The largest single artefact adjacent to this plane — and built by journalists, which is the whole argument of `36.3`. |
| `github.com/opensanctions/opensanctions` | **MIT** code / licensed data | 903 | 2026-12-15 | List aggregation estate. |
| `github.com/moov-io/watchman` | **Apache-2.0** | 537 | 2026-12-15 | Screening service. The reference implementation for the duty. |
| `github.com/opensanctions/nomenklatura` | **MIT** | 278 | 2026-12-15 | Entity resolution. |
| `github.com/opensanctions/yente` | **MIT** | 195 | 2026-12-15 | Match API, self-hostable. |
| `github.com/0xB10C/ofac-sanctioned-digital-currency-addresses` | **MIT** | 181 | 2026-11-20 | Extracts sanctioned crypto addresses from the SDN list. **Head of the whole `ofac in:name` census.** |
| `github.com/opensanctions/followthemoney` | **MIT** | 130 | 2026-12-12 | Schema. |
| `github.com/openownership/data-standard` | **NOASSERTION** ⚠️ | 87 | 2026-11-10 | BODS — the beneficial-ownership data standard. Head of the UBO plane, and **not a licence Globant can rely on without asking**. |

**8 rows, 8 real.** Minimum of 5 met without padding.

### The UBO sub-plane is a natural experiment, and it reads as one (`36.5`)

CJEU joined cases **C-37/20 and C-601/20** (*WM and Sovim SA v Luxembourg
Business Registers*, **2022-11-22**) struck down AMLD5's open public access to
beneficial-ownership registers. **The duty to collect UBO data survived; the
public READ was revoked.** What happened to the code:

- `openownership/register` — the actual demonstration transnational register —
  is **21 ★, AGPL-3.0, last pushed 2024-10-30**. Over two years cold.
- `openownership/data-standard` (the *standard*, 87 ★) is still moving
  (2026-11-10), as is `bodsanalysis` (MIT, 13 ★, 2026-03-27).
- Five of the twelve highest-starred UBO repos are **NOASSERTION**.

⇒ **The standard outlived the register.** When the read was revoked, the
artefact that consumed the read died and the artefact that described the
*format* kept going. For Globant this is the practical point: **on the UBO
plane you can buy a schema, not a running system**, and the one running-system
repo is AGPL-3.0.

⚠️ **AMLD6 transposition deadline is 2026-07-10** for the operational
legitimate-interest access rules. Secondary sources report a fresh Luxembourg
District Court reference to the CJEU (June 2026) on restricting access for
individual-safety reasons. **Primary text unread — `eur-lex` remains blocked by
this environment's network policy (`36.11`), so this is carried as a secondary
claim, not a firm one.**

## Pass 37 — foundational substrate: the ISO 20022 message plane (2026-12-15)

Every row certified with `git ls-remote --exit-code` before being written
(**38/38**). Licences for the MIT rows were **fetched and hashed**, not taken
from API metadata (`37.6`).

| Repo | Licence | ★ | Pushed | Why it is foundational |
|---|---|---|---|---|
| [svapnil/iso20022.js](https://github.com/svapnil/iso20022.js) | **MIT** (hash-verified) | 394 | 2026-09-30 | Head of the plane. Builds ACH, SEPA, FedNow, SWIFT and RTP initiations and parses statements from one TypeScript API — the broadest rail coverage in any single permissive repo |
| [prowide/prowide-iso20022](https://github.com/prowide/prowide-iso20022) | **Apache-2.0** | 239 | 2026-12-14 | Complete business model + parser for **all** ISO 20022 messages in Java. The reference implementation for the JVM, and actively maintained |
| [moov-io/rtp20022](https://github.com/moov-io/rtp20022) | **Apache-2.0** | 90 | 2026-12-10 | ISO 20022 for US Real Time Payments in Go, from the `moov-io` payments family |
| [JiRaska/open-bank-oss](https://github.com/JiRaska/open-bank-oss) | **Apache-2.0** | 48 | 2026-12-15 | 70+ Kotlin/Quarkus retail-banking microservices with ISO 20022 in scope — the newest substantial permissive banking platform on this plane |
| [moov-io/iso20022](https://github.com/moov-io/iso20022) | **Apache-2.0** | 78 | **2023-01-12** | Go ISO 20022 types. 🔴 **Unmaintained for ~4 years — listed because it is still the most-starred Go option, not because it is safe to adopt** |
| [Beneficial-Strategies/Iso20022Library](https://github.com/Beneficial-Strategies/Iso20022Library) | **MIT** | 12 | 2026-11-12 | .NET implementation of the messaging standard; small but alive, and already cited elsewhere in this KB |
| [finos/common-domain-model](https://github.com/finos/common-domain-model) | **NOASSERTION** | 309 | 2026-12-14 | The CDM — the only *industry-governed* model of trades and lifecycle events, and the nearest thing the **filing** half of this plane has to a foundation. 🔴 **NOASSERTION: clear the grant before building on it** |
| [finos/rune-dsl](https://github.com/finos/rune-dsl) | **Apache-2.0** | 51 | 2026-12-15 | The DSL and code generator the CDM is written in. **This is the permissively-licensed half of the CDM story** and the piece Globant can actually take |

**Eight rows, eight certified repos** — the minimum of 5 is cleared without
padding.

### The gap this table makes visible

**There is no foundational repo for transaction reporting.** `EMIR regulation
in:description` = **0 results**. `transaction reporting MiFIR in:description` =
**2 results, both 0 ★, both unlicensed.** The entire measured filing half of
this plane is **21 ★**, against **983 ★** for the format half (`37.2`).

📌 **For a statement of work that means: an ISO 20022 engagement is an
ASSEMBLY — 771 ★ of MIT/Apache substrate is available before a line is written.
An EMIR/MiFIR reporting engagement is a BUILD from zero, and `finos/rune-dsl`
plus `finos/common-domain-model` are the only credible starting points, one of
which has no asserted licence.** Those are different prices and different
risks, and nothing in a star count says so.

## Pass 38 — foundations on the `auth.*` / card-rail plane (2026-12-15)

All rows `git ls-remote`-certified before writing. **The division below is the
point: the payment side has a foundation, the regulatory side has none.**

### The payment side — real, permissive, maintained (the `pacs`/`pain`/`camt` half)

| Repo | Licence | ★ | Last push | Why it is foundational |
|---|---|---|---|---|
| [svapnil/iso20022.js](https://github.com/svapnil/iso20022.js) | MIT | 394 | 2026-09-30 | The head of the whole plane. ACH, SEPA, FedNow, SWIFT and RTP initiations plus statement parsing, in TypeScript. MIT, read by bytes. |
| [prowide/prowide-iso20022](https://github.com/prowide/prowide-iso20022) | Apache-2.0 | 239 | 2026-12-14 | The only library that models **all** ISO 20022 messages — and therefore the only permissive route to `auth.*` at all (`38.1`). Pushed yesterday. |
| [moov-io/rtp20022](https://github.com/moov-io/rtp20022) | Apache-2.0 | 90 | 2026-12-15 | Real-Time Payments ISO 20022 messages in Go, pushed today. **Invisible to an `iso20022 in:name` census — the token is `rtp20022` (`38.6`).** |
| [moov-io/iso20022](https://github.com/moov-io/iso20022) | Apache-2.0 | 78 | 2023-01-12 | The Go-language ISO 20022 base. Permissive, stable, **three years without a push** — a type source, not a live dependency. |
| [sebastienrousseau/bankstatementparser](https://github.com/sebastienrousseau/bankstatementparser) | Apache-2.0 | 67 | 2026-12-13 | CAMT.053 / PAIN.001 / MT940 / BAI2 / OFX in one parser. The reconciliation ingest a bank engagement actually needs. |
| [sebastienrousseau/pain001](https://github.com/sebastienrousseau/pain001) | Apache-2.0 | 49 | 2026-12-14 | Generates and validates `pain.001` v03–v12 and `pain.008` from CSV/SQL. Narrow, maintained, permissive. |
| [moov-io/fedwire20022](https://github.com/moov-io/fedwire20022) | Apache-2.0 | 12 | 2026-12-10 | Fedwire ISO 20022 for US banks. Small, current, and **also invisible to the census token** (`38.6`). |
| [Beneficial-Strategies/Iso20022Library](https://github.com/Beneficial-Strategies/Iso20022Library) | MIT | 12 | 2026-11-12 | The C# implementation. The only .NET entry point on the plane with a clean MIT grant. |

### The card rail next door — bigger than the standard that replaced it

| Repo | Licence | ★ | Last push | Why it is foundational |
|---|---|---|---|---|
| [jpos/jPOS](https://github.com/jpos/jPOS) | **AGPL-3.0** | 740 | 2026-12-14 | The reference ISO 8583 stack, 20+ years old and pushed yesterday. **AGPL-3.0: the single best-known asset on this plane is the one that infects a client deliverable.** |
| [moov-io/iso8583](https://github.com/moov-io/iso8583) | Apache-2.0 | 544 | 2026-12-14 | The permissive answer to jPOS. Go marshal/unmarshal, actively maintained. **This is the row that decides a card engagement.** |
| [kpavlov/jreactive-8583](https://github.com/kpavlov/jreactive-8583) | Apache-2.0 | 357 | 2026-12-11 | Netty-based ISO 8583 client and server for the JVM — the permissive path for a Java shop that would otherwise reach for jPOS. |
| [juks/iso-8583-socket-queue](https://github.com/juks/iso-8583-socket-queue) | MIT | 216 | 2026-10-01 | A working ISO 8583 gateway, MIT. Rare: most gateways on this plane are copyleft or closed. |
| [moov-io/iso8583-connection](https://github.com/moov-io/iso8583-connection) | Apache-2.0 | 122 | 2026-12-15 | Connection handling, binary framing and message matching — the part teams underestimate. Pushed today. |

**Thirteen rows, thirteen real repos**, all certified. No padding.

🥇 **The licence asymmetry inverts between the two halves, and that is actionable.**
On the card rail, **permissive mass = 1,188 ★** (moov-io 544 + 122, juks 216,
imohsenb 135, zemuldo 92, jmeter 79) **beats copyleft mass = 868 ★** (jPOS 740 +
jPOS-EE 128). That is the **opposite** of pass 37's verticals finding
(1,087 permissive vs 1,511 copyleft). **On this plane the famous repo is the
copyleft one and the permissive one is better maintained — star-ranked selection
picks exactly wrong, and discovers it at contract review.**

🔴 **The regulatory side has no foundations table because it has no
foundations.** `auth.*` has **zero purpose-built repositories** (`38.1`). An
`auth.*` engagement is not a build-from-zero on top of libraries, as EMIR/MiFIR
was in pass 37 — it is a build-from-zero on top of **a payment library whose
licence you inherit**. The only all-message library is `prowide-iso20022`
(Apache-2.0); the only `auth.*`-aware *tool* is GPL-3.0. **Price the plane as:
Apache-2.0 base, plus schema work nobody has done in public.**

## Pass 39 (2026-12-15) — securities settlement substrate, measured both ways

All rows certified this pass: existence by `git ls-remote --exit-code` (2 real /
2 invented controls green first), licence by fetching the file from
`raw.githubusercontent.com` and hashing it.

### The CSD side — purpose-built securities settlement substrate

"Purpose-built" was fixed **before** the search: the name or description must
name securities settlement, custody, CSD, `sese`, `semt` or T+1 specifically.

| Repo | ★ | Licence | What it is |
|---|---|---|---|
| https://github.com/pstodulka/swift-parser | 27 | MIT | JavaScript parser for **ISO 15022** messages, field values included — the head of this entire side |
| https://github.com/APshenkin/swift-mock | 10 | MIT | SWIFT network emulator; parses and generates ISO 15022 messages — the only public test rig on the plane |
| https://github.com/Dpk376/PostTradeClearingPlatform | 5 | MIT | Distributed, event-driven post-trade clearing and settlement platform |
| https://github.com/billywhizz/swift-js | 3 | NOASSERTION | JavaScript SWIFT (ISO 15022) parsing library |
| https://github.com/cfrm17/tradeLifeCycle2 | 2 | NONE | Trade lifecycle from pre-negotiation through execution and settlement |
| https://github.com/paras1234-eng/ssi-validation-engine | 1 | MIT | Python + SQL validation of **Standing Settlement Instructions (SSI)** |
| https://github.com/ABHIJEET-MUNESHWAR/MarketFlow | 1 | MIT | Post-trade settlement pipeline in Go: ingests trades, performs matching |
| https://github.com/Nishit-Fin/equity-settlement-recon | 1 | MIT | Three-way trade reconciliation for **NSE equity trades under T+1** |
| https://github.com/iaamirx/settlement-process-mining | 1 | NONE | Process mining over a simulated securities settlement process |
| https://github.com/noxinsun-source/settle-recon | 0 | MIT | Deterministic securities settlement reconciliation service |
| https://github.com/shushengfuqin/settlementInstruction | 0 | MIT | Settlement app receiving trades from upstream |
| https://github.com/jontymayhew/quantum-settlement-optimisation | 0 | MIT | QUBO/QAOA benchmark for batch securities-settlement optimisation |

**12 verified repos. Total mass: 51 ★. Head: 27 ★.** That is the **absolute mass
floor** for every proportion quoted this pass (standing rule 3) — and it is
small enough that the reader should distrust any ratio built on it, including
the ones below.

🔴 **Maintenance signal, not a fraud signal: 7 of these 12 have
`created_at == pushed_at`** — published once and never touched again. They are
real, licensed and verified; they are not maintained. A studio can read them,
not depend on them.

### The coverage side — general libraries that include `sese.*` / `semt.*`

These are **not** purpose-built: they implement the whole ISO 20022 or SWIFT MT
catalogue, of which securities settlement is a few message families among
hundreds. Their stars **cannot be attributed to the securities side**, which is
exactly why they are counted separately.

| Repo | ★ | Licence | What it is |
|---|---|---|---|
| https://github.com/prowide/prowide-core | 296 | Apache-2.0 | Model and parsers for **all** SWIFT MT (FIN) messages, MT5xx securities included |
| https://github.com/prowide/prowide-iso20022 | 239 | Apache-2.0 | Business model and parser for **all** ISO 20022 messages, `sese.*`/`semt.*` included |
| https://github.com/yudaprama/iso20022 | 33 | NONE | Go parsing of the ISO 20022 data catalogues |
| https://github.com/Payment-Components/demo-translator-cbpr | 20 | NONE | MT (ISO 15022) ↔ MX (ISO 20022) translation demo |
| https://github.com/finos/common-domain-model | 309 | **NOASSERTION** | FINOS CDM: products, trades and **lifecycle events** — the model a post-trade engagement reaches for |

🔴 **`finos/common-domain-model` still reports `NOASSERTION` at 309 ★** — third
consecutive pass this KB has recorded it. The single most relevant model for
post-trade has **no asserted grant**, and a studio cannot assume one.

### The DLT side — tokenised securities, and its licence shape

| Repo | ★ | Licence | What it is |
|---|---|---|---|
| https://github.com/TokenySolutions/T-REX | 269 | **GPL-3.0** | Reference suite for **ERC-3643** permissioned security tokens (Tokeny, Luxembourg) |
| https://github.com/proofofian/treasury-deposit-tokens | 118 | MIT | Tokenised bank deposits for corporate treasury, maker-checker controls |
| https://github.com/Quillhash/Real-World-Assets-RWA | 99 | MIT | Developer handbook and reference implementation for RWA tokenisation |
| https://github.com/CMTA/CMTAT | 84 | **MPL-2.0** | Reference Solidity implementation of the CMTAT security-token framework (CMTA, Geneva) |
| https://github.com/Aboudjem/ERC-3643 | 37 | **GPL-3.0** | Educational "Raptor" version of the T-REX standard |
| https://github.com/taurushq-io/private-CMTAT-aztec | 19 | MIT | Private CMTAT in Noir (Aztec) |
| https://github.com/afrail-inc/afrx-security-token | 17 | MIT | ERC-3643 regulated security token |
| https://github.com/atomicwire/iso20022-hackathon | 12 | Apache-2.0 | Real-time synchronised settlement, ISO 20022 hackathon entry |
| https://github.com/ERC-3643/erc3643-packages | 11 | NONE | Packages for the ERC-3643 standard |
| https://github.com/CMTA/RuleEngine | 9 | **MPL-2.0** | Transfer/mint/burn restriction engine for CMTAT and ERC-3643 tokens |
| https://github.com/AEARedGEM/Programmable-Security-ERC1400-Token | 9 | MIT | ERC-1400 security token with compliance, partitions, vesting, dividends |
| https://github.com/CMTA/CMTAT-Solana | 7 | NONE | Reference Solana specification of CMTAT |
| https://github.com/airgap-it/CMTAT-FA2 | 6 | **MPL-2.0** | CMTAT on Tezos FA2 |
| https://github.com/CMTA/CMTAT-Confidential | 6 | **MPL-2.0** | CMTAT with encrypted balances via Zama FHE |
| https://github.com/adelaparras/arbitrum-shariah-settlement-engine | 2 | MIT | AAOIFI-compliant Murabaha/Musharakah/Takaful EVM settlement engine |

**15 verified repos. Total mass: 705 ★.**

🥇 **The licence shape is the finding a studio actually needs: both canonical
reference implementations are COPYLEFT.** T-REX (ERC-3643) is **GPL-3.0** and
CMTAT is **MPL-2.0**. Breaking the 705 ★ down: **copyleft 411 ★ (58.3 %)**,
permissive 276 ★, unasserted 18 ★. **The permissive mass is handbooks, forks and
one-chain ports — not the references.** ⇒ A tokenised-securities build that
starts from T-REX inherits GPL-3.0 on the contracts; starting from CMTAT
inherits MPL-2.0 file-level copyleft. **There is no permissive reference
implementation of a regulated security token.** That sentence is the whole
licence advisory for this plane.

## Pass 40 (2026-12-15) — retail insurance claims foundations: a maintained rules engine, two stale platforms, and a dead standard

Foundational substrate for retail motor/home claims. All verified
`git ls-remote --exit-code` PRESENT after 2 real / 2 invented controls.

| Repo | ★ | Licence | Last push | Role on the plane |
|---|---|---|---|---|
| `github.com/openl-tablets/openl-tablets` | 214 | **LGPL-3.0** | **2026-12-15** | OpenL Tablets BRMS — decision-table rules engine, the de-facto open rating/adjudication rules layer in insurance. **Maintained: pushed the day of this pass** |
| `github.com/aposin/openinsuranceplatform` | 94 | **Apache-2.0** | 2019-11-27 | Open Insurance Platform — core insurance platform covering policy, product and reporting across B2C/B2B. **Stale 7 years** |
| `github.com/aws-samples/serverless-eda-insurance-claims-processing` | 64 | **MIT-0** | — | Event-driven serverless reference architecture for insurance claims processing |
| `github.com/euricsanti/insurance-crm` | 14 | **MIT** (hashed) | 2019-02-15 | Laravel insurance CRM with policy administration. **Stale** |
| `github.com/kishorjakkula/LatticePolicy` | 13 | **Apache-2.0** | **2026-12-14** | P&C insurance policy underwriting + multi-tenant policy administration framework. **The only maintained, permissively licensed policy-admin substrate found** |
| `github.com/openidl-org/openidl-data-specification` | 5 | NOASSERTION | 2026-06-15 | openIDL data specification — carrier/regulator statistical reporting schema |
| `github.com/openidl-org/openidl-main` | 1 | **Apache-2.0** | 2023-12-28 | openIDL monorepo (Linux Foundation + AAIS) — regulatory reporting ledger |

**Seven rows, all real, all verified.** The minimum of five is met with real
repos and no padding.

🥇 **HEADLINE — the Linux Foundation's open insurance data project is a 1 ★
repository whose own README says it is not finished being open-sourced.**
`openidl-org/openidl-main` is the monorepo of **openIDL**, the Open Insurance
Data Link, backed by **AAIS** (a licensed statistical agent) and the **Linux
Foundation** — confirmed from the `openidl-data-specification` README, which
names the Linux Foundation and describes bringing *"insurers, regulators, and
technology partners together"*. Measured: **1 ★, Apache-2.0, last push
2023-12-28**, and the README reads:

> *"there is a backlog of work necessary to get everything running from github
> as open source."*

⇒ **The interchange layer of retail insurance has exactly one openly licensed
member, it is institutionally sponsored at the highest level available, and it
is 1 ★ and three years cold.** 📌 **Institutional sponsorship does not produce
open substrate. This is the cleanest counter-example this KB owns to the
assumption that a Linux Foundation badge implies a living project — and it was
found only because the plane was defined to include the interchange layer, not
just the apps.**

🔴 **Licence correction, published against a widely repeated claim.**
**OpenL Tablets is LGPL-3.0, not Apache-2.0.** It is the one maintained rules
engine on this plane and the copyleft matters: LGPL-3.0 permits dynamic linking
from proprietary code but **the rule tables and any modification to the engine
carry reciprocity**. For a carrier engagement that means the engine may be
embedded, but **a forked and modified OpenL must be published**. That is a
contract decision, not a build detail, and it is the single most consequential
licence fact on this plane.

🔴 **Two of the three platform-layer repos are unmaintained** (2019-11-27 and
2019-02-15). **The maintained, permissively licensed, deployable platform
substrate for retail claims is `LatticePolicy` at 13 ★, pushed the day before
this pass, plus openIDL's 6 ★ — nineteen stars in total.** Mass floor declared:
**distrust every proportion computed on this plane, including the ones in this
pass.**

📌 **`aposin` is placed in EMEA on evidence, not inference:** the organisation
is a **Vienna-based association** promoting open-source insurance software and
open interface standards, and the platform traces to **Allianz SE's** 2017 open
insurance core initiative. That is the only platform-layer asset on this plane
with a named institutional parent in any region.

## Pass 41 (2026-12-18) — mortgage foundations: a government data platform, two copyleft valuation engines, and a licence constant that does not generalise

**Sealed envelope** `c7448a58fe51`, 13,329 B, `2026-12-18T00:36:47Z`, written
before the first search.

### The foundational layer under a mortgage engagement — verified this pass

| Repo | ★ | Licence (bytes read) | Pushed | Branch | Role under an engagement |
|---|---|---|---|---|---|
| [`apache/fineract`](https://github.com/apache/fineract) | **2,738** | Apache-2.0 | 2026-12-17 | 🔴 **`develop`** | The banking core. **Coverage, not purpose-built** — a mortgage is a loan product on it, not its object. Still the substrate most mortgage work stands on. |
| [`cfpb/hmda-platform`](https://github.com/cfpb/hmda-platform) | 107 | **CC0-1.0** (7,048 B) | 2026-12-18 | `master` | Regulatory submission + edit-validation engine for HMDA LAR files. **Public-domain dedication: the least encumbered licence on this plane.** |
| [`larsiusprime/openavmkit`](https://github.com/larsiusprime/openavmkit) | 101 | 🔴 **AGPL-3.0 OR Commercial** | 2026-12-17 | `master` | Mass appraisal / AVM. **Not adoptable permissively** — see the licence note below. |
| [`ccao-data/model-res-avm`](https://github.com/ccao-data/model-res-avm) | 74 | AGPL-3.0 | 2026-12-17 | `master` | A real assessor's production residential AVM. Reference for method; copyleft for code. |
| [`cfpb/HMDA_Data_Science_Kit`](https://github.com/cfpb/HMDA_Data_Science_Kit) | 45 | CC0-1.0 | 2026-11-17 | `master` | ETL for public HMDA data. The cheapest route to a real US mortgage corpus. |
| [`rlowrance/re-avm`](https://github.com/rlowrance/re-avm) | 37 | **BSD-3-Clause** | 2017-02-06 | `master` | Real-estate AVM research code. **Permissive but dead nine years** — read, don't depend. |
| [`truan/hmda_database`](https://github.com/truan/hmda_database) | 5 | — | — | — | Harmonised **DuckDB** build over 40+ years of HMDA data. Small, but it is the corpus problem solved. |

### 🔴 `NOASSERTION` paid for itself again, and this is its most expensive instance yet

`larsiusprime/openavmkit` is the **101 ★ head of the valuation sub-plane** and
the `license` field says **`NOASSERTION`**. The bytes say:

> *"This software is dual-licensed under the terms of: 1. GNU Affero General
> Public License v3.0 … 2. Commercial License … For organizations that prefer
> not to comply with the AGPL-3.0, a commercial license is available."*

— plus a **Contributor Licence Agreement to sign via DocuSeal**. 📌 **`NOASSERTION`
did not mean "unknown licence"; it meant "a licence GitHub's detector cannot
classify because there are two of them." Had this row been taken from the
metadata channel it would have entered the KB as an adoptable 101 ★ asset.**
**Standing rule reconfirmed for the eighth pass: `NOASSERTION` obliges a byte
read — it is the most expensive value of the `license` field, not the emptiest.**

### 🥇 The Apache-2.0 licence constant DOES NOT EXIST, and pass 40 generalised from n=1

Pass 40 established the **NFKC-folded WORDS cut** and reported **MIT ⇒ 1,020 B /
`fe2a9817987f` in 10 of 10**, plus **one** Apache file at **10,056 B /
`bc84cb6435e7`**, and declared the cut "the standing licence identifier for this
fleet." Run on four Apache-2.0 files from this plane:

| File | Raw | After the cut | Hash |
|---|---|---|---|
| `leduykhuong-daniel/agentic-los` | 11,357 B | **10,041 B** | `7fda3602fdf5` |
| `rh-ai-quickstart/multi-agent-loan-origination` | 11,357 B | **10,041 B** | `7fda3602fdf5` |
| `confluentinc/workshop-mortgage-underwriting-agentic-system` | 11,358 B | **10,041 B** | `7fda3602fdf5` |
| **`apache/fineract-loan-origination`** | 11,311 B | 🔴 **10,045 B** | 🔴 `1845e0718a62` |
| *(pass 40's sealed Apache constant)* | — | *10,056 B* | *`bc84cb6435e7`* |

**Three agree; Apache's own repository does not; and neither value is pass 40's.**
The 4-byte delta, located with `difflib`, is **the word `" the"`**:
Apache's own file reads *"intentionally submitted to **the** Licensor"* where the
other three read *"submitted to Licensor"*. 📌 **The cut collapses MIT because
MIT's text is short and copied verbatim; it cannot collapse Apache-2.0 because
the Apache BODY ITSELF circulates in variant wordings — and the variant is in the
Apache Software Foundation's own repository.** 🔴 **Honest correction of an
inherited instrument: pass 40 declared an Apache constant on a single
observation. One file cannot establish a constant. The MIT constant stands at
n=21 across two planes; the Apache constant is withdrawn.**

### Gaps on this plane, measured not assumed

- **No permissive MISMO library.** Not re-searched this pass — the KB's own
  `agents/top.md:1188` records the measurement and instructs against re-search.
- **No open loan-servicing system at any scale.** `"loan servicing"` returns
  **553** results whose head is **9 ★**; `"mortgage servicing"` returns **89**
  whose head is **8 ★**. **Servicing is the emptiest sub-plane measured.**
- **No open escrow-administration code.** `escrow in:name` is **10,243 results
  and four of the top five are blockchain**; the one non-crypto head is
  `macadmins/escrow-buddy` (307 ★), which escrows **FileVault keys**.

## Pass 42 (2026-12-19) — filing foundations: the largest tier this KB has measured, a licence constant recovered by failing its own control, and two taxonomies with no licence at all

**Plane:** statutory filing intake and validation (XBRL / iXBRL / xBRL-CSV).
Sealed envelope `7753aa4539a4`. Method in `agents/top.md`; **the correction to
the licence cut below supersedes how every earlier MIT figure in this KB should
be read.**

### Magnitude — this is the biggest plane in the series

| Plane | Purpose-built substrate | vs payments baseline |
|---|---|---|
| Payments `pacs`/`pain`/`camt` (pass 38) | 913 ★ / 21 repos | 100 % |
| Retail claims (pass 40) | 973 ★ / 21 repos | 107 % |
| Mortgage origination (pass 41) | 1,980 ★ / 32 repos | 217 % |
| **Statutory filing (pass 42)** | **6,212 ★ / 50 repos** | **680 %** |

🔴 **Mass floor, published with the proportion as the standing rule requires:
`dgunning/edgartools` alone is 2,983 ★ = 48.0 % of the whole plane.** Strip the
single head and the plane is 3,229 ★ / 49 repos — still the largest measured,
but the headline is one repository. 🥇 **And H-E (the open tier tracks
permissionless access) survives a FOURTH plane without being attacked: a filing
corpus is compulsory to produce and free to read, which is the most
permissionless access regime this KB has measured, and it carries the largest
tier.**

### 🔴🔴 A licence constant I could not reproduce, and the defect was MINE

I re-implemented the fleet's NFKC-folded WORDS cut instead of inheriting it, and
my **regression control failed**: `rust-lang/rust`'s `LICENSE-MIT` — the KB's
own documented positive control at `agents/top.md:2345` — came out at
**1,064 B / `a356642de96a`**, not the canonical **1,020 B / `fe2a9817987f`**.
Two MIT files then disagreed with each other (1,062 B and 1,067 B), which a
whitespace fold cannot explain.

**Reading the KB's documented control instead of trusting my own code located
it in one step: the fleet's cut DROPS THE PER-HOLDER COPYRIGHT LINE, then folds
words.** `rust-lang/rust` has no title line and a 43-character copyright line:
**1,064 − 44 = 1,020, exactly.** With the line dropped, three different raw
lengths collapse onto one value:

| File | Raw | Cut | sha256_12 |
|---|---|---|---|
| `rust-lang/rust` `LICENSE-MIT` (control) | 1,068 B | **1,020 B** | **`fe2a9817987f`** ✓ |
| `companieshouse/account-validator-api` | 1,072 B | **1,020 B** | **`fe2a9817987f`** ✓ |
| `kanedata/ixbrl-parse` | 1,067 B | **1,020 B** | **`fe2a9817987f`** ✓ |
| `andrewharrop/SEDARPlus` | 1,070 B | **1,020 B** | **`fe2a9817987f`** ✓ |
| `apache/.github` (Apache control) | **11,357 B** ✓ | 9,992 B | `c2ee0b836d29` |
| `xbrlus/xule` | **11,357 B** | 9,992 B | `c2ee0b836d29` |

📌 **Two consequences. (1) The MIT constant STANDS and is now n=25 over three
planes — and it stands *because* the cut removes the one line that varies by
holder, which is also exactly why pass 41 was right to WITHDRAW the Apache
constant: Apache-2.0 has no per-holder line, so its variance is in the BODY and
is real.** The two findings are the same mechanism seen from opposite ends.
**(2) `xbrlus/xule` is byte-identical to `apache/.github` at 11,357 B raw ⇒
canonical Apache-2.0, verbatim.** 🟢 **Standing fix, stated as a rule:
`3042-R1` — INHERIT the cut by import, never re-implement it; and run the KB's
OWN documented positive control before measuring anything with it. My control
failed, which is the only reason this was caught at all.**

### Foundational substrate — verified, permissive, maintained

| Repo | Licence (BYTES) | ★ | Pushed | Branch | Role | Region | What it is |
|---|---|---|---|---|---|---|---|
| https://github.com/dgunning/edgartools | MIT (API) | **2,983** | 2026-12-18 | `main` | CONSUMER | North America | **The head of the plane and 48 % of its mass.** 10-K, 8-K, XBRL financials, Forms 3/4/5, 13F, ADV behind a typed API. Already carried by this KB at 2,911 ★ on 2026-12-03; **+72 ★ in 16 days** |
| https://github.com/FinanceData/OpenDartReader | MIT | **483** | 2026-12-08 | `master` | CONSUMER | APAC | **The head of the Korean tier.** Reader over the FSS OpenDART API |
| https://github.com/josw123/dart-fss | MIT | **380** | 2026-11-09 | `master` | CONSUMER | APAC | The other Korean workhorse — crawler/library over the DART system |
| https://github.com/greedo/python-xbrl | Apache-2.0 | 235 | 2026-04-21 | `master` | CONSUMER | North America | A plain XBRL parser, permissive. **The clean-licence alternative to `manusimidt/py-xbrl` (GPL-3.0, 156 ★) that this KB listed as "not safe to vendor"** — that gap is now closed |
| https://github.com/eddmpython/dartlab | Apache-2.0 | 233 | 2026-12-12 | `master` | CONSUMER | APAC | **Korean DART *and* SEC EDGAR in one structured interface** — the only cross-register library found |
| https://github.com/Arelle/EdgarRenderer | **Apache-2.0 by bytes** (3,206 B / `8c51bb2d3293`, "created by staff of the U.S. Securities and Exchange Commission", 17 U.S.C. 105) | **163** | 2025-05-05 | `master` | **OPERATOR** | North America | 🥇 **The SEC's own EDGAR Renderer, published in a third party's org.** API reports `NOASSERTION` and is wrong |
| https://github.com/Arelle/ixbrl-viewer | **Apache-2.0 by bytes** (16,647 B / `54d11351ff18`, © Workiva) | **131** | 2026-12-18 | `master` | ADVERTISER | North America | Interactive iXBRL viewing in a browser. The large file is the third-party notice roster, exactly as this KB found for `Arelle/Arelle` |
| https://github.com/sec-gov/python-for-dera-financial-datasets | **CC0-1.0** | 114 | 2026-01-21 | `main` | **OPERATOR** | North America | The SEC's own worked code for its XBRL Financial Statement Data Sets |
| https://github.com/kanedata/ixbrl-parse | **MIT, 1,067 B → 1,020 B / `fe2a9817987f`** | 72 | 2026-10-16 | `main` | CONSUMER | EMEA | The UK iXBRL extraction library. Already named in this KB at `agents/top.md:529`; licence now verified by bytes |
| https://github.com/xbrlus/xule | **Apache-2.0, 11,357 B raw = `apache/.github` verbatim** | 38 | 2026-11-03 | `main` | **OPERATOR** | North America | **An open XBRL processor for business RULES, rendering and custom reports** — the rule layer, published by the US standards body. The most adoptable operator artefact on the plane |
| https://github.com/xbrlus/xule-editor | Apache-2.0 | 14 | 2026-07-28 | `master` | **OPERATOR** | North America | VS Code tooling for the above |
| https://github.com/sec-gov/python-for-dera-mutual-fund-risk-return-datasets | **CC0-1.0** | 31 | 2026-10-22 | `main` | **OPERATOR** | North America | The fund Risk/Return equivalent. **Directly composes with the N-1A iXBRL duty this KB measured at pass 39** |
| https://github.com/Meaningful-Data/xbridge | Apache-2.0 (verified at 11,356 B in a prior pass) | 10 | **2026-12-17** | `main` | ADVERTISER | EMEA | The EBA XBRL-XML → xBRL-CSV converter. **Carried forward: pushed again this month, so it is live, not archival** |
| https://github.com/European-Securities-Markets-Authority/esef_toolkit | **EUPL-1.2 by bytes** (13,827 B / `faa91abbc2c4`) | 9 | 2025-09-25 | `main` | **OPERATOR** | EMEA | 🥇 **ESMA's own ESEF toolkit.** OSI-approved but **RECIPROCAL, not permissive** — read it, do not vendor it into a client deliverable without advice |
| https://github.com/ggravlingen/pyesef | MIT | 13 | 2026-01-03 | `main` | CONSUMER | EMEA | Extracts from ESEF-format XBRL. The simplest permissive ESEF reader found |
| https://github.com/lsalmela/xbrl-filings-api | MIT | 4 | 2026-04-15 | `main` | CONSUMER | EMEA | Python API over `filings.xbrl.org`, the ESEF report repository — **the consultable service that makes the EU corpus reachable at all** |
| https://github.com/pm-alexandre/eurofin | MIT | 4 | **2026-12-17** | `main` | CONSUMER | EMEA | EU-listed groups via ESEF/XBRL plus French companies via INPI, as library, CLI **and MCP**. Freshly pushed |
| https://github.com/andrewharrop/SEDARPlus | **MIT, 1,070 B → 1,020 B / `fe2a9817987f`** | 6 | 2023-08-05 | `main` | CONSUMER | North America | 🥇 **CANADA, and the gap is closed by measurement.** Programmatic access to the CSA's SEDAR+. **Dormant ~40 months — the honest finding is "one artefact, unmaintained", not "covered"** |
| https://github.com/ShantanuAnant/nse-xbrl | MIT | 5 | 2026-06-13 | `main` | CONSUMER | APAC | **India.** Parses NSE Integrated Filing XBRL into structured Python. The only maintained Indian filing artefact found |
| https://github.com/companieshouse/account-validator-api | **MIT, 1,072 B → 1,020 B / `fe2a9817987f`** | 1 | **2026-12-15** | `main` | **OPERATOR** | EMEA | 🥇 **The UK registrar's own XBRL validation backend, MIT, pushed four days before this pass.** One star |

### 🥇🥇 Two taxonomies with no licence file at all, inside the org that licenses its code

`git ls-tree` **enumerated** (not guessed) over 10 clones. Within
**one owner**, `xbrlus`:

| Artefact | Class | Licence file enumerated |
|---|---|---|
| `xbrlus/xule` | **processor (CODE)** | `LICENSE` — Apache-2.0, verbatim |
| `xbrlus/xule-editor` | tooling (CODE) | Apache-2.0 (API) |
| `xbrlus/cafr` | **taxonomy (NORMATIVE TEXT)** | **NONE** |
| `xbrlus/acfr` | **taxonomy (NORMATIVE TEXT)** | **NONE** |

📌 **Same owner, same org, same week — the code is licensed and the taxonomy is
not. A taxonomy is a normative text whose author needs it citable and
unforkable, which is the opposite of what an OSI licence grants.** This is the
cleanest single-owner controlled comparison this KB has produced on a licence
question, and it required **enumeration**: guessing filenames would have
returned a 404 and been read as "fetch failed", not "no licence exists".

### Anomalies, published without averaging or resolving

1. 🥇 **`sec-gov/oes` carries TWO licence files with DIFFERENT texts.** `LICENSE`
   is the full CC0 1.0 legal code (**7,048 B / `05d9f1a0af61`**); `LICENSE.md`
   (**1,357 B / `83dd5e2a1bd1`**) reads *"As a work of the United States
   Government, this project is in the public domain within the United States.
   Additionally, we waive copyright … worldwide through CC0 1.0."* **Not a
   contradiction — a TWO-LAYER dedication, because 17 U.S.C. 105 only reaches
   domestically.** Printed as found.
2. 🥇 **CC0 itself circulates in variants, within one owner.** `sec-gov/oes`'s
   `LICENSE` is 7,048 B; `sec-gov/oh`'s is **6,669 B / `6ba636c02ae2`**. Same
   licence, same org, two textual renditions. **The CC0 analogue of pass 41's
   Apache finding — and the second licence family for which no single constant
   can hold.**
3. 🔴 **`redikod/ixbrl-demo` reports `pushed_at: null` while `archived: false`.**
   A repository that exists, is not archived, and has **never been pushed**.
   A new anomaly kind for this KB, distinct from `legal` pass 43's
   `pushed_at` **before** `created_at`. It crashed the harvest script on first
   run. **Not averaged, not guessed, not included in any tier.**
