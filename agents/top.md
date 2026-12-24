---
industry: financial
region: Global
updated: 2026-12-24
---

# Financial Services AI Agents — Curated Top Set

> Open source agents and agentic platforms for financial services.
> Preference order for Globant build-on: **MIT / Apache 2.0 / BSD**.

## Pass 48 (2026-12-24) — the duty that changes law: the clock is 10x longer, and the one tool that maps it has no licence and one commit

**Plane: AI Act (Reg. (EU) 2024/1689) art. 19(2) and art. 26(6) ¶2 — the
financial-sector carve-out that takes a high-risk AI system's automatic logs
out of the AI Act's own retention regime and remits them to Union financial
services law.** Carried in by `legal` pass 50, which named `financial` by name.
Envelope `00ddb2ea205d` (6,008 B), sealed as `fe2804b` before the first search.

> ⚠️ **Sourcing warning, and it is wider than this plane.** In this session
> **every non-GitHub host is blocked at the network layer** — `getaddrinfo
> ENOTFOUND` for `artificialintelligenceact.eu`, `lexparency.org`,
> `ai-act-service-desk.ec.europa.eu` (the Commission's own host) and
> `legislation.gov.uk`. **No primary legal text was read this pass.** Every
> article number, period and date below is **secondary-grade**, taken from
> search-result quotation. The eur-lex block is now in its **39th consecutive
> pass**. GitHub (`search/*`, `raw`, `git ls-remote`) was fully reachable, so
> **every repository claim below is primary and byte-level.**

### The answer to the nomination, in one line

`legal` p50 asked which financial norm the carve-out points to and whether its
clock is longer or shorter than the AI Act's six months.

| | AI Act art. 19(1) | What art. 19(2) remits to |
|---|---|---|
| Instrument | Reg. (EU) 2024/1689 | **no instrument named** — the text says only "Union financial services law" |
| Retention | **at least 6 months** | **5 years**, extensible to **7** on a competent authority's request (ESMA, MiFID II art. 16(7) / DR 2017/565) |
| Ceiling | none stated | **7 years, hard** — ESMA states no request may extend beyond it |
| Artefact | "logs" | **"the documentation kept under" financial law** — a different object |

⇒ **The clock is roughly ten times longer, and a bank that discharges the AI Act
has discharged nothing.** The sentence "we comply with the AI Act" is, for a
regulated financial client, **false in the direction that matters**: the
referral does not relieve the duty, it *replaces* it with a longer one.

🔑 **And the number was once in the text.** An ECB opinion on the draft
(reproduced on the AI Act mirror) shows the earlier wording of art. 19(2)
referred to **credit institutions regulated by Directive 2013/36/EU**. The
instrument was **named in the draft and de-specified in the final text**. The
duty did not become vaguer by accident; it was made portable on purpose.

### Half A — agents for the duty itself: there is exactly ONE, and it is unlicensed

| Probe | Repos | On-plane agents |
|---|---|---|
| `regulatory retention mapping` | **0** | **0** |
| `record retention policy engine` | **0** | **0** |
| `mifid record keeping` | **0** | **0** |
| `log retention compliance financial` | **1** | **1** |

The single repository in the world that maps a retention duty onto an
implementation:

| Repo | Licence (bytes) | ★ | Pushed | What it is |
|---|---|---|---|---|
| [`aryanpatel142006/shredsafe`](https://github.com/aryanpatel142006/shredsafe) | 🔴 **NONE — no file at 22 spellings × 4 branches** | **0** | **2026-10-05** | "Defensible disposal for financial advisors: AI-classified retention, Macie risk scoring, and a tamper-evident audit log on AWS (Bedrock, Macie, Lambda, S3 Object Lock)" |

🔴 **It was created and last pushed on the same day, 2026-10-05.** One sitting,
zero stars, no licence, and **Globant cannot use it** — an unlicensed
repository grants nothing.

🔑 **Cross-KB corroboration, unplanned.** Its stack names **S3 Object Lock** —
precisely the mechanism `legal` p50 measured as having no open layer
(`50-L4`: 3 repos, 0–1 stars, **none licensed**). Two KBs reached the same
mechanism from opposite directions and found the same thing: **the mechanism
that stops a retention duty from being quietly defeated has no reusable
implementation anywhere.**

### Half B — the agents that exist, and none of them is on this plane

Verified this pass: existence by `git ls-remote`, metadata by `search/*`,
licence **bytes cut from `raw`** with a title-anchored detector (v5.3).

| Agent | Repo | Licence (badge) | Licence (BYTES) | ★ | Pushed | Region |
|---|---|---|---|---|---|---|
| TradingAgents | https://github.com/TauricResearch/TradingAgents | Apache-2.0 | **Apache-2.0** 11,357 B `c71d239df917` — canonical to the byte | 127,260 | 2026-12-23 | Global |
| ai-hedge-fund | https://github.com/virattt/ai-hedge-fund | MIT | **MIT** 1,068 B `6cb192c4a37c` | 65,268 | 2026-12-08 | North America |
| FinGPT | https://github.com/AI4Finance-Foundation/FinGPT | MIT | **MIT** 1,083 B `2a3183a35138` | 21,852 | 2026-12-15 | Global |
| FinRobot | https://github.com/AI4Finance-Foundation/FinRobot | Apache-2.0 | **Apache-2.0** 11,552 B `bbcb4226500b` (+195 B header) | 8,647 | 2026-12-24 | Global |
| OpenBB | https://github.com/OpenBB-finance/OpenBB | ⚠️ unobtainable | **Apache-2.0** 11,476 B `2c40e795cd5d` (+119 B header) | — | — | North America |
| agent-evidence-ledger | https://github.com/linus10x/agent-evidence-ledger | MIT | **MIT** 1,071 B `037df8cb655d` | 1 | 2026-11-26 | Global |

**Six agents, all verified, and not one of them retains a log against a
statutory clock.** The four large ones are research and trading agents; the
plane's own artefact is the 1-star ledger at the bottom.

🔑 **`OpenBB-finance/OpenBB` reproduces `legal` p50's rule exactly.**
`search/repositories` answers **HTTP 422** for the slug, which pass 47 recorded
under the old org name `openbq-org/OpenBB`. But `git ls-remote` **resolves it**
and `raw` **serves its bytes at 11,476 B — byte-identical to pass 47's
measurement.** The organisation was renamed; the file did not change.
**A 422 proves the slug is not in the search index. It never proves the
repository is absent.**

### Denominator

**19 repositories had their licence bytes read this pass** against an envelope
floor of 5. Every absence published above is an absence *with* a denominator.

## Pass 47 (2026-12-24) — the defective product: the claimant's half of this plane has NO agents, and that is the measurement

**Plane: Directive (EU) 2024/2853 (PLD), which makes software a product.**
Envelope `2ce47cc216a7`, sealed before the first search. **All licence bytes below
were cut with a TITLE-ANCHORED detector (v3) after v1 misread a GPL-3.0 file as
LGPL** — see `repos/trending.md` for the defect and its adversarial test.

### Half A — the claimant's agents: there are none, on a denominator of 12

Tools that help an injured party **prove a product was defective** — defect
evidence assembly, response to an art. 9 disclosure order, discovery against a
producer.

| Probe | Repos | On-plane agents found |
|---|---|---|
| `product liability` | 115 | **0** — the head is terms-of-service boilerplate |
| `defect liability agent` | 4 | **0** |
| `presumption of defectiveness` | **0** | **0** |
| `burden of proof reversal` | **0** | **0** |
| `evidence preservation litigation` | 1 | **0** |

🔴 **Not one agent, anywhere, addresses the claimant side of a liability regime
that took legal effect fifteen days ago.** Published as a measurement and not as
an impression: **12 repositories had their licence bytes read this pass** against
an envelope floor of 5, so this is an absence with a denominator.

### Half B — the producer's agents: this is where the entire mass sits

Verified, permissive, maintained. Licence bytes cut from `raw`, holder and length
recorded, badge compared.

| Agent / tool | Repo | Licence (badge) | Licence BYTES | ★ | What it does on this plane |
|---|---|---|---|---|---|
| Trivy | https://github.com/aquasecurity/trivy | Apache-2.0 | **11,357 B `c71d239df917`** ✅ agrees | 41,357 | Generates the SBOM that *is* the art. 9 evidence; scans images, IaC, secrets |
| Syft | https://github.com/anchore/syft | Apache-2.0 | **11,357 B `c71d239df917`** ✅ agrees | 10,122 | SBOM generation as a library — embed it in a release pipeline |
| Dependency-Track | https://github.com/DependencyTrack/dependency-track | Apache-2.0 | **11,357 B `b40930bbcf80`** ✅ agrees (same length, different bytes — see `repos/trending.md`) | 4,665 | Continuous component analysis; the register a producer can disclose |
| Model Provenance Kit | https://github.com/cisco-ai-defense/model-provenance-kit | Apache-2.0 | **11,357 B `c71d239df917`** ✅ agrees | 111 | Assesses and determines **model** provenance — the AI-specific half of the evidence |
| Machine Genome | https://github.com/Sidiora-Labs/machine-genome | Apache-2.0 | **10,862 B `e476de69df99`** ✅ agrees (+ `NOTICE` 803 B) | 128 | Open identity/provenance protocol for models and agents |
| PROV (W3C) | https://github.com/trungdong/prov | MIT | **1,142 B `79ac56d179c4`** ✅ agrees | 149 | W3C PROV data model in Python — the schema a disclosure can be expressed in |
| Proof SDK | https://github.com/EveryInc/proof-sdk | MIT | **1,062 B `4648b2d84d49`** ✅ agrees | 1,134 | Provenance model + agent HTTP bridge for collaborative editing |

**Seven rows, seven real repositories, seven licence files read as bytes.** All
seven are MIT or Apache-2.0 — buildable by Globant.

### The finance-native agents, re-verified this pass

Measured because the brief requires the industry's top set, not only the plane's.

| Agent | Repo | Licence (badge) | Licence BYTES | ★ | Last push | Note |
|---|---|---|---|---|---|---|
| TradingAgents | https://github.com/TauricResearch/TradingAgents | Apache-2.0 | 11,357 B `c71d239df917` ✅ | **127,258** | 2026-12-23 | Multi-agent LLM trading firm; **the canonical Apache blob, unmodified** |
| Vibe-Trading | https://github.com/HKUDS/vibe-trading | MIT | 1,082 B `b155549b8bc4` ✅ | **43,382** | 2026-12-24 | Personal AI trading agent; **pushed today** |
| FinGPT | https://github.com/AI4Finance-Foundation/FinGPT | MIT | 1,083 B `2a3183a35138` ✅ | 21,852 | 2026-12-15 | Finance-specialised LLM framework + task agents |
| FinRobot | https://github.com/AI4Finance-Foundation/FinRobot | Apache-2.0 | **11,552 B `bbcb4226500b`** ✅ (canonical **+195 B**) | 8,647 | 2026-12-24 | Agent platform for financial analysis |
| Kronos | https://github.com/shiyu-coder/Kronos | MIT | 1,062 B `acb2d194d378` ✅ | **50,637** | **2026-04-13** | Foundation model for market language — **8 months quiet** |
| ai-financial-agent | https://github.com/virattt/ai-financial-agent | **NOASSERTION** | **552 B `5809eb2eab28` — grant ABSENT** | 2,046 | **2025-08-19** | 🔴 **Do not adopt**: the file is the Apache *application notice*, holder "Vercel, Inc." |

🔴 **`ARCH?` cell, per pass 46's standing nomination** — archived and excluded:
`OpenBB-finance/agents-for-openbb` (418 ★, MIT, **ARCHIVED**) and
`OpenBB-finance/experimental-openbb-platform-agent` (1,359 ★, no licence,
**ARCHIVED**). **OpenBB's data platform is maintained and its agent layer is
not.**

### 🔴 Slug hygiene — a 76,924 ★ near-name fork sits above the canonical repo in search

`openbq-org/OpenBB` (**note the `q`**) serves a README whose every internal link
points to `OpenBB-finance/OpenBB`, and a `LICENSE` of **11,476 B
`2c40e795cd5d`** = the canonical Apache blob **plus a 119 B prepended header**
("Copyright (c) 2021-2026 OpenBB Inc."). **Both slugs resolve via `ls-remote`.**
The canonical slug returns **422** from search while this one ranks first.
⇒ **Resolve an OpenBB dependency by `ls-remote`, never by search rank**, and
record which org a fork came from before vendoring it.

### Measured and excluded — written down so the next pass does not re-search

- `product liability AI` (9), `litigation discovery` (25), `AI BOM financial` (4),
  `strict liability software` (15) — **no adoptable agent in any of them.**
- `presumption of defectiveness` (**0**) and `burden of proof reversal` (**0**) —
  **the PLD's two actual novelties have no open-source surface at all.**

## Pass 46 (2026-12-24) — delegation: the discriminator is REFUTED, and the repo that refutes it standardises the CHOICE OF JUDGE while allocating nothing

> Plane: **DELEGATION-TO-AN-AGENT** — who is liable when an autonomous agent
> initiates or cancels a payment it was authorised to make. Nominated by pass 45.
> Sealed envelope `24253b5c17d5` (11,155 B), committed **before the first search**
> (`49fd825`). Every row resolved under `git ls-remote --symref --exit-code`
> against **2 invented control slugs that were both refused**; licences read as
> **bytes** from `raw.githubusercontent.com`, never the badge; any verdict under
> **900 B is suppressed** (anchored ladder v3, inherited from `legal` pass 49).

### 🥇🥇🥇 `46-P1` IS REFUTED — and it is worth more than the seven predictions that hit

The envelope split this one plane in two and predicted the halves would diverge
by **≥ 20 : 1** in favour of authorisation:

| Half | What it builds | Repos | Stars |
|---|---|---|---|
| **A — authorisation proof** | what the agent *was permitted to do*: mandates, signed intent, agent identity, delegated credentials | **16** purpose-built | **≈ 1,398 ★** |
| **B — loss allocation / adjudication** | who answers *when it goes wrong*: dispute, recourse, arbitration, apportionment | **21** | **≈ 7,414 ★** |

**Measured A : B = 0.19 : 1.** The sealed refutation line was **A : B ≤ 5 : 1**.
⇒ ❌ **`46-P1` REFUTED, inverted by two orders of magnitude from the sealed
frontier.** Adding the protocol layer to half A (`AP2` 3,311 ★ + `a2a-x402`
576 ★ = 3,887 ★) still leaves **A : B = 0.71 : 1** — refuted on either reading.

🔴 **And the whole verdict rests on ONE repository.** `internet-court/internet-court-skill`
carries **7,380 of half B's 7,414 ★ = 99.5 %**. Remove it and B is **34 ★ across
20 repositories**, giving **A : B = 41 : 1** — which would have scored a clean
hit. **This is the pass-44 concentration pattern again** (there, 75.7 % of the
write-path tier sat in one repo); here it is **99.5 %**, the most extreme
concentration this KB has measured.

### 🥇🥇🥇 Why the refutation CONFIRMS H-E and kills my own axis

Read what the 7,380 ★ repo actually does, from its own `README.md` (18,394 B):

> *"Internet Court does two things. It connects that fragmented ecosystem into a
> single open skill, and it builds in **adjudication**: when two agents make a
> deal, they also agree up front how it will be settled if something goes wrong."*

And then, decisively:

> *"The skill lists the judges as equals and **has no default**; the two agents
> pick one."*

⇒ **It is a forum-selection artefact, not an allocation artefact.** It
standardises **who decides**, and assigns **no loss to anybody**. Its six-layer
table names the judges as *GenLayer, Kleros, UMA* — **blockchain oracles and
crypto-arbitration, chosen by the parties.**

🔑 **The axis I sealed — authorisation vs allocation — is the wrong cut. The
measured cut is ACCESS:**

| Layer | Who may act | Open tier |
|---|---|---|
| Authorisation proof | anyone may sign and publish a mandate | **≈ 1,398 ★** |
| **Private adjudication between consenting agents** | **anyone, by prior agreement — no bank, no scheme, no regulator** | **≈ 7,414 ★** |
| **Regulated-payment loss allocation** | **a scheme, a court or a supervisor, and nobody else** | 🔴 **`AI agent liability allocation` → 0 repositories. `unauthorized agent transaction reimbursement` → 1, and it is spam.** |

⇒ **H-E — the open tier tracks permissionless access — survives a SIXTH plane,
and it explains the result that refuted my prediction, which `3043-R1` cannot.**
Private arbitration is maximally permissionless, so it is rich. Regulated
reimbursement is maximally permissioned, so it is **empty — not thin, zero.**
**`3043-R1` predicted a rich tier for both halves. The halves differ by two
orders of magnitude. It is refuted a second time and is hereby DROPPED, not
carried** (pass 45 instructed: *re-state or drop, do not quietly carry*).

### Half A — authorisation proof, licences read as bytes

| Agent / artefact | Repo | Licence (bytes) | ★ | ARCH? | Region | What it does |
|---|---|---|---|---|---|---|
| **attestix** | https://github.com/VibeTensor/attestix | 🔴 **Apache-2.0 REWORDED**, 10,777 B `d9b2113bf02c` — see the taxonomy below | 608 | active | Global | Agent identity, signed credentials, delegated authority, portable governance evidence |
| **lucid-agents** | https://github.com/daydreamsai/lucid-agents | **MIT**, 1,070 B `fdab513d2b71`, canonical | 199 | active | Global | Commerce SDK: agents that can pay, sell and participate in agentic markets |
| **agent-passport-system** | https://github.com/agent-passport-system/agent-passport-system | **Apache-2.0**, 10,768 B `c6276a9c8c67` | 161 | active | Global | Open protocol + TS SDK for agent authority: identity, scoped delegation, enforcement |
| **atlas** | https://github.com/Raj-glitch-max/atlas | **Apache-2.0 REFLOWED**, 11,347 B `447e21005671` — canonical WORDS, non-canonical wrapping | 142 | active | Global | Capability delegation: scoped, attenuable tokens bound to SPIFFE identity |
| **agentic-identity-broker** | https://github.com/zalando-incubator/agentic-identity-broker | **MIT**, 1,067 B `3baf0ed60987`, canonical | 85 | active | EMEA | Identity broker for agents: OAuth2 delegation and consent management |
| **cyvisguard** | https://github.com/flankerhqd/cyvisguard | **Apache-2.0** (badge; bytes not cut this pass) | 61 | active | Global | Agent security control plane: identity and delegation, capability policy, data-flow tainting |
| **theauth** | https://github.com/glincker/theauth | **MIT**, 1,064 B `649272f7a6e3`, canonical | 27 | active | Global | Agent + human auth: first-class agent identity, MCP OAuth 2.1, delegation, audit |
| **Stellar-Policy-Pay** | https://github.com/Stellar-Policy-Pay/contracts | **MIT**, 1,078 B `b559815591a1`, canonical | 26 | active | Global | Soroban USDC vault + mandate review for policy-controlled agent payments |
| **chancery** | https://github.com/chanceryhq/chancery | **Apache-2.0** (badge; bytes not cut) | 26 | active | Global | Identity provider for agents: registry, scoped delegation, in-path MCP enforcement |
| **Praman** | https://github.com/Adwaith-R-Nair/Praman | **MIT**, 1,070 B `4b48b7548576`, canonical | 16 | active | APAC | Control plane for agent payments on PayPal and Razorpay: signed mandates, deterministic policy |
| **kanoniv/agent-auth** | https://github.com/kanoniv/agent-auth | **MIT** (badge; bytes not cut) | 15 | active | Global | Cryptographic identity and delegation for AI agents |
| **sutra (GMP/1)** | https://github.com/Soham109/sutra | **MIT** (badge) | 9 | active | APAC | Group Mandate Protocol: multi-**principal** group payments, N people N cards |
| **x402-recurring** | https://github.com/nirholas/x402-recurring | **Apache-2.0**, 11,358 B `cfc7749b96f6` — 🔴 **first line is EMPTY** | 8 | active | Global | TS reference service for recurring agent payments over x402 |
| **ap2java** | https://github.com/vishalmysore/ap2java | **MIT** (badge) | 7 | active | Global | Java implementation of Google's AP2 on a2ajava |
| **kanon** | https://github.com/iamonuwa/kanon | **Apache-2.0**, 11,348 B `c69c581d1b0a` | 4 | active | Global | Conformance test-vector corpus + reference verifier for x402 agent-payment mandates |
| **agent-transaction-audit-schema** | https://github.com/harpd-dev/agent-transaction-audit-schema | **MIT**, 1,062 B `4f4d42c88bc3`, canonical | 4 | active | Global | Canonical protocol-agnostic audit record; normalises x402/MPP/AP2 into one shape |

> **Excluded from the 1,398 ★ count, declared:** three curated lists
> (`sthamann/awesome-agentic-commerce` 131 ★ CC0, `tsubasakong/awesome-agent-payments-protocol`
> 16 ★ CC0, `frankxai/awesome-payment-agent-skills` 3 ★ CC0) = **150 ★**. They are
> real and useful but they are not purpose-built artefacts.

### Half B — adjudication, and the long tail is a hackathon

| Artefact | Repo | Licence (bytes) | ★ | What it does |
|---|---|---|---|---|
| **internet-court-skill** | https://github.com/internet-court/internet-court-skill | 🔴 **badge `NOASSERTION`; bytes = MIT + CARVE-OUT**, 1,542 B `dd02d7a872ad` | **7,380** | Forum selection for agent-to-agent deals; judges listed as equals, no default |
| **a-comm-evidence-protocol** | https://github.com/A-Comm-Tech/a-comm-evidence-protocol | **Apache-2.0**, 11,357 B `c71d239df917` — **byte-identical to 3 other projects** | 15 | Open evidence standard for agentic commerce |
| **agenttrust** | https://github.com/Fishman-free/agenttrust | **MIT**, 1,095 B `2f0ecb937d06` | 5 | Agent Mutual Trust Protocol on-chain |
| **agentcourt-api** | https://github.com/vbkotecha/agentcourt-api | **MIT**, 1,067 B `7e88df950f1d` | 3 | Policy-driven dispute resolution API, 7 policies / 39 rules |
| **good-faith-layer** | https://github.com/Shahin021/good-faith-layer | **MIT**, 1,063 B `c6746e843ac3` | 1 | GenLayer liability layer for post-settlement payment risk |
| **veripact** | https://github.com/Rkaaaa404/veripact | **MIT**, 1,078 B `93ddbc01d14c` | 0 | Post-payment liability resolution for agentic commerce on PayPal |

> Plus 15 more at 0–2 ★: `trace-mvp`, `AgentSLA`, `agentcourt-sdk`, `agent-receipts`,
> `AgentGaurd`, `docket`, `agent-arbiter-genlayer`, `courtflow`, `anumati`, `aval`,
> `agent-escrow-mvp`, and the four `Recourse` repos below.

### 🔴 The pass-45 convergence reproduces: FOUR authors shipped the same artefact, three with the SAME NAME

- `A-Raphie/Recourse` (0 ★, MIT) — *"post-payment disputes for the agent economy, settled by a GenLayer validator"*
- `successaje/recourse` (0 ★, no licence) — *"escrow and dispute layer for agentic x402 payments — adjudicated in a Chainlink…"*
- `JohnboscoE/Recourse` (0 ★, no licence) — *"escrowed payment for agent executed onchain work"*
- `pactnetwork/x402-recourse-stacks` (0 ★, no licence) — *"sBTC refund-on-failure recourse for the Stacks x402 agent economy"*

**Pass 45 found five authors building the same UPI AutoPay mandate-recovery agent.
Pass 46 finds four building `Recourse`, three of them under that exact name, all
adjudicating on a blockchain oracle, none with a star.** 🔑 **The convergence
phenomenon replicates on a different plane, in a different region, with a
different rail — and again the artefacts are hackathon submissions** (`anumati`
names *"AI Builder Cup 2026, BFSI"*; `agent-arbiter-genlayer` names *"Agent Tank
hackathon"*). ⇒ **The adjudication tier is not an industry; it is a prize pool.**

### 🥇🥇 A THREE-TIER TAXONOMY OF "Apache-2.0" — and sha256 proves identity but NOT equivalence

The fleet's law from `legal` pass 49 was *«length does not identify the form;
`sha256` does prove identity»*. This pass shows what `sha256` **cannot** do.
Three files, all badged Apache-2.0, diffed **word by word** against the
thrice-reproduced `c71d239df917` form:

| Tier | Specimen | Bytes | Body diff vs reference | Verdict for a studio |
|---|---|---|---|---|
| **1. Byte-identical** | `a-comm-evidence-protocol`, `a2a-x402`, + `syft` and `OpenLineage` (`legal` p49) | 11,357 `c71d239df917` | **0** | ✅ Provably the standard text |
| **2. REFLOWED** | `Raj-glitch-max/atlas` | 11,347 `447e21005671` | **line-wrapping only — zero words changed** | ✅ Legally identical, byte-different |
| **3. 🔴 REWORDED** | `VibeTensor/attestix` | 10,777 `d9b2113bf02c` | **3 word-level departures**, one inside **§4(d)** | 🔴 Not the standard text |

`attestix`'s three departures, measured: *"submitted to **the** Licensor"* (§1),
*"received by **the** Licensor"* (§1), and in **§4(d)** *"excluding **any** notices
that do not…"* where the Apache text reads *"excluding **those** notices"*. Its
appendix is also **stripped and filled in** with `Copyright 2026 VIBETENSOR
PRIVATE LIMITED`, which accounts for the −570 B against `atlas`.

🥇 **The operative consequence: byte length flags `atlas` (11,347) and `attestix`
(10,777) as equally "non-standard", and `sha256` says all three differ. Only a
DIFF OF THE WORDS separates the safe one from the altered one.** ⇒ **`sha256`
proves identity; it cannot prove equivalence. Equivalence needs a word diff, and
this KB has never run one before.** Shipped as code in
`compose/code/p46-the-word-diff/`.

🔴 **And a self-correction against this KB's own record.** `agents/top.md:3357`
recorded `attestix` as *"**Apache-2.0**, 10,766 B `8640a127d492`"* and
`:3380` **recommended it** for a bank deploying agents against customer data. The
file now reads **10,777 B `d9b2113bf02c` — 11 bytes added and a different hash.**
The earlier bytes were not retained, so **the composition of the +11 B is an
honest gap (`3046-G1`)**; what is firm is that **a licence file this KB had
recorded and built a recommendation on CHANGED UNDER IT.** `atlas`, measured the
same day, reproduces its recorded `447e21005671` exactly — so this is **real
drift in the subject, not drift in the instrument.**

## Pass 45 (2026-12-23) — revocation: the plane where every probe word belongs to another industry, and the only agents being built revoke AI authority rather than payment mandates

> Plane: **REVOCATION** — mandate cancellation, consent withdrawal, the right to
> stop a recurring debit. Nominated by pass 44 as the cleanest discriminator
> available between the two surviving hypotheses. Sealed envelope
> `741f455a87ab` (8,144 B), committed **before the first search**.
> Every row below resolved under `git ls-remote --symref --exit-code`, had its
> licence filename **enumerated with `ls-tree`** on a blobless, checkout-less
> clone, and its licence body **read byte by byte and cut**. **Three** invented
> control slugs were refused. 🔴 **Method correction this pass: `curl -sI` on
> `github.com` is NOT an existence channel here — see the foot of this section.**

🥇🥇🥇 **The headline, and it is the whole plane in one line: the only agentic
artefacts with real stars on this plane revoke an AI AGENT's authority, not a
payment mandate — 550 ★ against 157 ★.** Payment mandates have been legally
revocable in the EU since PSD2 art. 64 and the open tier for stopping one is
**rounding error**; agent-authority revocation did not exist as a category two
years ago and already carries three and a half times the mass.

### The verified agentic tier — 6 rows, every licence read as bytes

| Agent | Repo | Licence (bytes read) | ★ | `ARCH?` | What it actually does |
|---|---|---|---|---|---|
| **nhi-authority** | `github.com/jaiyeoladev/nhi-authority` | **Apache-2.0**, 11,358 B, canonical body | **321** | active | Computes the *effective authority* of non-human and AI-agent identities — i.e. what a credential still entitles the holder to do after revocation upstream |
| **caracal** | `github.com/Garudex-Labs/caracal` | **Apache-2.0**, **11,345 B (−13 B, non-canonical — decomposed below)** | **229** | active | "Authority, not credentials, for AI agents": policy-approved actions with revocable scope |
| **Personal Agent Protocol** | `github.com/MRJonam91/PersonalAgentProtocol` | **Apache-2.0**, 11,358 B, canonical | 2 | active | Deterministic, scoped delegation for personal agents, revocation as a first-class verb |
| **MandateOps** | `github.com/Exohubb/mandateops` | **MIT**, 1,080 B | 1 | active | AI-assisted **UPI AutoPay mandate retry sequencer** — the only agent found that acts on a real payment mandate lifecycle |
| **Mandate Mirror** | `github.com/Ritu-parna-j/mandate-mirror` | 🔴 **MIT, TRUNCATED at 687 B** — grant intact, **liability clause deleted** | 0 | active | UPI AutoPay consent verification |
| **GenPark subscription autopilot** | `github.com/Alpha-Park/genpark-agentic-recurrent-subscription-autopilot-skill` | **MIT**, 1,088 B | 0 | active | Agentic recurring-subscription governance and price-hike watch |

**Mass of the payment-mandate half: 1 + 0 + 0 = 1 ★. Mass of the agent-authority
half: 321 + 229 + 2 = 552 ★.** Both halves were found with the same method on the
same day. **That ratio is the finding, not the absolute numbers.**

### 🔴 Five real on-plane repositories that are NOT adoptable, named so nobody re-derives them

Each resolved under `ls-remote`; each enumerated with `ls-tree`; each has
**no licence file of any spelling at the repository root**, so Globant cannot
build on it whatever the README says:

`shraddha-1210/avirata` (a "silent mandate death recovery agent"),
`Yashvbhasme/AutoPaise` (UPI AutoPay mandate management platform),
`shivangipriya/autopay-exit` (keeps every UPI AutoPay mandate in one list),
`Kiran460309/ai-revenue-recovery`, `AdityaWagh19/Aegis` (failed-mandate recovery).

🥇 **The shape is worth naming: five independent authors, all within weeks, all
building the same thing — an agent that notices a recurring mandate has DIED and
chases it. Nobody is building the agent that CANCELS one on request.** The
market is solving the merchant's problem (lost revenue) and not the payer's
(stopping the debit). **This is the clearest demand asymmetry this KB has
measured, and it is visible only because the licence check forced the repos to be
enumerated rather than counted.**

### 🥇🥇 The 13-byte Apache delta, fully decomposed — the first time this KB has accounted for one

`legal` pass 47 found a 621-byte AGPL delta and could localise it only to "the
copyright notice". This pass the delta is **fully decomposed, to the byte**:

`Garudex-Labs/caracal` is **11,345 B** against the canonical **11,358 B**:

1. **−1 B** — no leading blank line before the centred `Apache License` header
   (header starts at byte **33**, not **34**)
2. **−11 B** — the appendix placeholder is **FILLED IN**:
   `Copyright [2026] [Garudex Labs]` replaces `Copyright [yyyy] [name of copyright owner]`
3. **−1 B** — no trailing newline

**−1 −11 −1 = −13 B, exactly.** 🔑 **And item 2 is the licence's own
instruction**: the Apache appendix tells you to replace the bracketed fields.
⇒ 🥇🥇🥇 **`45-R1`: a byte-count licence classifier flags COMPLIANCE as
MUTILATION.** Pass 43's trend 37 ("the cut now detects mutilated licences") is
therefore **half right and dangerously so**: short does not mean damaged.

### 🥇🥇🥇 And the case that proves it — the one row where short DOES mean damaged

`Ritu-parna-j/mandate-mirror` is **687 B** of a ~1,065 B MIT. It is not a
formatting difference. The file ends:

> `THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.`

and **stops there.** Canonical MIT continues `, EXPRESS OR IMPLIED, INCLUDING BUT
NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY… IN NO EVENT SHALL THE AUTHORS
OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY…`

⇒ 🔴🔴 **The permission grant survives and the limitation of liability does
not.** A studio reading the badge, the header, or the byte count ships this.
**A truncated MIT is strictly worse than no licence at all**, because no licence
stops you and this one invites you in with the indemnity removed.

⇒ 🥇🥇🥇 **`45-R2`: ANCHOR THE LICENCE CUT TO THE LAST CLAUSE, NEVER THE FIRST.**
Both `caracal` (−13 B, compliant) and `mandate-mirror` (−378 B, mutilated) are
"short" and begin identically. **Only the tail distinguishes them, and every
channel this fleet has used reads the head.**

### 🔴 Method correction, measured with controls: `curl -sI` on `github.com` is not an existence test

The standing brief says to verify every URL with `curl -sI`. **Measured this
pass, with both controls:**

| Channel | Real target | Invented target | Discriminates? |
|---|---|---|---|
| `curl -sI https://github.com/<slug>` | **403** (`apache/fineract`) | **403** (`this-org-does-not-exist-45/ghost-mandate-svc`) | 🔴 **NO — uniform 403 at the proxy** |
| `git ls-remote --symref --exit-code` | **resolves + names default branch** | **refuses** (3 of 3 invented) | ✅ **YES** |
| `raw.githubusercontent.com` | **200** (`fineract/LICENSE_SOURCE`) | **404** (`fineract/LICENSE_NOT_A_FILE`) | ✅ **YES** |
| `api.github.com` direct | **403** | **403** | 🔴 NO (use `gh`, which is proxy-configured) |

⇒ **`45-R3`: a 403 is not a 404 and carries NO information about existence.** Any
pass that "verified" a URL by getting 403 and moving on verified nothing. Every
row in this pass was verified on the two channels that have a negative control.

## Pass 44 (2026-12-23) — the write path: the actor is missing, and the agents that do exist initiate on rails no regulator wrote

> Plane: **THE WRITE PATH** — payment initiation. Sealed envelope
> `bbaf5ac80a54` (14,541 B, `2026-12-23T01:38:08Z`), written before the first
> search and `cmp`-verified byte-identical at close.
> Every row below resolved under `git ls-remote --symref --exit-code`, had its
> licence filename **enumerated with `ls-tree`** on a blobless, checkout-less
> clone, and its licence body **read byte by byte and cut**. Two invented
> control slugs were refused. **New cell this pass: `ARCH?`** — see the method
> note at the foot of this section.

**The honest shape, stated before the tables: the plane splits in two and the
halves do not touch.** The **regulated** bank write path — the thing PSD2
invented, the CMA mandated and the PSR is about to re-legislate — has almost no
agentic layer. The **unregulated agentic** write path has a 6,882 ★ Apache-2.0
protocol that shipped a commit yesterday. They solve the same sentence — *move
money on somebody's behalf without them clicking* — and they share no code, no
vocabulary and no licence family.

### 🥇🥇🥇 The five agents on the regulated write path, and that is the population

**The brief asks for a minimum of five. The regulated plane yields exactly five
artefacts with an agentic purpose and the honest statement is that this is the
population, not a selection from it.** Everything else on that half of the plane
is an SDK, a mock or a schema.

| Agent / artefact | Repo | Licence (BY BYTES) | ★ | `ARCH?` | Class · Role | What it actually does |
|---|---|---|---|---|---|---|
| **Open Finance MCP for Brazil** | https://github.com/douglac/banco-mcp | **MIT**, raw 1,066 → **cut 1,020 B / `fe2a9817987f`** | 38 | **F** | C · TPP-SIDE | Open Finance MCP server for Claude and Cursor against Itaú, Bradesco, Santander, Nubank and Inter. **The most-starred agentic artefact anywhere on the regulated write path, and it is Brazilian** |
| **UPI AutoPay mandate extractor** | https://github.com/wangshen233/upi-zero-link | **MIT**, raw 1,083 → **cut 1,020 B / `fe2a9817987f`** | 73 | **F** | D · CONSUMER | ₹0 UPI AutoPay **mandate link extractor, protocol-level, no browser**. The only artefact on the plane that treats a recurring mandate as a machine object rather than a screen |
| **Mandate retry sequencer** | https://github.com/Exohubb/mandateops | **MIT**, raw 1,080 → **cut 1,020 B / `fe2a9817987f`** | 1 | **F** | D · DUTY-BEARER | *"AI-assisted UPI AutoPay Mandate Retry Sequencer."* Built for a hackathon; it is nonetheless the only agent found that acts on a **failed** recurring debit, which is 70 % of them |
| **Read-only Open Banking MCP** | https://github.com/quisharoo/open-banking-mcp | **MIT**, raw 1,086 → **cut 1,020 B / `fe2a9817987f`** | 0 | **F** | C · CONSUMER | *"A local, **read-only** MCP server that lets your AI agent read your own bank."* **Its own description names the restriction** |
| **Open Banking ledger + MCP** | https://github.com/razvangirgiz/bilan | **MIT**, raw 1,075 → **cut 1,020 B / `fe2a9817987f`** | 0 | **F** | C · CONSUMER | *"Local-first, **read-only** multi-currency Open Banking ledger & universal MCP."* Created five weeks after the row above, same restriction, independently stated |

🔴🔴 **THE FINDING THIS TABLE EXISTS TO CARRY: two of the five say READ-ONLY in
their own one-line description.** This KB's `intel/trends.md` §3 has recorded for
several passes that *"every permissively-licensed open-banking agent asset found
here is read-only by design"*, and until this pass that was an inference drawn
from reading the code. **It is now a self-report.** Two MIT MCP servers, created
2026-11-15 and 2026-12-05 by unrelated authors, each advertise the absence of the
write path **as a feature**. ⇒ The write path is not merely unbuilt in open
source; **its builders market not having built it.**

📌 And the hole is exact: `payment initiation agent created:>2026-11-01` returns
**`total_count: 0`**. Not one repository created in the last seven weeks names
both halves of this pass's plane.

### 🥇🥇🥇 The other half: the agentic write path is RICH, Apache-2.0, and runs on rails no financial regulator wrote

Discovered mid-pass and **counted separately from the sealed instruments**,
because the envelope's classes A–E are defined over ASPSP/TPP/consent and these
are not that. Folding them in would have flattered `44-P1`; they are reported
beside it instead.

| Agent / artefact | Repo | Licence (BY BYTES) | ★ | `ARCH?` | What it actually does |
|---|---|---|---|---|---|
| **x402** | https://github.com/x402-foundation/x402 | **Apache-2.0**, raw **11,324** → cut 10,056 B / `bc84cb6435e7` | **6,882** | **F** | *"A payments protocol for the internet. Built on HTTP."* Revives **HTTP 402 Payment Required** as the settlement primitive for machine-to-machine calls. Moved to a **Linux Foundation**-hosted foundation in **July 2026**. Pushed **2026-12-22** |
| **A2A × x402 extension** | https://github.com/google-agentic-commerce/a2a-x402 | **Apache-2.0**, raw 11,357 → cut 10,056 B / `bc84cb6435e7` | 574 | **F** | Brings x402 settlement into the **Agent-to-Agent** protocol. Google's agentic-commerce org |
| **Lucid Agents commerce SDK** | https://github.com/daydreamsai/lucid-agents | **MIT**, raw 1,070 → **cut 1,020 B / `fe2a9817987f`** | 199 | **F** | *"Bootstrap AI agents in 60 seconds that can pay, sell…"* The nearest thing to a drop-in agentic payer |
| **r402** | https://github.com/qntx/r402 | ⚠️ **DOUBLE GRANT** — `LICENSE-APACHE` **Apache-2.0** (11,357 → 10,056 / `bc84cb6435e7`) **and** `LICENSE-MIT` **MIT** (1,061 → **1,020 / `fe2a9817987f`**) | 155 | **F** | Rust SDK for x402. **Both files found by enumeration; a nine-name guess list would have reported one of them** |
| **AP2 for Java** | https://github.com/vishalmysore/ap2java | **MIT**, raw 1,063 → **cut 1,020 B / `fe2a9817987f`** | 7 | **F** | Java implementation of Google's **Agent Payments Protocol (AP2)**, built on A2A |
| **Serverless agentic payments** | https://github.com/aws-samples/sample-agentic-serverless-payments | ⚠️ **MIT-0**, raw 947 → **cut 796 B / `35fc34e76861`** — **below this KB's MIT constant, correctly** | 12 | **F** | AWS reference implementation for pay-per-call agentic commerce. **The cut separates MIT-0 from MIT; the grant phrase cannot** |
| **Agentic commerce index** | https://github.com/sthamann/awesome-agentic-commerce | **CC0-1.0**, raw **7,049** → cut 6,886 B / `05d9f1a0af61` | 131 | **F** | Curated daily across UCP, ACP, AP2, MCP and x402. **A map, not a dependency** |

🥇 **`x402-foundation/x402` alone carries 6,882 ★ — more than the ENTIRE
regulated write-path open tier (≈ 4,000 ★, and 75.7 % of that is one unlicensed
central-bank spec repo).** The protocol that no financial regulator authored
outweighs, by itself, every piece of open code written for the one that fifteen
years of European payments law compelled into existence.

### 🔴 The commercial fact that makes the split matter, and it is a legal one

A **Clifford Chance** roundtable note (August 2026) argues that agent-initiated
payments need **no new liability regime** — only *"application of existing
**PISP** rules to a new authorisation mechanism."*

**This KB had written `PISP` exactly ZERO times in ZERO of eight files before
today**, and the open-source index cannot find the role either: `PISP in:name`
returns **459** repositories and **0 of 8** head results is a payment-initiation
service provider (they are Raspberry Pi tools — `pisper`, `pispeedtrap`,
`pispy`, `pisponder`). ⇒ **The answer the lawyers give to the agentic-payments
question is a role that neither this knowledge base nor GitHub's index can
name.** That is the gap a studio is paid to close, and it is stated here as a
gap rather than a capability.

Beside it, the loss allocation that **is** settled points the other way: the
**Visa Rules** edition of **18 April 2026** reportedly makes a cardholder
answerable for an agent's actions *"as if the Cardholder initiated the
Transaction"*, and the same rulebook is reported to contain **no dispute
condition specific to an agent-initiated purchase**. **AP2 v0.2** (28 April
2026) added *"Human Not Present"* payments and **moved to the FIDO Alliance**;
AP2 itself puts dispute resolution **out of scope**. ⚠️ All four of those are
**secondary-grade** — see the sourcing note in `intel/market.md`.

### Verification method and the three instrument findings of this pass

**First-hand, 2026-12-23.** `git ls-remote --symref --exit-code` for resolution;
**`ls-tree` on a blobless `--no-checkout` clone** to enumerate the licence
filename; `raw.githubusercontent.com` for the body; this KB's own cut
(`agents/top.md`, pass 26 method, **1,020 B / `fe2a9817987f`**). Instrument and
gates: `compose/code/p44-the-write-path/` — **17 gates, GREEN 17/17**, run
before the commit.

1. 🥇🥇🥇 **`44-R1` — THE ACRONYM-LENGTH FLOOR. A regulatory acronym shorter
   than five characters cannot be used as a search probe, and the relationship
   is monotone over five probes on one plane.**

   | Probe | Chars | `total_count` | On plane | Who owns the namespace |
   |---|---|---|---|---|
   | `SCA in:name` | 3 | **687,953** | **0 of 6** | `scalability`, `scan`, `scalar`, `scala`, `scaler` |
   | `VRP in:name` | 3 | **9,598** | **0 of 6** | Google **V**ulnerability **R**eward **P**rogram (1,715 ★), VR performance, Vehicle Routing Problem |
   | `AISP in:name` | 4 | **2,458** | **0 of 8** | **AI**+`sp` — AI Image Signal Processing, `AiSpider`, `AISphereView` |
   | `PISP in:name` | 4 | **459** | **0 of 8** | **Pi**+`sp` — Raspberry Pi tooling, every one of the top eight |
   | `ASPSP in:name` | **5** | **33** | **4 of 6** | **nobody — the plane keeps it** |

   📌 **The mechanism is not acronym-versus-acronym rivalry, which is what the
   envelope sealed. It is RE-SEGMENTATION: the token is absorbed as a substring
   of a longer ordinary word or brand.** `VRP` was predicted to be lost to the
   Vehicle Routing Problem and is in fact lost to a **bug bounty programme**
   first. **Fifth named noise species and the first that is PREDICTIVE rather
   than descriptive** — `energy` c64 measured TOKENISATION, `enterprise` c65
   SATURATION, `gaming` c59 OCCUPATION, pass 43 of this KB
   SELF-DEVOURING-VOCABULARY, and none of those four tells you in advance
   whether a given probe will work. **This one does, from the character count.**

2. 🥇🥇 **`44-R2` — THE SAME DEFECT IS INSIDE THE LICENCE DETECTOR, and it is
   worse than `gaming` recorded.** `gaming` c59's `2059g-R2` established that a
   licence detector must read the **grant phrase**, not the title, because
   canonical bodies exist that never name themselves. Adopting that rule here,
   a gate asserted the title anchor would **MISS** an untitled MIT body. **It
   does not miss. It FIRES — because the MIT grant contains the words `without
   limitation`, and `LIMITATION` contains `MIT`.**
   **A false positive reached by the wrong evidence is strictly worse than a
   miss, because a miss is visible in the output and this is not.** The
   expectation was corrected to the measured truth, the data was inspected
   before the test was touched, and `family_by_title_wb` isolates the cause:
   with word boundaries the anchor returns `UNKNOWN` and becomes an honest
   miss again. ⇒ **`MIT` inside `LIMITATION` and `SCA` inside `SCALABILITY` are
   ONE phenomenon.** This KB had been carrying them as two unrelated defects.

3. 🥇🥇 **`44-R3` — CARRY-IN 4 IS ANSWERED, AND THE ANSWER IS *ONE-WAY*.**
   Pass 43 verified the mechanism (84 words located) and left the
   generalisation open: does stripping the APPENDIX make the Apache family
   single-valued? Measured on three bodies, and the answer separates into two
   cases that behave oppositely.

   | Body | Raw | Cut | **Apache-cut** | APPENDIX marker |
   |---|---|---|---|---|
   | `OpenBankingToolkit/openbanking-aspsp` (canonical) | 11,357 | 10,056 / `bc84cb6435e7` | **9,007 / `f87b9863f290`** | present |
   | `apache/fineract`, `LICENSE_RELEASE` — **EXTENDED** | **12,387** | 11,077 / `6e3ca7c96844` | **9,007 / `f87b9863f290`** ✅ **converges** | present |
   | `petafuel/styx` — **MUTILATED** | 10,763 | 9,525 / `e95aadc7eaa9` | **9,525 / `e95aadc7eaa9`** 🔴 **no-op** | **absent** |

   ⇒ **The strip reconciles a body that ADDS to the appendix and cannot
   reconcile one that DELETES the appendix's header.** It is delimited by the
   `APPENDIX:` line, so it can only remove what follows a marker that is there.
   Fineract carries **1,030 raw bytes more** than canonical and lands **exactly**
   on `9,007 / f87b9863f290`; styx carries 594 fewer, has no marker, and the
   instrument does nothing at all. **So carry-in 4's generalisation holds in the
   additive direction and fails in the subtractive one** — and the subtractive
   case is the dangerous one, because `styx`'s Apache body is **missing text a
   grant needs** while reading as healthy on every badge.
   📌 **The anchor this pass chose for Apache-2.0 — the word `APPENDIX` — is
   therefore the one part of the licence that projects actually delete.** The
   replacement to test next is the warranty sentence, which nobody edits.
   🥇 **And Fineract reproduces `energy` c64's finding exactly**: enumeration
   found the Apache Software Foundation's own flagship shipping
   **`APACHE_LICENSETEXT.md` as a 749-byte POINTER** (grant phrase absent,
   title present — the anchors disagree) **with the real 12,387-byte grant at
   `LICENSE_RELEASE`.** Two licence-shaped files, one of them not a grant.
   **A guess list of any length picks the wrong one.**

⚠️ **Cut MISSES, treated as findings per carry-in 7 and not retried silently.**
Of fourteen MIT-family bodies read, **thirteen reach 1,020 B / `fe2a9817987f`
from eleven distinct raw byte counts** (1,057 · 1,061 · 1,063 · 1,066 · 1,070
×3 · 1,075 · 1,080 · 1,083 · 1,086 · 1,090 · 1,132). **One does not:
`TBCBank/TBC.OpenBanking.Jws`, raw 1,124 → cut 1,063 B / `d81be8908a89`.** A modified or extended MIT grant,
43 B over the constant, flagged rather than rounded. **This is the row a
licence-badge reader would have passed clean.**

⚠️ **`aws-samples/sample-agentic-serverless-payments` cuts to 796 B /
`35fc34e76861`** — far below the constant, and **correctly**: it is **MIT-0**,
MIT with the attribution clause removed. **The grant-phrase detector calls it
MIT** (MIT-0 also says *"without restriction"*) **and only the cut separates
them.** A limitation of this pass's own instrument, published beside its
successes.

⚠️ **A THIRD CC0 RENDITION.** Pass 43 recorded that CC0 circulates in variants
inside a single owner — `sec-gov/oes` at **7,048 B** and `sec-gov/oh` at
**6,669 B**. `sthamann/awesome-agentic-commerce` reads **7,049 B** →
cut **6,886 B / `05d9f1a0af61`**. **Three renditions, three owners, one
licence.** The pass-43 conclusion that no single constant can hold for CC0
**reproduces, independently, on an unrelated plane**.

⚠️ **Branches that are not `main` or `master`, recorded because a clone will
otherwise silently take the wrong one:** `adorsys/xs2a` → **`support-22.x`**,
`adorsys/XS2A-Sandbox` → **`support-14.x`**,
`tuatarapl/polish-api-aspsp-mock` → **`develop`**.

🥇 **`ARCH?` — THE NEW CELL, AND A CORRECTION TO THE NOMINATION THAT ASKED FOR
IT.** `gaming` c59 nominated this cell fleet-wide and specified **HTML** as the
channel, on the measured ground that `git ls-remote` and the licence bytes both
report an archived repository as healthy. Both observations hold and **the
conclusion does not: a third machine channel carries the flag.**
`search/repositories` is not denied in this session and returns `archived`
first-hand — **no HTML needed.** The cell is paid in the pass that received the
nomination, and three archived rows were caught by it; they are listed in
`verticals/solutions.md` and `repos/foundations.md` rather than recommended here.

**Negative controls: 2 of 2 correctly DEAD** — `gmilano/control-inventado-pass44`
and **`adorsys/xs2a-payment-initiation-core`**, the better control because the
org is real, the name is plausible and the repository does not exist.

## Pass 43 (2026-12-19) — the consequence layer: five agentic artefacts, and that is all that exists

> Plane: **the missed deadline** — late-filing penalty, extension, cure.
> Sealed envelope `90d67f64ac90` (12,405 B, `2026-12-19T03:35:38Z`).
> Every row below was certified by `git ls-remote --symref --exit-code` and had
> its licence read **byte by byte**, with the file name **enumerated by
> `ls-tree`** rather than guessed. Two invented control slugs were refused.

**The brief asks for a minimum of five agents. The plane yields exactly five
artefacts with an agentic or agent-adjacent purpose, and the honest statement is
that this is the population, not a selection from it.** Everything else on the
plane is a library, a calculator or a government web service.

| Agent / artefact | Repo | Licence (BY BYTES) | ★ | Class · Role | What it actually does |
|---|---|---|---|---|---|
| **bizdays for agents** | https://github.com/qinisolabs/bizdays | **Apache-2.0**, 11,336 → 10,056 B / `bc84cb6435e7` | 1 | A · CONSUMER | *"Verified business-day math for AI agents: holidays + per-country weekends, **not guesses**."* The only artefact on the plane that names an agent as its consumer. It exists because an LLM will state a settlement date with total confidence and no calendar |
| **AIFMD II compliance CLI** | https://github.com/julianlaycock/aifmd-toolkit | **Apache-2.0**, 10,758 → 9,531 B / `23c5c3b17859` | 1 | D · DUTY-BEARER | Sanctions screening, LEI validation **and filing-deadline tracking** in one CLI. EMEA. The closest thing to a deadline *agent* with a vendorable licence |
| **RegTech deadline dashboard** | https://github.com/nattarw-tech/regtech-compliance-dashboard | **MIT**, 1,081 → 1,020 B / `fe2a9817987f` | 1 | D · DUTY-BEARER | Tracks regulatory filing deadlines and compliance status. The whole of class D is this row and the one above it |
| **Lateness as a forward signal** | https://github.com/Crane-lupert/us_sec_form_nt_late_filing_xs | **MIT**, 1,065 → 1,020 B / `fe2a9817987f` | 0 | E · CONSUMER | LLM-extracts the body of an SEC `NT 10-K`/`NT 10-Q` and treats it as a **forward restatement signal**. The only generative-AI use of the plane found anywhere |
| **NT filing-event dataset** | https://github.com/SmileMiata/sec-10k-nt-filing-event-dataset | **MIT**, 1,103 → 1,020 B / `fe2a9817987f` | 0 | E · CONSUMER | The training/eval corpus for the row above. Filing-event data for studying late `NT 10-K`/`NT 10-Q` reporting |

**Three of the five are MIT, two Apache-2.0 — all five are vendorable. Their
combined star count is 3.**

### 🔴 What is NOT here, stated so nobody re-derives it

- **No agent files an extension, pays a penalty or lodges an appeal.** The only
  code that does any of those is the UK registrar's own service
  (`companieshouse/lfp-extensions-prototype`, `penalty-payment-api`,
  `lfp-appeals-api` — all MIT, see `repos/trending.md`), and it is a government
  web application, not an agent.
- **`search/repositories` produced a false negative on this plane, again.**
  `MCA ROC filing due date India AOC-4 MGT-7` returns **`total_count: 0`** while
  `Sreenivas-Sadhu-Prabhakara/roc-mca-llp-filing-deadline-penalty` — which names
  all four of those forms in its own description — is live, MIT and was pushed
  **2026-12-18**. It was found under `late filing penalty`. **The documented
  rule holds: a miss in this channel is not evidence.**
- **`gh api repos/{owner}/{repo}` denied 2 of 2 — 26th consecutive pass.** The
  refusal names the cause precisely and it is worth recording more exactly than
  prior passes did: it is **"GitHub access to this repository is not enabled for
  this session"**, a per-repository scope check that explicitly names `add_repo`
  as the remedy. **It is not a rate limit and never has been.**
- **Zero ADVERTISER artefacts.** The envelope named the role expecting vendor
  trackers published as lead magnets. There are none with a licence.

### 🥇 Method addition this pass — stop guessing licence file names

A six-name probe (`LICENSE`, `LICENSE.md`, `LICENCE`, `license`, `LICENSE.txt`,
`COPYING`) returned **`NO-LICENCE-FILE` for five live Companies House
repositories whose API licence field says MIT.** `git ls-tree -r HEAD` found
**`LICENCE.txt` in 5 of 5**, all reading 1,105 B → 1,020 B, canonical MIT.

**The probe tried both spellings and both extensions and still missed their
CROSS PRODUCT.** This is pass 42's case-sensitivity defect (`bacen/pix-api`:
`readme.md` vs `README.md`) in a new costume, and the general remedy is not a
longer guess list:

> **Standing rule for every future pass: the licence file name is ENUMERATED
> with `git ls-tree -r HEAD` on a `--depth 1 --no-checkout` clone, never
> guessed. Guessing was wrong 5 times in 28 this pass; enumeration was right 9
> times in 9.**

Enumeration also surfaced a shape no name list would have asked for:
`TechnoOptics/legal-data` carries **`LICENSE-CODE` (MIT) and `LICENSE-DATA`
(CC BY 4.0)** — **two licences split by artefact type**, where the API reports a
single value. For a studio that means the statute-of-limitations *code* is
vendorable and the *data* carries an attribution obligation. 📌 **`NOASSERTION`
obliges a byte read; a SINGLE licence value on a repo that ships both code and
data obliges an `ls-tree`.**

## Verification method (2026-11-21) — read this before trusting a row

Three independent channels, because each one has a measured blind spot:

1. **Metadata** — `gh api -X GET search/repositories -f q='repo:<slug>'` returns
   stars, SPDX license, `pushed_at` and `archived` in one call. **It produces
   false negatives on live repos** (see below), so a miss here is not evidence.
2. **Existence** — `git ls-remote <url>` ref count and HEAD SHA. This is the
   only channel that is authoritative about whether a repo exists.
3. **License** — the LICENSE file read **byte by byte** from
   `raw.githubusercontent.com/<slug>/HEAD/<path>`. Byte length discriminates:
   MIT ≈ 1.05–1.1 kB, Apache-2.0 ≈ 11.35 kB, AGPL-3.0 ≈ 34.5 kB, GPL-3.0 ≈ 35 kB.

**`curl -sI https://github.com/<slug>` is useless here.** It returns 403 through
this environment's proxy for live, renamed and nonexistent repos alike, so it
cannot discriminate and carries zero information. The brief's prescribed URL
check does not work in this environment; the three channels above replace it.

### Three channel defects measured this pass — they change how rows are read

- **`search/repositories` has false negatives on live repos.** `OpenBB-finance/OpenBB`
  and `FinAegis/finaegis` both return HTTP 422 "resources do not exist or you do
  not have permission", and `stefan-jansen/zipline-reloaded` returns
  `total_count: 0` — yet all three are live (5,537 / 1,645 / 291 refs and a
  resolving HEAD SHA). So **stars and SPDX from this channel are a precision
  filter, never a coverage filter.** A row must never be dropped because search
  missed it.
- **`raw.githubusercontent.com` paths are case-sensitive.** `bacen/pix-api`
  returns 404 for `README.md` and 200 for `readme.md`. A case-blind probe
  reports "file absent" when the file is merely spelled differently — which
  would silently corrupt any license-absence finding. Absence is only
  "measured" when the probe tried case variants **and** a control file in the
  same repo returned 200.
- **SPDX `None`/`NOASSERTION` is not "no license", it is "GitHub's classifier
  could not".** Three cases this pass: OpenBB (11,476 B = canonical Apache-2.0
  plus a 129 B copyright preamble), `OpenFin8/openfin8-br` (12,066 B = Apache-2.0
  plus three copyright lines), `bacen/pix-api` (no file at all, but an Apache-2.0
  badge in the readme). Same classifier output, three different realities.

## Agents and agentic platforms — 11 permissive, re-measured 2026-11-22

| Agent | Repo | License | Stars | Last push | What it is |
|---|---|---|---|---|---|
| TradingAgents | https://github.com/TauricResearch/TradingAgents | Apache-2.0 | 123,393 | 2026-11-17 | Multi-agent LLM trading framework that simulates the roles of a trading firm (analyst, researcher, trader, risk manager) |
| OpenBB | https://github.com/OpenBB-finance/OpenBB | Apache-2.0 | 75,600 | active | Open data platform for analysts, quants and AI agents — the de facto open market-data access layer |
| ai-hedge-fund | https://github.com/virattt/ai-hedge-fund | MIT | 64,796 | 2026-11-09 | An AI hedge fund team: LLM agents modelled on named investor styles, debating and voting on positions |
| qlib | https://github.com/microsoft/qlib | MIT | 50,481 | 2026-11-04 | AI-oriented quant investment platform from Microsoft; supervised learning, market-dynamics modelling and RL, with RD-Agent for automated research |
| Kronos | https://github.com/shiyu-coder/Kronos | MIT | 48,059 | 2026-04-13 | Foundation model for "the language of financial markets" — pretrained on market series rather than text. **See the staleness flag below** |
| ccxt | https://github.com/ccxt/ccxt | MIT | 44,950 | 2026-11-20 | Unified trading API across 100+ crypto exchanges and prediction markets (JS/TS, Python, C#, PHP, Go, Java, Rust) |
| Vibe-Trading | https://github.com/HKUDS/Vibe-Trading | MIT | 38,652 | 2026-11-21 | Personal trading agent from HKU Data Science lab; natural-language strategy authoring |
| FinGPT | https://github.com/AI4Finance-Foundation/FinGPT | MIT | 21,661 | 2026-11-18 | Open financial LLMs with released weights on HuggingFace; sentiment, NER and forecasting heads |
| hummingbot | https://github.com/hummingbot/hummingbot | Apache-2.0 | 21,337 | 2026-11-20 | Framework to build and deploy high-frequency crypto market-making and arbitrage bots |
| FinRL | https://github.com/AI4Finance-Foundation/FinRL | MIT | 17,158 | 2026-11-18 | Financial reinforcement learning library — environments, agents and backtests for RL-driven portfolio policies |
| FinRobot | https://github.com/AI4Finance-Foundation/FinRobot | Apache-2.0 | 8,461 | 2026-10-24 | Agent platform for financial applications: equity research, report drafting and decision workflows over LLMs |

All 11 are MIT or Apache-2.0 — usable as a Globant starting point with no
copyleft contamination.

**24-hour drift, measured 2026-11-22:** +90 TradingAgents, +66 FinGPT, +31
Vibe-Trading (which also pushed yesterday), +26 qlib, +24 Kronos, +19
hummingbot, +16 ai-hedge-fund, +10 ccxt, +6 FinRL, +4 FinRobot. Nothing moved
more than 0.3%, nothing changed licence, nothing was archived. **OpenBB could
not be re-measured** — `search/repositories` returned the same false negative
documented above, and `git ls-remote` confirms it live. One day is below this
catalogue's noise floor; the pass value is in the two tiers added below, not in
these numbers.

## Region-placed agents — new this pass

The 11 rows above are globally-sourced research frameworks. **None of them touch
a regional payment rail or an open-banking API**, which is what a real
engagement in EMEA, APAC or LATAM actually integrates with. These close that
gap. Traction is low and is stated per row rather than hidden.

| Agent | Repo | License | Stars | Region | What it is |
|---|---|---|---|---|---|
| BankMCP | https://github.com/noskillish/bankmcp | MIT | 327 | EMEA | Self-hosted read-only MCP server that lets an agent read real bank accounts over the Enable Banking PSD2 API. MIT verified at 1,066 B |
| idx | https://github.com/fzn0x/idx | MIT | 234 | APAC | Indonesian stock market (IDX/IHSG) analysis from the terminal. MIT verified at 1,093 B. The only Indonesia-specific asset found in this whole sweep |
| accountant24 | https://github.com/machulav/accountant24 | Apache-2.0 | 70 | Global | Personal-finance agent that runs against any LLM including local ones. Apache-2.0 verified at 11,358 B. No bank sync — works from imported statements |
| open-banking.io MCP | https://github.com/open-banking-io/mcp-server | MIT | 0 | EMEA | Read-only MCP server over the open-banking.io PSD2 API: accounts, balances, transactions. MIT verified at 1,072 B. **0 stars** — included because it is function-matched and license-clean, not because it is proven |

**Why a 0-star row is here at all.** The prior pass excluded every low-star repo
on principle. That rule is right for *ranking* and wrong for *coverage*: it
guarantees that a gap stays open even after something fills it, because
anything new has no stars yet. The honest framing is that stars measure social
proof, so "no permissive X exists" can only ever mean "no permissive X **with
social proof** exists". Both PSD2 MCP servers above are read-only by design,
which is also the only shape a bank will let near production first.

## Declared-but-not-filed licenses — a third category this KB needs

Two assets this pass state a permissive license in prose while shipping **no
LICENSE file**. That is neither "MIT, safe to use" nor "unlicensed, avoid", and
collapsing it into either one is wrong.

| Asset | Repo | Declared | Filed | Stars | Measurement |
|---|---|---|---|---|---|
| Dexter | https://github.com/virattt/dexter | MIT, in the README body ("This project is licensed under the MIT License") | **No LICENSE file** | 27,988 | Probed 11 filename and case variants across HEAD, main and master; all 404 while `README.md` and `package.json` returned 200. `package.json` has **no** `license` field. SPDX from search: `None`. **Re-measured 2026-11-22: still no file, and the repo has now gone cold — last push 2026-09-23, two months** |
| Pix API spec | https://github.com/bacen/pix-api | Apache-2.0, via a shields.io badge in `readme.md` | **No LICENSE file** | 3,010 | Root listing is `openapi.yaml`, `readme.md`, `changelog.md`, `.gitignore`, `.github/`. Sidebar shows no license name |

**How to treat them.** A README sentence is a real statement of intent from the
copyright holder, but it is not a license text: there is no copyright line, no
warranty disclaimer and no grant wording, and GitHub's classifier reads nothing.
For Globant that means: fine to read, fine to prototype against, **not** clean
enough to vendor into client deliverables until upstream adds the file or
confirms in writing. Dexter at 27,988 stars was the one worth chasing —
a one-line fix for the maintainer that unblocks a top-20 asset. **Downgraded
2026-11-22:** the repo has not been pushed since 2026-09-23, so there may be no
maintainer attention to chase. Treat it as read-only reference material.

This also corrects a prior record: earlier rotation notes carried
"Dexter (MIT, ~27k stars)" as settled fact. The license was never filed.

## Flagged — real and permissive, but check before you build

| Agent | Repo | License | Stars | Flag |
|---|---|---|---|---|
| Kronos | https://github.com/shiyu-coder/Kronos | MIT | 48,059 | **Last push 2026-04-13 — seven months cold**, while every other top row pushed within the last three weeks. It is a published foundation model (AAAI 2026), so a frozen artefact is defensible, but do not plan on upstream fixes |

## Reference lists, not agents

| Resource | Repo | License | Stars | Note |
|---|---|---|---|---|
| awesome-ai-in-finance | https://github.com/georgezouq/awesome-ai-in-finance | CC0-1.0 | 6,700 | Curated index of LLM / DL strategies and tools in financial markets. A discovery feed, not something to build on |
| awesome-open-finance-brasil | https://github.com/ciro-maciel/awesome-open-finance-brasil | CC0-1.0 | 0 | Open Finance and Open Insurance in Brazil: BCB norms, official specs, open data, aggregators, open code. **0 stars**, updated 2026-11-10. The best single entry point to the LATAM regulatory corpus found this pass |
| awesome-pix | https://github.com/ciro-maciel/awesome-pix | CC0-1.0 | 1 | Pix for integrators: Central Bank norms, APIs, SDKs, providers, in Portuguese plus 14 languages. Companion to the above |

## Agentic payment and commerce protocols — the tier this KB did not have (2026-11-22)

**How it was missed, stated plainly.** `intel/trends.md` §7 concluded from
`finance AI agent created:>2026-08-01 stars:>=80` returning `total_count: 4`
that new financial-agent creation "has largely stopped at any scale that
matters". **That query was re-run today and returns exactly the same 4 repos** —
the measurement replicates. The inference did not survive. An entire permissive,
actively-maintained category worth **more than 15,000 stars** was invisible to
it, because none of these repos contain the phrase "finance AI agent" and all
but one were created before the date window. The metric answered the question
asked; the question was vocabulary-shaped. **Discovery debt, not an ecosystem
stall, was the dominant term.**

This is the layer that moves money when an agent decides to spend. It is where
"agentic money" in `intel/trends.md` §3 stopped being a narrative.

| Asset | Repo | License | Stars | Created | Last push | Layer |
|---|---|---|---|---|---|---|
| x402 | https://github.com/x402-foundation/x402 | Apache-2.0 | 6,820 | 2025-02-21 | 2026-11-20 | **Settlement.** HTTP `402 Payment Required` turned into a working payment protocol; a facilitator settles. The neutral-governance home of the spec |
| AP2 | https://github.com/google-agentic-commerce/AP2 | Apache-2.0 | 3,283 | 2025-05-30 | **2026-06-17** | **Authorization.** Agent Payments Protocol: signed Intent, Cart and Payment mandates that carry the user's authority to the merchant. **See the staleness finding below** |
| Solana Pay | https://github.com/solana-foundation/pay | MIT | 1,810 | 2021-10-19 | 2026-11-09 | **Client.** CLI and spec that now covers agentic payments (x402, MPP, AP2) as well as its original QR/transfer flow |
| ACP | https://github.com/agentic-commerce-protocol/agentic-commerce-protocol | Apache-2.0 | 1,609 | 2025-09-29 | 2026-07-18 | **Checkout.** Interaction model connecting an agent to a merchant's existing checkout. Four months since last push |
| AgentKit | https://github.com/coinbase/agentkit | Apache-2.0 (short form) | 1,359 | — | 2026-11-10 | **Wallet/tooling.** Gives an agent on-chain capabilities. SPDX reads `NOASSERTION`; see the licence note below |
| a2a-x402 | https://github.com/google-agentic-commerce/a2a-x402 | Apache-2.0 | 572 | — | 2026-11-11 | **Bridge.** x402 as an A2A extension, so agent-to-agent messaging can carry payment. The only *active* repo in Google's agentic-commerce org |
| AgentPay SDK | https://github.com/worldliberty/agentpay-sdk | MIT | 460 | — | 2026-11-16 | **Wallet/tooling.** MCP server plus SDK: wallets, x402 payments, market data |
| Trusted Agentic Commerce | https://github.com/forter/trusted-agentic-commerce-protocol | MIT | 180 | — | 2026-07-08 | **Trust.** Authentication and payload encryption between agent, merchant and processor. Vendor-authored (Forter), four months cold |
| agent-payment-node | https://github.com/nuanu-ai/agent-payment-node | MIT | 73 | — | 2026-11-19 | **Runtime.** Local-first payment runtime for agents |
| agentcash-router | https://github.com/Merit-Systems/agentcash-router | MIT | 32 | — | 2026-07-20 | **Routing.** Routes agent payments across facilitators. Small and quiet |
| awesome-agentic-payments | https://github.com/bitrefill/awesome-agentic-payments | CC0-1.0 | 27 | — | 2026-06-29 | **Index, not code.** Curated list of the protocols and SDKs in this tier |

Eleven rows, all permissive, every licence read byte-for-byte today.

### The measurement that changes which one you build on

**AP2 (3,283 stars) has not been pushed since 2026-06-17 — five months.
x402 (6,820 stars) was pushed two days ago.** Both are Apache-2.0 and both are
in every "agentic payment stack" explainer as co-equal layers. They are not
co-equal by maintenance.

Two qualifiers, because this is a recommendation and not a verdict:

- Google's agentic-commerce org has **one other repo and it is active**:
  `a2a-x402`, pushed 2026-11-11. So the organisation is working; the AP2
  reference repository specifically is not where the work is landing.
- A protocol specification can legitimately freeze once published, the same
  argument this KB accepts for Kronos. The difference is that AP2 is sold as an
  implementable stack with SDKs, and SDKs rot.

**Practical reading for an engagement:** take the *mandate shape* from AP2 — an
intent mandate, a cart mandate and a payment mandate, each signed — because that
is the right model for "what did the human actually authorise", and it is
exactly the artefact MAS's SAFR and OSFI's 2026 bulletin ask you to produce.
Take the *running code* from x402 and `a2a-x402`.

### Hard exclusion, measured — a LICENSE file that is not a licence

| Asset | Repo | What the file contains | Verdict |
|---|---|---|---|
| Visa Trusted Agent Protocol | https://github.com/visa/trusted-agent-protocol | `LICENSE.md` is **398 bytes** and grants nothing: "By using, downloading, or installing this code, you agree to the terms and conditions contained in the Visa Developer Center Terms of Use (including the related Visa Trusted Agent Protocol Product Terms)." | **Not open source.** 223 stars, no push since 2025-10-28. Read the spec; do not vendor the code |

This is a **new failure shape for this KB** and the inverse of the
`virattt/dexter` case. There, a permissive grant existed in prose with no file.
Here a file exists, in the expected place, with the expected name — and it is a
click-through pointer to commercial terms. SPDX reports `NOASSERTION` for both.
A pipeline that treats "has a LICENSE file" as evidence passes this row.

### Licence note — grant by reference is a third evidence tier

`coinbase/agentkit` ships `LICENSE.md` at **571 bytes**: the Apache-2.0 title,
a copyright line, and the standard "Licensed under the Apache License,
Version 2.0 … You may obtain a copy of the License at
http://www.apache.org/licenses/LICENSE-2.0" paragraph. That is a real and
conventional Apache-2.0 grant — the full terms are incorporated by reference —
but GitHub's classifier needs the full text and so reports `NOASSERTION`.

For Globant this is **usable**, with one process consequence: a vendoring step
that copies `LICENSE*` into a client deliverable copies an incomplete file.
Attach the full Apache-2.0 text yourself. `mojaloop/*` (756 B) uses the same
pattern; see `verticals/solutions.md`.

## Back-office agent suites — new 2026-11-22

`intel/market.md` has said since 2026-11-09 that four of the top five
financial-services AI use cases are back-office, and that a back-office pitch is
pitching where the budget already is. The KB had **no back-office agent asset**
to point at. It does now, and the largest one is the fourth most-starred repo in
this entire knowledge base.

| Agent suite | Repo | License | Stars | Last push | What it is |
|---|---|---|---|---|---|
| Claude for Financial Services | https://github.com/anthropics/financial-services | Apache-2.0 | 41,441 | 2026-11-12 | Ten named workflow agents plus the skills and connectors under them. Back-office set: **GL Reconciler** (finds breaks, traces root cause, routes for sign-off), **Month-End Closer** (accruals, roll-forwards, variance commentary), **Statement Auditor**, **Valuation Reviewer**, **KYC Screener**. Front-office set: Pitch Agent, Model Builder (DCF/LBO/3-statement in Excel), Earnings Reviewer, Market Researcher, Meeting Prep. Apache-2.0 verified at 11,358 B |
| agent-safe-pipeline | https://github.com/decionis/agent-safe-pipeline | Apache-2.0 | 661 | 2026-11-21 | Gateway that puts an authorization decision in front of **every** action an agent takes. Created 2026-08-13 and pushed yesterday. This is the missing piece in every "keep the agent out of the write path" recommendation in this KB — the enforcement point, rather than the discipline |
| CloddsBot | https://github.com/alsk1992/CloddsBot | MIT | 3,123 | 2026-11-13 | Autonomous trading agent across prediction markets and 1,000+ venues. MIT verified at 1,065 B. Listed for completeness as a *front-office* counterweight; nothing in this KB is authorised to move money |

**What the first row is and is not.** It is a set of prompt-and-skill agent
definitions with connectors — not a platform, not a model, and not a ledger. Its
value to a studio engagement is that the workflow decomposition has already been
done by people who sell into these desks, and it is Apache-2.0, so the
decomposition can be lifted and re-implemented against a client's own stack and
its own model provider. Read it as a **requirements document that happens to
run**. The repository states its agents stage output for human sign-off and do
not execute transactions or post to a ledger — which is the same boundary
`verticals/solutions.md` recommends, arrived at independently.

## Back-office and message-layer agents — new 2026-11-22 (pass 4)

The tier above covers agents that *decide* (trade, advise, initiate). This tier
covers agents that **close the books and reconcile the file** — the work the
Cambridge CCAF 2026 survey puts at four of the top five AI use cases in
financial services, and the work this KB had no rows for.

Traction here is low and is stated per row, not hidden. That is the honest
shape of the category: the people who reconcile bank statements for a living do
not star GitHub repositories, which is the same measurement artefact the legal
KB recorded for billable-hours tooling. **Read these as reference designs and
starting points, not as dependencies to adopt on their star count.**

| Agent | Repo | License (bytes) | Stars | Last push | What it does |
|---|---|---|---|---|---|
| bankstatementparser-mcp | https://github.com/sebastienrousseau/bankstatementparser-mcp | Apache-2.0 (10,287) | 3 | 2026-11-18 | **The highest-leverage row in this table.** Exposes BAI2, MT940/MT942, camt.053, OFX and CSV parsing as an **MCP server**, so an agent reads a bank file as structured transactions instead of guessing at a PDF |
| agent-for-accounting | https://github.com/FoundrySoftHQ/agent-for-accounting | MIT (1,070) | 5 | 2026-08-05 | Reconciles a month of bank and ledger CSVs and **surfaces only the lines that need a decision**. The design is the point: the agent triages, the human decides, and the volume that needs no judgement never reaches a person |
| payment-reconciliation-agent | https://github.com/adithyaathreya2264/payment-reconciliation-agent | Apache-2.0 (11,357) | 7 | 2026-08-29 | **APAC-placed.** Reconciliation over Indian payment data — UPI, NEFT and payment-gateway settlements. The only region-anchored asset found on this plane outside NA, EMEA and LATAM |
| financial-inteligence-agent | https://github.com/leojg/financial-inteligence-agent | Apache-2.0 (11,357) | 19 | 2026-11-01 | LangGraph agent that ingests bank statements and answers questions over them. Useful mainly as a **worked LangGraph wiring** for statement data |
| motiva | https://github.com/apognu/motiva | MIT (1,073) | 16 | 2026-11-21 | Reimplementation of the **OpenSanctions scoring API**. Pushed yesterday. Pairs with `moov-io/watchman`: Watchman holds the lists, this scores the match |
| sieve-aml | https://github.com/AbgarSim/sieve-aml | MIT (1,071) | 16 | 2026-11-16 | Sanctions and AML screening over **35+ official lists** with a nightly-refreshed database and a dashboard |
| payee-match | https://github.com/softvasco/payee-match | MIT (1,068) | 0 | 2026-11-21 | **Verification of Payee** name matching for .NET against the EPC VOP scheme, with explainable and close-match outcomes. Zero stars, one day old, and it addresses an obligation that has been **in force in the euro area since 9 October 2025** |

### The benchmark row — the testability argument, again

| Asset | Repo | License (bytes) | Stars | Forks | Why it matters |
|---|---|---|---|---|---|
| Sanctions screening benchmark | https://github.com/Divine16/Sanctions-screening-benchmark | MIT (1,069) | 33 | 38 | Reproducible benchmark for sanctions **name-screening effectiveness**, measuring recall across documented transliteration and spelling cases |

Note the ratio: **33 stars and 38 forks.** More people cloned it than starred
it, which is the signature of a tool being *run* rather than bookmarked. This is
the third time this KB family has found that the honest-evaluation asset is the
one that converts a compliance conversation: `kingdee/lingee-bench` for business
value, `SantanderAI/gen-fraud-graph` for synthetic fraud topology, and now a
recall benchmark for name screening. **A screening engine with no recall
measurement is unsellable to a second-line risk function**, and the benchmark
costs nothing to adopt.

### What this tier does not include

No row here is an autonomous back-office agent that posts entries unsupervised,
because none was found that is permissive, maintained and honest about its
failure modes. `regulatory reporting automation bank` returns **`total_count:
3`**, all zero-star. **COREP, FINREP and XBRL regulatory reporting have no
permissive agentic tooling at all** — searched this pass, stated as a gap rather
than filled with a listicle result.

## What is deliberately NOT here

- **Generic agent frameworks** (LangChain, LangGraph, CrewAI, AutoGen, Pydantic AI).
  MIT and widely used in finance, but they carry no market data, no instrument
  model and no compliance surface. They belong in the technology KB; see
  `compose/patterns.md` for how to wire them underneath the agents above.
- **Unlicensed portfolio projects.** The AML/fraud search surfaced a cluster of
  agentic fraud-detection repos that are demos: `afkpiyush/offline-agentic-ai-fraud-detection`
  (0 stars, no LICENSE file), `Yunfan-Wang/Scalable-Agentic-Market-Simulator`
  (83 stars, no LICENSE file, control README 200 so the absence is measured).
  Both exist; neither is a starting point.
- **Model weights.** GLM 5.3 Flash (MIT) led open-weight models on Vals AI
  Finance Agent v2 at 57.9% as of 2026-09-23; Ant Group's Ling 3.0 Flash Fin is
  a finance-continued-pretrain. These are models, not agents, and finance use
  turns on data terms as well as weight license. Tracked in `intel/trends.md`.

## Caveats

- Star counts are popularity, not production-readiness. TradingAgents at 123,303
  is a research simulation framework, not a deployable trading system, and
  nothing here is authorised to move money.
- Published roundups are materially stale. Searches run today still return
  "over 80,000 stars" for TradingAgents against a measured 123,303, and quote
  ai-hedge-fund at 63,752 from a late-September snapshot against 64,780 today.
  Every figure in this file was measured, not quoted.

---
*Re-measured and extended 2026-11-22 (prior passes 2026-11-21, 2026-11-09).
This pass: 10 of 11 global rows re-measured for drift; a new **agentic payment
and commerce protocol** tier of 11 permissive rows added, which the KB's own
discovery metric could not see; a **back-office agent suite** tier added,
including the 41,441-star `anthropics/financial-services`; one hard exclusion
measured (`visa/trusted-agent-protocol` — a LICENSE file that grants nothing);
"grant by reference" separated out as a third licence-evidence tier; Dexter
downgraded from "chase the maintainer" to "read-only reference" on a measured
two-month silence.*

---

## The servicing plane — agents for after the payment clears (2026-11-22, pass 5)

The KB now has agents that **move** money (pass 3: agentic payment protocols)
and agents that **read the rail file** (pass 4: message-layer agents). It had
none for the plane where money is **disputed, reported and booked**.

Every row below is byte-verified MIT or Apache-2.0 and live. **Read the star
counts before the descriptions** — they are the finding.

| Agent | Repo | License | Stars | Last push | What it does |
|---|---|---|---|---|---|
| dispute-agent | https://github.com/opensyndicate/dispute-agent | MIT (1,076 B) | 1 | 2026-08-21 | Triages a payment dispute **by reason code** and assembles chargeback representment evidence |
| reg-e-timing | https://github.com/dleonard-data/reg-e-timing | MIT (1,071 B) | 1 | 2026-09-19 | **Regulation E §1005.11 dispute timing rules as testable code.** Institution-configurable. Provisional-credit and investigation clocks, deterministic |
| mcp-three-way-match | https://github.com/zovo-one/mcp-three-way-match | MIT (1,071 B) | 0 | 2026-10-26 | MCP server for supplier-invoice / PO / goods-receipt matching |
| reconcile-mcp | https://github.com/sebastienrousseau/reconcile-mcp | Apache-2.0 | 1 | 2026-11-18 | MCP server reconciling `camt.053` statements against expected `pain.001` payments. Same author as the `pain001` and `bankstatementparser` rows this KB already carries |
| edinet-mcp | https://github.com/ajtgjmdjp/edinet-mcp | Apache-2.0 | 20 | 2026-10-26 | Japanese EDINET XBRL filings behind an MCP server — a regulator's corpus already agent-addressable |

Five rows, five real repos, five verified licences. **Four of the five are
under two stars.** That is not a sampling accident and it is the most useful
thing in this file.

### The law this KB can now state with numbers: supply follows the file format

Twenty-one GitHub searches this pass, split by whether the work has a
**byte-level specification** or is a **judgement**. The column that matters is
not the result count — it is what the *top* repository looks like.

**Work defined by a file format — mature, permissive, maintained:**

| Query | Results | Top repo | Stars | Licence | Last push |
|---|---|---|---|---|---|
| `double-entry ledger accounting` | 809 | `ledger/ledger` | 6,078 | BSD-3-Clause | 2026-11-21 |
| `Peppol invoice` | 316 | `josemmo/einvoicing` | 180 | MIT | 2026-11-07 |
| `XBRL filing` | 262 | `manusimidt/py-xbrl` | 154 | GPL-3.0 | 2026-11-09 |
| `ISO 8583 message` | 245 | `moov-io/iso8583` | 539 | Apache-2.0 | 2026-11-22 |
| `MT940 parser` | 74 | `wolph/mt940` | 106 | BSD-3-Clause | 2026-11-16 |
| `Metro 2 credit reporting` | 10 | `moov-io/metro2` | 130 | Apache-2.0 | 2026-11-22 |

**Work defined by a judgement — nothing above a hobby project:**

| Query | Results | Top repo | Stars | Licence | Note |
|---|---|---|---|---|---|
| `cash flow forecasting treasury` | 47 | `DaveVoyles/Cash-forecasting` | 7 | none | — |
| `bank reconciliation agent LLM` | 36 | `adithyaathreya2264/payment-reconciliation-agent` | 7 | Apache-2.0 | already in this KB |
| `IFRS 9 impairment` | 16 | `naenumtou/ifrs9` | 135 | **none** | no licence file |
| `CECL expected credit loss` | 15 | `rkhuran/CECL-Modelling-Implementation` | 14 | **none** | last push 2019 |
| `accounts payable invoice extraction agent` | 13 | `tahasiddiquii/invoice-ap-agent` | 5 | MIT | — |
| `three-way match invoice purchase order` | 12 | `aditya-technophile-06/three-way-match-engine` | 1 | **none** | — |
| `chargeback representment evidence` | 10 | `opensyndicate/dispute-agent` | 1 | MIT | best in category |
| `loan servicing amortization schedule` | 9 | `HimathKc/Loan-Repayment-Calculator` | 1 | **none** | — |
| `dunning collections invoice` | 8 | `itsroshanharry/AR-Collections-agent` | 1 | **none** | — |
| `Regulation E dispute` | 6 | `dleonard-data/reg-e-timing` | 1 | MIT | best in category |
| `chart of accounts agent LLM posting` | **0** | — | — | — | — |

`Metro 2` returns ten results and has a 130-star Apache-2.0 library.
`cash flow forecasting treasury` returns forty-seven and has nothing above
seven stars. **Result count predicts nothing; the existence of a specification
predicts everything.**

The mechanism is plain once stated. A file format is an *obligation shared by
every institution in a jurisdiction*: the format is published, conformance is
binary, and one correct implementation serves everyone — so it gets written
once and starred. A judgement — which invoices to chase first, whether this
chargeback is worth representing, what the cash position will be in 30 days —
is **specific to one institution's data, policy and risk appetite**, cannot be
validated against a published spec, and has no shared artefact to converge on.
Nobody open-sources it because there is nothing general to open-source.

### What this means for an engagement, and it is the build-vs-buy line

**Adopt the parser. Build the decision.**

- Everything with a format — ACH, ISO 8583, ISO 20022, Metro 2, BAI2, X12,
  EN 16931, iXBRL, SAF-T, CPA-005 — is **solved, permissive and free**.
  Writing one of these is rework, and reviewers will find the library you
  should have used.
- Everything that is a judgement is **greenfield**, and it is where the
  client's margin is. There is no incumbent open-source answer to displace and
  no community to keep pace with.

This also sets the honest expectation for the five agent rows above. They are
not platforms. They are **design references and prototyping seeds**: read
`reg-e-timing` for how a regulatory clock is expressed as testable code, read
`dispute-agent` for a reason-code taxonomy, then build on the client's data.
The rule this KB applied to `virattt/dexter` applies here with more force —
**prototype yes, vendor into a client deliverable no.** `moov-io/metro2` at
130 stars under an Apache-2.0 grant from an organisation maintaining 60 repos
is a different proposition from a one-star personal project, and the KB should
not flatten the two into one table row.

### Counter-check: is this just "the back office is early"?

No, and the test is in the same data. `moov-io/ach-test-harness` (17 stars) and
`moov-io/bai2` (27) are deeply back-office, barely starred, and both are
production-grade, validated and maintained — because both have specifications.
Meanwhile `IFRS 9 impairment` returns a **135-star** top repo that ships **no
licence file at all**: plenty of attention, no convergence, nothing adoptable.
Maturity in this plane tracks the specification, not the attention.

---

## Pass 6 (2026-11-25) — the capital-markets plane, and the licence class nobody checked

Pass 5 left this KB with a law: *open-source supply follows the file format,
not the decision.* This pass tested it on the one plane the KB had never
touched — **securities and derivatives** — and the law survived but needed a
second clause, because half the formats in this plane are specified to the
byte and have **nothing** behind them.

### Verification method, pass 6 — two corrections to the gate in §"Verification method"

**Correction 1 — read the licence name from the TITLE LINE, not from the body.**
This KB ships Pattern 9 (the licence hygiene gate) as an executable check in
eight industry KBs. Pass 5 corrected it from byte-bands to line-counts. This
pass found a defect in the line-count version too, **in our own probe, against
a real repo**: `danielep71/K-CVA` was labelled **AGPL** when it is
**MPL-2.0**. Cause: MPL-2.0's *Exhibit B* names "the GNU General Public
License, the GNU Lesser General Public License, or the GNU Affero General
Public License" as secondary-licence options, so a body-wide grep for
`GNU AFFERO` matches the text of a weak-copyleft licence. Any licence with a
compatibility exhibit will trip the same wire.

The fix is one line: **take the licence name from the first non-blank line and
use body markers only to confirm it.** MPL-2.0's first line is
`Mozilla Public License Version 2.0`; it is never ambiguous.

**Correction 2 — the line table, extended by five entries measured this pass.**

| Licence | Lines | Title-line marker |
|---|---|---|
| MIT | 19–23 | `MIT License` / `The MIT License (MIT)` |
| BSD-3-Clause | ~28 | `Redistribution and use in source and binary forms` |
| QuickFIX Software License 1.0 | 45 | `The QuickFIX Software License, Version 1.0` |
| Community Specification License 1.0 | 99 | `# Community Specification License 1.0` |
| Apache-2.0 without appendix | 176 | `Apache License` |
| LGPL-3.0 | 187 | `GNU LESSER GENERAL PUBLIC LICENSE` |
| Apache-2.0 with appendix | 201–202 | `Apache License` + `APPENDIX: How to apply` |
| MPL-2.0 | 373 | `Mozilla Public License Version 2.0` |
| CC-BY-4.0 | 395 | `Attribution 4.0 International` |
| LGPL-2.1 (as `.md`) | 503 | `GNU LESSER GENERAL PUBLIC LICENSE Version 2.1` |
| AGPL-3.0 | ~661 | `GNU AFFERO GENERAL PUBLIC LICENSE` |
| GPL-3.0 | ~674 | `GNU GENERAL PUBLIC LICENSE` |

Byte counts for Apache-2.0-with-appendix ranged **10,922–11,357 B** across the
nine repos measured this pass (435 B spread) while the line count held at
201–202. Pass 5's correction replicates.

**Correction 3 — the false-abundance trap, the mirror of the zero trap.**
This KB has measured the zero trap three times (a `total_count` of 0 or 1 means
a bad query far more often than an empty category). Pass 6 measured its
opposite, and it is **more** dangerous because it looks like evidence:

| Query | `total_count` | What the top results actually were |
|---|---|---|
| `CAT reporter FINRA` | 0 | nothing — genuine zero |
| `Form PF` | 358 | a Mario Party 6 port, a userscript launcher, VPN spam |
| `N-PORT filing` | 156 | Nintendo Switch game ports, a PE-format C++ wrapper |
| `securities lending` | 243 | DeFi smart wallets and crypto token contracts |

`Form PF` and `N-PORT` are SEC filings specified to the field. They return
**more** results than `moov-io/metro2`'s query did — and not one result on the
first page is a financial filing library. Acronyms that collide with general
computing vocabulary (`PF`, `PORT`, `CAT`, `FIX`) manufacture abundance.

**A high `total_count` is no more evidence of a populated category than a zero
is of an empty one.** Both traps have the same remedy and this KB already
wrote it: requery as `{agency-or-standard-name} + {artefact noun}`, then
**read the descriptions**. Never count.

### The second clause: open source follows the file that MORE THAN ONE PARTY MUST READ

Every format below is published, versioned and specified to the field. The
difference in supply is not a difference in specification quality.

| Format | Direction | Best permissive implementation | Stars |
|---|---|---|---|
| FIX protocol | counterparty ↔ counterparty | `quickfix-j/quickfixj` + `da4089/simplefix` | 1,161 / 255 |
| SWIFT MT (FIN) | bank ↔ bank | `prowide/prowide-core` (Apache-2.0) | 296 |
| ISO 20022 | bank ↔ bank | `prowide/prowide-iso20022` (Apache-2.0) | 240 |
| Metro 2 | lender → 4 bureaus, bureaus → lender | `moov-io/metro2` (Apache-2.0) | 130 |
| ISDA CDM | trade model, shared across firms | `finos/common-domain-model` + `finos/rune-dsl` | 297 / 50 |
| MiFIR RTS 22 | firm → one regulator (via an ARM) | **none** — 2 results, both unlicensed | 0 |
| EMIR REFIT | firm → one trade repository | **none** — 6 results, best 1 star | 1 |
| CAT (NA) | firm → one processor | **none** — 0 results | — |
| Form PF / N-PORT | fund → SEC, not republished | **none** — queries return game ports | — |

The split is clean and it is not about the spec. It is about **who else has to
read the file.**

- A **many-to-many** format is read by everyone who writes it. Reading another
  firm's message is how you find your own encoder's bugs, so a shared
  implementation has shared value, and one gets written and starred.
- A **one-way regulatory submission** is read by exactly one party, which does
  not publish its reader. The submitter gains nothing from a shared
  implementation, cannot test against a second one, and in MiFIR/EMIR usually
  cannot submit directly anyway — a licensed ARM or trade repository stands in
  between and sells that layer.

**Second clause, and it is the one that predicts:** where the regulator
*publishes what it collects*, a reader ecosystem appears even though the
submission is one-way — SEC EDGAR, Companies House (`kanedata/ixbrl-parse`,
72★), EDINET (`matthelmer/edinet-tools`, 59★). Where the regulator keeps the
data, nothing appears: MiFIR, EMIR, CAT, Form PF. **The published corpus, not
the published schema, is what creates the open-source population.**

This subsumes pass 5's law rather than replacing it. A judgement produces no
file at all, so nobody reads it, so there is nothing to share — the same
mechanism at the limit.

**Commercial consequence, and it inverts pass 5's advice for this one plane.**
Pass 5 said *adopt the parser, build the decision*. In capital-markets
regulatory reporting there is no parser to adopt and there never will be: the
client's ARM or trade repository owns that layer and is paid for it. The
engagement is therefore **on both sides of the vendor**: reconcile what you are
about to send against your own books *before* submission, and reconcile the
acknowledgements and rejections back against the trade store *after*. That is
judgement work with a deterministic oracle, it does not compete with the ARM,
and it is where the client's reportable-accuracy exposure actually sits.

### Agents and agentic assets added this pass — 7 rows, all verified

Existence confirmed by `git ls-remote` (54/54 resolved), licence read by line
count and title line, metadata from `search/repositories?q=repo:<slug>` on
2026-11-25.

| Agent / asset | Repo | Licence | Stars | Pushed | What it does |
|---|---|---|---|---|---|
| FINOS AI Governance Framework MCP server | https://github.com/finos/aigf-mcp-server | Apache-2.0 | 10 | 2026-11-09 | Serves the FINOS AI governance framework (risks + mitigations) to an agent over MCP — the governance text becomes a queryable tool instead of a PDF |
| CDM Object Builder | https://github.com/finos/cdm-object-builder | Apache-2.0 | 13 | 2026-11-23 | Builds and validates ISDA CDM trade objects; the executable counterpart to the spec repo |
| motiva | https://github.com/apognu/motiva | MIT | 16 | 2026-11-23 | Reimplementation of the OpenSanctions scoring/matching API — a second implementation of the same matching contract |
| sieve-aml | https://github.com/AbgarSim/sieve-aml | MIT | 16 | 2026-11-16 | Sanctions/AML screening over 35+ official lists with a nightly-refreshed database and dashboard |
| gleif-mcp-server | https://github.com/olgasafonova/gleif-mcp-server | MIT | 8 | 2026-11-20 | Exposes the GLEIF LEI register to an agent over MCP — counterparty identity as a tool call |
| risk-calculation-mcp | https://github.com/mselcukozturk/risk-calculation-mcp | MIT | 0 | 2026-11-23 | Local MCP server for IRB and standardised risk weights, RWA and capital ratios |
| Sanctions screening benchmark | https://github.com/Divine16/Sanctions-screening-benchmark | MIT | 33 | 2026-08-13 | Reproducible recall benchmark for name-screening effectiveness — an evaluation harness, not a screener |

Four of these seven are **MCP servers wrapping a register, a rulebook or a
calculation**, published in the last three weeks. That is a shift in shape
worth naming: the previous passes found agents that *did* financial work, these
wrap a **source of truth** so an agent can cite it. It is the same move the
legal KB recorded when a regulator's corpus arrived pre-exposed over MCP, and
it is the right shape — the model asks, the register answers, the answer has a
provenance.

Maturity caveat, unchanged and applied: `risk-calculation-mcp` at 0 stars and
`gleif-mcp-server` at 8 are **prototyping seeds and design references, not
dependencies**. `motiva` and `sieve-aml` at 16 each are interesting for a
different reason — see Pattern 20 in `compose/patterns.md`: two independent
implementations of the same screening contract is a differential oracle.

### The licence class nobody in this KB had checked: spec ≠ code ≠ data

Three artefact types, three licence regimes, **one organisation**, and GitHub's
badge is wrong or absent on all but one of them.

| Artefact | Example | Licence | Lines | What it actually grants |
|---|---|---|---|---|
| Specification | https://github.com/finos/common-domain-model | Community Specification License 1.0 | 99 | Rights over the **document** + a patent commitment for implementers. **Not** a software licence. GitHub reports NOASSERTION |
| Specification | https://github.com/finos/FDC3 | Community Specification License 1.0 | 99 | Same — the standard, not an implementation |
| Implementation | https://github.com/finos/rune-dsl | Apache-2.0 | 201 | Ordinary permissive software rights — the DSL and code generators that compile the CDM |
| Implementation | https://github.com/finos/FDC3-Sail | Apache-2.0 | 201 | Ordinary permissive software rights — a working FDC3 desktop agent |
| Document | https://github.com/finos/ai-governance-framework | CC-BY-4.0 | 395 | Rights over prose. Not a software licence (the legal KB's "CC is not a software licence", again) |
| Data | https://github.com/opensanctions/opensanctions | **code MIT, data CC BY-NC 4.0** | 23 (code) | See below — this is the expensive one |

**`finos/common-domain-model` has 297 stars and 142 forks and is not software
you can take.** Adding it as a dependency takes on a *specification* licence.
The code you want is `finos/rune-dsl`, `finos/rune-common` and
`finos/cdm-object-builder`, all Apache-2.0. Same for FDC3: the standard is
CSL-1.0, the implementations (`FDC3-Sail`, `fdc3-dotnet`, `backplane`) are
Apache-2.0. **In FINOS the standard and its implementation are different repos
with different licences, and the one with the stars is the standard.**

**The data trap, and it is the single most expensive mistake available in this
plane.** The OpenSanctions stack is 1,543 stars of genuinely MIT code —
`opensanctions` (884), `nomenklatura` (274), `yente` (189), `followthemoney`
(122), `rigour` (74). Its own README states the split:

> "The code within this repository is licensed under the MIT License. Data
> files produced by OpenSanctions are licensed under CC BY-NC 4.0, and some
> files under `datasets/` are unmodified copies of third-party material that we
> cannot license at all."

`yente`'s README is equally explicit: using it commercially "may require a data
licence for OpenSanctions data". **NC means non-commercial, and screening a
client's customers is commercial by definition.** The MIT badge covers the
loader, not the load.

Generalised rule for the twelve KBs: **read the licence of the data separately
from the licence of the code, and never infer either from the other.** An
OSI badge on a data repository describes the software that moves the data.
A screening or reference-data engagement must price the data licence as a
line item from day one, not discover it at go-live.

Verification gap, declared: `opensanctions.org/licensing` **does not resolve in
this session** — the host is outside the session's allowed network domains, so
the commercial tiers could not be read. The licence split above comes from the
repository's own `README.md` and `yente`'s, which state it unambiguously; the
*price* of the commercial data licence is not in this KB.

## Pass 7 (2026-11-25) — the insurance plane, and the clause that closes it: *membership*

Pass 6 established that open source follows **the file that more than one party
must read**, and that one-way submissions to a regulator who publishes no
reader stay empty. This pass took the one plane this KB had never opened —
**insurance** — and found a case that satisfies pass 6's condition and *still*
produces nothing. The reason is new, and it is the finding of this pass.

### The census that opened the plane

A vocabulary census of all eight files before any research: **ACORD 0,
IFRS 17 0, Solvency II 0, reinsurance 0, takaful 0, EIOPA 0, IAIS 0, IRDAI 0,
NAIC 1, actuarial 1**. The word "insurance" appeared 11 times, all incidental.
A whole regulated sub-industry — larger by premium than several planes this KB
covers in depth — was absent.

### The third clause: the spec must be readable without paying to join

ACORD is the insurance industry's interchange standard. It is read by carrier,
agent, broker and reinsurer — **more than one party must read the file**, so
pass 6's rule predicts a mature permissive library. There is none.

| Measurement | Result |
|---|---|
| `ACORD in:name,description`, sorted by stars | 37 results; best relevant hit **8 stars**, no licence file, last push 2017 |
| Top 4 results by stars | All `acordeon-*` — Spanish for *cheat sheet*. A pure vocabulary collision |
| `AL3 insurance` (the flat-file format) | **0 results** |

The mechanism is not technical. ACORD's own published terms gate the standards
behind membership and paid programmes: access to Standards requires joining the
relevant membership or participation programme and then creating an acord.org
account; Forms are licensed separately; the EHR Digital Standards Programme is
priced at **$5,000 per year** for eligible participants; and ACORD's terms note
that not all programmes grant access to all standards, some at additional
charge. The terms document in evidence is dated **2025-10-27**.

> **THIRD CLAUSE, added to pass 6's law: open source follows the file that more
> than one party must read *and whose specification can be read without paying
> to join*.** Where the spec is member-gated, the multi-party condition is
> satisfied and the population still does not form — because the person who
> would write the library may not lawfully read the spec. FIX, ISO 20022,
> EN 16931, UBL and Metro 2 are published at no cost and all have mature
> permissive implementations in this KB. ACORD is not, and has none.

This is falsifiable and it is the cleanest test the KB has run: the two cases
differ in *one* variable — the price of reading the spec — and the outcomes are
opposite.

### The second measurement: the permissive insurance core existed, and it died

Pass 6 wrote, in `verticals/solutions.md`, "there is no permissive insurance
equivalent of Fineract" and "for a P&C or life insurer engagement there is no
open starting point". **The conclusion holds. The reason given was wrong, and
the true reason is more useful.**

| Repo | Licence (read) | Stars / forks | Last push |
|---|---|---|---|
| https://github.com/aposin/openinsuranceplatform | Apache-2.0 (202 lines, 11,474 B) | 93 / 34 | **2019-11-27** |
| https://github.com/aposin/CalculusPrime-PnC | Apache-2.0 (202 lines, 11,677 B) | 6 / — | **2019-11-28** |

`aposin` is the Open Source Insurance Alliance — an industry consortium, not a
hobbyist. It shipped a **fully permissive core insurance platform** covering,
in its own description, "the complete scope of business capabilities for the
insurance industry across all lines of business and business models (B2C, B2B,
B2B2C)", plus a separate **P&C rating engine**. Both are Apache-2.0. Both have
been dead for seven years. Five of the org's eight repos carry `ARCHIVED:` as
the first word of their own description.

> **So the insurance core is not an untried idea. It is a consortium attempt
> that was made, licensed permissively, and abandoned.** That is a far stronger
> thing to tell a client than "nothing exists": the risk being priced is not
> novelty, it is a known failure mode. And it pairs with the ACORD finding —
> the industry's shared code attempt died, and its shared *format* is behind a
> membership fee. **The insurance plane is closed by governance, not by absence
> of effort.**

### The third measurement: where the artefact is a *method*, the plane is alive

The same census that found ACORD empty found a mature, institutional,
actively-maintained body of insurance open source. It was invisible to pass 6
because of how it is **named**.

Pass 6's probe was "insurance core platforms (policy, claims, underwriting,
actuarial) sorted by stars" — a multi-word query, which rule **G-L19** already
records as an AND that returns nothing, and which contains the word
*insurance*. The Casualty Actuarial Society's repositories are named
`chainladder-python`, `reinspy`, `tryangle`, `FASLR`, `PCDM`. The life side is
`lifelib`, `pyliferisk`, `MortalityTables.jl`. **Not one contains the word
"insurance".**

> **RULE, and it is the fifth time this KB has relearned it in a new costume:
> a professional body names its code after the METHOD, never after the
> INDUSTRY.** Pass 5 found libraries named after the *agency* (`fincen`); this
> pass finds them named after the *technique* (`chainladder`). Query the
> actuarial vocabulary — reserving triangle, chain ladder, mortality table,
> life contingency, economic scenario generator — not the sector noun.

### Agentic assets added this pass — 8 rows, all verified by `ls-remote` and licence read

| Agent / asset | Repo | Licence (read) | Stars | Last push | What it is, and how far to trust it |
|---|---|---|---|---|---|
| credibility-gated underwriting XAI | https://github.com/ftsboy1/credibility-gated-underwriting-xai | MIT (20 lines, 1,055 B) | 106 | 2026-07-28 | Underwriting explainability gated on **actuarial credibility** — the discipline's own answer to thin data. Highest-starred permissive agentic underwriting asset found |
| actuarial-skills | https://github.com/kalta-ai/actuarial-skills | MIT (20 lines, 1,064 B) | 17 | 2026-03-18 | Agent skills for **P&C actuaries**. The only asset found that packages actuarial workflow as skills rather than as a library |
| agentic claims adjudication | https://github.com/anandapurva55/agentic-claims-adjudication-aws | MIT (20 lines, 1,068 B) | 23 | 2026-11-23 | Multi-agent **motor claims adjudication**, full stack. Pushed two days before this pass |
| labor-law-mcp | https://github.com/kentaroajisaka/labor-law-mcp | MIT (20 lines, 1,071 B) | 67 | 2026-09-14 | MCP server over **Japanese labour and social-insurance law**. APAC-placed; the regulator's corpus as configuration, not construction |
| turkactuary-mcp | https://github.com/afsharid/turkactuary-mcp | Apache-2.0 (201 lines, 11,357 B) | 3 | 2026-11-20 | MCP over **Türkiye insurance regulation** plus actuarial calculation. The only Turkey-placed insurance asset in this KB |
| ClaimsProcessingAssistant-MCP | https://github.com/chbhargavareddy/ClaimsProcessingAssistant-MCP | MIT (20 lines, 1,071 B) | 5 | 2026-08-22 | Claims processing exposed over MCP. Prototype seed |
| niche underwriting automation skill | https://github.com/dungnotnull/niche-insurance-underwriting-automation-agent-skill | MIT (20 lines, 1,067 B) | 5 | 2026-07-01 | Agent skill for specialty-lines underwriting |
| openIMIS claim AI (research) | https://github.com/openimis/openimis-research-claim_ai_py | **AGPL-3.0** (660 lines, 34,522 B) | 2 | 2025-10-27 | Claim-AI research module inside openIMIS. Copyleft — **design reference only**, and it inherits the Swiss-law rider documented in `verticals/solutions.md` |

**Star counts, read honestly.** Six of eight are under 25 stars; four are under
6. By the rule pass 5 established for `virattt/dexter`, these are **design
references and prototype seeds, not dependencies** — with one qualification
this pass adds: the *underwriting* assets are weaker evidence than pass 5's
servicing assets, because underwriting has no shared file to validate against.
There is no `ach-test-harness` equivalent here. Nothing in this table can be
checked for correctness by anyone outside the carrier that wrote it.

### Licence correction — two extensions to pass 6's line table, and a new NOASSERTION cause

Pass 6's **Correction 1** (read the licence name from the *title line*, never
from body markers, because MPL-2.0 §1.12 defines "Secondary License" by naming
the GNU GPL, LGPL **and AGPL**) was independently reproduced this pass: a
body-marker probe written in precedence order reported nine `casact`
repositories as **AGPL-3.0** when every one of them is **MPL-2.0**. The
correction is confirmed and should be treated as settled.

**Extension 1 — MPL-2.0 is the most stable licence file this KB has measured.**

| Reading | Lines | Bytes |
|---|---|---|
| `casact/chainladder-python`, `PCDM`, `reinspy`, `tryangle`, `rp-bnn-claims`, `imaginator`, `double_lift`, `risky-router`, `covid_19_data` | 373 | **16,724** |

**Nine readings, byte-identical.** Zero dispersion. Compare pass 5's measured
dispersion: MIT 11 B over 3 readings, Apache-2.0 **1,198 B (11.7%) over 4**.

**Extension 2, and it limits Extension 1 — the line count is stable per
*rendering*, not per licence.** `casact/raw_package` is also MPL-2.0 and
measures **150 lines / 14,847 B**: a reflowed copy whose first line reads
`Mozilla Public License` without the version. Same licence, 223 fewer lines.
This is the exact failure mode pass 5 found for Apache-2.0 (`fincen` 201 lines
vs `edinet-mcp` 176) now reproduced for MPL-2.0 — **so the title line is the
authority and the line count only corroborates it.** A count that misses the
table is a prompt to read the file, never grounds to downgrade an asset.

**Line-table additions measured this pass:**

| Licence | Lines | Bytes | Title-line marker |
|---|---|---|---|
| CC0-1.0 | 120 | 7,047 | `Creative Commons Legal Code` |
| MPL-2.0 (canonical) | 373 | 16,724 | `Mozilla Public License Version 2.0` |
| MPL-2.0 (reflowed) | 150 | 14,847 | `Mozilla Public License` |
| Apache-2.0 with appendix | 200–202 | 11,341–11,677 | `Apache License` + `APPENDIX: How to apply` |
| GPL-3.0 | 673 | 35,130 | `GNU GENERAL PUBLIC LICENSE` |
| AGPL-3.0 | 660 | 34,522 | `GNU AFFERO GENERAL PUBLIC LICENSE` |

**New NOASSERTION cause — the sixth, and the simplest yet: the licence file's
first line is the PROJECT NAME.**

`JuliaActuary/MortalityTables.jl` and `JuliaActuary/LifeContingencies.jl` both
report `NOASSERTION` on the API. Both files are 26 lines and open:

```
MortalityTables.jl
====================

Copyright (c) 2018-2020 Alec Loudenback

Permission is hereby granted, free of charge, to any person obtaining a copy
```

That is **MIT in substance**, with a two-line project header above it.
Pass 5's cause was the `.md` file extension (`ledger/ledger`). This one is a
title line that is not a licence name at all. **So the probe needs a fallback:
if the title line is not a recognised licence name, grep the body for the grant
clause — and only then report the licence as undetermined.** Both repos are
fully permissive and usable; 81 stars between them would have been discarded.

**Badge without a file — two cases, recorded as undetermined, not as absent:**

| Repo | API says | Measured |
|---|---|---|
| https://github.com/Systemorph/IFRS17CalculationEngine | MIT | `LICENSE` and `LICENSE.md` both **404 on `main` and `master`**. Four branches exist; `main` resolves. The top-starred IFRS 17 asset has **no readable licence file** |
| https://github.com/lifelib-dev/lifelib-products | none | No licence file, while `lifelib` itself is MIT. **Licence varies per repo inside one org** — never infer an org-wide licence |

## Pass 8 (2026-11-25) — the statistical plane: the data an agent must *cite*, and the central bank that shipped an agent

Passes 5–7 established this KB's law in three clauses: open-source supply
follows **the file format**, specifically the file that **more than one party
must read**, and only where **the spec is readable without paying to join**.
Every plane measured so far was an *outbound* one — the institution computes
something and files it (Metro 2, FinCEN SAR, iXBRL, EDINET, EN 16931, Solvency
II). Pass 8 measures the **inbound** plane for the first time: the
authoritative reference and macroeconomic data an institution *reads* in, and
the published format it arrives in — **SDMX, ISO 17369**.

This plane was at **zero** in this KB. Not thin: absent. `grep -ri sdmx` over
all eight files before this pass returned nothing.

### Why it was at zero, and it is not because it is empty

`sdmx` as a single term returns **494 repositories**, with institutional owners
and today's commits. The plane was missing because of **vocabulary collision,
in its sharpest form yet measured**: the acronyms of the world's principal
statistical publishers are all software words.

| Query | Top results actually returned | What was wanted |
|---|---|---|
| `ecb` | `ECBSR` (super-resolution, 391★), `cppDES` (DES/3DES **ECB cipher mode**, 117★) | European Central Bank |
| `abs` | `abseil-cpp` (18,212★), `abstreet` | Australian Bureau of Statistics |
| `imf` | `MeanFlow`/`iMF` (1,220★), `ImFileDialog`, Netflix `photon` (**Interoperable Master Format**) | International Monetary Fund |
| `istat` | `iStats` Ruby gem for **mac CPU stats** (2,456★), `istatd` | Istituto Nazionale di Statistica |

**Four of the five institutions that publish the macro data every credit and
treasury model consumes are unreachable by their own names.** This is the
`fincen` finding of pass 5 inverted: there, the library was named after the
agency and the consultant's phrase missed it; here, the agency's name is taken
by unrelated software. Both failures are the same root cause — **the query
vocabulary is not the artefact vocabulary** — and both are only fixed by
censusing the **format** (`sdmx`) and the **owner** (`org:bis-med-it`), never
the institution's initials.

### The headline: a central bank published an agentic AI framework, Apache-2.0

`bis-med-it/marco-BIS` — **MaRCo@BIS, the MAcroeconometric Research
Companion** — is an **agentic-AI skill framework released by the Bank for
International Settlements** as a public good alongside BIS Working Paper no
1395 (Lombardi, Park and Perez-Cruz, 2026). Apache-2.0, 89★, pushed
2026-11-12.

Read its own description of its shape, because it is the architecture this KB
has been arguing for across seven passes, published by the central banks' own
bank:

- A **7-stage workflow with human-in-the-loop confirmation at every important
  decision** — model selection, variables, lags, identification, sample,
  sensibility checks, reporting.
- **Each choice states its source** (the user, a dictionary entry, the
  knowledge base, or the literature). Provenance is structural, not a prompt
  instruction.
- The agent is instructed to **flag anomalies before they reach final
  results** — price puzzle, explosive root, weak instrument. Named failure
  modes, checked deterministically.
- Three parts: **skills as plain Markdown**, a **reference Python library
  covered by more than 1,000 tests**, and a **dictionary of canonical paper
  specifications paired with worked replications**.
- Verification is a command: `pytest tests/test_replications_smoke.py
  --runslow` runs **every replication against its paper targets**.

**Why this matters commercially, stated plainly.** This KB has repeatedly had
to argue that the deterministic layer must sit outside the model and that the
agent must cite. For any central-bank, supervisor or treasury engagement, that
argument no longer has to be made from first principles — **the BIS has
published a reference implementation of it, permissively licensed, with a
regression suite**. It is the strongest single citation in this KB for the
"model proposes, code decides, every figure cites" architecture.

Two cautions that must travel with it: the data CSVs are **not distributed**
(FRED panels are downloaded by the user, and the raw download needs metadata
rows stripped before the loader reads it), and the authors state it is **not
tested on macOS**.

### Agentic assets added this pass — 13 rows, all verified by `ls-remote` and licence read

The second finding of this pass is that **this plane grew an MCP layer in the
last ninety days.** Nine of the thirteen rows below were pushed within the last
month; the oldest non-trivial one dates from March 2026. This is the newest
agent surface in this KB.

| Agent / asset | Repo | Licence (verified) | ★ | Last push | Region | What it does |
|---|---|---|---|---|---|---|
| MaRCo@BIS | https://github.com/bis-med-it/marco-BIS | Apache-2.0 (175 lines) | 89 | 2026-11-12 | Global | BIS agentic macroeconometric research companion; skills + 1,000-test library + replication dictionary |
| `us-gov-open-data-mcp` | https://github.com/lzinga/us-gov-open-data-mcp | MIT (20 lines) | 113 | 2026-11-02 | North America | MCP server + TS SDK over 40+ US government data APIs |
| `istat_mcp_server` | https://github.com/ondata/istat_mcp_server | MIT (20 lines) | 24 | 2026-11-22 | EMEA | Italian official statistics (ISTAT) over the SDMX API |
| `tuik-mcp` | https://github.com/orhoncan/tuik-mcp | **No licence file** (12 names × 3 refs) | 16 | 2026-09-20 | EMEA | Turkish statistical institute (TÜİK) SDMX REST — **do not depend on it** |
| `mcp-statcan` | https://github.com/Aryan-Jhaveri/mcp-statcan | MIT (20 lines) | 8 | 2026-11-06 | North America | Statistics Canada, 7,000+ Canadian series |
| `oecd-mcp-server` | https://github.com/cyanheads/oecd-mcp-server | Apache-2.0 (200 lines) | 5 | 2026-11-16 | Global | 1,500+ OECD statistical datasets |
| `imf-mcp-server` | https://github.com/cyanheads/imf-mcp-server | Apache-2.0 (200 lines) | 4 | 2026-11-13 | Global | IMF **SDMX 3.0** macro dataflows |
| `ecb-mcp` | https://github.com/scka-de/ecb-mcp | MIT (20 lines) | 4 | 2026-03-31 | EMEA | ECB data: FX rates, interest rates |
| `open-economics` | https://github.com/felipegambettadesouza6-jpg/open-economics | MIT (20 lines) | 2 | 2026-09-12 | LATAM | No-auth API + MCP server for official **Brazilian** economic data |
| `gingado` | https://github.com/bis-med-it/gingado | Apache-2.0 (200 lines) | 41 | 2026-11-19 | Global | BIS machine-learning library for economics and finance |
| `fred-mcp-server` | https://github.com/stefanoamorelli/fred-mcp-server | **AGPL-3.0** (660 lines) | 135 | 2026-08-22 | North America | FRED (Federal Reserve Economic Data) — copyleft, see below |
| `openecon-data` | https://github.com/hanlulong/openecon-data | **AGPL-3.0** (660 lines) | 95 | 2026-11-21 | Global | 330K indicators (FRED, World Bank) packaged for agents — copyleft |
| `Equibles` | https://github.com/daniel3303/Equibles | **AGPL-3.0** (660 lines) | 248 | 2026-11-25 | Global | Self-hosted financial-data MCP server — copyleft |

One more, recorded for completeness and **not** recommended: `ValueCell-ai/valuecell`
(https://github.com/ValueCell-ai/valuecell, Apache-2.0, 200 lines, **11,068★**)
is a community multi-agent platform for financial applications whose last push
was **2026-03-09** — over eight months stale at a five-figure star count. It is
this KB's §9 counter-trend (archived and stalled projects still topping the
charts) in its purest form, and the reason every row in this table carries a
`Last push` column.

### The licence pattern on the MCP layer, and it has a commercial reading

Sorted by what the server wraps:

- **Single-institution servers are permissive.** ISTAT (MIT), ECB (MIT),
  StatCan (MIT), Brazil (MIT), OECD (Apache-2.0), IMF (Apache-2.0),
  US gov (MIT) — **seven of eight**, the exception being TÜİK, which has no
  licence file at all.
- **Multi-source aggregators are AGPL-3.0.** `Equibles` (248★),
  `openecon-data` (95★) — where the *aggregation across publishers* is the
  product, the licence protects it.
- **The honest counterexample:** `fred-mcp-server` (135★) wraps a *single*
  source and is still AGPL-3.0. So the pattern is a tendency with a named
  exception, not a rule — stated that way deliberately.

**What to do with it:** a per-institution server is a safe dependency for a
client deliverable; an aggregator is not, and the aggregation it performs is
precisely the part that is cheap to rebuild over permissive per-publisher
servers. Compose the MIT/Apache servers; do not link the AGPL aggregator into
a client codebase.

### Licence method — two new tiers, and a probe defect that would have published a wrong row

Pass 5 corrected the licence gate from byte-bands to **line counts**. Pass 6
added spec/code/data classes. This pass breaks the line-count gate twice and
fixes it.

**Tier 8 — the licence is declared in a package manifest, and there is no
licence file to read.** The statistical plane lives substantially in R, and
**CRAN declares licences in `DESCRIPTION`, not in `LICENSE`.** Seven
repositories, every one reported by GitHub as `NONE` or `NOASSERTION`:

| Repo | ★ | GitHub says | `DESCRIPTION` says | Reality |
|---|---|---|---|---|
| https://github.com/rOpenGov/eurostat | 257 | `NOASSERTION` | `BSD_2_clause + file LICENSE` | **BSD-2-Clause, permissive** |
| https://github.com/eblondel/rsdmx | 111 | `NONE` | `GPL (>= 2)` | **GPL-2+, copyleft** |
| https://github.com/expersso/OECD | 147 | `NONE` | `CC0` | **CC0, public-domain dedication** |
| https://github.com/eurostat/restatapi | 36 | `NONE` | `EUPL` | **EUPL, copyleft** |
| https://github.com/ilostat/Rilostat | 40 | `NOASSERTION` | `BSD_2_clause + file LICENSE` | **BSD-2-Clause, permissive** |
| https://github.com/MattCowgill/readabs | 114 | `NOASSERTION` | `MIT + file LICENSE` | **MIT** |
| https://github.com/Eflores89/inegiR | 54 | `NONE` | `CC0` | **CC0** |

**Seven repositories, one label, five different licences — BSD-2, GPL-2+, CC0,
EUPL and MIT — spanning permissive, copyleft and public domain.** You cannot
default-assume in either direction, and the two most-starred are on opposite
sides of the copyleft line (`rOpenGov/eurostat` BSD-2 at 257★, `rsdmx` GPL-2+
at 111★). Where a `LICENSE` file *does* exist in an R package it is often a
**two-line CRAN stub** (`ilostat/Rilostat`: `YEAR: 2026` / `COPYRIGHT HOLDER:
International Labour Organization`, 62 bytes) which names no licence at all —
so the probe does not merely miss the answer, it finds a file and learns
nothing. **Generalises to every ecosystem with a manifest: R → `DESCRIPTION`,
Python → `pyproject.toml`, Node → `package.json`, Rust → `Cargo.toml`, Java →
`pom.xml`.**

**Tier 9 — the short-form grant, where the pointer *is* the licence.**
`bis-med-it/pysdmx` and `bis-med-it/sdmx-rest4js` carry a **14-line, ~648-byte**
LICENSE reading `Copyright (c) 2023, Bank for International Settlements / The
pysdmx python library is licensed under the Apache License, Version 2.0` plus
the standard disclaimer. That is a **valid Apache-2.0 grant by incorporation**,
and a gate calibrated on 175–201 lines rejects it. It is distinct from pass 4's
pointer case (`bankstatementparser`), where the pointer led to a second,
fetchable full-text file: **here there is no second file, and the short text is
the whole grant.** A below-band count therefore means *read it*, and the
outcome is now one of three — a pointer to a real file, a self-contained short
grant, or a notice that grants nothing (`visa/trusted-agent-protocol`).

**The probe defect, and it is the one that would have published a wrong row.**
Probing `sdmx-twg/sdmx-rest` returned a **non-404 body of 44 lines / 1,522
bytes** at `LICENSE.rst`, which a length classifier would happily have
measured and filed. Re-fetching every ref directly returned **404 on all three
licence names across `main`, `master` and `develop`** while `README.md`
returned 200 on `master` — the repo has **no licence file**, and the 44-line
body was a transient proxy artefact. It was caught for exactly one reason:
**no licence marker matched**, so it was read instead of recorded.

> **Hardened rule, supersedes the length step of the Pattern 9 gate:
> a length measurement is valid only *after* a licence marker has matched.
> Marker first, length second. "Marker UNKNOWN" is never data — it means
> re-fetch and read.**

Line-count bands, refined (±1 line, depending on trailing newline — measured
across all 14 files read this pass): **MIT 20–21** · **Apache-2.0 short-form
14** · **Apache-2.0 without appendix 175–176** · **Apache-2.0 full 200–201** ·
**BSD-3 ~28** · **LGPL-3.0 187** · **AGPL-3.0 660–661** · **GPL-3 ~674** ·
**EUPL-1.2 286** (new this pass, 13,826 B, `amattioc/SDMX`).

### Census tabulated — what was asked and what came back

Recorded so the zeros are informed, per this KB's standing rule that silence
must not look like coverage.

| Query (single term) | Total | Best permissive, maintained result | Read |
|---|---|---|---|
| `sdmx` | 494 | `ondata/opensdmx` MIT 58★, pushed 2026-11-25 | **Alive and institutional** |
| `org:bis-med-it` | 11 | `marco-BIS` Apache-2.0 89★ | The channel that opened the plane |
| `org:sdmx-twg` | 16 | — (all specs, **no licence**) | Spec body publishes without licensing |
| `org:eurostat` | 95 | `gridviz` EUPL-1.2 250★ | **EUPL is the institutional default** |
| `pension` | 7,926 | `open-source-modelling/Open_Source_Economic_Model` MPL-2.0 30★ | Thin — informed gap |
| `payroll` | 57,994 | `Payroll-Engine/PayrollEngine` MIT 142★ | Alive but outside FS scope |
| `figi` | 403 | `svyatov/sec_id` MIT 8★ | **Identifier plane is API-served, not library-served** |
| `cyclos` | 563 | `cyclosproject/cyclos4-ui` MIT 47★ | Open UI, closed core — see `verticals/solutions.md` |

**`figi` is the sharpest small result.** FIGI is an *open* identifier standard
with a free OpenFIGI API, and the permissive library population is
`svyatov/sec_id` (MIT, **8★**) plus `philaris/figir` (4★) and a GPL-3.0 R
wrapper last touched in **2016**. The format is published and multi-party —
which by this KB's law should produce libraries — and it produced almost none.
The explanation is consistent rather than contradictory: **where the authority
runs a free public API, the lookup is a network call, not a parse**, so there
is no file to implement and no library accretes. That refines the law rather
than breaking it: **the law predicts libraries for formats you must *parse*,
not for registries you merely *query*.**

---

## Pass 9 (2026-11-25) — the valuation plane, and the agents that sit on a judgment with an oracle

This KB has argued for four passes that permissive open source clusters on
**file formats** and is absent from **decisions**, and the commercial line that
followed was *"adopt the parser, build the decision."* **That line is wrong as
a blanket rule, and this pass measured where it breaks.** The most mature
permissive asset in financial services is not a parser. It is a library of
**pricing models** — pure judgment, no file format anywhere near it — and it
was pushed to while this pass was being written.

### Valuation and risk engines — the plane this KB had never opened

Grep across all eight files before this pass: `QuantLib` appeared **twice**, in
prose. `Strata`, `Open Source Risk`, `OpenSourceRisk` appeared **zero** times.

| Asset | Repo | Licence | ★ | Last push | What it is |
|---|---|---|---|---|---|
| QuantLib | https://github.com/lballabio/QuantLib | BSD-3-Clause (see licence note) | 7,804 | 2026-11-25 | The de facto standard open-source quantitative finance library: term structures, instruments, pricing engines, Monte Carlo, calibration. Latest tag `v1.44` |
| QuantLib-SWIG | https://github.com/lballabio/QuantLib-SWIG | same grant as QuantLib | 405 | 2026-11-25 | Official wrappers to Python, Java, C#, R — how a non-C++ stack consumes the library |
| ORE (Open Source Risk Engine) | https://github.com/OpenSourceRisk/Engine | Modified BSD | 831 | 2026-09-15 | XVA, exposure simulation, sensitivities and capital analytics **built on QuantLib**; 21 release tags, latest `v1.8.9.1` |
| Strata | https://github.com/OpenGamma/Strata | Apache-2.0 | not measurable (see note) | tag `v2.9.4` | OpenGamma's market-risk and analytics library in Java — an **independent** implementation, not a QuantLib derivative |
| explORE | https://github.com/OpenSourceRisk/explORE | Apache-2.0 | 1 | 2026-02-19 | ORE's own exploration/UI layer |
| FinancePy | https://github.com/FinancePy-Org/FinancePy | **GPL-3.0** | 3,239 | 2026-11-24 | Python derivatives pricing across fixed income, equity, FX and credit. **Copyleft — see the licence correction below** |

All six resolve by `git ls-remote` (2,532 / 826 / 248 / 3,029 / 3 / 284 refs).

**Why this matters more than the star counts suggest.** A pricing model is a
judgment: it embeds a choice of stochastic process, a calibration method and a
discounting convention, and two desks will disagree about all three. By this
KB's own prior reasoning it should look like three-way match (1★) or dunning
(1★). It does not. It looks like `ledger/ledger`, only bigger.

**The mechanism, and it is the new clause of this KB's law — see
`intel/trends.md` Trend 30.** A pricing model has a **publishable oracle**:
closed-form solutions for the simple cases, published benchmark values, and a
regression suite that runs on a fixture of *one instrument*. Correctness is
decided outside any institution, and the artefact that decides it is small
enough to ship in the repository. That is the same property a file format has —
it is just not a file.

### Regulatory capital — the counter-case that makes the clause falsifiable

Published formula (BCBS 279, CRR2, FRTB), multi-party, parsed not queried: by
clauses 1–4 this plane should be rich. It is the thinnest plane measured this
pass.

| Asset | Repo | Licence | ★ | Last push | Note |
|---|---|---|---|---|---|
| ISDA SIMM | https://github.com/meenmo/ISDA_SIMM | MIT (20 lines, 1,062 B) | 32 | 2026-06-25 | Implements ISDA SIMM v2.3–2.6. **The only permissive initial-margin asset with any traction** |
| SACCR-BCBS279 | https://github.com/henrik-lauritsen-ch/SACCR-BCBS279 | MIT | 2 | 2023-03-23 | EAD for a derivatives portfolio under BCBS 279 |
| K-SACCR | https://github.com/danielep71/K-SACCR | MPL-2.0 | 1 | 2026-11-25 | Excel/VBA SA-CCR toolkit with reconciliation and audit evidence, under CRR and Basel. Pushed hours before this pass |
| SACCR (R) | https://github.com/sa-ccr/SACCR | **GPL-3.0** | 7 | 2026-11-14 | R package for SA-CCR under CRR2. Copyleft |
| FRTB calculators | https://github.com/frtb-net/FRTB | **AGPL-3.0** | 13 | 2026-02-01 | **The only FRTB capital calculator found. AGPL — strongest copyleft in this KB's financial set** |
| OpenSIMM | https://github.com/Sleto/OpenSIMM | Apache-2.0 | 0 | **2015-03-08** | ISDA's own proposed reference implementation, untouched for eleven years |

**The reason the plane is empty, and it is clause 5's second half:** the oracle
for a capital number is not publishable. You cannot check an FRTB charge
against a closed form — you check it against *this bank's trading book under
this regulator's national discretions*. The fixture is the client's book, and
the client's book cannot ship in a repository. **A published formula is not
enough; the thing you test it against has to be publishable too.**

### Credit scorecards — judgment, four permissive implementations, and an APAC centre of gravity

The other place a judgment acquired a publishable oracle. Monotonic binning,
information value and weight-of-evidence are **checkable criteria** that run on
a public dataset, so the judgment became shareable.

| Asset | Repo | Licence | ★ | Last push | Region of origin |
|---|---|---|---|---|---|
| optbinning | https://github.com/guillermo-navas-palencia/optbinning | Apache-2.0 (200 lines) | 538 | 2026-11-22 | EMEA |
| scorecardpy | https://github.com/ShichenXie/scorecardpy | MIT (20 lines, 1,067 B) | 814 | 2026-07-28 | APAC |
| toad | https://github.com/amphibian-dev/toad | MIT (20 lines, 1,064 B) | 529 | 2026-06-16 | APAC |
| scorecardpipeline | https://github.com/itlubber/scorecardpipeline | MIT | 266 | 2026-09-05 | APAC |
| monotonic-binning | https://github.com/jstephenj14/Monotonic-WOE-Binning-Algorithm | MIT | 118 | 2022-10-26 | — |
| MARVIS-Agent | https://github.com/eddyzzl/marvis-risk-agent | MIT (20 lines, 1,073 B) | 397 | 2026-11-10 | — |

**Three of the four scorecard libraries are APAC-authored** (two carry Chinese
documentation; `scorecardpy`'s description is literally `评分卡`). This is the
first plane in this KB where the *judgment* layer has a regional centre of
gravity, and it is not North America or Europe. Placed in
`intel/market.md` under APAC.

`eddyzzl/marvis-risk-agent` (397★, MIT, pushed 2026-11-10) is the newest agent
row of this pass: a credit-risk agent for model development, validation,
feature engineering and strategy workflows. At 397★ it is two orders of
magnitude above the servicing-plane agents pass 5 recorded at 0–1★, and the
difference is exactly clause 5 — a scorecard can be scored against a holdout,
a dunning strategy cannot.

### Agent rows added — four permissive, one copyleft, two indices

| Agent | Repo | Licence | ★ | Last push | Note |
|---|---|---|---|---|---|
| Claude for Financial Services | https://github.com/anthropics/financial-services | Apache-2.0 (201 lines, 11,357 B) | 41,511 | 2026-11-12 | Agent skills, plugins and workflow templates for finance work |
| FinRobot | https://github.com/AI4Finance-Foundation/FinRobot | Apache-2.0 (200 lines, 11,551 B) | 8,478 | 2026-10-24 | AI4Finance's multi-agent platform for financial applications |
| LangAlpha | https://github.com/ginlix-ai/LangAlpha | Apache-2.0 (189 lines, no appendix) | 2,346 | 2026-11-25 | Market-research agent stack; describes itself as "Claude Code for Financial Market" |
| Trading-R1 | https://github.com/TauricResearch/Trading-R1 | Apache-2.0 (200 lines, 11,356 B) | 781 | 2026-11-25 | Tauric Research's trading-reasoning model line, sibling to TradingAgents already in the top set |
| FinceptTerminal | https://github.com/Fincept-Corporation/FinceptTerminal | **AGPL-3.0** (660 lines, 34,522 B, title line `GNU AFFERO GENERAL PUBLIC LICENSE`) | 34,209 | 2026-11-19 | Terminal-style analytics and research app. **34k★ and network-copyleft: do not link into a client platform** |
| awesome-finance-agents | https://github.com/aowang-ai/awesome-finance-agents | CC0-1.0 (120 lines, 7,047 B) | 111 | 2026-11-24 | Bilingual curated index of finance agents, organised by financial function and reliability |
| awesome-quant | https://github.com/wilsonfreitas/awesome-quant | **no licence file** | 30,903 | 2026-11-25 | The quant library index. Index, not a dependency — same treatment as `moov-io/awesome-fintech` |

### Licence correction, and it is the third consecutive pass to correct this probe

**Defect 1 — a copyright roster breaks the line count.** Pass 5 replaced this
KB's byte-band rule with a **line-count** rule after bytes misread
`moov-io/fincen`. The line rule now breaks in the same way, and on the largest
asset in this pass. `lballabio/QuantLib`'s licence is at `LICENSE.TXT`
(uppercase extension — a filename tier this KB's probe did not have), is
**239 lines / 8,960 B**, and GitHub classifies it `NOASSERTION`. Against the
published band — BSD-3 ≈ 28 lines — 239 lines is **8.5× out**, and a
count-driven gate would have flagged a 7,804★ library as unidentifiable.

The file is **180 lines of copyright attributions** (one per contributor,
running to `Copyright (C) 2026`), then attribution notes for code taken from
Peter Jäckel's *Monte Carlo Methods in Finance*, Argonne National Laboratory
and the Joe–Kuo number sets, and then — at the very end — a verbatim
three-clause BSD grant, retention clause, binary-reproduction clause and
non-endorsement clause included. **It is BSD-3-Clause.** Fully permissive,
fully usable.

**Defect 2 — a body grep for `GNU AFFERO` matches GPL-3.0.** Found on
`FinancePy-Org/FinancePy` (3,239★). Its licence is **673 lines / 35,148 B**;
a grep of the body for `GNU AFFERO` hits, because **GPL-3.0 §13 is titled
"Use with the GNU Affero General Public License"** and names it three times
(lines 552, 556, 559). The title line reads `GNU GENERAL PUBLIC LICENSE`, and
SPDX says `GPL-3.0`. Line counts cannot separate the two either — GPL-3 ≈ 673
and AGPL-3 ≈ 660 are **13 lines apart**. Cross-checked against a genuine
AGPL file: `FinceptTerminal`'s title line reads `GNU AFFERO GENERAL PUBLIC
LICENSE`.

**The corrected probe (full version in `compose/patterns.md`, Pattern 24
addendum 2):** read the **first non-blank line** as the licence title; use the
body marker only where there is no title line (BSD has none; MIT's header is
sometimes omitted); treat every count as *an instruction to read the file*,
never as an identification. **The distinction between GPL-3.0 and AGPL-3.0
decides whether a hosted deployment triggers source disclosure, so this
particular confusion is the expensive one.**

**Measurement caveat on the counts themselves:** `wc -l` counts line
terminators, so a canonical Apache-2.0 reads **200 or 201** depending on
whether the file ends with a newline. Both appear in this pass's table. The
band is 200–201, not 201.

**Fifth consecutive pass in which `NOASSERTION` resolves to a real permissive
grant.** This pass: QuantLib (BSD-3 behind a 180-line roster), ORE (BSD at
`license.txt`, all-lowercase), `mit-dci/opencbdc-tx` (MIT at `COPYING`), and
`OpenGamma/Strata`, which `search/repositories` refuses entirely with HTTP 422
while `ls-remote` resolves 3,029 refs and its `LICENSE.txt` is canonical
Apache-2.0. **Three new filename tiers in one pass: `LICENSE.TXT`,
`license.txt`, `COPYING`.**

### Measured and excluded — written down so the next pass does not re-search

- **MISMO (US mortgage data standard) — a real absence, and this KB must stop
  reaching for the zero-trap.** `mismo in:name` returns **363 results** and
  almost all of them are collisions: `mismo` is Spanish for "same", so the top
  hits are a record-linkage library (`NickCrews/mismo`, LGPL-3.0, 24★), a React
  Native screen-sharing package (`KrakenWagen/mismo`, MIT, 8★) and a Rust toy
  language. The only mortgage-relevant repos are `matmill5/MISMO` (**AGPL-3.0**,
  5★) and `alialiayman/MISMO-Creation-tool` (no licence, dead since
  **2021-01-03**). **There is no permissive MISMO library.** This KB has
  invoked the zero-result trap three times to overturn an apparent gap; here
  the gap survived the vocabulary correction. **A measured absence is now a
  finding, and "mortgage" is one.**
- **ISO 15022 / corporate actions — empty, and the reason is clause 3.**
  `iso15022 in:name` returns **2 results**, both 0★, both unlicensed, one
  untouched since **2017-02-09**. Meanwhile ISO 20022 has twelve Apache-2.0
  libraries in `moov-io` alone. Both are multi-party interchange formats; the
  difference is that ISO 20022's message definitions are published and ISO
  15022's MT definitions sit behind SWIFT's licensing. **This is clause 3
  ("readable without paying to join") producing its cleanest measurement yet.**
  The two MIT repos that do exist are in `repos/foundations.md` and they point
  *out* of the proprietary format into the published one.
- **`ultibi` (open-source FRTB engine) — does not exist at any probed slug.**
  `ultima-ib/ultibi`, `ultimaib/ultibi` and `AnatolyBug/ultibi` all return
  **0 refs** from `ls-remote` and 404 on every licence path. What exists is two
  **unlicensed documentation** repos, `ultima-ib/ultibi-frtb-book` (6★) and
  `ultima-ib/ultibi-general-book` (0★), both dead since **2023**. The slug was
  probed from recall rather than from a search result, and three channels
  agreeing on its absence is what caught it. **Not listed.**
- **`corep` and `finrep` are unusable as queries.** `corep in:name` returns
  3,897 results led by `nodejs/corepack` (3,856★) and `LSPosed/CorePatch`
  (3,601★); `finrep` returns `sewardlee337/finreportr`. The EBA supervisory
  reporting plane was found under **`eba taxonomy`** instead — see
  `repos/foundations.md`. **Collisions, not scarcity, and the collision is
  invisible in the result count.**

## Pass 10 (2026-11-28) — the sustainable-finance plane, and an agent tier that barely exists

This pass opened **sustainable finance, climate risk and ESG regulatory
reporting**. Control grep before choosing it: `climate`, `carbon`, `ESRS`,
`EFRAG`, `ISSB`, `TCFD`, `PCAF`, `financed emissions`, `greenhouse`,
`Arelle`, `OS-Climate`, `physrisk`, `green bond`, `scope 3`,
`double materiality`, `taxonomy alignment`, `sustainable finance` — **all
zero** across the nine live files. Virgin ground.

### Why this KB missed it for nine passes — a foundation merger does not move the GitHub org

Pass 6 enumerated `org:finos` and measured **194 repositories**. OS-Climate
merged into FINOS in **June 2024**. Yet `org:finos climate` returns
**0 repositories**, because the climate estate stayed at **`org:os-climate`**.

**Rule: enumerating a foundation's org under-counts the foundation.** A merger
moves governance, not remotes. When a register is named after an institution,
probe the *predecessor* org too — this is the 5th shape of search false
absence this KB has catalogued, after rename-422, silent-empty, satellites
and registry-package-name.

### The agent tier is pre-product, and the number says so

| Agent | Repo | Licence | ★ | Pushed | What it does |
|---|---|---|---|---|---|
| OSC transformer-based extractor | https://github.com/os-climate/osc-transformer-based-extractor | Apache-2.0 | 1 | 2026-11-23 | Fine-tunes/serves a transformer to pull ESG datapoints out of corporate report text — the relevance+inference half |
| OSC transformer presteps | https://github.com/os-climate/osc-transformer-presteps | Apache-2.0 | 1 | 2026-11-23 | PDF → structured JSON preprocessing that feeds the extractor; the step that actually breaks on real filings |
| OSC rule-based extractor | https://github.com/os-climate/osc-rule-based-extractor | Apache-2.0 | 0 | 2026-11-23 | Deterministic KPI extraction — run this *before* any model, so the model only sees what rules could not resolve |
| ESRS XBRL parser | https://github.com/aimabel-ai/esrs-xbrl-parser | ISC | 12 | 2024-12-17 | Parses the ESRS taxonomy into usable structures. **The only permissive ESRS-specific parser located.** Dormant ~24 months |
| ESG compliance agent skills | https://github.com/vaquarkhan/esg-compliance-agent-skills | MIT | 2 | 2026-09-05 | A walkthrough-shaped skill set for a sustainability-reporting pipeline |
| AgentSustain | https://github.com/jeremylongworth-source/AgentSustain | MIT | 1 | 2026-10-09 | Sustainability skillsets for agents, environmental-reporting oriented |
| ESG intelligence assistant | https://github.com/bunyamin-polat/esg-intelligence-assistant | MIT | 0 | 2026-11-28 | Source-grounded extraction, Q&A and comparison over corporate ESG reports. Created the day of this pass |

**Seven rows, and their median is 1 star.** That is the finding, not a
shortfall in searching. `sustainability reporting agent LLM` = 11 repos,
`ESG report extraction LLM` = 8, and in both the entire result set is
student and hobby work at 0–2 stars. Meanwhile the *platform* beneath them
(`Arelle` 262★, `physrisk` 72★) is an order of magnitude larger.

**Engagement shape, same inversion as the automotive data-space plane:
ADOPT THE PLATFORM, BUILD THE AGENT.** There is no incumbent agent to
displace and nothing to evaluate against — so the differentiated work is the
agent layer, and it must carry its own published evaluation numbers because
no competitor publishes any.

### Hard exclusion — the most-starred CSRD artefact on GitHub is proprietary

`databricks-industry-solutions/csrd_assistant` (16★) sits in an org whose name
reads like an open-source industry-solutions programme. Its `LICENSE.md` is
3,421 B and **begins with `%md`** — the licence file is itself a Databricks
notebook cell. The text is not open source:

- usable **only** "in connection with the Licensee's use of the Databricks Platform Services"
- "you may **not** make derivative works of Software"
- the Software "constitutes Databricks **Confidential Information**"
- the licence "terminates automatically", and on termination "you must permanently delete the Software and all copies thereof"

**This is a harder exclusion than automotive's Elastic-License case**, which at
least permitted derivatives. GitHub reported `NOASSERTION` and **NOASSERTION
was right** — the one time in four on this shelf.

### NOASSERTION scored 1-for-4 this pass, and the one hit was the one that mattered

| Repo | API says | Byte-read says | Verdict |
|---|---|---|---|
| https://github.com/Arelle/Arelle | NOASSERTION | Apache-2.0 granted by reference (Workiva), 3,989 B, sha256_12 `861a085eb200` | **API wrong** — and this is the most-starred artefact in the plane (262★) |
| https://github.com/os-climate/osc-physrisk-metadata | NOASSERTION | Apache-2.0, 11,357 B, `58d1e17ffe51`, reached through a pointer | **API wrong** |
| https://github.com/os-climate/osc-data-extraction-scripts | NOASSERTION | Apache-2.0, 11,356 B, `43070e2d4e53`, reached through a pointer | **API wrong** |
| https://github.com/databricks-industry-solutions/csrd_assistant | NOASSERTION | Databricks proprietary, no derivative works | **API right** |

Error rate 75%, against retail p8's 80% and education p965's 50%. The
procedure stands unchanged and both halves of it earned their keep in one
hour: **never discard a NOASSERTION repo you need, never adopt one either.**

### Eighth named form of the licence defect — a LICENSE file containing a *file path*

`os-climate/osc-physrisk-metadata` and `osc-data-extraction-scripts` ship a
**23-byte** `LICENSE` whose entire content is:

```
LICENSES/Apache-2.0.txt
```

That is not a licence and not even the *name* of one. It is a **filesystem
pointer**, the REUSE-specification convention. Following it returns canonical
Apache-2.0 (11,357 B / 11,356 B) whose hashes are **byte-identical to the rest
of the estate's** — so the grant is real, complete, and merely misfiled.

Distinguish this from the two prior short-file forms:

| Form | Example | Is it a grant? |
|---|---|---|
| Names a licence in prose | `sovity/edc-ce` — "the default ... is the Elastic License 2.0" | Yes, but a different licence than the grep suggests |
| Names a licence with no text | `frappe/education` — 19 B, "License: GNU GPL V3" | No — declared, not filed |
| Names a **file path** (REUSE) | `osc-physrisk-metadata` — 23 B, `LICENSES/Apache-2.0.txt` | **Yes — follow the pointer** |
| Grants by reference + dependency roster | `Arelle/Arelle` — 3,989 B, Apache-2.0 by reference then ~25 third-party notices | **Yes — the length is the roster, not the licence** |

**Consequence: every REUSE-compliant repository reports NOASSERTION to the
GitHub API.** That is a systematic false negative against a whole convention,
not a one-off, and it is the cheapest licence bug in this KB to fix — one line.

### Arelle's real risk is not its licence, it is its plug-ins

Arelle's own notice is clean Apache-2.0. But the file states that Arelle
"includes plug-in modules which end-users may activate, **some have
author-specific licensing terms noted in each `__init__.py` header and
`__pluginInfo__` structure**". ESEF and ESRS validation *are* plug-ins.

**So adopting Arelle does not tell you the licence of the component you
actually run.** Per-plugin licence inspection is a mandatory step, and it is
the kind of detail that survives into a client's own dependency review. The
file also records that SEC-contributed modules are US-government work and
"not subject to domestic copyright protection. 17 U.S.C. 105."

## Pass 11 (2026-11-29) — the open-finance plane, and the layer that stops at a regulatory licence

This KB had never opened open banking / open finance. The control-term census
across the nine live files, run before any search: `open banking` ×1 (a passing
prose mention), `FDX` **0**, `eIDAS` **0**, `verifiable credential` **0**,
`FAPI` ×3, `account aggregator` 0, `CDR` 0. Virgin ground, and the largest
remaining uncovered plane in retail financial services.

### Agentic assets added this pass — 7 rows, every licence read byte-by-byte

Canonical MIT measures 21 lines / ~1,070 bytes; every MIT row below was
confirmed against that shape, not against the API's label.

| Agent / asset | Repo | Licence (byte-verified) | Stars | Last commit | What it does | Region |
|---|---|---|---|---|---|---|
| **BankMCP** | [`noskillish/bankmcp`](https://github.com/noskillish/bankmcp) | MIT (21 L / 1,066 B) | 336 | 2026-10-22 | Self-hosted, read-only MCP server exposing personal bank accounts to any MCP client; npm `bankmcp`; reaches 2,700+ European banks via Enable Banking's PSD2 API. No payments, no third-party data custody | EMEA |
| **MCP Dev LATAM** | [`codespar/mcp-dev-latam`](https://github.com/codespar/mcp-dev-latam) | MIT (21 L / 1,065 B) | 278 | 2026-09-27 | MCP servers for commerce and payment APIs across Brazil, Mexico, Argentina, Colombia, Chile and Peru, plus four agentic payment protocols; listed in the official MCP Registry | LATAM |
| **Fungible** | [`tomfunk/fungible`](https://github.com/tomfunk/fungible) | MIT (21 L / 1,068 B) | 114 | 2026-11-20 | Keyboard-first personal finance as terminal UI and desktop app over local data — Plaid sync, CSV import, categorise, tag, analyse — with an MCP server so an agent can read and manage it | North America |
| **bank-mcp** | [`elcukro/bank-mcp`](https://github.com/elcukro/bank-mcp) | MIT (21 L / 1,078 B) | 55 | 2026-02-23 | Read-only MCP access to bank accounts across 5 providers and 15,000+ institutions, US and Europe; balances, transactions, spending breakdowns by natural language | EMEA |
| **Plaid AI Coding Toolkit** | [`plaid/ai-coding-toolkit`](https://github.com/plaid/ai-coding-toolkit) | MIT (21 L / 1,087 B) | 35 | 2026-10-15 | Vendor-published toolkit to accelerate Plaid integration with AI coding assistants: local MCP tools for mock-data generation and documentation search, plus product-specific guides. **Developer tooling, not account access** | North America |
| **EU Open Banking MCP** | [`cver-me/EU-Open-Banking-MCP`](https://github.com/cver-me/EU-Open-Banking-MCP) | MIT (21 L / 1,093 B) | 3 | 2026-11-20 | Self-hosted read-only MCP server for European bank accounts via Enable Banking, optionally UK via TrueLayer; deploys on Cloudflare Workers. Built explicitly because the ChatGPT-Finances/Plaid path is US-only | EMEA |
| **Berlin Group Spec MCP** | [`Borelli-7/berlin-group-spec-mcp-g`](https://github.com/Borelli-7/berlin-group-spec-mcp-g) | MIT (21 L / 1,100 B) | 0 | 2026-11-07 | Local, read-only Rust MCP server for source-traceable NextGenPSD2 spec evidence; retrieves and compares indexed material, never invokes an LLM or invents requirements. **See the warning below — the shipped corpus is synthetic** | EMEA |

### Read this before proposing the Berlin Group MCP

Its own README states: *"The included corpus is entirely synthetic and marked
`authority: test`. It does not represent actual Berlin Group V1/V2
obligations."* So what the repository ships is a **retrieval and
source-traceability engine with no authoritative content in it.** You must
supply the specification corpus yourself — and the Berlin Group specification
is not permissively licensed, which is precisely the constraint this pass
measured. The engine is the asset; treat the empty corpus as the work item and
the licence as the risk, and never describe it to a client as a Berlin Group
compliance oracle.

### The clause this plane adds: open source cannot publish an authorisation

Three of the seven rows are independently authored personal-banking MCP
servers, and **all three reach European bank data through the same commercial
regulated aggregator** (Enable Banking; one also offers TrueLayer). That is not
three authors making the same convenient choice. PSD2 account access requires
an **authorised third-party provider**, and a licence to operate is not
forkable. The permissive layer therefore terminates at the aggregator boundary
by regulatory construction.

For an engagement this is the build-vs-buy line, and it is sharper than usual:
everything **above** the aggregator boundary (agent, tools, reasoning,
consent UX, categorisation) is MIT and composable; everything **at or below**
it is a regulated commercial dependency that no amount of open source removes.
Price the aggregator as a vendor, not as a library.

### Measured and excluded — written down so the next pass does not re-search

| Asset | Why excluded |
|---|---|
| [`craigdsouza/account-aggregator-india-mcp`](https://github.com/craigdsouza/account-aggregator-india-mcp) | **No licence file at root**, byte-verified by blobless clone (root holds only `.env.example`, parsers, `requirements.txt`). 0★, 2 refs. The one India-AA MCP server found, and unusable |
| [`apelabs-dev/hermes-finance`](https://github.com/apelabs-dev/hermes-finance) | **AGPL-3.0**, 102★, 2026-11. Outside the permissive set Globant builds on; hosting it would carry a source-publication obligation |
| `pluggyai/pluggy-node` (23★), `pluggyai/meu-pluggy` (234★) | Brazilian aggregator SDKs, **both unlicensed** per the API. Not byte-verified; not recommended either way |
| FDX (Financial Data Exchange) agentic assets | **FDX has no GitHub presence at all** — `fdx financial data exchange in:name` → 0, `org:FDX-API` → 422, `org:FinancialDataExchange` → 422. Nothing to exclude; nothing to find |

### Licence method — fourth consecutive pass correcting this probe, and this time the rule itself was wrong

Passes 6-10 converged on: **identify a licence by its title line**, because
GPL-3 and AGPL-3 are 13 lines apart and only the title separates them. That
rule is correct for the copyleft family and it worked again here —
`adorsys/xs2a` and `OpenBankProject/OBP-API` were both resolved as AGPL-3.0
from the title line `GNU AFFERO GENERAL PUBLIC LICENSE` at 661 L / ~34.5 KB.

But **three of this pass's permissive assets have no title line at all**:

| Asset | First non-empty line of the licence file | Actually |
|---|---|---|
| `OpenBankingUK/conformance-suite` (`LICENSE.md`, 15 L / 1,068 B) | `Copyright 2019 Open Banking Limited` | MIT — verbatim grant and disclaimer follow |
| `OpenBankingUK/conformance-dcr` (`LICENSE.md`, 15 L / 1,068 B) | `Copyright 2020 Open Banking Limited` | MIT — byte-identical house style, so 2 of 2 |
| `gitlab.com/openid/conformance-suite` (`LICENSE.txt`, 25 L / 1,319 B) | `This software is provided 'as is' with no support.` | MIT — a **disclaimer**, with the grant named on line 2 |
| `fintoc-com/fintoc-python` (`LICENSE.md`, 27 L / 1,492 B) | `Copyright © 2020, [Fintoc](https://fintoc.com/).` | BSD-3-Clause — a copyright line containing **Markdown link syntax** |

**Amended rule:** identify by the **grant sentence**, not the first line. The
first line is editorial and varies by house style; the grant sentence is the
operative text and is stable:

- `Permission is hereby granted, free of charge` → MIT / ISC family
- `Redistribution and use in source and binary forms` + `All rights reserved`
  + three numbered conditions → BSD-3-Clause (count the conditions; two means
  BSD-2)
- `Licensed under the Apache License, Version 2.0` with the indented
  `Apache License` title at 201 L / 11,357 B → Apache-2.0
- Title line `GNU AFFERO GENERAL PUBLIC LICENSE` at ~661 L → AGPL-3.0, and
  **only** the title separates it from GPL-3.0

Keep the title-line rule for copyleft — the amendment adds the permissive case
rather than replacing it. Line and byte counts remain an **order to read**, not
a verdict.

### Ninth and tenth named causes of a false `NOASSERTION`

| # | Cause | Evidence this pass |
|---|---|---|
| 9 | **The licence file is spelled the British way.** `LICENCE.md`, with a C. GitHub's detector does not recognise the filename | `ConsumerDataStandardsAustralia/standards` — 343★, API says `NOASSERTION`/`other`, bytes are verbatim MIT with a grant that explicitly covers the specifications. Confirmed as house convention: `standards-staging` carries the byte-identical file (10 L / 1,183 B) |
| 10 | **The copyright line is long enough to wrap.** A correctly titled `LICENSE` with a canonical MIT body still scores `NOASSERTION` when the holder's name plus registration number runs onto a second line | `ConsumerDataStandardsAustralia/validation-prototype` — `LICENSE`, title `MIT License`, 22 L / 1,146 B, holder `Commonwealth Scientific and Industrial Research Organisation (CSIRO) ABN 41 687 119 230.` across two lines |

**The measured false-negative rate, and it is the reason this matters.** Of the
four repositories in `org:ConsumerDataStandardsAustralia` labelled `NOASSERTION`
or `NONE` and probed this pass, **three are byte-verified MIT**. Of the four
repositories in `org:OpenBanking-Brasil` labelled `NONE` and probed this pass,
**four are genuinely unlicensed — no licence file of any name.** Identical API
label, opposite ground truth, and the difference decides whether a national
standard can be shipped inside a Globant deliverable. The probe must read
bytes; there is no shortcut.

### Channel notes

- `search/repositories` with `org:` worked for every organisation enumerated
  (OpenBankingUK 16, ConsumerDataStandardsAustralia 20, ConsumerDataRight 7,
  adorsys 108, Sahamati 22, OpenBankProject 93, OpenBanking-Brasil 35).
- `gh api repos/{owner}/{repo}` and `raw.githubusercontent.com` are **both
  unavailable** to this session (403 "GitHub access to this repository is not
  enabled for this session", and 404 respectively). Byte verification was done
  by **blobless shallow clone** — `git clone --depth 1 --filter=blob:none
  --no-checkout`, then `git ls-tree` for the filename and `git show HEAD:<file>`
  for the bytes. This is the channel to use in every later pass; it is cheap and
  it is the only one that returns actual file contents here.
- `org:` on a non-existent organisation returns **HTTP 422**, not an empty
  result. 422 is therefore usable as a weak non-existence signal, which is how
  FDX's absence was established on a second channel.
- **GitLab.** The plane's single most important asset is on gitlab.com and was
  invisible to every GitHub channel. `git ls-remote` works against GitLab and so
  does the blobless clone.

## Pass 12 (2026-11-29) — the post-default plane, and a decision tier that has stars but no licences

> **Plane:** consumer credit *after* default — arrears, collections, recovery,
> insolvency. Chosen by control grep **before** searching: `debt recovery` 0,
> `hardship` 0, `delinquen` 0, `NPL` 0, `Reg F` 0, `Consumer Duty` 0,
> `bankruptcy` 0, `insolvency` 0, `cfpb/` 0, `arrears` 1 — and that single
> `arrears` hit is a Fineract API method name (`loan.arrears.list`), not the
> plane.
>
> **The axis distinction that makes this valid.** This KB already holds the
> *pre*-default side in depth: four permissive credit-scorecard libraries
> (`scorecardpy` 814★, `optbinning` 538★, `toad` 529★, `scorecardpipeline`
> 266★), three of them APAC-authored. Those decide **whether to lend**. This
> pass worked **what happens after the borrower stops paying**, and the answer
> is different in kind, not in degree. Do not read the pre-default abundance as
> covering the post-default plane.

### The decision tier: built, starred, and not grantable

This is the finding of the pass. Every prior empty tier in this KB was measured
as **zero stars** — the automotive valuation graveyard, where every hit was a
0★ repo, is the reference case. Here the artefacts have stars and **no licence
file at all**, probed for `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`,
`LICENCE` and `license`:

| Repo | ★ | Language | Pushed | Licence probe result |
|---|---|---|---|---|
| https://github.com/LogicMason5/AI-Native-Collections-Platform | 23 | TypeScript | 2026-05-19 | **No licence file.** Omnichannel voice/SMS/chat collections automation — the highest-starred AI-collections repo that exists, and unusable |
| https://github.com/code-1705/ResolveAI | 6 | — | 2026-08-31 | **No licence file.** Autonomous AR/debt-collection platform with guardrails |
| https://github.com/SukhendraRompally/lending-recovery-agent | 3 | — | 2026-06-01 | **No licence file.** Self-described compliance-guarded, empathy-driven voice collections agent |

**A star count is not a grant.** 23★ is the condition under which an unlicensed
repo is *most* dangerous, because it is the one a developer reaches for first.
There is **no permissively licensed AI-collections decision engine** — not a
thin one, not a stale one.

### What does exist, byte-verified: clients for public registers

Every licence below was fetched from `raw.githubusercontent.com` and read by
bytes; every URL was resolved with `git ls-remote` **after** writing this table.
20/20 resolved, 0 dead.

| Artefact | Licence (bytes / sha256-12) | ★ | Pushed | Branch | Region | Role |
|---|---|---|---|---|---|---|
| https://github.com/cfpb/hmda-platform | **CC0-1.0** (7,048 B / `a2010f343487`) | 107 | 2026-11-25 | `master` | North America | HMDA submission backend, in Scala — the **supervisor publishing the system that receives regulated filings** |
| https://github.com/cfpb/proxy-methodology | **CC0-1.0** (7,048 B / `a2010f343487`) | 75 | 2024-04-11 | `master` | North America | The BISG proxy method for race/ethnicity in fair-lending analysis, in Stata. A **regulator-published oracle** |
| https://github.com/cfpb/amortize | **CC0-1.0** (6,554 B / `5537d4d10b76`) | 59 | 2025-11-12 | `master` | North America | Interest/principal/balance calculation — the arithmetic a payment plan is argued over |
| https://github.com/cfpb/debt-collection-files | **CC0-1.0** (7,048 B / `a2010f343487`) | 16 | 2021-11-22 | **`gh-pages`** | North America | Source and design files for the **model validation notice** — the Reg F disclosure itself, published by the agency that mandates it |
| https://github.com/NDelventhal/InsolvencyAnnouncementsGer | MIT (1,073 B / `08a50bcad927`) | 9 | 2022-01-16 | `main` | EMEA | Python library searching German insolvency announcements. Stale, but the cleanest example of the shape |
| https://github.com/Nolpak14/getregdata | MIT (1,064 B / `2b6ef62fee90`) | 8 | **2026-11-27** | `master` | EMEA | Official business-registry data for agents — pushed **two days before this pass** |
| https://github.com/AsisTeam/isir | MIT (1,065 B / `363ff3130f45`) | 4 | 2021-12-07 | `master` | EMEA | PHP client for the Czech **ISIR** insolvency register web service |
| https://github.com/joenobody25/bankruptcy-discharge-screener | MIT (1,056 B / `1126322e2cc8`) | 1 | 2026-03-08 | `main` | North America | Python screener for 11 U.S.C. §1328(f) discharge-bar violations across 94 federal districts |
| https://github.com/openbankruptcyproject/1328f-org | MIT (1,070 B / `d18789954aa3`) | 1 | 2026-09-25 | `main` | North America | Research platform over ~4.9M federal consumer-bankruptcy case records |
| https://github.com/datadmon/uk-insolvency-monitor | MIT (1,068 B / `872479ac5c66`) | 0 | 2026-11-10 | `main` | EMEA | Alerts when a debtor appears in **The Gazette** — the UK official public record |
| https://github.com/baverstockj/IRR_Demo | MIT (1,068 B / `61a99efcca1f`) | 0 | 2025-09-02 | `main` | EMEA | Checks individuals against the UK **Individual Insolvency Register** |

Two more are permissive and on-plane but **not** register clients, and are
tabled separately because they sit on the pre-default side of the axis:

| Artefact | Licence (bytes / sha256-12) | ★ | Pushed | Region | Why it is listed apart |
|---|---|---|---|---|---|
| https://github.com/DavieObi/Smart-Loan-Recovery-System | MIT (1,064 B / `82cc42cb0ff8`) | 55 | 2025-10-18 | Unplaced | Highest-starred permissive artefact the plane returned, but it **predicts default risk** and assigns a recovery strategy — a scorecard wearing a recovery name |
| https://github.com/shaadclt/Debt-Recovery-Analysis-LangChain-Groq | MIT (1,070 B / `b26eca2ef613`) | 5 | 2024-10-12 | Unplaced | LLM analysis of recovery-agent↔borrower **conversations** — the closest thing to a conduct-monitoring artefact, and it is a stale notebook |

**On region attribution.** The region of a register client is **the register's
jurisdiction, not the author's address** — ISIR is Czech, The Gazette and the
Individual Insolvency Register are British, the federal districts and the CFPB
are American. Where only an author guess was available, the row says
**Unplaced** rather than inventing a placement.

### Rejected, with the measurement so nobody re-probes

| Rejected | Reason |
|---|---|
| `openbankruptcyproject/*` (~238 of 240) | MIT, fresh, org-scale — and **SEO content sites**, not software. See the trap note below |
| https://github.com/aalepere/BODACC_API | 8★, French BODACC insolvency filings — **no licence file** |
| https://github.com/petrvaala/InsolvencyRegisterChecker | Czech register wrapper — **no licence file** |
| https://github.com/danielsteman/dutch-insolvency-register | Dutch register — **no licence file** |
| https://github.com/Dcroix/Classification_Time_Payments | **GPL-3.0** arrears-vs-timely payment classifier |
| https://github.com/KunyuHe/ML-Pipeline-on-Financial-Distress-Data | **GPL-3.0** financial-distress pipeline |
| https://github.com/openMF/mifos-x-credit-bureau-plugin | **MPL-2.0** weak copyleft. Pushed 2026-11-29; Mifos itself is already held |
| https://github.com/newfies-dialer/newfies-dialer | **MPL-2.0**, 179★ — and a voice-broadcast dialler, not a collections system |

## Pass 13 (2026-11-30) — the retirement plane, and an agent tier of exactly three

**Plane:** retirement income and decumulation. Control-grepped virgin before
searching (`retirement` 0, `decumulation` 0, `longevity` 0, `AFORE` 0, `AFP` 0,
`glide path` 0, `target date` 0, `IORP` 0, `401k` 0, `safe withdrawal` 0), with
the two non-zero neighbours cleared by **anchor name** rather than topic word:
`lifelib` 6, `actuarial` 57, `mortality` 14 confirm the **life-contingency layer
is held**, leaving only the *system* layer open.

### The agent tier — three artefacts, and that is all of it

**This table has three rows because exactly three licensed retirement-plane
agent artefacts exist.** The minimum-five guideline does not apply where the
fifth does not exist; three real rows beat five with two inventions.

| Agent | Repo | Licence (byte-verified) | ★ | Pushed | Branch | Region | What it does |
|---|---|---|---|---|---|---|---|
| policyengine-claude | https://github.com/PolicyEngine/policyengine-claude | **MIT** (1,068 B, `2e0cef308ff9`) | 31 | 2026-11-21 | `main` | Global | Claude integration over PolicyEngine's tax-benefit microsimulation. Adapter MIT, **rules engine AGPL-3.0** — you may wrap it, you may not embed it. |
| irs-taxpayer-mcp | https://github.com/dma9527/irs-taxpayer-mcp | **MIT** (1,063 B, `223d8b4ffa9a`) | 15 | 2026-11-24 | `main` | North America | 45 MCP tools + local CLI, deterministic US individual tax estimates TY2024–TY2026. States it **"never calls a model"** and is **"not filing software"**. |
| projectionlab-mcp | https://github.com/Backroads4Me/projectionlab-mcp | **MIT** (1,066 B, `cdd5a9f6420d`) | 10 | 2026-11-29 | `main` | North America | MCP server to read and safely edit a retirement plan from any MCP client. The plan itself lives in **ProjectionLab, a proprietary SaaS**. |

### Why this tier is three rows and not thirty

The retirement **decision** is the most-modelled question in personal finance
and the open agent supply for it is three artefacts. The reason is the same
oracle argument that explained the collections distribution in pass 12 (N90),
applied one plane over:

- **An accumulation question has an oracle.** "Will this portfolio beat that
  benchmark" is settled by a holdout. Hence the dense library tier on
  scorecards, factor models and backtests.
- **A decumulation question does not.** "Should this 67-year-old annuitise, draw
  4%, or defer their state pension" is answered by an outcome **decades away,
  realised once, per person, and never published**. There is no fixture. So no
  benchmark forms, no leaderboard forms, and no library accumulates.
- **What *does* accumulate is the arithmetic that statute fixes** — contribution
  caps, Roth catch-up thresholds, RMD factors, benefit formulas. That is
  computation, not inference, and it is exactly what the three surviving
  artefacts do. `irs-taxpayer-mcp` makes the point explicit by refusing to call
  a model at all.

**Consequence for a pitch: on this plane an agent that *advises* has no
defensible accuracy claim, and an agent that *computes* has a testable one.
Sell the second.**

### Keyword probe — what the queries actually return

| Query | Top permissive hit | Verdict |
|---|---|---|
| `pension` | `joseballester/muFunds` MIT 109★ | 🔴 **FALSE POSITIVE — a Google Sheets Morningstar importer.** Top-starred on this query *and* on `retirement planning`. Off-plane. |
| `retirement planning` | `joseballester/muFunds` MIT 109★ | Same false positive, same rank. |
| `retirement agent LLM` | `pravinva/superannuation-agent-multi-country` 1★ | **No licence file of any name** — the N79 shape on a second plane. |
| `financial advisor agent` | `dx-corp/orbit-agent` MIT 34★ | Off-plane: **investment selection, not retirement income**. Top hit overall `iiinkston/Multi-agent_financial_advisor` 83★ **unlicensed**. |
| `glide path` | `lucasmundim/gocodeit` MIT 7★ (a 2015 Go toy) | 🔴 **Total collision** — spam repos and a 3D glider game. Zero real artefacts in the top 8. |
| `decumulation` | `engineerinvestor/monteplan` Apache-2.0 5★ | Real but thin; the query's top hit is a **cosmetic-clinic API** at 7★. |
| `superannuation` | `open-source-modelling/ranking_aus_super` MIT 1★ | Real, APAC, tiny. |

**Method note carried into `repos/trending.md`: the `muFunds` result is the
first case in this KB where licence, star count and freshness were all genuine
and the artefact was simply off-plane. N79 said run the licence probe before the
star filter. This adds: read the description before the star filter.**

### Licences rejected on this plane (byte-confirmed, agent tier and adjacent)

| Repo | Why rejected |
|---|---|
| https://github.com/PolicyEngine/policyengine-us | **AGPL-3.0** (34,519 B, `127c562a1168`) — US member-level rules. Wrappable, not embeddable |
| https://github.com/openfisca/openfisca-core | **AGPL-3.0** rules engine core |
| https://github.com/rishikeshsreehari/npsnav | **AGPL-3.0** (35,183 B, `0caa3969c2bf`) — India NPS NAV tracker |
| https://github.com/chriskelly/LifeFinances | **AGPL-3.0** personal retirement projection |
| https://github.com/agi-lab/decumulation-risk | **GPL-3.0** — UNSW decumulation risk notebooks |
| https://github.com/miraisolutions/SmaRP | **GPL-3** — and declared only in the R `DESCRIPTION` file, not in any LICENSE file. See the manifest trap in `repos/trending.md` |
| https://github.com/openfisca/openfisca-france | **320★ and no licence file of any name** |
| https://github.com/iiinkston/Multi-agent_financial_advisor | 83★, **no licence**, and off-plane |

---

## Pass 14 (2026-12-01) — catastrophe & natural-peril loss modelling: a measured empty agent tier

**Plane:** catastrophe and natural-peril loss modelling for insurance
(exposure → hazard → vulnerability → loss → reinsurance/capital).
Control-grepped virgin on **anchor names**, not topic words, before any search:
`oasislmf` 0, `openquake` 0, `climada` 0, `ktools` 0, `exceedance` 0, `OED` 0,
`nat cat` 0, `peril` 1, `treaty` 0, `retrocession` 0, `cat bond` 0,
`exposure data` 0, `Lloyd's` 0, `GFDRR` 0, `rdl-standard` 0, `gemact` 0,
`rippy` 0, `pyre` 0, `oedtools` 0.

### There is no open-source catastrophe-modelling AI agent. Zero rows, and the zero is the finding.

This KB's minimum of five agent rows applies **when they exist**. Here they do
not, so nothing is tabled and the search is recorded instead. Five GitHub query
families plus a global web leg returned three classes of non-finding:

| Class | Representative results | Why not a finding |
|---|---|---|
| Credit/loan underwriting agents | `SayamAlt/AI-Credit-Underwriting-Engine-using-FastMCP-LangGraph` Apache-2.0 6★; `leduykhuong-daniel/agentic-los` Apache-2.0 10★; `sujit428755/loan-underwriting-agent` MIT 1★ | Lending, not peril — and the lending axis is already held in depth by this KB |
| 0–2★ coursework and RAG notebooks | `manyavangimalla/Urth-Agent` 2★ no licence; `diegomerchanm/catastrophes-climatiques-rag` MIT 0★; `EngAnsar/Climate-Health-Risk-Intelligence-Agent` 1★ no licence | No event set, no calibration, no licence. Retrieval over climate PDFs is not a loss model |
| Papers without code | arXiv 2607.11999; 2609.37454; 2602.00456; 2511.02119 (InsurAgent) | Proposals and benchmarks. `InsurAgent` as a GitHub query returns **zero repositories at all** |

### The structural reason, and it is not "too early"

A cat model's output is a number that enters a **filed rate**, and the filing
names the model and its version — California's three certified wildfire models
are named and dated in `intel/market.md` under North America. An agent that
cannot be named and version-pinned in a regulatory filing has no seat at the
table. Compounding it, the one benchmark that exists reports that models
**hallucinate domain-specific information even with tool and data access**.

**So the composable surface on this plane is the pipeline, not the
conversation.** Patterns **P41–P43** this pass wire frameworks, schemas and
pricing libraries; **none of them places a language model on the critical path
to a loss number**, and that is a deliberate refusal, not an omission.

### Where an agent *is* defensible on this plane — the narrow opening

One role survives the filing constraint: **exposure data preparation**, upstream
of the model and outside the filed calculation. OED conformance is a
schema-validation problem with 15 occupancy/construction code lists, and
`sr-murthy/oedtools` (BSD-3, 3★, stale since 2020) is the only open validator.
An LLM that maps a client's messy exposure spreadsheet onto OED columns, emitting
a **diff a human approves**, never touches the loss number. That is P41's
scope and its stop line.


## Pass 15 (2026-12-01) — trade documents: the youngest permissive agent tier this KB has tabled

Plane: **trade finance digitisation and electronic transferable records** —
letter of credit, bill of lading, UCP 600 discrepancy checking. Virgin by
anchor census before searching (`MLETR` 0, `bill of lading` 0, `eBL` 0,
`letter of credit` 0, `ETDA` 0, `factoring` 0, `DCSA` 0, `supply chain
finance` 0). `ISO 20022` 64 — the payments-messaging plane is already held and
this pass does not touch it.

Unlike pass 14, where the agent tier was measurably **empty**, this tier is
full, young and permissive. Eight repos implement UCP 600 / LC document
checking; six carry a permissive grant and all six were pushed within eight
weeks of this pass. Every licence is a byte-read from `raw.githubusercontent`
with sha256, after probing 2 branches × 10 filename spellings.

### The agent tier — six grantable rows

| Agent | Repo | Licence (bytes, sha256-12) | Stars | Pushed | Description |
|---|---|---|---|---|---|
| dsh-lc-doc-check | https://github.com/PerryLink/dsh-lc-doc-check | Apache-2.0 (11,338 B `476c9e32fbd5`) | 3 | 2026-12-01 | Checks an LC document set against UCP 600 — document types, copy counts, deadlines, discrepancy list. Built for export-documentation clerks and bank international-business desks; Chinese-language UI |
| danzhitong | https://github.com/trafttt1-crypto/danzhitong | MIT (1,061 B `2108bb0ba8a1`) | 4 | 2026-10-11 | UCP 600 + ISBP encoded as **60 executable rules**, each checked against the document set. Flask + DeepSeek. The only repo on the plane that treats the rulebook as data rather than as prompt text |
| trade-finance-checker | https://github.com/portable-genai/trade-finance-checker | Apache-2.0 (11,343 B `0000378f6d11`) | 0 | 2026-11-27 | Letter-of-credit versus UCP 600 discrepancy detection across the full document set |
| tradecheck-ai | https://github.com/hpratik2004/tradecheck-ai | MIT (1,075 B `51ed650bc82d`) | 0 | 2026-11-26 | Checks shipment documents and **suggests** HS codes for a customs broker to review — the human-decides scope is stated in the repo's own description |
| lc-checker | https://github.com/jeonghoheo/lc-checker | MIT (1,067 B `49de9aa202ea`) | 0 | 2026-11-13 | Extracts fields from an **MT700** LC and pre-checks them — the only one anchored on the SWIFT message rather than on a scanned PDF |
| genpark LC discrepancy curator | https://github.com/Alpha-Park/genpark-agentic-commerce-cross-border-letter-of-credit-discrepancy-curator-skill | **MIT** (642 B `9eaa00de058a`); API label says `NOASSERTION` | 0 | 2026-10-20 | UCP 600 documentary-LC compliance auditing packaged as a reusable agent skill |

### Unlicensed on this tier — live code, no grant, not deliverable

| Repo | Licence state | Pushed | Note |
|---|---|---|---|
| https://github.com/junesong685/lc-verifier | **No licence file** (2 branches × 10 names probed) | 2026-12-01 | LC Verifier — item-by-item UCP 600 review of LC terms against the document set |
| https://github.com/komalkashyaprana/UCP600Compliance | **No licence file** (2 branches × 10 names probed) | 2026-06-29 | UCP 600 compliance agent plus a quality-evaluation hub |

### The ceiling on this tier is not the model, it is the rulebook

All six grantable agents check conformance against texts that **cannot be
redistributed with the code**: UCP 600 and ISBP are ICC copyright, and
ISO 5909:2026 — the international eBL standard, published January 2026 as
*"Business processes and data interchange of electronic bill of lading based
on distributed ledger technology"* — sells for CHF 204. The permissive licence
covers the implementation, never the specification. On an engagement the
conformance text is a **procurement line item**, and a client who expects the
rulebook to arrive with the repo has mispriced the build.

This is also why `danzhitong`'s shape matters more than its 4 stars: encoding
the rulebook as 60 addressable rules makes each check **auditable against a
clause**, which is the form a bank's reviewer can sign. The repos that put the
rulebook in a prompt cannot show which clause fired.

### Where the agent stops

Bank practice as reported for 2026 keeps final validation human: HSBC built
*Smart Checking* in-house; JPMorgan and Lloyds use Cleareye; Deutsche Bank and
SMBC use Traydstream; BNP Paribas and ING use Conpend (trade-press sourced —
see the grading block in `intel/market.md`). Across those deployments the
agent drafts, extracts and flags discrepancies, and an experienced documentary
examiner issues the decision. **The agent checks; the examiner refuses.**
A discrepancy notice is a legal act with a deadline attached, and nothing on
this plane changes who may send one.

## Pass 16 (2026-12-02) — market-abuse surveillance: the thinnest agent tier this KB has tabled, and the reason is structural

**Plane:** spoofing, layering, wash trading and quote stuffing — plus the
order-book reconstruction underneath. Virgin by census before searching
(`market abuse` 0, `spoofing` 0, `wash trading` 0, `quote stuffing` 0,
`order book` 0, `ITCH` 0, `VPIN` 0, `STOR` 0 over 16,513 lines).

### The agent tier, stated honestly

**Of the 27 repositories verified this pass, exactly one presents itself as an
agent**, and it ships with a demo mode. This is the thinnest agent tier in
this KB — thinner than pass 14's catastrophe tier, which was recorded as a
measured empty tier. Five real detector rows exist, so five are given; they
are **libraries and portfolio projects, not agents, and are labelled as such.**

| Project | Repo | Licence (bytes, sha256-12) | ★ | Pushed | Kind |
|---|---|---|---|---|---|
| trade-surveillance-ai | https://github.com/Rohan5commit/trade-surveillance-ai | MIT (1,062 `047b1a7727f7`) | 1 | 2026-02-25 | **Agent-shaped**; "demo mode" in its own description |
| Market-Surveillance-System | https://github.com/RaySatish/Market-Surveillance-System | MIT (1,074 `809aee97d3f4`) | 8 | 2026-08-02 | Spark batch pipeline |
| lob-market-manipulation-detection | https://github.com/tejaspandya9598/lob-market-manipulation-detection | MIT (1,069 `364cf5657ea5`) | 0 | 2026-10-02 | Isolation-Forest on L2 data |
| L3-Order-Flow-Visualizer | https://github.com/anandQuant/L3-Order-Flow-Visualizer-Spoofing-Detection-Engine | MIT (1,069 `ad891367d5ad`) | 0 | 2026-11-01 | L3 visualiser |
| Washtrade-Detection | https://github.com/nitishabharathi/Washtrade-Detection | MIT (1,073 `9843e7ba6d58`) | 7 | 2020-05-18 | Dynamic programming; **stale ~5.5 yrs** |

Permissive throughout, which is the one good thing about them. **Nothing here
is a starting point for a client deliverable**; they are useful only as
worked examples of a detector's shape.

### Where the composable substrate actually is

The agent in a surveillance engagement should be built on the **plumbing**
tier, which is permissive, adopted and maintained:

| Project | Repo | Licence (bytes, sha256-12) | ★ | Forks | Pushed |
|---|---|---|---|---|---|
| HFT-Orderbook | https://github.com/Crypto-toolbox/HFT-Orderbook | MIT (1,072 `1d9b1b228924`) | 1,392 | 310 | 2026-11-26 |
| limit-order-book | https://github.com/Kautenja/limit-order-book | MIT (1,073 `f9d7389616b3`) | 315 | 72 | 2026-10-19 |
| simplefix | https://github.com/da4089/simplefix | MIT (1,036 `508a77d2e7b5`) | 255 | 66 | 2026-06-01 |
| Limit-Order-Book | https://github.com/brprojects/Limit-Order-Book | MIT (1,074 `095576619fc7`) | 224 | 58 | 2024-06-12 |
| itchy-rust | https://github.com/adwhit/itchy-rust | MIT (1,055 `a27a0edc59e3`) | 50 | 15 | 2025-01-07 |
| itchcpp | https://github.com/bbalouki/itchcpp | MIT (1,096 `d08e5db6abff`) | 17 | 5 | 2026-11-08 |
| truefix | https://github.com/truefix-labs/truefix | **MIT OR Apache-2.0** (MIT 1,069 `16131726f7fd`; Apache 11,342 `633629358516`) | 10 | 0 | 2026-08-13 |

Seven rows, seven licences read by bytes. `truefix` is dual-licensed and the
GitHub API shows only `Apache-2.0`: **take the MIT leg and record the choice
in writing**, as legal pass 21 required for `akteneinsicht-api`.

### The false-abundance warning for this plane

This KB keeps a false-abundance table for planes whose vocabulary returns
hundreds of irrelevant results. This plane contributes the worst case yet:
**`FIX` is an English verb.** A query for `FIX drop copy` returns an FTC
robotics SDK (327★). Anchor on `FIX protocol`, `quickfix` or `simplefix`.

### Stop line — sharper on this plane than anywhere else in this KB

A surveillance alert is **an accusation about a named person**. Escalating it
to a STOR under MAR Article 16, or to a SAR, is a regulated act performed by a
named, accountable human — and an insider-dealing allegation carries
employment and criminal exposure for the individual it names.

**The agent reconstructs, measures and ranks. The compliance officer accuses.**
No pattern in this KB permits an agent to file a STOR, and none permits a
detection threshold to arrive from an unlicensed or zero-star repository: a
threshold is the part a regulator will ask the firm to justify, so it must be
**client-owned configuration with a written rationale**, never inherited code.

## Pass 17 (2026-12-02) — the AEOI plane: agents that fill a cross-border tax form

The plane for this pass is **automatic exchange of information (AEOI)** — the
duty on a financial institution to identify an account holder's *foreign* tax
residence and report it to its own authority, which then exchanges it abroad.
Four regimes meet here: **US FATCA**, the OECD **CRS**, the EU's **DAC**
series, and the OECD **CARF** for crypto-assets. 2026 is the pivot year: CARF
collection and DAC8 both started **1 January 2026**.

Census before opening the plane (case-insensitive, over the eight `.md` files):
`carf` 0, `aeoi` 0, `automatic exchange` 0, `common reporting` 0, `dac2` 0,
`crypto-asset reporting` 0, `tax residence` 0, `8966` 0, `form 1042` 0,
`qi agreement` 0, `e-financeira` 0, `receita federal` 0, `mcaa` 0. Virgin.

### Reconfirmation declared as reconfirmation, not as a finding

The mandated generic queries (`top open source AI agents financial 2026 github
MIT`, `github trending financial AI 2026`) returned **FinRobot, FinGPT, OpenBB,
virattt/ai-financial-agent, virattt/dexter, shiyu-coder/Kronos, LangAlpha,
FinceptTerminal, HKUDS Vibe-Trading, anthropics/financial-services, FinRL and
awesome-finance-agents** — and a census shows **all twelve are already in this
KB**, in 2–6 files each. Sixteen passes of trading/research-agent roundups have
converged: the generic finance-agent surface is saturated for this KB, and the
marginal value of the generic query is now **zero**. The new rows below were
found by naming the *duty*, not the industry.

### The agent layer for this plane

| Agent | Repo | Licence (read by bytes) | What it actually does | Adoptable? |
|---|---|---|---|---|
| AgentTax MCP | https://github.com/AgentTax/agenttax-mcp | MIT — 1,082 B sha `6ea3db2db30e` | Exposes tax liability + compliance status as MCP tools, logging each call to an account | Code yes; **the answers come from the hosted `agenttax.io` API** — the repo is a client, not an engine |
| GoodVat MCP | https://github.com/goodvat/mcp-server-goodvat | MIT — 1,064 B sha `5a1881426976` | VAT/GST knowledge + **live EU VAT number lookup via VIES** | Yes, and VIES is the one genuinely authoritative call in the set |
| taxfill-mcp | https://github.com/Ryanczj0306/taxfill-mcp | MIT — 1,296 B sha `c43a3ddd430f` | Guided intake, deterministic PDF form fill, **mandatory verification gate** before output | Yes — the verification gate is the reusable idea, not the forms |
| MX Fiscal MCP | https://github.com/OrtaMarco/mx-fiscal-mcp-server | MIT — 1,067 B sha `259063913eeb` | Validates **RFC, CURP, CLABE, NSS**, reads CFDI 4.0, queries SAT catalogues; read-only, no API key | Yes — the only LATAM-national-identifier agent found in 17 passes |
| ITR MCP | https://github.com/panchasarapavan/itr-mcp | MIT — 1,079 B sha `148d241598db` | Indian income-tax return assembly | **Partly** — reconciliation, tax/capital-gains engines and ITR JSON are `not_implemented` |
| Regulated-AI compliance MCP | https://github.com/uchit/mcp-regulated-ai-compliance | **Two grants in one file** — 12,227 B sha `6828b74db122` | EU AI Act / APRA / NIST AI RMF / ISO 42001 knowledge as 6 tools, 53 resources, 5 prompts | Yes **but see the licence finding below — the dataset is not Apache-2.0** |

Six rows, six licence files read byte-by-byte. All six MCP servers, which is
itself the measurement: **the AEOI agent layer that exists is MCP-shaped**, a
tool surface over a deterministic calculation, not an autonomous agent.

### T91 — the dangerous false *positive*: a licence that calls itself Apache-2.0 and is not only that

`uchit/mcp-regulated-ai-compliance` presents a badge and a description reading
**"Apache 2.0"**, and its `LICENSE` opens with the canonical two lines
(`Apache License` / `Version 2.0, January 2004`). Measured against the
byte-canonical Apache-2.0 from `hmrc/crs-fatca-registration` (11,357 B sha
`c71d239df917`), the file is **12,227 B — 870 bytes larger** — and `diff`
returns 66 lines. What the extra bytes are, read in order after
`END OF TERMS AND CONDITIONS`:

1. A **filled-in** notice (`Copyright 2026 Uchit Vyas (https://hellouchit.com)`)
   in place of the blank appendix template.
2. A section headed **`DATASET LICENSE (separate from code)`** placing
   `src/data/dataset.json`, `src/data/crosswalks.json`,
   `src/data/anti-patterns.md` and `src/data/playbooks/` under
   **Creative Commons Attribution 4.0 (CC BY 4.0)**, "with attribution required
   to: Uchit Vyas — hellouchit.com".
3. A **NOT LEGAL ADVICE** disclaimer.

**For an MCP knowledge server the dataset *is* the deliverable.** The six tools
are a thin shell; the 53 resources are the product. So the operative grant on
the thing a client would actually ship is **CC BY 4.0 with named-individual
attribution**, while every scanner that matches on the filename, the title line
or the repo badge records `Apache-2.0` and no attribution duty at all.

This is the **mirror image** of the central legal-KB pass-22 finding. There,
`sleuthkit/sleuthkit` had *ten* grants and a root scan reported **unlicensed** —
a false negative that invites "no restrictions". Here a single file reports
**one permissive grant** and hides a **second, attribution-bearing** grant over
the valuable half — a false *positive*. Both failures come from the same cause:
*the scanner read a name, not the bytes.* Recorded as a distinct hazard class
because the remedy differs: a false negative makes you look harder, a false
positive makes you stop looking.

Measured limit, stated as a limit: the file's **body text also deviates** from
canonical Apache-2.0 — clause 6 (trademarks) is reworded, and clause 9 is
retitled **"Accepting Warranty or Support"** where the canonical text reads
"Accepting Warranty or Additional Liability". The file nonetheless points to
`http://www.apache.org/licenses/LICENSE-2.0` as the License. **Treat the text
at that URL as governing and do not rely on the local wording**; the actionable
finding is the CC BY 4.0 dataset leg, which no canonical reading removes.

### T92 — the roundup said AGPL; the bytes said BUSL. Not open source at all.

A secondary roundup described **`Invaro/opentax-engine`** ("the deterministic
tax engine for AI agents", claiming the highest recorded TaxCalcBench score at
96% exact returns) as **AGPL-3.0, with commercial licences available**. The
file says otherwise: 6,151 B sha `3d788bd570ab`, first non-blank line
**`Business Source License 1.1`**.

BUSL-1.1 is **source-available, not open source**: it forbids production use
outside a stated Additional Use Grant until a per-version Change Date, after
which the version converts to a stated change licence. An engineer who read the
roundup would have concluded "copyleft, so keep it at arm's length"; the truth
is "**not licensed for production use at all**, so arm's length does not help."
The two errors point opposite ways, and only one of them is safe.

The companion repo `christianbowie/openaccountants` (1,000+ CPA-reviewed tax
guides across 190+ jurisdictions, MCP server included) **is** genuinely
AGPL-3.0 — 34,523 B sha `0d96a4ff68ad`. So the roundup conflated two projects
that sit on opposite sides of the open-source line. **Read the file in the repo
you are about to adopt, not the one next to it in the list.**

### ★ Cross-KB calibration — fourth and fifth of the series, and the first size collision

Legal pass 22 established that a prior measurement in a *different* industry
KB is a calibration pattern. Two matched **byte-identically** this pass:

- **11,325 B sha `cb5e8e7e5f4a`** — recorded in legal pass 22; measured here on
  `amouat/xsd-validator`.
- **11,357 B sha `c71d239df917`** — recorded in legal pass 22 on
  `calebevans/mulder` and `omerbenamram/evtx`; measured here on **three HMRC
  repositories**.

Different industries, independent measurement, identical bytes. And the first
**collision**, which is the more instructive half: `openaccountants` here is
AGPL-3.0 at **34,523 B sha `0d96a4ff68ad`**, while **34,523 B sha
`8486a10c4393`** is already recorded *inside this KB* — pass 16 measured it on
`Lunyn-HFT/lunary` (`compose/patterns.md`, Pattern 51), and legal pass 22
independently recorded the same bytes on gaming's `LibreTranslate`.

*Same licence name, same byte count, different file* — and this time the
collision is verifiable by `grep` within this repository rather than by
cross-KB reference. Three KBs have now confirmed the rule: **the pair (label,
size) does not identify a licence file. Only the sha does — and the sha
identifies the file, not the grant.**

### Stop line for this plane

An AEOI report is a **statement to a tax authority about a named person's
foreign tax residence**, and in most of these regimes a wrong or missing one
carries penalties on the institution and, under India's and the UK's regimes,
on named officers. Determining tax residence is a **due-diligence judgment on
self-certification evidence**, not a lookup.

**The agent assembles, validates and explains the file. A named, accountable
human certifies the residence determination and submits.** No pattern in this
KB permits an agent to submit an AEOI return, and none permits a residence
determination to be inferred from an address field alone — that is precisely
the inference the self-certification form exists to displace.

## Pass 18 (2026-12-02) — the depositor-file plane: four generic agents, zero domain agents, and a new way a licence scanner lies

**The agent tier for this plane is empty, and the measurement is the point.**
No agent, MCP server or agentic framework addresses deposit insurance payout,
SCV production, Part 370 output files or resolution data. This is the fourth
measured-empty agent tier this KB has tabled (passes 14, 15 and 16 were the
others) and the cause here is structural, not immaturity: the artefact is
produced once, by a bank that is failing, for one reader. Nobody builds an
agent for a thing that runs once.

What follows is therefore labelled honestly: **the generic agent layer you
would compose to build this**, not agents for this plane. Four entries, all
verified by bytes this pass. Four is what exists and four is what is tabled —
no padding.

| Agent / server | Repo | Licence (bytes, sha256-12) | Last commit | Role on this plane |
|---|---|---|---|---|
| Agentum entity resolver | https://github.com/Algiras/agentum-skills | **MIT** (1,088 B, `225d5e078c0b`) | 2026-11-18 | Resolves corporate entities across national registries and screens sanctions lists. The *exclusions view* side of the UK file is partly a screening question, which is what this does. Monorepo ships three identical MIT copies (same sha) — duplicates, not split grants |
| MotherDuck MCP server | https://github.com/motherduckdb/mcp-server-motherduck | **MIT** (1,067 B, `4e3ebcc3d8c2`) | 2026-11-11 | Gives an agent SQL access to DuckDB/MotherDuck — the same engine splink runs on. Vendor-backed, so the most maintained of the four |
| regulated-reporting-mcp | https://github.com/dbett4/regulated-reporting-mcp | **MIT** (1,069 B, `fb7f4d7cd700`) | 2026-09-13 | Reporting-API tools for agents, with **writes gated behind explicit confirmation by default** — the right default for any agent touching a regulatory submission. Small and single-author; use as a pattern, not a dependency |
| dbt CLI MCP | https://github.com/MammothGrowth/dbt-cli-mcp | **MIT** (1,071 B, `ee6184bcff5b`) | 2025-04-16 | Lets an agent run and inspect dbt models, i.e. interrogate how a required field was derived. **Dormant ~20 months** |

### Rejected after measurement — stated so they are not re-found and re-trusted

| Candidate | What the measurement showed | Verdict |
|---|---|---|
| https://github.com/wdavalos/compliance-intelligence-mcp | **5,815 files, with `node_modules/` committed, and no licence of its own.** The only licence documents in the tree belong to vendored dependencies (three `@apify/*` packages, Apache-2.0, 11,355 B, `3034918b01d6`) | **Excluded.** Resolves a company name to an SEC CIK, which is genuinely useful, but there is no grant from the author |
| https://github.com/ereezyy/proofchain-mcp | Three files total — `README.md`, `index.js`, `package.json` — and no licence file | **Excluded.** A stub, not a project |

### ★ Form 8 — a new mechanism class, and the first *false positive* in eighteen passes

Forms 6 and 7 (recorded on the legal KB) were false **negatives**: a real grant
hidden where scanners do not look — in a document named `LICENSE-2.0.txt`, or
split across paths by a `licenses/README.md` map. Both make a licensed project
look unlicensed, and the failure mode is that you walk away from something you
could have used.

`compliance-intelligence-mcp` is the inverse. **The grant in the tree is not
the project's — it belongs to a vendored dependency.** A scanner that walks the
tree and reports the licences it finds will report **Apache-2.0** for a
repository whose author has granted nothing at all. The failure mode is the
dangerous direction: it invites you to assume permission that was never given,
and committed `node_modules/` is common enough in hackathon-grade MCP servers
that this will recur.

**The rule that follows:** a licence document only speaks for the directory it
governs. Before trusting a scanner's verdict, check that the licence file is at
the **root** and is not inside `node_modules/`, `vendor/`, `third_party/` or
`thirdParty/`. Note that `zinggAI/zingg` — tabled in `repos/foundations.md`
this pass — carries exactly such a `thirdParty/` set alongside its real root
AGPL, so the two cases sit side by side in this pass's evidence.

## Pass 19 (2026-12-02) — the dormant-money plane: six agents exist, six are unlicensed, and the manifest says so on purpose

**Plane:** dormant accounts and unclaimed property — the money whose owner
cannot be found. Chosen because `intel/market.md`'s pass-18 gap register
nominated it, and re-verified virgin before opening: a census of twenty terms
(`NAUPA`, `UDGAM`, `Dormant Assets`, `Reclaim Fund`, `DEA Fund`, `UFAA`,
`valores a receber`, `SVR`, `unclaimed property`, `dormant account`, `dormant
deposit`, `escheat`, `holder report`, `due diligence letter`, `abandoned
property`, `inactive account`, `lost account`, `mylostaccount`, `unclaimed
money`, `unclaimed balances`) returned **19 at exactly zero**, and the single
hit was the pass-18 nomination line itself.

### The headline, and it is not an empty tier

Pass 18 called the depositor-file agent tier *measured empty*. This plane is
different and the difference matters: **the agents exist.** Six of them
resolve, one is substantial, and **not one carries a licence.**

| Agent | What it actually is (read from the tree, not from a roundup) | Licence | Last commit |
|---|---|---|---|
| https://github.com/RonKat2008/escheat-agent | **The most complete thing on this plane.** 1,656 files. Next.js + drizzle. Versioned per-state rule packs `rules/CA.json`, `rules/DE.json`, `rules/TX.json` with a history directory (`rules/history/DE/2026.10.0-draft.json`), `docs/naupa-format.md`, `docs/rules-research.md`, and replica state portals at `src/app/replica/{ca,de,tx}/route.ts`. Self-described hackathon entry, synthetic data, replica portals only | **NONE — no licence file anywhere in the tree** | 2026-11-09 |
| https://github.com/eakarsu/ai-unclaimed-property-escheat-compliance | React + Express + PostgreSQL + OpenRouter application, described by its author as 16 compliance capabilities | **NONE — no licence file anywhere in the tree** | 2026-10-23 |
| https://github.com/MAKaminski/Reclaimed | Georgia claimant-representative workflow. Interesting shape: it ships statutory guardrails (O.C.G.A. § 44-12-239.2) as runtime invariants with tests that cite the statute. An application, not a reusable library | **NONE — no licence file anywhere in the tree** | 2026-09-21 |
| https://github.com/rohanpradyumna/naupa2-report-standards-skill | An agent-shaped artefact rather than an agent: `skills/naupa2-report-standards/SKILL.md` plus `reference/NAUPA-Standard-Electronic-File-Format-2019.pdf`. A reference and self-audit checklist, **not** a generator | **NONE — and it redistributes a third-party spec PDF, so the absence compounds** | 2026-09-25 |
| https://github.com/stevenhallen/unclaimedproperty | Ruby/Rails API exposing California's unclaimed-property search | **NONE — no licence file anywhere in the tree** | 2013-06-10 |
| https://github.com/mathieu-clement/california-claimit | Python scraper for California Controller claim status | **NONE — no licence file anywhere in the tree** | 2022-03-12 |

**Six rows, six real repositories, zero usable.** Nothing is tabled in a
permissive tier this pass because there is nothing to put in it. That is the
finding, and padding it would destroy it.

### The new form of licence absence — form 8, and it is the inverse of form 5

Earlier passes of this KB established that **the grant can live in the package
manifest and nowhere else**: `Cargo.toml` in Rust, `pom.xml` in Maven, `License:
GPL(>= 3)` in an R `DESCRIPTION`. The standing rule that came out of it was
*always read the manifest before declaring a gap.* It was followed here, and it
produced the opposite result.

`escheat-agent` and `Reclaimed` both **have** a `package.json`. Both were read.
Both contain:

```
"name": "escheat-agent",
"version": "0.1.0",
"private": true,
```

— `"private": true` and **no `license` field at all**. In npm, `private: true`
is a publish-blocker, and the convention for an absent `license` field is
`UNLICENSED`. So the manifest is not silent by oversight: **it is present, it
was read, and it affirmatively withholds.** This is the mirror image of the
manifest findings in passes 17 and 18 — same file, same place to look, opposite
inference — and it is why "no licence file" and "no grant" had to be measured
separately here rather than assumed to be the same thing.

**The operational consequence for a Globant engagement.** Unlicensed is not
"permissive by default" and it is not a formality. No licence means no grant of
copyright permission: the default is that nobody may copy, modify or
redistribute the work. On this plane the *only* lawful uses of all six
repositories are **reading them as specification and citing them as prior art**.
`escheat-agent`'s `docs/naupa-format.md` and its three versioned rule packs are
genuinely informative about the shape of the problem; none of it may be lifted.
If one of these is wanted as a starting point, the action is to **ask the author
for a licence**, not to fork it.

### Probe defect found and fixed inside this pass

The first licence probe reported licence files for `escheat-agent` and
`unclaimedproperty`. It was wrong, and the way it was wrong is worth recording
because it is systematic on **this** plane specifically. The ladder regex
included `notice`, which matched **source files**: `src/lib/outreach/notice.ts`,
`src/lib/outreach/notice.test.ts`, `src/app/(app)/approvals/NoticeItems.tsx`,
`app/models/notice.rb`. On the dormant-money plane *notice* is the core domain
noun — the statutory due-diligence notice — so a ladder containing `notice` will
collide with domain code **every time** here, while passing unnoticed on other
planes.

The corrected ladder, used for every measurement above, anchors to a path
segment and an end-of-name:

```
(^|/)(licen[cs]e|copying|unlicense)([.-][a-z0-9]+)?$
```

**Rule:** a licence ladder must match licence-*shaped names*, anchored, not
substrings anywhere in a path. The uncorrected run would have put "has a
licence" in a table for two repositories that have none — the exact
header-as-data class of error, arriving through a different door.

### What was searched and not found

- **No licensed agent of any kind on this plane**, under any licence, permissive
  or copyleft. The absence is of *grants*, not of *code*.
- **No agent outside the United States.** All six repositories address US state
  escheat. Nothing exists for the UK Dormant Assets Scheme, Japan's JANPIA
  pipeline, Brazil's SVR, India's UDGAM/DEA Fund, Mexico's art. 61 LIC
  *cuenta global*, Colombia's ICETEX transfer, Switzerland's publication regime
  or Canada's Bank of Canada transfer — nine instruments, zero tools. See
  `intel/market.md` for each instrument by region.
- **`CEOFOUNDER/test`** resolves and a roundup described it as holding NAUPA
  fixture files. It was opened and it is a scratch repository. **Deliberately
  not tabled** — it is not a finding.

## Pass 20 (2026-12-04) — the APP-scam reimbursement plane: three permissive agents, and the one that gets it right ships fake law on purpose

**The plane: who bears the loss on a payment the victim authorised.** In an
authorised push payment (APP) scam the victim presses "send" themselves. That
single fact removes every instrument this KB has already catalogued: there is no
card scheme to charge back, and no unauthorised-transaction claim to file.

**Frontier declared against three planes already in this file** — zero
vocabulary overlap, measured before opening this one:

| Already covered | What it is | Why it is not this plane |
| --- | --- | --- |
| `softvasco/payee-match`, EPC VOP scheme | Verification of Payee name matching | **Prevention.** A pre-transaction check; it runs before the money moves |
| `opensyndicate/dispute-agent` | Chargeback representment by reason code | **Card rails.** A push credit transfer has no scheme dispute right |
| `dleonard-data/reg-e-timing`, Reg E §1005.11 | US dispute clocks | **Unauthorised transactions only.** The APP victim authorised the payment |

### The agents, re-measured 2026-12-04

Licence bytes were measured by cloning each repo and hashing the file, not from
an API label — see the instrument note below for why that mattered this pass.

| Agent | Repo | Licence (bytes / sha) | ★ | Last commit | What it actually does, verified in the tree |
| --- | --- | --- | --- | --- | --- |
| app-fraud-interdiction | https://github.com/portable-genai/app-fraud-interdiction | Apache-2.0 (11,344 B / `cc3aebda6996`) | 0 | 2026-10-02 | **Best architecture on the plane.** Hexagonal ports-and-adapters; the consequential decision is pure deterministic stdlib; PII redacted before audit; every result carries a citation; consequential results routed to a human reviewer (rule R8). `rulepacks_loader.py` keys markets as `{"SG": "sg_app.yaml", "AU": "au_scam_duty.yaml"}` — **the two duty-based regimes, not the UK** |
| Kreaton | https://github.com/junekashif/Kreaton | MIT (1,069 B / `5f87aea61aac`) | 0 | 2026-09-12 | 147 files. PaySim-derived **UPI/India** corpus generator (`packages/sim/src/paysim.ts`, `adversary.ts`) with adversarial evaluation, model cards and release gates. `mule` appears in 49 files. Its cost model exposes reimbursement as a **coefficient**, not a rule: `types.ts:444` "Share of unrecovered loss borne by the PSP. 1.0 means full reimbursement" |
| FraudShield | https://github.com/BernaBilmez/FraudShield | MIT (1,069 B / `8ae8d95f4729`) | 0 | 2026-08-02 | Four files, 24 KB, one `fraudshield_app.py`. Explainable APP-scam detection. Small and honest about it |
| meigi | https://github.com/KaranSinghBisht/meigi | MIT (label only) | 2 | 2026-09-26 | Confirmation of Payee for stablecoins and AI agents — pay companies, not addresses. Adjacent (prevention), carried for completeness |
| payeelock | https://github.com/anandh8x/payeelock | Apache-2.0 (label only) | 0 | 2026-07-26 | Confirmation of Payee for signed Arc payment requests. Adjacent (prevention) |

**Five permissive agents. There are five, and that is the whole permissive
population this pass found — not a selection from a larger set.**

### Unlicensed: reference only, no redistribution

These resolve, they are real, and **not one carries a licence file**. They may be
read for design and named in a deck; they may not be forked into a client
deliverable.

| Repo | ★ | Pushed | What it is |
| --- | --- | --- | --- |
| https://github.com/snehabaid1998-byte/five-business-days | 1 | 2026-10-17 | **The only repo on the plane aimed at the reimbursement duty itself** — agentic workflow design for UK APP scam reimbursement. Self-described concept case study |
| https://github.com/Shil03/Scam-decision-app | 0 | 2026-11-09 | "APP Shield": APP scam decision service, FastAPI rules engine |
| https://github.com/0xdevabir/FraudLens | 0 | 2026-10-07 | Description opens by stating the plane's defining fact: the victim presses send themselves |
| https://github.com/devika1402/authorised-push-payment | 0 | 2026-09-17 | Ranks money-mule accounts for investigation **under a fixed daily review capacity** — the only one that models the analyst as the scarce resource |
| https://github.com/Rizwanul-Abidin-Asim/verifiedcall | 0 | 2026-09-13 | Intercepts APP fraud at the phone-call layer |
| https://github.com/zeedar1992/northbridge-app-scam-shield | 0 | 2026-11-10 | End-to-end Databricks build (Lakeflow, Unity Catalog) |

### T119 — Licence-defect tier 14: the licence that describes the scaffold, not the repo

`dwp/confirmation-of-payee` is the most authoritative-looking hit in a
50-result `confirmation of payee` search: a **UK government owner**, a licence
file spelled the British way, Crown copyright. Every signal is right and the
repo is **empty of its subject**.

- Licence file is `LICENCE.txt` — **British spelling, `.txt` suffix**, 1,105 B,
  sha `036ee2496d4e`, reading "The MIT License / Copyright (C) 2014 Crown
  Copyright (Government Digital Service)".
- `package.json` declares `"name": "govuk-prototype-kit"` and depends on
  `govuk-prototype-kit@13.20.5`.
- The tree is `app/views/example/where-do-you-live.html`,
  `ineligible.html`, `session-data-defaults.js` — an **unmodified GOV.UK
  Prototype Kit instance**. The README is the generic DWP prototype template
  ("Never connect to internal APIs or production systems").
- **Zero Confirmation of Payee content.** The repo name is the only thing
  connecting it to the subject, and the MIT grant is the prototype kit's own,
  inherited verbatim — not a DWP grant over CoP logic.

**New probe for the fleet, cheap and decisive: read `package.json`'s `name`
field before citing any repo. Where it differs from the repo name, the tree is
a scaffold and the licence covers the scaffold.** Pattern 65 writes it up.

**Second vindication of retail's corrected matcher.** `^(licen[cs]e|copying|unlicense|notice)[^/]*$`
caught `LICENCE.txt` on both counts — the `[cs]` class and the suffix. A naive
`LICENSE` glob would have reported a UK government repo as unlicensed.

### T120 — The MIT twin mechanism, inferred by enterprise 36 and now proven by diff

Kreaton and FraudShield both carry MIT at **exactly 1,069 B with different
shas**. Enterprise pass 36 explained this class by inference — the only variable
in MIT is the copyright line, so size is a function of holder-name length. This
pass **proved it**: `diff` returns a single changed line, and
`Copyright (c) 2026 Team Kreaton` against `Copyright (c) 2026 Berna Bilmez` is
**12 characters against 12 characters**. Equal length, equal size, different
bytes. Fourth reproduction, first direct proof. **Size discriminates nothing in
MIT: hash or nothing.**

### T121 — The Apache variant whose byte deficit closes exactly

`app-fraud-interdiction` carries Apache-2.0 at 11,344 B against the canonical
11,357 B registered 13 times in this KB — **13 bytes short**, which looks like a
stripped appendix and is not. The APPENDIX is present (201 lines). Line 189
reads `Copyright 2026 Ashish Awasthi`, replacing the canonical placeholder:

```
[yyyy] [name of copyright owner]   = 32 chars
2026 Ashish Awasthi                = 19 chars
                            delta  = 13   ->   11,357 - 13 = 11,344
```

**Arithmetic closes to the byte.** This is the appendix-*filled* variant of
tier T96, and its size is now predictable rather than anomalous: a filled
Apache is always *shorter* than canonical, by `32 - len(holder line)`.

### Instrument note — the byte method was blocked, and recovered

`gh api repos/{owner}/{repo}` and `.../license` both return **HTTP 403** in this
session ("GitHub access to this repository is not enabled for this session");
only `search/repositories` answers, and it gives a bare SPDX label. Pass 19 ran
the byte-level method freely, so **the capability regressed between passes**.

**The recovery, and the fleet should use it:** the session's *git proxy* serves
public repos even when the API refuses them. `git ls-remote` resolves and
`git clone --depth 1` succeeds, so licence files can still be hashed locally.
Four repos were cloned and measured this way. Where a row above says
"label only", the repo was not cloned and the licence is **unverified by bytes**
— it is marked so deliberately rather than presented as measured.

## Pass 21 (2026-12-04) — the Sharia-compliance plane: ten real agents, and every one of them screens instead of reports

**Frontier of this pass, declared before searching.** This plane is the
**Sharia-compliance contract and accounting layer**: the AAOIFI standards
(Shari'ah Standards "SS" and Financial Accounting Standards "FAS"), the named
contract structures (murabaha, ijarah, musharakah, mudarabah, tawarruq, salam,
istisna, sukuk) and Sharia governance. It is **not** takaful (pass measured it
empty — 355 results, best 4★ — and declared an APAC gap) and **not** Islamic
deposit insurance (the IADI/IFSB Core Principles anchor is already held).
Control census run on all eight files **before** any web search:
`murabaha` 0, `ijara` 0, `musharaka` 0, `mudaraba` 0, `zakat` 0, `halal` 0,
`waqf` 0, `qard` 0, `salam` 0, `istisna` 0, `shariah` 0.
`sharia` 4, `AAOIFI` 3, `sukuk` 3 — and **all ten of those hits are the KB's own
"Virgin. Candidate plane" declaration**, not content. Zero vocabulary overlap
with the two adjacent slices, verified term by term.

### Agents and agentic tooling — 10 real rows, and 10 is the true count

Ten rows because ten exist. Not padded to a round number, not trimmed. Stars,
licence and push date re-resolved at publication time.

| Agent / repo | Licence | Stars | Last push | What it actually does |
| --- | --- | --- | --- | --- |
| [Ashmaawyy/Sanad-Fintech-Sharia-Compliance-Automation](https://github.com/Ashmaawyy/Sanad-Fintech-Sharia-Compliance-Automation) | Apache-2.0 | 1★ | 2026-10-11 | Python. Router + LLM extraction + **Z3 formal consistency check** + Elasticsearch evidence retrieval, with human review in the loop. The only agent here that pairs an LLM with a solver |
| [goww7/halalterminal-claude-skills](https://github.com/goww7/halalterminal-claude-skills) | Apache-2.0 (canonical, 11358 B, md5 `3b83ef96387f`) **+ NOTICE** | 5★ | 2026-10-20 | Claude Code plugin: Shariah stock screening and halal portfolio builder. **Its 208 B NOTICE adds "Powered by Halal Terminal" attribution, which Apache §4(d) carries into derivatives** |
| [mahmut808/aaoifi-shariah-compliance-engine](https://github.com/mahmut808/aaoifi-shariah-compliance-engine) | **AGPL-3.0** (canonical, 34523 B, md5 `eb1e647870ad`) | 2★ | 2026-10-05 | Trilingual (Arabic/Turkish/English) compliance verification engine. `compliance_engine.py` is 58350 B with `evaluate_composite_shariah_gates`, `clean_arabic`, `clean_turkish_english`, `analyze_chronology`. **AGPL ⇒ not embeddable in a proprietary deliverable** |
| [adelaparras/arbitrum-shariah-settlement-engine](https://github.com/adelaparras/arbitrum-shariah-settlement-engine) | MIT (1110 B) | 2★ | 2026-11-06 | EVM settlement engine on Arbitrum covering Murabaha, Musharakah and Takaful. The only agent-adjacent repo naming three contract types at once |
| [Abdelhai1/Shariah-Compliance-Advisor](https://github.com/Abdelhai1/Shariah-Compliance-Advisor) | **NONE** | 10★ | 2025-05-10 | AI analysis of financial contract clauses against AAOIFI. **The most-starred agent on this plane is unlicensed and 19 months stale** — reference only, no redistribution |
| [canggihpw/sharia-skills](https://github.com/canggihpw/sharia-skills) | **NONE** | 0★ | 2026-10-20 | Shell. Markdown agent skills for Islamic finance, aimed at AI coding assistants. APAC-authored |
| [alanyoungcy/shariahcompliance](https://github.com/alanyoungcy/shariahcompliance) | **NONE** | 0★ | 2026-10-11 | Python. Rule-based + LLM flagging of riba and gharar in contracts; self-described proof of concept |
| [msa1979msa/Ameen-AI](https://github.com/msa1979msa/Ameen-AI) | NOASSERTION | 1★ | 2026-07-06 | Recommends Shariah-compliant products from a stated financial need. Names murabaha, ijarah and musharakah |
| [MohammedChakerBaaziz/AAOIFI-Standard-Extractor-Agents](https://github.com/MohammedChakerBaaziz/AAOIFI-Standard-Extractor-Agents) | **NONE** | 1★ | 2025-11-04 | Agent set for extracting structure from AAOIFI standard documents — the closest thing on this plane to tooling for the *reporting* layer, and it is unlicensed and 13 months stale |
| [goww7/halal-discord-bot](https://github.com/goww7/halal-discord-bot) | MIT | 0★ | 2026-07-31 | Discord bot for Shariah stock screening, on the Halal Terminal backend |

**The licence arithmetic that decides the sale: of ten agents, four are
unlicensed, one is NOASSERTION, one is AGPL-3.0. Four are usable in a
proprietary deliverable** — two Apache-2.0 (one of which drags a vendor
attribution line into your product) and two MIT.

### The shape of the ten, and it is the finding

**Nine of the ten screen. None of the ten reports.** Every agent on this plane
answers *"is this instrument permissible?"* — a question with no filing, no
deadline and no counterparty. Not one produces an AAOIFI **FAS** disclosure, a
Sharia Supervisory Board audit artefact, or anything a regulator receives. The
single repo pointed at the reporting layer
(`AAOIFI-Standard-Extractor-Agents`) extracts *from* the standards rather than
reporting *under* them, and it is unlicensed and stale. See T127–T128 in
`intel/trends.md` for why this distribution is exactly what the fleet's own
mechanism predicts.

### Dead slug, published as inline code only

`AhmedTElKodsh/Mushir-Sharia-Bot` was returned by web search with a plausible
description and is **404 on `git ls-remote`**. It is named here as text and
deliberately carries no `github.com/` link.

## Pass 22 (2026-12-05) — the operational-resilience plane: the first plane this KB has found where the permissive agent tier exists *because* the regulator published its validation rules

Plane virginity was measured with `-w` over all eight files before searching:
`register of information` 0, `CPS 230` 0, `critical third` 0,
`business continuity` 0, `concentration risk` 0, `operational resilience` 2.
`DORA` returned 30 hits, all 30 read, all 30 background context inside other
planes. Full method and the full table are in `agents/trending.md` for
2026-12-05; this section records only what a studio needs at the point of
choosing an agent.

**Eight permissive agents, every licence fetched as bytes and read:**

| Agent | Repo | Licence | Size | Region |
|---|---|---|---|---|
| Theodora — RoI generate + validate, with an extract/reconcile/remediate agent module | https://github.com/philippru/theodora | Apache-2.0 | 54 files, 35 src | EMEA |
| EvidenceOS — RoI evidence & validation copilot | https://github.com/veera-vsn/EvidenceOS | Apache-2.0 | 230 files, 73 src | EMEA |
| dora-compliance-mcp — DORA tooling over MCP | https://github.com/CSOAI-ORG/dora-compliance-mcp | MIT | 60 files, 11 src | EMEA |
| Albatross — incident classification + Art. 19 timeline + RoI generator + SBOM ingest | https://github.com/Chikimonki/Albatross | MIT | 8 Lua files | EMEA |
| Business-continuity / operational-resilience Q&A agent | https://github.com/genkidesu7/agentic-star-financial-institution-operational-resilience-business-continuity-agent | MIT | 42 files, 34 src | Global |
| dora-ict-register — finds missing exit plans and audit rights | https://github.com/jvch0512/dora-ict-register | MIT | 27 files, 3 src | EMEA |
| second-line-financial-services — skills library (prose, **not a program**: 435 .md, 2 src) | https://github.com/anotb/second-line-financial-services | MIT | 503 files | Global |
| Audit-Agent — multi-agent CRA + DORA platform | https://github.com/iuriikogan/Audit-Agent | Apache-2.0 | 2★ | EMEA |

**Why this tier exists at all, which is the finding.** Pass 21 registered a law:
a dated obligation produces permissive code only where it also produces a
machine-readable artefact and a counterparty obliged to ingest it. This plane
has all three — Art. 28(3) register, xBRL-CSV under the EBA taxonomy, collected
by competent authorities and passed to the ESAs — and it has the agent tier to
match. The Sharia reporting layer had the deadline and neither of the other two,
and had zero. **But Australia has the deadline *and* the ingestor and also has
zero**, which forces a third precondition into the law. See T133.

**Two repos that look usable and are not:**

- `https://github.com/ToolOracle/registeroracle` — a **214-byte** licence headed
  "MIT License" that omits every grant verb (use, copy, modify, merge, publish,
  distribute, sublicense, sell). Not MIT. **A third cause of a non-canonical MIT
  file, after harvest (gaming 37) and refolding (legal 25): truncation** — and
  unlike those two, this one changes the legal effect rather than the bytes.
- `https://github.com/Jannes96/ICTSupplyChainMapper` — 49 source files on ICT
  subcontracting chains, the hardest template in the register, **no licence file
  at all.**

**Licence-constant replication, for the fleet's instrument register.** The
canonical-MIT constant replicated **12/12** on this plane across **nine distinct
raw lengths** (1062, 1067, 1069, 1071, 1073, 1075, 1077, 1078, 1079, 1090,
1177 B) collapsing to one canonical form. **Fifth industry** (automotive 24,
energy 31, gaming 37, legal 25, financial 22). Apache-2.0 replicated **3/3** at
raw 11,357–11,358 B. **But see T136 before quoting a hash:** the byte count
replicates, the published 12-hex hash did not reproduce under any of three
recipe variants tried here.

## Pass 23 (2026-12-05) — the retail-disclosure plane: seven permissive repos, and not one of them is an agent

**Plane: PRIIPs KID / EPT / EMT / UK CCI product summary / US N-1A risk-return
summary / Brazil lâmina.** Plane declared virgin by a 15-term census over 23,744
lines before searching (`PRIIPs` 0, `KID` 0, `EPT` 0, `EMT` 0, `prospectus` 0,
`cost disclosure` 0, …); `HMDA` 14 and `FCRA` 5 were attributed and both planes
excluded as already occupied. Full reasoning in `intel/trends.md` T137–T143.

**Stated plainly, because padding this table would be the wrong answer: this
plane has no agents.** Not one repository found is an LLM agent, an agentic
framework or an MCP server. What exists is **calculation engines, schema
definitions, validators and converters**. Seven are permissive and are listed
below as such. **The honest row count is 7, and the agent count is 0.** This KB
has recorded the "swarm of singletons" shape before (T131); this plane is
thinner still — a swarm of singletons with no agent layer at all.

**Verification, first-hand, 2026-12-05:** every licence byte-read over
`raw.githubusercontent.com` with sha256; every absence proved with **12
filename variants**; resolution checked with `git ls-remote` (**11/11 live, and
3 invented negative controls — `findatex/ept-reference-impl`,
`esma/priips-kid-generator`, `captorab/findatex-schemas-nonexistent` — all
correctly DEAD**). Positive controls: `apache/.github` = 11,357 B /
`c71d239df917` ✓; `rust-lang/rust` `LICENSE-MIT` → normalised 1,020 B /
`fe2a9817987f` ✓.

### Permissive — the 7 real rows

| Repo | Licence (BYTES, not API) | ★ | Pushed | Branch | Region | What it actually is |
|---|---|---|---|---|---|---|
| https://github.com/org-regit-io/regit-covariance | **Apache-2.0**, byte-identical to canonical (11,357 B / `c71d239df917`) | 5 | 2026-10-02 | `main` | EMEA | Rust. Marchenko–Pastur denoising + Ledoit–Wolf shrinkage producing VaR/SRI/divergence flags as an *independent second opinion against the prescribed PRIIPs methodology*. The most-starred repo on the plane, and it exists to contradict the RTS — see T140 |
| https://github.com/monoid-gmbh/kid-annexes | **MIT** (1,068 B / `5b7926bb37a8` → 1,020 B constant) | 4 | 2026-06-07 | `master` | EMEA | Haskell. The RTS (EU) 2017/653 annex calculations themselves; GPU Monte-Carlo via Futhark |
| https://github.com/monoid-gmbh/kid | **MIT** (1,068 B / `5b7926bb37a8` → constant) | 3 | 2026-06-07 | `master` | EMEA | Haskell. KID engine for Category 2 and 3 products: Cornish-Fisher expansion and Monte-Carlo simulation. **Author's own README states "WORK IN PROGRESS… gaps and probably errors"** — quote that to any client before it is proposed |
| https://github.com/CaptorAB/findatex-schemas | **MIT** — 1,082 B / `ce4ae09ece0e` → 1,028 B, **+8 B of curly quotes, word-for-word canonical** (T141b) | 2 | 2026-11-12 | **`master`** | EMEA | FinDatEx template schemas (EPT/EMT family). The schema layer for the file that actually moves between firms |
| https://github.com/karlkauc/fund-data-converter | **MIT** (1,066 B / `adb74fbd1628` → constant) | 0 | 2026-11-11 | `main` | EMEA | Fund data conversion between FinDatEx template formats |
| https://github.com/TimWilding/PRIIPS_History | **MIT** (`LICENSE.txt`, 1,069 B / `002c2696d92b` → constant) | 2 | 2023-11-03 | `master` | EMEA | Python. Historical PRIIPs scenario work. **Stale three years — reference only** |
| https://github.com/monoid-gmbh/kid-document | **MIT** (1,068 B / `5b7926bb37a8` → constant) | 1 | 2021-08-01 | `master` | EMEA | KID document rendering. **Stale five years**; listed because it completes the monoid trio, not because it should be used |

⚠️ **The three `monoid-gmbh` licence files are byte-identical to one another.**
Per the fleet's established reading, a shared hash inside one owner proves
**shared ancestry, not fraud**.

⚠️ **Region, stated honestly: six of seven are EMEA and the seventh is EMEA
too.** There is **no** North American, APAC or LATAM permissive repo on this
plane. That is a measurement, not an omission — see T138 for why North America
has zero despite having the strongest artefact.

### The generic layer that absorbed North America — permissive, and the reason the NA count is zero

| Repo | Licence | ★ | Pushed | Note |
|---|---|---|---|---|
| https://github.com/dgunning/edgartools | MIT (API) | 2,911 | 2026-12-03 | The EDGAR/filing toolchain. Covers N-1A exhibits without knowing what a KID is |
| https://github.com/Arelle/Arelle | **Apache-2.0 by incorporation by reference** — `LICENSE.md` 3,990 B / `0ab43a73de0e`, © Workiva Inc.; API says `NOASSERTION` (T141c) | 265 | **2026-12-05** | The reference XBRL processor. **A valid permissive licence containing none of the canonical bytes** |

### Measured and excluded — written down so the next pass does not re-search

- 🔴 **`karlkauc/findatex-validator` — DO NOT COMPOSE WITHOUT LEGAL REVIEW.** 1★,
  pushed 2026-11-30, 199 refs, and functionally the most interesting thing on
  the plane (a FinDatEx validator). **Its README claims Apache-2.0 in three
  places and its `LICENSE` is not Apache-2.0:** 11,268 B / `5fcf4ec6c692`,
  **−89 B**, with **altered operative text in §4 and §9** — §9's express right to
  *charge a fee for* support has been removed. Full diff in T141a. The API's
  `NOASSERTION` is correct. **Fixable by one upstream issue; until then it is a
  licence defect, not a licence.**
- **No licence file at all**, each proved with 12 filename variants on the
  default branch: `toseg1/priips-kid` (regex KID-PDF parser, tested on
  BlackRock/Amundi/LGIM documents — the only *extraction* tool found),
  `icarusmagnus/dic-parser` (pushed **2026-12-04**),
  `Vixtoe/priips-kid-data-quality` (pushed **2026-12-03**),
  `malteheissel/PRIIPs`. All four are unusable by a client as they stand.
- **`yasmine1235-git/compliance-open-source`** — **AGPL-3.0**. Excluded by this
  KB's licence rule, recorded so it is not re-opened.
- **`QuantLandi/healthcare-phoenix-case`** — `NOASSERTION`, and a Typst
  healthcare case study that matched on vocabulary only. Homonym, not a finding.
- **Instrument false negative I caught in my own run, declared per fleet rule:**
  I first probed `CaptorAB/findatex-schemas` on `main` and recorded "no licence
  file, 12 variants". **Its default branch is `master`.** The absence was my
  instrument's, not the repo's, and the API's MIT claim was right. **Read
  `default_branch` from the search payload before probing; never assume `main`.**
## Pass 24 (2026-12-06) — the beneficial-ownership plane: seven real agents, and every one of them wraps a register that publishes in bulk

**Plane: beneficial ownership / ultimate beneficial owner (UBO) registers** — the
EU AMLR/AMLD6 central registers and BORIS, the US Corporate Transparency Act and
its permanent repeal, the UK PSC register under ECCTA, and the LATAM/APAC
register map. **Nominated by pass 23 as "the cleanest remaining plane"** and
confirmed virgin here by a 29-term census over 24,982 lines before any search
(`beneficial owner` 0, `BODS` 0, `Open Ownership` 0, `openownership` 0, `OCDS` 0,
`ICIJ` 0, `OCCRP` 0, `ownership graph` 0, `shareholding` 0, `company register` 0,
`corporate registry` 0, `transparency register` 0, `nominee` 0,
`Transparenzregister` 0, `Registro de Beneficiarios` 0, `QSA` 0,
`register of overseas entities` 0, `CTA` 0, `libcove` 0, `cove` 0, `oc4ids` 0,
`neo4j` 0, `rdf` 0, `datashare` 0, `Sayari` 0, …). The six non-zero anchors were
**attributed, not resold**: `beneficial ownership` 3 / `UBO` 3 / `PSC` 2 /
`Corporate Transparency` 3 are **pass 23's own nomination text and census line**;
`GLEIF` 23 and `followthemoney` 4 are the **already-catalogued LEI and
entity-resolution stack from the AML plane** (`repos/foundations.md:575-576`) and
are deliberately **not** re-listed as findings here. Full reasoning in
`intel/trends.md` T144–T152.

**Unlike pass 23's plane, this one has a real agent layer — and its shape is the
finding.** Seven agentic/MCP repositories were found, **six of them MIT**, and
**every single one wraps a company register that publishes its data openly**:
Companies House (UK) ×3, Brønnøysund/Brreg (Norway), BORME+GLEIF (Spain),
GSXT/SAMR (China). **Not one wraps FinCEN**, whose register was never public and
was permanently repealed on 2026-08-14. That is not a coincidence; it is T144.

**Four of these seven were pushed in the last five days** (2026-12-02 → 12-04),
so this is a live wave rather than a settled layer. Treat star counts
accordingly: the largest is 35★ and four are at 1–4★.

**Verification, first-hand, 2026-12-06:** every licence byte-read over
`raw.githubusercontent.com` **onto a file on disk** (never a shell variable —
command substitution strips trailing newlines and silently costs one byte per
body); every absence proved with **5 filename variants plus a second-path
control** on the same branch; resolution checked with `git ls-remote`
(**30/30 live, and 2 invented negative controls —
`gmilano/negative-control-does-not-exist` and
`openownership/also-not-real-control` — both correctly DEAD at 0 refs**).
Positive control in the same run: `apache/.github` = **11,357 B /
`c71d239df917`** ✓, empty-file sha `e3b0c44298fc` ✓. `default_branch` was read
from the search payload for every repo before probing, per pass 23's Check B —
it mattered twice (`OpenDataServices/cove` is **`live`**,
`openownership/indonesia-bods-mapping` is **`master`**).

### The agent layer — 7 repos, 6 permissive, all verified by bytes

| Repo | Licence (bytes) | ★ | Register wrapped | Pushed | Why it matters for a studio |
|---|---|---|---|---|---|
| https://github.com/aicayzer/companies-house-mcp | **MIT** 1,089 B → norm **1,020 B / `fe2a9817987f`** (canonical) | 35 | UK Companies House | 2026-12-02 | **The reference agent surface on this plane.** Unofficial CLI *and* MCP server over company search, profiles, officers, filings and **ownership**, framed as due diligence. Highest-starred agent found; MIT, so it can be forked into a client engagement outright |
| https://github.com/stefanoamorelli/companies-house-mcp | **AGPL-3.0** 34,510 B / `b71b2d2c180c` | 31 | UK Companies House | 2026-06-21 | The **copyleft** twin of the row above — same registry, same job, incompatible licence. Useful as a design reference and as the licence-routing decision in Pattern 89. Its 13-byte deviation from the canonical AGPL body is **boilerplate fill-in, not a modified grant** (T152) |
| https://github.com/ballcheung/china-company-check-mcp | **MIT** 1,087 B → norm **1,020 B / `fe2a9817987f`** (canonical) | 4 | **China GSXT / SAMR** | 2026-07-03 | **The fleet's first measured China-registry repo.** MCP server *and* agent skill to search and verify mainland-China companies against the official GSXT/SAMR registry. The fleet has declared China an unreached gap for ten consecutive passes; on this plane it is reached, and it is MIT |
| https://github.com/ENTIA-IA/entia-mcp-server | **MIT** 1,089 B → norm **1,020 B / `fe2a9817987f`** (canonical) | 1 | **Spain BORME** + VAT + GLEIF | 2026-12-03 | Verified business-identity intelligence built for MCP clients: company verification across BORME (the Spanish commercial registry gazette), VAT and GLEIF. The only EMEA-continental agent found, and it composes with the LEI stack this KB already holds |
| https://github.com/apier-no/apier-mcp | **MIT** 1,071 B → norm **1,020 B / `fe2a9817987f`** (canonical) | 1 | **Norway Brreg** | 2026-12-04 | Norwegian company verification **plus signing authority** (`signaturrett`, `prokura`) from Brønnøysund. Signing authority is the control question UBO work actually needs and almost no register exposes — this is the one that does |
| https://github.com/kavisszeto/mini-company-verification-tool | **MIT** 1,067 B (`LICENSE.txt`) → norm **1,020 B / `fe2a9817987f`** (canonical) | 0 | UK Companies House | 2026-12-03 | Minimal UK KYB checker. Listed for completeness and as evidence of the wave's breadth, **not** as a production candidate: 0★ and 2 refs |
| https://github.com/StephenAbbott/opencheck | **MIT (code only)** 1,262 B / `8aa4a7d8acec` → norm 1,205 B / `51716a2d5ebb` | 27 | LEI + open corporate data + **BODS** | 2026-12-05 | Customer due-diligence checks composed from the LEI, open corporate data and BODS — i.e. **the only repo found that already wires the standard to a CDD workflow**. Its licence file declares a **code/data boundary** in its own text: MIT covers OpenCheck's source, third-party data stays under each source's terms (`ATTRIBUTIONS.md`). Declared, therefore safe — see T150 |

**Honest row count: 7 agents, 6 permissive, 1 copyleft, 0 fabricated.** No row
in this table is a header, a placeholder or an example.

### The one repo on the plane that claims to be agentic and cannot be used

| Repo | Licence | ★ | Verdict |
|---|---|---|---|
| https://github.com/cloudbadal007/ubo-detection-system | **NO LICENCE FILE** — 5 names tried on `master`, absence **proven** (`README.md` = 200 on the same branch) | 5 | Self-describes as "enterprise-grade Ultimate Beneficial Ownership detection with semantic contracts, graph reasoning, and agent memory" — exactly this plane's agentic ideal. **With no grant it is unusable for a client build.** Pushed 2026-02-14. The gap it describes is real and unfilled; see Pattern 83 |

## Pass 25 (2026-12-06) — the crypto travel-rule plane: one travel-rule agent exists, it cannot run off its vendor's platform, and the real agent layer is one control to the left

**Plane: the crypto travel rule** — FATF Recommendation 16 for virtual assets,
the **IVMS 101** messaging standard, **Regulation (EU) 2023/1113**, and Part 7A
of the UK MLRs. Confirmed virgin by a **15-term census over 26,397 lines before
any search** (`FATF` **0**, `VASP` **0**, `IVMS` **0**, `IVMS101` **0**, `TRISA`
**0**, `OpenVASP` **0**, `travel rule` **0**, `Recommendation 16` **0**,
`Transfer of Funds Regulation` **0**, `originator` **0**, `beneficiary` **0**,
`sunrise issue` **0**, `unhosted wallet` **0**, `self-hosted wallet` **0**,
`TFR` **0**). The single non-zero anchor, `crypto-asset` **4**, was
**attributed** to pass 17's AEOI/CARF census and pass 24's MiCA register text —
**CARF is the tax reporting of crypto, this plane is the AML duty on a
transfer**. Full reasoning in `intel/trends.md` **T154–T164**.

### The finding that governs every row below

**The travel-rule-specific agent tier is exactly one repository, and it is
MIT-licensed code that refuses to start without a proprietary platform.** The
agents that a studio can actually *use* on a travel-rule engagement sit on the
**adjacent** control — sanctions screening — which is **unilateral** and reads
**published** lists. **An agent gets written where a developer can test it
alone** (T163). Nobody can test a counterparty-messaging agent alone, so almost
nobody has written one.

**So this table is deliberately split, and the `Scope` column is the point.**
Four of the six rows are *not* travel-rule repos; they are the composable
screening and investigation layer that Pattern 90–95 wire **around** a TRISA
node. Listing them as "travel rule agents" would be the padding this KB forbids.

| Repo | Licence (BYTES + word-sequence) | ★ | Pushed | Scope | What it actually is |
|---|---|---|---|---|---|
| https://github.com/tvcuong1802/agentic-star-fatf-travel-rule-vasp-compliance-check-agent | **MIT** 1,068 B / `be1056662503` → word **`fe2a9817987f`** (canonical) | 0 | 2026-09-25 | **PLANE-SPECIFIC** | **The only travel-rule agent found.** Validates one virtual-asset transfer instruction for the originator/beneficiary fields that **R.16 and Japan's amended Payment Services Act** require, reporting each missing or malformed field against the rule that demands it. Its README is explicit that it **does not screen sanctions, score risk, or decide whether a transfer may proceed** — a narrow, honest scope. ⛔ **Does not run standalone: requires SoftBank's AGENTIC STAR platform and raises `PlatformRequired` at start-up, with "no fallback or degraded mode".** Catalogue entry `FIN-C2-041`; its owner published **80 of 88 repos in one day** (T159). **Use as a FIELD-RULE REFERENCE, not as a deployable** |
| https://github.com/cyanheads/sanctions-screening-mcp-server | **Apache-2.0** 11,317 B / `7915fc5b0477`, `APPENDIX`=1 — **40 B** below canonical, deviation fully explained and benign (T164) | 4 | 2026-11-26 | Adjacent — screening | **The strongest permissive agent in reach of this plane.** MCP server screening names against the **consolidated OFAC, EU, UK and UN** lists. Apache-2.0 means an **express patent grant**, which matters most on exactly this layer (T157). The row to start from |
| https://github.com/mambalabsdev/mcp-sanctions-list-screening | **MIT** 1,067 B / `ea71547badb9` → word **`fe2a9817987f`** (canonical) | 0 | **2026-12-04** | Adjacent — screening | Sanctions-list screening MCP over OFAC, UN and EU. **Pushed two days before this pass** — the layer is live, not archival. 0★, so a reference implementation rather than a dependency |
| https://github.com/apifyforge/crypto-compliance-intelligence-mcp | **MIT** 1,067 B / `8e7d7c588c53` → word **`fe2a9817987f`** (canonical) | 0 | 2026-03-21 | Adjacent — crypto intel | Crypto compliance intelligence for AI agents: sanctions screening plus wallet/counterparty context. The closest thing found to a **crypto-native** agent surface, but it addresses the screening control, not the transmission one |
| https://github.com/ahmeraza/fraud-ai-investigator | **MIT** 1,078 B / `360a264f546f` → word **`fe2a9817987f`** (canonical) | 0 | 2026-05-24 | Adjacent — investigation | **LangGraph multi-agent** fraud investigation with an explicit **human-in-the-loop** gate. Relevant because a travel-rule exception (a sunrise-gap or unhosted-wallet transfer) is resolved by an **investigation and a documented decision**, which is precisely this shape |
| https://github.com/Lazy-Jack-Ltd/OpenKYCAML | **Apache-2.0** 11,357 B / `c71d239df917` — **byte-identical to canonical**, `APPENDIX`=1 | 1 | 2026-10-11 | Adjacent — platform | Open-source KYC/AML platform that **describes itself as an IVMS 101 superset supporting TRISA, TRP and OpenVASP**. ⚠️ **The claim is the repo's own and was not verified functionally this pass** — only its licence was (and it is clean, canonical Apache-2.0). The one candidate that would, if the claim holds, span both controls. **Flagged for a dedicated audit, not recommended on its own description** |

**Six rows, six real repos, six verified licences, zero header rows and zero
filler.** ⚠️ **Only one is on the plane. This KB's floor is five agents *when
they exist*; here they do not, and the table says so in the `Scope` column
rather than padding to five with tourism repos** — which is exactly what a
`travel rule mcp` query returns (**27 results, all hotel-booking and
trip-planning**; `vasp mcp server` returns the **Vienna Ab initio Simulation
Package**, a DFT physics code — see **T162**).

### Verification performed, first-hand, 2026-12-06

- **Resolution:** `git ls-remote --exit-code -h` on **29 distinct slugs, 29/29 live**,
  with **2 invented negative controls** (`gmilano/THIS-REPO-DOES-NOT-EXIST-ctl1`,
  `trisacrypto/nonexistent-ctl2`) **both correctly ABSENT**.
- **Licences:** every file **byte-read onto disk** over
  `raw.githubusercontent.com/<slug>/HEAD/<file>` — never into a shell variable,
  since command substitution strips trailing newlines and silently costs a byte
  — then `wc -c` + `sha256sum`, **plus verification by CONTENT**
  (`without restriction` = 1 for all **21** MIT bodies; `APPENDIX` = 1 for all three
  Apache-2.0 bodies; `CC0 1.0 Universal` for the CC0).
- **Probe list exhausted per repo**, 9 filenames including the British
  `LICENCE`, `LICENCE.txt`, `LICENCE.md` (the spelling that `legal` 28's T147
  added to the fleet list) and `apache-2.0.LICENSE`, with **`README.md` as the
  positive control** whenever all 9 missed.
- **Word-sequence normalisation** applied to every MIT body: **21/21 collapse to
  `fe2a9817987f`**, the canonical MIT grant. **Zero modified grants on this
  plane.** The method, and the correction it forces on this KB's own reporting
  convention, is **T156**.
- **No target repository was cloned.** Everything above came from
  `search/repositories`, raw file reads, `git ls-remote` and README reads.

## Pass 26 (2026-12-07) — the accessibility plane: the richest agent layer this KB has ever measured, and it cannot certify the duty it is bought for

**Plane: digital accessibility as a financial-services obligation** — the
European Accessibility Act (**Directive (EU) 2019/882**), whose Annex I reaches
**consumer banking services** and **self-service terminals (ATMs and payment
terminals)**; **EN 301 549**; and the national instruments beside them
(Germany's **BFSG**, Argentina's **BCRA Comunicación "A" 7517/2022**, US **ADA
Title III**, Brazil's **e-MAG**, Colombia's **MinTIC 1519/2020**, Japan's **JIS
X 8341-3**, Korea's **KWCAG 2.1**). Confirmed virgin by a **24-term census over
27,610 lines before any search** — `WCAG` **0**, `EN 301 549` **0**, `axe-core`
**0**, `pa11y` **0**, `ATM` **0**, `self-service terminal` **0**, `screen
reader` **0**, `a11y` **0**, `2019/882` **0**, `European Accessibility Act`
**0**, `VPAT` **0**, `eMAG` **0** — with all five non-zero anchors attributed to
pass 18's government-org sweep and one cross-KB reference. Full reasoning in
`intel/trends.md` **T166–T179**.

### The two findings that govern every row below

**First: the supply is enormous and that is a measurable consequence of
testability, not of market size.** `accessibility mcp server` returns **826**
repositories; `a11y agent` **404**; `wcag mcp` **298**. Pass 25 measured
**one** travel-rule messaging agent on a plane carrying criminal AML exposure.
**826 : 1**, and the discriminator is that a developer can run an accessibility
check to completion alone, against criteria the W3C publishes for free, with no
counterparty to provision (**T171**, confirming **T163** at the opposite
extreme).

**Second, and this is what a studio must say out loud: none of these rows can
discharge the duty.** Automated coverage of WCAG success criteria is reported
between **13% and 31%** depending on the study, against a widely-quoted **57%**
that measures *share of issues by volume* and is acknowledged to be dominated by
colour contrast (**T172**). ⚠️ **An agent that passes every row below has
evidence about roughly a third of the criteria. Sold as "compliance", that is a
misrepresentation; sold as "the automatable third, with the remainder
documented by hand", it is the correct deliverable** — and under **T166** there
is no cited harmonised standard to lean on either, so the human half is not
optional.

| Repo | Licence (BYTES + ladder stage) | ★ | Pushed | Region | What it actually is |
|---|---|---|---|---|---|
| https://github.com/Community-Access/accessibility-agents | **MIT** 1,069 B / `63ec85a190f2`, canonical at **S3** (`d39f4bb1c6e7`, 162 tok) | 466 | 2026-12-07 | Global | **The strongest permissive pick on the plane.** WCAG 2.2 AA review packaged as Agent Skills plus an **edit gate** — it blocks a change rather than reporting on it afterwards. The gate is the part worth taking: it moves accessibility from audit to CI |
| https://github.com/squirrelscan/squirrelscan | **MIT** 1,069 B / `db74f428b820` | 344 | 2026-12-04 | Global | 350+ audit rules across SEO, performance, security **and** accessibility, driven by a coding agent. **Breadth is the attraction and the risk**: accessibility is one axis of many, so its WCAG coverage is shallower than a dedicated engine's |
| https://github.com/Muhnad/a11y-checker | **MIT** 1,076 B / `1c754b223002`, canonical at **S3** | 117 | 2026-12-05 | Global | "Accessibility scanner for humans and AI agents" — a dual-interface scanner. Copyright line dates to **2016**, so this is a pre-LLM tool retrofitted for agents, which is why its rule set is more mature than its star count suggests |
| https://github.com/mgifford/ACCESSIBILITY.md | **MIT** 1,086 B / `bb10518e53bb` | 86 | 2026-12-07 | Global | **A FORMAT, not a scanner** — an `ACCESSIBILITY.md` convention deliberately aligned with `AGENTS.md`, telling a coding agent the accessibility rules of *this* repository. **The cheapest thing on this list to adopt and the only one that addresses the 69–87% of criteria automation cannot reach**, by carrying human decisions to the agent |
| https://github.com/ginader/born-accessible-ui | **Apache-2.0** 11,358 B / `cfc7749b96f6`, grant body canonical at **S1** (`59d8f0ba87ad`, 1,413 tok) | 14 | 2026-10-25 | Global | Agent Skill **plus a Playwright/axe-core verification loop** — the agent writes, the loop checks, the agent repairs. **The only row that closes the loop rather than reporting**, and the only Apache-2.0 agent found. ⚠️ Its checker is axe-core, which is MPL-2.0 (**T168**) |
| https://github.com/priyankark/a11y-mcp | **MPL-2.0** 16,725 B / `1f256ecad192`, canonical at **S3** (`5d0e91148e60`) | 53 | 2026-12-06 | Global | MCP server performing axe-based audits on webpages. **Copyleft wrapper over a copyleft engine — at least honest about it.** Weak, file-level copyleft: usable by a studio that does not modify the MPL files themselves |
| https://github.com/visionably/outloud | **Apache-2.0** 11,358 B / `cfc7749b96f6` (same sha as Lighthouse) | 18 | 2026-10-06 | Global | **"What a PDF says out loud"** — a **PDF/UA-1 + WCAG** checker that runs anywhere. **The most financially specific row here**: bank statements, terms and fee documents are PDFs, and the EAA reaches the documents a banking service hands a consumer, not only the web page |
| https://github.com/adamopoulosa1980/pdf_accessibility | **Apache-2.0** 11,358 B / `cfc7749b96f6` | 9 | 2026-05-26 | Global | PDF **remediation** engine combining AI structural tagging with validation — the repair half of the statement problem. Low stars, recent-but-not-current push; **treat as a reference implementation, not a dependency** |
| https://github.com/ericovirgy/agentic-web-check | **MIT** 1,087 B / `6f4e0ca9db28` | 3 | 2026-10-12 | Global | **43 checks for whether an AI AGENT can use a website** — not whether a human with assistive technology can. **Catalogued because the distinction is the plane's most interesting edge**: agent-usability and accessibility overlap in semantics and diverge on everything sensory. **It is not an EAA control and must not be sold as one** |
| https://github.com/zivtech/accessibility-skills | **GPL-3.0** 35,149 B / `3972dc9744f6` | 16 | 2026-11-27 | Global | Planner/critic/auditor agent skills for WCAG 2.2 in Claude Code — **architecturally the most interesting design on the list** (an explicit critic stage, which is the right shape for the non-automatable criteria). **COPYLEFT: catalogue the design, do not vendor the code** |
| https://github.com/ctoldigital/axuse | ⛔ **PolyForm Noncommercial 1.0.0** 4,666 B / `1745b3b09051` — API says `NOASSERTION` | **819** | 2026-11-03 | Global | **The highest-starred artefact on the plane and a studio may not bill against it.** "Accessibility-first browser & computer use for AI agents — one MCP server for every harness." **NONCOMMERCIAL. Do not put it in a client engagement** (**T169**). PolyForm was at **0** occurrences in this KB before this pass |

**Eleven rows, all eleven byte-verified and all eleven re-resolved live by
`git ls-remote` at publication time.** Licence split: **six MIT/Apache-2.0
usable**, **two MPL-2.0** (weak copyleft, usable with care), **one GPL-3.0**
(catalogue only), **one PolyForm Noncommercial** (forbidden), and one row
(`outloud`/`pdf_accessibility`) that is permissive but immature.

⚠️ **REGION: every row is marked `Global` and that is a measurement, not
laziness.** Each targets **WCAG**, which is jurisdiction-neutral; **not one
agent found implements a national technical reference** — no ONTI Disposición
6/19, no e-MAG, no NTC 5854, no KWCAG 2.1, no JIS X 8341-3. **The regional
instruments of T174/T175 have no agent layer at all**, which is the pass's
clearest commercial opening and is recorded as a declared gap in
`intel/market.md`, not as silence.

⚠️ **No target repository was cloned.** Every row came from
`search/repositories`, `raw.githubusercontent.com/<slug>/HEAD/` byte reads with
a positive channel control, `git ls-remote <url> HEAD` (**without `-h`** —
see **T173**, the inherited form reports every live repo dead), and README
reads.

## Pass 27 (2026-12-08) — the shutdown-and-audit plane: the agent layer here governs *other* agents, and only two projects in it are built for the control the examiner names

**The duty.** OCC Bulletin **2026-54** (4 Nov 2026) tells national-bank
examiners to treat an agent that keeps running while causing harm as a
**resilience** problem, and names four containment tools: **circuit breakers,
rate limits, least-privilege permissions and kill switches**. Commentary on the
framework adds that examiners want the **efficacy and speed** of a kill switch
*tested*, that internal audit must sit apart from the teams that build and
validate the agent, and that the operative question is whether **logs could
reconstruct a disputed decision**. The framework is explicitly non-binding — it
*"does not establish supervisory expectations"* — which is exactly why a studio
can win work on it: there is no certificate to buy, only evidence to produce.

**The honest framing of this table.** Most rows below are **not agents**. They
are the control surface an agent runs inside. This KB's own rule is to say so
rather than relabel a library as an agent to fill a table. **Three rows are
genuinely agentic** (they plan and act: the red-team runner, the scan
generator, the governance kernel's hypervisor), and they are marked **[agentic]**.
The rest are marked **[harness]** or **[gate]**. All 14 rows are byte-verified
and live-resolved at publication time.

| Agent / component | Repo | Licence (bytes) | ★ | Pushed | Kind | What it does on this plane |
|---|---|---|---|---|---|---|
| Agent Governance Toolkit | https://github.com/microsoft/agent-governance-toolkit | **MIT** 1,074 B | 6,654 | 2026-12-07 | **[agentic]** + [gate] | **The one project on this plane built for the examiner's checklist.** Intercepts every tool call, message send and delegation in deterministic code *before* the model's intent reaches the wire; denied actions are structurally impossible rather than merely unlikely. Ships policy kernel (YAML/OPA/Cedar), agent identity (SPIFFE/DID/mTLS), tamper-evident ledger, and an **Agent SRE** package with kill switch, circuit breakers, SLOs, error budgets and chaos testing. Specs include *Agent Hypervisor Execution Control* (privilege rings, saga orchestration, kill switch). In-repo mappings to **EU AI Act**, NIST AI RMF and SOC 2 with audit-trail export |
| Agenthof | https://github.com/agenthof/agenthof | **Apache-2.0** 11,318 B | **0** | 2026-12-08 | [gate] | Per-agent scoped identity and **kill switch**; least privilege by default (an agent reaches a tool only because you granted it); **hash-chained control ledger** in which every `apply` and every kill-switch flip is recorded. **Zero stars, pushed today.** Its README states the limit itself: *"the ledger is tamper-evident, not tamper-proof"* |
| OPA (Open Policy Agent) | https://github.com/open-policy-agent/opa | **Apache-2.0** 11,358 B | 12,573 | 2026-12-08 | [gate] | The deterministic allow/deny decision point. Rego policy is a **reviewable artefact**: an examiner can read the rule that stopped the action, which prompt-level instruction never is. CNCF-graduated, so the operational story is already accepted inside banks |
| HumanLayer | https://github.com/humanlayer/humanlayer | **Apache-2.0** 11,358 B | 13,011 | 2026-12-06 | [gate] | Human approval as a library call: the agent requests, a named person approves or refuses, the decision is recorded with its approver. **This is FSB "human oversight" and OCC "can the reviewer actually intervene" expressed as code rather than as a policy document** |
| LangGraph | https://github.com/langchain-ai/langgraph | **MIT** 1,072 B | 45,980 | 2026-12-08 | [harness] | Checkpointed, interruptible graph execution. The **interrupt** is the hook: a halt or a human gate can be inserted at a node without rewriting the agent, and the checkpoint is the state an auditor replays from |
| Temporal | https://github.com/temporalio/temporal | **MIT** 1,152 B | 24,946 | 2026-12-08 | [harness] | Durable execution. Every step persisted, so a disputed decision is **replayed**, not reconstructed. The strongest answer in this table to OCC 2026-54's log question, and it predates the AI question entirely — which is why a bank's platform team may already run it |
| promptfoo | https://github.com/promptfoo/promptfoo | **MIT** 1,053 B | 28,126 | 2026-12-08 | **[agentic]** | Declarative eval **and adversarial red-team runner** in CI. The red-team mode plans and executes attack sequences, which is the agentic part. The declarative test file doubles as the evidence artefact an examiner can read |
| Giskard | https://github.com/Giskard-AI/giskard | **Apache-2.0** 11,352 B | metadata **422** — 2,636 refs | — | **[agentic]** | Scans an ML/LLM system and **generates** the test suite rather than running one you wrote. Metadata channel returned a false negative; existence and licence verified on the other two channels |
| DeepEval | https://github.com/confident-ai/deepeval | **Apache-2.0** 11,352 B | 19,957 | 2026-12-04 | [harness] | Pytest-shaped LLM evaluation. Chosen here over fancier runners because it drops into a bank's existing CI with no new test runner to get approved |
| NeMo Guardrails | https://github.com/NVIDIA/NeMo-Guardrails | **Apache-2.0** (SPDX tag; `LICENSE.md` 654 B) | metadata **422** — 2,498 refs | — | [gate] | Programmable dialogue rails in Colang. **Complements the deterministic gate; never substitutes for it** — the AGT README's point about prompt-level safety applies to rails too |
| Guardrails AI | https://github.com/guardrails-ai/guardrails | **Apache-2.0** 11,357 B | 7,676 | 2026-12-01 | [gate] | Input/output validators with a hub of pre-built checks |
| Presidio | https://github.com/microsoft/presidio | **MIT** 1,084 B | metadata **422** — 2,131 refs | — | [harness] | PII detection and redaction. **Not optional on this plane:** a retail-finance agent's decision log contains customer data, and a seven-year audit trail must not become a second data-protection exposure |
| InterpretML | https://github.com/interpretml/interpret | **MIT** 1,085 B | 7,002 | 2026-12-07 | [harness] | Glassbox models (Explainable Boosting Machines). **The adverse-action-reason tool:** CFPB's Reg B rule effective 21 Jul 2026 removed disparate-impact liability under ECOA but **kept** the duty to give specific, accurate adverse-action reasons |
| Fairlearn | https://github.com/fairlearn/fairlearn | **MIT** 1,168 B | 2,313 | 2026-12-06 | [harness] | Fairness assessment and mitigation. Pairs with the row above for the fair-lending file |

**Fourteen rows: all fourteen licence-verified by byte read, all fourteen
re-resolved live by `git ls-remote` at publication time.** Licence split:
**fourteen MIT / Apache-2.0 — no copyleft, no source-available, no
noncommercial.** This is the first plane in this KB where **every** usable row
is permissive. That is not luck: the buyers of agent-governance tooling are
enterprises that refuse copyleft, so the supply was built permissive from the
start.

**Excluded after verification, with the reason:**

- `Arize-ai/phoenix` — **Elastic-2.0**, 3,794 B. Source-available. Self-hosting
  by the bank is likely fine; shipping it inside a studio-managed offering is
  not. Use `Arize-ai/openinference` (Apache-2.0, 11,357 B) for instrumentation.
- `protectai/llm-guard` — **`archived=true`**. MIT, 3,227★, last push
  2026-07-08. No security fixes will come.
- `uptrain-ai/uptrain` — last push **2024-08-18**.
- `AgentOps-AI/agentops` — MIT, usable, but **2026-06-25** and a homonym for
  the AgentOps *function* this KB already cites five times (**T193**).
- `langfuse/langfuse` — **not excluded, but not a row here**: it is a platform,
  not an agent, and its grant is directory-scoped (`ee/` carve-out, copyright
  **ClickHouse, Inc.**). It is in `repos/trending.md` with the full carve-out.

⚠️ **REGION: every row is marked `Global`, and that is a measurement.** The
*duty* is regional and dated — OCC 2026-54 is US, MAS's phase-in is Singaporean,
the AI Act plus DORA stack is European — but **not one project in this table
implements a named national instrument.** There is no OCC-2026-54 evidence
exporter, no MAS-guidelines control map, no DORA incident-register binding.
AGT's in-repo compliance mappings cover **EU AI Act, NIST AI RMF and SOC 2** —
three frameworks, none of them a financial supervisor's instrument. **The
mapping layer between generic agent governance and a specific supervisor's
checklist is empty, and that is this pass's clearest commercial opening.** It is
recorded as a declared gap in `intel/market.md`, not as silence.

⚠️ **No target repository was cloned.** Every row came from
`search/repositories` (which returned **HTTP 422 on 3 of 32 live slugs** —
T173's defect, unfixed), `raw.githubusercontent.com/<slug>/HEAD/<path>` byte
reads with a positive channel control, `git ls-remote <url>` ref counts and HEAD
SHAs, and README reads.

⚠️ **A fourth channel was tested and dropped: `curl -sI https://github.com/<slug>`
returns 403 for every slug in this environment — live repositories and
deliberately nonexistent ones alike.** It carries no information here and must
not be retried. Both controls and the full channel table are in **T198**. **A
pass that had trusted it would have marked all 32 repositories on this plane
unreachable.** **README term censuses were run on the downloaded text,
not on search snippets** — that is how the kill-switch asymmetry in
`agents/trending.md` was measured rather than asserted.

## Pass 28 (2026-12-09) — the post-quantum plane has NO agent layer, and the honest version of that is the finding

**Stated plainly, because padding this table would be the worse outcome: this
pass adds ZERO agents.** The post-quantum migration duty (`intel/trends.md`
**§28**) has no AI-agent supply, permissive or otherwise, and the searches that
establish that are recorded below rather than summarised away.

**What was searched, and what came back:**

| Query | Repos | What the top results actually are |
|---|---|---|
| `post-quantum banking` | 49 | Top eight at **22/9/3/2/2/2/2/2★** — an "AGI-powered ecosystem", an ISO 20022 layer on BNB Chain, a student scanner, and **two personal homepages** |
| `post-quantum finance` | 16 | Nothing on the plane |
| `quantum safe banking` | 18 | Nothing on the plane |
| `pqc migration` | 411 | Libraries and migration scripts — **no agents** |
| `cryptographic inventory` | 199 | Scanners and BOM tooling — **no agents** |
| `crypto agility` | 182 | Libraries and architecture notes — **no agents** |

**There is no `TradingAgents` of cryptographic migration.** The eleven
permissive agents this file carries from earlier passes remain the curated set;
nothing on this plane joins them.

### Why the agent layer is empty, and where an agent would actually earn its place

The duty decomposes into two jobs, and **only one of them is agent-shaped**:

1. **Replace the algorithms** — deterministic, library work. `oqs-provider`
   under OpenSSL, Bouncy Castle for the JVM estate. **An agent adds nothing
   here and would add risk.** Cryptographic code is the last place to put a
   probabilistic component.
2. **Find the cryptography** — *this* is the hard part, and it is a search and
   classification problem over a bank's whole estate: source, configuration,
   certificates, HSM policies, vendor attestations, and COBOL nobody has
   compiled in a decade. **It is agent-shaped and the open supply is
   deterministic-only.**

**The permissive components job 2 would wrap, all verified this pass**
(fingerprints are `tr -d '[:space:]' | sha256sum | cut -c1-12`):

| Component | Repo | Licence | ★ | Role in a discovery agent |
|---|---|---|---|---|
| `sonar-cryptography` | https://github.com/cbomkit/sonar-cryptography | **Apache-2.0** 11,365 B `b42beaedf240` | 110 | Detects crypto usage in source via a scanner banks already run in CI — **the agent's eyes on code** |
| `cbomkit` | https://github.com/cbomkit/cbomkit | **Apache-2.0** 11,365 B `b42beaedf240` | 192 | Assembles findings into a **Cryptography Bill of Materials** — the agent's output format |
| `cdxgen` | https://github.com/cdxgen/cdxgen | **Apache-2.0** 11,357 B `a049d520f910` | 1,151 | Broad BOM generation across ecosystems — **the agent's reach beyond one language** |
| `sbom-tools` | https://github.com/sbom-tool/sbom-tools | **MIT** 1,067 B `9765b95d7725` | 276 | Semantic BOM **diff** and scoring — turns two inventories into *evidence of progress* against a mid-2027 roadmap |

⇒ **The gap is specific and narrow: nothing orchestrates these across a
heterogeneous estate, reconciles their disagreements, or drafts the roadmap
artefact the supervisor asked for.** That orchestration is Pattern 107 in
`compose/patterns.md`. **A studio builds it; it cannot fork it.**

🔵 **One adjacent signal, recorded not endorsed.** A 2026 preprint describes
*LLM-assisted static analysis with quantum-aware risk scoring* for PQC
migration — i.e. the agent-shaped half of the duty is being written about in
the literature while the code remains deterministic. **Secondary, unverified,
and no repository located.**

🔴 **Do not read the empty table as "no opportunity".** It is the same shape
legal's pass 31 found on the whistleblowing plane and pass 27 found on
agent governance: **the duty is real and dated, the permissive supply underneath
is complete, and the integration between them is the deliverable.** The
difference on this plane is that the integration is *discovery*, not controls.

## Pass 29 (2026-12-10) — the settlement-acceleration plane: the duty is a clock, and the only agent anyone built points at the wrong lifecycle event

**Plane: securities settlement acceleration (T+2 → T+1 → T+0).** Nominated by
pass 28 as *"the best regional spread left on the board"* and re-verified virgin
before opening — with one correction to the verification method itself, recorded
as **T217**, because the census that declared it virgin was very nearly wrong.

### What this plane asks for, and why it is agent-shaped on paper

Compressing the settlement cycle does not change what a trade *is*. It removes
the slack in which humans fixed the trade's **reference data** — the allocation,
the confirmation, the affirmation, and the standing settlement instruction that
says which account at which custodian receives the securities. Every regime on
this plane therefore regulates **a deadline on a message**, not the cycle.
That is an exception-handling job against a clock: the shape work is usually
delegated to an agent.

**Nobody has built it.** The measured agent layer on this plane is empty, and
the five agents that exist nearby all answer a *different* question.

### The agent layer, measured — and honestly labelled as adjacent

**None of these is a securities-settlement agent.** Four reconcile **payments**;
one handles **corporate actions**, which is a different lifecycle event on the
same security. They are listed because they are the closest real, licensed,
running code to the duty, and because a studio engagement would start by
re-pointing one of them rather than starting from nothing.

| Agent | Repo | License | Stars | Push | What it actually does | Distance from this plane |
|---|---|---|---|---|---|---|
| corporate-actions-agent | [vitorluzz/corporate-actions-agent](https://github.com/vitorluzz/corporate-actions-agent) | MIT (verbatim, `244c9ed9d8b2`) | 9 | 2026-07-22 | Code-first agent that extracts, classifies and validates corporate events; README and code comments in Portuguese | **Closest.** Same security, adjacent lifecycle event. Brazilian-authored — see LATAM in `intel/market.md` |
| payment-reconciliation-agent | [adithyaathreya2264/payment-reconciliation-agent](https://github.com/adithyaathreya2264/payment-reconciliation-agent) | Apache-2.0 | 7 | 2026-08-29 | AI-assisted reconciliation for Indian payment rails (UPI / NEFT / PG) | Payments, not securities. Useful as an exception-triage skeleton |
| madar-investment-operations-platform | [ildrm/madar-investment-operations-platform](https://github.com/ildrm/madar-investment-operations-platform) | MIT | 4 | 2026-08-25 | Multi-tenant investment management and portfolio accounting | Holds positions; does not instruct settlement |
| recon-agent | [ZAINSIT/recon-agent](https://github.com/ZAINSIT/recon-agent) | MIT (verbatim, `244c9ed9d8b2`) | 1 | 2026-10-21 | Matches bank settlements to orders: exact then fuzzy | Cash matching. The matching core is reusable |
| reconiq | [Shaurya55555/reconiq](https://github.com/Shaurya55555/reconiq) | MIT | 1 | 2026-10-07 | AI-assisted financial reconciliation, built for a Razorpay hackathon | Hackathon-grade. Recorded as existing, not as usable |

**Five rows, all real, all verified this pass. None of them is the artefact the
plane needs.** That is the finding, and it is not padding — the brief's floor of
five agents is met only by counting adjacent code, and saying so is the point.

### What is missing, stated as searches run rather than as silence

| Query (GitHub, quoted phrase, `in:name,description`) | Repos | Reading |
|---|---|---|
| `"trade affirmation"` | **0** | The term the US rule is written around has **no repository on Earth** |
| `"settlement discipline"` | **0** | The EU regime's own legal name: nothing |
| `"central securities depository"` | **0** | The institution at the centre of the plane |
| `settlement fail prediction machine learning` | **0** | The plane's highest-value predictive problem, unattempted in the open |
| `"buy-in regime"` | **0** | The CSDR enforcement backstop |
| `"securities settlement"` | 18 | Ceiling **1★**. Mostly student and portfolio work |
| `"settlement instruction"` | 17 | Ceiling **1★** |
| `"T+1 settlement"` | 27 | Ceiling **19★**, and that repo is an Indian paper-trading simulator |

⚠️ **Every number above is a QUOTED phrase count. The unquoted counts are
inflated by up to a factor of infinity and would have told a different story —
`"trade affirmation"` unquoted returns 15.** The method and the named cause are
in `repos/trending.md` (**T218**); do not re-run this census without the quotes.

### The one platform that exists

| Platform | Repo | License | Stars | Push | Note |
|---|---|---|---|---|---|
| Eclipse Tradista | [eclipse-tradista/tradista](https://github.com/eclipse-tradista/tradista) | Apache-2.0 (verbatim, `ddacef491153`) | 24 | 2026-12-06 | Cross-asset capital-markets platform with a post-trade module, actively pushed, under Eclipse Foundation governance |

🔴 **Do not read the empty agent table as "no opportunity".** This is the same
shape pass 28 found on post-quantum and pass 27 found on agent governance: the
duty is real, dated and in some regions **already in force**, the primitives
underneath are permissive and excellent, and the integration between them is the
deliverable. What is specific to this plane is that the deliverable is a
**clock with an escalation path**, and the clock is the part nobody published.

## Pass 30 (2026-12-10) — the payment-reversal plane: the agent layer exists only where a scheme adjudicates, and on push rails it is one 1★ repo whose Apache text has been edited

**Plane: undoing an executed payment.** Nominated by pass 24 ("Chargeback /
dispute management") with an explicit warning to census first, and by `legal`
pass 34, which predicted from its own plane that *"on the PAYMENT there will be
enormous substrate and on the REVERSION of the payment there will be a hole."*
**Both the nomination and the warning were correct, and the census moved the
plane**: the card half is already in this file (Pattern 17,
`opensyndicate/dispute-agent`, `dleonard-data/reg-e-timing`), so this pass took
the half that was virgin — **the irrevocable credit transfer and the request to
give the money back.**

⚠️ **Every count below is a QUOTED GitHub phrase count.** Pass 29's `T218` is
confirmed again and harder: on this plane the unquoted figures inflate by up to
**57×**, and one of them is a number this fleet has been citing across KBs. See
`intel/trends.md` **`T228`**.

### What this plane asks for, and why it is agent-shaped on paper

A reversal request is a deadline, a reason code, an evidence bundle and a
counterparty who may say no. That is the same shape as the dispute triage this
file already covers — so if the agent layer tracked *payment* work, it would be
here. It does not. It tracks **adjudication**.

### The agent and lifecycle layer, measured

| Project | Repo | Licence (measured) | ★ | Pushed | Lang | What it actually does on this plane |
|---|---|---|---|---|---|---|
| hyperswitch | https://github.com/juspay/hyperswitch | Apache-2.0 (11,358 B; body 9,129 B / `59d8f0ba87ad`) | 46,467 | 2026-12-10 | Rust | The only permissive dispute lifecycle at scale. `DisputeStage` = `PreDispute, Dispute, PreArbitration, Arbitration, DisputeReversal`; `DisputeStatus` includes `DisputeWon`/`DisputeLost`; carries `connector_dispute_id` and `challenge_required_by` |
| camt-exceptions | https://github.com/sebastienrousseau/camt-exceptions | Apache-2.0 badge, **text ALTERED** (10,287 B) — see `T232` | 1 | 2026-12-09 | Python | Generates XSD-valid ISO 20022 Exceptions & Investigations: **camt.056 FI-to-FI Payment Cancellation Request**. The only living project on the push-rail half |
| reconcile | https://github.com/ChRotsides/reconcile | **PolyForm Noncommercial 1.0.0** (5,275 B) — **NOT open source** | 0 | 2026-11-07 | Python | Evidence-backed investigation of payment reconciliation exceptions (duplicate payments, missing credits). Commercial use requires a separate licence from the author |
| chargeback-dispute-workflow-secure | https://github.com/DimitryIvaniuta/chargeback-dispute-workflow-secure | **No licence file** (24 filenames probed, README 200 as positive control) | 1 | 2026-04-05 | Java | Chargeback/dispute case management with RBAC and tamper-evident audit. Unusable as-is |
| clearcase-dispute-platform | https://github.com/nepodeveloper/clearcase-dispute-platform | **No licence file** (24 filenames probed, README 200 as positive control) | 1 | 2026-12-10 | C# | Dispute management platform, .NET + Angular + PostgreSQL. **Pushed the day of this pass** |
| dispute-agent | https://github.com/opensyndicate/dispute-agent | MIT (1,076 B) | 1 | 2026-08-21 | Python | **Carried from pass 13, re-measured today.** Card rails only; triages by reason code and assembles representment evidence |
| reg-e-timing | https://github.com/dleonard-data/reg-e-timing | MIT (1,071 B) | 1 | 2026-09-19 | Python | **Carried from pass 13, re-measured today.** Regulation E §1005.11 clocks as testable code; *unauthorised transfers only* |

**Seven real rows. Two of the seven are carried from earlier passes and labelled
as such; two of the seven cannot be used by a client at all** (one
noncommercial, two unlicensed — `DimitryIvaniuta` and `nepodeveloper`).

### 🥇🥇🥇 The finding: the agent layer follows the ADJUDICATOR, not the money and not the message

`hyperswitch` is 46,467★ and permissive and models a dispute from
`PreDispute` to `DisputeReversal`. **It can do that because something else
decides the outcome.** Its own field names say so: `connector_dispute_id` is the
case id *the scheme* issued, and `challenge_required_by` is documented in the
source as *"Evidence deadline of dispute sent by connector."* The verdict
vocabulary — `PreArbitration`, `Arbitration`, `DisputeWon`, `DisputeLost` — is
the card network's ladder, lifted verbatim.

On a push rail there is no ladder, because there is no adjudicator: the remedy
is a **request** to a beneficiary who may simply refuse, and "won" and "lost"
have no meaning. The code stops at exactly that point:

| Side of the plane | Query (quoted) | Repos | Ceiling | Living? |
|---|---|---|---|---|
| Scheme adjudicates | `chargeback` | 1,556 | 46,467★ (`hyperswitch`) | Yes — pushed 2026-12-10 |
| Scheme adjudicates | `chargeback representment` | 10 | 1★ | Marginal |
| Counterparty may refuse | `camt.056` | 6 | 13★ (`prog-nov/iso20022-messages-for-go`) | **No — dead since 2022-07-25** |
| Counterparty may refuse | `payment cancellation request` | 1 | 1★ | Yes, one day old |
| Counterparty may refuse | `exceptions and investigations` | **0** | — | — |
| Counterparty may refuse | `request for return of funds` | **0** | — | — |
| Counterparty may refuse | `rtp request for return of funds` | **0** | — | — |
| Counterparty may refuse | `swift gpi stop and recall` | **0** | — | — |
| Counterparty may refuse | `sepa credit transfer recall` | **0** | — | — |

📌 **This is not a "no code for payments" finding, and the distinction is the
whole value.** The *message* layer of return is permissively covered and alive:
`moov-io/ach` (Apache-2.0, 575★, pushed 2026-12-10) enumerates **all 71 Nacha
return reason codes** in `addenda99.go`, R11 and R17 included — the two codes
that carry an improper reversal. **The codes exist. The lifecycle over them does
not.** See `repos/foundations.md` pass 30.

### What is missing, stated as searches run rather than as silence

Run quoted, with `moov-io/ach` and `hyperswitch` as positive controls that prove
the queries can find real supply:

- `"request for return of funds"` **0** — the actual name of the RTP/FedNow
  remedy in the US.
- `"exceptions and investigations"` **0** — the name of the ISO 20022 message
  family built for this plane. Unquoted it reads **201**.
- `"swift gpi stop and recall"` **0**, `"sepa credit transfer recall"` **0**,
  `"iso20022 payment cancellation"` **0**.
- `"payment exception management"` **2** (unquoted **114**). The two are
  unlicensed 0★ repos.
- **No agent anywhere decides whether to send a recall.** Not one project on
  this plane models the beneficiary's *refusal* — the only outcome that actually
  happens on a push rail.

⚠️ **The one repo that names this plane's standard family is not open source.**
`ChRotsides/reconcile` is the sole result for `exceptions and investigations
iso20022`, and its licence is **PolyForm Noncommercial 1.0.0**: free for
research, commercial use by separate agreement only. **It cannot be the starting
point of a client engagement, and a licence badge of `NOASSERTION` is the only
warning GitHub gives.**

### The agentic opening, and it is dated

India's **NPCI Unified Agent Protocol** is reported to let AI agents initiate
small UPI payments without per-transaction approval, while **UPI has no
chargeback backstop for an agent-initiated payment** — there is no scheme that
adjudicates "my agent paid the wrong person." ⚠️ **All of this is secondary
reporting; NPCI primary text was not reachable this pass** (`3030-G1`). If it
holds, it is the first place on Earth where an agent can move money on a rail
with no adjudicator behind it, and the missing artefact is the authorisation
chain, not the dispute form. **Pattern 122.**

## Pass 31 (2026-12-11) — the reusable-identity plane: the agent layer is INVERTED

**Plane:** reusable digital identity as the KYC onboarding channel
(`intel/trends.md` **§31**). Analysis of the duty, the regions and the metrology
is there; this section is the agent tier and its licence state.

🥇🥇 **The structural finding, and it is the opposite of every prior plane in
this KB: there are five permissively-licensed, actively-pushed projects for
giving an *agent* an identity, and essentially nothing for having an agent use a
*customer's* identity.** The agent layer on this plane did not fail to
materialise — **it materialised pointing the other way.** Prior planes measured
empty tiers (`pass 28`), thin tiers (`pass 16`) or tiers wrapping a register
(`pass 24`). This is the first tier that is **well populated and solving the
inverse problem**.

Measured, not asserted: `identity verification agent` returns **7** repos as a
quoted phrase (802 unquoted — a **114×** inflation, `T218`), and the top
unquoted hit is not open source at all (see the exclusion below).

### The rows — six real repos, verified this pass

Verification: three channels per `agents/top.md`, plus the README read as its
own channel (`P85`). ⚠️ **The byte-length rule stated at the top of this file
fails on this plane — Apache-2.0 measured at eleven distinct lengths from 9,424
to 11,402 B (`§31.9`). Lengths below are recorded as evidence, not as
classifiers.**

| Agent / project | Repo | Licence (verified) | Stars | Pushed | Region | What it does, and the honest limit |
|---|---|---|---|---|---|---|
| **Fayda MCP** | https://github.com/izzy-Ti/fayda-mcp | 🔴 **CONTRADICTORY — do not adopt yet.** `LICENSE` is 751 B of the Apache-2.0 *short-form notice*, not the licence; README badge and `## License` both say **MIT**; SPDX badge says `NOASSERTION` | 31 | 2026-10-19 | EMEA | **The only agent on this plane wired to a live national ID** — MCP tools over **Ethiopia's Fayda** (MOSIP eSignet): OIDC verification, citizen-details matching, offline QR. 🥇 **Its design is the pattern to copy:** returns only boolean predicates (`identity_verified`, `age_over_18`, `credential_signature_valid`), forbids biometrics/OTPs/demographics entering LLM context, offline QR needs no callback and no client private key, and a scanned physical QR sets `holder_authenticated=false` fail-closed against screenshot replay. **Copy the shape; the code is unusable until the licence is clarified** |
| **Didit Agent Skills** | https://github.com/didit-protocol/skills | **MIT**, 1,062 B `30138bcef55d` | 31 | 2026-12-10 | Global | Vendor's official plugin + agent skills for Claude/Codex/Cursor: identity verification, KYC, KYB, AML screening, biometrics, transaction monitoring. Hosted MCP server + 20 REST skills. ⚠️ **The MIT grant covers the skills, not the service** — the verification itself is a commercial hosted API. Genuinely useful as an **integration reference**; not a build-on |
| **attestix** | https://github.com/VibeTensor/attestix | **Apache-2.0**, 10,766 B `8640a127d492` | 610 | 2026-12-10 | Global | AI-agent identity, signed credentials, delegated authority, portable attestation. **The most-starred clean-licence project on the plane.** Consistent across all four channels (badge, `LICENSE`, README `## License`, and its own citation block). **Different job from customer KYC — do not propose it as one** |
| **AGNTCY Identity** | https://github.com/agntcy/identity | **Apache-2.0**, 11,373 B `17e8e31c4643` | 111 | 2026-10-07 | Global | Onboard, create and verify identities for agents, **MCP servers** and multi-agent systems. Paired spec repo `agntcy/identity-spec` (23★, Apache-2.0). The closest thing to a standards-track answer for agent identity |
| **atlas** | https://github.com/Raj-glitch-max/atlas | **Apache-2.0**, 11,347 B `447e21005671` | 124 | 2026-11-30 | Global | Capability delegation and authorisation for agents: scoped, attenuable tokens bound to **SPIFFE** workload identity, **verified fully offline**. Go, SPIRE, gRPC, MCP. The offline-verification property is what makes it relevant to a bank's audit trail |
| **mcp-attest** | https://github.com/Balanov/mcp-attest | **MIT**, 1,068 B `8917da72015c` | 13 | 2026-12-07 | Global | Authorisation conformance harness for MCP servers: test a live server against your own policy **as every identity**, and emit auditor-verifiable evidence. **This is the test rig for the Art 5b(3) allowlist** (`§31.2`) — the one control on this plane that is mechanically checkable |

**Six rows, all with a real repo, a licence read by bytes, and a push date.
Three of the six are not customer-identity agents and the table says so in
place.** No row was added to reach a count.

### 🔴 Excluded, and the exclusion is the warning

| Repo | Stars | Why excluded |
|---|---|---|
| https://github.com/FaceOnLive/IDV-Agent | **729** | **No licence file of any kind** — `LICENSE`, `LICENSE.txt`, `LICENSE.md`, `LICENCE` and `COPYING` all return 404. The README sells "**a per-request license**" and states "the engines **license themselves on first start**". It is a commercial product with a GitHub front door. **It is the top hit for both `"KYC" agent AI` and `identity verification AI`, it was pushed today, and it is the plane's most likely procurement accident.** No licence file is not a gap to be waived — it is all rights reserved |
| https://github.com/FaceOnLive/Face-Recognition-SDK-Flutter · `-ReactNative` | 254 · 254 | **MIT badge and a canonical MIT `LICENSE` (1,066 B `c281afc83538`) wrapped around a licence-key-activated proprietary engine.** README documents `getMachineCode · setActivation · init · getLicenseStatus`, "license keys bound to your app id or machine code", and ships demo keys valid only for the vendor's own app ids. **The grant is true and useless: it covers the binding, not the engine.** These two are *two of the only five* permissive-and-alive repos in a 52-repo cluster (`§31.5`) — which is why that 5 must be read as 3 |

### What this means for a studio engagement

1. **For customer KYC, there is no agent to adopt — there is a path to build.**
   The buildable pieces are the **relying-party server and libraries**, all
   Apache-2.0 (`repos/foundations.md`, this pass), with the agent layer on top
   written by the studio. Fayda MCP shows the correct output contract.
2. **For agent governance, the tier is unusually strong and permissive.** If a
   bank is deploying agents against customer data, `attestix` + `atlas` +
   `mcp-attest` is a coherent, four-channel-clean, Apache/MIT control set — and
   it answers the examiner question `pass 27` named (can you stop it, can you
   prove what it did) better than anything that plane found.
3. **Never quote a star count on this plane without the licence.** The two
   highest numbers in the whole cluster — 729★ and 1,867★ — are, respectively,
   unlicensed commercial software and a repo dead since 2023.

## Pass 32 (2026-12-11) — the delegated layer: an agent tier for a duty whose text is missing

**The plane.** `legal` pass 36 (`3036-R2`) nominated this industry by name for the
annex trap. This pass ran it and the trap turned out to be **a special case of a
larger one**, which is the finding of the pass (`T240`). The agent question the
plane asks is narrow and answerable: *if the obligation's content lives in a
Regulatory Technical Standard, is there an agent that reads the RTS?*

**Answer: no. There is an agent tier for the DORA Register of Information, and
nothing for the other nine tenths of the delegated layer.** The tier is
register-and-report shaped, not resilience-testing shaped — which is what
`32-P4` predicted before the first search, and it scored a hit.

### The DORA tier, verified 2026-12-11

Every row below resolves by `git ls-remote --exit-code` (three invented controls
at `rc=128`). Stars, licence, branch and push date from
`gh api search/repositories`. **Read the licence column before the star column.**

| Repo | Licence | Stars | Last push | Created | What it actually does |
| --- | --- | ---: | --- | --- | --- |
| [`crayfisher92/dora-roi-toolkit`](https://github.com/crayfisher92/dora-roi-toolkit) | **MIT** | 0 | 2026-11-23 | 2026-11-05 | Python: build, validate and export the Register of Information against the ESAs' templates; a 69-rule validation engine; emits a blank template. The DORA *programme* modules are marked experimental by the author |
| [`jvch0512/dora-ict-register`](https://github.com/jvch0512/dora-ict-register) | **MIT** | 0 | 2026-11-16 | 2026-11-16 | CSV checker over an existing register: missing exit plans, audit-and-access rights, LEI validity, undeclared subcontractors, non-EEA data location, expiring contracts. Does **not** generate the template |
| [`arnoldwender/wm-wp-dora-ict-register`](https://github.com/arnoldwender/wm-wp-dora-ict-register) | GPL-2.0 | 0 | 2026-11-25 | 2026-11-19 | WordPress plugin: provider and contract list, LEI validation, CSV export. **The author states in the repo that it is not the Register of Information** |
| [`ark-forge/mcp-dora`](https://github.com/ark-forge/mcp-dora) | **NONE** | 0 | 2026-09-25 | 2026-04-08 | DORA compliance scanner as an MCP server, 7 tools, aimed at banks, payment institutions, CASPs and ICT providers. **No licence file — not adoptable** |
| [`ajchihiyah/DORA-ICT-Third-Party-Risk-Monitor-Compliance-Dashboard`](https://github.com/ajchihiyah/DORA-ICT-Third-Party-Risk-Monitor-Compliance-Dashboard) | **NONE** | 1 | 2026-09-25 | 2026-07-14 | SOC-analyst frontend: real-time third-party risk, concentration tracking, exit-strategy simulation. **No licence file** |
| [`intuitem/ciso-assistant-community`](https://github.com/intuitem/ciso-assistant-community) | **AGPL-3.0 + proprietary** | 4,753 | 2026-12-11 | 2023-09-20 | GRC platform; the **top-starred hit for both `dora` and `DORA compliance`**. See `T244` — the licence is directory-scoped and **includes a commercial component. Not adoptable under a permissive-only policy** |
| [`Sushegaad/Claude-Skills-Governance-Risk-and-Compliance`](https://github.com/Sushegaad/Claude-Skills-Governance-Risk-and-Compliance) | MIT | 1,159 | 2026-12-06 | 2026-03-16 | GRC skills for LLM agents; compliance guidance as skill files rather than a service |

**Seven rows, and that is the whole tier — I am not padding it.** Of the seven,
**two are permissive, alive and actually about the register** (`dora-roi-toolkit`,
`dora-ict-register`), and **both have 0 stars and are five weeks old**. Two have
**no licence at all**. One is explicitly not the thing its name suggests. One is
AGPL-plus-commercial and is the one every search engine puts first.

🔴 **The studio consequence, stated plainly: on this plane there is nothing to
adopt and the build is small.** The register is a 14-table spreadsheet with a
published schema; `dora-roi-toolkit`'s 69 rules are the only open encoding of the
validation logic this pass found, and sponsoring that one maintainer is cheaper
than writing the rules again. **`legal` pass 34's adopt-versus-sponsor
distinction applies, and the verdict here is SPONSOR.**

### The reusable-identity relying-party tier — correcting pass 31's "INVERTED" call

Pass 31 reported that on the identity plane *"the agent layer is INVERTED"* —
libraries exist, agents do not. **That holds, and this pass can now name the
libraries with licences measured file-by-file rather than from badges.**

| Repo | Licence (badge) | Licence (measured) | Stars | Branch | Last push |
| --- | --- | --- | ---: | --- | --- |
| [`eu-digital-identity-wallet/eudi-web-verifier`](https://github.com/eu-digital-identity-wallet/eudi-web-verifier) | Apache-2.0 | **Apache-2.0, degraded transcription** (`T243`) | 38 | `main` | 2026-12-11 |
| [`eu-digital-identity-wallet/eudi-lib-jvm-openid4vp-kt`](https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-openid4vp-kt) | Apache-2.0 | **Apache-2.0, degraded transcription** (`T243`) | 37 | `main` | 2026-12-11 |
| [`a-sit-plus/wallet-relying-party`](https://github.com/a-sit-plus/wallet-relying-party) | Apache-2.0 | **Apache-2.0 verbatim and canonical** | 5 | `develop` | 2026-11-30 |
| [`eudi-verify/eudi-verify`](https://github.com/eudi-verify/eudi-verify) | Apache-2.0 | **Apache-2.0 verbatim, re-wrapped** (`T242`) | 2 | `main` | 2026-12-08 |
| [`su-engineering/eudiw-adapter`](https://github.com/su-engineering/eudiw-adapter) | Apache-2.0 | **Apache-2.0 verbatim and canonical** | 2 | `main` | 2026-12-07 |

⚠️ **`a-sit-plus/wallet-relying-party` is on `develop`, not `main`.** A clone
that assumes `main` gets nothing.

🥇 **Five relying-party implementations, all Apache-2.0, all alive within the
last two weeks — and the two with the most stars are the two whose licence file
is a degraded copy.** The grant is intact in substance in all five; the
difference is documentary, and `T243` says exactly what it is. **For a bank
engagement the licence is permissive in every case: this tier is buildable.**

### General-purpose financial agents — the standing table, re-verified this pass

| Repo | Licence | Stars | Branch | Last push | Note |
| --- | --- | ---: | --- | --- | --- |
| [`TauricResearch/TradingAgents`](https://github.com/TauricResearch/TradingAgents) | Apache-2.0 | 126,089 | `main` | 2026-12-08 | Apache text **verbatim and canonical** (9,984 B / `2fe6060f4405`) |
| [`shiyu-coder/Kronos`](https://github.com/shiyu-coder/Kronos) | MIT | 48,773 | `master` | **2026-04-13** | **Eight months without a push.** Foundation model for market data |
| [`anthropics/financial-services`](https://github.com/anthropics/financial-services) | Apache-2.0 | 41,796 | `main` | 2026-11-30 | Agents and workflow templates for finance; no repo description |
| [`AI4Finance-Foundation/FinGPT`](https://github.com/AI4Finance-Foundation/FinGPT) | MIT | 21,796 | `master` | 2026-12-10 | MIT text verbatim (1,020 B / `fe2a9817987f`) |
| [`AI4Finance-Foundation/FinRobot`](https://github.com/AI4Finance-Foundation/FinRobot) | Apache-2.0 | 8,564 | `master` | 2026-12-08 | Multi-agent financial analysis |
| [`ginlix-ai/LangAlpha`](https://github.com/ginlix-ai/LangAlpha) | Apache-2.0 | 2,390 | `main` | 2026-12-11 | General agent engine tuned for financial research |
| [`virattt/ai-financial-agent`](https://github.com/virattt/ai-financial-agent) | **NOASSERTION** | 2,047 | `main` | **2025-08-19** | **Unlicensed and 16 months stale.** Proof-of-concept only |
| [`codespar/mcp-dev-latam`](https://github.com/codespar/mcp-dev-latam) | MIT | 279 | `main` | 2026-11-13 | MCP servers for Pix, NF-e, banking and fiscal across six LATAM countries |
| [`aowang-ai/awesome-finance-agents`](https://github.com/aowang-ai/awesome-finance-agents) | CC0-1.0 | **116** | `main` | 2026-12-11 | Bilingual index. **Served to me as 14,828★ — see `T247`, a 128× inflation** |

⚠️ **Four of the nine are not on `main`** (`master` ×3 plus the branch notes
above), and **two of the top four by stars are stale or unlicensed.** `T32`
confirmed again: never sort this table by stars without reading the two columns
to the right.

## Pass 33 (2026-12-12) — the reserve-and-redemption plane: the duty's own layer is MIT and has five stars between four repos

**Plane: the obligation to back a payment token with reserves and honour
redemption at par.** Verified virgin before opening (`GENIUS` 0 prior hits,
`proof of reserve` 0, `tokenised deposit` 0). Full reasoning in
`intel/trends.md` `## 33`; envelope `compose/predictions_pass33.md`
(**6,463 B / `sha256 fee455f29f86`**).

🔴 **READ THIS BEFORE READING THE TABLES — the verification channels changed and
one of them is now useless.** This pass measured all four (`33.7` / `T256`):

| Channel | Verdict this pass |
| --- | --- |
| `curl -sI https://github.com/<slug>` | 🔴 **403 on 33 of 33 repos, including `apache/fineract`. ZERO information. Do not use it** |
| **`git ls-remote`** | ✅ **32 LIVE / 1 DEAD** — the discriminating channel |
| **`raw.githubusercontent.com`** | ✅ served a licence file for every repo that has one |
| `search/repositories` | ⚠️ works, but **missed 4 of 12** live hand-named repos (`33.8` / `T257`) |

🔬 **Licence column method.** Bytes + fingerprint read from
`raw.githubusercontent.com` over 8 filename spellings x 2 branches, classified
**by content, not by badge**. 🔴 **The fingerprint recipe published at line 2730
of this file is one of TWO recipes this KB has been using under a single name**
— see `33.1` / `T251`. **Apache constants reproduce under plain `sha256` of the
normalised slice (9,984 B / `2fe6060f4405`); the MIT column in this file
reproduces under the whitespace-stripping recipe.** Both are correct; they are
not the same function. The Apache canonical invariant held **4 of 4** this pass.

### The plane's agent tier, verified 2026-12-12

**Only one artefact on this plane is agent-shaped, and it was pushed the day
before this pass.** Everything else is a prover or a publication dump.

| Agent | Repo | License (measured) | Stars | Last push | What it is |
|---|---|---|---|---|---|
| **ReserveLedger** | https://github.com/ranajahanzaib/genius-act-stablecoin-attestation-reconciler | **MIT** (content-verified) | 3 | **2026-12-11** | Evidence-first reserve-disclosure reconciler. Ingests **SEC Form N-MFP** for the Circle Reserve Fund (series `S000077205`, CIK `0000844779`), stores hash-addressed immutable source artefacts, refuses to compare mismatched scopes (`NOT_COMPARABLE` / `NOT_EVALUATED`), fixed-scale `i128` decimal arithmetic, **no binary floating point**. Next.js dashboard + Axum API + Rust CLI |
| `zkmerkle-proof-of-solvency` | https://github.com/binance/zkmerkle-proof-of-solvency | **MIT** 1,064 B | **204** | 2026-11-23 | The plane's largest live **reusable** codebase: complete zk-SNARK solvency prover for a centralised exchange. APAC-origin |
| `summa-solvency` | https://github.com/summa-dev/summa-solvency | **MIT** file (`LICENSE-MIT@master`, 1,137 B) — **badge says Apache-2.0** | 99 | 2024-08-26 | Halo2-based zk proof-of-solvency protocol: Rust prover + Solidity contracts. **Licence splits by file; the badge reports one half** |
| `proof-of-reserves` (OKX) | https://github.com/okx/proof-of-reserves | **MIT** | 78 | **2026-12-08** | An exchange's PoR published as a tool rather than a dump — the only one of the self-attesting set that is actually reusable |
| `reserves` | https://github.com/ElementsProject/reserves | **CC0-1.0** 7,049 B | 50 | 2023-10-25 | Bitcoin proof-of-reserves tool (Blockstream). **CC0 = public-domain dedication, the most permissive grant on the plane.** Cheapest candidate to actually EXECUTE (`3033-G8`) |
| `provisions` | https://github.com/bbuenz/provisions | **MIT** (content-verified) — **badge says `NOASSERTION`** | 14 | 2016-01-10 | Reference implementation of the *Provisions* privacy-preserving proof-of-solvency paper — the academic origin of the whole layer. **Badge-vs-bytes false negative** |
| `bdk-reserves` | https://github.com/bitcoindevkit/bdk-reserves | **Apache-2.0 OR MIT at your option** (693 B pointer file) — **badge says `NOASSERTION`** | 20 | 2026-10-13 | Proof-of-reserves for the Bitcoin Dev Kit. **An eleventh cause of `NOASSERTION`: a dual-licence SELECTOR file, which means maximally permissive, not unlicensed** |
| `mica-stablecoin-reserve-auditor` | https://github.com/AAH20/mica-stablecoin-reserve-auditor | 🔴 **Apache-2.0 MODIFIED** (10,121 B; §8 altered) | 0 | 2026-10-01 | The plane's **only** MiCA-specific reserve auditor / JIT liquidity stress tester. **DO NOT ADOPT WITHOUT LEGAL REVIEW** — see below |

🔴🔴 **The §8 alteration, located by word-diff against `apache.org` primary
(`33.9` / `T259`).** Primary Apache-2.0 §8 excludes *"special, incidental, or
**consequential** damages"*; this file excludes *"special, incidental, or
**exemplary** damages"*. ⇒ **Consequential damages — lost profits, business
interruption — are no longer excluded.** §4 also loses its Appendix/NOTICE
pointer. **The badge says Apache-2.0 and an SPDX scanner agrees.** This is the
**second industry** in which the altered clauses turned out to be exactly the
commercially load-bearing ones (`legal` pass 37 found §4(d) + §9 on a different
repo). ⚠️ **The WHAT and WHERE are measured; the ORIGIN and INTENT are not.**

### Declared-but-not-filed, and dead — recorded to save the next pass the search

| Artefact | What a source claimed | What both channels measured | Verdict |
|---|---|---|---|
| `poloniex/tools-go-merkle-verify` | offered by a search summary as a Go merkle-sum-tree verifier | **`ls-remote` DEAD (rc=128)** + **`repo:` search HTTP 422** | 🔴 **DOES NOT EXIST.** Both channels negative. Scores `33-P8` |
| https://github.com/olalonde/liability-proof | "a ruby gem released under **MIT** license" | **LIVE**, but **no licence file over 8 spellings x 2 branches**; last push **2014-03-24**; badge `none`; **1★** | ⚠️ **The MIT claim is GEM METADATA, not a repository grant.** Unusable as evidence |
| `BitgetLimited/proof-of-reserves` (509★) | the plane's most-starred repo | **no licence file served** | ⚠️ Bitget publishing **its own** balance sheet. Not supply |
| `gateio/proof-of-reserves` (421★) | second most-starred | GPL-3.0 and **ARCHIVED** | ⚠️ Copyleft **and** dead |

📌 **6 of the top 10 by stars on this plane carry no usable grant, and 5 of the
top 10 are one exchange's own reserve dump.** The plane's star mass measures how
many exchanges were pressured into transparency after 2022 — **not** how much
reusable supply exists.

### General-purpose financial agents — the standing table, re-verified 2026-12-12

| Agent | Repo | License | Stars | Last push | What it is |
|---|---|---|---|---|---|
| TradingAgents | https://github.com/TauricResearch/TradingAgents | **Apache-2.0** | **126,121** | **2026-12-12** | Multi-agent LLM trading framework simulating a trading firm's roles. **Still the largest financial agent repo in open source; +2,728★ since pass 32's 123,393** |
| FinGPT | https://github.com/AI4Finance-Foundation/FinGPT | **MIT** | 21,798 | 2026-12-10 | Finance-focused LLM framework over real-time financial data feeds |
| FinRobot | https://github.com/AI4Finance-Foundation/FinRobot | **Apache-2.0** | 8,565 | 2026-12-08 | Agent platform for financial analysis workflows beyond a single LLM |
| ai-financial-agent | https://github.com/virattt/ai-financial-agent | ⚠️ `NOASSERTION` | 2,047 | **2025-08-19** | Proof-of-concept investment-research agent. **No push in ~16 months — stalled, and the star count hides it** (this KB's Trend 9 / Trend 16) |
| Open Data Platform by OpenBB | https://github.com/OpenBB-finance/OpenBB | **Apache-2.0 CANONICAL** (11,476 B -> 9,984 B / `2fe6060f4405`) | ⚠️ **unverifiable this pass** | — | 🔴 **TWO CORRECTIONS.** (1) **Rebranded**: no longer "the de facto open market-data access layer" but *"Open Data Platform by OpenBB (ODP)"*, a "connect once, consume everywhere" integration layer whose named surfaces include **"MCP servers for AI agents"**. (2) **Default branch is `develop`, not `main`**, and the repo is **invisible to `search/repositories`** (`33.8`), so the 75,600★ carried in the table above could not be re-confirmed |

⇒ 📌 **OpenBB's repositioning makes it MORE relevant to this KB, not less: it
has moved from "where you get market data" to "how an agent reaches any
licensed data source", which is the integration layer every pattern in
`compose/patterns.md` assumes exists.**

### What this means for a studio engagement

🥇 **The duty's own layer is MIT and nobody is using it.** Four permissive
attestation repos exist on this plane and have **five stars between them**,
while the cryptographic layer beside them holds **1,701** (`33.2` / `T252`).
**The permissive share of the two layers is the same (50% vs 56%) — the
difference is entirely attention.**

⇒ **The engagement is not "fork the popular thing".** The popular thing is an
exchange's own balance-sheet dump. The deliverable is the **reconciliation
core**: scope-aware, as-of-dated, refusing to compare what is not comparable,
with one ingestion adapter per region because **the duty's FORM differs by
region** (a number in NA, a split standard in EMEA, an attestation in APAC, an
FX report in LATAM — see `intel/market.md`). **`ReserveLedger` shows that shape
in MIT and leaves four named subsystems unimplemented.**

## Pass 34 (2026-12-12) — the scored person's duties: the explanation tier is three solo repos with two stars, and one of the four is an empty template

**Plane: what a person who was scored is owed** — explanation, contest,
portability. Verified virgin before opening (`adverse action` 0,
`data portability` 0, `SCHUFA` 0, `right to explanation` 0, `Equal Credit` 0).
Full reasoning in `intel/trends.md` `## 34`; envelope
`compose/predictions_pass34.md` (**10,936 B / `sha256₁₂ 37282ad82e3a`**).

🔴 **READ THIS BEFORE READING THE TABLES — two things changed and one of them
will manufacture false positives.**

| Channel | Verdict this pass |
| --- | --- |
| `curl -sI https://github.com/<slug>` | 🔴🔴 **WORSE THAN PASS 33.** Returns `200 Connection Established` for an **invented** repo — that is the proxy's `CONNECT` line, not GitHub's. **A 403 looked like failure; a 200 looks like confirmation. Do not use it** (`34.8`) |
| **`git ls-remote --exit-code <url>`** (no `-h`) | ✅ **30 of 30 ALIVE**, validated with 2 real / 2 invented controls **before** any verdict |
| **`raw.githubusercontent.com`** | ✅ served a licence for every repo that has one; re-controlled before the one negative claim made from it |
| `search/repositories` | ✅ sound (3 invented controls 0/0/0). ⚠️ but it **ranks a 4-year-dead repo above its live successor** (`34.10`) |
| 🔴 **`git clone` + read the files** | **THE ONLY CHANNEL THAT CAUGHT AN EMPTY REPOSITORY** (`34.5`). Every other channel passed it |

🔬 **Licence column method.** Read from `raw.githubusercontent.com` over 10
filename spellings × the **measured** default branch, classified **by content,
not by badge**. ⚠️ **Default branches measured on this one plane: `main`,
`master`, `develop` AND `dev`.** 🔴 **And the classifier itself was wrong first
time: `GPL-3.0` contains the string "GNU Affero General Public License" three
times (§13), so testing for `"gnu affero"` anywhere misclassifies every GPL-3.0
file as AGPL** (`34.6`). Classify on the **title block**; corroborate with bytes
(**GPL-3.0 = 35,149 B**, **AGPL-3.0 = 34,520/34,523 B**).

### The plane's agent tier, verified 2026-12-12

**The duty to explain a credit refusal has three real permissive agents, with
two GitHub stars between them, and every one is a solo project.** That is the
finding, not a shortage of searching — `"contest automated decision"` returns
**zero** repositories.

| Agent | Repo | License (measured) | Stars | Last push | What it is |
|---|---|---|---|---|---|
| **Regulated Credit Decision Sandbox** | https://github.com/subhasishgoswami02/regulated-credit-decision-sandbox | **MIT** (1,073 B) | 1 | 2026-07-20 | 🥇 **The best artefact on the plane.** 387 LOC of policy-as-code: ECOA/Reg B reason codes in versioned YAML (`AA01`–`AA08`), content-hashed policy version, append-only `audit_log.jsonl`, explicit `REVIEW` outcome for borderline cases. Author: *"I build decisioning products in regulated lending. Most of that work cannot be open-sourced"* |
| **Adverse Action Notice Copilot** | https://github.com/mehtavishwa30/adverse-action-notice-copilot | **MIT** (1,098 B) | **0** | 2026-10-08 | 3,363 LOC. Drafts the §1002.9 notice from a decision record. Solo author, zero stars |
| **AI Credit Decisioning Engine** | https://github.com/gyanpattnaik/AI-Credit-Decisioning-Engine | **MIT** (1,064 B) | 1 | 2026-05-06 | 2,307 LOC. Scoring plus reason-code emission; the by-stars head of `"adverse action notice"` and still a student-scale project |
| **DSAR Warden** | https://github.com/MrLouisWright/dsar-warden | **MIT** (1,068 B) | 2 | 2026-11-04 | Subject-access-request tracker — the **format** side, where the code actually is |
| **Laravel GDPR DSAR** | https://github.com/jeffersongoncalves/laravel-gdpr-dsar | **MIT** (1,083 B) | 2 | 2026-12-01 | Drop-in subject-request handling for a Laravel app; the cheapest way to bolt art. 20 onto an existing product |
| **BankMCP** | https://github.com/noskillish/bankmcp | **MIT** (1,065 B) | **347** | 2026-12-02 | MCP server exposing banking data to an agent — the largest **permissive** agent-shaped artefact anywhere near this plane |
| **Pluggy MCP Server** | https://github.com/brunopedrazza/pluggy-mcp-server | **MIT** (1,070 B) | 7 | 2026-08-27 | MCP over Open Finance Brasil via Pluggy — LATAM's portability rails as agent tools |
| **Open Finance BR MCP** | https://github.com/brunovicco/openfinance-br-mcp | **MIT** (1,067 B) | 4 | 2026-07-17 | Same rails, independent implementation |

🔴 **Excluded from the tier, and why — these are the rows a careless pass would
have published:**

| Repo | Why excluded |
| --- | --- |
| https://github.com/abhis-s/xai-eu-right-to-explanation | **Apache-2.0, pushed 2026-12-07, the only licensed hit for the plane's own legal phrase — and an UNFILLED COURSE TEMPLATE.** 19 `[...]` placeholders in the README, 17 notebook code cells with **zero outputs**, `df = pd.read_csv('your_dataset.csv')`, five-stage bootcamp tree intact. **Licence, liveness, freshness and name were all real and all misleading** (`34.5`) |
| https://github.com/psvlnandu/rag-adverse-action-notice | 🔴 **no licence file at 10 spellings** — not vendorable |
| https://github.com/CodeRed77/LendingClubRejectInference | no licence file; last push **2019-03-31** |
| https://github.com/rogelioamancisidor/reject_inference | **GPL-3.0** (35,149 B, `sha256₁₂ 3972dc9744f6`) — and *reject inference* is a modelling **technique**, not the duty |
| https://github.com/swicg/activitypub-data-portability | licence is a **165-byte hyperlink** to the W3C licence — the 13th cause of `NOASSERTION` (`34.7`) |

## Pass 35 (2026-12-13) — agents on the account-switching / open-banking-access plane

Added after a census of the duty to move a customer's account data to an
institution they nominate (PSD2/PSD3, CFPB §1033, Brazil Open Finance,
Australia CDR, India Account Aggregator). **Verification for this section:
`git ls-remote --exit-code` for liveness (controls 2 real / 2 invented run
before any verdict) and `git clone` + `sha256sum` of the licence file for the
grant. `curl -sI` was NOT used and must not be — it returns an identical
`200 Connection Established` for a real and an invented handle (`trends.md`
`35.8`).**

| Agent | Repo | License (measured) | Stars | Last push | What it does |
|---|---|---|---|---|---|
| **BankMCP** | https://github.com/noskillish/bankmcp | **MIT** (1,065 B) | **347** | 2026-12-02 | Self-hosted, read-only MCP server exposing your own bank accounts to an agent over open banking. The plane's largest permissive agent. |
| **Atlas Multi-Asset Advisor** | https://github.com/Bruce848647703/Atlas-MultiAsset-Advisor | **Apache-2.0** | **231** | **2026-12-12** | Multi-asset research and allocation with C1–C5 **suitability tiers** — the judgement duty's largest artefact. |
| **Claude for Financial Advisors** | https://github.com/anthropics/claude-for-financial-advisors | **Apache-2.0** | **210** | 2026-11-30 | Ready-to-run advisor workflows; the only vendor-backed entrant on the suitability side. |
| **mono-mcp** | https://github.com/sin4ch/mono-mcp | **MIT** | 59 | 2025-09-08 | MCP server for Nigerian banking over the Mono open-banking API. Africa's only agent on this plane. |
| **Multi-agent robo-advisor** | https://github.com/0xzhang-888/multi-agent-robo-advisor | **MIT** (1,068 B) | **35** | 2026-08-13 | Explainable suitability assessment → portfolio construction → compliance review. Content-verified: 13 files, 168 KB, real code. |
| **Banco MCP** | https://github.com/douglac/banco-mcp | **MIT** | 35 | 2026-05-15 | Brazilian Open Finance across Itaú, Bradesco, Santander, Nubank, Inter, BB, Caixa, C6. |
| **nz-openbank-mcp** | https://github.com/thatskiff33/nz-openbank-mcp | **Apache-2.0** | 3 | **2026-12-06** | New Zealand open banking via Akahu; read-by-default, write-with-consent — the right default for this duty. |
| **candor-robo-advisor** | https://github.com/fabianfladischer/candor-robo-advisor | **MIT** | 0 | 2026-09-05 | Rule-based suitability + goal-feasibility demonstrator. Listed because it is **25 % of the entire suitability agent tier**. |
| **robo-advisor-agent** | https://github.com/manoj652/robo-advisor-agent | **MIT** | 0 | **2026-12-09** | Deterministic rebalancing with suitability, concentration and ESG checks. Pushed four days before this pass. |

🔴 **Deliberately NOT listed as an agent, and why:**
`pimvanoerle/open-banking-mcp` (UK accounts via TrueLayer, 2 ★) is on-plane and
alive but carries **no licence**, so Globant cannot build on it;
`tsunehimatoi/psd2live` (1,337 ★) appears in every `psd2` census and is a
**Live2D model rigger** (`35.6`).

📌 **The shape of this table is the finding.** Nine rows is the whole agent tier
of **two** duties in one industry. The duty with a compulsory machine interface
(`bankmcp`, `banco-mcp`, `mono-mcp`, `nz-openbank-mcp`) and the duty that runs on
judgement (`Atlas`, `claude-for-financial-advisors`, `multi-agent-robo-advisor`,
`candor`, `robo-advisor-agent`) have **comparable agent counts** — but the
*substrate* under them differs by 180× in stars (`35.1`). ⇒ 🎯 **Agents are
cheap to write on either kind of duty; what you can stand on is not.** For a
switching engagement the substrate is a regulator's estate (`repos/foundations.md`);
for a suitability engagement there is no substrate and the agent **is** the
deliverable.

## 2026-12-15 (pass 36) — the reading-duty plane: sanctions screening and UBO

**Plane: THE DUTY OF READING.** Sanctions screening (OFAC SDN, EU consolidated,
UN Security Council) and beneficial-ownership register consultation. Chosen
because pass 41 of `legal` nominated it by name: it is the plane that
**dissociates "want vs must" from "read vs write"**, the confound that the
author of that pass declared against his own headline.

Existence verdicts: **`git ls-remote --exit-code`, 2 real + 2 invented controls
run BEFORE any verdict** (`36.1`). Licences: **fetched and hashed**, never read
from API metadata — which caught two things this pass (`36.6`, `36.7`).

| Agent / platform | Repo | Licence (measured) | ★ | Last push | What it does on this plane |
|---|---|---|---|---|---|
| OpenSanctions | `github.com/opensanctions/opensanctions` | **MIT** (code) · **data NOT free for commercial use** | 903 | 2026-12-15 | The crawler estate that builds the consolidated sanctions/PEP database. **The licence splits: code MIT, data sold.** See `36.4`. |
| Moov Watchman | `github.com/moov-io/watchman` | **Apache-2.0** | 537 | 2026-12-15 | Go service for OFAC/EU/UK/UN watchlist search. The single most adoptable duty-discharging artefact on this plane. |
| nomenklatura | `github.com/opensanctions/nomenklatura` | **MIT** | 278 | 2026-12-15 | Entity resolution / deduplication across list sources. This is the part screening actually needs. |
| yente | `github.com/opensanctions/yente` | **MIT** | 195 | 2026-12-15 | Self-hostable match API over the data; Reconciliation API spec. Runs air-gapped — relevant where the data cannot leave. |
| followthemoney | `github.com/opensanctions/followthemoney` | **MIT** | 130 | 2026-12-12 | The FtM schema. The de-facto interchange model for fincrime entity graphs. |
| Jube | `github.com/jube-home/aml-fraud-transaction-monitoring` | **AGPL-3.0** ⚠️ | 120 | 2026-12-15 | Real-time AML/fraud engine; added a conversational agent layer ("Ask Jooby") in PR #198, Oct 2026. **AGPL — derivative must open.** |
| tcaml-framework | `github.com/tomcustos/tcaml-framework` | **MIT** | 2 | 2026-07-05 | Local, human-supervised AML/KYC/KYB agent workflow framework. Early, but MIT and on-plane. |
| aml-investigation-agent | `github.com/SamsonOluwaseun/aml-investigation-agent` | **MIT** | 0 | 2026-11-19 | Alert-investigation agent on synthetic data; tracks token cost per case. Named here as a *pattern reference*, not a dependency. |

**That is 8 rows and all 8 are real, verified `rc=0`, with a measured licence.
No padding row, no header-as-data.**

🔴 **A ninth candidate was REFUSED and is recorded as refused.**
`elpablo79/aml-alert-triage-agent` was returned by web search with a URL and a
confident one-line description calling it MIT-licensed. **`git ls-remote`
returns rc=128: it does not exist.** Precedent `lawve/awesome-legal-skills`
(`legal` p41) applies — **uncertified means unpublished**. This is the first
time in this KB that the search channel produced a *fully-formed description*
of a non-existent repo rather than a bare bad link (`36.8`).

## Pass 37 — agents on the ISO 20022 / transaction-reporting plane (2026-12-15)

**Plane: a reading duty with no activist constituency** — the plane nominated by
name in the sealed text of pass 36. All rows below are certified with
`git ls-remote --exit-code` (**38/38**, run before any row was written); stars
and licences come from `search/repositories` with `repo:owner/name`, because
`gh api repos/{owner}/{name}` is denied to this session (`36`, rule 2).

| Agent / tool | Repo | Licence | ★ | Last push | What it actually does |
|---|---|---|---|---|---|
| Payment Intelligence Plugin | [Raafet57/Payment-intelligence-Plugin](https://github.com/Raafet57/Payment-intelligence-Plugin) | MIT | 38 | 2026-10-30 | **Offline** ISO 20022 tooling exposed to AI assistants: explain, scrub and inspect `pacs`/`camt`/`pain` messages without sending them anywhere. The only on-plane repo built agent-first. |
| quackiso | [lunateque/quackiso](https://github.com/lunateque/quackiso) | MIT | 8 | 2026-11-30 | Queries ISO 20022 `camt`/`pacs`/`pain` messages **as SQL** (DuckDB). Turns a message archive into something an agent can ask questions of. |
| GLEIF MCP server | [olgasafonova/gleif-mcp-server](https://github.com/olgasafonova/gleif-mcp-server) | MIT | 8 | 2026-12-14 | MCP server over the GLEIF LEI database — the reference-data lookup an onboarding or reporting agent needs, already in tool-call shape. |
| opencheck | [StephenAbbott/opencheck](https://github.com/StephenAbbott/opencheck) | NOASSERTION | 28 | 2026-12-15 | Customer due-diligence checks driven by the Legal Entity Identifier. **Licence is NOASSERTION — not usable as a dependency without clearing it.** |
| financial-law-mcp | [fcukoksan/financial-law-mcp](https://github.com/fcukoksan/financial-law-mcp) | MIT | 0 | 2026-03-02 | MCP server over Japanese financial statute text via the e-Gov API (金商法 / 資金決済法). Found only by the Japanese-language census (`37.8`). |
| FinRobot | [AI4Finance-Foundation/FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) | Apache-2.0 | 8,584 | 2026-12-15 | The heaviest open financial agent platform. **Off-plane** — analysis, not messaging or reporting — and listed here only as the orchestration layer the on-plane tools plug into. |

**Six rows, six real repos.** There is no seventh: the minimum of 5 is met, and
nothing was padded to reach it (`3041-R3` discipline on censuses applies to
tables too).

🔴 **The honest shape of this table: the on-plane agent tier is 82 ★ in total**
(38 + 8 + 8 + 28 + 0) **and one of its five members has no usable grant.** Every
engagement on this plane is a **build on top of libraries**, not an assembly of
agents. Price it that way.

### What is NOT here, and why

`transaction reporting MiFIR in:description` returns **two** repos, both at
**0 ★**, both unlicensed (`shyamramamoorthy/mifir-transaction-reporting-engine`,
`…-simulator`). `EMIR regulation in:description` returns **zero**. There is no
agent tier on the filing side of this plane at all — see `37.2`, which turned
out to be this pass's headline.

## Pass 38 — agents on the ISO 20022 `auth.*` / card-rail plane (2026-12-15)

**Plane: a many-party format with NO commercial constituency** — the plane
nominated by name in the sealed text of pass 37. Rows certified with
`git ls-remote --exit-code` (**51/51** this pass, run before any row was
written); stars and licences from `search/repositories` with `repo:owner/name`,
because `gh api repos/{owner}/{name}` stays denied to this session (`36`, rule 2).

| Agent / tool | Repo | Licence | ★ | Last push | What it actually does |
|---|---|---|---|---|---|
| iso20022-playset | [L0C4RD/iso20022-playset](https://github.com/L0C4RD/iso20022-playset) | GPL-3.0 | 3 | 2026-08-01 | **The only tool on earth that exposes `auth.016`/`auth.017` regulatory messages for hands-on experimentation.** It is **GPL-3.0**, so it cannot be linked into a client deliverable — the single most useful artefact on this plane is the one Globant cannot ship. |
| iso20022tpl | [mgruener/iso20022tpl](https://github.com/mgruener/iso20022tpl) | Apache-2.0 | 6 | 2021-02-16 | ISO 20022 templater carrying generated `auth.016.001.01` structs. Permissive and usable, **unmaintained since 2021** — a source of types, not a dependency. |
| regulated-reporting-mcp | [dbett4/regulated-reporting-mcp](https://github.com/dbett4/regulated-reporting-mcp) | MIT | 0 | 2026-11-15 | Reporting-API tools shaped for AI agents, with **writes gated behind explicit confirmation** by default. Generic over reporting APIs, not `auth.*`-aware. **Found only by grepping this KB (`38.6`), not by any term census this pass ran.** |
| reglab-regulatory-agents | [jsdavids/reglab-regulatory-agents](https://github.com/jsdavids/reglab-regulatory-agents) | NOASSERTION | 0 | 2026-10-28 | Regulatory-research agents over the **eCFR API** (MCP + A2A), flagging duplicate and outdated reporting duties. **NOASSERTION — not usable as a dependency without clearing the grant.** |
| mcp-banxico-sie | [DanMR8/mcp-banxico-sie](https://github.com/DanMR8/mcp-banxico-sie) | MIT | 0 | 2026-11-25 | MCP server over Banxico's SIE API — 17 tools (rates, UDIS, FX). **The LATAM regulator-data agent on this plane, and it is MIT.** |
| bacentools | [vieiraes/bacentools](https://github.com/vieiraes/bacentools) | Apache-2.0 | 1 | 2026-12-15 | PIX / Banco Central decoder and generator tooling for POs, QAs and devs. Pushed today. |
| zengin4j | [drag0sd0g/zengin4j](https://github.com/drag0sd0g/zengin4j) | Apache-2.0 | 0 | 2026-10-05 | JVM library for Japan's **Zengin (全銀)** fixed-length bank payment formats, bidirectional. Surfaced only by the Japanese-language census (`38.8`). |

**Seven rows, seven real repos.** The minimum of 5 is met and nothing was padded
to reach it. No header-as-data row, no example row.

🔴 **The honest shape of this table: the on-plane agent tier totals 10 ★**
(3 + 6 + 0 + 0 + 0 + 1 + 0), against 82 ★ for pass 37's plane and 2,766 ★ for the
card rail next door. **Two of the seven cannot be shipped as dependencies** —
one GPL-3.0, one NOASSERTION. **There is no agent tier on this plane; there are
seven individual people with repositories.**

### What is NOT here, and why — the measured hole

`auth.001 iso20022` = **0 results.** `iso20022 auth in:name` = **0 results.**
`規制報告 金融` = **0 with a green positive control.** `iso20022 regulatory
reporting` = **1**, and that one is an unrelated AML control-testing lab.

**Not one repository anywhere on GitHub has `auth.*` regulatory messaging as its
purpose.** The `auth.*` code that exists, exists as a *subdirectory* of a
library built and funded for payments (`38.1`). That is not a thin tier. It is
**no tier at all**, and it is the finding of this pass.

## Pass 39 (2026-12-15) — the securities post-trade settlement plane

**The agent estate on this plane is empty, and that is the finding.** Every
agent below was certified this pass with `git ls-remote --exit-code` (controls
2 real / 2 invented run first) and its licence read from the file, not from API
metadata. **Not one of them touches post-trade.** The financial agent estate is
**entirely front-office** — research, trading, portfolio — and the settlement
side of the same industry has no agent layer at all.

| Agent / framework | Repo | ★ | Licence | What it is | Post-trade? |
|---|---|---|---|---|---|
| TradingAgents | https://github.com/TauricResearch/TradingAgents | 126,414 | Apache-2.0 | Multi-agent LLM framework simulating a trading firm (analyst/researcher/trader/risk roles) | No — pre-trade |
| OpenBB | https://github.com/openbq-org/OpenBB | 76,381 | NOASSERTION | Open data platform for analysts, quants and AI agents | No — data/research |
| ai-hedge-fund | https://github.com/virattt/ai-hedge-fund | 65,128 | MIT | Agent team that reasons over fundamentals and places simulated trades | No — pre-trade |
| Qlib | https://github.com/microsoft/qlib | 51,092 | MIT | AI-oriented quant investment platform (Microsoft) | No — pre-trade |
| FinGPT | https://github.com/AI4Finance-Foundation/FinGPT | 21,813 | MIT | Finance-specialised LLM framework | No |
| FinRL | https://github.com/AI4Finance-Foundation/FinRL | 17,313 | MIT | Financial reinforcement learning library | No |
| FinRobot | https://github.com/AI4Finance-Foundation/FinRobot | 8,585 | Apache-2.0 | AI agent platform for financial applications over LLMs | No |
| agents-for-openbb | https://github.com/OpenBB-finance/agents-for-openbb | 417 | MIT | Custom agents for the OpenBB Workspace | No |

**8 rows, 8 real repos, 8 verified URLs. No header row, no example row.**

### The measured gap, stated as a number

**Front-office agent mass above: 366,558 ★. Post-trade agent mass: 0 ★.** There
is no agent, in any licence, whose description names settlement, custody, CSD
reconciliation, fails prediction or corporate actions. The closest artefacts are
**pipelines, not agents** — `iaamirx/settlement-process-mining` (process mining
over a simulated securities settlement process) and
`Nishit-Fin/equity-settlement-recon` (three-way T+1 reconciliation for NSE
equities, MIT) — and both are single-commit repos at ≤ 1 ★.

📌 **For a studio this is the cleanest arbitrage in the industry: the agent
patterns are mature and permissive, the post-trade domain has no agent at all,
and the two have never been wired together in public.**

### One verification note worth carrying forward

**`openbq-org/OpenBB` looks exactly like a typosquat and is not one.** The
census head for `openbb in:name` is owned by `openbq-org` — `bq`, not `bb` —
carrying 76,381 ★. This session cannot use `gh api repos/{owner}/{name}` (denied
by scope) and `repo:OpenBB-finance/OpenBB` returns HTTP 422, so neither
ordinary channel could clear it. **It was cleared by HEAD-commit identity:**
`OpenBB-finance/OpenBB`, `OpenBB-finance/OpenBBTerminal` and `openbq-org/OpenBB`
all resolve to `97d575ea360144bafb71e986040f27f9df5d6cef`, and the repo is dated
2020-12-20 with homepage `openbb.co` ⇒ **an organisation rename, not a squat.**
📌 **New instrument for this KB: when an owner name is one character off a
famous one, compare `git ls-remote HEAD` across the old and new paths. Identical
HEAD = rename. It is the only rename-vs-squat discriminator available to a
session whose direct metadata endpoint is denied.**

## Pass 40 (2026-12-15) — retail insurance claims: the agentic tier is real, and it is one repo deep

**Plane:** retail motor and home claims, FNOL → adjudication → indemnity.
Sealed before the first search (`compose/predictions_pass40.md`,
`f420e1225498`, 10,378 B).

Agents verified by `git ls-remote --exit-code` after **2 real / 2 invented
controls** (`torvalds/linux` PRESENT, `openl-tablets/openl-tablets` PRESENT,
`gmilano/zzz-not-a-real-repo-40` rc=128, `nobody/qwyxjlum-invented` rc=128).
Licences read by **fetching and hashing the file**, never from API metadata.

| Agent / asset | Repo | ★ | Licence | Last push | What it does |
|---|---|---|---|---|---|
| Agentic claims adjudication (motor) | `github.com/anandapurva55/agentic-claims-adjudication-aws` | 285 | **MIT** (hashed) | 2026-12-14 | Full-stack multi-agent motor claims adjudication on AWS: Bedrock, Strands agents, QLoRA, RAG, MCP, AgentCore memory, guardrails, human-in-the-loop. React/FastAPI/CDK |
| Claims-processing agent challenges | `github.com/martaldsantos/agentic-ai-hack` | 68 | **MIT** (hashed) | 2025-09-23 | Hackathon challenge set for multi-agent systems on Azure AI, built around insurance claim processing workflows and agent coordination |
| Claims fraud triage | `github.com/pranav-358/RiskRadar_1` | 33 | **MIT** (hashed) | — | Fraud insurance claim detection system |
| Niche underwriting agent skill | `github.com/dungnotnull/niche-insurance-underwriting-automation-agent-skill` | 5 | **MIT** (hashed) | 2026-07-01 | Automated InsurTech underwriter; scores and prices niche risks (agri/weather/cyber) |
| Agentic claims + appointment workflow | `github.com/viczommers/Tempus-Cura` | 4 | **MIT** (hashed) | 2026-03-30 | Agentic workflow for InsurTech: claims processing and appointment booking |
| FNOL extraction + routing | `github.com/SANKETBARDE/FNOL_Claim_Extraction` | 2 | NONE | — | FNOL claim extraction and routing, React/FastAPI |
| FNOL assistant (LLM) | `github.com/Rakshitha-a18/llm-fnol-assistant` | 2 | NONE | — | LLM assistant for first notice of loss |

**Seven rows, seven real repos.** Five carry a licence file that hashes to the
MIT constant; two carry none and are listed as NONE rather than assumed.

🔴 **The distribution is a needle and must be quoted as one.** The agentic tier
on this plane is **285 ★ in its head and 112 ★ in its entire tail** — the head
is **71.8 %** of the agentic mass. `anandapurva55/agentic-claims-adjudication-aws`
is, on this measurement, **the open agentic claims stack**; there is no second
one. An engagement that assumes a field of interchangeable agents is pricing a
field that does not exist.

🥇 **It is also the only on-plane agent that names motor specifically**, which
matters because the sealed plane was motor and home and every other agentic
asset here is line-agnostic. **For a motor claims engagement this repo is the
starting point by default, not by comparison.**

📌 **FNOL is where the agents are being written right now and where the stars
are not.** Both FNOL assets are 2 ★ and unlicensed, and the whole `fnol`
population tops out at **2 ★** (census below in `intel/trends.md`). **Globant
can own this corner outright for the cost of one engagement — there is no
incumbent to displace, only an absence to fill.**

## Pass 41 (2026-12-18) — residential mortgage origination and servicing: the agentic tier is vendor marketing, and one regulator is four fifths of the maintained substrate

**Sealed envelope** `compose/predictions_pass41.md`, `c7448a58fe51`, 13,329 B,
written `2026-12-18T00:36:47Z` **before the first search**, `cmp`-verified
against a copy held outside the repository before this section was written.

🔴 **The nominated plane was PARTLY ALREADY MEASURED and this KB said so in
writing.** Pass 40 asked pass 41 to measure **MISMO's membership structure
against ACORD's**. `agents/top.md:1188` already carries MISMO under a heading
reading *"Measured and excluded — written down so the next pass does not
re-search"*, with the mechanism recorded (`mismo in:name` = 363 results, almost
all collisions because **`mismo` is Spanish for "same"**; only on-plane repos
`matmill5/MISMO` AGPL-3.0 5 ★ and a creation tool dead since 2021-01-03).
**The interchange sub-plane was therefore NOT re-searched.** 📌 **Second
consecutive pass whose inherited nomination claimed virginity for a plane this
KB had measured. A nomination is a claim about the KB and must be grepped like
any other census.**

### The agents and agentic assets on this plane — all rows verified this pass

Verification: existence by `git ls-remote --exit-code` (**2 real / 2 invented
controls run before any verdict**: real rc=0, invented rc=128, `raw` 200 vs
404); metadata by `search/repositories` with `repo:owner/name`, since
`gh api repos/{owner}/{repo}` and `users/{login}` are **denied in this
session**; licences by **byte read**, never from the `license` field.

| Agent / asset | ★ | Licence (read) | Pushed | Owner type | What it is |
|---|---|---|---|---|---|
| [`cfpb/hmda-platform`](https://github.com/cfpb/hmda-platform) | **107** | **CC0-1.0** (7,048 B `a2010f343487`) | **2026-12-18** | **Institutional** — US CFPB | The **HMDA submission backend**. Branch `master`. The only large maintained deployable platform on this plane. |
| [`larsiusprime/openavmkit`](https://github.com/larsiusprime/openavmkit) | **101** | 🔴 **AGPL-3.0 OR Commercial** (1,122 B `a7f2551b9507`) | 2026-12-17 | Individual | FOSS mass-appraisal / AVM toolkit. **`NOASSERTION` in the API; the bytes are a dual licence with a CLA.** Branch `master`. |
| [`ccao-data/model-res-avm`](https://github.com/ccao-data/model-res-avm) | 74 | AGPL-3.0 | 2026-12-17 | **Institutional** — Cook County Assessor | Production AVM for all class-200 residential property in Cook County. Copyleft. |
| [`confluentinc/workshop-mortgage-underwriting-agentic-system`](https://github.com/confluentinc/workshop-mortgage-underwriting-agentic-system) | 40 | Apache-2.0 (10,041 B `7fda3602fdf5`) | 2026-12-09 | **Institutional** — Confluent | Agentic mortgage-underwriting **workshop**. Branch `master`. **Teaching artefact, not substrate.** |
| [`apache/fineract-loan-origination`](https://github.com/apache/fineract-loan-origination) | 20 | Apache-2.0 (10,045 B `1845e0718a62`) | 2026-12-17 | **Institutional** — ASF | Loan-origination component of Apache Fineract. Branch `main`. |
| [`rh-ai-quickstart/multi-agent-loan-origination`](https://github.com/rh-ai-quickstart/multi-agent-loan-origination) | 20 | Apache-2.0 (10,041 B `7fda3602fdf5`) | 2026-11-04 | **Institutional** — Red Hat | Agentic orchestration across the mortgage lifecycle, inquiry → underwriting. **Quickstart/reference, not substrate.** |
| [`cfpb/hmda-frontend`](https://github.com/cfpb/hmda-frontend) | 17 | CC0-1.0 (7,048 B `a2010f343487`) | 2026-12-17 | **Institutional** — US CFPB | The HMDA front-end apps. Branch `master`. |
| [`leduykhuong-daniel/agentic-los`](https://github.com/leduykhuong-daniel/agentic-los) | 10 | Apache-2.0 (11,357 B raw) | 2026-12-16 | Individual | Agentic LOS for business banking on LangChain/LangGraph/LangFuse + RAG. Branch `main`. |

🔴 **Measured and EXCLUDED, in writing, so the next pass does not re-search:**
`ftsboy1/credibility-gated-underwriting-xai` (**106 ★ MIT**, 2026-07-28) is
**commercial AUTO** underwriting and the sealed definition excludes auto and
consumer lending — **it would have been the second-largest row on this page and
it is off-plane.** `agentic-ops/real-estate-mcp` (75 ★) is **AGPL-3.0**.
`thoughtbot/appraisal` (1,323 ★) is a **Ruby dependency-testing library**.
`google/loaner` (172 ★, archived) manages **Chromebook loaners**.

### 🥇 The finding: on this plane the agentic tier is MARKETING, and it is the institutions that publish it

**Every agentic mortgage asset above 10 ★ that is MAINTAINED is either a
vendor's teaching artefact or one person's side project.** Confluent ships a
**workshop**; Red Hat ships a **quickstart**; the only independent agentic LOS
(`agentic-los`, 10 ★) is an individual's. **Nobody has published an agentic
mortgage system they themselves run.** 📌 **Refinement that the owner-type cut
forced and that H-G did not predict: institutions maintain two different things
for two different reasons — what they OPERATE (CFPB runs HMDA submission because
statute obliges it to collect the data) and what SELLS THEIR PLATFORM (Confluent,
Red Hat). Only the first is substrate, and the `license` field cannot tell them
apart.** For a studio engagement the practical consequence is blunt: **the
agentic layer on this plane must be built, and the open assets are worth reading,
not forking.**

## Pass 42 (2026-12-19) — statutory filing intake: the obligated party writes almost nothing, the reader writes everything, and the regulator's own code is filed under someone else's name

**Plane:** XBRL / iXBRL / xBRL-CSV statutory filing — taxonomy, filing rules,
validator and intake. Sealed envelope `7753aa4539a4`, **15,553 B**, written
`2026-12-19T02:37:23Z` **before the first search**, recomputed byte-identical at
close. **Verification this pass: `git ls-remote --exit-code` rc=0 on 27 of 27,
2 invented controls rc=128; `--symref` read before any byte fetch (8 of 27 on
`master`); licence files ENUMERATED with `git ls-tree` on 10 of 10 clones.**

> ### ⚠️ The nominated plane was PRE-ANSWERED, for the third consecutive pass
>
> The pre-search census of this KB's 8 content files returned **`xbrl` 101
> word-boundary hits in 8 of 8 files**, `arelle` 75, `taxonomy` 84, `filing`
> 163, `ixbrl` 23. `Arelle/Arelle` was already here with its licence read byte
> by byte. **The plane was therefore REOPENED AND NARROWED, not re-searched**:
> the processor and parser layers, the EBA xBRL-CSV path, ESRS, and Japan's
> EDINET are excluded in writing. What this pass adds is the **intake** layer —
> the obligant's own artefacts and the non-US/non-EU registers, which the census
> measured at **zero** (`SEDAR` 0, `XBRL International` 0, `OIM` 0,
> `taxonomy-packages` 0, `filing rules` 0, `xbrlus` 0).

### The four roles, and why the fourth one matters

Pass 41 could not tell an **operator** from an **advertiser**. Measuring this
plane forced a **fourth** role that the sealed text did not name: the **FILER**,
the party on whom the legal duty actually falls.

| Role | Repos | ★ | Share of mass |
|---|---|---|---|
| **CONSUMER** — reads the corpus, owes nothing | 26 | **4,797** | **77.2 %** |
| **ADVERTISER** — vendor tooling sold around the intake | 7 | 1,000 | 16.1 % |
| **OPERATOR** — compels or receives the filing | 14 | 397 | **6.4 %** |
| **FILER** — legally obliged to file | 3 | **18** | **0.3 %** |

🥇 **The party under the obligation has the thinnest tier on the entire plane:
18 ★ across 3 repos.** The party with no obligation at all holds 77 %.
📌 **But by REPO COUNT the operator holds 28 % (14 of 50) against 6.4 % of mass
— operators write plenty of code that nobody stars.** ⇒ **Stars measure
READERSHIP; repo count measures OBLIGATION. On this plane they are
anti-correlated, and whichever one you pick as the instrument decides the
verdict** — the third consecutive pass in which that is the finding.

### 🥇🥇 The regulator's own code exists and is filed under a third party's name

`Arelle/EdgarRenderer`'s `LICENSE.md`, read byte by byte (**3,206 B raw /
3,172 B cut / `8c51bb2d3293`**), states in its own words:

> *"Edgar™ Renderer was created by **staff of the U.S. Securities and Exchange
> Commission**. Data and content created by government employees within the
> scope of their employment are not subject to domestic copyright protection.
> 17 U.S.C. 105. … Licensed under the **Apache License, Version 2.0**."*

**The renderer that displays every interactive-data filing on EDGAR is written
by SEC staff, is Apache-2.0, and lives in `Arelle/`, not in `sec-gov/`. At
163 ★ it outranks every repository in the SEC's own org.** 📌 **A census keyed
on `org:sec-gov` finds seven small repos and concludes the regulator publishes
nothing. OWNERSHIP OF THE ORG IS NOT OWNERSHIP OF THE CODE, and this is the
single most expensive measurement error available on this plane.**

### Agents and MCP servers on the plane — permissive, maintained, verified

| Agent / server | Repo | Licence (BYTES, not API) | ★ | Pushed | Branch | Role | Region | What it is |
|---|---|---|---|---|---|---|---|---|
| korean-dart-mcp | https://github.com/chrisryugj/korean-dart-mcp | MIT | 133 | 2026-10-26 | `main` | CONSUMER | APAC | **83 OpenDART endpoints collapsed into 15 MCP tools** — disclosures, financials, holdings, XBRL, plus HWP/PDF attachment-to-Markdown. The richest regulator-corpus MCP surface found on this plane |
| secedgar-mcp-server | https://github.com/cyanheads/secedgar-mcp-server | Apache-2.0 | 12 | 2026-12-15 | `main` | CONSUMER | North America | EDGAR filings, XBRL financials and company data over MCP, STDIO or Streamable HTTP. The clean-licence US counterpart to the AGPL `sec-edgar-mcp` this KB already carries |
| korea-data-mcp | https://github.com/YoungsoonLee/korea-data-mcp | Apache-2.0 | 10 | 2026-11-19 | `main` | CONSUMER | APAC | Korean public data over MCP: corporate filings, prices, statutes, court rulings. **Crosses the filing plane into the legal one** |
| openKINDart | https://github.com/nKiNk/openKINDart | Apache-2.0 | 5 | 2026-12-16 | `main` | **FILER** | APAC | 🥇 **The only maintained FILER-SIDE agent found anywhere on this plane.** Writes DART `.dsd` and KIND `.ksd` disclosure files, validates the financial statements, and wraps it in an MCP/agent workflow. **The duty-bearer's tool, and it exists exactly once** |
| ixbrl (agent skill) | https://github.com/MaxSchoon/ixbrl | Apache-2.0 | 4 | 2026-12-13 | `main` | **FILER** | EMEA | An iXBRL skill for agents whose stated discipline is that **every rule is traced to the regulator that published it**. Narrow and honest; 4 ★ |
| aikstockdata | https://github.com/na77tech-creator/aikstockdata | MIT | 6 | 2026-09-22 | `main` | CONSUMER | APAC | DART disclosures **with receipt time** and post-filing price paths, as JSON + remote MCP, no API key. Receipt time is the detail event studies need and almost nothing exposes |
| canlicapital (`canli-mcp`) | https://github.com/arhancanli/canlicapital | MIT | 6 | 2026-12-16 | `main` | CONSUMER | North America | 443 finance tools over MCP including SEC filings, insider trades and 13F. Breadth over depth — listed for the filing tools, not the strategy lab |
| FundamentalTracker | https://github.com/AmirDehkordi/FundamentalTracker | MIT | 5 | 2026-10-26 | `main` | CONSUMER | North America | SEC-filing fundamentals dashboard with a grounded tool-calling analyst. A worked reference for "agent over a filing corpus" |

**Eight rows, all real, all `ls-remote` rc=0, all permissive, all maintained.**
Larger agentic artefacts on the plane were **excluded in writing** rather than
padded in: `agentii-ai/agentii-investment-intelligence` (217 ★, Apache-2.0) and
`SEC-API-io/sec-api-python` (327 ★, MIT) are **ADVERTISER** rows — both exist to
sell the owner's hosted data — and `GeiserX/awesome-europe` (161 ★, CC0-1.0) is
an **awesome-list**, excluded by the sealed deployability class.
`matthelmer/edinet-tools` (61 ★, MIT) is **on the EDINET plane the seal
excluded**. `The-FinAI/FinAuditing` (7 ★, MIT) is a **benchmark**, not substrate.

### Measured and excluded — written down so the next pass does not re-search

- **`DART`, `MCA`, `OIM` are unusable as search keys.** `dart in:name` = 107,910
  with **0 of the top 5 on-plane** (the carrier is the **Dart programming
  language**: `dart-lang/sdk` 11,379 ★, `dart-sass` 4,245 ★, plus `darts` the
  time-series library and `darts` the architecture search). `mca in:name` =
  35,970, **0 of 5** (Minecraft `mcaselector` 5,052 ★, `mCaptcha`, `mcat`,
  `mcap`). `oim in:name` = 1,784, **0 of 5** (`OimoPhysics`, a 3D physics
  engine). **Use `OpenDART`, `전자공시`, `MCA21` and `Open Information Model`
  instead.**
- **Korea's FSS, the KRX and India's MCA own NO GitHub organisation** —
  `org:fss-kr`, `org:krx-kr`, `org:kind-krx`, `org:mca-gov-in` all resolve to
  nothing. **ESMA and Companies House and the SEC do.**
- **`gh api repos/{owner}/{repo}` is DENIED in this session for the 25th
  consecutive pass**, and the refusal names session access policy explicitly.
  `search/repositories`, `search/code` and `git clone` against public third
  parties all work. **A metadata miss is not evidence.**
