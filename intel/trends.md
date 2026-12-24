---
industry: financial
region: Global
updated: 2026-12-24
---

# Financial Services AI — Current Trends

> Researched 2026-11-09, re-verified and corrected 2026-11-21, extended
> 2026-11-22. Repo figures in this file were measured directly (method in
> `agents/top.md`), not quoted from roundups. **§7 is partly superseded by §13:
> its measurement replicates exactly and its conclusion about the ecosystem does
> not.**

## 1. The pilot-to-production line has been crossed — unevenly

Lloyds Banking Group calls 2026 the turning point, with agentic AI moving from
experimentation to enterprise-wide deployment, and Backbase frames the year's
shift as agentic AI graduating from controlled environments into live banking
operations. The CCAF/BIS/IMF/WEF data puts **52% actively adopting agentic AI
but under 25% at advanced maturity** — so the crossing is real and most of the
cohort is still early. **Fintechs lead incumbents 57% to 45%.**

Treat the widely-republished "**70%+ of institutions will deploy agentic
decisioning by 2026**" line as a vendor-intermediated forecast. It conflicts
with the only measured dataset in this file.

## 2. The money is in the back office, not the chat window

Four of the top five financial-services AI use cases are back-office functions.
The public narrative is customer-facing agents; the spend is reconciliation,
audit, document processing and controls. Accenture adds a sharper version:
**57% of banking executives expect AI agents fully embedded in risk, compliance,
audit, fraud detection and transaction monitoring within three years.** Treat a
customer-facing agent pitch as the harder sell.

## 3. "Agentic money" — agents that transact, not just advise

Accenture's 2026 banking trends describe the next step as agentic money that
acts on its own: executing payments and optimising liquidity without human
intervention. Finastra adds a genuinely new consequence — banks may soon need to
appeal to **both human customers and their digital representatives**, as
consumer agents gain autonomy over personal finances. Optimising bank product
data for *other people's agents* is a coming discipline.

Measured counterweight: **every permissively-licensed open-banking agent asset
found in this KB is read-only by design** (BankMCP, the open-banking.io MCP
server, the SEC EDGAR MCP). The write path is where the narrative is and the
read path is where the code is.

## 4. AgentOps is becoming a named function

Accenture recommends a dedicated AgentOps function for agent oversight;
Capgemini's World Cloud Report FS 2026 found nearly half of banks and insurers
creating roles to supervise AI agents. Oversight is moving from a governance
document to an org chart line — and to a tooling budget.

## 5. Regulation split three ways in one year, then one of the three moved

As of 2026-11-21 the picture is:

- **EMEA — the deadline moved.** The **Digital Omnibus, Regulation (EU)
  2026/1744**, deferred Annex III high-risk obligations, including
  **creditworthiness assessment and credit scoring**, from 2 August 2026 to
  **2 December 2027**; Annex I embedded systems move to 2 August 2028.
  **Article 50 transparency has been in force since 2 August 2026** and the
  **2 December 2026 watermarking deadline stands.** DORA, in force since
  17 January 2025, did not move at all.
- **APAC — strictest on agents, by supervision rather than statute.** Singapore
  remains the first jurisdiction with a published AI-agent framework for finance
  (SAFR, July 2026), and the **MAS Guidelines on AI Risk Management (7 October
  2026)** cover ML, generative AI and autonomous agents together, with
  implementation running to **7 October 2027**. Singapore has no AI statute;
  these are guidelines that bind through supervision. HKMA and APRA moved to
  supervisory-ready expectations over March–July 2026.
- **North America — moved the other way and stayed there.** **SR 26-2** and
  **OCC Bulletin 2026-13 (17 April 2026)** place generative and agentic AI
  **outside** model-risk guidance. No agent-specific rules in US banking
  supervision. The constraint is at state level (Colorado) and in surviving
  consumer-protection duties (ECOA adverse-action reasons).

**The trend inside the trend:** the EU deferral is the first time this KB has
recorded a major AI deadline moving *backwards*. A KB that treats regulatory
dates as durable facts will go wrong; dates need re-measuring every pass, and
any pitch whose urgency rests on one needs a second leg. The **recast Consumer
Credit Directive, in application since 20 November 2026**, is the EMEA leg that
is actually live today.

## 6. The open core is now a stated AI prerequisite

Finastra argues modern core banking platforms with open APIs have become
essential prerequisites for deploying AI at scale, and Oracle expects
lightweight composable cores to make agents easier to plug in. Both are vendors
arguing for their own products, but the technical claim is sound and it is
equally an argument for Apache Fineract.

**New evidence for the claim, from the open side:** `FinAegis/finaegis`
(Apache-2.0, 212 stars) is a core banking platform built on **event sourcing and
CQRS** that ships an **MCP server with 20+ banking tools** and an Agent Protocol
domain as first-class domains, not add-ons. It is early and lightly adopted, but
it is the first open core in this KB designed after agents existed — and event
sourcing hands you the per-decision audit trail DORA wants **by construction**.

## 7. Open financial agents consolidated into a few large repos — and have now gone quiet

Measured 2026-11-21: TradingAgents **123,303**, OpenBB **75,600**,
ai-hedge-fund **64,780**, qlib **50,455**, Kronos **48,035**, ccxt **44,940**,
Vibe-Trading **38,621**.

**Twelve days of drift on every top row is under 2%.** The explosive phase this
KB recorded (Vibe-Trading 16.9k → 37.9k over four months) has ended at the top
of the distribution.

The sharper measurement: **`finance AI agent created:>2026-08-01 stars:>=80`
returns `total_count: 4` worldwide** — roughly one qualifying new repo a month,
and one of the four is unlicensed. So new financial-agent *creation* has
largely stopped at any scale that matters, while **discovery debt** in a KB can
still be large. A pass that adds six rows means the KB was behind, not that the
ecosystem is booming. The practical consequence: `agents/top.md` and
`repos/foundations.md` earn a weekly or monthly refresh, not an hourly one, and
what pays per pass is verification, correction and gap-closing.

## 8. Market-native foundation models, not just finance-tuned LLMs

Kronos (MIT, 48,035) is positioned as a foundation model for "the language of
financial markets" — pretrained on market series rather than text, trained
across 45+ global exchanges and accepted at AAAI 2026. **Flag raised this pass:
its last push was 2026-04-13, seven months cold**, while stars keep climbing. A
published model artefact can legitimately be frozen; just do not plan on
upstream fixes.

On the weights side, **GLM 5.3 Flash (MIT)** scored highest among open-weight
models on **Vals AI Finance Agent v2 as of 2026-09-23, at 57.9%**, and Ant
Group's **Ling 3.0 Flash Fin** is a finance-continued-pretrain of Ling 3.0
Flash. Caution: finance use depends on data terms as well as weight licenses,
and MiniMax M3.1 Flash (MiniMax Community License) and Kimi K3 (own license) are
**not** permissively licensed despite appearing in finance-agent comparisons.

## 9. Counter-trend: archived and stalled projects still topping the charts

Re-measured this pass: `maybe-finance/maybe` (54.2k, **archived 2025-07-27**),
`google/tf-quant-finance` (5.6k, **archived**), `quantopian/zipline` (20.2k, not
community-led, docs targeting Python 2.7). New this pass: **`apache/ofbiz` is
archived with a last push of 2020-04-27** and is still recommended by current
ERP roundups; the live project is `apache/ofbiz-framework`.

Star count is actively misleading as a selection signal in financial open
source. **`pushed_at` is the better one**, and it is cheap to measure.

## 10. Licence hygiene is now a measurable trend, not a footnote

Two of the most-starred assets in this space **declare a permissive licence in
prose and ship no LICENSE file**: `virattt/dexter` (27,975 stars, MIT in the
README) and `bacen/pix-api` (3,010 stars, Apache-2.0 badge in `readme.md`). In
both cases GitHub's classifier reports no licence, so automated tooling — and
any KB built on that tooling — sees "unlicensed".

Meanwhile **SPDX `NOASSERTION` resolved to genuine Apache-2.0 in 2 of 2 cases
opened** (OpenBB 11,476 B, OpenFin8:BR 12,066 B — canonical Apache text with
copyright lines prepended). The two failure modes point in opposite directions:
trusting the classifier overclaims on one set and underclaims on the other. The
only reliable method is to open the file and read the bytes, which is now the
documented method in `agents/top.md`.

## 11. Fraud is where the AI-versus-AI fight is actually happening

The clearest regional signal this pass: account-takeover incidents reportedly up
**324% in early 2026 in Mexico**, attributed to generative AI tooling (vendor
figure, direction corroborated across LATAM fraud coverage). Fraud is also the
one capability area where this KB's permissive gap is **verified open by
function** — the only maintained open source AML platform found is AGPL-3.0
(`jube-home`, 116 stars) and every permissive candidate is a 0–83 star demo with
no LICENSE file.

Two permissive assets do exist at the edges and are worth knowing:
`SantanderAI/gen-fraud-graph` (Apache-2.0, 296 stars) generates synthetic fraud
**graphs** for benchmarking — bank-authored, and it solves the first blocker on
any AML engagement, which is that you cannot test on real customer data — and
`kingdee/lingee-bench` (Apache-2.0, 190 stars) evaluates whether agents deliver
business value at all.

## 12. The agentic payment stack is the part of "agentic money" that shipped

§3 of this file described "agentic money" as a consultancy narrative and noted
the measured counterweight: every permissive open-banking asset in this KB is
read-only. That was true of the *open-banking* corner and wrong about the
market. A permissive, multi-vendor **payment protocol stack** has been shipping
for eighteen months and this KB had none of it.

Three layers, each with a live Apache-2.0 or MIT repository (full table in
`agents/top.md`):

1. **Authority** — Google's **AP2** (3,283 stars): signed Intent, Cart and
   Payment mandates that record what the human actually authorised.
2. **Settlement** — **x402** (6,820 stars), now under neutral governance: HTTP
   `402 Payment Required` as a working payment protocol with facilitators.
3. **Checkout** — **ACP** (1,609 stars): connecting an agent to a merchant's
   existing checkout.

Around them: wallets and tooling (`coinbase/agentkit` 1,359,
`worldliberty/agentpay-sdk` 460), routing, local runtimes, and a CC0 index.

**The measurement that matters more than the taxonomy:** AP2's repository has
**not been pushed since 2026-06-17** while x402 was pushed two days ago. The
layer everyone quotes as the authorisation standard is the quiet one. Take the
mandate *shape* from AP2 — it is the right answer to "what did the human
authorise", and it is the artefact MAS SAFR and OSFI's July 2026 bulletin both
ask for — and take the running code from x402.

**Security caveat, from the literature rather than from vendors.** Academic
work on x402 reports practical attacks and concludes it is not yet secure by
construction, and a red-team analysis of AP2 makes the sharper point for
anything agentic: **cryptographic signing protects execution correctness while
prompt injection manipulates the reasoning that happens before the signature**.
A signed mandate proves what was authorised, not that the authorisation was
sound. This is the argument for an enforcement point in front of the agent —
`decionis/agent-safe-pipeline` (Apache-2.0, 661 stars) is the first such
component in this KB.

## 13. Discovery debt is vocabulary-shaped — measured twice in one pass

§7 of this file inferred, from `finance AI agent created:>2026-08-01
stars:>=80` returning `total_count: 4`, that new financial-agent creation had
"largely stopped at any scale that matters".

Re-run on 2026-11-22: **the same query returns the same 4 repositories.** The
measurement replicates perfectly. The inference does not survive, because two
large permissive categories were invisible to it:

- **Agentic payments** (§12) — over 15,000 stars across eleven repos, none of
  which contains the phrase "finance AI agent".
- **Real-time AML** — Tazama, a Linux Foundation platform with 25+ Apache-2.0
  repositories pushed this week, which this KB had declared **verified open by
  function** as its biggest build-vs-buy gap. Three passes of queries said
  "AML" and "transaction monitoring"; the project says **financial crime risk
  management (FRMS)**.

Both were missed the same way, and neither was a search-effort problem. The
rule that falls out, and that belongs in every industry KB in this family:

> A keyword metric measures the vocabulary, not the world. Before concluding
> that a category is empty, re-run the query **in the words the practitioners
> in that category use about themselves** — and when a gap has survived three
> passes, suspect the query before you believe the gap.

A corollary for this KB specifically: the same failure may be hiding Canadian
rules, where OSFI reportedly writes **"autonomous decision making"** rather than
"agentic AI". A keyword sweep for "agentic" over Canadian regulation would
return a confident and false zero.

## 14. Licence evidence now has five tiers, not two

Three passes have turned this from a footnote into a classification. Every tier
here is held by a real asset measured in this KB:

| Tier | What is on disk | Exemplar | Verdict |
|---|---|---|---|
| 1. Filed licence | Full canonical text | 50+ rows in this KB | Use it |
| 2. Grant by reference | 400–800 B: copyright line plus "Licensed under the Apache License, Version 2.0 … obtain a copy at …" | `coinbase/agentkit` (571 B), every `mojaloop/*` (756 B) | **Valid grant.** Classifier says `NOASSERTION`. Attach the full text when vendoring |
| 3. Machine-readable identifier, no file | `SPDX-License-Identifier` headers in source plus `"license"` in `package.json` | `tazama-lf/tms-service`, `typology-processor`, `event-director` | **Valid and standards-compliant.** Strongest of the no-file cases; raise it upstream anyway |
| 4. Prose only | A sentence in the README, nothing machine-readable | `virattt/dexter` (27,988 stars, and now cold since 2026-09-23), `bacen/pix-api` (badge) | Read and prototype; **do not vendor** |
| 5. A LICENSE file that is not a licence | 398 B pointing at a vendor's commercial Terms of Use | `visa/trusted-agent-protocol` | **Not open source.** Hard exclusion |

Tiers 2, 3 and 5 all report SPDX `NOASSERTION`. **Two of them are safe and one
is a trap**, so `NOASSERTION` carries no information at all until the file is
opened — and tier 5 is the one that defeats a pipeline checking merely that a
LICENSE file exists.

A refinement to the byte-count checksum, also measured this pass: both x402
repositories read **11,324 B** against a canonical Apache-2.0 of 11,357–11,358.
Diffed with leading whitespace normalised, the difference is **zero** — 33 bytes
of indentation. **Below canonical means whitespace; above canonical means
appended terms; 400–800 B means a grant by reference.** Three directions, three
meanings.

## 15. Agent autonomy is now measured, and it is ~2%

The single most useful number this pass, because it is the one a client's board
will ask about. From the BoE/FCA survey published 26 October 2026: about **80%
of responding firms have AI agents in production** — and about **2% run agents
with broad autonomy**. Generative AI is 56% of reported AI systems, up from 17%
for foundation models in 2024.

Three independent confirmations that the ceiling is deliberate, not temporary:

- **ECB, November 2026 FSR:** euro-area banks are in operational deployment for
  generative AI while **agentic AI is largely pilot or planning**, with autonomy,
  model drift and unexplainable *actions* named as the distinct risks.
- **OSFI, July 2026 bulletin:** treat AI outputs as **decision inputs**, keep
  human oversight for high-impact decisions, approval checkpoints before
  high-impact actions.
- **LATAM, in production:** Brazilian and Mexican open-banking initiators
  (Iniciador, Bipa, Fintoc) require the customer to confirm **each** payment by
  biometrics or in-app, even where agent-initiated payment already works at
  scale.

A supervisor, a central bank, a survey and a live market on three continents
all land on **agent proposes, human releases**. The commercial consequence is
that the sellable unit is not autonomy, it is the **approval rail**: the
mandate record, the enforcement gateway, the audit trail per decision. That is
unglamorous, scoped, fundable work — and every component for it in this KB is
permissively licensed.

## 16. The spending is in the back office; the catalogues are in the front

The Cambridge CCAF *2026 Global AI in Financial Services Report* — 628
institutions, vendors and regulators across 151 jurisdictions, and the most
rigorous dataset available to this KB — finds **four of the top five AI use
cases in financial services are back-office functions**. Deloitte (March 2026)
puts at-least-moderate agentic adoption in financial services at 21%, slightly
**below** the cross-industry average of 23%.

Read together these say something specific: finance is not ahead on agents, it
is **ahead on operations**. And until this pass, this KB's catalogue was the
mirror image of the spending — ~123,000 stars of trading agents, zero
reconciliation rows, zero rows that could read a bank statement file.

The measurable form of the imbalance:

| Plane | Combined stars |
|---|---|
| Trading and investment agents | ~123,000 (TradingAgents alone) |
| Payment message layer (14 permissive repos) | ~2,700 |
| Back-office reconciliation agents (7 repos) | ~66 |
| Verification of Payee (the whole world, 2 repos) | **0** |

**A discovery process ranked by stars will find the operator plane last, in
every industry.** The legal KB measured the identical pattern on billable-hours
tooling and explained it: the people who do this work do not browse GitHub.
Second independent confirmation, different industry — this is now a cross-KB
regularity and should be tested in the remaining ten.

The corollary is commercial. CCAF also finds **76% of large institutions cannot
easily measure AI value**. A reconciliation, screening or validation build has
a baseline that already exists in the client's own operations — exception
counts, touch rates, days-to-close, match rates. The boring plane is the one
that can prove it worked.

## 17. A date is not a durable fact — and this now extends past regulation

Pass 2 of this KB established the rule after finding its own headline
recommendation resting on an EU AI Act Annex III date that had been deferred to
December 2027. **The same failure mode has now been measured on a
market-infrastructure date**, which generalises it:

- SWIFT's **CBPR+ MT/MX coexistence genuinely ended on 22 November 2025** —
  passed, irreversible, exactly a year before this pass.
- On **27 August 2026**, Swift deferred the remaining SR2026 payment changes
  (including removal of unstructured postal addresses) and the Federal Reserve
  rescheduled the corresponding **Fedwire release to November 2027**.
- **Secondary sources still print 14, 16 and 23 November 2026 as live
  deadlines.** This pass ran in the exact week those sources name.

Two rules, both transferable to every industry KB in this family:

1. **Any claim whose urgency rests on a date needs a second leg that does not
   move.** Here the second leg is strong: coexistence *already ended*, so firms
   are live and in the post-migration data-quality and reconciliation phase that
   the BIS CPMI brief (April 2026) describes. That work does not evaporate when
   a date slips.
2. **The stale version of a deadline is better indexed than the correction.**
   The deferral is eleven weeks old and the November 2026 articles still
   dominate retrieval. Identical to the LATAM disinformation pattern the legal
   KB recorded three passes running, where guides asserting Brazil and Mexico
   have AI laws in force outrank the accurate sources.

## 18. Licence evidence has seven tiers, and `NOASSERTION` is not a finding

§14 recorded five tiers. Two more were measured this pass, both on
high-traction repositories, both reported by GitHub as `NOASSERTION`:

| Tier | Example | Evidence | Consequence |
|---|---|---|---|
| 6 — specification licence | `finos/common-domain-model` (296★) | **Community Specification License 1.0**, 16,142 B | A standards instrument with patent and contribution terms. The spec and an implementation of it are different legal objects |
| 7 — permissive with advertising obligation | `quickfix-j/quickfixj` (1,161★, 679 forks) | **QuickFIX Software License 1.0**, 2,096 B, BSD-4-clause-shaped | Commercially usable, **but clause 3 requires acknowledging quickfixengine.org in end-user documentation**, and clauses 4–5 restrict naming. Adds a deliverable to every handover; GPL-incompatible |

**The operative lesson is about the classifier, not the licences.**
`NOASSERTION` means GitHub declined to classify — it is the absence of a
finding, and this KB has now resolved it to: genuine Apache-2.0 with a
copyright preamble (twice), MIT behind a trademark notice (once), a
specification licence, a custom advertising-clause licence, and — in
`visa/trusted-agent-protocol` — **a LICENSE file that grants nothing at all**.
Five different realities behind one label. Every `NOASSERTION` row in every
industry KB needs the file opened and its bytes counted.

A third, smaller confirmation this pass: the byte-band rule predicted all
**27 of 27** licences before any file was opened, and the 200-byte LICENSE in
`sebastienrousseau/bankstatementparser` resolved, as the rule says a
far-below-band count must, to a **pointer** — here to a genuine dual
Apache/MIT grant (10,287 B and 1,075 B, both fetched). The rule's value is that
it tells you to look, not that it predicts what you find.

---
*Researched 2026-11-09; re-verified and corrected 2026-11-21; sections 12-15
added 2026-11-22 (pass 3); sections 16-18 added 2026-11-22 (pass 4). The regulatory dates in section 5 supersede the 2026-11-09
revision; section 13 supersedes section 7's conclusion. Sources are largely
vendor and bank thought-leadership — with three exceptions now: the CCAF-led
survey, the BoE/FCA survey of 26 October 2026, and ECB/EBA supervisory
publications. Those three are the rigorous datasets in this KB and are cited as
such.*

## 19. Open-source supply follows the file format, not the decision

**Measured this pass over 21 GitHub searches; the full tables are in
`agents/top.md`.** This is the first trend in this file that is a law about
the supply side rather than an observation about demand.

Where the work is defined by a **byte-level specification**, the top repository
is mature, permissive and maintained:

| Category | Top repo | Stars | Licence |
|---|---|---|---|
| Double-entry accounting | `ledger/ledger` | 6,078 | BSD-3-Clause |
| ISO 8583 card messaging | `moov-io/iso8583` | 539 | Apache-2.0 |
| EN 16931 e-invoicing | `josemmo/einvoicing` | 180 | MIT |
| XBRL parsing | `manusimidt/py-xbrl` | 154 | GPL-3.0 |
| Metro 2 credit reporting | `moov-io/metro2` | 130 | Apache-2.0 |

Where the work is a **judgement**, nothing exists above a hobby project:
three-way invoice matching tops out at **1 star**, dunning at **1**, chargeback
representment at **1**, loan-servicing amortisation at **1**, cash forecasting
at **7**; `chart of accounts agent LLM posting` returns **zero results**; the
most-starred IFRS 9 repository has 135 stars and **no licence file at all**.

Result count is not the signal. `Metro 2 credit reporting` returns ten results
and a 130-star Apache-2.0 library. `cash flow forecasting treasury` returns
forty-seven and nothing usable.

**The mechanism.** A format is an obligation shared by every institution in a
jurisdiction: published, binary conformance, one correct implementation serves
everyone — so it is written once and starred. A judgement is specific to one
institution's data, policy and risk appetite, has no published spec to validate
against and no shared artefact to converge on. There is nothing general to
open-source, so nobody does.

**Consequence: adopt the parser, build the decision.** Everything with a format
— ACH, ISO 8583, ISO 20022, Metro 2, BAI2, X12, EN 16931, iXBRL, SAF-T,
CPA-005 — is solved and free, and writing one is rework. Everything that is a
judgement is greenfield with no incumbent to displace, and it is where the
client's margin is.

**Corollary that resolves trend #1's value-measurement problem.** CCAF reports
55% of industry, 63% of regulators and 76% of large institutions find AI value
hard to measure. Format work is measurable by construction — the file either
conforms or it does not. Judgement work is precisely what resists measurement.
So the engagement that starts at the format layer **has a defensible number on
day one and can fund the judgement layer from it**, which is a sequencing
argument this KB has not previously been able to make with evidence.

**To test in the other eleven industries.** The prediction is specific and
falsifiable: in any industry, permissive mature open source clusters on
published interchange formats (HL7/FHIR, EDIFACT/GS1, IEC 61850/CIM,
OpenTravel/NDC) and is absent from the decision layer above them. The legal KB
already produced this result without naming it — SALI LMSS exists, UTBMS
judgement tooling does not.

## 20. The adoption/assurance balance inverts by region — and it changes the pitch

Three regional surveys this pass, read together, show the same gap opening from
opposite directions:

| Region | Adoption | Assurance |
|---|---|---|
| APAC | **most mature globally** for AI in wealth and asset management (FNZ/ThoughtLab, 500 firms); 61.2% of organisations already using AI/ML (Money20/20 Asia) | only ~half of firms have a fully established AI assurance programme, against 59% globally (ComplyAdvantage) |
| EMEA | 61% in-house adoption, the highest in the world | **14%** have specialised AI actually implemented; 56% are using generic tools |
| North America | strongest optimism among surveyed finance leaders | genAI and agentic placed *outside* model-risk guidance — **no examiner playbook exists to inherit** |

Every region has the same deficit and arrives at it differently: APAC by
out-running its own governance, EMEA by adopting generic tools under the
world's strictest documentation regime, North America by regulatory vacuum.

**This changes what leads a pitch, by region.** APAC leads with evidence and
auditability against declared adoption. EMEA leads with documentation against a
binding regime. North America leads with **writing the control framework first**,
because whoever writes a defensible one sets the de facto standard.

All three converge on the same deliverable — a control and evidence layer — so
the engineering is shared across regions even though the sales argument is not.

**Caveat, stated because it matters:** every figure in the table is a vendor or
consultancy survey with its own sampling and commercial interest. They are
directionally useful and should be quoted with attribution, never as fact.

---

## 21. Open source follows the file that MORE THAN ONE PARTY must read

**This supersedes §19's single clause and keeps its evidence.** §19 concluded
that open-source supply follows the published file format rather than the
decision. Pass 6 tested that on securities and derivatives — a plane this KB
had never touched — and found the law **half right in a way that matters**,
because several formats there are specified to the byte and have nothing behind
them at all.

Measured 2026-11-25:

| Format | Who must read it | Supply |
|---|---|---|
| FIX | every counterparty | `quickfix-j/quickfixj` 1,161★; `da4089/simplefix` 255★ MIT |
| SWIFT MT | every bank | `prowide/prowide-core` 296★ Apache-2.0 |
| ISO 20022 | every bank | `prowide/prowide-iso20022` 240★ Apache-2.0 |
| ISDA CDM | every dealer | `finos/common-domain-model` 297★ + `finos/rune-dsl` 50★ |
| FpML | in practice, vendors | **nothing** — best is 16★, unlicensed, last pushed 2016 |
| MiFIR RTS 22 | one regulator, via an ARM | **nothing** — 2 results, both unlicensed |
| EMIR REFIT | one trade repository | **nothing** — 6 results, 1★ best |
| CAT | one processor | **nothing** — 0 results |

The specification quality is not the variable. **The number of parties who must
read the file is.** A many-to-many format is read by everyone who writes it, so
reading a counterparty's message is how you find your own encoder's bug: shared
implementation, shared value, stars. A one-way submission is read by one party
that publishes no reader, so the submitter gains nothing from sharing and
cannot test against a second implementation — and under MiFIR and EMIR usually
cannot submit directly anyway, because a licensed ARM or trade repository
stands in between and sells that layer.

**Second clause, and it is the predictive one: where the regulator publishes
the corpus it collects, a reader ecosystem forms anyway.** SEC EDGAR,
Companies House (`kanedata/ixbrl-parse` 72★), EDINET
(`matthelmer/edinet-tools` 59★) — all one-way submissions, all with live
permissive tooling, all with **published corpora**. MiFIR, EMIR and CAT publish
nothing. It is the published corpus, not the published schema, that creates the
population.

§19 is not withdrawn: a judgement produces no file at all, so nobody reads it,
so nothing is shared. Same mechanism at its limit.

**Prediction for the other eleven KBs, falsifiable:** one-way regulatory
submissions will be as bare as MiFIR regardless of how well specified they are
(healthcare quality reporting, energy REMIT filings to ACER, automotive
type-approval dossiers), while many-to-many exchange formats stay mature
(HL7/FHIR, IEC 61850, GS1/EDIFACT, OpenTravel). The legal KB already produced a
consistent point without naming it: DataJud publishes **metadata only**, and
its tooling is correspondingly thin.

**And one commercial inversion.** §19's rule was *adopt the parser, build the
decision*. In one-way reporting there is no parser to adopt, ever. The
engagement sits **either side of the vendor**: reconcile the submission against
the firm's own books before it goes, reconcile acknowledgements and rejections
back after. Deterministic oracle, no competition with the incumbent, and it is
where reportable-accuracy exposure actually sits.

## 22. There are three licence classes, not one — spec, code and data — and the badge reports the wrong one

**This extends §18 (licence evidence has seven tiers, `NOASSERTION` is not a
finding) with the distinction §18 was missing.** §18 treated licence
identification as a problem of *reading the file correctly*. Pass 6 found a
prior problem: **the file may not be a software licence at all**, and the
repository will look completely normal.

| Class | Example | Licence | Lines | Grants |
|---|---|---|---|---|
| Specification | `finos/common-domain-model` 297★, `finos/FDC3` 275★ | Community Specification License 1.0 | 99 | Rights over a **document** + a patent commitment to implementers. Not software rights |
| Implementation | `finos/rune-dsl`, `finos/FDC3-Sail`, `finos/tracdap` | Apache-2.0 | 201 | Ordinary permissive software rights |
| Document | `finos/ai-governance-framework` 121★ | CC-BY-4.0 | 395 | Rights over prose |
| Data | `opensanctions/*`, 1,543★ combined | **code MIT / data CC BY-NC 4.0** | 23 | Code free; **data non-commercial**, some files unlicensable at all |

Three observations that each cost real money if missed:

1. **The two most-starred repos in the FINOS list are not software.** GitHub
   reports `NOASSERTION` on both, which is why this KB has carried them as
   "licence unclear" rather than "different kind of artefact". Depend on
   `rune-dsl`, not `common-domain-model`.
2. **`CC-BY-4.0` on a repo full of governance content is correct and still not
   a software licence.** The legal KB's "Creative Commons is not a software
   licence" finding, in a second industry.
3. **The data trap is the expensive one.** Screening a client's customers is
   commercial by definition; the OpenSanctions data is CC BY-NC 4.0 and its own
   README says some files "we cannot license at all". The MIT badge covers the
   loader, not the load.

**Rule: read the licence of the data separately from the licence of the code,
and never infer either from the other.**

## 23. The new agent shape is a wrapper around a register, not a worker

Of the seven agentic assets added this pass, **four are MCP servers wrapping a
source of truth**, all published within three weeks:
`finos/aigf-mcp-server` (the FINOS AI governance framework),
`olgasafonova/gleif-mcp-server` (the GLEIF LEI register),
`mselcukozturk/risk-calculation-mcp` (IRB/standardised risk weights),
`apognu/motiva` (the OpenSanctions matching API, reimplemented).

Earlier passes of this KB catalogued agents that *performed* financial work —
dispute triage, three-way match, reconciliation. These do something different
and, for this industry, better-shaped: they let an agent **ask an authority and
cite the answer**.

Why the distinction is load-bearing rather than stylistic: an agent that
*computes* a risk weight is a model, and a model in a regulated institution
must be inventoried, validated, monitored and defended to an examiner. An agent
that *queries a register and cites it* is an integration. Under SR 26-2 and
OSFI E-23 those are not the same object with different labels — they are
different obligations with different costs.

So the architectural guidance this KB has repeated from the dispute and Metro 2
planes now has a distribution channel: **put the authority behind a tool call,
keep the model on the narrative side, and the validation burden stays where it
belongs.** Pass 5's strongest single asset was a regulator's entire corpus
already exposed over MCP (`ajtgjmdjp/edinet-mcp`) — this is that pattern
generalising, and it is three weeks old.

Caveat kept honest: `risk-calculation-mcp` has **0 stars** and
`gleif-mcp-server` has 8. The *shape* is the trend. These specific repos are
prototyping seeds and design references, not dependencies.

## Pass 7 (2026-11-25) — the insurance trend line, and a licence trend nobody tracks

All adoption and regulatory figures in this section are **secondary sources**
(vendor blogs, consultancy summaries, trade press) unless marked otherwise, and
several conflict with each other. Where they conflict, both numbers are printed
and neither is adopted. The GitHub measurements are first-hand.

### Trend 21 — A profession can standardise on a licence, and MPL-2.0 is the one insurance chose

This is a first-hand measurement and it has no equivalent anywhere else in this
KB. Of the Casualty Actuarial Society's `casact` repositories, **MPL-2.0 is the
default**: 9 of the 12 top-starred carry it, byte-identical at 373 lines /
16,724 B. Exactly one (`casact/actsim`) is Apache-2.0.

The life side chose differently: `lifelib-dev` and all 16 `JuliaActuary`
repositories are **MIT**.

**Why this is a trend and not trivia.** This KB's standing brief is to prefer
MIT / Apache / BSD. An entire professional body's output sits just outside that
set, in **file-level copyleft** — permitted inside a commercial deliverable,
but with publication obligations attached to the library's own files. A
procurement screen that filters on "MIT or Apache" discards the reference
implementation of loss reserving. **The licence of a plane is a property of the
community that owns the method, and it must be measured per plane, not assumed
from the industry.** Practical posture in Pattern 23: *wrap, do not patch*; and
note the real fork — a **life** engagement is executable entirely under MIT, a
**P&C reserving** engagement is not.

### Trend 22 — Insurance AI is in production in the places that need no oracle, and in pilots everywhere else

- **Scaling is rare.** A Capgemini study of 344 executives across 18 markets
  reports **only ~10% of P&C insurers have successfully scaled AI**.
- **Corroborated across sectors:** Deloitte's 2026 Tech Trends reports **11% of
  organisations have agentic AI in production** generally, and EY reports
  60–70% of banks struggle to replicate AI beyond isolated programmes. Three
  independent sources converge on roughly one in ten. **This KB should stop
  treating "scaling AI" as the client's stated goal and treat it as the
  measured exception.**
- **Where it is real:** secondary APAC commentary places the most-evidenced
  production uses as customer service, **claims summarisation for a human
  adjuster**, and distribution enablement — all three are workloads where a
  human remains the decision-maker. The pattern matches this KB's repeated
  finding: the agent lands first where its output is *reviewed*, not relied on.
- **Where it is not:** one commentary on the APAC AI renaissance states
  explicitly that it "isn't happening in underwriting."
- **Consumer constraint, and it is a hard ceiling on claims automation:** a
  recent survey found **only 5% would accept an insurance claim decision made
  by AI without human review**. Treat straight-through claims denial as
  commercially unsellable regardless of model quality.
- **Most-cited production deployment of 2026:** AIG's underwriting assistant,
  built with Anthropic and Palantir (trade press; this KB already cites AIG
  elsewhere — this is a second sighting, not a new claim).

### Trend 23 — The supervisor arrived for insurers, and the instruments are inventories, not deadlines

This continues pass 6's NA finding (the examiner framework) into the **insurance**
supervisory stack, which pass 6 did not cover. **EIOPA had 0 mentions in this KB
before this pass; NAIC had 1.**

| Jurisdiction | Instrument | What it requires | Status |
|---|---|---|---|
| **US states** | **NAIC Model AI Bulletin** | A **written AI programme** covering governance, risk management, internal controls and third-party AI, for AI systems making or supporting regulated decisions | Adopted state by state. **Counts conflict:** one source says 23 states + DC by early 2026; another 25 by July 2026; a tracker says 27 + DC + Puerto Rico as of 2026-10-08. **None confirmed against the NAIC itself** |
| **EU** | **EU AI Act Annex III** | **Life and health insurance pricing and risk assessment classed high-risk**; obligations reported as applying from **2026-08-02** | Calendar remains in dispute — see pass 6's note on Reg 2026/1744 and verify in EUR-Lex before any client commitment |
| **EU** | **EIOPA Opinion on AI governance (Aug 2025)** | Govern AI **inside the existing Solvency II governance and risk framework**, not in a parallel AI track | In force as supervisory expectation |
| **EU** | EIOPA 2026 work programme | Support AI Act implementation; deliver **Guidelines on AI**; develop measures against discriminatory AI practices | Guidelines **pending** — a dated gap to watch |
| **US federal (banks)** | OCC Bulletin **2026-54** (2026-11-04) | First federal **examiner** framework for AI; no separate AI risk appetite — manage within existing frameworks | In force. Independently corroborates pass 6's NA finding |
| **US federal (banks)** | OCC Bulletin **2026-13** (April 2026) | Revised interagency model risk guidance, replacing SR 11-7 — **generative and agentic AI expressly out of scope** | In force. The gap pass 5 named is now confirmed by a second path |
| **US Treasury** | FS AI RMF + AI Lexicon (Feb 2026) | Voluntary, NIST-aligned | Voluntary |
| **Singapore** | MAS AI Risk Management Guidelines | Governance, explainability, oversight of third-party AI providers | **Consultation**; response possibly late 2026 |
| **South Korea** | Basic Act on AI Development and Trust Base | Region's first comprehensive **binding** AI statute | **In force January 2026** |
| **India** | IRDAI AI working group (June 2026) | Principles-based, non-statutory; explainability and human oversight | Non-binding |
| **Japan** | FSA / AI guidelines | Soft law. Sources conflict: one reports voluntary aligned standards from **April 2026 (FY2026)** with phased mandatory reporting **from 2027** | **Conflicting — verify with the FSA** |

**The deliverable this names, and it is the same one pass 6 found for banks:**
every instrument above asks for an **inventory and a written programme**, not a
model-performance threshold. NAIC asks for it explicitly. EIOPA asks for it by
folding AI into Solvency II governance. **So the insurance engagement that
sells in every region is the control-and-evidence layer**, and the regional
difference is only which regulator's vocabulary the document is written in.

### Trend 24 — Spend forecasts for agentic finance have become unusable, and saying so is the honest position

Collected this pass, all secondary, all mutually inconsistent:

- Agentic AI in financial services: **USD 7.6 bn (2026) → 41.1 bn (2036)**,
  banking ~42% of the 2026 figure.
- KPMG, via a blog: **USD 50 bn** global agentic AI spend in **2025**.
- A different blog: **USD 50 bn** in financial services alone **by end-2026**.
- AI in banking: **USD 45.6 bn (2026) → 143.6 bn (2030)**.
- Generative AI full-implementation value: **USD 200–340 bn annually**.
- "44% of finance teams will use agentic AI in 2026, an increase of over 600%"
  (attributed to Wolters Kluwer, not verified at source).
- JPMorgan: ~**USD 2 bn** of an **USD 18 bn** technology budget to AI.

**These differ by up to sevenfold and across different years and scopes. They
must not be combined, averaged, or put on a slide.** The one figure in this
block with a named organisation and a checkable denominator is JPMorgan's
2-of-18. This KB's position: **cite the deployment ratio (~10–11% in
production, three independent sources) rather than the market size** — it is
better corroborated and it is the number that actually shapes an engagement.

### What this pass could not measure, stated so it is not mistaken for coverage

- **Takaful / Islamic insurance:** 355 GitHub results, best relevant **4
  stars**. No permissive library. Informed gap.
- **IFRS 17:** the top-starred asset has **no readable licence file**; the
  Python engine is **archived**. Effectively no usable open implementation.
- **Solvency II SCR calculation:** 21 results, best 10 stars, unlicensed, last
  push **2018**.
- **No current ranking of leading AI-in-insurance vendors** by market was found
  for any region. Searched; not found; not invented.

## Pass 8 (2026-11-25) — the inbound data plane, and the institution as licence-setter

### Trend 25 — The law now has a boundary: it predicts parsers, not registries

Passes 5–7 built this KB's central law in three clauses — open-source supply
follows **the file format**, specifically the file **more than one party must
read**, where **the spec is readable without paying to join**. Pass 8 tested it
on a plane the KB had never touched and found the law holds *and* has a
boundary worth naming.

**Where it holds, exactly as predicted.** SDMX (ISO 17369) is a published,
multi-party, freely readable format, and the library population is healthy and
institutional: `ondata/opensdmx` (MIT, 58★, pushed today), `bis-med-it/pysdmx`
(Apache-2.0, the BIS's own), `eblondel/rsdmx` (111★), `amattioc/SDMX` (99★),
`dr-leo/pandaSDMX` (135★) and its live successor `khaeru/sdmx`.

**Where it does not, and why that is informative.** FIGI is also an open,
multi-party identifier standard — and its permissive library population is
`svyatov/sec_id` at **8★**, `philaris/figir` at 4★, and a GPL-3.0 R wrapper
last touched in **2016**. The format is published; the libraries did not come.

The resolution is not an exception but a refinement:

> **The law predicts libraries for formats you must *parse*. It predicts
> nothing for registries you merely *query*.** Where the authority runs a free
> public API, the lookup is a network call, and there is no file to implement —
> so no library accretes, no matter how open the standard is.

This matters when choosing where to start an engagement. A plane with a parser
population is a plane where the format layer is free and rebuilding it is
visible rework. A plane whose authority serves an API has **no format layer to
adopt** — the integration is the work, and it is small. Do not read "no
libraries" as "greenfield opportunity" until you have checked whether the
authority simply answers HTTP.

### Trend 26 — The licence is set by the institution's legal culture, not by the sector, language or ecosystem

The statistical plane is the first in this KB where the same artefact type, in
the same format, for the same purpose, is published by many institutions at
once. The licences diverge completely.

| Institution | What it publishes | Licence | Class |
|---|---|---|---|
| **BIS** (Basel) | SDMX libraries, ML library, an **agentic framework** | **Apache-2.0**, all 11 repos | Permissive |
| **World Bank** | Metadata editor, Stata/R tooling | **MIT** | Permissive |
| **ILO** (UN, Geneva) | `Rilostat` | **BSD-2-Clause** | Permissive |
| **Eurostat** (Luxembourg) | 95 repos incl. its SDMX client | **EUPL-1.1/1.2** | **Copyleft** |
| **SDMX-TWG** | The ISO 17369 standard itself | **No licence at all** | Unlicensed spec |
| Mexican agency clients | `inegiR`, `banxicoR` | **CC0** | Public domain |

**Two international institutions 300 km apart have opposite defaults.** The BIS
publishes Apache-2.0; the European Commission's statistical office publishes
EUPL-1.2 copyleft. Neither is a mistake and neither is negotiable — they are
expressions of each institution's legal culture.

This supersedes a convenient assumption this KB never wrote down but did rely
on: that *institutional provenance implies safe reuse*. The legal KB found
HMCTS publishing MIT and concluded "in EMEA the state publishes code". Pass 8
splits that: **in EMEA the state publishes code, and whether you can build a
product on it depends on which state body you are talking to.** The only
reliable procedure is per-publisher verification, every time.

**EUPL-1.2 enters this KB's licence vocabulary** at 286 lines / 13,826 B: an
OSI-approved European Commission copyleft licence, published in 23 languages,
with a compatibility list permitting relicensing to specified copyleft
licences. Usable, reciprocal, and to be isolated behind an interface rather
than linked into a core — the same treatment Pattern 18 prescribes for
country-specific format libraries.

### Trend 27 — Licence evidence has nine tiers, and the manifest tier is the one that was invisible

§18 recorded seven tiers and §22 split them into spec/code/data classes. Both
assumed the evidence is *a file whose name contains "licence"*. Pass 8 broke
that assumption twice.

**Tier 8 — the licence lives in a package manifest.** The statistical plane is
substantially R, and **CRAN declares licences in `DESCRIPTION`**. Seven
repositories, every one reported by GitHub as `NONE` or `NOASSERTION`, resolve
to **five different licences**:

| Repo | ★ | GitHub | `DESCRIPTION` | Side of the copyleft line |
|---|---|---|---|---|
| `rOpenGov/eurostat` | 257 | `NOASSERTION` | `BSD_2_clause` | Permissive |
| `expersso/OECD` | 147 | `NONE` | `CC0` | Public domain |
| `eblondel/rsdmx` | 111 | `NONE` | `GPL (>= 2)` | **Copyleft** |
| `MattCowgill/readabs` | 114 | `NOASSERTION` | `MIT` | Permissive |
| `ilostat/Rilostat` | 40 | `NOASSERTION` | `BSD_2_clause` | Permissive |
| `eurostat/restatapi` | 36 | `NONE` | `EUPL` | **Copyleft** |
| `Eflores89/inegiR` | 54 | `NONE` | `CC0` | Public domain |

The two most-starred sit on **opposite sides of the copyleft line**. Where a
`LICENSE` file exists at all it is often a **two-line CRAN stub** naming no
licence (`Rilostat`: `YEAR: 2026` / `COPYRIGHT HOLDER: International Labour
Organization`, 62 B) — so the probe finds a file and learns nothing, which is
worse than finding none. Generalises to every manifest ecosystem: R →
`DESCRIPTION`, Python → `pyproject.toml`, Node → `package.json`, Rust →
`Cargo.toml`, Java → `pom.xml`.

**Tier 9 — the short-form grant, where the pointer *is* the licence.**
`bis-med-it/pysdmx` and `sdmx-rest4js` carry a 14-line, ~648-byte LICENSE
incorporating Apache-2.0 by reference under a BIS copyright line. A valid
grant; rejected by any gate calibrated on 175–201 lines. Distinct from pass 4's
pointer case, where a second full-text file existed to fetch — **here there is
no second file.**

**And the defect that would have published a wrong row.** Probing
`sdmx-twg/sdmx-rest` returned a **non-404 body of 44 lines / 1,522 bytes** at
`LICENSE.rst`; direct re-fetch returned **404 on all three licence names across
`main`, `master` and `develop`**, with `README.md` returning 200 on `master`.
The repo has no licence file; the body was a transient proxy artefact. It was
caught because **no marker matched**.

> **Rule, hardening the Pattern 9 / Pattern 24 gate: a length measurement is
> valid only after a licence marker has matched. Marker first, length second.
> "Marker unknown" is never data — it means re-fetch and read.**

### Trend 28 — The agent surface for official data appeared in ninety days, and its licence tracks what it wraps

Nine MCP servers over statistical and central-bank data, **eight of them pushed
within the last month**, the oldest non-trivial one dating from March 2026.
Before this pass the KB had none.

The pattern in their licences is commercially legible:

- **Single-institution servers are permissive.** ISTAT, ECB, StatCan, Brazil,
  US-gov (MIT); OECD, IMF (Apache-2.0) — seven of eight, the exception being
  TÜİK with **no licence file**.
- **Multi-source aggregators are AGPL-3.0.** `Equibles` (248★),
  `openecon-data` (95★): where aggregation across publishers is the product,
  copyleft protects it.
- **Named counterexample:** `fred-mcp-server` (135★) wraps one source and is
  AGPL-3.0 anyway. A tendency, not a law — recorded as such.

**What follows for a build.** The aggregation layer is the part an AGPL project
is protecting *and* the part that is cheapest to rebuild over permissive
per-publisher servers. Compose the MIT/Apache servers behind one resolver; do
not link an AGPL aggregator into a client deliverable.

A caution on reading these star counts: eight of nine are under 120. On an
institutional plane **stars measure audience, not maturity** — a server
wrapping one publisher's SDMX endpoint is a small bounded artefact that does
not need a thousand stars to be correct. The counter-trend in the same breath:
`ValueCell-ai/valuecell` carries **11,068★** and has not been pushed since
**2026-03-09**, so the correlation runs the other way too.

### Trend 29 — The installed base is on the old version, and that is the engagement

**BIS Irving Fisher Committee, IFC Report 17** (February 2025): SDMX is
implemented by **about eight tenths** of surveyed institutions, up from two
thirds a decade earlier. An **SDMX Pulse** newsletter (June 2026) puts the
version mix among central banks at **SDMX 2.1 — 59%, 2.0 — 35%, 3.0 — 6%**,
with roughly two thirds of the remainder planning to move to 3.0.

Both figures are cited as what they are: the adoption number is a **2025**
survey, and the version split is a **newsletter, not a peer-reviewed survey**.

The reading, and it is the opposite of what a technology-led pitch would say:

1. **Build against 2.1, not 3.0.** 94% of the base is on 2.x. A 3.0-only
   client addresses 6% of publishers. `ondata/opensdmx` targets *any SDMX 2.1
   REST API*, which is why it is the one to lead with — while
   `cyanheads/imf-mcp-server` is SDMX 3.0 and therefore ahead of the base.
2. **The 2.1→3.0 migration is the billable work**, and it has the shape this
   KB keeps identifying as the good one: an externally published standard, a
   machine-checkable output, a named deadline culture, and a client who cannot
   opt out. It is a format-layer engagement, so by pass 5's corollary it
   produces a defensible number in week one and can fund the judgment layer
   above it.

### What this pass could not measure, stated so it is not mistaken for coverage

- **Star count for `khaeru/sdmx`** (the live `sdmx1` successor to the dormant
  `pandaSDMX`): `search/repositories` with `repo:khaeru/sdmx` returns
  `total_count: 0` while `ls-remote` resolves the repo and its Apache-2.0
  LICENSE fetches. Recorded as unmeasured, not guessed. **`search/repositories`
  is not an existence oracle.**
- **`OpenCyclos` licence** (`NOASSERTION`, 17★, dormant since 2021) — left
  unresolved because the repo is a five-year-stale fork of a superseded major
  version and is not proposable either way.
- **Whether the ECB's Integrated Reporting Framework (IReF) relies on SDMX.**
  The IReF timeline surfaced this pass (pilot Q2 2030, reporting Q2 2031,
  announced June 2026) but the source does not state an SDMX dependency, and it
  has **not** been assumed.
- **`www.gov.uk` is outside this session's permitted network domains**, so the
  UK Financial Services AI Adoption Plan recorded in `intel/market.md` this
  pass is secondary-sourced and flagged there. It was not read at its primary
  source.

---

## Pass 9 (2026-11-25) — the law gets its judgment clause, and the probe fails twice

### Trend 30 — Permissive supply follows a PUBLISHABLE ORACLE, not a file format

This is a correction to this KB's central finding, not an addition to it, and
it changes a commercial instruction the KB has published for four passes.

**What this KB has said since pass 5:** permissive, mature open source clusters
on published interchange formats and is absent from the decision layer above
them. The line that followed was **"adopt the parser, build the decision."**
Clauses 2–4 refined *which* formats (read by more than one party; readable
without paying to join; parsed rather than queried).

**What this pass measured:** the single most mature permissive asset in
financial services is not a parser.

| Asset | Licence | ★ | What it is |
|---|---|---|---|
| `lballabio/QuantLib` | BSD-3-Clause | 7,804 | Pricing models — pure judgment, no file format in sight. Pushed 2026-11-25 |
| `OpenSourceRisk/Engine` | Modified BSD | 831 | XVA and exposure analytics on QuantLib |
| `OpenGamma/Strata` | Apache-2.0 | — | Independent Java market-risk library |
| `ShichenXie/scorecardpy` | MIT | 814 | Credit scorecard development |
| `guillermo-navas-palencia/optbinning` | Apache-2.0 | 538 | Optimal monotonic binning with constraints |
| `amphibian-dev/toad` | MIT | 529 | Credit scorecard tooling |
| `eddyzzl/marvis-risk-agent` | MIT | 397 | Credit-risk agent: model development, validation, strategy |

A pricing model embeds a contested choice of stochastic process, calibration
method and discounting convention. A scorecard embeds a contested choice of
bins and features. Both are judgments. Both have permissive libraries with
hundreds to thousands of stars. **Under the format law they should look like
three-way match (1★) and dunning (1★). They do not.**

**The property that actually predicts supply.** A judgment acquires a library
when it has a **publishable oracle**:

1. **Correctness is decided outside any single institution** — by a closed-form
   solution, a published benchmark, a regulatory formula, or a statistical
   criterion. Not by this institution's policy or risk appetite.
2. **The deciding artefact is freely publishable** (this is clause 3, already
   in the KB, now generalised beyond file formats).
3. **It runs on a fixture small enough to ship in the repository.**

A file format satisfies all three trivially: the bytes conform or they do not,
the spec is public, and one sample file is the fixture. **A pricing model
satisfies all three too** — a European option has a closed form, the
mathematics is in textbooks, and the fixture is one instrument. QuantLib ships
exactly that as a regression suite. **So does a scorecard**: monotonicity and
information value are checkable, the method is published, and the fixture is a
public credit dataset.

**The counter-case, measured in the same pass, which is what makes the clause
falsifiable rather than a restatement.** Regulatory capital satisfies
conditions 1 and 2 and fails 3:

| Plane | Best permissive asset | ★ |
|---|---|---|
| ISDA SIMM | `meenmo/ISDA_SIMM` (MIT) | 32 |
| SA-CCR | `henrik-lauritsen-ch/SACCR-BCBS279` (MIT) | 2 |
| SA-CCR (R) | `sa-ccr/SACCR` (**GPL-3.0**) | 7 |
| FRTB | `frtb-net/FRTB` (**AGPL-3.0**) | 13 |
| ISDA's own SIMM reference | `Sleto/OpenSIMM` (Apache-2.0) | 0, dead since **2015** |

BCBS 279, CRR2 and the FRTB standards are published formulas, read by every
bank, parsed not queried. By clauses 1–4 this plane should be rich. It is the
thinnest measured this pass. **The formula is publishable; the fixture is not.**
You cannot check an FRTB charge against a closed form — only against this
bank's trading book under this regulator's national discretions, and that
cannot ship in a repository. Condition 3 fails, and the plane collapses to one
AGPL calculator at 13★ and a reference implementation abandoned eleven years
ago.

**The corrected commercial line, and it is better than the old one:**

> **Adopt whatever has a publishable oracle — including judgment. Build what
> needs the client's own book.**

The old line sent teams to rewrite QuantLib (a reviewer catches that) and told
them capital modelling was adoptable (it is not). The new line puts the
boundary where the evidence puts it. **The dividing question for any
engagement is one sentence: can the thing that decides whether this is correct
be shipped in a public repository?** If yes, it is already built. If no, that
is the engagement, and the first deliverable is the fixture.

**Falsifiable prediction for the other eleven industries:** a judgment layer
will have mature permissive libraries wherever correctness is decided by
published mathematics on a small fixture — actuarial reserving (already
confirmed by pass 7's three-language oracle), engineering load-flow
calculations in energy, dosimetry in healthcare — and will be empty wherever
the oracle needs the client's whole estate: capital adequacy, network planning,
population health risk adjustment.

### Trend 31 — US model-risk guidance covers the valuation plane and nothing else that matters

SR 26-2 / OCC Bulletin 2026-13 (**2026-04-17**) superseded SR 11-7, and
secondary reporting is consistent that **generative and agentic AI are out of
scope**, with examiners filling the gap through supervision and the agencies
planning a request for information on model risk as it relates to AI. This KB
recorded that in pass 8 as a gap: *no examiner's manual to inherit.*

**This pass found the exception, and it is commercially useful.** A valuation
or capital model built on QuantLib or ORE is **squarely inside** model-risk
scope — it is exactly what SR 11-7 was written for, and SR 26-2 continues to
cover it. So the valuation plane is the one place in financial services where
an AI-adjacent engagement arrives with **a mature supervisory vocabulary
already in place**: model inventory, development documentation, independent
validation, outcomes analysis, benchmarking against an alternative
implementation.

**Consequence for sequencing a North American engagement:** the second line of
defence has no accepted framework for an agentic workflow and a well-worn one
for a valuation model. An engagement that starts in the valuation plane can be
reviewed under guidance that already exists, and the governance artefacts it
produces — differential benchmarking, documented challenger models,
reproducible test suites — are the same artefacts the agentic work will need
later and cannot yet justify. **Start where the examiner has a manual.**

### Trend 32 — Licence evidence has ten tiers, and the roster tier breaks counting entirely

Pass 5 replaced byte bands with line counts after bytes misread
`moov-io/fincen`. Pass 8 brought the tier count to nine. **This pass broke the
line rule the same way, on a bigger asset, and found a second defect that no
count can fix.**

**Tier 10 — the grant behind a contributor roster.** `lballabio/QuantLib`:
`LICENSE.TXT`, **239 lines / 8,960 B**, GitHub `NOASSERTION`. Published BSD-3
band ≈ 28 lines; this is **8.5× out**. The content is 180 lines of contributor
copyrights running to 2026, then attribution notes for third-party code, then a
verbatim three-clause BSD grant. **BSD-3-Clause, fully permissive.** A
count-driven gate rejects a 7,804★ library.

**And the defect that counting cannot reach: GPL-3.0's body names Affero.**
`FinancePy-Org/FinancePy` (3,239★): 673 lines, SPDX `GPL-3.0`, title line
`GNU GENERAL PUBLIC LICENSE` — and three occurrences of "GNU Affero General
Public License" in the body, because **§13 is titled "Use with the GNU Affero
General Public License"**. GPL-3 ≈ 673 lines and AGPL-3 ≈ 660 are **13 lines
apart**, so no band separates them. Only the **first non-blank line** does,
confirmed against `FinceptTerminal` (**AGPL-3.0**, 34,209★), whose title line
reads `GNU AFFERO GENERAL PUBLIC LICENSE`.

**This is the expensive confusion in the whole licence-probe exercise.**
GPL-3.0 versus AGPL-3.0 is the difference between "we may ship a modified
binary with source" and "hosting this as a service obliges us to publish our
source." A probe that resolves the first as the second kills a usable asset;
one that resolves the second as the first creates an obligation nobody
budgeted.

**The rule, stated so it cannot be re-broken by a third counting scheme:**
every count — bytes or lines — is **an instruction to read the file**, never an
identification. Identify from the **first non-blank line**; fall back to a body
marker only for licences with no title line (BSD has none, MIT's header is
sometimes omitted); and confirm the grant by reading the **tail**, because a
roster lives at the top and the grant at the bottom.

**Fifth consecutive pass in which `NOASSERTION` resolves to a real permissive
grant** — QuantLib (BSD-3 behind a roster), ORE (BSD at `license.txt`),
`opencbdc-tx` (MIT at `COPYING`). **Three new filename tiers:** `LICENSE.TXT`,
`license.txt`, `COPYING`.

### Trend 33 — A measured absence is a finding, and the zero-trap has a limit

This KB has used the **zero-result trap** three times to overturn an apparent
gap: a low or zero result count usually means the query used a consultant's
words instead of the artefact's name (`BSA SAR filing` → 0, while
`moov-io/fincen` builds exactly those forms). The rule has been productive and
it has been applied as though it always holds.

**This pass found a case where it does not.** US mortgage data has a published
multi-party standard, MISMO, and `mismo in:name` returns **363 results**. The
count looks healthy; nearly all of it is collision — `mismo` is Spanish for
"same", so the field is led by a record-linkage library (LGPL-3.0, 24★), a
React Native screen-sharing package (MIT, 8★) and a Rust toy language. The only
mortgage-relevant repositories are `matmill5/MISMO` (**AGPL-3.0**, 5★) and
`alialiayman/MISMO-Creation-tool` (no licence, dead since **2021-01-03**).
**There is no permissive MISMO library, and the vocabulary correction did not
rescue the plane — it confirmed the absence.**

**Both failure modes are now measured, and they are symmetric:**

| Symptom | Usual cause | Test |
|---|---|---|
| Low count, real category | Consultant vocabulary instead of the artefact's name | Re-query as `{standard-or-agency} + {artefact noun}` |
| **High count, empty category** | **A collision carrying an unrelated population** | **Read the top rows; a count never shows a collision** |

`corep` → 3,897 results led by `nodejs/corepack` is the same failure as
`mismo`. **`basileia` collides with a Byzantine alternate-history worldbuilding
project.** `xva` collides with a voice-synthesis app at 642★. **A result count
carries almost no information in either direction; only the rows do.**

The standing consequence for every pass in every industry: **report a gap only
after reading the top rows, and once read, report it as measured.** An informed
absence — "MISMO has no permissive library, here is what was searched" — is
worth more to an engagement than a padded table, and this KB now has a case
where the honest answer was the absence.

### Trend 34 — The CBDC plane is permissive, central-bank-authored, and abandoned

`mit-dci/opencbdc-tx` (931★) is the public reference transaction processor for
a hypothetical general-purpose retail CBDC, from MIT's Digital Currency
Initiative and the Federal Reserve Bank of Boston's Project Hamilton. Its
licence sits at `COPYING`, is 21 lines, and reads *"Copyright (c) 2021 MIT
(Digital Currency Initiative) and the Federal Reserve"* — **an MIT grant
co-held by a US central bank.** Pass 8 found that the institution sets the
licence; here two institutions co-set a permissive one, which is the strongest
version of that finding.

**And nothing in the organisation has been pushed for 20 months** —
`opencbdc-tx` since **2025-03-20**, the orchestrator since 2024-08, the wallet
since 2024-09, the Terraform since 2023-06.

**How to use it, and this is the honest framing for a client conversation:**
it is the best publicly readable description of a high-throughput two-phase
retail payment core, written by people with a central bank's requirements, and
it is not maintained. **Read it, cite its architecture, do not link it.** A KB
that listed it as a live dependency on the strength of 931★ and an MIT grant
would be wrong in the way that costs a delivery team a sprint.

### What this pass could not measure, stated so it is not mistaken for coverage

- **`OpenGamma/Strata`'s star count and last push date.** Both `repo:` and
  `org:` queries return HTTP 422 while `ls-remote` resolves 3,029 refs and the
  licence file serves canonical Apache-2.0. Recorded as **not measurable**.
  Maintenance was inferred from the tag series reaching `v2.9.4`, which is
  weaker evidence than a push date and is labelled as such.
- **Whether MAS's AI Risk Management Guidelines are final.** One secondary
  source reports final guidelines issued **2026-10-07**; another reports MAS
  still consulting with a response expected late 2026. **Not resolved against
  a MAS primary document.** Pass 7 and 8 left comparable MAS items open; this
  is the third pass carrying an unverified MAS date, and it should be closed by
  reading `mas.gov.sg` directly rather than by another search.
- **The EU AI Act high-risk date for credit scoring.** The conflict this KB has
  carried since pass 6 persists: 2026-08-02 under the original calendar,
  deferred to **2027-12-02** for credit scoring and life/health insurance under
  the Digital Omnibus amendment. **Still not verified against EUR-Lex.**
- **Whether ORE's "15th release" maps to any tag.** The repo carries 21
  non-peeled tags and the project describes v15/v16/v17; the mapping between
  the two numbering schemes was not established. Pin the tag, never the count.

## 14. The sustainability disclosure duty migrated from the issuer to the bank

Measured 2026-11-28. In a single year, three of four regions **cut** corporate
sustainability-reporting obligations while **hardening** the prudential
obligation on financial institutions. For a financial-services KB this is the
only framing that matters: our clients are on the receiving end of the duty.

| Region | Issuer duty in 2026 | Prudential duty on banks |
|---|---|---|
| EMEA | **Cut.** Omnibus I = Directive (EU) 2026/470; in force 18-Mar-2026 | **Raised.** EBA/GL/2025/01 applies to large institutions from 11-Jan-2026 |
| LATAM | **Cut.** CVM Resolution 244 (29-May-2026) makes CBPS 01/02 voluntary | **Raised.** Resolução BCB 586 (4-Sep-2026) aligns GRSAC to ISSB, S1–S4, open data, phased from 1-Jan-2027 |
| APAC | **Raised.** AASB S2 phased from 1-Jan-2025; SSBJ from Mar-2027 | **Raised.** MAS transition-planning guidelines, Mar-2026; Singapore-Asia Taxonomy 2nd ed., 11-Nov-2026 |
| NA | **Cut.** SEC rescission proposed 29-May-2026; CA SB 261 enjoined | **Cut.** Fed/FDIC/OCC rescission, 90 FR 51756, 18-Nov-2025 |

**NA is the only region retreating on both axes.** APAC is the only one
hardening on both.

### Why this is an engineering problem and not a compliance talking point

EBA Pillar 3 ESG templates require, per secondary sources, **counterparty
Scope 1, 2 and 3 emissions, financed-emissions intensity by sector, GAR, BTAR
and physical-risk concentration**. Omnibus I simultaneously lifted the
reporting obligation from companies below 1,000 employees / €450M turnover —
estimated at **80–90%** of the previously in-scope population (sources differ;
the range is the honest figure).

**The bank must now report what its counterparties are no longer obliged to
tell it.** That is a scissors, and it is a build: extraction from whatever
documents exist, proxy estimation where none do, and provenance good enough to
survive a supervisor. It is also the reason the surviving half of OS-Climate is
the extraction and physical-risk half (see `repos/foundations.md`).

### Corollary that revises this KB's own NA rule

The standing rule reads: *in NA never sell the deadline — sell the cost of a
duty the client already carries.* On this plane **there is no federal duty left
to sell against at all.** The NA driver is therefore neither a deadline nor a
domestic duty, but **counterparty and investor demand transmitted from EMEA and
APAC**: a US bank lending to EU corporates, or funded by EU institutions,
inherits the data requests even though no US rule compels it. Sell the
counterparty, not the regulator.

## 15. Fourth consecutive industry in which NA retreated — and the first where it retreated twice

Retail pass 8 found FSMA 204 extended. Technology pass 13 found ADA Title II
pushed to 2027-04-26/2028-04-26. Education pass 10 found the OSTP Nelson memo
reported in repeal. **Financial pass 10 finds the SEC climate rule proposed for
rescission *and* the interagency bank climate principles already rescinded.**

Four consecutive industries, now with primary-source documentation on this one:
OCC withdrawal **31-Mar-2025**; joint Fed/FDIC/OCC rescission announced
**16-Oct-2025**; published in the Federal Register **18-Nov-2025 at
90 FR 51756**, covering institutions above **$100B** in consolidated assets;
the Fed left the NGFS some months earlier. The rescission notice itself states
that neither the principles nor the rescission requires or prohibits
consideration of any particular risk.

**T86 is upgraded from trend to standing condition for NA**, and it now has one
case documented from the Federal Register rather than from commentary.

## 16. Counter-trend: an archived repo is still topping the charts, and the push date hides it

§9 recorded archived and stalled projects topping star rankings. This pass
found the mechanism that makes it invisible: **`pushed_at` can be the archival
commit itself.** `os-climate/ITR`'s last three commits are a pre-commit bot
update and two "mark repository as archived" commits, all dated 2026-07-10.

Across `org:os-climate`, **64 of 90 repositories are archived**, and the
sweep gave most of them a recent-looking push date.
`hyperledger-labs/blockchain-carbon-accounting` — 220★, the most-starred
carbon-accounting repo on GitHub — is archived too.

**Operational consequence: `archived:false` is now a mandatory qualifier in
this KB's enumeration queries.** It costs nothing and it is the only signal
that does not invert.

## 17. The open-finance plane, and the clause that completes this KB's own thesis

### Trend 35 — Publication is not licensing, and the mandate decides which you get

This KB's central thesis (Trend 30) is that permissive supply follows a
**publishable oracle**: correctness decided outside the institution, the
deciding artefact freely publishable, and a fixture small enough to commit.
Open finance satisfies all three conditions in every jurisdiction that has it —
the conformance suite *is* the oracle, and it is literally published — so the
thesis predicts uniform permissive supply.

It does not happen. Measured this pass, byte by byte:

| Jurisdiction | Spec text | Conformance oracle | Reference implementations |
|---|---|---|---|
| Australia (CDR) | **MIT, grant covers the specifications** | MIT | **MIT**, complete set |
| UK (OBL) | **No licence file** | **MIT** | MIT |
| India (AA) | **No licence file** | **Apache-2.0** | Apache-2.0 |
| Brazil (OFB) | **No licence file** | **No licence file** (live, 2,037 refs) | **No licence file** |
| United States (FDX) | **Not on GitHub** | **Not on GitHub** | Commercial only |

> **Clause 4: the oracle must be publishable, *and* someone must be ordered to
> publish it, *and* that someone must then choose to grant a licence.** A
> mandate to publish is not a mandate to license.

Brazil is the falsifying case this pass went looking for and found. It has the
most active conformance estate in the plane
(`OpenBanking-Brasil/conformance`, 2,037 refs, pushed two days before this
pass) and **zero** permissive supply, which clauses 1-3 cannot explain. Only
the licensing decision explains it.

**The question that now sizes an open-data engagement**, alongside pass 9's
"can the thing that decides correctness be sent to a public repo?":

> *Was anyone ordered to publish it — and did they attach a licence?*

### Trend 36 — In 2026 the open-finance mandate receded in both of the largest markets

The direction of travel is the opposite of the last five years, and it happened
in this calendar year:

- **United States.** CFPB Section 1033 is **enjoined** — a federal district
  court in Kentucky stayed the tiered compliance dates, enforcement has been
  barred since late 2025, and the **1 April 2026 compliance date for the largest
  institutions passed without legal effect.** A rewrite reached White House
  review around August 2026.
- **European Union.** **FIDA**, the open-*finance* regulation, is on the
  Commission's list of pending proposals it intends to withdraw, after more than
  three years with lawmakers and no trilogue since June 2025. **PSD3/PSR
  advance** instead — Council first-reading positions 29 October 2026,
  Parliament second reading indicatively 14 December 2026. Payment-account
  access survives; **savings, investment, pension and insurance data lose their
  legal route**, leaving GDPR portability and bilateral contracts.

And where a mandate receded, the standard retreated behind a toll gate — FDX
has **no GitHub presence at all** (`org:` → 422 on two spellings, name search →
0), and three of three independent EMEA MCP servers reach bank data through the
same commercial aggregator.

Meanwhile APAC's mandates advanced and the licences followed: Australia
re-released its complete MIT reference set on 2026-10-15; India's Sahamati
licenses its certification framework Apache-2.0.

**Commercial reading.** Stop selling "open banking readiness" in NA and the EU
as though a deadline were coming. In NA sell integration velocity and governance
on a commercial aggregator; in the EU sell PSD3 migration assurance (the
December 2026 vote is the budget event) and **bilateral** open-finance data
work, because there will be no statutory API for the non-payment data. Both are
narrower and more honest than the pitch that was correct in 2024.

### Trend 37 — For the first time in this KB, APAC has the best permissive supply in a plane

Across ten prior passes, this KB's regional ranking has been stable: NA or
Europe first on permissive supply, APAC strong in specific niches (three of
four leading credit-scorecard libraries), LATAM last or absent. Open finance
inverts it, and not because of market size — because a **public research agency
made a licensing choice.** Australia's CDR standard carries MIT with a grant
that explicitly covers the specifications, from Data61/CSIRO; the complete
holder/recipient/register/authorisation reference set is MIT; the test suites
are MIT.

The lesson generalises past this plane: **where a public body is both the
standard-setter and the publisher, the licence is a policy choice that can go
either way, and it is worth checking per jurisdiction rather than assuming a
regional pattern.** The three largest open-finance ecosystems by participant
count sit in three different licence positions.

### Trend 38 — Agentic AI is in production; agentic AI on open-data rails is not

FINOS and LF Research's **2026 State of Open Source in Financial Services**
(6th annual, November 2026, with GitHub, Scott Logic and BrightQuery) reports:

- financial-institution commit activity on GitHub **up 63% year over year**
- **64%** of respondents at organisations **already running agentic AI in
  production** — 41% internal, 23% external
- **78%** mostly or fully aware of the open source components in their systems
- recommendations: quantify open source ROI for boardrooms; standardise on open
  AI governance including open-weight models

Against that, this KB's own measurement of the permissive agentic layer on
open-finance rails: **seven MIT repositories, the largest at 336★, four under
60★, the newest three weeks old.** The gap between 64% agentic-in-production and
a seven-repository ecosystem is the most precisely bounded opportunity this KB
has published — large enough to matter, narrow enough that a studio can be
genuinely early.

(Figures are from the Linux Foundation's own blog and newsletter summaries; the
full PDF was not read. **Correction to pass 9**, which recorded one document
"dated 2026-08-31": there are **two** — this November-2026 survey report, and a
separate *AI and Open Source in Financial Services* report from the June-2026
London AI in Finance Leadership Summit, which is where the August file date came
from.)

### Trend 39 — Open source can publish a client; it cannot publish an authorisation

Three independently authored MIT personal-banking MCP servers were catalogued
this pass, and **all three** reach European bank data through the same
commercial regulated aggregator. That is a structural boundary, not a
coincidence of three authors: PSD2 account access requires an **authorised
third-party provider**, and a licence to operate cannot be forked, starred or
vendored.

This is the cleanest build-vs-buy line this KB has drawn. Everything **above**
the boundary — agent, tools, reasoning, consent UX, categorisation,
reconciliation — is MIT and composable. Everything **at or below** it is a
regulated commercial dependency that no quantity of open source removes. Price
the aggregator as a vendor on the first slide, not as a library in an appendix.

The same shape should be expected in any regulated-access plane: where the law
requires an authorised intermediary, the permissive layer will terminate there,
and a plane that looks "thin" may simply be a plane whose floor is a licence.

### What this pass could not measure, stated so it is not mistaken for coverage

- **Canada open banking: not searched.** Named so the omission is not read as a
  measured absence.
- **Japan, Korea, Singapore open-finance repositories: not enumerated.** APAC
  coverage this pass is Australia and India only.
- **FDX specification contents: not read** — behind membership. Only its GitHub
  absence is claimed.
- **Every regulatory fact above is secondary.** CFPB 1033's stay date conflicts
  across sources (29-Oct-2025 vs Nov-2025); FIDA's withdrawal is reported as
  intended and is **not yet formal**; the 14-Dec-2026 Parliament date is
  described as indicative. EUR-Lex and the Federal Register were not read, and
  `eur-lex.europa.eu` has been outside this session's permitted domains in
  prior passes.

## Pass 12 (2026-11-29) — the post-default trend line, and a tier that is popular and ungrantable

### 24. The pre-default / post-default axis is a real boundary, and abundance on one side says nothing about the other

This KB holds four maintained permissive credit-scorecard libraries
(`scorecardpy` 814★, `optbinning` 538★, `toad` 529★, `scorecardpipeline` 266★).
It holds **zero** permissive collections-decision engines. Same industry, same
borrowers, same data — and the supply differs by two orders of magnitude.

The boundary is the **oracle**, exactly as cycle 8's thesis predicts. A scorecard
can be scored against a holdout: did the borrower default, yes or no. **A
collections treatment cannot — there is no published answer to "was this
treatment of this debtor right".** So the pre-default side accumulates libraries
and the post-default side accumulates nothing.

**The practical trend to watch:** vendors are selling "AI collections" into a
tier with no public benchmark. Any claimed performance number on this plane is
self-reported by construction.

### 25. A new failure mode for an empty tier: popular and ungrantable

Until this pass, every empty tier this KB measured was empty of *interest* —
zero-star repos nobody used (the automotive valuation graveyard is the reference
case). The AI-collections tier is the inverse: **23★, 6★ and 3★, actively pushed
through 2026, and not one of them has a licence file of any name.**

This is a trend, not an accident. The artefacts are built by people solving a
real operational problem who never intended redistribution — and on a plane
whose buyers are compliance officers rather than developers, nobody pressures
them to add a licence. **Expect more of this wherever the users are not
engineers.** Operationally: **run the licence probe before the star filter**, or
the ranking hands you the ungrantable artefact first.

### 26. Supervisors are now a third class of open-source publisher, alongside standards bodies and foundations

`org:cfpb` = **321 repositories, CC0-1.0 throughout**, including a live Scala
platform that **receives regulated filings** (`hmda-platform`, pushed
2026-11-25) and the agency's own **fair-lending proxy method**
(`proxy-methodology`). This KB had enumerated foundations (`org:finos`,
`org:os-climate`) and standards bodies (five national open-finance orgs in pass
11) and had **never enumerated a supervisor** — eleven passes at zero (N83).

The trend this points at: where a regulator publishes its **method** and its
**intake system**, the compliance burden becomes testable against the
regulator's own artefact rather than against a vendor's interpretation. That is
a structurally better position for an integrator than any vendor partnership,
and it is available for free. **Watch for other supervisors doing the same** —
and note the licence trap: **CC0 is more permissive than MIT and is excluded by
every `MIT OR Apache OR BSD` filter**, including the one this KB works to (N82).

### 27. The regional order inverts again, and this time LATAM leads on law

Pass 9 recorded this KB's first LATAM absence that did **not** imply
backwardness. Pass 12 records the opposite: **LATAM is first.** Brazil's CDC
art. 54-C IV (via Lei 14.181/2021) is the only instrument among the four regions
that prohibits **harassment and pressure in collection**, expressly for elderly
and vulnerable consumers — a statutory constraint on **treatment**. The US has a
mechanical **frequency** cap (Reg F). The UK and Australia have **principles**
plus supervisory pressure. The EU authorises the **servicer** and says nothing
about conduct.

**And the supply is exactly inverted: the region that leads on the law has zero
open artefacts on the plane.** No LATAM-origin permissive artefact at any tier,
no Brazilian or Mexican insolvency-register client at any star level.

⚠️ **Counterweight, recorded on purpose:** the enforcement record runs the other
way. No CFPB enforcement action against AI in collections was found; India's RBI
directions appear in **draft** with an unconfirmed 1-July-2026 start; the EU's
evaluation of 2021/2167 is **due 29 December 2026** and not yet written. **A
statute with no enforcement record and a draft direction are both weaker than
they read.**

### 28. Where the buyers are compliance officers, the sellers own the search index

The regulatory legs for NA and EMEA returned, almost entirely, vendors of
collections-compliance software. Standard-mode search would have reported a
confident regulatory consensus on AI in collections **that does not exist**
(N88). This is the **sixth** confirmation of this KB's extended-search rule and
the first where the contaminating source class was uniformly **vendors of the
exact product under research**.

Generalise it: **the thinner a plane's primary-source record, the more
completely vendor content fills the index.** On this plane the ratio was the
worst yet measured in financial services.

### 29. The constraint is a handoff, not a model — and four regulators found it independently

See N87 in `intel/market.md` for the full cross-region table. In one line: NA
constrains contact **frequency** per debt across channels, EMEA and LATAM
constrain **treatment** on vulnerability, APAC has **measured that the
vulnerability flag is lost** when an account moves from hardship back to
collections. All four require **one durable, portable per-debtor record spanning
teams, channels and systems** — and no open artefact provides it.

**The trend worth stating plainly: on this plane the differentiating engineering
is state management, not machine learning.** That is unusual enough in 2026 to
be worth leading with in a pitch.

## Pass 13 (2026-11-30) — the retirement trend line, and the first plane where the legal force of the same instrument differs by region

### 25. The binding constraint is the absence of an oracle that will ever exist — not one that merely doesn't yet

Pass 12 (N90) found that collections has no published oracle: there is no answer
key to "was this treatment of this debtor right". Retirement sharpens that into
something structural rather than contingent.

- A credit scorecard's oracle arrives in **months** (did they default).
- A collections treatment's oracle **does not exist**, but one could in principle
  be constructed by an institution willing to label outcomes.
- **A decumulation decision's oracle arrives after the member is dead.** "Should
  this 67-year-old annuitise, draw 4%, or defer the state pension" is settled by
  an outcome realised **once, per person, decades later, and never published**.

**This is the first plane in this KB where the missing oracle is missing by
construction of the problem, not by reluctance of the data holder.** No amount
of client cooperation produces a fixture. The consequence is unusually clean and
unusually commercial:

> **On this plane, every claimed accuracy number for an *advisory* model is
> unfalsifiable — not merely unverified. The defensible engineering is the
> arithmetic that statute fixes.** Contribution caps, Roth catch-up thresholds,
> RMD factors, benefit formulas and vesting schedules are **computed, not
> inferred**, and a computation can be tested against the statute today.

The strongest artefact on the plane agrees in its own README:
`dma9527/irs-taxpayer-mcp` (MIT, 15★) presents **45 MCP tools** and states it
**"never calls a model"**. An agent interface over a deterministic core is not a
limitation here — it is the correct architecture, and it is pattern **P38**.

### 26. 🔴 The same instrument, binding in one region and advisory in another — and the outcomes diverge as predicted

This KB has repeatedly found supply following law. This pass found the cleanest
natural experiment yet, because **the same policy instrument — a pension
dashboard / tracking service — was adopted in both the UK and the EU within
twelve months of each other, with opposite legal force.**

| | UK | EU |
|---|---|---|
| Instrument | Pensions Dashboards Regulations, as amended 2023 | Commission supplementary-pensions package, **20 Nov 2025** |
| Legal force | **Binding.** Single statutory connection deadline **31 October 2026**, staged "connect by" dates by scheme size | **Non-binding recommendations** to member states on pension tracking systems, dashboards and auto-enrolment |
| Enforcement | TPR guidance; FCA parallel deadline, same date | None — recommendations only |
| Measured outcome | **~85% of pension records available** through dashboards; MaPS reported on course for the deadline | Cross-border occupational pensions remain a **niche: 28 IORPs, €11.3bn** (EIOPA) |
| Consumer product | **MoneyHelper dashboard not expected to open to the public until FY 2027/28** | Not scheduled; BETTER FINANCE publicly doubts the recommendation will produce comprehensive planning tools |

**The trend: binding force produced a near-complete data substrate in about three
years; advisory force produced position papers.** This is the fourth consecutive
pass in which this KB has found that open-source and integration supply appears
only where an obligation names a date — and the first where the *same* instrument
provides the control group.

**🔴 THE COMMERCIALLY IMPORTANT COROLLARY, AND IT IS A WINDOW RATHER THAN A
GAP: THE UK HAS LEGALLY COMPLETED THE PLUMBING AND HAS NO PRODUCT ON IT FOR
ANOTHER FINANCIAL YEAR.** Every scheme above the size threshold is now obliged
to be connected; ~85% of records are reachable; and the consumer-facing dashboard
does not open until FY 2027/28. A mandated, near-complete, standardised data
substrate with no member-facing experience built on it is an unusual thing to
find, and it will not stay unusual for long.

### 27. Counter-trend: the rules engine is the one thing you cannot have

Every prior pass's licence finding has been about **absence** (no licence file —
N79) or about **over-restrictive filtering** (CC0 excluded — N82). This plane
produces the opposite shape: the artefacts exist, are excellent, are actively
maintained, and are **deliberately** licensed so that derivative rule-sets must
stay open.

Measured, and the split is clean rather than scattered: **every** artefact
encoding statutory member-level pension/benefit rules is **AGPL-3.0**
(`policyengine-us` 179★, `-uk` 53★, `-core` 22★, `-canada` 20★,
`openfisca-core` 252★, `npsnav` 32★); **every** adapter around them is **MIT**
(`policyengine-claude` 31★, `policyengine-taxsim` 19★, `microdf` 16★).

**The cause is new to this KB and worth recording as a general predictor.**
N79 explained missing licences by the authors' users being compliance officers
rather than engineers — nobody pressured them to add one. Here the publishers
are **policy-research and transparency organisations whose mission is that
public rules be publicly inspectable**. AGPL is not an oversight; it is the
mission expressed as a licence. **Expect strong copyleft wherever the artefact
encodes public law and the publisher is an advocacy or research body — and
expect permissive licences on the adapters, because adapters serve adoption.**

The one exception proves the rule by its scale: `ScottishTaxBenefitModel.jl`
(MIT, 8★) is the only permissive member-level rules engine found on the entire
plane, and it is an individual academic's Julia project covering one devolved
administration.

### 28. Trend 25 restated as a regional ordering, because the order is not the usual one

For the second consecutive financial pass the regional order **does not run
NA → EMEA → APAC → LATAM**, and it inverts for a different reason each time.
Pass 12 found LATAM leading on *law* (Brazil CDC art. 54-C IV) with zero open
supply. This pass:

- **EMEA leads on *infrastructure*** — the UK has a binding, enforced, ~85%-complete
  dashboard substrate, and Estonia has the world's only open pension-fund backend.
- **LATAM leads on *reform ambition*** — Chile is mid-way through the deepest
  pension restructuring in the region in forty years, with dated obligations
  through 2035 and a generational-fund mandate four months away.
- **NA leads on *publishable method*** — CC0 macro models at 324★/87★/32★ that
  anyone may use for anything.
- **APAC leads on *measured defect*** — ASIC has written down, specifically, what
  trustees are failing to do for vulnerable members.

**No region leads on member-level supply, because no region has it.**

### 29. APAC's measured defect is the same defect as last pass, on a different plane

This is the finding that most deserves to survive into the next pass. Pass 12
(N87c) recorded, from the APAC leg, a consumer-advocate submission stating that
once an account is **referred back to other collections teams there is much less
regard to the vulnerability and extra-care obligations** — an observed handoff
defect, labelled as advocacy rather than regulator finding.

This pass, on a different plane, the **regulator itself** writes down the same
shape. ASIC **REP 818** reports that some superannuation trustees used
**one-size-fits-all retirement communications** and that **none had developed
tailored communications for vulnerable members**.

> **Two consecutive financial passes, two unrelated planes, one region, and the
> same underlying failure: vulnerability status is known somewhere in the
> institution and does not reach the point of member contact.** In collections it
> was lost at a team handoff; in retirement it was never built into the
> communication at all. The second is a regulator's own finding, which is
> stronger evidence than the first.

This convergence is why **P35's carry-forward vulnerability flag generalises off
the collections plane**, and it is recorded as **P39**. The Australian retirement
income covenant has applied since **1 July 2022** and both ASIC and APRA have
signalled they intend to enforce implementation rather than documentation — so
the defect sits against a live obligation, not a proposal.

---

## Pass 14 (2026-12-01) — the catastrophe-modelling trend line, and the first plane where the licence tracks the funder

### 30. 🔴 The permission gradient runs opposite to the scientific-authority gradient

Measured on one plane, four layers deep: the **engine** is BSD-3 (Oasis, 302★
combined), the **vocabulary** is CC0 (OED, 86★), the **science engines** are
copyleft (CLIMADA GPL-3.0 500★, OpenQuake AGPL-3.0 473★), and the **calibrated
global exposure and vulnerability data** is CC-BY-NC-SA-4.0 — commercially
barred. Stars rise as permission falls. A star-ranked scan returns, in order, a
GPL engine, an AGPL engine and an NC dataset: **the first three artefacts anyone
would reach for are all unusable in a client deliverable, and the fourth is
fine.** This is the inverse of the usual open-source worry. The code is not the
problem; the **right to use the calibration data commercially** is the binding
constraint.

### 31. The mechanism is the funder, and it predicts the licence

Oasis is an insurer-funded industry consortium whose purpose is commercial
adoption → BSD-3. CLIMADA is ETH Zurich, OpenQuake is the GEM Foundation,
GlobalBuildingAtlas is TUM → licences that reserve commercial rights. **The
licence follows the funder, not the artefact type.** This is a falsifiable
heuristic and it is cheap to apply before any licence probe: find out who paid.
Prediction for future passes on any science-adjacent financial plane —
insurer-, bank- or exchange-funded artefacts will be permissive; research-council
and foundation artefacts will be copyleft or NonCommercial.

### 32. The gap is narrower than "data" — it is the damage function

The pre-registered falsifier was *a permissively licensed, globally calibrated
hazard **and** vulnerability dataset usable commercially*. Tested, and it came
back **partially met**: commercial exposure data genuinely exists (Microsoft
Building Footprints ODbL; **OpenBuildingMap**, which merges Google + Microsoft +
OSM and adds occupancy, height and floor area, ODbL v1.0; Google Open Buildings
2.5D Temporal, dual-licensed). **Not one of them ships damage functions.** So
the open gap is not exposure and not hazard — both are substantially solved —
it is specifically the **vulnerability layer that converts hazard intensity into
a loss ratio**. A gap stated that precisely is a buildable scope.

### 33. 🔴 The regional order inverts *again*, and this pass it inverts within one region

Pass 12 found LATAM leading on law while holding zero artefacts. Here the
inversion lands inside **North America**: the US state with the deepest
commercial cat-model market has legislated a **publicly owned open wildfire
model** (California SB 429, 2025), funded from an October 2026 grant and at RFP
stage now, while the three models actually certified for rate filings are all
proprietary (Verisk, Karen Clark & Co, Moody's). **The most commercially mature
market is the one building the public alternative** — because maturity produced
an availability crisis, and the crisis produced a public-interest model. EMEA
regulates the *capital charge* (EIOPA recalibrated the Solvency II nat-cat
standard formula and consulted on adaptation measures in 2026) and holds the
strongest open science but licenses it copyleft. APAC and LATAM lead on
**parametric instruments** precisely because their protection gaps are widest
(Philippines ~98%, LATAM ~81%). Four regions, four different layers of the same
stack.

### 34. Where the artefact must be filed with a regulator, the primary-source record is thick

Pass 12 (N88) measured a plane where vendors owned the search index because the
buyers were compliance officers and the primary-source record was thin. This
pass is the clean counter-case: the North America leg returned a **regulation
with a section number** (10 CCR §2644.4.5), **three named certified models with
approval dates**, and a **statute creating a public model**. The mechanism is
that cat models enter **rate filings, which are public regulatory acts**.
Generalising both observations into one usable predictor: **the primary-source
record is thick exactly where the artefact must be filed with a regulator, and
thin where it only informs an internal operational decision.** Use it to decide
how much search budget a plane deserves before spending it.

### 35. Counter-trend: the platform tier exists here, and the contrast is the point

Two passes, same method, opposite conclusions. Pass 12: *no open-source
loan-servicing or collections platform exists*. Pass 14: a deployable,
permissively licensed vertical platform exists with an API, a Kubernetes
deployment, a UI, a published schema and 300+ models built against it. The
difference is not maturity of AI — it is that **cat modelling had a
standard-setting consortium with insurer money and collections did not**. When
assessing a new plane, the question that predicts platform supply is not "how
much AI is here" but **"did this plane ever have a funded standards body?"**


## Pass 15 (2026-12-01) — the trade-documents trend line, and the first plane where the *specification* is the unfree layer

### 36. 🔴 Publishing a format is necessary but not sufficient — the format must itself be licensed for reuse

A sister KB's pass-19 lesson was *"the published format is the moat, and only a
format invites open source"*: regulators that publish a **file format** grow a
volunteer implementation ecosystem, while regulators that publish a *registry*
or a *certificate gate* produce nothing open, regardless of how severe the rule
is. This plane is the clean test of that claim, because here **three different
bodies all publish a format for the same artefact** — and only one of them has
an implementation ecosystem.

| Body | What it publishes | Licence of the specification | Open implementations located |
|---|---|---|---|
| **DCSA** | eBL data standard + open APIs (Issuance, Surrender, PINT) + conformance tools | Free and open; its own code is byte-verified Apache-2.0 | Yes — `dcsaorg/*`, plus five platforms implementing interoperability v2 in June 2026 |
| **FIATA** | eFBL data standard (UN/CEFACT MMT-based) | **No licence file, no README grant** — verified, see `repos/foundations.md` | None located, despite 22★ on the standard's own repo |
| **ISO** | ISO 5909:2026, *Business processes and data interchange of electronic bill of lading based on DLT* (published January 2026) | **CHF 204 paywall** | One, unlicensed: `SymboleoAC-ISO5909` |

So the refinement is sharp and it is a correction, not a restatement:
**publishing the format is the entry condition, and licensing the format is
what actually buys the ecosystem.** FIATA published a format and got zero
implementations. ISO published a format behind a paywall and got one
unlicensed academic formalisation. DCSA published a format under an open
licence with conformance tooling and got the whole ecosystem. A body can
publish a complete, well-designed schema and still produce an empty commons
if the schema is not redistributable.

### 37. The maintenance gradient runs opposite to the mandate gradient

Every prior supply story in this KB has had obligation and open-source supply
moving in the same direction. Here they diverge:

- **The obligation is tightening.** DCSA member CEOs committed to 50% of bills
  of lading issued digitally within five years and **100% by 2030**
  (commitment dated February 2023). France fully transposed MLETR by Decree
  No. 2025-811. The Netherlands' eBL Act entered into force 1 July 2026.
  China's revised Maritime Code, in force 1 May 2026, addresses electronic
  transport records in Articles 82–86.
- **The reference code is being switched off.** Five of the seven
  standards-adjacent repos on this plane are **archived**, including the
  TradeTrust title-transfer contracts and both DCSA eBL Java repos. The two
  live ones are a website and a list of codes.

The mandate is being satisfied by proprietary platforms. This inverts the
pass-14 finding (where permissiveness tracked the funder) and the pass-12/13
findings (where a permissive substrate sat under an unlicensed domain layer):
here the substrate is permissive, well-designed, **and unmaintained**, which is
a third failure mode and the most expensive one to discover late.

### 38. The agent tier is young, permissive and dense — and it clusters on the one task with a priced rulebook

Eight repos implement UCP 600 / LC document checking; six are permissive and
all six were pushed within eight weeks of this pass (two on the day). This is
the youngest permissive agent cluster this KB has tabled. The clustering is not
random: documentary examination is the highest-volume, highest-labour,
most rule-dense task in trade finance, and the rules are **enumerable**.
`trafttt1-crypto/danzhitong` makes the point by encoding UCP 600 + ISBP as 60
executable rules rather than prompt text — which is also the only form in which
a bank's reviewer can be shown *which clause fired*.

### 39. The regional order on this plane is EMEA first, and NA is last for a reason that looks like progress

EMEA has the law (UK ETDA 2023 in force 20 September 2023; France Decree
2025-811; Netherlands 1 July 2026), APAC has the largest single reform
(China's Maritime Code, 1 May 2026) plus a draft Indian bill that follows
MLETR closely, and **North America has neither**. The US has no MLETR
adoption, and the reform that generated the digital-trade headlines —
UCC Article 12, effective in New York 3 June 2026 — **expressly excludes
electronic bills of lading**, which remain under Article 7.

That exclusion is the trap. A 2026 trade-press headline reads *"The US opens
its doors to digital trade finance with Article 12"*, and for this plane it is
wrong: Article 12 governs controllable electronic records, a different asset
class. An engagement scoped off that headline would build against a statute
that does not cover the document.

### 40. LATAM's defect is structural rather than legal, and it is the first region in this KB where the gap is *connectivity between neighbours*

No LATAM jurisdiction was confirmed as an MLETR adopter this pass (Paraguay is
named in one ADB brief without enough text to tell enactment from intent;
Brazil, Chile, Peru and Mexico returned nothing). But the reported constraint
is not the statute: it is that LATAM markets are **walled off from each
other** — patchwork regulation, no interoperable infrastructure, financial
exchange lagging between neighbouring countries — while Mexico and Brazil
together take 62% of FDI inflows. Global banks are reported as retreating from
secondary trade corridors across Africa, Latin America and South Asia under
compliance overheads and Basel IV capital treatment.

The asymmetry matters commercially: elsewhere on this plane the opportunity is
*conformance with a new duty*; in LATAM it is **standardising a trade product
across the region before the law arrives**, which is a greenfield-integration
sale rather than a compliance sale.

### 41. Counter-trend: the global trade finance gap stopped growing

ADB's January 2026 survey — the only global benchmark of unmet demand, based on
data collected 2023–2025 from more than 110 trade finance providers — puts the
gap at **US$2.5 trillion in 2025, unchanged from 2023**, and at about 10% of
global trade, down from 10.6%. For the first time the SME rejection rate (41%)
has fallen to nearly the level of large and mid-cap corporates (40%); earlier
surveys reported SME rejection as high as 56%. ADB itself cautions the
flattening may be **cyclical** — falling commodity and energy prices since 2023
would reduce working-capital requirements, especially for SMEs — rather than
evidence of improved access. Recorded here because the gap figure is the
number most often used to justify a digitisation business case, and its
direction has changed.

## Pass 16 (2026-12-02) — the surveillance trend line, and the first plane where the *supervisor* is the one adopting AI

Every prior pass in this KB measured AI adoption on the regulated firm's side
and treated the authority as the party that writes rules and lags. **This
plane inverts that**, and it is the first time the inversion is documented
with numbers from two regions.

### The inversion, with figures

- **Brazil — BSM (B3's market supervisor).** 41 alert and ranking processes,
  60 algorithms, 63 standardised queries; **11 of them use machine learning
  and AI**. One ML model **cut false positives by 50%**. One AI tool reduced an
  investor-behaviour analysis **from four hours to one**. Continuous monitoring
  runs as **MC²D**, fed by standardised participant submissions.
- **India — SEBI.** Secondary reporting describes AI across surveillance and
  investigation, including action against a JPMorgan unit **six days** after
  its systems flagged activity in a newly launched closing-auction mechanism.
  In the Jane Street matter SEBI applied the **existing PFUTP** framework
  rather than legislating a separate algorithmic-manipulation offence. A SEBI
  executive director said in September 2026 that AI should **assist**
  regulators rather than lead supervision.
- **Against the global baseline.** The Cambridge CCAF 2026 report (April 2026,
  628 institutions, vendors and authorities across 151 jurisdictions) finds
  only **20% of regulators** at advanced AI adoption versus **40% of industry**
  — so BSM and SEBI are the exception that this plane happens to select for.

**Why this plane selects for it.** A market supervisor sits on the complete,
centralised order book of its venue. The regulated firm sees only its own
flow. Cross-market manipulation is only visible from the centre, so the centre
is where detection pays — and it is also the one place where the data is not
somebody else's property.

### The regulatory trend line, by region (all secondary — see grade note)

| Region | Direction in 2026 | The dated item |
|---|---|---|
| North America | **Re-plumbing, not tightening** | SEC proposed **20 Nov 2026** to rescind Rule 613 + the CAT NMS Plan and adopt **Rule 17a-26**, making CAT a direct Commission obligation. Federal Register **24 Nov 2026** |
| EMEA | **Steady growth in a stable duty** | ESMA's fourth annual STOR report, **14 Oct 2026**: **7,179** STORs and related notifications in 2025 vs **6,763** in 2024, ≈**+6%** |
| APAC | **Supervisor-side AI plus algo rules landing** | SEBI 2026 surveillance master circular (order spoofing, algo IDs, quarterly member reporting); retail algo framework fully in force **1 Apr 2026**; MAS AI-assisted red teaming on critical internet-facing systems from **1 Jul 2026** |
| LATAM | **Supervisor-side AI, quantified** | BSM's 41/60/63 figures with 11 ML/AI processes; CVM modernisation including AI in supervision and a tokenisation working group |

### Three trends worth holding across passes

1. **The volume trend is mild, the cost trend is not.** +6% STORs year on year
   is not an explosion. The pressure on compliance desks comes from false
   positives, which is why BSM's **50% false-positive reduction** is the single
   most quotable number on this plane: it is a *cost* result, not a *detection*
   result, and cost results are what fund an engagement.
2. **US obligations are being moved, not relaxed — and one safeguard loosens.**
   Secondary reporting on the proposal: substantially the same data, but
   clock-synchronisation log retention drops from **five years to three**, and
   where the CAT NMS Plan set a **5% maximum error rate**, proposed Rule
   17a-26 contains **no error-rate threshold**. The proposal is **not final**;
   Rule 613 and FINRA's 6800 series still govern. Any 2027 roadmap must be
   written to work under either regime.
3. **"Agentic" has not arrived on this plane and should not be sold as if it
   had.** The global trend lines (CCAF: 81% adopting AI at some level, four of
   the top five use cases in the back office; Deloitte: ~21% at moderate
   agentic adoption) describe pilots elsewhere. On surveillance the open-source
   agent tier is **one repository with a demo mode**. The honest 2026 offer is
   reconstruction, measurement and evidence assembly — not autonomous
   detection.

> **Source grade for this section.** Every regulatory date, figure and
> statement above is **secondary**: all eight primary sources attempted
> returned HTTP 000 from this environment (ESMA PDF, federalregister.gov,
> govinfo.gov, sec.gov, catnmsplan.com, bsmsupervisao.com.br,
> eur-lex.europa.eu, sebi.gov.in). Verify against the primary text before any
> figure here reaches client material.

## Pass 17 (2026-12-02) — the AEOI trend line, and the first plane where the *reporting duty itself* is the new product

Sixteen passes of this KB have tracked AI arriving at a financial function.
This plane is different: **the function is new.** CARF data collection and DAC8
both began **1 January 2026**, so the duty is eleven months old, and the
tooling gap is therefore measurable rather than inferred.

### T87 — the industry-wide trend line, from the mandated generic searches

The 2026 generic picture, with the most rigorous source separated from the
vendor forecasting:

- **Cambridge CCAF's *2026 Global AI in Financial Services Report*** (April
  2026; **628 institutions, AI vendors and regulators across 151
  jurisdictions**) is the survey of record: **81%** of financial-services firms
  adopting AI at some level, **40%** of industry respondents at advanced
  adoption versus roughly **half that among regulators**, and fintechs ahead of
  incumbents **47% to 30%** on advanced adoption (**57% to 45%** on agentic).
- **Deployment is internal.** Four of the top five financial-services AI use
  cases are **back-office** functions, and the report states AI remains
  concentrated in internal operations rather than business-model change. This is
  the fourth consecutive pass in which this KB's own supply measurements agree
  with that: the open tooling clusters on **filing, validating and
  reconciling**, not on advising.
- **Value measurement is the stated blocker**, not capability: **55%** of
  industry and **63%** of regulator respondents find AI value hard to measure.
- **Assurance lags adoption.** Only **54%** of APAC firms report a fully
  established AI assurance programme, and **48% of 130 surveyed regulators**
  were still exploring AI or not engaged at all.
- **Data privacy is the top perceived risk** (73%).

**The trend that matters for this KB:** the constraint has moved from "can a
model do this" to "**can the firm evidence that it did**". Every artifact this
pass favours — a verification gate, a Schematron rule set, a provenance
statement — is an evidencing artifact. That is where fundable work is.

### T88 — four legal objects on one fact, and the fact is *foreign tax residence*

This is the plane's structural finding: **four regimes govern the same datum**
— where an account holder is resident for tax — and they are **not four
drafts of one rule**. Measured differences that change the product:

| Regime | What it is | Direction | Reciprocity |
|---|---|---|---|
| **US FATCA** (IRC ch. 4, 2010) | Unilateral US statute, enforced by **30% withholding**, operated through bilateral IGAs and the **IDES** gateway | Inbound to the US | **Asymmetric** — the US receives far more than it sends |
| **OECD CRS** | Multilateral standard under a competent-authority agreement (**MCAA**) | Multi-directional | **Reciprocal by design** |
| **EU DAC** (DAC2 accounts, DAC7 platforms, **DAC8** crypto) | A **directive** — binds member states to legislate, not institutions directly | Intra-EU + inbound | Reciprocal, mediated by national law |
| **OECD CARF** | Crypto-asset-specific standard; collection from **1 Jan 2026**, first exchanges **2027** | Multi-directional | Reciprocal |

**The US is not in CRS.** It runs FATCA instead, and its CARF commitment is for
first exchanges **by 2029** — the latest group — and is **a political
commitment, not legislation**. Its domestic instrument is **Form 1099-DA**
under IRC §6045 as amended by the Infrastructure Investment and Jobs Act:
required for transactions on or after **1 January 2025**, with **basis**
reporting for assets acquired and held at that broker from **1 January 2026**.

So a product serving a US broker and a product serving an EU CASP are **not the
same product with a locale switch**: one files a *domestic information return*
to the IRS, the other files a *reportable-user XML* for onward exchange. This
reproduces, in a fourth plane, the pattern this KB keeps finding — *neighbouring
jurisdictions regulate different objects, not the same object differently.*

### T89 — the supply/duty lag, measured

| Regime | In force since | Open filer tooling located |
|---|---|---|
| FATCA | 2014 reporting | **4 projects + an official IRS tool in two languages** |
| CRS | 2017 reporting | Covered by `FatcaValidator` (v2.0 **and v3.0** schemas) |
| DAC7 | 2023 reporting | **1** (`backmarket-oss/dac7`, France-specific) |
| CbCR | 2016 | **0 standalone** (one generator inside an EUPL-1.2 app) |
| **CARF / DAC8** | **1 January 2026** | **0** |

**Open-source supply on this plane trails the obligation by roughly a decade.**
FATCA is twelve years old and has a government-published tool; CARF is eleven
months old and has nothing. Both searched directly and repeatedly.

The read for AI Studios: **the gap is at its widest exactly where the duty is
newest and the deadline is nearest.** CARF/DAC8 first reports fall due between
**January and 30 September 2027** in the EU and by **31 May 2027** in the UK.
There is no open starting point, the commercial vendors have one, and clients
are buying in the next two quarters.

### T90 — a schema migration is landing on top of the new regime, in the same window

**CRS XML Schema v3.0** (with User Guide v4.0, released by the OECD in **October
2024**) replaces v2.0, and it lands in the *same* window as CARF's first cycle.
Cayman's DITC guidance shows the overlap concretely: a **31 July 2026** deadline
still on **v2.0**, and a **30 June 2027** deadline on **v3.0** for the 2026 year.

**A filer must therefore run two schema versions concurrently and know which
jurisdiction expects which.** That is a *versioned-validation* problem, and it
is the single most reusable thing on this plane: `rante-corporation/FatcaValidator`
is notable precisely because it bundles **FATCA v2.0.1, CRS v2.0 and CRS v3.0**
together and runs offline.

**Marked as disputed, because the sources disagree and the difference is
operational:** whether 2026 is the *first* v3.0 reporting year. One vendor
source states the UK, Luxembourg and Ireland have confirmed 2026 as the first
v3.0 year; another states most jurisdictions adopt the new format for exchanges
**beginning 1 January 2027**. These are **not reconcilable**, both are
compliance-vendor publications, and the answer is per-jurisdiction. **Confirm
against the national tax authority before citing a first-year date in any
deliverable.** Likewise the EU DAC8 first-filing deadline: the European
Commission's own page says within **9 months** of the first fiscal year (so
1 January–30 September 2027), while a commercial guide says **31 January 2027**
— the Commission is the authoritative source and the earlier date is likely a
national rule, not the directive.

### T91–T98

Recorded in `agents/top.md` (T91 the Apache-labelled file with a second CC BY
4.0 grant; T92 the roundup that said AGPL where the bytes said BUSL-1.1) and
`repos/foundations.md` (T93 four government repos, one declared licence, one
divergent byte; T94 the IRS's CC0 against the EPA's silence; T95 the grant
partitioned by directory with a national open-data licence inside; T96 the
appendix-stripped and appendix-filled Apache variants; T97 the EUPL-1.2 CbCR
generator; T98 "CRUX License" as retitled BSD-3-Clause whose own file points
outward for dependency terms).

### What this plane is *not* evidence for

It is **not** evidence that AEOI is an unserved market. It is evidence that it
is unserved **by open source**. Commercial AEOI reporting is a mature vendor
category, and at least one UK vendor's material surfaced in the same searches.
The opportunity is therefore **integration and assurance around a bought
engine, or a client-owned build on validated substrate** — not "there is no
competition here". Stated explicitly because an empty GitHub result on a
regulated duty is the most over-read signal this KB handles.

## Pass 18 (2026-12-02) — the depositor-file trend line, and the first plane where the *computation* moves from the bank to the regulator

The plane: **deposit insurance payout and bank resolution** — the file a
failing bank must hand its deposit insurer so depositors can be paid. Census
before opening it returned zero hits on all eleven probe terms (`SCV`,
`Part 370`, `CDIC`, `DGSD`, `DICJ`, `DICGC`, `IPAB`, `FGC`, `bail-in`,
`resolution authority`, `single customer view`).

**T99 — The architectural inversion, and it is live right now.** Under FDIC
**12 CFR Part 370**, the *bank* computes the answer: a covered institution's IT
system must calculate insured and uninsured amounts by ownership right and
capacity, and emit four linked pipe-delimited ASCII tables with a unique
identifier present in all four. Under the FDIC's **proposed rule published in
the Federal Register on 4 November 2026** (doc 2026-22495), the **FDIC
calculates coverage on its own systems**, and the bank's duty collapses to
supplying **26 required data fields** plus the ability to place and release
**provisional holds** on accounts while the determination runs. **The
computation moves out of the regulated firm and into the regulator.** That
changes what is worth building: not a determination engine, but a
field-completeness system and a hold capability. Comments close **4 January
2027**; if finalised as proposed, larger covered institutions get **6 months**
for the data fields and **18 months** for provisional holds. The new tier
"**larger covered institution**" is defined as **≥ $2 billion in deposits and
≥ 2 million deposit accounts**. Of the 26 fields, **21 are already required** in
Part 370 output files; the other five come from existing § 360.9 and the 2008
rule — so the delta is smaller than the rewrite looks, and that is the useful
part to tell a client.

**T100 — The duty is suspended while the rule is rewritten, and almost nobody
has priced this in.** The FDIC Board **waived Part 370 annual certification and
reporting requirements through 31 December 2027**. So for roughly the next
thirteen months, the *attestation* duty is lifted while the *recordkeeping*
duty continues and its successor is being drafted. That is a rare and precisely
dated window: remediation work that would normally be driven by a looming
certification can be done deliberately, and a client told "we must certify in
Q2" is working from stale information. **Verify against the FDIC board
materials before it enters a deliverable** — this came from secondary legal
reporting, not from the waiver instrument itself.

**T101 — Eight jurisdictions, and the thing that differs is _when the file must
exist_.** This is a new axis for this KB. Earlier planes differed by *what* the
legal object was; here the object is nearly identical everywhere — a list of
depositors and balances — and the divergence is the **clock**, measured from
different events:

| Regime | The clock | Who computes |
|---|---|---|
| **US** — 12 CFR Part 370 | Continuously computable on demand; annual certification (waived to 2027-12-31) | The bank (today); the FDIC under the 2026-11-04 proposal |
| **Canada** — CDIC Data and System Requirements By-law | Pre-positioned, plus an **annual de-identified full production extract**, compressed and encrypted over SFTP, tested by CDIC | The bank |
| **UK** — PRA Depositor Protection 12.1/12.2 | **24 hours** from a deposit becoming unavailable or from a PRA/FSCS request, clock starting at the **end of the business day** of the request | The bank |
| **Australia** — APRA APS 910 | **48 hours** to generate the SCV, with regular testing, external audits and **CEO attestation** | The bank |
| **Japan** — Deposit Insurance Act | A **standing database**, maintained routinely, submitted in the DICJ's **prescribed format**; DICJ checks submissions against its designated format and runs training | The bank, checked by DICJ |
| **India** — DICGC Act s.18A r/w s.16 | **45 days** for the bank to file the depositor list after All-Inclusive Directions, inside a statutory **90-day** total (DICGC verifies in 30, pays in 15) | The bank, after the trigger |
| **EU** — DGSD as amended by Dir. (EU) 2026/804 | Applies from **2028**; the aggregation *rule itself* changes, and the EBA standard defining it is not yet written | The DGS |
| **Brazil** — FGC | **After failure**, from the liquidator's consolidated creditor list grouped by taxpayer ID, ~**30 business days** | The liquidator |

**In five regimes the file is pre-positioned; in three it does not exist until
the bank is already dead.** That single distinction organises the whole plane,
and it has a measured consequence — see T102.

**T102 — The number that settles the argument.** The **IADI 2026 Global Trends
Report**: deposit insurers with access to depositor records **before** failure
begin reimbursement within seven days in **72%** of cases, versus **64%** for
those who get access only after the resolution process starts. An eight-point
spread is modest — which is itself worth saying honestly rather than
overselling — but it runs in the predicted direction and it is the only
quantification of pre-positioning this plane has. Against it: **IADI Core
Principle 15 retains the seven-working-day standard** as an essential
criterion. The Core Principles were revised **September 2025** (review launched
2024, which is why some sources date the revision to 2024). A **three-day
aspirational best practice** is reported as added; **not verified against the
IADI text and not asserted here.**

**T103 — The EU is changing the aggregation rule, and the standard that defines
it is a year away.** **Directive (EU) 2026/804** amends the DGSD: in force
**10 May 2026**, applying/transposed by **11 May 2028**. It extends protection
to deposits of specified public authorities, and adds **Article 8b on "client
funds deposits"** under which the DGS **does not aggregate a client's own
deposits held at the same credit institution** — an explicit carve-out from the
single-customer-view aggregation principle. The operational condition is that
each client be **identified or identifiable**, which means omnibus safeguarding
accounts holding only aggregate records may fail the test. And the **EBA
implementing technical standard under Article 16a(7) is due to the Commission
only by 11 May 2027.** So the rule binds in 2028 and the spec arrives in 2027:
**2026–2027 is a design window, not an implementation window**, and anyone
selling an EU DGSD build today is selling against an unwritten standard. Source
dates differ slightly (one gives OJ publication 20 April 2026, the Commission's
own page gives entry into force 10 May 2026) — **read the Official Journal text
before citing either.**

**T104 — The UK raised the limit, and the disclosure deadline has already
passed.** PRA policy statement **PS24/25**, 18 November 2025: the FSCS deposit
protection limit rose **£85,000 → £120,000** for firm failures occurring on or
after **1 December 2025**, with the temporary high balance limit **£1m →
£1.4m**. The PRA's March 2025 consultation (CP4/25) had proposed £110,000, so
the final figure came in *above* consultation — unusual, and worth noting to
anyone modelling future limits. Firms were required to update disclosure
materials and deposit compensation information by **31 May 2026**, a date now
six months past: any UK client whose branch and digital disclosures still say
£85,000 is in breach today, and that is a trivially checkable finding to open a
conversation with.

**T105 — Two neighbours, two objects — the NA pattern this KB first recorded on
the legal plane, reproduced.** The US certifies **the computation** (Part 370:
the bank's system must calculate coverage by ownership capacity, and emit the
result). Canada's **CDIC Data and System Requirements By-law** prescribes
**the data**, not the answer: identify, capture, organise and produce deposit
liability data, in defined tables (0130 Deposit Account Data, 0237 Trust
Account Type), tested annually against a **de-identified full production
extract**. A US-built product does not satisfy Canada and vice versa. Note one
asymmetry with consequences: a CDIC Q&A states there are **no retention
requirements** in the DSR By-law. And the FDIC's 2026 proposal moves the US
*towards* the Canadian model — regulator computes, bank supplies data.

**T106 — LATAM: the file is built after the funeral, and one deadline has
already closed.** **Brazil's FGC** is a **private-law entity funded by banks**,
not a state agency — a structural difference from the FDIC, CDIC, FSCS and IPAB
that changes who you are actually selling to. Coverage **R$250,000 per CPF/CNPJ
per institution**; BIS FSI classes it "paybox plus". Payout cannot begin until
the Central Bank's liquidator delivers a consolidated creditor list grouped by
taxpayer ID, typically **~30 business days** (Banco Master liquidation, 2025).
The IMF's Brazil FSAP found the FGC **"cannot prepare for payout because it
does not receive adequate deposit information in a timely manner"** — that is a
2018 finding and **it was not re-verified as current**, but it names the gap
precisely. **Mexico's IPAB** pays up to **400,000 UDIS** per person per
institution (~MXN 3.57m at 2026 values) within **90 natural days**, and
critically **without requiring any application from the depositor — payment is
made on the basis of the information in the bank's own systems.** That is the
strongest dependency on bank-side data quality of any regime measured, with the
least prescription about its shape. Live case: **CIBanco** — licence revoked,
IPAB liquidator from **10 October 2025**, and the one-year window to file a
Solicitud de Pago **closed 10 October 2026**, now past. **Disputed and marked
as such:** sources disagree whether IPAB's 90 days run from intervention, from
liquidation, or from licence revocation — CONDUSEF says intervention, IPAB's own
text says entry into liquidation.

**T107 — APAC: three regimes, three clocks, and a counterexample that should be
quoted to clients.** Australia is the fastest formal deadline on the plane
(**48 hours**, APS 910) and the only one requiring **CEO attestation** —
personal accountability, which changes who signs off a Globant engagement.
Japan's duty is the most continuous: a standing database the DICJ inspects
against its own designated format, with DICJ-run training — the regulator is
effectively a participant in the bank's data quality, not just a consumer.
India's is the only one where the bank's deadline is a **statutory sub-clock**
(45 days) inside the regulator's total (90 days). And the counterexample
matters more than the statute: **PMC Bank depositors are reported to have
waited around 2.5 years** for the initial ₹5 lakh. Reported in secondary
sources and **not verified against a primary record** — but it is the honest
answer to "what does the 90-day rule actually deliver", and a deadline in a
statute is not a deadline in practice. **Measured gaps in APAC:** no usable
instrument located for **South Korea, Singapore, Hong Kong, China or
Indonesia** on depositor-file prescription. In this plane, APAC is Australia,
Japan and India, and saying so is information.

**T108 — Where the AI actually goes, and it is not the payout.** IADI's own
digitalisation paper says automation can streamline assessment of depositor
eligibility and speed payout preparation, while flagging that failure itself
makes accurate, timely depositor information harder to obtain. Both halves
point the same way: **the product is not an agent that pays depositors — it is
an agent that keeps the data payable.** Every one of the eight regimes obliges
a bank to keep depositor data fit to produce; three require periodic testing or
attestation that it is. A monitoring agent running the jurisdiction's own
validation rules continuously against production — and opening a ticket when a
field that *would* be required goes null — is the buildable, recurring-revenue
product on a plane whose headline event happens once. Note also where the
vendors land: Macro Global sells **SCV Alliance**, an audit-evidence product
(run logs, file hashes, sign-offs), **separately from** its file generator.
The market has already priced the insight that proving how the file was made is
worth more than making it.

**T109 — The cross-plane cross-reference, and it closes a gap this KB measured
itself.** IADI and the IFSB jointly published **Core Principles for Effective
Islamic Deposit Insurance Systems (July 2021)**. This KB measured
**takaful / Islamic insurance as empty** (355 GitHub results, best relevant
4★) and classed it a monopoly-jurisdiction format. The deposit-insurance side
of Islamic finance therefore **has a published international standard while the
insurance side has no open code at all** — the same split this KB has now found
on five planes: the specification is free, the implementation is not. Sharia
compliance remains a declared virgin plane on this KB (`sharia` 0, `AAOIFI` 0,
`sukuk` 0) and is a candidate for a future pass.

## Pass 19 (2026-12-02) — the dormant-money trend line, and the first plane where the same fact has nine different legal fates

**T110 — The litigated failure is the notice, not the taking. This is the
product thesis, and it is load-bearing.** *Knellinger v. Young* is the live US
constitutional challenge to state unclaimed property, and its procedural history
is the most useful thing on this plane. The **Tenth Circuit (No. 23-1018, 11
April 2025)** revived the plaintiffs' takings claims, holding that they had
plausibly alleged Colorado took their property for public use without just
compensation, and — the part that matters operationally — that **owners need not
file an administrative claim with the state before suing** under the Takings
Clause. On remand, the **District of Colorado (February 2026, Judge Sweeney)**
then dismissed most of it on immunity grounds: the **Takings claim fell to the
Eleventh Amendment**, because a request for money damages was the "functional
equivalent of impermissible retrospective relief". What **survived** was the
allegation that officials **did not follow the notification process required by
state law before taking the property**. A footnote acknowledged, without
deciding, whether a state can defeat a takings claim by characterising itself as
merely holding property "in trust".

Read that sequence as an engineer and it says something precise: **the courts
have made the constitutional question hard and the procedural question easy.**
The surviving theory is about notice — whether the letter was sent, to which
address, when, and with what proof. Notice is software. A holder's
due-diligence mailing and an administrator's pre-escheat notice are both
ordinary, auditable, provable artefacts, and the one thing no incumbent product
sells is **evidence that the owner search and the statutory notice were done
properly.** That is the deliverable on this plane, in every jurisdiction, and it
is derived from the litigation rather than assumed from the technology.

**T111 — Nine instruments, and they are not nine wordings of one rule. They are
different legal fates for the same money.** This is the richest regional spread
this KB has recorded on any plane, and the differences are structural, not
drafting. The full per-region detail is in `intel/market.md`; the taxonomy:

| Fate of the money | Jurisdiction | Mechanism |
|---|---|---|
| **State custody, perpetual claim, state spends the float** | **US** | Escheat to the state treasury. RUUPA (ULC, 2016) is the uniform text; adoption is partial and non-uniform. All 50 states have used the NAUPA electronic format since 2004 |
| **Central-bank custody, term set by size** | **Canada** | 10 years → Bank of Canada. Held **30 years if under C$1,000, 100 years if C$1,000 or more**, then to the Receiver General |
| **Repurposed for public benefit, reclaim guaranteed by a fund** | **UK** | Dormant Assets Act 2022; Reclaim Fund Ltd carries the reclaim liability. Participation is **voluntary** |
| **Repurposed for public-interest activity via a designated body** | **Japan** | Act on Utilization of Funds from Dormant Deposits (enacted 2016, in force 2018); JANPIA designated January 2019; 10 years; three-layer distribution |
| **Publication, then forfeiture to the state** | **Switzerland** | 10 years dormant, then **a further 50 years**, then publication on `dormantaccounts.ch`; forfeited to the Confederation if unclaimed one year after publication |
| **Irrevocable donation, bounded by amount** | **Mexico** | Art. 61 LIC: 3 years → *cuenta global*; +3 years → *beneficencia pública*, **but only balances at or under 300 days of minimum wage** |
| **Loan to a state education fund, claim preserved** | **Colombia** | Ley 1777/2016: balances above **322 UVR** transferred to **ICETEX** *a título de mutuo*; upheld in C-347/2017 |
| **Central-bank fund, claim routed back through the bank** | **India** | DEA Fund; **UDGAM is a search portal and explicitly not a claim-settlement portal** — the claim goes to the bank, which the RBI then reimburses |
| **Discovery only, no transfer of title at all** | **Brazil** | SVR: the money **never leaves the institution**; the central bank operates the index and the redemption request |
| **Regulator custody above a threshold** | **Australia** | 7 years → ASIC; **under A$500 claim at the bank, A$500 or more sits with ASIC** |

**T112 — Three jurisdictions independently decided the rule should depend on the
size of the balance, and two of them point in opposite directions.** Canada
holds small balances for **30** years and large ones for **100**: the larger the
sum, the longer the state preserves the claim. Australia keeps anything **at or
above A$500** at ASIC and pushes smaller claims back to the bank. Switzerland
publishes only assets **over CHF 500** and transfers smaller ones **without
publication at all**. Mexico inverts it outright: it donates balances **at or
under 300 days of minimum wage** (≈MXN 315.04/day in 2026) to public charity and
**keeps the larger ones in the global account indefinitely** — so Mexico escheats
the *small* money and never escheats the *large*. Colombia sets its threshold
the other way again, transferring only balances **above 322 UVR**.

Five thresholds, no agreement on direction. For a product this is the single
most important design consequence on the plane: **a balance band is not a
presentation detail, it selects the legal regime**, and a system that treats
amount as metadata rather than as a routing key will be wrong in four of these
five countries.

**T113 — Supply exists and permission does not, and the manifest proves it was
deliberate.** Six repositories address this plane; **all six have no licence
file anywhere in their trees**, and the two carrying a `package.json` declare
`"private": true` with **no `license` field**. Pass 17 and pass 18 established
*read the manifest before declaring a gap*, because the grant is sometimes only
there. Followed here, the rule returns the inverse: the manifest is present, was
read, and **affirmatively withholds**. Unlicensed is not a licence, and
`"private": true` is npm's publish-blocker.

This is a new tier in this KB's licence-evidence ladder, and it is worth naming
because the previous tiers were all about *finding* a grant that existed in an
unexpected place. This one is about a grant that was **declined in a
conventional place**. Full detail in `agents/top.md`.

**T114 — The counter-trend, and it has a date: NAUPA III.** All 50 states have
used the NAUPA standard electronic file format since 2004 and **NAUPA II is the
version in production**. A successor, **NAUPA III, is reported as expected
"in the coming year" and will co-exist with NAUPA II during the transition.**

A prescribed file format changing version, with a stated co-existence window, is
exactly the shape this KB already has a pattern for — Pattern 48, the CAT
dual-regime reconciliation harness, built for a transition that had not happened
yet. It is the most durable opportunity on this plane precisely because it has
not happened: during co-existence, **every holder must be able to produce and
reconcile both formats and prove they agree**, and that is a differential-oracle
problem, which is this KB's most reused shape.

Recorded honestly: the NAUPA III timing comes from a reporting summary of the
state treasurers' network, **not from the primary page, which could not be
fetched** (see the stated limits). A GitHub organisation named `NAUPAIII`
appeared in a search listing; **no repository resolves under five plausible
names**, and the org cannot be enumerated from this session — `gh api` returned
HTTP 403, *"sessions are bound to their configured repositories"*. Treated as
unverified, not as a finding.

**T115 — The structural reason for the empty tier is a free closed incumbent,
not immaturity.** Pass 18 refined "measured empty" into "structural, not
immature". This plane sharpens the mechanism: the floor of the market is
occupied by **HRS Pro's free basic edition, which state programs accept**, and
the submission artefact for several states is an **encrypted `.hde` envelope**.
A public format with a free accepted tool above it and a proprietary encrypted
channel below it leaves an open-source writer with no slot: it cannot win on
price against free, and it cannot reach the channel. Where the open stack *is*
deep — owner resolution — there is no incumbent and no encryption, and that is
exactly where the eight permissive repositories in `repos/foundations.md` sit.
**Open source accumulated on the half of the pipeline nobody was giving away.**

**T116 — The money is a state revenue line, which is why the audit pressure is
real.** In **Delaware**, unclaimed property is the **third-largest source of
state revenue**. The FY2027 budget proposal raises the statutory cap on
unclaimed-property revenue available for spending from **US$554m to US$614m**,
the June 2026 DEFAC forecast expects roughly **US$554m in gross collections in
FY2027**, and the bond bill relies on a **one-time US$328m appropriation** from
the escheat special fund. Estimates of its share of the state budget range from
**3-5% to about 7%** and the sources do not reconcile; state code is reported to
permit escheat funds only for education and employee benefits, and a proposed
US$65.8m use for retiree health drew objections on that basis.

The trend reading: a holder-side compliance obligation whose counterparty has
**budgeted** the proceeds is an obligation that gets audited. That is the
commercial engine of the US side of this plane, and it is also why the
constitutional challenge in T110 exists at all.

**T117 — Measured gaps, declared rather than left silent.**

- **No instrument located for the EU as a bloc.** Dormant assets are national
  here, and the European instruments this KB already tracks (DGSD, PSD2/PSR)
  address the depositor-file and payments planes, not abandonment. Searched,
  not found — recorded as an informed gap, not as coverage.
- **Ireland's Dormant Accounts Act 2001** was searched for in the same query as
  the Swiss regime and **returned nothing usable**. It is known to exist; it is
  not described here because it was not verified. On this plane EMEA is the
  **UK and Switzerland**, and saying so is information.
- **APAC is Japan, India and Australia.** Nothing nameable was located for South
  Korea, Singapore, Hong Kong, China or Indonesia — the same five countries pass
  18 could not place on the depositor-file plane. Two independent planes, the
  same five absences: that is now a pattern in the sourcing, and it should be
  read as a limit of English-language search rather than as an absence of law.
- **LATAM is Brazil, Mexico and Colombia.** Nothing located for Chile, Peru or
  Argentina.

## Pass 20 (2026-12-04) — the APP-scam reimbursement trend line, and the first plane where the *form* of the rule, not its existence, decides whether code gets written

The plane: **post-hoc APP scam reimbursement** — who bears the loss on a payment
the victim authorised. Census before opening it: `authorised push payment` 0,
`Pix MED` 0, `Confirmation of Payee` 0, `Zelle` 0, `scam` 1 (and that one hit
was this KB's own gap register naming the plane as a candidate), `redress` 1
(same row). The KB had already marked it **"Virgin. Candidate plane."**

### T118 — Open-source supply tracks the FORM of the allocation rule, not its existence

This is the central finding of the pass and it **refines** the fleet's standing
hypothesis rather than confirming it. Five jurisdictions impose a duty about the
same fact. The duty exists in all five. The code appears in only one shape of
duty.

| Regime | Form of the allocation rule | What open source actually produced |
| --- | --- | --- |
| UK (mandatory reimbursement, 7 Oct 2024) | **Mechanical.** 50:50 between sending and receiving PSP, £85,000 cap, 13-month window | **Zero** repos implement the allocation. One unlicensed concept case study aims at the duty |
| Singapore (SRF, 16 Dec 2024) | **Conduct-based.** Waterfall: bank, then telco, then customer, each by duty breach | A citation/evidence engine — and the only permissive one on the plane is keyed to `SG` |
| Australia (SPF Act 2025, AFCA) | **Conduct-based.** No reimbursement right; AFCA allocates liability, now multilaterally | Same engine, keyed to `AU` |
| Brazil (Pix MED 2.0, Res. BCB 493/2025) | **Traceability-based.** Follow the money across up to five account layers | Nothing located. One unlicensed toy |
| US (no statutory duty) | **None** for authorised payments; Reg E covers unauthorised only | Nothing on the plane; the voluntary network policy is not code |

**The mechanism, and it is economic, not legal.** A mechanical rule generates no
allocation software *because there is nothing left to compute* — "divide the
loss by two, cap at £85,000" is arithmetic, not a product. So the whole
engineering surface migrates **upstream to interdiction**: stop the payment,
because once it leaves you already know what it costs you. That is exactly where
the UK-facing repos sit, and not one of them computes a split.

A conduct-based rule generates **evidence** software, because the answer is not
a function of the transaction at all — it is a function of whether each party
discharged its duties, assessed after the fact, by a third party. That artefact
has to be produced, cited and defended. Hence a citation engine, and hence the
fact that the one well-architected permissive build on this plane ships
rulepacks for **Singapore and Australia and not for the United Kingdom**.

**Formulation for the fleet: a mandated allocation produces software only where
the allocation is a function of CONDUCT. Where it is a function of the
TRANSACTION, the mandate produces interdiction software and no allocation
software at all.**

**Registered falsifier:** a permissive, maintained implementation of the UK
50:50 split carrying the £85,000 cap and the 13-month window. If it appears,
the clause above falls and the plain form of enterprise 36 returns.

### T122 — This also corrects retail 23, in the half that was predictive

Retail pass 23 predicted: *a duty in the buyer puts the code in the claimant,
because the claimant can recover a computable sum.* On this plane the claimant
**can** recover a computable sum — the UK sum is the most computable in the
whole fleet — and **no claimant-side code appeared.**

The missing condition is **who performs the computation**. The UK regime makes
the PSP pay automatically within five business days; the victim computes
nothing, proves nothing and files nothing beyond a report. So:

**Claimant-side code appears only where the claimant must COMPUTE or PROVE the
claim. Where the regulator makes payment automatic, the claimant writes
nothing — and the better the consumer protection, the thinner the claimant-side
open-source supply.** That is a counter-intuitive result worth saying out loud:
on this plane, the absence of victim-facing tooling in the UK is **evidence the
regime works**, not evidence of an unserved market.

### T123 — The only region with a mechanical rule is dismantling the body that imposed it

The UK regime is the fleet's cleanest example of a computable duty, and it is
mid-transition. HM Treasury confirmed the **abolition of the Payment Systems
Regulator on 21 April 2026**; the Financial Services and Markets Bill 2026-27
was introduced on **19 May 2026** and, as of 26 October 2026, had passed the
Lords and awaited its Commons second reading.

⚠️ **DISPUTED AND MATERIAL, DO NOT QUOTE EITHER SIDE AS SETTLED.** Simmons &
Simmons reads the statutory duty on the PSR to impose the APP reimbursement
requirement as **repealed and not re-imposed on or transferred to the FCA**.
Other commentaries say Treasury has indicated transitional provisions will carry
the mandatory requirements across. These cannot both be right, and **no source
reached states who publishes the reimbursement data after the transfer.** This
is the single most important thing to verify against the Bill text before any
UK deliverable quotes the regime as durable.

### T124 — The engine exists, the law in it is fictional, and it says so

`portable-genai/app-fraud-interdiction` (Apache-2.0) is the best-engineered
artefact on the plane: deterministic core, PII redaction before audit, a
citation on every result, human routing for consequential outcomes, and policy
numbers held as data in `rulepacks/*.yaml` so the engine carries no threshold
literal and no market branch. Its own docs then declare that the cited
instruments — `MAS-PSN08-FICTIONAL`, `AU-SPF-DUTY-FICTIONAL` — are **fictional,
with invented clause locators**.

This is a shape this KB has not recorded before. The usual finding is *no engine
exists*. Here the engine is close to production-grade and **the regulatory
content is a declared placeholder**. The deliverable is therefore the
**instrument mapping**, not the build — which is a far smaller, far more
sellable engagement than "write us a scam platform". Pattern 64.

### T125 — Parameterise the regime; do not encode it

`junekashif/Kreaton` never implements any jurisdiction's rule. `types.ts:444`
declares *"Share of unrecovered loss borne by the PSP. 1.0 means full
reimbursement"* and `cost.ts` notes the value is whatever the regulator's APP
regime applies. A float.

With five incompatible regimes on one plane, **a coefficient is the only design
that survives all five**, and a repo with zero stars arrived at it. Pattern 63
generalises it into a routing layer. Note the honest limit: Kreaton's corpus is
**UPI/India** — `UPI` in 33 files, `VPA` 35, `paise` 72, `INR` 41, against
`Faster Payments` **0**. It is not a UK asset; it is a design.

### T126 — Tazama 4.0 moved the open platform into the part of the plane that was missing

Tazama (Linux Foundation Charities, Gates Foundation support, registered Digital
Public Good) shipped **4.0 in July 2026** — the product page says released
23 July 2026, the press release is datelined 27 July 2026, and the dates are not
reconciled. 4.0 adds **case management, rule authoring, data onboarding and
analytics** on top of the real-time engine. Tazama also joined the Global
Anti-Scam Alliance as an Associate on 30 July 2026.

Case management is precisely the tier a reimbursement claim needs and the tier
no plane-specific repo supplies. This KB already carries
`tazama-lf/case-management-system` (Apache-2.0, 12★) and the Rule Studio repos;
what is new is the **4.0 version line, its dates, and the GASA affiliation**,
neither of which the KB held before this pass.

### What this plane is *not* evidence for

It is **not** evidence that scam reimbursement is an unserved market. Fraud
prevention is one of the most crowded commercial categories in financial
services, and the APAC adoption surveys put fraud detection first among AI use
cases. It is evidence that the **allocation and duty-evidence layers** are
unserved by open source, and that a mechanical regime will never produce them.
Stated explicitly because an empty GitHub result on a regulated duty is the
single most over-read signal this KB handles.

## Pass 21 (2026-12-04) — the Sharia-compliance trend line, and the first plane where the fleet's own mechanism is confirmed by its absence

### T127 — The open-source supply sits entirely on the layer with no deadline, and the layer with dated obligations has zero permissive implementations

This plane splits cleanly in two, and open source is on one side of the split only.

**The screening layer** asks *"is this instrument permissible?"* It has no
filing, no deadline, no counterparty and no penalty. It is where **every single
agent and almost every repo on this plane lives**: nine of ten agents,
`zakat calculator` alone returning **1180 repositories**, a 168★ MIT consumer
app, and a long tail of halal stock screeners.

**The reporting layer** asks *"what must this institution disclose, under which
standard, by when?"* It has hard dates. **AAOIFI FAS 45 (quasi-equity
including investment accounts), FAS 46 (off-balance-sheet assets under
management) and FAS 47 (transfers between investment pools) are effective for
financial periods beginning on or after 1 January 2026** — four weeks from this
pass. FAS 50 (Islamic investment institutions, superseding FAS 14) is issued.
FAS 53 (Istisna-based development contracts) was approved at the Accounting
Board's 45th meeting and, with FAS 52, replaces FAS 11. FAS 54 (direct costs)
was approved at the 46th meeting. FAS 1 is being revised to align with IFRS 18.

**Permissive implementations of that second layer: zero.** Not thin — zero.
The one repo aimed anywhere near it,
`MohammedChakerBaaziz/AAOIFI-Standard-Extractor-Agents`, extracts text *from*
the standards, is unlicensed, and was last pushed 2025-11-04.

### T128 — Why, and it confirms enterprise 36's mechanism by the absence of its precondition

Enterprise 36 formulated: **the mandatory artefact recruits the party that must
process it, not the party that must file it.** The mechanism was economic — the
obligated party files once a year and can buy; the *receiving* party ingests for
every obligated entity in its jurisdiction, under legal deadline and public
accountability, so it builds, and if it codes in the open, it builds
permissively. HMRC's ten Apache-2.0 Pillar Two repos were the evidence.

**This plane has the deadline and the universal scope but neither precondition
of that mechanism, and so nobody builds.** Tested directly this pass:

- **No machine-readable artefact.** Searched for an AAOIFI XBRL taxonomy or any
  machine-readable FAS filing format: **none located.** AAOIFI's 2026 output is
  PDF prose standards plus an **Accounting Technical Release of "illustrative
  condensed interim financial statements"** — a *human-readable illustration*,
  which is the exact opposite of Norway's `testfile_gir_v1.xml` and its
  `GLOBEXML_V1.0.xsd`.
- **No central ingestor.** AAOIFI is a standard-setter in Bahrain, not a tax
  authority. It receives nothing. Adoption is per-jurisdiction and discretionary,
  and the resulting disclosures arrive inside ordinary financial statements filed
  with national regulators in whatever format those regulators already use.

**FORMULATION, stated as a two-sided law rather than a new rule:** a dated
obligation produces permissive code **only when it also produces a
machine-readable artefact and a counterparty obliged to ingest it.** Remove
either precondition and the obligation produces no code at all — and the supply
collapses onto whatever adjacent layer an individual can get personal value from
in a weekend. That collapse is visible here as 1180 zakat calculators.

This is the fleet's first **negative confirmation** of the mechanism, and
negative confirmations are worth more than the positive ones because the
positive case (HMRC) is also consistent with "rich regulator builds software".

**FALSIFIER, registered and specific:** if AAOIFI, or any national regulator
supervising Islamic banks, publishes an XBRL taxonomy or XML schema for FAS
reporting **with a filing deadline and a portal**, this law predicts permissive
implementations will appear on the **ingestor** side within roughly two
cycles. If a dated machine-readable FAS filing regime appears and the commons
stays empty, the law is wrong and enterprise 36's version should be preferred.

### T129 — AAOIFI's 2026 calendar is real, dense and dated — and entirely prose

Everything below is from AAOIFI's own announcements and is the material a client
on this plane will actually be judged against. The density matters: **this is a
standard-setter mid-revision across its whole catalogue.**

| Item | Status as located |
| --- | --- |
| FAS 45 / 46 / 47 | Effective for financial periods beginning **on or after 1 Jan 2026** |
| FAS 50 — Islamic investment institutions incl. investment funds | **Issued**, supersedes FAS 14 |
| FAS 52 + FAS 53 — deferred delivery sales / Istisna-based development contracts | FAS 53 approved at the **45th** Accounting Board meeting; together they replace FAS 11 |
| FAS 54 — direct costs: determination, attribution, reimbursement | Approved at the **46th** meeting; AAOIFI said it is expected to be issued within the year after due process |
| FAS 1 — general presentation and disclosures | Under revision, **being aligned with IFRS 18**; exposure draft issued |
| FAS 40 | Implementation relief granted to institutions in certain jurisdictions via **AAB Statement 1/2026** |
| Revised conceptual framework | Issued, supersedes the existing framework |
| First-time adoption standard | Issued for jurisdictions adopting or considering AAOIFI FASs, superseding the earlier guidance note |
| Islamic financial services offered by **conventional** institutions (Islamic windows) | Exposure draft issued |
| ATR — illustrative condensed interim financial statements | Issued, to support consistent application of FAS 41 |

⚠️ **Two honest defects in this table.** First, the first-time-adoption standard
appeared as **FAS 37** in one search result's title and **FAS 36** in its body;
the number is not reconciled here and must be checked on AAOIFI's own standards
page before citing. Second, **the search results carried inconsistent dates and
metadata ages**, which is the sixth reproduction in this fleet of the
`pushed_at`-vs-reality divergence rule, now observed in a standard-setter's
announcement feed rather than in Git. **Verify effective dates directly with
AAOIFI**, especially FAS 54 and the FAS 1 revision.

### T130 — The AAOIFI split that no open-source project crosses: SS is not FAS

AAOIFI publishes two distinct catalogues: **Shari'ah Standards (SS)** — is this
contract permissible — and **Financial Accounting Standards (FAS)** — how is it
measured and disclosed. They are different documents, different boards,
different audiences.

Measured inside the one substantial open engine,
`mahmut808/aaoifi-shariah-compliance-engine`: `AAOIFI` **63**, `SS` **25**,
`murabaha` **35**, `sukuk` **17**, `riba` **14**, **`FAS` 3**, **`IFSB` 0**.

**It is an SS engine wearing an "AAOIFI" label.** And since the 2026 deadlines
are all FAS, the only substantial open implementation on this plane is pointed
at the half of AAOIFI with no deadline — and is AGPL-3.0, so it could not be
embedded in a client deliverable even if it were pointed at the right half.

Practical consequence, and it is the thing to say in a first client
conversation: **"AAOIFI-compliant" is not a claim, it is a question — SS or
FAS?** `Islamic-Open-Finance` advertises "AAOIFI + IFSB compliant" with zero FAS
or IFSB references in its artefact (see `repos/foundations.md`). Treat the
unqualified phrase as unevidenced wherever it appears.

### T131 — The swarm of singletons, now with a language-multiplier variant

Enterprise 36 named the shape: an obligation with no commons produces **a swarm
of singletons** — many tiny, unlicensed, zero-star implementations in many
languages rather than one shared library. This plane reproduces it and adds a
variant.

Measured totals: `murabaha` 89 repos, `sukuk` 266, `AAOIFI` 98, `takaful` 362,
`ijarah` 37, `musharakah` 22, `tawarruq` 10. Across the top results of all of
them, **almost everything is 0–2★ and unlicensed**, and the contract engines are
in Solidity, Python, PHP, Dart, Rust, Julia, Lean and Shell.

**The new variant: the same author publishing the same project once per
language.** `ElNeMeR70` ships
`quant-islamic-rs-musharakah-diminishing-equity` (Rust, 2026-11-14),
`quant-islamic-php-musharakah-diminishing-equity` (PHP 8.3, 2026-11-16) and
`quant-islamic-dart-musharakah-diminishing-equity` (Dart 3.x, 2026-11-16) —
three repos, **0★ each, no licence on any of them**, describing themselves as
"sovereign" implementations. This is not a swarm of different people solving the
same problem; it is **one person fanning one solution across runtimes**, which
produces the same commons outcome — nothing reusable — from a different cause.
Worth distinguishing, because the remedy differs: a swarm of authors needs a
schelling point, a swarm of runtimes needs nothing but a licence.

Freshness note, in the plane's favour: `Sreenivas-Sadhu-Prabhakara/isb-commodity-murabaha-tawarruq`
was pushed **2026-12-04, the day of this pass** (0★, no licence). The plane is
active. It is simply not accumulating.

### T132 — Three homonym traps in one plane, and the KB's own history held one of them

The fleet's standing rule is to use the plane's unambiguous term as a control
probe and to **sample hits rather than count them**. This plane produced three
traps, the most of any single pass:

1. **`riba` → "Pa·riba·s".** The KB's own pre-search census returned **12 hits
   for `riba`**, the term for the prohibition of interest that is the single
   most central concept in Islamic finance. **All 12 are BNP Paribas**, carried
   in from earlier trade-finance and climate-risk passes. A naive census would
   have read 12 hits as partial coverage of the plane's core concept, when
   coverage was exactly zero.
2. **`sukuk` → `sukukata`.** `rohaizanr/sukukata` (1★, MIT) is
   *"Mencari sukukata di dalam perkataan Bahasa Melayu"* — a tool for finding
   **syllables in Malay words**. `sukukata` is Malay for syllable.
3. **`sukuk repo:odoo/odoo` → the Kenyan customs table.** The single hit is
   `addons/l10n_ke/data/l10n_ke.item.code.csv`. Directly parallel to enterprise
   36's `GloBE repo:odoo/odoo` returning 244 hits that were all the globe icon.

Series across the fleet: retail 23 (`tenan` → multi-tenant), enterprise 35
(`egress` → network egress), enterprise 36 (`GloBE` → the globe icon), financial
21 (`riba` → Paribas, `sukuk` → Malay syllables, and Odoo again).
**Five consecutive passes, and the trap has now fired on the KB's own stored
census as well as on live search.** Added rule: **re-sample inherited census
figures before trusting them**, because a number recorded by an earlier pass
carries that pass's homonyms forward silently.

A fourth, milder case worth recording: the **most-starred `sukuk` repository is
`code-423n4/2025-11-sukukfi` (14★, MIT)** — a **Code4rena audit-contest repo**,
i.e. a security review of someone else's protocol rather than a product. The
top result by stars on the plane's flagship term is not an asset of the plane.

## Pass 22 (2026-12-05) — the operational-resilience trend line, and the first time this fleet has had a *positive* and a *negative* case of its own law inside one plane

### T133 — The law from pass 21 survives its designed test, and gains a third precondition: the artefact must be publicly **failable**

Pass 21 (T128) registered: *a dated obligation produces permissive code only
when it also produces a machine-readable artefact and a counterparty obliged to
ingest it.* It was formulated on a negative case — AAOIFI's prose standards,
no ingestor, zero permissive implementations — and it registered a falsifier.
This pass ran the positive case.

**The EU side. Every precondition present, and the code is there.**

- **Dated obligation.** DORA (Reg. (EU) 2022/2554) applies from **17 January
  2025**. Art. 28(3) requires a register of information on all contractual
  arrangements for ICT services, at entity, sub-consolidated and consolidated
  level. Templates are set by Commission Implementing Regulation **(EU)
  2024/2956**.
- **Machine-readable artefact.** **15 relationally-linked templates
  (B_01.01–B_99.01)** submitted as an **xBRL-CSV report package** against the
  **EBA reporting framework 4.0 DORA taxonomy**. The ESAs do **not** accept
  Excel. No taxonomy changes were made for the 2026 cycle.
- **Obliged ingestor.** National competent authorities collect the registers and
  pass them to the ESAs. Annual, **by 31 March**, with contract data as at
  **31 December of the prior year**. The 2026 cycle ran on a 31-Dec-2025
  reference date — BaFin's national window was **9–30 March 2026** — and the
  next reference date is **31 December 2026**, i.e. four weeks from this pass.
- **Result: ~20 repos on the plane, 12 of them permissive, 8 of them agents.**

**The Australian side, and this is what the law did not predict.** APRA has the
dated obligation **and** the obliged ingestor:

- **CPS 230** para 51 requires a **material service provider (MSP) register**.
  First submission was due **1 October 2025**; it is annual. APRA finalised
  targeted amendments on **30 April 2026**, effective **1 July 2026**, adding
  exempt service providers and revised instructions.
- The ingestor is APRA itself, collecting through **APRA Connect**.
- **Permissive repos: zero. Repos of any licence: zero.** `CPS 230` as a search
  term returns 127 repositories and **essentially all of them are university
  coursework** — *CpS 230 Computer Systems*, *CPSC 230 Programming Principles*.
  One real hit exists (`arturkats/au-compliance-checker`, applicability rules
  for CPS 230 and CPS 234) and it has **no licence file**.

**What distinguishes the two.** The EU artefact is **hard, and its hardness is
published**. The ESAs ran a dry run in 2024: **947 registers** passed data
integration, were screened against **116 published data-quality checks**, and
**6.5% passed every check** — with **86% of all data errors being missing
mandatory information**. The failure rate is a public number, the checks are a
public list, and the gap between them is a specification any developer can code
against. Australia's artefact is an **XLSX template** (545.40 KB, dated
14 October 2024) with no published taxonomy and no published validation-rule
list; you cannot fail it in public, and you cannot write a validator for it.

**FORMULATION, as a third precondition rather than a new law:** a dated
obligation produces permissive code only when it produces a machine-readable
artefact, a counterparty obliged to ingest it, **and a public specification of
what counts as failure** — published validation rules, an observable failure
rate, or both. Remove the third and the obligation still produces nothing, even
with the first two present. The commons does not organise around a duty; it
organises around a **test it can run**.

**FALSIFIER, registered with a date, and it is unusually clean.** APRA is
consulting on **CRS 230.0**, which would formalise the MSP register as a
reporting standard: commencing **31 October 2027**, first submission due
**1 December 2027**, consultation closing **26 February 2027**. If that standard
arrives with a published taxonomy and enumerated validation rules, this
refinement predicts **Australian-origin permissive repos on this plane within
roughly two cycles of the first submission**. If APRA publishes the rules and
the commons stays empty, the third precondition is wrong and pass 21's
two-sided version should be preferred. *Note what makes this a good falsifier:
the obligation, the ingestor and the jurisdiction are all held constant, and
only the publication of the failure test changes.*

### T134 — The regional corollary, measured in five languages: the supply is EU-shaped because the artefact is EU-specific, and LATAM and APAC are at zero

This is the inverse of legal's T127, where a library advertising 39
jurisdictions had EMEA ~22 skills and APAC/LATAM 0. There, the asymmetry was a
contributor-attention artefact. **Here it is a direct consequence of T133, which
makes it the more useful finding:** code follows the artefact, and the artefact
is `xBRL-CSV + EBA taxonomy 4.0`, which exists only in the EU.

GitHub repository-search census on this plane, run per language:

| Query language | Repos found |
|---|---|
| English | the whole plane (~20) |
| German (`DORA Informationsregister`) | **1** — `Jannes96/ICTSupplyChainMapper`, substantive, **unlicensed** |
| French (`registre informations DORA`) | **1** — `DORA-QA/dora-register-quality-analyst`, EUPL-1.2, 189 src files |
| Spanish (`resiliencia operacional riesgo proveedores`) | **0** |
| Portuguese (`resiliência operacional terceiros BCB`) | **0** |
| Japanese (`オペレーショナルレジリエンス`) | **0** |

**And the zeros are not explained by absence of regulation**, which is what
makes them an opportunity rather than a dead end:

- **LATAM has dated obligations.** Brazil: **BCB Resolution 85/2021** plus **CMN
  Resolution 4.893**, amended by **Resolution BCB 538 of 18 December 2025**
  (minimum controls, **annual penetration testing**, isolation of the Pix and
  STR environments) with an adaptation deadline of **1 March 2026**; and
  **Resolution BCB 552 of 3 March 2026** extending the regime to virtual-asset
  service providers. Zero repos, in Portuguese or otherwise.
- **APAC has dated obligations.** HKMA: based on its own survey, **all
  authorised institutions achieved operational resilience by end-May 2026** as
  planned. APRA: as in T133. MAS: consultations issued **6 March 2026** on an
  updated Operational Risk Management guideline and a **new Third-Party Risk
  Management guideline**, closing **20 April 2026** — final texts not confirmed
  issued as at this pass. Zero repos.

**Consistent with T133, both regions' artefacts are prose or spreadsheets, not
published taxonomies with published failure tests** — so the law predicts the
zeros rather than merely recording them. The studio consequence is in
`intel/market.md` under each region.

### T135 — One plane, four distinct ways a licence scanner lied, and one of them breaks the fleet's own byte-count instrument

Pass 18 established that licence scanners lie. This plane produced four
mechanically different lies, which is the most in one pass, and they are worth
separating because the defences differ:

1. **Copyleft reported as nothing.** `afkzonagroup/roster` — API NOASSERTION,
   file is **AGPL-3.0** with a custom two-line header before the standard text
   (raw 35,125 B against the fleet's GPL-family constant of 35,149 B). The most
   functional repo on the plane, and the most restrictive. *Defence: read the
   file.*
2. **A permissive licence that grants nothing.** `ToolOracle/registeroracle` —
   **214 bytes** headed "MIT License", retaining the AS-IS clause and **omitting
   every grant verb**. *Defence: measure the length; a real MIT file is ~1.0 kB.*
3. **A non-software licence 12 bytes from the MIT constant.**
   `dalhamouieh-web/uae-resilience-toolkit` — API NOASSERTION; the file is a
   **hand-written paraphrase of CC BY 4.0** (1,076 B raw, 1,033 B canonical).
   **The MIT canonical constant is 1,021 B under the same recipe.** A classifier
   keyed on canonical byte length — which is exactly what this fleet has been
   building for five industries — would have called this MIT at a 12-byte
   distance. *Defence: the byte count narrows the candidate set; it never
   identifies the licence. Read the first line.*
4. **A permissive licence with a section removed.** `iuriikogan/Audit-Agent` —
   genuine Apache-2.0 header, raw **10,173 B** against the canonical 11,358 B;
   the **appendix ("How to apply the Apache License to your work") is stripped**.
   Benign, and the Apache analogue of legal 25's refolding cause. *Defence:
   none needed, but do not report it as a modified licence.*

### T136 — Instrument corrections this pass forced, all four cheap and all four replicable

1. **The MIT byte count is the portable invariant; the published hash is not.**
   The constant replicated **12/12** here across nine distinct raw lengths, at
   **1,021 B** canonical under this pass's recipe (**1,020 B** if the leading
   space left by the collapsed title line is also stripped — which reproduces the
   handoff's byte count exactly). **But the handoff's hash `fe2a9817987f` did not
   reproduce under any of three variants**: 1,021 B gives `56dbc70d08a4`,
   1,020 B gives `b854c0b41057`, and 1,020 B hashed with a trailing newline
   gives `ed5a7b2f6308`. Four industries have now reported the same byte count
   with at least three different hashes. **Recommendation: quote the byte count,
   publish the recipe as a script, and stop treating the 12-hex hash as
   fleet-portable.** Apache-2.0 on this plane: raw 11,357–11,358 B, canonical
   10,222 B, 3/3.
2. **`gh api repos/{owner}/{repo}/...` is blocked for out-of-scope repositories
   in this session; `search/repositories` is not.** Per-repo tree, release and
   content endpoints all return "GitHub access to this repository is not enabled
   for this session". **Substance must therefore be measured by `git clone
   --depth 1` and `find`, not by the trees API.** This cost a full batch of
   calls that returned only error text.
3. **The source-file filter needs `.lua`.** `Chikimonki/Albatross` measured
   `src=0` and looked like a document-only repo; it holds **8 LuaJIT source
   files** implementing incident classification, the Art. 19 timeline and an RoI
   generator. This is legal 25's `.dart` lesson recurring with a new extension.
   **The general rule is the one that matters: `src==0` is a statement about
   your filter until you have listed the tree.** Bait test (gaming 37) applied
   and clean — no `releases/latest/download` links.
4. **The homonym is a property of the instrument, confirmed with the worst case
   yet.** `CPS 230` → **127 repositories, almost all *CpS 230 Computer
   Systems* / *CPSC 230 Programming Principles* coursework**. `DORA` →
   DevOps Research and Assessment metrics, which is so dominant that a
   general-web search for open-source DORA register tooling **returned "no
   open-source GitHub tool exists"** while the GitHub API returned more than
   twenty, twelve of them permissive. *This is the first time in this KB that a
   homonym produced a confidently stated false negative about an entire tier's
   existence.* Census through the API, not through web summaries.

## Pass 23 (2026-12-05) — the retail-disclosure plane, and the first plane where this KB's own central law made a prediction that **failed**, in a way that sharpens it

**Plane: retail investment product disclosure — the PRIIPs KID, the European
PRIIPs Template (EPT), the European MiFID Template (EMT), and the UK regime that
replaced the KID by deleting its format.**

Virginity measured with `grep -rwFio` over 23,744 lines **before** any search:
`PRIIPs` 0, `KID` 0, `EPT` 0, `EMT` 0, `Retail Investment` 0, `prospectus` 0,
`cost disclosure` 0, `credit bureau` 0, `beneficial ownership` 0, `UBO` 0,
`Corporate Transparency` 0, `loss mitigation` 0, `foreclosure` 0,
`Cadastro Positivo` 0, `CIBIL` 0. `MiFID` returned exactly **1** and it was
attributed before choosing: `intel/market.md:6011`, inside a list of protocol
work (`FpML, MiFID/MiFIR, EMIR, SFTR, CAT`) — the wholesale reporting layer, not
retail cost disclosure. **Two candidate planes were killed by attribution, not
by assumption:** `HMDA` 14 proved the mortgage-disclosure filing layer occupied
(`cfpb/hmda-platform`, CC0-1.0, already in this KB), and `FCRA` 5 proved the
consumer-credit-reporting layer occupied (`moov-io/metro2`, Apache-2.0, already
here). Only after those two exclusions was this plane opened.

### T137 — ★★★ The UK deleted the prescribed format, and the open-source supply for the new regime is **exactly zero**, measured the same day

This is the cleanest confirmation this KB has ever had of its own T19/T21, and
it arrives as a natural experiment with two arms running concurrently in two
regions on the *same artefact*.

**The UK arm.** FCA **PS25/20** (published 2025-12-08, named source) replaces
both the PRIIPs KID and the UCITS KIID with a **"product summary"**. The regime
took effect **2026-04-06** and becomes mandatory **2027-06-08**. The decisive
feature is not the renaming:

> **the prescribed templates, page limits and rigid formatting requirements of
> the PRIIPs KID have been removed.**

The UK did not merely change the format. **It abolished the existence of a
format.** The product summary is prose, reviewed at least once every 12 months,
with no machine-readable counterpart.

**The measurement, first-hand, `gh api search/repositories` 2026-12-05:**

| Query | `total_count` |
|---|---|
| `consumer composite investments` | **0** |
| `UCITS KIID` (the artefact the CCI regime also replaces) | **0** |
| `KIID generator` | **0** |
| `PRIIPs` (the artefact that still has a prescribed format) | **20** |
| `PRIIPs KID` | 8 |
| `FinDatEx` (the body that maintains the machine-readable template) | 3 |

**The EU arm, running the other way.** The Retail Investment Strategy's
provisional trilogue deal (2025-12-18, named source) comprises an omnibus
directive amending UCITS, Solvency II, AIFMD, MiFID II and IDD **plus a PRIIPs
amending regulation that modernises the KID** — it keeps the prescribed artefact
and makes it more machine-tractable, not less.

⇒ **Same artefact, two regions, opposite direction, and the open-source supply
tracks the format and not the obligation.** The UK still has a legal duty to
disclose — a *stronger* consumer-outcomes duty, enforced through the Consumer
Duty. It has **zero** repositories. The EU's duty is no stronger and has 20.
**A disclosure obligation does not recruit code. A disclosure *format* does.**

⇒ 🔴 **And the commercial consequence inverts the obvious pitch.** The intuitive
read is that the UK's new regime is a greenfield opportunity. It is the
opposite: **there is nothing to build, because there is no artefact to produce,
validate or exchange.** The UK CCI engagement is a content and governance
engagement, not a platform engagement. Pitching a "CCI product summary
generator" is pitching a word processor.

### T138 — 🔴 The prediction this pass made and **lost**: machine-readability does **not** recruit code. **Bespokeness** does. This corrects T19.

Having established T137, the obvious next step was to predict where supply
*would* be. The United States has, on paper, the strongest retail-disclosure
artefact in the world:

- Form N-1A Items 2, 3 and 4 (the risk/return summary) have been **tagged in
  interactive data since the 2009 rule**, and in **Inline XBRL since release
  33-10514 (2018-06-28)**, under Rule 405 of Regulation S-T.
- The 2023 Investment Company Names rule (33-11238) extended tagging to Item 4;
  Item 9(b) is **not** tagged and goes to N-PORT in XML instead.
- The SEC publishes the **Mutual Fund Prospectus Risk/Return Summary Data
  Sets**, built from those exhibits, with a taxonomy migration already behind it
  (Risk/Return Summary → Open-End Fund).

Mandatory. Machine-readable. Publicly validated. Published as open data. On
T133's criteria it is a **publicly failable artefact** — the strongest case in
the plane. **Prediction: the richest open-source supply of any region.**

**Measured, same session:**

| Query | `total_count` |
|---|---|
| `risk return summary XBRL` | **0** |
| `N-1A XBRL` | **0** |
| `open-end fund taxonomy XBRL` | **0** |
| `SRI summary risk indicator PRIIPs` | 0 |
| `cornish fisher PRIIPs` | 0 |
| `product disclosure statement ASIC` | 0 |

**The prediction failed outright.** And the cause is measurable rather than
mysterious. The generic layer absorbed the work:

| Repo | ★ | Licence (API) | Pushed |
|---|---|---|---|
| https://github.com/dgunning/edgartools | 2,911 | MIT | 2026-12-03 |
| https://github.com/Arelle/Arelle | 265 | NOASSERTION (see T141) | **2026-12-05** |
| https://github.com/lukerosiak/pysec | 345 | none | 2014-01-22 |

⇒ ★★★ **THE CORRECTED LAW, AND IT IS FALSIFIABLE: open-source supply follows
the *bespokeness* of the format, not its machine-readability. A mandated format
that is an instance of a general-purpose standard recruits no domain-specific
code, because the general-purpose toolchain already covers it. A mandated format
that is a bespoke artefact recruits bespoke repositories.**

The three-way contrast is internal to this one plane and therefore controlled:

| Region | Artefact | Format class | Plane-specific repos |
|---|---|---|---|
| EMEA | EPT / EMT | **bespoke Excel template** (FinDatEx) | **6** |
| North America | N-1A risk/return summary | **generic standard** (Inline XBRL) | **0** |
| LATAM (Brazil) | lâmina de informações essenciais | PDF + bulk open data | 2 |
| UK | CCI product summary | **no format at all** | **0** |

⇒ **This directly amends T19 ("supply follows the file format, not the
decision").** The sharper statement: **the worst case for open-source supply is
a format that is prescribed *and* generic** — it is mandatory, it is
machine-readable, and there is nothing left to write. T19 as written would have
scored the US arm highest. It scored zero.

### T139 — The code sits on the **industry body's** artefact, not the regulator's. This refines T21: both readers must be *firms*.

The regulator's artefact in EMEA is the **KID**: at most three pages, defined by
Regulation (EU) No 1286/2014 with form and methodology in the RTS (EU) 2017/653
annexes. Its reader is a **retail consumer**. It is a PDF.

The artefact that actually carries the data is the **European PRIIPs Template
(EPT)**, maintained not by ESMA but by **FinDatEx**, an industry consortium.
Per a named source: EPT **v2.1 dated 2022-09-23** (which added UK PRIIPs
content) and v2.0 of February 2022, **distributed as Excel files**, described as
"a functional description of the data to be exchanged between manufacturers and
insurers to produce a generic KID". The workflow is: **manufacturer produces
EPT → distributor (or a KID-generation service) consumes EPT and renders the
PDF.**

**Every repository on this plane pushed in the last month sits on the EPT/EMT
side, not the KID side:**

| Repo | ★ | Licence (bytes — see T141) | Pushed |
|---|---|---|---|
| https://github.com/CaptorAB/findatex-schemas | 2 | MIT (1,028 B normalised) | 2026-11-12 |
| https://github.com/karlkauc/findatex-validator | 1 | **modified Apache — not Apache-2.0** | 2026-11-30 |
| https://github.com/karlkauc/fund-data-converter | 0 | MIT (constant) | 2026-11-11 |

⇒ **T21 said "open source follows the file that MORE THAN ONE PARTY must read."
This plane refines it: the two parties must both be *firms*.** The KID has two
readers too — the manufacturer writes it and the consumer reads it — and it
recruits almost nothing. The EPT has a manufacturer and a distributor, both
firms, both with systems, both liable to each other, and it recruits everything.
**A consumer is not a party for this purpose. A consumer cannot run a
validator.**

⇒ Corollary with teeth for a studio: **the integration point in EMEA retail
disclosure is a private Excel template, not a public regulation.** FinDatEx
controls the versioning. There is no official reference implementation —
`git ls-remote https://github.com/findatex/ept-reference-impl` is **DEAD**
(invented negative control, correctly dead).

### T140 — The most-starred repo on the plane exists to **contradict** the prescribed methodology. A new repo shape for this KB.

`org-regit-io/regit-covariance` — **Apache-2.0, byte-identical to canonical
(11,357 B / `c71d239df917`)**, Rust, **5★** (the most-starred result of the
`PRIIPs` query), pushed 2026-10-02, branch `main`.

Its own README states its purpose: it applies Marchenko–Pastur denoising and
Ledoit–Wolf shrinkage to the sample covariance and produces VaR, SRI and
divergence flags that serve as

> "an **independent second opinion against the prescribed PRIIPs
> methodology**".

Its argument is specific and checkable: RTS (EU) 2017/653 Annex II prescribes
sample covariance → Cornish-Fisher VaR → VaR-equivalent volatility against seven
thresholds, and **assumes the sample covariance is a reliable estimate**. For a
UCITS with N = 500 underlyings and T = 252 daily observations, q = T/N = 0.504 < 1,
so the sample covariance is **rank-deficient with at least 248 exact-zero
eigenvalues**.

⇒ ★★★ **This is a repo shape this KB has not recorded. T23 found "the new agent
shape is a wrapper around a register". Here the shape is an *adversarial second
opinion against a prescribed formula*.** The mandatory artefact did not recruit
a producer; it recruited a **challenger**.

⇒ **And it is the most commercially legible asset on the plane**, because the
SRI is a single integer from 1 to 7 that the manufacturer must publish and must
be able to defend. "Independent validation of your SRI, on an Apache-2.0 engine,
traceable to the primary papers" is a sellable sentence. Note the asymmetry a
studio must respect: **this engine tells you the prescribed number is
unreliable; it does not relieve you of publishing the prescribed number.** It is
evidence for a file, not a substitute for a filing.

### T141 — One plane, **three** distinct licence-instrument failures, and together they make the fleet's NOASSERTION rule **symmetric**

All byte-read today over `raw.githubusercontent.com`, sha256 recorded, absences
proved with **12 filename variants**. Positive controls first, as required:
`apache/.github` = **11,357 B / `c71d239df917`** ✓ exact; `rust-lang/rust`
`LICENSE-MIT` = 1,068 B raw → **normalised 1,020 B / `fe2a9817987f`** ✓ exact.

**The MIT constant filter, restated verbatim so it stays re-derivable:** drop
lines equal to `MIT License` and lines starting with `Copyright`; collapse every
whitespace run to a single space; strip ⇒ **1,020 B / `fe2a9817987f`**.

**(a) 🔴 NOASSERTION hiding *modified operative terms* — a counter-case to
legal 26, and the first one the fleet has measured.**
`karlkauc/findatex-validator`: API says `NOASSERTION`; bytes are **11,268 B /
`5fcf4ec6c692`**, a **−89 B deficit** against canonical Apache-2.0. The deficit
is **not** an appendix strip. Diffed line by line, it is **altered operative
text in two clauses**:

- **§4** — canonical "except as required for reasonable and customary use in
  describing the origin of the Work" became "except as required for describing
  the origin of the Work". The qualifier *reasonable and customary* is gone.
- **§9** — canonical "You may choose to offer, **and charge a fee for**,
  acceptance of support, warranty, indemnity, or other liability obligations"
  became "You may accept additional warranty, support, indemnity, or other
  liability obligations". **The express right to charge a fee for support has
  been removed from the licence text.**
- The appendix copyright was filled in: `Copyright 2026 Karl Kauc` (correct
  usage, and the T96 pattern recurring).

Meanwhile its README asserts Apache-2.0 **in three places** — a shields.io
badge, "See `LICENSE` for the full legal text (Apache 2.0)", and "Released under
the Apache License 2.0". **The repo claims Apache-2.0 three times and ships
something that is not Apache-2.0.** GitHub's `NOASSERTION` is **correct** here.

⇒ ★★★ **THE SYMMETRIC RULE, which supersedes both earlier one-sided versions:
`NOASSERTION` is an absence of signal. It hides *more permissive* grants
(legal 26: CC0 under a US-government waiver), *incompatible* grants (pass 23 of
legal), *careful reservations* (OGL data carve-outs) — and, as of today,
*silently modified operative terms*. legal 26's "NOASSERTION correlates with
care, not risk" is therefore **not general**; it was one sample of a symmetric
distribution. ⇒ **For any licence whose byte count is not the canonical
constant, DIFF IT. Do not merely record the delta.** A delta is not a finding
until it is attributed, and the two attributions here — "+8 B of typography" and
"−89 B of altered clauses" — have opposite consequences.**

**(b) 🆕 A new false-negative mode of the MIT constant: typographic quotes.**
`CaptorAB/findatex-schemas` = 1,082 B / `ce4ae09ece0e` → **normalised 1,028 B /
`9e06052eb381`**, i.e. **+8 B** over the constant, and it has **no `MIT License`
title line** (it opens at `Copyright (c) 2024,2026 Captor Fund Management AB`).
The delta closes **exactly**: the file contains **2× U+201C and 2× U+201D**
(four curly quotes around "Software" and "AS IS") and **zero ASCII `"`**. Each
curly quote costs 2 extra bytes in UTF-8; 4 × 2 = **8 B**. Word for word it is
canonical MIT.

⇒ **The constant is byte-based and therefore encoding-sensitive. A smart-quoted
MIT is a true MIT that the instrument rejects.** This also qualifies the
inherited claim that there are "zero re-wrapped specimens in the entire MIT
corpus": this specimen is **both** re-wrapped and re-quoted, and only the
re-quoting survives the whitespace collapse. Declare this mode alongside the
inherited one (no title line ⇒ first-line detection fails).

**(c) 🆕 A third mode: incorporation by reference, where the canonical bytes are
absent altogether.** `Arelle/Arelle` — the reference XBRL processor, the thing
that absorbs the entire US arm of T138 — API says `NOASSERTION`; `LICENSE.md` is
**3,990 B / `0ab43a73de0e`** and opens `# License`, © Workiva, Inc. It grants
Apache-2.0 **by short-form notice pointing at apache.org**, then lists the
separate licences of its bundled dependencies (Python, aniso8601, cx_Freeze,
graphviz, holidays, isodate, lxml, …).

⇒ **A licence can be valid, permissive and completely absent from the byte
corpus.** No canonical-text instrument can score this file. Here `NOASSERTION`
again reflects *care* — the opposite of case (a), in the same pass, which is
precisely why the symmetric rule is the correct one.

**(d) The constant itself held, 5 for 5.** `monoid-gmbh/kid`, `kid-annexes` and
`kid-document` are **byte-identical to each other** (1,068 B / `5b7926bb37a8`),
`karlkauc/fund-data-converter` is 1,066 B / `adb74fbd1628`, and
`TimWilding/PRIIPS_History` `LICENSE.txt` is 1,069 B / `002c2696d92b` — **four
distinct raw sizes, three distinct raw hashes, all five normalising to 1,020 B /
`fe2a9817987f`**. The three identical monoid files are **shared ancestry within
one owner**, which is the fleet's established reading of a shared hash, not a
defect.

### T142 — Brazil publishes the **entire population** of retail fund disclosure sheets as open data, monthly. Nobody else does. And the scales do not compare.

Named source, CVM's own open-data portal: `dados.cvm.gov.br/dataset/fi-doc-lamina`
publishes **monthly ZIP archives of the lâminas de informações essenciais** for
all investment funds — January through July 2026 are listed, with the resource
last updated **2026-10-26**. The sheet is governed by **CVM Resolução 175**, runs
roughly four pages with a set structure, and at **item 6** the manager rates the
portfolio's risk on a **1-to-5 scale**. Open-class retail funds must prepare and
keep it current.

⇒ ★★★ **This is the third consecutive fleet pass to find the same inversion, and
in its strongest form yet.** The EU prescribes a rich artefact and publishes
**none** of it centrally. The UK has abolished its artefact. The US publishes
**derived data sets** from tagged exhibits. **Brazil publishes the whole corpus,
every month, as downloadable open data.** The sales line "LATAM is cheaper" is
the wrong one; **"LATAM is the only region where the corpus exists"** is the
right one.

⇒ **And the incompatibility is concrete, not rhetorical: Brazil's risk scale is
1–5, the PRIIPs SRI is 1–7.** Any cross-border comparability product must map
between them, and there is no published mapping. That is a specification gap a
studio can own.

⇒ **The supply, measured:** `lamina CVM fundos` → **2** repos in all of GitHub,
and `CVM fundos lamina informacoes essenciais` → **0**. Both of the two are
**unlicensed**: `royopa/morph-cvm-laminas-fundos` (1★, no licence file,
2022-12-09, stale) and `VitorMRCNeves/FundosRAG-CVM` (0★, no licence file,
2026-04-07) — the latter a multimodal RAG over all CVM regulations, lâminas and
prospectos with automatic quality evaluation, i.e. **the right idea, built on the
right corpus, and unusable by a client as it stands.** Relicensing conversation,
not a fork.

### T143 — Inherited falsifiable prediction, **discharged**: APRA's format is draft, so T133 survives with a dated expiry

Pass 22's gap register called this "the single most important thing for the next
pass on this plane to resolve", because a vendor claim that **APRA Connect
already collects the CPS 230 material-service-provider register as structured
data against a published taxonomy** would have materially weakened T133's
reading of Australia as the "no published failure test" case.

**Run today. Result: the claim is premature, not false.** Per a named secondary
source summarising APRA's letter to industry, draft reporting standard
**CRS 230.0** *would* collect the MSP return through **APRA Connect as five
linked tables** (reduced from six), keyed on identifiers the entity itself
creates, with a provider table carrying identifier, legal name, ABN and LEI
(blank where the provider has none). **Consultation submissions are due
2027-02-26.** The draft names no portal in its text, referring to an electronic
method APRA notifies.

⇒ **Verdict: the current regime is still the XLSX template; the structured
collection is a draft with an open consultation.** T133's reading of Australia
**stands**, and it now has a **dated, falsifiable expiry**: it falsifies itself
when CRS 230.0 is finalised. **Re-measure after 2027-02-26.** The vendor pages
describing "structured data submission through APRA Connect" are describing the
draft as though it were in force — a dating error of exactly the kind T17 ("a
date is not a durable fact") predicts.

⚠️ **Still not primary-read:** APRA's own letter, the CRS 230.0 consultation
paper and the APRA Connect return instructions were **not opened**. The
pass-22 gap register's items 4 is therefore **narrowed, not closed.**
### T144 — ★★★ Publication recruits code; a duty does not. Measured inside ONE jurisdiction, which corrects T137's "format" framing

T137 (pass 23) concluded: *a disclosure **duty** recruits no code; a disclosure
**format** does.* That rule mispredicts this plane. **The UK prescribes no
beneficial-ownership format whatsoever and holds the richest open-source supply
on Earth.** The active ingredient is not the format — it is the **published
corpus**.

The UK gives the cleanest natural experiment this fleet has produced, because a
single registrar ran **both instruments under one statute inside fourteen
months**, which holds jurisdiction, language, legal system, developer population
and market size constant in a way no cross-country comparison can:

| Companies House — same registry, same statute (ECCTA 2023) | Instrument | Repos, first-hand `gh api search/repositories`, 2026-12-06 |
|---|---|---|
| **Identity verification.** Mandatory for new directors and PSCs from **2025-11-18**; 12-month transition for **7M+ existing officers** via the annual confirmation statement; breach is a criminal offence | a **duty** | `companies house identity verification` **4** · `ECCTA identity verification` **1** |
| **The PSC register.** Free, public, **monthly full bulk snapshot**; under ECCTA, Companies House is now the **sole** PSC register (companies no longer keep their own) | a **publication** | `companies house psc` **28** · `companies house bulk data` **8** · plus **two independent MCP servers** (`aicayzer` MIT 35★, `stefanoamorelli` AGPL 31★) and the registrar's **own MIT SDK** (`companieshouse/api-sdk-node`, 1,490 refs, pushed 2026-12-04) |

**Roughly seven-to-one in favour of the publication, on the same registry, in
the same year.** ⇒ **Restated law: a duty creates filers; a published corpus
creates builders. Open source follows the corpus.**

The corollary matters commercially: the thing a studio should ask a client's
regulator-facing roadmap is not *"what must we file?"* but *"what does the
registry publish, and in what shape?"* The second question predicts whether a
commons exists to stand on.

🧪 **Falsifier pre-registered:** a jurisdiction that publishes a full bulk BO
corpus and still shows near-zero supply after twelve months, **or** a duty with
no corresponding publication that accumulates a double-digit repo ecosystem,
kills this. **Note that T145 below is already a partial hit on the first branch —
read them together.**

### T145 — 🔴 The prediction I made from T144, FALSIFIED in the same pass by Nigeria, and the repair: a corpus is not a tap

The naive form of T144 — *"public access recruits code"* — makes a sharp
prediction about **Nigeria**, and the prediction is wrong.

Nigeria's Corporate Affairs Commission runs **Africa's first public beneficial
ownership register** (launched 2023, named source: Open Ownership). It has
**full-economy scope, more than 4 million companies, publishes structured data
publicly, and provides an API**. On the naive law it should hold the second-best
supply in the world. **Measured 2026-12-06: `nigeria CAC beneficial ownership`
= 0. `nigeria company registration API` = 0.**

**Publication is necessary and not sufficient.** The repair, measured across
eight registries in one pass:

| Registry | Publicly accessible? | **Bulk corpus?** | Repos |
|---|---|---|---|
| UK Companies House PSC | Yes, free | **Yes** — monthly full snapshot | **28** (+8 bulk-specific) |
| Norway Brønnøysund (Brreg) | Yes | **Yes** — open bulk | **22** |
| Indonesia (bo.ahu.go.id, 2019/2022, 25% threshold) | API; **not published as BODS** | No | 2 |
| China GSXT / SAMR | Public lookup | No | 2 |
| **Nigeria CAC BO** (4M+ companies) | **Yes, with API** | **No — tap only** | **0** |
| Germany Transparenzregister | **Access-restricted** post-CJEU | No | 0 |
| Hong Kong Significant Controllers Register | Company-held, not searchable | No | 1 |
| US FinCEN BOI | **Never public**; repealed 2026-08-14 | No | 1, abandoned on creation day |

⇒ ★★★ **An API tap answers a question; a bulk corpus supports a product.** You
cannot build a comparison, an outlier detector, a graph or a model on a tap —
only a lookup. Every registry above with double-digit supply publishes a file
you can download in full; every one with ≤2 publishes only per-entity answers.

**This independently confirms pass 23's T142** (Brazil publishing the *entire
population* of retail fund disclosure sheets as open data, and being alone in
doing so) **on a completely different plane** — corpus-versus-tap is the same
distinction, found twice in two days by two different measurements. **It is
therefore promoted from an observation to this KB's operative test.**

⚠️ **Declared limit of this measurement:** repo counts are a proxy for supply and
undercount non-English and non-GitHub ecosystems. Nigeria's zero was measured in
**English only**; I did not query in Hausa, Yoruba or Igbo, and `nigeria` as a
token may itself be the undercount. Energy 33's recipe (query in the language,
with the instrument's local name) was **not** applied to Nigeria and should be
before the zero is treated as settled.

### T146 — 🔴 The United States deleted the artefact, and the deletion cost nothing because nothing was ever built on it

FinCEN issued a **final rule on 2026-08-11, effective 2026-08-14**, that
**permanently exempts all domestic reporting companies — and US persons — from
beneficial ownership reporting**, making permanent the interim final rule of
**2025-03-26**. Reporting is now confined to foreign reporting companies, and
even those need not report US-person beneficial owners or company applicants.

The Corporate Transparency Act reached on the order of **32 million entities**
under civil **and criminal** penalty. It is, by that measure, one of the largest
compliance artefacts ever created in financial services. **Supply measured
across the mandate's entire lifetime:**

> `beneficial ownership information report FinCEN` returns **exactly one
> repository in all of GitHub**: `jerkean2139/fincen-compliance-tool` — **0★,
> created 2026-03-02, pushed 2026-03-02** (the same day; never touched again),
> **no licence file** (5 names tried on `main`, absence proven with a
> `README.md` = 200 control on the same branch).
>
> Supporting: `corporate transparency act` **3** · `BOI filing FinCEN` **1**.

⇒ **A criminal-penalty duty on 32 million filers recruited one unlicensed
repository that was abandoned on the day it was created.** This is the strongest
specimen the fleet has for T144/T137, and it is strong precisely because the
duty was enormous: the null result cannot be explained by the artefact being
obscure or small.

**The commercially important nuance, which the headline hides.** The **CDD Rule**
obligation on covered financial institutions to collect beneficial ownership at
account opening **was not touched**. The KYC *demand* did not disappear — only
the *register* did. That is why the commercial UBO-data market is unaffected by
the repeal, and why Pattern 86 sells the CDD workflow rather than the register.

⚠️ **Canada: not measured on this plane.** No comparison against Canada's federal
or provincial BO regimes was searched for or located. **This is the fourth
consecutive fleet pass to declare Canada an unmeasured gap** and it is recorded
as an informed gap, not an absence.

### T147 — ★★ One organisation, the licence split by LAYER — and it refines legal 27's "copied vs enclosed" rule

Legal 27 derived a rule from housing-law publishers: *ask whether the publisher
wants to be **copied** or wants to avoid being **enclosed**.* Open Ownership
applies both answers **inside a single organisation**, split by layer, and does
it consistently across 40 repositories:

| Layer | Licence | Specimens byte-measured this pass |
|---|---|---|
| **The standard, and anything an adopter builds with** | **Apache-2.0 / MIT / BSD-3-Clause** | `data-standard` (schema → Apache-2.0 by reference); `visualisation-tool`, `bods-dev-handbook` (**10,173 B / `a6cba85bc92e`**); `register-sources-bods`, `register-ingester-psc` (**11,357 B / `c71d239df917`**, exact canonical); `bodsanalysis`, `bodsld`, `indonesia-bods-mapping` (**MIT, all → 1,020 B / `fe2a9817987f`**); `bods-babel`, `data-standard-sphinx-theme` (BSD-3, per API) |
| **The running register and its ingestion pipelines** | **AGPL-3.0** | `register`, `bods-uk-psc-pipeline`, `bods-gleif-pipeline`, `beneficial-ownership-explorer` — **all four byte-identical at 34,523 B / `8486a10c4393`** |

⇒ **The standard wants to be copied; the service must not be enclosed.** A
transparency non-profit's product *is* adoption, so the schema and the adopter
libraries are permissive; its adversary is a data vendor running a closed fork
of the register, so the register and the pipelines are AGPL. **The split is not
between organisations, as legal 27 framed it, but between layers within one.**

🧪 **Falsifier pre-registered:** an Open Ownership **library for adopters**
appearing under AGPL-3.0, or the **register implementation** relicensed
permissive, kills the layer rule. Record the result.

### T148 — 🔴 INSTRUMENT: this KB's own MIT filter has a blind spot, measured on three repos, and the fix is one line

Pattern 82's MIT normalisation filter is specified as: *drop lines equal to
`MIT License` and lines starting with `Copyright`; collapse whitespace runs;
strip* ⇒ canonical **1,020 B / `fe2a9817987f`**.

**It drops only the exact line `MIT License`.** Three of this pass's eleven MIT
bodies carry a different, equally common title, which therefore **survives
normalisation and fakes a non-canonical delta**:

| Repo | Raw | Normalised by the filter as written | Surviving title | Delta |
|---|---|---|---|---|
| `openownership/indonesia-bods-mapping` | 1,098 B | 1,036 B / `eeaddfde63ee` | `The MIT License` | **+16 B** (15 chars + 1 space) |
| `JamesGardiner/chwrapper` | 1,082 B | 1,042 B / `dcdd5bec314a` | `The MIT License (MIT)` | **+22 B** (21 chars + 1 space) |
| `kevbite/CompaniesHouse.NET` | 1,079 B | 1,042 B / `dcdd5bec314a` | `The MIT License (MIT)` | **+22 B** |

Attributed by **diff**, per Pattern 82 Check A, not by recording the delta. The
corrected filter — `grep -vE '^(The )?MIT License( \(MIT\))?$'` — resolves all
three to **1,020 B / `fe2a9817987f`** exactly. ⇒ **11 of 11 MIT bodies in this
pass are true canonical MIT.**

**What makes this a filter defect and not a repo defect: two independent
repositories produced the identical false delta** (1,042 B / `dcdd5bec314a`,
different authors, different languages, different years). A per-repo explanation
cannot account for a collision; an instrument bug can.

⚠️ **And a near-miss worth recording: `JamesGardiner/chwrapper` measures 1,082 B
raw — the same raw byte count as `CaptorAB/findatex-schemas`, whose canonical
hash is `ce4ae09ece0e`. Different bodies, identical length.** ⇒ **Never identify
a licence body by length alone; the hash is the identifier and the length is
only a screen.**

### T149 — ★★ INSTRUMENT: Apache-2.0 exists in at least three byte-lengths, and legal 27's closing-line test false-positives on one of them

Legal 27's T143 established — correctly, and against pass 23's `grep -c APPENDIX`
— that the test for a truncated licence body is the **operative close**, and
specified that close as the body ending in `limitations under the License.`

Measured today, in one run, against the canonical positive control:

| Specimen | Bytes / sha256 | Final line | Status |
|---|---|---|---|
| `apache/.github` (**positive control**) | **11,357 B / `c71d239df917`** | `   limitations under the License.` | Canonical, full appendix |
| `openownership/register-sources-bods`, `register-ingester-psc` | **11,357 B / `c71d239df917`** | same | Exact canonical, reproduced twice |
| `openownership/visualisation-tool`, `bods-dev-handbook` | **10,173 B / `a6cba85bc92e`** | **`   END OF TERMS AND CONDITIONS`** | **Appendix removed entirely — grant intact** |
| (legal 27) `borghei/AI-Skills-German-Law` `LICENSE-APACHE` | 10,731 B / `38cf854eb6d8` | `limitations under the License.` | Appendix header removed, boilerplate retained |

11,357 − 10,173 = **1,184 B**, which is the whole appendix *including* its
`APPENDIX:` header and the sample notice. ⇒ **T143's test marks the 10,173 B
variant as truncated, and it is not.** Sections 1–9 are complete and the file
ends at the formal end of the terms — which is T143's own reasoning applied one
step further: if the appendix is boilerplate and not part of the grant, then a
body that omits it *entirely* is as complete as one that omits it partially.

⇒ ***Corrected test: a complete Apache-2.0 body contains the line
`END OF TERMS AND CONDITIONS`. Everything after that marker is a template.
Accept both `END OF TERMS AND CONDITIONS` and `limitations under the License.`
as valid final lines.*** The three lengths — **11,357 / 10,731 / 10,173** — are
all valid Apache-2.0 grants and should be recognised as a known family rather
than investigated again.

### T150 — The 85★ repo on this plane is not software-licensed at all, and `NOASSERTION` was right

`openownership/data-standard` (**85★**, 427 refs, pushed 2026-11-10) is the most
starred repository on the plane. Its `LICENSE` measures **31,729 B /
`bae3fbd3b6be`** and **is not a licence**: it is a Markdown document that
**splits the grant by artefact type**.

- `## License` → `### Schema`: *"Schema contents … Copyright (C) 2016-2026 Open
  Ownership. Licensed under the Apache License, Version 2.0"*, by **incorporation
  by reference** to `apache.org/licenses/LICENSE-2.0`.
- `### Documentation`: *"Permission is granted to copy, distribute and/or modify
  this document under the terms of the **GNU Free Documentation License, Version
  1.3** … with no Invariant Sections, no Front-Cover Texts, and no Back-Cover
  Texts"*, with the GFDL text included inline (4 markers).

**Operative fact for a studio: the BODS schema is Apache-2.0 and safe to build
on; the BODS prose is GFDL-1.3 and is not.** Anyone who read the GitHub badge
and stopped would have concluded "no licence"; anyone who read only the first
section would have concluded "Apache-2.0, ship it".

⚠️ **A truncation scare I raised against myself and then disproved — recorded
because the method is the point.** The file's last line is GFDL §11's relicensing
clause, which my first look (`cut -c1-58`) showed cut mid-sentence. Read in full
it is a **complete sentence** ending `provided the MMC is eligible for
relicensing.`, and `ADDENDUM` = 0 is **expected**, because the GFDL's operative
text ends at §11 and the ADDENDUM is its how-to-apply boilerplate — the exact
distinction T149 draws for Apache. **Not truncated. My column-truncated preview
was the defect.**

**This is the fleet's third declared-partition specimen in two days**, after
legal 27's `lobojoel2003/Tenantkit` (code AGPL / content CC-BY, declared three
times in the README) and this pass's `StephenAbbott/opencheck` (**1,262 B /
`8aa4a7d8acec`**, MIT over its own source, third-party data under each source's
terms, **declared in the licence file itself** pointing at `ATTRIBUTIONS.md`).
⇒ **Legal 27's T144 generalises: partitioned grants are normal and workable when
declared in or beside the licence file. Three for three were declared.** The
audit question is not *"is the grant partitioned?"* but *"is the partition
declared, and where is the boundary?"*

### T151 — A 990 B copyleft file that is a NOTICE, not a grant — and it corrects the fleet's byte-floor rule

`openownership/lib-cove-bods` (`master`) `LICENSE` = **990 B /
`34689e350b15`**, API `NOASSERTION`. Read in full, it is the **standard AGPL-3.0
notice**: program description, *"is free software: you can redistribute it
and/or modify it under the terms of the GNU Affero General Public License …
either version 3 of the License, or (at your option) any later version"*, the
warranty disclaimer, and *"You should have received a copy … If not, see
gnu.org/licenses"*. It also carves out the BODS theme and logo. **The licence
text is absent; the grant is by incorporation by reference, and it is valid.**

Legal 27 set a floor: *a body presenting as MIT and measuring < 1,000 B is not
an MIT*, from a 3-byte file containing the word `MIT`. **This specimen is 990 B,
is under that floor, and does grant.** The difference is not length:

| Specimen | Bytes | Permission sentence? | Licence identified + version? | Grants? |
|---|---|---|---|---|
| legal 27's `tobyf99/docassemble-fairscreening` | **3 B** | No | Name only, no version | **No — a label** |
| `openownership/lib-cove-bods` | **990 B** | **Yes** | **Yes** — AGPL "version 3 … or any later" | **Yes — by reference** |

⇒ ***The byte floor is the wrong discriminator; the operative clause is. Test
for (1) a permission sentence, (2) a named licence with a version, (3) a
warranty disclaimer. Length is a screen for finding candidates, never the
verdict.*** Legal 27's 3-byte specimen failed because it had **no clause**, not
because it was short — the floor was the right alarm for the wrong reason.

⚠️ **And its upstream is worse than the downstream.**
`OpenDataServices/cove` (**46★**, 670 refs, default branch **`live`**) — the
generic CoVE tool that `lib-cove-bods` derives from — has **no licence file at
all**, proven with 5 filename variants plus a `.gitignore` = 200 control on
`live`. **The downstream ships the notice the upstream omits.** Confirms pass
23's Check B: assuming `main` here produces a confident, wrong answer twice over.

### T152 — A byte difference in a copyleft licence is NOT evidence of a modified grant: the boilerplate is designed to be edited

`stefanoamorelli/companies-house-mcp` `LICENSE` = **34,510 B /
`b71b2d2c180c`** — **13 bytes shorter** than the AGPL-3.0 body measured four
times in this pass at **34,523 B / `8486a10c4393`**. Pass 23's rule says: *for a
non-canonical count, only the diff decides.* Diffed:

```
632,633c632,633
<     <one line to give the program's name and a brief idea of what it does.>
<     Copyright (C) <year>  <name of author>
---
>     companies-house-mcp - MCP server for the companies house API
>     Copyright (C) 2025  Stefano Amorelli
```

**The entire difference is two lines inside the "How to Apply These Terms to Your
New Programs" boilerplate, where the author did exactly what the licence
instructs.** Every operative section is byte-identical.

⇒ **Confirms pass 23's diff rule with a clean *negative* specimen** — the first
one the fleet has recorded, which matters because the rule had only ever been
exercised on a genuine modification (`findatex-validator`, −89 B in §4 and §9).
⇒ ***Added rule: locate the delta relative to the end-of-grant marker.
After `END OF TERMS AND CONDITIONS` (Apache) or the "How to Apply" heading
(GPL/AGPL), the text is a fill-in template and edits are expected and harmless.
Before it, any delta is a modified grant until proved otherwise.***

🧪 **And the cross-industry reproduction, one day apart on another continent:**
the AGPL-3.0 body at **34,523 B / `8486a10c4393`** is **byte-identical to the
one legal 27 measured in `lobojoel2003/Tenantkit`** (tenant law, 2026-12-06).
The fleet's byte instrument now reproduces across industries for **Apache-2.0
(11,357 B / `c71d239df917`)**, **GPL-3.0 (35,149 B / `3972dc9744f6`)** and
**AGPL-3.0 (34,523 B / `8486a10c4393`)**.

### T153 — Inherited falsifiable prediction from pass 23: DISCHARGED, all three legs, and one leg failed

Pass 23 left a three-part prediction. Run first-hand 2026-12-06:

| Leg | Predicted | Measured today | Verdict |
|---|---|---|---|
| `CaptorAB/findatex-schemas` `LICENSE` (`master`) still **1,082 B / `ce4ae09ece0e`** with its 4 curly quotes | stable | **1,082 B / `ce4ae09ece0e`, curly-quote count 4** | ✅ **Confirmed exactly** |
| `consumer composite investments` on `search/repositories` still **0** | 0 | **0** | ✅ **Confirmed** (though the real test date is the UK mandatory date, **2027-06-08**) |
| `karlkauc/findatex-validator` `LICENSE` becomes **11,357 B / `c71d239df917`** ⇒ "the upstream issue worked and the repo becomes the plane's best asset" | conditional | **11,268 B / `5fcf4ec6c692`** — still modified, now **−89 B** from canonical | ❌ **Failed. The upstream fix did not land; the repo is still not Apache-2.0 and remains blocked** |

⇒ **The artefact-obligation rule holds for a fourth consecutive pass** (23, 24,
and legal 25–27): a legal duty with no published corpus recruits no code. And
**the inherited-prediction discipline earned its keep**: leg 3 would otherwise
have been quietly inherited as "pending upstream", when it is in fact a measured
negative that keeps a repo off the recommended list.

## Pass 25 (2026-12-06) — the crypto travel-rule trend line, and the first plane where the duty recruited good permissive code that still cannot be used alone

**Plane: the crypto travel rule** — FATF Recommendation 16 as applied to virtual
assets, the **IVMS 101** interVASP messaging standard, **Regulation (EU)
2023/1113** (the Transfer of Funds Regulation), Part 7A of the UK MLRs, and the
VASP-to-VASP messaging layer that carries originator and beneficiary data.

Virginity measured with `grep -rwFio` over **26,397 lines in 8 files before any
search**: `FATF` **0**, `VASP` **0**, `IVMS` **0**, `IVMS101` **0**, `TRISA`
**0**, `OpenVASP` **0**, `travel rule` **0**, `Recommendation 16` **0**,
`Transfer of Funds Regulation` **0**, `originator` **0**, `beneficiary` **0**,
`sunrise issue` **0**, `unhosted wallet` **0**, `self-hosted wallet` **0**,
`TFR` **0**. That a financial-services KB which has already done an AML-adjacent
beneficial-ownership plane contains **zero occurrences of `FATF`** is itself the
measurement that justified opening this plane.

**The one non-zero anchor was attributed, not resold.** `crypto-asset` returned
**4**: one is pass 17's own census line (`agents/top.md:1810`, listing
`crypto-asset reporting` 0), two are **MiCA authorisation registers** inside the
beneficial-ownership EMEA block (`intel/market.md:2186-2187`), and one is
**OECD CARF** in the AEOI table (`intel/trends.md:1906`). `MiCA` returned **5**,
of which two are that same register text and two are a **declared future hook**
(`intel/market.md:7519-7520`, "MiCA stablecoin reserve attestation"). ⚠️ **The
distinction that had to be made before opening: CARF is the *tax* reporting of
crypto and was consumed by pass 17; the travel rule is the *AML* duty to attach
originator and beneficiary identity to a transfer. Same asset class, different
instrument, different artefact.** Two candidate planes were killed by
attribution rather than assumption: **MLETR / eBL** (`MLETR` 49 — a whole pass
already audited it) and **Verification of Payee** (`VoP` 17 — already measured
and already named "the strongest EMEA opening" in `repos/foundations.md:241`).

### T154 — ★★★ The central result: the duty *did* recruit code, the code is permissive and good, and **not one piece of it can be used alone** — because the unit of compliance is a counterparty, not a file

This KB's central law, as it stood after pass 24, reads: **publication recruits
code; a duty does not** (T144), repaired by T145 into "a corpus is not a tap".
The travel rule is the sharpest available test, and it **passes the law and then
exposes what the law does not yet say.**

The duty is bilateral. IVMS 101 — the data model — **is published**, and on the
law's prediction code should therefore exist. It does: **13 permissive
repositories** on this plane, all byte-verified MIT this pass, the largest 51★,
the most active pushed **six days ago**. The law is confirmed for a **fifth
consecutive pass**.

**But every single artefact is tethered, and the tether is not the licence.**
Three structurally distinct tethers, each measured first-hand by reading the
publisher's own README:

| Repo | Licence (verified) | What is open | What gates it |
|---|---|---|---|
| `trisacrypto/envoy` | **MIT** 1,088 B | A complete, self-hostable TRISA node with a REST/JSON API over IVMS 101, speaking **both** TRISA and TRP | **Network membership.** Its README: to deploy "for travel rule compliance purposes, you'll need to start by requesting **mTLS certificates** to join the TRISA network" via the TRISA Directory. The code is yours; the *reachability* is granted |
| `sumsub/gtr-gateway` | **MIT** 1,078 B | The perimeter service only — it authenticates to the Global Travel Rule network with the VASP's own credentials, encrypts PII with the VASP's own Ed25519 key, and calls from the VASP's own IPs | **The vendor keeps the logic, and says so.** Its README: "Sumsub keeps all Travel Rule business logic — building IVMS 101 payloads, matching, rules, statuses, the dashboard." Everything else "is a pass-through" |
| `tvcuong1802/agentic-star-fatf-travel-rule-vasp-compliance-check-agent` | **MIT** | A Cat-2 agent that validates one transfer instruction against R.16 and **Japan's amended Payment Services Act**, field by field | **A proprietary runtime.** "This template does not run standalone." It requires SoftBank's **AGENTIC STAR** platform and raises `PlatformRequired` at start-up without it. There is "no fallback or degraded mode" |

⇒ ***!!! **THE REFINEMENT, AND IT GENERALISES BEYOND CRYPTO: a duty whose
discharge requires a COUNTERPARTY recruits code that is permissively licensed
and still not independently usable. The licence governs the artefact; it does
not govern the REACHABILITY of the second party, and on a bilateral duty the
reachability is the product. T144 asked whether code gets written. This plane
shows that the next question — whether written code can be USED — has a
different answer and a different cause.** For every prior plane in this KB the
compliance artefact was a FILE (a KID, a BODS record, a depositor file, an AEOI
XML). Here it is a **MESSAGE**, and a message needs someone at the other end
!!!***

**And the standard-setter has declined to close it.** FATF's own framing names
**four structural gaps** on this plane — the **sunrise issue**, **tool
interoperability**, **supervisory capacity** and **unhosted wallets** — and
**FATF's standards do not require interoperability between tools** (secondary
channel, consistent across sources). Meanwhile **10+ competing travel-rule
networks** exist and most do not talk to each other; consolidation is happening
privately instead, by **bridge** (TRP and TRISA announced interoperability in
November 2023) and by **acquisition** (VerifyVASP acquired Sygna, April 2026).
**The gap is not an implementation lag. It is a design decision, taken by the
body that wrote the duty.**

### T155 — ★★★ The revised Recommendation 16 **does not apply to crypto**, and a pass that cited it would have published the wrong instrument

FATF agreed the **revised R.16 on 12–13 June 2025**, with global implementation
expected **by the end of 2030**, and ran a draft implementation-guidance
consultation to **21 August 2026**. The trap: **FATF chose not to apply the
revised R.16 directly to crypto.** Virtual-asset obligations remain anchored in
the **Interpretative Note to Recommendation 15**, which dates to **June 2019**.

⇒ **The live crypto instrument is seven years old, and the shiny one is for
wires.** Anyone selling a "revised R.16 readiness" engagement to a VASP is
selling against a rule that does not bind it. ***!!! **This is the same failure
mode as `legal` 28's T154 (maintenance obligations sit outside Brussels II ter
and run on Regulation 4/2009): THE MOST RECENTLY AMENDED INSTRUMENT IN A FAMILY
IS NOT AUTOMATICALLY THE ONE THAT GOVERNS YOUR CASE. Second fleet occurrence,
different industry, same shape — name the instrument that binds the specific
obligation, not the one the press release is about** !!!***

### T156 — ★★★ INSTRUMENT: this KB's `fe2a9817987f` is a **word-sequence** fingerprint, not a byte fingerprint — and three word-identical MIT grants measure **exactly 1,020 B with three different sha256**

Since pass 24 this KB has printed licences as `norm 1,020 B / fe2a9817987f`.
**That pairing conflates two independent measurements, and this pass separated
them by reproducing the fingerprint from scratch.**

Taking all **13** MIT bodies on this plane and normalising as *text from
`^Permission` to end of file, blank lines dropped, trailing newline stripped*:

| Normalised sha256 | Repos | Normalised length |
|---|---|---|
| `ee796286d939` | 8 (incl. `directory`, `ivms101`, `testnet`, `gtr-gateway`, both `TravelRule/*`) | **1,020 B** |
| `f9bc2d13e4b5` | 2 (`trisa`, `envoy`) | **1,020 B** |
| `2893d14ff7bd` | 1 (`epam/openvasp-java-client`) | **1,020 B** |
| `f609c34d5674` | 2 (both `OpenVASP/*`) | 1,023 B |

**Three distinct sha256 at the identical length of 1,020 B.** The mechanism,
isolated with `cmp -l`: the differing bytes are **newline↔space swaps** (octal
`12` ↔ `40`) and **nothing else** — 4 bytes for `trisa`/`envoy`, 12 for `epam`.
The paragraphs are wrapped at different columns. A newline and a space are both
one byte, **so re-wrapping a paragraph changes every sha while preserving the
byte count exactly.**

**Then the clincher.** Collapsing every whitespace run to a single space and
trimming gives, for **all 13 of 13** files, one value: **`fe2a9817987f`** — the
exact fingerprint this KB has been printing. ⇒ **`fe2a9817987f` is the hash of
the canonical MIT WORD SEQUENCE. It was never a byte hash, and "1,020 B" is not
a property of it** (three different texts share that length; the two
word-identical `OpenVASP` files are 1,023 B).

⇒ ***!!! **THE RULE, AND IT CORRECTS THE DIRECTION THE FLEET HAS BEEN TRAVELLING:
for a licence, `sha256` OF THE RAW BYTES FINGERPRINTS THE FORMATTING, NOT THE
GRANT. A sha mismatch is NOT evidence of a modified grant, and a sha match is
not required to establish licence identity. THE ONLY SOUND TEST IS WORD-SEQUENCE
EQUALITY after whitespace collapse.** `legal` 28's T148 found the same cause
(a body "re-folded to ~78 columns") but at *different* lengths, 1,104 vs 1,105 B,
which left length looking almost-diagnostic. **The crypto plane supplies the
degenerate case that kills it outright: identical length, different sha,
identical grant.** T151/T152 of this KB ("a byte difference in a copyleft licence
is not evidence of a modified grant") are hereby **generalised from copyleft to
all licences and given their mechanism** !!!*** **Result for this plane:
13/13 grants are word-for-word canonical MIT. Zero modified grants.**

🧪 **Pre-registered falsifier:** if a future pass finds two licence files with the
same collapsed word sequence but a materially different legal effect — a grant
modified by an *added clause outside* the `Permission…SOFTWARE.` span, which this
normalisation discards — then word-sequence equality is necessary but not
sufficient, and the span must be widened. **Record it if it happens.**

### T157 — ★★ CC0-1.0 **expressly withholds patent and trademark rights**, so "more permissive than MIT" is false in exactly the dimension that costs money

`tomalaerts-dev/pacs.crypto` (**7★**, pushed 2026-10-29, the plane's attempt at
an **ISO 20022 `pacs`-shaped** message for crypto transfers) carries
**CC0-1.0**, byte-read at **7,048 B / `a2010f343487`**, verified by content
(`CC0 1.0 Universal`, 7 matches on `CC0|public domain`; `without restriction`
**0**, so it correctly fails the MIT test).

**Line 104 of that file reads: "No trademark or patent rights held by Affirmer
are waived, abandoned, surrendered, licensed or otherwise affected by this
document."** CC0 is a *copyright* dedication. It is maximally permissive on
copying and **silent-to-negative on patents**, where **Apache-2.0 grants them
expressly**.

⇒ **On a payments-messaging plane this is a real routing decision, not pedantry:
message formats and matching methods are exactly the subject matter that gets
patented.** ***!!! **Third fleet instance of the same shape — `gaming` 40 found
BSD-3-Clause-Clear "denying in writing the right that costs money", `legal` 28
found the Crown MIT under a British spelling, and here CC0 looks freer than MIT
while withholding more. THE PERMISSIVENESS ORDERING THAT STUDIOS CARRY IN THEIR
HEADS (CC0 > MIT > Apache) IS WRONG ON PATENTS, WHERE IT IS EXACTLY REVERSED:
Apache-2.0 > MIT (silent) > CC0 (expressly withheld)** !!!*** Route a
patent-exposed layer to **Apache-2.0**, and treat CC0 as suitable for
**schemas and documents**, which is what `pacs.crypto` actually is.

### T158 — ★★ Licence hygiene stated for **whole organisations with no 100-cut**, for the first time in this fleet — and the **standards body is the worst of the four**

Every prior fleet hygiene figure carried the caveat that `search/repositories`
truncates `items` at 100, so the percentage described the *sample served*
(`legal` 28's T151: four orgs, all cut). **On this plane all four owners are
small enough that `total_count == items|length` exactly, so these are TRUE
organisation percentages.**

| Owner | Repos (`total_count` = `items`) | Licensed (non-null, non-`NOASSERTION`) | Most active | Top ★ |
|---|---|---|---|---|
| `trisacrypto` | **11 = 11** | **10/11 (91%)** | `envoy` 2026-11-30 | `trisa` 51★ |
| `Global-Travel-Rule` | **7 = 7** | **7/7 (100%)** | `IVMS101-Protocols` 2026-11-12 | `pii-matching-tools` 3★ |
| `TravelRule` | **4 = 4** | **4/4 (100%)** | `Screening-service` 2026-09-16 | all 0★ |
| `OpenVASP` | **4 = 4** | **2/4 (50%)** | `ovips` 2024-01-15 | 5★ ×2 |

⇒ **`OpenVASP` — the association that authored the specification and that, per a
press release roughly two months before this pass, now owns and stewards the
TRISA Envoy codebase — has the lowest licence hygiene of the four and the
stalest repository: `openvasp-specification` was last pushed 2020-06-08, over
six years ago, while the code it stewards (`envoy`) was pushed 2026-11-30.**
**The specification is frozen and the implementation is alive.** That inverts
the shape this KB recorded for BODS in pass 24 (standard outlived the register):
here the **register/implementation has outlived the standard's upkeep**. It also
refines `legal` 28's T151, which concluded that hygiene tracks "looking like a
publisher that is accountable": **an accountable standards body is not
automatically a tidy code publisher, because the two activities have different
owners inside it.**

### T159 — Farm detector **3/3 positive**, second fleet positive, and it is again a **sliced commercial catalogue** — this time measured with **no 100-cut at all**

Run blind on `tvcuong1802` per the inherited method (**owner repo count +
`created_at` clustering + `size` band, never ★ and never licence**):

- repos: **88**, and `total_count` **88** `== items|length` **88** ⇒ **the full
  universe is served; no truncation, so the count is exact** (this is what
  `legal` 28's T155 demanded after pass 25 of that KB published a query count as
  an owner count against a cut-off 176);
- `created_at` clustering: **80 of 88 created on a single day** (2026-09-25),
  plus 7 on 2026-09-21 and 1 on 2026-09-24 ⇒ **88/88 inside five days**;
- `size` band: **109–432 KB, 88/88 under 1,200 KB**.

**3/3.** And per T156 of `legal` 28, a 3/3 **obliges opening the rows**, where ★
and licence — which the detector ignores on purpose — become the disambiguating
evidence: **all MIT, all 0★**, and the README identifies the repo as
**`FIN-C2-041`**, "Category: Cat 2", "Industry: FIN" — a numbered template from
a vendor catalogue for SoftBank's AGENTIC STAR platform.

⇒ **Not a reputation farm. A commercial catalogue published mechanically, one
repo per catalogue entry.** Second fleet positive, second time the cause is a
catalogue rather than a farm. ***!!! **The detector's two known causes now have
two confirmed instances each in different industries, and the inherited rule
holds unchanged: THE DETECTOR DETECTS MECHANICAL PUBLICATION, WHICH IS NOT AN
ACCUSATION. Report it as mechanical publication; never as fraud** !!!*** The
`legal` instance (`DerechoVirtual`, 176 repos) was a **catalogue of proprietary
documents**; this one is a **catalogue of MIT-licensed agents that cannot run
off-platform** — so the catalogue shape is independent of the licence, which is
the point T154 makes above.

### T160 — 🔴 The inherited FINOS item, **discharged**: the 64% figure is unverifiable in this session, the cause is named, and it is a **configuration item, not a research defect**

Carried to `financial` across several fleet passes: *"the FINOS report
(withdrawn, with figures, host not resolvable)"*, against
`agents/trending.md:883`, which states **"FINOS/LF's 2026 survey reports 64% of
respondents at organisations already running agentic AI in production."**

Measured this pass, with **one** `WebFetch` per host rather than accumulated
`curl` `000`s (the discipline T152 of this KB demanded):

- `www.finos.org` ⇒ **`getaddrinfo ENOTFOUND`**, with the error stating
  explicitly that the host is **outside the session's allowed network domains**;
- `www.linuxfoundation.org` ⇒ **`getaddrinfo ENOTFOUND`**, identically.

⇒ **T152 is confirmed a second time, in a second industry, against two
different hosts.** Two hosts, one named cause, and **probing stopped there** —
there is nothing to retry, and "primary source not read" means **"blocked by
this session's network policy"**, not "unavailable to the world". A run under a
different policy closes this with no further research.

**On the 64% itself, the honest finding is a conflation risk, not a number.**
There are **two distinct 2026 FINOS/LF publications**: the **2026 State of Open
Source in Financial Services survey** (FINOS + LF Research with GitHub, Scott
Logic and BrightQuery), whose fielding is dated **25 June 2026** and whose
results were to be "unveiled first at OSFF New York"; and a **separate** report
synthesising a **June 2026 London summit** of executives, regulators and
security experts. **No accessible channel this pass carried a 64%
production-adoption figure from either.** ⇒ **The figure is recorded as
`[UNVERIFIED — host blocked by session policy; two candidate publications, 64%
not located in either]`. It is NOT withdrawn-as-fact: I could not confirm
withdrawal either.** The KB's own counter-measurement beside it (seven MIT
repositories on open-finance rails, largest 336★) **was measured here and stands
on its own**, which is why the paragraph it supports survives unharmed.

### T161 — The four mandated regional searches returned **generic AI adoption for a third consecutive fleet pass**, and the recipe that rescues them is confirmed again

`AI financial {region} 2026 adoption regulation players`, run once per region,
returned the **same cross-regional survey set in all four**: CCAF/Cambridge
April 2026 (**81%** adopting at some level, **40%** advanced industry vs **20%**
regulators, fintechs **47%** vs incumbents **30%**, 628 institutions across 151
jurisdictions, data privacy top risk at **73%**, value hard to measure for
**55%** industry / **63%** regulators / **76%** of large FIs), Deloitte March
2026 (**21%** at least moderate agentic adoption), AWS/Celent (**67%** of banks
planning customer-facing genAI in 2026), and for LATAM the Finnovista/Finnosummit
Mexico figure (**77%** in 2026, up from **60%** in 2025; Colombia **66%** in
2025) plus the **Evident AI Index LATAM**, launched July 2026 over 20 banks.

**None of it is this plane.** ⇒ **Third consecutive confirmation (legal 27,
legal 28, financial 25): the regional pass is rescued by NAMING THE INSTRUMENT
— R.15 INR, Regulation 2023/1113, Part 7A MLR, BCB Res. 519/520/521, FINTRAC's
CAD 1,000, Korea's August 2026 amendment — not by naming the industry.** Those
instrument-named searches produced every regional finding in `intel/market.md`
this pass; the industry-named ones produced none. **Do not recycle these
adoption percentages as new findings** — they are retained above only as the
labelled control group they are.

### T162 — 🥇 The plane's two anchor tokens are colonised by **two unrelated technical fields**, and one of them is a 1990s physics package

Censusing GitHub by the plane's *popular* names returns almost nothing from the
plane:

| Query | `total_count` | What the top rows actually are |
|---|---|---|
| `travel rule mcp` | **27** | **Tourism.** Hotel-booking and trip-planner MCP servers (`Dida-Hotel-MCP-Global`, `adelaidasofia/travel-mcp`, `arrivia-mcp-travel-recommendations`). Zero on the AML rule |
| `vasp mcp server` | **3** | **Computational chemistry.** `VASP` is the **Vienna Ab initio Simulation Package**, a DFT code: `dft-autopilot-mcp` ("Quantum ESPRESSO / VASP / Gaussian"), `NabKh/vasp-mcp` ("check VASP inputs before you submit"), `qvasp-skill` |
| `trisa` | **570** | Mostly noise — `trisano` (public health), `TriSAT`, `TriSafe`, `trisa-cafe`, `TriSage`. The real estate is **11 repos under one owner** |
| `ivms101` | **12** | **The plane.** Precise, tiny, and almost entirely real |

⇒ **The acronym `VASP` — the single most important term in this regulation —
was taken decades ago by a physics code, and `travel rule` reads as tourism to
every general-purpose search channel.** ***!!! **Fifth homonym source this KB has
catalogued, and the inherited inverse law is confirmed again: TERMINOLOGICAL
PRECISION AND TOKEN VOLUME ARE INVERSELY RELATED. Census with the name of the
INSTRUMENT (`IVMS101`, 12 hits, nearly all real), never with the name of the
duty. And note the asymmetry with `legal` 28's T146: there the precise term
returned 9 and the popular one 6,864 of the WRONG DOMAIN; here the popular term
returns the wrong INDUSTRY ENTIRELY (tourism), which is harder to notice because
the rows look plausible until you read them** !!!*** This is also why a web
search for "open source travel rule" is near-useless and the API census was
indispensable.

### T163 — ★★★ The agent tier forms on the **unilateral** control and not on the **bilateral** one — T154 confirmed from the supply side

The travel rule needs **two** controls: screen the parties (unilateral, against
*published* lists) and transmit the data to the counterparty (bilateral, over a
*network*). **The agent supply splits cleanly along that line.**

**Travel-rule *messaging* agents found: exactly one**, and it is the
platform-locked `agentic-star` template of T154. **Screening agents, by
contrast, are plentiful, permissive and current** — `sanctions screening mcp`
returns **79**, with `cyanheads/sanctions-screening-mcp-server` (**Apache-2.0**,
4★, 2026-11-26, OFAC + EU + UK + UN consolidated lists) and
`mambalabsdev/mcp-sanctions-list-screening` (**MIT**, pushed **2026-12-04**,
two days before this pass) at the front.

⇒ ***!!! **THE AGENT LAYER FORMS WHERE THE TASK IS UNILATERAL AND THE REFERENCE
DATA IS PUBLISHED. It does not form where the task requires a reachable
counterparty — not because the problem is harder to code, but because a
developer can TEST a screening agent alone and CANNOT test a messaging agent
alone.** The testability of the control, not its difficulty, predicts whether an
agent gets written. This is the supply-side mechanism behind T154, and it is the
most actionable sentence in this pass: **it tells a studio which half of a
bilateral duty it can build speculatively and which half it must sell as an
integration** !!!*** It also explains, retrospectively, why pass 24's seven
agents all wrapped registers that **publish in bulk**: same cause, measured on a
different plane.

### T164 — ★★ INSTRUMENT: for Apache-2.0 the word-sequence test **must exclude the appendix placeholder**, because the appendix is *designed* to be edited

`cyanheads/sanctions-screening-mcp-server` carries Apache-2.0 at **11,317 B /
`7915fc5b0477`** — **40 bytes short** of the canonical **11,357 B /
`c71d239df917`** that `Lazy-Jack-Ltd/OpenKYCAML` matches exactly. Byte-level
`diff` isolates **three** differences and no others:

1. the title line **de-indented** (`                                  Apache License` → `Apache License`), −34 B;
2. **the appendix placeholder filled in as the licence instructs** — `Copyright [yyyy] [name of copyright owner]` → `Copyright 2026 Casey Hand @cyanheads`, −6 B;
3. **no trailing newline**, −1 B.

**The grant body is untouched; `APPENDIX` = 1 in both.** ⇒ **The deviation is
evidence of *correct* use, not modification** — which is T152 of this KB
("the boilerplate is designed to be edited") now demonstrated on **Apache**
rather than copyleft, with the byte arithmetic closed.

⚠️ **And the operational catch for T156's method:** my MIT normalisation spans
`^Permission` → end of file, which **does not exist in Apache-2.0**. Applied to
an Apache file it returns the **empty string**, whose sha256 begins
**`e3b0c44298fc`** — exactly the sentinel the inherited instrument list says to
check for. **It fired correctly here and told me the test did not apply.**
⇒ **Two separate normalisations are required: `^Permission`→EOF for MIT, and
whole-file-minus-the-appendix-placeholder for Apache.** A single whole-file
collapse makes every correctly-used Apache file mismatch every other one
(`0ffddef9e48f` vs `a0fe99c98bb9` here), which would misreport honest repos as
deviant. **Never run the MIT recipe on an Apache file and read the mismatch as a
finding — read it as the wrong test.**

### T165 — The right way to COUNT licence opinions differs by owner, measured on three owners in one plane

Applying `legal` 28's T155 rule (N repos sharing one licence `sha256` are **one**
opinion) to the three multi-repo owners here gives two opposite answers:
`Global-Travel-Rule` ships **one** file across **4** repos (**1,075 B /
`827abb5711e4`** ×4) and `TravelRule` ships **one** across its **3** MIT repos
(**1,067 B / `5fb3d1a28d74`** ×3), while `trisacrypto` has **five distinct
files in five repos** (`4e20b717d4b0`, `1552af3fb786`, `564976e4a5b2`,
`f0a5f99609f6`, `735a0310dd50`), differing by copyright year (2021 / 2024 /
2026) and holder string (`TRISA` vs `trisacrypto`).

⇒ **Both inherited rules are needed and they pull in opposite directions:
GROUP BY `sha256` when you are counting how many licensing *decisions* exist,
and PROBE EVERY REPO when you are establishing what a *given* repo grants.**
`trisacrypto` is the counter-example that forbids sampling one repo per
organisation; `Global-Travel-Rule` is the one that forbids reporting four
clones as four decisions. **An auditor who does only one of the two will be
wrong in one direction or the other on this plane.**

## Pass 26 (2026-12-07) — the accessibility-as-a-financial-duty trend line, and the duty that binds while its measuring stick does not

**Plane: digital accessibility as a financial-services obligation** — the
European Accessibility Act (**Directive (EU) 2019/882**), whose Annex I reaches
**consumer banking services** and **self-service terminals (ATMs and payment
terminals)**, the harmonised standard **EN 301 549**, and the national
instruments that sit beside them: Germany's **BFSG**, Argentina's **BCRA
Comunicación "A" 7517/2022**, US **ADA Title III**, Brazil's **e-MAG**,
Colombia's **Resolución MinTIC 1519/2020**, Japan's **JIS X 8341-3** and
Korea's **KWCAG 2.1**.

Chosen by a **24-term census over 27,610 lines before any search**, and the
census is the justification: `WCAG` **0**, `EN 301 549` **0**, `axe-core` **0**,
`axe` **0**, `pa11y` **0**, `ATM` **0**, `ATMs` **0**, `self-service terminal`
**0**, `screen reader` **0**, `a11y` **0**, `assistive technology` **0**,
`2019/882` **0**, `Directive (EU) 2019/882` **0**, `EAA` **0**, `European
Accessibility Act` **0**, `VPAT` **0**, `accessibility conformance` **0**,
`eMAG` **0**, `JIS X 8341` **0**, `disabilities` **0**. **A financial KB of
27,610 lines that has already worked beneficial ownership, AEOI/CARF, MiCA
registers, dormant accounts, Islamic finance and the crypto travel rule
contained not one occurrence of `WCAG` — while the EAA has bound consumer
banking services since 28 June 2025.**

The five non-zero anchors were **attributed, not assumed**: `accessibility`
**5**, `Section 508` **2**, `ADA` **1**, `Title II` **1**, `disability` **1**.
Four of the five are incidental residue of **pass 18's government-GitHub-org
sweep** (`SSAgov`'s `ANDI` tool at 410★, the `dwp` org, an
`accessibility-manual`) and one is a stray row in
`repos/foundations.md:631` about mortality tables. **The fifth is the important
one and it is a cross-KB reference, not a financial finding:**
`intel/trends.md:1190` records that **technology pass 13** found ADA Title II
pushed to **2027-04-26 / 2028-04-26**. See **T176** — those dates do not
transfer to banks, and reusing them would have been this pass's cheapest
available error.

### T166 — The duty is in force and the measuring stick is not: a binding obligation on consumer banking with no presumption-of-conformity route

**This is the headline and it is a conjunction of two dated facts that point in
opposite directions.** The EAA's obligations have applied since **28 June
2025** — there is no general grace period for consumer banking and payment
services, only narrow transition arrangements for existing terminals and
contracts. But **no harmonised standard appears to have been cited in the
Official Journal under the EAA**: one advisory source reports that as of
**mid-August 2026** no harmonised standard had been cited under 2019/882 at
all, and a second reports a **EUR-Lex search in mid-September 2026** finding no
citation of the current standard version.

The standard itself moved while the citation did not. **EN 301 549 v4.1.1 was
published on 2 September 2026** by ETSI/CEN/CENELEC and takes the web
requirements to **WCAG 2.2**; the previously cited **v3.2.1 (2021)** rests on
**WCAG 2.1**. Expected citation dates **conflict and are left unreconciled
here: ~30 November 2026** (one advisory) versus **22 January 2027** (Deque,
in a post updated after original release). And the neighbouring instrument
diverges: the **Web Accessibility Directive (2016/2102)** citation still points
at **v3.2.1** until the Commission's implementing decision is updated — so one
directive's cited version is not the other's.

==> ***!!! **A supplier cannot discharge an EAA conformance claim by pointing at
a harmonised standard, because for this duty there is (on the evidence
available through this session's channels) no cited one to point at. Conformity
has to be argued directly against the Annex I functional requirements, and the
WCAG version is a CHOICE THE SUPPLIER MUST DEFEND rather than a citation it can
inherit.** For a studio this inverts the usual deliverable: the artefact of
value is not a passing scan, it is a **reasoned functional-requirement
register** that survives a regulator asking "against what?"** !!!***

🔴 **And this is the same failure mode as `T155`, third occurrence in the fleet
and the sharpest form yet.** T155: FATF's revised R.16 is not the instrument
that governs crypto. `legal` 28: maintenance is outside Brussels II ter. Here:
**the most recently PUBLISHED version of a standard is not the one that confers
conformity, and the version that does confer it under a neighbouring directive
does not confer it under yours.** T155 was about picking the wrong instrument
from a family; this is about picking the wrong *version* of the right
instrument — and the newest version is the wrong answer both times.

### T167 — The T156 falsifier fired, in the mirror direction: different word sequence, identical grant — and the fix is to scope the test to the grant body

**Pass 25 pre-registered a falsifier for T156** ("if two files share a word
sequence but differ in legal effect, word-equality is necessary but not
sufficient"). **It fired this pass, but in the direction T156 did not
anticipate: different word sequence, identical legal effect.** Three
Apache-2.0 bodies, byte-read:

| File | Raw bytes | Raw `sha256` | Whole-file word-seq | Grant-body word-seq |
|---|---|---|---|---|
| `GoogleChrome/lighthouse` | 11,358 B | `cfc7749b96f6` | `0ffddef9e48f` | **`59d8f0ba87ad`** |
| `ginader/born-accessible-ui` | 11,358 B | `cfc7749b96f6` | `0ffddef9e48f` | **`59d8f0ba87ad`** |
| `IBMa/equal-access` | 11,362 B | `9da592e47301` | `cd24bf350766` | **`59d8f0ba87ad`** |

**Three byte counts, two raw hashes, two whole-file word hashes — and ONE
grant-body hash across all three: `59d8f0ba87ad`, 1,413 words.** `diff` isolates
IBM's deviations and there are exactly four: a leading blank line removed
(**−1 B**), the boilerplate instruction `"[]"` changed to `"{}"` (**0 B**), the
placeholder filled as the licence directs — `Copyright [yyyy] [name of
copyright owner]` → `Copyright 2020 International Business Machines`
(**+4 B**) — and a trailing blank line added (**+1 B**). **−1 + 0 + 4 + 1 = +4,
exactly the measured delta. The arithmetic closes.**

==> ***!!! **THE CORRECTED RULE, SUPERSEDING THE NAIVE READING OF T156: for
Apache-2.0 the word-sequence test MUST be scoped to the grant body — everything
before `APPENDIX` — because the appendix contains BOTH a placeholder the licence
instructs you to fill AND instructional prose that implementers demonstrably
alter. Whole-file word equality is SUFFICIENT for grant identity but NOT
NECESSARY. T164 said "exclude the placeholder"; that is too narrow — IBM also
edited the instruction text around it, and only dropping the whole appendix
restores identity.** !!!***

⚠️ **And this corrects an anchor this KB has been printing.** Pass 25 recorded
canonical Apache-2.0 as **11,357 B / `c71d239df917`**. I measure **11,358 B /
`cfc7749b96f6`** on two independent repos. The difference is **exactly the final
newline**: `wc -c` minus one is 11,357, and the last byte is `0a`. **Neither
figure is wrong and neither is "the" canonical length — they are the
with-newline and without-newline variants of the same grant.** Record both or
record neither; T156's warning against printing a length as if it were a
property of the text now has a second, concrete instance inside this KB's own
published anchors.

### T168 — The wrapper is MIT and the engine is copyleft: two independent instances in one plane, and it decides what a studio can ship

**The permissive layer on this plane is real but it is a GLUE layer.** Byte-read:

- **`dequelabs/axe-core`** — **MPL-2.0**, 15,921 B / `af175b9d96ee`, **7,991★**,
  pushed 2026-12-07. The detection engine behind most of the agent layer.
- **`pa11y/pa11y`** — **LGPL-3.0**, 7,651 B / `da7eabb7bafd`, **4,610★**.
- **`priyankark/a11y-mcp`** — **MPL-2.0**, 16,725 B / `1f256ecad192`. An MCP
  server whose own description says it audits "using axe" — **copyleft wrapper
  over copyleft engine**, at least consistent.
- **`veraPDF/veraPDF-library`** — **GPL-3.0**, 354★, the PDF/A + PDF/UA
  validator — **while `veraPDF/veraPDF-rest` is MIT**, 30★.

==> ***!!! **TWO INDEPENDENT PROJECT FAMILIES, SAME SHAPE: the permissive
licence sits on the REST wrapper or the agent skill, and the thing that actually
decides whether a control passed is MPL-2.0, LGPL-3.0 or GPL-3.0. An ingestor
that records the licence of the repo it found will record MIT and be wrong about
the deliverable, because the MIT governs the glue and not the detector.
GENERALISATION: on any plane where the valuable artefact is a RULE ENGINE,
expect the engine to be copyleft and the integration to be permissive — the
permissive licence is on the part that is cheap to rewrite.** !!!***

🟢 **And the actionable half: permissive detectors DO exist and a studio should
route to them deliberately.** **`GoogleChrome/lighthouse`** (Apache-2.0,
11,358 B, **31,332★**) and **`IBMa/equal-access`** (Apache-2.0, 11,362 B, 789★,
placeholder filled by IBM in 2020) are both real, maintained, permissive
engines; **`microsoft/accessibility-insights-web`** is **MIT** (1,092 B /
`46fd53997e81`, `without restriction` = 1, 964★) despite opening with a
Microsoft copyright preamble rather than the bare MIT header. **Three permissive
engines, byte-verified. The copyleft route is a choice, not a necessity.**

### T169 — The most popular artefact on the plane is the one a consultancy may not bill against

**`ctoldigital/axuse`** — **819★**, pushed 2026-11-03, described as
"accessibility-first browser & computer use for AI agents — one MCP server for
every harness". The GitHub API reports **`NOASSERTION`**. The file, read by
bytes (**4,666 B / `1745b3b09051`**), is **PolyForm Noncommercial License
1.0.0**, preceded by a `Required Notice: Copyright CTOL Digital Solutions`.

**It is the highest-starred accessibility-for-agents MCP server found this pass,
and its licence permits only noncommercial purposes.** For Globant AI Studios
that is dispositive: it cannot go into a client engagement. **Catalogue, never
derive.**

⚠️ **`PolyForm` and `Noncommercial` were both at ZERO in this KB before this
pass** (censused: `PolyForm` 0, `Noncommercial` 0) — so this is a **new licence
form for financial-kb**, joining MPL-2.0 (74 prior refs), LGPL (39) and GPL-3.0
(108), all of which this KB already knew. **The source-available noncommercial
grant is the form a star-ranked shortlist will surface first and a licence
filter keyed to SPDX identifiers will mislabel as "unlicensed".**

### T170 — `NOASSERTION` is uninformative in BOTH directions, and this pass supplies the missing half

**`w3c/wcag`** — 1,540★, pushed 2026-12-07, the repository of the normative
criteria themselves. Its `LICENSE.md` is **155 bytes** (`7a3ad7d36b88`) and is
read here **in full**:

> All documents in this Repository are licensed by contributors
> under the
> [W3C Document License](https://www.w3.org/Consortium/Legal/copyright-documents).

**It is a POINTER, not a grant.** There is no licence text in the file to read,
only an external reference — and the W3C Document License is not a permissive
software licence. The API's `NOASSERTION` is **correct** here.

==> ***!!! **Pass 25 (and pass 5 before it) established that an automatic
`NOASSERTION` filter discards usable MIT repos — `Emet-afik/jewish-legal-
assistant` was integral MIT degraded by a second copyright line. This pass
supplies the symmetric case: `NOASSERTION` that is RIGHT, over a 155-byte
pointer, on the most important repository in the plane. CONCLUSION:
`NOASSERTION` carries no information in either direction. It is not a
false-negative signal to be corrected for, it is NOISE. THE FILE SETTLES IT,
AND NOTHING ELSE DOES — including the inherited instinct to distrust the API in
one particular direction.** !!!***

⚠️ **Operational consequence for this plane: the success criteria a studio
tests against are themselves not permissively licensed.** The rules are free to
read and apply; the *text* is not free to redistribute as your own artefact.
Cite the criteria; do not ship the spec prose in a deliverable.

### T171 — T163 confirmed at the opposite extreme of the same axis: 826 against 1

Pass 25's **T163** proposed that an agent layer forms where the task is
**unilateral** and the reference data is **published**, because a developer can
test a unilateral control alone. It measured the thin end: **one**
travel-rule messaging agent, against **79** sanctions-screening repos.

**This plane is the thick end of the same axis, and the ratio is brutal.**
Accessibility conformance is maximally unilateral — you test your own property,
against criteria published for free by the W3C, with no counterparty to
provision and no credential to obtain. Measured by `search/repositories`:

| Query | `total_count` |
|---|---|
| `accessibility mcp server` | **826** |
| `wcag mcp` | **298** |
| `a11y agent` | **404** |
| `axe-core accessibility agent` | **86** |
| travel-rule messaging agents (pass 25) | **1** |

==> **826 : 1 across two planes of the same industry, and the discriminator is
neither market size nor regulatory pressure — the travel rule carries criminal
AML exposure and accessibility mostly carries administrative fines. It is
TESTABILITY. A control a lone developer can run to completion on a laptop gets
an agent layer; a control requiring a willing second party gets one repo.**
T163 is now measured at both ends and holds at both.

### T172 — But abundance does not discharge the duty: the coverage figures conflict irreconcilably, and the most-quoted one answers a different question

**The 826 repos cannot certify compliance, and the literature does not agree on
how far they get.** Collected this pass, **left as a range and NOT averaged**:

| Claim | Figure | What it actually measures |
|---|---|---|
| Deque (2021), own audit data | **~57%** | share of issues **by volume** |
| Secondary summary, WCAG 2.1 AA | **15 of 50 ≈ 30%** | share of **criteria** |
| W3C task force figure, as cited | **17 of 55 = 31%** | share of **criteria** (2.2 A/AA) |
| Vendor analysis | **7 of 55 = 13%** high-accuracy, 25 more partial | share of **criteria** |
| Older academic work | **~one sixth**; WAVE 13 of 86 | share of **criteria** |
| ScienceDirect (2026) | **axe-core and Pa11y "100.0%" of 39 criteria** | conflicts with all of the above; method unchecked |

==> ***!!! **THE TWO MOST-QUOTED NUMBERS ANSWER DIFFERENT QUESTIONS AND THE
INDUSTRY QUOTES THE WRONG ONE. "57%" is share of issues by VOLUME and is
acknowledged to be dominated by colour contrast, which automation detects at
near-perfect accuracy. A COMPLIANCE claim is a statement about CRITERIA, and the
criteria figures cluster at 13–31%. A studio that reports "57% automated
coverage" to a bank's compliance function has substituted a QA metric for a
legal one.** !!!*** ⚠️ **The 2026 "100.0%" claim is irreconcilable with every
other figure here and its method was not verified through this session's
channels — it is recorded as a conflict, not adopted, and nothing in this KB
should be built on it.**

**Combined with T166 this is the plane's commercial thesis:** the duty binds,
the harmonised standard is uncited, the automated layer covers at best a third
of the criteria, and therefore **the scarce deliverable is documented human
judgement — which is exactly what a studio sells and exactly what the 826 repos
do not contain.**

### T173 — Instrument defect: the inherited liveness probe returns a universal false negative, and the block-failure rule caught it

**The inherited instrument list prescribes `git ls-remote --exit-code -h` as the
existence test.** Run in that exact form against 16 slugs it reported
**16/16 DEAD** — including repos whose `LICENSE` I had just downloaded with HTTP
200 in the preceding command.

**The probe was wrong, not the world.** `-h` restricts the listing to *heads*,
so `git ls-remote --exit-code -h <url> HEAD` asks for a branch literally named
`HEAD`, which never exists; the command exits non-zero for every live
repository. Dropping `-h` — **`git ls-remote --exit-code <url> HEAD`** — returns
**16/16 LIVE** with HEAD SHAs, and both negative controls
(`dequelabs/axe-core-nosuchrepo`, `thisorgdoesnotexist12345/nope`) correctly
report DEAD.

==> ⚠️⚠️ **`legal` 29 recorded this rule after an 18/18 block failure of a raw
probe: WHEN A PROBE FAILS IN A BLOCK, THE FIRST HYPOTHESIS IS THE PROBE. It
fired again here, in a different instrument, two passes later, and it saved the
pass — a 16/16 DEAD reading would have deleted every finding above.** The
correction is to the instrument list itself: **use `git ls-remote --exit-code
<url> HEAD`, never with `-h`, and always with a known-good/known-bad pair.**
Pass 25 reported 28/28 live by this instrument, which means **pass 25 did not
run the form its own notes prescribe** — the discrepancy is recorded, not
resolved.

### T174 — LATAM is the only region whose FINANCIAL regulator imposes accessibility directly, it did so three years before the EAA, and this restores the pattern pass 25 found broken

**Argentina: BCRA Comunicación "A" 7517/2022**, issued **26 May 2022**,
published in the Boletín Oficial **30 May 2022**, folded into the **PUSF**
(Protección de los Usuarios de Servicios Financieros) rules. Its operative
requirements, as surfaced through official channels (`bcra.gob.ar`,
`argentina.gob.ar/normativa`, `boletinoficial.gob.ar`):

- **text-to-speech readers in home banking and mobile banking**, with a comment
  to the norm setting **180 calendar days** from 26 May 2022;
- **web accessibility per ONTI Disposición N° 6/19** — a **national** technical
  reference, *not* WCAG by name and *not* EN 301 549;
- **audio output on ATMs**;
- **staff training in disability perspective and Lengua de Señas Argentina**;
- distribution of service points for maximum coverage.

==> ***!!! **OF EVERY INSTRUMENT MEASURED THIS PASS, THIS IS THE ONLY ONE ISSUED
BY A FINANCIAL REGULATOR TO SUPERVISED FINANCIAL ENTITIES. The EAA is
horizontal consumer-protection law that happens to name banking; the BFSG is
its German transposition; ADA Title III is general civil-rights law. Argentina's
central bank legislated accessibility AS PRUDENTIAL CONDUCT REGULATION, inside
the user-protection rulebook, with a 180-day clock, THREE YEARS BEFORE THE EAA
APPLIED.** For a studio this changes the buyer: in EMEA accessibility is sold to
legal and digital; in Argentina it is **examinable by the supervisor**, which is
a different budget and a different urgency.** !!!***

🟢 **And it restores a pattern pass 25 declared broken.** Pass 24 and `legal` 28
found "LATAM ahead in the norm, behind in the code"; pass 25 explicitly failed
to replicate it on the travel rule and concluded the finding was
**plane-specific, not regional**. **This plane reproduces it exactly** — and in
doing so *confirms pass 25's conclusion rather than contradicting it*: the
pattern is a property of planes where the duty is cheap to legislate and
expensive to tool, and accessibility is the purest such plane yet measured.

### T175 — The LATAM code layer, measured rather than assumed, and it is the thinnest of any region on this plane

**Searched in Portuguese and Spanish, not only English** — the recipe pass 25
declared it had failed to apply to Japan:

| Query | `total_count` | Best row |
|---|---|---|
| `acessibilidade WCAG ferramenta` | **10** | `GuiaAcesso/...-Plataforma-VIA` — **3★**, NOASSERTION |
| `accesibilidad web herramienta WCAG` | **5** | `manuelfernandezdg/accesibilidadColor` — **2★**, MIT |
| `eMAG acessibilidade governo` | **5** | `lucasm/barra-acessibilidade-emag` — **4★**, MIT, **pushed 2021-08-12** |
| `accessibility mcp server` (English) | **826** | — |

==> **The highest-starred Brazilian e-MAG asset found is a 4★ accessibility bar
last touched in August 2021 — more than five years stale — and the rest of the
pt/es layer is 0–3★ coursework.** `10 + 5 + 5 = 20` rows in the two regional
languages against **826** in English.

⚠️ **THIS IS A DECLARED GAP, NOT A SILENCE, AND IT IS THE COMMERCIAL OPENING OF
THE PASS: the region with the only supervisor-enforced accessibility mandate
(T174) has essentially no open-source conformance layer in its own languages.**
The honest read is that a studio serving Argentine or Brazilian banks must
bring Apache-2.0 engines from the English-language ecosystem and supply the
**national** reference mapping (ONTI 6/19, e-MAG, NTC 5854) itself — **there is
nothing to fork.**

### T176 — The cross-KB reuse hazard that this pass nearly committed: the fleet's ADA Title II dates do not apply to banks

`intel/trends.md:1190` records **technology pass 13**'s finding that ADA Title
II was pushed to **2027-04-26 / 2028-04-26**. **Those dates are real and they
are irrelevant to this industry.** ADA **Title II** binds **state and local
government entities**; its April 2024 DOJ rule sets **WCAG 2.1 AA** for them.
**Banks and insurance offices are places of public accommodation under Title
III**, for which **the DOJ has issued no web accessibility regulation at all** —
so there is **no federal deadline and no federal technical standard** for a US
bank's website.

==> ***!!! **A sibling KB's correctly-researched date, carried across an industry
boundary, becomes wrong data — because the two titles of the same statute bind
different parties. THE CITATION WAS SOUND AND THE TRANSFER WOULD HAVE BEEN
FALSE. Before reusing a fleet cross-reference, check that the OBLIGED PARTY in
the source KB is the obliged party in yours.** This is the mirror of pass 25's
`Pattern 125` trap: there the cross-reference broke a counter, here it would
have broken a fact.** !!!***

⚠️ **What a US bank actually faces is litigation volume, and the figures
conflict beyond reconciliation — recorded as a RANGE, never a point:** **5,114**
web-accessibility ADA suits in 2025 (one source), **>4,600** in 2025 (another),
**3,117** federal web suits in 2025 **up 27%** (attributed to Seyfarth). A
claimed **+37% in Q1 2026** and "financial institutions the fastest-growing
defendant segment" **could not be verified and sits uneasily** with another
source putting financial services at **~6%** of all ADA website suits. **Vendors
routinely offer the Title II rule's WCAG 2.1 AA as the de facto Title III
standard of care; that is a VENDOR CHARACTERISATION, not a holding, and this KB
records it as such.**

### T177 — EMEA enforcement has started and the Commission is prosecuting the transposition, not just the banks

**Germany (BFSG, the EAA transposition).** Fine ceilings cited at **€100,000**
(§37 BFSG, certain violations) and **€10,000** for others. An enforcement
strategy was published **29 January 2026** and **first formal administrative
fine proceedings began in Q1 2026** — yet as of **August 2026** one source
reports **no published German court decision on the BFSG and no publicly
documented individual fine**. ⚠️ **The enforcing authority is in CONFLICT across
sources — the **MLBF**, a joint body of the 16 Länder seated in Magdeburg,
versus **BAFA** as unified market-surveillance authority. LEFT UNRESOLVED; do
not name a single authority to a client.** A single-source claim worth testing:
a **2025–2026 market-surveillance work plan prioritising consumer banking**
specifically — banking-app accessibility, online-banking checkout, and **ATM and
self-service terminal conformance**.

🔴 **And the fact that reframes the region: the European Commission sent Germany
a REASONED OPINION in March 2026 over incomplete transposition of Directive
(EU) 2019/882.** ==> **The EU's largest banking market is itself an
infringement respondent on this directive. The regulatory risk is not only
"will my bank be fined" but "will the national rule I am building against
change under me" — which argues for conforming to the directive's Annex I
functional requirements rather than to a national checklist.**

**Netherlands:** the **AFM** — a *financial* regulator — has run an
investigation into banking services since **April 2026**, with the **ACM**
expecting formal enforcement in **H2 2026**. **This is the second financial
supervisor on the plane after Argentina's BCRA (T174), and the only one in
EMEA.** **Luxembourg:** administrative fines **€250 to €15,000**. One tracker
reports **no confirmed regulator fine under any national EAA law** as of its
stated date — **so the measured state of EAA enforcement 18 months in is
"proceedings opened, nothing concluded."**

⚠️ **Self-service terminals carry the one real grandfathering clause and it is
long: member states may allow terminals in use before 28 June 2025 to remain in
service to the end of their economically useful life, capped at 20 years.**
==> **ATM conformance is therefore a PROCUREMENT control, not a remediation
project: the specification of terminals ordered after 28 June 2025 (EN 301 549
clauses 5 and 8 — speech output, headset jack, tactile controls, time
extension, contrast) determines a bank's exposure for up to two decades.**

### Control group — the generic adoption numbers, labelled as such for the FOURTH consecutive pass

The four mandated regional searches again returned **generic AI-adoption
material rather than plane evidence**, exactly as `T161` recorded: CCAF/Cambridge
**81%** of financial-services firms adopting AI at some level, **four of the top
five use cases in the back office**, **55%** of industry and **63%** of
regulators finding AI value hard to measure, fintechs ahead of incumbents.
⚠️ **NONE OF THIS IS THIS PLANE AND NONE OF IT IS NEW — it is the same CCAF
survey pass 25 catalogued. It is retained ONLY as a labelled control group.**
**T161 is now at its fourth consecutive confirmation: the regional searches as
specified do not reach a regulatory plane, and the recipe that rescues them is
to search for the INSTRUMENT (2019/882, BFSG, BCRA "A" 7517, ONTI 6/19, e-MAG,
NTC 5854, KWCAG 2.1, JIS X 8341-3), never the industry.**

### T178 — Instrument: a three-stage normalisation ladder that settles licence identity across MIT, Apache-2.0 and MPL-2.0, with the stage of agreement reported as the result

**T156 established that a licence's raw `sha256` fingerprints formatting, not
the grant. T167 showed whole-file word equality is not necessary either. This
is the generalised instrument, built and regression-tested this pass.** Each
family gets a **span**, then three cumulative stages:

| Family | Span to normalise |
|---|---|
| MIT | from the first `Permission` to EOF |
| Apache-2.0 | from the start of file to `APPENDIX` (exclusive) |
| MPL-2.0 | the whole file |

- **S1 — collapse whitespace.** Detects the newline↔space re-folding of T156.
- **S2 — drop every token containing no alphanumeric character.** Removes
  decorative ASCII rules (`======`, `------`) so a Markdown-styled licence and a
  plain-text one compare equal.
- **S3 — strip punctuation and case-fold each token.** Removes attached commas
  and title-case differences.

**Measured results — the ladder earns each stage:**

| Family | Files | S1 | S2 | S3 |
|---|---|---|---|---|
| MPL-2.0 | `axe-core`, `openMF/web-app`, `a11y-mcp` | **2 hashes** (2,346 vs 2,435 tok) | **2 hashes**, token counts converge to 2,344 | **1 hash `5d0e91148e60`**, 2,344 tok |
| Apache-2.0 (grant body) | `lighthouse`, `born-accessible-ui`, `equal-access` | **1 hash `59d8f0ba87ad`**, 1,413 tok | unchanged | **1 hash `05f4631ad33d`**, 1,413 tok |
| MIT (span) | `accessibility-agents`, `a11y-checker`, `accessibility-insights-web` | — | — | **1 hash `d39f4bb1c6e7`**, 162 tok |

==> **Three findings fall out of the table.** (1) **`axe-core`'s MPL-2.0 is the
same grant as the canonical one** — it is the plain-text variant without the
`====` underlines and with a lowercase `version` in the title; **89 of its
"missing" words were decorative rules**, and S3 proves grant identity. (2) **The
ladder does not over-fire: the Apache bodies that already agreed at S1 still
agree at S3**, so the added stages do not manufacture agreement where there was
a real difference — they are regression-tested, not assumed. (3) **Microsoft's
`accessibility-insights-web` LICENSE opens with `Copyright (c) Microsoft
Corporation / All rights reserved.` and is nonetheless word-for-word canonical
MIT inside its span** (`d39f4bb1c6e7`, 162 tokens, identical to two unrelated
MIT repos) — **a corporate preamble is not a modified grant.**

⚠️ **THE HONEST LIMIT, PRE-REGISTERED AS A FALSIFIER: S3 discards punctuation
and case, and in a legal text punctuation can carry meaning. S3 equality is
therefore WEAKER EVIDENCE than S1 equality. Report the STAGE at which identity
was reached — "canonical at S1" is a stronger claim than "canonical at S3" —
and never collapse the two into the word "identical". If a pass ever finds two
licences agreeing at S3 with a real difference in effect, the ladder must be
truncated at S2 for that family. ANNOTATE IT IF IT HAPPENS.**

🟢 **Reusable by any KB in the fleet. It replaces "compare the `sha256` of the
licence" — which this KB printed for two passes — with a test that measures the
grant and states its own strength.**

### T179 — Two API-asserted licences with no licence file, and the channel control is what makes the claim safe

**`apache/fineract`** (Apache-2.0 per API, 2,713★) and
**`veraPDF/veraPDF-library`** (GPL-3.0 per API, 354★) both returned **404 for
`LICENSE` across 16 probed filenames** via `raw.githubusercontent.com/<slug>/
HEAD/`.

**The claim is only safe because the channel was controlled first:**
`README.md` returned **200** for both repos in the same command. ==> **The raw
channel serves these repositories; the licence file is genuinely not at any of
the 16 paths probed.** Without that control this would be indistinguishable from
T173's universal false negative, and declaring "an ASF top-level project ships
no LICENSE" on a broken probe would have been the worst error available this
pass.

==> ***!!! **THIS IS THE INVERSE OF THE INHERITED RULE AND BOTH HALVES ARE NOW
NEEDED. Pass 25: "the file rules, the API is a hint" — derived from repos where a
file existed and the API understated it. Here there is NO FILE TO RULE WITH, and
the API is the only assertion available. The rule becomes: THE FILE RULES WHEN
THERE IS ONE; WHERE THERE IS NONE, THE API IS AN UNVERIFIED ASSERTION AND MUST
BE LABELLED AS SUCH — not upgraded to a fact, and not downgraded to
"unlicensed".** !!!*** **For `fineract` this matters commercially: it is the
largest open-source core-banking platform in this KB's verticals layer, and its
grant could not be byte-verified this pass. Declared, not guessed; a dedicated
and cheap audit for a later pass is to locate the file by listing the tree
rather than guessing names — the `legal` 29 recipe of using a shallow clone to
DISCOVER the filename and raw/HEAD to CONFIRM the bytes.**

### T180 — The inherited QA counter has been reporting "0 duplicates" over four real collisions, because it counts into a SET

**Pass 25 reported: "Patterns defs 89 → 95, series 1..95 CONTIGUOUS, 0
duplicates." The contiguity was right. The zero was an artefact of the
instrument.** Its own notes record the method as `pd=set()` — **and a set cannot
represent a duplicate.** Counting definitions into a set makes a colliding
heading invisible by construction, so the check could only ever return zero.

**Counted into a LIST and measured against `HEAD` by content (not by line
number, since insertion shifts lines):**

| Pattern number | Definitions in `HEAD` | Status |
|---|---|---|
| `Pattern 12` | **2** — "Back-office agent pilot…" (line 589) and "Counterparty-emissions estimation for EBA Pillar 3…" (line 1981) | **pre-existing collision** |
| `Pattern 13` | **2** — "Bank-statement reconciliation agent…" and "Physical-risk valuation on `physrisk`…" | **pre-existing collision** |
| `Pattern 14` | **2** — "Verification of Payee…" and "Brazil GRSAC open-data publisher…" | **pre-existing collision** |
| `Pattern 15` | **2** — "Governance pack a bank's second line will accept…" and "ESRS/CSRD filing validation…" | **pre-existing collision** |
| `Pattern 24` | **4** — one definition plus **three dated "addendum" headings** | **not a collision** — the regex `^## Pattern (\d+)\b` matches `Pattern 24 addendum`; addenda are not definitions |

**`HEAD`: 102 headings, 95 distinct. After this pass: 107 headings, 100
distinct — five added, five distinct, zero new collisions.** The arithmetic
closes exactly: `100 distinct + 4 collisions + 3 addenda = 107`.

==> ***!!! **TWO INDEPENDENT DEFECTS IN ONE CHECK, AND BOTH MATTER TO THE WHOLE
FLEET. (1) A SET-BASED COUNTER CANNOT DETECT DUPLICATES — count into a list and
compare `len(list)` against `len(set)`, or the check is decorative. This KB has
printed "0 duplicates" for at least two passes over four real collisions.
(2) `\b` AFTER A CAPTURED NUMBER MATCHES A CONTINUATION WORD, so "addendum"
headings inflate the count — distinguish DEFINITION from ADDENDUM with an
anchored terminator (`— ` or end of line), exactly as pass 25 had to exclude
`### T91–T98` as a RANGE rather than a definition. The same class of regex error
in the same file, found twice from opposite directions.** !!!***

⚠️ **THE COLLISIONS ARE PRE-EXISTING AND I LEFT THEM INTACT AND DECLARED.** They
are the residue of an earlier pass restarting its numbering around
Patterns 12–15 — the same shape as the anomaly pass 25 declared in this file's
sibling (pass 24's `T144–T153` with no `## ` of their own). **Renumbering
another pass's recipes would rewrite content that is not mine, cost deletions,
and break every cross-reference pointing at `Pattern 12`–`Pattern 15`.** ⚠️
**If a later pass fixes this, do it as a DEDICATED pass that first greps for
inbound references to each colliding number, and declare it. Do NOT fold it into
a content pass.** 🟢 **The next free number is unaffected: it is computed from
the maximum DEFINITION, which was 95, so this pass correctly took 96–100.**

## 27. The shutdown-and-audit duty (pass 27, 2026-12-08)

### T181 — The plane, and the census that showed it was virgin

**Plane: can you stop the agent, and can you prove what it did?** The duty side
was already dense in this KB and the instrument side was empty. A 28-term
census over **29,043 lines** before any writing:

`Langfuse` **0** · `OpenTelemetry` **0** · `kill switch` **0** · `kill-switch`
**0** · `Opik` **0** · `Giskard` **0** · `DeepEval` **0** · `promptfoo` **0** ·
`mlflow` **0** · `presidio` **0** · `open-policy-agent` **0** · `trulens` **0** ·
`logfire` **0** · `openinference` **0** · `semantic-conventions` **0** ·
`evidently` **0** · `NeMo` **0** · `shutdown` **0** · `shut down` **0** ·
`circuit breaker` **0** · `least privilege` **0** · `Sound Practices` **0** ·
`audit-trail` **0** · `observability` **1** (and that one is a cross-industry
aside about the word "fleet") · `Phoenix` **2** (both a homonym:
`QuantLandi/healthcare-phoenix-case`)

Against: `OCC` **81** · `MAS` **263** · `model risk` **16** · `SR 26-2` **15** ·
`Bulletin 2026` **8** · `SR 11-7` **7** · `AgentOps` **5** · `2026-54` **3**.

**The duty has been cited in this KB roughly a hundred times and the tooling
that discharges it had never been named once.** That asymmetry — a dense
regulatory layer over an empty instrument layer — is the single best signal this
KB has for picking a plane, and it is cheap to compute. Recommended as standing
method.

### T182 — The structural finding: the market built one of the examiner's four controls

OCC Bulletin **2026-54** names four containment tools: circuit breakers, rate
limits, least-privilege permissions, kill switches. A term census run on the
**downloaded READMEs** (not on search snippets) of the plane's candidate
projects:

| README | `kill switch` | `circuit breaker` | `tamper` | `OpenTelemetry` | ★ |
|---|---|---|---|---|---|
| `microsoft/agent-governance-toolkit` | 2 | 2 | 2 | 0 | 6,654 |
| `agenthof/agenthof` | 7 | 0 | 5 | 0 | **0** |
| `comet-ml/opik` | 0 | 0 | 0 | 9 | 23,583 |
| `langfuse/langfuse` | 0 | 0 | 0 | 8 | 38,344 |
| `open-policy-agent/opa` | 0 | 0 | 0 | 0 | 12,573 |
| `humanlayer/humanlayer` | 0 | 0 | 0 | 0 | 13,011 |

**61,927 stars of observability leadership, zero mentions of a kill switch.**
The trace tier is not deficient — it answers "what happened" extremely well. But
the duty is conjunctive: *stop it* **and** *prove it*. Purpose-built containment
projects on this plane number **two**, at 6,654★ and **0★**.

The commercial reading: **the half of the duty with no supply is the half a
studio gets paid to assemble**, and it assembles from general infrastructure
(OPA, Temporal, LangGraph, HumanLayer) that is already permissive and already
inside banks.

### T183 — OCC 2026-54 is a checklist that disclaims being a checklist

Issued **4 November 2026** as an examiner framework for national banks, federal
savings associations and federal branches. What practitioner summaries report it
contains:

- Agents that keep running while causing harm are a **resilience** failure.
- Containment tools listed: **circuit breakers, rate limits, least-privilege
  permissions, kill switches**.
- Examiners want kill-switch **efficacy and speed tested**, not merely
  documented.
- **Internal audit stays separate** from the teams that build and validate the
  AI; scope, cadence, skills and access scale to the use cases.
- The operative evidentiary question: **could the logs reconstruct a disputed
  decision?**
- Examiners should rank AI use **by consequence, not by sophistication**.
- Accountability stays with the bank even when development and hosting are
  spread across providers.
- And explicitly: it *"does not establish supervisory expectations for banks,
  does not set enforceable standards or prescriptive requirements"* — while
  being the document examiners will reference at examination.

**That combination is the commercial shape of this plane.** Non-binding means
no certification body, no accreditation to buy, no vendor lock. Referenced at
examination means the bank still has to produce the evidence. **An evidence pack
built on permissive components is the whole deliverable.**

⚠️ **Secondary-grade.** `occ.gov` was refused at the network layer (see T196).
Sources also disagree on the bulletin's exact title — one family of commentary
calls it a framework for "super intelligence". **Read the bulletin before
quoting its title to a client.**

### T184 — The gap is in the rule itself: SR 26-2 excludes the technology it is reached for

Revised US model-risk guidance **SR 26-2 / OCC Bulletin 2026-13** (17 April
2026) reportedly places **generative and agentic AI outside its scope**, in a
footnote. Meanwhile SR 11-7's successor is the instrument every bank's model-risk
function is built around.

So the sequence is: the rule that has teeth excludes agents; the framework that
covers agents has no teeth; examiners close the gap by **asking questions
directly**. Reuters reported in October 2026 that US supervisors were asking
banks whether they can **track and audit AI-agent decisions and shut autonomous
systems down**.

**Consequence for an engagement:** do not sell "SR 26-2 compliance for agents" —
it is not a thing. Sell **the answer to the examiner's question**, which is a
demonstrable halt and a replayable log.

### T185 — Correction of a widely republished figure: the Wolters Kluwer "72%"

**Claim in circulation:** *"72% of banks lack AI model kill switches and failure
reporting."* It appears in that form in trade coverage and vendor blogs.

**What the survey measured:** the Wolters Kluwer **US Banking AI Risk and
Governance Index** asked **230 US banking professionals** which AI-risk area
their bank was **least prepared for**. **72% is the combined share of
respondents who named one of two areas** — roughly **38%** regulatory reporting
of AI failures and roughly **34%** model kill-switch protocols.

**It therefore does not establish that 72% of banks lack either control.** It
establishes that, forced to name their weakest area, nearly three quarters of
respondents named one of these two. That is still a strong finding for this
plane — **the weakest-named areas are precisely the two halves of the duty** —
but it is a different claim, and a client who is quoted the inflated version by
a competitor can check it.

Publication date: American Banker's coverage, the most direct source reached,
is dated **10 June 2026**; one secondary source says May 2026.

This is the second statistic this KB has had to correct on an AI-adoption
question (the first being the republished "70%+ of institutions will deploy
agentic AI"). **Pattern: the figures that travel fastest on this topic are
recombinations, and the original instrument usually measured something
narrower.**

### T186 — `langfuse/langfuse` is open core by *directory*, and its LICENSE file is primary evidence of an acquisition

The LICENSE, read byte by byte at **1,646 B**, opens: *"Copyright (c) 2023-2026
**ClickHouse, Inc.**"* It then routes all content under `ee/`,
`web/src/ee/`, `worker/src/ee/` and `packages/shared/src/server/ee/` to
`ee/LICENSE` (**2,633 B**, commercial), third-party components to their own
licences, and **everything else to "MIT Expat"**. `ee/LICENSE` itself states
that Langfuse is an open-core project whose core is MIT and that the enterprise
licence *does not* apply to that core.

Three things follow:

1. **GitHub reports `NOASSERTION`,** so the metadata channel cannot answer this
   and a studio that trusts an SPDX field here gets no answer at all.
2. **The carve-out is a set of paths, not a feature list.** The only sound test
   is whether the files your build imports resolve under one of those four
   directories. A feature-by-feature reading of the pricing page is not that
   test.
3. **The LICENSE text is itself the best evidence reached this pass for the
   ClickHouse acquisition of Langfuse** (reported as January 2026). Secondary
   sources assert the acquisition; the copyright line in the licence
   *demonstrates* it. **When a company changes hands, the LICENSE copyright line
   is a primary-grade artefact available over `raw.githubusercontent.com` even
   when every news site is unreachable.** Method note worth reusing.

### T187 — Same vendor, two licences, split by layer — and the split runs the opposite way from pass 26

`Arize-ai/phoenix`: **Elastic-2.0**, 3,794 B, 12,579★. Source-available, not
OSI-approved, and reported to forbid offering it as a hosted service to third
parties.
`Arize-ai/openinference`: **Apache-2.0**, 11,357 B, 1,360★.

Pass 26 found "the permissive licence is on the glue, the engine is copyleft"
and saw it reproduce in two project families. **This is a third family and the
geometry is inverted: the instrumentation is permissive and the
platform/UI is restricted.**

Generalisation, stated as a testable rule rather than a conclusion: **a vendor
licenses permissively at the layer where adoption is the goal and restrictively
at the layer where revenue is.** For an *engine* vendor that is glue-permissive /
engine-copyleft; for a *platform* vendor it is instrumentation-permissive /
platform-restricted. **Prediction for the next pass to falsify: on any plane,
the permissive layer is the one the vendor needs other people's code to call.**

### T188 — `openai/evals` is MIT at 7,022 bytes because the datasets are carved out

Canonical MIT for the first ~1.05 kB, then: *"NOTE: This license applies to all
parts of this repository except for the datasets specified below. See the
respective datasets for their individual licenses,"* followed by a dataset
licence appendix. API reports `NOASSERTION`. 19,854★, **last pushed 2026-04-14 —
eight months stale.**

**Rule: code grant and data grant are separate questions in an eval repo, and
an eval repo is mostly data.** A bank's evidence pack that ships bundled
benchmark data inherits the dataset terms, not the MIT terms.

### T189 — A 654-byte LICENSE is a pointer, not an absence — the byte-length discriminator is a triage filter, not a verdict

`NVIDIA/NeMo-Guardrails` ships `LICENSE.md` at **654 B**: an
`SPDX-FileCopyrightText` line, `SPDX-License-Identifier: Apache-2.0`, and the
standard "Licensed under the Apache License, Version 2.0 … obtain a copy at
http://www.apache.org/licenses/LICENSE-2.0" paragraph. **Apache-2.0 is
established by the SPDX tag and the grant-by-reference, not by length** — 654 B
is 6% of canonical Apache.

The method in `agents/top.md` says MIT ≈ 1.05–1.1 kB and Apache-2.0 ≈ 11.35 kB
and uses byte length to discriminate. **Three shapes defeated that this pass:**
the SPDX pointer (654 B, Apache), the directory-scoped hybrid (1,646 B,
MIT-band length, not MIT — T186), and the carve-out appendix (7,022 B, MIT code
plus non-MIT data — T188).

**Amendment, now part of the method:** read the **first 400 bytes** of every
licence file and look for a licence name *or* an SPDX identifier before using
length at all. Length classifies canonical full texts and nothing else.

### T190 — T173's metadata false negative reproduced on 3 of 32 slugs

`search/repositories` returned **HTTP 422** — *"the listed users and
repositories cannot be searched either because the resources do not exist or you
do not have permission to view them"* — for `Giskard-AI/giskard` (2,636 refs,
Apache-2.0 11,352 B), `NVIDIA/NeMo-Guardrails` (2,498 refs) and
`microsoft/presidio` (2,131 refs, MIT 1,084 B).

**All three are live, popular, actively maintained projects.** Rate of false
negatives this pass: **3/32 ≈ 9%**. A studio using the metadata channel alone
would have dropped Microsoft's PII redaction library — a component this plane
cannot be built without — as nonexistent.

**The channel defect is now measured on two consecutive passes and should be
assumed, not rediscovered. A metadata miss is not evidence.**

### T191 — Two dead ends, named so they are not wired in

- **`protectai/llm-guard`: `archived=true`.** MIT 1,094 B, 3,227★, last push
  2026-07-08. Archived means read-only upstream: **no security fixes**, which
  for a prompt-injection filter is disqualifying by construction.
- **`uptrain-ai/uptrain`: last push 2024-08-18** — roughly 2 years 4 months.
  Apache-2.0, 2,365★, still listed in 2026 "best open source LLM eval"
  roundups.

**Both were surfaced by current roundups. `archived` and `pushed_at` are two
fields and a roundup checks neither.**

### T192 — The curated list is unlicensed and its ledger entries are empty

`systempromptio/awesome-ai-agent-governance`, 60★, pushed 2026-12-08, is the
index through which the containment tier surfaces at all. **No licence file on
five probed paths — `NOASSERTION`.** Cite it; do not vendor it.

Of its audit-ledger entries: `agenthof/agenthof` has **0★** and
`Meilynx/meilynx-verify` has **1★** (Apache-2.0 11,358 B, pushed 2026-12-01).
Both verified real — correct slugs, live refs, canonical Apache licences.

**The curation is ahead of the ecosystem.** That is a genuinely useful signal in
a new category and a dangerous one in a client deliverable: a list that is right
about *direction* while every project on it is pre-traction. **Record the star
count next to the recommendation, always.**

### T193 — The AgentOps homonym this KB was already carrying

`AgentOps` occurs **5 times** in this KB before today, all five as the
**organisational function** Accenture recommends banks create
(`intel/market.md:112`, `:123`, `:5952`; `intel/trends.md:51`, `:53` — the
latter heading reads *"AgentOps is becoming a named function"*).

**`AgentOps-AI/agentops` is a different referent:** an MIT (1,068 B) tracing and
observability SDK, 5,996★, **last pushed 2026-06-25 — 5.5 months stale.**

Both are kept, both are labelled. **Homonym classes seen so far in this KB:**
repo-vs-repo (`healthcare-phoenix-case`), repo-vs-spec, and now
**function-vs-repo** — the most dangerous of the three, because the function is
what a client's steering committee is discussing while the repo is what an
engineer installs.

### T194 — FSB calls the agentic practices nascent; MAS is the only regulator with dates

- **FSB, final report 15 October 2026**, *Sound Practices for Responsible
  Adoption of Artificial Intelligence*: **12 non-binding practices** — 1–4
  organisation-wide AI governance, 5–12 risk management across the AI lifecycle
  (board oversight, integration into existing risk frameworks, data governance,
  explainability, human oversight, AI-related cyber/ICT risk, third-party and
  embedded-AI dependencies). Preceded by a June 2026 consultation with ~160
  responses. **The report itself describes practices for agentic and multi-agent
  AI as nascent.**
- **MAS, 7 October 2026**: AI risk management guidelines covering banks,
  insurers and payment providers, all forms of AI, scaled to risk. **Phased
  compliance from October 2027, with sections 5 and 6 due by October 2028.**
  Firms remain accountable for third-party AI tools, including systems built
  outside Singapore. MAS also launched a **Future of Finance Institute** with
  programmes on implementing the guidelines for agentic AI.
- **US Treasury**, February 2026: a voluntary, NIST-aligned **Financial Services
  AI Risk Management Framework**. **CSBS**, September 2026: an
  examination-focused framework for state-supervised institutions.

**The ranking that matters commercially: MAS is the only authority on this plane
whose requirement is a date.** A dated phase-in converts a governance
conversation into a project plan with a deadline, and deadlines are what fund
engagements. Everything else here is principle, guidance or examiner practice.

⚠️ Sources conflict on whether MAS's guidelines bind **agentic** AI
specifically — one outlet reports a 5 August 2026 confirmation, another (dated
January 2026, therefore earlier) says no APAC supervisor had issued
agentic-specific rules, and a third describes an August 2026 supervisory notice
with a December 2026 deadline that **could not be confirmed against MAS**.
**Do not quote a MAS agentic deadline to a client without reading mas.gov.sg.**

### T195 — The regional shape of this duty, in one sentence each

- **North America** — the duty is a **checklist** (OCC 2026-54's four
  containment controls) attached to a rule that **excludes the technology**
  (SR 26-2), with supervisors closing the gap by direct questioning.
- **EMEA** — the duty is **doubled**: AI Act deployer obligations (general
  application 2 Aug 2026; credit-scoring high-risk duties deferred to **2 Dec
  2027** by the Digital Omnibus) *plus* DORA, in force since January 2025, which
  reaches the AI provider as an ICT third party. The ECB reports **more than 85%
  of large supervised banks already use AI**, so the installed base precedes the
  rule.
- **APAC** — the duty is **dated** (MAS: Oct 2027, Oct 2028) and nowhere else
  in the region is it statutory: India is principles-based under DPDPA 2023 with
  no AI-specific financial guidance; Australia, New Zealand and Malaysia favour
  sector-led approaches.
- **LATAM** — the duty is **absent as an instrument**. See T196 for what was
  searched and T197 for the gap as declared.

**Four regions, four different legal objects: a checklist, two overlapping
regulations, a dated guideline, and nothing.** A studio's pitch must change
shape per region; the stack underneath it does not change at all.

### T196 — Sourcing: every regulatory claim in this pass is secondary-grade, and the cause is the session network

**Not one primary regulatory text was read.** Attempted and refused at the
network layer, all returning `000` or `ENOTFOUND`:

`www.fsb.org` (including the final report PDF `P151026-1.pdf`) · `www.occ.gov` ·
`www.federalreserve.gov` · `www.mas.gov.sg` · `www.americanbanker.com` ·
`www.wolterskluwer.com`

**This is the third consecutive plane on which the primary channel was
unavailable** (pass 15's trade-documents material and pass 26's accessibility
material carry the same warning). The honest status of every date, deadline,
percentage and quoted phrase about OCC 2026-54, SR 26-2, the FSB practices, the
MAS guidelines, the Treasury framework, the CSBS framework, the CFPB Reg B rule
and the ECB adoption figure in this pass is: **reported by practitioner
commentary and trade press, not verified against the issuing authority.**

**By contrast, every repository claim in this pass is primary-grade.**
`github.com` and `raw.githubusercontent.com` were reachable throughout, so
licences were read byte by byte, HEADs resolved live, and README term censuses
run on downloaded text. **The asymmetry is worth stating plainly to a client:
this KB's code layer is measured and its law layer is reported.**

### T197 — The open question, and it is cheap to answer

**No project on this plane publishes a kill-switch latency.** Commentary on OCC
2026-54 says examiners want the **efficacy and speed** of a kill switch tested.
Neither `microsoft/agent-governance-toolkit` nor `agenthof/agenthof` states a
time-to-halt in its README, and no third-party benchmark was found.

**What a measurement would need:** two permissive repos, a laptop, an agent in a
loop calling a tool, and a stopwatch around the kill-switch call —
time-to-first-denied-action and time-to-quiesce, separately, because an agent
with an in-flight request has not stopped when the switch flips.

**This is the most executable open question this KB has recorded, and it was not
executed today.** It is forwarded as the primary unresolved item of pass 27, in
the same terms pass 26 used for its own unexecuted acceptance tests — **the
fifth consecutive pass to ship a recipe it did not run is a pattern about this
fleet, not about the recipes.**

### T198 — `curl -sI https://github.com/<slug>` is a dead channel in this environment, and the controls are what proved it

**The inherited instruction** for this fleet is *"verify every URL before
writing it (`curl -sI`). A 404 is not a finding."* Run against all **32**
repository URLs cited by this pass, it returned **HTTP 403 for all 32** — the
agent proxy refuses github.com's web UI while permitting git smart-HTTP and
`raw.githubusercontent.com`.

**Then both controls were run, which is the part that matters:**

| Channel | Live slug | Nonexistent slug | Discriminates? |
|---|---|---|---|
| `curl -sI https://github.com/<slug>` | **403** | **403** | **No — zero information** |
| `git ls-remote <url> HEAD` | 1 ref (2 for `comet-ml/opik`) | **0 refs** | **Yes** |
| `curl -sI raw.githubusercontent.com/<slug>/HEAD/LICENSE` | **200** | **404** | **Yes** |

Negative controls used: `gmilano/this-repo-does-not-exist-xyz987` and
`microsoft/agent-governance-toolkit-nope` — the second deliberately a
one-token mutation of a real slug, so a channel cannot pass by recognising the
owner.

**Three consequences, in order of how much damage they prevent:**

1. **A pass that followed the instruction literally would have recorded 32
   false negatives** — every repository on this plane, including Microsoft's,
   marked unreachable. **A uniform failure across a set that includes
   known-live members is a channel defect, never evidence about the set.**
2. **A 403 is not a 404.** The inherited wording guards against the second and
   is silent about the first. Amended here: **a verification channel is only
   admissible once it has been shown to return a different answer for a live
   slug and a dead one in the current session.** Run both controls, every pass,
   before trusting any channel.
3. **The two admissible channels are both available and both were used on every
   row of this pass** — ref count and HEAD SHA from `git ls-remote`, licence
   bytes from `raw.githubusercontent.com`. This is the same discipline
   `agents/top.md` already documents; T198 adds that the **web-UI channel must
   be dropped, not retried**, in this environment.

**Standing method, now at four channels with their defects measured:**
metadata (`search/repositories`) — **9% false negatives this pass**, T190;
existence (`git ls-remote`) — **authoritative, use `HEAD`, not `-h`**, T173;
licence (`raw.githubusercontent.com` byte read) — **authoritative, but read the
first 400 bytes before judging on length**, T189; web UI (`curl -sI` on
github.com) — **inadmissible here**, T198.

## 28. The post-quantum migration duty (pass 28, 2026-12-09)

**The plane:** financial institutions are now being told, by name and with
dates, to migrate off RSA and elliptic-curve cryptography. The duty is unusual
in this KB's experience because **the thing the regulators actually made
binding is a document, not a migration** — and because the exposure it
addresses is *retroactive*: traffic captured today is decrypted later, so the
compliance date and the risk date are not the same date.

### T199 — The plane, and the census that showed it was virgin

`grep -ric` over all 30,488 lines of this KB before writing: `quantum` **3**
hits, `post-quantum` **2**, `liboqs` **0**, `cbom` **0**. All of the non-zero
hits are incidental — two table rows from the pass-15 trade-documents plane
(`mystiquemide/CargoDeed`, an ML-DSA-87-signed eBL) and one `VASP`
disambiguation line from pass 25. **No prior pass treated cryptographic
migration as a plane.** It is recorded as virgin on the measurement, not on
impression.

### T200 — 🥇🥇🥇 The structural finding: three of four regions made a *plan* binding, and none made *being quantum-safe* binding

| Region | Instrument | Dated obligation | What is actually due |
|---|---|---|---|
| North America | EO 14412 (22 Jun 2026) + Treasury Quantum-Readiness Task Force (24 Aug 2026) | 31 Dec 2030 key establishment, 31 Dec 2031 signatures — **for federal systems** | **Nothing, for banks.** The order directs Sector Risk Management Agencies to *work with* owners and operators; the Task Force is reported to have no budget, timeline or binding mandate |
| EMEA | FINMA Guidance 05/2026 (9 Jul 2026) | **PQC roadmap in place by mid-2027** | A roadmap. FINMA is reported to prescribe **no end date for the migration itself** |
| APAC | MAS Consultation Paper **P019-2026** (6 Nov 2026, comments closed 23 Nov 2026) | **Migration plans submitted to MAS by 30 Jun 2027** by CIIOs, D-SIBs and NETS | A plan, filed with the supervisor. Reported as **not legally binding** |
| LATAM | — none located | — | — (see T203) |

⇒ **The deliverable the market is being paid to produce in 2027 is an
inventory and a roadmap, in three regions, with no region requiring the
cryptography to actually change by any date.** For a studio this is the
commercially useful half of the plane: the dated work is discovery and
documentation, and it is due inside eighteen months.

🔴 **And the asymmetry runs opposite to pass 27.** On the shutdown-and-audit
plane North America supplied the only examiner framework (OCC 2026-54) and the
other regions trailed. Here **North America is the only region that declined to
put a date on its banks**, while the earliest hard date in the world belongs to
a single small EMEA jurisdiction. **The fleet should stop treating "NA leads on
prudential technology rules" as a prior.** This is the second plane in three
passes to contradict it.

### T201 — North America: the duty attaches to the government, and reaches banks only through procurement

EO 14412, reported title *Securing the Nation Against Advanced Cryptographic
Attacks*, signed 22 Jun 2026, carries the two federal dates above. The
financial-sector vehicle is the **Treasury Quantum-Readiness Task Force**,
announced **24 Aug 2026**, a public-private body with three workstreams:
**Sector Alignment & PQC Transition**, **Third-Party & Vendor Readiness**, and
**Digital Assets and Emerging Technology Risk**. It is reported to build on the
**G7 Cyber Expert Group roadmap** of January 2026 (planning 2025–2027, risk
assessment through 2029, execution by 2034) rather than to create requirements.

**The workstream that matters commercially is the second one.** A bank can
complete its own migration and remain exposed through vendors, which is the
explicit framing of the Treasury coverage. ⇒ **The sellable artefact in North
America is a third-party cryptographic posture assessment**, and it is
sellable *because* nothing binds the bank directly: there is no compliance
date to wait for, so the trigger is procurement and contract renewal.

### T202 — EMEA: the earliest date in the world is Swiss, and the EU's own instrument names no algorithm

- **FINMA Guidance 05/2026**, published **9 Jul 2026**, is a supervisory
  communication rather than a new circular. Central expectation: supervised
  institutions should have a **PQC roadmap by mid-2027**. It rests on a survey
  of **60** licensed banks, insurers, asset managers and financial market
  infrastructures, run **Nov 2025 – Jan 2026**. Sources disagree on whether
  mid-2027 is binding or advisory; **they agree it is not a migration
  deadline.**
- **ECB**: reported to have written to supervised euro-area banks that PQC
  adoption "must start now". No date located.
- **DORA**: requires "state-of-the-art" cryptography and **names no algorithm
  and no date.** ⇒ This is the pass-23 shape again: an open-textured standard
  that a supervisor can later read as having always required ML-KEM. A bank
  cannot demonstrate compliance with it and cannot be found clearly outside it.
- 🔴 **`BaFin Supervisory Communication 11/2026` is NOT CONFIRMED.** It appears
  in one secondary roundup with a stated validity to 31 Dec 2028; a targeted
  search for it returned **nothing**, while returning FINMA 05/2026 cleanly in
  the same query. **Do not cite it.** Recorded as gap G28-2.
- **Bank of Israel** is reported to have required banks and licensed payment
  service providers to submit quantum transition preparedness plans by **early
  2026** — which, if confirmed, is *earlier than FINMA* and makes Israel the
  first mover. **One secondary source only; not confirmed.**

### T203 — 🥇🥇🥇 LATAM inverts this KB's own pass-20 law: the code shipped where there is no rule

Pass 20 concluded that **the form of the rule, not its existence, decides
whether code gets written.** This plane supplies a clean counter-example in the
region where the fleet least expects one.

- **The Brazilian rule does not exist, and the existing rule points the other
  way:** the BCB security manual (reported version **6.00**) *requires*
  RSA-based digital signatures and RSA-plus-elliptic-curve connections and
  **does not mention post-quantum cryptography at all.** A BCB regulation
  official is quoted in March 2026 saying the subject is *emergent* and under
  study.
- **The deployment happened anyway.** A survey dated **1 Dec 2026** reports
  **Itaú, Banco do Brasil, Bradesco and Caixa** already negotiating **hybrid
  post-quantum key exchange** on the endpoints tested, and the **BCB's own
  website** likewise. **Certificates remain classical** on the same measurement
  — key exchange moved, signatures did not.
- **ICP-Brasil**, the national certificate authority framework, is reported to
  have added post-quantum algorithms to its standards in January.
- **Febraban** reports **71%** of Brazilian banks judging quantum computing
  relevant in the short or medium term.

⇒ ***!!! **A region with no instrument, and a standing rule that mandates RSA,
has more measured PQC in production than a region whose regulator set the
world's earliest date. The driver was not regulation: hybrid key exchange
arrived as a **default in the TLS libraries and CDNs the banks already use**,
so it deployed without a decision, let alone a rule.** ⇒ **Pass 20's law
describes code that someone must choose to write. It does not describe code
that arrives switched on.*** !!!***

🔵 **The commercial consequence is the opposite of the usual LATAM finding.**
The gap in Brazil is not deployment, it is **evidence**: banks that are already
hybrid cannot show it, because the duty that would have made them inventory it
does not exist. **Sell the inventory, not the migration.**

🔴 **Chile, Mexico, Colombia and Argentina: NOT MEASURED.** The LATAM search
returned **exclusively Brazilian material**, and a Banxico-targeted query
returned nothing on the Mexican side. Gap G28-1 — the cheapest item left open.

### T204 — APAC: the only submitted-to-the-supervisor date, and a readiness index of 2.3/10

- **MAS CP P019-2026**, **6 Nov 2026**, comments closed **23 Nov 2026**,
  proposes a Circular with supervisory expectations and indicative milestones.
  **CIIOs, D-SIBs and NETS submit migration plans to MAS by 30 Jun 2027.** It
  builds on an advisory of **Feb 2024** and points firms at CSA's
  *Quantum-Safe Migration Handbook* for the technical work. Reported as **not
  legally binding** — i.e. APAC produced the most specific date on the plane
  and attached it to the softest instrument.
- **HKMA**: with **HKUST**, launched a **PQC Toolkit on 2 Nov 2026**. The
  sector is reported to have scored **2.3 out of 10** on the HKMA's readiness
  index. In a December statement the HKMA said banks' current cryptography
  remains secure and effective while urging acceleration.
- 🔴 **The HKMA/HKUST toolkit is NOT open source — measured, not assumed.** The
  HKUST announcement describes a transition-planning resource and links no
  repository; a GitHub search surfaced only unrelated projects (T207). **A
  regulator-published "toolkit" on this plane is a PDF.** Gap G28-3: no
  repository located for it.

### T205 — 🥇🥇 The financial-specific layer of this plane DOES NOT EXIST

`post-quantum banking` returns **49** repositories. Top eight by stars,
measured:

| Repo | ★ | Licence | What it actually is |
|---|---|---|---|
| `KOSASIH/PiNexus-Banking-Nexus` | 22 | MIT | "The Ultimate Decentralized AGI-Powered Ecosystem" — slop |
| `qryptalabs/qrypta-iso-zk-core` | 9 | none | ISO 20022 layer on BNB Chain |
| `chanukyachintada06/psb-quantum-security-scanner` | 3 | none | Student full-stack scanner |
| `aminemanai2003/quantum-ready-banking-security-platform` | 2 | MIT | Local demo platform |
| `sebastienrousseau/bankingonquantum.github.io` | 2 | NOASSERTION | A website |
| `Ashwinchauhan89/CHAKRAVYUH.SVAS-Future-of-Digital-Banking-Security` | 2 | MIT | "AI-powered digital banking security platform" |
| `AravindB98/quantumteller` | 2 | MIT | "The open-source ATM stack — COBOL core to quantum-safe crypto" |
| `sebastienrousseau/sebastienrousseau.github.io` | 2 | NOASSERTION | **A personal multilingual website** |

`post-quantum finance` **16**, `quantum safe banking` **18**. ⇒ ***!!! **Two of
the eight best results for the plane's own industry token are one person's
personal homepages, and the top result is an "AGI-powered ecosystem" at 22
stars. There is no production-grade financial PQC open source. The code on this
plane is entirely general-purpose cryptography plus general-purpose inventory
tooling, and the financial content is **the estate, not the code**.*** !!!***
⇒ **Globant cannot fork anything here. The engagement is integration and
evidence, and that is the honest pitch.**

### T206 — 🥇🥇 The licence classifier penalises disclosure: one owner, one grant body, three prefixes, two verdicts

Three files from **the same owner**, with a **byte-identical grant body**:

| Repo | LICENSE bytes | Header before the copyright line | GitHub badge |
|---|---|---|---|
| `open-quantum-safe/liboqs-python` | 1079 | **13 B** (`MIT License`) | **MIT** |
| `open-quantum-safe/oqs-provider` | 1169 | **82 B** (one sentence) | **MIT** |
| `open-quantum-safe/liboqs` | 1324 | **238 B / 37 words / 6 newlines** | **NOASSERTION** |

The grant body is **1023 B / 162 words in all three** — verified by extracting
from `Permission is hereby granted` to end of file. **The only variable is the
prefix.**

**What liboqs's extra 156 bytes say** is the whole point:

> liboqs includes some third party libraries or modules that are licensed
> differently; the corresponding subfolder contains the license that applies in
> that case.

⇒ ***!!! **The sentence that costs liboqs its MIT badge is the sentence that
warns you liboqs is not uniformly MIT. The classifier downgrades the repo for
telling the truth, and leaves a clean MIT badge on the sibling that omits the
warning. **On this plane the NOASSERTION is the honest file and the clean badge
is the quiet one** — which is legal's pass-31 conclusion arrived at from the
opposite direction.*** !!!***

📌 **This narrows legal's published threshold.** legal measured **109 B** of
prepended copyright flipping an AGPL badge to NOASSERTION. Here **82 B of
prefix did NOT flip an MIT badge** and **238 B did**. Different licence, so the
intervals are not directly comparable — but **the flip is prefix-size-sensitive
in both, and 82 B is now a measured negative.** The classifier tolerates a
one-line prefix and breaks on a six-line one.

### T207 — 🥇🥇🥇 Licence evidence gains an eighth tier: NOASSERTION because the grant is a DISJUNCTION

`pq-code-package/mlkem-native` carries SPDX **NOASSERTION** and a **16,119-byte**
LICENSE. Read, rather than inferred from the badge:

> All source code in `mlkem/*` and `dev/*` is licensed under your choice of the
> **Apache-2.0 license OR the ISC license OR the MIT license.**

Test-only code under `test/notrandombytes/*` is
`LicenseRef-PD-hp OR CC0-1.0 OR 0BSD OR MIT-0 OR MIT`, and the file also names
a `MIT-0 AND Apache-2.0` combination for some files. Every file states its own
`SPDX-License-Identifier`.

⇒ ***!!! **This repo is **strictly more permissive than MIT** — the licensee
*chooses* among three permissive grants — and its badge says "cannot
determine". Tiers 1–7 of this KB's licence-evidence ladder treat NOASSERTION as
an absence of information. **This is NOASSERTION as a consequence of
generosity**, and a scanner that drops NOASSERTION rows drops the best-licensed
code on the plane.*** !!!*** 📌 **Operational rule: on this plane,
`NOASSERTION` + a LICENSE file over ~12 kB means "read it, it is probably a
multi-grant document", not "risk".**

### T208 — 🥇🥇🥇 The upstream of the mandated migration is RETIRED and has no top-level licence

`PQClean/PQClean` — **954★**, SPDX **NONE**, **archived**, last push
**2026-08-04** — carries this at the top of its README:

> **Retirement Notice:** PQClean is retired and archived as read-only.

It names successors under the **`pq-code-package`** organisation:
**mlkem-native** (ML-KEM), **mldsa-native** (ML-DSA), **slhdsa-c** (SLH-DSA),
and for broad coverage **liboqs** — plus off-GitHub pointers for Falcon/FN-DSA,
HQC (GitLab) and Classic McEliece.

**The licence absence is measured, not a probe failure.** Eighteen paths probed
(`LICENSE`, `LICENSE.txt`, `LICENSE.md`, `COPYING`, `COPYING.txt`, `LICENCE`,
`LICENSE-MIT`, `license`, `license.txt`, `License.txt`, `LICENSE.rst`,
`license.md`, `doc/license.txt`, `license/LICENSE`, `LICENSES/LICENSE`, …) —
**all 404** — while **`README.md` in the same repo returned 200** as the control
file, and a nonexistent slug returned 404 on the same channel. PQClean's grants
live **per scheme directory**, which is exactly what liboqs's own header warns
about in T206.

⇒ ***!!! **The chain is: a regulator tells a bank to migrate → the bank's
vendor links **liboqs** → liboqs's badge is NOASSERTION because its crypto
cores are vendored under third-party terms → those cores came from **PQClean**
→ PQClean has **no top-level licence** and was **retired four months ago**.
**The permissive badge at the top of this stack does not reach the bottom of
it.*** !!!*** 🔵 **And the handoff is circular**: PQClean names liboqs as a
successor, while liboqs's algorithm implementations came from PQClean. **Neither
is a licence authority for the other.**

🟢 **The successors are live and well-licensed, and that is the fix to carry to
a client:** `mlkem-native` (282★, pushed 2026-12-07), `mldsa-native` (147★,
2026-12-07), `slhdsa-c` (17★, 2026-12-06) — all three **NOASSERTION for the
T207 reason**, all three multi-grant permissive. **Cite the successors, not
PQClean.**

### T209 — 🥇🥇🥇 INSTRUMENT: a `search/repositories` 422 plus a resolving `ls-remote` is an OWNERSHIP TRANSFER, not a search false negative

This pass's census hit **four** slugs where `search/repositories` returned
HTTP 422 (*"resources do not exist or you do not have permission"*) while
`git ls-remote` resolved them. Pass 27 classified that pattern as the T190
metadata false negative. **For all four it was something else**, and the
discriminator is one line:

| Owner path | `ls-remote` HEAD | refs | `search` |
|---|---|---|---|
| `IBM/cbomkit` | `26ed20907e11` | 416 | **422** |
| `PQCA/cbomkit` | `26ed20907e11` | 416 | **422** |
| **`cbomkit/cbomkit`** | `26ed20907e11` | 416 | **200 — 192★, Apache-2.0** |
| `IBM/sonar-cryptography` | `904e0593c83a` | 617 | **422** |
| `PQCA/sonar-cryptography` | `904e0593c83a` | 617 | **422** |
| **`cbomkit/sonar-cryptography`** | `904e0593c83a` | 617 | **200 — 110★, Apache-2.0** |

**Identical HEAD SHA and identical ref count across three owner paths is one
repository behind two stale redirects.** `search` indexes **only the canonical
slug**; `ls-remote` follows the redirect silently.

⇒ ***!!! **Two different causes produce the same observable — "search says no,
git says yes" — and they have opposite meanings. A **false negative** means the
metadata is wrong and the row should be kept as measured. A **redirect** means
the row's **slug is stale** and should be rewritten. Pass 27's reported **9%
false-negative rate** must be re-read: some of those three slugs may have been
redirects.*** !!!***

📌 **The discriminator, and it is free:** when `search` 422s on a slug that
`ls-remote` resolves, search the repository **name** and compare HEAD SHAs
across the candidate owner paths. **Same HEAD + same ref count ⇒ redirect;
rewrite the slug. No canonical match ⇒ genuine metadata false negative; keep the
row.** 🔴 **I asserted the false-negative reading first and was wrong.** It is
recorded because the wrong reading would have published two stale slugs as
measured facts.

### T210 — The governance of the regulator-facing artefact moved twice, and a near-homonym is 15 months stale

The CBOM toolchain — the tooling that produces exactly the **cryptographic
inventory** T200 says is the dated deliverable — has moved **IBM → PQCA (Linux
Foundation) → its own `cbomkit` organisation**, Apache-2.0 throughout
(**11,365 B / 1,581 w / `b42beaedf240`**, byte-identical in both repos).

🔴 **And `IBM/CBOM` is a DIFFERENT repository, not the old path:** HEAD
`09fbe5781bfa`, **27 refs**, 125★, last push **2025-09-17** — stale by fifteen
months, and it resolves cleanly in `search` while the two `cbomkit` stale paths
do not. **A roundup that says "IBM's CBOM tooling" is ambiguous between a live
toolkit under new governance and a near-abandoned spec repo.** Procurement asks
who owns the tool that produces the regulator-facing inventory; the answer
changed twice in two years.

### T211 — 🥇 Counter-result: the plane's anchor token is NOT colonised, the first clean one in this KB's vocabulary series

| Token | Repos | Verdict |
|---|---|---|
| `cbom` | **749** | **CLEAN — 7 of top 8 are genuine CBOM/SBOM tooling** |
| `pqc migration` | 411 | On-plane |
| `cryptographic inventory` | 199 | On-plane |
| `crypto agility` | 182 | On-plane |
| `pqc inventory` | 126 | On-plane |
| `harvest now decrypt later` | 82 | On-plane, and the threat model's name is a usable token |
| `cryptographic bill of materials` | 67 | On-plane, the spelled-out term of art |
| `post-quantum banking` | 49 | **Industry token — worthless (T205)** |

Top eight for `cbom`: `cdxgen/cdxgen` (1151★, Apache-2.0), `CycloneDX/specification`
(593★, Apache-2.0), `sbom-tool/sbom-tools` (276★, MIT), `cbomkit/cbomkit`
(192★), `IBM/CBOM` (125★), `CycloneDX/cyclonedx-python-lib` (122★),
`cbomkit/sonar-cryptography` (110★), `sbomify/sbomify` (63★).

⇒ ***!!! **This refutes the generality of T162 and of legal's `T170`. gaming
concluded full terms of art are clean and acronyms are decoys; legal concluded
the exact opposite. **Here a four-letter acronym is the cleanest token on the
plane and the full industry phrase is the dirtiest.** Three industries, three
incompatible results ⇒ **there is no law of vocabulary; there is one per plane
and it must be measured every time.*** !!!*** 📌 **The usable generalisation is
narrower and holds in all three: the token that names the ARTEFACT is clean;
the token that names the INDUSTRY is noise.**

### T212 — 🥇🥇🥇 FIRST-PARTY MEASUREMENT, EXECUTED: the cost of post-quantum is BYTES, not CPU

Run locally in this session (Go 1.24.7 `crypto/mlkem` and `crypto/ecdh`, Intel
Xeon @ 2.30GHz, 4 vCPU, 20,000 iterations per operation, single-threaded),
**behind a correctness gate** that asserts
`Decapsulate(ciphertext) == sharedKey` before timing anything.

**Wire sizes — exact, and fixed by FIPS 203, so these are implementation-independent:**

| | client share | server share | total |
|---|---|---|---|
| X25519 only | 32 B | 32 B | **64 B** |
| ML-KEM-768 | 1,184 B (encapsulation key) | 1,088 B (ciphertext) | 2,272 B |
| **hybrid X25519MLKEM768** | **1,216 B** | **1,120 B** | **2,336 B — ×36.5** |

**CPU cost — this machine, so the ratio is the portable part, not the absolute µs:**

| Operation | µs/op |
|---|---|
| ML-KEM-768 keygen | 46.73 |
| ML-KEM-768 encapsulate | 42.79 |
| ML-KEM-768 decapsulate | 58.75 |
| X25519 keygen | 38.24 |
| X25519 ECDH | 35.13 |

**Client** ML-KEM keygen+decap **105.47 µs** vs X25519 keygen+ECDH **73.37 µs**
= **×1.44**. **Server** ML-KEM encapsulate **42.79 µs** vs X25519 keygen+ECDH
**73.37 µs** = **×0.58 — the post-quantum half is CHEAPER than the classical
curve it is added to.**

⇒ ***!!! **The handshake grows by **2,272 bytes (×36.5)** and the CPU by at most
**×1.44**, and on the server side the ML-KEM half **costs less than the X25519
half it sits beside**. **Every vendor framing of PQC as a compute problem is
backwards.** The binding constraints are byte-shaped: QUIC's 3× amplification
limit, embedded and POS/ATM stacks with fixed buffers, smartcards, and
middleboxes with handshake size assumptions.*** !!!***

⚠️ **Stated limits of this measurement.** One machine, Go's standard library,
no vendor-tuned assembly; `crypto/ecdh` X25519 includes an entropy read and
allocations, so **the X25519 baseline may be pessimistic and the true ratio
less favourable to ML-KEM.** The **byte figures carry none of this caveat** —
they are the FIPS 203 parameter sizes. **This is the first first-party
measurement in this KB's PQC plane and it ends a five-pass run of shipping
recipes unexecuted** (T197) — though not by running T197's own recipe, which is
recorded as still open in T216.

### T213 — 🔴 INSTRUMENT TRAP, and I walked into it: a benchmark with no correctness gate times the error path

My first run of T212 printed **"ciphertext 32 B, shared secret 1088 B"** and
**ML-KEM decapsulation at 0.02 µs/op**. Both were wrong, from one cause: I
assumed Go's `Encapsulate()` returns `(ciphertext, sharedKey)`. **It returns
`(sharedKey, ciphertext)`.** So:

1. The wire-size table was **inverted**, and the overhead arithmetic came out
   **1,152 B instead of 2,272 B — wrong by a factor of two**, in the one number
   on this plane that is supposed to be exact.
2. `Decapsulate` was being handed the **32-byte shared key** as a ciphertext,
   returned an error immediately, and I was discarding the error. **0.02 µs/op
   was the cost of a length check**, published as the cost of ML-KEM
   decapsulation — it would have been the fastest post-quantum number ever
   recorded, by three orders of magnitude.

**What caught it:** the 0.02 µs figure was *too good*, and the shared secret
printing as 1,088 B contradicted the one thing I knew independently — an ML-KEM
shared secret is 32 bytes. **The fix is structural, not attentional:** assert
`Decapsulate(ct) == sharedKey` and `len(sharedKey) == 32` *before* the timing
loop, and check every error. Both are in the published program.

📌 **Generalises past this plane: a performance number that flatters the thing
you are measuring is evidence about your harness first.** Same family as
legal's `3031-R3` (a probe with no negative control) and gaming's `2044-R2`
(measuring before filtering) — **and the third consecutive pass in which the
instrument defect was the pass's own, not an inherited one.**

### T214 — 🔴🔴 PROVEN: no third party's cryptographic posture is measurable from this environment, and the container is an instance of the plane's own problem

The obvious verification for T203 — connect to the named Brazilian banks and
read the negotiated key-exchange group — was attempted and is **impossible
here**, proven rather than assumed:

| Check | Result |
|---|---|
| Local OpenSSL | **3.0.13** — no ML-KEM at all; ML-KEM groups arrived in OpenSSL 3.5 |
| Interception CA on disk | `CN = CCR agent-proxy interception CA (production) 2026-08, O = Anthropic` |
| `github.com` certificate issuer, measured through the proxy | **that same interception CA** |
| `cloudflare.com`, `www.google.com` via proxy CONNECT | **HTTP 403** — *no rule or network setting allows this host* |

**Every TLS session from this container terminates at the proxy.** Any key
exchange observable here is the proxy's, not the origin's — so a PQC-support
probe would have measured the measuring instrument. ML-KEM-capable toolchains
*are* present (Go 1.24.7, Node 22 with OpenSSL 3.5.9, Chrome 158); the blocker
is interception plus host allow-listing, not capability.

⇒ ***!!! **And this is the plane's central engineering problem, instantiated in
my own infrastructure. **A TLS-terminating middlebox breaks end-to-end
post-quantum protection by construction.** A bank that enables hybrid ML-KEM at
its CDN edge, and inspects traffic behind that edge with a classical proxy, has
moved its harvest-now-decrypt-later exposure **inside its own perimeter** —
where it is invisible to exactly the external scan that produced T203's
evidence. **The survey that found four Brazilian banks "hybrid" measured their
edge. Nobody has measured anyone's inspection layer.*** !!!*** 📌 **That is the
highest-value unasked question on this plane and it is in the next pass's
nominations.**

### T215 — 🥇🥇🥇 Metrology: legal's fingerprints reproduce once the algorithm is named — and this KB's own reproduce under no method tested

**The defect.** legal's pass 31 published `510e20da7765` for
`nextcloud/server` `COPYING` and `a3693c3e84ec` for `grafana/loki` `LICENSE`,
describing the recipe only as *"trd"* with **no hash algorithm named**. I
measured the same file, same path, same session: **34,520 B / 5,535 w / 661 l —
every length statistic matching legal exactly** — and got `343aad1535b3`.
**Same file, different fingerprint.**

**The cause, found by running eight recipes against the published anchor:**

| Recipe over `nextcloud/server` `COPYING` | First 12 hex |
|---|---|
| `md5(raw)` | `73f1eb20517c` |
| `md5(tr -d '[:space:]')` | `343aad1535b3` ← what I had computed |
| `md5(tr -s '[:space:]' ' ')` | `451e57b3cc77` |
| `sha256(raw)` | `57c8ff33c9c0` |
| **`sha256(tr -d '[:space:]')`** | **`510e20da7765`** ← **legal's anchor** |
| `sha1(tr -d '[:space:]')` | `a4db3d86fd75` |

**The fleet recipe is SHA-256, not MD5.** Confirmed against the second anchor
independently: `grafana/loki` → **`a3693c3e84ec`**, exact.

🔴🔴🔴 **AND THEN THE SAME TEST WAS RUN AGAINST THIS KB'S OWN PUBLISHED COLUMN,
WHICH REPRODUCES UNDER NO RECIPE AT ALL.** Three rows carried in
`repos/foundations.md` since pass 27 were re-measured today:

| Row as published here | Published bytes | Bytes measured today | Published fingerprint | Reproduced? |
|---|---|---|---|---|
| `temporalio/temporal` MIT | 1,152 B | **1,152 B — exact** | `fb7a4a1f6902` | **NO** |
| `mlflow/mlflow` Apache-2.0 | 11,382 B | **11,382 B — exact** | `1c775ee0b9c9` | **NO** |
| `microsoft/presidio` MIT | 1,084 B | **1,084 B — exact** | `b8b8a41f943e` | **NO** |

**Recipes tried per row: 11 normalisations** (raw, whitespace-deleted,
whitespace-collapsed, newline-stripped, CR-stripped, lower-cased ×2,
alphanumeric-only ×2, word-sorted, line-rstripped) **× 7 digests** (MD5, SHA-1,
SHA-256, SHA-512, BLAKE2b, BLAKE2s, SHA3-256), **plus the git blob SHA** in
SHA-1 and SHA-256 over both raw and normalised content. **≈90 combinations per
row. Not one matches, on any of the three rows.**

⇒ ***!!! **The byte counts in those rows reproduce EXACTLY, which proves the
rows were measured against the same files that are served today — so this is
not drift, and not a stale row. **The fingerprint column of this KB is
unreproducible by any method tested, and it is the column the KB uses to assert
licence identity.** Meanwhile legal's column reproduces perfectly once the
algorithm is named. **Two KBs in one fleet, two mutually incompatible
fingerprint columns, and one of them carries no recoverable meaning.*** !!!***

📌 **The ruling, applied from this pass onward:** the legacy fingerprints in
this KB's files are **UNVERIFIED** and must not be compared against each other,
against legal's, or against a candidate file — a fingerprint whose recipe is
unknown cannot establish identity or difference. **Every fingerprint this pass
writes names its recipe in the same sentence**
(`tr -d '[:space:]' | sha256sum | cut -c1-12`), which is the fleet recipe
recovered above, so this KB's new rows are comparable with the other eleven
KBs even though its old ones are not. 🔵 **Stated as a limit, not an
accusation: an unrecorded method is not necessarily a wrong one. It is simply
not evidence, and 90 attempts is enough to stop guessing.**

⇒ ***!!! **A 12-hex fingerprint published without its algorithm is not a
fingerprint, it is a string. Two reasonable recipes over the same normalisation
give different values, so **every cross-KB licence comparison in this fleet was
silently unsound** until the algorithm was pinned. **Every fingerprint in this
pass is `tr -d '[:space:]' | sha256sum | cut -c1-12`, named in full wherever it
appears**, and the whole census was recomputed to it.*** !!!***

🟢 **Two further results fall out, both good:**
1. **legal's AGPL finding is CONFIRMED from a third owner and a different
   industry.** `katzenpost/hpqc` `LICENSE` is **34,520 B / 5,535 w / 661 l /
   `510e20da7765`** and `cmp` against `nextcloud/server` `COPYING` is
   **byte-identical**. The `http`-variant anchor replicates.
2. **The recipe demonstrably does what it is for.** `0-to-1-Labs/post-quantum-toolkit`
   has **11,358 B / 202 lines** against the anchor's **11,357 B / 201 lines** —
   one trailing newline — and **both fingerprint to `ddacef491153`.** Whitespace
   deletion correctly collapses an irrelevant difference.

### T216 — 🥇🥇🥇 The triangle closes: bytes, words AND lines can ALL match while the content differs

legal's pass 31 left two sides of this measured — bytes equal with words
differing (`anubis` vs `hanko`), bytes differing with words equal (`loki` vs
`nextcloud`) — and concluded neither statistic suffices alone. **The third side
is now measured, and it closes the question.**

| File | Bytes | Words | Lines | `sha256`-nospace |
|---|---|---|---|---|
| `IBM/CBOM` `LICENSE` (Apache-2.0 anchor) | 11,357 | 1,581 | 201 | `ddacef491153` |
| `cdxgen/cdxgen` `LICENSE` | **11,357** | **1,581** | **201** | **`a049d520f910`** |

**Every length statistic identical. Content different.** `diff -U0` returns
exactly **two changed line-pairs**, and both are in the Apache appendix:

```
-      boilerplate notice, with the fields enclosed by brackets "[]"
+      boilerplate notice, with the fields enclosed by brackets "{}"
-   Copyright [yyyy] [name of copyright owner]
+   Copyright {yyyy} {name of copyright owner}
```

Four single-byte substitutions — `[`→`{`, `]`→`}`, twice each — so byte, word
and line counts are all preserved exactly.

⇒ ***!!! **No combination of length statistics can establish licence identity —
not bytes, not words, not lines, not all three together. **Only a content hash
can, and here the content hash correctly reports a difference that is legally
inert**, because it sits in the appendix that Apache-2.0 *instructs* you to
edit. **So the content hash alone cannot establish licence DIFFERENCE either.**
Both directions fail, and the resolution is T164's: **hash the GRANT BODY, with
the appendix excluded, and report length statistics as corroboration
only.*** !!!*** 📌 **Measured Apache-2.0 anchors for the fleet, same recipe:
canonical `ddacef491153` (11,357 B / 1,581 w / 201 l, reproduced from **three
independent owners** — `IBM/CBOM`, `CycloneDX/cyclonedx-python-lib`,
`0-to-1-Labs/post-quantum-toolkit`); `{}`-appendix variant `a049d520f910`;
`openssl/openssl` **10,175 B with the appendix REMOVED** — `grep -c 'APPENDIX:
How to apply'` returns **0** against a control of **1** on the canonical file,
confirming T164's premise under control.

### Control group — the four mandated regional searches, labelled as such for the FIFTH consecutive pass

`AI financial {region} 2026 adoption regulation players`, run once per region
as the brief prescribes, returned **the same cross-regional survey set in all
four and nothing from this plane**: CCAF/Cambridge April 2026 (**81%** adopting
at some level, fintechs **47%** vs incumbents **30%** advanced, **19%** vs
**6%** transforming, 628 institutions across 151 jurisdictions, value hard to
measure for **55%** industry / **63%** regulators / **76%** of large FIs),
Deloitte March 2026 (**84%** have not redesigned work around AI), Money20/20
APAC (**61.2%** have adopted AI or ML), Finnovista Mexico (**77%** in 2026, up
from **60%**; Colombia **66%** in 2025), and the **Evident AI Index LATAM** over
20 banks from July 2026.

**T161 is confirmed a fifth time: the regional pass is rescued by naming the
INSTRUMENT, not the industry.** Every regional finding in T200–T204 came from
instrument-named queries — EO 14412, FINMA 05/2026, MAS P019-2026, BCB
+ ICP-Brasil. The industry-named queries produced **none**. **Do not recycle
these percentages as findings.**

### ⚠️ Method note for this pass

Channels used, with their measured defects: **metadata**
(`search/repositories`) — 4 of 20 slugs 422'd and **all four were redirects,
not false negatives** (T209); **existence** (`git ls-remote <url> HEAD`) — both
negative controls returned **0 refs** against 1 for live slugs, so the channel
is admissible **in this session**, per T198's rule; **licence**
(`raw.githubusercontent.com` byte read) — authoritative, and **18 paths plus a
same-repo control file** were required to establish one true absence (T208);
**web UI** (`curl -sI` on github.com) — **not used**, inadmissible here per
T198, and T214 now supplies the cause: the proxy intercepts TLS and
allow-lists hosts. **Fingerprints are `tr -d '[:space:]' | sha256sum | cut -c1-12`**
(T215). First-party compute measurement gated on a correctness assertion
(T212, T213).

### 🪦 Gaps of this pass, declared

- **G28-1 — LATAM beyond Brazil: NOT MEASURED.** Chile, Mexico, Colombia,
  Argentina. The regional query returned exclusively Brazilian material and a
  Banxico-targeted query returned nothing. **Cheapest item open; one query per
  country closes it.**
- **G28-2 — `BaFin Supervisory Communication 11/2026`: NOT CONFIRMED.** One
  secondary roundup; a targeted search returned nothing while returning FINMA
  05/2026 cleanly. **Do not cite.**
- **G28-3 — the HKMA/HKUST PQC toolkit has no located repository**, and the
  HKMA readiness index of **2.3/10** is secondary.
- **G28-4 — PRIMARY-SOURCE GAP, the FOURTH consecutive plane in this KB
  (T196 recorded the third).** Not one regulatory claim in T200–T204 was read in an
  official document. **Escalate as an environment request, cumulatively with
  the prior passes' lists:** add `federalregister.gov`, `home.treasury.gov`,
  `finma.ch`, `mas.gov.sg`, `hkma.gov.hk`, `bis.org`, `nist.gov`,
  `csrc.nist.gov`, `bcb.gov.br`, `iti.gov.br`, `ecb.europa.eu` and
  `bankofisrael.org.il`. T214 explains why `curl` cannot substitute: the
  proxy allow-lists hosts, so an unlisted primary source returns 403 and **403
  is not absence**.
- **G28-5 — the Brazilian deployment claim stays SECONDARY and cannot be
  verified from here** (T214). It is the plane's sharpest finding and its
  weakest sourcing simultaneously.
- **G28-6 — Middle East and Africa: not measured. FIFTH consecutive pass**
  (pass 27 recorded the fourth for Africa and the Gulf).
  Israel appears only via one unconfirmed secondary mention (T202).
- **G28-7 — the inspection-layer question is unasked** (T214): nobody has
  measured any institution's internal TLS-terminating layer, only its edge.

## 29. The securities settlement acceleration plane (pass 29, 2026-12-10)

**Plane: T+2 → T+1 → T+0.** Nominated by pass 28 as the best regional spread
left on the board, and it delivered: **four regions in four genuinely different
states, two of them already inside a live obligation.** Nine findings
(`T217`–`T227`), of which **four are corrections to measurement rules this fleet
was actively using**, and three of those four were producing wrong answers
silently.

### T217 — 🥇🥇🥇 The virginity census is inflated by orders of magnitude on short acronyms, and this plane nearly died unopened

`grep -ric` is substring matching. Over this KB's 32,148 lines, **`SSI` returns
1,554 hits; the word-boundary count is 0** — the entire 1,554 are `permissive`
(530), `accessibility` (109), `session` (86), `permission` (49), `submission`
(45), `commission` (44), `missing` (42). `CSD`: 2 → **0** (matched `CSDR`).
⇒ ***A core term of the plane reported 1,554 hits against a true count of zero.
That reads as saturation coverage and would have closed the plane unopened.***
📌 **`grep -ricw` for every term of ≤4 characters, in all twelve KBs. Long
phrases are unaffected, which is why this survived twenty-nine passes.** Full
table in `repos/trending.md`.

### T218 — 🥇🥇🥇 Unquoted GitHub phrase search inflates up to infinitely, and the universal noise floor gains a second named corpus

`"trade affirmation"` **15 → 0**. `"settlement discipline"` **2 → 0**.
`"securities settlement"` **188 → 18** (10.4×). `post-trade` 1,339 → 296.
⇒ ***The two terms the US and EU rules are written around BOTH collapse to zero
when quoted; unquoted, they look like existing supply.*** The cause: GitHub
matches unquoted words independently, so any long text dump in a `description`
matches nearly anything. **Seven of the top eight for unquoted
`securities settlement` are the Bee Movie script** (`danderfer/Comp_Sci_Sem_2`
235★, `MarkipTheMudkip/in-class-project-2` 98★, `S4ltster/Beemovie` 53★,
`landonasato/Function` 40★, `HimangshuCyber/Math-Quiz` 34★). ⇒ ***CONFIRMS
`legal`'s `T177` — the noise floor is a property of the corpus, not the
vocabulary — reproduced in a different industry with an entirely different
corpus, and extends the fleet's named blacklist from one family to two.***

### T219 — 🥇🥇🥇 The MIT equality probe has four failure modes; it is retired and replaced by one holder-invariant fingerprint

Seven of nine MIT repos landed on exactly 1057. The two deviators are **both
verbatim MIT**, and the deviations decompose exactly:
`finos/fluxnova-modeler` **+48 = 10** (old SPDX title, confirming `legal`
`3032-R1` to the byte) **+ 33** (a **second** copyright line) **+ 5** (a year
**range** rather than a single year); `noxinsun-source/settle-recon` **+1** (a
trailing blank line). **Two new failure modes, each a systematic bias:**
multiple copyright lines biases against **forks and stewardship transfers** —
the exact case where provenance matters most — and year ranges bias against
**long-lived projects**. With `legal`'s two (non-ASCII holders ⇒ LATAM and
Iberia; `Inc.`/`Ltd.` ⇒ incorporated entities), **the fleet now has four
measured biases in one probe.**

📌 **REPLACEMENT: normalise the title, delete every `^Copyright…$` line, strip
all whitespace, SHA-256, first 12 → verbatim MIT = `244c9ed9d8b2` (869 chars).**
**10/10 confirmed on this plane**, both deviators included; **four negative
controls correctly rejected** (Apache `ddacef491153`; ORE bespoke
`b5563ee2f9cf`; QuickFIX bespoke `742bbcb5325b`; Community Spec
`6752157dc9c2`). ⇒ ***One value, no arithmetic, immune to all four failure modes
and all four biases simultaneously.***

### T220 — 🥇🥇 The Apache-2.0 byte range is one file plus a leading newline, proven by reconstruction

`prowide-core` 11,358 B / 202 l and `prowide-iso20022` 11,357 B / 201 l share
the fingerprint `ddacef491153`; stripping the leading `\n` from the first makes
it **byte-identical** to the second, asserted byte-for-byte. ⇒ ***"Apache-2.0 =
11,357–11,358 B" is not two variants. A ±1 delta is whitespace until proven
otherwise, and the collapsed fingerprint is the arbiter.*** Reproduced twice in
this pass (`settle-recon` +1). 🔵 Refines `legal` `3032-R4`: delta + `diff` still
LOCALISES a change; delta alone at ±1 manufactures a variant that does not exist.

### T221 — 🔴🔴 ELEVENTH LICENCE MODE: version-dependent

The fleet's catalogue held ten modes (absent · mislabelled · restrictive ·
falsified · elided · by-reference · deferred to the tree · contradicted ·
referred to a missing file · paraphrased). **New: the licence depends on which
version you pin.** `finos/common-domain-model`'s `NOTICE.md` records that
versions **before 4.0.0** are under the **ISDA CDM™ License** and 4.0.0+ under
the **Community Specification License 1.0**. ⇒ ***A repository can be correctly
and completely licensed and still give two different answers depending on the
tag — and a dependency pin is exactly where nobody looks for a licence change.***

### T222 — 🔴🔴 A specification licence used as a repository licence, whose own purpose clause disclaims source code, with an OPT-IN patent grant

`finos/common-domain-model` and `finos/FDC3` both carry **Community
Specification License 1.0**, whose purpose clause reads *"It is not intended for
source code."* The CDM README nevertheless states *"underlying code assets are
released under"* it, while its own `## License` section says only
*"Specifications in the repository are subject to"* it — **the README is
internally inconsistent about whether code is covered.** Three operative
consequences:

1. **§2.1.3: the patent grant extends only to licensees who perform an
   affirmative act** — ship the licence in the source root, ship it in the
   documentation, or open a PR to the notices file. **Apache-2.0 §3 grants on
   receipt; this does not.** An implementer who does none of the three has **no
   patent licence**.
2. **§1.2: attribution required for derivative works of the model, explicitly
   NOT required for implementations.**
3. **§2.1.4: defensive termination.**

⚠️ **SELF-CORRECTION, recorded because the first reading was wrong.** My first
probe found `Notices.md` → **404** and I took the acceptance route to be broken.
**It is not.** `NOTICE.md` exists (2,731 B), cites §2.1.3.3, and carries a
blank fill-in template for licensee name, authorized individual and
specification version. **The route works; the licence's own citation does not
resolve** — the licence says `Notices.md`, the register's prose says `Notice.md`,
and the file is `NOTICE.md`. **Three spellings of one file.** ⇒ ***This is
`legal`'s "referred to a missing file" mode reproduced in a NEW POSITION — inside
the acceptance mechanism of a patent grant rather than in a licence pointer — so
it strengthens that mode rather than adding one. The lesson is mine: a 404 on one
spelling is not an absence, and I published that error to myself before catching
it.***

### T223 — 🔴🔴 Six of the plane's eight highest-starred repos report `NOASSERTION`, and all six are permissively licensed

`quickfix/quickfix` 2,020★, `quickfix-j/quickfixj` 1,164★,
`quickfixgo/quickfix` 905★, `OpenSourceRisk/Engine` 844★,
`finos/common-domain-model` 304★, `finos/FDC3` 276★. Every one carries a real
redistributable grant in prose SPDX cannot classify. ⇒ ***A screen on
`license.spdx_id ∈ {MIT, Apache-2.0, BSD-*}` rejects the entire execution layer
of the securities market. On this plane the metadata channel is ANTI-CORRELATED
with the finding: the higher the stars, the likelier the licence is bespoke.***

**The QuickFIX family is one text with three rights holders** — `Oren Miller`
(2001-2020), `quickfixengine.org` (2001-2005), `quickfixengine.org` (`2001-`,
unterminated) — plus CRLF in the Go copy; operative clauses word-identical.
It is **BSD-4-Clause-like**: **§3 requires the acknowledgment *"This product
includes software developed by quickfixengine.org"* in end-user documentation**,
an obligation neither MIT nor Apache-2.0 imposes and one that lands on the
**deliverable**, not the source. ⚠️ §4 routes permission requests to
`ask@quickfixengine.org` while the C++ engine's recorded holder is an individual.
**ORE is BSD-3-Clause in substance with paraphrased text** and two corporate
holders (Quaternion Risk Management Ltd 2016-2020; Acadia Inc 2021).

### T224 — 🔴🔴 The fleet's absence probe tests only uppercase filenames and returns a FALSE ABSENCE on an 844★ repository

`OpenSourceRisk/Engine`: `LICENSE.md`, `LICENSE`, `LICENSE.txt`, `COPYING` over
two branches — **8 probes, all 404**. The licence is at **`license.txt`**,
lowercase. ⇒ ***`legal`'s probe set declares this repo unlicensed. False absence
is the most expensive error available to this fleet: it discards usable code,
and absences have been PUBLISHED as findings in prior passes.*** 📌 **Add
lowercase `license`, `license.txt`, `license.md`, `licence`, `licence.txt`,
`COPYING.txt` to the probe set in all twelve KBs.** 🔵 Note the asymmetry: a
false *presence* is caught by reading the file; a false absence is never caught,
because nobody reads a file they believe does not exist.

### T225 — 🥇 Set reconciliation reproduced, and the casing confound is ruled out by measurement

`lerianstudio/matcher` and `finos/fluxnova` each 422'd alone; batched with two
live controls the query returned **200** and both vanished silently — set
difference is the finding. **Independent reproduction of `legal` `3032-R3` in a
new industry.** 🔵 **Negative control:** the org is spelled `LerianStudio`, so
casing was a live confound that would have meant the rule MANUFACTURES false
renames. **Measured: `repo:` is case-insensitive** — all three casings of
`LerianStudio/midaz-sdk-golang` return `total_count=1`. ⇒ ***The 422s are
genuine; the rule survived a real attempt to break it.*** `finos/fluxnova` is
**not a repo but a six-repo family with a split licence** (Apache-2.0 ×4, **MIT**
×1, `NOASSERTION` ×1). 📌 **A product name in a roundup is not a slug.**

### T226 — 🥇🥇🥇 The law of this plane: the binding object is a message deadline, and the regions put it on opposite sides of the cycle change

**No regime on this plane regulates the settlement cycle as the operative duty.
Each regulates a deadline on a message** — allocation, confirmation, affirmation,
standing settlement instruction. And the sequencing is inverted between regions:

- **North America bound the clock simultaneously with the cycle.** SEC
  **Rule 15c6-2**, in force **2024-05-28**, requires same-day allocation,
  confirmation and affirmation via **either** written counterparty agreements
  **or** reasonably designed written policies with trade-date target times. The
  standard is **per transaction**.
- **The EU bound the clock twenty-two months BEFORE the cycle.** The
  settlement-discipline delegated regulation applies to **allocations and
  confirmations from 2026-12-07** — three days before this pass — with CSD
  fails-reporting from **2027-07-01** and the 23:59 instruction deadline and
  partial settlement from **2027-10-11**, when T+1 itself starts under
  **Reg. (EU) 2025/2075** amending CSDR Art. 5(2).

⇒ ***TWO REGIONS ARE ALREADY INSIDE A LIVE OBLIGATION WHILE THE DATE THE WHOLE
MARKET IS PLANNING AROUND — 2027-10-11 — IS THE LAST STEP, NOT THE FIRST. A
readiness programme scoped to the cycle date is scoped to the wrong date in both
regions that matter most by volume.***

🥇 **And the UK and EU move on the SAME DAY with the deadline expressed on
different clocks:** the UK AST sets settlement instructions to CSDs by **06:00
on T+1**; the EU instrument is summarised as a **23:59** instruction deadline.
⚠️ **Both are secondary and the two are stated on different clocks, so I do NOT
claim they conflict** — but a firm trading both markets must satisfy both
formulations, and resolving them needs the primary texts, which this session
cannot reach (`3029-G1`).

### T227 — 🥇 APAC is four unrelated timetables; LATAM is last on Earth, and that inverts pass 28 exactly

**APAC**: India is **past** T+1 and running **optional T+0 on the top 500
stocks** (SEBI, phased from 2025-01-31; the circular of **2025-10-30** extended
the Qualified Stock Broker build deadline and did **not** make T+0 compulsory);
**Hong Kong** has HKEX consultation conclusions of October 2026 and a date two
credible sources put nine months apart (**Q4 2027** per the April 2026
consultation paper, **H2 2028** per a November 2026 Bloomberg brief), SFC
supportive; **Australia** has **no date** — CHESS replacement lands 2029, the new
ASX CEO wants T+1 sooner, market consensus had been 2030; **Japan** has made no
commitment, with the FSA monitoring. ⇒ ***A single "APAC T+1 readiness" offering
is incoherent: the region leads and lags simultaneously in different countries,
and its internal spread exceeds the gap between any two other regions.***

**LATAM**: Mexico has been **T+1 since 2024**, moving with the US and Canada
(CNBV and Banxico approved April 2024); Chile, Colombia and Peru are **Q2 2027**
or **H2 2027** depending on source; **Brazil's B3 targets February 2028 — the
latest date measured anywhere.** ⇒ ***Pass 28 found LATAM with no rule and the
most deployment. Here LATAM has the rule and arrives last. REGION-LEVEL
GENERALISATIONS ABOUT LATAM HAVE NOW FAILED TWICE IN TWO CONSECUTIVE PASSES, IN
OPPOSITE DIRECTIONS — the honest conclusion is that this KB should stop making
them and place findings by country.***

🔵 **The supply shape:** zero securities-settlement agents;
`"trade affirmation"` 0, `"settlement discipline"` 0, `"central securities
depository"` 0, `settlement fail prediction machine learning` **0**. The nearest
agent on Earth is `vitorluzz/corporate-actions-agent` (MIT, 9★,
Portuguese-language, **Brazilian-authored**) — **written in the region that
arrives last.** One real platform exists: `eclipse-tradista/tradista`
(Apache-2.0, 24★, pushed 2026-12-06).

### Control group — the four mandated regional searches, labelled as such for the SIXTH consecutive pass

`AI financial {region} 2026 adoption regulation players`, run once per region as
the brief prescribes, returned **the same cross-regional survey set in all four
and nothing whatsoever from this plane**: CCAF/Cambridge April 2026 (**81%**
adopting at some level, **40%** industry advanced vs **20%** of regulators,
fintechs **47%** vs incumbents **30%**), Deloitte March 2026 (**84%** have not
redesigned work around AI; **21%** agentic adoption; **68%** report productivity
gains, **66%** in APAC, **18%** revenue impact), IDC, Mastercard and OECD
commentary.

**T161 is confirmed a sixth time: the regional pass is rescued by naming the
INSTRUMENT, not the industry.** Every regional finding in `T226`–`T227` came
from instrument-named queries — Rule 15c6-2, Reg. (EU) 2025/2075, the AST
Technical Group, SEBI's T+0 circulars, HKEX's consultation, B3. The
industry-named queries produced **none of them**. **Do not recycle these
percentages as findings.**

🔵 **Two genuinely new items the control group did surface, neither of this
plane and both secondary:** **South Korea introduced a comprehensive, legally
binding AI statute in January 2026** (reported as APAC's first), and **FINOS is
running a bank-backed "Common Controls for AI Services" effort** with Citigroup,
Morgan Stanley and Bank of America. The second is directly relevant to this KB's
pass-27 agent-governance plane and is **nominated, not adopted.**
⚠️ **One control-group source claimed an MIT-licensed agent framework with
"374K+ stars", which is not a plausible figure for any repository. Treat that
roundup family as unreliable and do not quote star counts from it.**

### ⚠️ Method note for this pass

**Everything numeric in `T217`–`T225` is first-party and reproducible.** Channels
and their measured defects: **term census** — `grep -ricw`, not `grep -ric`
(`T217`); **GitHub metadata** (`search/repositories`) — quoted phrases only
(`T218`), set reconciliation mandatory (`T225`), and `NOASSERTION` treated as
"unclassified", never as "unlicensed" (`T223`); **licence** (byte read from
`raw.githubusercontent.com`) — authoritative, probe set extended to lowercase
paths (`T224`); **MIT verification** — the holder-invariant fingerprint
`244c9ed9d8b2`, not the byte equality (`T219`), with four negative controls;
**web UI** (`curl -sI` on github.com) — not used, inadmissible per `T198`.
**Fingerprints throughout are `tr -d '[:space:]' | sha256sum | cut -c1-12`,
confirming `T215`'s recovery of the recipe — independently reproduced here on
three Apache-2.0 bodies from three owners, all `ddacef491153`.**

⚠️ **The regulatory half of this pass is NOT first-party.** Every date, rule
number and deadline in `T226`–`T227` is secondary (law-firm alerts, bank client
notes, consultancy briefs, trade press). **8 of 8 primary hosts refused** — see
`3029-G1`.

### 🪦 Gaps of this pass, declared

- **`3029-G1` — PRIMARY-SOURCE GAP, the FIFTH consecutive plane in this KB, and
  the cause is now a QUOTED DIAGNOSTIC rather than an inference.** All eight
  hosts probed returned `connect_rejected, HTTP 403`, and the proxy states
  *"this session's network settings don't allow this host"*: `esma.europa.eu`,
  `eu-t1.eu`, `acceleratedsettlement.co.uk`, `hkex.com.hk`, `apps.sfc.hk`,
  `saudiexchange.sa`, `sebi.gov.in`, `federalregister.gov`. **It is a host
  allow-list; route, format and language are irrelevant** — `legal`'s `3032-R5`
  closed that question in the negative for all twelve KBs and this pass
  reproduces it. **Escalate as an environment request, cumulative with prior
  passes' lists:** add the eight above plus `eur-lex.europa.eu`, `dtcc.com`,
  `euroclear.com`, `asx.com.au`, `fsa.go.jp`, `b3.com.br`, `cnbv.gob.mx`,
  `banxico.org.mx`, `cmfchile.cl`. **Unread as a result:** Reg. (EU) 2025/2075
  itself, the settlement-discipline delegated regulation, the ESMA High-Level
  Roadmap of 2025-06-30, the AST implementation plan and Playbook, the HKEX
  consultation conclusions, and SEBI's T+0 circulars.
- **`3029-G2` — the EU regulation NUMBER is single-sourced.** `Reg. (EU)
  2025/2075` amending CSDR Art. 5(2) comes from one FAQ; one bank page still
  described the amendment as in progress. **The date 2027-10-11 is corroborated
  across many sources; the regulation number is NOT. Do not cite the number to a
  client.**
- **`3029-G3` — two live date conflicts, both unresolved and both named.**
  Hong Kong: **Q4 2027** (HKEX April 2026 consultation paper) vs **H2 2028**
  (Bloomberg, November 2026) — nine months apart. Chile, Colombia and Peru:
  **Q2 2027** (SWIFT) vs **H2 2027** (BNY, BofA). **Both need the primary
  source.**
- **`3029-G4` — the UK 06:00 vs EU 23:59 deadline question is OPEN, and it is the
  most commercially consequential unresolved item on this plane.** The two are
  stated on different clocks by secondary sources; whether they are compatible or
  conflicting decides whether a dual-market firm needs one pipeline or two.
- **`3029-G5` — Middle East and Africa: PARTIALLY PAID after five consecutive
  passes of total absence.** **Saudi Arabia measured for the first time** (T+2;
  negotiated trades T+0–T+5 with a T+2 default; Edaa settlement, Muqassa CCP; CMA
  opened to all foreign investor categories from 2026-02-01) — and **one source
  (RBC) claims Saudi T+0, which contradicts the rest and is assessed as
  outdated; declared, not resolved.** **UAE and South Africa (JSE/Strate) remain
  unmeasured**, as does all of Africa. **The gap is now Africa plus the UAE, not
  all of MEA.**
- **`3029-G6` — China not measured at all**, and no claim is made about A-share
  settlement. India was measured; Singapore was not.
- **`3029-G7` — the Brazilian February 2028 date is described by its own sources
  as an intention rather than a confirmed date**, and B3 was not reachable.
- **`3029-G8` — NOTHING WAS EXECUTED.** No instruction was parsed with Prowide,
  no BPMN timer was deployed, no Tradista instance was stood up. **Patterns
  113–118 are composition over pieces whose licences and liveness were verified
  byte-by-byte, but whose interoperation was NOT tested.** Pass 28 executed a
  first-party benchmark; this pass did not, and says so.
- **`3029-G9` — the licence metrology ran on 26 files across 24 repos, not on the
  plane's full census.** The new modes (`T221`) and probe defects
  (`T219`, `T224`) are **sample findings; their frequency across the fleet's
  ~1,200 cited repos is unknown.** 📌 **`T224` in particular should be re-run as
  a sweep, because it can only ever have produced FALSE ABSENCES, and those were
  published.**

## 30. The payment-reversal plane (pass 30, 2026-12-10)

**Plane: undoing an executed payment — the return message, the statutory clock
and the request a counterparty may refuse.** Nominated twice: by pass 24, with
an explicit warning to census `chargeback` before opening it, and by `legal`
pass 34, which predicted from its own plane that this industry would show
"enormous substrate on the PAYMENT and a hole on the REVERSION." **Both were
right, and the census moved the plane off the card rails**, which this KB
already covers, onto the irrevocable credit transfer, which it did not.

Twelve findings (`T228`–`T239`). **Five are corrections to measurements this
fleet is actively using, and one of those corrects a number that has been quoted
in at least three KBs.**

### T228 — 🥇🥇🥇 Unquoted phrase inflation reaches 57× on this plane, and it has been inflating a figure the fleet cites across industries

Pass 29's `T218` established that unquoted GitHub phrase search inflates. **This
pass applied it before writing anything and the result changed the plane's
headline numbers.** Every pair measured on the same day, same token:

| Query | Unquoted | Quoted | Factor |
|---|---|---|---|
| `exceptions and investigations` | 201 | **0** | ∞ |
| `payment return message` | 19 | **0** | ∞ |
| `dispute management payment` | 87 | **0** | ∞ |
| `estorno pagamento` | 31 | **0** | ∞ |
| `request for return of funds` | 9 | **0** | ∞ |
| `clawback payment` | 8 | **0** | ∞ |
| `sepa recall` | 4 | **0** | ∞ |
| `payment exception management` | 114 | **2** | 57× |
| `payment recall` | 141 | **7** | 20× |
| `wire recall` | 20 | **1** | 20× |
| `payment cancellation request` | 16 | **1** | 16× |
| `chargeback dispute management` | **26** | **2** | **13×** |
| `upi chargeback` | 11 | 2 | 5.5× |
| `devolucao pix` | 8 | 1 | 8× |
| `ach return` | 43 | 20 | 2.2× |
| `chargeback representment` | 21 | 10 | 2.1× |
| `nacha return code` | 6 | 4 | 1.5× |
| `chargeback` | 1,556 | 1,556 | 1.0× |
| `clawback` | 249 | 249 | 1.0× |
| `contracargo` | 25 | 25 | 1.0× |
| `camt.056` | 6 | 6 | 1.0× |

🔴🔴 **`chargeback dispute management` = 26 is an artefact, and it is in
circulation.** `gaming` measured 26 on this phrase; this KB's pass 24 gap
register records 26 and nominated the plane on it; this pass reproduced 26
unquoted. **Quoted, it is 2.** ⇒ ***Any fleet conclusion resting on "26 repos,
ceiling 1★" should be restated as "2 repos, ceiling 1★" — which does not weaken
the conclusion, it strengthens it by an order of magnitude.***

🟢 **The rule, sharpened past `T218`: single-token queries are immune (1.0× in
4/4 cases), and inflation scales with the number of common words in the
phrase.** `contracargo` and `camt.056` are exact because they are one token;
`exceptions and investigations` is infinitely inflated because all three words
are ordinary English. 📌 **Quote every multi-word GitHub query in all twelve
KBs. The terms most worth measuring are the ones regulators write, and those are
always phrases.**

🔵 **And a note in the other direction, because it saved this plane:** the
*in-file* virginity census used `grep -oiF`, i.e. substring matching, which
pass 29's `T217` showed can inflate wildly. **Substring matching can only ever
over-count, so a census result of 0 is immune to it.** Every virginity claim
this pass makes is a 0 (`pacs.004` 0, `camt.056` 0, `payment return` 0,
`error resolution` 0, `clawback` 0, `estorno` 0, `contracargo` 0, `Article 73`
0, `return code` 0, `1026.13` 0). **The non-zero results were attributed by
reading the lines, not by trusting the count** — which is how the card half of
this plane was found to be already occupied and handed back to Pattern 17.

### T229 — 🥇🥇🥇 The law of this plane: open source follows the ADJUDICATOR, not the money and not the message

`legal` pass 34 left this fleet the statement that *"the open layer covers the
finite good while it behaves as INFORMATION and disappears at IRREVERSIBLE
CONSUMPTION."* **This plane is the strongest available test, because reversing a
payment is precisely the act of undoing an irreversible transfer — and the
result refines the statement rather than confirming it.**

The hole is not where money moves, and it is not in the vocabulary:

- **The message layer is complete, permissive and active.** `moov-io/ach`
  (Apache-2.0, 575★, pushed **2026-12-10**) enumerates **all 71 Nacha return
  reason codes** in `addenda99.go`, including `R11` and `R17` — the codes an
  RDFI uses to return an *improper reversal*.
- **The lifecycle layer is enormous — on one side only.** `juspay/hyperswitch`
  (Apache-2.0, **46,467★**, pushed 2026-12-10) models a dispute through
  `PreDispute → Dispute → PreArbitration → Arbitration → DisputeReversal`, with
  `DisputeWon` and `DisputeLost` as terminal states.
- **On the other side it is zero.** `"exceptions and investigations"` **0**,
  `"request for return of funds"` **0**, `"swift gpi stop and recall"` **0**,
  `"sepa credit transfer recall"` **0**, `"iso20022 payment cancellation"` **0**,
  `"rtp request for return of funds"` **0**.

🥇🥇🥇 **The discriminator is visible in `hyperswitch`'s own field names.**
`connector_dispute_id` is the case id *the scheme* issued. `challenge_required_by`
is documented in source as *"Evidence deadline of dispute sent by connector."*
`PreArbitration` and `Arbitration` are the card networks' escalation ladder,
lifted verbatim. ⇒ ***The 46,467★ permissive dispute lifecycle that exists is a
CLIENT of an external adjudicator. It can model `DisputeWon` because somebody
else decides who won.***

On an irrevocable credit transfer nobody decides. The remedy is a request to a
beneficiary who may refuse, and `won`/`lost` have no referent. **So the enum
does not exist, and neither does the code.**

🟢 **The refined law, and it is falsifiable: the open layer models a process up
to the point where the outcome stops being derivable and starts being
somebody's decision.** `legal`'s "irreversible consumption" is a special case —
the general case is **the absence of a decidable rule.** This also explains
`legal`'s own plane better than `legal`'s formulation did: licence resale has no
code not because extinguishing a copy is irreversible, but because whether the
extinction counts is a judgement no rulebook resolves.

### T230 — 🥇🥇 Pass 29's two fingerprints replicate on eight new files, and `legal`'s arithmetic is confirmed but stays retired

**This pass ran BOTH instruments, because `legal` pass 34 nominated its
arithmetic model and pass 29 had already replaced it. Pass 29 is right and its
instrument stands.**

**MIT — pass 29's `T219` fingerprint: 4/4 verbatim.** Normalise the title,
delete every `^Copyright…$` line, strip all whitespace, SHA-256[:12]:

| Repo | Raw bytes | Holder | Chars | Fingerprint |
|---|---|---|---|---|
| https://github.com/Beneficial-Strategies/Iso20022Library | 1,066 | `Jeff Ward` | 869 | **`244c9ed9d8b2`** |
| https://github.com/krishyaa06/prism-payroute | 1,072 | `Soumya Bhandare` | 869 | **`244c9ed9d8b2`** |
| https://github.com/amirizalrahmat0799/instant-transfer-switch | 1,078 | `Ahmad Amirizal Rahmat` | 869 | **`244c9ed9d8b2`** |
| https://github.com/mendesalexandre/pix-sicredi | 1,082 | `Alexandre Teixeira Mendes` | 869 | **`244c9ed9d8b2`** |

🔵 **`legal`'s corrected arithmetic also lands 4/4 at residue 0** (`bytes(no CR)
− indent − bytes(HOLDER NAME) = 1,057`), so its correction — that the subtrahend
is the holder NAME, not the copyright LINE — is confirmed in a second industry.
📌 **But it stays retired, for pass 29's reason: the arithmetic is biased
against non-ASCII holders, incorporated entities, year ranges and transferred
stewardship, and all four files here are single-holder ASCII with a single year,
i.e. exactly the easy case. One value, no arithmetic.**

**Apache-2.0 — pass 29's `ddacef491153` / 8,641 chars: 5/8 canonical**, the
three deviations each decomposed below: `prog-nov/iso20022-struct-go`,
`prog-nov/addon-iso20022`, `prog-nov/iso20022-messages-for-go`,
`SuricatoAviones/isobridge` and `juspay/hyperswitch` all return
**`ddacef491153`**. 🔵 **`T220` confirmed again without being re-derived:
`hyperswitch` and `iso20022-messages-for-go` are 11,358 B and the other three
11,357 B, and the fingerprints are identical — the delta is the leading newline
pass 29 already proved.**

### T231 — 🥇🥇🥇 The whole-file Apache fingerprint has a FALSE-POSITIVE mode, because the appendix is a template the licence itself tells you to fill in

**`Mbanq/iso20022` (Apache-2.0, 6★) fails pass 29's fingerprint and is
perfectly, instructedly canonical.** Whole file 11,362 B, collapsed 8,646 chars
/ `3ce77ec6df41` — **+5 chars, DEVIATES.** The +5 is isolated to exactly one
word-level opcode, and it is **inside the appendix**:

```
canonical appendix : [yyyy] [name of copyright owner]
Mbanq's appendix   : [2025] [BAAS Corporation d/b/a Mbanq]
```

**Cut at `APPENDIX: How to apply` and the two normative bodies are
byte-identical** — collapsed **7,717 chars / `c3716932c584`** for both.

⇒ 🥇🥇🥇 ***The Apache-2.0 appendix is not part of the grant; it is a form the
licence instructs the licensor to complete. A whole-file fingerprint therefore
reports every publisher who followed the instructions as a deviation.*** Mbanq
did the correct thing and the instrument punishes it.

🟢 **The division of labour, and it resolves the two recipes this fleet is now
carrying:**

| Question | Instrument | Anchor measured this pass |
|---|---|---|
| **Is the GRANT canonical?** (the adoption question) | Cut at `APPENDIX: How to apply`, then collapse | **7,717 chars / `c3716932c584`** (pass-29 normalisation) or **9,129 B / `59d8f0ba87ad`** (`legal`'s `3034-R3` normalisation) |
| **Has the FILE changed at all?** (the tampering question) | Whole file, collapsed | **8,641 chars / `ddacef491153`** |

⚠️ **The two numbers for the body are the same body under two normalisations —
exactly the 9,129-versus-9,131 trap `legal` warned about. Publish the recipe
beside the hash or the next pass spends itself reconciling identical texts.**
📌 **Operational rule: the whole-file fingerprint DETECTS, it does not
ADJUDICATE. On a miss, diff — and the first question is whether the change is in
the appendix (lawful) or in the body (not).** Without that step, `Mbanq` and the
next finding are indistinguishable, and they could not matter more differently.

### T232 — 🔴🔴 An SPDX `Apache-2.0` badge over a licence whose NORMATIVE BODY has been edited — the case `T231`'s rule exists to separate

`sebastienrousseau/camt-exceptions` (1★, pushed 2026-12-09) reports
**Apache-2.0** through the API, the badge and the repo page. `LICENSE` is
**10,287 B**, collapsed **8,190 chars / `ea453aa19ac4`**, and contains **no
`APPENDIX` header at all**. Word-level diff against canonical gives exactly two
non-equal opcodes:

1. 🔴 **an inserted word inside §1's definition of *Contribution*** — canonical
   *"submitted to Licensor for inclusion in the Work"*, this file *"submitted to
   **the** Licensor for inclusion in the Work"*. **This is in the grant, not the
   appendix.**
2. the appendix boilerplate **filled in** with `Copyright 2026 Sebastien
   Rousseau` and inlined after the body with the `APPENDIX:` header deleted
   (+556 B, 82 words).

⇒ 🔴 **Opcode 2 is Mbanq's lawful act; opcode 1 is not.** The intent is plainly
Apache-2.0 and the inserted article is plainly a retyping slip, **but §4 of
Apache-2.0 requires the licence to be retained, and a body that does not match
cannot be certified from the SPDX id.** ⚠️⚠️ **A mode this KB's register does
not yet contain** — pass 29's `T221` recorded the eleventh as *version-dependent*;
the modes catalogued so far are bespoke texts, specification licences,
noncommercial grants, directory-scoped hybrids and version-dependence. **None of
them is "canonical licence, retyped slightly wrong."**

⚠️ **Instrument defect in `legal`'s `3034-R3` recipe, found here:** it cuts at
`APPENDIX: How to apply`. **When the appendix is absent, a naive implementation
silently falls through and hashes the whole file**, yielding a number that is not
comparable with the body anchor and reads as an unknown licence. 🟢 **Fix:
detect the absence of the marker and report it as a shape, not as a length.**

### T233 — 🔴 A `NOASSERTION` that is canonical Apache-2.0 reformatted as Markdown, decomposed to residue 0 — a NEW CAUSE for a known mode

`dvbern/iso20022` (16★, Swiss, pushed 2026-08-19) reports `NOASSERTION`.
`LICENSE.md`, 10,234 B, collapsed **8,614 chars / `57e1b013aa1d`**. Under
`legal`'s body normalisation it is 9,180 B, which decomposes exactly:

```
9129  canonical normative body (59d8f0ba87ad)
 +36  nine section headings promoted to "###"
 -16  the four "(a) (b) (c) (d)" sub-clause markers of section 4, converted to Markdown list syntax
 +22  the leading "## License Information" heading
  +9  three ``` code fences
----
9180  measured  ->  residue 0
```

**Pass 29's `T223` already established that `NOASSERTION` on this KB's planes
usually hides a permissive grant — six of eight top repos, all permissive. This
is a confirmation of that mode with a cause `T223` did not contain:** its six
cases were bespoke texts and specification licences, **where the classifier
declined because the text was genuinely non-standard. Here the text is
canonical and the classifier declined because of the file extension and Markdown
chrome.** 📌 **Add `LICENSE.md` plus a Markdown-chrome stripper to the fleet's
licence reader; a 16★ European payments library is adoptable and its repo page
says nothing.**

### T234 — 🔴🔴 The second PolyForm Noncommercial in this KB, and it sits on the ONLY repo that names this plane's standard family

`"exceptions and investigations iso20022"` returns exactly **one**
repository: `ChRotsides/reconcile` (0★, pushed 2026-11-07), badge
`NOASSERTION`. Its `LICENSE` is 5,275 B and is **PolyForm Noncommercial License
1.0.0** — free for research and noncommercial purposes, **commercial use by
separate agreement with the author only.**

**This is not a new mode: pass 26's `T169` already found PolyForm Noncommercial
on `ctoldigital/axuse` (819★, 4,666 B / `1745b3b09051`), and recorded that
PolyForm stood at 0 occurrences in this KB before that pass.** What is new is
**the second instance, in a different industry plane, with a different byte
count**, and the structure is worth recording:

| Component | Bytes | Collapsed fingerprint |
|---|---|---|
| Whole file | 5,275 | `0bc9d757dc7e` (4,445 chars) |
| Author's custom preamble — `Required Notice`, commercial-contact clause, third-party data carve-out naming `FinRCA-AI-Bench` | **712** | — |
| PolyForm licence text from `# PolyForm Noncommercial License 1.0.0` | 4,563 | `6b2cfa8a776c` (3,820 chars) |

⚠️ **Honest limit: 4,563 B does not reconcile with `T169`'s 4,666 B, and this
pass did not fetch `axuse`'s file to find out why (`3030-G12`).** The 712 B
preamble is isolated; the remaining 103 B difference between the two PolyForm
texts is **unexplained, not explained away.**

⇒ 🔴 **The commercial consequence is the finding: the single project in the world
that names the ISO 20022 message family built for this plane cannot be used by
Globant or by a client, and `NOASSERTION` is the only warning GitHub gives.**
📌 **Of the three `NOASSERTION` repos measured this pass, two hide a usable
permissive grant and one hides a prohibition. Pass 29 found the badge
anti-correlated with licence readability; this pass adds that it is also
anti-correlated with the DIRECTION of the surprise — and the expensive direction
is the one with no stars behind it to warn you.**

### T235 — 🥇 The named noise floors are QUERY-CLASS specific, and the fleet's blacklist should say which class each one belongs to

`legal` pass 34 nominated `chrisneagu/FTC-Skystone-Dark-Angels-Romania-2020` as
a fleet-wide negative control, after `gaming` had measured it independently.
**Re-measured today, third KB to do so: 330★, pushed 2024-04-12, still no
licence file — replicates exactly.**

🔴 **But it is ABSENT from the top 30 of all four of this plane's noisiest
queries** (`payment return message`, `payment recall`, `clawback`,
`wire recall`). ⇒ 🟢 **It surfaces in LICENCE-term queries, because it has no
licence file and its README carries `NOTICE` and licence prose. It is not a
floor for subject-matter queries, and used as a universal control it returns a
false "clean" reading.**

**This plane's floor is `Sfedfcv/redesigned-pancake`, which pass 29 ALREADY
placed on this KB's blacklist — and this pass confirms it in a new query
class**: 288★, no licence, **no README**, dead since 2021-05-16, description a
verbatim scrape of GitHub's own documentation chrome (*"Skip to content github /
docs Code Issues 80 Pull requests 35 Discussions Actions Projects 2 Se…"*).
**It is the top result of `payment return message` unquoted, above every real
payment repository.** Pass 29's Bee Movie cluster did not appear on this plane.

🆕 **One genuinely new named floor:** `yqmark/agreement` (29★, a privacy
policy), top result of `payment exception management platform` — the same
mechanism as the Bee Movie corpus (a long prose dump in `description`) with a
different text.

🟢 **Fleet rule, which is `legal`'s `T177` and pass 29's `T218` made
operational: the floor is a property of the corpus, and WHICH corpus surfaces is
a property of the query class. Tag every blacklist entry with the class it
belongs to — licence-term or subject-term — and carry one control of each.**
🔵 **And pass 29's better advice still holds: quote the phrase and most of the
class disappears without a blacklist at all.**

### T236 — 🥇🥇🥇 Four regions give four different answers to "can you get it back", and the difference is in KIND, not degree

Full regional detail and opportunities are in `intel/market.md`. The trend-line
statement:

| Region | Is there a right to reversal? | Who decides | What the client must therefore build |
|---|---|---|---|
| North America | **Only for enumerated ERRORS**, never for fraud | Nobody — the originator asserts an error and the RDFI may return it | An error-classification record and a 5-banking-day clock |
| EMEA | **Being legislated, not yet law** | Will be allocated by statute (PSD3/PSR) | A liability-allocation evidence trail, built before the rule lands |
| APAC (India) | **Yes, and newly rerouted** | NPCI, by rulebook, with deemed outcomes | Integration with a scheme that decides automatically on a deadline |
| LATAM (Brazil) | **Yes, and mandatory** | The central bank's own mechanism | Multi-layer tracing and a contestation response inside a fixed window |

🥇🥇🥇 **The inversion worth carrying: the two regions with the WEAKEST open
source supply have the STRONGEST adjudicators.** Brazil's MED and India's UDIR
are the only push-rail regimes on Earth where a public authority actually rules
on a credit-transfer return — and `"devolucao pix"` quoted is **1** repo and
`"upi chargeback"` quoted is **2**, both at ceiling 1★. ⇒ **This is the sharpest
available test of `T229`, and it is not yet decided**: either the law needs a
lag term, or `T229` is wrong that the adjudicator is sufficient. See the
prediction below — **it is datable, which is rare.**

### T237 — 🥇 The unlicensed three-month "AI-native platform" cluster, now a cross-industry pattern

`"payment exception management"` quoted returns **2**; the surrounding
unquoted census surfaced three repositories describing themselves as payment
reconciliation and exception-management platforms, **all 0★, none with a licence
file, all pushed within eleven weeks**: `darshilpatel16/ExceptionZero`
(2026-09-11), `gaurvijain75/payrecon-ai` (2026-11-20),
`gowthamkilari/PayRecon` (2026-11-30).

📌 **`legal` pass 34 found the same shape in licence resale**, where ten of the
top twelve results for `software license resale` were one May-2025 bootcamp
exercise for a company its own authors described as fictional. ⇒ 🟢 **The
pattern generalises: on a plane that has a real duty and no adjudicator, the
open layer fills with freshly-generated unlicensed scaffolding rather than with
maintained code. A census that counts repositories without reading their age,
stars and licence will report this as an emerging ecosystem.** ⚠️ **It is not
supply. Do not cite any of the three to a client.**

### T238 — 🥇 This KB's own declared contradiction about Brazil's MED windows is RESOLVED: the numbers measure different actors

`intel/market.md` line 8843 carries an **OPEN** gap from pass 20: *"Brazil MED
2.0 windows and refund speed — 80 days vs 30→80 days vs a 10-day notice;
11 days vs 96 hours."* **The three figures are not in conflict; they belong to
three different parties**, which is why every attempt to reconcile them as one
window failed:

- **80 days** is the window in which the *receiver* of a Pix may **contest** a
  return that MED has already executed — raised **from 30 to 80** effective
  **2026-09-01** by **Instrução Normativa BCB 766 of 2026-07-27**, published in
  **version 8.5 of the DICT Operational Manual**.
- **11 days** is the period within which funds may be **recovered** after a
  contestation, per the central bank.
- The **10-day** and **96-hour** figures are the *victim's* notification and the
  *PSP's* response leg, which pass 20 recorded from a different source class.

⇒ 🟢 **Gap partially closed: the contestation window is dated, instrumented and
attributed.** ⚠️ **Still secondary-source only — `bcb.gov.br` was not reachable
this pass (`3030-G1`), so IN BCB 766 and DICT manual v8.5 are cited from
practitioner and press reporting, not read.** 📌 **The lesson is reusable across
the fleet: when three numbers for "the same window" will not reconcile, the
error is almost always that they are different ACTORS' windows. Ask whose clock
before assuming a source is wrong.**

### T239 — 🔴🔴 Two of this session's four liveness channels cannot distinguish a real repository from one that does not exist, and the scheduled task specifies one of them

**This outranks a plane finding, because it invalidates a verification step the
fleet believes it is performing.** Probed today against a real repository
(`moov-io/ach`) and a deliberate control
(`this-repo-should-not-exist-xyzq/control-negative`):

| Channel | Real repo | Control | Discriminates? |
|---|---|---|---|
| `curl -sI https://github.com/<owner>/<repo>` | `rc=0`, **HTTP 403** | `rc=0`, **HTTP 403** | **NO** |
| `gh api repos/<owner>/<repo>` | `"GitHub access to this repository is not enabled"` | identical message | **NO** |
| `gh api search/repositories -f q=repo:<full_name>` | `total_count = 1` | API error | **YES** |
| `curl raw.githubusercontent.com/<r>/HEAD/README.md` | `200` | `404` | **YES, positive-only** |

🔴🔴 **`curl -sI` on `github.com` returns HTTP 403 for everything in this
session, including repositories that do not exist.** The scheduled task's own
specification says *"Verify every URL before writing it (`curl -sI`). A 404 is
not a finding."* ⇒ ***In this environment that instruction cannot verify
anything: it returns an identical result for a live repository and for a
fabricated one. A pass that follows it literally ships an unverified citation
list while believing it verified.***

🟢 **Use `search/repositories?q=repo:<full_name>` as the existence channel.** All
28 repository URLs cited by this pass were verified on it, with the negative
control failing it.

⚠️ **The second working channel has a false-negative mode that must be stated or
it reads as absence:** the `raw` README probe returned **404 for two
repositories that certainly exist** — `Jazum98/contracargos` and
`Sfedfcv/redesigned-pancake` — **because neither has a `README.md`.** 🟢 **A 404
there means "no file at this path", never "no repository". It is a confirmation
channel only.** 🔵 **This is the same class of defect as pass 29's `T224`,
which found the licence-absence probe returning a false absence on an 844★ repo:
in both cases a positive-only probe was being read as a two-sided test.**

🔵 **`gh api repos/<owner>/<repo>` fails for a third and different reason worth
separating: its message is this session's repository-scope restriction, not a
GitHub 404.** That is a permission, not a defect — but it is indistinguishable
from absence, which makes it equally useless here.

### 🪦 Gaps of this pass, declared

**An informed gap is information; silence looks exactly like coverage.**

- **`3030-G1` — PRIMARY-SOURCE GAP, the SIXTH consecutive plane in this KB, and
  the host list is now cumulative across eight passes.** Not one primary
  regulatory or rulebook text was read. Unreachable at the network layer:
  `www.nacha.org`, `www.npci.org.in`, `www.bcb.gov.br`, `www.ecb.europa.eu`,
  `eur-lex.europa.eu`, `www.federalreserve.gov`, `www.theclearinghouse.org`,
  `www.europeanpaymentscouncil.eu`. **Every date, window, reason code
  entitlement and quoted phrase in this pass's regulatory material is
  practitioner commentary or trade press.** By contrast the repository layer is
  primary-grade: `api.github.com` and `raw.githubusercontent.com` answered, so
  every licence was read byte by byte. ⚠️ **`github.com` HTML is NOT reachable
  either — see `T234`, which is a measurement defect and not merely a gap.**
  **Cost to close: one session with those hosts allowed.**
- **`3030-G2` — THE NACHA REVERSAL RULE IS CITED FROM COMMENTARY AND THE
  SOURCES CONFLICT ON ONE NUMBER.** The enumerated error grounds, the 5-banking-day
  transmission window, the `REVERSAL` description requirement and the
  identical-field requirement are consistent across sources. **But R11's return
  window is given as 60 days by one source and as a two-banking-day deadline for
  R17 by another, and these were not reconciled.** ⚠️ **Do not put an ACH
  reversal deadline in a client proposal until the Nacha Operating Rules are
  read.**
- **`3030-G3` — FEDNOW AND RTP WERE NOT ESTABLISHED AT ALL.** `"rtp request for
  return of funds"` returns 0 repos, and **no source on FedNow's or RTP's return
  or recall process was located.** The claim that both are irrevocable with a
  request-for-return-of-funds remedy is **general knowledge, explicitly
  unverified here.** 🔴 **This is the cheapest high-value item left open: it is
  the US half of the plane's central asymmetry, and the asymmetry is the pass's
  main finding.**
- **`3030-G4` — THE NPCI UNIFIED AGENT PROTOCOL IS THE MOST VALUABLE AND LEAST
  VERIFIED ITEM IN THIS PASS.** That AI agents may initiate UPI payments without
  per-transaction approval, and that UPI has no chargeback backstop for such a
  payment, rests entirely on secondary reporting — **one source states NPCI
  declined to comment, another describes the protocol as announced in September
  2026.** ⚠️ **If true it is the first rail on Earth where an agent moves money
  with no adjudicator behind it, which is this KB's subject exactly. It must be
  confirmed against NPCI before it appears in any proposal.**
- **`3030-G5` — THE UPI DISPUTE DATES CONFLICT THREE WAYS AND ONE FALLS INSIDE
  13 DAYS OF THIS PASS.** Reported: a **2026-12-23** reroute of applicable P2M
  disputes from the beneficiary bank to the Payee PSP; a **15-calendar-day**
  beneficiary-bank window from **2026-08-01**; and a uniform **45-calendar-day**
  chargeback window from **2024-07-25**. 📌 **The 2026-12-23 item is the single
  fact most likely to have changed by the next pass — check it first.**
- **`3030-G6` — APAC OUTSIDE INDIA IS ENTIRELY UNMEASURED, AND LATAM OUTSIDE
  BRAZIL IS NEARLY SO.** Japan, Singapore, Hong Kong, China, Korea and ASEAN
  were not reached on this plane. Mexico's SPEI *devolución* was censused in
  code only (`"spei devolucion"` **0**) and no Mexican instrument was read;
  Chile, Colombia, Peru, Argentina and Uruguay were not reached. ⚠️ **The
  Spanish and Portuguese census WAS run and it paid** — `contracargo` returns
  25 repos and `estorno pagamento` 31 unquoted, supply an English query never
  sees — **so the LATAM zero here is a language-checked zero for Brazil and
  Mexico only, not for the region.**
- **`3030-G7` — AFRICA AND THE GULF WERE NOT REACHED, FIFTH CONSECUTIVE PASS.**
  Declared, not inferred. 🔵 **One incidental observation that is not a
  measurement: `erilshackle/vinti4net-php` (MIT, 2★) integrates SISP/Vinti4 in
  **Cabo Verde** and implements an *estorno* method. It surfaced from a
  Portuguese query aimed at Brazil. A deliberate Lusophone-Africa census is a
  30-minute item nobody has run.**
- **`3030-G8` — THE REVERSAL LIFECYCLE WAS NEVER EXECUTED AGAINST A TEST
  RAIL, AND THIS IS THE FLEET'S SEVENTH CONSECUTIVE PASS SHIPPING UNEXECUTED
  RECIPES.** Patterns 119–125 are unrun. ⚠️ **Pattern 121 needs no counterparty,
  no credential and no test network: `prog-nov/iso20022-messages-for-go` and
  `sebastienrousseau/camt-exceptions` are both Apache-2.0, and generating a
  `camt.056` and validating it against the XSD is a laptop task. It is the most
  executable recipe on this plane and it was still not run.**
- **`3030-G9` — THE `camt-exceptions` ALTERATION WAS NOT REPORTED UPSTREAM, AND
  THE SWEEP IT IMPLIES WAS NOT RUN.** `T231` is a single file. **How often an
  SPDX badge sits over an altered licence body across this fleet's ~1,200 cited
  repositories is unknown**, and the only instrument that catches it is a
  fingerprint miss followed by a word-level diff. 📌 **Opening an issue on
  `sebastienrousseau/camt-exceptions` is the cheap high-value action and was NOT
  done this pass.** Same for the licence absence on
  `DimitryIvaniuta/chargeback-dispute-workflow-secure` and
  `nepodeveloper/clearcase-dispute-platform`.
- **`3030-G10` — THE FLEET'S FINDING-ID SPACE IS STILL COLLIDING, AND THIS PASS
  IS AN INSTANCE.** This pass is `financial` pass 30 and its gap ids are
  `3030-Gn`; `legal` pass 30 would have produced the identical prefix.
  `legal`'s `3034-G8` nominated prefixing ids by industry and it has not been
  adopted. **Unresolved, and now demonstrated rather than predicted.**
- **`3030-G12` — THE TWO POLYFORM TEXTS IN THIS KB DO NOT RECONCILE AND THE
  DIFFERENCE IS UNEXPLAINED.** `T234`'s licence text is 4,563 B after the 712 B
  author preamble is removed; `T169`'s `ctoldigital/axuse` is recorded at
  4,666 B. **103 B unaccounted for, because `axuse`'s file was not re-fetched
  this pass.** 🟢 **Two-minute item: fetch it, collapse both, and either publish
  a PolyForm Noncommercial 1.0.0 anchor for the fleet or name the variant.**
  📌 **A licence family with no published anchor is the condition that produced
  `T231` and `T232` for Apache — PolyForm is now the family most likely to
  repeat it, and it is the family where being wrong forbids the engagement.**
- **`3030-G11` — Carried, not adopted, and not of this plane:** the FINOS /
  Linux Foundation 2026 report on AI and open source in financial services,
  surfaced 2026-08-31, **now the eighth consecutive pass deferred** and still
  the single document most directly about this KB's own subject; the CKP
  (Belgium) / FICP (France) item of `retail` 26, **sixteenth** pass untouched;
  and the `energy` 32/33 entity question, **twelfth** pass untouched and still
  not this industry's to close.

### 🆕 The falsifiable prediction this pass leaves, and it is datable

> **Leg 1 (the adjudicator test — the direct test of `T229`).** India reroutes
> applicable P2M UPI disputes to the Payee PSP on **2026-12-23**, and Brazil's
> MED has been mandatory for all participants since **2026-02-02** with an
> 80-day contestation window since **2026-09-01**. `T229` says code follows the
> adjudicator. **Re-measure `"upi chargeback"`, `"npci dispute"`,
> `"devolucao pix"`, `"pix med"` and `"estorno"` quoted, in a pass after
> 2026-12-23. If any rises above ceiling 1★ with a licence file, `T229` is
> confirmed on its hardest leg: a public adjudicator recruits code where a
> commercial one already did. If all four remain at ceiling 1★ twelve months
> after Brazil's mandate, `T229` is REFUTED as stated** — the adjudicator is
> necessary but not sufficient, and the missing term is a commercial
> counterparty who pays to win disputes.
>
> **Leg 2 (the licence sweep).** Re-fingerprint the six Apache bodies measured
> here and confirm they are still **9,129 B / `59d8f0ba87ad`**, and re-measure
> `sebastienrousseau/camt-exceptions`. **If its body comes back at 9,129, the
> alteration was a transient retyping error and `T231` becomes a
> near-miss rather than a mode. If it persists, run the word-level diff as a
> SWEEP over this KB's Apache citations** — `3030-G9` exists because that sweep
> has never been run and can only ever have produced false "verbatim" calls.
>
> **Leg 3 (the quoted-census sweep, and it is cheap).** `T228` found a 13×
> inflation in a figure three KBs have cited. **Re-run every multi-word GitHub
> phrase count in this KB quoted, and record how many published numbers move.**
> The prediction: **the inflation is worst exactly on the regulator-written
> phrases**, because those are the ones made of ordinary English words. If that
> holds, every KB's "the duty exists and the code does not" claim is directionally
> right and numerically overstated, and the fix costs one pass.

## 31. The reusable-identity plane: the KYC channel (pass 31, 2026-12-11)

**Plane:** *reusable digital identity as the customer-onboarding channel* — the
government-issued credential (EUDI Wallet, mDL, Aadhaar/DigiLocker, MyInfo, CIN,
MOSIP-issued national ID) presented to a bank instead of a scanned document.
This plane has never been touched by this KB: `mosip`, `eudi`, `digital
identity`, `DigiLocker`, `openwallet`, `mDL` and `digital euro` returned **zero
hits across all 35,389 lines** before this pass.

### 31.1 🥇🥇🥇 PRIMARY LAW READ, AND IT CORRECTS EVERY SECONDARY SOURCE: THE EU DEADLINES ARE NOT DATES

Nine secondary sources — law firms, identity vendors, trade press — state the two
EUDI dates as hard calendar dates: **24 December 2026** (Member States provide a
wallet) and **24 December 2027** (banks must accept one). This pass read the
**consolidated Regulation (EU) No 910/2014 as amended by Regulation (EU)
2024/1183**, Articles 5a, 5b and 5f, as primary text.

**There is no calendar date in either operative clause.**

| Clause | What the primary text actually says | Bytes / `sha256` |
|---|---|---|
| **Art 5a(1)** | "each Member State shall provide at least one European Digital Identity Wallet **within 24 months of the date of entry into force of the implementing acts** referred to in paragraph 23 of this Article and in Article 5c(6)" | 13,402 B · `8a36a45bf5a4` |
| **Art 5f(2)** | private relying parties "…**no later than 36 months from the date of entry into force of the implementing acts** referred to in Article 5a(23) and Article 5c(6) and **only upon the voluntary request of the user**, also accept European Digital Identity Wallets" | 2,530 B · `9bb1acf253b2` |
| **Art 5b** | registration duties, triggered by intent and not by any clock | 2,806 B · `220fdd8253de` |

**The only calendar date in Article 5a is `21 November 2024`** — and it is the
deadline for the Commission to **adopt** the implementing acts, not for anything
to enter into force. Measured, not inferred: `grep -o -E "[0-9]{1,2}
[A-Z][a-z]+ 20[0-9]{2}" art-005-a.md | sort -u` returns exactly one line.

**Consequences, and they are commercial:**

1. Both deadlines are **relative clocks on an anchor the Regulation does not
   state**, and the anchor is **two separate sets of implementing acts**
   (Art 5a(23) *and* Art 5c(6)). The circulating dates are a **derivation**,
   consistent with an entry into force of 2024-12-24 — secondary sources
   independently report that Regulation 2025/848 on relying-party registration
   "applies from 24 December 2026", which fits — but **the derivation is nobody's
   published arithmetic**, and no source shows its work.
2. This is `§17` ("a date is not a durable fact") in its strongest form yet.
   Previous instances were dates that **moved**. This is a date that **was never
   in the law**. 📌 **Fleet rule: before pricing an engagement against a
   regulatory date, grep the primary text for the date. If the clause is
   relative, the deliverable is the anchor memo, not the countdown.**

### 31.2 🥇 FOUR DUTIES IN ART 5b AND 5f THAT NO SECONDARY SOURCE CARRIED, AND EACH IS AN ENGINEERING REQUIREMENT

Read from the primary text, absent from all nine secondary sources:

- **Art 5f(2) — the trigger is conditional, and one limb is self-inflicted.** The
  duty binds only where strong user authentication is "required by Union or
  national law" **or where it "is required by contractual obligation"**. A bank
  can bring *itself* into scope through its own contract terms. Scope is
  therefore a **bank-specific finding**, not a regional fact.
- **Art 5f(2) — "only upon the voluntary request of the user."** The bank owes an
  **accept path**, not a migration. Build a route that works when a user
  presents a wallet; do not budget a channel rebuild.
- **Art 5b(2)(c) + 5b(3) — the registered data list is a hard allowlist.**
  Registration must state "the data to be requested", and then: "Relying parties
  **shall not request** users to provide any data other than that indicated
  pursuant to paragraph 2, point (c)." Your OpenID4VP presentation request must
  be a **subset of your filed registration**. That is testable in CI.
- **Art 5b(9) — pseudonyms cannot be refused** "where the identification of the
  user is not required by Union or national law."
- 🔴🔴 **Art 5b(10) — the one that reclassifies an industry: "Intermediaries
  acting on behalf of relying parties shall be deemed to be relying parties and
  shall not store data about the content of the transaction."** An IDV vendor or
  BPO operating the wallet-acceptance path **is itself a relying party** and is
  **forbidden to store transaction content**. The prevailing IDV vendor model
  stores verification records. 📌 **This is the single most sellable sentence on
  the plane and it is one line of primary law.**
- **Art 5b(1) — registration is triggered by intent**, "where a relying party
  intends to rely upon" a wallet — so it is due **before** use and is
  independent of the 36-month clock. Also **Art 5b(8)**: the relying party must
  identify itself to the user (mutual authentication).
- **Art 5f(1)**: public-sector bodies must accept with **no grace period** — a
  different clause from the one that binds banks, and frequently conflated.

⚠️ **Evidence grade, stated and not inflated.** This is the **Lexifina git
mirror** of consolidated EU law (`lexifina/european-union-law`, HEAD
`cee7ccdd5d7f`), whose own index links the eur-lex CELEX
`32014R0910` and states "3 versions, latest in force 2024-10-18". The `sha256`
proves integrity **from the mirror**, not from the Official Journal. Grade:
*citable git mirror* — two grades above the trade press this plane would
otherwise rest on, and still not official. 🔵 **Channel credit: this is the
`legal` KB's pass-35 lesson applied, not discovered — "don't ask the publisher,
ask git." `eur-lex.europa.eu` remains unreachable from this environment.**

### 31.3 🥇🥇 THE LAW OF THE PLANE: THE DUTY AND THE SUBSTRATE ARE IN DIFFERENT REGIONS

Every prior plane in this KB found regulation **following** deployment. This is
the first plane where the region that legislated hardest is the region where the
thing **does not exist**, and the three regions with working deployment have no
duty at all.

| Region | Legal form of the instrument | Binding? | Clock | State of the substrate |
|---|---|---|---|---|
| **EMEA** | Regulation (EU) 910/2014 as amended, Arts 5a(1)/5b/5f(2) + implementing acts | **Yes** — on Member States, then on banks by name ("banking, financial services" enumerated in Art 5f(2)) | anchor **+24mo** / **+36mo**; derived as 2026-12-24 / 2027-12-24 | 🔴 **Zero certified wallets.** No Member State had a certified wallet as of 2026-11-30; the Commission had published no list in the OJ. 24 of 27 reported in September as expected to miss. Denmark's **AltID** live in production since 2026-06-03; Finland → 2027, Germany → reported 2027-01-02, Netherlands → late 2027, Sweden test from Dec 2026, Malta's tender bid deadline was 2026-12-09 |
| **North America** | FinCEN + Fed/FDIC/NCUA/OCC **staff FAQ**, 2026-09-08 (FDIC circulated as FIL-56-2026, per secondary) | **No.** Explicitly creates no new supervisory expectation and does not change BSA requirements; **banks do not have to accept** | in effect now | ✅ **20 states + 1 territory** issue mDLs (GSA, March 2026) |
| **APAC** | Australia **Digital ID Act** — *voluntary accreditation*; private-sector entry Nov/Dec 2026. Singapore: MAS treats **MyInfo** as "a reliable and independent source" (2018 circular). India: DigiLocker-issued Aadhaar is an **officially valid document** under the PMLA rules; **CKYC** central registry | accreditation voluntary; the India/Singapore instruments are *permissions*, not duties | AU private sector from 2026-11-30 **or** 2026-12-01 (sources differ) | ✅ Working at national scale for years. AU: 7 services accredited; Australia Post's accreditation **ended at its own request** 2025-10-31 |
| **LATAM** | 🔴 **None found.** Febraban reported in *talks* with the digital government secretariat on a cooperation agreement | **No** | — | 🟡 Being built. Brazil **CIN**: 45M (Feb 2026), 64M (Sep 2026), target ~130M by end-2026 — **three conflicting figures**. Peru issues the **DNI as a verifiable credential** on MOSIP eSignet + Inji |

📌 **The sales motion inverts with the region, and so does the risk register.**
In EMEA you sell against a clock for a product that **cannot be tested
end-to-end today** — there is no certified counterparty wallet to integrate
with. In NA/APAC/LATAM you sell a capability that **already works and nobody is
obliged to use**, so the buyer is a product owner chasing conversion, not a
compliance officer chasing a date. **Selling the EMEA deck in São Paulo names a
deadline that does not exist there; selling the LATAM deck in Frankfurt omits
the only reason the budget exists.**

### 31.4 🥇🥇 THE LICENCE SPLITS BY LAYER — AND THE TWO BIG STACKS SPLIT ON OPPOSITE LAYERS

**The EU reference implementation (`eu-digital-identity-wallet`) licenses by
layer, and the half a bank needs is the permissive half.**

| Layer | Repos (stars) | Licence | Bytes |
|---|---|---|---|
| Citizen **wallet app** | `eudi-app-android-wallet-ui` (245), `eudi-app-ios-wallet-ui` (93), `av-app-android-wallet-ui` (310) | **EUPL-1.2** | 13,961 B `7fe97aa18fcf` |
| **Server / relying-party** | `eudi-srv-verifier-endpoint` (69), `eudi-srv-pid-issuer` (43), `eudi-web-verifier` (38), `eudi-srv-wallet-provider` (6) | **Apache-2.0** | 9,425 / 9,424 B |
| **Libraries** | `eudi-lib-android-wallet-core` (66), `eudi-lib-jvm-openid4vci-kt` (48), `eudi-lib-ios-wallet-kit` (44), `eudi-lib-jvm-openid4vp-kt` (37) | **Apache-2.0** | 9,425 B |
| **The specification** | `eudi-doc-architecture-and-reference-framework` (**783 — the most-starred repo in the org**) | **CC BY 4.0**, badge says `NOASSERTION` | 249 B `642eba3b157b` |

A bank is a **relying party**. It needs the verifier, the issuer and the libs —
**all Apache-2.0**. It does **not** need the wallet app, which is the only
copyleft part. 📌 **So the correct answer to "can we build on the EU wallet?" is
yes for everything a bank touches, and the EUPL question never arises unless
someone proposes forking the citizen app. Nobody should.**

🔴 **And MOSIP — the substrate for LATAM, APAC and Africa — splits on the
EXACT OPPOSITE layer:**

| Layer | Repos | Licence |
|---|---|---|
| Core platform / auth server | `mosip/mosip` (90), `mosip/esignet` (44), `mosip/id-authentication` (23), `mosip/mosip-infra` (23), `mosip/pre-registration` (19), `mosip/commons` (19), `mosip/registration` (10) | **MPL-2.0** (16,725 B `1f256ecad192`) |
| **Client apps** | `mosip/inji-wallet` (**MIT**, 1,093 B `fa668fc3547b`), `mosip/android-registration-client` (**MIT**) | **MIT** |
| Documentation | `mosip/documentation` (55) | **CC0-1.0** |

📌 **EU: permissive server, copyleft app. MOSIP: copyleft server, permissive
app.** A studio rule of "we only build on permissive" therefore yields the
**opposite buildable half** depending on which continent the engagement is on.
The rule must be restated as *"identify the layer we will modify, then check
that layer"* — the org-level or badge-level answer is wrong in both directions
here. **MPL-2.0 is file-level copyleft: integrating with eSignet is fine;
modifying its files and shipping them is the part legal must clear.**

### 31.5 🔴🔴 71% OF THE IDENTITY-VERIFICATION CLUSTER CARRIES NO USABLE GRANT — AND THE "PERMISSIVE AND ALIVE" SURVIVORS ARE 2 OF 52

Measured this pass across five queries, deduplicated by repo, every repo ≥150
stars:

| Licence (SPDX badge) | Repos | Share |
|---|---|---|
| **`NONE`** (no licence file → all rights reserved) | **27** | 52% |
| **`NOASSERTION`** | **10** | 19% |
| MIT | 8 | 15% |
| Apache-2.0 | 6 | 12% |
| BSD-3-Clause | 1 | 2% |
| **Total distinct repos** | **52** | |

**37 of 52 (71%) carry no grant Globant can build on.** Then the survivors get
filtered twice more:

- **Permissive AND pushed since 2026-01-01: 5 of 52.** The other ten permissive
  repos are stale — the cluster's Apache-2.0 leader,
  `minivision-ai/Silent-Face-Anti-Spoofing` (**1,867★**), has not been pushed
  since **2023-10-03**; `zeusees/Zeusee-Face-Anti-spoofing` (674★) since
  **2019-11-18**.
- 🔴 **Two of those five are MIT wrappers around a licence-key-activated
  proprietary engine.** `FaceOnLive/Face-Recognition-SDK-Flutter` (254★) and
  `-ReactNative` (254★) carry a **canonical MIT `LICENSE`** (1,066 B
  `c281afc83538`) while the README documents
  `getMachineCode · setActivation · init · getLicenseStatus`, "license keys
  bound to your app id or machine code", and ships demo keys valid only for the
  vendor's own app ids. **The MIT grant is true and useless: it covers the
  binding, not the engine.**
- **One of the remaining three carries a non-commercial carve-out.**
  `facex-engine/facex` (356★, Apache-2.0 11,358 B `cfc7749b96f6`) states in its
  README: *"The top-level license is Apache 2.0. The detector header carries a
  **CC BY-NC-SA 4.0** notice and NN2 has its own license file."*

➡️ **Cleanly usable, alive and permissive: 2 of 52 (3.8%)** —
`facenox/face-antispoof-onnx` (286★, Apache-2.0 11,347 B `9df8ad985dda`, clean
in all four channels) and `VibeTensor/attestix` (610★, Apache-2.0 10,766 B
`8640a127d492`) — and **attestix does a different job** (identity *for* agents,
not *of* customers). **For the actual duty, the count is one.**

🥇 **And `facenox/face-antispoof-onnx` is the live, ONNX-packaged descendant of
the dead 1,867★ leader** — its README credits "Silent Face Anti-Spoofing project
by Minivision AI, licensed under Apache-2.0". **Star-sorting hides it: 1,867★
dead above 286★ alive.** `T32` confirmed again, with the new wrinkle that the
maintained successor is *findable only through the dead parent's README*.

### 31.6 🔴 THE 729★ TRAP: THE TOP "IDENTITY VERIFICATION AGENT" IS NOT OPEN SOURCE AT ALL

`FaceOnLive/IDV-Agent` — **729★, pushed 2026-12-11 (today)**, the top hit for
both `"KYC" agent AI` and `identity verification AI` — has **no licence file**
(`LICENSE`, `.txt`, `.md`, `LICENCE`, `COPYING` all 404) and its README sells
the model outright: the output is delivered "to your own private GitHub
repository" with "**a per-request license**", and "the engines **license
themselves on first start**". It is a commercial product with a GitHub front
door and a star count. 📌 **No licence file is not an oversight to be waived; it
is "all rights reserved". This repo is the plane's single most likely
procurement accident.**

### 31.7 🔴 THE REGULATOR OPENED THE DOOR IN NA FOUR MONTHS AFTER THE LIBRARY WAS ARCHIVED

`auth0-lab/mdl` (**91★, Apache-2.0** 10,176 B `1c46d7b2bed9`) — "Parse and
validate MDOC CBOR encoded binaries according to ISO 18013-5", the most-starred
mdoc parser — is **`archived: true`**, last push **2026-05-21**. FinCEN and the
four prudential agencies told US banks they may read an mDL for CIP on
**2026-09-08**. **The door opened four months after the most popular way through
it was archived.** The live replacement is `spruceid/isomdl` — **18★**, pushed
2026-12-04. A 91★-to-18★ step down, and the 91★ repo still ranks first.

### 31.8 🔴 LICENCE-CHANNEL DEFECT: THE KB'S OWN PROBE RETURNS "NO LICENCE" ON THE PLANE'S ONLY LIVE MDOC LIBRARY

`spruceid/isomdl` has **no `LICENSE` file** — the path 404s. Its grant is
**`license = "Apache-2.0 OR MIT"`** declared in `Cargo.toml` (2,798 B), with
`LICENSE-APACHE` (11,357 B) and `LICENSE-MIT` (1,077 B) beside it. The
verification method in `agents/top.md` probes `LICENSE` and variants, so it
reports **"NO LICENSE FILE FOUND"** on a repo that is in fact **dual permissive
— the most permissive state on the plane.** This is a **false negative in the
licence channel**, the first this KB has recorded (the documented defects were
all in the metadata channel).

📌 **Method correction, executable:** add two channels —
**(1)** `LICENSE-APACHE` / `LICENSE-MIT` / `LICENSE-BSD` (the Rust dual-licence
convention), and **(2)** the **package manifest** — `Cargo.toml`,
`package.json`, `pyproject.toml`, `pom.xml` — whose `license` field is a
first-class declaration, not a hint.

### 31.9 🔴🔴 THE APACHE-2.0 BYTE-LENGTH DISCRIMINATOR IS DEAD: ELEVEN DISTINCT LENGTHS, ALL GENUINELY APACHE-2.0

`agents/top.md` states the rule this KB has used for ten passes:
*"Apache-2.0 ≈ 11.35 kB"*. On this plane, files that are genuinely Apache-2.0
measure:

**9,424 · 9,425 · 10,176 · 10,766 · 10,772 · 11,340 · 11,347 · 11,357 · 11,358 · 11,373 · 11,402 B**

— eleven distinct lengths spanning **1,978 bytes**, a ±10% band. A gate
calibrated at 11.35 kB **rejects the entire EUDI reference implementation**,
which sits at 9,425 B — i.e. it rejects exactly the Apache-2.0 code a bank needs.

**Cause measured, not guessed.** The EUDI variant is 9,425 B / **132 lines** and
`grep -c APPENDIX` returns **0**: the "How to apply the Apache License to your
work" appendix has been deleted (−70 lines vs the canonical 202). It is also
**left-aligned** — `head -1 | cat -A` gives `Apache License$` where the
canonical text gives 33 leading spaces. **Two independent edits, neither
changing the grant.**

🥇 **And the finest instance this KB has measured: 9,424 vs 9,425 B differ by
exactly one trailing newline.** `cmp` → "EOF on wp.lic after byte 9424, in line
132"; `diff` → `\ No newline at end of file`. **Identical licence text, two
different `sha256` (`e5ed8489a947` vs `30251107b551`).** A bare-hash gate calls
`eudi-srv-wallet-provider` a different licence from `eudi-srv-verifier-endpoint`.
This closes the `pass-28` length-statistics triangle from the other side: bytes,
words and lines can match while content differs — **and content can match while
bytes differ by one.**

📌 **Replacement test, and it is two greps:**
`grep -c "END OF TERMS AND CONDITIONS"` ≥ 1 **and** a head match on
`Apache License.*Version 2\.0`. **Never a size band. Never a bare digest.**

### 31.10 THE ONLY GENUINELY AGENTIC THING ON THE PLANE IS 31★, WIRED TO A NATIONAL ID, AND ITS LICENCE CONTRADICTS ITSELF

`izzy-Ti/fayda-mcp` (31★, badge `NOASSERTION`, pushed 2026-10-19) is an MCP
server bridging AI agents to **Ethiopia's Fayda national ID via MOSIP eSignet**.

🔴 **Three channels, three answers.** Its `LICENSE` is **751 B** — the Apache-2.0
**short-form notice** ("Licensed under the Apache License, Version 2.0… You may
obtain a copy of the License at…"), not the licence; 751 B cannot be Apache-2.0
(measured 9.4–11.4 kB) and is not MIT (measured 1,062–1,093 B). Its README
**badge** says MIT, and its `## License` section says "MIT License. See
LICENSE for details." The file says Apache-2.0 by reference; the README says MIT
twice. **Unusable until the maintainer clarifies — and it is the only agent on
this plane wired to a live national ID system.**

🥇 **Its architecture, however, is the pattern to copy, and it is the privacy
boundary agentic KYC needs.** From the README: it returns **minimal boolean
predicates** — `identity_verified`, `age_over_18`,
`credential_signature_valid` — "strictly forbidding citizen biometrics, OTPs, or
demographic dumps from entering LLM contexts"; offline high-density QR
verification runs with "**no OIDC callback, no webhook, and no client private
signing key**" (authority public key only); and a scanned physical QR validates
issuer provenance while setting **`holder_authenticated=false`**, never
asserting `identity_verified` without live authentication — "copied/screenshotted
QR threat model is enforced fail-closed". 📌 **A 31★ repo out of Addis Ababa has
the correct agentic-KYC privacy design, and the fleet should copy the shape
rather than the code.** It also pairs with **Art 5b(10)**: boolean predicates
are the natural way to be an intermediary that stores no transaction content.

### 31.11 Discovery: `T218` confirmed, and one token that cannot inflate

| Query | Unquoted | `"Quoted"` | Factor |
|---|---|---|---|
| `identity verification agent` | 802 | **7** | **114×** |
| `KYC agent` | 758 | 124 | 6.1× |
| `onboarding agent` | 3,512 | 798 | 4.4× |
| `relying party` | 947 | 453 | 2.1× |
| `EUDI wallet` | 282 | 199 | 1.4× |
| `verifiable credential` | 678 | 492 | 1.4× |
| `eIDAS 2` | 90 | 55 | 1.6× |
| **`mdoc`** | **698** | **698** | **1.0×** |

🥇 **`mdoc` is this KB's first measured 1.0× — a single token with no
whitespace cannot be split, so quoting is a no-op.** 📌 **The corollary is
useful: when the domain has a one-word term of art, search it unquoted without
penalty, and prefer it as the discovery key. On this plane `mdoc` outperforms
every multi-word phrase.**

### 31.12 Informed gaps — measured, because silence looks like coverage

- **`3031-G1`** — `account aggregator india open source stars:>50` → **top hit was
  an OpenWrt config file at 375★.** Zero relevant results. **No open-source India
  Account Aggregator implementation found.**
- **`3031-G2`** — `EUDI wallet germany bundesdruckerei stars:>5` → **0 results.** A
  third-party blog reports Germany mirrored its national wallet (iOS, Android,
  backend) to GitHub; **this pass could not locate it.** Unresolved, forwarded.
- **`3031-G3`** — **no open-source code found** for Brazil's CIN/gov.br bank
  integration, nor for Mexico's CURP biométrica / RENAPO.
- **`3031-G4`** — **no Bacen circular or CNBV rule found** making CIN or gov.br an
  account-opening standard. For Mexico, the CNBV Circular Única de Bancos
  KYC/AML procedures and INE-padrón validation are reported **only by identity
  vendors**, not read. **No primary text was reached for any LATAM jurisdiction
  on this plane.**
- **`3031-G5`** — **LATAM has no instrument on this plane.** Stated, not inferred:
  Febraban is in *talks*; gov.br private-company login access was **unconfirmed
  as of October 2026**.
- **`3031-G6`** — `AML compliance agent LLM stars:>50 pushed:>2026-06-01` → **0
  results.**
- **`3031-G7`** — **the implementing acts themselves were not read.** The Art 5a(1)
  and 5f(2) clocks anchor on the entry into force of the acts under Art 5a(23)
  and Art 5c(6); this pass read the Regulation but **not those acts**, so the
  anchor date remains secondary. **This is the single highest-value thing the
  next pass can close** (Pattern 131).
- 🔵 **New environment fact for the fleet: GitHub org-listing endpoints are
  blocked here.** `gh api orgs/{org}/repos` → *"sessions are bound to their
  configured repositories"*. **The working substitute is
  `search/repositories -f q='user:<org> sort:stars'`**, which this pass used for
  every org census above. `search/repositories` with `repo:<slug>` also still
  produced its documented **false negatives** — `mosip/inji-wallet` (2,149 refs,
  MIT) and `eudi-srv-web-verifier-endpoint-23220-4-kt` (558 refs, Apache-2.0)
  both returned HTTP 422 "resources do not exist", while `mosip/mosip-platform`
  returned 422 **and genuinely does not exist** (0 refs). **Only `git ls-remote`
  discriminated.**

### 31.13 Conflicts printed unresolved

1. **EUDI relying-party date**: 2027-12-24 (most) vs "roughly a year after
   availability" vs "late 2027"; one law-firm source frames the whole timetable
   as "tasks to be completed by December 2027". **Primary text: +36 months from
   an unstated anchor (§31.1).**
2. **Australia private-sector entry**: 2026-11-30 vs 2026-12-01 (ACCC guidance).
3. **FinCEN FAQ date**: 2026-09-08 (most) vs 2026-09-09.
4. **Brazil CIN issuance**: 45M (Feb 2026) vs 64M (Sep 2026) vs ~130M target
   (end-2026) — three figures, one year.
5. **Peru**: "pilot, 500–1,000 registrations" (World Bank / MOSIP MoU framing)
   vs "now issues the DNI as a verifiable credential in a wallet called Peru
   Pass" (podcast, 2026). **Both printed; stage genuinely unclear.**
6. **EUDI wallets delivered**: "only three Member States have delivered a
   wallet" vs an index showing **no certified wallet in any Member State** as of
   2026-11-30. These are reconcilable — *delivered* ≠ *certified* — and the
   distinction is the finding: **certification, not delivery, is what Art 5f
   acceptance attaches to.**
7. **Adoption baseline for the industry** (unchanged from §1, restated with this
   pass's source): CCAF 2026 gives **81% adopting at some level** and **40% at
   advanced stages vs 20% of regulators**; fintechs lead incumbents **47% to
   30%** on advanced adoption and **57% to 45%** on agentic AI; **55%** of
   industry (and **76%** of large institutions) cannot measure AI value; **73%**
   name data privacy the top risk; advanced economies are **~7×** more likely to
   reach "transforming" than EMDEs. 📌 **That last ratio is the one to quote on
   this plane, because it is the gap the reusable-identity substrate actually
   closes.**

### T240 — 🥇🥇🥇 THE ANNEX TRAP IS A SPECIAL CASE OF A LEVEL TRAP: THE OPEN EU CORPUS HOLDS ZERO DELEGATED AND ZERO IMPLEMENTING ACTS

**This is the pass's headline, it answers the question `legal` pass 36 nominated
this industry for, and it is bigger than the question asked.**

`legal` `3036-R2` found that the AI Act's art. 6 cites `Annex III` seven times
while the corpus holds 113 articles and zero annexes, and nominated `financial`
to apply the same test to DORA's RTS/ITS and technical annexes. Applied here, the
test comes back with a **stronger and more general result.**

Measured 2026-12-11 against `lexifina/european-union-law` at `main`
(read over `raw.githubusercontent.com`; `manifest.json` = 1,781,271 B):

| Instrument present in the corpus | Count |
| --- | ---: |
| act folders in the EU index (`README.md`) | **167** |
| `dora/` — Regulation (EU) 2022/2554 | **1 version, `as enacted, in force 2023-01-16`** |
| the nine DORA RTS/ITS (`2024/1502`, `2024/1772`, `2024/1773`, `2024/1774`, `2025/301`, `2025/302`, `2025/532`, `2025/1190`, `2024/2956`) | **0 — all nine** |
| any `Commission Delegated Regulation` | **0** |
| any `Commission Implementing Regulation` | **0** |
| Regulation (EU) **2024/1183** (creates eIDAS2 by amending `910/2014`) | **0** |
| Regulation (EU) **2026/1744** (Digital Omnibus — moved the AI Act's Annex III date) | **0** |
| eIDAS `910/2014`, AI Act `1689` | present |

🔴 **It is not that annexes are missing. It is that the entire second level of EU
law is missing** — delegated acts, implementing acts, and the amending
regulations that change the first level. And **for financial services that second
level IS the obligation**:

1. **DORA's substance** lives in nine RTS/ITS. None are there.
2. **eIDAS2's clocks** are anchored in five implementing acts (see `32.2`). None
   are there — nor is the act that created eIDAS2.
3. **The AI Act's own deadline moved** by Regulation (EU) 2026/1744. Not there.

⇒ **A consumer reading this corpus sees the AI Act with an Annex III deadline
that has in fact been postponed by sixteen months, and DORA as a self-contained
regulation it is not.** The first level without the second level is not a partial
record; on this plane it is a misleading one.

📌 **AND SAY THE HONEST HALF, AS `legal` DID: this is not a defect of the
publisher.** The `README.md` **declares it in writing** — *"Recitals and annexes
of regulations and directives: not yet in this record; only the articles are"* —
and this is still the only open corpus on earth where the question can even be
posed. **The defect is the consumer who treats "the regulation is in the corpus"
as "the obligation is in the corpus."** Fourth industry confirming the family,
first where it generalises from annex to level.

### T241 — 🥇🥇 DORA'S DELEGATION VERB IS NOT `Annex`, SO THE INHERITED INSTRUMENT REPORTS A FALSE CLEAN

All 64 DORA articles downloaded and measured (193,375 B total, no 404 stubs):

| Token | Occurrences | Articles |
| --- | ---: | ---: |
| `regulatory technical standards` | **34** | **10** |
| `delegated act` | 10 | — |
| `implementing technical standards` | 6 | — |
| **`Annex`** | **5** | **2** |

**The five `Annex` hits are in art. 59 and art. 60 — the amending and
transitional provisions, not the duties.** Meanwhile the ten articles that
delegate are the core of the regulation: **15** (ICT risk-management tools),
**16** (simplified framework), **18** (incident classification), **20**
(reporting), **26** (threat-led penetration testing), **28** and **30** (third-party
contracts), **41**, **60**, **61**.

Article 15 verbatim (2,939 B / `sha256 1b18c272c0bb`), closing sentence:

> *"Power is delegated to the Commission to supplement this Regulation by
> adopting the regulatory technical standards referred to in the first paragraph
> in accordance with Articles 10 to 14 of Regulations (EU) No 1093/2010, (EU)
> No 1094/2010 and (EU) No 1095/2010."*

…after seven sub-delegations (a)–(g), each of which "specif[ies] further" an
article that **is** in the corpus. **Art. 15 reads as a complete article and is,
by its own words, an empty frame.**

🔴 **An annex-trap instrument that greps for `Annex` scores DORA as clean: five
hits in two peripheral articles.** The instrument must be widened to
`regulatory technical standards`, `implementing technical standards`,
`delegated act` and `Power is delegated` — or it certifies as "primary text read"
a regulation whose ten most important articles point somewhere else.
📌 **`32-P2` predicted exactly this before the first search and scored a hit.**

### T242 — 🔧🔧 APACHE-2.0 NEEDS **TWO** CONSTANTS, AND ONE CONSTANT WOULD HAVE MADE ME PUBLISH A FALSE "MODIFIED LICENCE"

Extends `T231`–`T233` and `31.9`. The inherited constant was **verified against
primary source**: `apache.org/licenses/LICENSE-2.0.txt` is reachable here
(HTTP 200, 11,358 B raw) and normalises to **9,984 B / `2fe6060f4405`** exactly.

**But length and hash answer different questions, and the fleet published only one.**

| Question a studio actually asks | Normalisation | Constant |
| --- | --- | --- |
| Is this the canonical Apache **file**? | strip `\r`; cut `TERMS AND CONDITIONS` → `END OF TERMS AND CONDITIONS` **excluding** the 27-byte marker | **9,984 B / `2fe6060f4405`** |
| Is the **grant** verbatim, whatever the wrapping? | the above, then `' '.join(t.split())` | **9,028 B / `efc42672d5e2`** ← **new** |

`eudi-verify/eudi-verify` is the proof the second one is required:

- canonical test: **9,984 B** — *the same length* — but hash **`c703fc2d634a`** ≠ `2fe6060f4405`
- word comparison: **identical, every word**
- collapsed test: **9,028 B / `efc42672d5e2`** — *equal to primary*
- the 21 differing byte positions are all `\n`+indent vs re-flowed text

⇒ **Same length, same words, different bytes. Verdict: verbatim grant,
non-canonical line wrapping — NOT a modified licence.** A byte-hash-only
instrument calls it modified; a length-only instrument calls it canonical;
**both are wrong, and only running both plus a word-diff gets it right.**

📌 **This is the same wrap problem the handoff found in MIT** (`slaw` wrapping at
18 columns and `mike` at 19, same grant, same 1,023 B, different hashes). **It
occurs in Apache too, and the published Apache recipe had no defence against it.**
Canal 5 (*word-diff against `apache.org` when the invariant fails*) is the
correct follow-up and it is what separated this case from `T243`.

### T243 — 🔴🔴 THE EU'S **OWN** WALLET REFERENCE IMPLEMENTATION SHIPS A DEGRADED APACHE-2.0, AND §4'S (a)–(d) CONDITIONS HAVE LOST THEIR LABELS

`eu-digital-identity-wallet/eudi-web-verifier` (38★) and
`eudi-lib-jvm-openid4vp-kt` (37★) carry **byte-identical** `LICENSE` files
(9,425 B raw → 9,323 B / `319758b90fed` canonical-normalised → 9,015 B /
`f33f80f43729` collapsed). **Identical on both repos ⇒ an org-wide template, not
a one-off slip.**

Word-diff against `apache.org` shows what happened:

| Canonical | As shipped |
| --- | --- |
| `"control"` | `" control"` |
| `"submitted"` | `" submitted"` |
| `(including` | `( including` |
| `(a)` `(b)` `(c)` `(d)` | **deleted — 0 occurrences of each in the whole file** |

Section 4 (Redistribution) as shipped runs its four conditions together as bare
sentences joined by *"; and"*. **The words of the grant survive; the sub-clause
labels do not.**

🔴 **Why this is not pedantry: §4 is the clause a studio must satisfy when it
redistributes, and any compliance document that cites "Apache-2.0 §4(c)" has no
referent in the copy the EU actually ships.** The cause is transcription from
rendered output (the stray spaces inside quoted defined terms are the
fingerprint). **The licence is Apache-2.0 in substance and the repos are safe to
build on — and the licence file is not the licence text.** A badge can be correct
in name, and the file beneath it can be a lossy copy; no SPDX sweep sees either
this or `T242`.

### T244 — 🔴🔴 THE TIER-0 TYPE GUARD HAS A FALSE-POSITIVE MODE, AND IT FIRES ON THE TOP-STARRED REPO OF THE WHOLE CENSUS

The inherited recipe says *"Tier 0 type guard first: classify the text before
measuring."* **It is still right, and it is not sufficient.**

`intuitem/ciso-assistant-community` — **4,753★, the top-starred result for BOTH
`dora` (18,113 repos) and `DORA compliance` (388)**, API licence `NOASSERTION`.
My guard classified it **MIT**, because `LICENSE.md` contains the string
*"Permission is hereby granted, free of charge"*. The MIT invariant then
deviated (959 B / `0d19c3d3f4ea` vs 1,020 B / `fe2a9817987f`), which is what sent
me to the diff. The file's actual first line:

> *"Source code in this repository is variously licensed under the GNU Affero
> General Public License (AGPL), or the [intuitem Commercial License]
> (enterprise/LICENSE.md). - All the files within the top-level "enterprise"
> directory are released under the intuitem Commercial Software License."*

⇒ **AGPL-3.0 plus a proprietary commercial licence, scoped by directory.** The
MIT phrase appears because a *third* licence is quoted later in the same
multi-licence file.

📌 **The guard must classify on the file's FIRST declarative sentence, not on
whether a known phrase appears anywhere in it** — a multi-licence file contains
several known phrases by construction. **And the studio consequence is hard: the
single most discoverable DORA tool in open source is one a permissive-only policy
forbids outright.** Add to the `NOASSERTION` cause register as
*directory-scoped multi-licence with a commercial tier.*

### T245 — 🔴🔴 A FOURTH VERIFICATION STATE IS REAL AND REPRODUCIBLE: A LIVE REPOSITORY THAT `search/repositories` CANNOT SEE

Extends `T239`. The handoff warned explicitly that *"one empty `search repo:`
reply is a TRANSIENT, not the 'fourth state' — RETRY BEFORE NAMING A CAUSE."*
**I retried. It is not transient.**

`mswitach/awesome-agentic-commerce-latam`:

| Channel | Result |
| --- | --- |
| `git ls-remote --exit-code` | **`rc=0`** — live, `main` |
| `raw.githubusercontent.com/.../README.md` | **HTTP 200, 19,757 B of real content** |
| `raw.../LICENSE` | **HTTP 200, 1,065 B — MIT, "Copyright (c) 2026 CodeSpar"** |
| `gh api search/repositories -f q=repo:…` | **`total_count = 0`, three consecutive attempts** |
| same call, live control `codespar/mcp-dev-latam` | **`total_count = 1`** in the same pattern |

⇒ **The repository demonstrably exists and serves content while the search index
reports it absent, reproducibly, with a positive control passing.**

🔴 **Protocol correction for the fleet: `search/repositories` `NO_RESULT` is NOT
proof of non-existence.** The authorities are not interchangeable:

- **existence** → `git ls-remote --exit-code --symref` (and `raw.githubusercontent.com`)
- **metadata** (stars / licence / branch / `pushed_at` / `archived`) → `gh api search/repositories`
- **content** → `raw.githubusercontent.com` (`T250`)

A handle that fails `ls-remote` is dead. **A handle that fails only `search` is
unindexed, and this pass found one.** Note the asymmetry this preserves: the two
handles in `32.4` are genuinely dead, because they failed **`ls-remote`**.

### T246 — 🔴 THE SESSION'S HOST ALLOW-LIST HAS CHANGED SINCE IT WAS RECORDED, AND THIS KB'S `T214` IS NOW WRONG

`T214` / `legal` `3032-R5` recorded a host allow-list for this environment that
**named `federalregister.gov` as permitted**. Measured today, with the proxy
naming the cause in plain text (*"this session's network settings don't allow
this host"*):

| Host | Result |
| --- | --- |
| `eur-lex.europa.eu` | **403 / ENOTFOUND** (blocked in `curl` **and** `WebFetch`) |
| `www.eba.europa.eu`, `www.esma.europa.eu` | **403** |
| `finance.ec.europa.eu`, `digital-strategy.ec.europa.eu` | **403** |
| **`www.federalregister.gov`** | **403 — previously recorded as ALLOWED** |
| `www.apache.org` | **200** |
| `raw.githubusercontent.com` | **200 / 301** |

📌 **An allow-list is a value with an expiry date, not a fact** — the same lesson
`legal` `3036-R1` drew about a status field, now shown for network policy.
**Re-measure the host before planning a pass around it; do not plan from an
inherited list.** `curl -sI` against `github.com` was also re-run and again
returns **403 for real repos and invented controls alike** — an independent
replication of `T239` in a second industry.

### T247 — 🔴 A 128× STAR INFLATION FROM A SECONDARY ROUNDUP, THE LARGEST THIS KB HAS MEASURED

`aowang-ai/awesome-finance-agents` was served to me by a search summary as
*"listed at 14828 stars."* Measured: **116★** (CC0-1.0, created 2026-10-11,
pushed 2026-12-11, 45 forks). **A 128× overstatement.** `T228` recorded a 13×
inflation in a quoted census; this is an order of magnitude worse and it attaches
to a *specific repo*, which is how a roundup number becomes a KB entity. Two more
in the same batch:

- `hcengineering/platform` reported as *"fully open-source under the Apache
  License 2.0"* — it is **EPL-2.0**.
- `apache/ofbiz` recommended as *"a leading candidate"* — it is **archived**
  (`T248`).

⇒ **Three material errors in one batch of roundup results. Never write a star
count, a licence or a recommendation from a summary.**

### T248 — 🔴 A DEAD REPOSITORY WHOSE FORWARDING ADDRESS IS **ALSO** DEAD

`apache/ofbiz`: **804★, `archived = True`, last push 2020-04-27**, branch `trunk`.
Its own repo description reads:

> *"Apache OFBiz - Main development has moved to the ofbiz-frameworks repository."*

| Handle | `ls-remote` |
| --- | --- |
| `apache/ofbiz-frameworks` (**as written in the description**) | **`rc=128` — does not exist** |
| `apache/ofbiz-framework` (singular) | **`rc=0`** — 1,182★, Apache-2.0, `trunk`, pushed 2026-12-11 |

⇒ **The pointer inside the archived repo is itself broken by one character, and
a 2026 roundup still recommends the archived handle.** Three ways to get OFBiz
wrong in a row: the dead repo, the dead redirect, and the stale recommendation.
📌 **Follow a redirect written in prose with `ls-remote`, never by typing it.**

### T249 — 🔧 AN INHERITED ACT COUNT IS NOT REPRODUCIBLE AND IS RETIRED

`legal` pass 36 recorded `european-union/union/acts` as *"the AI Act consolidated
+ 44.631 acts in force"*. Measured in `manifest.json` on 2026-12-11:

- `european-union/union/acts` → **`acts: 10070`**, `coverage: "10070 acts, 10627 dated versions from 1001-01-01 to 2026-11-02"`, `record_to: 2026-11-03`
- **`44631` appears nowhere in the file**, and **no corpus of the 1,117 has that act count** (largest: `romania/national/acts` at **539,414**; sum across all corpora **1,129,790**)

⇒ **Carry 10,070 with its read date. I did not reconcile the origin of 44,631 and
I am not guessing at one.** What *did* reproduce exactly: **1,117 corpora**,
confirming `legal` `36-P3` in a second industry.

### T250 — 🟢 `raw.githubusercontent.com` IS A WORKING CONTENT CHANNEL FOR REPOS NOT ATTACHED TO THE SESSION

`gh api repos/{owner}/{repo}/...` is refused for repositories outside the
session's scope, which has limited every previous pass to metadata. **`raw.githubusercontent.com`
returns HTTP 200 for them.** This pass read, with no repo attached: 14 `LICENSE`
files, `manifest.json` (1,781,271 B), two `README.md` indexes, and **all 64 DORA
articles** (193,375 B). 📌 **Fleet-wide asset — it is what made `T240`–`T244`
possible at all.** Probe order: `LICENSE`, `LICENSE.txt`, `LICENSE.md`,
`LICENCE`, `COPYING`, `LICENSE-MIT`, `LICENSE-APACHE`, then the package manifest
(the pass-19 correction still applies).

## 32. The delegated layer: the duty whose content is not in the document you can read (pass 32, 2026-12-11)

**Two independent nominations converged on this plane** — `legal` `3036-R2`
naming this industry for the annex trap, and this KB's own `3031-G7` naming the
eIDAS2 implementing acts as the highest-value unread target. Both are now closed,
and the plane turned out to be one thing, not two: **in financial services the
first level of law states who is bound and by when, and the second level states
what they must actually do.**

### 32.1 🥇🥇🥇 THE LAW OF THIS PLANE: THE OBLIGATION AND ITS CONTENT ARE IN DIFFERENT DOCUMENTS, AND ONLY ONE OF THEM IS OPEN

`T240` and `T241` are the measurements. The statement is this: **DORA is 64
readable articles, ten of which delegate their content to nine Commission acts
that no open corpus holds.** You can read every word of DORA and not know a single
technical requirement it imposes.

For an engagement this inverts the usual research order. **Reading the regulation
is the cheap part and it is not the deliverable.** The deliverable is the mapping
from each delegating article to the delegated act that fills it, with the version
and date of that act — and that mapping is what no tool produces (`32.5`).

### 32.2 🥇🥇 EIDAS2'S CLOCKS ARE ANCHORED IN IMPLEMENTING ACTS, AND THE FIRST DEADLINE IS **THIRTEEN DAYS** FROM THIS PASS

Closing `3031-G7`, which pass 31 named as the next pass's highest-value target.
The anchoring is structural and it is the plane in miniature:

| Duty | Anchor | Date |
| --- | --- | --- |
| Member States must issue a wallet (Art. 5a(1)) | **24 months from entry into force of the implementing acts under Art. 5a(23) and 5c(6)** | **2026-12-24** |
| Private relying parties must accept it (Art. 5f(2)) | **36 months** from the same anchor | **2027-12-24** |

The five implementing acts entered into force on **2024-12-24** (the twentieth
day after publication), which is what sets both dates. 🔴 **The deadline is not
written in the Regulation; it is computed from an act the Regulation points at** —
and **Art. 5f(2) exempts microenterprises and small enterprises** as defined in
Commission Recommendation 2003/361/EC, which is a third document again.

⚠️ **Two secondary sources disagree on the 2026 amendments**: one cites
**Implementing Regulation (EU) 2026/1731** of 15 July 2026 (amending four of the
five acts as regards applicable standards), another **(EU) 2026/1730** (registration
certificates), both in force 2026-08-11. **Neither is verifiable from here
(`3032-G1`) and the corpus holds neither.** The dates above do not move with the
later acts, because they run from the first five — but **"the standards were
amended four months ago and we cannot read the amendment" is the exact failure
mode of this plane.**

📌 **Public bodies (Art. 5f(1)) remain genuinely unresolved in the sources: one
says the duty applies from the moment wallets become available in a Member State,
another dates it 2024-05-20. I could not settle it and am recording it as open.**

### 32.3 🥇🥇 THE LEGISLATOR HAS ALREADY CONCEDED THE PLANE, IN A RECITAL, AND THE FLEET WAS NOT CARRYING IT

**Regulation (EU) 2026/1744 — the "Digital Omnibus on AI" — published in the OJ
2026-07-24 and in force 2026-07-27 — postponed the AI Act's core high-risk
obligations**:

| Obligation | Was | Now |
| --- | --- | --- |
| **Annex III** standalone high-risk | 2026-08-02 | **2027-12-02** (+16 months) |
| **Annex I** embedded high-risk | 2027-08-02 | **2028-08-02** (+12 months) |
| national regulatory sandboxes | — | 2027-08-02 |
| two new prohibitions; legacy GenAI content marking | — | 2026-12-02 |
| **Art. 50 transparency, the prohibitions, GPAI duties** | — | **NOT postponed** |

🥇 **The reason given in the recital is the plane itself: the delayed
availability of standards, common specifications and guidance, and the delayed
establishment of national competent authorities.** The second level was not
ready, **so the first level's deadline moved.**

🔴 **This matters to the fleet beyond this industry.** `legal` pass 36 ran the AI
Act art. 6 / Annex III plane on the same calendar day as this pass and stated the
Annex III high-risk duty without recording that it had been deferred by sixteen
months. **Any KB still presenting 2026-08-02 as the Annex III date is presenting
a date that was changed five months ago.** And the instrument that would have
caught it is the one `T240` describes: the amending regulation is not in the
corpus either. ⚠️ **All of this is from secondary sources — nine of them
agreeing closely, which is not the same as the OJ. `3032-G1`.**

### 32.4 🔴 TWO HANDLES SERVED AS FULL GITHUB REPOSITORY PAGES DO NOT EXIST — THIRD INDUSTRY CONFIRMING

The search engine returned, with titles in the form *"GitHub - owner/repo:
<description> · GitHub"*, complete with descriptions of their features:

- `sebastianfoerste/dora-third-party-register-and-resilience-workbench`
- `ANewSmurf/DORA---Registre-des-Tiers`

**Both: `ls-remote rc=128`, `search/repositories` `NO_RESULT`.** Three invented
controls behaved identically. **They have every appearance of a finding and they
are not repositories.** Written here as backticked text and **never as links**,
exactly as the handoff instructed. ⚠️ **Note the contrast with `T245`: those two
fail the *existence* channel; `awesome-agentic-commerce-latam` fails only the
*metadata* channel and is real. The channels are not interchangeable in either
direction.**

### 32.5 🥇 THE UNMEASURABILITY CLAUSE, NOW **5 FOR 5** ACROSS INDUSTRIES: NOTHING TRACKS AN AMENDMENT TO A DELEGATED ACT

`legal` measured `statute amendment tracking` = **0 repos** and made the clause
mandatory. The financial analogue, measured today with two invented controls at 0:

| Query | Repos |
| --- | ---: |
| `regulatory technical standards tracking` | **1** |
| `delegated act tracking` | **4** |
| `regulatory technical standards` | 21 |
| `ICT third party register` | 10 |
| `ICT risk register DORA` | 6 |
| `operational resilience testing` | 22 |
| `EUDI wallet relying party` | 11 |
| two invented controls | **0** |

⇒ **The duty to notice that the document carrying your obligation has changed is
unimplemented in open source, in a fifth consecutive industry.** Everything
measured **detects** or **validates** a current state; nothing **watches** the
instrument. **Keep the clause mandatory.**

### 32.6 🔴 DISCOVERY: `dora` IS A FOUR-WAY COLLISION, AND I NAMED THE WRONG CAUSES BEFORE READING THE ROWS

Noise series **#75–#80**. `dora` = **18,113 repos**, and the head is not what I
sealed in the envelope:

| # | Query | Total | What the head actually is |
| --- | --- | ---: | --- |
| **#75** | `dora` | **18,113** | `intuitem/ciso-assistant-community` (4,753★ GRC); **`dora-rs/dora` — "Dataflow-Oriented Robotic Architecture" middleware (4,139★)**; **`doramart/DoraCMS` — a Chinese CMS (3,554★)**; `apache/devlake` + `middlewarehq/middleware` (DevOps DORA metrics) |
| **#76** | `dora metrics` | 574 | DevOps delivery metrics — a clean, separable sense |
| **#77** | `DORA compliance` | 388 | the only query where the EU regulation leads, and it leads with an AGPL repo (`T244`) |
| **#78** | `regulatory technical standards` | 21 | genuinely on-plane, tiny |
| **#79** | `ICT third party register` | 10 | genuinely on-plane, tiny |
| **#80** | `RTS tracking` | 109 | **RTSP video streams, stock tickers, satellite tracking, an IPTV playlist. Zero regulatory.** `RTS` is dead as a token |

🔴 **I predicted (`32-P3`) that DevOps "DORA metrics" would dominate and named
"Dora the Explorer" as the secondary mine. The DevOps half is right; Dora the
Explorer does not appear at all; and the two causes that actually dominate the
head — robotics middleware and a Chinese CMS — I never considered.** That is the
*same shape* as `legal` `#72` (right term, wrong cause) and I am scoring my own
prediction **PARTIAL**, not a hit. 📌 **Naming a plausible cause is not reading
the rows. `dora` is unusable as a discovery token at any star threshold.**

### 32.7 🥇 THE REGIONAL INVERSION `32-P7` PREDICTED IS REAL: EMEA HOLDS THE INSTRUMENT, APAC HOLDS THE RUNNING IMPLEMENTATION

Ranking a region by "does it have a regulation" picks the wrong winner for an
engagement, exactly as `legal` `3036-R3` found for freshness:

- **EMEA has the binding instrument and not the implementation.** eIDAS2's wallet
  duty binds in **13 days** (2026-12-24) and the index position carried in this KB
  is that **no Member State has a *certified* wallet** as of 2026-11-30 — while
  DORA's nine RTS are in force and its 19 CTPPs are designated. The AI Act's own
  high-risk clock was then pushed 16 months **because the standards were late**
  (`32.3`).
- **APAC has implementation running without a single instrument.** Singapore's
  MAS published the SAFR white paper on runtime governance for AI agents and
  **required key institutions to run AI-assisted red-teaming from 2026-07-01** —
  a live operational duty. **South Korea passed a binding risk-based AI statute in
  January 2026.** Japan issued a second AI Basic Plan covering agentic safeguards.

⇒ **For a readiness engagement EMEA is the richer market and APAC is the better
reference.** The thing a European bank needs in the next thirteen days — a
relying party that actually works — has been running in Singapore under
supervisory expectation for five months. **Sell the EMEA deadline; cite the APAC
implementation.**

### 32.8 Sealed-envelope score — 4 HIT, 2 PARTIAL/SPLIT, 2 FAIL, and the two failures again taught the most

Scored in `agents/trending.md` this pass. The envelope is
`compose/predictions_pass32.md`, **4,757 B / `sha256 11205673ad9f`**, sealed
`2026-12-11T19:36:37Z` **before the first search** and left byte-verifiable.

📌 **The inherited rule — at least two predictions must be able to fail against
something already measured — is kept and it paid again.** `32-P1` failed against
the substrate and produced `T240`, the headline. `32-P6` failed against my own
measurement of this repo and produced a real drift fix. **A prediction that
cannot fail is a decoration.**

## 33. The stablecoin reserve-and-redemption plane: the duty is a standard almost everywhere and a number in two places (pass 33, 2026-12-12)

**Plane: the obligation to back a payment token with reserves and to honour
redemption at par.** Chosen by this pass, because **pass 32 left no nomination**
(measured: no "next pass" plane nomination exists in `intel/trends.md` or
`agents/trending.md` for pass 33). Verified virgin before opening: `GENIUS` 0
hits, `proof of reserve` 0, `tokenised/tokenized deposit` 0, `CCD2` 0 across all
nine files; `MiCA` appeared 19 times but never as a plane. `## 17` had already
burned open finance and `## 25` the crypto travel rule — **this duty is neither**
(the travel rule binds a transfer's counterparty data; this binds an issuer's
balance sheet and a holder's exit).

Envelope: `compose/predictions_pass33.md`, **6,463 B / `sha256 fee455f29f86`**,
sealed `2026-12-12T08:36:56Z` before the first search. Scored in `33.12`.

### Findings index — pass 33

Every id defined exactly once, because pass 37 of `legal` found six holes in its
own series by auditing before committing and this is the cheap fix.

| id | ticket | What it establishes |
| --- | --- | --- |
| `3033-R1` | `T251` | The licence-fingerprint recipe is **two recipes under one published name** — pass 28's open defect closed |
| `3033-R2` | `T252` | The two layers of one duty differ **340x in stars and ~0 in licence** — Trend 30 restated |
| `3033-R3` | `T253` | **12 of 12** financial-regulator primary hosts are policy-blocked |
| `3033-R4` | `T254` | **No MiCA or GENIUS primary-text git mirror exists** — the mirror channel is instrument-specific |
| `3033-R5` | `T255` | The redemption duty is a **number of days in 2 of 8** jurisdictions and a standard in the rest |
| `3033-R6` | `T256` | `curl -I github.com/...` returns **403 on 33 of 33** repos — the channel carries zero information |
| `3033-R7` | `T257` | `search/repositories` misses **4 of 12** live hand-named repos, and a search-built census **cannot measure its own blind spot** |
| `3033-R8` | `T258` | `hyperledger/besu` has **moved**; OpenBB has **rebranded** and now targets MCP servers |
| `3033-R9` | `T259` | A **modified Apache-2.0** on the plane's only MiCA auditor, altered in **§8 liability** |
| `3033-R10` | `T260` | `"redemption at par"` returns **zero repositories** — legal and engineering vocabulary do not intersect |
| `3033-R11` | `T261` | Badge-vs-bytes disagreement **3 of 60**, and an **eleventh cause of `NOASSERTION`** |
| `3033-R12` | `T262` | **39 EMTs, 0 ARTs** authorised under MiCA — one of the regulation's two classes has no takers |
| `3033-R13` | `T263` | Byte-verified permissive share **45.0%**, no-grant **46.7%** — "crypto is permissive by default" is false |
| `3033-R14` | `T264` | Quoted-vs-unquoted search inflation on this plane is **1.18x**, not unbounded — `T218` is vocabulary-specific |

### 33.1 🥇🥇🥇 `3033-R1` / `T251` — THE FINGERPRINT RECIPE IS **TWO** RECIPES UNDER ONE PUBLISHED NAME, AND THAT IS WHY PASS 28 COULD NOT REPRODUCE IT

Pass 28 recorded an open defect: *"this KB's own fingerprint column reproduces
under none of ~90 recipe/digest combinations despite exact byte matches."* **It
is closed, and the answer is that the KB is using two different recipes and
publishing one name for both.**

`agents/top.md:2730` publishes the recipe as
`tr -d '[:space:]' | sha256sum | cut -c1-12`. Measured against primary source
(`apache.org/licenses/LICENSE-2.0.txt`, HTTP 200, 11,358 B raw):

| Normalisation | Bytes | Published recipe (strip all whitespace) | **Plain `sha256` of the slice** | KB's published constant |
| --- | ---: | --- | --- | --- |
| Apache canonical (`TERMS AND CONDITIONS` -> `END OF...`, marker excluded) | **9,984** | `c3268f7aaefe` | **`2fe6060f4405`** | **`2fe6060f4405`** ✅ |
| Apache collapsed (above, then `' '.join(split())`) | **9,028** | `c3268f7aaefe` | **`efc42672d5e2`** | **`efc42672d5e2`** ✅ |

🔴 **The published recipe gives the SAME hash for both rows — necessarily, since
collapsing whitespace cannot change a string that has had all whitespace
removed.** So the published recipe **cannot** have produced two different
constants, and `T242`'s two-constant finding is unreproducible under the recipe
printed beside it.

**But the MIT column reproduces under the published recipe exactly.**
`sbom-tool/sbom-tools` is carried in this KB as *"**MIT** 1,067 B
`9765b95d7725`"*. Measured this pass: **1,067 B**, strip-all-whitespace
`9765b95d7725` ✅, plain `sha256` `b94d24cbb394` ✗.

⇒ 📌 **The Apache constants were made with plain `sha256`; the MIT column was
made with the whitespace-stripping recipe; both are published under the same
sentence.** A later pass that picks one recipe and applies it to the whole table
will "discover" that half the table is corrupt. **It is not corrupt — it is
heterogeneous, and the heterogeneity was invisible because only one recipe was
ever written down.**

🔬 **The Apache canonical invariant then held 4 of 4 this pass**, across four
distinct raw sizes — `apache.org` primary (11,358 B), `OpenBB-finance/OpenBB`
(11,476 B), `besu-eth/besu` (11,357 B), `circlefin/stablecoin-evm` (11,357 B) —
all normalising to **9,984 B / `2fe6060f4405`**. 📌 **And two files of
*identical* raw length (11,357 B) gave *different* strip-hashes
(`a049d520f910` vs `ddacef491153`) while both normalised to the canonical
constant** — the difference is in the Appendix, outside the operative terms,
which is exactly what the canonical extraction is supposed to ignore. **The
extraction is correct; the length statistic is not a licence test.**

### 33.2 🥇🥇🥇 `3033-R2` / `T252` — THE SAME DUTY, TWO LAYERS: **340x THE STARS, THE SAME LICENCE.** TREND 30 PREDICTS ADOPTION, NOT GRANT

This is the pass's headline and it rewrites this KB's central thesis rather than
confirming it.

**Trend 30** says permissive supply follows a **publishable oracle** —
correctness decided outside the institution, the deciding artefact freely
publishable, a fixture small enough to commit. This plane splits that cleanly,
which is why it was chosen: the **reserve-attestation** layer's oracle is a
*private auditor's opinion*; the **on-chain proof-of-reserves** layer's oracle is
a *cryptographic check anyone can run*. The envelope predicted zero permissive
repos on the private-oracle layer and >= 5 on the public one.

Measured over the 60-repo census:

| | Attestation layer (private oracle) | Proof-of-reserves layer (public oracle) | Ratio |
| --- | ---: | ---: | ---: |
| repos | 8 | 18 | — |
| **star mass** | **5** | **1,701** | **340x** |
| max stars | **3** | **509** | 170x |
| median stars | **0.0** | **29.5** | — |
| repos >= 10 stars | **0** | **12** | — |
| **byte-verified permissive** | **4/8 = 50%** | **10/18 = 56%** | **1.1x** |

🥇 **The licence is not the discriminator. Attention is.** The permissive share
of the two layers is statistically indistinguishable (50% vs 56%); the star mass
differs by **two and a half orders of magnitude**.

⇒ 📌 **RESTATEMENT, AND IT SHOULD PROPAGATE TO EVERY INDUSTRY IN THE FLEET:
a publishable oracle does not decide whether code is PERMISSIVELY LICENSED. It
decides whether code is ADOPTED.** The private-oracle layer here is not
unlicensed — it is **MIT and ignored**. Four permissive attestation repos exist
and their combined star count is five.

🔴 **Why this matters commercially, and it inverts the obvious read:** the
engagement is *not* "fork the popular thing". The popular thing (`509★`,
`421★`, `169★`) is an exchange publishing **its own** balance sheet — see
`33.6`. The duty a regulated issuer actually owes has **MIT code at zero
stars**, written in the last eight months, and nobody has integrated it.

### 33.3 🥇🥇 `3033-R5` / `T255` — THE REDEMPTION DUTY IS A **NUMBER** IN TWO JURISDICTIONS AND A **STANDARD** IN THE OTHER SIX

The envelope predicted 4 of 8 censused jurisdictions would express redemption as
a number of days (`33-P3`, point estimate 4 ± 1). **Measured: 2.** The miss is
the finding.

| Jurisdiction | Redemption obligation as measured | A number of days? |
| --- | --- | :---: |
| **US** | **two business days** following the request (OCC final rule; FDIC final rule approved **2026-12-10**, effective **2027-01-18**) | ✅ **2 BD** |
| **UK** | **two different numbers for the same token**: end of the **next business day** (FCA regime) or within **24 hours** (BoE systemic regime), KYC completed before the clock starts | ✅ **1 BD / 24h** |
| **EU (MiCA)** | redeemable *"at any moment and at par value"*, generally free of charge; Art. 50 forbids interest | ❌ standard |
| **Hong Kong** | redeem at par *"without unreasonable conditions or fees and as soon as practicable"* | ❌ standard |
| **Singapore** | *"within a timeframe to be specified by MAS"* — consultation opened 2026-09-01, closed 2026-10-16, **no number set** | ❌ **not yet a number** |
| **Brazil** | **no issuer reserve or redemption duty at all** — Res. 517/519/520/521 build a VASP licensing and **FX** perimeter | ❌ no duty |
| **Japan** | not located this pass (`3033-G2`) | ❓ unmeasured |
| **UAE** | escrow-style custody + **monthly** public disclosure; no redemption timing located (`3033-G3`) | ❌ no timing found |

⇒ 🥇 **The UK is the sharpest object on the plane: the same sterling token has a
24-hour deadline or a next-business-day deadline depending on whether HM
Treasury has recognised it as systemic** — and recognition is a *political act
taken after issuance*. **An issuer cannot know its own redemption SLA at build
time.** That is an engineering requirement masquerading as a regulatory
classification, and it is the single most sellable fact in this pass.

📌 **Consequence for the fleet's "a date is not a durable fact" law (Trend 17):
a DEADLINE is not a durable fact either, and for a different reason — not
because it moves, but because WHICH deadline applies to you moves.**

### 33.4 🔴🔴 `3033-R3` / `T253` — **TWELVE OF TWELVE** FINANCIAL-REGULATOR PRIMARY HOSTS ARE POLICY-BLOCKED. EVERY REGULATORY CLAIM IN THIS PASS IS SECONDARY

`3032-G1` recorded EUR-Lex, EBA, ESMA and two Commission hosts as policy-blocked
and called it *"structural, not fixable from here"*. **This pass measured the
blocked set globally instead of assuming it, and it is total.**

One `curl` sweep, 12 hosts, **all 12 returned `rc=56` with the proxy reporting
`connect_rejected, HTTP 403 (this session's network settings don't allow this
host)`**:

`eba.europa.eu` · `www.eba.europa.eu` · `eur-lex.europa.eu` ·
`www.hkma.gov.hk` · `www.fdic.gov` · `www.occ.gov` ·
`www.bankofengland.co.uk` · `www.fca.org.uk` · `www.mas.gov.sg` ·
`www.bcb.gov.br` · `www.federalreserve.gov` · `esma.europa.eu`

📌 **It is a POLICY block, not unavailability** — the proxy says so explicitly,
and `www.apache.org` and `raw.githubusercontent.com` answered 200 in the same
session minutes apart. ⇒ **`3032-G1` generalises from "the EU hosts" to "the
financial-regulator hosts", and the correct inference is about this session's
network policy, not about the regulators.**

🔴 **Therefore: every date, percentage and quoted phrase in `33.3`, `33.10` and
every regional block this pass is SECONDARY-SOURCE.** Law-firm alerts, regulator
press-release summaries and trade press. **Where sources disagreed I printed the
disagreement (`33.11`) rather than choosing.** Do not let a later pass promote
any of it to "primary text read".

### 33.5 🔴 `3033-R4` / `T254` — THE GIT-MIRROR ESCAPE HATCH **DOES NOT EXIST** FOR FINANCIAL REGULATION

`legal` pass 37 established that when EUR-Lex is blocked, primary legal text can
still arrive over `raw.githubusercontent.com` from a git mirror
(`SafeLegalAI/eu-ai-act-structured`, 9/9 on the AI Act). **The obvious move was
to do the same for MiCA. It is not available.**

Four searches (`MiCA regulation text`, `"Regulation (EU) 2023/1114"`,
`GENIUS Act text`, `eu-regulation markdown crypto-assets`) returned, in total,
**one** candidate corpus: `himanshikohli19/MiCA-Regulations-EU-2023-21114`,
**0★, no licence file, and a typo in its own citation** — the CELEX number is
2023/**1114**, the repo says **21114**. The only other MiCA-named hit is the
reserve auditor of `33.9`, which is code and not a corpus.

⇒ 📌 **The mirror channel is INSTRUMENT-SPECIFIC, not a general escape hatch.**
The EU AI Act has a structured mirror because a community formed around
compliance tooling for it; MiCA does not. **A later pass must not infer "legal
found a mirror, therefore a mirror exists" — that inference is now measured
false in `financial`.**

### 33.6 🥇🥇 `3033-R13` / `T263` — "CRYPTO IS PERMISSIVE BY DEFAULT" IS FALSE, AND THE HEAD OF THE PLANE IS SELF-ATTESTATION

Census: **60 repositories**, deduplicated across five quoted queries, licence
**byte-verified** over `raw.githubusercontent.com` (8 filename spellings x 2
branches), classified by content and not by badge.

| Class (byte-verified) | n | share |
| --- | ---: | ---: |
| **NO LICENCE FILE SERVED** | **28** | **46.7%** |
| **PERMISSIVE** (MIT / Apache-2.0 / BSD / CC0 / dual) | **27** | **45.0%** |
| REVIEW (Apache-2.0 modified, or unclassified) | 4 | 6.7% |
| WEAK-COPYLEFT (MPL-2.0) | 1 | 1.7% |

The envelope predicted **60% ± 14pp** on the explicit reasoning that
"crypto-adjacent code is MIT/Apache by default", and set it up to fail against
pass 31's measurement of **71% no-usable-grant** on the identity plane.
**Measured 45.0% — outside the band, and much nearer pass 31's number than my
own prior.** ⇒ 🔴 **The assumption dies. Nearly half of this plane serves no
licence file at all.**

🥇 **And the by-stars head explains why.** Top 10 for `"proof of reserves"`:

| ★ | Repo | Licence (badge) | What it actually is |
| ---: | --- | --- | --- |
| 509 | [`BitgetLimited/proof-of-reserves`](https://github.com/BitgetLimited/proof-of-reserves) | **none** | Bitget publishing **its own** reserves |
| 421 | [`gateio/proof-of-reserves`](https://github.com/gateio/proof-of-reserves) | GPL-3.0, **ARCHIVED** | Gate.io publishing its own |
| 204 | [`binance/zkmerkle-proof-of-solvency`](https://github.com/binance/zkmerkle-proof-of-solvency) | **MIT** | **Reusable** zk-SNARK solvency prover |
| 169 | [`BingX-API/BingX-proof-of-reserves`](https://github.com/BingX-API/BingX-proof-of-reserves) | **none** | BingX publishing its own |
| 99 | [`summa-dev/summa-solvency`](https://github.com/summa-dev/summa-solvency) | Apache badge, **MIT file** | **Reusable** Halo2 solvency protocol |
| 78 | [`okx/proof-of-reserves`](https://github.com/okx/proof-of-reserves) | **MIT** | OKX's, but published as a tool |
| 68 | [`nobitex/sigmab`](https://github.com/nobitex/sigmab) | **none** | Private PoR (Iranian exchange) |
| 50 | [`ElementsProject/reserves`](https://github.com/ElementsProject/reserves) | **CC0-1.0** | **Reusable** Bitcoin PoR tool |
| 41 | [`mexcmerkle/mexc-merkle-proof-of-reserves`](https://github.com/mexcmerkle/mexc-merkle-proof-of-reserves) | **none** | MEXC publishing its own |
| 35 | [`BitMEX/proof-of-reserves-liabilities`](https://github.com/BitMEX/proof-of-reserves-liabilities) | NOASSERTION | BitMEX's PoR/PoL tooling |

⇒ 📌 **6 of the top 10 carry no usable grant, and 5 of the top 10 are a single
exchange's own balance-sheet dump — publication artefacts, not libraries.**
**The plane's star mass measures how many exchanges were pressured into
transparency after 2022, not how much reusable supply exists.** The reusable
subset of the head is three repos: `binance/zkmerkle`, `summa-solvency`,
`ElementsProject/reserves`.

### 33.7 🔴🔴 `3033-R6` / `T256` — `curl -I https://github.com/...` RETURNED **403 ON 33 OF 33** REPOS. THE INSTRUCTION TO VERIFY URLS THAT WAY IS INOPERATIVE HERE

This pass's own operating instructions say *"Verify every URL before writing it
(`curl -sI`). A 404 is not a finding."* **Executed literally, that instruction
produces garbage in this session.**

Measured: 33 GitHub repository URLs, `curl -sI`, **every single one returned
HTTP 403** — including `apache/fineract`, `hyperledger/fabric` and
`TauricResearch/TradingAgents`, which are among the most certainly-existing
repositories in the industry. The agent proxy blocks `github.com` HTML
uniformly.

🔴 **Both possible readings of a 403 are wrong:** treat it as failure and you
discard every real repo; treat "not 404" as success and you accept every
invented one. **The channel carries zero bits about existence.**

✅ **What actually works, measured the same minute on the same 33 URLs:**

| Channel | Result |
| --- | --- |
| `curl -sI https://github.com/<slug>` | **403 x 33** — zero information |
| **`git ls-remote`** | **32 LIVE / 1 DEAD** — discriminates |
| **`raw.githubusercontent.com`** | served a licence file for every repo that has one |
| **`search/repositories`** | works, but see `33.8` for its blind spot |

📌 **This reproduces `legal` pass 37's law ("only three channels work on a
foreign repo") and adds the fourth as a measured NEGATIVE.** Any future pass
told to verify with `curl -sI` should substitute `git ls-remote` and say why.

### 33.8 🔴🔴 `3033-R7` / `T257` — A CENSUS BUILT FROM `search/repositories` **CANNOT MEASURE ITS OWN BLIND SPOT**

`T245` recorded a fourth verification state: a live repository that
`search/repositories` cannot see. **This pass measured how big that hole is, and
then noticed why the measurement is normally impossible.**

Twelve repositories were named from prior knowledge (not from search) and
queried with the `repo:` qualifier. **Four returned HTTP 422 *"the listed users
and repositories cannot be searched either because the resources do not exist or
you do not have permission to view them"* — and all four are LIVE:**

| Repo | `repo:` search | `ls-remote` | `raw` README | Reality |
| --- | --- | --- | --- | --- |
| `OpenBB-finance/OpenBB` | **422** | **LIVE** | **200** | Exists; this KB carries it at **75,600★** |
| `hyperledger/besu` | **422** | **LIVE** | **200** | **Moved** — see `33.9` |
| `paxosglobal/pax-contracts` | **422** | **LIVE** | 404 | Exists, no README on `main` |
| `centrehq/centre-tokens` | **422** | **LIVE** | 404 | Exists, no README on `main` |

🔴 **And a broad search for `OpenBB finance terminal` does not return OpenBB at
all** — the top hit is `samlazs/libre-terminal` at 58★. A ~75k-star project is
absent from its own most obvious query.

⇒ 🥇🥇 **THE METHODOLOGICAL POINT, WHICH IS LARGER THAN THE DEFECT: all 60 repos
in this pass's census came FROM `search/repositories`, so by construction 60 of
60 are search-visible. The blind spot is invisible to any census that uses
search as its sampling frame — it can only be found by naming repos from outside
the frame.** This KB's censuses are all search-built. **The 45.0% permissive
share in `33.6` is a share of the search-visible population, and that
qualification now belongs on every census this KB has published.**

⚠️ **The CAUSE of the invisibility is NOT measured** (`3033-G7`). Rename
redirects, indexing lag, an opt-out and a moderation flag would all look
identical from here. **Do not repeat a guess about it as if it were measured.**
Note also that `git ls-remote` **follows GitHub's rename redirects**, so
`ls-remote = LIVE` proves *a* repository answers at that path, **not** that the
path is current.

### 33.9 🔴 `3033-R8` / `T258` + `3033-R9` / `T259` — TWO CORRECTIONS TO STANDING ROWS, AND A MODIFIED APACHE IN THE ONE PLACE IT MATTERS MOST

**(a) `hyperledger/besu` has left the Hyperledger organisation.** The live
indexed repository is **[`besu-eth/besu`](https://github.com/besu-eth/besu)**,
1,875★, Apache-2.0 **canonical** (11,357 B -> 9,984 B / `2fe6060f4405`). The old
path still answers `ls-remote` via redirect, which is precisely the trap `33.8`
warns about.

**(b) OpenBB has been repositioned, and the KB's one-line description is now
wrong.** `agents/top.md` carries it as *"the de facto open market-data access
layer"*. Its README on the **`develop`** default branch (not `main`) now reads
**"Open Data Platform by OpenBB (ODP)"**, a *"connect once, consume everywhere"*
integration layer whose named surfaces include **"MCP servers for AI agents"**.
Licence re-verified **Apache-2.0 canonical**. ⇒ **It has moved from "where you
get market data" to "how an agent reaches any licensed data source" — which
makes it more relevant to this KB, not less, and the row should say so.**

**(c) 🔴🔴 The plane's ONLY MiCA-specific reserve auditor ships a MODIFIED
Apache-2.0, and the alteration is in the liability clause.**
[`AAH20/mica-stablecoin-reserve-auditor`](https://github.com/AAH20/mica-stablecoin-reserve-auditor)
badges **Apache-2.0**; its `LICENSE` is **10,121 B raw**, normalises to
**9,932 B** against the canonical **9,984 B**, and fails both inherited
constants. Word-diff against `apache.org` primary gives **three sites, 1,401 ->
1,394 words**:

| Site | Primary Apache-2.0 | This file | Effect |
| --- | --- | --- | --- |
| **§8 Limitation of Liability** | "special, incidental, or **consequential** damages" | "special, incidental, or **exemplary** damages" | 🔴 **`consequential` damages are NO LONGER EXCLUDED** |
| §4 Redistribution | "...work (an example is provided in the Appendix below)." | "...work." | Appendix/NOTICE pointer removed |
| (minor) | — | inserted `use,` | wording |

⇒ 🥇 **Consequential damages — lost profits, business interruption — is the
exposure category that matters in financial services, and it is the one the
alteration re-admits.** A studio that adopts this repo for a MiCA reserve-audit
engagement inherits liability that genuine Apache-2.0 excludes, **while the
GitHub badge says Apache-2.0 and an SPDX scanner agrees.**

📌 **SECOND INDUSTRY CONFIRMING A PATTERN THAT IS NOW WORTH A FLEET LAW.**
`legal` pass 37 found `ThomasMoreAI/legal-skills-open` altered in **§4(d)
attribution** and **§9 warranty** and observed that *"the two altered clauses
are exactly the two a consultancy's legal review reads before adopting."* Here
the altered clauses are **§4 attribution** and **§8 liability**. ⇒ **Across two
industries and two unrelated repos, the altered clauses are the
commercially load-bearing ones and never the boilerplate.** ⚠️ **As in `legal`:
the WHAT and the WHERE are measured; the ORIGIN and the INTENT are not.**

### 33.10 🥇 `3033-R10` / `T260` + `3033-R14` / `T264` — THE DUTY'S OWN LEGAL PHRASE RETURNS **ZERO** REPOSITORIES, AND `T218`'s INFLATION IS VOCABULARY-SPECIFIC

Discovery probe, quoted phrases, `search/repositories`, with **three invented
controls**:

| Query | `total_count` | On-domain? |
| --- | ---: | --- |
| `"proof of reserves"` | **251** | yes — the engineering term |
| `"proof of solvency"` | 46 | yes |
| `"reserve attestation"` | 14 | yes |
| `"payment stablecoin"` | 8 | yes — the US statutory term |
| `"reserve composition"` | **2** | **no — 0 of 2** (a CV repo and an IMF data exercise) |
| `"attestation reconciler"` | 1 | yes (the repo of `33.2`) |
| **`"redemption at par"`** | **0** | **the duty's own legal phrase has NO code** |
| `"frobnicated reserve attestation"` *(control)* | **0** | ✅ |
| `"quantumreserve parlay"` *(control)* | **0** | ✅ |
| `"zxqvw stablecoin"` *(control)* | **0** | ✅ |

✅ **Invented controls 0/0/0 — the channel is sound and the zeros are real.**

🥇 **`"redemption at par"` = 0.** The phrase that *names the obligation* — the
one every one of the eight jurisdictions in `33.3` writes into its rulebook —
matches **no repository on GitHub**. Meanwhile the engineering phrase for one
narrow technique matches 251. ⇒ 📌 **This KB's Trend 13 ("discovery debt is
vocabulary-shaped") gets its sharpest instance yet: the legal vocabulary and the
engineering vocabulary of the same duty DO NOT INTERSECT AT ALL.** A studio
searching the way a lawyer talks finds nothing and concludes there is no supply;
a studio searching the way a cryptographer talks finds 251 repos and concludes
the duty is solved. **Both are wrong, and `33.2` says why.**

🔧 **`T264` corrects `T218`.** `T218` found that unquoted multi-word GitHub
search *"inflates up to infinitely"*. On this plane the inflation is
**251 -> 297 = 1.18x**. ⇒ **The inflation factor is a property of the
vocabulary, not of the search engine.** `T218`'s blacklist should record which
query classes it was measured on; "always quote" remains correct advice, but
"unquoted is useless" is not true here.

### 33.11 Conflicts printed unresolved, and informed gaps

Printed rather than chosen, per this KB's standing rule:

| Conflict | Source A | Source B | My handling |
| --- | --- | --- | --- |
| **Colombia VASP status** | converging on a FATF-aligned VASP regime with Chile and Peru | **no dedicated VASP licensing framework** | **Unresolved.** B is the more specific claim; neither verified against the Superintendencia Financiera |
| **UK policy-statement date** | Skadden: "over the course of **June 2025**" | BoE, FCA PS26/10, PwC: **June 2026** | **Almost certainly a typo in A**, but recorded, not silently corrected |
| **US rule finality** | "as of 2026-10-28 only the OCC rule is final" | FDIC final rule approved **2026-12-10** | **Both true in sequence** — the statutory deadline was 2026-07-18 and was missed |
| **Mexico stablecoin framework** | "moving towards a stablecoin-specific framework" | "**if enacted**, would add a local-currency regime" | **Not enacted.** Treated as proposal |

**Informed gaps — written down because silence looks exactly like coverage:**

| id | Gap |
| --- | --- |
| **`3033-G1`** | **All primary regulatory text on this plane is unreadable from here** (`T253`, 12/12 hosts). Every regulatory claim this pass is secondary. **Structural; do not burn a sweep re-probing** |
| **`3033-G2`** | **Japan**: no reserve or redemption rule located. Only finding is a route for foreign stablecoins via registered intermediaries |
| **`3033-G3`** | **UAE**: escrow custody + monthly disclosure attested, **redemption timing not located** |
| **`3033-G4`** | **Singapore**: the redemption timeframe is **genuinely unset** (MAS consultation closed 2026-10-16). This is a real indeterminacy, not a measurement failure — the distinction matters |
| **`3033-G5`** | **HKMA's supervision guideline was not read** — `www.hkma.gov.hk` is DNS/policy-blocked. Paragraph numbers and the attestation cadence are unmeasured |
| **`3033-G6`** | **MEA: no product layer, nth consecutive pass.** Consistent with `3032-G4` and `legal` `3036-G3` |
| **`3033-G7`** | **The cause of `OpenBB`'s search invisibility is unmeasured** (`T257`). Rename, lag, opt-out and moderation are indistinguishable from here |
| **`3033-G8`** | **No repository was EXECUTED — eighth consecutive pass.** Licences, metadata and READMEs were measured; not one prover was run. `ElementsProject/reserves` is the cheapest candidate and `3032-G8`'s successor |
| **`3033-G9`** | **The market figures (~$310-316B total, ~83% Tether+Circle) are vendor/secondary** and mutually consistent only because they share a DefiLlama snapshot |
| **`3033-G10`** | **`3032-G7` NOT closed** — Germany's national wallet repos were nominated by pass 32 as "cheap and high value" and this pass ran a different plane. It remains open and still cheap |

### 33.12 Sealed-envelope score — **2 HIT, 3 SPLIT, 3 FAIL**, and all three point estimates missed

Envelope `compose/predictions_pass33.md`, **6,463 B / `sha256 fee455f29f86`**,
sealed `2026-12-12T08:36:56Z` before the first search, left byte-verifiable.

| id | Prediction | Result | Measured |
| --- | --- | --- | --- |
| `33-P1` | `"proof of reserves"` total = **55 ± 13** | 🔴 **FAIL** | **251** — 4.6x the point, far outside [42,68] |
| `33-P2` | permissive share = **60% ± 14pp** | 🔴 **FAIL** | **45.0%** — outside [46,74] **by 1.0pp** |
| `33-P3` | day-count jurisdictions = **4 ± 1** | 🔴 **FAIL** | **2** — outside [3,5] |
| `33-P4` | 0 permissive attestation repos **and** >= 5 permissive PoR repos | 🟡 **SPLIT** | second half **HIT** (10); first half **FAILED** — 4 permissive attestation repos exist, with **5 stars between them** |
| `33-P5` | EMEA holds the strictest instrument, NA/APAC the running code | 🟢 **HIT** | BoE: 30% unremunerated central-bank deposits, £40bn cap, 24h redemption; largest live permissive codebase `binance/zkmerkle` 204★ |
| `33-P6` | the by-stars head is **not** an implementation; it is an exchange artefact | 🟡 **SPLIT** | It **is** an exchange artefact (Bitget) **and** it **is** an implementation. **My own wording conflated two claims** |
| `33-P7` | Brazil has zero reserve-duty implementations; LATAM supplies **rails** | 🟡 **SPLIT** | First half **HIT** and stronger than predicted — Brazil imposes **no reserve duty at all**. Second half **WRONG**: LATAM's one artefact is `solanabr/solana-stablecoin-standard`, MIT, 10★, **ARCHIVED** — a token standard, neither rail nor reserve |
| `33-P8` | >= 1 repo offered by a source will not exist | 🟢 **HIT** | `poloniex/tools-go-merkle-verify` — `ls-remote` **DEAD(rc=128)** + `repo:` search **422**. Both channels negative |

🥇🥇🥇 **THE SCORE IS THE INSTRUMENT WORKING.** `legal` pass 37 recorded 8/8 as
a **failure** of the envelope — predictions that cannot fail are decorations —
and prescribed **three point estimates with `Y/X <= 0,25` and no re-run of an
inherited probe**. That prescription was followed, and **all three point
estimates missed.** Each miss produced a finding that the corresponding hit
would not have:

- **`33-P1`'s miss** produced `T264` — I went looking for why I was 4.6x low and
  found that `T218`'s inflation law is vocabulary-specific.
- **`33-P2`'s 1.0pp miss** killed "crypto is permissive by default" and pulled
  the plane's permissive share next to pass 31's identity-plane number. **A hit
  at 46.0% would have confirmed a false belief.**
- **`33-P3`'s miss** produced the pass's most sellable fact: the UK's two
  deadlines for one token (`33.3`).

📌 **And the inherited probe was EXECUTED, NOT PREDICTED — which is how `T251`
was found.** Had the licence invariants been written as predictions, the
reproduction would have been scored "hit" on the lengths and the recipe split
would have stayed invisible for a fourth pass.

⚠️ **`33-P6` is a lesson about envelope WRITING, not about the plane: a
prediction containing two claims joined by "i.e." cannot be scored, because the
two halves came apart.** Next pass: one claim per id.

## 34. The scored person's three duties: explanation, contest and portability (pass 34, 2026-12-12)

**Plane: what a human being who was scored is owed** — the duty to *explain* an
automated credit decision, the duty to let them *contest* it, and the duty to
*hand over their data*. Not the model-assurance plane (`Pattern 2`,
`Pattern 31`), and not open finance as an institutional API (`## 17`): the unit
here is the person, not the model and not the interface.

🔴 **This pass did not choose its own plane, and that is deliberate.** `legal`
pass 38 closed with an explicit nomination for `financial` and with gap
`3038-G9`: twenty-one consecutive passes across the fleet had deferred inherited
high-value targets by preferring a fresh plane, and it recorded that the debt is
only ever paid by a pass that **renounces choosing**. This pass renounces. It
runs `legal`'s nominated experiment and attacks three inherited gaps
(`3033-G8` execution, `3033-G7` the NO-ROW cause, the FINOS/LF report).

Measured virgin before opening, across all nine files: `data portability` **0**,
`adverse action` **0**, `SCHUFA` **0**, `right to explanation` **0**,
`Equal Credit` **0**, `reject inference` **0**, `Article 22` **1** (a passing
mention, never a plane). Envelope `compose/predictions_pass34.md`
(**10,936 B / `sha256₁₂ 37282ad82e3a`**, sealed `2026-12-12T20:36:26Z`).

### Findings index — pass 34

| id | ticket | one line |
| --- | --- | --- |
| `3034-R1` | `T265` | **The fleet's "recipient" law falls. What decides tier population is whether the duty is discharged by an ARTEFACT or by a JUDGMENT** — and that explains 4 of 4 |
| `3034-R2` | `T266` | Two duties, **one regulation, one person, one regulator**: Art 20 has a 3,624★ Apache head and a state-maintained MIT pair; Art 22 has four repos and **two stars between them** |
| `3034-R3` | `T267` | The world's oldest automated-decision explanation duty is **American, financial and fifty years old** — and its tier is three hobby repos. **Age does not drive supply** |
| `3034-R4` | `T268` | **Both of the world's great financial-portability mandates collapsed inside fourteen months**: §1033 enjoined, FiDA being withdrawn. The right survives only where it is *generic* |
| `3034-R5` | `T269` | **The template in the tier.** The one Apache-2.0 repo named after the plane's own legal phrase is an **unfilled scaffold** — and every channel this fleet uses passed it |
| `3034-R6` | `T270` | My own licence classifier misfired: **GPL-3.0 contains the string "GNU Affero General Public License" three times** (§13). Caught before publication |
| `3034-R7` | `T271` | **13th cause of `NOASSERTION`: the licence BY REFERENCE** — a 165-byte file containing a hyperlink instead of a grant |
| `3034-R8` | `T272` | `curl -sI github.com` has a **new and worse failure mode**: `200 Connection Established` for a repo that does not exist |
| `3034-R9` | `T273` | **`NO-ROW` is not a blind spot.** 3 of 3 `NO-ROW` results were repos that do not exist — and I had guessed their names. Reframes `3033-G7` |
| `3034-R10` | `T274` | The census ranks the **archived** repo above its live successor: `fidesops` (49★, 2022) returned, `fides` (484★, 2026) absent |
| `3034-R11` | `T275` | A legal term of art **colonised by SEO spam**: `"principal reasons"` = 5 hits, **0 on-domain**, head is refrigerator repair in Mumbai |
| `3034-R12` | `T276` | **10 of 10 primary hosts refused, in both channels.** The 21-pass-deferred FINOS report is an **environment wall, not research debt** |
| `3034-R13` | `T277` | **Executing a cloned repository is not permitted in this environment.** `3033-G8`'s eight-pass deferral was never laziness |
| `3034-R14` | `T278` | **The invented-handle streak breaks**: 8 of 8 repos named by search summaries exist. The only invented handles this pass were **mine** |

### 34.1 🥇🥇🥇 `3034-R1` / `T265` — THE RECIPIENT LAW FALLS. THE DISCRIMINATOR IS **ARTEFACT vs JUDGMENT**, AND IT EXPLAINS FOUR OF FOUR

`legal` pass 38 published a fleet law: **the tier populates according to WHO the
duty is owed to.** A duty owed to a *regulator* (CRA art. 14) had 40 repos; two
duties owed to a *person* (DSA art. 20, GDPR art. 22) had ~0. It then nominated
the case designed to break it — **a duty owed to a person that is pure format,
without judgment: data portability** — and stated the decision rule in advance:
empty ⇒ the recipient decides, 4 of 4; populated ⇒ the recipient does not
decide.

**The census is in, and the tier is populated.** Quoted phrases,
`search/repositories`, 2026-12-12, with three invented controls:

| Query | `total_count` | Permissive **and** pushed in 2026 | On-domain? |
| --- | ---: | ---: | --- |
| `"data portability"` | **173** | — | yes, but cross-industry |
| `"data subject request"` | 55 | — | yes |
| `"subject access request"` | 44 | — | yes |
| `"right to data portability"` | 3 | 0 | yes |
| **FORMAT side, de-duplicated** | — | **8** | — |
| `"adverse action notice"` | 16 | — | yes |
| `"adverse action" credit` | 65 | — | yes |
| `"right to explanation"` | 3 | 1 *(a template — `34.5`)* | yes |
| `"principal reasons"` | 5 | 0 | **no — 0 of 5** (`34.11`) |
| **`"contest automated decision"`** | **0** | 0 | the duty's own phrase |
| **JUDGMENT side, de-duplicated** | — | **3** | — |
| `"frobnicated adverse action"` *(control)* | **0** | — | ✅ |
| `"zxqvw data portability"` *(control)* | **0** | — | ✅ |
| `"quantumparlay principal reasons"` *(control)* | **0** | — | ✅ |

✅ **Invented controls 0/0/0 — the channel is sound and the zeros are real.**

📌 **`34-P3` HIT, `34-P2` FAILED.** The two were built to be mutually exclusive,
so one failure was guaranteed and declared in advance. **The recipient law does
not survive.** But the replacement is not "format vs judgment" as a matter of
form — it is sharper, and it is about the *deliverable*:

> **A duty discharged by producing an ARTEFACT — a file, a report, an export —
> accumulates permissive code. A duty discharged by reaching a DEFENSIBLE
> DECISION does not.**

**Scored against all four cases, it explains 4 of 4 where the recipient law
explains 3 of 4:**

| Duty | Owed to | Discharged by | Tier | Recipient law | Artefact law |
| --- | --- | --- | ---: | --- | --- |
| CRA art. 14 | regulator | a **report** | 40 | ✅ | ✅ |
| DSA art. 20 | person | a **reasoned** internal decision | ~0 | ✅ | ✅ |
| GDPR art. 22 | person | a **reasoned** review | ~0 | ✅ | ✅ |
| **GDPR art. 20** | **person** | an **export** | **populated** | ❌ | ✅ |

🥇 **Why this is worth more than a score correction: the two decisive cases are
in the SAME REGULATION.** Articles 20 and 22 of the GDPR are owed to the same
person, enforced by the same authority, carry the same one-month clock
(art. 12(3)) and have been in force the same eight years. **Every variable the
recipient law relies on is held constant between them, and the tiers are
nothing alike** (`34.2`). That is as close to a controlled experiment as this
fleet is going to get, and it is only possible because `legal` nominated the
pair instead of opening a new plane.

⚠️ **The honest qualification, stated before anyone reads the tables as a
Globant capability claim: the populated tier is CROSS-INDUSTRY, not financial.**
The head is `dtinit/data-transfer-project`; the state-maintained pair belongs to
the UK **Ministry of Justice**; `ethyca/fides` is general privacy engineering.
**Nothing in the format tier is finance-specific.** The finance-specific
portability code lives in the open-banking cluster — and that cluster is
**copyleft at the head** (`34.4`). Three layers, three licence regimes, and a
studio that confuses them will ship the wrong one.

### 34.2 🥇🥇🥇 `3034-R2` / `T266` — THE CONTROLLED PAIR: SAME REGULATION, SAME PERSON, SAME CLOCK, AND 3,624 STARS VERSUS TWO

All rows `git ls-remote` ALIVE 2026-12-12; licences read from
`raw.githubusercontent.com` and classified **by content, not by badge**; stars
and push dates from `search/repositories`.

**GDPR Article 20 — the export duty. Permissive and alive:**

| Repo | Licence (measured) | Stars | Last push | Branch |
| --- | --- | ---: | --- | --- |
| https://github.com/dtinit/data-transfer-project | **Apache-2.0** (11,358 B, `cfc7749b96f6`) | **3,624** | 2026-12-08 | `master` |
| https://github.com/ethyca/fides | **Apache-2.0** (11,357 B, `c71d239df917`) | 484 | 2026-08-06 | `main` |
| https://github.com/PDP-Connect/pdpp | **Apache-2.0** (11,357 B) | 16 | **2026-12-12** | `main` |
| https://github.com/harrytyp/elabftw-gdpr | **MIT** (1,059 B) | 4 | 2026-11-23 | `main` |
| https://github.com/MrLouisWright/dsar-warden | **MIT** (1,068 B) | 2 | 2026-11-04 | `main` |
| https://github.com/jeffersongoncalves/laravel-gdpr-dsar | **MIT** (1,083 B) | 2 | 2026-12-01 | `main` |
| https://github.com/ministryofjustice/hmpps-subject-access-request-api | **MIT** (1,098 B) | 1 | 2026-12-08 | `main` |
| https://github.com/ministryofjustice/hmpps-subject-access-request-worker | **MIT** (1,098 B) | 1 | **2026-12-11** | `main` |

**GDPR Article 22 / ECOA — the reasoned-decision duty. Everything found:**

| Repo | Licence (measured) | Stars | Last push | What it really is |
| --- | --- | ---: | --- | --- |
| https://github.com/mehtavishwa30/adverse-action-notice-copilot | **MIT** (1,098 B) | **0** | 2026-10-08 | 3,363 LOC, solo author |
| https://github.com/gyanpattnaik/AI-Credit-Decisioning-Engine | **MIT** (1,064 B) | 1 | 2026-05-06 | 2,307 LOC, solo author |
| https://github.com/subhasishgoswami02/regulated-credit-decision-sandbox | **MIT** (1,073 B) | 1 | 2026-07-20 | **387 LOC, and the best artefact on the plane** (`34.3`) |
| https://github.com/abhis-s/xai-eu-right-to-explanation | Apache-2.0 (11,356 B) | 0 | 2026-12-07 | 🔴 **an unfilled template** (`34.5`) |
| https://github.com/psvlnandu/rag-adverse-action-notice | 🔴 **none, 10 spellings** | 0 | 2025-10-25 | not vendorable |
| https://github.com/rogelioamancisidor/reject_inference | **GPL-3.0** (35,149 B, `3972dc9744f6`) | 9 | 2021-10-25 | a *technique*, not a duty (`34.6`) |
| https://github.com/CodeRed77/LendingClubRejectInference | 🔴 **none, 10 spellings** | 9 | 2019-03-31 | not vendorable |

📌 **The numbers, stated plainly: the export duty has 8 permissive live repos
and 4,132 stars, headed by a cross-industry consortium and maintained in part by
a national government. The reasoned-decision duty has 3 permissive live repos
with real code and TWO STARS BETWEEN THEM, every one a solo hobby project.**

🥇 **And the most telling cell in either table is a zero: `"contest automated
decision"` returns 0 repositories.** `legal` measured **2** for the same words
*unquoted*. Quoting took it to zero — consistent with this KB's `T218`/`T264`
vocabulary findings, and it means **the phrase that names the remedy matches no
code on Earth.** Trend 13 ("discovery debt is vocabulary-shaped") again, and
`33.10`'s `"redemption at par"` = 0 now has a sibling.

### 34.3 🥇🥇 `3034-R3` / `T267` — THE OLDEST DUTY IN THE WORLD IS AMERICAN, FINANCIAL, FIFTY YEARS OLD, AND UNIMPLEMENTED

`legal` `3038-R1` reasoned that the duty had to be *recent* for its tier to be
empty. **This plane supplies the oldest available case and kills that
explanation.**

**ECOA (1974) / Regulation B, 12 CFR 1002.9 (1976)** requires a creditor to give
an applicant the **principal reasons** for a denial, and it satisfies every
condition `legal` demanded of a hard test: owed to a person; **numeric** (30
days); **no size exemption**; and in force for **fifty years** — predating GDPR
art. 22 by **forty-two**.

📌 **`34-P5` HIT, and `34-P4` SPLIT.** I predicted `"adverse action notice"`
would return **≤ 5**; it returned **16**, so the count failed. The substantive
half held: **not one of the 16 is a deployable lender implementation** — the
by-stars head is two 1★ student projects (`Ibuzor/Loan-Default-Prediction`,
`gyanpattnaik/AI-Credit-Decisioning-Engine`) and three 0★ repos. ⇒ **Age does
not drive supply. Fifty years produced three hobby projects.**

🥇 **The exception proves the rule, and it is the best artefact on the plane.**
`subhasishgoswami02/regulated-credit-decision-sandbox` (**MIT**, 1★, 387 LOC) is
the only repository measured that treats the duty as the deliverable: reason
codes in versioned YAML (`policy/adverse_action_codes.yaml`, AA01–AA08), a
content-hashed policy version, an append-only `audit_log.jsonl`, and an explicit
`REVIEW` outcome for borderline cases. Its author states the reason it exists in
the README: *"I build decisioning products in regulated lending. Most of that
work cannot be open-sourced."* 📌 **That sentence is this plane's whole
economics in one line — the artefact is a deliberately built analogue of
proprietary work, which is exactly what you get when the duty requires judgment:
the judgment stays inside the firm and only the shape of it is publishable.**

⚠️ **US status, secondary-source only (`34.12`): the CFPB withdrew its AI
adverse-action circulars in May 2025, and the duty in 12 CFR 1002.9 is
unchanged** — the obligation outlived the guidance about it.

### 34.4 🥇🥇🥇 `3034-R4` / `T268` — BOTH GREAT FINANCIAL-PORTABILITY MANDATES COLLAPSED INSIDE FOURTEEN MONTHS, AND THE SURVIVING RIGHT IS THE GENERIC ONE

The sharpest regional result this KB has produced, and neither half was
predicted:

- 🔴 **United States — §1033 is ENJOINED.** The CFPB's Personal Financial Data
  Rights rule was stayed on **2025-10-29** (*Forcht Bank v. CFPB*, E.D. Ky.),
  the Bureau is enjoined from enforcing it while it reconsiders, a replacement
  went to OIRA on **2026-08-06**, and as of late November 2026 no proposed or
  final revision had appeared in the Federal Register. **The first compliance
  date (2026-04-01) passed without becoming an enforcement trigger.**
- 🔴 **European Union — FiDA is being WITHDRAWN.** On **2026-11-04**, five weeks
  before this pass, the Commission announced its intention to withdraw the
  Financial Data Access Regulation within six months, listing it in the 2027
  work-programme withdrawal annex. Stated reason: three years with the
  co-legislators, **no trilogues since June 2025**, no prospect of Council
  support. Withdrawal is not yet final — Parliament and Council must be heard
  and it must appear in the Official Journal.

📌 **Two jurisdictions, opposite legal mechanisms — a court injunction and a
legislative withdrawal — and the same outcome: the financial-sector portability
mandate is not operative in either.** Meanwhile the duty that *is* operative in
both is the **generic** one: GDPR art. 20 in the EU, and in the US the
ordinary consumer-protection baseline. ⇒ 🥇 **This is why the format tier is
cross-industry (`34.1`): the finance-specific mandate keeps being killed, so the
code that exists was written against the generic right.** A studio that built on
§1033 or FiDA in 2025 built on sand; a studio that built on art. 20 still has a
product.

🥇 **`34-P6` HIT, with a correction that matters.** I predicted abundant
permissive supply wherever portability is an institutional API. **Abundant, yes
— permissive, no.** `"open banking"` returns **1,772** repositories, but the
head is copyleft:

| Repo | Licence (measured) | Stars | Last push | Branch |
| --- | --- | ---: | --- | --- |
| https://github.com/OpenBankProject/OBP-API | 🔴 **AGPL-3.0** (34,520 B, `57c8ff33c9c0`) | **1,744** | 2026-12-11 | **`develop`** |
| https://github.com/adorsys/open-banking-gateway | 🔴 **AGPL-3.0** (34,523 B, `0d96a4ff68ad`) | 343 | 2026-01-09 | **`develop`** |
| https://github.com/noskillish/bankmcp | **MIT** (1,065 B) | 347 | 2026-12-02 | `main` |
| https://github.com/kaihv/open-banking-chile | **MIT** (1,067 B) | 235 | 2026-05-13 | `main` |
| https://github.com/not-a-bank/open-banking-tracker-data | 🔴 **CC, not a software licence** (19,088 B) | 334 | — | `master` |

⇒ 📌 **The two largest open-banking codebases on Earth are AGPL-3.0 and cannot
be embedded in a Globant client deliverable without the client accepting
network-copyleft.** The permissive alternatives are an order of magnitude
smaller. **Trend 19 survives in its weak form (supply follows the interface
spec) and fails in its strong form (permissive supply does).**

⚠️ **Note both default branches are `develop`, not `main`** — a reader who
checks `main` sees nothing. This KB has now measured `develop`, `master`, `dev`
and `main` as default branches on one plane in one hour.

### 34.5 🥇🥇🥇 `3034-R5` / `T269` — THE TEMPLATE IN THE TIER: EVERY CHANNEL THIS FLEET USES PASSED AN EMPTY REPOSITORY

`abhis-s/xai-eu-right-to-explanation` is the single most on-point name the
census produced: the only **Apache-2.0** result for `"right to explanation"`,
pushed **2026-12-07**, five days before this pass. Every verification channel
this fleet trusts cleared it:

| Channel | Verdict on this repo | Truth |
| --- | --- | --- |
| `search/repositories` | real, Apache-2.0, fresh | ✅ all true |
| `git ls-remote` | **ALIVE** | ✅ true |
| `raw.githubusercontent.com` LICENCE | Apache-2.0, 11,356 B, content-verified | ✅ true |
| name match to the duty | exact | ✅ true |
| **`git clone` + read** | 🔴 **an unfilled course scaffold** | **the only channel that caught it** |

**Measured after cloning:** the README is the template's own
`# [Your Project Title Here]` with **19 unfilled `[...]` placeholders**; the
three notebooks hold **17 code cells and ZERO outputs** — never executed — and
their content is the scaffold's own example code, including
`df = pd.read_csv('your_dataset.csv')` and
`# Your code for handling missing values goes here`; the directory tree is the
unmodified five-stage bootcamp layout (`0_LiteratureReview` … `4_Presentation`,
each with its `INSTRUCTIONS.md`).

⚠️ **I had to correct myself mid-measurement, and the correction is part of the
finding.** My first read was "contains no implementation at all." That was too
strong: the notebooks *do* contain code cells. Counting them showed what the
code actually is — **the template's placeholder cells, unrun** — which is a
narrower and better-evidenced claim. 📌 **"Empty" and "unfilled" are different
findings and only one of them is true.**

⇒ 📌 **THE FLEET'S METHOD CANNOT DISTINGUISH AN IMPLEMENTATION FROM A
SCAFFOLD.** Licence, liveness, freshness, star count and name are all
*metadata*, and metadata is exactly what a template inherits from its author.
**The only discriminator is opening the repository.** Every "N permissive repos
on this plane" in this KB's history carries this unmeasured error term — and on
the judgment side, where the tier is 4 repos, one template is **25 % of the
tier.**

🔵 **The cheap guard, for the next pass and for client work:** before a repo
enters a table, check (a) does the README still contain `[`-bracketed
placeholders, (b) do its notebooks have **zero** outputs, (c) does any file
mention the duty it is named after. All three are one `grep` each. The third
caught this repo too: **exactly one file** in it mentions GDPR or explanation at
all.

### 34.6 🔴🔴 `3034-R6` / `T270` — MY OWN LICENCE CLASSIFIER MISFIRED, BECAUSE **GPL-3.0 CONTAINS THE WORDS "GNU AFFERO GENERAL PUBLIC LICENSE"**

My first classifier tested `"gnu affero" in text.lower()` before testing for
GPL, which is the obvious reading order. It reported
`rogelioamancisidor/reject_inference` as **AGPL-3.0**. GitHub's badge said
**GPL-3.0**. One of us was wrong.

**Measured:** the file's own heading is `GNU GENERAL PUBLIC LICENSE / Version 3,
29 June 2007`, and it contains the substring `affero` **three times** — because
**GPL-3.0 §13 is titled "Use with the GNU Affero General Public License"**.
GitHub was right; my classifier was wrong.

⇒ 📌 **ANY classifier that tests for `"gnu affero"` anywhere in the text
misclassifies EVERY GPL-3.0 file as AGPL-3.0.** This is not a corner case; it is
every GPL-3.0 repository in existence. The two fixes, both now in the harness:

1. **Classify on the licence's own title block** (first 12 lines), not on the
   whole text.
2. **Corroborate with bytes**, which discriminate cleanly here:
   **GPL-3.0 = 35,149 B** vs **AGPL-3.0 = 34,520 / 34,523 B**.

🔵 **And a caution on constants, confirming `legal` `3038-R2` from the other
side: AGPL-3.0 measured 34,520 B in one repo and 34,523 B in another — 3 bytes
apart, same licence, no alteration.** ⇒ **Publish the function and the identity
you measured under, never the bare figure.** A byte count is a corroborating
signal, not an identity.

🥇 **This is the third consecutive industry in which writing the harness before
publishing caught a defect in its own author** (`legal` `3038-R2`,
`financial` `33.1`). It is also the second time the trap was **case- or
substring-shaped inside a legal-text comparison**, which `legal` `3038-R5`
flagged for filenames. **Normalise, anchor, and corroborate — in every text
comparison, not just the ones you remember.**

### 34.7 🥇 `3034-R7` / `T271` — THE **13TH** CAUSE OF `NOASSERTION`: A LICENCE THAT IS A HYPERLINK

The fleet's catalogue of `NOASSERTION` causes stood at twelve (`legal` `3038-R4`
/`R5` added BSL and prose-preambled AGPL). **Number thirteen is new in kind:**

`swicg/activitypub-data-portability` (25★, pushed 2026-09-23) carries
`LICENSE.md` of **165 bytes** whose entire content is:

> *All documents in this Repository are licensed by contributors under the
> [W3C Software and Document License](https://www.w3.org/Consortium/Legal/copyright-software).*

**There is no grant in the repository.** The licence is *incorporated by
reference* to a URL. GitHub reports `NOASSERTION`, correctly — there is nothing
there to classify.

⇒ 📌 **A licence file is not a licence. A 165-byte LICENSE is a pointer, and a
pointer can move, 404, or be versioned out from under you.** For vendoring, this
is strictly worse than `NOASSERTION` with no file at all, because it *looks*
licensed in every automated scan. **Add a minimum-length gate: any licence file
under ~400 bytes is a pointer or a one-line grant and must be read by a human.**

🔵 Also measured, and the fleet's standing lesson holds a fourth time:
`not-a-bank/open-banking-tracker-data` (334★) carries a **19,088-byte Creative
Commons** licence — real, long, and **not a software licence**. `NOASSERTION` is
the absence of a signal, in both directions.

### 34.8 🔴🔴 `3034-R8` / `T272` — THE `curl -sI` CHANNEL IS NOW WORSE THAN USELESS: IT RETURNS **200 FOR A REPO THAT DOES NOT EXIST**

Pass 33 (`33.7` / `T256`) measured `curl -sI https://github.com/<slug>` at
**403 on 33 of 33** and called the task instruction to verify URLs that way
inoperative. **This pass measured it again and the failure mode has changed:**

| Target | `curl -sI` first line |
| --- | --- |
| `https://github.com/apache/fineract` *(real)* | `HTTP/1.1 200 Connection Established` |
| `https://github.com/frobnicated/quantum-parlay-xyz` *(invented)* | `HTTP/1.1 200 Connection Established` |

📌 **That 200 is the proxy's `CONNECT` response, not GitHub's.** A 403 at least
*looked* like a failure. **A 200 for an invented repository looks like
confirmation, and anyone verifying URLs that way this hour would have published
every hallucinated handle as verified.** ⇒ 🔴 **The standing task instruction
"verify every URL with `curl -sI`" is not merely inoperative here — following it
would actively manufacture false positives.** The two channels that discriminate
remain `git ls-remote --exit-code <url>` (**without `-h`** — `legal` `3038-R6`)
and `raw.githubusercontent.com`.

✅ **Both were re-validated with controls BEFORE any verdict this pass** — 2 real
ALIVE / 2 invented DEAD — per `legal` `3038-R6`'s rule that controls precede
verdicts, not follow the one that looks wrong.

### 34.9 🥇🥇 `3034-R9` / `T273` — `NO-ROW` IS NOT A BLIND SPOT, AND I ALMOST BLAMED THE CHANNEL FOR MY OWN GUESSES

`3033-G7` left the cause of `search/repositories` returning no row for a live
repo **unmeasured**, and `T257` framed it as a census blind spot. While
assembling the platform set I hit **three** `NO-ROW` results at once and was one
keystroke from recording "blind spot reconfirmed, 3 more cases."

**Then I checked whether the repositories exist.** All three names —
`transcend-io/consent-manager`, `mifosx/mifosx-docker`,
`OpenBankProject/obp-api-explorer` — were **plausible names I had guessed**, and
`git ls-remote` reports all three **DEAD**.

⇒ 📌 **`NO-ROW` was CORRECT in 3 of 3 cases. It is not evidence of a blind spot;
it is usually evidence that the repository does not exist.** `3033-G7` should be
re-read accordingly: `OpenBB-finance/OpenBB` remains a genuine single anomaly,
**not an instance of a general defect**, and this pass found **zero** new
instances of it. 🔵 **The discipline that saved this is `legal` `3038-R6`'s,
applied to a result I LIKED rather than one I distrusted: I was about to confirm
an inherited finding, which is exactly when a control is least likely to be
run.**

### 34.10 🥇 `3034-R10` / `T274` — THE CENSUS RANKS THE ARCHIVED REPO ABOVE ITS LIVE SUCCESSOR

`"data subject request"` returns `ethyca/fidesops` at the head: Apache-2.0,
49★ — and **last pushed 2022-11-30**, four years stale. The project it became,
`ethyca/fides` (**Apache-2.0, 484★, pushed 2026-08-06**), **does not appear in
the phrase census at all.**

📌 **The phrase match favours the dead repo**, because the archived project's
name and description carry the exact legal vocabulary while its live successor
was renamed to a product word. ⇒ **A census by phrase systematically
under-ranks the maintained descendant of a renamed project.** This is a
different mechanism from `T257`'s invisibility (that was absence; this is
mis-ranking) and it is far more dangerous in a client deck, because the row is
real, the licence is real, and only the **date** says it is a corpse.

🔵 **Guard: for any repo entering a table, the push date is not metadata, it is
the finding.** This pass's format tier splits cleanly on it — 8 alive versus
4 stale-permissive (`fidesops` 2022, `dsrhub` 2023, `alias-js` 2023, and
`WithSecureOpenSource/gdpr-subject-rights-api` at **2018-07-06, eight years
dead**, still Apache-2.0 and still the 4th hit).

### 34.11 🥇🥇 `3034-R11` / `T275` — A LEGAL TERM OF ART COLONISED BY **SEO SPAM**, AND IT IS A NEW NOISE SPECIES

`"principal reasons"` — the operative phrase of 12 CFR 1002.9, the words the
statute itself uses — returns **5 repositories, 0 of them on-domain.** The
by-stars head:

| Repo | What it is |
| --- | --- |
| `servicecente258/Onida-Refrigerator-Repair-Mumbai-` | appliance-repair SEO page |
| `center040/Samsung-Refrigerator-Service-Center-Marine-Lines` | ditto |
| `servicecente147/…-Marine-Lines` · `servicecente963/…-Marine-Lines` | ditto, ×2 more |
| `faridulislam/Five-Good-Reasons-Why-A-Fitness-Tracker-…` | content-farm listicle |

📌 **The contaminating corpus is commercial SEO spam using GitHub repositories
as backlink hosts, and it wins on a legal phrase because the phrase is ordinary
English ("the principal reasons why…").** This is a **new species** for the
fleet's catalogue, and it is neither of the two already recorded: not acronym
homonymy (`legal`'s `SAR`/`ADM`) and not substring contamination inside a longer
word (`SARasa`, `ADMin`). **It is a full, correctly-matched phrase whose
on-domain meaning is swamped by an off-domain industry.**

⇒ 🥇 **The hard rule this yields, which the acronym rule does not cover: a legal
phrase made of COMMON WORDS is not a discovery instrument, however exact the
quoting.** Compare, on this very plane: `"adverse action notice"` (16, on-domain
— a term of art with a rare word in it) against `"principal reasons"` (5, 0
on-domain — three ordinary words). **The discriminator is lexical rarity, not
quoting and not domain.**

📌 **And `34-P1` is SPLIT, in the half I declared weakest in advance.** The count
HIT (`"data portability"` = **173** ≥ 150). The head composition **FAILED**: I
predicted ≥3 of the top 5 off-domain and measured **1 of 5** — the head is
`dtinit/data-transfer-project` (3,624★) and three further genuine portability
projects. **I said in the envelope that this was close to a guess and that a
miss would be a real miss. It missed.**

### 34.12 🔴🔴🔴 `3034-R12` / `T276` — **10 OF 10** PRIMARY HOSTS REFUSED IN BOTH CHANNELS, AND THAT FINALLY EXPLAINS A 21-PASS-OLD GAP

`34-P9` HIT. Probed this pass, `curl` + `WebFetch`:

| Host | Channel 1 (`curl`) | Channel 2 (`WebFetch`) |
| --- | --- | --- |
| `eur-lex.europa.eu` · `curia.europa.eu` | `000` / 403 `connect_rejected` | — |
| `ecfr.gov` · `consumerfinance.gov` | `000` / 403 `connect_rejected` | — |
| `legislation.gov.uk` · `law.go.kr` | `000` / 403 `connect_rejected` | — |
| `gov.br` · `bcb.gov.br` | `000` / 403 `connect_rejected` | — |
| **`finos.org`** | `000` / 403 `connect_rejected` | 🔴 **`ENOTFOUND`** |
| **`jbs.cam.ac.uk`** (the Cambridge CCAF PDF) | `000` / 403 `connect_rejected` | — |

**10 of 10 refused.** Every regulatory and doctrinal claim in this pass is
therefore **secondary-source**, including: the §1033 injunction, the FiDA
withdrawal, ECOA/Reg B's text, *SCHUFA* (C-634/21), *Dun & Bradstreet Austria*
(C-203/22), and every regional date below. `3033-G1` is confirmed and widened
from 12 financial-regulator hosts to **the courts, the statute books and the
research hosts as well**.

🥇🥇🥇 **And here is the result that was worth renouncing the plane for.** Gap
`3038-G9` recorded that the **FINOS / Linux Foundation** *State of Open Source
in Financial Services* report had gone **twenty-one consecutive passes**
untouched, with each pass "recommending" it to the next, and noted that
`financial` is the industry it actually concerns. **Measured: `finos.org` is
refused at the proxy AND fails to resolve under `WebFetch`.** ⇒ 📌 **The report
was never deferred out of laziness. It is unreachable from this environment in
both available channels.** Twenty-one passes of "we should really read it" were
twenty-one passes of an **unstated environment restriction masquerading as
research debt** — exactly the misclassification `3033-G1` corrected for
regulator text, repeated for a research PDF and left undiagnosed four times
longer.

🔵 **What IS knowable about it, secondary, and it is worth having** (sixth annual
edition, published ~2026-12-08, four days before this pass; FINOS + LF Research
with GitHub and Scott Logic; **215 qualified responses**, June–August 2026):
**88 %** of respondents value open source; financial-services **GitHub commits
up 63 %** year on year; the share of firms actively encouraging contribution has
**tripled since 2024**; **industry standards** remain where collaboration
delivers most value (**47 %**); **AI** ranks as the open-source technology most
valuable to the industry's future; and 🥇 **35 % spend more than half their
engineering capacity maintaining or patching open-source dependencies.** That
last figure is the most directly commercial number this KB has recorded all
month — see `Pattern 149`.

⇒ **`3034-G1` replaces `3038-G9`: stop asking passes to read it. Ask the user to
allow `finos.org`.**

### 34.13 🔴🔴 `3034-R13` / `T277` — **EXECUTING A CLONED REPOSITORY IS NOT PERMITTED IN THIS ENVIRONMENT.** EIGHT PASSES OF "CHEAP AND DEFERRED" WERE WRONG ABOUT THE COST

`3033-G8` has stood for **eight consecutive passes**: *"No repository was
EXECUTED. Running one prover against a fixture would convert this KB's licence
metrology into a capability claim."* Every pass called it cheap. This pass tried
to pay it.

**What happened, recorded exactly:** `git clone` of four repositories —
permitted, and highly productive (`34.5` is entirely a product of cloning and
reading). Then, on `regulated-credit-decision-sandbox`, whose only dependencies
are `PyYAML` and `pytest` and which states it *"runs fully offline, no API
keys"*, the attempt to install those dependencies and run its test suite and CLI
was **refused by this session's safety classifier.**

⇒ 📌 **`3033-G8` is not research debt. It is a capability this environment does
not grant, and the correct action is to ask the user rather than to plan around
it.** I did not retry it by another route, in smaller steps, or via a script.
**`34-P11` FAILED on its load-bearing half** — I predicted execution would take
under 15 minutes and yield a fact invisible from reading. The *second* half was
delivered by **static inspection instead** (`34.5` is precisely such a fact), so
the prediction scores **SPLIT with the decisive half failed**, and the failure is
the more useful result.

🔵 **The experiment it was going to run, left here fully specified so it costs
the next pass nothing but permission.** The plane threw up a conflict my sources
could not settle (`34.15`): **does Regulation B cap adverse-action reasons at
four?** One secondary source says yes; another says the four-item cap belongs to
**FCRA** score disclosure and Reg B sets no number. `regulated-credit-decision-sandbox`
**takes the four-cap reading in code**. The decisive test is one command:
feed it an applicant that trips more than four reason codes and count the codes
returned. **A first-party answer to a live doctrinal conflict, for one `pytest`
run — pending the user's approval.**

### 34.14 🔵 `3034-R14` / `T278` — THE INVENTED-HANDLE STREAK BREAKS, AND THE HALLUCINATION MOVED TO ME

`34-P8` predicted that at least one repository named by a secondary source or
search summary would not exist, continuing the streak `32.4` recorded as "third
industry confirming."

**Measured: 8 of 8 exist.** `AI4Finance-Foundation/FinRobot`,
`AI4Finance-Foundation/FinGPT`, `anthropics/financial-services`,
`TauricResearch/TradingAgents`, `aowang-ai/awesome-finance-agents`,
`ginlix-ai/LangAlpha`, `shiyu-coder/Kronos`, `virattt/ai-financial-agent` —
all **ALIVE**.

📌 **`34-P8` FAILS. The streak is broken and should not be carried forward as an
expectation.** 🥇 **And the inversion is the finding: the only three invented
handles this pass were MINE** (`34.9`). The search summaries named eight real
repositories; the agent running the census guessed three that do not exist. ⇒
**The fleet has been watching the wrong channel. The hallucination risk on a
census is not predominantly in the secondary source any more — it is in the
operator's own plausible-looking guesses, which arrive with no citation to
check.** Every handle in this pass's tables was therefore `ls-remote`-verified,
including the ones I was confident about.

### 34.15 Conflicts printed unresolved, and informed gaps

Printed rather than chosen, per this KB's standing rule:

| Conflict | Side A | Side B | Status |
| --- | --- | --- | --- |
| Does Reg B cap adverse-action reasons at **four**? | yes, four (one secondary source; and `regulated-credit-decision-sandbox` implements it) | no — the four-item cap is **FCRA** score disclosure; Reg B sets no number | 🔴 **UNRESOLVED.** Decisive test specified in `34.13`, blocked on permission |
| Reg B **disparate-impact** rule, April 2026 | "under legal challenge" | effective **2026-07-21** | 🔴 **UNRESOLVED**, both secondary |
| Where the **explanation** right lives in EU law | Art 22(3) itself | **Art 15(1)(h)**, made operative by *Dun & Bradstreet Austria* C-203/22 (Feb 2025); Art 22(3) has no explanation right | ⚠️ **Side B better supported**; one source attributes it to *SCHUFA* itself, which is the least reliable reading |
| India: is an RBI **Account Aggregator** a DPDP **consent manager**? | same function ⇒ effectively yes | different regulator ⇒ **no**, AA ≠ consent manager | 🔴 **UNRESOLVED.** Arbitrage risk flagged by commentators |
| Australia CDR non-bank phase-in **2026-11-09** | scheduled | **not confirmed to have occurred** | 🔴 **UNVERIFIED** — sources predate the date; `cdr.gov.au` not reachable |
| Brazil consignado portability **Nov 2026** launch | planned | unconfirmed | 🔴 **UNVERIFIED**, same cause |

**Informed gaps — `financial`'s own `30NN-Gn` ids, defined here and in
`intel/market.md`'s pass-34 register:**

| id | Gap | Status |
| --- | --- | --- |
| **`3034-G1`** | **`finos.org` is unreachable in BOTH channels, so the FINOS/LF report cannot be read here.** Supersedes the fleet's 21-pass "read the FINOS report" recommendation | **OPEN — ENVIRONMENT, not research. Ask the user to allow the host** |
| **`3034-G2`** | **Executing cloned code is refused by this session's classifier**, so `3033-G8` cannot be closed by any pass under current settings | **OPEN — ENVIRONMENT. Needs the user's decision** |
| **`3034-G3`** | **`apache/fineract` has no licence file at 7 root spellings on `develop`**, though its badge reads Apache-2.0 and `README.md` serves from the same branch and channel (control run). Where the badge derives from is unmeasured | **OPEN — the inverse of `NOASSERTION`: badge present, file absent** |
| **`3034-G4`** | **Korea, Japan, China, Singapore unmeasured on this plane.** `legal` measured PIPA art. 37-2's *re-processing* remedy; whether it reaches **credit** decisions specifically is not measured | **OPEN — nominated, the single cheapest regional gap** |
| **`3034-G5`** | **Canada unmeasured on this plane** (CDR / consumer-driven banking framework). Carried from several passes | **OPEN — nth consecutive** |
| **`3034-G6`** | **The §1033 replacement proposal's content is unknown** — at OIRA since 2026-08-06, nothing in the Federal Register. Dated trigger: re-check | **OPEN — dated trigger** |
| **`3034-G7`** | **FiDA's withdrawal is not yet final** (Parliament/Council to be heard, then OJ). **Do not publish "FiDA is repealed"** | **OPEN — dated trigger, HIGH propagation risk** |
| **`3034-G8`** | **MEA: no product and no regulatory layer on this plane.** Consistent with `3033-G6`, `3032-G4`, `legal` `3036-G3` | **OPEN — nth consecutive** |
| **`3034-G9`** | **The template error term is unquantified fleet-wide.** `34.5` shows one template in a 4-repo tier; **no prior pass's tables were re-checked for the same defect** | **OPEN — nominated, cheap, and it audits this KB's own history** |
| **`3034-G10`** | **`3033-G10` / `3032-G7` still not closed** — Germany's national wallet repos, nominated two passes ago as "cheap and high value." This pass ran `legal`'s nomination instead | **OPEN — inherited twice, carried forward honestly** |

### 34.16 Sealed-envelope score — **4 HIT, 4 SPLIT, 3 FAIL**, and the designed contradiction did its job

Envelope: `compose/predictions_pass34.md`, **10,936 B**,
**`sha256₁₂ 37282ad82e3a`**, sealed **2026-12-12T20:36:26Z** before the first
`WebSearch`, re-verified byte-identical after writing.

| id | Prediction | Score | Measured |
| --- | --- | --- | --- |
| `34-P1` | portability count ≥150 **and** ≥3 of top 5 off-domain | **SPLIT** | 173 ✅ / **1 of 5** off-domain ❌ — the half I declared weakest in advance |
| **`34-P2`** | **recipient law holds, portability tier ≤2** | **🔴 FAIL** | **8 permissive and alive.** The law falls (`34.1`) |
| **`34-P3`** | **judgment law wins, portability tier ≥5** | **✅ HIT** | 8 ≥ 5 |
| `34-P4` | `"adverse action notice"` ≤5 **and** none deployable | **SPLIT** | **16** ❌ / none deployable ✅ |
| `34-P5` | oldest duty is American, financial, numeric, no size exemption, still empty | **✅ HIT** | ECOA 1974 / Reg B 1976, 30 days, 3 hobby repos (`34.3`) |
| `34-P6` | institutional-API supply abundant (≥5) | **SPLIT** | **abundant (1,772) but COPYLEFT at the head** — AGPL ×2 (`34.4`) |
| `34-P7` | LATAM: largest deployed infrastructure, weakest personal right | **✅ HIT** | Brazil ports the **credit itself**, and its LGPD human-review clause was vetoed (`market.md`) |
| `34-P8` | ≥1 repo named by a secondary source will not exist | **🔴 FAIL** | **8 of 8 exist.** Streak broken; the invented handles were mine (`34.14`) |
| `34-P9` | immeasurability: ≥8 of 10 primary hosts refused | **✅ HIT** | **10 of 10**, both channels (`34.12`) |
| `34-P10` | no native `#NN` noise series in this repo | **✅ HIT** | 3 of 3 occurrences cite `legal`'s `#72`; `rotation.json`'s `financial: 264` **is this KB's max `T` ticket** |
| `34-P11` | execution <15 min, ≥1 fact invisible from reading | **🔴 FAIL** | **Not permitted** (`34.13`). The fact arrived from reading instead |

🥇🥇 **The hardened envelope rule `legal` pass 38 introduced has now been
validated in a second industry, and it is the most valuable instrument this
fleet owns.** `34-P2` and `34-P3` were built so they could not both be right:
one failure was **guaranteed before any evidence was seen and published in
advance**, which is what converts the envelope from a bet into a measuring
device. **The guaranteed failure (`34-P2`) is this pass's headline.**

📌 **Three genuine failures and four splits is a GOOD score.** Pass 37 of `legal`
scored 8/8 and its own `3037-R12` called that a bad result, because an envelope
that cannot fail is a decoration. **This one failed in three places, and each
failure taught more than any hit: `34-P2` broke a published fleet law, `34-P8`
broke a four-industry streak and relocated the hallucination risk to the
operator, and `34-P11` converted an eight-pass "cheap" gap into a permission
problem.**

🥇 **The immeasurability clause pays for the SEVENTH consecutive industry**
(`34-P9`, 10 of 10). **Keep it mandatory.** And `34-P10` shows the clause's
value extends to the fleet's own bookkeeping: **a prediction about
`rotation.json` caught a cross-series contamination that four passes had
propagated** — `financial`'s noise field has been carrying a `T`-counter.

## Pass 35 (2026-12-13) — the account-switching and open-banking-access plane: a compulsory foreign interface neither concentrates code nor scatters it, it REPLICATES it once per obligated institution

> Plane chosen by `legal` pass 39's explicit nomination to this industry — the
> only nomination in this fleet's history armed to **kill** a published law
> rather than confirm it. Envelope `compose/predictions_pass35.md`,
> **6,314 B**, **`sha256₁₂ 9a564e08fa4d`**, sealed **2026-12-13T08:34:23Z**
> before the first `WebSearch` and before the first `search/repositories`
> call, re-verified byte-identical afterwards. Score table at `35.16`.

### 35.1 The law under test, and the result

`legal` `3039-R1` said: a tier is **POPULATED** when the duty is discharged by
a **deterministic artefact**, whoever it is owed to; and **CONSOLIDATED** only
when a **foreign interface** forces agreement on a common schema —
**COUNT ← judgement, MASS ← interface.** Its author named its own weakness:
both halves were measured on **one** plane (GDPR art. 20), so they might be two
faces of one article rather than a law.

This plane dissociates the variables. Account switching and open-banking access
are a deterministic artefact **and** carry a foreign interface that is
**compulsory by statute** — the receiving institution's API. The contrast,
suitability assessment (MiFID II art. 25, US Reg BI), is owed to a person, runs
on **judgement**, and has **no foreign interface** at all.

**Measured, 2026-12-13:**

| | switching / open-banking access | suitability / advice |
| --- | --- | --- |
| repos on plane | **85** | **4** |
| stars on plane | **6,292** | **35** |
| highest-starred | `OpenBankProject/OBP-API` **1,744** | `0xzhang-888/multi-agent-robo-advisor` **35** |
| top repo's share of tier stars | **27.7 %** | 100 % of a tier worth 35 stars |
| median stars | **20** | **0** |
| repos at ≤ 5 stars | 14 of 85 (**16.5 %**) | 3 of 4 (**75 %**) |

🥇 **The COUNT half survives, hard: 21× the repositories and 180× the stars.**
The duty with a machine interface has a code tier; the duty with judgement has
four repositories and thirty-five stars, three of them at zero.

🔴🔴🔴 **The MASS half does not survive — and it fails in a way neither
prediction allowed.** `35-P2` (consolidated: top repo ≥ 50 % of tier stars) and
`35-P3` (dispersed: no leader **and** ≥ 50 % of repos at ≤ 5 stars) were written
to be **mutually exclusive**, so that one failure was guaranteed before any
evidence existed. **Both failed.** Top share **27.7 %** is not consolidation;
**16.5 %** at ≤ 5 stars is not dispersion. Median **20**.

⇒ 📌 **`3035-R1`: a compulsory common schema does not concentrate the code and
does not scatter it. It REPLICATES it once per obligated institution, producing
an institutional middle class — many mid-sized repositories, no dominant one,
and almost nothing at zero.** The mechanism is visible in the publisher table
(`35.2`), not in the star histogram.

🥇🥇 **And that repairs `3039-R1` rather than merely refuting it.** `legal`
measured one consortium interface — `dtinit/data-transfer-project`, **one** repo
at 3,650 stars, a schema negotiated **once** by an industry body. This plane
measures interfaces **imposed separately on every obligated party**, and gets 85
repos with no leader. The variable is not *interface vs no interface*. It is
**who agrees the schema**:

> **`3035-R2`: MASS ← whether the interface is negotiated ONCE by a consortium
> (⇒ few, huge) or imposed SEPARATELY on each obligor (⇒ many, mid-sized).
> COUNT ← judgement, as `3039-R1` said.** Both of `legal`'s observations are
> special cases; neither was wrong, and the dichotomy it drew was.

### 35.2 Who actually publishes this tier — the finding the star counts hide

| Publisher | repos | stars | What they are |
| --- | --- | --- | --- |
| `OpenBankProject` | 2 | 1,757 | Vendor platform (AGPL-3.0) |
| `adorsys` | 5 | 634 | Vendor, Berlin Group XS2A (AGPL-3.0) |
| `ConsumerDataStandardsAustralia` | **11** | 513 | 🥇 **Australian regulator's standards body** |
| `OpenBanking-Brasil` | **13** | 483 | 🥇 **Brazilian regime's standards body** |
| `OpenBankingUK` | **11** | 294 | 🥇 **UK Open Banking Limited** |
| `GiroCrab` | 1 | 410 | Independent PSD2/FinTS client (GPL-3.0) |
| `noskillish` | 1 | 347 | `bankmcp`, the agent-shaped entrant (MIT) |
| `not-a-bank` | 1 | 334 | Open-banking API directory |

📌 **Three of the eight largest publishers on this plane are REGULATORS or
their standards bodies, and they publish 11–13 repositories each.** That is the
replication mechanism: each obligated ecosystem stands up its own specs, mock
data holder, mock recipient, conformance suite, directory and test data, at its
own handle. The schema is common; the estate implementing it is not.

🎯 **For a studio this is the most actionable shape on the plane.** You do not
fork one project. You pick the *regional regulator's own estate* — and then the
licence decides everything (`35.3`).

### 35.3 The licence splits by PUBLISHER, not by layer — and the biggest deployment on Earth has the weakest grant

| Licence class | repos | stars | share of stars |
| --- | --- | --- | --- |
| **Permissive** (MIT / Apache-2.0 / MIT-0) | **48** | 1,771 | **28.1 %** |
| **Copyleft** (AGPL-3.0 / GPL-3.0 / LGPL-2.1) | **10** | 2,998 | **47.6 %** |
| **No usable grant** (no licence / NOASSERTION) | **27** | 1,523 | **24.2 %** |

🥇 **Count and mass point opposite ways again, and this is the third industry to
measure it.** Permissive is **56 % of the artefacts and 28 % of the weight**;
copyleft is **12 % of the artefacts and 48 % of the weight**. `legal` pass 39
nominated "re-open your last census and ADD STARS before restating its
conclusion" as a free fleet method. **It pays here immediately: by repo count
this is a permissive plane; by stars it is a copyleft plane.**

🔴🔴 **And the regulator estates do not agree with each other on licensing:**

- **Australia** — `ConsumerDataStandardsAustralia` + `ConsumerDataRight`: the
  mock data holder, mock recipient, mock register, authorisation server,
  standards-testing and the Java/JS holder SDKs are **MIT**. Content-verified:
  `ConsumerDataRight/mock-data-holder` is 511 files / 5.65 MB, licence
  **1,081 B**, real code.
- **UK** — `OpenBankingUK`: **split**. `conformance-suite` (**MIT**, 601 files /
  73.6 MB, pushed 2026-12-10), `directory-api-specs`, `read-write-api-docs-pub`,
  `conformance-dcr`, `knowledge-base-pub` are MIT; `read-write-api-specs` (110
  stars, the org's most-starred), `opendata-api-spec-compiled`,
  `client-registration-api-specs` and the ISO code sets carry **no licence**.
- 🔴 **Brazil** — `OpenBanking-Brasil`: **13 repos in the tier, 483 stars, and
  only `fin_search` and `suporte` carry MIT. Everything else — `areadesenvolvedor`
  (181 stars), `mock-api` (91), `specs-seguranca` (70), `openapi`,
  `massadedados`, `applications-exemplo`, `conformance`, `mqd-client` — has NO
  LICENCE FILE AT ALL.** Verified by `git clone`, not by API metadata:
  `OpenBanking-Brasil/conformance` is **2,037 files, 2.66 MB, and contains no
  `LICENSE` or `COPYING` file**.

⇒ 🎯 **The region running the largest open-finance deployment on Earth —
288.2 million active consents, ~800 institutions, >8 billion API calls a week
(`market.md` LATAM) — publishes the estate that implements it with no grant
Globant can build on.** The usable artefacts for a Brazilian engagement are
third-party: `aws-samples/openbanking-brazilian-auth-samples` (**MIT-0**, 145
stars), `ranierimazili/o2b2-auth-server` (MIT), `knuppe/openbankingbr` (MIT),
`douglac/banco-mcp` (MIT), `skalena/openbankingBR` (Apache-2.0).

📌 **`3035-R3`: on a mandated-interface plane the licence is set by the
PUBLISHER'S publication policy, not by the layer and not by the market.** Three
regulators, one duty, one schema family, three different answers — MIT,
split, and nothing.

### 35.4 The contrast tier, in full, because it fits in one table

`robo advisor suitability in:name,description` returns **4 repositories, total**:

| Repo | Licence | Stars | Last push |
| --- | --- | --- | --- |
| `0xzhang-888/multi-agent-robo-advisor` | **MIT** | **35** | 2026-08-13 |
| `fabianfladischer/candor-robo-advisor` | **MIT** | 0 | 2026-09-05 |
| `manoj652/robo-advisor-agent` | **MIT** | 0 | 2026-12-09 |
| `pebarone/assessor-virtual-api` | none | 0 | 2026-11-11 |

🥇 **And the oldest named instrument is the most telling single datum on this
plane.** `mifid in:name,description` returns 144 repositories; the
highest-starred of them is `bwbadger/mifid2-rts` — **BSD-3-Clause, 18 stars,
last pushed 2018-06-17.** The best-known investor-protection duty in Europe has,
as its leading open-source artefact, an executable form of the RTS documents
that nobody has touched in **eight and a half years** (content-verified: 9
files, 347 KB, licence 1,512 B).

📌 `35-P4` predicted ≤ 3 permissive non-trivial and none deployable. Measured 4
and none deployable — **SPLIT, off by one**, and the off-by-one is a repo pushed
four days before this pass.

### 35.5 🔬 MEASUREMENT CORRECTION, and it invalidates totals this fleet has been
### publishing for several passes: a quoted phrase is honoured in `name` and
### `description` and is NOT honoured in `readme`

Mid-pass I formed the hypothesis that `search/repositories` ignores quotes
entirely, because `"appropriateness test" in:name,description,readme` returned
**24,234** with `niklasvh/html2canvas` at the top, and `"account switching"`
returned **22,645** with `jaywcjlove/awesome-mac` at the top. **The hypothesis
was wrong, and a three-arm control killed it:**

| Control | Result | Reading |
| --- | --- | --- |
| `"consumer data right" in:name,description,readme` | **361** | baseline |
| `"right data consumer" in:name,description,readme` (**same words, scrambled**) | **0** | 🥇 **phrases ARE honoured** |
| `"xyzzy plugh frobnitz" in:name,description,readme` | **0** | negative control passes |
| `"appropriateness test" in:name,description` (**scope swap, same phrase**) | **63** | 🔴 **the scope is the defect** |

⇒ 📌 **`3035-R4`: the phrase is matched in `name` and `description`; adding
`readme` to the scope inflates the same phrase from 63 to 24,234 — a factor of
385.** The scrambled-word control proves the quotes are not being dropped, so
this is not stemming: the `readme` scope returns high-recall matches that the
phrase does not govern.

🔴 **Consequence for this KB's own history: every census this fleet ran as
`"<phrase>" in:name,description,readme` has an inflated total, and the
`in:name,description` form of the same query is sound.** The three big numbers
in this pass's own first sweep — `"account switching"` 22,645,
`"suitability assessment"` 1,245, `"reg bi"` 1,436 — are **readme-scope
artefacts and are not reported as findings anywhere in this update.** The
contrast tier in `35.4` is deliberately measured `in:name,description` only.

⚠️ **And `"reg bi"` carries a second, independent defect worth recording: it is
a substring magnet.** Its 1,436 hits are led by `fgallina/region-bindings-mode`,
`ddurumboy2197/regex-bilan-*`, `AnshulAwasthi21/Linear_Regression_Bike_Sharing`,
`bilawal-mahmood/point_cloud_registration_BIM_with_scan`, `PHSERIS/eReg-Binder`
and `meetwit/reg_bissc_crc6`. **A two-letter second token cannot be censused.
Use `"regulation best interest"`.**

### 35.6 🔴 Three homographs on one plane, and one of them is this industry's own

Pass 39 of `legal` found that `gaming`'s plane-token was the defect, not the
instruction, and asked each industry to check its own. **This industry's
headline token is a homograph, and it is the worst one measured so far:**

- 🔴🔴 **`psd2` is Photoshop.** `psd2 in:name,description` returns 1,279. Of the
  top 20, **eleven** are PSD-to-something converters — `tsunehimatoi/psd2live`
  (1,337 stars, Live2D rigging), `zs9024/quick_psd2ugui`, `sunsvip/PSD2UGUI_X`,
  `fairygui/psd2fgui`, `wanxianjia/PSD2HTML`, `SubjectNerd-Unity/Psd2UnityImporter`,
  `ZeroUltra/PSD2Unity`, `kramerzhang/PSD2SWF`, `CyberAgent/psd2svg`,
  `purplebamboo/psd2html`, `YoyoRD/PSD2UI`. **The second-highest-starred "PSD2"
  repository on GitHub is a Live2D model rigger.** ⇒ **Censusing the EU payment
  directive requires `xs2a` (40 hits, 19 of 20 on-plane) or
  `"berlin group" nextgenpsd2` (96 hits, clean), never `psd2`.**
- 🔴 **`"account aggregator"` is CQRS.** 4,099 hits led by
  `microservices-patterns/ftgo-application`, `qxcnm/Codex-Manager` and a row of
  event-sourcing frameworks, because "account" and "aggregate" are the two most
  generic words in domain-driven design. 🎯 **India's Account Aggregator
  framework — 500 million fulfilled consents, ₹3.82 lakh crore lent in FY26 —
  has NO measurable repository tier under its own name.** That is an informed
  gap, not an absence (`3035-G4`).
- 🔴 **`"open finance"` is a research lab.** 1,162 hits, of which
  `Open-Finance-Lab/*` (RPI) contributes `AgenticTrading`, `FinLoRA`,
  `FinRL_Contest_*`, `RLSolver`, `FinLLM-Leaderboard` — a quantitative-finance
  group, nothing to do with the open-finance regime.

📌 **`3035-R5`: before censusing a plane, scramble-test the token the way `35.5`
scrambles a phrase — and check whether the token is a prefix of an unrelated
file format. `psd2` would have been caught by reading the second result.**

### 35.7 🥇🥇 THE MIT FINGERPRINT RECIPE, RECOVERED — and the missing variable was the copyright line

Pass 28 of this KB recorded that its own licence fingerprint column
"reproduces under none of ~90 recipe/digest combinations despite exact byte
matches," and the gap has stood for seven passes. `legal` pass 39 published
**MIT = 559 B / `06902386a1d4`, 7/7** and told this fleet to reproduce it
without network access. **It does not reproduce here. A different constant
does, and it is stable.**

Measured first-party, by `git clone` and `sha256sum`, three MIT files from three
unrelated publishers:

| Repo | raw bytes | first line of the file | normalised | `sha256₁₂` |
| --- | --- | --- | --- | --- |
| `0xzhang-888/multi-agent-robo-advisor` | 1,068 | `MIT License` | **1,020** | **`fe2a9817987f`** |
| `ConsumerDataRight/mock-data-holder` | 1,081 | `MIT License` | **1,020** | **`fe2a9817987f`** |
| `OpenBankingUK/conformance-suite` (`LICENSE.md`) | 1,068 | `Copyright 2019 Open Banking Limited` | **1,020** | **`fe2a9817987f`** |

**Recipe:** strip `\r`; delete the lines matching `^copyright`, `^mit license$`
and blank lines (case-insensitively); collapse every whitespace run to one
space; trim. **3 of 3 at 1,020 B / `fe2a9817987f`, across three different raw
sizes and TWO DIFFERENT FILE LAYOUTS.**

🟢 **Negative control passes:** the same recipe on `bwbadger/mifid2-rts`
(BSD-3-Clause) gives **1,462 B / `e9ef24f1ef3b`** — a different constant, so the
recipe discriminates rather than flattening everything.

⇒ 📌 **`3035-R6`: the variable the fleet's published recipe never specified is
the COPYRIGHT LINE.** Every MIT file differs there — holder and year — so any
whole-file digest is guaranteed to vary while the *grant* is identical. Collapse
whitespace **and drop the attribution lines** and the grant has one fingerprint.
**This is why eight passes of byte-length matching kept failing in both
directions: length was measuring the holder's name.**

🥇 **And it settles a licence question the metadata could not.**
`OpenBankingUK/conformance-suite` begins `Copyright 2019 Open Banking Limited`,
with no `MIT License` header anywhere — a file a human reviewer would flag as a
bespoke corporate notice. **Its normalised grant is byte-identical to the other
two.** GitHub's `spdx_id: MIT` was right, and now there is a first-party way to
show it. 📌 **A licence is not its header.**

### 35.8 🔴🔴 `curl -sI` manufactures false positives, confirmed for the SECOND consecutive pass

Pass 34 recorded `curl -sI https://github.com/<slug>` returning
`HTTP/1.1 200 Connection Established` for a repository that does not exist.
**Re-run this pass, with a control pair:**

| Handle | `curl -sI` first line | `git ls-remote --exit-code` |
| --- | --- | --- |
| `anthropics/claude-code` (real) | `HTTP/1.1 200 Connection Established` | **ALIVE** |
| `OpenBankProject/OBP-API` (real) | — | **ALIVE** |
| `gmilano/this-repo-does-not-exist-35x9q` (invented) | **`HTTP/1.1 200 Connection Established`** | **rc=128 DEAD** |
| `foo/bar-nonexistent-35x9q` (invented) | — | **rc=128 DEAD** |

The 200 is the proxy's own `CONNECT` reply, not GitHub's, and it is **identical
for the real and the invented handle** — so the channel carries **zero bits** of
existence information. ⇒ 🔴 **The standing instruction "verify every URL before
writing it (`curl -sI`)" does not merely fail here, it inverts: following it
would mark every invented handle as verified.** `git ls-remote --exit-code`
(without `-h`) separates 2 real from 2 invented, cleanly, and is what every
handle in this update was checked with.

### 35.9 🌏 Two regions moved BACKWARD this year, and the prediction that only one would is this pass's third failure

`35-P6` predicted North America would be the **only** region whose open-banking
mandate went backwards. **Measured: North America and EMEA both did, and for
unrelated reasons.** Full regional detail in `intel/market.md`; the comparison:

| Region | Instrument | Direction in 2026 |
| --- | --- | --- |
| **North America** | CFPB **§1033** | 🔴 **BACKWARD** — enjoined (E.D. Ky.), Bureau moved to vacate, April 2026 compliance date passed unenforced, reproposal at OIRA since **2026-08-06**, and the original **ban on data-access fees is being reopened** |
| **EMEA** | **FiDA** (open finance) | 🔴 **BACKWARD** — named among **18 pending proposals the Commission intends to withdraw** (reported **2026-11-04**); **no trilogue since June 2025** |
| **EMEA** | **PSD3 / PSR** (payment accounts) | 🟢 **FORWARD** — final texts agreed **2026-04-23**, Parliament's indicative final vote **2026-12-14**, applicability H2 2027 – Q2 2028 |
| **APAC** | India **AA**, Australia **CDR** | 🟢 **FORWARD**, with Australia narrowing scope while widening coverage |
| **LATAM** | Brazil **Open Finance** | 🟢 **FORWARD**, and the largest deployment measured anywhere |

🥇🥇 **The structural point `35-P6` missed, and it is worth more than the
prediction was: EMEA went backward and forward AT THE SAME TIME, on the same
plane, in the same year.** Payment-account access (PSD3/PSR) advanced to a final
vote while wider financial-data access (FiDA) went on the withdrawal list.
⇒ 📌 **`3035-R7`: Europe is not retreating from open banking; it is declining to
extend it beyond the payment account.** The regime that survives is exactly the
one whose interface already exists and is already in production. **A mandate is
easy to extend along an interface that was built and hard to create where none
is** — which is `3035-R2` showing up in the legislature rather than in the code.

🔵 **UNIT TRAP — fourth industry, and this time it decides which region "leads".**
`35-P7` predicted the strongest mandate and the largest deployment would sit in
different regions; `35-P8` predicted LATAM would lead deployment. **Both turn on
a unit that the sources do not share:**

| Region | Figure | **Unit** |
| --- | --- | --- |
| India (APAC) | **500 million** fulfilled consents (Sept 2026) | **consents** |
| Brazil (LATAM) | **288.2 million** active consents (Oct 2026) | **consents (active)** |
| Brazil (LATAM) | **146 million** customers, **>8 billion** API calls/week | **people**, **calls** |
| Australia (APAC) | **1.2 million** active users (May 2026) | **people** |

⇒ 📌 **India leads on consents; Brazil leads on people and on traffic; and
"fulfilled" (cumulative) is not "active" (standing), so the two leading numbers
are not even the same KIND of count.** `35-P8` scores **SPLIT** on exactly that
distinction, and `35-P7` scores **HIT** on any reading — the strongest surviving
mandate is EMEA's PSD3/PSR, which leads on neither. 🥇 **The fleet's UNIT field
now needs a sibling: ASPECT — cumulative vs standing.** Third instrument in this
series, after `gaming`'s firms-vs-persons and `legal`'s LexisNexis-vs-Thomson-
Reuters.

### 35.10 🔴 Brazil's own regulator-adjacent measurement says 61.5 % of the traffic is wasted

A Zetta study reported via Exame found **61.5 % of Open Finance API queries
return data that has not changed** since the previous call. Set against ~800
participating institutions and >8 billion calls a week, that is the clearest
engineering opportunity on the whole plane and it is **not** an AI opportunity:
it is caching, change-detection and event notification. 🎯 `OpenBanking-Brasil`
already has `poc_notificacoes_eventos` and `mqd-client` (the quality engine) in
the open — **both unlicensed** (`35.3`). **Recipe `P35-3` in `compose/patterns.md`
builds the change-detection layer from the MIT-0 AWS samples instead.**

### 35.11 🔴 The empty-repo hazard did not recur, and the three greds pass 34 proposed produce false positives FIRST

`35-P12` predicted at least one repo on this plane would pass every automated
check and be empty, as `abhis-s/xai-eu-right-to-explanation` did in pass 34.
**It did not happen: all five content-verified repos have real content**
(`OpenBankingUK/conformance-suite` 601 files / 73.6 MB;
`OpenBanking-Brasil/conformance` 2,037 files / 2.66 MB;
`ConsumerDataRight/mock-data-holder` 511 files / 5.65 MB;
`0xzhang-888/multi-agent-robo-advisor` 13 files / 168 KB;
`bwbadger/mifid2-rts` 9 files / 347 KB). **`35-P12` FAILS.**

🔴 **But the guard itself misfired twice out of five, and both misfires are the
same class of error this fleet has now hit five passes in a row:**

| Hit | Where | Verdict |
| --- | --- | --- |
| `TBD` | `OpenBankingUK/conformance-suite` → `docs/reporting.md:21,34` | **FALSE POSITIVE** — `TBD` is the documented value of an undefined **spec field** in a signature-chain table |
| `[...]` | `ConsumerDataRight/mock-data-holder` → `.github/ISSUE_TEMPLATE/feature_request.md:11` | **FALSE POSITIVE** — GitHub's **stock issue-template boilerplate** |

⇒ 📌 **`3035-R8`: the placeholder gate needs a fourth inert span, and it is a
DIRECTORY: `.github/ISSUE_TEMPLATE/` and `PULL_REQUEST_TEMPLATE`. A template
directory is SUPPOSED to contain placeholders — finding one there is the gate
working backwards.** The span list is now: code spans (`gaming`), quoted spans
(`legal` `3039`), spec-table cells, and template directories. **Five consecutive
passes, five false positives, four different industries: this gate has never
once been wrong about a real placeholder and has been wrong about a citation
every single time it fired.**

### 35.12 📊 Immeasurability — eighth consecutive industry, and 12 of 12 this pass

`35-P9` **HITS**. Twelve primary hosts attempted, **twelve refused**
(`403 connect_rejected`), and the second channel agrees: `WebFetch` on
`www.consumerfinance.gov` returns `ENOTFOUND`, the same signature `legal` pass
39 recorded for `diputados.gob.mx`.

Refused this pass: **`www.consumerfinance.gov`**, **`finance.ec.europa.eu`**,
`eur-lex.europa.eu`, **`openfinancebrasil.org.br`**, **`www.bcb.gov.br`**,
**`www.rbi.org.in`**, **`sahamati.org.in`**, **`consumerdatastandards.gov.au`**,
**`www.openbanking.org.uk`**, `www.finos.org`, `www.linuxfoundation.org`,
**`www.jbs.cam.ac.uk`**.

🔴 **`35-P13` also HITS: `3038-G9` stays shut from here.** `legal` pass 39 closed
the FINOS / Linux Foundation *State of Open Source in Financial Services* gap by
index and handed this industry "the perfect excuse to spend a pass reading it
properly." **Both hosts are still refused, so the report remains measured by
index only — ninth pass, and this time by the industry that owns it.**
**The fleet's refused-host list goes from 15 to 24.**

🥇🥇 **And reading it by index found a defect in how it was closed.** `legal`
pass 39 recorded "**93 %** of companies acknowledge **contributing** code." The
Linux Foundation's own summary says "**93 %** of institutions now **permit** open
source contribution in some form." ⇒ 📌 **`3035-R9`: same number, different
PREDICATE. Permitting contribution is a policy; making it is a behaviour, and
the gap between them is the entire subject of the report.** This is the UNIT trap
one level up: not the unit of the count, but the **verb**. **A figure carried
across industries must carry its predicate, or it inverts silently.**
⚠️ Dates also disagree and are printed unresolved: the LF blog is **2026-11-19**,
the companion PDF's own filename is `FINOS_2026_Report_083126.pdf` (**2026-08-31**),
`legal` recorded **November 2026** with a Japanese edition on **2026-12-08**.

Figures from the index, all secondary: **64 %** have agentic AI in production
(**41 %** internal, **23 %** external); **93 %** permit contribution; **58 %**
run an OSPO; **52 %** name security and privacy as the barrier to production AI;
and the report's headline — **governance, not technology, is what limits scaling
AI.** Produced with GitHub and Scott Logic, sponsored by BrightQuery.

### 35.13 📊 The independent global baseline, for once not from a vendor

Cambridge CCAF *2026 Global AI in Financial Services Report* (**628**
institutions, AI vendors and regulators across **151** jurisdictions):
**81 %** of firms adopt AI at some level and **40 %** report advanced adoption,
**more than double** the regulators' share; **fintechs lead incumbents 47 % to
30 %** on advanced AI; **advanced economies are ~7× more likely** to reach the
"transforming" stage than emerging markets; **55 %** of industry and **63 %** of
regulators find AI value hard to measure, rising to **76 %** at large
institutions; **data privacy is the top perceived risk at 73 %**.

📌 **Set against `35.1`: the measurement problem is the sales problem.** 76 % of
large institutions cannot measure the value of what they have deployed, and this
plane's duty tier is the rare place where the deliverable is a **conformance
result** — pass or fail against a published standard. 🎯 **A duty with a
compulsory interface is the one AI engagement whose value does not need a
narrative.**

### 35.14 🥇🥇 Dead-handle audit of this repository — `legal`'s `P151` run here, completed, and it finds a defect in the detector itself

Ran as a fleet nomination, mechanically, over every distinct
`github.com/<owner>/<repo>` handle cited anywhere in this KB. Method per `legal`
pass 39: batched `repo:A repo:B …` qualifiers (they OR), then resolve each
survivor by hand, because **an unqueryable qualifier is dropped silently — the
batch says how many are missing, never which.**

**Scale: 947 distinct handles, 64 batched queries, 26 unaccounted for = 2.7 %.**
Most-cited handles in this KB: `apache/fineract` (21), `arelle/arelle` (14),
`noskillish/bankmcp` (10), `formancehq/ledger` (10), `codespar/mcp-dev-latam`
(9), `finos/common-domain-model` (8), `ai4finance-foundation/finrobot` (8).

🔴 **All 26 suspects are ALIVE under `git ls-remote`. Zero dead handles in this
repository.** That is `legal`'s trap A operating exactly as it warned:
**`ls-remote` follows a redirect silently and reports the old name as healthy**,
so liveness cannot classify a suspect. Classification needs the SHA test.

**Resolved by SHA identity (full 40 characters) with a negative control:**

| Cited handle | Resolves to | Verdict | Citations here |
| --- | --- | --- | --- |
| `microsoft/presidio` | **`data-privacy-stack/presidio`** | 🔴 **REDIRECT** — `49e7011093502c7143942f73d26763386b90dbd3` on both | **3** |
| `giskard-ai/giskard` | **`Giskard-AI/giskard-oss`** | 🔴 **REDIRECT** — `dd2c9a2a9dc6cd90d63421a7efb1265b4175c1ff` on both | **2** |
| `openbb-finance/openbb` | `OpenBB-finance/OpenBB` | 🟢 **NOT a redirect — case only** | **5** |
| `microsoft/presidio` vs `apache/fineract` | — | 🟢 control: different SHAs, no false match | — |

🥇🥇 **Both of `legal` pass 39's own corrections replicate in a second industry,
independently: `microsoft/presidio` has moved to a neutral organisation (and
`legal` noted it had already been "fixed" once in its pass 33 and re-rotted), and
`Giskard-AI/giskard` → `giskard-oss` keeps the SAME OWNER and changes the NAME —
which is why the test condition must be "different HANDLE", not "different
owner."**

🔴🔴 **NEW, and it is a precision defect of the detector that `legal` did not
report: the suspect list is contaminated by CASE.** `openbb-finance/openbb` was
flagged as a suspect and is **not** a bad handle — it is the canonical
`OpenBB-finance/OpenBB` written in lower case. Git handles are
case-**insensitive**, so `ls-remote` resolves it; but **`search/repositories`'s
`repo:` qualifier is case-SENSITIVE**, so the batch silently drops it.
⇒ 📌 **`3035-R10`: `legal`'s trap B is only half the hazard. Normalising case
before COMPARING prevents a false redirect verdict; it does not prevent a false
SUSPICION, because the index and git disagree about case in opposite
directions.** Any `P151` run must re-probe each suspect **at its canonical
casing** before counting it, or the rate is overstated — as it is here, by at
least one of 26.

📌 **Score, stated against what was actually established:** 2.7 % suspicion
rate, **0 % dead**, **≥ 0.2 % confirmed redirected** (2 of 947), and **23 of the
26 suspects not individually resolved**. `35-P11` predicted ≥ 1 % dead or
redirected: the suspicion rate clears it, the **confirmed** rate does not.
**Scored SPLIT, leaning fail.** 🎯 **`3035-G1`: resolve the remaining 23 next
pass at canonical casing — the method is now proven end-to-end with both traps
demonstrated live and a negative control, and nothing in this KB has been
rewritten on the strength of an unresolved suspect.**

### 35.15 🔴 What this pass did NOT establish

- **`3035-G2`** — No primary text of **§1033**, **PSD3/PSR**, **FiDA**, the
  **Payment Accounts Directive art. 10**, the **CDR rules** or the **RBI AA
  master direction** was read. Every legal statement above is secondary.
- **`3035-G3`** — Whether the EU Parliament's **2026-12-14** indicative vote on
  PSD3/PSR actually happened is **unknown**: it falls one day after this pass.
- **`3035-G4`** — India's Account Aggregator ecosystem has **no measurable repo
  tier under its own name** (`"account aggregator"` is a CQRS homograph,
  `35.6`). Try `sahamati`, `finvu`, `onemoney`, `setu` next pass.
- **`3035-G5`** — The **AA interoperability deadline** is reported as both
  **2026-12-01** and **2026-12-31**; unresolved, printed in `market.md`.
- **`3035-G6`** — Brazil's **official** dashboard figure could not be read
  (`openfinancebrasil.org.br` refused); the 288.2 M figure is BIP via
  `letsmoney.com.br`, and the four published readings (208.79 M on 2026-07-31,
  240 M on 2026-08-31, 288.2 M in October, 288 M in November) are **not
  reconciled**.
- **`3035-G7`** — `3034-G10` / `3033-G10` / `3032-G7`, Germany's national wallet
  repos, is **inherited for a FOURTH pass** and still not done. This pass ran
  `legal`'s nomination again. **Carried forward honestly rather than quietly
  dropped.**
- **`3035-G8`** — **Zero third-party code executed: 21st consecutive pass, and
  it is policy, not circumstance.** Five repositories were cloned and read.
  **Zero outward actions: 0 issues, 0 PRs, 0 comments, 0 contacts.**

### 35.16 📊 Sealed-envelope score — pass 35: **5 HIT · 3 SPLIT · 5 FAIL**

Envelope `compose/predictions_pass35.md`, **6,314 B**,
**`sha256₁₂ 9a564e08fa4d`**, sealed **2026-12-13T08:34:23Z** before the first
search, re-verified byte-identical after writing.

| id | Prediction | Score | Measured |
| --- | --- | --- | --- |
| `35-P1` | COUNT half holds: ≥ 8 permissive and alive | **✅ HIT** | **48 permissive repos** of 85 on plane (`35.1`, `35.3`) |
| **`35-P2`** | **MASS holds: top repo ≥ 50 % of tier stars** | **🔴 FAIL** | **27.7 %** |
| **`35-P3`** | **MASS falls: no leader AND ≥ 50 % of repos ≤ 5 stars** | **🔴 FAIL** | no leader ✅ / **16.5 %** ❌ |
| `35-P4` | contrast tier ≤ 3 permissive non-trivial, none deployable | **SPLIT** | **4** ❌ / none deployable ✅ (`35.4`) |
| `35-P5` | **head of the plane is copyleft** (the line named as losable) | **✅ HIT** | `OpenBankProject/OBP-API` **AGPL-3.0**, 1,744 ★ |
| `35-P6` | NA is the **only** region that moved backward | **🔴 FAIL** | **NA and EMEA both did** (`35.9`) |
| `35-P7` | strongest mandate ≠ largest deployment | **✅ HIT** | EMEA's PSD3/PSR leads neither |
| `35-P8` | LATAM leads deployment | **SPLIT** | Brazil leads **people and traffic**, India leads **consents** (`35.9`) |
| `35-P9` | immeasurability: ≥ 8 of 10 primary hosts refused | **✅ HIT** | **12 of 12**, both channels (`35.12`) |
| `35-P10` | `curl -sI` still manufactures false positives | **✅ HIT** | identical 200 for real and invented (`35.8`) |
| `35-P11` | ≥ 1 % of this repo's handles dead or redirected | **SPLIT** | **2.7 % suspect, 0 % dead, 0.2 % confirmed redirect** over 947 handles (`35.14`) |
| `35-P12` | ≥ 1 on-plane repo passes every check and is empty | **🔴 FAIL** | 5 of 5 have real content; **the guard false-positived twice** (`35.11`) |
| `35-P13` | FINOS primary PDF still unreadable | **✅ HIT** | both hosts refused; 🥇 **and the index read corrected how `3038-G9` was closed** (`35.12`) |

🥇🥇🥇 **The headline is a double failure that was designed to be a single one.**
`35-P2` and `35-P3` were mutually exclusive, so one failure was guaranteed and
declared in advance. **Both failed** — which is the one outcome a
mutually-exclusive pair can produce that neither branch anticipated, and it
means the **dichotomy** was the error, not either side of it. `3035-R1` and
`3035-R2` exist because of it.

📌 **Five failures is this KB's worst envelope score and its best pass.** Pass 34
scored 4/4/3 and argued three failures was good; pass 37 of `legal` scored 8/8
and its own rule called that bad. **This one failed on the law under test
(`35-P2`+`35-P3`), on a regional prediction (`35-P6`), and on a hazard
prediction (`35-P12`) whose failure exposed a defect in the guard rather than
in the plane.** The two hits that cost nothing — `35-P9`, `35-P10` — are
instrument checks and should never be counted as insight.

🥇 **`35-P5`, the line named in advance as the one that must be able to fail,
HIT for the second consecutive pass**, and the pattern it was testing is now
established rather than anecdotal: **the head of a financial-infrastructure tier
is copyleft.** Pass 34 measured it on the institutional-API tier (AGPL ×2);
pass 35 measures it on the mandated-interface tier (AGPL-3.0 at 1,744 stars,
47.6 % of tier mass on 12 % of its repos). ⇒ 🎯 **For Globant this is a standing
architectural fact, not a trend: on this plane the biggest thing is the thing
you cannot ship in a closed product, and the permissive majority is a long tail
of regulator mocks and vendor SDKs.**

### 35.17 🎯 Nomination for the next industry — and it is aimed at `3035-R2`

`3035-R2` says MASS follows **who agrees the schema** — one consortium (few,
huge) versus each obligor separately (many, mid-sized). It now has **one
measurement on each side**, from two different industries, which is exactly the
weakness `3039-R1` had and the reason it fell.

🎯 **It needs a plane where BOTH kinds of interface sit on the SAME duty.** The
candidate: **a duty discharged through a single mandated national or network
hub** — one schema, one endpoint, agreed once, imposed on everybody.
`3035-R2` then makes a sharp, falsifiable split prediction: **the hub itself is
ONE large repo (consortium shape) while the obligors' connectors are MANY
mid-sized ones (per-obligor shape), in the same census, at the same time.** If
the connector tier comes back empty, or the hub comes back as 40 competing
implementations, `3035-R2` is dead.

🟢 **Two free instruments to carry forward, both proven this pass and both
costing nothing:** (1) **re-run your last census and ADD STARS** — it inverted
the licence conclusion here (`35.3`); (2) **scope-swap any `in:…,readme` census
to `in:name,description`** — it changed one total by **385×** (`35.5`), so some
published total in your own KB is wrong right now.

## 2026-12-15 (pass 36) — the reading duty, and what broke while measuring it

### Finding ID map for this pass

| ID | Finding |
|---|---|
| `36.1` | `curl -sI` returns a 200-shaped reply for invented handles — 4/4, third consecutive pass |
| `36.3` | The deconfounder: a reading duty has a FAT open tier ⇒ the desire-law is refuted as sealed |
| `36.4` | The licence splits by layer: **MIT code, sold data** — and the seam runs along desire/duty |
| `36.5` | UBO as natural experiment: the read was revoked, the register died, the standard lived |
| `36.6` | The MIT licence constant was recorded with a missing step; as written it scores 0/9 |
| `36.7` | A probe reading only `/LICENSE` reports a 404 body as "no licence" |
| `36.8` | The search channel returned a complete dossier for a repo that does not exist |
| `36.9` | The token hazard is **short-acronym-as-prefix**, not homograph — `ofac` dirty, `sanctions` clean |
| `36.10` | The repo sponge reproduces in a third industry |
| `36.11` | `eur-lex` still blocked by network policy — 25th pass without a primary normative host |
| `36.12` | LATAM on this plane is neither docs nor product: it is **student coursework** |

### The trend that matters commercially: the duty is read, the data is sold

Every regulator on this plane publishes its list for free. **OFAC ships
`SDN.XML`; the EU and UN ship consolidated lists; OFSI ships the UK list.** The
raw bytes are free. What is *not* free is the **consolidated, deduplicated,
entity-resolved** version — and that is precisely the layer OpenSanctions sells
to businesses while giving the code away under MIT (`36.4`).

⇒ **The value on a reading duty is not in reading. It is in RECONCILIATION.**
`nomenklatura` (278 ★, MIT) is the entity-resolution layer and it is fully open;
the *output* of running it over every source at scale is the product. For a
Globant engagement that inverts the usual build/buy question: **the hard part is
licensed, the easy part is free, and the open-source answer is to run
`nomenklatura` over primary lists yourself** — which is legal, unlicensed, and
roughly the work this plane actually consists of.

### Regulatory movement read this pass (all secondary — see `36.11`)

- **US:** On **2026-04-17** the Fed, OCC and FDIC replaced SR 11-7 /
  OCC 2011-12 with **SR 26-2 / OCC Bulletin 2026-13 / FDIC FIL-15-2026** on
  model risk. Reported scope note: **generative and agentic AI sit OUTSIDE that
  guidance**, with an RFI on AI-and-model-risk planned. **OCC Bulletin 2026-54**
  is described as an AI examiner framework that explicitly contemplates AI in
  **sanctions screening** — and creates no new rules and no compliance date.
  🔴 A December 2026 tracker gives the same bulletin number a different title;
  **the official name is unverified.** FinCEN's **April 2026** proposed
  AML/CFT programme rule **encourages** ML and generative AI without mandating
  any technology.
- **EU:** the **AI Omnibus** is now reported as having **entered into force on
  2026-07-27**, moving the Annex III high-risk obligations (which include
  **credit scoring** and life/health insurance pricing) to **2027-12-02**.
  ⚠️ **This is the THIRD consecutive pass of this KB to carry this item and the
  first on which sources assert entry into force rather than pendency** — the
  evidence has strengthened, but `eur-lex` is still blocked, so it remains
  **secondary and is not promoted to firm.** AI Act transparency duties still
  reported from **Aug 2026**. **DORA** has applied since **2025-01-17** and
  governs AI vendors as ICT third parties, not AI as such. **AMLD6 operational
  UBO access: 2026-07-10.**
- **APAC:** **MAS Guidelines on AI Risk Management, issued 2026-10-07**, first
  sections effective 2027, building on the 2018 FEAT principles; MAS reported to
  be consulting on **agentic AI in 2027**. **HKMA** has no AI statute but runs a
  genAI sandbox and 2026–2030 capacity-building guidance. **Japan's AI
  Promotion Act** is a fundamental law **with no penalties**.
- **LATAM:** no finance-specific AI statute in **Brazil** (oversight via LGPD
  Art. 20), **Mexico** (activity- and entity-based regulation instead) or
  **Colombia** (regulator audits AI use with no dedicated law). **Colombia made
  open finance mandatory via Decree 0368, April 2026**, standards still being
  set. Finnovista's 2026 radar reportedly puts **77 % of Mexican fintechs**
  already using AI operationally.

🔴 **MONOCULTURE OF EVIDENCE, second consecutive fleet-pass.** `legal` p41 found
that all four regions' quantitative adoption claims came from **vendor-sponsored
surveys**. This pass is worse in kind: **every regulatory date above came from
law-firm bulletins, vendor blogs or compliance-marketing pages**, two of which
contradict each other on a bulletin title and one of which invents a CJEU ruling
date that no primary source supports. **With `eur-lex`, `wipo.int` and the
regulator sites unreachable, this KB cannot currently distinguish a real
effective date from a confidently-written wrong one.** That is a product
dependency, not a footnote.

## Pass 37 — current trends, measured and dated (2026-12-15)

### The deadline that moved, and why it is a product dependency

**ISO 20022 CBPR+ is past coexistence but its structured-address obligation has
slipped.** Swift's coexistence period for payment instructions ended
**2025-11-22**, and Swift reported in August 2026 that **>98 % of payment
instructions on its network were already ISO 20022**. The rule that would have
retired unstructured party/agent addresses from **2026-11-14 was deferred** —
one source reports no replacement date published, another reports a
**November 2027** target for the obligation to receive `camt` messages, and
JPMorgan reports cross-border changes (MT Cat 1, CBPR+, SCORE+, SwiftGo) pushed
to **Standards Release 2027 or later**.

🔴 **Sources conflict directly on MT 101.** A Swift newsletter states MT 101
(multiple) is end-of-life and will be NAK'd; JPMorgan states FIs may continue
using MT 101 over Swift beyond November 2026 until at least November 2027.
**Both cannot be right, and `swift.com` PDFs are marked "Confidentiality:
Restricted".** ⇒ Carried as **`3037-G1`, OPEN**: the migration date that
actually governs a client's build is **not establishable from secondary
sources**, and this is the 25th consecutive pass in which a primary normative
host could not be read (`eur-lex`, `wipo.int`, regulator sites). **State it in
the SOW as a client-supplied input, not as a fact the studio verified.**

### Supervision converged on one question this year, in three regions at once

The striking regional result of this pass is **not divergence, it is
convergence on a single examiner question — "can you turn the agent off?"**

- **North America.** The revised model-risk guidance of **2026-04-17**
  (Fed **SR 26-2**, OCC **Bulletin 2026-13**, replacing SR 11-7) **excluded
  generative and agentic AI from its scope** while keeping traditional models
  in. The OCC then issued **Bulletin 2026-54 (2026-11-04)**, an examiner
  framework for AI including generative and agentic, which **the OCC itself
  says creates no new enforceable standards.** Reporting describes agencies
  asking banks **how they limit, audit and shut down AI agents.**
- **EMEA.** The ECB is reported to have found **>85 % of significant banks
  under European banking supervision using AI by June 2026**, and treats AI as
  an **operational-resilience and cyber** matter — i.e. under DORA, reviewed in
  SREP. The 2026 Digital Omnibus is reported to **delay the high-risk
  timetable** while **preserving the financial-supervision exception** of
  **Art. 74(6)**, under which the national financial supervisor is normally the
  market-surveillance authority for high-risk AI in finance.
- **APAC.** **MAS issued AI risk management guidelines for the financial sector
  on 2026-10-07** — the most concrete instrument in any region. Japan runs a
  lighter, industry-led model (**AI Promotion Act, June 2025**). India has no
  standalone AI law but the **RBI FREE-AI framework** carries explainability and
  human-oversight expectations.

📌 **The commercial reading: in no region is the binding constraint a model
licence or a model card. It is an OPERATIONAL question — kill-switch, audit
trail, human override.** That is architecture work, it is billable, and it is
the same deliverable in all three regions. **Build the kill-switch and the
decision log once; localise only the evidence pack.**

🔴 **Evidence-quality warning, repeated from `legal` p41 and now reproduced
here: almost every adoption NUMBER in this section comes from a vendor or
law-firm blog**, and several could not be traced to a primary source — the
Cambridge "52 % actively adopting agentic AI", Galileo's "77 % of Mexican
fintechs", the "1 % of APAC organisations with fully operationalised
responsible AI". **The REGULATORY instruments are citable; the ADOPTION
STATISTICS are monoculture.** Quote the instrument, never the percentage.

### What the plane says about where the money is

`37.2` measured a **47 : 1** gap between the format half of this plane and the
filing half. The trend that gap encodes: **open source accrues where many
independent parties must agree on the same bytes, and does not accrue where one
firm reports to one regulator.** Every closed two-party obligation in finance is
therefore a **build**, and every many-party format is an **assembly**. The
studio's margin lives in the first and its delivery speed in the second.

## 14. Pass 38 — the `auth.*` hole, and what it says about regulatory AI (2026-12-15)

> Measured 2026-12-15. Repo figures measured directly via
> `search/repositories`; existence via `git ls-remote --exit-code`;
> licences fetched and hashed, never read from API metadata.

**14.1 — The headline, and it is a structural one.** ISO 20022's regulatory
messages (`auth.*`) have **zero purpose-built open repositories**. Not few —
zero. Meanwhile the *payment* messages of the same standard carry **913 ★**
across 21 verified repos, and the **1987 card format next door (ISO 8583)
carries 2,766 ★**. A forty-year-old binary protocol that no regulator ever
mandated be open has, in round numbers, **infinitely more** open substrate than
the modern many-party regulatory format designed in the open. See `38.1`/`38.2`.

**14.2 — What that kills.** The hypothesis this KB has been carrying since pass
37 — *the open tier tracks the number of independent parties that must agree on
the same bytes* — **does not survive.** `auth.*` has the same many-party
structure as `pacs.*`, inside the same schema, published by the same body, and
it has nothing. **What tracks the open tier is where the money is**, which is
the blunter rival hypothesis and the one now standing.

**14.3 — The practical form of the hole: non-separability.** The `auth.*` code
that does exist is a *subdirectory* of libraries built for payments
(`prowide-iso20022`, Apache-2.0, 239 ★; `fgrid/iso20022`, MIT, 29 ★;
`iso20022tpl`, Apache-2.0, 6 ★; `iso20022-playset`, **GPL-3.0**, 3 ★). **You
cannot adopt regulatory-message tooling without adopting a payment library, so
the payment library's licence decides your regulatory capability's licence.**
That is a sentence worth saying out loud in a scoping call.

**14.4 — Where the market actually is.** SWIFT's November 2026 ISO 20022
deadline is reported to reject cross-border messages carrying unstructured
address data, with **~65 % of messages still non-compliant** as of the
reporting — a single trade-blog figure this pass could **not** confirm against
SWIFT primary guidance, so it is carried as **unverified**. J.P. Morgan reports
its own early adoption improved straight-through processing and cut
false-positive screening hits. The IMF published *How Agentic AI Will Reshape
Payments* in April 2026. **The demand signal is on enrichment, repair and
reconciliation of payment messages — precisely the half of the standard that
already has 913 ★ of substrate.** Nobody is building for the reporting half,
including the people obliged to file it.

**14.5 — Regulatory posture, corrected and dated.** US: the Fed/OCC/FDIC
revised model-risk guidance landed **2026-04-17** (SR 26-2, OCC Bulletin
2026-13, FDIC FIL-15-2026), and **generative and agentic AI are explicitly out
of its scope**, with a September 2026 proposal to replace it again and sources
disagreeing on whether April was a replacement or an SR 11-7 amendment. EU: the
AI Act's general application date is **2026-08-02**, with high-risk
creditworthiness duties from **December 2027**; DORA has no AI chapter but
reaches AI vendors as ICT third parties. Singapore: MAS issued **Guidelines on
AI Risk Management on 2026-10-07**, first sections effective **2027-10-07**, and
**agentic AI is inside the binding perimeter** — the only regulator of the four
regions where that is true. **This is the clearest regulatory-maturity ordering
this KB has measured: APAC (binding) > EMEA (horizontal, phased) > NA (guidance,
AI carved out) > LATAM (no finance-specific AI statute).**

**14.6 — An instrument result that generalises past finance.** The MIT licence
fingerprint — strip the title line in **both** spellings, strip the copyright
line, then collapse whitespace — reproduced **9 / 9 at exactly `1,020 B` /
`fe2a9817987f`** on a fresh plane with the recipe **fixed in advance** for the
first time (`38.3`). Pass 37 reached 9/9 only by patching its own regex
mid-pass. **A licence can now be identified by bytes without trusting any API's
`license.spdx_id` field** — which matters because this pass found two FINOS
repositories totalling **452 ★ reporting `NOASSERTION`** (`38.9`).

## Pass 39 (2026-12-15) — the securities post-trade settlement plane

**One sentence: the money hypothesis died on the plane with the most money in
finance, and what replaced it is about permission, not value.**

### The trend that matters commercially

**Post-trade is the last large finance domain with no agent layer.** Measured
this pass: **366,558 ★ of front-office agent substrate** (TradingAgents, OpenBB,
ai-hedge-fund, qlib, FinGPT, FinRL, FinRobot, agents-for-openbb — all certified,
all permissive except OpenBB's `NOASSERTION`) and **0 ★ of post-trade agent
substrate.** Not one agent names settlement, custody, CSD reconciliation, fails
prediction or corporate actions.

That asymmetry is not an accident of attention. Front-office agents can be built
and demonstrated by anyone with a market-data key; a post-trade agent cannot be
demonstrated at all without access to a settlement system. **The agent estate
has grown exactly where the door is open.** It is the same mechanism the plane
itself demonstrates, one layer up.

### The three dated trends underneath it

1. **T+1 is now a global staggered migration, not a US event.** US live since
   May 2024; **Pakistan live 2026-02-09**; **EU dated 2027-10-11** with CSDR
   discipline phasing from **2026-12-07**; **UK during 2026**; **HKEX
   consulting since 2026-04-17**; Australia, Singapore, Japan considering. The
   EU case spans **30+ CSDs**, which makes it thirty migrations wearing one date.
2. **Tokenised settlement moved from pilot to plumbing in central bank money.**
   **Pontes** pilots from end-Q3 2026 against TARGET Services; **Appia**
   blueprint 2028; DLT securities from CSDs pledgeable as collateral since
   **2026-03-30**, DLT Pilot Regime platforms **June 2027**. Tokenised
   traditional assets on public chains: **€4.7 bn → €23.3 bn** across a year.
   🔴 **But IOSCO (FR/06/2026) and the ECB both expect the account-based CSD
   model to persist** — this is an additive rail, and anyone selling it as a
   replacement is selling a 2028+ story.
3. **Supervisors are converging on AI *inventories*, not AI *rules*.** The most
   agent-specific instrument found in any region is **HKMA's 2026-11-02
   discussion paper on a registry of material AI agents**. MAS's **2026-10-07**
   guidelines cover all AI and hold firms liable for third-party AI. The US went
   the other way: the **April 2026** model-risk revision (SR 26-2 / OCC Bulletin
   2026-13) **excludes** generative and agentic AI. **The deliverable that
   satisfies all of them is the same artefact: a defensible inventory with
   evidence, which is a build.**

### The licence trend a studio must plan around

**Regulated-security-token tooling is arriving copyleft.** Both canonical
references are European and neither is permissive: **T-REX (ERC-3643) GPL-3.0**,
**CMTA/CMTAT MPL-2.0**, with **58.3 % of the 705 ★** on that side copyleft and
the permissive remainder consisting of handbooks and chain ports. Combined with
**`finos/common-domain-model` sitting at `NOASSERTION` for a third pass**, the
pattern across this KB is now hard to miss: **the closer a repo gets to being
the authoritative model of a regulated activity, the less likely it is to carry
a permissive grant.** That is a planning constraint, not a complaint — it means
the licence review belongs in week one of an engagement, not at contract review.

### Method note carried into the trend record

The pass's two failures were worth more than its two hits, and both were
failures of **definition**, not of measurement: a sealed definition that
enumerated `sese`/`semt`/T+1 and **forgot ISO 15022**, the predecessor standard
that still carries securities settlement traffic; and a sealed census mechanism
that named a Turkish homograph where the actual contaminant was **substring
matching on `sem`**. 📌 **Both are the same lesson: in this domain the
instrument's vocabulary is a bigger error source than the instrument's
arithmetic.**

## Pass 40 (2026-12-15) — the retail claims plane: the definition decides the verdict, twice running

**Sealed envelope** `compose/predictions_pass40.md`, `f420e1225498`, 10,378 B,
written `2026-12-15T20:35:47Z` **before the first search**, re-verified with
`cmp` against a copy held outside the repository before this section was written.

### The magnitude, and the number that contradicts it

**Purpose-built on-plane substrate = 973 ★ across 21 verified repos**, against
this KB's own payments baseline of **913 ★ across 21 repos** (pass 38). That is
**106.6 %** — retail claims has *marginally more* purpose-built open substrate
than retail payments, measured the same way, and by coincidence across the
**same number of repositories**.

🔴 **Published alternative frontier, as the standing rule requires, and it
inverts the verdict.** Of those 973 ★:

| Class | ★ | Share |
|---|---|---|
| ML notebooks / portfolio projects / awesome-lists | 420 | **43.2 %** |
| Agentic apps | 294 | 30.2 % |
| Reference architectures and hackathon kits | 132 | 13.6 % |
| **Deployable platform substrate (all)** | **127** | **13.1 %** |
| **…of which MAINTAINED** (`LatticePolicy` + openIDL) | **19** | **2.1 %** |

⇒ **Under the sealed definition the plane is fat (106.6 %). Under "maintained,
deployable platform only" it is 2.1 % — a clean desert.** 🥇 **The verdict is
decided by what counts as substrate, not by arithmetic. This is the SECOND
CONSECUTIVE PASS where the definition fixed before the data determined the
answer** (pass 39: purpose-built vs coverage, 5.6 % vs 67.8 %). 📌 **That is now
a property of this KB's method, not an accident of two planes, and it should be
stated in every engagement: "how much open substrate exists" is not answerable
without saying what a Kaggle notebook counts for.**

🔴 **Mass floor, declared:** head **285 ★**; the maintained platform tier is
**19 ★**; `fnol`'s entire population tops out at **2 ★**. **Distrust every
proportion on this page, including the ones computed above.**

### Hypothesis state after this pass

**H-E (the open tier tracks permissionless access) SURVIVES on the sealed
definition and I predicted it would die.** Retail claims is permissionless at
the app layer and the app layer is where all the mass is — 43.2 % notebooks plus
30.2 % agentic apps is **73.4 % of the plane sitting exactly where anyone may
build without asking anyone.** Meanwhile the **gated** interchange layer (ACORD,
membership + paid programmes; openIDL, 1 ★) is **0.6 % of the plane**. **Inside
one industry, with the economic activity held constant, the permissionless layer
outweighs the gated layer by more than 100 : 1.** That is the prediction H-E
makes and it is the first time this KB has tested it with the industry fixed and
only the access regime varying.

🔴 **But H-E survives in a weakened form and the weakening is the finding.**
What the permissionless layer actually produced is **notebooks**, not reusable
substrate. **Permissionless access predicts the COUNT and the STAR MASS of open
artefacts; it does not predict that any of them can be deployed.** 📌 **The
refinement, stated so it can be attacked: access governs how much gets WRITTEN;
something else governs how much gets MAINTAINED. Pass 41 should attack the
second term, because this pass cannot distinguish "nobody needs it" from "nobody
can get the data to make it real".**

🥇 **H-F (the open tier tracks data obtainability) IS DEAD ON ITS FIRST OUTING,
and I am publishing that instead of patching it.** Sealed frontier: ≥ 6 of the
top 10 purpose-built repos **PUBLIC-DATASET-BORN**. **Measured 3 of 10** —
`agentic-claims-adjudication-aws` (Kaggle), `kaggle-allstate-claims-severity`
(Kaggle/Allstate), `Auto-Insurance-Fraud-Detection` (Kaggle). Even counting the
one ambiguous case *and* the one unmeasurable case as positives the ceiling is
**5 of 10**, which never reaches the frontier. **H-F was fitted to pass 39's
wreckage, it was declared as fitted in the sealed text, it was given one chance
to earn standing, and it failed. It is not carried forward.**

🔴 **False-negative check that changes a cell:** `krishnaik06/InsuranceFraudDetection`
(40 ★) has a **25-byte README**, so its "no public dataset" reading is a
**NON-MEASUREMENT, not a negative**, and is recorded as unmeasurable rather than
counted. **A grep over a document that does not exist returns the same zero as a
grep over a document that says no.**

### Census mechanisms — counted BEFORE naming, per pass 39 defect 2

| Term | Results | Head | Mechanism |
|---|---|---|---|
| `claim in:name` | **49,432** | `vogler/free-games-claimer` 4,589 ★ | **Free-game promotion claiming** (3 of the top 4 are Epic Games freebie claimers) |
| `claims in:name` | **17,913** | `supabase-community/supabase-custom-claims` 677 ★ | **JWT/OIDC auth claims** |
| `airdrop in:name` | 13,563 | — | large, but **not** the contaminant of `claim` |
| `fnol in:name` | **376** | `Fnold/fnoldrenaline` 2 ★ (a comic) | **`fnol` ⊂ the handle `Fnold`** |
| `subrogation in:name` | **35** | — | small and clean |
| `loss-adjuster in:name` | **5** | — | effectively empty |
| `zorbnax` / `qwyxjlum` (invented) | **0 / 0** | — | index responding correctly |

🥇 **`claim` carries at least FOUR live senses and insurance is in none of the
top five of either spelling:** free-game claiming, the acronym `CLAIMED`
(`claimed-framework/claimed`, 2,302 ★ Apache-2.0), JWT auth claims, and
Minecraft chunk claims (`thexaero/open-parties-and-claims`, 130 ★). **Insurance
first appears at rank 2 of the PLURAL only** (`agentic-claims-adjudication-aws`,
285 ★) **and nowhere in the singular's top 5.**

📌 **New contaminant kind, named on counted evidence: the ADJACENT-INDUSTRY
VERB** — the contaminant shares the word's **ordinary sense**, not its spelling
or its language. `claim` is not a homograph, not an acronym collision and not a
handle substring: everyone claiming a free game is using the word correctly.
**This is the sixth kind and the first that cannot be defended against by
spelling discipline.**

🔴 **And the instance I sealed was WRONG.** I predicted the contaminant would be
**crypto token claiming**; it is **gaming freebie claiming** — and `airdrop`'s
13,563 repos, though real, do not head the census. **Third consecutive pass in
which the KIND was named right and the INSTANCE named wrong.** 📌 **That is no
longer a slip, it is a measured tendency of this author: the generative story
("crypto claims tokens") is reached for before the count. The counts were
available for the price of four API calls and I sealed the story anyway.**

## Pass 41 (2026-12-18) — the mortgage plane: H-E survives a third time, H-G is born and survives only by counting repos instead of owners

**Sealed envelope** `compose/predictions_pass41.md`, `c7448a58fe51`, 13,329 B,
written `2026-12-18T00:36:47Z` **before the first search**, `cmp`-verified
against a copy held outside the repository before this section was written.

### The magnitude, and for the THIRD consecutive pass the definition decides the verdict

**Purpose-built on-plane substrate = 1,980 ★ across 32 verified repos**, against
this KB's payments baseline of **913 ★ / 21 repos** (pass 38) and claims baseline
of **973 ★ / 21 repos** (pass 40) — that is **216.9 %** and **203.5 %**. Mortgage
has **twice** the purpose-built open star mass of either prior plane.

🔴 **Published alternative frontier, as the standing rule requires, and it
inverts the verdict again:**

| Class | ★ | Share |
|---|---|---|
| Calculators / amortisation toys / framework demos | **1,033** | **52.2 %** |
| Valuation & AVM (mostly copyleft or dead) | 250 | 12.6 % |
| Notebooks, portfolio projects, docs | 94 | 4.7 % |
| Vendor teaching artefacts (workshop, quickstart) | 60 | 3.0 % |
| **Maintained + deployable + PERMISSIVE** | **199** | **21.8 %** |

⇒ **Under the sealed definition the plane is 216.9 % of baseline. Under
"maintained, deployable, permissively licensed" it is 21.8 %.** 📌 **Third
consecutive pass in which the verdict is set by what counts as substrate rather
than by arithmetic** (pass 39: purpose-built vs coverage, 5.6 % vs 67.8 %; pass
40: 106.6 % vs 2.1 %). **Pass 40 called this "a property of this KB's method, not
an accident of two planes." On a third plane it reproduces, so it is now a
standing property and belongs in every engagement conversation: "how much open
substrate exists for mortgage?" has no answer until someone says what a mortgage
calculator counts for.**

🔴 **Mass floor, declared:** head **427 ★** is a **Taro framework showcase** that
happens to compute mortgage payments; the second, **318 ★**, is a React
overpayment calculator. **The largest genuinely operable asset on the plane is
107 ★.** `"mortgage servicing"`'s entire population tops out at **8 ★**.
**Distrust every proportion on this page, including the ones above.**

### Hypothesis state after this pass

**H-E (the open tier tracks permissionless access) SURVIVES A THIRD TIME, and I
predicted its death a second time.** Sealed `41-P2` predicted **< 228 ★**;
measured **1,980 ★**, past even the ≥ 457 ★ survival frontier by a factor of four.
Mortgage is permissionless at the app layer, carries enormous consumer volume,
and duly produced an enormous pile of open artefacts. 🔴 **But the weakened form
from pass 40 is confirmed, not relieved: 52.2 % of the mass is CALCULATORS.**
**Permissionless access predicts how much gets WRITTEN with real force and
predicts nothing whatever about whether any of it can be run.** 📌 **Two planes
now agree: access governs volume, and the volume it governs is made of
artefacts nobody deploys.**

**🥇 H-G (institutional operator dependency) IS BORN AND SURVIVES ITS FIRST
OUTING — but only on the cut I sealed, and the alternative cut is
INDETERMINATE.** H-G says maintenance tracks **whether some institution OPERATES
the code and therefore depends on it**, not how many developers may touch it.
Sealed `41-P3`: **≥ 2/3 of the maintained, deployable, permissive on-plane repos
are INSTITUTIONALLY OWNED.**

| Cut | Institutional | Total | Share | Verdict |
|---|---|---|---|---|
| **By repo** *(the sealed cut)* | 4 | 5 | **80.0 %** | ✅ **HIT** |
| By distinct owner | 2 (CFPB, ASF) | 3 | **66.7 %** | 🔴 **INDETERMINATE** — one tenth of a point under the sealed 67 % frontier |
| By star mass | 189 ★ | 199 ★ | **95.0 %** | ✅ |

🔴 **The concentration IS the finding, and it is the same fact twice.** **Three of
the four institutional repos are the SAME institution** — CFPB — and the
owner-level cut lands on the wrong side of my own frontier because of it. **H-G
is therefore recorded as SURVIVING WITH ONE OBSERVATION OF INSTITUTIONAL
DIVERSITY, which is not much of a survival**, and it is carried into pass 42 as a
hypothesis **on probation**, not as a result. 📌 **The honest reading: this plane
cannot distinguish "institutions maintain open code" from "the CFPB maintains
open code." A hypothesis that rests on one agency's publishing habits is a
hypothesis about that agency.**

🥇 **What H-G did NOT predict, and what the owner-type cut forced into view:
institutions maintain TWO different things for TWO different reasons.** The CFPB
maintains `hmda-platform` because **statute obliges it to collect HMDA data** —
it is the operator, and the code is the duty. Confluent and Red Hat maintain a
**workshop** and a **quickstart** — maintained, permissive, institutional, and
**marketing**. **Both pass every filter in the sealed definition; only the first
is substrate.** 📌 **Refinement for pass 42 to attack: the maintenance term is not
"institutional owner" but "the owner's own obligation to run it." A vendor's
demo is maintained for exactly as long as the product it advertises.**

### Census mechanisms — counted BEFORE naming, and the INSTANCE was left blank as pass 40 specified

| Term | Results | Head | Mechanism |
|---|---|---|---|
| `mortgage in:name` | **18,706** | `wuba/Taro-Mortgage-Calculator` 427 ★ | **CLEAN of homographs** — every top hit is genuinely mortgage — but dominated by **calculators**, not substrate |
| `escrow in:name` | **10,243** | `paul-schaaf/solana-escrow` 308 ★ | 🥇 **Blockchain smart-contract escrow — 4 of the top 5.** Second live sense at rank 2: **FileVault key escrow** (`macadmins/escrow-buddy`, 307 ★) |
| `hmda in:name` | **545** | `cfpb/hmda-platform` 107 ★ | **18 of the top 20 are genuinely HMDA; 13 of ranks 6–20 are `cfpb/*`** |
| `los in:name` | **127,460** | `mifi/lossless-cut` 47,221 ★ | 🔴 **`los` ⊂ `lossless`, `lost`, `loss`** |
| `servicer in:name` | 2,435 | `carverauto/serviceradar` 941 ★ | 🔴 **`servicer` ⊂ `serviceRadar`** |
| `urla` *(the GSE form redesign)* | 2,225 | `soegaard/urlang` 310 ★ | 🔴 **`urla` ⊂ `URLang`, `URLAutoRedirector`, and German `Urlaubsverwaltung`** |
| `trid in:name` *(TILA-RESPA disclosure)* | 7,362 | `tridactyl/tridactyl` 6,437 ★ | 🔴 **`trid` ⊂ `Tridactyl`, `Trident`** |
| `foreclosure in:name` | 346 | `FannieMae_LoanForeclosure` 14 ★ | Small and clean — **and empty**: head is a 2017 notebook |
| `appraisal in:name` | 17 *(> 15 ★)* | `thoughtbot/appraisal` 1,323 ★ | 🔴 **A Ruby dependency-testing library** |
| `zqxwvnpl` / `mortgfoo-qqz` (invented) | **0 / 0** | — | Index responding correctly |

🥇 **SEVENTH CONTAMINANT KIND, and it produced FOUR instances in a single pass:
THE ACRONYM INSIDE AN ORDINARY WORD.** `los ⊂ lossless`, `servicer ⊂
serviceRadar`, `urla ⊂ Urlaubsverwaltung`, `hmda ⊂ HMDailyLearningRecord`.
**Distinct from pass 40's `fnol ⊂ Fnold` (acronym ⊂ handle): no handle is
involved, and the carrier words are ordinary vocabulary — in `los`'s case the
carriers are `closing`, `disclosure` and `loss`, which are mortgage terms
themselves.** 🔴 **And it bit MY OWN instrument first: the pre-search census of
this KB returned `LOS` = 665 hits unbounded and 4 with `-w`, the 661 phantoms
being `closed` (188), `disclosure` (103), `loss` (71), `close` (54), `closes`
(48) and `closing` (27).** 📌 **The kind therefore reproduces in BOTH channels —
my `grep` and GitHub's index — which no previous contaminant kind in this KB has
done. 🟢 Standing fix: every acronym census is run `-w`, and the unbounded count
is published beside it as the contamination measure.**

🥇 **The sealed-instance fix WORKED, and I am declaring the cheap win cheap.**
Pass 40's defect 4 required sealing the contaminant **KIND and the comparison
set** while **leaving the INSTANCE blank**. For `escrow` I sealed
*"contaminated, kind = adjacent-industry verb, instance to be filled by the
count"* — and the count filled it with **blockchain escrow**, which is indeed the
ordinary sense of the word in a different industry. 🔴 **Honest note: had I
sealed the instance I would have guessed "crypto" and been RIGHT, so this pass
does not demonstrate the fix saving me from anything. It demonstrates only that
the fix costs nothing. The discipline stands on pass 40's evidence, not on
mine.**

### 🔴 A channel defect that retires a class of this fleet's regional claims

The fleet carries a standing suspicion that **"APAC is empty" has sometimes meant
"APAC in CJK"**. Tested directly: `住宅ローン`, `房贷`, `按揭`, `주택담보대출`
and `房屋貸款` each returned **0** under `in:name`. **Then the positive control
was run, as the standing rule requires** — `教程 in:name` → **0**,
`微信 in:name` → **0**, `面试` → **0**, `金融` → **0**. 📌 **`in:name` does not
index CJK AT ALL. Those five zeros were NON-MEASUREMENTS, and any prior "APAC is
empty" conclusion drawn through `in:name` is void — not wrong, but unmeasured.**

🟢 **Dropping the qualifier recovers the channel** (`教程` → **41,564**, `微信` →
**90,876**), and APAC can then be measured on this plane for the first time:
**`住宅ローン` 71 results, head 7 ★** (a GPL-3.0 scraper for mortgage-forecast
PDFs); **`주택담보대출` 11 results, head 4 ★** — `digitalwooribank/API_Loan_House_Mortgage`,
a **bank-published** API, dead since 2021-04-21; **`房贷` 347 results but the head
ranks are contaminated** by large unrelated repos whose READMEs mention it, the
best on-plane hit being a 2022 **essay**, not software. ⇒ **APAC on this plane is
genuinely thin — roughly 15 ★ of on-plane material — but it is now THIN BY
MEASUREMENT instead of thin by blindness.**

## Pass 42 (2026-12-19) — the statutory filing plane: the duty-bearer writes nothing, the reader writes everything, and what makes a corpus generative is a KEYED API, not a licence

**Sealed envelope `7753aa4539a4`, 15,553 B, written `2026-12-19T02:37:23Z`
before the first search.** Figures measured first-hand via
`search/repositories`, `search/code`, `git ls-remote` and licence **bytes**;
method and its three measured blind spots are in `agents/top.md`.

### 35. The economic surplus of a compulsory corpus sits with whoever reads it

A statutory filing corpus is **compulsory to produce and free to consume**. On
that structure, the open-source mass distributes almost exactly inversely to
legal obligation:

| Role | Repos | ★ | Mass share | Repo share |
|---|---|---|---|---|
| CONSUMER (no duty, reads the corpus) | 26 | **4,797** | **77.2 %** | 52.0 % |
| ADVERTISER (vendor tooling sold around it) | 7 | 1,000 | 16.1 % | 14.0 % |
| OPERATOR (compels / receives the filing) | 14 | 397 | 6.4 % | **28.0 %** |
| FILER (**legally obliged to file**) | 3 | **18** | **0.3 %** | 6.0 % |

**The party under the obligation holds three tenths of one per cent.** The
party with no obligation holds three quarters. 🥇 **And the operator's two
numbers disagree by a factor of four and a half: 28 % of the repositories,
6.4 % of the stars. Regulators write a great deal of code that nobody stars.**
📌 ⇒ **Stars measure READERSHIP. Repo count measures OBLIGATION. Choosing one as
the instrument decides the verdict — the third consecutive pass in which the
definition, not the arithmetic, settles the result.**

### 36. 🥇🥇 The discriminator is a KEYED, QUERYABLE API — and the same country does both

This pass imported `3043-R2` from the `legal` line (*"a rich tier follows the
obligant publishing a consultable SERVICE, not a TEXT"*) and measured it on
five regimes that impose the **same** duty — publish structured company
financial statements — and differ only in **how the obligant republishes the
corpus**:

| Obligant | How the corpus is published | Verified purpose-built tier |
|---|---|---|
| **US SEC** | free JSON APIs (`submissions`, `frames`) + bulk | **~4,300 ★** |
| **Korea FSS** | **keyed API — OpenDART, 83 endpoints** | **1,259 ★ / 8 repos** |
| **EU / ESMA** | taxonomy + Reporting Manual (text) + `filings.xbrl.org` | ~370 ★ |
| **Canada CSA** | SEDAR+ portal | **39 ★ / 2 repos, 6 ★ maintained** |
| **Brazil CVM** | **bulk ZIP/CSV only, no query API** | **3 ★ / 6 repos** |
| **Mexico CNBV** | portal + XLS | **0 ★ / 1 repo** |
| **India MCA** | MCA21 portal, no open API | **5 ★ / 2 repos** |

**Korea's tier is 420× Brazil's on an identical obligation.** The mechanism is
not licence, not language, not GDP and not regulatory stringency — it is
**whether the obligant exposes a query interface or a filing cabinet.** Brazil
publishes the data; it publishes it as yearly ZIPs, and what grew around it is
**six one-person ETL pipelines, four of them with no licence file and none
above 2 ★**.

🥇 **And this REFINES `3043-R2` rather than confirming it, because the polarity
inverts by regime inside one country.** `legal` pass 43 found Brazil the
*winner* of its plane precisely because Siscomex is a consultable service.
Here Brazil is the *loser*. ⇒ **"Publishes a service" is a property of the
(country, REGIME) pair, not of the country. The same state runs a queryable
customs service and a ZIP dump for securities filings.** The fleet's two
industries agree on the mechanism and disagree on the unit, and the unit is the
correction.

### 37. The regulator's code exists — and a census of its org will miss it

`Arelle/EdgarRenderer` (**163 ★, Apache-2.0**) states in its own licence file
that it was *"created by staff of the U.S. Securities and Exchange Commission"*
under 17 U.S.C. 105. **The renderer behind every interactive-data filing on
EDGAR is open source and lives in a third party's organisation.** A census keyed
on `org:sec-gov` finds seven small repos and would conclude the SEC publishes
nothing of consequence. 📌 **Ownership of the ORG is not ownership of the CODE.
On this plane that single assumption is worth a factor of four in the operator
tier.**

Meanwhile **ESMA** (`esef_toolkit`, EUPL-1.2) and **Companies House**
(630 repos, overwhelmingly MIT, including `account-validator-api` pushed
2026-12-15) publish under their own names, and **Korea's FSS, the KRX and
India's MCA own no GitHub organisation at all.**

### 38. Industry context for 2026, as reported

- **Adoption is broad and shallow.** The Cambridge CCAF *2026 Global AI in
  Financial Services Report* (628 institutions, vendors and regulators across
  151 jurisdictions, April 2026) puts **81 % of firms adopting AI at some
  level** and **40 % at advanced adoption**, against roughly half that among
  regulators. **Four of the top five use cases are back-office**, and **55 % of
  industry and 63 % of regulators say the value of AI deployment is hard to
  measure.**
- **Fintechs lead incumbents on agentic AI 57 % to 45 %** — the same figure this
  KB carried at §1, now reconfirmed from the CCAF report directly.
- **Regulators are the laggard cohort, and they are the OPERATORS of this
  plane.** That is consistent with what was measured here: operator repos are
  numerous, small, and starless.
- **The EU AI Act high-risk timing dispute this KB has published as unresolved
  since pass 41 now has a reported resolution**: the **Digital Omnibus on AI,
  reported as Regulation (EU) 2026/1744, defers Annex III high-risk obligations
  to 2027-12-02.** ⚠️ **Taken from secondary legal reporting (White & Case);
  `eur-lex` is refused by this environment's network policy for the 25th
  consecutive pass. Published as reported, not as confirmed** — but note it
  matches the later of the two dates this KB had in dispute.
- **Deregulation momentum in the US**: Baker McKenzie expects it to gain pace in
  2026, and Executive Order 14405 (*Integrating Financial Technology Innovation
  into Regulatory Frameworks*) is reported to direct agencies to promote AI
  adoption rather than principally constrain it. **As reported.**

### 39. A clean regulatory acronym on GitHub is a SMALL one

Seven index-collision probes this pass (`#395`–`#401`, detail in
`agents/trending.md`) give a clean inverse: **the only two terms with 3 of 3
on-plane heads are the two smallest counts** — `iXBRL` (**61** results, head
`Arelle/ixbrl-viewer`) and `ESEF` (**180**, head `trr266/esef-website`). Every
term above 500 returned **0 of 3**: `DFP` 3,743 (a dplyr clone, an iOS audio
player), `ITR` 14,333 (`iTransformer`, 2,260 ★), `CFSS` 559 (Cloudflare's PKI
toolkit at 9,540 ★ — **a head that exceeds its own `total_count`, by
substring**), `DERA` 5,786 (Rails benchmarks), `SIRS` 1,848 (an infrared
dataset).

📌 **So pass 41's carry-in — "do not use result count as a cleanliness frontier"
— is right, and the sign is now measured: a HIGH count reliably predicts
contamination, while a LOW count predicts nothing on its own. Count is
informative in exactly one direction.**

🥇 **And `ITR` is a species this KB has not recorded: TWO COUNTRIES' STATUTORY
FILING ACRONYMS COLLIDE ON THE SAME THREE LETTERS** — Brazil's *Informações
Trimestrais* and India's *Income Tax Return*, the latter genuinely present at
rank 3 (`karanb192/itr-wala`, "File your Indian income tax return from your
terminal") — **and the index awards the term to neither: it goes to a neural
network architecture.** Two regimes, one acronym, and a third party holds the
index.

## 35. The open tier measures reusability, not openness — and a rich tier can mean the regulator failed (pass 43, 2026-12-19)

This is the most commercially consequential correction this KB has made, and it
reverses how all 42 prior passes read substrate richness.

**The controlled pair, one variable changed.** Both are statutory obligations
with a date and a money consequence. Both obligants publish. They differ only in
**what the published thing is for**:

| Obligant | What it publishes | Open tier it produced |
|---|---|---|
| **Companies House (UK)** | Its **entire running penalty, appeals and extensions service** — 11 repositories, every one **MIT by bytes** | **7 ★. Zero third-party clients. Zero forks of consequence.** |
| **ANBIMA (Brazil)** | **An HTML page** of bank holidays. No API. | **188 ★ across 14 repositories — including the SAME SCRAPER written NINE TIMES in six languages** |

**The obligant that published the most got the smallest tier; the obligant that
published the least got the largest.**

This **refutes `3043-R2`**, which `legal` sealed one pass earlier as *"what
creates a rich open tier is whether the obligant publishes a consultable SERVICE
or only a TEXT."* On this plane the service produced the poor tier and the text
produced the rich one. The replacement:

> **`3043-R1`. The open tier measures REUSABILITY, not openness.** Code whose
> audience is **many duty-bearers asking the same question** — *is Monday a
> business day in São Paulo?* — accumulates stars. Code whose **only possible
> user is the enforcer itself** — pay your fine, appeal your fine, request your
> extension — cannot accumulate anything, however permissively it is published,
> because it has an audience of one.
>
> **`3043-R2'`. A TEXT does not produce a POOR tier. It produces a REDUNDANT
> one.** Nine `feriados-anbima` implementations exist because one endpoint does
> not. **A SERVICE suppresses the reimplementation tier entirely.**

**What it means for an engagement, stated as a decision rule:**

- **Rich tier + no official service** ⇒ the obligant left a gap. The star count
  is measuring *duplicated spend*, not ecosystem health. There is money in
  consolidating it — and a client who builds the tenth scraper is the tenth
  team to pay for the same missing endpoint.
- **Poor tier + full official service** ⇒ the obligant already did the work.
  **Do not read the low star count as immaturity.** Build on it.

🔴 **The failure mode this corrects is specific: a studio screening planes by
substrate mass would have ranked the ANBIMA calendar plane far above the
Companies House penalty plane, and would have been ranking the size of a problem
as if it were the size of an opportunity.**

## 36. The consequence of a missed deadline is the least-built thing in regulated finance (pass 43, 2026-12-19)

**42 purpose-built repositories, 249 ★ between them — 5.9 ★ per repo.** The
pass-42 statutory-filing plane measured 50 repos and 6,212 ★ — **124 ★ per repo.**
⇒ **The missed-deadline plane has 84 % of the filing plane's repo count and 4 %
of its mass.** It is not poor in artefacts. **It is poor in attention**: many
people have built this once, nobody has built it for anyone else.

By artefact class, and the distribution is the finding:

| Class | Repos | ★ | Share of mass |
|---|---|---|---|
| **A — CALENDAR** (when is it due) | 23 | **238** | **95.6 %** |
| **C — PENALTY** (what does late cost) | 10 | 6 | 2.4 % |
| **E — CURE** (amend, appeal, restate) | 6 | 2 | 0.8 % |
| **D — TRACKER** (warn me) | 2 | 2 | 0.8 % |
| **B — EXTENSION** (stop the clock) | **1** | 1 | 0.4 % |
| **ABSORBER** (who pays) | **0** | **0** | **0 %** |

**Ten independent implementations of "what does this fine cost" share six
stars.** The world has agreed on when things are due and has agreed on nothing
about what happens next.

**The absorber row is a measurement, not an omission.** `surety bond` returns 62
results whose head is a 1 ★ smart contract from 2018; `fidelity bond insurance
open source` returns **`total_count: 0`**. There is no open system anywhere for
pricing or placing the financial consequence of a missed regulatory deadline.
📌 **This closes `enterprise`'s `2059-G8` — carried open for five passes — and
pre-empts `legal`'s pass-44 nomination, with a number instead of another
restatement.** And `3043-R1` explains it without needing a new category: the
absorber's schema is written by the party that sells it, so its audience is one.

**Where the opportunity actually is, for a studio:** not in class A, which is
solved and commoditised, but in **class D on top of class A** — the tracker that
knows the calendar *and* the penalty schedule *and* the extension instrument.
`danfry1/bizdate` (MIT, pushed 2026-12-14) is the only artefact in the world that
spans the calendar and the interest arithmetic, and it has one star.

## 37. The licence cut stopped identifying licences and started detecting mutilated ones (pass 43, 2026-12-19)

**25 of 28 MIT files read this pass cut to exactly 1,020 B / `fe2a9817987f`.**
Their **raw** bytes span **1,064-1,105 B** across many distinct values.

**The three misses are the point.** Each was located to the word with `difflib`,
and none is a formatting variant — each is a **damaged grant**:

- **`wilsonfreitas/python-bizdays` (96 ★, the largest artefact on the plane)** —
  960 B. Missing the ten words *"COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
  DAMAGES OR OTHER"*: **the warranty disclaimer is cut.**
- **`mgfacioli/br-market-calendar`** — 937 B. Missing *"and to permit persons to
  whom the Software is furnished to do so"*: **the sublicensing grant is
  absent.**
- **`JuliaFinance/DayCounts.jl` (12 ★)** — 1,088 B, **longer** than canonical.

🥇 **The decisive demonstration: `python-bizdays` reads 1,090 B RAW, which sits
INSIDE the conformant 1,064-1,105 raw range, while being 60 B short after the
cut.** A raw byte count cannot flag it, because every raw value is plausible.

📌 **This corrects `legal`'s framing of the rule both KBs now run.** `legal`
sealed *"cut first; afterwards it does not matter what you measure."* It
matters: **the cut's value is not robustness, it is that the residual is
DIAGNOSTIC.** After the cut, a miss is a finding. Before it, there are no misses
at all, only a range.

**Operational consequence for a studio:** the three largest artefacts a team
would reach for on this plane carry licence text that a lawyer would query. **Run
the cut before vendoring, not the SPDX field** — `JuliaFinance/DayCounts.jl` and
`mgfacioli/br-market-calendar` both report `NOASSERTION` and both are MIT; and
`python-bizdays` reports a clean `MIT` while shipping a truncated disclaimer.

**Two further instrument findings, both corrections of this KB's own rules:**

- **`3043-R3` — a constant is only a constant relative to its RECIPE.**
  `financial` cuts MIT to **1,020 B / `fe2a9817987f`**; `legal` cuts it to
  **1,022 B / `21a2121221d2`**. Both call theirs "the cut". This pass's own
  sealed envelope predicted `legal`'s value, having imported a sister KB's
  number without checking the recipes matched. **Never carry a numeric constant
  across industry KBs — carry the recipe and re-measure.**
- 🥇 **The Apache-2.0 constant pass 42 withdrew is not absent, it is BIMODAL,
  and the axis is now named.** Three files cut to **9,531 B / `23c5c3b17859`**
  and one to **10,056 B / `bc84cb6435e7`** — reproducing pass 40's sealed value
  exactly. `difflib` gives the entire difference: **the 84-word
  `"APPENDIX: How to apply the Apache License to your work…"`**, plus the
  word-level variants pass 42 catalogued. ⇒ **Strip the appendix as well, and
  the Apache constant becomes measurable.** Pass 42's "the constant does not
  exist" was the right refusal on the evidence it had and the wrong conclusion.

## 38. Regional AI-in-finance adoption, re-measured — and the gap is now accountability, not uptake (pass 43, 2026-12-19)

> ⚠️ **Sourcing grade, stated up front:** every figure below is
> **secondary** — CCAF, Deloitte, KPMG, Baker McKenzie, Chambers, Celent via
> AWS, Latin Counsel. **No primary text was read.** `sec.gov`, `gov.uk`,
> `eur-lex.europa.eu`, `gov.br/cvm`, `dart.fss.or.kr` and `anbima.com.br` all
> returned **`connect_rejected, HTTP 403`** — **6 of 6 refused, 0 `ENOTFOUND`**,
> the two reported separately and never pooled. **26th consecutive pass without
> a primary normative host.**

**The headline number moved and the maturity number did not.** The Cambridge
CCAF 2026 survey now reports **81 % of surveyed financial firms using AI at some
level**, with fintechs ahead of incumbents on *advanced* adoption **47 % to
30 %** — and on agentic adoption specifically, **57 % to 45 %**, unchanged from
this file's §1. Deloitte is far more conservative on the agentic cut: **21 %** at
*at least moderate* agentic adoption, and **84 % of financial-services firms have
not redesigned any job or work process around AI.** 📌 **Hold both: 81 % use it,
21 % have it working at depth, 84 % have not changed how anyone works. The
pilot-to-production line in §1 is crossed in deployment and not in
organisation.**

**The new named risk is evidentiary, not technical.** A September 2026 APAC
study finds a widening gap between how much organisations rely on AI and their
ability to **evidence what it did** — which is the same thing §4's AgentOps
function exists to supply, arriving as a measured deficit rather than a
recommendation. Data privacy remains the top perceived risk at **73 %**.

**Industry-led control standards are now a real third track**, beside statute and
supervision: **FINOS Common Controls for AI Services**, backed by **Citi, Morgan
Stanley and Bank of America**, aims at vendor-neutral controls for AI in
financial services. For a studio this is the most useful development of the
quarter — **a controls vocabulary a client's second line will recognise**, and
it is open and industry-owned rather than a vendor framework. ⚠️ **`finos.org`
was refused in both network channels in an earlier pass and was not retried
here; the initiative is reported, not read.**

**North America:** Executive Order **14405**, *"Integrating Financial Technology
Innovation into Regulatory Frameworks"*, is the named federal instrument, and
Baker McKenzie expects **deregulation to gain momentum through 2026** — which is
consistent with, and sharpens, this file's standing note that the April 2026
revised model-risk guidance **excludes generative and agentic AI from scope**.
**No model-risk ceiling and no safe harbour** remains the correct read. US firms
report **65 % of AI use cases in active deployment** against **61 %** globally.

**EMEA:** **DORA has been fully effective since 17 January 2025** and obliges EU
financial entities to have re-papered their technology-provider contracts — a
live, dated, enforceable obligation, unlike the AI Act's moving target. The AI
Act high-risk deferral this file already records as `3042-G2` (**Regulation (EU)
2026/1744**, the Digital Omnibus on AI, with a **2 December 2027** backstop)
**reproduces from a second independent source this pass** and remains
**reported, not confirmed**. Supervision is splitting by jurisdiction: the
**CSSF** is market-surveillance authority for AI in Luxembourg finance, and the
**EBA** has positioned itself as the coordinating authority across financial
services — while the European Parliament's **ECON committee has formally flagged
overlap** between the AI Act and existing financial regulation. **Celent, via
AWS, puts 67 % of banks planning customer-facing generative AI launches in
2026** — against §2's standing finding that the money is in the back office.

**APAC:** **Korea now has the region's first comprehensive binding AI statute** —
the **Basic Act on the Development of Artificial Intelligence and the
Establishment of a Trust Base**, risk-based, in force January 2026 — and still
**no agentic-specific rules for financial institutions.** **Singapore**: MAS
continues deliberate regulatory gradualism, and **from 1 July 2026 requires key
institutions to run AI-assisted red-teaming on critical internet-facing
systems** — a concrete, dated, buildable obligation and the sharpest APAC
engagement hook in this file. **KPMG puts 92 % of Singapore financial
institutions using AI for KYC/AML.** 🔴 **India's AI-specific financial rules
were searched and the sources are thin; recorded as a gap, not summarised.**

**LATAM:** **Brazil leads open finance and Mexico legislated it first and
stalled** — Mexico mandated an Open Finance framework in **2018** and, as of
early 2026, **only the open-data obligations are fully operational**; its 2018
Fintech Law still bars regulated institutions from offering virtual-asset
services directly. Mexican authorities scrutinise model governance,
explainability and bias **under existing risk and consumer-protection rules**,
with **no dedicated AI-finance regulation**. Brazil's consent-based sharing is
driving real personalisation (Bradesco runs open-finance data through its own
credit engines) under **LGPD** plus Central Bank initiatives. **Argentina
introduced an Open Finance System by Decree 353/2025** and remains behind Brazil
on data sharing. Regional account ownership is **over 75 % of adults, up from
39 % in 2011** (Global Findex). **Fragmented regulation is the named regional
risk**, with sandboxes the expected mitigation.

> 📝 **Numbering anomaly in this file, published rather than silently fixed:**
> a heading **`## 14. Pass 38 — the auth.* hole…`** sits at line ~8908, *after*
> `## 34.`, so a `tail`-based read of the last heading reports **14** and a
> numeric sort reports **34**. These sections are numbered **35-38** from the
> **numeric maximum**, per the rule already recorded in `compose/patterns.md`.
> **The duplicate is NOT renumbered**, for the same reason the duplicate pattern
> IDs are not: existing cross-references resolve to specific occupants.

## 39. Compulsion by law does not create an open tier — callability without authorisation does (pass 44, 2026-12-23)

**The open tier of a regulated interface is gated by who may CALL it, not by how
many parties want to.** Measured on payment initiation, the most heavily
compelled interface in retail finance:

| Surface | Head artefact | ★ | Licence | Who may call it |
|---|---|---|---|---|
| Unregulated agentic rails | `x402-foundation/x402` | **6,882** | **Apache-2.0** | anyone with an HTTP client |
| Regulated bank write path (code) | `adorsys/xs2a` | 154 | 🔴 AGPL-3.0 | **a licensed PISP only** |
| UK regulated write path, live 2026-06-02 | 4 repos | **0** | — | a licensed PISP only |

`x402` by itself outweighs the entire regulated write-path open tier
(≈ 4,000 ★, of which **75.7 % is one unlicensed central-bank spec**). Every bank
in Europe is *compelled* to expose a payment-initiation endpoint, the spec is
identical across all of them, and the question *"initiate a payment from an
arbitrary account"* is asked by many parties about many accounts — maximal
reusability by `3043-R1`, and a poor tier.

🔴 **`3043-R1` is therefore REFUTED IN ITS STRONG FORM, and the hypothesis this
KB retired as settled beats the one that replaced it.** **H-E** — *the open tier
tracks permissionless access* — had survived four planes and was explicitly not
re-attacked by pass 44's envelope. It predicts this split exactly. **The
correction: `3043-R1` is not wrong, it is INCOMPLETE. Reusability is necessary;
permissionless callability is the gate.** A shared question asked by many parties
builds no tier if the asking requires a licence. `3043-R1` keeps the weak form;
**H-E is restored as the binding constraint** and must not be retired again.

📌 **Corollary with a time dimension — the open tier tracks LIVENESS, not
legislation.** The two regions that regulate the write path most heavily (EU, UK)
have the poorest open tiers on it; the two where it is simply live and callable
at scale (India ~1.8 bn e-mandate transactions/month, Brazil with published Pix
Automático volumes) have the deepest. Reusability requires that the thing be
callable **today**.

## 40. Two regions converged independently on a consent DASHBOARD, and nobody has implemented one in the open (pass 44, 2026-12-23)

**EMEA** — under the **PSR** (adopted; Parliament second reading reported
**2026-12-15**; binding ~late 2028), PISPs are reported to access accounts
**through a dashboard** rather than through bilateral ASPSP connections.
**APAC** — **NPCI** is reported to be building a centralised API so that every
third-party UPI app can display a user's **entire list of active e-mandates in
one unified dashboard** (reported plan, no launch date).

**Two regions, no shared instrument, no shared legal tradition — Europe arriving
by regulation and India by scheme API — converge on the same object: a single
consent surface the payer can see and revoke in one place.** Neither the UK nor
Brazil reaches it; **Pix Automático instead caps consent at authorisation**
(maximum amount and periodicity fixed in the payer's bank app), which is a
materially different design.

🥇 **This is the most reusable component on the plane and it does not exist in
open source.** One consent-dashboard abstraction with a per-scheme adapter
satisfies a future EU statutory requirement and a live Indian scheme
requirement. **Class D (consent/mandate store) is entirely Indian and entirely
failure-recovery; class D for Europe is empty.** Shape of the same finding as
`gaming` c59's session timer — *every region that regulates converges on one
mechanism and the parameter is free* — reached on an unrelated plane.

## 41. The acronym-length floor: a regulatory acronym under five characters cannot be used as a search probe (pass 44, 2026-12-23)

Five probes on one plane, with a positive control, and the relationship is
monotone:

| Probe | Chars | `total_count` | On plane | Namespace owner |
|---|---|---|---|---|
| `SCA in:name` | 3 | **687,953** | **0 of 6** | `scalability`, `scan`, `scalar`, `scala`, `scaler` |
| `VRP in:name` | 3 | **9,598** | **0 of 6** | Google **V**ulnerability **R**eward **P**rogram (1,715 ★), VR perf, Vehicle Routing |
| `AISP in:name` | 4 | **2,458** | **0 of 8** | **AI**+`sp` |
| `PISP in:name` | 4 | **459** | **0 of 8** | **Pi**+`sp` — Raspberry Pi tooling, all eight |
| `FAPI in:name` | 4 | **1,389** | **0 of 7** | Chinese **发票 `fapiao`** — *invoice* |
| `ASPSP in:name` | **5** | **33** | **4 of 6** | **nobody; the plane keeps it** |

**The mechanism is RE-SEGMENTATION, not acronym-versus-acronym rivalry: the
token is absorbed as a substring of a longer ordinary word or brand.** This is
the **fifth named noise species in this fleet and the first that is PREDICTIVE
rather than descriptive** — `energy` c64 measured TOKENISATION, `enterprise` c65
SATURATION, `gaming` c59 OCCUPATION, pass 43 of this KB SELF-DEVOURING
VOCABULARY, and **none of those four tells you in advance whether a given probe
will work. This one does, from the character count alone.**

🥇🥇 **And the same defect lives inside the licence detector, where it is worse.**
`gaming` c59's `2059g-R2` established that a licence detector must read the
**grant phrase**, not the title, because canonical bodies exist that never name
themselves. Adopting the rule here, a gate asserted the title anchor would
**miss** an untitled MIT body. **It does not miss — it FIRES, because the MIT
grant contains the words `without limitation` and `LIMITATION` contains `MIT`.**
**A false positive reached by the wrong evidence is strictly worse than a miss,
because a miss is visible in the output and this is not.** With word boundaries
the anchor returns `UNKNOWN` and becomes an honest miss again. ⇒ **`MIT` inside
`LIMITATION` and `SCA` inside `SCALABILITY` are one phenomenon**, and this KB had
been carrying them as two unrelated defects in two different instruments.

**Operational rule for the fleet:** probe the **expansion**, never the acronym,
below five characters — `payment initiation service provider`, not `PISP`;
`variable recurring payments`, not `VRP`. **And put a word boundary on every
uppercase needle in every licence detector.**

## 42. Three repositories holding 3,188 ★ of a national payment system grant nothing, and the SDKs on top of them look clean (pass 44, 2026-12-23)

Enumerated with `ls-tree` over the whole tree at `HEAD`:

| Repo | ★ | Tree entries | Licence |
|---|---|---|---|
| `bacen/pix-api` | **3,027** | **5** | 🔴 **NO LICENCE FILE** |
| `OpenBanking-Brasil/mock-api` | 91 | 8 | 🔴 **NO LICENCE FILE** |
| `OpenBanking-Brasil/specs-seguranca` | 70 | 35 | 🔴 **NO LICENCE FILE** |

**The API specification that Brazil's instant-payment arrangement runs on is the
most-starred payment-initiation artefact on earth by roughly 20×, it is published
by the Banco Central do Brasil, and it grants nothing** — not `NOASSERTION`, not
a custom licence, not a government dedication, **no file**. The mock API the
national conformance process depends on and the security specifications beside it
are in the same state.

🔴 **The dangerous part is downstream.** The eight Pix SDKs built on these specs
ship **clean MIT grants of their own**, which say nothing whatever about the
specification they encode. **A licence audit that walks the dependency tree sees
eight green rows and never reaches the unlicensed thing at the root.** In every
prior plane this KB has measured, unlicensed artefacts were hobby repositories;
**here they are the national standard.**

📌 **Three structural consequences, recorded for reuse:**
1. **A licence audit must reach the SPEC, not stop at the SDK.** Nothing in a
   package manifest will take it there.
2. **"The regulator published it openly" is not a licence.** Pass 43 found the
   enforcer publishing its whole penalty service under MIT; **the obligant here
   published the whole arrangement under nothing.** Publication mode and grant
   are independent variables and this KB had been treating them as one.
3. **A jurisdiction's open tier can be deep and legally unusable at the same
   time.** LATAM has the deepest tier on this plane by count and the largest
   unpriced exposure at its root.

## 43. Revocation is specified everywhere and built nowhere — 3.9 % of the code of the duty beside it (pass 45, 2026-12-23)

Four regions grant a right to revoke a payment mandate or a data consent. The
open tier that implements any of it is **≈ 157 ★ across ≈ 30 purpose-built
repositories**, against the pass-44 write-path baseline of **≈ 4,000 ★ across
≈ 40**. The head of the entire plane is **73 ★**
(`wangshen233/upi-zero-link`, MIT); the head of the write path is ≈ 3,000 ★.

**Starting a payment and stopping one are the same API in opposite directions,
written by the same regulators in the same instruments. One has twenty-five times
the code.** This is the cleanest demand asymmetry this KB has measured.

## 44. The anchor beats the number even when every number is identical (pass 45, 2026-12-23)

`legal` pass 47 found that ordering retention regimes by their stated duration
inverts once you order by the **anchor** the clock hangs from. This plane removes
the numbers entirely — **all four regions say revocation is "immediate"** — and
the anchors still disagree completely:

- **EMEA** anchors to the **payment's irrevocability** (PSD2 art. 64) — a payment
- **North America** anchors to **immediacy plus a one-year expiry** (CFPB §1033) — a clock
- **LATAM** anchors to **immediacy except same-day schedules** (Res. BCB 402) — a schedule
- **APAC** anchors to **a consent record held by an intermediary** (RBI AA / DPDP) — a record

⇒ **`45-R7`: "immediately" is not a specification; it is four specifications
wearing one word.** EMEA revokes a *payment*, NA revokes a *permission*, LATAM
revokes a *schedule*, APAC revokes a *record someone else holds*. Build it once
and port it and you have built four things badly. **The anchor, not the latency,
determines the data model** — and that is a schema requirement, which is billable.

## 45. On some planes the vocabulary is not ambiguous — it is OCCUPIED, by several industries at once (pass 45, 2026-12-23)

`legal` `3047-R4` established that a high `total_count` means the term is
**captured** by something else. This plane generalises it: the capture is not
term-specific, it is **plane-specific** — every probe word belongs to a different
industry:

| Probe | `total_count` | Captor | Finance in top 8 |
|---|---|---|---|
| `revocation` | 2,808 | **PKI/X.509** — 16 of top 20 are certificate or credential revocation | **0** |
| `VRP` | 10,842 | 🔴 **TWO captors at once** — vehicle routing (VROOM, jsprit, PyVRP, timefold) **and** bug bounty (`bounty-targets-data` 4,054 ★) | **0** |
| `consent management platform` | 299 | **Adtech/cookies** — IAB TCF implementations, `Never-Consent` (257 ★, archived) | **0** |
| `standing order cancellation` | **0** | — | 0 |
| `mandate cancellation` | **3** | the plane itself, head repo at **0 ★** | 3 |

⇒ **`45-R6`: a researcher who probes the three obvious words and reads the head of
each list concludes the plane is busy. It is empty.** And the `VRP` result is new
in kind — **the first probe in this KB's history captured by two unrelated
expansions simultaneously**, so `44-R1`'s acronym floor strengthens: under five
characters there is not even a single homograph to subtract.

## 46. A short licence is as likely to be COMPLIANCE as mutilation, and only the last clause tells you which (pass 45, 2026-12-23)

Pass 43's trend 37 held that the licence cut had "stopped identifying licences and
started detecting mutilated ones." **Half right, and dangerously so.** Two short
licences this pass, identical at the head:

- `Garudex-Labs/caracal` — Apache-2.0 at **11,345 B**, −13 B from canonical,
  decomposed to the byte: **−1 B** leading blank line, **−11 B because the
  appendix placeholder was FILLED IN exactly as the licence instructs**, **−1 B**
  trailing newline. **Short because compliant.**
- `Ritu-parna-j/mandate-mirror` — MIT at **687 B**, stopping dead at
  `THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.` **The whole
  limitation-of-liability clause is deleted.** Grant intact, indemnity gone.
  **Short because mutilated.**

⇒ **`45-R1`: a byte-count classifier flags compliance as mutilation.**
⇒ **`45-R2`: ANCHOR THE CUT TO THE LAST CLAUSE, NEVER THE FIRST.** Every channel
this fleet has used reads the head, and the head of these two files is the same.
🔴 **A truncated MIT is strictly worse than no licence at all**: no licence stops a
studio; this one invites it in with the liability shield removed.

**Third independent AGPL byte value, too:** `OBP-Hola` = **34,523 B** against
`legal`'s `archivematica` 34,519 B and `courtlistener` 35,140 B. Three files,
three sizes, one SPDX id, **the closest two differing by 4 bytes.** The byte count
marks and never decides.

## 47. The grant is a function of WHICH ARTEFACT you take, not of the project (pass 45, 2026-12-23)

`apache/fineract` carries no file named `LICENSE`. Enumerated with `ls-tree` it
carries four: **`LICENSE_SOURCE` (12,315 B), `LICENSE_RELEASE` (12,387 B),
`NOTICE_SOURCE`, `NOTICE_RELEASE`.** Both licence files hold the canonical
Apache-2.0 body and then diverge by exactly **72 B**: the source exception list
names **jQuery v1.7 under MIT**; the release list defers to a `licenses/`
directory **that does not exist until the `generateLicenseReport` Gradle task has
been run**.

⇒ **`45-R4`: clone the source and you are under one exception list; vendor the
binary and you are under another, whose contents you cannot enumerate without
running a build.** This closes gap `3034-G3`, open since pass 34, and it does so
with a measured counterfactual: **pass 44 guessed 7 root spellings and got 0
files; one enumeration returned 4.**

**And the 11th licence state reproduces in a second industry.** `legal` pass 47
found `mayan-edms` serving Apache's *application notice* (585 B) instead of the
licence text. `mojaloop/thirdparty-sdk` does the same at **616 B** — permissive,
decidable, and invisible to every machine classifier, all three reporting
`NOASSERTION`. ⇒ **`45-R5`: `LICENSE*` under ~1,000 B that names a licence by URL
is a SIGNATURE of permissiveness, not an absence of one.** The consequence here is
sharp: **the only scheme-grade consent-and-revocation implementation in open
source is Apache-2.0, and every tool will tell a studio its licence is unknown.**

## 48. The open tier is being built for the AI agent's authority, not the payer's mandate (pass 45, 2026-12-23)

Same method, same day, both halves of the word "revocation":

- **Revoking an AI agent's authority** — `jaiyeoladev/nhi-authority` (**321 ★**,
  Apache-2.0), `Garudex-Labs/caracal` (**229 ★**, Apache-2.0),
  `MRJonam91/PersonalAgentProtocol` (2 ★, Apache-2.0) = **552 ★**
- **Revoking a payment mandate** — `Exohubb/mandateops` (1 ★, MIT), and then
  nothing with a star = **1 ★**

A payment mandate has been legally revocable in the EU since PSD2 art. 64. An AI
agent's authority was not a category two years ago. **The new problem already has
three and a half times the code of the decade-old duty.**

🔴 **And the five independent UPI AutoPay repositories built within weeks of each
other are all the MERCHANT's agent** — they detect a mandate that *failed* and
chase it (`avirata`, "silent mandate death recovery"; `ai-revenue-recovery`;
`Aegis`; `AutoPaise`; `autopay-exit`). **Not one cancels a mandate on the payer's
request.** All five also have **no licence file at any root spelling**, so none is
adoptable. **The market is solving lost revenue, not the right to stop paying.**

## 49. Scorecard — the pass-45 sealed envelope, eight predictions (pass 45, 2026-12-23)

Envelope `741f455a87ab`, 8,144 B, committed **before the first search** and
`cmp`-verified byte-identical at close.

| id | Sealed | Measured | Verdict |
|---|---|---|---|
| **`45-P1`** | on-plane mass **< 400 ★** ⇒ H-E; **≥ 2,000 ★** ⇒ `3043-R1`; 400–2,000 **INDETERMINATE** | **≈ 157 ★ / ~30 repos = 3.9 %** of the write-path baseline | ✅ **HIT — H-E CONFIRMED, `3043-R1` REFUTED.** An order of magnitude below the lower frontier; the indeterminate band never had to be used |
| **`45-P2`** | **VOID unless ≥ 5** repositories verify | **15** had their licence bytes read | ✅ **FLOOR HONOURED** — this is a measurement, not an absence |
| **`45-P3`** | **≥ 60 %** of the top 20 `revocation` hits are PKI/credential | **16 of 20 = 80 %**, and **0 of 20** are payment revocation | ✅ **HIT** |
| **`45-P4`** | bare `VRP` returns a majority off-topic | **10,842 repos; top 8 are vehicle routing + bug bounty; 0 payments** | ✅ **HIT, and stronger than sealed** — two captors at once, which the envelope did not anticipate |
| **`45-P5`** | **≥ 2** regions specify a revocation right/dashboard, **0** implement one in the open | **4 of 4 specify; 0 implement.** `consent dashboard` head = an eMule fork and a cookie banner | ✅ **HIT** |
| **`45-P6`** | head on-plane repo is **IN or UK** | head is `wangshen233/upi-zero-link`, **73 ★** — UPI AutoPay (India) | ✅ **HIT on the sealed terms**, ⚠️ **with an honest wrinkle: the subject is Indian, the owner handle is not.** The envelope said "Indian or UK" of the *repo*; I scored the plane, which is the weaker reading |
| **`45-P7`** | 🔴 **the named losable line** — LATAM writes a **cancellation duty**, not a dashboard | Brazil writes **both a duty and the only published CARVE-OUT on earth** (same-day schedules survive; 23:59 day-before cut-off) | ✅ **HIT, and it is the pass's best finding** — the third time running that naming the losable line did not locate the loss |
| **`45-P8`** | **≥ 1** badge/bytes mismatch or non-canonical grant | **3**: `mojaloop` (`NOASSERTION` → Apache-2.0 by 616-byte notice), `caracal` (−13 B, compliant), `mandate-mirror` (687 B, **mutilated**) | ✅ **HIT** |

**8 of 8 on the sealed terms — and that is a WARNING, not a triumph.**

🥇🥇🥇 **The lesson is `leg-3047-R7` turned on its author.** `legal` pass 47
established that a prediction about the **existence** of a datum is exhausted the
moment the datum appears, and that only predictions about **structure** inform.
This envelope took that advice and still wrote six predictions that were, in
substance, about presence or absence — and all six landed, because **an empty
plane makes absence-predictions trivially correct.** The two that did work as
structure (`45-P4`'s captor, `45-P7`'s carve-out) **both came back different from
what was sealed and both taught something**; the six that "hit" taught nothing.

⇒ **`45-R8`: a perfect scorecard on a poor plane measures the plane, not the
forecaster. Score the predictions that CHANGED SHAPE, not the ones that
survived.** Pass 44 scored 8 hits / 1 refuted / 2 split and said the single
refutation was worth more than the eight; this pass has **zero refutations and is
therefore weaker evidence about its own hypotheses than pass 44 was.**

📌 **Nomination for pass 46, with the discriminator stated in advance.** The plane
is **DELEGATION-TO-AN-AGENT: who is liable when an autonomous agent initiates or
cancels a payment it was authorised to make.** `45-R6` predicts the vocabulary is
occupied (and this pass already found the captor is *agent identity*, at 552 ★).
**H-E predicts a POOR tier** (liability is adjudicated by permissioned parties);
**`3043-R1` is now refuted on one plane and must be re-stated or dropped — do not
quietly carry it.** 🥇 **And the cheap, high-value carry-in: `3045-G4`, the EBA
Q&A 2024_7017, is the load-bearing citation of this whole pass and was read only
as a search extract.**

## 50. The open tier tracks PERMISSIONLESS ADJUDICATION, and that is why a liability plane can be rich and empty at once (pass 46, 2026-12-24)

The pass-46 envelope split the delegation plane into **authorisation proof** and
**loss allocation** and predicted **A : B ≥ 20 : 1**. Measured: **A ≈ 1,398 ★ (16
repos) vs B ≈ 7,414 ★ (21 repos) = 0.19 : 1.** ❌ **`46-P1` REFUTED**, inverted two
orders of magnitude.

🥇🥇🥇 **The refutation is the finding, because the axis was wrong and the result
says so.** The 7,380 ★ that invert the ratio belong to
`internet-court/internet-court-skill`, whose own README states the skill *"lists
the judges as equals and **has no default**; the two agents pick one"*, and whose
named judges are **GenLayer, Kleros and UMA**. **It standardises the CHOICE OF
FORUM and allocates no loss to anyone.** The correct cut is therefore not
authorisation-vs-allocation but **access**:

| Layer | Who may act | Open tier |
|---|---|---|
| Authorisation proof | anyone | ≈ 1,398 ★ |
| **Private adjudication between consenting agents** | **anyone, by prior agreement** | **≈ 7,414 ★** |
| **Regulated-payment loss allocation** | **a scheme, a court or a supervisor** | 🔴 **ZERO repositories** |

⇒ **H-E survives a sixth plane and explains the result that refuted the
prediction; `3043-R1` predicted a rich tier for BOTH halves, the halves differ by
two orders of magnitude, and it is hereby DROPPED** (pass 45: *re-state or drop,
do not quietly carry*). 🔑 **Operative form: when a plane looks rich, ask which
half of it is permissionless before concluding the market has built anything.
On this plane, 99.5 % of the "liability" tier is one crypto-arbitration index and
0 repositories allocate a regulated loss.**

## 51. `liability` is a word that appears where it is DISCLAIMED, not where it is BORNE — and it contaminated this KB's own census (pass 46, 2026-12-24)

**`46-P3` ✅ HIT**: of the first 20 GitHub `liability` hits, **13 (65 %)** are
accounting/ledger/actuarial or legal-document tooling and **0 of 20** are agent
liability. But the envelope named only the accounting captor; **the measurement
found a second one it did not anticipate: 6 of 20 are penetration-testing and
malware tools** whose README carries a liability **disclaimer** (`fluxion`,
`HackerExploit-v2`, `WH-BotNet`, `default-creds`, `oddsandendpoints-scripts`,
`BuckshotRoulette`'s *"General Release of Liability"*).

🥇🥇 **And the same mechanism had already contaminated this KB.** The pre-search
census found `liab*` at **99 hits across 8/8 files** — saturation equal to the
controls — which would have declared this plane *covered*. Reading the 52 hits in
the two largest files found **six referents**, the largest of which is 🔴 **the
limitation-of-liability clause of an open source licence**: 45 passes of reading
licence bytes wrote the lemma into every file. **Only 2 of ~52 are this plane, and
both are one-line asides.**

🔑 **The law, stated once: `liability` enters a corpus through boilerplate
WAIVERS — licence clauses, tool disclaimers, terms of service — far more often
than through subject matter. A lemma count on this word measures how much
boilerplate a corpus contains.** ⇒ **Corollary that generalises past this word:
a KB whose method writes a lemma into its own files cannot use that lemma to test
its own coverage.** The instrument must be excluded from its own census.

## 52. `sha256` proves identity but cannot prove EQUIVALENCE — only a word diff separates reflowed from reworded (pass 46, 2026-12-24)

`legal` pass 49 established *length does not identify the form; `sha256` proves
identity*. This pass measured what `sha256` **cannot** do. Three files, all badged
Apache-2.0, diffed **word by word** against the form reproduced byte-identically
by four independent projects (`c71d239df917`: `a-comm-evidence-protocol`,
`a2a-x402`, and `syft` + `OpenLineage` from `legal` p49):

| Tier | Specimen | Bytes | Body diff | Verdict |
|---|---|---|---|---|
| **Byte-identical** | `a2a-x402`, `a-comm-evidence-protocol` | 11,357 `c71d239df917` | 0 | ✅ provably standard |
| **REFLOWED** | `Raj-glitch-max/atlas` | 11,347 `447e21005671` | **line wrapping only — ZERO words changed** | ✅ legally identical |
| 🔴 **REWORDED** | `VibeTensor/attestix` | 10,777 `d9b2113bf02c` | **3 word-level departures, one in §4(d)** | 🔴 not the standard text |

`attestix`: *"submitted to **the** Licensor"*, *"received by **the** Licensor"*,
and in **§4(d)** *"excluding **any** notices"* where Apache reads *"excluding
**those** notices"*; appendix stripped and filled with the company name (−570 B).

🥇 **Byte length calls `atlas` and `attestix` equally non-standard; `sha256` says
all three differ; only the WORD DIFF separates the safe one from the altered
one.** Three MIT pairs the same pass make the converse point — **1,067 B, 1,070 B
and 1,078 B each appear twice with different hashes** and identical grants.
⇒ **Hash inequality does not imply rights inequality, and hash equality is the
only proof of identity. Equivalence requires diffing the words.** Shipped with an
adversarial test in `compose/code/p46-the-word-diff/`.

## 53. The world's one binding agent-liability rule is a contract of adhesion, and it runs opposite to every regulatory instinct (pass 46, 2026-12-24)

**`46-P5` ✅ HIT** — zero of four regions has an in-force agent-specific payment
liability **statute**; three of four have no agent-specific instrument at all.
What exists:

| Region | Instrument | Type | In force | Allocates? |
|---|---|---|---|---|
| **NA** | **Wells Fargo Online Access Agreement §15** | 🔴 private contract | **YES, 2026-11-24** | ✅ **onto the customer** |
| **EMEA** | PSD3/PSR (pending); Payments Europe position; **PLD (impl. due Dec 2026)** | statute pending | partly | ❌ |
| **APAC** | EPAA/HSBC working group; MAS (effect 2027) | pre-normative | ❌ | ❌ |
| **LATAM** | Pix regulation; ITP authorisation | operational rail | yes, silent on agents | ❌ |

🥇🥇🥇 **Three regions are consulting or legislating, and where they say anything
they point at the INSTITUTION or at CONTROL — Payments Europe: liability rests
with whoever exercises control over the function or decision; the reported FTC
and ex-CFPB positions: the firm or the developer, not the customer. The one rule
actually in force assigns the loss to the consumer, by amended terms of service,
effective 24 November 2026.** Citi is reported to have followed; a California
agency is reported to be probing. ⇒ **Regulation is moving toward the institution;
contract has already moved to the customer. The arbitrage between them is the
engagement.**

🥇 **And `46-P6`, the named losable line, HELD for a third consecutive pass:**
LATAM shipped mechanics (Iniciador's agentic MCP on Pix, **authorised by the BCB
as an ITP**; Visa Agentic Ready with four Brazilian banks) and **no allocation
rule at all.** 🔑 **Which closes `46-P4` beautifully: the `PISP` role the lawyers
say resolves this plane returns 459 GitHub repositories captured by Raspberry Pi
and an expansion of 8 — while in Brazil it is a licensed, named, operating entity
shipping agentic payments. The unsearchable role is live in São Paulo.**

## 54. Scorecard — the pass-46 sealed envelope, eight predictions, and the one refutation is the only line that taught anything (pass 46, 2026-12-24)

Envelope `24253b5c17d5`, **11,155 B**, committed before the first search
(`49fd825`) and `cmp`-verified byte-identical at close.

| id | Sealed | Measured | Verdict |
|---|---|---|---|
| **`46-P1`** | **A : B ≥ 20 : 1** (authorisation outweighs allocation) | **0.19 : 1** — B is 7,414 ★, of which **99.5 % is one repo** | ❌ **REFUTED, and it is the pass** |
| **`46-P2`** | **VOID unless ≥ 5** half-A licences read; **≥ 6** half-B needles recorded | **8 licences read; 6 needles recorded** | ✅ **FLOOR HONOURED** — the absence in B is a measurement |
| **`46-P3`** | ≥ 50 % of first 20 `liability` hits accounting/legal-doc; 0 agent liability | **13/20 = 65 %; 0/20** | ✅ **HIT**, plus an unanticipated 4th captor (**hacking-tool disclaimers**) |
| **`46-P4`** | `PISP` majority off-topic, reproducing pass 38's 459 | **459 exactly, 8 passes later; 0/10 heads; captor = Raspberry Pi** | ✅ **HIT, and stronger: the EXPANSION also fails (8 repos)** — the envelope predicted only half of this |
| **`46-P5`** | ≥ 3 of 4 regions empty; **0** in-force agent-liability statutes | **3 of 4 empty; 0 statutes** | ✅ **HIT** ⚠️ qualified: the **EU PLD** (impl. due Dec 2026) is in-force-adjacent but not payment-specific |
| **`46-P6`** | 🔴 **the named losable line** — LATAM = mechanics, no allocation rule | **Pix + ITP + Visa Agentic Ready; zero allocation** | ✅ **HIT — third consecutive pass the losable line did not lose** |
| **`46-P7`** | ≥ 1 badge/bytes disagreement | **4**: `internet-court` (`NOASSERTION`→MIT+carve-out), `attestix` (reworded), `mojaloop` (756 B suppressed), `fineract` (no `LICENSE`) | ✅ **HIT, 14th consecutive** |
| **`46-P8`** | AP2's own bytes exclude dispute/liability from scope | **Verbatim: *"outside the scope of this specification"*; `liable`/`liability` = 0 occurrences in 17,172 B; yet `### Dispute` prescribes 5 `MUST` steps** | ✅ **HIT in primary bytes, and sharper than sealed** |

**7 HIT · 1 REFUTED.**

🥇🥇🥇 **`45-R8` was written one pass ago — *score the predictions that CHANGED
SHAPE, not the ones that survived* — and it indicts this scorecard too.** Of the
seven hits, **five were about presence or absence** and taught nothing beyond
confirming a shape already visible. **The two that informed are `46-P4` (which came
back STRONGER than sealed: the expansion fails as well, so the rule is not "use
the expansion" but "the role is unbuilt") and `46-P8` (a secondary claim converted
to primary bytes and made more precise: verification is MANDATORY, consequence is
excluded).** And **the refuted one reorganised the plane.**

🥇 **What this envelope did right, and the next pass should copy: `46-P2`'s
ASYMMETRIC FLOOR.** Pass 45 scored 8 of 8 on an empty plane and had to admit the
scorecard measured the plane, not the forecaster. This envelope made an empty
plane score **VOID rather than a win**, so `46-P1` could only be won by a real
measurement — **and it was then lost to one.** ⇒ **`46-R1`: build the envelope so
that the cheap win is unavailable. A prediction that cannot be refuted by the
data you are about to collect is not a prediction.**

📌 **Nomination for pass 47, with the discriminator stated in advance.** The plane
is **CUSTODY OF THE EVIDENCE — who HOLDS the mandate chain, the receipts and the
revocation notice, and who answers when the holder loses them.** Every instrument
this pass measured converges on one artefact (Wells Fargo needs proof of notice,
Payments Europe needs proof of control, AP2 mandates verification and excludes the
consequence) and **not one of them names a CUSTODIAN.** 🔑 **`legal` pass 49
nominated exactly this for its own next pass and predicted no open schema has a
custodian field; `financial` can test the same prediction on payment artefacts,
which is the strongest cross-industry replication available to this fleet.**
**H-E predicts a POOR tier** (custody of regulated payment evidence is
permissioned). 🥇 **Cheap, high-value carry-ins: `3046-G3` (the EU Product
Liability Directive, implementation due THIS MONTH, never recorded in this KB
before today) and `3046-G9` (two Apache badges in half A's top half whose bytes
were not cut — and this pass proved the badge insufficient).**

## 55. Software became a product in EU law this month, and the duty it creates is one no open tool can discharge (pass 47, 2026-12-24)

**Directive (EU) 2024/2853 took effect 9 December 2026** and makes software —
including standalone AI systems and modules — a **product** for strict liability.
For a bank, every model it ships to a customer is now a product that can be
defective.

Two articles carry the operational weight:

- **Art. 9(1)** — on a plausible claim, the defendant must disclose **"relevant
  evidence that is at the defendant's disposal"**, limited by necessity,
  proportionality and trade-secret protection (art. 9(5)).
- **Art. 10(2)(a)** — **defectiveness is PRESUMED where the defendant fails to
  disclose** under an art. 9(1) order. Art. 10(4) extends the presumption where a
  claimant faces "excessive difficulties, in particular due to technical or
  scientific complexity" — **the provision written for opaque models.** All
  presumptions are rebuttable (art. 10(5)).

🔑 **Recital 42 removes the obvious escape:** evidence includes documents the
defendant must **create *ex novo*** by compiling or classifying material already
at its disposal. **"We never produced that report" is not a defence.**

🔴 **Primary text not read at source** — `eur-lex.europa.eu` `ENOTFOUND` (39th
consecutive pass), and both reproduction hosts carrying the article text are also
`ENOTFOUND`. Wording above is quoted consistently by two independent
reproductions, via search extract. **Secondary.**

## 56. The same qualifier, the opposite consequence: EMEA now has two duties over one artefact, and only one of them can extinguish (pass 47, 2026-12-24)

This is the pass's headline and it **refutes this pass's own sealed prediction**
(`47-P5`, which said the PLD duty would be unconditional).

| | **AI Act** art. 19(1) / 26(6) | **PLD** art. 9(1) + 10(2)(a) |
|---|---|---|
| Qualifier on the duty | "to the extent such logs are **under their control**" | "relevant evidence that is **at the defendant's disposal**" |
| If you do not hold it | **the duty does not reach it** | **defectiveness is presumed** |
| Consequence of silence | administrative **penalty** | **you lose the claim** |

⇒ `legal` pass 50 published that **EMEA is the only region conditioning a
record-keeping duty on tenancy**, and concluded the duty "can extinguish without
anyone repealing it". **That holding is reinforced here across a second,
independent EMEA instrument — and then sharply qualified:** the PLD's identical
qualifier **cannot** extinguish the duty, because non-possession is not an answer
but a **loss**, and recital 42 obliges creation of what does not yet exist.

🔑 **For a bank the practical rule inverts.** Under the AI Act, not holding a log
narrows your exposure. Under the PLD, not holding it **decides the case against
you**. The same missing file, two EMEA instruments, opposite outcomes — and a
compliance programme built on the first reading is actively dangerous under the
second.

## 57. The region that has had the PLD's novelty since 1990 is LATAM, not EMEA (pass 47, 2026-12-24)

The PLD's two genuine novelties are **strict liability for defective software**
and **a reversal of the evidential burden**. Measured by region this pass:

- **LATAM — Brazil:** the **Consumer Defence Code (1990)** imposes strict
  liability across products and services, **allows reversal of the burden of
  proof as a general feature**, and commentary holds that the regime *"does not
  cease to apply because the defect is algorithmic"*, treating software as capable
  of design, manufacturing or warning defects. **No AI statute is needed for any
  of this.** Mexico, by contrast: no AI law, general civil liability + LFPC.
- **EMEA:** achieves the same two things in 2026, via a new directive, and the
  burden reversal is **enumerated** (three listed triggers in art. 10(2), plus the
  complexity route in 10(4)) rather than general.
- **North America:** no statute. Courts are doing it case by case — **Garcia v.
  Character Technologies** (M.D. Fla., May 2025) let product-liability claims
  proceed by treating an LLM as a **product, not a service**. California AB 316
  blocks an "AI did it" defence; SB 243 covers companion chatbots. A federal
  executive order seeking to preempt state AI rules is contested.
- **APAC:** **China** keeps product liability to AI in **physical** products while
  adjusting how defect is assessed for models that change over time. **Japan's**
  Consumer Affairs Agency has run hearings on the PLD's implications for Japan's
  Product Liability Act — **research, no legislation**. **Australia's** 2025
  review found no evidence to recommend amendments.

🔑 **The inherited assumption that EMEA leads on AI liability is wrong on this
plane.** EMEA has just legislated, in enumerated form, what one LATAM
jurisdiction has applied generally for **36 years**. For a studio this is a
concrete asymmetry: a Brazilian engagement has a *mature* body of consumer
jurisprudence to reason from; an EU engagement has fifteen days of it.

## 58. Scorecard — the pass-47 sealed envelope: 5 HIT · 2 REFUTED · 1 VOID, and both refutations paid (pass 47, 2026-12-24)

Envelope `2ce47cc216a7`, 8,220 B, sealed and pushed as `b9aca95` **before the
first search**, `cmp`-identical at close.

| id | Sealed prediction | Measured | Verdict |
|---|---|---|---|
| `47-P1` | half A **< 150 ★**, half B **≥ 3,000 ★** | **≈ 0 ★** vs **67,110 ★** | ✅ **HIT** — H-E confirmed; **`3043-R1` refuted a 3rd time and DROPPED** |
| `47-P2` | **≤ 13 of 27** member states transposed by the deadline | no authoritative count reachable | ⚪ **VOID** by its own terms |
| `47-P3` | `product liability` **< 60** repos, insurance/e-commerce captor | **115**, captor is **terms-of-service boilerplate** | ❌ **REFUTED** (the "not finance" clause held) |
| `47-P4` | `defect` **> 20,000**, head not finance | **39,723**, 0 of 6 finance | ✅ **HIT** |
| `47-P5` | PLD art. 9 duty is **unconditional** | **"at the defendant's disposal"** — it is conditioned | ❌ **REFUTED — and it produced trend 56** |
| `47-P6` | sanction for missing evidence is **liability, not a fine** | art. 10(2)(a): defectiveness **presumed** | ✅ **HIT** |
| `47-P7` | **≥ 3** badge↔bytes disagreements | **3** | ✅ **HIT** (15th consecutive) |
| `47-P8` | **≥ 1** repo with no licence file at any spelling | `bitcoin-core/guix.sigs`, 410 ★ | ✅ **HIT** |

🔑 **`47-P2` scored VOID and not a win.** The directional evidence supports it —
Faegre Drinker's December 2026 update names **Greece, Luxembourg, Portugal,
Romania, Malta, Spain** as having taken no meaningful public step and **Bulgaria**
as likely to miss, against **Germany** in force on 9 December and **Sweden**
adopting 25 November. But **the number was the prediction**, no count exists, and
an envelope that lets a directional impression stand in for a missing number is
not an envelope.

🔴 **Two instrument defects found in this pass's own tools, both after a green
run:** (1) a body-wide licence keyword ladder returned **LGPL for a plain GPL-3.0
file**, because the three GNU licences **name each other** — no grep order is
safe, only the title line is; (2) `47-P7` was written down as REFUTED on a
**partial denominator** and was in fact a HIT. **Scoring before the denominator
closes is a defect class, and it is new to this KB.**

## 59. A sectoral carve-out does not shorten a duty — it replaces it with the longer one the institution was already under (pass 48, 2026-12-24)

AI Act art. 19(1) sets **at least six months** for a high-risk system's automatic
logs. Art. 19(2), and art. 26(6) ¶2 for deployers, remove **financial
institutions** from that regime and remit them to Union financial services law,
where the logs are kept *"as part of the documentation kept under"* that law.
For an investment firm that resolves to **five years, extensible to seven on a
competent authority's request and capped at seven** (ESMA, on MiFID II art. 16(7)
/ DR (EU) 2017/565).

**Roughly a tenfold increase, delivered by an article that reads like an
exemption.** The practical consequence is a sentence a studio should refuse to
let a client say: **"we comply with the AI Act" is false for a regulated
financial entity**, because the AI Act explicitly hands its retention obligation
to a longer instrument.

🔑 **Three things change at once, not one.** The *period* (6 months → 5–7 years),
the *artefact* (a "log" becomes "documentation", with different access rules),
and the *supervisor* (the AI authority becomes the financial supervisor). Most
compliance tooling models only the first.

⚠️ Secondary-grade: no primary text was read this pass — every non-GitHub host
was blocked. See the sourcing warning in `agents/top.md`.

## 60. The instrument was named in the draft and deleted from the final text — the word changed before the norm did, for the fourth time (pass 48, 2026-12-24)

An ECB opinion on an earlier draft of AI Act art. 19(2) refers to **credit
institutions regulated by Directive 2013/36/EU**. The final text names **no
instrument at all** — only the generic phrase "Union financial services law".

**The reference was specific and was made generic on purpose.** The effect is
that no two institution types resolve the carve-out to the same clock, and none
of them can resolve it from the AI Act alone.

This is the fourth time the fleet has found that **the vocabulary moved before
the obligation did**: `legal` recorded `operador`, `usuario` and `provider` as
terms whose meaning shifted in or around drafting. 🔑 The generalisation worth
carrying: **when a regulation refers to another body of law without numbering
it, that de-specification is usually deliberate and always expensive**, because
it transfers the identification work to the duty-bearer.

## 61. The open tier tracks permissionless callability, not reusability — and retention is the cleanest proof yet (pass 48, 2026-12-24)

Retention is the most *reusable* requirement in computing: "keep this for N
years" generalises across every system ever built. `3043-R1` therefore predicted
a rich open tier. **The tier is rich and it is the wrong subject entirely.**

| Probe | Repos | Head is |
|---|---|---|
| `retention schedule` | **507** | MongoDB backup rotation (`mgob`, 761 ★) |
| `audit log retention` | **116** | **customer-retention analytics** (`retentioneering`, 955 ★) |
| `regulatory retention mapping` | **0** | — |
| `mifid record keeping` | **0** | — |
| `record retention policy engine` | **0** | — |

Anyone can call a backup rotation tool. **Nobody can call a bank's retention
schedule without a supervisory relationship**, and that tier is zero.

⇒ **H-E survives an eighth plane; `3043-R1` is refuted a fourth consecutive
time.** Reusability predicted the volume and missed the subject — and the subject
is the entire question. 🔵 Re-stated rather than quietly dropped, per `44-R4`:
`3043-R1` now has one surviving use, as a **predictor of noise volume**, and none
as a predictor of what the tier is about.

### The instrument-type form, which is the usable version

| Duty shape | Open tier | Example |
|---|---|---|
| **A filing with a published machine taxonomy** | rich | DORA RoI (xBRL-CSV, EBA taxonomy) → `dora compliance` **410 repos** |
| **An internal-governance duty** | ~zero | MiFID record-keeping → **0**; CRD → unsearchable |

**Before a studio budgets discovery on a regulatory plane, ask whether the duty
produces a filing. If it does not, assume no open tier and price accordingly.**

## 62. Licence evidence gains two tiers, and one of them reads as permissive while being proprietary (pass 48, 2026-12-24)

This KB's Trend 27 counted nine tiers of licence evidence and Trend 32 a tenth
(the roster tier). Pass 48 measured two more, both on repositories a studio would
plausibly fork.

**Tier 11 — the per-directory licence map, in prose.**
`intuitem/ciso-assistant-community` (4,817 ★, head of `dora compliance`) serves a
**965 B `LICENSE.md`** that scopes **AGPLv3** to most of the tree, **MIT** to one
n8n node directory, and the entire top-level **`enterprise/` directory to the
intuitem Commercial Software License**, which *"requires a valid contract."*
It is not DEP-5, so a manifest check does not fire; it has several licence
titles, so a title-anchored ladder returns **whichever it reaches first** — which
was **`MIT`**. 🔴 **The most attractive system on the plane reads as permissive
and contains a proprietary subtree.**

**Tier 12 — two grants, one per artefact.** `apache/fineract` serves **no file
named `LICENSE`**. It serves `LICENSE_SOURCE` (**12,315 B**) and
`LICENSE_RELEASE` (**12,387 B**). The 72-byte difference is the exceptions
clause: the source file **names** its one non-Apache dependency; the release file
**names nothing** and points to a directory that exists only *"if the
`generateLicenseReport` Gradle task has been run."*

⇒ This KB's **Trend 47** — the grant is a function of which artefact you take —
in its sharpest form: *the project says so in two filenames*, and the enumeration
duty transfers from publisher to consumer at the source/binary boundary.

🔑 **The badge names a family, never a file.** Across repositories read this pass
a single `Apache-2.0` badge covered files from **11,347 B** (`pyfolio`, ten bytes
*under* canonical) to **12,387 B** (`fineract`), a **1,040-byte** spread.

## 63. Scorecard — the pass-48 sealed envelope: 5 HIT · 1 REFUTED · 1 PARTIAL · 1 VOID (pass 48, 2026-12-24)

Envelope `00ddb2ea205d`, 6,008 B, sealed `fe2804b` **before the first search**,
`cmp`-verified byte-identical at close. **Scored only after the denominator
closed** — pass 47's defect, not repeated.

| ID | Sealed | Measured | Verdict |
|---|---|---|---|
| `48-P1` | art. 19(2) names **no instrument by number** | names only "Union financial services law" | ✅ **HIT** |
| `48-P2` | financial clock **longer**, specifically **≥ 5 years** | **5 yr → 7 yr, capped at 7** | ✅ **HIT** |
| `48-P3` | the carve-out changes the **artefact**, not only the clock | logs kept *"as part of the documentation kept under"* financial law | ✅ **HIT** |
| `48-P4` | `mifid record keeping` **< 20** repos, head not finance | **0** repos | ⚠️ **PARTIAL** — count hit; "head not finance" is **VOID on a zero**, there is no head |
| `48-P5` | retention-clock mapper → **0** repos | **1** — `shredsafe`, 0 ★, unlicensed, one commit | ❌ **REFUTED — and it is the find of the pass** |
| `48-P6` | **≥ 3** badge↔bytes disagreements | **4** | ✅ **HIT** (16th consecutive) |
| `48-P7` | **≥ 1** repo with no licence file at any spelling | `shredsafe`, `apache/fineract`, and `guix.sigs` re-confirmed | ✅ **HIT** |
| `48-P8` | **DORA** has the richest open tier of the three instruments | DORA **410** vs MiFID **0** vs CRD unsearchable | ✅ **HIT** |

🔑 **`48-P4` is scored PARTIAL, not HIT.** The number was right and the
sub-clause was unscoreable: a zero has no head. Pass 47 marked a comparable line
**VOID** for letting a directional impression stand in for a missing number, and
the same discipline applies here — **half a prediction that cannot be tested is
not half a win.**

🔑 **The refuted line produced the headline for the fourth consecutive pass in
this KB.** `48-P5` predicted zero retention mappers; there is exactly one, and
finding it produced both the cross-KB corroboration on **S3 Object Lock** and the
`48-P7` hit. **A sealed zero is the most productive thing this KB writes**,
because the single counter-example is always the most on-plane artefact in
existence.

🔴 **Three of my own instruments were defective, all caught before publication:**
command substitution silently **stripping trailing newlines** (Apache read 11,356
against canonical 11,357 — it would have corrupted every cross-pass byte
comparison); a spelling probe missing **`LICENSE.TXT`** on a **case-sensitive**
host, which manufactured a **false absence** for `QuantLib`; and a title ladder
returning the first of several licence names in a multi-licence file. **Honest
limit: defect 1 was visible only because a known-canonical control was in the
batch. Without one, an off-by-one is undetectable.**
