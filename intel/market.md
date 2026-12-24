---
industry: financial
region: Global
updated: 2026-12-24
---

# Financial Services AI — Market Intelligence

> Researched 2026-11-09, re-verified and corrected 2026-11-21, **extended
> 2026-11-22**. Two corrections are flagged in place. (1) The EU AI Act
> high-risk deadline that the 2026-11-09 revision called "the strongest
> near-term regional play in this whole file" **has been deferred by 16 months**
> — see the EMEA section. (2) The 2026-11-21 conclusion that EMEA adoption
> figures **do not exist publicly** is withdrawn: they are published by
> supervisors rather than market researchers, and both the UK and euro-area
> numbers are now in the EMEA section. Canada, declared a twice-measured gap
> yesterday, is closed in the North America section and turns out to hold the
> strictest binding model-risk rule in the Americas.

> ### ⚠️ Sourcing warning for the pass-15 (trade documents) material — sixth consecutive pass
>
> **Every legal date, deadline and figure added by pass 15 is
> secondary-grade.** Not one primary text was read. All of the following were
> attempted and refused at the network layer: `uncitral.un.org`,
> `www.mddi.gov.sg`, `dcsa.org`, `iccwbo.org`, `www.iso.org` and
> `eur-lex.europa.eu` — HTTP 000 / `CONNECT tunnel failed, response 403` via
> curl, and `ENOTFOUND` via the fetch tool. Both network paths were tried.
>
> Consequences, stated so nobody re-derives them:
> - MLETR adoption status per country is from trade press, law-firm briefings
>   and vendor blogs. The authoritative UNCITRAL status table was **not read**.
> - The Singapore commencement date is **in open conflict** (2021 vs
>   February 2026) and is printed both ways in the APAC block.
> - The FIT Alliance 2026 adoption decimals (51.1% / 22.2% / 21.1%) are
>   **single-sourced** and a second search could not reproduce them; one
>   similar "only a fifth of banks" article appears to date from 2023. The
>   *shape* of the finding reproduces across sources; the decimals do not.
> - The eFTI 9 July 2027 date is reported by vendor guides that disagree about
>   how the date is derived, and one source claims application since
>   August 2024.
> - Bank-to-vendor mappings (Cleareye, Traydstream, Conpend, Smart Checking)
>   are trade-press attributions, not disclosures.
> - The "45–65% reduction in manual processing time" figure circulating in 2026
>   enterprise guides names **no banks and cites no source**. Not used here.
>
> `github.com` and `raw.githubusercontent.com` **do** resolve, so every
> licence, star count, fork count, archived flag and push date in this pass is
> **first-hand**. The split is: code facts are verified, legal facts are not.
> Where sources disagree, the disagreement is printed rather than resolved.

> ### ⚠️ Source grade for the pass-16 (market-abuse surveillance) material — eighth consecutive pass with no primary text
>
> **Every regulatory date, figure and attribution added by pass 16 is
> secondary-grade.** Eight primary sources were attempted and **all eight
> returned HTTP 000** from this environment: the ESMA STOR report PDF
> (`esma.europa.eu`), `federalregister.gov`, `govinfo.gov`, `sec.gov`,
> `catnmsplan.com`, `bsmsupervisao.com.br`, `eur-lex.europa.eu` and
> `sebi.gov.in`.
>
> Consequences, stated so nobody re-derives them:
> - The **SEC CAT restructuring** (proposed 20 Nov 2026; FR 24 Nov 2026;
>   Rule 613 → Rule 17a-26; clock-sync retention 5 yr → 3 yr; no error-rate
>   threshold in the proposed rule) is from law-firm summaries and Federal
>   Register metadata. **The proposing release was not read**, and the proposal
>   is **not final**.
> - The **ESMA STOR figures** (7,179 for 2025 vs 6,763 for 2024; investment
>   firms predominant; shares then derivatives; insider dealing a slight
>   majority; six-section template under Delegated Regulation (EU) 2016/957)
>   come from a compliance-press summary of the 14 Oct 2026 report. The PDF
>   was **not read**.
> - The **BSM figures** (41 alert/ranking processes, 60 algorithms, 63
>   standardised queries, 11 using ML/AI, 50% false-positive reduction, 4 h → 1 h)
>   are from Brazilian financial press reporting on a BSM study. The study was
>   **not read**.
> - The **SEBI items** (AI in surveillance; six-day action on a JPMorgan unit;
>   PFUTP applied in the Jane Street matter; 2026 surveillance master circular;
>   retail algo framework in force 1 Apr 2026) are from Indian trade press and
>   law-firm blogs. The master circular was **not read**.
> - **MAS, SFC and ASIC**: a market-research page asserting MAS/SFC
>   anti-manipulation licensing duties cites no primary rule, so **nothing from
>   it is recorded as fact**. No 2026 ASIC surveillance material was located.
>
> `github.com` and `raw.githubusercontent.com` **do** resolve, so pass 16's
> code facts are **first-hand**: **27/27 repository URLs resolved** with
> `git ls-remote`, and **22 of 27 licences read by bytes** with size and
> sha256 (23 licence files — `truefix` carries two). The split is unchanged
> from pass 15: **code facts verified, legal facts not.**

## The one number that matters

The **2026 Global AI in Financial Services Report** — produced by the Cambridge
Centre for Alternative Finance with the BIS, IMF and World Economic Forum, and
the most rigorous source found in this pass (the rest of the field is vendor and
bank thought-leadership with self-reported figures) — puts:

- **81%** of surveyed financial firms adopting AI at some level
- **40%** reporting advanced adoption
- **52%** actively adopting *agentic* AI, but **fewer than a quarter** at
  advanced agentic maturity
- **Fintechs ahead of incumbents on agentic specifically: 57% vs 45%**
- **Four of the top five** financial-services AI use cases are **back-office**

That last point is the commercially useful one. The market narrative is
customer-facing agents; the actual spend is in the back office. A studio pitch
built on back-office reconciliation, audit and document work is pitching into
where the budget already is.

## Global players and positioning

| Player | Type | Position | Weakness to exploit |
|---|---|---|---|
| Accenture | Consultancy | Owns the 2026 "agentic money" narrative; pushes a dedicated **AgentOps** function for agent oversight | Framework-heavy and expensive; thin on open source build-out |
| Capgemini | Consultancy | World Cloud Report FS 2026 — found nearly half of banks and insurers creating roles to supervise AI agents | Same: diagnosis over delivery |
| Finastra | Core banking vendor | Argues modern cores with open APIs are a prerequisite for AI at scale | Proprietary core; the open-API argument is also the argument for Fineract |
| Oracle FS | Core banking vendor | Expects lightweight composable cores to make agent plug-in easier | Lock-in; composability pitched inside a closed stack |
| Backbase | Digital banking platform | Repositioned fully to AI in 2026, launched an "AI-native banking operating system" | A platform bet — a client wanting to own its IP needs an alternative |
| AI4Finance Foundation | Open source org | Stewards FinGPT / FinRL / FinRobot — the main open financial-agent lineage | Research-grade; no production hardening, no support contract |
| Tauric Research | Open source org | TradingAgents, **123,303 stars** (re-measured 2026-11-21) — the most-starred open financial agent framework | A simulation framework, not a deployable system |

**Globant's position:** the consultancies sell the governance framework and the
vendors sell the platform. The open gap is *delivery on permissively-licensed
foundations a client owns outright* — Fineract or TigerBeetle underneath,
verified MIT/Apache agents on top, AgentOps-grade audit trails built in because
the regulators now require them. That is a build practice, not a licence resale,
and it is what the repos in this KB are for.

## Opportunities by region

### North America

**Regulatory posture: permissive federally, active at state level.**

- Treasury, the Financial Services Sector Coordinating Council and the Cyber Risk
  Institute released a **voluntary** AI risk management framework in February
  2026, developed with input from 108 institutions. Comprehensive federal AI
  legislation for financial services is considered unlikely.
- **April 2026:** the FDIC, Federal Reserve and OCC issued revised model risk
  management guidance that **excludes generative and agentic AI from its scope**,
  on the grounds that those models are evolving too fast. This is a real opening
  and a real hazard — no model-risk ceiling, and no safe harbour either.
- The OCC's spring 2026 risk perspective explicitly supports genAI and agentic AI
  as a way to modernise and keep banks of all sizes competitive.
- **CFPB:** an April 2026 Regulation B final rule reportedly removes
  disparate-impact liability under ECOA — the fair-lending theory most often
  applied to AI credit models — while the duty to give **specific adverse-action
  reasons** remains. Explainability is still required; the discrimination
  exposure is reportedly reduced. Verify against the primary rule text before
  advising a client.
- **States are where the constraint lives.** Colorado's AI Act covers high-risk
  systems with a material effect on financial services, effective
  **June 30, 2026** (moved from an original February 2026 date — confirm current
  status).
- SEC FY2026 examination priorities and FINRA's 2026 oversight report both raise
  AI controls expectations.

- **Named deployments, from filings rather than press releases (new 2026-11-21):**
  bank holding companies including **Stifel** and **ServisFirst** have disclosed
  AI tools in production in **SEC filings**. Filing disclosure is a far better
  signal than a vendor case study, because it is made under liability.
- Treasury's February 2026 release included an **AI Lexicon** alongside the
  voluntary **FS AI RMF**, and participants in the Treasury/FSOC AI roundtables
  asked for **regulatory clarity and harmonisation** in order to scale adoption —
  i.e. the brake in North America is ambiguity, not prohibition.
- Treat the widely-republished forecast that "**over 70% of financial
  institutions will deploy agentic/autonomous AI decisioning by 2026**" as a
  **forecast, not a measurement**. It is cited to McKinsey and Accenture via
  intermediary blogs and conflicts with the CCAF survey's measured 52% adopting
  and under 25% at advanced maturity.

#### Canada — the twice-measured gap, closed 2026-11-22

The 2026-11-21 revision recorded Canada as a **twice-measured gap** and
prescribed the fix: "OSFI should be targeted directly by name in a future pass
rather than through regional queries, which is what has failed twice." That was
done this pass and it worked immediately. The gap was never about Canada being
quiet; it was about the query.

- **Guideline E-23 (Model Risk Management) takes effect 1 May 2027** and
  extends model-risk requirements to **every AI and machine-learning model** at
  federally regulated financial institutions, **including vendor-supplied
  models**. Reported requirements: an enterprise-wide model inventory,
  risk-based governance, lifecycle documentation and validation, and oversight
  of third-party models. Published 11 September 2025.
- **Guideline B-10 (Third-Party Risk)** applies when an institution brings in
  external AI services, so outsourcing cannot be used to thin out risk
  management or resilience.
- **A Technology Risk Bulletin on "Generative and Agentic Artificial
  Intelligence: Implications for Technology, Cyber Security, and Operational
  Resilience"** was issued in **July 2026**. It is supervisory guidance rather
  than a new binding guideline: it maps existing obligations (B-13, E-21, B-10,
  with model risk pointed at E-23) onto AI-specific scenarios, and it asks
  institutions to **treat AI outputs as decision inputs, keep human oversight
  for high-impact decisions, and apply approval checkpoints before high-impact
  actions**.
- OSFI's semi-annual risk outlook now treats **frontier AI as a growing source
  of cyber, third-party and reputational risk** while describing the system as
  resilient, and the regulator is reported to be weighing whether Canada's
  financial system needs an **AI safety code** setting a minimum safety level
  across supervised institutions. Commentary also expects more aggressive use of
  administrative monetary penalties in 2026.
- One secondary reading worth checking against the text: E-23 reportedly avoids
  the term "agentic AI" and uses **"autonomous decision making"** and
  **"autonomous re-parametrization"** instead. If accurate, keyword searches for
  "agentic" against Canadian rules will return a false negative — the same
  vocabulary failure that hid Tazama from this KB for three passes.

**Sourcing caveat, stated because it matters for advice.** Everything above is
from law-firm, consultancy and vendor commentary; **OSFI's own pages did not
appear in the results**, and this environment cannot reach many primary hosts
(see the EMEA note below). The dates and the 1 May 2027 effective date are
consistent across independent sources; verify against osfi-bsif.gc.ca before
putting any of it in a client deliverable.

**The consequence is the most useful thing in this section.** The North
American regulatory border now runs straight through model risk, and the two
sides moved in opposite directions in the same year:

| | United States | Canada |
|---|---|---|
| Model-risk instrument | SR 26-2 / OCC Bulletin 2026-13, 17 April 2026 | Guideline E-23, effective 1 May 2027 |
| Generative and agentic AI | **Excluded from scope** | **In scope** — all AI/ML models, including vendor models |
| Agent-specific supervisory text | None | Technology Risk Bulletin, July 2026 |
| Practical effect | No examiner playbook to inherit, no safe harbour | A dated, binding programme with 17 months to run |

A North American client with operations on both sides of the border cannot run
one model-governance programme and call it done — and the Canadian requirement
is the stricter one, so **building to E-23 satisfies both**. That is a concrete,
schedulable, fundable engagement with a date attached, and it is the only one in
North America that has a date at all.

**Opportunity:** adverse-action reason generation that is defensible to an
examiner — the ECOA duty survives even where disparate-impact liability does not.
A 50-state patchwork also makes jurisdiction-aware model governance a sellable
product in itself. And because SR 26-2 and OCC Bulletin 2026-13 (17 April 2026)
put generative and agentic AI **outside** model-risk guidance, there is no
examiner playbook to inherit — a bank that writes its own defensible agent
control framework now is setting the de facto standard rather than complying
with one.

#### Pass 4 (2026-11-22) — the deadline that moved, and the controls the banks wrote

**A market-infrastructure deadline is not a durable fact either.** Pass 2 of
this KB established that rule for *regulatory* dates, after finding its own
headline recommendation built on an EU AI Act date that had been deferred. The
same failure mode has now been measured on a **payments-infrastructure** date,
which generalises the rule beyond regulation:

| Milestone | Status as measured 2026-11-22 |
|---|---|
| SWIFT CBPR+ MT/MX coexistence ends | **Ended 22 November 2025** — a year ago today. Durable, passed, irreversible |
| Fedwire Funds Service ISO 20022 cutover | **Done, 14 July 2025**, single-day cutover |
| Fedwire structured/hybrid postal address release | **Deferred on 27 August 2026 to November 2027** |
| SWIFT SR2026 payment changes (incl. removal of unstructured addresses) | **Deferred 27 August 2026**; no replacement date published as of this pass |

**Many secondary sources still print 14, 16 or 23 November 2026 as live
deadlines — that is, this very week.** They predate the August deferral. A
pitch whose urgency rests on "the deadline is days away" will be corrected by
the client's own payments team.

The durable commercial leg is the opposite one: **coexistence already ended a
year ago**, so institutions are live on ISO 20022 for cross-border payments and
are now in the phase the BIS CPMI brief (April 2026) calls post-migration
*stability, reconciliation and governance* — which is data-quality and
exceptions work, not a cutover project. That is a better-funded and longer
engagement than a deadline scramble, and it does not evaporate when a date
moves.

**Verification note:** `www.frbservices.org` does not resolve in this
environment, so the Fedwire deferral rests on secondary sources that agree with
each other but conflict on the exact 2027 day (22 November 2027 in one, aligned
to Swift's then-planned 23 November 2026 date in another). **Confirm against the
Federal Reserve's own notice before putting a date in a client document.** This
is the second host-level research gap recorded for this KB, after
`bankofengland.co.uk` in pass 3.

**FINOS Common Controls for AI Services** — backed by Citigroup, Morgan Stanley
and Bank of America — is the North American governance artefact this KB had
missed entirely. Full write-up in `verticals/solutions.md`. It matters most here
because **SR 26-2 and OCC Bulletin 2026-13 (17 April 2026) place generative and
agentic AI outside existing model-risk guidance**: there is no examiner playbook
to inherit, and a peer-authored control catalogue is the strongest available
substitute.

**CCAF 2026 (628 institutions, vendors and regulators, 151 jurisdictions)** —
the most rigorous figures available this pass, and they point at operations:
81% adopting AI at some level, 40% advanced, fintechs ahead of incumbents 47% to
30%, **four of the top five use cases back-office**, data privacy the top
perceived risk at 73%, and 76% of large institutions finding AI value hard to
measure. That last number is the one to sell against: **a reconciliation or
screening build has a measurable baseline**, which is precisely what the
institutions say they are missing.


#### Pass 5 (2026-11-22) — the filing plane, and Canada closed with a parser

**The opportunity shape this region offers that no other does: three statutory
filings with permissive open-source libraries already written.**

| Obligation | Who it binds | Library | Licence |
|---|---|---|---|
| Metro 2 consumer credit reporting | every US lender reporting to Equifax / Experian / TransUnion | `moov-io/metro2` (130★), `teamupstart/metro_2` (23★) | Apache-2.0, MIT |
| FinCEN BSA E-Filing — SAR, CTR | every US bank, MSB and broker-dealer | `moov-io/fincen` (36★) | Apache-2.0 |
| Reg E §1005.11 dispute clocks | every US consumer account issuer | `dleonard-data/reg-e-timing` (1★) | MIT |

Metro 2 is the one to lead with. **FCRA accuracy liability attaches to the
contents of that file**, it is produced monthly by every lender, the format is
published, and two independently-written permissive implementations exist in
different languages — which means a differential conformance harness is
available at no cost (see `verticals/solutions.md`). An engagement that offers
a client evidence their bureau file is correct is selling against a liability
they already carry, not against a competitor.

Reg E is the opposite scale and still worth naming: §1005.11 is a set of
**deterministic clocks** — provisional credit, investigation windows — and
`reg-e-timing` expresses them as institution-configurable testable code. One
star. It is a design reference, not a dependency. The legal KB reached the
identical conclusion about court-deadline calculation: *the deadline is the
first thing an agent should be trusted with and the last thing it should
decide, because the rule is arithmetic and the liability is total.*

**Canada — the twice-measured gap, now closed, and the method was wrong not
the search.** Two previous passes searched Canada by region and OSFI by name
and returned effectively nothing. The Canadian asset is `moov-io/cadeft`
(Apache-2.0, 11★, pushed 2026-11-20): a parser for **CPA-005, the 1464-byte
Canadian Payments Association EFT file** that carries every Canadian direct
deposit and pre-authorised debit. At 11 stars it is invisible to any regional
or thematic query. It was found by enumerating an organisation the KB already
cited for seven other repos.

> **Method, generalisable to all twelve KBs:** when a region has returned
> nothing twice, stop querying by region and enumerate the organisations the
> KB already trusts. National payment and filing formats are maintained by
> whoever maintains the other national formats — not by someone who tags a
> repo with the country name.

**Context, all secondary sources, read accordingly.** The Cambridge CCAF 2026
report has regulators well behind industry on AI adoption (only ~20% of
regulators at advanced adoption against 40% of firms). Baker McKenzie expects
deregulation to gain momentum in 2026, led by the US — which, combined with
the SR 26-2 / OCC Bulletin 2026-13 position already recorded above (genAI and
agentic placed *outside* model risk guidance), keeps the conclusion this KB
already drew: **there is no examiner playbook to inherit, so whoever writes a
defensible agent control framework sets the de facto standard.** Industry is
moving on that: Citigroup, Morgan Stanley and Bank of America are reported to
back a *Common Controls for AI Services* initiative aiming at vendor-neutral
controls — reported in trade coverage, **not verified against a primary
source, do not cite to a client without checking.** Bank of America's CashPro
Chat is the most-cited named deployment.


#### Pass 6 (2026-11-25) — the examiner wrote a framework, and the capital-markets plane is closed to open source

**New supervisory artefacts, all 2026, none of them a deadline.**

| Artefact | Date | What it does | Status |
|---|---|---|---|
| SR 26-2 (Fed / OCC / FDIC) | Apr 2026 | Replaced prior model-risk guidance. **Expressly excludes generative and agentic AI** | In force |
| CSBS examination framework | Sep 2026 | Governance, **AI inventories**, three-tier risk classification | Published, examination-focused |
| Treasury sector framework | Feb 2026 | Described as the first federal, sector-specific AI governance toolkit for financial services | Published |
| NAIC model AI bulletin | ongoing | Adopted by **27 states + DC + Puerto Rico**; broader adoption on the Nov 2026 agenda | State-by-state |
| NY DFS cybersecurity rules | in force | Reaches AI through risk assessment and third-party oversight, without naming AI | In force |

The structural fact pass 5 recorded — genAI and agentic AI sit **outside** the
model-risk guidance — is confirmed and the mechanism is now visible: secondary
sources report examiners filling that gap **through direct supervisory
engagement** rather than through published rules. For an engagement that means
there is no examiner manual to inherit and no safe-harbour to point at, but
there *is* an examination framework with named components.

**The deliverable this names itself.** CSBS examines for an **AI inventory**
and a **three-tier risk classification**. Those are artefacts, not postures: a
complete register of AI in use, each item classified, each classification
evidenced. A bank that cannot produce one in an examination has a finding
regardless of how good its models are. This is week-one, defensible-number
work of exactly the shape pass 5 identified as the way to fund the judgement
layer.

**Two dates this KB must NOT build on, and saying so is the point.**

- **Colorado AI Act** — the effective date is *inconsistent across sources*:
  one says 1 Feb 2026, another 30 Jun 2026, a third that it was "slated to
  originally take effect in February 2026". That pattern means it moved, and
  pass 4 of this KB already published a headline recommendation on a date that
  moved. **Verify against the statute before it appears in any client
  material.** Not recorded here as a fact.
- **CFPB Regulation B disparate-impact amendments** — reported final April
  2026 and **under legal challenge**. A credit-model engagement should be
  designed to satisfy the underlying fair-lending obligation, which is not in
  doubt, rather than the amendment's specific text, which is.

**Capital markets: the one plane in NA where the usual advice inverts.**
CAT reporting returns **zero** open-source results; Form PF and N-PORT return
hundreds of results containing no financial filing library at all (see the
false-abundance table in `agents/top.md`). This is not a gap to fill. These are
one-way submissions to a regulator that does not republish the data, and the
reporting layer is sold by the client's existing vendor.

The NA capital-markets opportunity is therefore **beside the submission, not
inside it**: pre-submission reconciliation of the report against the firm's own
books, and post-submission reconciliation of acknowledgements and rejections
back against the trade store. Reportable-accuracy exposure is where the fines
land, and neither side of that is vendor territory.

**One NA-placed permissive asset worth naming:**
`finos/open-reg-tech-us-lcr` (Apache-2.0, 17★) expresses the **US Liquidity
Coverage Ratio as executable code**. Forks (23) exceed stars (17) — the
signature of a reference people adapt rather than import. Use it that way.
#### Pass 7 (2026-11-25) — the insurance supervisor asks for a programme, and the actuarial profession's code is American

**The insurance instrument, and it is an inventory not a threshold.** The
**NAIC Model AI Bulletin** is the operative US framework for insurers. It
expects a **written AI programme** covering governance, risk management,
internal controls and **third-party AI**, for any AI system that makes or
supports a regulated decision. Adoption is state by state and **the counts in
circulation conflict**: 23 states + DC by early 2026 (one source), 25 by July
2026 (another), 27 + DC + Puerto Rico as of 2026-10-08 (a tracker). **None is
confirmed against the NAIC itself.** For a client proposal, the number of
states is the wrong anchor anyway — the deliverable is identical in all of
them.

**Banking, corroborated not re-reported.** OCC Bulletin **2026-54**
(2026-11-04), the first federal **examiner** framework for AI, and OCC
**2026-13** (April 2026), the revised interagency model-risk guidance replacing
SR 11-7 with **generative and agentic AI expressly out of scope**, both
reappeared on an independent research path this pass. Pass 6 recorded them;
this is second-source confirmation, not new intelligence. Treasury's **FS AI
RMF and AI Lexicon** (Feb 2026) remain voluntary and NIST-aligned.

**State legislatures are now the moving part for insurers.** A New Jersey
Assembly committee advanced a bill that would **restrict certain AI uses in
denying homeowners, auto and flood claims** (trade press; bill status not
verified at source). This is the shape to watch in NA: not a federal AI rule,
but **line-of-business-specific limits on automated denial**, state by state.
It pairs with the consumer finding in `intel/trends.md` — only ~5% would accept
an AI claim decision without human review. **Straight-through denial is being
closed off legally and commercially at the same time.**

**NA is where the actuarial code lives, and this is the region's real asset.**
The **Casualty Actuarial Society** (`casact`, 45 repos) is a US professional
body and it maintains the reference loss-reserving implementation —
`casact/chainladder-python`, **MPL-2.0**, 292★, pushed 2026-11-23 — plus
`PCDM`, an open **Property & Casualty Data Model**. `actuarialopensource`
(benchmarks, MIT) is the same community. **So for a US P&C carrier the method
layer is not an import: it is maintained by the body their own actuaries belong
to**, which removes the usual objection that open source has no professional
standing. That is a materially easier conversation than any other plane in this
KB offers, and it should lead a US insurance pitch.

**The licence caveat that must travel with it:** MPL-2.0, not MIT. See Pattern
23 for the wrap-don't-patch posture and the life-vs-P&C procurement fork.

#### Pass 8 (2026-11-25) — the Fed signalled a third instrument, and Canada closed for the third time by not being searched for

**The regulatory picture gains a pending item, not a new deadline.** Pass 6
recorded OCC Bulletin **2026-54** (2026-11-04), the first federal *examiner*
framework for AI, filling the gap that **OCC 2026-13 / SR 26-2 / FIL-15-2026**
(April 2026) left when they replaced SR 11-7 and left generative and agentic AI
outside scope. New this pass, and genuinely additive:

- **The Federal Reserve has announced plans to issue a request for information
  on model risk management as it relates to banks' use of AI.**
- **Vice Chair for Supervision Michelle Bowman has called for a review of
  whether existing AI supervisory guidance is still fit for purpose.**

Both are **secondary-sourced** (law-firm commentary; no primary Fed document
was read this pass) and both are **signals, not obligations** — there is no
date and no requirement. The reason to record them: an RFI is the stage at
which an institution's own control framework can become an *input* to the
rule rather than a response to it. Pass 6's NA recommendation — write the
control framework first, because whoever writes a defensible one sets the de
facto standard — now has a named mechanism to aim at. That is the pitch: the
client's framework, documented, submitted.

**Canada: closed a third time, and a third time not by a regional query.**
Pass 5 closed the twice-measured Canada gap with `moov-io/cadeft` (Apache-2.0,
11★, CPA-005 parser), found by enumerating an org the KB already cited. This
pass adds the statistical side:

| Asset | Repo | Licence (verified) | ★ | Push |
|---|---|---|---|---|
| Statistics Canada, 7,000+ series | https://github.com/Aryan-Jhaveri/mcp-statcan | MIT (20 lines) | 8 | 2026-11-06 |
| 40+ US government data APIs | https://github.com/lzinga/us-gov-open-data-mcp | MIT (20 lines) | 113 | 2026-11-02 |
| FRED (Federal Reserve Economic Data) | https://github.com/stefanoamorelli/fred-mcp-server | **AGPL-3.0** (660 lines) | 135 | 2026-08-22 |

`mcp-statcan` was **not** found by searching for Canada. It surfaced from a
census of `mcp sdmx` — a query naming a format and a protocol, with no country
in it. **Pass 5's rule now holds three times: when a region has returned
nothing, stop querying the region.** Census the format, the protocol or the
organisation instead. A national statistical client is built by someone
interested in statistics, not by someone tagging their repo with a country.

**The licence split matters here more than elsewhere**, because FRED is the
series set a US engagement reaches for first and **`fred-mcp-server` is
AGPL-3.0**. The permissive route to the same data is
`lzinga/us-gov-open-data-mcp` (MIT) or a direct client; see Pattern 27.

**NA statistical gap, measured and left open:** no permissive MCP server or
SDMX client surfaced for the **Federal Reserve Board's own** data services
(H.15, Z.1) distinct from FRED, nor for **OSFI** or the **Bank of Canada**.
Searched via `mcp fred`, `mcp sdmx` and `sdmx`; not found. Stated as an
informed gap.


#### Pass 9 (2026-11-25) — the one plane where the examiner already has a manual

**The regulatory position, re-measured and extended.** SR 26-2 / OCC Bulletin
2026-13 (**2026-04-17**) superseded SR 11-7 and OCC Bulletin 2011-12 as US
bank model-risk guidance. Secondary reporting is consistent that **generative
and agentic AI fall outside its scope**, that examiners are closing the gap
through direct supervisory engagement — pressing institutions on use-case risk
mapping, human-oversight protocols and vendor controls — and that the agencies
intend to issue a **request for information** on model risk management as it
relates to AI. One source dates a generative-AI clarification to May 2026 and
ties it to a Governor Bowman speech on 1 May. *All secondary; not verified
against the Federal Reserve or OCC primary documents.*

**New this pass, and it matters for vendor-dependent architectures:** a
**proposed replacement for the 2023 interagency third-party risk guidance,
explicitly covering AI vendors and model providers, was published in September
2026** (per a compliance-tracker source). An engagement that places a
third-party model or hosted agent inside a bank's process should assume this
is the instrument it will be assessed against, and should produce vendor
documentation accordingly. *Secondary source; the proposal text was not read.*

Also recorded from this pass's sources, all secondary: the FSOC created a
**standing interagency AI working group** rather than issuing its own AI rules;
enforcement to date has run through existing authorities — OCC supervisory
findings, CFPB adverse-action and explainability actions, and SEC
"AI-washing" cases; ECOA/Regulation B remains in force, with its disparate-impact
amendments **under legal challenge**; and there is still **no federal
AI-specific statute** for financial services, with none imminent.

**The opportunity this creates, and it inverts pass 8's framing.** Pass 8
recorded the genAI carve-out as a gap: *no examiner's manual to inherit.* That
is true for agentic workflows and **false for the plane this pass opened.** A
valuation, XVA or capital model built on QuantLib (BSD-3) or ORE (Modified BSD)
is squarely **inside** model-risk scope — it is precisely what SR 11-7 was
written for and what SR 26-2 continues to cover. So the valuation plane is the
one place in US financial services where an AI-adjacent engagement arrives with
a **mature supervisory vocabulary already in place**: model inventory,
development documentation, independent validation, outcomes analysis,
benchmarking against a challenger.

**Sequencing recommendation for a North American bank.** The second line of
defence has no accepted framework for an agentic workflow and a well-worn one
for a valuation model. Start in the valuation plane: it can be reviewed under
guidance that already exists, and the artefacts it produces — differential
benchmarking against an independent implementation, documented challenger
models, reproducible regression suites — are **the same artefacts the agentic
work will need later and cannot yet justify on its own.** See Pattern 28.

**The mortgage plane is an informed gap, and it is the US-specific one.**
MISMO is the published, multi-party US mortgage data standard, and there is
**no permissive library for it**: `mismo in:name` returns 363 results that are
almost entirely collisions (`mismo` is Spanish for "same"), and the only
mortgage-relevant repositories are `matmill5/MISMO` (**AGPL-3.0**, 5★) and a
creation tool dead since **2021-01-03**. This KB has overturned three apparent
gaps by changing vocabulary; **this one survived the correction.** For a US
mortgage engagement, the format layer is not free here — it is either copyleft
or build, which is the opposite of the Metro 2 and FinCEN position recorded in
pass 5.

**CBDC: permissive, central-bank-authored, abandoned.** `mit-dci/opencbdc-tx`
(MIT at `COPYING`, 931★) is Project Hamilton's retail CBDC transaction
processor, co-copyright *MIT Digital Currency Initiative and the Federal
Reserve*. **No push since 2025-03-20**, and the whole `mit-dci` organisation is
dormant. Reference architecture for an instant-settlement conversation; not a
dependency.

#### Sustainable finance and climate risk — pass 10 (2026-11-28)

**Regulatory posture: the only region retreating on both the issuer axis and
the prudential axis. There is currently no federal climate duty to sell
against.**

- **Bank climate principles: rescinded, documented in the Federal Register.** The OCC withdrew its participation **31-Mar-2025** (Acting Comptroller Hood calling the principles "overly burdensome and duplicative"). The Fed, FDIC and OCC announced joint rescission **16-Oct-2025**, published **18-Nov-2025 at 90 FR 51756**. The principles had applied to institutions above **$100B** consolidated assets and never to community banks. The agencies' stated rationale: existing safety-and-soundness standards already require effective risk management. The notice adds that neither the principles nor their rescission requires or prohibits consideration of any particular risk. Governor Barr dissented publicly.
- **The Fed left the NGFS** some months before the joint rescission.
- **SEC climate rule: rescission proposed, not final.** The Commission proposed rescinding the climate disclosure rules **29-May-2026**, with a final vote expected late 2026 or early 2027. **Conflict recorded, not reconciled:** one secondary source states flatly that the rule was rescinded in 2026. There are no active compliance dates either way.
- **California SB 253 is the live obligation.** CARB adopted its initial regulation **26-Feb-2026** and deferred the first deadline from 10-Aug-2026 to **10-Nov-2026** (Scope 1 and 2 first; Scope 3 from 2027 on FY2026 data). Older pages still showing 10-Aug-2026 are superseded.
- **California SB 261 is enjoined.** The Ninth Circuit issued a temporary injunction **18-Nov-2025** barring enforcement; CARB has said it will not enforce until it is lifted. A claimed **9-Nov-2026** ruling allowing Scope 1–2 enforcement while blocking Scope 3 and SB 261 appeared in exactly one source and **could not be corroborated** — flagged, not carried.

**What to sell here, given no duty.** The NA driver is **transmitted demand**,
not domestic rule: a US bank lending to EU corporates, or funded by EU/APAC
institutions, inherits EBA Pillar 3 and ISSB data requests through its
counterparties. Combined with California SB 253's live 10-Nov-2026 deadline,
the billable artefact is a **counterparty-data inventory** — which obligations
reach this client through whose balance sheet — not a compliance programme
against a federal deadline that no longer exists.

**Supply note:** `bloomberg/climate-credit-risk` (Apache-2.0, 3★,
pushed 2026-02-02) is NA-origin and is a vendor publishing *method*
permissively — assessing climate risks of a large credit portfolio. It is the
only NA-origin permissive asset found in this plane.


#### Pass 11 (2026-11-29) — open finance: the mandate was struck down, and that is the whole NA story

**The measurement.** The North American open-finance standard body, FDX
(Financial Data Exchange), has **no GitHub presence at all.** Two independent
channels: `fdx financial data exchange in:name` → `total_count: 0`;
`org:FDX-API` and `org:FinancialDataExchange` → HTTP 422 (*"the listed users
and repositories cannot be searched either because the resources do not exist
or you do not have permission to view them"*). Pass 7's **membership clause**
— the spec must be readable without paying to join — classifies this plane in
NA without further search.

**Why, and it is not inertia.** The statutory route receded during 2026.
CFPB Section 1033 (the personal-financial-data rule that would have forced
bank API access) is **enjoined**: a federal district court in Kentucky stayed
the tiered compliance dates, enforcement has been barred since late 2025, and
the **1 April 2026 compliance date for the largest institutions passed without
legal effect**. A revised proposal reached White House review around August
2026. Reported, from several secondary sources, that the rewrite would reverse
the original prohibition on banks charging for data access — **single-source,
do not quote to a client.**

**Consequence for supply, measured not assumed.** With no mandate, access is
commercial, and the only permissive NA asset in this plane is published by the
dominant *aggregator* rather than by a standards body:
`plaid/ai-coding-toolkit` (MIT byte-verified, 21 L / 1,087 B, 35★, last commit
2026-10-15). Read its scope precisely before pitching it: it is **developer
tooling** — local MCP tools for mock-data generation and documentation search,
plus product guides. It is not account access, and it does not reduce the
Plaid dependency; it accelerates building against it.

**The NA opportunity, stated as it actually is.** Sell *integration velocity
and governance* on a commercial aggregator, not standard-based independence.
There is no permissive NA substrate to build independence on, and this KB now
knows the reason: the oracle is publishable, but nobody is under orders to
publish it. Watch for the 1033 re-proposal's comment period — if a rewritten
rule lands with a conformance obligation, the NA column of the licence table
in `repos/foundations.md` changes within a year.

**Verify before quoting:** the Kentucky docket and the CFPB's own Federal
Register notices. Every 1033 fact above is secondary; sources conflict on
whether the stay dates from 29 October or November 2025, and on whether the
rule is "in force but unenforceable" or not in force.

#### Post-default collections — North America (2026-11-29, pass 12)

**The instrument is mechanical, and it is a counter.** Regulation F (12 CFR Part
1006) presumes a violation where a collector places **more than seven calls in
seven consecutive days about a particular debt**, and where a call is placed
**within seven days after a conversation about that debt**. Both are rebuttable
presumptions, and both are stated *per debt* and *for telephone calls*
specifically. §1006.100 requires records evidencing compliance to be retained
from the start of collection activity **until three years after the last
activity**.

**Why that is an architectural fact and not a compliance footnote.** A per-debt,
cross-channel counter cannot be implemented inside a dialler, a CRM or an agent
in isolation — if contact state is not shared across voice, SMS, email and chat,
**the cap is breached by construction.** This is the single most testable
requirement on the plane in any region. See P35.

**The supervisor publishes its own artefacts, and nobody in this KB had looked.**
`org:cfpb` is 321 repositories, CC0-1.0 throughout (N83). Directly usable here:
`cfpb/debt-collection-files` (the **model validation notice** itself — the Reg F
disclosure, published by the agency that mandates it), `cfpb/proxy-methodology`
(the BISG proxy for fair-lending analysis — a **regulator-published oracle**),
`cfpb/amortize`, and `cfpb/hmda-platform` (the submission backend).

**🔴 The calibration that the extended search produced, and it cuts against the
pitch.** **No CFPB enforcement action against AI in debt collection was found.**
The regulatory legs for this region returned, almost exclusively, vendors of
collections-compliance software. The following are therefore **recorded and NOT
adopted**:

| Claim | Source class | Status |
|---|---|---|
| "The CFPB has stated clearly there is no technology carve-out" | Vendor blog | **Not adopted** — no primary source located |
| The CFPB "expects firms to explain why an AI system made a specific decision", covering segmentation, contact treatment and settlement offers | Vendor blog | **Not adopted** — this is a vendor's reading, not agency text |
| An NYC 3-in-7 call cap commencing September 2026 | Vendor blog | **Not adopted** — unconfirmed |

**Opportunity.** Sell the **contact-state ledger and its evidence trail** (P35),
not a collections model. The retention period is statutory, the cap is
arithmetic, and the artefact is testable before anyone trusts it — which is the
posture this KB has found sells in NA on every plane where governance leads.
Build the fair-lending test on `cfpb/proxy-methodology` so the oracle is the
supervisor's own (P37).

#### Retirement income & decumulation — North America (2026-11-30, pass 13)

**The dated obligation: SECURE 2.0's Roth catch-up mandate took effect
1 January 2026, and strict enforcement begins 1 January 2027.** 2026 is an
explicit **good-faith compliance** transition year, with IRS final regulations
applying from 2027. One month of that transition remains.

| Item | Detail | Status |
|---|---|---|
| Roth catch-up mandate | High earners' catch-up contributions must be Roth | **In force 1 Jan 2026**; good-faith compliance through 2026; **strict enforcement 1 Jan 2027** |
| Wage threshold | $145,000 statutory, indexed. Sources give **$150,000 for 2026** (on 2025 wages) and **$155,000 for 2027** (on 2026 wages) | ⚠️ **Figures conflict across advisory sources — verify against the IRS indexed limits before use** |
| Plan-design trap | A plan with **no Roth option** can block affected participants from making **any** catch-up contribution | Reported consistently; a real remediation driver |
| Mandatory auto-enrolment | New 401(k)/403(b) plans established after 29 Dec 2022; auto-escalation **1%/yr to ≥10%, ≤15%** | In force since 1 Jan 2025; pre-existing plans grandfathered |
| RMD change | Roth sources excluded from RMD calculations | **From 1 Jan 2027** |

⚠️ **Sourcing caution, and it is the same contamination N88 measured:** the
US retirement-rules record returned **almost entirely advisory, payroll-vendor
and lender blogs** (`humaninterest.com`, `papertrails.com`, `bluewavehr.com`,
`moorecolson.com`, `clearvaluelending.com`, `beancount.io`, `myretiremetrics.com`,
`cpavalidated.com`). They disagree on thresholds. **The IRS final regulations and
the indexed limits are the only authority; everything above is labelled
accordingly.**

##### Supply — the region's asset is a public-domain macro model, not a product

North America holds the plane's most valuable permissive artefacts, and **three
of the four are invisible to an SPDX licence filter**:

| Artefact | Licence | ★ | Note |
|---|---|---|---|
| `PSLmodels/Tax-Calculator` | **CC0** (1,299 B prose) | **324** | API reports `NOASSERTION`. Federal income + **payroll/Social Security contribution base** microsimulation |
| `PSLmodels/OG-Core` + `OG-USA` | **CC0** (7,047 B) | 87 + 32 | Overlapping-generations GE — the standard apparatus for **Social Security reform analysis** |
| `wichtounet/swr-calculator` | **MIT** | 74 | Safe-withdrawal-rate engine, C++ — highest-starred genuinely on-plane artefact found anywhere |
| `JoeRegnier/retiree-plan` | **MIT** | 19 | **Canada.** Self-hosted, explicitly built to match advisor-gated commercial software |
| `dma9527/irs-taxpayer-mcp` | **MIT** | 15 | 45 MCP tools, deterministic, **"never calls a model"** |
| `codeforboston/anypia-js` | **CC0** | 5 | Third-party JS port of SSA's ANYPIA benefit calculator. Stale 2021 |
| `engineerinvestor/monteplan` · `Beliavsky/RetirementSpending` · `dcaddick/retirement-simulator` | Apache-2.0 / **Unlicense** / Apache-2.0 | 5 / 3 / 3 | Decumulation simulators, all small |

**🔴 The supervisor's org was enumerated and it has no pension software in it.**
Per pass 12's rule, `org:SSAgov` was enumerated: **11 repositories**, top repo
`ANDI` at **410★** — **a web accessibility / Section 508 testing tool** — plus a
prototyping kit, VS Code snippet extensions and a MongoDB wrapper. **Zero benefit
calculation.** SSA's actual calculator (ANYPIA) is published as a **download from
ssa.gov, not as a GitHub repository**. See `repos/trending.md` for why this is a
predictable result rather than a surprise.

##### Opportunity

1. **Roth catch-up remediation, with one month of transition left and a hard
   1 Jan 2027 enforcement date.** Deterministic, statute-fixed, testable —
   exactly the computation class **P38** is built for. The plan-design trap (no
   Roth option ⇒ no catch-up at all) makes this a remediation engagement, not an
   advisory one.
2. **Reform-impact analysis on CC0 assets.** `OG-USA` + `Tax-Calculator` let a
   studio answer "what does this contribution or benefit change do to the
   system" with **no licence obligations whatsoever** and a 324★/87★ provenance.
   This is the strongest adopt-not-build position on the plane.
3. **Canada is served by one 19★ volunteer project.** `retiree-plan`'s own
   framing — individual investors lack access to advisor-gated planning depth —
   is a market statement. Canada has no CC0 equivalent of `OG-USA` and
   `policyengine-canada` is AGPL-3.0.


#### Catastrophe & nat-peril risk modelling — North America

🔴 **The opportunity is a publicly owned cat model, and it is at RFP stage
right now.** California's **SB 429 (2025)** created a state-owned, open wildfire
catastrophe model. An **October 2026 grant funds the start of development, not a
finished model**, and on the reported trajectory nothing reaches a rate filing
before the early 2030s. This is the single most consequential open-source
opportunity this KB has found in North America on any plane: a US state needs a
cat model built in the open, with provenance an insurer can file, and there is
**no vendor whose business model is building one openly**.

**The regulatory frame is unusually concrete** — see trend 34 on why this plane
researches well:

| Instrument | Content | Date |
|---|---|---|
| 10 CCR **§2644.4.5** | First legal basis in California history for using catastrophe-model output in a residential property rate filing | Effective **2 January 2025** |
| 10 CCR **§2644.4.8** | The insurer's written commitment to write coverage in CDI-designated wildfire-distressed ZIP codes, as the condition of using a model | In force |
| §2644.4.5(f) | **The burden of showing the model qualifies sits with the insurer**, not the model's author | In force |
| Mitigation credit | Models must credit wildfire mitigation at **property, community and landscape** level | In force |
| **SB 429 (2025)** | Creates a state-owned public wildfire model; Oct 2026 grant begins development | 2025 → RFP 2026 |
| SB 254 | CDI contribution to a Natural Catastrophe Resiliency Study | 2026 |

**Three models cleared CDI pre-application review in 2025, none of them open
source:** Verisk's Wildfire Model for the United States (**24 July**), Karen
Clark & Company's US Wildfire Reference Model v3.0 (**1 August**), and Moody's
Analytics' North America Wildfire Model v2.0 (**4 August**).

⚠️ **Labelled as contested:** the "85% of statewide market share in
wildfire-distressed ZIP codes" threshold is reported by one secondary source and
**contradicted by another**, which answers "no" to whether every insurer must
meet it. Do not quote a number here without reading 10 CCR §2644.4.8 directly.
⚠️ **Trade-press, not verified:** the California FAIR Plan's April 2026 filing
reportedly requested 35.8% and was granted 29%, with territory movements from
−78% in parts of the Central Valley to above +300% in the highest-hazard Sonoma
and Sierra Nevada zones.

**Where Globant fits.** The certified-model market is closed to open source, but
the **provenance apparatus** around a public model is not, and a public model
cannot buy it from a vendor. **P43** is built for exactly this filing regime.
The near-term, fundable version is narrower: OED-conformant exposure preparation
(**P41**) for carriers who must now justify model inputs under §2644.4.5(f).

**Measured gap:** no US federal or state agency publishes an open catastrophe
model today. Unlike pass 12's finding that a federal *supervisor* publishes 321
repositories (`org:cfpb`), **the cat-model supervisors publish regulation and
certifications, not code** — so the "enumerate the supervisor's org" rule found
nothing here, and that absence is itself the reason SB 429 exists.
#### Trade documents & electronic transferable records — North America (2026-12-01, pass 15)

**The legal position: there is none, and the reform that made the headlines
does not apply.** The United States has no MLETR adoption. The 2026
development widely reported as opening US digital trade finance is **UCC
Article 12**, effective in New York on **3 June 2026** under S.B. 10075
(signed 5 December 2025). Article 12 governs *controllable electronic records*
and, per the commentary located, **expressly excludes electronic trade
documents** — electronic bills of lading and electronic promissory notes —
which continue to be governed primarily under **UCC Article 7** (documents of
title).

A 2026 trade-press headline reads *"The US opens its doors to digital trade
finance with Article 12."* For this plane that is misleading, and an
engagement scoped from it would build against a statute that does not cover
the document. Flagged because the error is one a client is likely to arrive
holding.

**Disputed, printed rather than resolved.** State adoption counts for the 2022
UCC amendments conflict: one low-reliability source names New York, Nebraska,
Iowa, New Hampshire and Indiana as confirmed; another claims "more than 30
other states", which appears to conflate the broader 2022 amendment package
with Article 12 specifically. A ULC legislative report is cited as last
updated **8 June 2026**. No state was found to have enacted MLETR-based eBL
legislation.

**What is actually running.** The bank-side document-checking tier is live and
proprietary: HSBC built *Smart Checking* in-house; JPMorgan and Lloyds use
Cleareye. J.P. Morgan Payments is reported to have brought the electronic bill
of exchange to the US (via Enigio). Evident's AI Index ranks JPMorganChase,
Capital One and Royal Bank of Canada as the three leading banks on AI
adoption.

**Opportunities — North America**

1. **The choice-of-law layer, and it is the region-specific sale.** Because US
   law does not make an eBL a document of title, US parties transact on
   digital-trade corridors under **English or Singapore law** instead. The
   deliverable is a document-set builder that records, per transaction, which
   law governs the instrument and whether the chosen law supports the transfer
   being attempted — then refuses the combinations that do not work. Nothing
   open source does this; see Pattern 46.
2. **Documentary examination, sold as operations rather than compliance.**
   With no statutory duty, the NA business case is cost and cycle time on LC
   checking, where the open agent cluster (six permissive repos, see
   `agents/top.md`) is genuinely usable and the incumbents are three named
   vendors. The buyer is operations, not legal.
3. **Article 7 / Article 12 boundary advisory as a wedge.** The exclusion above
   is poorly understood and cheap to establish authoritatively. A short
   engagement that maps a client's instruments onto the correct article is a
   credible entry to a larger build.

**Declared gap.** Canadian and Mexican positions on electronic transferable
records were **not located**; the sources retrieved for this region are
US-centric. Mexico appears in this KB's LATAM section on AI-fintech adoption
but nothing was found on its trade-documents law. This is an informed gap, not
coverage.

#### Market-abuse surveillance — North America (2026-12-02, pass 16)

**The dated item.** Secondary reporting: the SEC proposed on **20 Nov 2026**
(Federal Register **24 Nov 2026**; release 2026-117) to **rescind Rule 613**
and the CAT NMS Plan and adopt **Rule 17a-26**, moving Consolidated Audit
Trail reporting from an SRO-run plan to a **direct Commission obligation** on
broker-dealers, with substantially the same data. FINRA's Rule 6800 series
would be rescinded later, once historical CAT cost collection completes.
Two operational deltas: clock-synchronisation log retention **5 years → 3
years**, and the CAT NMS Plan's **5% maximum error rate** has **no counterpart**
in the proposed rule. **The proposal is not final** — Rule 613 and the 6800
series govern today.

**Correction to this KB, recorded rather than overwritten.** Pass 6 of this
file stated that *"CAT reporting returns zero open-source results."* Searching
the **format name** — `Consolidated Audit Trail` — rather than the system
phrase surfaced three repositories: `markuskimius/catviewer` (GPL-2.0, 17,984 B
`edaef632cbb6`), `jcape/cat-refdata` (**no licence file**) and `gmvq/CAT`
(MIT, 1,061 B `bb941763792c`). All three are at **zero stars**. Pass 6's
substance holds — three zero-star repos are not an ecosystem — but "zero
results" was literally wrong, and the instrument rule that corrected it is
legal pass 21's: **search the format, not the system.**

**Market map.**

| Layer | Who owns it | Open source |
|---|---|---|
| Detection + case management | Nasdaq SMARTS, NICE Actimize, Eventus, Steeleye | None found |
| CAT submission | Incumbent reporting vendors | Three zero-star repos |
| Order-book reconstruction | — | **Abundant, permissive** (MIT, 1,392★ / 315★ / 224★) |

**The opportunity.** Pass 6's standing conclusion for NA capital markets is
confirmed on this plane and now has a date attached: the work is **beside the
submission, not inside it**. A dual-regime reconciliation harness
(Pattern 48) is fundable precisely *because* the rule is moving — the firm must
be able to assert accuracy under Rule 613 today and 17a-26 if adopted, and the
data is the same under both. Clock-sync evidence is the one requirement whose
retention actually changes, so it is the one to isolate first.

**What not to sell.** Detection. The client has a vendor, the vendor's
thresholds are the product, and no NA engagement should put a threshold from a
zero-star repository in front of an examiner.


#### Cross-border tax information reporting (AEOI) — North America (2026-12-02, pass 17)

**Two countries, and the United States is the one jurisdiction on this plane
that stands outside the multilateral standard.**

**United States — the unilateral regime, plus a brand-new domestic return.**
FATCA (IRC ch. 4) is a US statute enforced by **30% withholding** and operated
through bilateral IGAs and the **IDES** gateway. The US is **not a CRS
participant**; its CARF commitment is for first exchanges **by 2029**, the
latest of the committed groups, and reporting on it is a **political
commitment rather than enacted law**. The live domestic instrument is
**Form 1099-DA** under **IRC §6045** as amended by the Infrastructure
Investment and Jobs Act: required for digital-asset transactions on or after
**1 January 2025**, with **cost-basis** reporting for assets acquired and held
at the same broker from **1 January 2026**. The IRS has published penalty
relief for good-faith 2025 filers, and **Notice 2026-20** extends temporary
relief on the adequate-identification rules through **31 December 2026**.

**The licensing finding that places the opportunity.** The IRS publishes its
*own* FATCA preparation tool — `IRSgov/IDES-Data-Preparation-Java` and
`-Dot-Net` — under an explicit **CC0 1.0 Universal** dedication (6,555 B sha
`36ffd9dc085d`, byte-identical across the two). Legal pass 22 recorded the US
EPA's chain-of-custody tool as live with **no licence file at all**, insisting
that 17 U.S.C. §105 is not a grant. **Same government, opposite practice.** The
IRS tool is a worldwide-safe starting point; the EPA's is not. Do not
generalise from "US federal".

**Opportunity, North America.** (1) A **1099-DA basis-tracking and
reconciliation** service for brokers: the 1 January 2026 basis rule is the
operationally hard part, it is **not retroactive** (only assets acquired and
held at that broker count), and the relief notices expire. (2) A **FATCA
pipeline modernisation** around the CC0 IRS tool, which is adoptable without
reciprocity — the strongest permissive foundation found on this plane in any
region. (3) **Canada** has committed to first CARF exchanges in the **2027**
group, so Canadian CASPs face the near deadline while their US counterparts do
not until 2029 — a **cross-border asymmetry inside one market**, and the most
concrete NA engagement shape here: a group operating in both countries needs
two different filings on the same customer base.

**Declared gap for this region.** No open-source tooling for **1099-DA** was
located, and none for CARF. Searched; empty.
#### Depositor-file readiness & deposit insurance determination — North America (2026-12-02, pass 18)

**Two neighbours, two legal objects — and the US is mid-rewrite.** This
reproduces on a banking plane the NA pattern this KB first recorded on the
legal plane: adjacent jurisdictions regulating different objects over the same
fact.

**United States — the computation is moving to the regulator.** Today, FDIC
**12 CFR Part 370** makes the *bank* compute the answer: covered institutions
(**≥ 2 million deposit accounts**) must calculate insured and uninsured amounts
by ownership right and capacity, and emit **four linked pipe-delimited ASCII
tables** with the unique identifier present in all four, plus an Appendix C
credit-balance file, supporting **multiple sequential submissions with
iterative recalculation** as depositor information arrives. The FDIC's
**Information Technology Functional Guide v3.0** is the implementation
reference.

The **proposed rule published in the Federal Register on 4 November 2026**
(doc 2026-22495) would replace that: the **FDIC calculates coverage on its own
systems**, and the bank supplies **26 required data fields** plus the ability to
place and release **provisional holds** restricting account access while the
determination runs. New tier: **"larger covered institution" = ≥ $2 billion in
deposits AND ≥ 2 million deposit accounts**. **Comments close 4 January 2027.**
If finalised as proposed: **6 months** for data fields, **18 months** for
provisional holds. **21 of the 26 fields are already required** in Part 370
output files; the remaining five come from existing § 360.9 and the 2008 rule.
FDIC estimates a net increase of 1,853 annual paperwork burden hours.

**And the window almost nobody has priced in:** the FDIC Board **waived Part 370
annual certification and reporting requirements through 31 December 2027.** The
attestation duty is lifted while the recordkeeping duty continues and its
successor is drafted. *Verify against FDIC board materials — this came from
secondary legal reporting.*

**Canada — the by-law prescribes the data, not the answer.** The **CDIC Data and
System Requirements By-law** requires members to identify, capture, organise and
produce deposit liability data so CDIC can resolve a failure, in defined tables
(**0130 Deposit Account Data**, **0237 Trust Account Type**), per **DSR v3.1
Rev 1**. CDIC tests annually, and the test artefact is specific: a
**de-identified (masked) full production data extract**, compressed and
encrypted, submitted over **SFTP**, with a re-extract demanded if it fails.
By-law amended 2019 (SOR/2019-187), which removed the incorporation-by-reference
of Data Requirements. A CDIC Q&A states there are **no retention requirements**
in the by-law.

**The opportunity, and it has a date on it.** A US bank building to Part 370 as
it stands today is building to a rule under active replacement. The engagement
is a **readiness programme aimed at the 26-field target state**, run during the
certification waiver — which is precisely when a bank can remediate without a
certification gun to its head. Pitch: *field completeness and provisional-hold
capability, not a determination engine* — the determination is moving out of the
bank. For cross-border groups, note that the US target model converges on
Canada's, so one data programme can serve both; today's rules do not converge,
so a current-state product cannot. Build with Pattern 56/57
(`repos/foundations.md` stack); there is **no open-source or vendor product that
implements either regime** — the platform tier on this plane is proprietary and
UK/South-Africa-centric (`verticals/solutions.md`).

**Measured gap, NA:** no open-source implementation of Part 370 output files or
CDIC DSR tables exists under any licence. Searched this pass and empty.


#### Dormant accounts & unclaimed property — North America (2026-12-02, pass 19)

**N91 — The United States: a holder obligation whose counterparty has budgeted
the proceeds.** Unclaimed property in the US is **escheat**: after a dormancy
period the holder transfers the balance to a **state** treasury, the owner's
claim survives indefinitely, and the state spends the float in the meantime.
The uniform text is the ULC's **Revised Uniform Unclaimed Property Act (RUUPA,
finalised 2016)**, the fourth iteration of a uniform act — but adoption is
partial and **deliberately non-uniform**: one practitioner survey counts ~13
jurisdictions having adopted a version, with dormancy periods, triggers,
owner-notification duties and reporting requirements commonly modified, and
notes the push for full adoption has declined in recent years. Illinois' code
states outright that it is not identical to the ULC version. Maine amended its
RUUPA-based provisions in April 2026, and digital assets are being handled by
state-by-state legislation because RUUPA left a gap.

**The reporting artefact is a fixed-width file and it is stable:** all 50 states
have used the **NAUPA standard electronic file format since 2004**, and
**NAUPA II** is the version in production. See `intel/trends.md` T114 for the
NAUPA III transition, which is this region's dated opportunity.

**N92 — Delaware is the economic engine, and the numbers are specific.**
Unclaimed property is the **third-largest source of Delaware state revenue**.
In the FY2027 budget package the Office of Management and Budget proposed
raising the **statutory cap on unclaimed-property revenue available for
spending from US$554m to US$614m** (≈US$60m more); the June 2026 DEFAC forecast
expects roughly **US$554m in gross collections in FY2027** and about the same in
FY2028; and the bond bill relies on a **one-time US$328m appropriation** from
the escheat special fund. A proposed **US$65.8m** of escheat-backed special
funds for retiree health benefits drew objections because state code is reported
to permit escheat funds only for education and employee benefits. Its share of
the state budget is given as **3-5%** by one economist and **~7%** by another
tracker; the sources do not reconcile and both figures are recorded with that
caveat.

**Why a services company should care about a state budget line:** a compliance
obligation whose counterparty has *appropriated* the money is an obligation that
gets audited, and Delaware's audit practice is the reason the US holder-side
market exists at all.

**N93 — The litigation is the opportunity, because of which claim survived.**
*Knellinger v. Young* (10th Cir., No. 23-1018, 11 April 2025) revived takings
claims against Colorado's program and held that **owners need not exhaust
administrative claims** before suing under the Takings Clause. On remand, the
District of Colorado (**February 2026**) dismissed the **Takings claim under the
Eleventh Amendment** — money damages being the "functional equivalent of
impermissible retrospective relief" — while allowing the claim that officials
**failed to follow the statutory notification process** to proceed. A footnote
acknowledged but did not decide whether a state may defeat a takings claim by
characterising itself as holding property "in trust". A separate 2024 suit
challenges Delaware's revenue practice.

**The opportunity, stated as a product:** the surviving legal theory is about
**notice**, and notice is software. Nobody sells proof that the owner search and
the statutory notice were performed correctly — see Pattern 60. This applies to
both sides: holders defending an audit, and administrators defending a program.

**N94 — Canada: central-bank custody, with the term set by the size of the
balance.** Federally regulated institutions must transfer balances unused for
**10 years** to the **Bank of Canada**, after attempting to contact the owner.
The Bank then holds balances **under C$1,000 for 30 years** and balances of
**C$1,000 or more for 100 years**. The register is publicly searchable by name
at `unclaimedproperties.bankofcanada.ca`. Reported holdings: **C$1.60bn across
roughly 3.6 million accounts as at 31 December 2025**.

⚠️ **Conflicting figure, recorded as such:** an April 2026 guide puts the total
at "over C$900m across more than 2.4 million accounts". The two cannot both be
current; the C$1.60bn/3.6m figure is cited by two independent secondary sources
and is the one used here, but **neither was confirmed against the Bank of
Canada's own page**. A reported change of the small-balance threshold from C$500
to C$1,000 **could not be verified against the Bank Act**.

**Opportunity, NA.** Two distinct buyers. (1) **Holders** — banks, insurers,
transfer agents, and any corporate with unclaimed payroll or AP — needing the
Pattern 60 evidence pack and the Pattern 61 NAUPA II→III harness. The US is the
only jurisdiction on this plane with a tooling market at all, and the open-source
supply is **six unlicensed repositories** (`agents/top.md`), so there is no
incumbent open alternative to displace. (2) **Administrators** — states and the
Bank of Canada — whose exposure after *Knellinger* is procedural: notification
evidence, not valuation.

#### Pass 20 (2026-12-04) — APP-scam reimbursement: the region with no duty at all

**There is no statutory reimbursement right for an authorised scam payment in
the United States.** Reg E (12 CFR 1005.11) governs *unauthorised* transfers;
where the consumer initiated the payment themselves, even under false
pretences, the transfer is authorised within the statutory definition and no
federal reimbursement obligation attaches. That single sentence defines the
whole regional opportunity.

**What stands in its place is voluntary and narrow.** The Zelle network requires
participating institutions to reimburse confirmed fraud after investigation, and
to reimburse certain qualifying **imposter** scams where the customer authorised
the payment. Purchase and marketplace scams are reported to fall outside that
policy.

**The enforcement picture is litigation, not rulemaking.** The CFPB's
December 2024 action over Zelle was **dropped in March 2025**. A separate New
York Attorney General suit is reported to be proceeding (a figure of about
$1bn circulates) and was still in the courts as of mid-2026.
⚠️ These are secondary sources; the status should be checked before any
deliverable cites the litigation.

**Opportunity, and it is not compliance implementation.** With no duty to
implement, a US engagement on this plane is one of three things:

1. **Exposure modelling against a counterfactual duty** — what would a UK-style
   50:50 split cost this institution on its actual push-payment volume? Pattern
   63's regime descriptor with `statutory_share: 0` for the live case and the UK
   coefficients for the scenario is exactly the shape.
2. **Voluntary-scheme evidence** — proving the network policy was applied
   consistently, which is a conduct-risk artefact rather than a regulatory one.
3. **Interdiction**, which is where the money already is, and which the
   regulatory vacuum does not change.

**Declared gaps for North America on this plane.** **Canada was not placed.** No
OSFI or FCAC scam-reimbursement instrument was located, and the question was
asked. Recorded as a limit of this pass's sourcing, not as an absence of
Canadian law. Nothing located for Mexico here either — Mexico is treated under
LATAM below.
#### Sharia-compliance plane (pass 21, 2026-12-04) — North America: no charter, no code, and the weakest evidence base of the four regions

**Structure, and it is the whole story.** The United States has **no dedicated
legal charter for Islamic banking.** Sharia-compliant products are delivered
through conventional vehicles: FDIC-insured banks running dedicated Islamic
programmes, finance companies, credit unions, and fintechs working with partner
banks. Everything on this plane in NA is therefore a *product overlay on a
conventional core*, which is precisely the engagement shape Globant is set up
for — and also why no NA institution has needed an Islamic core banking system.

**Market shape, single commercial source, treated as directional.** A commercial
registry counts **49 providers offering 177 Sharia-compliant products across 11
categories**, against a Muslim population of about **4.5 million** (Pew-cited).
**Banking is the thinnest category of the eleven, at 4 providers.** One
registry, no independent corroboration — use it to argue shape, never size.

**Screening governance is institutional, not statutory.** The **Fiqh Council of
North America** issues rulings on permissible investments, and the reported
screen excludes companies whose interest-bearing debt exceeds **~30% of market
capitalisation**. That threshold is the actual integration point for any NA
screening engagement: it is a computable rule attached to a named body, which
is more than most of this plane offers.

⚠️ **Explicitly unverified, and listed so it is not repeated as fact.** An
opinion piece asserted that the Federal Reserve's **Regulation K** addresses the
permissibility of certain Islamic-finance arrangements, that an **OCC**
initiative references "Sharia-compliant commercial opportunities", and that
**Maine** changed its law to let credit unions offer Sharia-compliant mortgages
with similar provisions in several cities and counties. **None of these was
confirmed against any regulator's own publication.** Do not cite them.

**Canada: NOT PLACED.** The question was asked directly and returned nothing —
no OSFI or FCAC instrument, no provincial framework, no market data. An
informed gap, not an absence.

**Supply side, and it is zero.** **No repository on this plane's verified
shortlist has a North American author.** The permissive assets are EMEA
(Turkish) and APAC (Malaysian, Indonesian, Indian) authored, with one Arbitrum
settlement engine of unestablished origin. NA consumes this plane; it does not
build it. Contrast enterprise 36, where NA was the jurisdiction that *exited*
the regime — here NA simply never entered it.

**Opportunity, stated at the altitude the evidence supports.** The defensible NA
play is the **product-overlay build**: Pattern 70's Fineract module is the wrong
shape for a US bank that already has a core, so the fit is Pattern 67 (the FAS
disclosure pack, if the institution reports under AAOIFI at all — most US
programmes will not) and the screening layer of Pattern 70 wired to the Fiqh
Council threshold. **The honest read: NA is the region where this plane's
regulatory driver is weakest and its software gap is therefore least urgent.**


#### Pass 22 (2026-12-05) — operational resilience & ICT third-party risk: the US has no register, and Canada's gap is now closed

**The United States has no DORA equivalent on this plane** — no register of ICT
contractual arrangements, no taxonomy, no filing deadline. Third-party risk is
governed by interagency guidance rather than a submitted artefact. Per T133 this
predicts, correctly, that **no US-origin open-source tooling exists for this
plane**, and it means a US engagement cannot be sold a filing pipeline. What it
can be sold is Pattern 73 (register-driven resilience testing), because the
testing logic is valuable without a regulator collecting the output.

**Canada, and this closes a gap this file has declared open more than once:**

- **OSFI Guideline E-21, Operational Risk Management and Resilience** — final
  text August 2024, with **full adherence expected by 1 September 2026**, i.e.
  already in force at this pass. Identification, mapping and tolerance-setting
  were expected to be complete before that date.
- **OSFI Guideline B-10, Third-Party Risk Management** (September 2023) runs
  alongside it, and expects **prompt notification** of material issues that
  could impair delivery of critical operations through a third-party
  arrangement.
- **OSFI's April 2026 technology bulletin on frontier AI** ties its
  recommendations directly to E-21 and B-10, warns that third-party providers
  may struggle to maintain services under sustained operational stress, and
  flags that dependence on common technology service providers heightens
  third-party and supply-chain risk.

**The opportunity, stated as restraint.** Canada has the obligation and the
supervisory attention but **no filing artefact and no published validation
rules**, so the fundable deliverable is dependency mapping, tolerance-setting
and tested evidence — Pattern 76 — and explicitly *not* a port of the EU filing
stack. Selling a validator for an artefact nobody collects is the most obvious
way to misread this region.

**Measured gap:** Mexico was searched on this plane and **no third-party or
operational-resilience circular was located**; CNBV requirements remain
unmeasured here. Mexico's broader AI-in-finance position is in the LATAM
section.

#### Pass 23 (2026-12-05) — retail disclosure: the strongest artefact in the world, and zero plane-specific supply

**The instrument.** Form N-1A Items 2, 3 and 4 — the risk/return summary — have
been filed as tagged interactive data since the SEC's **2009** rule and in
**Inline XBRL since release 33-10514 (2018-06-28)**, under **Rule 405 of
Regulation S-T**. The **2023 Investment Company Names rule (33-11238)** extended
tagging to the Item 4 summary-prospectus disclosures; **Item 9(b) is not tagged**
and is reported on **N-PORT in XML** instead. The SEC publishes the **Mutual Fund
Prospectus Risk/Return Summary Data Sets** built from those exhibits, with a
taxonomy migration already behind it (Risk/Return Summary → Open-End Fund).

Mandatory, machine-readable, validated on submission, and republished as open
data. **On T133's criteria this is the most publicly failable artefact on the
plane.**

**Measured supply, first-hand `gh api search/repositories`, 2026-12-05:**
`risk return summary XBRL` **0** · `N-1A XBRL` **0** ·
`open-end fund taxonomy XBRL` **0**.

⇒ 🔴 **The prediction this pass made from the KB's own T19 — that North America
would hold the richest supply — failed outright.** The cause is measurable: the
generic toolchain already covers it. `dgunning/edgartools` (MIT, **2,911★**,
pushed 2026-12-03) and `Arelle/Arelle` (265★, pushed **2026-12-05**, Apache-2.0
by incorporation by reference) read Inline XBRL without knowing what a mutual
fund is. See **T138**.

**The opportunity, therefore, is analytical and not constructional.**

- **Do not build a tagging or filing product.** It would re-implement a
  2,911-star MIT library.
- **Do build on the tagged population:** fee and risk-disclosure outlier
  detection, peer comparison, year-on-year drift across the whole set of
  open-end funds. The data is public and already structured — the scarce thing is
  interpretation, and that is where an agent layer earns its place
  (**Pattern 80**).
- **Canada: not measured on this plane.** No CSA equivalent of the tagged
  risk/return summary was searched for or located. Recorded as an informed gap,
  not as an absence.

#### Pass 24 (2026-12-06) — beneficial ownership: the region deleted its own register, and the measured cost was one abandoned repo

**The regime, and it now runs backwards.** FinCEN issued a **final rule on
2026-08-11, effective 2026-08-14**, that **permanently exempts all domestic
reporting companies — and US persons — from beneficial ownership reporting**,
making permanent the **interim final rule of 2025-03-26**. Reporting is confined
to **foreign** reporting companies, which need not report US-person beneficial
owners or company applicants. The Corporate Transparency Act reached on the
order of **32 million entities** under civil and criminal penalty. It is now, for
domestic purposes, a dead letter.

**Measured supply across the mandate's entire lifetime, first-hand
`gh api search/repositories`, 2026-12-06:**
`beneficial ownership information report FinCEN` → **exactly one repository in
all of GitHub**: `jerkean2139/fincen-compliance-tool`, **0★, created
2026-03-02, pushed 2026-03-02** (same day, never touched again), **no licence
file** (5 names on `main`, absence proven with a `README.md` = 200 control).
Supporting: `corporate transparency act` **3** · `BOI filing FinCEN` **1**.

⇒ 🔴 **The largest beneficial-ownership duty ever enacted recruited one
unlicensed repository that was abandoned on its creation day.** The null result
cannot be blamed on obscurity or scale — the artefact was neither obscure nor
small. **It was never published.** FinCEN's register was law-enforcement-only
from the start: no bulk file, no public API, no corpus. See **T144** and
**T146**.

**What survives, and it is the commercially important half.** The **CDD Rule**
obligation on covered financial institutions to collect and verify beneficial
ownership at account opening **was not touched**. The duty shifted from *the
company filing* to *the bank asking*, and the bank's job got **harder**: the
federal dataset it might one day have reconciled against will now never exist
for domestic entities. **This is why the repeal did not dent the commercial
UBO-data market, and why the regional opportunity is a private graph rather than
a public one** (Pattern 86).

**The opportunity is therefore defensive and institution-side.**

- **Do not build** a BOI filing product, a CTA compliance tracker, or anything
  that assumes a domestic register. There is no artefact to produce or validate.
- **Do build** examination-ready CDD evidence: a private UBO graph over the
  institution's own onboarding records plus commercial and foreign-register
  sources, whose deliverable is a per-account record of what was asked, what was
  answered, and **what could not be verified and why**.
- **The scarce skill is entity resolution over inconsistent private records**,
  not graph rendering — so `opensanctions/nomenklatura` (**MIT**, already held in
  `repos/foundations.md:576`) carries more weight here than anywhere else on this
  plane.

⚠️ **Canada: not measured on this plane.** No Canadian federal or provincial BO
regime was searched for or located, and no comparison was attempted. **This is
the fourth consecutive fleet pass to declare Canada an unmeasured gap.** Recorded
as an informed gap, not an absence — and note this KB's own finding that Canada
holds the strictest binding model-risk rule in the Americas, which makes the
omission more expensive here than it looks.
#### Pass 25 (2026-12-06) — the crypto travel rule: the region with the rule it never finished writing, and the only one where Canada is the stricter half

**Instrument.** There is **no final crypto-specific travel-rule regulation in
the United States.** FinCEN applies the existing **wire-transfer recordkeeping
and transmittal standard — 31 CFR 1010.410(f), threshold $3,000** — to
virtual-currency transmittals. The proposal to cut the **cross-border** crypto
threshold to **$250** is **not final**; sources conflict on its status (one
describes the $3,000 position as settled, another states no crypto-specific
final rule exists). ⚠️ **Both readings are recorded; neither is resolved here,
and no primary FinCEN text was reachable — see the network-policy item below.**

**Canada is the clearer regime and the stricter one.** **FINTRAC** rules cover
electronic funds *and* virtual-currency transfers, with identity-verification
and recordkeeping duties at **CAD 1,000 or more**, in force since **June 2021**.
Required data: name, address and account/reference number of **both originator
and beneficiary**. A business dealing in virtual currency is an **MSB and must
register with FINTRAC before operating**. ⚠️ **FINTRAC has issued no specific
verification requirements for self-hosted-wallet transfers to date.**

✅ **Canada measured.** The fleet has declared Canada an unmeasured gap for
**four consecutive passes**; on this plane it is measured, and it inverts the
usual asymmetry — **Canada has the binding threshold and the registration
mandate while the US has an unfinished rule.** ⚠️ Both by **secondary channel**
(vendor and law-firm compliance guides); the primary texts (31 CFR 1010.410,
FINTRAC virtual-currency guidance) were **not read**.

**Market consequence.** The sellable artefact in this region is an **auditable
record**, not a network connection: with no binding transmission mandate in the
US, a TRISA node is a cost without a driver. **Pattern 91** builds the record
instead, using `trisacrypto/ivms101` (MIT) as the internal schema and routing
the screening control — which *is* unambiguously in force — to
`cyanheads/sanctions-screening-mcp-server` (Apache-2.0).

**Supply placed in this region:** the plane's open-source estate is
**not** North American in origin, but **TRISA itself is the North
American-anchored effort** (`trisacrypto`, 11 repos, 10/11 licensed, 51★ on the
protocol repo) and is the one stack a US or Canadian institution can adopt
outright. **No US-regulator-published open source was found on this plane** —
in contrast to pass 23's finding that the strongest disclosure artefact in the
world is American.

⚠️ **Three thresholds live or pending in one region ($3,000 / CAD 1,000 /
proposed $250) ⇒ threshold is configuration, parameterised by jurisdiction AND
effective date.** Never a literal.

#### Pass 26 (2026-12-07) — accessibility as a financial duty: no federal web rule, no deadline, and a litigation market instead

**The instrument a US bank faces is not a regulation.** **ADA Title III** makes
banks and insurance offices places of public accommodation, and **the DOJ has
issued no web accessibility regulation under Title III** — so there is **no
federal technical standard and no compliance date** for a US bank's digital
channels. One compliance guide reports that in **February 2026** the DOJ told a
federal court that Title III's nondiscrimination and auxiliary-aids provisions
reach web accessibility; **that page's own date metadata conflicts with its
content and the filing was not verified through this session's channels** —
recorded as a claim, not a fact.

🔴 **THE CROSS-KB TRAP THIS PASS NEARLY FELL INTO, AND IT IS THE REGION'S MOST
IMPORTANT ENTRY (T176).** This KB already contains, at `intel/trends.md:1190`,
**technology pass 13**'s correctly-researched finding that **ADA Title II was
pushed to 2027-04-26 / 2028-04-26**. **Those dates do not apply to banks.**
Title II binds **state and local government entities** (its April 2024 DOJ rule
sets **WCAG 2.1 AA** for them); banks are **Title III**. ==> **A sound citation
from a sibling KB becomes false data when carried across an industry boundary,
because the two titles of the same statute bind different parties. Before
reusing a fleet cross-reference, check that the OBLIGED PARTY matches.**

**What the region actually has is volume, and the figures are irreconcilable —
recorded as a RANGE, never a point:** **5,114** web-accessibility ADA suits in
2025 (one source); **more than 4,600** in 2025 (another); **3,117** federal web
suits in 2025, **up 27%**, attributed to Seyfarth. A claimed **+37% in Q1 2026**
with "financial institutions the fastest-growing defendant segment" **could not
be verified** and sits uneasily against another source putting financial
services at **~6%** of all ADA website suits. ⚠️ **Vendors routinely present the
Title II rule's WCAG 2.1 AA as the de facto Title III standard of care; that is
a VENDOR CHARACTERISATION, not a holding.**

**Credit unions carry an extra layer** (NCUA guidance, plus Section 508 exposure
for some), and one source makes the commercially relevant point plainly: **a
credit union cannot transfer liability to its core banking or digital banking
vendor.** ==> **In NA the buyer is the general counsel, not the compliance
officer, and the sale is litigation-cost avoidance rather than a deadline** —
consistent with this KB's standing rule that NA never buys the deadline.

🟢 **The permissive engine layer is American-anchored** (`lighthouse`
Apache-2.0 31,332★, `accessibility-insights-web` MIT 964★, `equal-access`
Apache-2.0 789★ — Google, Microsoft and IBM respectively), **so the region that
has the weakest duty publishes the strongest permissive tooling.** A studio
building for EMEA or LATAM obligations will nonetheless be building on NA code.
#### Pass 27 (2026-12-08) — the shutdown-and-audit duty: North America has the only published containment checklist in the world, attached to a rule that excludes the technology

**The instrument.** **OCC Bulletin 2026-54, issued 4 November 2026**, an
examiner framework for national banks, federal savings associations and federal
branches and agencies. As reported by practitioner commentary, it:

- treats **an agent that keeps running while causing harm as a resilience
  failure**, not a model-accuracy failure;
- names four containment tools — **circuit breakers, rate limits,
  least-privilege permissions, kill switches**;
- is read by commentators as expecting the **efficacy and speed of a kill
  switch to be tested**, not merely documented;
- keeps **internal audit separate** from the teams that build and validate the
  AI, with scope, cadence, skills and access scaled to the use cases;
- poses the evidentiary question as **"could the logs reconstruct a disputed
  decision?"**;
- tells examiners to rank AI use **by consequence, not sophistication**;
- keeps **accountability with the bank** even when development and hosting are
  spread across providers;
- and **disclaims itself**: it *"does not establish supervisory expectations for
  banks, does not set enforceable standards or prescriptive requirements"* —
  while being the document examiners reference at examination.

**The gap is inside the rulebook.** Revised model-risk guidance **SR 26-2 / OCC
Bulletin 2026-13** (17 April 2026) reportedly places **generative and agentic AI
outside its scope, in a footnote** — so the instrument with teeth excludes
agents, the framework that covers agents has no teeth, and examiners close the
gap by asking directly. **Reuters reported in October 2026 that US supervisors
were asking banks whether they can track and audit AI-agent decisions and shut
autonomous systems down.**

**The rest of the North American picture on this plane:**

- **US Treasury**, February 2026 — a voluntary, **NIST-aligned Financial
  Services AI Risk Management Framework**, plus an AI Innovation Series run with
  FSOC.
- **CSBS**, September 2026 — an examination-focused framework for
  state-supervised institutions.
- **CFPB Regulation B**, effective **21 July 2026** — eliminated
  disparate-impact liability under ECOA, **and kept the duty to give specific,
  accurate adverse-action reasons.** The theory removed was defended
  statistically after the fact; **the duty that remains is per-decision,
  contemporaneous and textual**, which an agentic origination flow makes harder,
  not easier. Pattern 103 is this build.
- **State law is where the binding AI rules are:** Colorado's **ADMT Act
  (SB26-189)** takes effect **1 January 2027** and keeps lending and financial
  services as "consequential decisions", having dropped impact-assessment duties
  in favour of notice and explanation; Utah already requires disclosure when
  consumers interact with generative AI in high-risk contexts such as financial
  advice.
- **Readiness, correctly stated:** the Wolters Kluwer **US Banking AI Risk and
  Governance Index** surveyed **230 US banking professionals**; **72% is the
  combined share who named one of two areas as their bank's *least prepared*** —
  ~38% regulatory reporting of AI failures, ~34% model kill-switch protocols.
  **It does not mean 72% of banks lack those controls** (T185). American
  Banker's coverage is dated **10 June 2026**.
- **Spend exists:** Bank of America was reported as planning **$4bn** on AI
  initiatives. Secondary-sourced.
- **Canada was not reached on this plane**, and that is the most valuable single
  omission: **OSFI's model-risk guideline E-23 is cited elsewhere in this file
  as the strictest binding model-risk rule in the Americas, and it was not
  checked for agentic scope** — the exact question SR 26-2 answered badly.

**Opportunity, placed.** This region is the only one on Earth with a **published
list of the controls an examiner will ask about**, and the list is short, public
and non-binding. There is no certification body, no accreditation to buy and no
vendor lock — **only evidence to produce.** The deliverable the client cannot
buy: a **tested kill-switch latency** (two numbers:
time-to-first-denied-action, time-to-quiesce) and a **replay of a disputed
decision** from the store alone. **No project on this plane publishes either**
(T197). Pattern 101 is this engagement, built from `microsoft/agent-governance-toolkit`
(MIT), `open-policy-agent/opa`, `humanlayer/humanlayer`, `temporalio/temporal`,
`comet-ml/opik` and `microsoft/presidio` — all MIT or Apache-2.0, so the client
owns the result outright.

⚠️ **Do not sell "SR 26-2 compliance for agents."** It does not exist: the
guidance excludes them. Sell the answer to the examiner's question.
⚠️ **All of the above is secondary-grade.** `occ.gov`,
`federalreserve.gov`, `americanbanker.com` and `wolterskluwer.com` were all
refused at the network layer this session, and commentators disagree even on
Bulletin 2026-54's title — one family of coverage calls it a framework for
"super intelligence". **Read the bulletin before quoting it.**


#### Pass 28 (2026-12-09) — the post-quantum migration duty: the only region that declined to put a date on its banks, and the exposure moves to the vendor

**The instrument binds the government, not the bank.** **Executive Order
14412**, reported title *Securing the Nation Against Advanced Cryptographic
Attacks*, signed **22 Jun 2026**, carries deadlines of **31 Dec 2030** for key
establishment and **31 Dec 2031** for digital signatures — **for federal
systems.** For critical infrastructure, finance included, it directs **Sector
Risk Management Agencies to work with owners and operators on migration plans**
and **sets no deadline for them.**

**The financial-sector vehicle, and what it is not.** The **US Treasury
Quantum-Readiness Task Force**, announced **24 Aug 2026**, is a public-private
body spanning government, financial institutions, financial market
infrastructures and technology providers, with three workstreams: **Sector
Alignment & PQC Transition**, **Third-Party & Vendor Readiness**, and **Digital
Assets and Emerging Technology Risk**. Its stated focus includes critical
dependencies, **cryptographic agility**, interoperability and operational
resilience. It is reported to build on the **G7 Cyber Expert Group roadmap**
(January 2026: planning 2025–2027, risk assessment through 2029, execution by
**2034**) rather than to create requirements — and to have **no disclosed
budget, timeline, or binding mandate for any participating institution.**

🔴 **This inverts pass 27's regional shape.** On the shutdown-and-audit plane
North America supplied the world's only published containment checklist (OCC
2026-54) and the other regions trailed. **Here it is the only region of four
with no dated obligation on banks at all**, while a single small EMEA
jurisdiction holds the earliest date on Earth. **Second plane in three passes
to contradict "NA leads on prudential technology rules" — the fleet should drop
it as a prior** (`intel/trends.md` T200).

🔵 **The one piece of leverage the absence of a rule creates.** Because nothing
binds the bank directly, **there is no compliance date to wait for** — so the
trigger is commercial rather than regulatory: **vendor contracts and renewals.**
Treasury's own framing is that a bank can finish its own migration and remain
exposed through third parties, which is why workstream two exists.

🪦 **Canada and Mexico were not reached on this plane.** Neither OSFI nor
Banxico was located with a post-quantum instrument, and the LATAM leg returned
exclusively Brazilian material. **Declared, not inferred** (G28-1).

**Opportunity, placed.** The sellable artefact here is a **third-party
cryptographic posture assessment**, and it is sellable *precisely because* the
bank is unregulated on this point: the buyer is procurement and vendor risk, not
compliance, so the budget is already open and there is no filing date to slip.
Two deliverables the client cannot buy off a shelf: **(a)** a **CycloneDX CBOM
of the vendor estate** — which cryptographic primitives each supplier's product
actually uses, assembled with `cbomkit/cbomkit` (Apache-2.0) and
`cbomkit/sonar-cryptography` (Apache-2.0) rather than from questionnaires the
vendor fills in itself; and **(b)** an **OpenSSL/JDK version census**, because
ML-KEM hybrid groups require **OpenSSL 3.5** and every box below it is a
scheduling dependency, not a configuration change — measured in this session,
the local toolchain at **3.0.13 cannot negotiate PQC at all.** Pattern 107 and
Pattern 110. **The inspection-layer question (T214) is the differentiator no
competitor is asking: a bank with hybrid ML-KEM at the CDN edge and a classical
TLS-terminating proxy behind it has moved its harvest-now-decrypt-later
exposure inside its own perimeter, where no external scan can see it.**



#### Pass 29 (2026-12-10) — settlement acceleration: the region that is already finished, and the only one whose obligation is per-transaction

**North America is done with the cycle and still inside the duty.** T+1 went
live **2024-05-28** across the US, Canada and **Mexico** (approved by the CNBV
and Banxico in April 2024). There is no future date to sell against — which is
precisely why this region is mispriced on this plane.

**What binds now is SEC Rule 15c6-2**, effective the same day as T+1. It
requires that the **allocation, confirmation and affirmation** process complete
by end of trade date, and it offers two routes: **written agreements** with the
counterparties involved, **or** reasonably designed **written policies and
procedures** setting target time frames on trade date. It reaches *"any broker
or dealer engaging in the allocation, confirmation, or affirmation process"* for
a trade subject to Rule 15c6-1(a); an executing broker with no role in the
process has no obligation, and where a clearing broker takes responsibility the
executing broker is covered only to the extent it participates.

🥇🥇 **The commercially decisive detail: the standard is PER TRANSACTION.** A
reported SEC staff position is that a **90% same-day affirmation rate does not
satisfy the rule**, because it applies to each trade. ⇒ ***Any dashboard that
reports an affirmation RATE is reporting the wrong statistic. The compliant
artefact is a per-trade exception queue that empties, not a percentage that
trends up.*** ⚠️ *The 90% point is a secondary summary of staff statements; the
two-route structure and the per-transaction framing are from the adopting
release.*

**Investment advisers** are not themselves subject to 15c6-2, but must keep
time-stamped records of allocations and affirmations under Advisers Act
**Rule 204-2** — and in practice broker-dealer cut-off times govern them anyway.
**That is a second, distinct buyer in the same region with a records obligation
rather than a process obligation.**

##### Opportunities — settlement acceleration · North America

1. 🥇🥇 **Re-plumb affirmation reporting from a rate to a queue.** Most firms
   built rate dashboards in 2024 because that is what the industry published.
   The rule is per-transaction. **This is a short, cheap, high-credibility
   engagement that starts from the client's existing data and ends with
   Pattern 113's exception path.**
2. 🥇 **The two-route audit.** A firm on the *policies* route needs written
   procedures with **trade-date target times** that actually exist and are
   followed; a firm on the *agreements* route needs the agreements in place with
   every relevant counterparty. **Many firms assume they are on one route and
   are documented on neither.** Deliverable: the route decision, written down,
   with the gaps named.
3. 🥇 **Sell the SSI hygiene sweep (Pattern 114) on cost, not compliance.**
   There is no deadline left in this region, so the compliance lever is spent —
   but fails still cost funding and interest claims under T+1, and the sweep
   needs no regulation to justify.
4. **The adviser records engagement** — Rule 204-2 time-stamped allocation and
   affirmation records, a different buyer from the broker-dealer, usually with
   no settlement programme at all.
5. **Build the fail-prediction model here and deploy it elsewhere.** North
   America has the longest T+1 outcome history on Earth — **the only place with
   enough labelled fails to train Pattern 118** — and the markets that will pay
   most for it are in APAC and LATAM.

🔴 **What NOT to sell here:** a T+1 readiness programme. The region has none
left. Anyone pitching one is two and a half years late, and the client knows it.
#### Pass 30 (2026-12-10) — payment reversal: the only region where a reversal exists as a right, and it is a right to correct an ERROR, never to undo a fraud

**The instrument.** The ACH network permits a true *reversal* — an originator-initiated
undo — but only on **enumerated error grounds**: a duplicate entry, the wrong
receiver, the wrong amount, and two wrong-date cases, plus a narrow PPD payroll
case. The reversal must reach the receiving institution **within 5 banking days**
of the erroneous entry's settlement date, the `Company ID`, `SEC Code` and
`Amount` fields must be **identical** to the original, and the description must
read `REVERSAL`. An improper reversal is returned by the RDFI as **`R11`** on a
consumer account and **`R17`** on a non-consumer account.

🔴🔴 **Fraud is not an enumerated ground.** A client who was deceived into
originating a payment has no reversal right on this rail — which is why the US
consumer remedy lives in a different instrument entirely (Regulation E
§1005.11, already covered in this file for *unauthorised* transfers, and
explicitly not reaching an authorised push payment).

**The instant rails invert it further.** `"rtp request for return of funds"`
returns **0** repositories, and this pass **could not locate any source** on
FedNow's or RTP's return process. ⚠️ **Declared unverified (`3030-G3`): the
widely-held position that both are irrevocable with only a request-for-return-of-funds
remedy is general knowledge, not a finding of this pass.** It is also the
cheapest open item on the plane.

**Supply, quoted.** `"ach return"` **20**, `"nacha return code"` **4**,
`"regulation E error resolution"` **1**, `"provisional credit"` **4**. The real
asset is already in this KB: **`moov-io/ach` (Apache-2.0, 575★, pushed
2026-12-10) carries all 71 Nacha return reason codes in `addenda99.go`,
including `R11` and `R17`.** ⚠️ **This file records it at 572★ on 2026-11-21 —
re-measured today at 575★.**

##### Opportunities — payment reversal · North America

| # | Play | Why it lands here specifically |
|---|---|---|
| 1 | 🥇 **The error-classification record.** Build the artefact that decides, at origination time, whether a payment qualifies as an enumerated error — and logs why. | The 5-banking-day window is short and the grounds are closed. **Institutions routinely attempt reversals that are not eligible and receive `R11`/`R17` back**, which costs the window. The deliverable is a decision record, not a workflow. |
| 2 | 🥇 **The reversal eligibility clock over `moov-io/ach`.** Apache-2.0, 71 R-codes already modelled, pushed today — the clock and the eligibility test are the only missing pieces. | **The library is the one piece of this plane that is permissive, complete and alive.** Nobody has to write the codes; see Pattern 119. |
| 3 | 🥇 **Sell the fraud/error boundary as a written position.** A one-page determination, per payment type, of which remedy applies: ACH reversal, Reg E, card chargeback, or none. | **It is the question every US institution gets wrong**, because the four remedies have different owners inside the bank and nobody owns the boundary. Needs no regulation to justify. |
| 4 | **The instant-rail gap assessment**, scoped as a question rather than an answer until `3030-G3` closes. | There is no public code and this pass found no public rule. **Say that plainly; a client who has been told otherwise is being sold something.** |

🔴 **What NOT to sell here:** a "chargeback platform" for ACH or FedNow. There
is no chargeback on a credit-push rail in this region — the word belongs to the
card networks, and using it in a proposal tells a US payments operations lead
immediately that the vendor does not know the rails.


---

#### Reusable identity / KYC onboarding — North America (pass 31, 2026-12-11)

**Market map.** The substrate exists and the duty does not. **20 states + 1
territory** issue mobile driver's licences (GSA, March 2026). On **2026-09-08**
FinCEN with Federal Reserve, FDIC, NCUA and OCC staff issued FAQs confirming
that an unexpired, government-issued **verifiable digital credential such as a
state mDL can satisfy documentary verification under the CIP Rule**, including
**remote** account opening — provided the bank can read the credential, it
evidences nationality or residence with a photograph or similar safeguard, and
the bank's own CIP permits it. Reported circulated by the FDIC as **FIL-56-2026**.

🔴 **The legal form is the finding: this is a staff FAQ, the weakest instrument
on the plane.** It explicitly does **not** change BSA requirements and sets **no
new supervisory expectation**, and **banks are not required to accept an mDL**.
Fraud and "reasonable belief" standards are unchanged. Non-government digital
credentials remain usable only as *one* of a bank's methods.

**Opportunity, placed.** There is **no compliance deadline to sell here**, so
anyone pitching an "mDL compliance programme" in this region is selling a
deadline that does not exist. The buyer is a **product owner**, and the pitch is
**conversion and fraud loss**, not compliance:

1. **The mDL accept path as a conversion project.** Remote onboarding is
   explicitly in scope, so the deliverable is a reader path that shortens
   document-upload abandonment. The code is `spruceid/isomdl` (Apache-2.0 OR
   MIT) — **not** `auth0-lab/mdl`, which is **archived** (§31.7) despite ranking
   first at 91★.
2. **A CIP-amendment memo.** The FAQ conditions acceptance on *the bank's own
   CIP allowing it*. Most CIPs predate mDLs. **The billable artefact is the CIP
   language plus the "can we read it" technical attestation** — small, fast, and
   a prerequisite to every later phase.
3. **The 20-state coverage matrix.** With 20 of 51 jurisdictions issuing, an
   mDL-only path serves a minority of applicants. The honest deliverable is a
   **dual-path design** with measured per-state coverage, not a replacement.

🔴 **What NOT to sell here:** a "digital identity wallet mandate" programme.
There is no mandate in North America. Importing the EMEA narrative into a US
engagement misreads a staff FAQ as a rule, and a US BSA officer will catch it in
the first meeting. Also do not quote the FinCEN date as settled — sources give
**2026-09-08** and **2026-09-09** (§31.13).

#### The delegated layer — North America (pass 32, 2026-12-11)

**The region has no delegated layer on this plane, and that is the opportunity,
not the gap.** Where EMEA's obligations are filled in by nine Commission acts
nobody can read (`T240`), the US instrument moved the other way: **Executive
Order 14405 (2026) on integrating financial technology innovation into regulatory
frameworks**, and Baker McKenzie reads 2026 as the year deregulation gains
momentum. There is no US analogue of an RTS whose text is unavailable.

**Adoption.** CCAF 2026 (628 institutions, vendors and regulators across 151
jurisdictions): **81% adopting at some level, 40% at advanced stages — about
double the regulators' 20%**; fintechs lead incumbents **47% to 30%** on advanced
adoption. Deloitte (March 2026) puts **agentic** AI adoption at moderate-or-higher
at **21% in financial services, below the cross-industry average**. US live use
cases concentrate in data analysis and reporting, document extraction, and credit
underwriting and decisioning.

**What is specific to the region and sellable.** Industry self-governance is the
instrument here, not a regulation: the **FINOS-led Common Controls for AI
Services** effort includes **Citi, Morgan Stanley and Bank of America**. That
matters on this plane because **a control catalogue is the artefact an RTS would
otherwise be** — and it is open, readable and versioned, which the EU's second
level is not.

📌 **Engagement shape: sell the control catalogue, not the compliance clock.**
A North American bank has no 2026-12-24 deadline; it has an examiner who asks
whether you can stop an agent and prove what it did. `finos/morphir`
(Apache-2.0, 221★) is the piece that expresses control logic as data, and
Pattern 136's amendment watcher applies to the catalogue's own versions.

⚠️ **The UK's separate CTPP regime is not DORA**: four providers designated in
July 2026 (AWS, Google Cloud, Microsoft, Oracle). Do not merge the two lists in
a client deck.


#### The reserve-and-redemption duty — North America (pass 33, 2026-12-12)

🔴 **All US primary sources were unreadable this pass** — `www.fdic.gov`,
`www.occ.gov` and `www.federalreserve.gov` are policy-blocked at the proxy
(`3033-G1` / `T253`). Everything below is law-firm and trade-press secondary.

**The duty, as reported.** The GENIUS Act's implementing rules are arriving late
and in pieces:

| Instrument | Status as measured | The number |
| --- | --- | --- |
| **OCC final rule** | final | **redemption must not exceed two business days** following the request |
| **FDIC final rule** (bank-issued payment stablecoins) | **approved 2026-12-10**, effective **2027-01-18** | same **two-business-day** cap; reserves must **at all times at least match** stablecoins in circulation |
| **Federal Reserve** | **two rulemaking packages PROPOSED** (Sept 2026), comment open | reserve assets limited to **US Treasuries of 93 days or less** maturity |

⚠️ **The statutory rulemaking deadline was 2026-07-18 and was missed.** One
source stated that as of 2026-10-28 only the OCC rule was final; the FDIC rule
was approved **two days before this pass**. Both statements are true in
sequence — recorded in `33.11` rather than reconciled into a single date.

**Why North America is the only buildable jurisdiction right now.** The US is
the only one of the eight censused jurisdictions where reserve evidence is
**machine-readable from a public filing**. `ReserveLedger`
([`ranajahanzaib/genius-act-stablecoin-attestation-reconciler`](https://github.com/ranajahanzaib/genius-act-stablecoin-attestation-reconciler),
**MIT**, 3★, pushed **2026-12-11**) ingests **SEC Form N-MFP** for the **Circle
Reserve Fund series `S000077205`, registrant CIK `0000844779`**, storing
hash-addressed immutable source artefacts. ⇒ 📌 **An N-MFP filing is a
structured dataset; a MiCA reserve report and an HKMA attestation are PDFs
addressed to a regulator. The US accidentally created the only reserve-evidence
API on earth, by routing issuer reserves through a registered money-market
fund.**

**Market structure (secondary, `3033-G9`).** Total supply ~**$310-316bn**;
**Tether ~59%**, **Circle ~24%** — **~83% in two issuers**. Bank-side movement
is tokenised deposits rather than stablecoins: **BNY Mellon** launched a
tokenised deposit service in Q1 2026, and the **ABA Community Bankers Council**
argued in a January 2026 letter that yield-bearing stablecoins would drain
community-bank deposits.

**Cross-border hook.** An **EBA-NYDFS memorandum of understanding (June 2026)**
covers supervisory cooperation over significant stablecoin issuers under MiCA
Art. 117 — **the only operational NA/EMEA bridge on this plane.**

**Adoption context.** Deloitte (March 2026): **47%** of financial-services
companies consider their strategy highly prepared for AI adoption. **FINOS** is
running a *Common Controls for AI Services* initiative with **Citi, Morgan
Stanley and Bank of America** — a vendor-neutral controls catalogue, and the
natural place a reserve-controls contribution would land.

**Opportunity, placed.** Build the **N-MFP reserve-evidence pipeline** — it is
the only jurisdiction where the input exists as data. The deliverable is not an
audit opinion; it is a reconciliation that keeps scope and as-of dates explicit
and returns `NOT_COMPARABLE` rather than a number. **`ReserveLedger` has the
architecture and explicitly does NOT yet implement Circle/Tether report
extraction, blockchain indexing, regulatory evaluation or report generation** —
four named, bounded gaps in an MIT repo pushed yesterday.
#### The scored person's three duties — North America (pass 34, 2026-12-12)

🔴 **This region holds the oldest such duty on Earth and the least code for
it, and its portability right is currently unenforceable.** Both halves are
secondary-source: `ecfr.gov` and `consumerfinance.gov` were refused at the proxy
(`34.12`).

**The judgment duty — in force for fifty years.** ECOA (1974) and Regulation B
(**12 CFR 1002.9**, 1976) require a creditor to give the applicant the
**principal reasons** for a denial, within **30 days**, with **no small-entity
exemption**. It predates GDPR art. 22 by forty-two years. Reported status: the
CFPB **withdrew its AI adverse-action circulars in May 2025**, and the duty in
the regulation is unchanged — *the obligation outlived the guidance about it*.
Enforcement has partly moved to the states: a **$2.5 m Massachusetts
settlement** with an AI underwriting lender over inaccurate and non-specific
adverse-action notices is the clearest reported signal that the duty bites.

**The format duty — enjoined.** The CFPB's §1033 Personal Financial Data Rights
rule was **stayed 2025-10-29** (*Forcht Bank v. CFPB*, E.D. Ky.) and the Bureau
is **enjoined from enforcing it** while it reconsiders. A replacement went to
**OIRA on 2026-08-06**; as of late November 2026 no proposed or final revision
had appeared in the Federal Register, and the Sixth Circuit appeals are paused.
**The first compliance date, 2026-04-01, passed without becoming an enforcement
trigger.** The injunction binds the Bureau, so state regulators may still act
under their own Dodd-Frank powers, and **New York has introduced its own open
banking bills**.

| What the region has | Measured |
| --- | --- |
| Oldest explanation duty in the world | ECOA 1974 / Reg B 1976, **50 years** |
| Deadline | **30 days**, numeric |
| Size exemption | **none** |
| On-plane permissive supply for it | **3 solo hobby repos, 2 stars between them** |
| Portability mandate | 🔴 **enjoined, being rewritten, content unknown (`3034-G6`)** |
| Canada | 🔴 **unmeasured again (`3034-G5`)** |

##### Opportunity — North America

**Sell the organisation, not the model.** The measured supply says the artefact
a US lender cannot buy is a *defensible reasons pipeline*: reason codes as
versioned data, a content-hashed policy version, an append-only decision log and
an explicit human-review path. `subhasishgoswami02/regulated-credit-decision-sandbox`
(**MIT**, 387 LOC) is the whole design in miniature and the correct starting
point — see `Pattern 145`. **Do not start from `§1033`**: a 2025 engagement
built on it is now building against an enjoined rule (`Pattern 148`).


#### Pass 35 (2026-12-13) — open banking: the mandate went BACKWARD, and the binding constraint is a court order

🔴🔴 **North America is the only region on this plane with no regulator estate on
GitHub, because it currently has no enforceable mandate.** CFPB **§1033**
(Dodd-Frank personal financial data rights):

- **Enjoined.** A federal court (**Eastern District of Kentucky**) barred the
  Bureau from enforcing the rule while it reconsiders.
- **The Bureau moved against its own rule**, filing in **May 2025** to vacate it
  as unlawful. ⚠️ Sources disagree on whether a court has actually **vacated**
  it or only enjoined it pending reconsideration — **printed unresolved**
  (`3035-G2`).
- **The April 2026 compliance date passed with no enforcement.**
- **A reproposal has been at OIRA since 2026-08-06** and, as of this pass, no
  revised rule has been published.
- 🥇 **The substantive reversal to watch is the fee question:** the reproposal is
  reported to **undo the original ban on banks charging for data access.** A
  per-call price on open-banking data changes the unit economics of every
  aggregation product built in the US.

📌 **Consequence for engagement planning: in the US the data-access right is a
commercial negotiation, not a compliance deadline.** There is no conformance
suite to pass and no regulator schema to implement. The only substantial
permissive artefact found is **`Mastercard/open-banking-us-openapi`**
(Apache-2.0, 64 ★, pushed **2026-12-03**) — a vendor's OpenAPI spec with a
generated test suite. ⇒ 🎯 **Sell the US as an interoperability-and-cost problem
(which aggregator, at what per-call price, with what fallback), not as a
regulatory-readiness problem.**

**Wider AI-in-finance context for the region.** The federal posture is
deregulatory — **EO 14405** on integrating fintech innovation into regulatory
frameworks, and commentators expect deregulation to gain momentum through 2026;
there is **no sector-specific AI rule**, so existing financial law is being
applied to AI instead. **94 %** of surveyed respondents expect AI adoption to
rise in 2026 while auditable returns remain elusive (BRG). Evident's AI index
ranks **JPMorganChase, Capital One and Royal Bank of Canada** as the leading
banks on AI adoption. **FINOS** is the vendor-neutral venue where the controls
are being written (`intel/trends.md` `35.12`).

⚠️ **All of the above is secondary.** `www.consumerfinance.gov` is refused by
this session's network policy on **both** channels (`curl` 403
`connect_rejected`, `WebFetch` `ENOTFOUND`), so no primary text of §1033, the
injunction or the reproposal was read (`3035-G2`, `35.12`).

#### 2026-12-15 (pass 36) — the reading duty

**North America holds the head of this plane on both halves.** `moov-io/watchman`
(**Apache-2.0, 537 ★, pushed 2026-12-15**) is the single most adoptable
duty-discharging artefact found, and **OFAC is the list with the deepest open
substrate**: `ofac in:name,description` = **852** against `eu-sanctions` 179 +
`un-sanctions` 137 = **316** (`36-P2` HIT; the token is prefix-contaminated, so
852 is an upper bound — see `36.9`). The mechanism is plausible and cheap to
state: **Treasury has shipped a machine-readable `SDN.XML` longest, and the tier
grew around the parseable file.**

**Opportunity.** `SR 26-2` / `OCC Bulletin 2026-13` / `FDIC FIL-15-2026`
(2026-04-17) replaced SR 11-7 on model risk **and are reported to exclude
generative and agentic AI from scope**, with an RFI pending. `OCC Bulletin
2026-54` is described as contemplating AI in transaction monitoring and
**sanctions screening** while creating **no new rules and no compliance date**.
⇒ **The engagement here is not "comply with the AI rule" — there is no AI rule.
It is "produce the model-risk evidence pack that SR 26-2 wants for a component
the guidance does not cover."** That is a documentation and evaluation
deliverable, and `Divine16/Sanctions-screening-benchmark` (MIT, 33 ★) is a
starting point for the recall-measurement half of it.

FinCEN's **April 2026** proposed AML/CFT programme rule **encourages** ML and
generative AI without mandating any technology — so the buying trigger is
examiner expectation, not a deadline.

#### Pass 37 (2026-12-15) — the format plane, and the examiner's one question

**NA holds the head of the rail-plus-format combination.** The region has both
the message substrate and the rails open at once:
[`svapnil/iso20022.js`](https://github.com/svapnil/iso20022.js) (MIT, **394 ★**,
the head of the entire plane, covering ACH/FedNow/RTP alongside SEPA and SWIFT)
and [`moov-io/rtp20022`](https://github.com/moov-io/rtp20022) (Apache-2.0,
**90 ★**, US Real Time Payments in Go). AWS contributes two MIT-0 reference
builds —
[`aws-samples/iso20022-message-generator`](https://github.com/aws-samples/iso20022-message-generator)
(18 ★) and
[`aws-solutions-library-samples/guidance-for-iso20022-messaging-workflows-on-aws`](https://github.com/aws-solutions-library-samples/guidance-for-iso20022-messaging-workflows-on-aws)
(20 ★). 📌 **MIT-0 removes even the attribution condition — the least
restrictive grant on this plane, and it is a hyperscaler's reference
architecture, which is a free slide in any payments-modernisation pitch.**

**The regulatory opening is operational, not model-level.** Revised model-risk
guidance of **2026-04-17** (Fed **SR 26-2** / OCC **Bulletin 2026-13**,
replacing SR 11-7) **excluded generative and agentic AI from scope**; the OCC's
**Bulletin 2026-54 (2026-11-04)** then gave examiners an AI framework that the
OCC says **creates no new enforceable standards**. Reporting describes the
agencies asking banks **how they limit, audit and shut down AI agents**.

⇒ **The sellable deliverable in NA is the kill-switch, the audit trail and the
human-override path — not a model card.** There is a supervisory expectation
with **no rule to comply with**, which means the client cannot buy a
certification and must buy an architecture. 🔴 **The "52 % actively adopting
agentic AI" figure circulating in this space is attributed to Cambridge but was
not traceable to the primary study from here — do not quote it to a client.**


#### Pass 38 — the `auth.*` / card-rail plane (2026-12-15)

**North America owns the payment half of this plane outright and has nothing on
the regulatory half.** `moov-io` alone contributes **846 ★** of certified,
Apache-2.0, actively-pushed substrate across the two standards
(`iso8583` 544, `iso8583-connection` 122, `rtp20022` 90, `iso20022` 78,
`fedwire20022` 12) — **every one pushed within the last five days except the
2023-dormant base.** Add `Beneficial-Strategies/Iso20022Library` (MIT, 12 ★,
the only clean .NET entry point) and `aws-samples/iso20022-message-generator`
(MIT-0, 18 ★).

**Regulatory posture is the loosest of the four regions and that is a
commercial fact, not a complaint.** The Fed/OCC/FDIC revised model-risk guidance
of **2026-04-17** (SR 26-2 / OCC Bulletin 2026-13 / FDIC FIL-15-2026) **excludes
generative and agentic AI from its scope**, a September 2026 proposal would
replace it again, and the OCC's Spring 2026 Risk Perspective describes banks as
taking a "measured approach" with human-in-the-loop accountability. ⚠️ **Sources
conflict on whether April 2026 was a replacement of SR 11-7 or an amendment to
it; not resolved this pass and not stated as firm.**

**Opportunity, stated as a build and not a theme:** the Fedwire and RTP ISO 20022
migrations have permissive Go substrate (`fedwire20022`, `rtp20022`) and **no
agent layer at all** — the enrichment/repair/reconciliation work the market is
actually asking for (`14.4`) has a clean Apache-2.0 base in NA and nothing
above it.

#### Pass 39 (2026-12-15) — securities post-trade settlement

**The regulatory clock is the asset here, not the substrate.** The US is the
only major market already *living* in T+1 (since May 2024), which inverts the
usual NA position on this plane: there is no migration programme to sell, and
the demand is operational — fails management, affirmation rates, and the
reconciliation layer that T+1 made unforgiving.

**AI supervision, as measured this pass (secondary sources; primary texts not
reachable from this session):**

- **April 2026 — SR 11-7 replaced** by revised model risk guidance (reported as
  **SR 26-2 / OCC Bulletin 2026-13**), and **it excludes generative and agentic
  AI from scope.** Described as non-binding. 🔴 Agencies said they would seek
  public input; as of mid-October 2026 one commenter reported no such request
  had been published.
- **November 2026 — OCC Bulletin 2026-54** (reported number) guides **examiners**
  on generative and agentic AI and, per the source, **"does not establish
  supervisory expectations for banks."**
- **No US banking regulator has issued rules addressed to AI agents as such** as
  of September 2026.
- **SEC** withdrew the 2023 predictive-data-analytics proposal on 2025-06-12;
  antifraud and marketing rules still apply, and the FY2026 examination
  priorities ask firms to **describe AI capabilities accurately** and supervise
  AI use.
- Adoption: one source puts **~52 % of financial institutions in active adoption
  of agentic AI**, concentrated in internal operations. 🔴 Single secondary
  source, no methodology seen — **do not quote to a client as a market figure.**

**Opportunity:** the gap NA presents is **post-trade operations without a
regulator asking for anything new**. That means the buyer is the COO, not
compliance, and the pitch is fails-cost reduction against a live T+1 deadline —
with **`prowide-core` (Apache-2.0)** as the only permissive parsing base and
**everything above it built**. The absence of agent substrate (0 ★ post-trade,
measured this pass) is the margin.

🔴 **Regional attribution gap, declared:** of the 12 purpose-built CSD-side
repos, **none can be placed in North America from evidence available to this
session.** Owner handles are not regional evidence and this KB does not treat
them as such. **What is placed in NA is the regulation and the market, not the
code.**


#### Pass 40 (2026-12-15) — retail insurance claims

**What is placed in NA on this plane: the regulator, the only interchange
standard, and the reference architecture — but almost no stars.**

- **openIDL (Open Insurance Data Link)** — `openidl-org/openidl-main`
  (**1 ★, Apache-2.0, last push 2023-12-28**) and
  `openidl-org/openidl-data-specification` (5 ★, NOASSERTION, 2026-06-15),
  backed by **AAIS** (a licensed statistical agent) and the **Linux Foundation**.
  **This is the only openly licensed interchange-layer asset on the whole plane,
  in any region, and it is 6 ★ in total.**
- **`aws-samples/serverless-eda-insurance-claims-processing`** — 64 ★, **MIT-0**,
  the event-driven claims reference architecture.
- **The Allstate claims-severity corpus** is the single most reused public
  dataset on this plane (`alno/kaggle-allstate-claims-severity`, 131 ★, plus a
  long tail of forks and re-solutions at 1–2 ★). **A US carrier's one-time Kaggle
  release is still, a decade later, the training data of record for open claims
  modelling.**

**Regulation — the densest and most dated of the four regions.**

- **NAIC Model Bulletin on AI** adoption has spread to **29 jurisdictions** by an
  October 2026 count (24 states and D.C. as of April 2026 — the growth is the
  story, not the discrepancy).
- **An `AI Systems Evaluation Tool` is moving into examinations**: draft
  introduced, **pilot began March 2026**, and regulators are expected to use it
  during examinations in 2026.
- **A model law on third-party/vendor oversight is anticipated**, potentially
  **including licensing requirements for vendors** — today insurance departments
  do not directly regulate vendors.
- NAIC's **March 2026 issue brief** holds that AI does not alter insurers'
  existing legal obligations, and **opposes federal preemption of state
  insurance AI rules.**
- Live controversy: **whether consumers must be told when AI materially affects
  a coverage or claims decision.**

🥇 **The NA commercial opening is the one this plane's regulation creates
directly: an AI claims-decision EVIDENCE pipeline.** An examination tool entering
service in 2026 plus a vendor-oversight model law plus retention/litigation-hold
advice that AI-generated decision records must be captured ⇒ **carriers need
per-decision lineage (model version, inputs, guardrail outcome, human override)
as an auditable artefact.** The guardrail and human-in-the-loop scaffolding in
`agentic-claims-adjudication-aws` (**MIT**) is the nearest open starting point,
**and it logs for debugging, not for an examiner.** **That gap is the engagement.**

🔴 **Named claims-AI vendors are proprietary** (Tractable for claims
assessment). **There is no open competitor to price against**, which makes this a
build-vs-buy conversation rather than an open-source adoption one.

🔴 **Gap, measured not assumed: Canada is absent from this pass.** No OSFI or
provincial regulator material surfaced in the searches run. **Declared as an
informed gap — a Canadian engagement cannot be priced off this section.**

#### Pass 41 (2026-12-18) — mortgage AI: the duty moved from the REGULATOR to the LOAN PURCHASER, and that is a new kind of obligation for this KB

🥇 **The mechanism, which this KB has not recorded before: the binding AI
governance requirement on US mortgage lenders is a PURCHASE CONTRACT, not a
law.** Two movements ran in opposite directions during 2026:

| Direction | Instrument | Reported effective |
|---|---|---|
| 🔴 **Regulator RETREATING** | CFPB removes disparate-impact provisions from Regulation B | **2026-07-21** |
| 🔴 | CFPB enforcement staffing reported cut ~80 % (254 → 50); **zero** consent orders against servicers in 2026 | 2026 |
| 🟢 **Counterparty TIGHTENING** | **Freddie Mac Selling Guide** AI-governance requirements | **2026-03-03** |
| 🟢 | **Fannie Mae Lender Letter LL-2026-04**, AI/ML governance framework for seller/servicers — vendor governance must be **"no less protective"** than the servicer's own | **2026-08-06** |
| 🟡 **Still binding regardless** | CFPB **Circular 2026-03**: complex/ML underwriting models must still produce **specific, accurate** adverse-action reasons under ECOA/Reg B | 2026-05-05 |

📌 **Because the GSEs BUY the loan, they can impose AI governance on every seller
and servicer as a condition of sale — reaching further into lender operations
than the deregulating supervisor now does.** ⇒ **The commercial consequence:
a US mortgage AI-governance engagement is sellable on CONTRACT risk even where
enforcement risk has fallen.** The obligated party is the same; the obligor
changed. See Pattern 41.2.

🟡 **State regimes persist and are the second floor:** New Jersey's regulations
under its Law Against Discrimination expressly codify disparate-impact standards
including for mortgage lending and AI use; California, New York, Colorado and
Illinois maintain comparatively expansive fair-lending regimes. The **MBA has
publicly called for unified federal rules**, citing an "absence of comprehensive
federal and state guidance on AI in mortgage lending."

**Supply side — North America is where essentially all of this plane's maintained
substrate lives:** `cfpb/hmda-platform` (107 ★ **CC0-1.0**, pushed 2026-12-18),
`cfpb/hmda-frontend` (17 ★), `cfpb/HMDA_Data_Science_Kit` (45 ★),
`ccao-data/model-res-avm` (74 ★ AGPL-3.0, a Cook County assessor's production
AVM). **Placement evidence is documented affiliation inside the repository or its
org description** — `gh api users/{login}` is denied in this session, so owner
geography is not measurable here.

🔴 **Gap, measured not assumed: CANADA IS ABSENT AGAIN.** No OSFI or provincial
material and no Canadian on-plane repository surfaced. **This is now an inherited
gap across consecutive passes and it is declared, not quietly dropped — a
Canadian mortgage engagement cannot be priced off this section.**

🔴 **Source quality, declared:** the GSE and CFPB items above are cited from
**secondary legal and trade reporting**. The primary documents (Fannie Mae
LL-2026-04, CFPB Circular 2026-03, the Freddie Mac Selling Guide) were **not
read in this environment**, so the dates are "as reported."



#### Pass 42 (2026-12-19) — filing: the regulator's own code is open, Apache-2.0, written by its staff, and filed under a vendor's name

**Plane: statutory structured filing (XBRL / iXBRL).** Sealed envelope
`7753aa4539a4`. **Substrate measured: ~4,300 ★ on the US register — the richest
regional tier on the richest plane this KB has measured.**

🥇🥇 **The finding that reframes the operator question.**
[`Arelle/EdgarRenderer`](https://github.com/Arelle/EdgarRenderer) (**163 ★**)
carries a licence file stating it was *"created by staff of the U.S. Securities
and Exchange Commission. Data and content created by government employees within
the scope of their employment are not subject to domestic copyright protection.
17 U.S.C. 105 … Licensed under the Apache License, Version 2.0."* **The renderer
behind every interactive-data filing on EDGAR is open source — and it lives in
`Arelle/`, not `sec-gov/`. At 163 ★ it outranks every repository in the SEC's
own organisation.** 📌 **Ownership of the ORG is not ownership of the CODE. A
census keyed on `org:sec-gov` finds seven small repos and concludes the
regulator publishes nothing of consequence; it would be wrong by a factor of
four on the operator tier.**

**`org:sec-gov` exists and is a compliance primitive, not a product.** Seven
repos, **six of seven CC0-1.0**: `python-for-dera-financial-datasets` (114 ★),
`python-for-dera-mutual-fund-risk-return-datasets` (31 ★), and — the ones that
matter commercially — `oh`, `oes`, `ndsp` and `dmdr`, each described as *"the
schema, sample files and PDF renderer **required under** 17 CFR 242.606 /
242.825 / Rule 605 / Form 19b-4e."* **The obligant publishes, in the public
domain, the artefacts its own rules compel filers to use.** 🥇 **CC0-1.0 is the
cleanest grant in this entire KB: there is nothing to comply with.**

🥇 **Canada — the standing gap, carried open since pass 39 and declared absent
again at pass 41, is CLOSED BY MEASUREMENT.** `SEDAR` had **zero** hits in this
KB before this pass. There are exactly two on-plane artefacts:
[`andrewharrop/SEDARPlus`](https://github.com/andrewharrop/SEDARPlus) (**MIT**,
verified 1,070 B → 1,020 B / `fe2a9817987f`, 6 ★, **dormant since 2023-08-05**)
and `pudo/sedar` (33 ★, **no licence, dead since 2015-01-08**). ⚠️ **The honest
finding is "one permissive artefact, unmaintained for 40 months", not
"covered." Canada's filing substrate is 39 ★ nominal and 6 ★ maintained** —
against ~4,300 ★ for its neighbour, on a comparable obligation.

**Opportunity, concretely.** (1) **Fork the compliance primitives, not a
product**: `sec-gov/*` under CC0 can be depended on without legal review, which
is rare enough to be a differentiator in a regulated engagement.
(2) **The SEC's own renderer is adoptable** — if a deliverable must *look like*
EDGAR, `EdgarRenderer` **is** EDGAR, Apache-2.0.
(3) **Canada is a greenfield with a starting point**: SEDAR+ has a permissive
client that needs reviving, and a Canadian engagement currently has no
maintained substrate at all.

⚠️ **Sourcing**: the 2026 US regulatory posture here (Executive Order 14405,
*Integrating Financial Technology Innovation into Regulatory Frameworks*;
deregulation momentum) is taken from **secondary legal and consultancy
reporting** (White & Case, Baker McKenzie). **No primary text was read** —
`sec.gov` and `eur-lex` remain refused by this environment's network policy for
the 25th consecutive pass. Adoption figures are from the **Cambridge CCAF 2026
Global AI in Financial Services Report** (628 respondents, 151 jurisdictions):
**81 % adopting, 40 % at advanced adoption, fintechs ahead of incumbents on
agentic AI 57 % to 45 %.**

#### Pass 43 (2026-12-19) — missed deadlines: the world knows this regime's extension form by number, and its open tier is two repos and zero stars

**Plane: the late-filing penalty, the extension, the cure.** Sealed envelope
`90d67f64ac90`.

🔴 **The entire North American presence on this plane is two repositories with
zero stars between them**, and both read lateness as *data about someone else*
rather than as an obligation of their own:

- [`Crane-lupert/us_sec_form_nt_late_filing_xs`](https://github.com/Crane-lupert/us_sec_form_nt_late_filing_xs)
  — **0 ★, MIT (1,065 → 1,020 B / `fe2a9817987f`), 2026-10-11.** LLM-extracts the
  body of an `NT 10-K`/`NT 10-Q` as a **forward restatement signal**.
- [`SmileMiata/sec-10k-nt-filing-event-dataset`](https://github.com/SmileMiata/sec-10k-nt-filing-event-dataset)
  — **0 ★, MIT (1,103 → 1,020 B), 2026-09-17.** The corpus for the above.
- [`KJBurnett/SOL-Calc`](https://github.com/KJBurnett/SOL-Calc) — 0 ★,
  **no licence file anywhere in the tree (`ls-tree` enumerated)**. A statute-of-
  limitations calculator for court deadlines.
- [`TechnoOptics/legal-data`](https://github.com/TechnoOptics/legal-data) — 2 ★,
  🥇 **`LICENSE-CODE` (MIT) + `LICENSE-DATA` (CC BY 4.0)** — US statutes of
  limitations across **51 jurisdictions**. **Two licences split by artefact
  type**, where the API reports one value: the code is vendorable, the data
  carries attribution.

**Form 12b-25 — the instrument by which a US issuer buys five extra days — has
no open implementation at all.** `form 12b-25 notification late filing` returns
**`total_count: 0`**; the bare token `12b-25` returns 20 results whose head is
**an Epstein-documents RAG system** (4 ★), followed by Hungarian school class
codes. **The most famous extension instrument in global capital markets is, in
open source, an empty string.**

**Canada:** searched on this plane and **not found** — no filing-deadline,
penalty or extension artefact for SEDAR+ or any provincial regulator. A declared
gap, consistent with Canada's pattern in this file: **the strictest binding
model-risk rule in the Americas and almost no open code.**

**Adoption context re-measured this pass (secondary sources, see `intel/trends.md` §38):**
Executive Order **14405**, *"Integrating Financial Technology Innovation into
Regulatory Frameworks"*, is the named federal instrument and **Baker McKenzie
expects deregulation to gain momentum through 2026** — which sharpens this
section's standing finding that the April 2026 revised model-risk guidance
**excludes generative and agentic AI from scope**. **No ceiling and no safe
harbour** stands. US firms report **65 % of AI use cases in active deployment**
against **61 %** globally. **FINOS Common Controls for AI Services**, backed by
**Citi, Morgan Stanley and Bank of America**, is the industry-owned controls
track and the most useful artefact of the quarter for a second-line
conversation. ⚠️ `finos.org` was refused in both network channels in an earlier
pass and was not retried; the initiative is **reported, not read**.

**Opportunity, stated concretely.** The SEC publishes `NT 10-K` filings as
**queryable records** and publishes its penalty rules as **prose**. The open
tier has built two 0 ★ repos to mine the records and nothing at all to compute
the consequence. **For a US engagement the buildable gap is class C and class D:
"which of my filings are at risk, and what does each day of lateness cost" —
with no open starting point to fork and no incumbent to displace.** Note the
honest counterweight: a plane this empty in the world's largest capital market
is weak evidence of demand, and `3043-R1` suggests why — a penalty is one
filer's liability, so nobody publishes the solver.


#### Pass 44 (2026-12-23) — the write path: North America is the one region with NO write-path mandate, and its only open-banking rule is a READ rule that a court has enjoined

> Plane: **payment initiation**. Sealed envelope `bbaf5ac80a54`, 14,541 B,
> `2026-12-23T01:38:08Z`. ⚠️ **Every legal statement in this block is
> secondary-grade**: 5 of 5 primary hosts were refused
> (`connect_rejected, HTTP 403`; **0 `ENOTFOUND`**, counted separately), and
> `sec.gov`, `openbanking.org.uk`, `berlin-group.org`, `bcb.gov.br`,
> `npci.org.in` and `eur-lex.europa.eu` were **not read**. Code facts
> (licences, stars, archived flags, branches) are **first-hand**.

**The regulatory position, as reported.** The CFPB's **Section 1033** personal
financial data rule is **enjoined, not repealed** — a Kentucky federal court
barred the CFPB from enforcing it in **October 2025** while the agency
reconsiders. The **April 2026** first compliance date (largest providers) passed
**without enforcement**; the published schedule running to **April 2030** for the
smallest is stayed. The CFPB sent a proposed revision to **OMB/OIRA on
2026-08-04**, and as of late November 2026 **nothing amending Part 1033 had been
published in the Federal Register**; one source expects no final rule before
2027. Because the injunction binds only the CFPB, commentators note **state
attorneys general** could in principle act, and **New York has introduced its own
open-banking bills**.

🔴🔴 **The finding, and it is structural rather than topical: §1033 is a DATA
ACCESS rule. It is about reading an account, not about initiating a payment from
one. So the United States does not have a stayed write-path mandate — it has no
write-path mandate at all, and the read-path rule it does have is enjoined.**
Every other region in this file has a compelled, consultable, write-capable bank
endpoint; North America's "pay by bank" runs on **private network rules and
commercial agreements**, not on a statutory access right.

**What that predicts, and the prediction is confirmed in the same pass:** the
North American row of `verticals/solutions.md` is **empty**. There is no US
write-path platform to fork, because there is no US write-path interface to
build against. ⇒ **This is an informed gap, not a search failure**, and it is the
cleanest instance this KB has measured of open supply following a *legal object*
rather than a market size: the largest financial market on earth contributes
approximately nothing to the open tier of the plane.

**Where the liability actually sits, as reported.** In the absence of a statutory
write path, the allocation for agent-initiated payments comes from **card network
rules**: the **Visa Rules** edition of **18 April 2026** is reported to make a
cardholder answerable for an agent's actions *"as if the Cardholder initiated
the Transaction"*, and the same rulebook is reported to contain **no dispute
condition specific to an agent-initiated purchase** — such disputes run through
the existing card-not-present process. **Regulation E** is reported not to treat
a transfer as unauthorised where the consumer gave the access device to the
person who initiated it, until permission is revoked; **neither Regulation E nor
Regulation Z addresses an agent exceeding its mandate**, and one review found
**no CFPB or FTC guidance on agent-initiated payments**. ⚠️ Reported, not
confirmed — the Visa rulebook was not read.

📌 **Commercial reading for a North America engagement.** The write path here is
a **contract problem, not an API problem**. A studio cannot sell "build to the
mandated interface" because there is none; it can sell **the policy layer that
the card rules leave to the account holder** — spend ceilings, revocation,
per-agent mandates and an audit trail that survives a dispute in which the
cardholder is presumed responsible. **That is the inverse of the EMEA engagement
shape in the next section**, where the interface is specified and the liability
split is being legislated.

**Adoption, as reported (unchanged in kind from pass 43, re-verified).** Cambridge
CCAF's April 2026 report: **81 %** of surveyed financial-services firms adopting
AI at some level, fintechs ahead of incumbents, industry ahead of regulators.
Deloitte's March 2026 survey puts **at least moderate agentic AI adoption in
financial services at 21 %**, *below* the cross-industry pattern. **FINOS Common
Controls for AI Services** continues to be the named industry-coordination
vehicle (Citi, Morgan Stanley, Bank of America) — **reported, not read**
(`3043-G1`, carried forward for a second pass).

**Open supply measured this pass, first-hand:** **zero** class-B (bank-side) and
**zero** class-D (consent/mandate) artefacts addressed to a US scheme. The only
North America-domiciled artefacts on the plane are
`aws-samples/sample-agentic-serverless-payments` (**MIT-0**, 947 → cut
**796 B / `35fc34e76861`**, 12 ★) and Google's `a2a-x402` (**Apache-2.0**
canonical, 574 ★) — **both on the UNREGULATED agentic rails, neither touching a
bank account.**

#### Pass 45 (2026-12-23) — revocation: the only region where a consent DIES OF OLD AGE, and the rule that says so is enjoined

**The instrument.** The CFPB's Personal Financial Data Rights rule (§1033, final
October 2024) is the only instrument measured this pass that gives revocation
**two** mechanisms rather than one:

- **On request** — when a consumer revokes access, **data access must end
  immediately**, and deletion is the default practice.
- 🥇 **On the clock** — third-party authorisation **expires after one year** and
  must be **renewed**. Nobody has to act for the authority to die.

⇒ **North America is the only region on earth where a payment/data authority
revokes ITSELF.** Everywhere else revocation is an act the payer performs; here
it is also an event the calendar performs.

🔴 **And the rule is suspended.** The compliance schedule that began phasing in
for the largest providers on **2026-04-01** was **enjoined and the rule put under
reconsideration**; one source reports a first compliance date of **2026-06-30
following a court order**, another reports the injunction with no date. **The two
dates are recorded as published and NOT averaged** (this KB's standing rule). A
replacement proposal has been at **OIRA since 2026-08-06** and the reconsideration
explicitly reopens **who may request data, cost allocation, data security and
privacy** — i.e. the consent and revocation terms themselves are in play.

**Supply.** Zero. No US-origin repository on this plane carries a star.
`microsoft/Consent-Package` (MIT, 2 ★) is American and **generic, not financial**.
`stripe-archive/au-becs-debit-payment` (MIT, 12 ★) is American-authored and
**archived**, and its subject is Australian.

**Opportunity.** The one-year expiry is a *product* requirement disguised as a
compliance clause: every US aggregation product needs a renewal journey, a
pre-expiry notice and an evidence trail proving the authority lapsed on time.
**Nobody open-sources a renewal clock.** Sell the clock, not the dashboard.

#### Pass 46 (2026-12-24) — delegation: the region that allocated agent liability in a DEPOSIT ACCOUNT AGREEMENT, and made notified revocation the boundary

**Regulatory posture on this plane: no statute, no scheme dispute right — and the
allocation happened anyway, in private contract.**

- 🥇🥇🥇 **Wells Fargo's Online Access Agreement, §15, effective 2026-11-24.**
  Reported terms: transactions a customer's third-party AI agent initiates are
  treated as **customer-authorised**, the bank **does not monitor, screen or
  review** agent activity, and **§15(e)** reads *"Your use of any AI Agent is AT
  YOUR OWN RISK."* 🔑 **The decisive mechanic: liability reportedly continues
  until Wells Fargo is NOTIFIED that authorisation has been revoked — not until
  the customer switches the agent off.**
- **Citi** is reported to have adopted similar language; **Bank of America** is
  reported to be limiting agent access to consumer deposits while it develops
  protocols to determine liability for AI-authorised payments.
- 🔴 **A California agency is reported to be probing these clauses**, and former
  CFPB Director Chopra's stated position is that liability should sit with **the
  institution or the AI developer**, not the customer, where an agent acts beyond
  what the customer approved. ⇒ **The allocation is contested, not settled.**
- **Regulation E** caps consumer liability for *unauthorised* electronic fund
  transfers, and commentary converges on the gap: **an AUTHORISED agent that makes
  a transaction the customer never intended has no slot in Reg E.** Reg E also
  **excludes wire transfers entirely**, which matters because the Wells Fargo
  terms reach treasury and A/P flows.
- **Visa's rules** are reported to make a cardholder answerable as if they had
  initiated the transaction, with **no agent-specific dispute condition**.
  ⚠️ **Sources conflict on the date** — this KB recorded **18 April 2026** at
  `market.md:12235`; sources this pass say **October 2026**. **Not resolved; logged
  as `3046-G2`.**

🥇🥇🥇 **THE FINDING THAT JOINS PASS 45 TO PASS 46, AND IT IS THE ENGAGEMENT.**
Pass 45's plane was **revocation**; this pass's is **liability**. Wells Fargo
welds them: **liability ends at the moment of NOTIFIED REVOCATION, and the burden
of proving that notice sits with the customer** — *"Wells Fargo wants customers to
prove they've revoked AI agents."* ⇒ **The revocation receipt IS the liability
boundary.** Pass 45 measured that the open tier builds **agent-authority
revocation at 552 ★** and payment-mandate revocation at **1 ★**; pass 46 measures
that **nothing at all records the NOTICE.** 🔑 **A timestamped, non-repudiable
"I revoked this agent and here is proof you were told" receipt is a product that
the largest retail bank in the United States has just made load-bearing, and that
no open artefact emits.**

🔵 **Region-placed and licence-clean:** nothing in half A is US-origin at the head.
`zalando-incubator/agentic-identity-broker` (85 ★, MIT) is EMEA; `Praman` (16 ★,
MIT) and `sutra` (9 ★, MIT) are APAC. **The region with the sharpest contractual
liability rule has no regional open tier answering it.**

#### Pass 47 (2026-12-24) — the defective product: no statute, and the courts are doing it one case at a time

**Regulatory posture on this plane: nothing legislated, a live common-law
expansion, and a federal preemption fight on top.**

- 🥇 **`Garcia v. Character Technologies, Inc.`** (US District Court, M.D. Fla.,
  **May 2025**) — on a motion to dismiss the court **let product-liability claims
  proceed by treating a large language model as a PRODUCT rather than a service.**
  This is the hinge: US software has historically sheltered under contract law as
  a licensed *service*, and that shelter is what the AI cases are testing.
- **Design defect is the theory that is working**, on the argument that the
  product posed a foreseeable risk — so far applied to chatbots shipped without
  guardrails.
- **California AB 316** forecloses an "AI did it" categorical defence; **SB 243**
  covers companion chatbots. Plaintiffs are citing both to establish
  foreseeability and what safety features were reasonable.
- **A federal executive order seeking to preempt state AI regulation is
  contested**, and commentary holds it does not immunise firms in 2026.

🔴 **Declared gap, not silence: nothing in this search touched financial-sector
AI.** Credit decisioning, trading, robo-advice and the CFPB's posture toward
product liability for those tools returned **nothing**. The plane is real in the
US and **its application to banks is unmeasured** — `3047-G4`.

**Opportunity — North America.** The exposure here is **discovery**, not
disclosure: there is no art. 9 order to answer, but US civil discovery is broader
than anything in the PLD. A bank operating on both sides of the Atlantic needs
**one** evidence register that satisfies an EU art. 9 order *and* US discovery.
Pattern 175 builds it; this region is the reason it must not be EU-shaped only.

#### Pass 48 (2026-12-24) — the region with no AI-log clock at all, where the duty arrives through securities record-keeping instead

**North America has no analogue to AI Act art. 19.** There is no federal rule
setting a retention period for a high-risk AI system's automatic logs, and
**April 2026 made that wider, not narrower**: the FDIC, Federal Reserve and OCC
issued revised model risk management guidance that **excludes generative and
agentic AI from its scope**, on the grounds that those models evolve too fast.
That is simultaneously a real opening and a real hazard — **no model-risk
ceiling, and no safe harbour either.**

Where the duty does come from is **securities record-keeping**, not AI law. The
open tier for it is close to nothing:

| Probe | Repos | Head | ★ | Licence (bytes) |
|---|---|---|---|---|
| `sec 17a-4` | **9** | [`linus10x/agent-evidence-ledger`](https://github.com/linus10x/agent-evidence-ledger) | **1** | **MIT** 1,071 B `037df8cb655d` |
| `worm storage compliance` | **6** | `georgelolu/worm-storage-evaluation` | **1** | not read — single-author evaluation project |
| `regulatory retention mapping` | **0** | — | — | — |

⚠️ **Secondary-grade, flagged:** the specific retention periods under SEC Rule
17a-4 and the FINRA equivalents were **not verified against primary text** — every
non-GitHub host was blocked this session. **Do not quote a number of years for
North America from this file.** What is measured here is the *open tier* (9 and
6 repositories, both headed by 1-star projects), not the statute.

**Voluntary instruments, which is what the region has instead of rules:**
- **February 2026** — Treasury, the Financial Services Sector Coordinating
  Council and the Cyber Risk Institute released a **voluntary** AI risk
  management framework, developed with input from **108 institutions**.
- **FINOS**, backed by **Citi, Morgan Stanley and Bank of America**, is defining
  vendor-neutral controls for AI adoption in financial services. 🔑 **This is
  the one to watch for a studio**: an industry body writing controls in the open
  is the closest thing the region has to a checkable obligation.
- **Executive Order 14405**, "Integrating Financial Technology Innovation into
  Regulatory Frameworks" — the deregulatory direction of travel.

**Adoption (CCAF, April 2026):** 81 % of surveyed firms adopting AI at some
level, **40 % at advanced adoption**, against fintechs **47 %** vs incumbents
**30 %**. US firms report **65 %** of AI use cases in active deployment against
61 % globally. Regional fintech revenue ≈ **US$310 bn** (McKinsey, 2026).

🔑 **The engagement shape here is the inverse of EMEA's.** In EMEA the clock is
given and the tooling is missing. In North America **the clock itself is the
deliverable**: a client has to derive its own retention period from securities
and banking record-keeping rules, because no AI regulator will supply one.


### EMEA

**Regulatory posture: the most demanding in the world, with a hard date.**

- **CORRECTION (2026-11-21): the Annex III high-risk deadline is 2 December
  2027, not 2 August 2026.** The **Digital Omnibus, Regulation (EU) 2026/1744**,
  deferred stand-alone Annex III obligations — which explicitly cover
  **creditworthiness assessment and credit scoring** and **life and health
  insurance underwriting** — to **2 December 2027**. Annex I embedded systems
  move to **2 August 2028**. The prior revision of this file stated 2 August
  2026 as a hard, non-negotiable date and built its headline recommendation on
  it; that date is no longer operative. This correction is corroborated across
  the gaming, enterprise and legal KBs in this family, which recorded the same
  post-Omnibus timeline independently.
- **What did *not* move, and is therefore what you can actually sell against:**
  **Article 50 transparency obligations have been in force since 2 August 2026**,
  the **2 December 2026 watermarking deadline stands** (eleven days away), and
  the new prohibitions remain on their own track. Legacy systems placed on the
  market before the new dates are caught only if **substantially modified**
  afterwards — which makes "is this change substantial?" a live advisory
  question right now.
  (Vendor blogs also list fraud detection as high-risk; that is a vendor claim,
  not an Annex III item.)
- **DORA** has been in force since **17 January 2025** and treats AI systems and
  AI vendors as ICT assets and services under its risk, incident-reporting and
  third-party rules. The two regimes are complementary: DORA covers ICT risk and
  resilience testing, the AI Act adds risk classification, conformity assessment,
  transparency and human oversight.
- **GDPR Article 22** on solely automated decisions still applies, and the recast
  **Consumer Credit Directive** covers automated creditworthiness assessment from
  **20 November 2026**.
- DORA imposes **no blanket EU-residency requirement** on ICT third parties.
  Vendors pushing on-premise AI as a compliance necessity are selling a
  commercial angle, not a legal one — worth knowing when a client has been told
  otherwise.
- **The designated critical ICT third-party providers are now named.** The first
  DORA list, published **18 November 2025**, names **19 providers**, including
  **Accenture, Amazon Web Services EMEA, Bloomberg, Capgemini, Deutsche Telekom,
  Google Cloud EMEA and IBM**. Two consequences: the model and cloud providers
  under a bank's agent stack are directly supervised entities, and **two of the
  consultancies in the players table above are themselves on that list** — which
  is a conflict a client can be walked through.
- **Supervisor-level signals:** Germany's **BaFin** issued non-binding guidance
  in **January 2026** placing AI inside DORA-compliant ICT risk frameworks.
  **AI Act Article 9(10)** expressly permits integrating AI risk management into
  existing DORA ICT procedures, and the Act grants derogations where equivalent
  financial-services requirements already exist — so the compliance work
  consolidates rather than doubling. For high-risk AI in finance the **national
  financial supervisor is generally the market surveillance authority**.

#### EMEA adoption numbers — the "does not exist publicly" gap, closed 2026-11-22

The 2026-11-21 revision closed with: *"Four searches across two passes have
produced regulation in depth and no reliable EMEA-specific adoption statistics…
An informed gap: the EMEA adoption number does not appear to exist publicly at
region-segmented granularity."* **That conclusion was wrong, and the correction
is instructive: the numbers are published by supervisors, not by market
researchers, so a market-research query will never find them.**

**United Kingdom — Bank of England / FCA, *Artificial intelligence in UK
financial services 2026*, published 26 October 2026.** The third edition of a
survey that is the single best region-segmented AI dataset in this file:

| Measure | 2026 | Prior |
|---|---|---|
| Firms using AI | **86%** | 75% (2024 survey) |
| Respondents | 196 total; 105 on the full questionnaire | — |
| Firms with **AI agents in production** | **~80%** (of full-survey respondents), mostly decision support | not asked in 2024 |
| Agents running with **broad autonomy** | **~2%** | — |
| Generative AI as a share of reported AI systems | **56%** | 17% foundation models (2024) |
| Firms with firm-wide AI policies | 94% (full-survey) | — |
| Firms with centralised AI/model-risk governance forums | 84% | — |
| Citing information security and operational resilience as the main third-party AI obstacle | 40% | — |

Two figures that look like the headline but are not: among short-form
respondents the adoption figure is **73%**, and for small firms specifically it
is also **73%**. Quoting 86% at a small firm overstates its peer group by 13
points. Sources also disagree on two secondary figures — "every responding UK
and international bank uses AI, 93% of insurers", and third-party share of key
systems at 53% — which are recorded here as **unconfirmed**.

**Euro area — ECB.** A February 2026 ECB Banking Supervision speech states that
**more than 85% of significant institutions already use AI in some form**, with
adoption rising year on year. The **November 2026 Financial Stability Review**
adds the maturity split: euro-area banks have moved from experimentation to
operational deployment, mostly generative AI, while **agentic AI remains
largely at pilot or planning stage**, with banks naming autonomy, model drift
and lack of explainability of *actions* as the distinctly agentic risks. The
ECB's Supervisory Board is reported to have asked significant institutions for
an **action plan on AI-related risk by 31 October 2026** — a dated supervisory
demand that has already fallen due.

**EBA / operational resilience.** The share of banks reporting no attack that
resulted in, or could have resulted in, a major ICT incident **rose to 56% in
H1 2026 from 49%** in the previous half; roughly **one in five bank cyber
incidents originates at a third-party provider**. That second number is the
DORA third-party argument in one statistic, and it is a supervisor's number
rather than a vendor's.

**Why this is better evidence than the global survey.** Three independent
supervisory sources in two jurisdictions converge on the same picture: adoption
**85–86%**, agents widely present but **~2% autonomous**, third parties as the
binding constraint. The UK 86% and the euro-area 85% are measured on different
populations and agree anyway.

**Measurement caveat, declared.** `bankofengland.co.uk` **does not resolve from
this environment** — it is outside the session's allowed network domains — so
the primary PDF could not be opened. Every figure above is from secondary
reporting, four independent outlets agreeing on the headline numbers. This is a
**declared gap, not a primary verification**, and it should be re-run from a
session that can reach the primary host before any figure is put in front of a
client.

**Opportunity, restated after the deferral.** The honest read is that the
time-boxed compliance scramble this file previously sold has been pushed to
**2 December 2027**, and some of that budget has moved with it. What replaces it
is better qualified, not weaker:

1. **The recast Consumer Credit Directive came into application on
   20 November 2026 — yesterday.** It covers automated creditworthiness
   assessment and it is live *now*, while the AI Act's credit-scoring
   obligations are not. For a lender client this is the binding instrument on
   the table today, and it is the one to lead with.
2. **Article 50 transparency (in force since 2 August 2026) and the
   2 December 2026 watermarking deadline** are immediate and unmoved.
3. **The deferral itself is sellable as runway.** Annex III conformity work for
   credit scoring is now a 12-month programme that can be done properly —
   technical documentation, conformity assessment, post-market monitoring —
   rather than a scramble. Clients who were told "August 2026 or else" have been
   mis-sold a deadline and will need the schedule rebuilt. **Go and tell them
   the date moved**: it is the most useful call anyone will make to a European
   head of credit risk this quarter, and it is a credible opening precisely
   because it costs the client nothing.
4. **DORA is the part with no deferral at all** — in force since January 2025,
   with named supervised providers. Per-decision audit trails for agent actions
   are a DORA deliverable regardless of what the AI Act does.

#### Pass 4 (2026-11-22) — an obligation in force with two zero-star repos against it

**Verification of Payee is the clearest open opportunity in this file.** Under
the Instant Payments Regulation, VoP has been **mandatory for euro-area payment
service providers since 9 October 2025**, on standard *and* instant transfers,
with the name-match returned inside a **five-second** budget. The Eurosystem's
own service builds on solutions developed by **Banco de Portugal and Latvijas
Banka**, aligned to the European Payments Council's VOP scheme.

Open source against that obligation, measured this pass:
`verification of payee VoP SEPA` → **`total_count: 2` worldwide**, both zero
stars (`softvasco/payee-match`, MIT, pushed 2026-11-21;
`untitledfinancial/dpx-compliance-public`, BSD-3-Clause).

A legally mandated, latency-bounded, name-matching problem — *explainable
fuzzy matching*, which is squarely an AI engagement — with essentially no
open supply. Compare the AML gap that took three passes to close and turned out
to be a vocabulary artefact: this one was tested under the standard's own name,
the scheme's name and the abbreviation, and it holds.

**Dates to handle with care.** Sources conflict on the non-euro-area extension:
the ECB gives **9 July 2027** for VoP in non-euro Member States (and 9 January
2027 for receiving instant payments), while KPMG writes **1 January 2027** for
the EEA extension. Published unresolved — check the regulation text or the
national supervisor before citing either. This is the same discipline applied to
the Colorado conflict in the gaming and legal KBs.

**The format layer is European-built and permissive**, which makes an EMEA
engagement unusually well-tooled: `viafintech/camt_parser` (MIT, Berlin),
`inisos/bank4j` (MIT, France), `wolph/mt940` (BSD-3), and
`ministryofjustice/bai2` (MIT) — the last **copyright HM Government, Ministry of
Justice Digital & Technology**. A UK government department maintaining a bank-file
parser in the open is a provenance argument that survives procurement review.

**Adoption context (consultancy sources, treat as directional):** Deloitte
reports growing model use among EMEA banks and insurers with the sharpest
growth among smaller institutions, fraud detection and customer experience as
the leading use cases, and persistent governance gaps. Celent, via AWS, puts
67% of banks planning customer-facing generative AI services in 2026. These sit
alongside the supervisor-published figures recorded in pass 3 (BoE/FCA 86%
adoption, ~2% broad autonomy), which remain the more rigorous numbers.


#### Pass 5 (2026-11-22) — e-invoicing is the region's agent surface, and it is already permissive

EMEA is the only region where the **statutory document formats are
multi-country**, and that single structural fact is why it has the best
permissive filing tooling in this KB.

| Format | Scope | Library | Licence | Stars |
|---|---|---|---|---|
| EN 16931 | EU semantic standard for electronic invoicing | `josemmo/einvoicing` | MIT | 180 |
| Peppol BIS 3 / UBL | the Peppol network, EU-wide plus AU/NZ/SG | `num-num/ubl-invoice` | MIT | 143 |
| Inline XBRL | UK statutory accounts → Companies House, HMRC | `kanedata/ixbrl-parse` | MIT | 72 |
| SAF-T | OECD tax audit file — PT, PL, NO, AO and others | `SimansoftMZ/SAF-T` | MIT | 8 |

A library for EN 16931 serves every EU member state; a library for Brazil's
SPED serves Brazil. The addressable developer population differs by an order
of magnitude, and the open-source supply tracks it exactly. **This is why an
EMEA filing engagement starts from adoption and a LATAM one starts from
integration** — see the regional comparison in `verticals/solutions.md`.

The normative Peppol specification repository, `OpenPeppol/peppol-bis-invoice-3`
(158★), carries **no determinable licence**: every root-path probe returns 404
across all four branches, so absence is not even measured. Treat as
specification, read-only; build against the two MIT libraries.

**Adoption and governance, secondary sources.** Deloitte's EMEA Model Risk
Management survey puts fraud detection and customer experience as the most
frequent AI use cases with governance gaps persisting, and has smaller
institutions closing the gap on larger ones. A Celent figure relayed by AWS has
**67% of banks planning to launch customer-facing generative AI services in
2026**. Deloitte also notes the UK and EU are diverging on AI-specific rules
while existing conduct, operational-resilience and GDPR obligations continue to
bind regardless — consistent with the DORA consolidation point this file
already records under AI Act Art. 9(10). CCAF has **data privacy and protection
as the top perceived AI risk at 73%**, which is the single most quotable number
for a European client conversation.

The region's own numbers already in this file stand and are the stronger
argument: 61% in-house adoption, the highest in the world, against **only 14%
with specialised legal/financial AI actually implemented**. Four of five
institutions using AI cannot document what it does, in the jurisdiction that
requires documentation.


#### Pass 6 (2026-11-25) — the ECB deadline has PASSED, and MiFIR/EMIR is the emptiest plane in this KB

**The deadline correction, applied the way pass 4 taught this KB to apply it.**
Secondary sources report that every significant European institution had to
submit **AI-cybersecurity action plans to the ECB by 31 October 2026**. That
date is **25 days in the past as of this pass.**

Pass 4 of this file built its headline regional recommendation on a date that
subsequently moved, and pass 6 of the KB named that as the flagship failure.
The same discipline applies in the other direction: **a date that has passed is
not a selling opportunity, it is a status.** The EMEA conversation is no longer
"we will help you prepare the plan". It is:

- the plan was filed — **can the institution evidence that it is executing it?**
- what did it commit to, and what is the gap between the commitment and the
  running estate?
- an action plan filed with a supervisor is a **testable artefact**. Reconciling
  a filed commitment against reality is precisely the control-and-evidence work
  this KB has identified as the convergent deliverable.

**AI Act calendar — cross-KB corroboration, and it matters.** An independent
EMEA source states the French regulator becomes a **Market Surveillance
Authority under the AI Act as of 2 December 2027**. The legal KB, researching
separately on 2026-11-25, recorded Regulation 2026/1744 as delaying Annex III
to **2027-12-02** and flagged the AI Act calendar as *in conflict, verify
against EUR-Lex*.

**Two independent research paths produced the same date.** That raises
confidence materially — but both are secondary sources, so the instruction
stands unchanged: **verify in EUR-Lex before this date enters client
material.** What it does settle is the direction: the Annex III financial
obligations are **later than the 2026 dates this KB once built on**, and any
engagement sequenced against an August 2026 Annex III date is sequenced wrong.

The AI Act reaches financial services through two named high-risk use cases —
**creditworthiness assessment** and **life/health insurance pricing** — with
DORA governing resilience and third-party AI dependency and GDPR governing
automated decision-making. Those three instruments, not an AI strategy, are
what an EMEA engagement is documented against.

**Adoption and the supervisory gap.** 81% of surveyed financial firms are
adopting AI at some level, while **48% of the 130 regulatory authorities
surveyed are still "Exploring" or not engaged with AI at all**. The UK FCA's
chief executive has argued publicly that the traditional rulemaking cycle
"doesn't work" in an era of fast-moving technology. Read together: the
institutions are ahead of their supervisors, and the supervisors know it. That
is the condition in which **a well-documented control framework becomes a
negotiating asset**, because the examiner has no better one to impose.

**MiFIR and EMIR: the emptiest plane this KB has measured.**

| Regime | Open-source supply measured 2026-11-25 |
|---|---|
| MiFIR RTS 22 transaction reporting | **2 results total**, both unlicensed, one archived |
| EMIR REFIT trade reporting | **6 results**, best has 1 star, no licence file |
| SFTR | nothing distinguishable from the above |

Both regimes are specified to the field. Both are one-way submissions to a
single destination — and in both the firm usually **cannot submit directly**: a
licensed ARM or trade repository stands in between and sells that layer. So
there is no library to adopt and no second implementation to test against.

This is the sharpest regional instance of the pass-6 law, and EMEA is where the
resulting engagement shape sells first, because MiFIR and EMIR are EMEA
regimes: **reconcile before the ARM and reconcile after it.**
`amol-vishwarupe/EMIR` (1★, no licence, pushed 2026-08-08) packages 50
ESMA-style functional validation rules — **a design reference for what those
checks are**, not a dependency. Read it, then implement against the client's
trade store.

**Middle East and Africa — secondary sources, placed honestly.** AI regulation
is described as nascent but fast-moving: the UAE's National AI Strategy 2031
and AI Ethics Guidelines, Saudi Arabia's SDAIA framework. In Africa, a
Ghana-focused review names ABSA Bank Ghana, Stanbic Bank and Ecobank deploying
AI for chatbots, predictive customer analysis and anti-fraud. None of these are
binding financial-sector AI rules, and this KB should not imply they are.
#### Pass 7 (2026-11-25) — EIOPA folds AI into Solvency II, and the dead consortium was European

**EIOPA had zero mentions in this KB before this pass.** That was the single
largest named-regulator gap in the file.

**The governance instruction, and it is the opposite of a separate AI regime.**
EIOPA's **Opinion on AI governance (August 2025)** tells insurers to govern AI
**inside the existing Solvency II governance and risk-management framework**,
not in a parallel AI track. For an engagement this is unusually good news and
should be said plainly: **the client already owns the control framework**; the
work is extending Solvency II system-of-governance artefacts to cover AI
systems, not inventing an AI governance function. That is a scoping argument,
and it is cheaper and more credible than a greenfield AI-governance programme.

**Adoption, and the PoC ceiling.** An **EIOPA survey (February 2026)**,
as summarised by secondary sources, found **approximately two-thirds of
European insurers using or actively piloting generative AI, with the majority
of deployments still at proof-of-concept stage**. That is the same
adoption-versus-production split this KB measured for EMEA banks (61% in-house
adoption against 14% with specialised AI actually implanted) — **so the EMEA
pattern now holds across both banking and insurance: high adoption, low
production, and the gap is governance evidence.**

**Pending, and worth watching with a date attached.** EIOPA's 2026 work
programme includes supporting AI Act implementation, delivering **Guidelines on
AI**, and developing measures against **discriminatory AI practices**. The
Guidelines are **not yet published**. An insurer pricing engagement started now
should be built so the documentation can be re-pointed at those Guidelines when
they land.

**Two prudential items, both secondary and both flagged.**
- EIOPA Chair **Petra Hielkema**, in a speech dated **2026-11-19**, warned that
  AI could **amplify correlated cyber losses across many firms at once**,
  challenging insurance models built for isolated rather than systemic shocks.
  This is a *pricing and capital* concern, not a compliance one, and it is the
  first item in this KB where AI is the **insured peril** rather than the tool.
- **Commission Delegated Regulation 2026/269** is reported to cut the
  spread-risk capital charge on securitisations (≈46% → ≈22% for a three-year
  non-STS position) from **2027-01-30**. Secondary source, illustrative figure.
  **Verify in EUR-Lex before any capital-impact claim.**
- **EU AI Act Annex III** classes **life and health insurance pricing and risk
  assessment** as high-risk, with obligations reported from **2026-08-02**. The
  AI Act calendar conflict pass 6 recorded (Reg 2026/1744) is unresolved —
  **check EUR-Lex, do not quote a date from a vendor page.**

**The regional finding on code: the permissive insurance core was a European
consortium, and it is dead.** `aposin` — the **Open Source Insurance
Alliance** — published `openinsuranceplatform` (Apache-2.0, 93★, 34 forks) and
`CalculusPrime-PnC`, a P&C rating engine (Apache-2.0). **Last pushes
2019-11-27 and 2019-11-28.** Five of the org's eight repos self-label
`ARCHIVED:`. Europe is therefore the region that *tried* the shared permissive
core and the region whose attempt stands as the cautionary precedent. Say it
that way to a European carrier: **the alliance route has been tested here.**

**EMEA-placed assets that are alive:**

| Asset | Repo | Licence (read) | Note |
|---|---|---|---|
| ChainLadder (R) | https://github.com/mages/ChainLadder | **GPL (>= 2)** in `DESCRIPTION`, no `LICENSE` file | On CRAN since 2008, still maintained. Copyleft — oracle, not dependency |
| turkactuary-mcp | https://github.com/afsharid/turkactuary-mcp | **Apache-2.0** (201 L) | **Türkiye insurance regulation search + actuarial calculation over MCP.** The only Turkey-placed insurance asset in this KB. 3★ — a seed, but it is the regulator's corpus as configuration |
| openIMIS | https://github.com/openimis | **AGPL-3.0 + Swiss governing-law / Berne-forum rider** | Swiss-governed; health and social protection only |

#### Pass 8 (2026-11-25) — the region's statistical code is copyleft, and a 2031 deadline entered the file

**The finding that changes how an EMEA proposal must be written.** This KB's
legal sibling established that in EMEA *the state publishes code, and it
publishes it MIT* (HMCTS, 1,827 repositories). The statistical layer **inverts
the licence half of that finding**:

| Publisher | Repos | Licence | Class |
|---|---|---|---|
| **Eurostat** (European Commission) | 95 | **EUPL-1.1 / EUPL-1.2**, near-uniformly | **Copyleft** |
| **BIS** (Basel) | 11 | **Apache-2.0**, uniformly | Permissive |

`eurostat/gridviz` (250★), `eurostat/searoute` (254★), `eurostat/eurostat-map`
(110★), `eurostat/Nuts2json` (92★) are all EUPL-1.2, and Eurostat's own SDMX
client `eurostat/restatapi` declares **EUPL** in its `DESCRIPTION` while GitHub
reports no licence at all. The permissive Eurostat route is the *community*
client, `rOpenGov/eurostat` (**BSD-2-Clause**, 257★ — the most-starred asset on
either side).

**EUPL-1.2** is an OSI-approved European Commission copyleft licence, published
in 23 languages, with a compatibility list permitting relicensing to specified
copyleft licences. **286 lines / 13,826 B**, newly entered in this KB's licence
table. It is usable and it is reciprocal: isolate it behind an interface, as
Pattern 18 prescribes for country-specific format libraries, and never link it
into a proprietary core.

> **Stated for a client conversation: "European public-sector code" is not a
> licence posture. The Commission's statistical office defaults to copyleft and
> the Basel-based bank for central banks defaults to permissive. Verify per
> publisher, every time — the default follows the institution's legal culture,
> not the sector.**

**The densest MCP coverage in any region is EMEA**, and it arrived in the last
few months:

| Authority | Repo | Licence (verified) | ★ | Push |
|---|---|---|---|---|
| ISTAT (Italy) | https://github.com/ondata/istat_mcp_server | MIT (20 lines) | 24 | 2026-11-22 |
| TÜİK (Türkiye) | https://github.com/orhoncan/tuik-mcp | **No licence file** | 16 | 2026-09-20 |
| ECB | https://github.com/scka-de/ecb-mcp | MIT (20 lines) | 4 | 2026-03-31 |
| Eurostat/ISTAT/OECD/ECB (library) | https://github.com/ondata/opensdmx | MIT (20 lines) | 58 | 2026-11-25 |

`tuik-mcp` has **no licence file** across 12 filenames and 3 refs — at 16★ it is
the most-starred unlicensed asset on this plane. If Turkish data is in scope,
write the client.

**A new dated item, long-horizon: the ECB's Integrated Reporting Framework
(IReF).** Announced June 2026, with a **one-year pilot from Q2 2030** and
**official IReF reporting commencing Q2 2031**. Recorded for two reasons: it is
a reporting-consolidation programme of exactly the kind this KB's Pattern 18
addresses, and it is far enough out that it belongs in a roadmap rather than a
pipeline. **The source does not state whether IReF relies on SDMX, and that has
not been assumed** — pass 6's lesson that a date is not a durable fact applies
equally to a dependency.

**UK — recorded, and flagged as unverified at source.** A **Financial Services
AI Adoption Plan** was published **14 July 2026**, framing scaling AI as a
strategic priority, with a cited figure that 21% of firms in the financial and
real-estate sectors had already adopted AI in early 2025. **`www.gov.uk` is
outside this session's permitted network domains**, so this could not be read
at its primary source and is secondary-sourced from search results. **Verify
before quoting it to a client**, and note that the UK plan sits alongside the
BoE/FCA survey of 26 October 2026 already recorded in this file — that survey
remains the rigorous UK dataset.

**EMEA adoption, building on pass 5 rather than restating it.** Pass 5
measured EMEA at 61% in-house adoption against 14% with specialised AI actually
deployed. The 2026 European Parliament framing adds the mechanism: institutions
have used classical machine learning for years and are **gradually
experimenting** with generative AI. One structural constraint worth carrying
into a pitch: much of the AI value chain — cloud infrastructure, semiconductor
manufacturing, frontier models — **remains concentrated outside both the UK and
the EU**, which is an argument for engagements that own the *control and
evidence* layer rather than the model layer.


#### Pass 9 (2026-11-25) — the region's supervisory-reporting asset, and two copyleft traps

**Adoption, newly measured.** A source citing an ECB speech reports that
**more than 85% of banks under European banking supervision use AI**, with
generative and agentic use still growing. That is the highest adoption figure
this KB has recorded for any region, and it sits alongside the EMEA pattern
already on file: highest in-house adoption, far lower specialised-AI
deployment, most firms on generic tools. *Secondary source; the ECB speech
itself was not read.*

**DORA, quantified.** In application since **17 January 2025**, covering
approximately **22,000 EU financial entities** — banks, investment firms,
insurance undertakings, payment institutions and trading venues — with AI tools
counted as **ICT services** subject to contractual and incident-reporting
requirements, and **19 critical ICT providers** (AWS, Microsoft, Google Cloud,
IBM and Oracle among them) under direct ESA oversight. *Secondary.*

**The AI Act interaction, and this is the item most likely to change a proposal
in this region.** Sources report that the AI Act **provides derogations for
financial institutions** on quality-management-system and monitoring
obligations where equivalent requirements already exist under financial
services law. If that holds, a bank's existing governance apparatus is not
merely helpful evidence but a **partial substitute** for the AI Act's own
management-system duties — which changes the EMEA pitch from "build an AI
governance programme" to "map your existing one onto the Act and document the
equivalence." **Treat as a secondary-sourced claim to verify against the Act's
text before it is used in a proposal**, because the commercial difference is
large.

**The date conflict this KB has carried since pass 6 persists.** High-risk
obligations from **2026-08-02** under the original calendar, versus deferral of
**credit scoring and life/health insurance** to **2027-12-02** under the
Digital Omnibus amendment, with general-application and transparency duties
still from August 2026. **Still not verified against EUR-Lex.** Third pass
carrying it.

**New EMEA asset, and it is the best-shaped filing asset found since
`kanedata/ixbrl-parse`.** `Meaningful-Data/xbridge` (**Apache-2.0**, 10★, 129
refs, pushed **2026-11-25 at 16:34 UTC**) converts **XBRL-XML to XBRL-CSV for
EBA taxonomies** — the COREP/FINREP submission path, sitting directly on the
EBA's own migration between the two encodings. It was found only after `corep`
as a query proved unusable (3,897 results led by `nodejs/corepack` at 3,856★);
the working query was `eba taxonomy`. At 10★ it is invisible to every thematic
sweep this KB runs.

This is a textbook instance of the KB's best-shaped agent workload: an external
deadline, a machine-checkable output, a named supervisor, and an obligation the
client cannot opt out of. See Pattern 18 (statutory filing, regionalised) —
EMEA now has a fourth format library alongside EN 16931, iXBRL and SAF-T.

**Two copyleft traps in this region's capital plane, and both are easy to walk
into.** SA-CCR under CRR2 has `sa-ccr/SACCR` (**GPL-3.0**, 7★, R, pushed
2026-11-14) as its most complete implementation; the permissive alternatives
are `henrik-lauritsen-ch/SACCR-BCBS279` (MIT, **2★**, dead since 2023) and
`danielep71/K-SACCR` (**MPL-2.0**, 1★, an Excel/VBA toolkit for SA-CCR
benchmarking and validation under CRR and Basel, pushed the day of this pass).
FRTB has exactly one calculator anywhere — `frtb-net/FRTB`, **AGPL-3.0**, 13★ —
so **the FRTB plane has no permissive option at all** and a hosted client
platform cannot include it.

**`OpenGamma/Strata`** (Apache-2.0, `v2.9.4`, 3,029 refs) is the region's
contribution to the valuation plane and the only permissive library independent
of QuantLib — which makes it the differential oracle for the whole stack
(Pattern 28). Its star count is **not measurable**: `search/repositories`
returns HTTP 422 for the `OpenGamma` org.

**`optbinning`** (Apache-2.0, 538★, pushed 2026-11-22), the most
feature-complete credit-scorecard library found, is EMEA-authored — the
region's only entry in the judgment plane this pass opened, against three
APAC ones.

#### Sustainable finance and climate risk — pass 10 (2026-11-28)

**Regulatory posture: the issuer duty was cut hard and the bank duty was
raised in the same year. This is the region where the scissors is widest.**

- **Omnibus I is law and it has a number: Directive (EU) 2026/470.** Council final approval **24-Feb-2026**; entered into force **18-Mar-2026**; CSRD transposition due **19-Mar-2027**.
- **New thresholds: more than 1,000 employees *and* more than €450M net turnover** — the employee threshold came down from the 1,750 in Parliament's negotiating position.
- **Scope cut estimated at 80–90%.** Sources differ (one says ~90%, another ~80%); both are secondary. **Quote the range, refuse the single number** — this KB's standing rule on sizing applies to scope counts too.
- Listed SMEs are **out of mandatory scope** and may report voluntarily on the VSME standard. Subsidiary exemptions remain, with a 12-month transition for newly acquired subsidiaries. **The Commission's power to adopt mandatory sector-specific ESRS was removed**, and **mandatory reasonable-assurance was dropped**. Full effect for financial years beginning on or after **1-Jan-2027**; Member States may exempt wave-1 companies for FY2025 and FY2026. The Commission must reassess scope by **April 2031**.
- **Meanwhile the bank duty hardened: EBA/GL/2025/01.** Applies to large institutions from **11-Jan-2026**; to SNCIs and other non-large institutions no later than **11-Jan-2027**. It treats ESG factors as **drivers of traditional risks** — credit, market, operational, reputational, liquidity, business-model and concentration — over a horizon of **at least ten years**, requires ESG risk in risk appetite and in **ICAAP and ILAAP**, and requires materiality assessment **at least annually** (every two years for smaller, less complex banks). *One secondary source says the ECB will apply the guidelines strictly from 1-Apr-2026; that date could not be verified against EBA or ECB material and is flagged, not carried.*
- **Pillar 3 ESG templates are the data demand.** Per secondary sources they require counterparty **Scope 1, 2 and 3** emissions, **financed-emissions intensity by sector**, **GAR**, **BTAR** and **physical-risk concentration**. Verify against the EBA ITS and the CRR3 Art. 449a timetable before quoting — a January-2026 Pillar 3 deadline **could not be confirmed**.

**The sellable artefact.** A bank inside EBA/GL/2025/01 must source
counterparty emissions from a population that Omnibus I has just released
from reporting them. The deliverable is therefore an **estimation-and-provenance
pipeline**, not a reporting pipeline: deterministic extraction where a filing
exists, documented proxies where it does not, and lineage per datapoint. See
`compose/patterns.md` Pattern 12.

**Supply note:** EMEA is the origin of most of this plane's permissive supply —
`os-climate/physrisk` is driven in part from BNP Paribas (a named June-2026
FINOS talk on bringing physical risk in-house), `financial-entity-cleaner`
carries a BNP Paribas copyright (though it is **archived**), and
`aimabel-ai/esrs-xbrl-parser` (ISC) is from The Climate Action Agency AB,
Sweden. **EMEA leads this plane on supply as well as on duty.**

**Demand context:** EY reports only **9%** of European FS firms rank themselves
ahead of the curve on AI; Celent via AWS puts **67%** of banks planning
customer-facing generative AI in 2026; Thoughtworks reports **27%** have
embedded AI into core architectures. Deloitte's EMEA model-risk survey covered
**87 banks and 49 insurers** and found adoption most frequent in fraud
detection and customer experience with persistent governance gaps.


#### Pass 11 (2026-11-29) — open finance: payment data survives, open *finance* does not, and the code stops at the licence boundary

**The regulatory fact that resets the EMEA pitch.** **FIDA** — the Financial
Data Access Regulation, the EU's open-*finance* law — is on the European
Commission's list of pending proposals it intends to withdraw (reported as one
of 18, within six months). It had sat with lawmakers over three years with no
trilogue since June 2025; the compensation mechanism between data holders and
data users was the sticking point, and a reported April-2026 attempt to phase
access in over 24/36/48 months failed on member-state split. **It is not yet
formally withdrawn.** Meanwhile **PSD3 / PSR** advance: provisional agreement
27 November 2025, ECON approval of the agreed text 5 May 2026, Council
first-reading positions 29 October 2026, Parliament second reading
**indicatively 14 December 2026**.

**What that means concretely:** payment-account access survives under
PSD3/PSR. **Savings, investment, pension and insurance data lose their legal
route** — GDPR portability and bilateral contractual APIs remain, and nothing
else. An EMEA open-finance proposition built on anything beyond the payment
account now rests on commercial agreement, not statute.

**The supply measurement, and it is the sharpest finding of this pass.** Three
*independently authored* MIT personal-banking MCP servers were found, and all
three reach European bank data through the **same commercial regulated
aggregator**:

- `cver-me/EU-Open-Banking-MCP` — MIT (21 L / 1,093 B), 3★, 2026-11-20 — via
  Enable Banking, optionally TrueLayer for UK
- `noskillish/bankmcp` — MIT (21 L / 1,066 B), 336★, 2026-10-22 — via Enable
  Banking, which it describes as wrapping 2,700+ European banks in one PSD2 API
- `elcukro/bank-mcp` — MIT (21 L / 1,078 B), 55★, 2026-02-23 — 5 providers,
  15,000+ institutions, US and Europe

**The clause this produces.** Open source can publish the client; it cannot
publish the *authorisation*. PSD2 account access requires an authorised TPP,
and a licence to operate is not forkable. So in EMEA the permissive layer
terminates at the aggregator boundary by **regulatory** construction, not for
want of contributors — and three of three independent authors hitting the same
boundary is the evidence, not one author's convenience.

**The copyleft wall above that boundary.** The deployable EMEA stack is
AGPL-3.0, byte-verified by title line: `adorsys/xs2a` (661 L / 34,523 B,
154★), `adorsys/open-banking-gateway` (344★), `adorsys/XS2A-Sandbox` (81★).
Permissive exceptions worth knowing: `adorsys/xs2a-connector-examples`
(Apache-2.0, 201 L / 11,344 B, 17★) and `adorsys/keycloak-config-cli`
(Apache-2.0, 1,227★, 2026-11-24 — not open-finance-specific, but it is how you
configure the FAPI-compliant authorisation server you will inevitably run).

**UK, and it is the mirror image of Brazil.** The UK conformance suite is
**MIT** and alive (`OpenBankingUK/conformance-suite`, 2026-11-18); the UK
**specifications** carry **no licence file at root**
(`OpenBankingUK/read-write-api-specs`, 110★, 439 refs). You may fork the thing
that decides correctness; you may not redistribute the thing it decides
against.

**EMEA opportunity.** Two sellable pieces, both narrow and both real: (1)
*migration assurance* for PSD2→PSD3/PSR on the UK MIT conformance suite plus
the OIDF suite, with the December 2026 vote as the date that creates the
budget; (2) *open-finance-without-FIDA* — bilateral data agreements for
savings/pension/insurance data, where there is now no statutory API and
therefore no standard to wait for. Do **not** pitch FIDA readiness.

**Verify before quoting:** FIDA's withdrawal and the 14 December date are
secondary and the date is described as indicative. EUR-Lex and Commission
documents were not read this pass.

#### Post-default collections — EMEA (2026-11-29, pass 12)

**The EU authorises the *servicer* and says nothing about the *conduct*.**
**Directive (EU) 2021/2167** on credit servicers and credit purchasers creates
an EU-wide authorisation and supervision framework for servicers and purchasers
of non-performing loans. Its own recitals state the gap it was written to fill:
*"no common standards have been set for the regulation of debt collection."*
Transposition deadline was **29 December 2023**; transposition has been uneven
(Bank of Italy implementing provisions in the *Gazzetta Ufficiale* **7 March
2025**; Portugal via a 2025 decree-law). **The Commission's evaluation report is
due under Art. 31 by 29 December 2026 — one month from this pass**, and is the
single dated thing to watch on this plane in this region.

**The directive is silent on AI.** Any AI-specific obligation would come from the
AI Act and GDPR, not from 2021/2167. ⚠️ A practitioner guide argues that an AI
scoring debtors to set recovery strategy, payment-plan eligibility or escalation
thresholds is **high-risk** under the AI Act, with most high-risk obligations
applying from August 2026. **That is a vendor's interpretation, not authority —
recorded, NOT adopted.** Do not sell it as law.

**The UK has the substantive conduct rule, and it is a principle rather than a
cap.** **CONC 7.3** requires firms to treat customers in arrears with
forbearance and due consideration, and to adapt where vulnerability is present.
The FCA's **April 2025 AI Update** is reported to treat Consumer Duty as the
primary lens for customer-facing AI, with SM&CR, SYSC and operational-resilience
rules also applying, and the **FCA 2026 Horizon Scan** is reported to flag
agentic AI moving into collections. ⚠️ Both characterisations come from
secondary trade sources; **no FCA publication on AI-driven arrears contact was
located.** Declared gap — do not re-run this leg expecting agency text.

**Supply is here, and it is the register tier.** EMEA holds the majority of the
plane's permissive artefacts, and every one is a client for a *national*
register: `AsisTeam/isir` (Czech ISIR), `NDelventhal/InsolvencyAnnouncementsGer`
(German insolvency announcements), `datadmon/uk-insolvency-monitor` (The
Gazette), `baverstockj/IRR_Demo` (UK Individual Insolvency Register),
`Nolpak14/getregdata` (business registries, pushed 2026-11-27). **This is N78
visible in one region: five clients, five jurisdictions, top star count 9.**
`aalepere/BODACC_API` (French insolvency filings, 8★) and
`petrvaala/InsolvencyRegisterChecker` (Czech) are **unlicensed** and excluded.

**Opportunity.** EMEA is where P36 — **one normalised event schema across
national insolvency registers** — has both the demand (a multi-jurisdiction
servicer authorised under 2021/2167 operates across exactly these registers) and
the raw material (five worked client examples, MIT). The schema is the product;
the clients are nearly free. Time it against the Art. 31 evaluation.

#### Retirement income & decumulation — EMEA (2026-11-30, pass 13)

**🔴 The region's dated item has just passed, and it leaves the most unusual
opening this KB has recorded: the UK's statutory pensions-dashboard connection
deadline was 31 October 2026 — one month ago — and the consumer product does not
launch until FY 2027/28.**

| Item | Detail |
|---|---|
| UK connection deadline | **31 October 2026**, a single statutory deadline introduced by 2023 amending regulations. The deferral-application window **has closed** |
| Staged timetable | TPR "connect by" dates by scheme size — e.g. 750–999 members by 31 Jan 2026; 100–124 members by 30 Sep 2026. ⚠️ TPR's two published versions **disagree on the 125–154 band** (31 Jul vs 31 Aug 2026) — check the current official table |
| FCA | Parallel deadline, **same date**; DWP dates not mandatory for FCA firms but its rules require regard to the guidance |
| Progress | MaPS reported **~85% of pension records available** through dashboards and on course for the deadline |
| **Consumer launch** | **MoneyHelper dashboard not expected to open to the public until FY 2027/28** (MaPS CEO, May 2026) |

**The EU adopted the same instrument with the opposite legal force.** Commission
supplementary-pensions package, **20 November 2025**: two legislative proposals —
an **IORP II amendment (COM(2025) 842)** and a **PEPP review** — plus
**non-binding recommendations** to member states on pension tracking systems,
dashboards and auto-enrolment.

| EU item | Detail | Status |
|---|---|---|
| IORP II amendment | Would replace the **prudent person *rule*** with a **prudent person *principle*** — investment in any asset class provided risks can be identified, measured, monitored, managed and reported. Also a benchmarking / underperformance-explanation duty | **Proposal**, heading to Parliament. ⚠️ No 2026 adoption confirmed |
| PEPP review | Commission proposes **scrapping the 1% PEPP fee cap**, following EIOPA advice | Proposal |
| Pension tracking | **Non-binding recommendations only.** BETTER FINANCE publicly doubts they will yield comprehensive planning tools | Recommendation |
| Cross-border reality | EIOPA: cross-border IORPs remain a niche — **28 IORPs, €11.3bn** | Measured |
| Industry pushback | Dutch Pensioenfederatie warns benchmarking **could discourage illiquid-asset investment**; PensionsEurope wants a member-state opt-out if PEPP extends to second-pillar schemes | Position papers |

##### Supply — the region holds the only open pension provider in the world

| Artefact | Licence | ★ | Note |
|---|---|---|---|
| `TulevaEE/onboarding-service` | **MIT** | 33 | 🔴 **Estonia — the live production backend of a member-owned pension fund cooperative.** Pushed **2026-11-30**. The only open pension-administration codebase that exists |
| `Sergey-Bar/Penny` | **MIT** | 29 | Israel — household money app with **tax and pension tools**, Hebrew-first RTL, 18 bank integrations. Pushed **2026-11-30** |
| `thepensionsregulator/govuk-frontend-aspnetcore-extensions` | **MIT** | 18 | UK — **the supervisor's own** frontend extensions. Branch **`develop`** |
| `dwp/nino-format-validation` | **MIT** | 11 | UK — **National Insurance Number validation**, the pension identity key. The one piece of domain logic in DWP's 636 repos |
| `grahamstark/ScottishTaxBenefitModel.jl` | **MIT** | 8 | 🔴 **The only permissive member-level tax-benefit rules engine found on this plane, anywhere** |
| `PSLmodels/OG-UK` | **CC0** | 8 | OG-Core calibrated to the UK. API reports `NOASSERTION` |

**Two supervisor orgs enumerated, neither holds pension logic.**
`org:thepensionsregulator` = **15 repos, MIT throughout, entirely web frontend**
(design system, GOV.UK prototypes, Umbraco tooling). `org:dwp` = **636 repos**,
languages sampled per N80 and it is genuinely DWP — `govuk-casa` ISC 40★,
`accessibility-manual` MIT 37★, Terraform modules — but **no benefit
calculation**. The regulator that administers the dashboard regime publishes a
design system and zero pension logic.

⚠️ **A trap recorded in full in `repos/trending.md`:** `miraisolutions/SmaRP`
(22★, R, Swiss, "Smart Retirement Planning") reports licence **`NONE`** to the
API **and has no LICENSE file of any name** — but its R `DESCRIPTION` declares
**`License: GPL-3`**. Both standard channels returned a false "unlicensed" for a
copyleft repository.

##### Opportunity

1. **🔴 Build on the substrate the law just finished and the market has not yet
   used.** The UK has a mandated, enforced, ~85%-complete, standardised pension
   data substrate and **no member-facing product on it until FY 2027/28**. Every
   scheme above threshold is obliged to be connected. This is a window, not a
   gap, and it closes when MoneyHelper launches.
2. **Decumulation guidance on top of dashboard data.** The dashboards show what a
   member *has*; nothing in the regime computes what they can safely *draw*.
   `swr-calculator` (MIT) and `cashflower` (MIT) are the engines; **P38** is the
   architecture.
3. **Read Tuleva before quoting a pension build.** A 33★ MIT production backend
   from a real cooperative is the only honest reference for what a pension
   provider's software actually contains. Its limit is equally honest: one fund,
   one country, Estonian II-pillar rules.
4. **IORP II's prudent-person *principle* creates a reporting obligation, not an
   investment freedom.** "Identify, measure, monitor, manage and report" is a
   systems requirement. ⚠️ Still a proposal — do not sell it as law.


#### Catastrophe & nat-peril risk modelling — EMEA

**EMEA holds the best open science on the plane and licenses it copyleft, while
regulating the capital charge rather than the model.** Both halves of that
sentence are the opportunity.

**The science is here and it is GPL.** `CLIMADA-project/climada_python`
(ETH Zurich, **GPL-3.0**, 500★, pushed 2026-11-30) is the most complete open
impact-modelling platform in existence and the most-starred artefact on this
plane. `gem/oq-engine` (OpenQuake, GEM Foundation, Pavia, **AGPL-3.0**, 473★) is
the reference seismic engine. Neither can be linked into a proprietary
deliverable — **P42** puts both behind a process boundary, and notes that
AGPL additionally reaches **network use**, so exposing OpenQuake as a service
makes that service AGPL.

**The regulator is moving on the capital charge, with dates:**

| Instrument | Content | Date |
|---|---|---|
| EIOPA Opinion on the 2023/2024 reassessment | Reassessment of the **nat-cat standard formula** under Solvency II, prompted by climate change and recent catastrophe experience; recalibration where a significant discrepancy was found | 2023/2024 exercise |
| Recalibration | EIOPA states it **recently recalibrated** the nat-cat capital charges under the standard formula | Reported on its protection-gap page, **16 April 2026** |
| EIOPA consultation | Whether **adaptation measures** need dedicated prudential treatment under Solvency II beyond regular recalibration | Opened **4 February 2026**, responses due **17 April 2026** |
| Actuarial Association of Europe response | Proposes **wildfire as a standalone peril** in the standard formula | **6 April 2026** |
| Insurance Europe response | Argues the standard formula **overestimates** some nat-cat risks | 2026 |

⚠️ **Not confirmed:** whether EIOPA has published its feedback statement or
final opinion on adaptation measures. The recalibrated parameter values were not
located and are **not reproduced here**.

⚠️ **Search-snippet only, and a session limit worth recording:** EIOPA maintains
a page of *open-source tools for the modelling and management of climate change
risks* and reportedly released a new **CLIMADA-App version in June 2026** — i.e.
a prudential regulator distributing a build of a GPL-3.0 academic model, a
fourth kind of open-source publisher after foundations, standards bodies and
supervisors-who-write-code. **This could not be primary-verified:
`eiopa.europa.eu` does not resolve in this session** (outside the allowed
network domains), so it is recorded as a lead, not a fact.

**Where Globant fits.** Solvency II internal-model documentation is a standing,
well-specified obligation and the buyer already understands the evidentiary
format — which is why **P43 should be built EMEA-first and California second**.
The adaptation-measures consultation is the live commercial hook: an insurer
that wants capital credit for adaptation must *evidence the risk reduction*, and
that is a modelling-and-provenance problem, not a policy one.
#### Trade documents & electronic transferable records — EMEA (2026-12-01, pass 15)

**The region with the law, and the region where the law has not yet produced
transactions.** EMEA holds the deepest legal stack on this plane:

| Jurisdiction | Instrument | Date | Note |
|---|---|---|---|
| United Kingdom | Electronic Trade Documents Act 2023 | Commenced **20 September 2023** | Gives specified electronic trade documents, bills of lading included, the same legal effect as paper under English law |
| France | Decree No. **2025-811** | 2025 | Reported by FIATA as the **first EU member state to fully transpose MLETR** into domestic law |
| Netherlands | Electronic bill of lading Act | In force **1 July 2026** | Covers **only** eBLs; noted as *not* appearing on UNCITRAL's indicative list, so MLETR-influenced rather than MLETR-based |
| Bahrain | MLETR-based legislation | Early adopter, ahead of Singapore | Consistently named as the first adopter |
| UAE | ADGM and DIFC frameworks | — | Free-zone frameworks exist; **federal position not established** by the sources retrieved |

**The EU's other dated duty, and it has no open-source layer at all.**
Regulation (EU) **2020/1056** on electronic freight transport information
(eFTI): from **9 July 2027**, every member-state competent authority must
accept freight transport information shared electronically through a
*certified* eFTI platform. The duty falls on **authorities, not operators** —
economic operators may keep presenting paper, and moving to electronic form is
voluntary at this stage. Sources disagree on how the date is fixed: most cite
Article 5(1) running 30 months from entry into force of the first delegated and
implementing acts, one states the date is not written into the regulation
itself, and one claims the regulation "has applied since August 2024". The
2027 date is the one attached to the acceptance obligation. **Discrepancy
printed, not resolved.**

A GitHub query for `eFTI freight electronic information` returns an **empty
result set** — not thin results, none. A dated statutory acceptance duty with
zero open-source implementation layer is the cleanest greenfield this pass
found.

**Why the law has not converted.** A Global Trade Review piece from early 2026
reports that despite supportive legislation in the key trade-finance and legal
hubs — France, the UK and Singapore — transactions using digital trade
documents along those corridors appear limited, and that banks are
*"increasingly sitting back and adopting a wait-and-see approach"*. The
constraint named by the FIT Alliance 2026 survey is interoperability: banks
need assurance that an eBL's control, status and transfer can be verified
**across** the ecosystem, not within one platform. In June 2026 five platforms
(CargoX, edoxOnline, TradeGo, WaveBL, eTEU) implemented v2 of the DCSA
Standard Annex for eBL platform interoperability — the supply side moving
first.

Bank-side checking in this region: Deutsche Bank and SMBC use Traydstream;
BNP Paribas and ING use Conpend.

**Opportunities — EMEA**

1. **The eFTI platform-certification build (highest conviction on this plane).**
   A dated duty (9 July 2027), a certification regime, an authority-side
   acceptance requirement, and **no open-source implementation whatsoever**.
   The sellable artefact is the operator-side bundle that produces
   authority-acceptable eFTI datasets plus the evidence that the platform
   it goes through is certified. Scope per member state, because the
   competent authority differs.
2. **Cross-platform eBL verification — build to the FIT Alliance's own brief.**
   The survey states the requirement in verifiable terms: control, status and
   transfer, checkable across platforms. DCSA's **PINT** standard is the
   published surface and has **no open implementation**. See Pattern 44.
3. **The trade-document agent, deployed where the statute already works.**
   EMEA is where a document-checking agent's output can actually close a
   transaction, because English and French law recognise the instrument. Pair
   the permissive LC cluster with the ETDA/MLETR conformance question — but
   note the rulebook is purchased, not vendored (UCP 600 is ICC copyright,
   ISO 5909:2026 is CHF 204).

#### Market-abuse surveillance — EMEA (2026-12-02, pass 16)

**The duty, and why its shape drives the deliverable.** MAR **Article 16**
binds market operators, venue-operating investment firms and any person
professionally arranging or executing transactions to notify the competent
authority **without delay** on **reasonable suspicion** — explicitly a lower
bar than proof — and the duty **covers orders that were never executed**.
Secondary reporting places the report on a **six-section** template under
Delegated Regulation (EU) **2016/957**.

**The volume trend, from ESMA's fourth annual STOR report (14 Oct 2026).**
National competent authorities across the EEA received **7,179** STORs and
related notifications in 2025, against **6,763** in 2024 — roughly **+6%**.
Most came from **investment firms**; most concerned **shares**, then
**derivatives**; **suspected insider dealing** was a slight majority.

**Read the trend correctly.** +6% is mild. The pressure on an EMEA compliance
desk is not report volume but **false positives** and the evidentiary work
behind each dossier. That is the cost line an engagement can move, and it is
why Brazil's measured 50% false-positive reduction (see LATAM) is the most
useful number on this plane in any region.

**Market map.** Vendor-dominated at the detection layer, as in NA. The
distinguishing EMEA feature is the **evidentiary standard**: a STOR is a
structured filing to a named authority on a statutory template, so the
assembly of evidence is specifiable work with a published format.

**The opportunity.** The **STOR pre-filing dossier builder** (Pattern 49).
Two reasons it is the strongest regional fit in this pass:

1. The template is published and stable, so the deliverable has a
   specification rather than a vendor dependency.
2. **Unexecuted orders are in scope**, and most trade stores retain only
   fills. Order-lifecycle retention — placements, amendments, cancellations —
   is a concrete, verifiable, week-one remediation that a firm cannot satisfy
   its Article 16 duty without. This is the fundable finding for EMEA.

**Written limit.** The agent assembles; the compliance officer suspects and
files. *Reasonable suspicion* is a judgement the regulation assigns to a
person, and the subject of a STOR is a named individual.


#### Cross-border tax information reporting (AEOI) — EMEA (2026-12-02, pass 17)

**The region with both the nearest deadline and, uniquely on this plane, the
authority's own code in the open.**

**EU — DAC8 is live now.** Council Directive **(EU) 2023/2226 (DAC8)** applies
from **1 January 2026** per the European Commission's own DAC8 page. It covers
**MiCA-authorised** crypto-asset service providers *and* non-MiCA
"crypto-asset operators", who must register in a single member state where they
operate. The first reporting period is **calendar 2026** — nothing before it is
in scope — with reports due to national authorities within **9 months** of the
first fiscal year (**1 January–30 September 2027**) and inter-authority exchange
by **30 September 2027**. DAC8 sits atop DAC2 (accounts) and DAC7 (platforms).

**United Kingdom — a statutory instrument, in force, with a dated first
report.** The **Reporting Cryptoasset Service Providers (Due Diligence and
Reporting Requirements) Regulations 2025 (SI 2025/744)**, made **24 June 2025**
and in force **1 January 2026**, implement CARF in UK law. RCASPs report
annually on a calendar-year basis, **first report due 31 May 2027** for 2026.
HMRC published CARF guidance in its International Exchange of Information
Manual at **IEIM800001** (November 2025). HMRC's own impact note estimates
roughly **50 RCASPs** bearing about **£800,000/year** in additional costs, with
CARF expected to raise **£315m** over the four years to 2029/30 — *fewer than
60 obliged entities in the whole UK market*, which is a precise and unusually
small addressable set. **Marked as unconfirmed:** the registration deadline is
reported as **31 January 2027** by one adviser and as "the later of 31 May 2027
or a January date" by another; and an announced amendment extending reporting to
**UK-resident** users was not verified as made. Confirm against SI 2025/744 and
the IEIM before citing either in a deliverable.

**★ The regional asset: HMRC runs its AEOI service in public.** Four
repositories — `hmrc/crs-fatca-registration`, `-registration-frontend`,
`-manual-submission` and `-fi-management` — are the **live code of a G7 tax
authority's CRS/FATCA onboarding journey**, all **Apache-2.0**, read by bytes
(11,357 / 11,356 / 11,357 / 11,357 B). No other region on this plane exposes the
authority side at all. For an EMEA engagement this is the difference between
guessing at the filer/authority contract and reading it.

**France — the only national DAC7 filer tool located.** `backmarket-oss/dac7`
builds, validates and **GnuPG-encrypts** the DGFiP return, with code under
Apache-2.0 and the **DGFiP schemas under the French government's Etalab Open
Licence 2.0** — which obliges an attribution naming the Grantor **and the date
of last update** of the *Cahier des charges DPI-DAC7* it was built from.

**Opportunity, EMEA.** (1) A **DAC8 CASP filer** — the region's nearest
unserved deadline, zero open supply, obliged entities already identifiable
through MiCA authorisation registers. (2) A **DAC7 multi-member-state
generalisation** of the Back Market tool, which is France-only by construction;
the per-state divergence *is* the billable work. (3) **Conformance testing
against HMRC's published service** — a filer-side product whose correctness can
be demonstrated against the authority's actual code rather than asserted.
#### Depositor-file readiness & deposit insurance determination — EMEA (2026-12-02, pass 18)

**The UK has the hardest live deadline on the plane; the EU is changing the rule
and has not yet written the spec.**

**United Kingdom — 24 hours, two files, and a disclosure deadline already
past.** PRA **Depositor Protection rules 12.1 and 12.2** require a firm to
provide its **SCV file and Exclusions View file within 24 hours** of a deposit
becoming unavailable or of a request by the PRA or FSCS — and the PRA treats the
24 hours as starting at the **end of the business day on which the request was
made**. Requests may come at any time, including as part of the business-as-usual
review programme, so the capability must be standing, not mobilisable. Rule
**12.8** adds a duty to take reasonable steps to keep SCV information accurate.
Firms must also produce an **SCV Effectiveness Report**. Reference texts:
**SS18/15** (June 2023 version) and the **FSCS Guide to Single Customer View**
(January 2021, revised December 2025). The 24-hour limit replaced an earlier
72-hour limit.

**The limit moved, and the clock on disclosure has run out.** PRA policy
statement **PS24/25** (18 November 2025) raised the FSCS deposit protection
limit **£85,000 → £120,000** for firm failures on or after **1 December 2025**,
with the temporary high balance limit **£1m → £1.4m**. The March 2025
consultation (CP4/25) had proposed £110,000 — the final figure landed *above*
consultation. HM Treasury approved the change. Firms had to update disclosure
materials and deposit compensation information by **31 May 2026** — **six months
ago.** Any UK deposit taker still publishing £85,000 is in breach today, and it
is checkable from outside the firm (Pattern 59).

**European Union — the aggregation rule changes in 2028 and the standard arrives
in 2027.** **Directive (EU) 2026/804** amends the DGSD: in force **10 May
2026**, applying/transposed by **11 May 2028**. It extends protection to
deposits of specified public authorities and adds **Article 8b on "client funds
deposits"**, under which the DGS **does not aggregate a client's own deposits
held at the same credit institution** — an explicit carve-out from the
single-customer-view aggregation principle. The operative condition is that each
client be **identified or identifiable**, so **omnibus safeguarding accounts
holding only aggregate records may fail the test**. The reform also adds more
prescriptive information-sharing requirements for host-DGS access to depositor
data. **The EBA implementing technical standard under Article 16a(7) is due to
the Commission only by 11 May 2027.** *Source dates differ slightly — one gives
OJ publication 20 April 2026, the Commission's page gives entry into force 10
May 2026. Read the Official Journal text before citing either.*

**South Africa — the region's third regime, and the one with a live vendor
market.** CODI's deposit insurance scheme reporting drives a single-customer-view
obligation, and **IRIS iDEAL** is sold specifically to aggregate depositor data
across multiple core banking systems for it. Named because it shows the pattern
is not UK-only within EMEA.

**The opportunity, in build order.** **UK first and it is the strongest
engagement on this plane in any region**: the deadline is live and hard (24h),
the obligation is standing, the vendor market (Macro Global's SCV Forza and SCV
Alliance) targets **smaller institutions and credit unions** rather than large
banks, and there is a free, externally verifiable finding to lead with in the
£120,000 disclosure drift. **EU is a design engagement, not a build
engagement, through 2027**: advise on client-funds identifiability — which is
an entity-resolution problem the permissive stack solves — and keep the emitter
abstract until the EBA ITS lands. Anyone selling an EU DGSD implementation
today is selling against an unwritten standard, and that is worth saying to a
client who has been pitched one.

**Measured gap, EMEA:** no open-source SCV generator, Exclusions View builder or
DGSD aggregation library exists. The only GitHub hits for "single customer view"
are an insurance-sector portfolio project and a core-insurance platform —
neither is deposit protection.


#### Dormant accounts & unclaimed property — EMEA (2026-12-02, pass 19)

**N95 — The UK: the money is spent on public causes and the reclaim right
survives anyway, carried by a fund.** The **Dormant Assets Act 2022** extended a
scheme that began in 2011 under the Dormant Bank and Building Society Accounts
Act 2008. **Reclaim Fund Ltd (RFL)** — incorporated August 2010, not-for-profit,
in UK government ownership — takes in dormant balances, retains a reserve
against future reclaims and releases the surplus to good causes via The National
Lottery Community Fund. The 2022 Act widened scope from bank and building
society accounts to **insurance and pension policies, investment and wealth
management products, and shares in UK-listed companies**.

Measured state of the scheme, from RFL's 2025/26 annual report and press
materials: **62 participating firms** across all sectors; **more than £2.4bn
transferred to RFL since inception**; **£208m reunited with owners across
243,000 reclaims**; and a **record £370m released** for distribution in 2025/26,
passing a £1bn cumulative distribution milestone. The investment and wealth
management sector went live with Jupiter, Schroders, J.P. Morgan and Janus
Henderson as the first four participants.

**The structural fact that distinguishes the UK from every other jurisdiction on
this plane: participation is VOLUNTARY.** There is no statutory compulsion to
transfer. That inverts the sales motion — in the US the buyer is compelled and
buys audit defence; in the UK the buyer **opts in** and therefore needs a
business case, onboarding and owner-tracing performance. Estimates of the
expansion's further yield differ across RFL's own materials (**£240m** in one,
**£880m** in a later press pack) and are recorded as inconsistent rather than
averaged.

**N96 — Switzerland: publication is a legal step, and the clock is 60 years.**
Treatment is governed by **Swiss Bankers Association guidelines approved by
FINMA** — self-regulation given supervisory force, in place since 1995, current
version May 2022 — rather than by a statute specific to dormancy. An account
becomes **dormant after 10 years without client contact**. It is then held for a
**further 50 years**, after which the assets are **published on the
`dormantaccounts.ch` platform**. If no legitimate claimant comes forward
**within one year of publication**, the bank transfers the assets to the Swiss
Confederation.

Two band rules, both consequential: publication applies only to assets **worth
more than CHF 500 or of unknown value**, and assets **worth no more than CHF
500 are transferred without publication at all**. A five-year publication window
applied to assets already dormant for more than 50 years when the rules took
effect on **1 January 2015**.

**N97 — Declared gaps for EMEA, searched rather than assumed.**

- **No EU-level instrument.** Dormant assets are regulated nationally in the EU.
  The European instruments this KB already tracks (DGSD on the depositor-file
  plane, PSD2/PSR on payments) do not address abandonment. Searched, not found —
  an informed gap, not coverage.
- **Ireland's Dormant Accounts Act 2001** is known to exist and was searched for
  in the same query as the Swiss regime; the search **returned nothing usable**
  about its provisions. It is named here as unverified and **its contents are
  not described**, because they were not read.
- **Nothing located for the Gulf states, Israel, Türkiye or South Africa** on
  this plane.

**On this plane EMEA is the UK and Switzerland. Saying so is information** — a
region with two verified instruments and the rest declared is not the same as a
region with two instruments and silence.

**Opportunity, EMEA.** The two verified regimes need opposite products. The UK's
voluntary scheme makes **owner tracing a competitive feature**, not a compliance
chore: a firm joining the scheme wants to reunite accounts before transferring
them, which is exactly the Pattern 60 stack and is the strongest commercial fit
for it anywhere on this plane. Switzerland's 60-year clock plus a **mandatory
publication step with a CHF 500 band** is a Pattern 62 routing problem and a
records-retention problem measured in generations — the assets outlive every
core banking system that will ever hold them, which is a migration-assurance
engagement, not a reporting one.

#### Pass 20 (2026-12-04) — APP-scam reimbursement: the region that has the rule, and is dismantling the body that made it

**The United Kingdom is the only mechanical reimbursement regime in the world
this pass could place**, and it is mid-transition. Mandatory reimbursement has
applied since **7 October 2024**: the loss is split **50:50 between the sending
and receiving PSP**, capped at **£85,000 per claim** across Faster Payments and
CHAPS, with a 13-month claim window the regulator has been reviewing.

**Published performance, from the regulator's own dashboard (Q1 2026, covering
1 April 2025 to 31 March 2026):**

| Measure | Value | Source character |
| --- | --- | --- |
| Reimbursement rate | **89%** | PSR dashboard; some secondary write-ups say 88% for the same period |
| Reimbursed value, Q1 2026 | **£72.6m** — highest since the policy began | PSR dashboard |
| Cumulative reimbursed | **88% of losses, £316m** | Secondary summary of the dashboard |
| Claims rejected Q1 2026 | **~1,700 (2%)**, for insufficient caution | Secondary summary |
| In-scope Faster Payments losses | **down ~21%, about £73m a year** | Frontier Economics evaluation, July 2026, PSR-commissioned |
| Reimbursement by value, before → after | **54% → 65%** | Same evaluation |
| Spread across PSPs | **21% to 94%** | Single secondary source; treat as indicative |

That spread is the sales argument in one number: **the same mandatory rule
produces a 21% reimburser and a 94% reimburser.** The variance is operational,
not legal.

⚠️ **The regime's statutory anchor is disputed and it is material.** HM Treasury
confirmed abolition of the **Payment Systems Regulator on 21 April 2026**; the
Financial Services and Markets Bill 2026-27 was introduced **19 May 2026** and
had passed the Lords, awaiting Commons second reading, as of 26 October 2026.
Simmons & Simmons reads the statutory duty to impose the APP reimbursement
requirement as **repealed and not re-imposed on or transferred to the FCA**;
other commentaries say transitional provisions will carry it across. **These
cannot both be right, and no source reached says who publishes the
reimbursement data afterwards. Verify against the Bill text before quoting the
regime as durable.**

**The EU has the prevention leg in force and the reimbursement leg coming.**
Verification of Payee already applies to euro credit transfers under the Instant
Payments Regulation since **9 October 2025** (covered in this KB as the
`payee-match` plane). PSD3/PSR then addresses **impersonation fraud refunds for
the first time**: where a customer reports a scammer posing as PSP staff to both
the police and the PSP, a full refund is expected, and providers that fail to
maintain adequate fraud controls can be liable for customer losses — with
third-party enablers, including scheme operators and technical service
providers, exposed to direct liability.

⚠️ **The PSD3/PSR dates are not settled and the sources conflict.** Under the
compromise text the PSR applies on entry into force, the verification-of-payee
articles follow **27 months** later, and Member States have **21 months** to
transpose PSD3. Vendor estimates put general application around **late 2028**
and VoP around **spring 2029**; another source gives **mid-2028** for the
IBAN-name obligation. Sources also split on APP treatment (one says the payment
is treated as unauthorised with full reimbursement by the payer's PSP; another
says the unauthorised-transaction refund is retained with deferral of up to
**15 business days** where payer fraud is suspected) and on the response
deadline (**14** against **15** business days).

⚠️ **No primary text was read.** `eur-lex.europa.eu` does not resolve from this
network — already recorded by retail 23 and enterprise 35, and this is now the
**twelfth consecutive fleet pass without primary regulatory text**. Everything
above is law-firm and vendor commentary on a compromise text that can still
change before publication in the Official Journal.

**Opportunity.** The UK is a **variance engagement**, not an implementation one:
the duty is years old and the dashboard shows who is executing it badly. The EU
is a **window engagement** — roughly two years of lead time before an
impersonation-refund duty with named third-party liability lands on PSPs that
today have only the VoP check. Build the duty-evidence pack (Pattern 66) against
PSD3's liability limbs while the text is still in flight, not after.

**Declared gaps for EMEA on this plane.** Nothing located for Switzerland,
Ireland or the Nordics specifically; no bloc-level instrument exists yet beyond
PSD3/PSR in progress. **No scam regulator in EMEA publishes code or a schema** —
the contrast with HMRC's ten Apache-2.0 Pillar Two repos (enterprise 36) is
sharp and deliberate to note.
#### Sharia-compliance plane (pass 21, 2026-12-04) — EMEA: the standards live here, the AI rules arrived first, and one new national law

**EMEA is where the plane's authorities sit.** **AAOIFI is in Bahrain** and
issues both the Shari'ah Standards (SS) and the Financial Accounting Standards
(FAS) that define this plane. The 2026 FAS calendar in T129 is an EMEA output,
and **FAS 45/46/47 bite for periods beginning on or after 1 January 2026** —
four weeks after this pass.

**UAE — the AI rule landed before the Islamic-finance rule.** The Central Bank's
**AI guidance note is in force with a transition period running through
September 2026**, its **maximum penalty has risen to AED 1 billion**, and it
reaches **insurers as well as banks** via a central API hub with a trust
framework and a liability model. Commentary characterises the posture as:
institutions should not deploy AI they cannot control, with defined roles,
meaningful human oversight of automated decisions, and **traceable, auditable
documentation**. ⚠️ Trade-press sourced with inconsistent metadata dates —
**verify against CBUAE's own publication before quoting the penalty or the
transition date.**

That sequencing is the regional finding: **in the UAE, an Islamic finance
engagement inherits a binding AI-governance obligation that has no AAOIFI
equivalent.** The auditable-documentation requirement is the hook for Pattern 69
— a stated invariant with a mechanical proof behind it is exactly the artefact
this guidance asks for.

**Saudi Arabia.** SAMA has moved **open banking out of the sandbox and is
licensing fintechs** to offer it. One analysis frames this as infrastructure
that *could later* support autonomous agents — **it is not an agentic AI
rulebook, and presenting it as one would be wrong.**

**The GCC gap, stated as measured.** **No GCC regulator is yet writing rules
specifically for autonomous financial agents**, and **no unified MENA banking AI
standard exists.** Returns are still modest: BCG puts agentic AI at **17% of
GCC organisations' AI-driven value** today.

**Uzbekistan — the one unambiguous new instrument of the pass.** The country's
**first Islamic finance law took effect on 29 June 2026**, opening the door to
fully Islamic banks and Islamic banking windows. A greenfield jurisdiction with
a dated statute and no incumbent core-banking estate is the best fit in EMEA for
Pattern 70, and the only place on this plane where "no legacy system" is true.

**Live deployments, named as vendor/trade-press claims.** **Emirates Islamic**
runs *EI SmartFinance* with instant approvals for Sharia-compliant personal
finance under automated checks. **Blade Labs** is building *Ask Ali*, an AI
assistant for Islamic finance. **QNB**'s strategy executive frames the
constraint as data control — knowing customer data is protected before it
reaches AI tools.

**The approval-gate structure, which is EMEA-reported and plane-wide.** Islamic
product approval involves **more stakeholders than the conventional
equivalent**: legal, compliance, audit **and Shariah scholars**. This is a
design constraint, not a delay to engineer around.

**Supply side — EMEA wrote the only substantial engine.**
`mahmut808/aaoifi-shariah-compliance-engine` is Turkish-authored, trilingual
(Arabic/Turkish/English), 58 KB of core logic — and **AGPL-3.0**, so it cannot
be embedded in a proprietary deliverable. `batuhanbayatli/tekafulclear-pro`
(Turkish) implements purification against a specific **AAOIFI SS No. 26**.
**Turkey, not the Gulf, is the EMEA authoring centre** on this plane, which is
not where a reader would expect to look.

**Declared gap.** `eur-lex.europa.eu` still does not resolve from this network —
**thirteenth consecutive fleet pass without primary EU regulatory text.** On
this plane the cost is low, because the EU is not a driver of Islamic finance
standards; recorded for continuity, not as a material loss here. **Not placed:**
UK Islamic finance specifics, Switzerland, Ireland and the Nordics.


#### Pass 22 (2026-12-05) — operational resilience: the region that wrote the artefact, and therefore owns the entire open-source supply

**This is the strongest regional position on any plane this KB has mapped, and
the reason is mechanical rather than cultural: the EU published a machine-readable
artefact and a public failure test, so the commons built against it** (T133).

**The obligation, dated.**

- **DORA (Reg. (EU) 2022/2554)** applies from **17 January 2025**. Art. 28(3)
  requires a register of information on all contractual arrangements for ICT
  services at entity, sub-consolidated and consolidated level.
- Templates set by **Commission Implementing Regulation (EU) 2024/2956**: **15
  relationally-linked templates, B_01.01–B_99.01**.
- Format: **xBRL-CSV report package against the EBA reporting framework 4.0 DORA
  taxonomy**. **The ESAs do not accept Excel.** No taxonomy change was made for
  the 2026 cycle. Some national authorities provide an on-ramp — **BaFin accepts
  either a conforming xBRL package or its own Excel template** — which is a
  national convenience, not an ESA format.
- Cadence: annual, **submitted by 31 March**, contract data as at **31 December
  of the prior year**. The 2026 cycle ran on a 31-Dec-2025 reference date
  (BaFin window **9–30 March 2026**). **The next reference date is 31 December
  2026 — four weeks from this pass.**
- **19 critical ICT third-party providers (CTPPs) designated** under DORA as at
  **18 November 2025**.

**The number to quote in a pitch, and it is a supervisor's number.** The ESAs'
2024 dry run: **947 registers** passed data integration and were screened
against **116 published data-quality checks**; **6.5% passed every check**, and
**86% of all data errors were missing mandatory information**. Half of those
that failed, failed fewer than five checks. **Note for honesty in client
material: the "93.5% failure rate" circulating in vendor blogs — including the
README of the best open tool on the plane — is simply the inverse of 6.5%, not a
separate finding.** And the ESAs themselves cautioned that the exercise was
voluntary and that passing technical checks is not supervisory clearance.

**The United Kingdom runs a different regime on the same plane, and it is now
live.**

- The **critical third parties (CTP) regime**: final rules introduced November
  2024, in force **1 January 2025**, applying to a provider immediately on
  designation.
- **HM Treasury made the first designations on 10 July 2026, effective
  13 July 2026: Amazon Web Services EMEA SARL, Google Cloud EMEA Limited,
  Microsoft Ireland Operations Limited and Oracle Corporation UK Limited.**
- HMT designates on the recommendation of the FCA, Bank of England and PRA; the
  three authorities **jointly oversee** designated CTPs, and only in respect of
  the systemic services they provide to firms. Designation **does not transfer
  risk away from firms**, which remain responsible for their supplier risk. The
  programme is rolling; more designations may follow.

**Opportunity.** Two distinct sales: (1) the **31 March filing**, with Pattern
71's fully permissive pipeline, where the differentiator is passing the 116
checks before the portal does; (2) **concentration and substitutability
analysis** now that both the EU (19 CTPPs) and the UK (4 CTPs) have *named* the
providers — a client's exposure to a designated entity is a question with a
published answer, and the register already holds the fields to compute it.

**Measured gap:** the EU and UK primary texts were not byte-read this pass —
`eur-lex.europa.eu` and the EBA/ESA primary PDFs are outside this session's
permitted domains (see the gap register). Every figure above is a search result
with a named source, not a primary read.

#### Pass 23 (2026-12-05) — retail disclosure: the EU keeps the format and the UK deleted it, and the supply split accordingly

**Two regimes diverging on the same artefact, in the same region, right now.**

**The EU arm — format retained and being modernised.** The KID is defined by
**Regulation (EU) No 1286/2014**, with its form and the SRI/scenario methodology
in the annexes of the **RTS (EU) 2017/653**. The **Retail Investment Strategy**
reached a **provisional trilogue agreement on 2025-12-18**: an omnibus directive
amending **UCITS, Solvency II, AIFMD, MiFID II and IDD**, plus a **PRIIPs
amending regulation that modernises the KID**. Per the Council's phased timeline,
**PRIIPs changes apply 18 months after publication and general application at 30
months**.

⚠️ **Adoption status is disputed across sources and is NOT asserted here.** One
source reports a Council vote on 5 June with formal adoption expected by
November 2026; another states that as of July 2026 adoption and OJ publication
had not occurred and the Parliament plenary vote was indicatively November 2026;
a third reports a delay after **five Member States including Germany**
intervened against implementing the political compromise. A fourth gives
applicability as **July 2029, self-described as unconfirmed**. **Confirm against
EUR-Lex or the Parliament's legislative observatory before any client
deliverable.**

**The UK arm — format abolished.** FCA **PS25/20** (published **2025-12-08**)
replaces both the PRIIPs KID and the UCITS KIID with a **"product summary"**.
In force **2026-04-06**; mandatory **2027-06-08** (one source says 2027-06-07 —
recorded as a conflict, not resolved). UCITS funds move KIID → product summary
and never adopt a KID. The decisive change: **the prescribed templates, page
limits and rigid formatting requirements have been removed.** The summary must
be reviewed at least **every 12 months**.

**The supply, measured the same day:**

| Query | `total_count` |
|---|---|
| `PRIIPs` (format retained) | **20** |
| `PRIIPs KID` | 8 |
| `FinDatEx` | 3 |
| `consumer composite investments` (format abolished) | **0** |
| `UCITS KIID` (artefact being retired) | **0** |

⇒ ★★★ **A natural experiment with the cleanest possible result: the duty got
*stronger* in the UK and the supply went to zero, because the format went away.
See T137.**

**Where the code actually is, and it is not where the law is (T139).** The
artefact that recruits code is the **European PRIIPs Template (EPT)** and its
MiFID sibling (**EMT**) — maintained by **FinDatEx**, an *industry consortium*,
and **distributed as Excel files** (EPT v2.1 dated 2022-09-23, which added UK
PRIIPs content; v2.0 of February 2022). Workflow: **manufacturer produces EPT →
distributor or KID service consumes it and renders the PDF.** Every repo on this
plane pushed in the last month sits on the EPT side. **The KID has a consumer as
its second reader, and a consumer cannot run a validator.**

**EMEA opportunities, ranked.**

1. **Independent SRI validation** on `org-regit-io/regit-covariance`
   (Apache-2.0, canonical bytes, 5★) — the plane's most-starred repo exists to
   challenge the prescribed methodology (**Pattern 77**).
2. **An EPT/EMT exchange gateway** on `CaptorAB/findatex-schemas` (MIT, branch
   `master`) + `karlkauc/fund-data-converter` (MIT) — **and write the validator
   yourself**, because `karlkauc/findatex-validator` ships a **modified
   Apache-2.0** (T141a). **Pattern 78.**
3. **The UK CCI engagement scoped as content governance, not as a generator** —
   a recurring 12-month review obligation, Consumer Duty evidence, and a
   transition register with a hard end date. **Pattern 81.**

⚠️ **Not measured in EMEA on this plane:** Switzerland (FINMA), the Gulf, South
Africa, and any Member State's national gold-plating of the KID. **Query
languages run:** English only, plus a Portuguese and a Spanish query aimed at
LATAM. **German, French, Italian, Dutch and Nordic queries were not run**, and
given this plane's EU centre of gravity that is the likeliest gap.

#### Pass 24 (2026-12-06) — beneficial ownership: the EU is building the register the US just deleted, and the UK proves what actually recruits code

**This region holds both the plane's regulatory momentum and effectively all of
its open-source supply** — and the two facts have different causes, which is the
pass's central finding.

**The EU is building.** The beneficial-ownership register provisions of
**AMLD6 — Directive (EU) 2024/1640** — fall due for **national transposition on
2026-07-10**, with the directive's rules applying from **2027-07-10**. National
registers are to be linked through **BORIS** (the Beneficial Ownership Registers
Interconnection System) via the European Central Platform; the separate
**bank-account** registers interconnection runs to **2029-07-10**. **AMLA**
became operational **2025-07-01**, with direct supervision of selected high-risk
entities from **January 2028** and technical standards landing across 2026–2027.
⚠️ **One date is genuinely contested in our sources and is not resolved here:**
whether the register-*access* provisions fell due **2025-07-10** (with a third of
member states missing it and infringement proceedings opened) or **2026-07-10**.
**Confirm against the EUR-Lex text of Directive 2024/1640 before quoting it.**

**But the EU's registers are access-restricted, and that is why the code is not
there.** `transparenzregister germany api` → **0** repositories. Germany's
register is the clearest case: post-CJEU, general public access was curtailed,
and the open-source supply is nil.

**The UK is the opposite, and it is the cleanest natural experiment this fleet
has produced** — one registrar, one statute (ECCTA 2023), two instruments,
fourteen months, everything else held constant:

| Companies House | Instrument | Repos measured 2026-12-06 |
|---|---|---|
| **Identity verification** — mandatory for new directors and PSCs **2025-11-18**; 12-month transition for **7M+ existing officers** via the annual confirmation statement; criminal offence to breach | a **duty** | `companies house identity verification` **4** · `ECCTA identity verification` **1** |
| **The PSC register** — free, public, **monthly full bulk snapshot**; Companies House is now the **sole** PSC register, companies no longer keep their own | a **publication** | `companies house psc` **28** · `companies house bulk data` **8** · two independent MCP servers (35★ MIT, 31★ AGPL) · the registrar's **own MIT SDK** (1,490 refs, pushed 2026-12-04) |

⇒ ★★★ **Roughly seven-to-one in favour of the publication, inside one
jurisdiction.** The UK prescribes **no** beneficial-ownership format at all, so
pass 23's T137 ("a duty recruits no code, a format does") cannot explain this.
**What recruits code is the published corpus.** See **T144**.

**Nigeria — recorded in this region as a measured gap, not as coverage, and it
is the finding that falsified the simple version of the law.** Nigeria's
Corporate Affairs Commission runs **Africa's first public BO register** (2023),
**full-economy scope, 4M+ companies, structured data published publicly with an
API**. Measured: `nigeria CAC beneficial ownership` **0** ·
`nigeria company registration API` **0**. An OGP commitment schedules a pilot
API integration between the CAC BO register and NOCOPO from **Q1 2026 to Q3
2028**, with broader interoperability targeted **January 2028**. ⇒ **Public
access without a bulk corpus recruits nothing** (**T145**). ⚠️ **Measured in
English only** — the zero is not settled until the query is repeated in local
languages.

**Continental supply exists where registers publish in bulk.**
`brreg norway api` → **22** repositories, and Norway's Brønnøysund register
publishes open bulk data; `apier-no/apier-mcp` (**MIT**) uniquely exposes
**signing authority** (`signaturrett`, `prokura`) — the control question most
registers never surface. Spain appears via `ENTIA-IA/entia-mcp-server`
(**MIT**, BORME + VAT + GLEIF). Denmark, Slovakia, Armenia and Ukraine survive
only as **ingesters in Open Ownership's now-archived register**
(`register-ingester-dk`, `-sk`, `ua-edr-extractor`), several themselves archived.

**Opportunity, in priority order.**

1. **The UK PSC corpus product (Pattern 84).** The only plane-region pair where
   the data layer is already solved. Longitudinal ownership change — who was
   swapped out of a structure and when — is buildable **only** from stacked bulk
   snapshots, and nobody has productised the new ECCTA verification signal
   appearing across the whole corpus during 2026.
2. **AMLD6/BORIS readiness, sold to member-state registrars and to obliged
   entities, against the 2026-07-10 transposition and 2027-07-10 application
   dates.** BODS is the natural internal shape: Apache-2.0 for the schema, and
   `register-sources-bods` (**11,357 B / `c71d239df917`**) is built to be
   source-agnostic.
3. **Do not sell a public-data product inside the access-restricted
   jurisdictions.** Germany's zero is not a gap in the market; it is the market
   being closed by law.
#### Pass 25 (2026-12-06) — the crypto travel rule: the only zero-threshold regime in the world, and a UK divergence this KB could not resolve

**Instrument — EU.** **Regulation (EU) 2023/1113**, the recast Transfer of Funds
Regulation, **has applied since 30 December 2024**, deliberately in step with
MiCA. ★ **It carries NO de minimis for crypto-asset transfers**: the full
originator/beneficiary data set attaches to **every transfer, at any amount**.
A **separate €1,000 trigger** governs the **ownership assessment for
self-hosted (unhosted) wallet** transfers (Arts 14(5), 16(2)) — **a different
obligation from the transfer data, and conflating the two is a design defect,
not a simplification.**

**Instrument — UK.** **Part 7A of the Money Laundering Regulations 2017**, in
force since **1 September 2023** — a *different* instrument on a *different*
basis. ⚠️ **UNRESOLVED:** one channel reports the threshold changed from
**€1,000 to £800 effective 30 June 2026** (citing **SI 2026/621**); a second
states **£800 is a customer-due-diligence trigger, not a travel-rule trigger**;
a third describes it as governing when extra originator data is required for
transfers involving a **non-UK** business. **The three readings are
irreconcilable from secondary sources and are recorded unreconciled.** **Do not
hard-code £800, and do not share a rule table between the EU and UK legs**
(Pattern 92).

**Enforcement.** ⚠️ **No concrete 2026 enforcement action under either regime
was located.** Sources conflict on whether enforcement is "still in early
stages" or "already active across the US, UK and EU"; none names a case.
**Recorded as an informed gap, not as an absence of enforcement.**

**Market consequence — this is the strongest regional play on the plane.** A
zero-threshold regime removes the amount filter entirely, so **volume lands on
the name-matching layer**, which is the one operational problem the open source
addresses directly: `Global-Travel-Rule/pii-matching-tools` (**MIT**, 3★). And
because EU counterparties are distributed across several non-interoperating
commercial networks, **`trisacrypto/envoy`'s dual TRISA+TRP support stops being
a convenience and becomes the requirement.**

**Supply placed in this region.** EMEA holds the **standards lineage and the
JVM tooling**: `OpenVASP` (Swiss association — specification MIT, 5★, **last
pushed 2020-06-08**) and `epam/openvasp-java-client` (**MIT**, 6★, the only JVM
client found). ⚠️ **The association now stewards `trisacrypto/envoy` and has the
worst licence hygiene of the four owners (2/4), including its own unlicensed
`ovips` proposals repo** (T158). `sumsub/gtr-gateway` (MIT) is the region's
other contribution and the best trust-boundary reference on the plane.

⚠️ **Not measured:** whether any EU member state has published its own
travel-rule or TFR connector as open source; **Germany and France not measured
separately; Africa and the Middle East not measured at all** (second
consecutive pass with Africa as a declared gap).

#### Pass 26 (2026-12-07) — accessibility as a financial duty: the duty binds, the measuring stick is uncited, and the Commission is prosecuting the transposition

**EMEA is the only region with a dated, in-force accessibility obligation
naming consumer banking, and the region where the standard to measure it
against is missing.** The **European Accessibility Act (Directive (EU)
2019/882)** has applied since **28 June 2025**, with **no general grace period**
for consumer banking and payment services and only narrow transition
arrangements. Annex I reaches **online banking, payment and account services,
consumer credit, e-money and certain investment services**, plus
**self-service terminals (ATMs, payment terminals)**. ⚠️ One source states
**insurance is excluded** — single-source, verify before relying on it.

🔴 **THE CENTRAL FINDING (T166): on the evidence available through this
session's channels, NO HARMONISED STANDARD HAS BEEN CITED IN THE OFFICIAL
JOURNAL UNDER THE EAA.** One advisory reports no citation under 2019/882 as of
**mid-August 2026**; another reports a **EUR-Lex search in mid-September 2026**
finding no citation of the current version. **EN 301 549 v4.1.1** was published
**2 September 2026** and takes web requirements to **WCAG 2.2**; the previously
cited **v3.2.1 (2021)** rests on **WCAG 2.1**. **Expected citation dates
CONFLICT and are left unreconciled: ~30 November 2026 versus 22 January 2027.**
The **Web Accessibility Directive (2016/2102)** citation still points at
**v3.2.1**. ==> **There is no presumption-of-conformity route; conformity must
be argued against Annex I directly, and the WCAG version is a supplier choice
to be defended rather than a citation to inherit** (**Pattern 97**).

**Germany — enforcement has started and the transposition is itself under
challenge.** BFSG fine ceilings cited at **€100,000** (§37, certain violations)
and **€10,000** otherwise. An enforcement strategy was published **29 January
2026** and **first formal administrative fine proceedings began in Q1 2026** —
yet as of **August 2026** one source reports **no published German court
decision and no publicly documented individual fine**. ⚠️ **The enforcing
authority is in CONFLICT across sources — the MLBF (joint body of the 16
Länder, seated in Magdeburg) versus BAFA as unified market-surveillance
authority. LEFT UNRESOLVED: do not name a single authority to a client.** A
single-source claim worth testing: a **2025–2026 market-surveillance work plan
prioritising consumer banking** — banking-app accessibility, online-banking
checkout, and **ATM and self-service terminal conformance**.

🔴 **And the fact that reframes the region: the European Commission sent Germany
a REASONED OPINION in March 2026 over incomplete transposition of
2019/882.** ==> **The EU's largest banking market is an infringement respondent
on this directive, so the national rule a studio builds against may change.
Conform to Annex I, not to a national checklist.**

**Netherlands — the second financial supervisor on the plane.** The **AFM** has
run an investigation into banking services since **April 2026**, with the
**ACM** expecting formal enforcement in **H2 2026**. **Luxembourg:**
administrative fines **€250–€15,000**. One tracker reports **no confirmed
regulator fine under any national EAA law** as of its stated date. ==> **The
measured state of EAA enforcement eighteen months in is "proceedings opened,
nothing concluded" — which is a commercial window with a closing date, not a
reprieve.**

⚠️ **Terminals carry the long tail: member states may let terminals in use
before 28 June 2025 run to the end of their economically useful life, capped at
20 years.** ==> **Procurement, not remediation** (**Pattern 100**).

⚠️ **DECLARED GAPS: France, Spain, Italy and the Nordics were NOT measured
separately this pass; no member state's open-source EAA conformance connector
was found; and AFRICA AND THE GULF WERE NOT REACHED — the THIRD consecutive pass
in which this KB declares the Africa gap on a different plane.**
#### Pass 27 (2026-12-08) — the shutdown-and-audit duty: EMEA is the only region where one agent triggers two regimes with two different evidence consumers

**The structural fact that makes EMEA different on this plane.** An EU bank
running a credit-scoring agent is, at the same time:

- an **AI Act deployer** — general application **2 August 2026**, with
  credit-scoring high-risk obligations **deferred to 2 December 2027** by the
  Digital Omnibus; and
- a **DORA** regulated entity — DORA has applied since **January 2025**, with
  the first annual report on major ICT incidents appearing **June 2026** — whose
  **AI provider is an ICT third party**, bringing the register, the incident
  classification and the resilience testing with it.

**Two regimes, one agent, two evidence consumers who want different files.** The
AI Act consumer wants logging, human oversight and explainability. The DORA
consumer wants the third-party register entry, the incident record and the
tested-resilience file. **Most vendors address one and leave the client to find
out about the other** — and if the two halves are instrumented separately the
bank pays twice **and the records do not reconcile, which is itself a DORA
finding.**

**The installed base precedes the rule.** The **ECB reports more than 85% of
large banks under European supervision already use AI.** This is a retrofit
market, not a greenfield one — which favours the OTel-schema-first order of
assembly in Pattern 102, because existing agents can be re-instrumented without
being rebuilt.

**The deferral is the implementation window, not relief.** Credit-scoring
high-risk duties at **2 December 2027** give roughly a year of build time with a
hard edge. ⚠️ **This file has already had to correct itself once on this
deadline** — see the earlier EMEA correction about the high-risk date being
deferred by 16 months — and **the sources reached this pass still disagree**:
several say high-risk obligations start 2 August 2026, while others give the
credit-scoring deferral to December 2027. **Check the current status of the
Digital Omnibus amendments before putting either date in a proposal.**

**Forward signal, explicitly not a rule.** A Paris conference on **2 December
2026** raised the prospect of DORA eventually reaching specialist AI companies
under the same framework that already covers major cloud providers — i.e. an AI
provider designated as a **critical ICT third party**. **Direction, not law.**
Do not build on it; do mention it when a client asks what comes next, because it
changes who carries the obligation.

**Opportunity, placed.** `microsoft/agent-governance-toolkit` (MIT, 6,654★) is
**the only permissive project found on this plane that ships an in-repo EU AI
Act mapping with automated evidence export** — plus NIST AI RMF, SOC 2 and OWASP
Agentic Top 10. That is a genuine head start on the AI Act half and **nothing at
all on the DORA half.** The deliverable the client cannot buy is **one schema
feeding both files**: the AI Act logging and human-oversight record, and the
DORA incident and resilience record, cut from the same OTel GenAI trace.
Pattern 105 is this engagement.

**Not reached this pass:** the **UK** as a distinct jurisdiction (FCA/PRA
treatment of agentic AI containment), **Africa** and **the Gulf** — fourth
consecutive pass for the latter two. Declared, not inferred.


#### Pass 28 (2026-12-09) — the post-quantum migration duty: the earliest date in the world is Swiss, and the EU's own instrument names no algorithm

**FINMA Guidance 05/2026 — the earliest hard date located on this plane
anywhere.** Published **9 Jul 2026** as a supervisory communication rather than
a new circular. Central expectation: supervised institutions should have a
**post-quantum cryptography roadmap in place by mid-2027 at the latest.** It
rests on a survey of **60** licensed banks, insurers, managers of collective
assets and financial market infrastructures, run **Nov 2025 – Jan 2026**.
⚠️ **Sources disagree on whether mid-2027 is binding or advisory; they agree on
what it is not — FINMA is reported to prescribe no end date for completing the
migration.** So **the dated obligation is a document, and the cryptography has
no deadline at all.**

**The EU layer, and the gap in it.**
- **DORA** requires *"state-of-the-art"* cryptography and **names no algorithm
  and no date.** This is the pass-23 shape: an open-textured standard a
  supervisor can later read as having always required ML-KEM. **A bank can
  neither demonstrate compliance with it nor be found clearly outside it** —
  which is precisely why a dated, documented roadmap is worth having regardless
  of jurisdiction.
- **ECB** is reported to have written to supervised euro-area banks that PQC
  adoption **"must start now"**. **No date located.**

🔴 **`BaFin Supervisory Communication 11/2026` is NOT CONFIRMED and must not be
cited.** It appears in a single secondary roundup, with a stated validity to
**31 Dec 2028** and a framing of preparation as a governance matter requiring
senior-management commitment. A targeted search returned **nothing** for it —
**while returning FINMA 05/2026 cleanly in the same query**, which is what makes
the absence meaningful rather than a search artefact (G28-2).

🔵 **Possible first mover, unconfirmed: the Bank of Israel** is reported to have
required banks and licensed payment service providers to submit **quantum
transition preparedness plans by early 2026** — *earlier than FINMA*. **One
secondary source only.** If confirmed it reorders this plane's chronology, and
it is the cheapest high-value check available (G28-6).

🪦 **The UK was reached only indirectly**: the Bank of England's July 2026
Financial Stability Report is reported to expect firms to seek assurance on how
**material third parties** are preparing — the same vendor framing as the US
Treasury, arrived at from the financial-stability side. **NCSC's published
2028/2031/2035 milestones were not confirmed against a primary source.**

**Opportunity, placed.** This is the only region where **a dated artefact is
owed to a named supervisor on a published timetable**, and the artefact is a
document — so the engagement is scoped, finite and defensible: **a FINMA-shaped
PQC roadmap delivered before mid-2027.** The economics are better than they
look because **the payload is standardised and the wrapper is not**: the same
**CycloneDX CBOM** satisfies FINMA's roadmap, MAS's 30 Jun 2027 filing and the
US Treasury's vendor-posture question with different cover documents — the same
reuse pass 27 found for the OCC/MAS evidence pack, but with a **standards-body
format (`CycloneDX/specification`, Apache-2.0) instead of a hand-rolled
schema.** Build it with `cdxgen` (Apache-2.0) plus `cbomkit` and
`sonar-cryptography` (both Apache-2.0), diff it quarterly with
`sbom-tool/sbom-tools` (MIT) so the roadmap carries **evidence of progress**
rather than a one-off snapshot. Pattern 108 and Pattern 111. 🔵 **And DORA's
silence is the upsell, not an obstacle:** a client who has a documented
state-of-the-art position on cryptography has one for an instrument that will
never tell them what it wanted.



#### Pass 29 (2026-12-10) — settlement acceleration: the region that bound the clock twenty-two months before the cycle, and whose first deadline passed three days ago

**EMEA is the plane's most valuable region, and the reason is sequencing.** The
EU did not bind T+1 and the reference-data discipline together. **It bound the
discipline first.**

| Step | Applies from | What it covers |
|---|---|---|
| Settlement-discipline rules on **allocations and confirmations** | **2026-12-07** | **IN FORCE — three days before this pass** |
| CSD reporting of **settlement-fails data** | 2027-07-01 | supervisory reporting |
| **T+1 itself**, 23:59 instruction deadline, partial settlement | **2027-10-11** | the cycle change |

The cycle change is a targeted amendment to **CSDR Article 5(2)**, reported as
**Regulation (EU) 2025/2075**, moving most transferable securities traded on EU
venues from T+2 to T+1 and exempting securities financing transactions
documented as single transactions with two linked operations, plus margin
lending. The transition is prepared by **ESMA's High-Level Roadmap to T+1** of
**2025-06-30**. ⚠️ **`3029-G2`: the date 2027-10-11 is corroborated widely; the
regulation NUMBER rests on a single FAQ and one bank page still described the
amendment as in progress. Do not cite the number to a client.**

🥇🥇 **The UK moves on the SAME DAY — 2027-10-11 — and is the only market on
Earth that has published a readiness toolkit.** The **Accelerated Settlement
Taskforce Technical Group** has issued a **Code of Conduct**, an implementation
plan (reported **2026-10-16**), and a **T+1 Implementation Toolkit** with a
**scorecard and readiness checklist**; it committed to a transition-weekend
**Playbook** covering a "happy day" path plus exceptions including heightened
volatility and cyber-attack. **Switzerland aligns voluntarily on the same date
via SIX.**

🥇 **And here is the sharpest open question on the plane.** The UK's requirement
is described as **settlement instructions to CSDs by 06:00 on T+1**; the EU
instrument is summarised as a **23:59** instruction deadline. **Two markets, the
same transition date, two deadlines stated on different clocks.** ⚠️ **`3029-G4`:
I do NOT claim these conflict — they are secondary and differently expressed.
But a firm trading both must satisfy both formulations, and whether that needs
one pipeline or two is undetermined and worth a client's money to resolve.**

**Saudi Arabia, measured for the first time after five consecutive passes of MEA
absence** (`3029-G5`): exchange-traded equities settle **T+2**; negotiated and
OTC trades are set bilaterally within **T+0 to T+5** with **T+2 applied by
default** where the parties specify nothing; **Edaa** is the depository and
settlement agent and **Muqassa** the CCP; the **CMA opened the market to all
categories of foreign investor from 2026-02-01**, retiring the Qualified Foreign
Investor regime. **No T+1 move is announced.** ⚠️ One source (an RBC market
profile) claims Saudi same-day settlement, contradicting everything else and
assessed as outdated — declared, not resolved.

##### Opportunities — settlement acceleration · EMEA

1. 🥇🥇🥇 **Sell against 2026-12-07, not 2027-10-11.** The allocation and
   confirmation duty **is already live** and every competitor is still writing
   decks about October 2027. **A programme scoped to the cycle date is scoped to
   the wrong date, and saying so in the first meeting is the differentiator.**
   Deliverable: Pattern 113's affirmation clock, in production, now.
2. 🥇🥇 **Resolve the 06:00-versus-23:59 question for a dual-market client and
   sell the answer.** It is a short, bounded piece of regulatory engineering with
   a direct architectural consequence — one instruction pipeline or two. **No
   published source resolves it.**
3. 🥇🥇 **Score every client against the UK scorecard, including non-UK
   clients.** The AST toolkit is free and it is the only published readiness
   artefact in any region. **Using a British instrument to assess a German or
   Saudi firm is defensible precisely because no local equivalent exists** — and
   it converts a free document into a billable baseline.
4. 🥇 **Build the CSD fails-reporting feed ahead of 2027-07-01.** It is dated,
   it is supervisory, and it is the one requirement on this plane whose consumer
   is a regulator rather than a counterparty.
5. **Saudi Arabia: the T+2 default is the opening.** Negotiated trades settle
   **T+2 only because the parties said nothing**. A firm that does not know how
   many of its Saudi trades are defaulting into T+2 has a reference-data gap and
   a newly opened foreign-investor flow on top of it.
6. **The CDM patent-acceptance step (Pattern 116)** lands hardest here, because
   the model's sponsors — ISDA, ISLA, ICMA — are the associations whose EMEA
   members are most likely to have adopted it already **without performing the
   acceptance act.**

🔵 **Why EMEA is the best region on this plane:** it is the only one with a live
obligation, a future dated obligation, a published scorecard, and an unresolved
technical question all at once.
#### Pass 30 (2026-12-10) — payment reversal: the only region where the answer is "not yet", and that is the sellable part

**The instrument is in flight, and its state must be stated precisely.**
PSD3 and the PSR reached **Council first-reading texts reported as adopted on
2026-10-29**, and **they are not law**. Reported applicability is **Q2/Q3 2028**.
What they carry that bears on this plane: **verification of payee** for credit
transfers, **strengthened fraud refunds**, and an explicit **reallocation of
liability between payer, payee and PSPs**. ⚠️ **Sources conflict on the
timeline** — one places provisional political agreement in November 2025 with
formal adoption still outstanding in August 2026 — **and none of these texts was
read (`3030-G1`).**

**Today's actual mechanism is a rulebook, not a statute.** A SEPA credit
transfer is recalled under the European Payments Council's Recall procedure,
which is a **request to the beneficiary's PSP with no entitlement attached**.
`"sepa recall"` quoted returns **0** repositories; unquoted it reads 4.
`"sepa credit transfer recall"` returns **0** quoted and **0** unquoted.

**The one asset with a European centre of gravity is mislabelled.**
`dvbern/iso20022` (16★, Swiss, pushed 2026-08-19) reports `NOASSERTION` and is
**canonical Apache-2.0 reformatted as Markdown** — decomposed to residue 0 in
`intel/trends.md` `T233`. ⇒ 🟢 **A European engagement can adopt it; the repo
page is what stops them.** `socrates8300/k2payments` (2★, Rust, `mx20022`
runtime) is **AGPL-3.0** — flag before any build.

##### Opportunities — payment reversal · EMEA

| # | Play | Why it lands here specifically |
|---|---|---|
| 1 | 🥇🥇 **Sell the liability-allocation evidence trail BEFORE PSD3 applies.** The PSR reallocates who bears a fraud loss; the evidence that decides the allocation is generated at payment time, years earlier. | **A 2028 applicability date with a 2026 evidence requirement is the one shape where early work is strictly cheaper than late work (Pattern 125).** Nothing to retrofit if the trail already exists. ⚠️ Sell it against the mechanism, never against a date this pass could not verify. |
| 2 | 🥇 **The verification-of-payee integration, scoped as fraud prevention rather than compliance.** | It is the only PSD3 element with an unambiguous technical shape, and it reduces the number of recalls a client ever has to send. **Justifiable on cost today with no reference to the regulation.** |
| 3 | 🥇 **The `dvbern/iso20022` licence clarification as a one-line engagement opener.** Establish in writing that a 16★ Swiss payments library carrying `NOASSERTION` is substantively Apache-2.0, with the fingerprint arithmetic attached. | **This is the cheapest credibility artefact in the region**: it unblocks an adoption decision a client's counsel has probably already refused, and it costs an afternoon. See `T233` and **Pattern 124**. |
| 4 | **The Recall-versus-entitlement briefing.** A written statement that today's SEPA recall is a request, not a right, and what that means for a client's customer promises. | **Clients routinely describe their recall capability to customers as a guarantee.** The briefing is risk reduction, and it needs no new code. |

🔴 **What NOT to sell here:** a PSD3 readiness programme priced against a hard
date. **The texts are not law, the applicability is reported as 2028, and the
sources disagree with each other.** Anyone quoting a firm PSD3 deadline today is
quoting a secondary source — including this file, which says so.


---

#### Reusable identity / KYC onboarding — EMEA (pass 31, 2026-12-11)

**Market map.** This is the only region with a **binding duty that names banks**,
and the only region where **the thing to integrate with does not yet exist**.
Primary text read this pass (§31.1–31.2): consolidated **Regulation (EU)
910/2014 as amended by (EU) 2024/1183**, Arts 5a(1), 5b and 5f(2).

- **Art 5f(2) enumerates "banking, financial services"** among the sectors whose
  private relying parties must accept the wallet — **+36 months from the entry
  into force of the implementing acts**, derived in circulation as 2027-12-24.
  🔴 **The primary text contains no calendar date.**
- **Art 5a(1)**: Member States provide at least one wallet at **+24 months**
  (derived as 2026-12-24 — **13 days from this pass**).
- 🔴 **Substrate reality: no Member State had a certified wallet as of
  2026-11-30**, and the Commission had published no list in the Official
  Journal. 24 of 27 reported as expected to miss. **Denmark's AltID** has been
  in production since **2026-06-03**; Germany reported for **2027-01-02**,
  Finland and the Netherlands into 2027, Sweden testing from December 2026,
  Malta's provider tender bid deadline **2026-12-09**.

**Opportunity, placed — and the sequencing is the whole value.**

1. 🥇 **The Art 5b registration dossier, and it is sellable this quarter.**
   Registration is triggered by **intent to rely** (Art 5b(1)), *not* by the
   36-month clock, and it must state **the data to be requested** (5b(2)(c)).
   Then 5b(3) makes that filing a **hard allowlist**: "shall not request… any
   data other than that indicated". **Deliverable: the registration dossier plus
   a CI conformance test asserting every OpenID4VP request is a subset of the
   filed list.** Nobody is selling this; it is a prerequisite to lawful use.
2. 🥇🥇 **The Art 5b(10) intermediary opinion — the most sellable sentence on
   the plane.** "Intermediaries acting on behalf of relying parties shall be
   deemed to be relying parties and **shall not store data about the content of
   the transaction**." Every bank that plans to outsource wallet acceptance to
   an IDV vendor needs this assessed, and **the prevailing vendor model stores
   verification records**. Deliverable: an intermediary-classification and
   data-retention opinion naming which vendors can lawfully sit in the path.
3. **The anchor memo instead of a countdown.** Because both deadlines are
   relative clocks on an unstated anchor (§31.1), the defensible artefact is a
   memo identifying the implementing acts under Art 5a(23) and Art 5c(6), their
   entry into force, and the arithmetic. **Sell the anchor, not the date.**
4. **Build the bank side now, on Apache-2.0.** `eudi-srv-verifier-endpoint`,
   `eudi-srv-pid-issuer` and the `eudi-lib-*` family are **all Apache-2.0**
   (§31.4). The EUPL-1.2 licence attaches only to the **citizen wallet app**,
   which a bank has no reason to fork. **The licence objection to this programme
   does not survive contact with the repository list.**
5. **Pseudonym support (Art 5b(9)) and mutual relying-party authentication
   (Art 5b(8))** are two concrete, testable requirements absent from every
   vendor deck read this pass.

🔴 **What NOT to sell here:** an end-to-end EUDI integration with an acceptance
test against a real wallet. **There is no certified wallet to test against.**
Scope the engagement to the relying-party side, the registration dossier and
conformance against the reference implementation — and say in the proposal that
end-to-end certification is **blocked on the Commission's OJ list**, not on the
delivery team. Also: **Art 5f(1) binds public-sector bodies with no grace
period** and is routinely conflated with the bank clause — do not quote it at a
bank.

#### The delegated layer — EMEA (pass 32, 2026-12-11)

**This region is the plane.** Three instruments, all of which put their content
one level down from the document a client can read.

**1. DORA — in force, and its substance is in nine acts no open corpus holds.**
Ten of its 64 articles delegate (`T241`); the nine RTS/ITS are
`2024/1502`, `2024/1772`, `2024/1773`, `2024/1774`, `2025/301`, `2025/302`
(ITS), `2025/532`, `2025/1190` and `2024/2956` (the Register of Information ITS).
**The ESAs designated the first 19 critical ICT third-party providers on
2025-11-18** — AWS, Microsoft Azure, Google Cloud, IBM, Bloomberg, LSEG, TCS,
Orange, and others including Capgemini, Kyndryl, NTT DATA, Oracle and SAP.
2026 is the first full year of direct oversight. **Art. 35 provides periodic
penalty payments of up to 1% of average daily worldwide turnover** for a critical
provider. ⚠️ A widely repeated "10% of annual global turnover" figure could not
be verified and should not be quoted (`3032-G2`). ⚠️ One provider reportedly
appealed its designation in early 2026 arguing its services are not "ICT
services" under DORA; **no outcome in any source** — and if it succeeds the
definition itself moves.

**2. eIDAS2 — the deadline is computed, not written, and it is 13 days away.**
Member State wallets due **2026-12-24** (24 months from the implementing acts'
entry into force on 2024-12-24); private relying-party acceptance **2027-12-24**
(36 months), **exempting micro and small enterprises** per Recommendation
2003/361/EC. The 2026 amendments to those acts are cited inconsistently by
secondary sources as **(EU) 2026/1731** and **(EU) 2026/1730** (both in force
2026-08-11) and neither is verifiable from here (`32.2`, `3032-G1`).

**3. The AI Act — its own clock moved because the second level was late.**
Regulation (EU) **2026/1744** (OJ 2026-07-24, in force 2026-07-27) deferred
**Annex III high-risk to 2027-12-02** (+16 months) and Annex I embedded to
2028-08-02. **Art. 50 transparency, the prohibitions and GPAI duties were not
deferred.** The recital's stated reason is the delayed availability of standards,
common specifications and guidance (`32.3`). 🔴 **Any deck still showing
2026-08-02 as the Annex III date is five months stale.**

**Adoption.** An AWS-commissioned Celent read says **67% of banks plan to launch
customer-facing generative AI in 2026**. Deloitte's EMEA model-risk work finds AI
model use growing fastest among *smaller* institutions, concentrated in fraud
detection and customer experience, **with governance gaps persisting**. Forvis
Mazars' framing is the one to use in a proposal: scaling AI needs model
governance, validation, explainability, monitoring, human oversight and data
lineage — **capabilities a regulated institution already owns through model risk
management.** Fenergo expects AI in compliance to become a necessity in 2026,
driven by financial-crime capacity pressure.

📌 **Engagement shape: the delegation map (Pattern 133) is the entry product, the
register (Pattern 134) is the first build, and the relying party (Pattern 135) is
the thing with a date on it.** ⚠️ **Do not promise "certified" wallets: the index
position this KB carries is no certified wallet in any Member State as of
2026-11-30, and Art. 5f acceptance attaches to certification, not delivery.**


#### The reserve-and-redemption duty — EMEA (pass 33, 2026-12-12)

🔴 **`eba.europa.eu`, `esma.europa.eu`, `eur-lex.europa.eu`,
`www.bankofengland.co.uk` and `www.fca.org.uk` are all policy-blocked
(`T253`), and no MiCA primary-text git mirror exists (`T254`).** EMEA is the
region this pass could least verify, which is the opposite of its usual
position.

**🥇 The measured headline: MiCA created two token classes and one has no
takers.** As of **2026-09-01**: **39 EMTs issued** under MiCA, **0 ARTs
authorised** — and **36 of the 39** came from electronic money institutions
rather than banks. ⇒ 📌 **The asset-referenced token, the class MiCA spends most
of its text on, is empty two years in. A studio pitching ART compliance is
pitching into a market of zero.**

**Supervision has a named first subject.** The **EBA classified USDC (Circle
Internet Financial Europe SAS) as the first significant e-money token**
(press release **2026-10-14**); **dual EBA/national supervision began
2026-11-12**. Significant EMTs from EMIs are supervised jointly, with the EBA
holding **liquidity and own funds**. The EBA has separately **consulted on a
methodology for setting fines**, and in its MiCA-review response called existing
issuer requirements broadly appropriate while urging changes for
**third-country multi-issuer schemes**.

**The duty's form.** Redemption is a **standard, not a number**: *"at any moment
and at par value"*, generally free of charge, with Art. 50 prohibiting interest.
A reserve deposit floor of **30%** is attributed to **Art. 54** by secondary
sources. 🔴 **And one commentary states plainly that proof of reserves is NOT a
MiCA requirement, and that for a non-significant EMT neither monthly reserve
disclosure nor a periodic reserve audit is either.** If that holds, **MiCA's
transparency duty is weaker than the US one it is usually compared against** —
flagged as secondary and unverified.

**🥇🥇 The UK is the sharpest object on this plane.** Policy statements from the
**Bank of England and FCA, June 2026**, split the regime:

| | FCA regime (non-systemic) | BoE regime (systemic, after HMT recognition) |
| --- | --- | --- |
| **Redemption** | **end of the next business day** | **within 24 hours** |
| **Backing** | statutory trust over backing assets (PS26/10) | statutory trust + **30% unremunerated central-bank deposits** (cut from 40%), 70% short-term gilts |
| **Size control** | — | **£40bn issuance guardrail** per systemic coin (replacing holding limits) |

KYC is completed **before** the redemption clock starts. The Code of Practice
was to be finalised **by end-2026** (feedback closed 2026-09-22).

⇒ 🥇 **The same sterling token owes 24 hours or one business day depending on a
Treasury recognition decision taken AFTER it is issued. The issuer cannot know
its own SLA at build time** — so the redemption engine must be built for the
stricter number and prove it, which is an architecture requirement, not a
compliance document.

**Supply, measured.** Thin and compromised. The only MiCA-specific artefact is
[`AAH20/mica-stablecoin-reserve-auditor`](https://github.com/AAH20/mica-stablecoin-reserve-auditor)
(0★) and **its Apache-2.0 is modified in the §8 liability clause** (`T259`) —
**do not adopt it without a licence review**. The only UK artefact is
[`coinbase-policy/UK_stablecoin_tbill_model`](https://github.com/coinbase-policy/UK_stablecoin_tbill_model)
(0★, **no licence file**), an issuer's policy model of gilt capacity, not
reusable code. **Qivalis** — ten European banks, formed December 2025 — is
building a euro stablecoin and has published nothing open.

**Opportunity, placed.** The **dual-SLA redemption engine**: one queue that
provably meets 24 hours while reporting against next-business-day, with the
statutory-trust segregation evidenced per request. Nobody has built it, the
requirement is published, and **the 30%/70% split makes the liquidity model
arithmetic rather than judgement.**
#### The scored person's three duties — EMEA (pass 34, 2026-12-12)

🥇🥇🥇 **This region supplies the fleet's controlled experiment, and it is the
reason the "recipient" law could be falsified at all (`34.1`).** GDPR
**Article 20** (export) and **Article 22** (reasoned review) are owed to the same
person, enforced by the same authority, carry the same one-month clock
(art. 12(3)) and have been in force the same eight years — and their tiers are
nothing alike: **8 permissive live repos and 4,132 stars** against **3 repos and
2 stars**.

**The doctrine is this industry's own, and it is a pair of cases, not one.**
*SCHUFA* (**C-634/21**, Dec 2023) held that a credit reference agency's own score
calculation falls within art. 22 where it **determines preponderantly** the
downstream credit decision — rejecting the argument that only the bank decides,
and so reaching **upstream vendors**. The operative **explanation** right,
however, is better supported as living in **art. 15(1)(h)**, made practically
effective by *Dun & Bradstreet Austria* (**C-203/22**, Feb 2025); art. 22(3)
itself contains no explanation right. ⚠️ **Sources that attribute the
explanation holding to *SCHUFA* are the least reliable** (`34.15`).

🔴 **And the region just killed its own financial portability mandate.** On
**2026-11-04** the Commission announced its intention to **withdraw FiDA** within
six months, listing it in the 2027 work-programme withdrawal annex, after three
years with the co-legislators and **no trilogues since June 2025**. ⚠️ **Not yet
final** — Parliament and Council must be heard and it must appear in the OJ, so
**do not write "FiDA is repealed"** (`3034-G7`). Practical effect if it
completes: **the only EU-wide right to share financial data with a third party
is the payment-account right**, moving from PSD2 into the Payment Services
Regulation; savings, pension and insurance data revert to commercial agreement.

🔵 **Advances `legal`'s open gap `3038-G2`, which warned against propagating the
Digital Omnibus as settled law.** Reported here with a number: the AI Act
amendment is **Regulation (EU) 2026/1744**, and it pushes the Annex III
high-risk obligations — which **expressly include credit scoring** and life and
health insurance pricing — to **2027-12-02**. DORA and GDPR continue to apply
independently. ⚠️ Still secondary (`eur-lex` and `curia` both refused); `legal`'s
caution on the art. 30(5) **250→750** threshold is **not** resolved here and
should still not be propagated.

##### Opportunity — EMEA

The gap is **art. 15(1)(h) tooling**: an explanation artefact for a scored
individual that survives a supervisor's reading, built for a CRA or a lender
whose score "determines preponderantly". Nothing in the measured tier does this
— `abhis-s/xai-eu-right-to-explanation` is the only repo named for it and it is
an **unfilled template** (`34.5`). See `Pattern 146`. For the export duty,
`ethyca/fides` (**Apache-2.0**, 484★, alive) is the serious base — **not**
`ethyca/fidesops`, the four-year-dead predecessor the census ranks first
(`34.10`).


#### Pass 35 (2026-12-13) — open banking: Europe advanced and retreated on the SAME plane in the same year

🥇🥇 **This is the most important regional structure this pass measured, and it
falsified the pass's own prediction.** `35-P6` said North America would be the
*only* region to move backward. EMEA moved **both** ways at once, on one plane:

| Instrument | Scope | Direction in 2026 |
|---|---|---|
| **PSD3 + PSR** | **Payment** accounts (open banking) | 🟢 **FORWARD** — final texts agreed **2026-04-23**; Parliament's indicative final vote **2026-12-14**; market applicability **H2 2027 – Q2 2028** |
| **FiDA** | **All** financial data (open finance) | 🔴 **BACKWARD** — named among **18 pending proposals the Commission intends to withdraw**, reported **2026-11-04**; **no trilogue since June 2025** |

⚠️ The FiDA picture is contested and is printed that way: a **Cypriot Council
presidency non-paper of 2026-04-06** tried to unblock the file, and some trackers
still describe it as "in trilogue" or "temporarily halted" rather than withdrawn.
**The Commission's own withdrawal notice is the authoritative check and could not
be read — `finance.ec.europa.eu` and `eur-lex.europa.eu` are both refused**
(`3035-G2`).

⇒ 📌 **`3035-R7`: Europe is not retreating from open banking; it is declining to
extend it beyond the payment account.** The regime that survived is precisely the
one whose interface **already exists and is already in production**; the one that
would have required a new interface across insurance, pensions, investments and
credit is the one being dropped. 🥇 **That is this pass's structural law
(`3035-R2` — mass follows who agrees the schema) appearing in the LEGISLATURE
rather than in the code: a mandate is cheap to extend along an interface that
was built and expensive to create where none is.**

**What this means for a European engagement, concretely.** Build against **PSD2
today**; treat **PSD3/PSR as a migration with a 2027–2028 horizon**, not a
target; and **do not price open-finance (non-payment) data access into a 2027
roadmap** — the instrument that would have compelled it is on a withdrawal list.

**The substrate, and its licence trap.** EMEA has the plane's deepest code and
its heaviest copyleft: `OpenBankProject/OBP-API` (**AGPL-3.0**, **1,744 ★**,
pushed 2026-12-11) is the head of the entire plane at **27.7 %** of its stars,
and `adorsys/open-banking-gateway` (342 ★) and `adorsys/xs2a` (154 ★) are also
AGPL-3.0. **Copyleft holds 47.6 % of the plane's stars on 12 % of its
repositories.** The permissive route exists and must be chosen deliberately —
`petafuel/styx` (Apache-2.0), `adorsys/xs2a-connector-examples` (Apache-2.0),
`finlabsuk/open-banking-connector` (MIT, pushed 2026-12-09),
`wso2/financial-services-accelerator` (Apache-2.0),
`enablebanking/open_banking_eidas_broker` (Apache-2.0). Recipe `P35-2` in
`compose/patterns.md` is built entirely from that permissive set.

⚠️ **UK licence boundary, measured:** `OpenBankingUK` publishes **11 repos / 294
stars**, and the split runs between tools and specs — `conformance-suite` (MIT,
601 files / 73.6 MB, pushed **2026-12-10**), `directory-api-specs`,
`read-write-api-docs-pub` and `conformance-dcr` are **MIT**, while
`read-write-api-specs` — **the org's most-starred repo at 110 ★** — and the ISO
code sets carry **no licence**. **The things that execute are MIT; the things
that define are not.**

**Wider AI-in-finance context.** The EU AI Act's **Annex III high-risk
obligations are deferred to 2027-12-02** by the Digital Omnibus — the second
consecutive pass in which this KB has had to move that date. **67 %** of EMEA
banks plan to launch customer-facing generative AI in 2026 (Celent via AWS);
**40 %** of firms report advanced AI adoption, more than double the regulators'
share, and **data privacy is the top perceived risk at 73 %** (CCAF). Deloitte's
EMEA model-risk work puts fraud detection and customer experience as the leading
use cases with governance gaps persisting.

#### 2026-12-15 (pass 36) — the reading duty

**EMEA owns the UBO sub-plane and it is the thin half of this plane (`36.5`).**
`openownership/data-standard` (BODS) is its head at **87 ★ — and NOASSERTION**.
The whole UBO top-twelve sums to roughly **283 ★ against the sanctions plane's
2,043 ★: about 7 : 1** (`36-P3` HIT). **Mass floor stated: the UBO head is 87 ★
and five of its top twelve are NOASSERTION, so this is a small, poorly-licensed
field, not a market.**

**The natural experiment that makes this region worth reading.** CJEU
**C-37/20 + C-601/20** (2022-11-22) struck down open public access to
beneficial-ownership registers. The duty to *collect* survived; the public
*read* was revoked. **`openownership/register` — the only open running register
— has been cold since 2024-10-30 (AGPL-3.0, 21 ★), while the data *standard*
kept shipping.** ⇒ **Revoke the read and the consumer dies; the format
survives.**

**Opportunity.** **AMLD6 operational legitimate-interest access is due
2026-07-10**, and secondary reporting says obliged entities must then be given
access to *historical* UBO data. That is an ingest-and-retention problem on an
access-controlled feed — **build for the three-tier access model (authorities /
obliged entities / legitimate interest), because the public-read architecture is
dead law.** The **EU AI Act Annex III** high-risk duties covering **credit
scoring** are now reported as moved to **2027-12-02** by an AI Omnibus said to
have entered into force 2026-07-27 — ⚠️ **third pass carrying this item, first
on which sources claim force rather than pendency, still unverifiable because
`eur-lex` is blocked (`36.11`).** **DORA** (since 2025-01-17) is the live
instrument and it reaches AI vendors as ICT third parties.

#### Pass 37 (2026-12-15) — the obligation is here, the substrate is thin

**EMEA owns the obligations on this plane and almost none of the code.** EMIR
REFIT, MiFIR RTS 22 and SFTR are European instruments, and the measured open
tier for all three together is **21 ★** (`37.2`) — the thinnest substrate for
the heaviest rulebook found in any region this pass. The only pieces that exist:
[`bwbadger/mifid2-rts`](https://github.com/bwbadger/mifid2-rts) (BSD-3-Clause,
18 ★ — the **RTS text rendered executable**, not a reporting tool),
[`robfordww/mifir-concat`](https://github.com/robfordww/mifir-concat) (MIT, 2 ★,
derives the MiFIR CONCAT national-ID), and
[`skupriienko/emir-upi`](https://github.com/skupriienko/emir-upi) (NOASSERTION,
0 ★, pushed 2026-12-12, pre-T+1 rejection triage).

**The one organised exception is FINOS.** [`finos/common-domain-model`](https://github.com/finos/common-domain-model)
(**NOASSERTION**, 309 ★) and [`finos/rune-dsl`](https://github.com/finos/rune-dsl)
(**Apache-2.0**, 51 ★) are the only industry-governed assets on the filing side
anywhere. 📌 **The grant splits across the two: the MODEL is unasserted, the
TOOLCHAIN is Apache-2.0. Take the toolchain.**

**Supervision runs through DORA, not through a new AI rulebook.** The ECB is
reported to have found **>85 % of significant banks using AI by June 2026** and
treats it as operational resilience, reviewed in SREP. The 2026 Digital Omnibus
is reported to **delay the high-risk timetable while preserving the
financial-supervision exception (Art. 74(6))**, under which the national
financial supervisor is normally the market-surveillance authority. ⚠️ **Carried
as secondary: `eur-lex` remains unreachable from this environment (25th pass),
so no AI Act or Omnibus date in this section has been read at source.**

⇒ **Opportunity: EMEA is the region where a reporting engagement is a BUILD and
the client knows it.** Pattern 152 is written for exactly this buyer, and the
proposal's strongest line is the measured absence, not a tool list.


#### Pass 38 — the `auth.*` / card-rail plane (2026-12-15)

**EMEA holds the only all-message library on earth, and therefore the only
permissive route to `auth.*`.** `prowide/prowide-iso20022` (Apache-2.0, 239 ★,
pushed 2026-12-14) models **every** ISO 20022 message including the `auth.*`
regulatory family — which is why the region matters out of proportion to its
star mass here (`38.1`). Around it: `sebastienrousseau/bankstatementparser`
(Apache-2.0, 67 ★) and `pain001` (Apache-2.0, 49 ★), `viafintech/camt_parser`
(MIT, 22 ★), `dvbern/iso20022` (NOASSERTION, 16 ★, Swiss),
`prog-nov/iso20022-messages-for-go` (Apache-2.0, 13 ★, SEPA),
`kpavlov/jreactive-8583` (Apache-2.0, 357 ★) and — the one to keep out of a
deliverable — `jpos/jPOS` (**AGPL-3.0**, 740 ★).

**Regulation is the densest and the dates are firm.** AI Act general application
**2026-08-02**; **high-risk creditworthiness-scoring duties from December 2027**;
DORA has **no AI-specific chapter** but reaches AI vendors as ICT third parties,
with 19 critical providers designated in 2025. The ECB reported **>85 % of
significant supervised banks using AI** — ⚠️ **attributed to June 2026 in one
law-firm analysis and to Patrick Montagner in February 2026 in another; the
discrepancy is unresolved and the figure is carried as reported, not
verified.** ⚠️ A vendor blog's claim of an **ECB AI-cybersecurity action-plan
deadline of 2026-10-31** could not be confirmed against any ECB publication and
is **not** treated as firm.

**Opportunity:** EMEA is the only region where an `auth.*` engagement can start
from a permissive base at all. **`prowide-iso20022` plus schema work nobody has
done in public is the entire offer — and it is a genuine moat, because the
alternative route (`iso20022-playset`) is GPL-3.0.**

#### Pass 39 (2026-12-15) — securities post-trade settlement

**EMEA is where this plane is actually happening, and it is the only region with
code placed in it by evidence rather than inference.**

**The T+1 migration — dates, with their provenance:**

- **EU go-live 11 October 2027.** CSDR settlement-discipline changes phase in:
  **7 December 2026** (allocations and confirmations) → **1 July 2027** (CSD
  fails reporting) → **11 October 2027** (23:59 instruction deadline, partial
  settlement).
- Secondary sources name the instrument **Regulation (EU) 2026/1536**, published
  in the OJ **2026-10-14**. 🔴 **Not verified against the Official Journal:
  `eur-lex` is unreachable from this session's network policy, which is now the
  25th consecutive pass in this fleet without a primary normative host.**
- **UK:** amendment to Article 5 of UK CSDR, implementation expected **during
  2026**.
- Structural note worth repeating to a client: the EU transition spans **27
  Member States and 30+ CSDs**, multiple currencies, settlement systems and
  legal frameworks. **It is not one migration; it is thirty.**

**Tokenised settlement in central bank money — the Eurosystem track:**

- **Pontes** links DLT platforms to TARGET Services; **pilot from the end of
  Q3 2026**. **Appia**, the long-term wholesale blueprint, is scheduled **2028**.
- 2024 exploratory trials: **64 participants, 50+ trials/experiments**, with
  **€1.6 bn settled**; the ECB's own bulletin counts **58 distinct use cases**.
  🔴 The two counts come from different sources and are **not reconciled here**.
- **Collateral:** DLT-issued securities **from CSDs** pledgeable since
  **2026-03-30**; assets from **DLT Pilot Regime platforms from June 2027**.
- Size proxy: tokenised traditional assets on public chains grew
  **€4.7 bn (Q1 2025) → €23.3 bn (Q1 2026)**, roughly 5×.
- 🔴 **IOSCO's 2026 monitoring report (FR/06/2026) and the ECB macroprudential
  bulletin both say a wallet-based model displacing the account-based model at a
  CSD is unlikely any time soon.** The tokenisation track is **additive**, not a
  replacement — price engagements accordingly.

**AI regime:** secondary sources report **Regulation (EU) 2026/1744 (Digital
Omnibus on AI)** moving Annex III high-risk obligations from **2026-08-02 to
2027-12-02**. 🥇 **Status upgrade worth recording: the fleet's `legal` pass 41
carried this as "adoption formally pending"; it now carries an OJ number in
secondary sources** — but **still unverified against primary text** for the
reason above, so it is reported, not relied on. Only two financial uses sit in
Annex III: **creditworthiness/credit scoring of natural persons** and **risk
assessment and pricing of life and health insurance**. 🔴 **Sources conflict on
fraud detection** — one carves it out, another lists it as high-risk; the Annex
III text settles it and could not be read. **DORA** has applied since
**2025-01-17**, and **Article 9(10) of the AI Act expressly permits folding AI
risk management into existing DORA ICT procedures** — the single most useful
sentence in this section for a bank engagement.

**Code actually placed in EMEA:** **`TokenySolutions/T-REX`** (269 ★,
**GPL-3.0**, Tokeny, Luxembourg) and the **`CMTA/*` estate** (CMTAT 84 ★
**MPL-2.0**, RuleEngine 9 ★, CMTAT-Solana, CMTAT-Confidential — CMTA is the
Capital Markets and Technology Association, Geneva). **Both canonical reference
implementations of a regulated security token are European and both are
copyleft.**

**Opportunity:** EMEA is the only region where a settlement engagement has
**both** a dated binding programme **and** local reference code. The offer is
the T+1 readiness programme with the tokenisation track as the option — and the
first deliverable is a **licence decision** (GPL-3.0 T-REX vs MPL-2.0 CMTAT vs
build), because that choice is irreversible once contracts are written.


#### Pass 40 (2026-12-15) — retail insurance claims

**EMEA owns the platform layer of this plane, and it is frozen.**

- **`aposin/openinsuranceplatform`** — **94 ★, Apache-2.0, last push
  2019-11-27**. **APOSIN is a Vienna-based association** promoting open-source
  insurance software and open interface standards, and the platform traces to
  **Allianz SE's** 2017 initiative for an open platform to build and run
  insurance software (framed at the time on the Cloud Foundry model). Allianz's
  Aquila UI component library was published through the same vehicle.
  ⇒ **The most institutionally serious attempt to open-source a core insurance
  platform came out of EMEA, is permissively licensed, and has not been touched
  in seven years.**
- **OpenL Tablets** (214 ★, **LGPL-3.0**, pushed **2026-12-15**) — the one
  maintained rules engine on the plane. **Its copyleft is the single most
  consequential licence fact here** (see `verticals/solutions.md`).
- **Openkoda** is marketed from this region as an MIT insurance platform and
  **measures as a README-only repository with no licence file** (see
  `repos/trending.md`). **Not counted as EMEA substrate.**

**Regulation — the most quantified adoption picture of the four regions.**

- **EIOPA's generative-AI survey: 347 insurers across 25 EEA countries, 65 %
  already using generative AI and a further 23 % planning to** (published
  2026-02-02). **This is the only four-region source on this plane with a named
  sample size and frame**, and it is a supervisor's own survey rather than a
  vendor's.
- EIOPA places AI across the value chain — pricing, underwriting, **claims
  management** and fraud detection — with chatbots answering claims queries
  already in production, and expects claims/underwriting/fraud to deepen over
  **three to five years**; **explainability and reliability** are named as the
  binding constraints.
- **AI Act placement matters and cuts in Globant's favour on this plane:**
  life and health **risk assessment and pricing** is classified **high-risk**;
  **claims handling is not named as high-risk** in the sources read, and is
  governed by existing insurance regulation plus EIOPA's **August 2025 Opinion on
  AI governance** for non-high-risk uses.
- ⚠️ **A letter to EU institutions on clarifying the AI Act's application to
  insurance is dated 2026-04-14, and its CONTENT could not be retrieved** —
  title and date only. **Declared as unread, not summarised.**

🥇 **The EMEA opening is the inverse of NA's.** NA must build evidence pipelines
because the examiner is arriving; **EMEA's claims work sits OUTSIDE the
high-risk tier**, so the obligation is governance and explainability rather than
conformity assessment. ⇒ **Sell claims automation in EMEA as the LOW-friction
AI use case it actually is**, and keep pricing/underwriting engagements — which
*are* high-risk for life and health — in a separate, more expensive bucket.
**Conflating the two overprices the claims work and underprices the risk.**

🔴 **And the substrate contradicts the adoption.** EMEA has **65 % generative-AI
adoption** among 347 supervised insurers and its flagship open platform has been
**dead since 2019**. **High adoption of AI is not evidence of open substrate;
these insurers are buying or building privately.**

#### Pass 41 (2026-12-18) — mortgage AI: creditworthiness is high-risk, and the date it bites is in open dispute

**Regulatory posture: the duty is settled in substance and UNSETTLED in timing,
and this pass publishes the conflict rather than resolving it.**

- **Substance (not disputed):** the EU AI Act classifies AI used for
  **creditworthiness assessment and credit scoring of natural persons** as
  **high-risk** (Annex III). Mortgage underwriting sits squarely inside it.
- 🔴 **Timing (disputed across sources):** one compliance vendor states the
  high-risk obligations became enforceable **2026-08-02**; a major law firm
  reports that the **Digital Omnibus postpones application of the core Annex III
  high-risk requirements to 2027-12-02**. **Both are secondary. `eur-lex` is
  refused by this environment's network policy (24th consecutive pass), so the
  Official Journal was NOT read and no date is asserted here as fact.**
  📌 **A 16-month spread in when a duty bites is the difference between a
  remediation engagement and a roadmap conversation — this must be confirmed
  against the OJ before it is quoted to a client.**
- **Supervisors are NOT adding a layer:** the **EBA**'s mapping found the AI Act
  **complementary** to existing EU banking and payments legislation, with **no
  significant contradictions** and **no immediate need for new or revised
  guidelines**. The **UK FCA** has concluded existing rules suffice and plans **no
  AI-specific regulation at present**.

⇒ **The EMEA engagement shape is therefore a CONFORMITY pack against existing
model-risk governance, not a new control framework** — and its artefacts overlap
almost completely with the North American GSE pack (Pattern 41.2), which is the
cross-sell.

🔴 **Supply side: EMEA contributes NO maintained on-plane mortgage substrate that
this pass could place.** The nearest EMEA-adjacent on-plane artefact found was
`urlaubsverwaltung` — **a German leave-management app that appears only because
`urla` is a substring of `Urlaubsverwaltung`**, i.e. a contaminant, not a
finding. **Declared as a measured absence: EMEA has the strictest duty on this
plane and the least open code for it.**

🔴 **Adoption figures: none usable.** The regional searches returned law-firm and
vendor commentary rather than mortgage-specific adoption rates. One vendor
survey's claim that a quarter of financial firms are headquartered outside Europe
while operating within it is **cited as vendor-sourced and not independently
verified.**



#### Pass 42 (2026-12-19) — filing: the UK registrar publishes its entire running filing service under MIT, and it has one star

**Plane: statutory structured filing.** Sealed envelope `7753aa4539a4`.
**Substrate measured: ~370 ★ — thin for the region's market size, and the
thinness has a cause that is not the licence.**

🥇 **Companies House publishes the service it is statutorily obliged to run, in
parts, under MIT — 630 repositories.** The accounts-filing path is complete:
[`accounts-filing-web`](https://github.com/companieshouse/accounts-filing-web)
(zip upload front end, pushed 2026-12-17),
[`accounts-filing-api`](https://github.com/companieshouse/accounts-filing-api),
[`account-validator-api`](https://github.com/companieshouse/account-validator-api)
(**"a backend service allowing users to test XBRL validation on their accounts"**,
MIT verified 1,072 B → 1,020 B / `fe2a9817987f`, pushed **2026-12-15**),
`company-accounts.api.ch.gov.uk` and `company-accounts-library`.
📌 **Star counts: 2, 0, 1, 4, 2. The UK registrar's production XBRL validator
has ONE star.** 🥇 **This is the clearest evidence on the plane that stars
measure readership, not importance — and that an open-source census weighted by
stars will systematically miss the state.**

🥇 **ESMA also owns an organisation and publishes code:**
[`esef_toolkit`](https://github.com/European-Securities-Markets-Authority/esef_toolkit)
(9 ★), licence read byte by byte at **13,827 B / `faa91abbc2c4` = EUPL-1.2**.
⚠️ **EUPL-1.2 is OSI-approved but RECIPROCAL.** For a Globant build-on
assessment this matters: **the EU supervisor's own tooling is NOT in the
MIT / Apache / BSD set.** Read it; do not vendor it into a closed deliverable
without advice.

**The European reading layer is real but small and recent:**
[`kanedata/ixbrl-parse`](https://github.com/kanedata/ixbrl-parse) (MIT, 72 ★),
[`pyesef`](https://github.com/ggravlingen/pyesef) (MIT, 13 ★),
[`lsalmela/xbrl-filings-api`](https://github.com/lsalmela/xbrl-filings-api)
(MIT, 4 ★ — a client for **`filings.xbrl.org`, the consultable service that makes
the EU corpus reachable at all**), and
[`pm-alexandre/eurofin`](https://github.com/pm-alexandre/eurofin) (MIT, 4 ★,
pushed **2026-12-17**, ESEF plus French INPI as library, CLI and MCP). The
capable generators are copyleft: `dgm9704/Xoxo` (LGPL-3.0, 31 ★) and
`cybermaggedon/ixbrl-reporter` (GPL-3.0, 36 ★).

**Opportunity, concretely.** (1) 🥇 **The UK stack is the only end-to-end,
permissive, production-operated filing intake in the world as measured by this
KB** — it is the reference architecture for any "we need a regulated submission
pipeline" engagement, in any jurisdiction, because somebody already solved it
in public under MIT. (2) **ESEF tooling is a genuine permissive gap**: the
reading side is four small MIT libraries and the writing side is GPL — an
Apache-2.0 ESEF generator would have no competitor. (3) **Budget the EU adapter
as a build**, not a dependency.

⚠️ **Sourcing.** The **EU AI Act high-risk timing dispute that this KB has
published as unresolved since pass 41 now has a reported resolution**: the
**Digital Omnibus on AI, reported as Regulation (EU) 2026/1744, defers Annex III
high-risk obligations to 2027-12-02** — the **later** of the two dates this KB
had in conflict. **Reported by White & Case; `eur-lex` is refused by this
environment's network policy for the 25th consecutive pass, so this is "as
reported", not confirmed.** GDPR and DORA apply regardless of AI Act
classification. EMEA adoption: Deloitte's 2025 EMEA Model Risk Management
Survey finds growing AI model use with the fastest growth among smaller firms
and persistent governance gaps; Celent/AWS report **67 % of banks planning
customer-facing generative AI services in 2026**. **Vendor and consultancy
sources — directional.**

#### Pass 43 (2026-12-19) — missed deadlines: the UK registrar open-sourced its ENTIRE penalty, appeals and extensions service, and it has seven stars

**Plane: the late-filing penalty, the extension, the cure.** Sealed envelope
`90d67f64ac90`. **EMEA holds 13 of the plane's 42 repositories and 8 of its
249 stars.**

🥇🥇🥇 **Companies House publishes the running machinery by which it levies,
collects, appeals and defers statutory late-filing penalties — 11 repositories,
every one MIT verified BY BYTES, 7 ★ in total.** The full component table is in
`verticals/solutions.md`; the four that matter most:

- 🥇 [`companieshouse/lfp-extensions-prototype`](https://github.com/companieshouse/lfp-extensions-prototype)
  — **1 ★, MIT via `LICENCE.txt` (1,105 → 1,020 B / `fe2a9817987f`).**
  **The only implementation in open source, anywhere, of the instrument that
  STOPS a statutory clock.**
- [`companieshouse/penalty-payment-api`](https://github.com/companieshouse/penalty-payment-api)
  — **1 ★, MIT, pushed 2026-12-17**, two days before this pass. A live national
  collection backend.
- [`companieshouse/lfp-appeals-api`](https://github.com/companieshouse/lfp-appeals-api)
  (1 ★, MIT) + [`lfp-appeals-frontend`](https://github.com/companieshouse/lfp-appeals-frontend)
  (1 ★, MIT via **`LICENCE`**) — the only open statutory **appeal** workflow.

**The comparison that makes this a regional finding and not a curiosity:** set
Companies House's 11 fully-published repositories and 7 ★ against **ANBIMA,
which publishes an HTML page of bank holidays and no API, and whose open tier is
14 repositories and 188 ★ — nine of them the same scraper in six languages.**
**The obligant that published the most got the smallest tier.** See
`intel/trends.md` §35 for `3043-R1` and the decision rule a studio should take
from it.

**Other verified EMEA rows:**

- [`julianlaycock/aifmd-toolkit`](https://github.com/julianlaycock/aifmd-toolkit)
  — **1 ★, Apache-2.0 (10,758 → 9,531 B / `23c5c3b17859`), 2026-03-12.** AIFMD II
  CLI: sanctions screening, LEI validation **and filing-deadline tracking**. One
  of only two class-D trackers on the plane with any licence.
- [`kro-ma/LegalStatuteOfLimitationsCalculator`](https://github.com/kro-ma/LegalStatuteOfLimitationsCalculator)
  — 0 ★, **MIT (1,069 → 1,020 B)**. German limitation periods.
- [`mehranmichail/hmrc-calculator`](https://github.com/mehranmichail/hmrc-calculator)
  — 0 ★, 🔴 **no licence file anywhere in the tree (enumerated).** A UK
  self-assessment late-filing penalty calculator; the £100 immediate penalty is
  its headline. **Unlicensed ⇒ not adoptable**, stated rather than assumed.

🔴 **No EU-level artefact for the penalty side of any EU filing regime.** ESMA,
the EBA and the national registrars publish taxonomies and filing rules (pass 42)
and **nothing about lateness.** Searched and not found.

**Adoption and regulation re-measured this pass (secondary; see `intel/trends.md` §38):**
**DORA has been fully effective since 17 January 2025** and obliged EU financial
entities to re-paper technology-provider contracts — a **live, dated,
enforceable** obligation, in contrast with the AI Act's moving target. The AI Act
high-risk deferral already recorded here as `3042-G2` (**Regulation (EU)
2026/1744**, the Digital Omnibus on AI, **2 December 2027** backstop)
**reproduces from a second independent source** and remains **reported, not
confirmed** — `eur-lex.europa.eu` returned `connect_rejected, HTTP 403` again,
**26th consecutive pass.** Supervision is fragmenting: the **CSSF** is
market-surveillance authority for AI in Luxembourg finance, the **EBA** has
positioned itself as coordinating authority across financial services, and the
European Parliament's **ECON committee has formally flagged overlap** between the
AI Act and existing financial regulation. **Celent (via AWS) reports 67 % of
banks planning customer-facing generative AI launches in 2026.**

**Opportunity, stated concretely.** EMEA is the one region where a studio can
**start from a regulator's own obligation lifecycle rather than invent one**: the
Companies House state machine — notice, payment, appeal, extension — is complete,
MIT, and specified by the body that enforces it. For a UK engagement it is
forkable. **Everywhere else in EMEA it is the reference specification**, and the
four prototype repositories are the cheapest available UX research on a journey
nobody enjoys. ⚠️ Honest constraint: the code is bound to GOV.UK Design System
patterns and Companies House internal services, so outside the UK **take the
state machine, not the repository.**


#### Pass 44 (2026-12-23) — the write path: PSD3/PSR was adopted eight days ago, the interface it specifies is a DASHBOARD, and the open tier for the current regime is one AGPL file shipped by three orgs

> Plane: **payment initiation**. Sealed envelope `bbaf5ac80a54`. ⚠️ **Legal
> statements secondary-grade**: `berlin-group.org`, `eur-lex.europa.eu` and
> `openbanking.org.uk` all returned `connect_rejected, HTTP 403`. **No primary
> text read.** Code facts first-hand.

**The regulatory position, and the dates CONFLICT — printed both ways rather
than reconciled.** Sources agree the trilogue is over and that **PSD3 and the
PSR have been formally adopted**, with only signature and Official Journal
publication outstanding. On the sequence they disagree:

| Reported step | Date | Source grade |
|---|---|---|
| Council final compromise texts published | **2026-04-23** | trade/legal commentary |
| Parliament ECON committee approval, early second reading | **2026-05-05** | trade/legal commentary |
| Parliament adoption at second reading | **2026-12-15** | two independent law-firm notes |
| 🔴 **Conflicting:** Council first-reading position adopted | **2026-10-29** | one tracker — **does not fit the April texts above** |

**Application**: a **21-month** clock from entry into force (20 days after OJ
publication) points to roughly **late 2028** assuming early-2027 publication.
⇒ **The EU has just finished legislating a write path that does not bind for
about two more years.**

🥇🥇🥇 **THE CONVERGENCE, AND IT IS THIS PASS'S SHARPEST CROSS-REGION FINDING.
Under the PSR, PISPs are reported to access accounts THROUGH A DASHBOARD rather
than through bilateral ASPSP connections. Independently, India's NPCI is
reported to be building a centralised API so that every UPI app can display a
user's entire list of active e-mandates in ONE UNIFIED DASHBOARD.** Two regions,
no shared instrument, no shared legal tradition — **Europe arriving by
regulation and India by scheme API — converge on the same object: a single
consent surface that the payer can see and revoke in one place.** Neither region
copied the other, and the same shape appears in neither the UK nor Brazil.
📌 **For a studio this is the reusable component of the decade on this plane**:
one consent-dashboard abstraction with a per-scheme adapter covers the EU's
future statutory requirement and India's live scheme requirement. The full
cross-region treatment is in the **Global / cross-region** section below.

**Capital and scope, as reported:** initial capital for payment initiation
remains **EUR 50,000**, unchanged from PSD2.

**The UK, measured separately because it is no longer the same regime.**
**Commercial VRP went live on 2026-06-02** — Wave 1 of the **UK Payments
Initiative (UKPI)**, an industry-owned company **incorporated December 2025** and
backed by **31 founding firms**. Wave 1 is deliberately narrow: energy, utilities
and telecoms, regulated financial services, e-money institutions, government and
registered charities. **Wave 2 — general e-commerce and subscriptions — has no
settled date**: one source says H2 2026, another says 2027. **Sweeping VRP** is
older and separate, available since 2022 under the CMA's open-banking remedies;
VRPs are reported at about **16 % of open banking payments**, overwhelmingly
sweeping rather than commercial. ⚠️ Reported; `openbanking.org.uk` refused.

🔴🔴 **AND HERE IS THE MEASUREMENT THAT MATTERS: the UK's commercial write path
went LIVE this year and its open tier is FOUR repositories with ZERO stars
between them.** `open banking uk payment initiation api` → `total_count: 4`:
`api-evangelist/open-banking-uk`, `api-evangelist/bud-co`,
`api-evangelist/yapily` — all three third-party **API profiles**, not clients —
and `Velocity-BPA/n8n-nodes-truelayer` (`NOASSERTION`). `variable recurring
payments` → `total_count: 9`, **0 of 8 heads on plane** (WooCommerce and CiviCRM
subscription plugins; the nearest,
`mattwire/uk.co.mjwconsult.variablerecurpayments`, is **archived since 2019**).

**The open tier for the CURRENT European regime, first-hand and read by bytes.**

| Repo | ★ | Licence (BY BYTES) | `ARCH?` | Branch | Class |
|---|---|---|---|---|---|
| `adorsys/xs2a` | **154** | 🔴 **AGPL-3.0**, 34,523 → cut **33,449 / `beb168f408de`** | F | **`support-22.x`** | B/C |
| `adorsys/XS2A-Sandbox` | 81 | 🔴 **AGPL-3.0**, byte-identical | F | **`support-14.x`** | E |
| `openbankingproject-ch/obp-apis` | 31 | ⚠️ **CC-BY-4.0** badge; 17,068 B read, **matches no software grant phrase** | F | `master` | A |
| `petafuel/styx` | 22 | ⚠️ **Apache-2.0 with the APPENDIX ABSENT**, 10,763 → 9,525 / `e95aadc7eaa9` | F | `main` | C |
| `TBCBank/TBC.OpenBanking.Jws` | 16 | ⚠️ **MIT, NON-CANONICAL** — 1,124 → **1,063 / `d81be8908a89`** | F | `master` | A/C |
| `bankproxy/bankproxy` | 10 | 🔴 **AGPL-3.0**, byte-identical to `xs2a` | F | `main` | C |
| `diegojfer/js-nextgen-psd2` | 8 | **MIT** → cut **1,020 / `fe2a9817987f`** ✓ | F | `master` | C |
| `OpenBankingToolkit/openbanking-aspsp` | 8 | **Apache-2.0** canonical, 11,357 → 10,056 | F | `master` | **B** |
| `tuatarapl/polish-api-aspsp-mock` | 2 | **MIT** at `LICENSE.md` → cut **1,020** ✓ | F | **`develop`** | E |

🔴 **245 ★ of AGPL-3.0 against 62 ★ of permissive, and the three AGPL bodies are
BYTE-IDENTICAL.** Three unrelated organisations shipping one 34,523-byte file.
⇒ **There is no permissive reference implementation of European payment
initiation**, and a payment initiation service is network-served by definition —
**the exact deployment shape the AGPL's network clause exists for.**
📌 **Second independent reproduction of pass 39's law** (T-REX GPL-3.0 /
CMTAT MPL-2.0): *the reference implementation of a regulated European instrument
is copyleft while its periphery is permissive.* **Two planes, two instruments,
same shape.**

**Adoption, as reported.** AWS/Celent: **67 % of EMEA banks** planning
customer-facing generative AI services in 2026. Cambridge CCAF across 628
institutions and 151 jurisdictions: industry ahead of regulators, fintechs ahead
of incumbents **47 % to 30 %** on advanced adoption. **Data privacy is the top
perceived AI risk at 73 %** across all stakeholder groups. The **Digital Omnibus,
Regulation (EU) 2026/1744**, postpones Annex III high-risk obligations to
**2027-12-02** (`3042-G2` — **reported, not confirmed**, now in its third pass).
**Deregulation is expected to gain momentum in 2026** (Baker McKenzie).

**Commercial reading for an EMEA engagement.** The interface is specified and the
liability split is being legislated, so the sellable work is **conformance and
migration**: build against the current XS2A surface while designing for the PSR
dashboard, and **do it on `styx` + `openbanking-aspsp` (30 ★ permissive) rather
than on `xs2a` + `XS2A-Sandbox` (235 ★ AGPL)** unless the client accepts source
disclosure over a network service. **That sentence is the whole licence advisory
and it should be said before the architecture is drawn.**

#### Pass 45 (2026-12-23) — revocation: the region that wrote the right and then declined to say how to CANCEL anything

**The instrument.** PSD2 art. 64 is the oldest revocation right measured on this
plane: the payer **may withdraw consent at any time, but only up to the point at
which the payment becomes irrevocable**, and — the clause that matters —
**withdrawal of consent for a SERIES of payments renders every subsequent payment
in that series unauthorised.** The right is therefore anchored to a *payment-level
event*, not to a date and not to a schedule.

🔴 **And the regulator has said, in terms, that the mechanics do not exist.** EBA
Q&A **2024_7017** records that **PSD2 and the RTS contain no explicit requirement
on cancelling future-dated payments**; the Commission's Q&A answers the question
by pointing back at the art. 64 revocation right, exercisable either through a
payment initiation provider or directly with the bank. ⇒ **The EU has a right to
revoke and no specified way to cancel.** That is not a gap in this KB — it is a
gap the supervisor published.

**Pending.** PSD3 and the PSR were **provisionally agreed 2025-11-27**; the PSR
takes over the conduct rules and the rights and obligations of the parties. The
consent-withdrawal wording appears in a **Council working document (WK-8383-2025)
which is a draft** and does not settle the standing-order position. 🔴 **Do not
publish a PSD3 revocation rule**: the final consolidated text was not read this
pass (see `3035-G2`, structural).

🥇 **The UK, by contrast, is the only jurisdiction on earth that specifies the
SCREEN.** The Open Banking Customer Experience Guidelines (AIS consent dashboard,
v4.0 draft1, dated **2026-03-18**) require an AISP to give the user a dashboard
to **view and revoke** ongoing consents, with a *manage* control that revokes
(disconnects) or reconfirms; ASPSPs owe a parallel **access dashboard**; and CBPIIs
owe one for confirmation-of-funds consents. **VRP consents are in scope.**

**Supply.** `OpenBankProject/OBP-Hola` (**AGPL-3.0**, 34,523 B, 13 ★) and
`lobbenedesign/psd3-open-banking-gw` (**MIT**, 1,065 B, 1 ★ — the only repository
in the world that names PSD3 and implements a consent lifecycle).
`VerenigingCampusKabel/python-sepa` (**MIT**, 23 ★) handles the SEPA Direct Debit
mandate as a file. 🔴 **The only repository named for VRP is
`mattwire/uk.co.mjwconsult.variablerecurpayments` — a CiviCRM extension, 0 ★,
`NOASSERTION`, ARCHIVED.** The UK wrote the most detailed revocation UX on earth
and its open tier is a dead plugin.

**Opportunity.** The CEG is a *specification of a screen* — the rarest thing in
regulation and the easiest thing to sell. Build the dashboard once against the
CEG, keep it Apache-2.0, and it resells into every AISP, ASPSP and CBPII in the UK
with the acceptance criteria already written by the regulator.

#### Pass 46 (2026-12-24) — delegation: the region whose answer is "whoever had control", which is the same anchor `legal` found in the AI Act

**Regulatory posture on this plane: the most instruments of any region, and not
one of them names an AI agent.**

- **PSD3 / PSR were not designed for agents.** Multiple law firms converge:
  the framework **still assumes a human initiated the purchase**, and neither
  instrument explicitly addresses agentic payments. **Ashurst** frames the central
  question as **who is liable for unauthorised transactions initiated by an AI
  agent**, and answers that it is *"likely to need contractual resolution"*.
  🔑 **That is the same answer North America already implemented — by contract —
  which makes EMEA's open question NA's settled practice.**
- 🥇🥇 **Payments Europe's position: liability should rest with the institution or
  individual exercising CONTROL over the relevant function or decision.**
  🔑 **This is the same anchor `legal` pass 49 measured in the AI Act — art. 26(6)
  binds the deployer to keep logs *"insofar as the logs are under their control"*.
  Two different legal planes, two different instruments, one shared test: CONTROL,
  not role.** ⇒ **Cross-industry convergence, and it is actionable: the deliverable
  is an artefact that records who held control at the instant of the act.**
- ⚠️ **The EU Product Liability Directive treats AI software as a product**, with
  **implementation due by December 2026 — this month.** This is the closest thing
  to an in-force liability instrument reaching agents anywhere in the world.
  🔵 **It is not payment-specific and does not allocate between payer, PSP and
  agent operator**, so it does not refute `46-P5`; but it is the single most
  consequential near-term date on this plane and **this KB had not recorded it.**
  **Primary text not read (host blocked) — logged as `3046-G3`.**
- **PSD3/PSR status is genuinely unclear across sources.** One reports final
  compromise texts April 2026 and ECON approval May 2026; this KB recorded
  Parliament second reading **2026-12-15** and binding ~late 2028
  (`intel/trends.md` §40). **Not resolved this pass; `3046-G4`.**
- **Adoption is early.** Payments Europe describes European agentic solutions as
  at an early stage. ⚠️ One outlet claims **live agentic rails across 30+
  European banks** and a July 2026 ING/Worldline/Visa agentic payment in Germany;
  **single less-authoritative source, treated as unverified (`3046-G5`).**

🔵 **EMEA is the only region with an open artefact placed in it on this plane:**
`zalando-incubator/agentic-identity-broker` (85 ★, **MIT 1,067 B `3baf0ed60987`**,
canonical) — OAuth2 delegation and consent management, from a German retailer's
incubator, and `kleros/kleros-v2` (83 ★, **MIT 1,063 B `5a6e80b540a1`**), a
deployed arbitration system. ⇒ **The region that asks "who had control?" has the
only identity-broker in the census — the exact component that could answer it.**

#### Pass 47 (2026-12-24) — the PLD took effect, software is a product, and most of the Union missed the deadline

**Directive (EU) 2024/2853 applies from 9 December 2026 — fifteen days ago.**
Software, including standalone AI systems and modules, is a **product** for
strict liability. Carried in as `3046-G3`, this KB's highest-value open gap.

**The two articles that matter operationally** (and see `intel/trends.md` 55–56):

- **Art. 9(1)** — the defendant must disclose **"relevant evidence that is at the
  defendant's disposal"**, limited by necessity and proportionality (9(3)–(4)) and
  by trade-secret protection (9(5)).
- **Art. 10(2)(a)** — **defectiveness is presumed on failure to disclose.**
  Art. 10(4) adds a presumption where the claimant faces *"excessive difficulties,
  in particular due to technical or scientific complexity"* — **written for opaque
  models.** All presumptions rebuttable (10(5)).
- **Recital 42** — evidence includes documents the defendant must **create *ex
  novo*** by compiling or classifying material already at its disposal.

🥇🥇 **The finding that changes a compliance programme: the AI Act and the PLD
condition the same duty on possession in nearly the same words, and the
consequences are OPPOSITE.** Under the AI Act, not holding a log means the duty
does not reach it (a penalty at most). Under the PLD, not holding it means
**defectiveness is presumed and the claim is lost.** A retention policy tuned to
the AI Act is a liability under the PLD. Full table in trend 56 and Pattern 177.

**Transposition — incomplete, and no authoritative count exists.**

| State | Status |
|---|---|
| **Germany** | new Product Liability Act **in force 9 December 2026** |
| **Sweden** | Riksdag adopted 25 November 2026 |
| **Hungary** | adopted 16 December 2025 (first) |
| **Croatia** | adopted 7 July 2026 |
| **Lithuania** | completed |
| **Greece, Luxembourg, Portugal, Romania, Malta, Spain** | **no meaningful public step** |
| **Bulgaria** | likely missed |

🔴 **No Commission infringement proceedings were located**, and **no source gives
a count of the 27.** This KB's sealed prediction (`≤ 13 transposed`) therefore
scored **VOID, not a win** — `3047-G1`.

- **UK (non-EU EMEA):** the Law Commission is **reviewing** Part 1 of the
  Consumer Protection Act 1987. English law has **not** generally treated
  standalone software as a product. ⇒ **A UK engagement does not inherit the PLD**,
  and the divergence is now a live commercial fact.

**Opportunity — EMEA.** Divergence is the product. Commentary already reports
**meaningful national differences in defences, evidentiary presumptions,
disclosure and damages**, and a third of states have no law yet. A bank selling
one model into several member states faces **several disclosure regimes over one
artefact**. Sell the register (Pattern 175) with a per-jurisdiction overlay, and
sell the Pattern 177 briefing to anyone who believes AI Act compliance covers
this.

#### Pass 48 (2026-12-24) — the carve-out measured: the region's AI-log duty is not six months, it is five years, and the instrument was removed from the text

**This is the plane of pass 48, and it resolves a `legal` pass-50 nomination.**

AI Act art. 19(1) sets **at least six months** for a high-risk system's
automatic logs. **Art. 19(2), and art. 26(6) ¶2 for deployers, take financial
institutions out of that regime** and remit them to Union financial services
law — the logs are kept **"as part of the documentation kept under"** that law.

| | AI Act art. 19(1) | What art. 19(2) remits a financial institution to |
|---|---|---|
| Instrument named | Reg. (EU) 2024/1689 | 🔴 **none — "Union financial services law", generically** |
| Period | **≥ 6 months** | **5 years**, extensible to **7** on a competent authority's request (ESMA, on MiFID II art. 16(7) / DR (EU) 2017/565) |
| Ceiling | none | **7 years, hard** — ESMA states no request may extend beyond it |
| Object | "logs" | **"documentation"** — a different artefact, with different access rules |

⇒ **Roughly a tenfold increase, achieved by an article that reads like an
exemption.** For an EMEA banking client, **"we are compliant with the AI Act" is
false in the direction that costs money.**

🔑 **The instrument was named in the draft and deleted from the final text.** An
ECB opinion on an earlier draft of art. 19(2) refers to **credit institutions
regulated by Directive 2013/36/EU**. The reference to a specific directive did
not survive negotiation. **The duty was made portable on purpose**, and the
consequence is that no two institution types resolve it to the same clock.

🔑 **Sectoral split inside the region:** art. 19(2) and art. 26(6) ¶2 reach
*financial entities only*. An EMEA client that is **not** a regulated financial
institution keeps the six-month rule. **The same AI system, deployed either side
of that line, has two different retention obligations** — and the line is the
licence, not the technology.

**The commercial clock moved, and the compliance clock did not.** The **Digital
Omnibus on AI, adopted as Regulation (EU) 2026/1744**, postpones application of
the core high-risk requirements for **Annex III** systems to **2 December
2027** — and secondary trackers now list art. 19 itself as applying from that
date. 🔑 **This closes `legal` pass 50's carry-in `2050-G1`**, which asked
whether the "AI Omnibus" deferral would be consummated: **it was, and it is a
numbered regulation.** The conditional qualifier *"to the extent such logs are
under their control"* is in the articles and **did not move.**

**DORA is the one instrument on this plane with real machinery**, because it is a
*filing*: the Register of Information is submitted in **xBRL-CSV** against the
**EBA taxonomy** (architecture v2.0 package, updated 21 March 2025). The AFM
requires xBRL-CSV from 2026 and warns that **not all XBRL converters are
suitable**; DNB states the taxonomy and template for **March 2026** reporting
are unchanged from the prior year. An **EBA Q&A (2025_7362)** records an
unresolved mismatch between the DORA 4.0 taxonomy validation rules and the ITS
on the Register of Information.

| EMEA instrument | Open tier | Head |
|---|---|---|
| **DORA** | `dora compliance` → **410 repos** | `intuitem/ciso-assistant-community`, 4,817 ★ — 🔴 **open-core: the `enterprise/` tree is proprietary** |
| **DORA RoI** | `dora register of information` → 35 | a **1 ★ spreadsheet**, Unlicense |
| **MiFID II** | `mifid` → 153; **`mifid record keeping` → 0** | `bwbadger/mifid2-rts`, BSD-3, 18 ★, 🔴 **last pushed 2018-06-17** |
| **CRD** | unsearchable — `crd` → 10,382, all Kubernetes | — |

**Adoption:** Deloitte's EMEA model-risk survey finds a growing share of banks
and insurers using AI models, fastest among **smaller institutions**, with fraud
detection and customer experience the leading use cases and **governance gaps
persisting**. Celent (via AWS) reports **67 % of banks planning customer-facing
generative AI in 2026**. **Data privacy is the top perceived risk, 73 %** across
all stakeholder groups.

🔑 **The engagement:** the deadline moved to December 2027, the retention clock
is five to seven years, and **the only permissive, on-plane open artefact in the
region has not been touched since 2018.** That gap is the work.


### APAC

**Regulatory posture: the most advanced on agentic specifically.**

- **Singapore / MAS issued Guidelines on AI Risk Management on 7 October 2026**,
  setting supervisory expectations and letting firms tailor by risk profile.
  Deputy MD Ho Hern Shin framed it as giving institutions clearer room to
  innovate while protecting customer trust and system resilience.
- **MAS published SAFR in July 2026** — a white paper on safeguards for *agentic*
  finance, with the industry. **Singapore is the first jurisdiction with a
  published AI-agent framework for finance.**
- MAS is still consulting on AI risk guidelines covering **third-party AI
  providers**, with a response possible in late 2026, and an operational
  resilience consultation expected in 2026.
- **India:** principles-based and non-statutory. Regulators signal explainability
  and human-oversight expectations without sector-specific rules. On agentic
  payments, **NPCI said it is still examining a framework for AI agents** while
  Singapore has published one. MAS declined to say whether agent authorisation
  has been discussed with the RBI or NPCI given the UPI–PayNow linkage.
- APAC banking is described as the region's most advanced AI adopter.

- **Added 2026-11-21:** the MAS Guidelines of 7 October 2026 **cover
  traditional ML, generative AI and autonomous agents together**, apply to all
  financial institutions proportionately, and run an **implementation timeline
  to 7 October 2027**. Firms remain **accountable for third-party AI** and are
  expected to consider restricting, suspending or replacing a service whose
  risks cannot be brought within acceptable limits — which makes model-provider
  substitutability an architectural requirement, not a procurement preference.
  MAS also published an **AI Risk Management Toolkit (March 2026)** and has
  stood up a **Future of Finance Institute** starting with AI in finance.
- **They are guidelines, not a statute.** Singapore has no AI statute; this
  instrument is supervisory expectation. That is still the strictest agentic
  regime published anywhere, and it binds in practice through supervision.
- **Unverified claim, recorded so it is not repeated as fact:** one trade source
  describes a *binding* "Supervisory Notice on the Governance of Autonomous AI
  Agents" issued August 2026 with a December 2026 compliance deadline. **No
  other source mentions it and it conflicts with the October Guidelines and
  their 2027 timeline.** Do not cite it to a client without checking MAS's own
  media releases.
- **Beyond Singapore:** MAS, the **HKMA** and **APRA** moved from
  principles-based guidance to supervisory-ready expectations between March and
  July 2026. A January 2026 assessment that Australia, Singapore, New Zealand
  and Malaysia had no agentic-specific rules is now **out of date** for
  Singapore.
- **APAC-authored open source exists and this KB now carries it:**
  `fzn0x/idx` (MIT, 234 stars, Indonesian IDX/IHSG market analysis) and
  `kingdee/lingee-bench` (Apache-2.0, 190 stars, enterprise benchmark for
  whether agents deliver business value). Both in `agents/top.md` and
  `repos/foundations.md`.

#### Japan and India — added 2026-11-22

Both were effectively absent from this file, which had APAC meaning Singapore
plus a sentence each on Hong Kong and Australia.

**Japan — FSA, technology-neutral and therefore easy to under-rate.** The
FSA's **AI Discussion Paper v1.1 is dated 3 March 2026**. Japan has
deliberately **not** written finance-specific generative-AI rules; it applies
existing conduct and risk rules in a technology-neutral way. The two positions
that bind in practice:

- **AI-driven advice does not reduce the firm's suitability obligation or its
  duty to explain.** A robo-adviser or an agent is the firm acting, not a
  third party the firm can point at.
- Law-firm reviews read **agentic AI as the next real test** of that integrated
  model, with customer-facing generative and agentic systems in 2026–2027 as
  the proving ground. One secondary source reports the FSA also expecting
  **explainability for AI-driven credit scoring**; it rests on a single
  unconfirmed source and is recorded as unverified.

The commercial point: in Japan there is no AI compliance deadline to sell
against, so the sale is the **evidence** that an existing duty is still being
met once an agent is in the loop — suitability files, explanation records, and
the trail showing which agent action produced which customer outcome.

**India — RBI, framework published, agents still open.** The RBI's **FREE-AI
(Framework for Responsible and Ethical Enablement of Artificial Intelligence)
committee report was finalised in August 2025** and is the reference document
for supervised entities. Alongside it sit long-standing **payment-data
localisation** expectations, which constrain where an agent stack may run far
more concretely than any AI principle does. One report that the RBI plans to
make **AI-based bank-account verification mandatory** across banks could not be
confirmed and is recorded as unverified.

This sharpens rather than replaces the finding this file already carried:
**NPCI is still examining a framework for AI agents** while Singapore has
published one. So India has an AI framework (FREE-AI) and no *agent* framework,
and the UPI–PayNow linkage means somebody has to reconcile that with MAS's
published position.

**Wider APAC, for completeness:** HKMA's generative-AI principles (2024) and
sandbox, ASIC Report 798 (October 2024), and MAS's FEAT principles and Veritas
toolkit remain the other named instruments. Reports that regulators are
collecting industry input on extending supervision to **multi-agent systems**
are secondary and unconfirmed.

**Opportunity:** Singapore is the reference implementation. Build an
SAFR-aligned agentic control layer once in Singapore and it becomes the template
to carry into jurisdictions still drafting — India above all, where the
UPI–PayNow linkage makes agent authorisation an open question somebody will have
to answer. The third-party accountability clause is the concrete sale: an
institution that cannot swap its model provider under supervisory pressure is
non-compliant by design, and provider-abstraction work is unglamorous, scoped
and fundable.

#### Pass 4 (2026-11-22) — new binding dates, and a measured tooling gap

**Three regulatory movements not previously in this KB:**

| Jurisdiction | Measure | Status |
|---|---|---|
| Singapore (MAS) | **AI-assisted red teaming** required of key institutions on critical internet-facing systems | **From 1 July 2026** |
| South Korea | Basic Act on AI Development and Trust — the region's first comprehensive **binding** AI statute | Introduced January 2026 |
| Australia (APRA) | Boards and senior management told to strengthen oversight of AI risk, across banks, insurers and superannuation trustees | Supervisory expectation |

MAS red teaming is the actionable one: it names a **practice** rather than a
principle, it is dated and already in force, and it creates a repeatable,
scopeable engagement — adversarial testing of AI systems — rather than a
documentation exercise. It also sits alongside the MAS Guidelines of 7 October
2026 (implementation to 7 October 2027) already recorded here.

**Japan's ISO 20022 position is specific and worth knowing:** Japan held to its
original **November 2025** timeline for cross-border payments rather than
following the deferrals, the **cross-border Zengin format is being retired**,
and banks are steering corporate clients to XML. The displaced work lands in
**treasury and ERP systems** — which is an integration engagement, and one with
a defined trigger.

**Measured tooling gap, stated rather than left silent.** On the payments
message plane, APAC is the thinnest of the four regions:

| Query | total_count | Best result |
|---|---|---|
| `UPI NPCI settlement` | 6 | all 0–1 stars |
| `zengin format` | 12 | mostly unrelated (a game engine named ZenGin dominates the term) |

The single APAC-anchored asset found on this plane is
`adithyaathreya2264/payment-reconciliation-agent` (Apache-2.0, 7 stars,
UPI/NEFT/PG settlement reconciliation). **This is an informed gap, not an
unsearched one**: India and Japan run enormous domestic rails with essentially
no permissive open tooling against them, in contrast to Brazil's CNAB ecosystem
(629 stars, 434 forks) and EMEA's SEPA formats. For an APAC engagement, assume
format tooling is **build, not adopt** — and note that the `zengin` term is a
textbook case of the P31 trap, where a sector term collides with a far larger
unrelated namespace.

**Adoption:** APAC is uneven, with China and Singapore leading; FNZ/ThoughtLab
rank Asia Pacific the most mature region for AI in **wealth and asset
management** (500 firms, 155 in APAC). Deloitte projects up to US$4.8 trillion
of economic value added by the region's financial services industry by 2035
(vendor projection, long horizon — treat as directional).


#### Pass 5 (2026-11-22) — one country's filings are tooled, the rest are not

**Measured this pass.** APAC's statutory-filing tooling is Japan and nothing
else:

| Target | Result |
|---|---|
| Japan EDINET | `matthelmer/edinet-tools` (MIT, 59★, 42 document types as typed Python objects) and `ajtgjmdjp/edinet-mcp` (Apache-2.0, 20★, **parser plus MCP server**) |
| India account aggregator | 9 results, best usable is a 1-star MIT personal project; `Codexxa-Business-Solution/account-aggregator-sdk` has **no licence file** |
| India UPI libraries | 5 results, nothing above 0 stars |
| China, Australia, Korea filing formats | no permissive library surfaced |

`ajtgjmdjp/edinet-mcp` is the most interesting single asset in the region: a
**regulator's full disclosure corpus already exposed through MCP**, under
Apache-2.0. For a Japanese engagement that is a working agent data source on
day one, not a build.

India is the notable negative given the size of the market and the maturity of
the rails. The Account Aggregator framework is live and consent-based, and
there is **no permissive open-source SDK with traction against it** — the same
read-is-solved-initiation-is-not asymmetry this KB measured for SEPA and Pix,
one layer earlier. Recorded as an informed gap, searched, not inferred.

**Adoption, all secondary.** The FNZ / ThoughtLab study of 500 investment firms
(155 in APAC) ranks the region **most mature globally for AI in wealth and
asset management**, with generative-AI use among regional leaders projected to
go from 43% to 75% over three years. Money20/20 Asia reports **61.2% of
regional organisations have already adopted AI or ML**. Against that,
ComplyAdvantage's 2026 survey finds only about half of APAC firms have a fully
established AI assurance programme versus 59% globally, and Sumsub with the
Singapore FinTech Association report a widening gap between reliance on AI and
the ability to evidence what it does.

**That gap is the engagement.** The region leads on adoption and trails on
assurance, which is the exact inverse of EMEA's regulatory-pressure-first
posture, and it means an APAC pitch leads with **evidence and auditability**
rather than capability.

**Regulatory, reconciled against what this file already holds.** Korea's
general binding AI statute from January 2026 remains the region's only one.
APRA has pressed boards on AI risk oversight. The MAS Guidelines of
2026-10-07 with implementation to 2027-10-07 stand as recorded. One new item
from a Deloitte SEA regulatory round-up: **MAS requiring key financial
institutions to run AI-assisted red teaming on critical internet-facing
systems from 2026-07-01** — secondary source, consistent with the MAS
direction already recorded, **but not confirmed against a MAS primary
document; verify before citing.** The unverified "binding MAS Supervisory
Notice on Governance of Autonomous AI Agents, August 2026" recorded in a
previous pass remains uncorroborated and still must not be cited.


#### Pass 6 (2026-11-25) — two binding statutes in force, and the claim this KB must stop repeating

**Binding AI statutes now in force in the region.**

| Jurisdiction | Instrument | Effective | Shape |
|---|---|---|---|
| South Korea | AI Basic / Framework Act | **Jan 2026** | Described as the region's first comprehensive binding AI statute: risk-based, AI impact assessments, labelling for high-impact systems |
| Vietnam | Law 134/2025/QH15 | **2026-03-01** | Comprehensive risk-based framework for AI development, deployment and governance — **new to this KB this pass** |

Korea corroborates the legal KB's independently recorded 2026-01-22 date for
the Korean AI Framework Act. Vietnam is new here and matters for the obvious
reason: it is a delivery geography, and a comprehensive risk-based AI statute
has been in force there for most of 2026 without appearing in this KB.

**Singapore — the verified artefact, and the unverified one this KB must stop
carrying forward.** MAS has been **consulting on AI Risk Management
Guidelines** covering governance, explainability, lifecycle controls and
oversight of **third-party AI providers**, with a response to consultation
feedback possibly due late 2026. That is the real, citable artefact.

Pass 5 recorded a supposed **"MAS Supervisory Notice on Governance of
Autonomous AI Agents" (Aug 2026)** as uncorroborated, and pass 6 searched for
it again and **still found no primary source**. Two passes, no corroboration.
**It should now be treated as not existing** and removed from any client
material. The MAS consultation above is the thing to cite instead. Pass 5 also
flagged, unverified, a MAS requirement for AI-assisted red teaming of
internet-facing critical systems from 2026-07-01 — **also still
uncorroborated** against a primary MAS document.

Recording this explicitly is the point. An uncited claim that survives three
passes stops looking like a flag and starts looking like a fact.

**Hong Kong is the region's concentration point.** More than **500 AI-focused
organisations** and a **HK$3bn government subsidy** for AI computing capacity.
HKMA issued high-level generative-AI principles in 2024 and runs a generative-AI
sandbox; the SFC has issued circulars on AI use in licensed activities,
**including investment management**. For a capital-markets AI engagement, HK is
the APAC jurisdiction where the supervisor has actually written about AI in the
regulated activity itself rather than about AI in general.

**Japan** — the FSA is pursuing responsible AI adoption alongside tighter
oversight of crypto-assets and stablecoins and reinforced AML. Pass 5's EDINET
finding stands as the region's strongest technical asset and the pass-6 law now
explains *why* it exists: **EDINET publishes the corpus it collects**, so a
reader ecosystem formed (`matthelmer/edinet-tools`, `ajtgjmdjp/edinet-mcp`).
MiFIR and EMIR publish nothing and have nothing.

**Australia, New Zealand, Malaysia** — sectoral approach: mandatory guardrails
embedded in existing legal structures rather than standalone AI statutes.
Across **Australia, Singapore, New Zealand and Malaysia, supervisors have not
issued agentic-specific rules for financial institutions.** An agentic
deployment in those four is governed by existing outsourcing, operational-risk
and model-governance obligations — which is a *different* engagement from a
Korea or Vietnam one, and the difference should be priced.

**China** — a "strategic control" model distinct from the risk-based approach
elsewhere. Secondary analysis suggests the divergence is pushing multinationals
to reconsider **where their AI operations are located**. For a global delivery
partner that is a structural fact about engagement design, not a compliance
footnote: the data-residency and model-hosting decision may be driven by this
divergence rather than by technical preference.

**Adoption** — one forecast expects roughly **75% of APAC financial
institutions to adopt or plan to adopt generative AI between 2026 and 2028**.
Pass 5's measured picture — APAC the most mature region for AI in wealth and
asset management while roughly half of institutions lack a fully established AI
assurance programme — remains the sharper framing, and this pass adds nothing
that contradicts it.

**Capital markets** — the derivative-reporting rewrites across ASIC, MAS and
HKMA are one-way submissions to trade repositories, so the pass-6 law predicts
no permissive tooling, and none was found. Same engagement shape as EMEA:
reconcile either side of the repository.
#### Pass 7 (2026-11-25) — the region with the binding statute, and the survey that excluded insurers

**The regulatory spread is the widest of any region, and it is now measurable
in kind, not just in degree:**

| Jurisdiction | Instrument | Binding? | Date |
|---|---|---|---|
| **South Korea** | Basic Act on the Development of AI and the Establishment of a Trust Base | **Yes — the region's first comprehensive binding AI statute** | **In force January 2026** |
| **Singapore** | MAS AI Risk Management Guidelines — governance, explainability, third-party AI provider oversight | Not yet | **Consultation**; response possibly late 2026 |
| **Singapore** | Model AI Governance Framework for **Agentic AI**, introduced at Davos | Voluntary | 2026 |
| **China** | Mandatory pre-market registration for generative AI | **Yes** | In force |
| **India** | IRDAI **AI working group** convened | No — principles-based, non-statutory | June 2026 |
| **Japan** | FSA / national AI guidelines | Soft law. **Sources conflict:** voluntary aligned standards from **April 2026 (FY2026)**, phased mandatory reporting **from 2027** (one source) vs. continued soft-law approach (another) | **Unresolved — verify with the FSA** |

**Singapore is voluntary and Korea is binding and China is mandatory
registration, in the same region, in the same year.** A pan-APAC insurance AI
programme cannot be written once; what can be written once is the evidence
layer underneath it. This is the same conclusion pass 5 reached for APAC
banking by a different route, and it now holds for insurance.

**The adoption number, and a gap inside it that is the real finding.** A
**Bank of Japan survey of 153 financial institutions** (100% response rate)
found roughly **50% already using generative AI** — and, per the commentary,
**did not include a single insurer**. Separately, **Capgemini** (344
executives, 18 markets) reports **only ~10% of P&C insurers have successfully
scaled AI**.

> **Read those two together: the region's most rigorous financial-sector AI
> survey excluded insurers entirely, and the one insurance-specific number says
> roughly nine in ten have not scaled.** APAC insurance is not an
> under-adopting market — it is an **under-measured** one. For an engagement
> that is an argument for starting with a baseline and an inventory, because
> the client has no benchmark to be judged against and whoever builds the first
> defensible one sets it. Same logic this KB applied to NA banks writing the
> control framework first.

**Where APAC insurance AI is actually in production**, per secondary
commentary: customer service, **claims summarisation for a human adjuster**,
and agency/distribution enablement. One commentary states the AI renaissance in
APAC insurance "isn't happening in underwriting." Every production use keeps a
human as decision-maker.

**APAC-placed assets, verified:**

| Asset | Repo | Licence (read) | Stars | Note |
|---|---|---|---|---|
| labor-law-mcp | https://github.com/kentaroajisaka/labor-law-mcp | **MIT** (20 L, 1,071 B) | 67 | MCP server over **Japanese labour and social-insurance law**. The best-starred region-placed insurance-adjacent asset found, and the same shape pass 6 named: the statutory corpus arrives wrapped in MCP, so for a Japanese engagement that source is **configuration, not construction** |
| ClaimsProcessingAssistant-MCP | https://github.com/chbhargavareddy/ClaimsProcessingAssistant-MCP | **MIT** (20 L, 1,071 B) | 5 | Claims processing over MCP. Prototype seed |

**Informed gap, APAC:** no permissive **takaful / Islamic insurance** library
exists (355 results, best relevant 4 stars) despite Malaysia, Indonesia and the
Gulf being the natural markets. Read it the way this KB read SPED and CFDI: a
**monopoly-jurisdiction format** with a single addressable developer
population, where commercial vendors already hold the ground. **Integrate above
the incumbent; do not build the library.**

#### Pass 8 (2026-11-25) — the first APAC plane in this KB that is uniformly permissive, and the authorities with no client at all

**The statistical plane is MIT across the region, and that is new.** Every
previous APAC measurement in this file has been a story of a mature market with
a thin or awkwardly licensed open-source layer — pass 5 found India's Account
Aggregator framework live with no permissive SDK above 1★, and pass 5's EDINET
work was the exception that proved the rule. The statistical layer is the first
APAC plane here where **every asset measured is permissive**:

| Authority | Repo | Licence (verified) | ★ | Push |
|---|---|---|---|---|
| ABS (Australia), R | https://github.com/MattCowgill/readabs | **MIT** (via `DESCRIPTION`) | 114 | 2026-05-15 |
| ABS (Australia), Python | https://github.com/bpalmer4/readabs | MIT (20 lines) | 9 | 2026-11-24 |
| e-Stat (Japan), R | https://github.com/UchidaMizuki/jpstat | **MIT** (via `DESCRIPTION`) | 15 | 2026-07-21 |
| e-Stat (Japan), R | https://github.com/yutannihilation/estatapi | **MIT** (via `DESCRIPTION`) | 23 | **2020-04-12** — dormant |

**All three R packages were reported `NOASSERTION` by GitHub** and resolve to
MIT only in `DESCRIPTION`. Had this pass trusted the badge, the region's one
uniformly permissive plane would have been filed as "licence unclear" — which
is the expensive direction of that error, because it suppresses a usable asset
rather than flagging an unusable one.

**Why the region was invisible, and it is the sharpest vocabulary collision
this KB has measured.** Querying `abs` returns `abseil-cpp` (18,212★) and
`abstreet`; the Australian Bureau of Statistics does not appear. The same holds
for `imf` (returns `MeanFlow`, `ImFileDialog`, and Netflix `photon` — the
**Interoperable Master Format**) and `istat` (returns a Ruby gem for **mac CPU
stats**, 2,456★). The fix that worked was censusing the **format** (`sdmx`) and
the **package name** (`readabs`, `jpstat`, `estatapi`), never the institution's
initials.

**The informed gap, and it is the whole region's central banks.** No permissive
MCP server or SDMX client surfaced for the **Bank of Japan**, the **Reserve
Bank of India**, the **Monetary Authority of Singapore**, the **People's Bank
of China**, the **Reserve Bank of Australia** or the **Bank of Korea**.
Searched via `sdmx`, `mcp sdmx`, `mcp fred`, `estatapi`, `jpstat` and
`readabs`. The two Japanese and two Australian assets above are **statistical
office** clients, not central-bank clients. Stated explicitly so the silence is
not read as coverage: **APAC has national statistics well covered and its
monetary authorities not covered at all.**

For an engagement that needs APAC central-bank series today, the realistic
routes are the IMF and OECD servers (`cyanheads/imf-mcp-server`,
`cyanheads/oecd-mcp-server`, both Apache-2.0) which carry APAC aggregates, or
the BIS statistics via `bis-med-it/pysdmx` — i.e. **reach the region's data
through the international institutions rather than the national ones.** That is
a different integration shape and it should be priced as such.

**Regulation — one item moves from "unverified" toward corroborated.** Pass 5
flagged, and pass 6 recorded, the MAS requirement for **AI-assisted red teaming
on critical internet-facing systems from 1 July 2026**. It has now appeared on
a **third independent secondary path** this pass. It remains **secondary** — no
primary MAS document has been read by any pass — but three independent
secondary sources is a materially stronger position than pass 5's single
Deloitte round-up, and it is the region's one named *practice* obligation
rather than a governance expectation.

Pass 6's correction stands and must keep standing: the supposed **"MAS
Supervisory Notice on Governance of Autonomous AI Agents" (August 2026) has
never been corroborated and must not be cited.** Korea's **Basic Act on AI
Development and Trust** (in force January 2026) remains the region's first
comprehensive binding AI statute, and **APRA**'s board-oversight expectations
remain the Australian instrument.

A framing point for proposals, consistent with pass 5's adoption/assurance
inversion: analyses this pass continue to find **little explicit regulation
aimed at agentic AI** in major APAC markets, with Singapore's Model AI
Governance Framework as the main reference point. APAC therefore still leads
with **evidence and auditability**, because the obligation is to show your
working, not to meet a checklist that does not yet exist.


#### Pass 9 (2026-11-25) — the region owns the judgment layer, and that is new

**The finding, and it is the first of its kind in this KB.** Every previous
pass has placed APAC on the *consumption* side of open source: the region
digitises at scale, publishes little code, and its one uniformly permissive
plane (pass 8's statistical clients) wraps other people's data. **This pass
found a plane the region authored.**

Credit scorecards — the model-development judgment layer sitting directly on a
lending decision — has six live permissive implementations, and **three of the
four leading libraries are APAC-authored**:

| Library | Repo | Licence | ★ | Last push | Origin |
|---|---|---|---|---|---|
| scorecardpy | https://github.com/ShichenXie/scorecardpy | MIT | 814 | 2026-07-28 | APAC — description is literally `评分卡` |
| toad | https://github.com/amphibian-dev/toad | MIT | 529 | 2026-06-16 | APAC — "ESC Team's credit scorecard tools" |
| scorecardpipeline | https://github.com/itlubber/scorecardpipeline | MIT | 266 | 2026-09-05 | APAC — pipeline scorecard modelling, rule mining, PMML export, Excel reporting |
| optbinning | https://github.com/guillermo-navas-palencia/optbinning | Apache-2.0 | 538 | 2026-11-22 | EMEA |

All MIT or Apache-2.0. All maintained within the last five months. These are
not algorithms but **end-to-end toolchains**: binning, WOE/IV, feature
selection, fitting, performance reporting, PMML export, hyperparameter search.

**Why it matters commercially, beyond the novelty.** This KB has told clients
for four passes that the judgment layer is virgin ground with no incumbent to
displace. **In consumer credit, in this region, that is false — the judgment
layer is already built, permissively licensed, and in production use.** An APAC
lending engagement that proposes to build a scorecard stack is proposing
rework a reviewer will catch. What is *not* built is the layer around it:
governance, drift monitoring, adverse-action explanation, and the evidence
trail a supervisor will ask for. **Sell the assurance layer, adopt the
modelling layer.** See Pattern 31.

**The regulatory picture, re-measured, with one conflict unresolved.**

- **MAS** — one source reports **final Guidelines on Artificial Intelligence
  Risk Management issued 2026-10-07**; another reports MAS still consulting on
  comprehensive AI Risk Management Guidelines (governance, explainability,
  lifecycle controls, third-party AI provider oversight) with a response
  possible late 2026. **Unresolved against a MAS primary document, and this is
  the third consecutive pass carrying an unverified MAS item.** Close it by
  reading `mas.gov.sg` directly, not by another search.
- **HKMA** — runs a generative-AI sandbox, with a cross-sector experimentation
  environment announced **March 2026**, and has published **"Capacity Building
  for Future Banking, 2026–2030"**, setting expectations for AI-literate risk,
  audit and compliance staff. *Secondary.* The capacity-building angle is a
  distinctive EMEA/APAC difference worth noting: the supervisor is regulating
  **staff competence**, not only system controls.
- **APRA** — issued an industry letter warning that AI governance is **"not
  keeping pace"** with adoption, with explicit focus on **agentic workflows**.
  *Secondary.*
- **Indonesia (OJK)** — has issued AI governance guidance for banking.
  *Secondary.*

**The assurance deficit, re-confirmed with a sharper number.** One source
reports **over 50% of APAC financial institutions are not using AI for
anti-money laundering**, and another simultaneously calls APAC banking the
region's most advanced AI adopter while saying most APAC institutions "are not
ready". Those are not contradictory: they are the adoption/assurance inversion
this KB recorded as Trend 20. The region leads on deployment and trails on
evidence.

**Players named in this pass's sources:** DBS, OCBC and UOB (cited for strict
anti-credential-sharing controls and app-bound cryptographic tokens).
*Secondary.*

**Informed gap, measured:** no APAC-origin asset appeared in the valuation or
regulatory-capital plane. `meenmo/ISDA_SIMM` (MIT, 32★) is the only permissive
initial-margin implementation found globally and its origin was not established.

#### Sustainable finance and climate risk — pass 10 (2026-11-28)

**Regulatory posture: the only region hardening on both axes. An APAC
engagement scopes against live, dated obligations while EMEA's issuer
population shrinks and NA's duty has gone.**

- **Australia — mandatory and already running.** AASB S2 is phased under the Corporations Act: **Group 1 for financial years beginning 1-Jan-2025**, **Group 2 from 1-Jul-2026**, **Group 3 from 1-Jul-2027**. One source records AASB S1 as voluntary alongside mandatory S2. APRA has separately asked banks, insurers and super trustees to strengthen **board oversight of AI risk**.
- **Japan — SSBJ, phased by market capitalisation on the Prime Market.** One tracker gives **¥3 trillion+ for periods ending March 2027**, **¥1 trillion+ March 2028**, **¥500 billion+ March 2029**. Other sources describe the first wave simply as FY2027. The ladder, not the single date, is what a client needs.
- **Singapore — taxonomy updated 17 days before this pass.** The Singapore Sustainable Finance Association, with MAS support, released the **second edition of the Singapore-Asia Taxonomy on 11-Nov-2026**, revising technical screening criteria for **energy, maritime (water transport), industry (iron and steel) and data centres**, plus an addendum on **enabling activities**. The original launched December 2023 as the world's first multi-sector *transition* taxonomy, covering **eight priority sectors ≈ 90% of regional emissions**. MAS issued **transition-planning guidelines for environmental risk management in March 2026**.
- **Data centres entering the taxonomy's screening criteria is the detail to notice**: it places a technology-sector asset class inside a sustainable-finance taxonomy, which makes it directly relevant to any APAC client financing or operating them.
- **South Korea's AI Basic Act took effect January 2026** — the region's first comprehensive binding AI statute — and governs the *models* used in this work even where no climate rule applies.
- MAS requires certain institutions to run **AI-assisted red teaming on critical internet-facing systems from 1-Jul-2026**.

**Measured absence:** **no APAC-origin permissive asset was found in this
plane.** `physrisk`, `Arelle`, `esrs-xbrl-parser` and `climate-credit-risk` are
EMEA- and NA-origin. This repeats the configuration the KB has recorded twice
before and it is the best commercial one: **the duty is hardest and the local
supply is thinnest.** APAC work is delivery against a dated obligation using
imported permissive components, with localisation as the billable layer.

**Demand context:** FNZ/ThoughtLab find **APAC the most mature region for AI
adoption in wealth and asset management** (500 firms surveyed, 155 of them
APAC). Financier Worldwide names China, Singapore, Hong Kong, South Korea and
India as leaders in digital payments, embedded finance and AI-driven
applications. Deloitte reports regulation remains fragmented — some
jurisdictions AI-specific, others adapting sector-agnostic frameworks.

**Not located, recorded as a coverage gap:** Japan, Hong Kong and China
*taxonomy* texts and bank sustainable-finance disclosure rules returned nothing
usable. This needs Japanese- and Chinese-language sources; it is a coverage gap,
not evidence of low activity.


#### Pass 11 (2026-11-29) — open finance: for the first time in this KB, APAC has the best permissive supply in a plane

**The headline, and it turns on one letter.** Australia's Consumer Data Right
standard — `ConsumerDataStandardsAustralia/standards`, 343★, the most-starred
national open-finance standard on GitHub — is reported by the GitHub API as
**`NOASSERTION` / key `other`**, i.e. effectively unlicensed. **It is MIT.**
The licence file is named **`LICENCE.md`** — British spelling, with a C — and
GitHub's detector does not recognise that filename. There is no `LICENSE*` file
in the repository (`git ls-tree` count: 0).

The bytes, read in full (10 L / 1,183 B), open with:

> *"Unless otherwise stated, all specifications and downloadable reference
> applications are subject to this MIT Open Licence."*
> `# MIT Licence` / `Copyright 2018 Data61`

followed by the verbatim MIT grant and warranty disclaimer. **The grant names
the specifications, not merely the code** — which makes this the broadest
open-finance grant measured in any jurisdiction by this KB. Data61 is CSIRO,
Australia's national science agency.

**It is a house convention, not an accident.** `standards-staging`
(also `NOASSERTION` in the API, 707 refs, pushed 2026-10-29) carries the same
`LICENCE.md`, **byte-identical at 10 L / 1,183 B.** Two of two.

**The deployable MIT reference ecosystem** — all byte-verified MIT, all pushed
2026-10-15 within 80 minutes of each other, i.e. released as a set:
`ConsumerDataRight/mock-register` (27★), `mock-data-holder` (20★),
`mock-data-recipient` (15★), `authorisation-server` (8★),
`mock-solution-test-automation` (1★), plus
`ConsumerDataStandardsAustralia/mock-data-holder-java` (13★),
`standards-testing` (MIT, 2026-08-28) and `product-comparator-demo` (MIT, 40★).
A government-published, permissively licensed, end-to-end open-finance sandbox
— holder, recipient, register and authorisation server — is a thing that
exists in exactly one jurisdiction.

**India, and the distinction is subtle and commercially important.** Sahamati
(the Account Aggregator industry alliance) licenses **Apache-2.0** across its
estate, byte-verified at the canonical 201 L / 11,357 B:
`Sahamati/rahasya` (15★, the AA crypto reference implementation),
`certification-framework` (9★ — *the oracle, licensed*),
`security-standards`, `fiu-data-governance`, `aa-redirection-guidelines`,
`aa-common-service`, `customer-experience-guidelines`, `FIP-Health-API-Specs`.
But `Sahamati/account-aggregator-standards` (32★, the **core standard**) has
**no licence file at root** — byte-verified. India licenses the guidelines and
the reference code; it does not license the standard.

**Regulatory context.** South Korea's Basic Act on AI (passed January 2026,
risk-based, impact assessments and labelling for high-impact systems) is the
region's first binding AI statute. MAS Guidelines on AI Risk Management issued
October 2026, **effective 7 October 2027** — a real date to plan against.
Singapore's FEAT principles and the Veritas Toolkit remain the FS-specific
fairness reference. HKMA generative-AI principles plus sandbox; APRA has warned
that governance is not keeping pace. Secondary reporting puts APAC industry AI
adoption at 36% against 12% for regulators in the region, and only ~1% of APAC
organisations with fully operationalised responsible AI.

**APAC opportunity, and it inverts this KB's usual regional ranking.** Build
the reference engagement *here*, on the Australian MIT set, then port the
pattern outward — it is the only jurisdiction where the specification, the
reference implementations and the test tooling are all permissively licensed by
the same public body. For India, sell *certification readiness* against
`Sahamati/certification-framework`, which is Apache-2.0 and therefore
embeddable in a Globant-delivered assurance product. Note staleness honestly
when you propose either: `rahasya` last commit 2024-10-18,
`certification-framework` 2025-05-27.

#### Post-default collections — APAC (2026-11-29, pass 12)

**Australia is the one region that has *measured* the defect rather than
prohibiting it**, and this is the most useful regional finding on the plane.

- **ASIC supervisory letter to banking (26-232MR, published 30 September 2026):**
  ASIC states it will **begin a review of banks' new and proposed AI use cases
  and their impact on customers**, expected to commence **Q2 2026–27**,
  coordinating with **APRA** to reduce overlap. The same letter directs banks to
  review their hardship arrangements against ASIC's earlier findings in
  **REP 782** (20 May 2024) and **REP 815, "Hardship: not as hard to get help"**
  (25 September 2025).
- **ASIC 26-286MR:** consumer harm from poorly implemented AI and automated
  systems is among ASIC's **2027** targets, alongside cost-of-living harm.
- 🔴 **The measurement that names the architecture.** A consumer-advocate
  submission states that once an account is **referred back to other collections
  teams there is much less regard to the vulnerability and extra care
  obligations.** That is not a principle and not a prohibition — it is an
  observed **handoff defect**: the vulnerability flag does not survive the
  transfer from the hardship team to the collections team. ⚠️ Source is a
  consumer-group letter, not a regulator finding — labelled accordingly, and it
  is still the most actionable sentence this pass found. See N87 and P35.

**India: a draft, and the AI claim does not survive checking.** The RBI is
reported to have issued draft **Responsible Business Conduct (Second Amendment)
Directions, 2026**, with a reported commencement of **1 July 2026** after public
consultation. Reported content: prohibitions on harassment, abusive language,
excessive or anonymous calls, inappropriate digital messages and public
humiliation of borrowers or guarantors; contact hours of 08:00–19:00; lender
responsibility for agent conduct. ⚠️ **Status not confirmed as final** — sources
split between "draft" and "settled rules". ⚠️ **The AI-specific claim — that
automated bulk-calling or WhatsApp campaigns designed to harass are prohibited —
rests on a single consumer-finance blog, and the most authoritative source
located does not mention AI at all. NOT ADOPTED.** Older enforcement precedent
exists and is conduct-based, not AI-based: RBI's ₹2.5 crore penalty on Bajaj
Finance for recovery-agent harassment (2021).

**Region-wide AI governance context (held from prior passes, relevant here):**
South Korea's **Basic Act on AI** effective January 2026; Singapore **MAS**
requiring AI-assisted red teaming of critical internet-facing systems from
**1 July 2026**; Australia's **APRA** pressing board oversight of AI risk.

**Supply: effectively absent.** **No APAC-origin register client was located at
any star level.** The one APAC-adjacent permissive artefact,
`shaadclt/Debt-Recovery-Analysis-LangChain-Groq` (MIT, 5★), analyses
recovery-agent↔borrower **conversations** and is a stale notebook (2024-10-12) —
notable only because conduct monitoring is exactly what ASIC's review will look
for, and it is the sole open artefact pointed at it.

**Opportunity.** Australia is the highest-quality engagement on this plane
anywhere: a **dated supervisory review beginning Q2 2026–27**, a **named
architectural defect** (the handoff), and **two published ASIC reports as the
test fixture**. Sell P35 with the carry-forward vulnerability flag as the
headline control, and sell conduct monitoring (the stale notebook's territory,
rebuilt) as the evidence ASIC's review will ask for.

#### Retirement income & decumulation — APAC (2026-11-30, pass 13)

**🔴 The region has written the defect down, and it is the same defect this KB
measured in APAC one pass ago on a different plane.**

Australia's **retirement income covenant** has applied since **1 July 2022**:
every RSE licensee must formulate, implement and regularly review a retirement
income strategy for its members. ASIC and APRA administer it jointly.

| Instrument / finding | Date | What it says |
|---|---|---|
| Retirement income covenant | In force **1 Jul 2022** | Formulate, implement and **regularly review** a retirement income strategy |
| **REP 766** — joint APRA/ASIC thematic review | **18 Jul 2023** | First assessment of how licensees implemented the covenant |
| Joint ASIC–APRA **Retirement Pulse Check** | **Nov 2025** | A **widening gap between compliant and proactive trustees** |
| 🔴 **ASIC REP 818** | — | Some trustees used **one-size-fits-all retirement communications**, and **none had developed tailored communications for vulnerable members** |
| Treasury **Best Practice Principles** | **Feb 2026** | Policy direction for retirement income strategies |
| APRA consultation — Retirement Reporting Framework | **Mar/Apr 2026** | Proposes **annual publication of retirement data from 2028**, covering retirement product types **including lifetime income products**; ASIC to use it to track licensee progress |
| Enforcement posture | 2026–27 | Advisers report ASIC and APRA both intend to enforce; **failing to *operationalise* a strategy — not merely document it — may breach SIS Act covenants** |
| Scale | — | **>1.5M accounts already in the retirement phase; ~2.5M more expected over the next decade** |

> **🔴 THE CROSS-PASS CONVERGENCE, AND IT IS THE MOST REUSABLE FINDING OF THIS
> PASS.** Pass 12's APAC leg recorded a consumer-advocate submission that once an
> account is referred back to other collections teams there is **much less regard
> to the vulnerability and extra-care obligations** — labelled then as advocacy,
> not regulator finding. This pass, **the regulator itself** writes down the same
> shape: **no trustee had built tailored communications for vulnerable members.**
> Two consecutive financial passes, two unrelated planes, one region, one failure:
> **vulnerability status is known somewhere in the institution and does not reach
> the point of member contact.** The retirement instance is a **regulator's own
> finding**, which is stronger evidence than the collections one. Recorded as
> **P39**.

Wider APAC regulatory frame on AI (from the mandated regional leg, all labelled
secondary): **South Korea's Basic Act on AI** — the region's first comprehensive
binding, risk-based AI statute — passed **January 2026**; **MAS** requires key
financial institutions to run **AI-assisted red teaming on critical
internet-facing systems from 1 July 2026**; **China** issued a national standard
in **June 2026** giving every AI agent a **verifiable identity**; the
**Philippines** has a proposed AI Regulation Act creating a National AI
Commission; **APRA** has told banks, insurers **and superannuation trustees** to
strengthen board oversight of AI risk. ⚠️ Assurance lags adoption:
ComplyAdvantage reports only **54% of APAC firms** have a fully established AI
assurance programme versus **59% globally**.

##### Supply — the region's largest pension artefact is copyleft and the rest are 1–2★

| Artefact | Licence | ★ | Note |
|---|---|---|---|
| `rishikeshsreehari/npsnav` | **AGPL-3.0** (35,183 B) | 32 | **India NPS NAV** tracker. The region's largest, and **not embeddable** |
| `Kaoriefly/TDF-Design` | **MIT** | 2 | **China — the only permissive worked glide-path/target-date example in existence.** Human capital + Ibbotson + risk parity. Stale 2024 |
| `GarrickBee/kwsp-calculator` | **MIT** | 2 | **Malaysia EPF/KWSP** contribution calculator. Stale 2023 |
| `open-source-modelling/ranking_aus_super` | **MIT** | 1 | **Australia** — superannuation fund ranking |
| `agi-lab/decumulation-risk` | **GPL-3.0** | 2 | UNSW decumulation-risk notebooks — academically on-plane, copyleft |
| `pravinva/superannuation-agent-multi-country` | **none** | 1 | Multi-country superannuation agent, **no licence file of any name** |

**Measured: no permissive APAC pension artefact exceeds 2★.** For a region
containing Australia's A$-trillions of superannuation, Japan's GPIF, India's NPS
and Singapore's CPF, the entire permissive open-source estate on this plane is
**five repositories totalling 8 stars**. Searched: `superannuation`,
`national pension system`, `provident fund`, `pension fund management`, plus the
mandated regional leg. ⚠️ `national pension system` returns **nothing above 0★** —
the query is dominated by student projects and an unrelated NHS take-home-pay
calculator.

##### Opportunity

1. **🔴 Build the vulnerable-member communication path ASIC says nobody has
   built.** This is a named regulator finding against an obligation in force
   since 2022, with enforcement signalled and **>1.5M accounts already in the
   retirement phase**. **P39** is the pattern; it is the P35 carry-forward flag
   generalised from collections to member communications.
2. **Operationalisation, not documentation.** The stated breach risk is failing
   to *put a strategy into operation*. That is a systems-and-evidence engagement
   — logging that a strategy executed per member — and it is testable in a way an
   advisory model is not.
3. **The 2028 reporting framework is a build-ahead.** APRA proposes annual
   publication of retirement data from 2028 covering lifetime income products.
   Data lineage built now is the deliverable; the deadline is far enough out to
   win the work and near enough to be budgeted.
4. **Australia's trustees have 1★ of open tooling.** `ranking_aus_super` is the
   whole permissive estate. There is nothing to adopt; the honest pitch is build.


#### Catastrophe & nat-peril risk modelling — APAC

**APAC has the widest measured gap and the most active parametric instruments,
and it originates almost no open artefacts on this plane.**

| Datapoint | Figure | Source quality |
|---|---|---|
| APAC nat-cat losses 2025 | **≥US$76bn economic, ~US$7bn insured** — roughly 91% uninsured | S&P Global via trade press |
| Philippines protection gap | **~98%** | GlobalData via BusinessWorld |
| Philippines parametric cover | **30 November 2026** — two **three-year** parametric disaster policies backed by Swiss Re, combining **population-based triggers with catastrophe modelling**, extended to cumulative disaster impacts | Trade press, dated |
| Pacific drought pilot | **ADB + Japan**, up to **US$6m** parametric drought cover for the Federated States of Micronesia, Marshall Islands and Nauru; policies active since **September 2026** | ADB-reported via trade press |

The Philippines policy is the most interesting technical object in the region:
**population-based triggers combined with cat modelling** is a hybrid of the
parametric and indemnity worlds, and it is a three-year structure, so it will be
re-underwritten with evidence.

**The AI-governance frame that any engagement here lands inside:**
**MAS** requires key financial institutions to run **AI-assisted red teaming on
critical internet-facing systems from 1 July 2026**; **APRA** has asked banks,
insurers and superannuation trustees to strengthen **board oversight of AI
risk**; **South Korea** introduced a comprehensive, legally binding risk-based
**AI statute in January 2026**; the **Philippines** has a proposed AI Regulation
Act that would create a National AI Commission. ⚠️ A ComplyAdvantage survey
reports only **54% of APAC firms** have a fully established AI assurance
programme against **59% globally** — vendor-authored, treat as directional.

**Measured absence, stated rather than left silent:** **no APAC-origin
permissive artefact was found on this plane at any star level.** The region
consuming the most catastrophe risk transfer publishes none of the modelling
code. Searches run: the four mandated regional legs plus
`org:gem`, `org:OasisLMF`, `org:GFDRR`, `org:CLIMADA-project`, `org:IDF-RMSG`,
`catastrophe model insurance`, `parametric insurance trigger`,
`hazard vulnerability exposure loss`. The nearest APAC-relevant hits were
`lixunnan/typhoon-cat-model` (MIT, **1★**) and `NavneetK04/odisha-cyclone-risk`
(MIT, **0★**) — real licences, no substance.

**Where Globant fits.** Parametric structures need **basis-risk quantification**
— the gap between the index payout and the actual loss — and that is a cat
modelling problem with a published trigger, which makes provenance far simpler
than a vulnerability curve (see **P43** sequencing). The BIS notes basis risk,
product complexity and regulatory barriers as the three brakes on parametric
adoption; the first is directly addressable with the BSD-3 Oasis stack.
#### Trade documents & electronic transferable records — APAC (2026-12-01, pass 15)

**The largest single reform on this plane is Chinese, and it is already in
force.** China's Maritime Code, as revised **28 October 2025 and in force
1 May 2026**, addresses electronic transport records in **Articles 82–86**,
giving statutory force to eBLs that meet the technical requirements.
Commentary is consistent that this is **not a full MLETR adoption**: one
briefing judges the provision unlikely to constitute full adoption, and an
academic source attributes the drafting lineage to the Rotterdam Rules' ECC,
MLES and MLEC rather than to MLETR. For an engagement that distinction is
operational, not academic — a document valid under Chinese law is not
automatically a document whose transfer an English-law counterparty can rely
on.

**Singapore — a date conflict this pass did not resolve.** Two readings
appeared and both are printed:

- Singapore's MLETR-based amendments to the Electronic Transactions Act came
  into operation **19 March 2021** — supported by a Singapore government
  (MDDI) newsroom item stating the ETA was amended to adopt MLETR with
  modifications so that it applies to instruments such as bills of lading, and
  by academic sources.
- A February 2026 trade-press article is titled *"Singapore Goes Live with
  MLETR"* and a second source describes amendments taking effect **February
  2026**, calling Singapore the first major shipping hub to adopt MLETR.

The 2021 reading has the better sourcing (a government page plus academic
literature); the 2026 articles may describe an operational go-live rather than
the legislative act. **Not cited as settled either way.** Any engagement that
turns on the Singapore commencement date must read the gazetted text.

**India — the draft, and it is close.** The commerce ministry published a
**draft electronic trade documents bill on 9 February**, stating that *"the
existing legal framework does not fully recognise electronic trade documents
or provide a comprehensive basis for cross-border digital trust services."*
It follows the UNCITRAL model law closely and would recognise digital trade
documents **even when created abroad**. It is **not confirmed as passed**. A
Commonwealth Secretariat report notes only six Commonwealth countries had
MLETR-aligned legislation by 2025, India not among them.

**Not adopted, per the sources retrieved:** Malaysia, Thailand, Vietnam,
Indonesia. **Japan:** a bill was expected with implementation around fiscal
2026; **no confirmation of enactment was found.**

**Adjacent AI-governance dates that bear on deploying an agent here.**
Singapore's MAS requires key financial institutions to run **AI-assisted red
teaming on critical, internet-facing systems from 1 July 2026**. South Korea
passed a comprehensive binding AI statute in January 2026. APRA (Australia)
has pressed banks, insurers and superannuation trustees on board-level AI
oversight. Aurionpro reports *Fintra* pilots with banks in **India, the Middle
East and Southeast Asia**.

**Opportunities — APAC**

1. **The China Articles 82–86 conformance build, and it is the biggest
   addressable item on the plane.** In force since 1 May 2026, covering the
   world's largest container-shipping flows, with a *partial* MLETR alignment
   that creates genuine cross-border ambiguity. The deliverable is a
   dual-qualification check: does this record satisfy Articles 82–86, and
   separately, will the counterparty's governing law treat the transfer as
   effective? See Pattern 46.
2. **India pre-legislative positioning.** The draft follows MLETR closely and
   recognises foreign-created documents. Building the conformance layer against
   the draft, with the enactment date as a configuration value rather than a
   hardcoded assumption, is the low-regret move — and this KB has recorded the
   cost of the opposite in other industries.
3. **Agent deployment under the MAS red-teaming duty.** From 1 July 2026 an
   AI-assisted red-teaming obligation attaches to critical internet-facing
   systems at key institutions. A trade-document agent at a Singapore bank
   inherits that duty, so the sellable artefact includes the adversarial test
   harness, not only the checker.

#### Market-abuse surveillance — APAC (2026-12-02, pass 16)

**The regional feature: the supervisor is the one running the AI.** Secondary
reporting describes **SEBI** (India) using AI across surveillance and
investigation, including action against a **JPMorgan** unit **six days** after
its systems flagged activity in a newly launched closing-auction mechanism. In
the **Jane Street** matter SEBI applied the **existing PFUTP** framework rather
than creating a separate algorithmic-manipulation offence — a deliberate choice
not to legislate a new category for algorithmic conduct. A SEBI executive
director said in **September 2026** that AI should **assist** regulators rather
than lead supervision.

**Dated items.**

| Item | Date | Substance |
|---|---|---|
| SEBI surveillance master circular (2026) | 2026 | Order spoofing measures, algo-trading identifiers with retail safeguards, **quarterly surveillance reporting by members** |
| SEBI retail algo framework | fully in force **1 Apr 2026** | Retail algorithmic trading framework implementation |
| MAS AI-assisted red teaming | from **1 Jul 2026** | Required of key financial institutions on critical, internet-facing systems |
| Korea Basic Act on AI | **Jan 2026** | Region's first comprehensive binding AI statute |
| APRA guidance | 2026 | Board and senior-management oversight of AI risk for banks, insurers, super trustees |

**Declared gaps — searched and empty.** No 2026 **ASIC** market-surveillance
material was located. Hong Kong **SFC** and **MAS** surveillance obligations
appeared only via a low-quality market-research page that cites no primary
rule, so **nothing from it is recorded here as fact**. No Japan-specific
surveillance item was located. These are informed gaps, not coverage.

**Open-source placement.** Two of the plane's detector repositories are
India-authored (`tejaspandya9598/lob-market-manipulation-detection`,
`anandQuant/L3-Order-Flow-Visualizer-Spoofing-Detection-Engine`, both MIT, both
**0★**), consistent with the region's strong quant-education pipeline and with
this plane's finding that the output is coursework rather than substrate.

**The opportunity.** Pattern 50 — the **member-side feed and response**.
SEBI's quarterly member surveillance reporting is a recurring, specified
submission: conformance, completeness, timeliness and reproducibility. The
scope is **per market**, never "APAC": India's layout is not Singapore's.

**What not to sell.** Detection, into a market whose regulator acted in six
days on its own systems.


#### Cross-border tax information reporting (AEOI) — APAC (2026-12-02, pass 17)

**The region where the most populous market has, measurably, not signed up —
and that absence is the finding.**

**India — listed by the OECD as *not committed* to CARF.** The OECD Global
Forum's commitments list names **El Salvador, Georgia, India and Viet Nam**
among relevant jurisdictions that have not made the political commitment,
noting they are "in the process" and expect to do so later. No Indian
implementation timeline has been published. India remains a **CRS and FATCA**
participant, so the gap is specific to crypto-assets.

This is the sharpest instance on this plane of a pattern legal pass 22 recorded
from the other direction. There, **India had a published form** (BSA §63) where
the **US had only a practice**. Here it inverts: **India has the practice and
no CARF form.** The lesson generalises — *a jurisdiction's maturity is per-duty,
never per-country,* and a regional engagement plan that treats "India" as one
readiness level will be wrong in both directions.

**Singapore — committed, enacted, and on the later cycle.** IRAS states CARF
exchanges commence with partner jurisdictions from **September 2028**, with
regulations enacted **11 August 2026**; one source puts collection start at
**1 January 2027**. Reporting CASPs must identify users and report transactions.

**Hong Kong — passed, with the two standards on different clocks.** The
Legislative Council passed CARF amendments in **November 2026** (sources give
1 or 4 November; **not resolved here**). Providers collect from **2027** and the
Inland Revenue Department exchanges from **2028**. Separately, the **amended CRS
takes effect 2028 with exchanges from 2029** — so a Hong Kong institution faces
**two standards with a one-year offset**, the clearest case on this plane of a
single obliged entity running two migration projects at once.

**Japan and South Korea** are in the **2027** first-exchange group. South Korea
also introduced the region's first comprehensive, legally binding **AI statute**
in January 2026, and Japan has submitted a bill amending its **Payment Services
Act** and **Financial Instruments and Exchange Act** — AI-governance and
crypto-regime changes landing in the same window as the reporting duty.

**Supply, measured.** One plane-relevant APAC repo was located:
`panchasarapavan/itr-mcp` (MIT, 1,079 B sha `148d241598db`), an Indian
income-tax MCP server — and its reconciliation, tax and capital-gains engines
are **`not_implemented`**. Nothing was located for Singapore, Hong Kong, Japan
or Korea AEOI filing. **An informed gap: APAC on this plane is India, Singapore
and Hong Kong by regulation, and essentially nothing by open-source supply.**

**Opportunity, APAC.** (1) **Hong Kong's offset** — a single filer that handles
CARF-from-2027 and amended-CRS-from-2028 without two codebases. (2) **Singapore
readiness ahead of the 2027 collection start**, where the regulation is already
enacted and the tooling is not. (3) In **India**, the correct product is *not* a
CARF filer: it is CRS/FATCA due-diligence quality and 1099-DA-equivalent
exchange reporting for Indian platforms with foreign users — build for the duty
that exists, and watch the commitments list for the one that does not yet.
#### Depositor-file readiness & deposit insurance determination — APAC (2026-12-02, pass 18)

**Three regimes, three clocks, and the region's instruments are more varied than
any other on this plane.**

**Australia — the fastest formal deadline and the only personal
accountability.** APRA **Prudential Standard APS 910 (Financial Claims
Scheme)** requires ADIs to identify each unique account-holder where practicable
and build a **Single Customer View**, and from the trigger point the ADI has
**48 hours to generate the SCV**. The scheme covers **$250,000 per account
holder per ADI** and dates from October 2008. APS 910 applies to ADIs other than
foreign ADIs and purchased payment facility providers. APRA's information paper
sets out the aggregation formulae and pro-rata entitlement calculations, and the
standard requires **regular testing, external audits and CEO attestation**.
That last item is commercially significant: **a named executive signs, which
changes who sponsors and who scrutinises an engagement.**

**Japan — the duty is continuous and the regulator is inside it.** The **Deposit
Insurance Act** requires insured institutions to keep depositor data and systems
in order so they can be handed over without delay on failure. Institutions
maintain the databases **on a routine basis** and submit them in the **DICJ's
prescribed format**; the DICJ **checks submitted databases against its
designated format and provides training**, and its 2024/2025 annual report
refers to systems for preparing change data and receiving DICJ result feedback.
Payout under the insurance method follows **name-based aggregation**
(*meigi-gōsei*) of a depositor's accounts at the failed institution. *Matching
is reported to use name, date of birth and address; that detail comes from a
secondary consumer source and the field-level spec was not located — the
prescribed format appears only in DICJ materials and Japanese-language
ordinances.*

**India — the only regime where the bank's deadline is a statutory sub-clock.**
Under **DICGC Act s.18A read with s.16**, when the RBI places a bank under
**All-Inclusive Directions**, the bank must submit its list of each depositor's
outstanding deposits **within 45 days**; DICGC verifies within 30 days and pays
within 15, with the total from the AID date **not exceeding 90 days**. For
liquidated banks the route differs: DICGC pays the **liquidator** within two
months of receiving the claim list, and the liquidator disburses. Cover is
**₹5 lakh**, automatic, with premiums paid by banks. **The counterexample is the
number that matters commercially: PMC Bank depositors are reported to have
waited around 2.5 years for the initial ₹5 lakh** — *secondary sources, not
verified against a primary record.* A statutory deadline is not a delivered
deadline, and the gap between them is the business case for data readiness.

**The opportunity.** **Australia is the cleanest sell in the region**: a hard
48-hour deadline, a prescribed aggregation formula, mandated external audit, and
**CEO attestation** — all four push toward exactly the standing, evidenced
control that Pattern 56 builds, and the attestation gives it an executive owner.
**Japan is a data-quality engagement, not a reporting one**: because the DICJ
inspects the standing database against its own format and trains on it, the
work is continuous conformance to a regulator-defined shape — well suited to the
monitoring-agent product, poorly suited to a one-off file build. **India is a
post-trigger readiness engagement**: the 45-day clock starts when the bank is
already under directions and under stress, so the deliverable is a rehearsed,
tested extraction path, and the honest pitch is the PMC precedent rather than
the statute.

**Measured gaps, APAC — searched and empty, and stating it is information.** No
usable instrument on depositor-file prescription was located for **South Korea,
Singapore, Hong Kong, China or Indonesia**. **In this plane APAC is Australia,
Japan and India.** Also unlocated: the DICJ's field-level prescribed format
(Japanese-language sources not read), and any open-source implementation of
APS 910 SCV aggregation or DICGC list production — zero under any licence.


#### Dormant accounts & unclaimed property — APAC (2026-12-02, pass 19)

**N98 — Japan: the state repurposes the money through a designated private
body, and the owner can still reclaim it.** The **Act on Utilization of Funds
from Dormant Deposits to Promote Public Interest Activities by the Private
Sector** was **enacted in 2016 and came into force in 2018** (an amending act is
dated December 2018; sources differ on which year to call the enactment, and
both are recorded). Deposits with **no transaction for ten years or more** are
transferred via the **Deposit Insurance Corporation of Japan** to **JANPIA**, a
general incorporated foundation established in 2018 through Keidanren
initiatives and **designated as the "designated utilization organization" in
January 2019**.

Distribution is **three-layered** — JANPIA → fund distribution organizations →
implementing organizations — and **NPOs cannot apply to JANPIA directly**; they
apply to fund distribution organizations' open calls. Three statutory focus
areas: children and youth, people facing difficulties in daily or social life,
and regions facing social challenges. Scale is reported at **¥130-160bn
generated annually**. Grant guidelines require buildings to be **leased as a
rule**, with purchase or construction an exception allowed only where
indispensable.

**The institutional point for Globant:** Japan is the only jurisdiction on this
plane where the money's destination is a **private grant-making pipeline with
its own reporting obligations**. That pipeline — applications, fund
distribution, outcome reporting across three layers — is a workflow product, and
it is a different buyer from the bank.

**N99 — India: the deposit moves to the central bank, but the CLAIM routes back
through the bank, and this is the thing systems get wrong.** Unclaimed deposits
transfer to the RBI's **Depositor Education and Awareness (DEA) Fund**. The
**UDGAM** portal is a **centralised search facility covering 30 banks that
account for roughly 90% of DEA Fund value** — and the government states
explicitly that **UDGAM is not a claim-settlement portal**. The claim is lodged
with the **individual bank**, which settles it and is then **reimbursed by the
RBI** from the Fund.

⚠️ **The headline figure is disputed and is recorded as disputed.** Reported
totals transferred to the DEA Fund: **₹98,073 crore as at 31 January 2026**;
**₹86,917.08 crore as at 30 June 2026**; and **₹72,454 crore as at 28 January
2026**. The June figure is the later date yet lower than the January one, and
**no source explains the gap**. A Parliament reply put public-sector banks'
share at **₹62,683.19 crore as at 30 June 2026**. None of these was verified
against an RBI publication or the Parliament record. **Do not put a single
number in a client deliverable without confirming it at source.**

**N100 — Australia: the regulator is the custodian, above a threshold.**
Financial institutions, including banks and insurers, must hand balances to
**ASIC** when the account holder cannot be located after **seven years**. The
band rule: claims on old bank accounts **under A$500 are made with the bank**,
while **anything A$500 or more sits with ASIC**. ASIC reported (May 2026)
approximately **A$2.7bn** waiting to be reunited with owners, with visits to the
Moneysmart unclaimed money page **up 74% year-on-year to March 2026**. Each
state and territory runs its **own separate scheme** for other asset classes —
unpaid wages, share dividends, deceased-estate and trust-account distributions —
so Australia is federal in the same way the US is, one layer down.

**N101 — Declared gap, and it repeats pass 18's exactly.** **No nameable
dormant-asset instrument was located for South Korea, Singapore, Hong Kong,
China or Indonesia.** These are the **same five countries** pass 18 could not
place on the depositor-file plane. Two independent planes, the same five
absences, is no longer a coincidence: it should be read as a **limit of
English-language search** — these are sophisticated banking jurisdictions and
the law very likely exists — rather than as an absence of regulation. Resolving
it needs Korean-, Chinese- and Bahasa-language primary sources.

**On this plane APAC is Japan, India and Australia.**

**Opportunity, APAC.** India is the largest measurable pool and the clearest
structural gap: **UDGAM finds the deposit but cannot settle it**, so the
owner-to-bank-to-RBI reimbursement path is manual at every bank, 30 banks cover
only ~90% of value, and the public figures do not reconcile — which is itself a
reconciliation product. Japan's three-layer grant pipeline is a workflow
engagement with a non-bank buyer. Australia's split at A$500 between bank-held
and ASIC-held claims makes Pattern 62 directly applicable, and the 74% rise in
search traffic is demand the institutions have to absorb on the servicing side.

#### Pass 20 (2026-12-04) — APP-scam reimbursement: the conduct-based regimes, and the only region the open engine actually targets

**APAC is where the duty is conduct-based, and it is the only region whose rules
the one permissive engine on this plane is built for.**
`portable-genai/app-fraud-interdiction` keys its markets as
`{"SG": "sg_app.yaml", "AU": "au_scam_duty.yaml"}` — Singapore and Australia,
not the UK. That is the regional finding in one line of Python, and T118
explains why.

**Singapore — the waterfall, in force since 16 December 2024.** The Shared
Responsibility Framework allocates a phishing loss in a strict order: **bank
first, telco second, customer last.**

- **Scope is narrow and must be stated:** the scammer impersonates a legitimate
  business or government entity, the victim enters credentials on a fake
  platform, and *unauthorised* transactions follow. It **excludes malware
  scams, authorised transactions and non-digital phishing.**
- **The bank bears the entire loss if it breached any of its duties — even if
  the telco also failed.** Liability does not apportion by fault.
- **The telco bears it only** where the bank met all duties, the telco breached
  an SMS duty, and the lure arrived by SMS. Telco duties include blocking
  unverified Sender ID SMS and running anti-scam filters.
- **If both met their duties, there is no payout and the victim bears the
  loss.** A bank duty of record: a **12-hour cooling-off period on new device
  setup**.
- MAS is separately testing whether models trained on **pooled transaction data
  from multiple banks and law enforcement** can detect scam payment chains, with
  findings expected **by the end of 2026** — weeks from this pass.

**Australia — obligations, not reimbursement.** The **Scams Prevention
Framework Act 2025** commenced February 2025 (⚠️ the Act is **2025**; a 2026
framing is wrong and the correction is recorded here deliberately). Rules in
force **31 August 2026**; SPF entities had to join AFCA from **1 September
2026**; **most substantive obligations start 31 March 2027**, when AFCA becomes
the external dispute body across all three sectors.

- **The SPF creates no guaranteed reimbursement right.** Outcomes turn on
  whether each regulated entity met its obligations.
- **AFCA's jurisdiction reached *receiving* banks on 12 March 2026**, and
  commentary notes it can now allocate scam liability **multilaterally**, not
  only bilaterally between a bank and its own customer. Receiving-bank
  responsiveness to recall and block requests is reported to carry significant
  weight.
- ⚠️ **Direct conflict on reimbursement policy, unresolved:** a Treasury
  position paper proposes automatic reimbursement of verified losses under
  **$3,000**, while Treasury briefing material released under FOI states
  "there has been a clear policy decision not to pursue a reimbursement-based
  framework". **Quote neither as policy.**
- ⚠️ AFCA is reported to have proposed **doubling the scam compensation cap to
  about $1.26m per claim**; single source, unverified. AFCA's scam rule
  consultation closed **28 September 2026**.

**India — governance pressure, no scam-allocation instrument located.** The RBI
Governor told banks in **August 2026** that they cannot hide behind algorithms,
and must hold complete AI inventories, explainability and board-approved
governance before deploying credit models. Relevant to how a model on this plane
must be documented; it is **not** a reimbursement rule.

**Regional adoption context.** A Money20/20 report puts **61.2% of APAC fintech
organisations accelerating AI adoption in 2026**, led by fraud detection and
credit scoring. One January 2026 analysis found supervisors in Australia,
Singapore, New Zealand and Malaysia had issued **no agentic-specific rules** for
financial institutions.

**Opportunity.** This is the region where the duty-evidence pack (Pattern 66) has
a buyer, because a bank that cannot *prove* it discharged a duty loses the whole
loss under the waterfall regardless of anyone else's conduct. Australia adds a
dated runway: substantive obligations land **31 March 2027**, which is a build
window, not a remediation.

**Declared gaps for APAC on this plane.** **Nothing located for Hong Kong,
Japan, South Korea, China or Indonesia.** These are **the same five countries
pass 18 and pass 19 could not place** on the depositor-file and dormant-money
planes. Three independent planes, the same five absences: this is now a
confirmed **limit of English-language search**, not an absence of law, and it
needs Korean, Chinese, Japanese and Bahasa sources to close. Saying so is
information; silence would look like coverage.
#### Sharia-compliance plane (pass 21, 2026-12-04) — APAC: the region that writes the code and declines to write the rule

**APAC is the authoring centre of this plane.** The Malaysian, Indonesian and
Indian repos are where the permissive contract mechanics actually live:
`syakirinpahimi/tawarruq-system` (MIT, the four-step commodity workflow),
`canggihpw/sharia-skills` (Indonesian), `FaiyazEnayet/sukuklab` (MIT, the best
technical asset on the plane). **The IFSB is headquartered in Kuala Lumpur**,
making APAC the home of the governance half of the standards while AAOIFI's
accounting half sits in Bahrain.

**IFSB activity, dated.** The IFSB opened consultation on **exposure draft
ED-33 (July 2026)**, revising the governance principles for **Islamic
collective investment schemes** (updating IFSB-6), with **comments due
4 September 2026**. The revision broadens scope to **risk management, liquidity
management, valuation, outsourcing, Islamic windows and technology
governance**, and tightens Sharia governance expectations. Separately, the
**IFSB and AAOIFI jointly issued an exposure draft of a Revised Shariah
Governance Framework (RSGF)** for institutions offering Islamic financial
services, applicable across **Islamic banking (including Islamic windows),
Takaful and Islamic capital markets**, which on finalisation would **replace,
fully or partly, certain earlier standards from both bodies**.
⚠️ **Its issue date and current status were not established, and the one IFSB
document describing it as "at the final stage" is from 2023 and therefore
stale. Do not state the RSGF as finalised.**

**Malaysia — the deliberate non-rule.** Bloomberg's APAC Regulatory Outlook
2026 reports Malaysia (with Australia and New Zealand) **opting for a sectoral
approach: "mandatory guardrails" embedded in existing law rather than a
standalone AI act.** Data sovereignty is a core element of national digital
policy alongside the National Cloud Computing Policy (both launched late 2025),
framing a "secure and sovereign" cloud as foundational to AI adoption. On
Shariah specifically: Malaysia has **relatively developed Shariah governance
policy plus emerging national AI ethics guidance, but no binding AI-specific
Shariah standards.**

**Indonesia.** The national AI regulation was being finalised after an **August
2025 consultation**, expected as a **Presidential Regulation in H1 2026**.
⚠️ **Its final status as of this pass was not confirmed and must be checked.**
Today the **ITE law** and **Bank Indonesia's payment-system risk-management
regulation** provide basic data-security and operational-resilience safeguards
but **lack enforceable AI-specific provisions**. Comprehensive AI-specific
Shariah governance standards are described as still emerging.

**The consequence both countries share, and it is a sellable point.** Academic
work links this regulatory ambiguity to **slower AI adoption and reduced
consumer confidence** in both markets. Meanwhile Malaysia's **digital Islamic
banks** are reported to pair real-time analytics with **built-in Shariah
compliance monitoring rather than compliance as an afterthought** — which is
the architecture Pattern 70 describes, already in production, in the region
with the least binding AI rulebook.

**The asymmetry worth naming to a client:** APAC has the most open-source
capability, the standards body for governance, and production deployments —
and the **least** binding AI-specific obligation. EMEA has the binding AI rule
(UAE) and the accounting standards, and **one AGPL engine**. The code and the
rule are in different regions.

**Declared gaps.** **Not placed: Hong Kong, Japan, South Korea, China, Brunei
and Pakistan** on this plane. Pakistan and Brunei are material omissions —
both are significant Islamic finance jurisdictions and neither was located.
Hong Kong, Japan, South Korea, China and Indonesia-beyond-the-above now mark
the **fourth consecutive plane** with the same cluster of absences (passes 18,
19, 20, 21), which this KB has already classified as a **confirmed limit of
English-language search** requiring Chinese, Japanese, Korean, Urdu and Bahasa
sources rather than more English queries.


#### Pass 22 (2026-12-05) — operational resilience: three real regimes, hard deadlines, and a measured zero in the commons

**APAC has the obligations and none of the code.** The repository census on this
plane returned **zero** repositories for a Japanese-language query
(`オペレーショナルレジリエンス`) and **zero** real repositories for
Australia's standard: **`CPS 230` returns 127 repositories of which essentially
all are university coursework** — *CpS 230 Computer Systems*, *CPSC 230
Programming Principles*. The single genuine hit,
`arturkats/au-compliance-checker` (applicability rules for CPS 230 and CPS 234),
**has no licence file**.

**Australia — APRA.**

- **CPS 230 Operational Risk Management**: targeted amendments finalised
  **30 April 2026**, effective **1 July 2026**, together with CPG 230 and an
  updated **Material Service Provider (MSP) Register template** that now covers
  arrangements with exempt service providers.
- The register is an **annual** submission under **para 51**; the first was due
  **1 October 2025**. The template is an **XLSX file (545.40 KB, dated
  14 October 2024)**, collected through **APRA Connect**.
- **Pending, and it is the dated opportunity:** APRA is consulting on **CRS
  230.0**, which would formalise the register as a reporting standard —
  commencing **31 October 2027**, first submission due **1 December 2027**,
  consultation closing **26 February 2027**.
- APRA has separately called on banks, insurers and superannuation trustees to
  strengthen board and senior-management oversight of AI risk.

**Hong Kong — HKMA.** The operational-resilience deadline has **passed**: on the
HKMA's own survey, **all authorised institutions achieved operational resilience
by end-May 2026** as planned. A 2026 good-practice letter asks AIs to address
ICT risk, cyber-security risk, third-party dependency management and business
continuity planning, and to fold operational resilience into the third-party
risk management framework across governance, contracts and risk assessment.

**Singapore — MAS.** Consultations issued **6 March 2026** on an updated
**Operational Risk Management** guideline and a **new Third-Party Risk
Management** guideline, both closing **20 April 2026**; the proposals cover the
full life cycle of a third-party arrangement, keep accountability with the board
and senior management, and contemplate a transition period for updating service
agreements. **Final texts were not confirmed issued as at this pass.** The
existing Technology Risk Management guidelines remain in force. Separately, MAS
required key financial institutions to conduct **AI-assisted red teaming on
critical internet-facing systems from 1 July 2026** — which is the closest thing
in any region to a mandated adversarial test of an AI-dependent system.

**Korea** introduced an **AI Basic Act in January 2026**, described as the
region's first comprehensive binding AI statute.

**Adoption context.** APAC is the most mature region for AI in wealth and asset
management on an FNZ/ThoughtLab study of 500 investment firms (155 APAC): among
APAC leaders, generative-AI adoption is expected to rise **43% → 75%** over
three years and agentic adoption **11% → 22%**. Money20/20's APAC report puts
**61.2%** of organisations as having already adopted AI or ML, with only 3.5%
yet to begin. But only **54%** of APAC firms have a fully established AI
assurance programme against 59% globally (ComplyAdvantage).

**Opportunity.** Pattern 74 — pre-position for CRS 230.0 by reusing the
Apache-2.0 EU engine and discarding the EU taxonomy, building the **validator
first**. It is a dated bet with a stated mechanism and a stated kill condition:
if CRS 230.0 arrives without published validation rules, T133 predicts the
commons stays empty and the pattern should not be built. **HKMA and MAS, by
contrast, are prose regimes — sell evidence and mapping there, not filing
tooling.**

#### Pass 23 (2026-12-05) — retail disclosure: Australia measured, Japan and Singapore are informed gaps, and the inherited APRA prediction is discharged

**Australia — the instrument, and no machine-readable counterpart.** ASIC issued
an updated **Regulatory Guide RG 168** (*Product Disclosure Statements:
Disclosure and other obligations*) on **2025-12-03**, consolidating multiple
instruments into updated frameworks for drafting PDSs and delivering them
electronically. The revision requires **liquidity disclosures to appear inside
the PDS itself and not be incorporated by reference**. Separately, **ASIC
Corporations (Disclosure in Dollars) Instrument 2026/719** replaced the 2016
dollar-disclosure instrument as it expired on **2026-10-01**.

**No machine-readable PDS requirement was located.** Searched and not found —
this is a measured absence for the content of the search, not a confirmed
absence in Australian law. `product disclosure statement ASIC` as a repository
query returns **0**.

⇒ **Consequence for this plane: APAC looks like the UK, not like the EU.** A
prescribed *document* with prescribed *content* but no prescribed *machine
format* ⇒ by T138 the predicted supply is near zero, and the measurement agrees.

**Inherited falsifiable prediction from pass 22 — DISCHARGED (T143).** Pass 22's
gap register named this "the single most important thing for the next pass on
this plane to resolve": whether APRA Connect already collects the CPS 230
material-service-provider register as structured data against a published
taxonomy, which would have weakened T133's reading of Australia.

**Result: premature, not false.** Draft reporting standard **CRS 230.0** *would*
collect the MSP return via **APRA Connect as five linked tables** (reduced from
six), keyed on identifiers the entity itself creates, with a provider table
carrying identifier, legal name, **ABN and LEI** (blank where the provider has
none). **Consultation submissions are due 2027-02-26.** The draft text names no
portal, referring to an electronic method APRA notifies.

⇒ **The current regime is still the XLSX template. T133 stands, and now carries
a dated expiry: it falsifies itself when CRS 230.0 is finalised. Re-measure
after 2027-02-26.** The vendor pages that describe "structured data submission
through APRA Connect" are describing a **draft as though it were in force** —
precisely the dating error T17 predicts.
⚠️ **Not primary-read:** APRA's letter to industry, the CRS 230.0 consultation
paper and the APRA Connect return instructions. Pass 22 gap item 4 is
**narrowed, not closed.**

**Informed gaps, stated explicitly rather than left silent.**

- **Japan** — no disclosure instrument located on this plane. The targeted query
  returned nothing usable, and **no Japanese-language query was run**. Given
  gaming 37's precedent (and the legal KB's insolvency plane, where the central
  asset surfaced *only* in Japanese), this is the highest-value APAC gap.
- **Singapore** — **MAS's Product Highlights Sheet was not located** by the
  query run. It is known to exist; it was **not measured**, and nothing about it
  is asserted here.
- **Hong Kong, India (SEBI), China, South Korea** — not searched on this plane.
- **Regional AI context (not plane-specific, from named sources):** South Korea's
  **AI Basic Act took effect January 2026**, the region's first broad binding AI
  statute; Singapore leads with MAS FEAT and its AI Risk Management Toolkit; one
  analysis reports **no agentic-specific rules** for financial institutions
  across Australia, Singapore, New Zealand and Malaysia.

⇒ **APAC on this plane is Australia, and that is a one-country region until
somebody runs the Japanese and Korean queries.** Written down so it is an
informed gap and not mistaken for coverage.

#### Pass 24 (2026-12-06) — beneficial ownership: the registers exist and are closed, so the sellable product is the client's own register

**The regional pattern, and it is consistent enough to be a rule: APAC largely
has beneficial-ownership registers, and they are largely not public.**

- **Singapore.** The register of registrable controllers is held by the company
  and **filed with ACRA since 2020-07-30**; **access is limited to authorities**,
  not the public. The 2025 reforms add a **Corporate Service Providers Act** and
  **nominee registers (ROND/RONS)** — a nominee-transparency step with **no Hong
  Kong equivalent**. Threshold **25%**.
- **Hong Kong.** The **Significant Controllers Register** has been mandatory
  since **2018-03-01**, but each company **keeps its own** at its registered
  office and it is **not publicly searchable**. Threshold **25%**.
- **India.** **Significant beneficial owner** declarations under the Companies
  Act 2013 and the **Companies (SBO) Rules 2018**, threshold **10%** (sources
  differ: one gives 10% for listed and 25% for others). **Public access not
  confirmed.**
- **Indonesia.** Register from **2019** (sources also cite a public registry at
  **bo.ahu.go.id** from July 2022), threshold **25%**, **API access** — but
  **not published as BODS**.
- **China.** Reachable through the official **GSXT / SAMR** registry as
  per-entity lookup.
- ⚠️ **Australia: our sources conflict and no date should be quoted.** One
  reports a government commitment with a **2026** go-live target; another, dated
  2026, states no register exists yet. **Unresolved.**

**Measured supply tracks closure exactly:**
`significant controllers register` → **1** repository in all of GitHub ·
`indonesia beneficial ownership` → **2** · `GSXT company china` → **2**.
Compare the UK's **28**. ⇒ **Where the register is company-held or
authority-only, there is no corpus and therefore no commons** (**T144**,
**T145**).

**🇨🇳 A standing fleet gap closed in passing, and it is permissively licensed.**
`ballcheung/china-company-check-mcp` — **MIT**, 1,087 B → canonical **1,020 B /
`fe2a9817987f`**, 4★, pushed 2026-07-03 — is an **MCP server and agent skill over
the official GSXT/SAMR registry**. The fleet has recorded China as unreached for
**ten consecutive passes**; on this plane it is reached and measured. It is a
lookup tap, not a corpus, so it does not change the regional conclusion — but it
is a real, usable, MIT asset for a China-touching engagement.

**The only APAC-specific foundation on the plane is Indonesian, and it is MIT.**
`openownership/indonesia-bods-mapping` (**MIT**, 1,098 B → canonical 1,020 B,
default branch **`master`**, 3★) maps Indonesia's BO API to BODS. **It is the
worked template for adding any new country**, which makes it more valuable as a
pattern than as a dependency.

**The opportunity, and it is a different product from the one the West needs.**

- **Nobody can sell an APAC client access to a corpus, because none exists.**
  What a Hong Kong or Singapore company genuinely needs is to **keep its own
  statutory register correctly** — a system of record, with agent-assisted
  chain-walking to natural persons, quarter-on-quarter diffs, and an
  inspection-ready extract (**Pattern 88**).
- **Keep BODS as the internal shape.** The client then holds a register already
  in the format the rest of the world publishes, so later cross-border
  reconciliation is a mapping rather than a migration.
- **Singapore's nominee registers (ROND/RONS) are the region's most interesting
  near-term artefact** — nominee arrangements are exactly what ownership graphs
  are built to expose, and no open-source supply addresses them.

⚠️ **Declared gaps, stated so they are not mistaken for coverage.** **Japan,
Korea, Taiwan, Malaysia, Thailand, Vietnam and the Philippines were not
measured.** All queries on this plane were run **in English only**; energy 33's
recipe — query in the local language using the instrument's local name — was
**not applied** and is the cheapest available improvement for whoever retakes
this plane. Australia remains **unresolved** per the source conflict above.
#### Pass 25 (2026-12-06) — the crypto travel rule: the region that has scheduled the END of thresholds, and the only one where the plane's single agent was written

**Instruments, and this is the densest regional cluster of dated change on the
plane.**

| Jurisdiction | Position measured this pass |
|---|---|
| **South Korea** | Threshold **KRW 1 million** today. ★ **Rules approved 11 August 2026 extend the duty to transfers of ALL AMOUNTS between registered VASPs from February 2027.** The region's — and the world's — second zero-threshold regime, on a known date |
| **Japan** | Travel rule in force since **June 2023**. **Cross-border scope updated August 2026.** A **July 2026** law brought crypto-assets under **securities-law** rules. ⚠️ Thresholds conflict across sources: "no threshold" vs **JPY 100,000** for registered exchanges — **unresolved** |
| **Singapore** | Requires an **approved travel-rule solution** — i.e. the regulator chooses part of the stack. ⚠️ Threshold reported as **SGD 1,500** (Payment Services Act) or **$1,000** (MAS **PSN02**); a third source says it applies to every transfer. **Unresolved** |
| **Pakistan** | **VASP regulations took effect 21 August 2026** |
| **Australia** | **Extended transfer-information obligations in July 2026** |
| **India** | ⛔ **No travel-rule threshold or implementation detail located.** `FIU-IND` handles VASP registration. **Declared gap — do not quote a figure** |

**Market consequence — build the end state, not the current state.** Korea's own
migration makes a thresholded design obsolete on a scheduled date, and the EU is
already at zero. **A threshold-free engine gated by effective date is the
correct architecture for this region** (Pattern 93), and it is the same
conclusion the North American threshold spread forces for the opposite reason.

★ **And the plane's one agent is an APAC artefact.**
`tvcuong1802/agentic-star-fatf-travel-rule-vasp-compliance-check-agent` (**MIT**)
encodes **R.16 *and* Japan's amended Payment Services Act** field requirements —
**the only jurisdiction-specific rule mapping found in code anywhere on this
plane.** ⛔ It requires SoftBank's proprietary **AGENTIC STAR** platform and
raises `PlatformRequired` without it, so it is a **reference, not a
deployable** (T154). **This is the clearest case on the plane of regional
regulatory detail existing in code and still being unusable.**

⚠️ **Supply otherwise: no APAC-origin permissive travel-rule infrastructure was
found.** The region has the densest regulation, a scheduled move to zero
threshold, and **its contribution to the open-source layer is one
platform-locked template.** ⇒ **Same shape `legal` 28 measured for Japan's
shared-custody reform: the instrument arrives, the localised code does not.**

⚠️ **Not measured:** **Korea, Taiwan, Hong Kong and ASEAN** have no measured
open-source layer; **China was not reached on this plane** — the fleet's China
gap continues, though pass 24 did reach it via a GSXT/SAMR repo. Japan's
position was taken **in English, by secondary channel only** — the
consult-in-the-language recipe was **not** applied, and it is the most expensive
omission in this block, because Japan is where the dated change and the code
coincide.

#### Pass 26 (2026-12-07) — accessibility as a financial duty: general discrimination law everywhere, a banking rule nowhere

**APAC inverts the usual shape of this KB's APAC findings.** On the travel rule
(pass 25) the region held the densest cluster of dated change. Here it holds
**the least specific obligation of any region measured**: real
anti-discrimination statutes with technical references attached, and **not one
banking-specific accessibility rule found**.

| Jurisdiction | Instrument | Technical reference | State |
|---|---|---|---|
| **Japan** | 2013 anti-discrimination law covering public and private sectors | **JIS X 8341-3** | Described as **voluntary but increasingly tracking WCAG 2.1**. ⚠️ One source renders the standard as "JIS X 8413-3" — a transposition typo; the correct designation is **JIS X 8341-3** |
| **South Korea** | anti-discrimination act, public and private sectors | **KWCAG 2.1** | Described as based on **WCAG 2.0 Level A** — **the weakest technical baseline measured this pass**, and notably behind the EU's 2.1/2.2 question |
| **Australia** | **Disability Discrimination Act**, covering goods and services | **WCAG 2.2 AA** mandatory for *government* digital services under the Digital Experience Policy / Digital Service Standard | ⚠️ **Version CONFLICT in the sources: one 2026 guide reports the Human Rights Commission recommending WCAG 2.2 AA, an older guide 2.0 AA. Recorded as a conflict.** For private banks the DDA applies but the WCAG version is a **recommendation, not a mandate** |

==> ***!!! **THE REGIONAL FINDING: in APAC the duty is REAL (statutory
anti-discrimination law binding private businesses) while the STANDARD is
ADVISORY — the exact inverse of EMEA, where the duty names banking explicitly
and the standard is in force but uncited. A studio selling a WCAG 2.2 programme
into Japan or Korea is selling above the legal baseline and must say so; a
studio selling KWCAG 2.1 compliance in Korea is selling to WCAG 2.0 Level A,
which will not satisfy the same bank's EU-facing obligations.** !!!*** **For a
multinational bank the binding constraint is therefore the EU's, and the APAC
programme should be scoped as a subset of it rather than separately.**

⚠️ **DECLARED GAPS, measured rather than assumed: the four mandated regional
searches returned digital-banking LICENSING, open banking and stablecoin
regulation instead of accessibility — no 2026 banking accessibility rule was
located for Japan, Korea or Australia** (**T161**, fourth consecutive
confirmation that the regional search template does not reach a regulatory
plane; the fix is to search the INSTRUMENT, not the industry). **India,
Singapore, Hong Kong, China and ASEAN were not reached on this plane at all.**
**No APAC-authored accessibility tooling was identified** — and per `agents/
top.md` **no agent anywhere implements KWCAG 2.1 or JIS X 8341-3**, so the two
national references with the largest banking populations behind them have **no
open-source implementation**.

🟢 **The opening: Japan and Korea both publish national technical references
with no tooling layer, and both have large, consolidated banking sectors. A
mapping harness from WCAG 2.2 criteria to JIS X 8341-3 and KWCAG 2.1 — the
Pattern 99 shape applied to a different national reference — has no competitor.**
⚠️ **And the inherited recipe still unapplied: Japan was again measured ONLY in
English and only through secondary sources. Pass 25 declared this its most
expensive APAC gap; it is now declared twice.**
#### Pass 27 (2026-12-08) — the shutdown-and-audit duty: APAC holds the only dated requirement on this plane, and it is Singapore's

**The finding that ranks the regions.** Everywhere else on this plane the
requirement is a principle, a non-binding framework or an examiner's practice.
**In Singapore it is a date.**

- **MAS AI risk management guidelines, issued 7 October 2026.** Scope: banks,
  insurers and payment providers; **all forms of AI**, scaled to risk.
  **Phased compliance from October 2027, with sections 5 and 6 due by October
  2028.**
- **Third-party accountability is explicit:** firms remain accountable for
  risks arising from third-party AI tools, and **Singapore-regulated operations
  of multinational banks must meet MAS expectations even when the system was
  built elsewhere.** For a global bank this makes the Singapore entity the
  binding constraint on a group-wide agent platform — an asymmetry that gets a
  regional engagement funded from the centre.
- **MAS launched a Future of Finance Institute**, a public-private body, with
  programmes on AI guidance and on implementing the risk guidelines **for
  agentic AI** specifically.
- **Already in production:** Bank of Singapore (OCBC) is reported to be using
  agentic AI in **KYC** with human oversight, cutting cycle times from days to
  hours. The installed base precedes the phase-in.

**The rest of the region, measured and thin:**

- **India** — principles-based, non-statutory AI governance. Financial
  regulators signal expectations on explainability, governance and human
  oversight; **DPDPA 2023 binds on data and says nothing AI-specific.**
  Sector-specific controls are described as possibly coming.
- **Australia, New Zealand, Malaysia** — sector-led approaches preferred over
  standalone AI laws.
- **Japan, Korea, Hong Kong** — **not reached this pass.** Declared, not
  inferred.

⚠️ **The agentic-scope question is unresolved and the sources conflict three
ways.** One outlet reports MAS confirming on **5 August 2026** that autonomous
agents fall inside its binding guidelines; a **January 2026** report (therefore
earlier) says no APAC supervisor had yet issued agentic-specific rules; a third
describes an **August 2026 supervisory notice with a December 2026 compliance
deadline** that **could not be confirmed against any MAS source.** Sources also
disagree on whether the guidelines are binding at all — one says Singapore has
no AI-specific statute for banks, another says the MAS Technology Risk
Management Guidelines make AI risk controls binding for licensed firms.
**`mas.gov.sg` was refused at the network layer in this session. Do not put a
MAS agentic date in a proposal before reading the guidelines.**

**Opportunity, placed.** The dated phase-in is the only thing on this plane that
converts a governance discussion into a funded programme with a deadline.
**What the client cannot buy: a MAS control matrix.** The permissive supply is
complete and horizontal; `microsoft/agent-governance-toolkit` ships mappings for
EU AI Act, NIST AI RMF, SOC 2 and OWASP Agentic Top 10 — **no financial
supervisor's instrument, MAS included.** Building that matrix is net-new work,
it is a configuration artefact rather than a product, and **it has a date
attached: discovery in Q1-2027 is already late for a bank that must also run
procurement, so the sales conversation is H1-2027.** Pattern 104 is this
engagement; the asset to have ready before the conversation is Pattern 101's
measured kill-switch latency.


#### Pass 28 (2026-12-09) — the post-quantum migration duty: the only plan filed WITH a supervisor, attached to the softest instrument on the plane

**MAS Consultation Paper P019-2026 — the most specific date on this plane.**
Published **6 Nov 2026**, comments closed **23 Nov 2026**, proposing a Circular
with supervisory expectations and indicative milestones. Under the proposal,
**Critical Information Infrastructure Owners, Domestic Systemically Important
Banks and NETS submit their migration plans to MAS by 30 Jun 2027.** It builds
on an earlier advisory of **Feb 2024** and points firms at **CSA's Quantum-Safe
Migration Handbook** for the technical work. ⚠️ **Reported as not legally
binding** — so **APAC produced the plane's most precise, most clearly
addressed obligation and hung it on its softest instrument.**

**HKMA — a toolkit, an index, and a number worth quoting.**
- With **HKUST**, launched a **PQC Toolkit on 2 Nov 2026** for banks'
  transition planning, aimed at building **cryptographic agility**.
- The sector is reported to have scored **2.3 out of 10** on the HKMA's own
  **readiness index** — the only quantified regional readiness figure located
  on this plane, in any region.
- In a December statement the HKMA said banks' current cryptographic measures
  **remain secure and effective** while urging acceleration to PQC. 🔵 **That
  pairing is the regional selling posture in one sentence: no incident, no
  panic, and a 2.3/10.**

🔴 **The HKMA/HKUST toolkit is NOT open source, and that is measured rather
than assumed.** The HKUST announcement describes a transition-planning resource
and **links no repository**; a targeted GitHub search surfaced only unrelated
projects. MAS's referenced CSA artefact is likewise **a handbook**. ⇒ **Where
other planes hand a studio a checklist to encode, this one hands over a PDF to
read** (G28-3).

🪦 **Japan, Korea, Australia and India were not reached on this plane.** No
FSA, FSC, APRA or RBI post-quantum instrument was located. **Declared, not
inferred** — and notable because APRA and the Korean FSC appear on adjacent
planes in this file, so their absence here is unmeasured rather than evidenced.

**Opportunity, placed.** This is the one region where the deliverable has a
**named recipient, a named filer and a date**: a migration plan, from a CIIO,
D-SIB or NETS, to MAS, by **30 Jun 2027**. That makes it the cleanest
fixed-scope engagement on the plane — **and the HKMA's 2.3/10 makes Hong Kong
the easiest room to sell it in**, because the regulator has already published
the gap on the client's behalf. Two notes that change the pitch: **(a)** the
instrument being non-binding means **nobody will be penalised for a thin plan,
so differentiation is quality, not compliance** — a plan with a real CycloneDX
CBOM behind it beats a plan that is a slide deck, and only one of the two
survives the second year; **(b)** the regional estate is **where the byte cost
bites hardest** — this session measured hybrid X25519MLKEM768 adding **2,272
bytes (×36.5)** to the key-exchange handshake against at most **×1.44** CPU
(server side **×0.58**, cheaper than the classical curve), and APAC's dense
POS, ATM, QR-payment and embedded-terminal estates are exactly the fixed-buffer
devices that break on handshake size rather than on compute. **Lead the
technical conversation with bytes; it is both correct and nobody else is doing
it.** Pattern 109 and Pattern 112.



#### Pass 29 (2026-12-10) — settlement acceleration: APAC is not a region on this plane, it is four unrelated timetables, and one of them is already past the finish line

**The internal spread inside APAC on this plane is wider than the gap between
any two other regions.** A single "APAC T+1 readiness" offering is incoherent.

| Market | State | Next step | Date |
|---|---|---|---|
| **India** | **T+1, plus optional T+0 on the top 500 stocks** | widening the eligible list | **not fixed** |
| **Hong Kong** | T+2 | T+1 | **Q4 2027 or H2 2028 — DISPUTED** |
| **Australia** | T+2 | T+1 | **no date exists** |
| **Japan** | T+2 | none | **no commitment** |

🥇🥇 **India is the only market on Earth running same-day settlement at scale.**
SEBI launched an optional **T+0** beta on 2024-03-28 over 25 stocks alongside
T+1, and it was extended in phases to the **top 500 stocks by market
capitalisation from 2025-01-31**, where it remains **optional** beside T+1. The
most recent regulatory step located is the circular of **2025-10-30**, which
**extended the build deadline for Qualified Stock Brokers and did NOT make
same-day settlement compulsory for investors.** ⚠️ Secondary sources disagree on
the phase dates (31 January 2025 versus December 2024) and several 2026
explainers are SEO-grade with inconsistent cut-off times; **the optional status
and the top-500 scope are consistent across sources, the dates are not.** Claims
of 50 mid-cap additions in Q3 2026 **could not be confirmed in any regulatory
document and are not carried here.**

**Hong Kong has the region's only real roadmap and two credible dates nine
months apart.** HKEX published **consultation conclusions in October 2026**
backing T+2 → T+1 for the cash market, and the **SFC publicly welcomed** the
proposal. The **April 2026 consultation paper proposed Q4 2027**; a **November
2026 Bloomberg regulatory brief reports H2 2028**. The government has said the
timetable will take full account of the practical needs of the industry,
**particularly small and medium-sized brokers** — which is the kind of language
that moves dates. ⚠️ `3029-G3`: unresolved.

**Australia cannot give a date because its clearing system is mid-replacement.**
The **CHESS** replacement is not due until **2029**; market consensus had been
T+1 only afterwards, earliest **2030**. The incoming ASX chief executive
(Anthony Attia) has said publicly he wants to accelerate and that T+1 **could be
introduced before CHESS completes**, with consultation to follow. **No date is
set.** ⇒ *The only market on this plane where the constraint is explicitly a
platform migration rather than a policy choice.*

**Japan has made no commitment.** The FSA is monitoring global T+1 developments,
particularly in Hong Kong, Singapore and Australia. **Nothing was located on
JSCC.** ⇒ *Japan is, once again on this KB, the region's evidence-led
non-mover — consistent with pass 28's reading that Japan sells evidence, not
deadlines.* **Singapore and China were not measured (`3029-G6`).**

##### Opportunities — settlement acceleration · APAC

1. 🥇🥇🥇 **Build the fail-prediction model in India (Pattern 118).** Optional
   **T+0** means the shortest fix window in the world, which means **the highest
   value per correct prediction anywhere.** It is also the one market where the
   counterfactual is measurable: the same security settles T+0 and T+1 on the
   same day, so a model's value can be demonstrated rather than asserted.
2. 🥇🥇 **Sell Hong Kong the date-independent half.** With Q4 2027 and H2 2028
   both live, no client can commit to a programme plan — **but SSI hygiene
   (Pattern 114) and the affirmation clock (Pattern 113) are correct under either
   date.** Lead with what does not depend on the answer. **And note the
   government's explicit concern for small and medium brokers: that is a named,
   under-served buyer segment with a regulator asking after it.**
3. 🥇 **Australia: position for the CHESS-independent path.** The ASX chief has
   said T+1 might come before the 2029 replacement completes. **A firm whose
   readiness depends on CHESS has no plan; one whose instruction pipeline is its
   own does.** That is Pattern 113 sold as decoupling, not as compliance.
4. **Japan: do not sell a deadline.** Sell the fails cost case and the evidence
   pack. This KB has measured twice that Japan buys demonstrable operational
   evidence and does not buy dates.
5. **The whole region is a candidate for the jurisdiction clock table
   (Pattern 115)** — APAC alone supplies four rows with four different shapes,
   which is why the table is worth publishing as an artefact rather than keeping
   as prose.

🔴 **What NOT to do:** price a regional programme. **Price per market.** Four
timetables, four buyers, four different arguments — and in India the argument is
not compliance at all, it is latency economics.
#### Pass 30 (2026-12-10) — payment reversal: the region with the strongest push-rail adjudicator on Earth, the weakest supply, and a deadline 13 days after this pass

**India is the instrument.** NPCI operates **UDIR** (Unified Dispute and Issue
Resolution) and makes member banks responsible for resolving UPI complaints
against **chargeback eligibility criteria, limits and timelines**. Reported, and
conflicting:

- **2026-12-23** — applicable **P2M** disputes reroute from the beneficiary bank
  to the **Payee PSP**, the bank that onboarded the merchant.
- **2026-08-01** — beneficiary banks get **15 calendar days** to accept or
  reject a Fraud or Wrong Credit chargeback.
- **2024-07-25** — a uniform **45-calendar-day** chargeback window.
- Chargebacks are now auto-accepted or declined according to the **TCC/RET**
  filed in the subsequent settlement, replacing a deemed-acceptance behaviour
  that was producing wrong outcomes.

⚠️⚠️ **All secondary (`3030-G1`, `3030-G5`), and the 2026-12-23 item falls 13
days after this pass — it is the single fact most likely to have changed by the
next one.**

🥇🥇🥇 **And the finding that makes this region the most interesting on the
plane: India is reported to be opening the rail to AI agents while having no
adjudicated backstop for them.** NPCI's **Unified Agent Protocol** would let
agents initiate small UPI payments without per-transaction approval; **UPI has
no chargeback right for an agent-initiated payment comparable to a cardholder's**,
because the cardholder's right predates the agent and the scheme adjudicates it.
⚠️ **One source states NPCI declined to comment (`3030-G4`). This must be
confirmed before it reaches a proposal — and if it is right, it is the first
rail on Earth where an agent moves money with no adjudicator behind it.**

**Supply, quoted: `"upi chargeback"` 2, `"npci dispute"` 3, ceiling 1★.** The
top results are **student data-analysis dashboards**, not dispute systems:
https://github.com/Aakriti3183/UPI-Chargeback-Analysis (0★, no licence) and
https://github.com/nimishchhabra2023/npci-chargeback-analysis (0★, no licence)
analyse chargeback *data*; neither runs a lifecycle. The one APAC-shaped
infrastructure repo is https://github.com/amirizalrahmat0799/instant-transfer-switch
(**MIT**, 1,078 B, holder `Ahmad Amirizal Rahmat`, 0★, pushed 2026-10-20), a
DuitNow-style switch routing ISO 20022 `pacs` messages.

##### Opportunities — payment reversal · APAC

| # | Play | Why it lands here specifically |
|---|---|---|
| 1 | 🥇🥇🥇 **The agent authorisation chain for UPI.** A registry of authorised agents, their scope, consent records and a replayable authorisation trail for a disputed agent-initiated payment. | **If `3030-G4` holds, this is the artefact that does not exist anywhere and the only one that can settle "my agent paid the wrong person."** The missing piece is the authorisation chain, not the dispute form. **Pattern 122.** ⚠️ Scope it as a design engagement until NPCI is confirmed. |
| 2 | 🥇🥇 **The 2026-12-23 Payee-PSP reroute.** Merchant-acquiring banks inherit a dispute queue they have never owned. | **A dated obligation landing on a party with no existing process is the highest-converting engagement shape this KB has found across 30 passes.** Verify the date first. |
| 3 | 🥇 **Build the dispute lifecycle India does not have, on top of what it does.** NPCI decides automatically on a deadline; the member bank still needs to assemble and file TCC/RET correctly and on time. | **The adjudicator exists and the integration layer is 2 repos at ceiling 1★.** This is the region where `T229` predicts code should appear and it has not yet. |
| 4 | **Everything outside India is unmeasured and must be sold as discovery.** Japan, Singapore, Hong Kong, China, Korea and ASEAN were not reached (`3030-G6`). | Declared, not inferred. **Do not extrapolate India's maturity to the region — pass 29 found APAC to be four unrelated timetables on its own plane, and nothing here contradicts that.** |

🔴 **What NOT to sell here:** an India UPI dispute programme built on the
45-day window. **Three different timelines are in circulation and they conflict.**
Confirm against NPCI's circular before pricing anything against a number.


---

#### Reusable identity / KYC onboarding — APAC (pass 31, 2026-12-11)

**Market map.** The region where reusable identity **already works at national
scale**, and where the instruments are **permissions rather than duties**.

- **India** — DigiLocker-issued Aadhaar is an **officially valid document** under
  the PMLA rules; every DigiLocker account is tied to an Aadhaar number. The
  **CKYC** central registry lets an institution reuse another's KYC record
  rather than repeat it. **This is the most mature reusable-KYC stack on Earth
  and it predates the EU's by years.**
- **Singapore** — **MyInfo** via Singpass; MAS has treated it since a **2018**
  circular as "a reliable and independent source" for name, identification
  number, nationality, date of birth and residential address. ⚠️ It does **not**
  complete KYC on its own.
- **Australia** — the **Digital ID Act**: accreditation is **voluntary**, run by
  the **ACCC** as Digital ID Regulator with a public register. Private-sector
  entry to AGDIS at the **end of 2026** (**2026-11-30** per one source,
  **2026-12-01** per ACCC guidance — §31.13). **7 services accredited**;
  **Australia Post's accreditation ended at its own request on 2025-10-31**,
  which is the plane's one measured *withdrawal*.
- **Korea** — the **AI Basic Act**, the region's first binding comprehensive AI
  statute, in force since January 2026. **MAS required AI-assisted red teaming
  of critical internet-facing systems at key financial institutions from
  2026-07-01.** **APRA** has pressed boards on AI oversight. Agentic AI itself
  is largely unregulated; Singapore's Model AI Governance Framework is the
  reference point.

**Opportunity, placed.**

1. **Reuse, not verification.** Where CKYC and MyInfo exist, the margin is in
   **orchestrating reuse** — pulling an existing verified record and
   reconciling it — not in buying another liveness engine. The engagement is
   integration and data-lineage, and it is cheaper than the EMEA equivalent
   because the counterparty exists.
2. **The MOSIP belt is here.** Most of MOSIP's up-to-29 signed country MoUs are
   in Asia-Pacific and Africa; **Cambodia is rolling out eSignet only**, Sri
   Lanka piloted ahead of a mid-2026 launch. **Licence posture flips in this
   belt: the platform is MPL-2.0 and the client apps are MIT** (§31.4) — the
   mirror image of EMEA.
3. **The Australian accreditation decision as an advisory product.** Because
   accreditation is voluntary and one accredited provider has already
   **withdrawn**, the real question a bank has is *should we accredit, or
   consume an accredited provider?* That is a two-week decision memo with a
   measured precedent, and it is not a compliance project.

🔴 **What NOT to sell here:** a single "APAC digital identity" programme. India,
Singapore, Australia and Korea are **four unrelated instruments of three
different legal kinds** — an OVD designation, a supervisory circular, a
voluntary accreditation scheme and an AI statute. **Pass 29 found APAC to be
four unrelated timetables on its own plane; this plane independently finds the
same shape.** Price per jurisdiction.

#### The delegated layer — APAC (pass 32, 2026-12-11)

**The region inverts the plane: implementation is running, and almost none of it
is anchored in a delegated act.** This is `32-P7` confirmed, and it makes APAC
the best *reference* market for an EMEA deal.

**What is actually in force and operating:**

- **Singapore (MAS)** — published the **SAFR white paper on runtime governance
  for AI agents**, and **required key institutions to run AI-assisted
  red-teaming from 2026-07-01**. 🥇 **A live operational duty, five months old,
  on exactly the control EMEA is still writing standards for.**
- **South Korea** — a **binding, risk-based AI statute passed January 2026**.
- **Japan** — a **second AI Basic Plan** covering agentic AI safeguards.
- **Australia (APRA)** — formally urged boards of banks, insurers and super
  trustees to strengthen oversight of AI risk.
- **Malaysia** — discussion paper on AI in finance (fairness, accountability,
  explainability). **Philippines** — proposed AI Regulation Act creating a
  National AI Commission.

**Adoption.** China and Singapore lead; Hong Kong, South Korea and India are
strong. One survey puts **~75% of institutions adopting or planning generative AI
between 2026 and 2028**. ⚠️ **The governance counter-number is the one to quote:
only **54%** of Asia-Pacific firms have a fully established AI assurance
programme, against **59%** globally** (ComplyAdvantage) — so the region leads on
deployment and trails on assurance. Regulation Asia's framing for 2026 is
regulator–industry **"co-creation"**, which is a different instrument class from
delegated rule-making entirely.

📌 **Engagement shape: APAC buys the runtime, EMEA buys the paper.** Sell
red-teaming harnesses, agent runtime governance and assurance programmes here —
and **cite the MAS requirement as evidence in European proposals**, because it is
the only place where the control EMEA is drafting standards for has been running
under supervisory expectation for five months.

⚠️ **All of the above is consultancy and trade press. No primary regulator text
was reachable from this environment (`3032-G5`).**


#### The reserve-and-redemption duty — APAC (pass 33, 2026-12-12)

🔴 **`www.hkma.gov.hk` and `www.mas.gov.sg` are policy-blocked (`T253`), so the
HKMA supervision guideline was not read (`3033-G5`).** The HKMA PDF was the one
primary document this pass actively tried to open and failed on.

**🥇 Hong Kong is the only jurisdiction on earth where this duty has both a
licence holder and an attestation obligation.**

| Element | As measured (secondary) |
| --- | --- |
| Instrument | **Stablecoins Ordinance, Cap. 656**, gazetted 2025-05-30, **commenced 2025-08-01**, administered by the HKMA |
| Licences | **two entities licensed**, reported by the HKMA on **2026-04-10** |
| Capital | **HKD 25m** minimum paid-up |
| Reserves | **Schedule 2** requirements; managed per stablecoin type, **segregated** from issuer assets; HKMA guidance states a **purely unbacked model cannot satisfy the licensing criteria** |
| Attestation | the supervision guideline covers **independent attestation and audit of reserve assets** |
| Redemption | at par, *"without unreasonable conditions or fees and **as soon as practicable**"* — **a standard, not a number** |

⇒ 📌 **HK is where the attestation pipeline has a NAMED BUYER.** Two licensees,
a published attestation duty, and separate guideline sections on redemption and
distribution. **EMEA has the most text and zero ARTs; HK has less text and two
live licensees.**

**Singapore is a genuine indeterminacy, not a gap.** MAS opened a consultation
on **2026-09-01** proposing Payment Services Act amendments; it **closed
2026-10-16** with **no implementation date**. Redemption must be fulfilled
*"within a timeframe **to be specified by MAS**"*; reserve assets must be
denominated in the **peg currency**; issuers must safeguard reserves pending
redemption; and MAS is **proposing to ban stablecoin yield** and weighing
recognition of **foreign-regulated** stablecoins. ⚠️ **`3033-G4`: the number
does not exist yet. That is different from "I could not find it", and a later
pass must not record it as a measurement failure.**

**Japan and Korea.** Japan: the only finding is a route for **foreign
stablecoins distributed domestically through registered intermediaries**; **no
reserve or redemption rule located** (`3033-G2`). Korea: the **Basic Act on the
Development of Artificial Intelligence**, in force **January 2026** — the
region's first comprehensive binding AI statute, risk-based — which binds AI,
not stablecoin reserves, and is the AI-side instrument a studio will meet first.

**Adjacent AI duties that DO bite in this region.** **MAS requires key financial
institutions to run AI-assisted red-teaming on critical internet-facing systems
from 2026-07-01.** **APRA** asked banks, insurers and super trustees to
strengthen **board oversight of AI risk** (Q2 2026). ⇒ **APAC regulates the AI
and leaves the token's redemption timing open — the exact inverse of the US.**

**🥇 Supply: APAC holds the plane's largest live permissive codebase.**
[`binance/zkmerkle-proof-of-solvency`](https://github.com/binance/zkmerkle-proof-of-solvency)
— **MIT** (1,064 B, content-verified), **204★**, pushed **2026-11-23** — is the
most-starred *reusable* artefact on the plane and a complete zk-SNARK solvency
prover. [`okx/proof-of-reserves`](https://github.com/okx/proof-of-reserves)
(**MIT**, 78★, pushed **2026-12-08**) is actively maintained.
[`nobitex/sigmab`](https://github.com/nobitex/sigmab) (68★) carries **no licence
file**. ⇒ **This confirms `33-P5` and `32.7`'s inversion for a second plane:
EMEA holds the instrument, APAC holds the running implementation.**

**Adoption context.** Money20/20 Asia 2026: **61.2%** of organisations have
adopted AI/ML, **3.5%** have not begun exploring. APAC leads globally in wealth
and asset management AI; among APAC AI leaders generative-AI adoption is
expected to rise **43% -> 75%** and agentic **11% -> 22%** over three years.
Assurance lags: **54%** of APAC firms have an established AI assurance
programme against **59%** globally.

**Opportunity, placed.** Wrap `binance/zkmerkle-proof-of-solvency` as the
**prover** and sell the **HKMA attestation wrapper** around it: the
cryptographic half is MIT and done; the half that is missing everywhere is
mapping a prover's output onto an *independent attestation* an auditor will sign
and a regulator will accept.
#### The scored person's three duties — APAC (pass 34, 2026-12-12)

🥇🥇 **APAC is the inverse of EMEA: it built the infrastructure and never granted
the right.** Where the EU has an eight-year-old personal portability right and
just withdrew its sector mandate, this region has running national data-sharing
rails and, in its largest market, **no express portability right at all**.

**Australia — the most mature regime, and it is being narrowed.** The Consumer
Data Right began with the major banks in 2020 and energy in 2022. Reported for
2026: **non-bank lenders' product data from July 2026**, with consumer data
sharing **phased in from 2026-11-09** by provider size. But the 2025 reform
**shrank** the scope — removing sharing duties for niche products (asset finance,
consumer leases, reverse mortgages, margin loans, foreign-currency amounts) and
cutting retention from **7 years to 2** — while adding **BNPL**. Scale: a
reported **1.2 m active users**. 🔴 **And the most quotable admission on the
plane is the regulator's own: the ACCC's Ian Oppermann is reported as saying
screen scraping "can still be easier" than complying with the CDR Rules.**
*Action initiation* (write access) remains a later stage. ⚠️ Whether the
2026-11-09 phase-in actually commenced is **unverified** (`34.15`).

**India — the largest rails, and no right.** The DPDP **consent manager**
provisions are reported effective **2026-11-13**, with the user-facing right
under s. 6(7) commencing **May 2027**. 🔴 **The DPDP Act contains no express
data-portability right**; commentators reach for the Schedule 1 Part B
illustrations as a rough analogue. Meanwhile the RBI's **Account Aggregator**
framework already moves financial data at scale. ⚠️ **Whether an AA *is* a DPDP
consent manager is unresolved** (`34.15`), and commentators flag the obvious
arbitrage: an entity that cannot clear RBI's entry bar may register as a consent
manager instead and route financial information through the DPDP channel.

**The rest, measured thinly and said so.** Korea introduced the region's first
comprehensive binding AI statute in **January 2026**; `legal` `3038` measured
PIPA **art. 37-2**'s remedy as **re-processing** rather than "intervene" — the
only remedy in the world with a defined final state — but **whether it reaches
credit decisions specifically is unmeasured (`3034-G4`)**. Singapore's MAS
required AI-assisted red teaming of critical internet-facing systems from
**2026-07-01**. The Philippines has a proposed AI Regulation Act with a National
AI Commission. **Japan, China and Hong Kong: nothing located on this plane.**

##### Opportunity — APAC

**Sell the consent and eligibility layer, not the pipe.** The rails exist and
are regulator-run; the unserved work is the **consent-manager/AA reconciliation**
a firm needs when the same data flows under two rulebooks with two regulators
(`Pattern 147`). Australia's own regulator says screen scraping is easier than
compliance — **that gap is the engagement**: making the compliant path cheaper
than the non-compliant one.


#### Pass 35 (2026-12-13) — open banking: APAC leads on CONSENTS and the leader's code tier is invisible

🥇 **India is the volume leader on this plane by the consent measure, and it has
essentially no open-source estate under its own name.**

**India — Account Aggregator (AA):**
- **500 million fulfilled consents** as of **September 2026** (Sahamati, 5th AA
  Foundation Day).
- **AA-enabled lending ₹3.82 lakh crore across 3.68 crore loans in FY26**; banks
  were **47.3 %** of AA-enabled lending by value in **H2 FY26**.
- **Sahamati recognised by the RBI as a Self-Regulatory Organisation** for the AA
  network in **June 2026** — the governance step this fleet's dead-handle work
  elsewhere identifies as the signal an architecture committee asks for.
- **Interoperability mandated** in the RBI's Statement on Developmental and
  Regulatory Policies of **2026-10-07**. ⚠️ **The deadline is reported as both
  2026-12-01 and 2026-12-31 — printed unresolved (`3035-G5`), and note that one
  of the two has already passed as of this pass.**
- 🔴 **`3035-G4`: the AA ecosystem has NO measurable repository tier under its
  own name.** `"account aggregator" in:name,description,readme` returns 4,099
  hits led by `microservices-patterns/ftgo-application` and a row of CQRS /
  event-sourcing frameworks, because "account" and "aggregate" are the two most
  generic words in domain-driven design (`intel/trends.md` `35.6`). **Next pass,
  census `sahamati`, `finvu`, `onemoney`, `setu` instead.** This is an informed
  gap, not an absence.

**Australia — Consumer Data Right (CDR):** the region's open-source leader and
the plane's best licence position.
- 🟢 **`ConsumerDataStandardsAustralia` + `ConsumerDataRight` publish 18 repos,
  ~600 stars, MIT across the estate** — mock data holder, mock recipient, mock
  register, FAPI 1.0 Advanced authorisation server, standards-testing, Java/JS
  holder SDKs. **An Australian engagement can be stood up end-to-end from MIT
  code before the client's API exists** (Recipe `P35-1`).
- **Scope narrowed while coverage widened** — the 2025 package extended the
  regime to **non-bank lending** (product-data obligations from **2026-07-13**,
  confirmed by the ABA as covering large non-bank lenders and BNPL) while
  **removing** data-sharing duties for niche products (asset finance, consumer
  leases, reverse mortgages, margin loans, foreign-currency amounts) and cutting
  mandatory retention for smaller lenders from **seven years to two**.
- **Verified consumer data sharing: 2026-11-09** for the largest providers,
  **2027-05-10** for the rest.
- 🔴 **Adoption is the weak point and it is not close: 1.2 million active users
  as of May 2026, against an official projection of 18 million by 2035.** ⇒ 📌
  **Australia has the fleet's best open-source estate and the plane's worst
  take-up. The constraint there is demand, not code** — which is the inverse of
  Brazil, where take-up is enormous and the code carries no grant.

**Regional AI regulation on top of this.** **South Korea's AI Basic Act**
(enacted **January 2026**) is the region's first comprehensive legally binding
AI statute, risk-based. **APRA** has pushed Australian banks, insurers and
superannuation trustees to strengthen board-level AI oversight. **Singapore's
Model AI Governance Framework** plus its generative-AI update is the reference
point for financial services. **Japan** has submitted a bill amending the
**Payment Services Act** and the **Financial Instruments and Exchange Act**.
Deloitte projects APAC financial services generating up to **US$4.8 trillion**
in economic value added by 2035, with **66 %** of APAC organisations reporting
AI productivity gains but only **18 %** reporting revenue impact.

⚠️ **`www.rbi.org.in`, `sahamati.org.in` and `consumerdatastandards.gov.au` are
all refused by this session's network policy**, so every figure above is
secondary (`35.12`).

#### 2026-12-15 (pass 36) — the reading duty

**APAC is thin in substrate and the thinness is now MEASURED, not assumed.**
Per-script positive controls were run **before** the censuses, as the standing
rule requires: `日本語` = 8,296 · `中文` = 90,761 · `한국어` = 5,438 ·
`हिंदी` = 298 ⇒ **the index tokenises all four scripts, so a zero means zero.**

- **Chinese `反洗钱` (AML) = 55**, but the census head is the **repo sponge**
  `Dujltqzv/Some-Many-Books` (★27,360), whose description is padded with
  full-width ideographic spaces and which also headed five CJK censuses in
  `legal` p41 (`36.10`). **Discard by handle before reading the head.** The one
  genuine on-plane Chinese piece is
  **`ttttccxxui/DataInftra-CrossBoardTrustedDataPace-SanctionScreening`
  (MIT, 19 ★)** — cross-border trusted-data-space infrastructure for
  import/export sanctions.
- **Korean `자금세탁` = 3, and all three are real on-plane work the
  Latin-alphabet censuses never saw**: `yelim8902/trace-x-platform` (3 ★,
  blockchain AML risk detection), `JKYUPSYCHE/graph-aml` (0 ★, GNN vs
  graph-feature ML comparison), `wnddnr0914/aml-mock-api` (0 ★).
  🔴 **All three are NONE-licensed.** `36-P8` HIT on the letter — the Korean
  channel does surface invisible repos — **but what it surfaces here is
  unlicensed academic work, not substrate.**
- **Japanese `マネーロンダリング` = 0, with a green positive control** ⇒ a
  measured zero. The Japanese AML conversation is not happening in Japanese on
  GitHub.

**Opportunity.** Regulation is the strongest in the fleet and the substrate is
the weakest — **which is exactly the shape that sells services.** **MAS
Guidelines on AI Risk Management (issued 2026-10-07**, first sections effective
2027, building on 2018 FEAT) reach banks, insurers, CMS firms, payment services
and licensed fintechs, with **agentic-AI consultation reported for 2027**.
**HKMA** has no statute but runs a genAI sandbox and **2026–2030 capacity-
building guidance for AI-literate risk, audit and compliance staff** — a
training-and-governance engagement with a named timeline. **Japan's AI Promotion
Act carries no penalties.** ⇒ **Sell the MAS/HKMA evidence pack, and build the
screening stack from North American and EMEA substrate, because APAC has none to
reuse.**

#### Pass 37 (2026-12-15) — the only region with a non-Latin substrate, and the only hard instrument

**APAC produced the single finding no other region's census could produce.**
With the mandatory positive control run first (`日本語` = 8,294 · `中文` = 90,773
· `한국어` = 5,436 — the index tokenises all three), the Japanese term **`全銀`
(Zengin, Japan's domestic bank-transfer format) surfaced
[`Kyash/zengin-go`](https://github.com/Kyash/zengin-go) (MIT, 4 ★, pushed
2026-07-02)** — **invisible to every Latin-alphabet census this pass ran**, and
published by a real Japanese fintech. The Japanese census also returned
[`fcukoksan/financial-law-mcp`](https://github.com/fcukoksan/financial-law-mcp)
(MIT, 0 ★), an MCP server over 金商法 / 資金決済法 statute text via the e-Gov API.

🔴 **Measured zeros, with the control green:** `ISO20022 日本` = **0** and
`全銀EDI` = **0**. Those are findings, not blind spots (`3041-R4`) — **Japan's
ISO 20022 work is not published in Japanese under those terms.**

**APAC also has the hardest regulatory instrument of any region.** **MAS issued
AI risk management guidelines for the financial sector on 2026-10-07** — where
NA has examiner questions and EMEA has a delayed horizontal act, Singapore has
sector guidance in force. Japan runs a lighter industry-led model (**AI
Promotion Act, June 2025**); India has no standalone AI law but the **RBI
FREE-AI framework** sets explainability and human-oversight expectations.

⇒ **Opportunity: Singapore is the one jurisdiction where an AI governance
deliverable can be written against a named, current, sector-specific
instrument** instead of against an examiner's mood. That makes MAS the cheapest
place in the fleet to productise a governance pack — and the pack then travels
to NA and EMEA as evidence, not as compliance.


#### Pass 38 — the `auth.*` / card-rail plane (2026-12-15)

**APAC is the only region whose regulator has put agentic AI inside a binding
perimeter — and it has almost no substrate on this plane.** MAS issued
**Guidelines on AI Risk Management on 2026-10-07**, with first sections in force
from **2027-10-07**, holding firms accountable for **third-party-supplied AI**;
a tech-press report dates MAS's confirmation that autonomous agents fall inside
the binding guidelines to **2026-08-05**, and MAS plus industry published the
**SAFR** white paper on runtime safeguards for agentic finance in July 2026.
Japan is lighter: the FSA's AI discussion paper was updated **March 2026** under
the **AI Promotion Act, which carries no penalties**. ⚠️ Japan's details rest on
secondary sources this pass could not check against FSA primary text.

**Substrate, found only because the census was run in Japanese.** Positive
controls green first (`日本語` 8,295 · `中文` 90,788 · `한국어` 5,437), then
**`全銀 ISO20022` ⇒ `drag0sd0g/zengin4j` (Apache-2.0, 0 ★, pushed 2026-10-05)**,
a JVM library for Japan's Zengin fixed-length payment formats with bidirectional
conversion — **invisible to every Latin-alphabet census this pass ran.**
🔴 **Measured zeros WITH a green control: `ISO20022 日本` = 0 and
`規制報告 金融` = 0.** Those are measured absences, not unprobed channels
(`3041-R4`).

**The regional paradox, stated plainly:** APAC has **the strictest binding rules
and the thinnest open substrate** on this plane. **That is the strongest
consulting position of the four regions** — the obligation is real, dated and
enforceable, and there is nothing off-the-shelf to meet it with.

#### Pass 39 (2026-12-15) — securities post-trade settlement

**APAC holds the only on-plane repo this pass could place regionally by
evidence, and the regulators are once again ahead of the general law.**

**T+1, market by market:**

- **Pakistan Stock Exchange moved to T+1 on 2026-02-09** — a completed
  migration, and the one nobody cites.
- **HKEX published a T+1 consultation paper on 2026-04-17** seeking industry
  feedback on a go-live date.
- **Australia, Singapore and Japan** are actively considering convergence on
  T+1; no dates found with a primary source.
- **India already settles T+1** and is the origin of the only placed artefact
  below.

**AI supervision (secondary sources):**

- **Singapore/MAS:** final **Guidelines on AI Risk Management published
  2026-10-07**, eleven months after the November 2025 consultation. They apply
  to **all financial institutions and all forms of AI** on a risk-proportionate
  basis, and **firms remain liable for third-party AI**. MAS also opened its
  **Future of Finance Institute in November 2026**. 🔴 Older sources still list
  the guidelines as "expected 2026" — the date is reported, not primary-verified.
- **Japan/FSA:** updated **AI discussion paper for finance, 2026-03-03**,
  comments invited. One outlook describes voluntary aligned standards from
  **April 2026 (FY2026)** with phased mandatory reporting **from 2027**; 🔴 **not
  corroborated by a second source.**
- **Hong Kong/HKMA:** **discussion paper dated 2026-11-02 seeking views on a
  registry of material AI agents** — the most agent-specific instrument found in
  any region this pass, and the one a studio should watch.
- Commentary is consistent that APAC has **no unified framework** and that
  financial regulators (MAS, APRA, RBI, FSA, FSC, HKMA) run **ahead of general
  AI regulation**.

**Code placed in APAC by evidence:** **`Nishit-Fin/equity-settlement-recon`**
(MIT, 1 ★, created 2026-12-01) — three-way trade reconciliation for **NSE equity
trades under T+1**. Placed by its description naming NSE, **not by an owner
handle**. It is one star and one commit, and it is still the only regionally
attributable purpose-built settlement repo on the plane.

🔴 **Measured contamination, not an absence:** `nsdl OR cdsl in:name,description`
returns **709** results dominated by unrelated projects, so the Indian depository
acronyms **cannot be used as a census channel**. `nse settlement in:name,
description` returns **8**, of which one is on-plane.

**Opportunity:** APAC repeats the position this KB has recorded before and it
remains the strongest of the four — **real, dated, enforceable obligations with
almost nothing off-the-shelf to meet them.** The HKMA agent registry is the
specific hook: a bank that must register and describe its material AI agents
needs an **inventory and evidence pipeline**, which is a build, not a licence.


#### Pass 40 (2026-12-15) — retail insurance claims

**APAC wins this plane on code, and it is not close.**

- **`anandapurva55/agentic-claims-adjudication-aws`** — **285 ★, MIT, pushed
  2026-12-14**. Multi-agent **motor** claims adjudication. **This single repo is
  71.8 % of the agentic mass on the plane and the largest purpose-built on-plane
  asset in any region.**
- **`kishorjakkula/LatticePolicy`** — 13 ★, **Apache-2.0**, pushed **2026-12-14**.
  **The only maintained permissive policy-administration substrate located
  anywhere this pass.**
- **`DandiMahendris/Auto-Insurance-Fraud-Detection`** (26 ★) and
  `intrepidkarthi/Insurance_Fraud_Detection` (5 ★, MIT) — motor fraud modelling.
- Health-adjacent and therefore **excluded from the plane count by the sealed
  definition, but noted**: `DhananjayBhosale/Indian-Health-Insurance-Claim-Help`
  (65 ★, MIT), a reimbursement-claim helper.

⇒ **The two freshest and most consequential on-plane repos in the world were
both pushed on 2026-12-14 and both come from this region.** Pattern 40.1 is, in
practice, an APAC-origin stack.

**Adoption — the most advanced operational numbers of the four regions.**

- **Singapore: 98 % of claims auto-assessed, ~60 % with no human intervention
  and paid within 24 hours** (KPMG, 2026). **This is the highest straight-through
  claims figure in this KB for any region or line.** MAS has **finalised AI risk
  management guidelines and published an industry toolkit.**
- **Japan: Tokio Marine with Tractable on auto claims**, cutting claims
  determination from **2–3 weeks to days**. Japan, Singapore and South Korea are
  described as the regional frontier.
- **India: early-stage but accelerating**; agentic fraud flagging against
  hospital records and prior-claim patterns. **No IRDAI AI rule located** — the
  only IRDAI item found was an undetailed headline on structural reforms.
  **Declared as a measured gap in the regulatory layer, not an absence of
  activity**, and note the contrast: **India supplies the plane's two leading
  repos while having the least legible AI rule for them.**
- **Australia: APRA has warned insurers that AI governance is not keeping pace
  with the scale and speed of adoption** — the sharpest supervisory language of
  any region this pass.
- **Region-wide: no unified AI regulation across Asia-Pacific** (August 2026),
  and fragmented data plus varied regulation, **not model capability**, are named
  by analysts as the binding constraint.

🥇 **The APAC opening is productisation of what already exists here.** The
substrate, the straight-through benchmark (Singapore's 98 %) and the fastest
delivery timelines are all in this region, **but the two leading repos are a
personal-account monorepo and a 13 ★ framework** — neither is a supported
product. ⇒ **Hardening `agentic-claims-adjudication-aws` and `LatticePolicy`
into a supported offer is the clearest single engagement identified this pass,
and the MIT/Apache-2.0 pair makes it commercially clean.**

🔴 **Caveat on the 98 %:** it is a **vendor-consultancy figure (KPMG)** with no
sample frame given. **EMEA's EIOPA survey is the only four-region source on this
plane that states its own sample**, and the monoculture-of-evidence problem
recorded for `legal` reproduces here.

#### Pass 41 (2026-12-18) — mortgage AI: supervisors moved in 2026, mortgages specifically did not, and the "empty" verdict was finally measured in CJK

**Regulatory posture: genuine 2026 movement on AI in financial services, with
NOTHING mortgage-specific found.**

- **Singapore — the most concrete:** MAS published **Guidelines on Artificial
  Intelligence Risk Management** for financial institutions on **2026-10-07**,
  and required key institutions to run **AI-assisted red teaming** on critical
  internet-facing systems from **2026-07-01**.
- **Hong Kong:** supervisory expectations for AI in financial institutions set
  alongside Singapore's during 2026.
- **Japan:** the **second AI Basic Plan** addresses agentic AI expansion through
  design safeguards, AI literacy and AI sovereignty. The lending example found
  was a regional bank using AI across **corporate** lending — **not mortgages**.
- **Australia:** national AI standards announced; **APRA** has called on banks,
  insurers and superannuation trustees to strengthen **board and senior
  management oversight** of AI risk.
- **India:** tightening cross-border data rules, which per NTT DATA could force
  banks to run AI **country by country** — a material architecture constraint for
  any pan-APAC mortgage build.

🔴 **Informed gap, stated explicitly rather than left as silence: NO
mortgage-specific or housing-finance-specific AI regulation surfaced anywhere in
APAC.** The duty reaching mortgage lending here is **general** AI risk management
plus data localisation, not a housing rule.

🥇 **Supply side — the zero is now a MEASUREMENT, and the instrument that
previously produced it was broken.** `in:name` returns **0 for every CJK term
including the positive controls** (`教程` → 0, `微信` → 0), so prior CJK-based
"APAC is empty" findings were **non-measurements**. Without the qualifier the
channel works (`教程` → 41,564; `微信` → 90,876), and the plane measures:

| Market | Term | Results | Head |
|---|---|---|---|
| Japan | `住宅ローン` | 71 | 7 ★ — GPL-3.0 scraper for mortgage-forecast PDFs |
| Korea | `주택담보대출` | 11 | **4 ★ — `digitalwooribank/API_Loan_House_Mortgage`, a BANK-published API, dead since 2021-04-21** |
| China | `房贷` | 347 | Head ranks contaminated by large unrelated repos; best on-plane hit is a 2022 **essay** |

⇒ **APAC on-plane ≈ 15 ★ of material. Thin — but thin by measurement.** 📌 **The
one institutionally-owned artefact in APAC is a bank's, and it is five years
dead: weak corroboration for H-G and it is recorded as weak.**



#### Pass 42 (2026-12-19) — filing: Korea has the best-served non-US filing register in the world, and the reason is one API key

**Plane: statutory structured filing.** Sealed envelope `7753aa4539a4`.
**Substrate measured: Korea 1,259 ★ / 8 repos · India 5 ★ / 2 repos ·
China 0 · Japan excluded by the seal (EDINET is already measured in this KB at
41 word-boundary hits).**

🥇🥇 **Korea is the headline, and it inverts the usual regional assumption.**
The Financial Supervisory Service publishes **OpenDART, a keyed query API with
83 endpoints**, and the open tier around it is the largest non-US filing tier
measured anywhere:

| Repo | ★ | Licence | Pushed | What it is |
|---|---|---|---|---|
| [`FinanceData/OpenDartReader`](https://github.com/FinanceData/OpenDartReader) | **483** | MIT | 2026-12-08 | The reference reader |
| [`josw123/dart-fss`](https://github.com/josw123/dart-fss) | **380** | MIT | 2026-11-09 | The other mature client |
| [`eddmpython/dartlab`](https://github.com/eddmpython/dartlab) | **233** | Apache-2.0 | 2026-12-12 | 🥇 **Korean DART *and* SEC EDGAR in one schema — the only cross-register library on the plane** |
| [`chrisryugj/korean-dart-mcp`](https://github.com/chrisryugj/korean-dart-mcp) | **133** | MIT | 2026-10-26 | 83 endpoints behind 15 MCP tools, plus HWP/PDF → Markdown |
| [`YoungsoonLee/korea-data-mcp`](https://github.com/YoungsoonLee/korea-data-mcp) | 10 | Apache-2.0 | 2026-11-19 | Filings **plus statutes and court rulings** — crosses into the legal plane |
| [`na77tech-creator/aikstockdata`](https://github.com/na77tech-creator/aikstockdata) | 6 | MIT | 2026-09-22 | Disclosures **with receipt time** + post-filing price paths |
| [`nKiNk/openKINDart`](https://github.com/nKiNk/openKINDart) | 5 | Apache-2.0 | **2026-12-16** | 🥇 **The only maintained FILER-SIDE agent on the entire plane**: writes DART `.dsd` / KIND `.ksd` files and validates the statements |

⚠️ **Korea's FSS, the KRX and KIND own NO GitHub organisation** (`org:fss-kr`,
`org:krx-kr`, `org:kind-krx` all resolve to nothing). **Every component above is
third-party: there is no upstream to escalate to.** The regulator publishes a
**service**, not code — and that turns out to be enough.

**India is a measured thin, not a blank.** The only maintained artefact is
[`ShantanuAnant/nse-xbrl`](https://github.com/ShantanuAnant/nse-xbrl) (MIT, 5 ★,
NSE Integrated Filing only) plus `bhupendra05/mca-lookup` (0 ★, no licence,
*"MCA21 company search, CIN parser & XBRL financials … no API key needed"* —
**and the absence of an API key is the point: it works by scraping, because
MCA21 exposes no open API**). **`org:mca-gov-in` does not exist.**
⚠️ **`MCA` is unusable as a search key: `mca in:name` = 35,970 with 0 of the top
5 on-plane** (Minecraft tooling, `mCaptcha`, `mcat`, `mcap`). **Use `MCA21`.**

**China: searched and empty, with a control.** `CSRC 披露` = **0** on-plane;
positive control `披露` = **431**, so the channel is live and the zero is a
measurement, not blindness (pass 41 defect 2's standing rule). **The fleet has
declared China an unreached gap for eleven consecutive passes on most planes;
on this one it is reached and genuinely empty.**

**Opportunity, concretely.** (1) 🥇 **A Korea engagement is better supplied than
an EU one** — four permissive libraries over 130 ★, a cross-register join
(`dartlab`) that lets Korea and US analytics share a layer, and the only
filer-side agent in existence. (2) **India is the clearest greenfield on the
plane with an actual obligation behind it** — 1.5 bn people, a mandatory XBRL
regime, and five stars of open substrate. (3) **The absence of a regulator org
is a maintenance risk to price in, not a blocker.**

⚠️ **Sourcing, as reported.** **South Korea enacted a comprehensive, legally
binding AI statute in January 2026** — described as the region's first.
**Singapore's MAS requires AI-assisted red teaming on critical internet-facing
systems from 2026-07-01** (Deloitte Q3 2026 update). **APRA (Australia)** urged
boards to strengthen AI-risk oversight (Deloitte Q2 2026). The **Philippines**
has a proposed AI Regulation Act creating a National AI Commission.
**ComplyAdvantage: 54 % of APAC firms have a fully established AI assurance
programme against 59 % globally.** FNZ/ThoughtLab rate APAC the most mature
region for AI in wealth and asset management. **All secondary — consultancy and
vendor reporting; no primary regulatory text was read.**

#### Pass 43 (2026-12-19) — missed deadlines: three repositories, five stars, and the richest filing register in the world has nothing on its own penalties

**Plane: the late-filing penalty, the extension, the cure.** Sealed envelope
`90d67f64ac90`. **APAC holds 3 of the plane's 42 repositories and 5 of its
249 stars — the thinnest region measured.**

- [`86hc-compliance/awesome-hong-kong-corporate-compliance`](https://github.com/86hc-compliance/awesome-hong-kong-corporate-compliance)
  — **5 ★, MIT (1,100 → 1,020 B / `fe2a9817987f`), 2026-10-18.** A curated
  **statutory filing calendar** and due-diligence guide for Hong Kong companies.
  **The APAC head of this plane is a checklist.**
- [`Sreenivas-Sadhu-Prabhakara/roc-mca-llp-filing-deadline-penalty`](https://github.com/Sreenivas-Sadhu-Prabhakara/roc-mca-llp-filing-deadline-penalty)
  — **0 ★, MIT (1,079 → 1,020 B), pushed 2026-12-18 — the day before this pass.**
  India's MCA filing calendar **with penalties**: AOC-4, MGT-7, DIR-3 KYC, DPT-3,
  LLP forms. 📌 **A 0 ★ repository pushed yesterday is the global state of the
  art for "which filings do I owe and what does each one cost me late."**
  🔴 **And `search/repositories` cannot find it:** the query
  `MCA ROC filing due date India AOC-4 MGT-7` — naming four of its own forms —
  returns **`total_count: 0`**. Found under `late filing penalty`. The documented
  false-negative defect, reproduced.
- [`CrmLeaf/epfo-penalty-calculator`](https://github.com/CrmLeaf/epfo-penalty-calculator)
  — **0 ★, MIT (1,064 → 1,020 B), 2026-08-14.** Interest under **s.7Q** and
  damages under **s.14B** on delayed provident-fund deposits. **The only true
  penalty CALCULATOR with a verified permissive licence on the entire plane**,
  and nobody has starred it.

🔴 **Korea: searched and empty.** Pass 42 established that **DART is the
best-served non-US filing register in the world** — `OpenDartReader` 483 ★,
`dart-fss` 380 ★, `dartlab` 233 ★. **On the consequence side there is nothing:**
`DART 공시 기한` returns **`total_count: 0`**. 🥇 **The sharpest contrast on this
plane: the same register, the same filers, the same language — 1,096 ★ for
reading what was filed and ZERO for what happens when it is filed late.** This is
`3043-R1` in its cleanest form: *what was filed* is a question many people ask
about many companies; *my own penalty* is a question one filer asks about itself.

🔴 **Japan, China and Singapore: searched and no artefact found** in classes
B, C, D or E. Declared gaps, not inferences.

**Adoption and regulation re-measured this pass (secondary; see `intel/trends.md` §38):**
**Korea has the region's first comprehensive binding AI statute** — the **Basic
Act on the Development of Artificial Intelligence and the Establishment of a
Trust Base**, risk-based, in force **January 2026** — and **still no
agentic-specific rules for financial institutions.** **Singapore**: MAS
continues deliberate regulatory gradualism on principles-based rules, and
**from 1 July 2026 requires key institutions to run AI-assisted red-teaming on
critical internet-facing systems** — a dated, concrete, buildable obligation and
the sharpest APAC engagement hook in this KB. **KPMG reports 92 % of Singapore
financial institutions using AI for KYC/AML**, and DBS, OCBC and UOB are the
named deep adopters. A September 2026 regional study finds a **widening gap
between AI reliance and the ability to evidence what AI did** — the AgentOps
deficit of §4 arriving as a measurement. 🔴 **India's AI-specific financial rules
were searched and the sources are thin — recorded as a gap rather than
summarised.** `dart.fss.or.kr` returned `connect_rejected, HTTP 403`.

**Opportunity, stated concretely.** APAC is where the **asymmetry between reading
a register and owing it** is most extreme and therefore most tractable: the Korean
reader ecosystem (1,096 ★, MIT) is mature and **a deadline-and-penalty layer on
top of it does not exist in any language.** For an Indian engagement, the MCA
calendar repository pushed 2026-12-18 is a genuine starting point — MIT,
current, and the only one — and the EPFO calculator shows the arithmetic pattern
for statutory interest plus damages. ⚠️ Constraint: both are one-author
repositories with no stars, so treat them as **specifications with working code
attached**, not as dependencies.


#### Pass 44 (2026-12-23) — the write path: APAC owns the ONLY recurring-mandate tier in open source, it is entirely Indian, and five of its seven artefacts exist to handle FAILURE

> Plane: **payment initiation**. Sealed envelope `bbaf5ac80a54`. ⚠️ **Legal and
> volume statements secondary-grade** — `npci.org.in` returned
> `connect_rejected, HTTP 403` and **no NPCI publication was read**. Code facts
> first-hand.

**The scheme, as reported.** **UPI AutoPay** is India's recurring-mandate
instrument, and the reported volumes are the largest numbers on this plane
anywhere in the world:

| Period | Top-10 banks, UPI e-mandate transactions | Year-earlier | Multiple |
|---|---|---|---|
| **July 2026** | **~1.80 bn** | 585 mn | **~3.1×** |
| May 2026 | ~1.60 bn | 577 mn | ~2.8× |
| November 2025 | ~926 mn | 530.5 mn (Nov 2024) | ~1.7× |

🔴 **And one report states that around 70 % FAIL**, predominantly because funds
are not present at the instant the mandate fires. Regulators are reported to
have asked NPCI to examine complaints about **incorrect or unauthorised
deductions** and **difficulty cancelling** recurring mandates. ⚠️ All figures are
secondary coverage of NPCI data; the primary host is refused here.

**Two reported scheme developments, both unlaunched:**
1. **Mandate PORTABILITY** — moving an eligible mandate between UPI apps without
   cancelling and recreating it, extended also to **merchant-side** portability
   between payment service providers. **No launch date; eligibility criteria
   unspecified.**
2. **A unified e-mandate DASHBOARD** — a centralised API letting every
   third-party UPI app display a user's entire list of active mandates in one
   place. 🥇 **This is the same object the EU's PSR is reported to require of
   PISPs, reached independently** — see the Global / cross-region section.

🥇🥇🥇 **THE OPEN TIER TRACKS THE SCHEME EXACTLY, AND IT IS THE ONLY CLASS-D
TIER ON EARTH.** The sealed envelope declared `44-P3` a **losable line**: that the
recurring write would be barer than the one-off write by ≥ 10 repositories, with
a floor that **the line is lost outright if class D reaches 5**. **It reached
seven. The line is lost** — and **the envelope expected the loss to come from UK
commercial VRP, which went live 2026-06-02 and whose open tier is nine
repositories with zero on plane.** The loss came from India.

| Repo | ★ | Licence (BY BYTES) | Created | What it does |
|---|---|---|---|---|
| `wangshen233/upi-zero-link` | **73** | **MIT**, 1,083 → cut **1,020 / `fe2a9817987f`** ✓ | 2026 | ₹0 AutoPay **mandate link extractor, protocol-level, no browser** |
| `Exohubb/mandateops` | 1 | **MIT**, 1,080 → cut **1,020** ✓ | 2026-09 | *"AI-assisted UPI AutoPay **Mandate Retry Sequencer**"* |
| `AyishikD/PayP` | 1 | 🔴 **GPL-3.0**, 35,149 → cut **34,042 / `ebd05ddbbfe1`** | 2026-10 | Transfers, **AutoPay mandates**, row-locked balances |
| `Kiran460309/ai-revenue-recovery` | 1 | 🔴 **NO LICENCE FILE** (`ls-tree`: 8) | 2026-12 | *"Autonomous, Policy-Bounded Recurring Billing Recovery Engine for India's 850M+ UPI AutoPay"* |
| `shraddha-1210/avirata` | 1 | 🔴 **NO LICENCE FILE** (`ls-tree`: 20) | 2026-09 | *"**Silent Mandate Death** Recovery Agent"* |
| `AdityaWagh19/Aegis` | 1 | no badge (bytes unread) | 2026-09 | Recovery for **failed Razorpay UPI AutoPay** mandates |
| `Yashvbhasme/AutoPaise` | 0 | no badge (bytes unread) | 2026-06 | AutoPay Mandate Management Platform |

📌 **FIVE OF THE SEVEN EXIST TO HANDLE A MANDATE THAT ALREADY FAILED, AND FOUR OF
THOSE FIVE CALL THEMSELVES AGENTS.** ⇒ **The world's only open recurring-write
tier is not an initiation tier. It is a failure-recovery tier** — which is
precisely what a 3× volume increase against a ~70 % failure rate would produce.
**The market did not need code to start a mandate (the bank app does that); it
needed code to rescue one.**

🔴 **The licence picture is poor and is stated rather than smoothed: 2 of 7 clean
MIT, 1 GPL-3.0, 2 with no licence file at all, 2 unread.** Six of seven were
created **September–December 2026**. **Globant should read this tier as a demand
signal, not as dependable substrate** — the only two rows safe to build on are
`upi-zero-link` and `mandateops`.

**Regulation of AI itself, as reported, unchanged in kind from pass 43:**
South Korea's **Basic Act on AI** (January 2026) is described as the region's
first comprehensive legally binding AI statute; **MAS** will require key
financial institutions to run **AI-assisted red teaming** on critical
internet-facing systems **from 2026-07-01**; **Hong Kong** has issued a
discussion paper on **agentic AI governance in banking** and **Taiwan's FSC** ran
a 30-day consultation on secure agentic AI use; the **Philippines** has a
proposed AI Regulation Act creating a National AI Commission. **Little explicit
private-sector regulation targets agentic AI directly in major APAC markets.**
Adoption: FNZ/ThoughtLab put APAC as the most mature region for AI in wealth and
asset management (generative AI among APAC leaders projected 43 % → 75 % over
three years; **agentic 11 % → 22 %**); **Taiwan's FSC survey of 383 institutions
puts overall adoption at 43 %, with domestic banks at 87 %**; ComplyAdvantage
reports **54 %** of APAC firms with a fully established AI assurance programme
against **59 %** globally. ⚠️ Vendor and consultancy surveys, not comparable
across studies.

**Commercial reading for an APAC engagement.** The sellable artefact is the
**mandate lifecycle**: pre-flight balance checks, retry scheduling against the
scheme's rules, revocation, and an audit trail that answers the regulator's two
named complaints (unauthorised deduction, failure to cancel). **Seven teams built
a piece of this in four months and none of them built it on a licence a client
can take.** That is a build-not-fork engagement, and the reason is in the licence
column, not the star column.

#### Pass 45 (2026-12-23) — revocation: the only region with real mandate CODE, and a consent-manager contradiction nobody has resolved

**India.** The RBI's Account Aggregator framework (Master Direction —
NBFC-AA Directions) is consent-based by construction, and the **DPDP Act** now
sits on top of it. 🥇 **The contradiction, reported June 2026: India has two
statutory consent intermediaries with different masters** — the RBI's *Account
Aggregator* and the DPDP Rules' *Consent Manager*. Whose revocation binds, and
whether one revocation reaches the other, is **unresolved in the sources read**.
For a studio this is not academic: it decides whether one API call or two
discharges a withdrawal.

🥇🥇 **APAC is the only region on this plane with purpose-built code that has
users.** UPI AutoPay mandates carry the head of the entire global plane:
`wangshen233/upi-zero-link` (**MIT**, 1,083 B, **73 ★**), plus
`Exohubb/mandateops` (**MIT**, 1 ★) and a cluster of five further UPI AutoPay
mandate repositories — **every one of which has NO licence file at any root
spelling** (enumerated with `ls-tree`): `avirata`, `AutoPaise`, `autopay-exit`,
`ai-revenue-recovery`, `Aegis`. 🔴 **Real code, zero adoptability.**

**Australia.** The CDR is expanding to **non-bank lending**, and the sources
disagree on when: Treasury material says *operational by mid-2026*, a March 2026
law review says *from November 2026*. **Recorded as disputed, not averaged.** A
February 2026 academic critique finds the Australian model constrained by **rigid
consent mechanisms**, complex accreditation and compliance cost — i.e. the
complaint is about the consent machinery itself, which is this plane.

🔴 **Declared gap, not silence:** no 2026 primary text on **revocation mechanics**
was located for either India or Australia. The RBI's current AA directions and
Australia's Consumer Data Standards (which do specify withdrawal) were **not read**
— they are the cheapest closure available next pass.

**Opportunity.** India is the only market where a revocation product has an
installed base to attach to (UPI AutoPay). The sellable artefact is **the
cancellation journey the five existing repos do not build** — they all chase
*failed* mandates for the merchant; none cancels one for the payer.

#### Pass 46 (2026-12-24) — delegation: the region that built a WORKING GROUP instead of a rule, and the only region with its own open tier

**Regulatory posture on this plane: the most self-aware, and deliberately
pre-normative.**

- 🥇🥇 **The Emerging Payments Association Asia launched an AI & Agentic Payments
  Working Group with HSBC as a founding member** — reported as **APAC's first**,
  created specifically to address *the legal ambiguity created when autonomous
  software initiates financial transactions*. 🔑 **It is chartered to produce
  shared standards, not binding rules, so it does not settle who bears
  liability — it is the formal admission that nobody knows.**
- **MAS has NOT created a separate regulatory category for AI-initiated
  payments.** 🔵 **And a correction to this KB's own APAC record:**
  `market.md` recorded *"Singapore / MAS issued Guidelines on AI Risk Management
  on 7 October 2026"*. Sources this pass report the guidelines **take effect
  7 October 2027**, with MAS intending to **consult the industry in 2027 on
  further guidance for agentic AI specifically**. **Issuance and effect are
  different events and this KB had conflated them.** ⚠️ Secondary sources, not
  the MAS text (host not reached) — **`3046-G6`**.
- **Agents are already transacting here.** The **first authenticated agentic
  transaction in Southeast Asia** is reported in Singapore, **March 2026**;
  **DBS announced an agentic payments pilot with Visa in February**; Global
  Payments reports **three of the top five agentic-commerce adopting countries
  are APAC**. ⚠️ Vendor and press material — directional.
- **India:** the search returned **no agentic-payments liability rule for India at
  all** — only volume (UPI ≈ **15 bn transactions/month**). 🔴 **Written down as a
  gap, not as coverage: `3046-G7`.** This matters because pass 44 and pass 45 both
  measured India as holding **the only recurring-mandate open tier on earth**, so
  the region with the deepest implementation has the thinnest liability rule.

🥇 **APAC is the only region with purpose-built open artefacts of its own on this
plane**, both permissive and both small: `Adwaith-R-Nair/Praman` (16 ★, **MIT
1,070 B `4b48b7548576`**) — a control plane for agent payments on **PayPal and
Razorpay** with signed mandates and a deterministic policy engine — and
`Soham109/sutra` (9 ★, MIT), the **Group Mandate Protocol** for multi-**principal**
group payments. ⇒ **The region builds the mandate; it does not build the
allocation. Same shape as every other region.**

#### Pass 47 (2026-12-24) — the region that deliberately kept software OUT of product liability

**Regulatory posture on this plane: the opposite choice to EMEA's, made
knowingly.**

- 🥇 **China** limits product liability to **AI embedded in PHYSICAL products**,
  while adjusting *how defectiveness is assessed* to account for models that
  change after release. ⇒ **It is not a gap, it is a different answer:** China
  moved the defect test and left the product definition alone, where the EU moved
  the product definition and added presumptions.
- **Japan** — the **Consumer Affairs Agency has conducted research and hearings
  on the PLD's implications for Japan's own Product Liability Act.** Research
  only; **no legislation has changed.** Japan is watching the EU and has not
  followed.
- **Australia** — a **2025 government review found no evidence to recommend
  significant amendments** to consumer and product safety law for AI risks. An
  explicit decision not to act.
- **UK/Commonwealth comparison** is in the EMEA block: English law likewise does
  not treat standalone software as a product. ⇒ **The common-law jurisdictions
  cluster together against the EU on this question.**

🔴 **GAPS WRITTEN DOWN RATHER THAN LEFT AS SILENCE — `3047-G5`.** **Korea and
Singapore returned NOTHING on product liability for software**, despite both
being this KB's strongest APAC jurisdictions on AI governance generally (Korea's
Basic Act on AI, in force January 2026; MAS's Guidelines on AI Risk Management,
issued 7 October 2026, effective 7 October 2027). **Two jurisdictions with
comprehensive AI statutes and no measured position on whether software is a
product.** That is a real hole, not an absence of interest.

**Opportunity — APAC.** The commercial fact is **divergence from EMEA, not
absence**. A bank shipping one model into the EU and APAC gets strict liability
plus presumptions in one and, in China, a *modified defect test* in the other.
⇒ The engagement is a **comparative defect-assessment matrix**, not a compliance
programme: the same model artefact, scored under two different definitions of
defective. APAC is also where the cheapest closure sits — Korea and Singapore are
one targeted search each.

#### Pass 48 (2026-12-24) — the region that regulates the agent and says nothing about the record, declared as a measured gap

**Searched and not found: no APAC instrument was located that remits an AI
system's logs to financial record-keeping law.** This is written down rather
than left silent, because an informed gap and an unexamined region look
identical in a file.

What APAC *does* have is the densest agentic-AI supervisory activity in the
world — all of it about **governance and testing**, none of it about
**retention**:

- **South Korea** introduced the region's first comprehensive, **legally binding
  AI statute** in **January 2026**. (`legal` p50 measured its predecessor
  decree's art. 26(1) at a **5-year** documentation period — unconditional, and
  written over *documentation*, not machine logs.)
- **Singapore — MAS** required key financial institutions to carry out
  **AI-assisted red teaming** on critical internet-facing systems from
  **1 July 2026**.
- **Hong Kong** issued a **Discussion Paper on Agentic AI Governance in the
  Banking Sector**.
- **Taiwan — FSC** ran a **30-day consultation** on secure use of agentic AI by
  financial institutions. Its own survey puts AI adoption at **43 %** overall,
  with **76 %** of AI-using firms on generative AI.
- **Philippines** — a proposed **Artificial Intelligence Regulation Act** would
  create a National AI Commission and **mandate system registration**. 🔑 A
  registration mandate is the APAC instrument closest to creating a retained
  artefact, and it is **still a bill**.

**Adoption is the region's strength and it is uneven.** FNZ/ThoughtLab, surveying
**155 APAC firms**, find Asia-Pacific the **most mature region for AI adoption
in wealth and asset management**: among APAC leaders generative AI is expected to
go from **43 % to 75 %** over three years and agentic AI from **11 % to 22 %**.
Advanced markets — **China, Singapore** — lead; the spread across the region is
wide. ComplyAdvantage reports only **54 %** of APAC firms have a fully
established AI assurance programme.

🔑 **The asymmetry that matters for a studio.** APAC supervises the *behaviour*
of an agent (red teaming, governance papers, registration) while EMEA supervises
its *paper trail*. A client operating in both **cannot reuse one programme for
the other**: an MAS red-teaming report is not art. 19 evidence, and a five-year
MiFID retention schedule satisfies no MAS testing obligation.

⚠️ **Not measured:** whether Korea's January 2026 statute contains a
financial-sector carve-out of the art. 19(2) kind. `law.go.kr` has been
unreachable to this fleet since `legal` pass 47 (`2047-G5`), and **every
non-GitHub host was blocked this session.** Carried forward as an open gap.


### LATAM

**Regulatory posture: thin on AI-specific finance rules, strong on payment rails.**

- **Brazil:** as of March 2026 there is still **no fully enacted
  finance-specific AI statute**. AI in finance is governed by general data
  protection law plus sectoral financial rules. Brazil has embedded
  **"explainable AI" principles into its Open Finance framework** — the most
  concrete AI hook in the region. One source notes the Banco Central, though a
  leader in AI oversight, faces resource gaps in auditing complex models.
- **Peru reportedly has the first AI rule in force for banking in the region** —
  Supreme Decree 115-2025-PCM, effective **22 January 2026**.
- **Argentina** has enforced a central bank communication on AI since 2023.
- **Mexico:** sources conflict. Counsel opinion says there is no AI-specific
  statute or binding framework for financial institutions or fintechs; a
  promotional blog claims the 2025 Fintech Law amendments were a watershed for AI
  regulation. Weight the counsel view. Separately, the 2018 Fintech Law's
  sandbox registry has received **9 applications**, of which 5 were rejected and
  4 withdrawn — **none approved**.
- **Rails:** Pix processed **3.09 billion** person-to-business transactions in
  March 2026 alone. Colombia's **Bre-B** is advancing as a local Pix equivalent,
  but **Pix and Bre-B are not interoperable** — payments cannot move between them.
- Adoption: one vendor-cited outlook claims 77% AI adoption among Mexican
  fintechs with 80% bank partnership rates. Treat with caution.

- **Named players (new 2026-11-21, closing a gap this file logged):** in Brazil,
  **Itaú** and **Bradesco** are pushing into embedded finance and API-driven
  distribution; in Mexico, **BBVA** and **CitiBanamex** have been explicit about
  large-scale transformation programmes.
- **A concrete Mexican regulatory precedent:** in **May 2026 the CNBV authorised
  FIDUZ as an Independent Investment Advisor with an AI-based business model**,
  accompanied by a governance manual. This matters more than the absence of a
  statute: it is a supervisor approving an AI-native business model and telling
  you, through the manual it accepted, what governance evidence it wants. The
  CNBV has approved roughly **50 fintech licences** out of hundreds of
  applications, and **Fintech Law 2.0** was reported due for update by October
  2026 (status unconfirmed — verify before citing).
- **Brazil's supervisory expectations are concrete even without an AI statute:**
  the **BCB** is described as among the most prescriptive regulators in the
  region, expecting a written model-risk framework, **explainability on credit
  and fraud decisions**, documented human oversight and quarterly monitoring
  reports. Brazil also launched **credit portability via Open Finance in
  February 2026**, letting consumers move debt between institutions fully
  digitally.
- **Brazil's AI bill status:** PL 2.338/2023 passed the Senate and sits in the
  Chamber; LATAM broadly follows the EU model and Brazil and Mexico have adopted
  the OECD AI Principles — so **EU compliance work transfers to the region**,
  and that transferability is itself sellable.
- **Fraud is the live, funded pain.** One vendor report puts **account-takeover
  incidents up 324% in early 2026 in Mexico**, attributed to generative AI
  tooling. The figure is vendor-sourced and unverified, but the direction is
  corroborated across LATAM fraud coverage.

#### Agentic payments are already live in LATAM — and the region chose the safe shape (2026-11-22)

The most commercially relevant LATAM finding this pass is not regulatory.

- **Mastercard is reported to have completed agent-initiated payments with 17
  banks and processors in the region in March 2026.** Vendor-adjacent reporting,
  not a primary source, and recorded as such — but if even directionally right
  it means agentic payment is in production in LATAM while EMEA and North
  America are still writing rules about it.
- **The design pattern the region settled on is per-payment human confirmation.**
  Open-banking initiators **Iniciador** and **Bipa** in Brazil and **Fintoc** in
  Mexico are reported to require the person to confirm **each** payment with
  biometrics or inside their own banking app. The agent assembles the payment;
  the human releases it.

**Three sources, three continents, one answer.** That LATAM pattern is the same
boundary as the BoE/FCA measurement that **~2%** of UK firms let agents run with
broad autonomy, and the same as OSFI's July 2026 bulletin asking for approval
checkpoints before high-impact actions. The market, the supervisors and the
engineers have independently converged on *agent proposes, human releases*. A
pitch that promises autonomous payment execution is arguing against all three.

**Regulatory status, updated:**

- **Brazil:** the BCB's head of regulation is reported to have said there will
  be **no formal central-bank AI rules before the end of 2026**. That is
  consistent with everything this file already records and it is useful
  negatively: in Brazil the binding surface remains the Open Finance
  explainability requirement and the BCB's model-risk expectations, not a
  forthcoming AI rulebook.
- **Chile — sources conflict and the conflict is left visible.** One LATAM
  technology newsletter refers to a general risk-tiered AI law approved in
  October 2025; a law-firm outlook states that Chilean law provides **no
  comprehensive statutory regime specifically addressing AI in financial
  services**. Weight the counsel view, as this file did for Mexico. What is not
  in dispute: the **Fintech Law and the CMF's NCG 514** are in force, and one
  assessment is that Chile now has **more regulation in place than capacity to
  implement it** — which is itself a market signal for delivery help.
- **Adoption, secondary:** Finnovista's Fintech Radar 2026 is cited for **77% of
  Mexican fintechs using AI** — the same figure this file already flagged as
  vendor-cited, now attributed to a named study. A Febraban/Deloitte survey is
  reported to put **generative AI as a priority for 84% of Brazilian banks**,
  with sector technology budgets up 8% year on year. Both are second-hand.

**Opportunity:** three distinct ones. (1) Brazil's explainable-AI requirement
inside Open Finance plus the BCB's explainability expectation on credit **and
fraud** decisions is a compliance surface that already exists and already binds
— unlike most of the region. (2) The Pix/Bre-B interoperability gap is an
integration problem, and agentic reconciliation across non-interoperable rails
is a concrete, unglamorous, fundable build. (3) **Fraud, not advisory, is where
LATAM budget is moving**, and it is the one place where a permissive open source
gap is verified open by function (see `repos/foundations.md`) — so it is build
work rather than integration work.

**LATAM is now the best-tooled region in this KB, which inverts the usual
picture.** `bacen/pix-api` is an official central-bank OpenAPI spec with 3,010
stars; `OpenFin8/openfin8-br` implements consent, Pix initiation and Pix
Automático on the FAPI-BR profile; `ciro-maciel/awesome-open-finance-brasil`
indexes the whole BCB regulatory corpus under CC0. Nothing equivalent exists for
EMEA's PSD2 at official-source level. Details and licence caveats in
`verticals/solutions.md`.

#### Pass 4 (2026-11-22) — the rail underneath Pix

**This KB's LATAM coverage has been Pix-shaped for four passes, and Pix is not
where a corporate client's reconciliation pain lives.** Brazilian collections
and payables still move on **CNAB 240/400 remessa and retorno files** and on
**boletos**, and that ecosystem is permissive, mature and has the highest
traction of any LATAM asset found in any pass of this KB:
`eduardokum/laravel-boleto` (MIT, 629 stars, **434 forks**),
`openboleto/OpenCnabPHP` (MIT, 214 stars, reads *and* writes CNAB 240/400). In
Mexico, `Angle/sat-cfdi` (MIT) validates **CFDI 4.0** against SAT rules.

Full table in `verticals/solutions.md`. The engagement shape this implies:
**AR/AP reconciliation against CNAB returns and CFDI matching**, not another Pix
integration. It is the back-office plane the CCAF survey says is four of the top
five use cases, placed in the region.

**The transferable rule, confirmed from the legal KB in the opposite
direction.** That KB found porting a US standard (LEDES) into LATAM was the
wrong work because the regional equivalent is the **national electronic fiscal
invoice**. Here the same rule says: do not assume a LATAM reconciliation build
needs ISO 20022 tooling. It needs CNAB, boleto and CFDI — which already exist
under MIT.

**Adoption and measurement:** Evident launched an **AI maturity index covering
20 major LATAM banks** in July 2026 (transparency, leadership, innovation,
talent) — a public, named-institution scorecard a client can be benchmarked
against, which is rare for the region. A Finnosummit post reports Mexican
adoption rising from 60% (2025) to 77% (2026); **that is a conference blog and
is published here marked as unverified**, consistent with this KB's handling of
vendor figures. UBS names the barriers as infrastructure gaps, implementation
cost, talent retention and regulatory uncertainty.

**Regulatory shape is unchanged from pass 3 and does not need re-verifying:**
decentralised, Pix-centred, no general AI statute in Brazil (PL 2.338/2023
passed the Senate, still in the Chamber) or Mexico. The disinformation pattern
recorded for three consecutive passes in the legal KB — compliance guides
asserting that Brazil and Mexico already have AI laws in force — applies here
too and remains false in both.


#### Pass 5 (2026-11-22) — the region leads on rails and is last on books

**The sharpest regional contrast in this KB, and it reverses the usual
picture.** LATAM has the best payment-rail tooling here — `bacen/pix-api` is a
central bank's own OpenAPI spec at 3,010 stars with no EMEA equivalent, plus
CNAB, boleto and `sat-cfdi`. For the *accounting* file the same company is
obliged to produce, measured this pass with the region's own vocabulary rather
than translated US terms:

| Query | Results | Best available |
|---|---|---|
| `SPED ECD contabil` (Brazil) | 6 | `nfephp-org/sped-ecd` — LGPL-3.0 (187 lines, GitHub reported `NOASSERTION`), 4★, **no commit since 2024-07-01** |
| `contabilidad electronica SAT XML` (Mexico) | 3 | `albertotrece/sat` — GPL-2.0, 19★, **last push 2015** |

One stale copyleft library and one abandoned nine years ago, for mandates that
are **older and more universal than Pix**.

**Do not read this as a build opportunity.** The structural reason is in the
EMEA section above: EN 16931, Peppol and SAF-T are multi-country formats and
attract permissive libraries; SPED and CFDI are single-country, so the
addressable population for a shared library is one market wide and commercial
fiscal-emitter vendors already own it. The realistic shape for a LATAM
engagement is **integrate with the fiscal emitter the client is already
required to use, and put the agent above it** — the same conclusion the legal
KB reached about porting LEDES into LATAM. The format does not transfer; the
semantics do.

**Adoption, secondary sources.** Finnovista's Fintech Radar has Mexico's
fintech AI adoption rising **from 60% in 2025 to 77% in 2026**, the fastest in
the region, with Colombia at 66% in 2025. Evident launched an **AI Index for
Banks in Latin America in July 2026 ranking 20 major regional banks** on
transparency, leadership, innovation and talent — the first regional
benchmark a client can be positioned against, and worth reading directly
before any LATAM banking pitch. UBS frames AI as narrowing the region's
digital gap, with marketing/sales, process automation and threat detection as
the leading use cases.

**Regulatory, consistent with what this file already holds.** Mexico still has
no dedicated AI regulation for financial services; supervisors review model
governance, explainability and bias under existing risk-management and
consumer-protection rules — which matches the CNBV/FIDUZ precedent recorded
above and is the reason that precedent is worth more than a statute would be.
Mexico's **Open Finance secondary rules remain unfinalised, with only open-data
obligations in force as of early 2026** — so an open-finance pitch in Mexico
is a readiness engagement, not a compliance one. Trade coverage notes
stablecoin growth outpacing rulebooks dating to the 2010s.


#### Pass 6 (2026-11-25) — Peru's financial deadline has PASSED, and the region's capital-markets plane is an informed gap

**Peru, and the framing this KB had wrong.** Supreme Decree 115-2025-PCM
approves the regulation of Law 31814 and is reported as making Peru **the first
country in Latin America with a general AI regulation in force**. It
**classifies banking and credit scoring as high risk**, and the reported
deadline for the financial sector was **10 September 2026**.

That is **two and a half months in the past.** Pass 5 of this KB carried Peru
as a forward-looking date (2026-01-22). It is no longer a preparation play.
A Peruvian bank either classified its credit-scoring systems as high-risk and
built the corresponding controls, or it is **non-compliant today**. The
engagement is remediation and evidence, under time pressure, and it should be
sold that way — which is a stronger position than preparation, not a weaker
one.

The secondary-source caveat matters here: the 10 September 2026 financial-sector
deadline comes from a vendor blog. **Verify against the decree before quoting
the date to a client** — but the direction (in force, banking and credit
scoring high-risk) is consistent across sources and with what the legal KB
recorded independently.

**Everywhere else, measured and stated as absence.** This is the region where
"nothing found" is a finding rather than a hole in the research:

| Jurisdiction | Status as reported, 2026 |
|---|---|
| Honduras | **No** legislation or regulatory guidance specifically addressing AI or generative AI in the financial sector |
| Panama | **No** specific regulation directly addressing AI (as of March 2026) |
| Argentina | Technology-neutral, risk-based supervision — **no** AI-specific regulation |
| Mexico | CNBV's capacity outstripped by fintech growth; **no publicly available draft** AI law, and **no bill before Congress or the Senate** |
| Brazil / Chile / Colombia | AI bill, framework and CONPES respectively, all at different speeds — none a financial-sector AI rule in force |

Mexico corroborates pass 5 exactly: no dedicated financial-sector AI
regulation, and open-finance secondary rules still unfinalised. The conclusion
pass 5 drew holds — **a Mexican open-finance pitch is a readiness engagement,
not a compliance one** — and now the AI side reads the same way.

**Adoption and the named players.** Financial services leads AI use in
the region: credit scoring for thin-file customers, real-time fraud
detection, AML and conversational banking. Named at scale: **Nubank, Mercado Pago,
Bancolombia, Itaú, Bradesco**. One vendor source makes a causal argument worth
keeping because it matches pass 5's rails finding — tighter margins forced LATAM
institutions into automation early as the only viable way to scale service.

**Barriers, and they are Globant's actual addressable work.** Regional AI
governance frameworks are described as **emerging and often informal**, and
specialised AI talent is **concentrated in three or four cities**.
Multinationals operating across the region carry cross-border compliance
overhead that single-country players avoid. A region that has adopted AI faster
than it has governed it, with governance expertise scarce and concentrated, is
the clearest possible description of a market for **governance-and-evidence
delivery** — which is the same deliverable the other three regions converge on,
reached here by a fourth distinct route.

**Informed gap — capital markets.** This pass searched the capital-markets
plane and found **no LATAM-placed permissive open source**: no B3 or CVM
reporting library, no regional FIX or trade-reporting tooling, nothing
analogous to `bacen/pix-api` for securities. Pass 5's inversion holds and
deepens: **LATAM leads this KB in payment rails and is last in both statutory
accounting and capital markets.** The explanation is the same one pass 5 gave
for SPED and CFDI — single-country formats have a single-country addressable
developer population — and the realistic shape is likewise the same: integrate
above the incumbent the client is already obliged to use.

**Informed gap — regulators as AI adopters.** Nothing was found this pass on
LATAM financial supervisors' own AI adoption. Globally only about a fifth of
regulators are at advanced adoption and 48% of 130 surveyed are still
exploring; no region-specific LATAM figure surfaced. Recorded as not measured,
not as zero.
#### Pass 7 (2026-11-25) — insurance is the region's thinnest plane, and the gap is honest

**The measurement first, because the conclusion depends on it being a measured
absence rather than an unsearched one.** Searching for LATAM-placed insurance
open source — actuarial, reserving, policy administration, claims — returned
**no permissive, maintained, region-placed asset**. Not one. The actuarial
code is American (`casact`) and Julian/Japanese (`JuliaActuary`,
`lifelib-dev`); the dead consortium core is European (`aposin`); the one
Turkey-placed MCP is EMEA.

> **Stated so a future pass does not re-walk it: LATAM has no region-placed
> insurance open source in this KB, and the search was run with the region's
> own vocabulary and with institutional-org enumeration, not only with
> translated US terms.** If a future pass finds one, the likely owner is a
> supervisor or a professional actuarial institute, not a vendor — that is
> where every other region's insurance code turned out to live.

**Regulation: general frameworks only, in both major markets, and both
confirmed by more than one source.**

| Country | Position as measured | Source quality |
|---|---|---|
| **Brazil** | **No specific, fully enacted AI law for the financial sector** as of March 2026. **PL 2338/2023 remains in Congress.** AI in insurance supervised through general frameworks: **SUSEP** on market conduct and prudential risk, plus **LGPD**. One compliance blog describes the bill's high-risk classification (which would cover insurance) and its penalties **as though already in force — that is wrong, and the blog contradicts the law-firm sources** | Law firm (Latham) + specialist trade; one blog rejected |
| **Mexico** | **No AI-specific law and no binding AI framework for financial institutions or fintechs.** Financial regulation held to be technology-neutral enough to accommodate AI inside existing licences. **CNSF had issued no AI-specific circular for insurers as of May 2026**; the applicable frame is derived by analogy from pre-existing rules (model governance, actuarial validation, methodological documentation) | Law firm (Latham) + 2026 trade article |

**What that means commercially, and it is the same shape this KB found for
Mexican open finance:** a LATAM insurance AI engagement is a **readiness and
evidence** engagement, not a compliance one. There is no deadline to sell
against. The defensible pitch is the one that survives PL 2338 passing: build
the model inventory, the actuarial validation trail and the methodological
documentation **now**, because those are already expected under SUSEP and CNSF
model-governance analogies and they are exactly what a high-risk
classification would later demand. **Compliance-by-anticipation, priced as
risk reduction rather than as obligation.**

**Market position, secondary:** Brazil retains regional insurtech leadership,
Mexico second by volume; investment favours solutions that cut acquisition
cost, sharpen risk selection or automate claims. That ordering — acquisition,
selection, claims — is worth respecting in a pitch, because it is the client's
ordering, not the technologist's.

**The regional inversion, continued from pass 5 and now sharper.** Pass 5
established that LATAM **leads** this KB on payment rails (`bacen/pix-api`,
3,010★, a central bank publishing its own spec) and is **last** on accounting
filing. Insurance extends the same line: the region's public institutions
publish **rails and data**, not **domain code**. Pix exists because a central
bank chose to publish a specification. **No LATAM insurance supervisor has made
the equivalent choice**, and until one does, the plane stays empty regardless
of market size. That is the one sentence to carry into a LATAM insurance
conversation: **the gap is not developer capacity, it is that nobody has
published the artefact to build against.**

#### Pass 8 (2026-11-25) — the region's statistical clients are the freest-licensed assets in this KB, and the central banks have none

**The inversion, continued and sharpened in a third direction.** Pass 5 found
LATAM leading the KB on payment **rails** (`bacen/pix-api`, 3,010★) and last on
**books** (SPED, CFDI tooling thin and stale). Pass 8 adds the statistical
layer, and the region does something no other region in this KB does: its
clients are licensed **more freely than MIT**.

| Publisher | Repo | Licence (verified) | ★ | Push |
|---|---|---|---|---|
| INEGI (Mexico) | https://github.com/Eflores89/inegiR | **CC0** (via `DESCRIPTION`) | 54 | 2026-10-15 |
| Banco de México | https://github.com/Eflores89/banxicoR | **CC0** (via `DESCRIPTION`) | 11 | 2026-10-15 |
| Brazil, official economic data | https://github.com/felipegambettadesouza6-jpg/open-economics | MIT (20 lines) | 2 | 2026-09-12 |
| Banxico CEP (payment receipts) | https://github.com/cuenca-mx/cep-python | MIT | 20 | 2026-09-22 |
| CoDi (Mexican digital payments) | https://github.com/portfedh/codi-api | Apache-2.0 | 18 | 2026-11-23 |

**CC0 is a public-domain dedication — freer than MIT**, with no attribution
obligation. Both Mexican clients were reported `NONE` by GitHub and resolve
only in `DESCRIPTION`. One caution for the client's third-party register: **CC0
carries no express patent grant** (it explicitly does not license patent
rights). For a data client that is close to immaterial, but it is worth a line
rather than a silence.

`open-economics` is worth more than its 2★ suggests: a **no-auth API plus MCP
server for official Brazilian economic data**. No-auth matters — it removes the
credential-provisioning step that usually makes a LATAM data integration a
three-week procurement conversation.

**The informed gap, measured and stated plainly: the region's central banks
have no permissive SDMX or MCP client.** Nothing surfaced for the **Banco
Central do Brasil** statistical series (distinct from the Pix API, which this
KB has covered since pass 4), the **BCRA** (Argentina), the **Banco de la
República** (Colombia), the **Banco Central de Chile** or the **BCRP** (Peru).
Searched via `sdmx`, `mcp sdmx`, `banxico`, `inegi` and `mcp econom`. **Mexico
is the only LATAM country in this KB with a central-bank data client at all**,
and it is a 11★ community R package under CC0.

Read it the way pass 5 taught rather than as a build opportunity: these are
**mono-country** integrations, so the addressable developer population for each
is a single market, which is exactly why no library accretes. The realistic
shape is the same as pass 5's conclusion on SPED and CFDI — **integrate above
what the client already has**, and reach regional aggregates through the
international institutions (IMF and OECD servers, both Apache-2.0) rather than
building five central-bank clients.

**The regional datum of this pass, and it is the one to put in front of a LATAM
client.** The CCAF 2026 survey (628 institutions, 151 jurisdictions) finds that
**advanced economies are nearly seven times more likely to reach the
"transforming" stage of AI use than emerging markets.** This KB has carried
CCAF's 81% / 40% adoption figures since pass 4 and its regulator figures since
pass 6; this one is new and it is different in kind, because it is not about
*whether* AI is adopted but about **how far adoption gets**.

It reframes the LATAM proposition precisely. The constraint is not appetite —
Finnovista measured Mexican fintech AI adoption rising **60% (2025) → 77%
(2026)**, the fastest in the region, with Colombia at 66% in 2025. The
constraint is **getting past pilot**, and a 7× gap in reaching the transforming
stage is a gap in **engineering, governance and evidence**, not in enthusiasm.
That is directly sellable: the deliverable is the thing that moves a working
pilot into a supervised production system, and it is the same control-and-
evidence layer pass 5 identified as the convergent deliverable across all three
other regions.

**Still current from prior passes, not restated here:** Mexico has no dedicated
AI regulation for financial services and its open-finance secondary rules
remain unfinalised, so an open-finance pitch there is a **readiness**
engagement; Peru's **DS 115-2025-PCM** financial deadline has passed; Chile's
**21.855** moved 21.719 to 2027-10-15; and the **Evident AI Index for Banks in
Latin America** (July 2026, 20 banks ranked) is the first regional benchmark to
position a client against — read it before any LATAM banking pitch.


#### Pass 9 (2026-11-25) — the region's third consecutive measured absence, and what it is NOT evidence for

**Open finance, newly measured, and Brazil continues to lead the KB.**
**Open Finance payment initiation without redirection opened to the general
public from 2026-04-22**, and **credit portability via Open Finance launched in
February 2026**. *Both secondary-sourced.* Mexico's position is unchanged from
pass 7: mandatory open-finance standards are expected to expand addressable
markets materially, while the **secondary rules remain unfinalised** — so a
Mexican open-finance pitch is still a **readiness** engagement, not a
compliance one.

**Regulation, re-measured.**

- **Brazil** — as of March 2026, still **no fully enacted finance-specific AI
  statute**; AI is supervised through data-protection law and sectoral
  financial rules.
- **Mexico** — still **no dedicated AI law**; CNBV supervises through
  enforcement, and **authorised an AI-based investment advisor in May 2026**.
  That authorisation is the most concrete LATAM precedent this KB has: it
  establishes that the route to market is **case-by-case supervisory
  authorisation**, not conformity with a published AI regime.
- **Peru** — holds the **first AI regulation in force in the region**
  (consistent with the DS 115-2025-PCM date already on file).
- **Argentina** — has enforced a **technical communication on AI since 2023**.

*All secondary. Verify against BCB, CNBV/Banxico and SBS publications before
use in a proposal.* Adoption: **Finnovista's 2026 Fintech Radar puts 77% of
Mexican fintechs already using AI** — the figure pass 7 recorded, unchanged, so
it is cited here rather than re-reported as new.

**The informed gap, measured in the region's own languages.** This pass opened
the valuation, regulatory-capital and credit-scorecard planes. **No
LATAM-origin asset appeared in any of them.** The gap was measured in Spanish
and Portuguese rather than with translated US terms, per this KB's standing
rule:

| Query | Results | Best asset found |
|---|---|---|
| `capital regulatorio` | 7 | `MarcialMtzA/Basilea-III-Calculo-ICAP` — Mexican ICAP and Basel III capital calculation, **no licence**, 0★, 2026-11-23 |
| `riesgo de credito` | 299 | an unlicensed credit-report evaluation system, 8★ |
| `scoring crediticio` | 190 | an unlicensed logistic-regression scoring notebook, 4★ |
| `basileia` | 84 | **collides with a Byzantine alternate-history worldbuilding project** (15★) |

**Every hit is coursework** — 0–8★, almost all unlicensed, none maintained as a
library. Two are days old (`Basilea-III-Calculo-ICAP`, 2026-11-23;
`credit-risk-pd-pdd`, a Brazilian PD and *capital regulatório* pipeline for a
wholesale corporate book, 2026-08-08), which shows the work is being done — as
individual projects, not as shared libraries.

**What this absence is NOT evidence for, and the distinction decides how to
sell into the region.** It is tempting to read it as build-opportunity. Pass 5
established why that reading is usually wrong for LATAM, and the same mechanism
applies here with a twist:

- **SPED and CFDI** were monopoly-country formats, so the addressable developer
  population was one market and commercial issuers owned the ground.
- **Basel, SA-CCR and FRTB are the opposite — they are global standards**, and
  the global permissive population for them is *also* nearly empty (one
  AGPL-3.0 FRTB calculator at 13★ worldwide; ISDA's own SIMM reference
  implementation dead since 2015). **LATAM is not behind here. Nobody is
  ahead.**

So the honest regional statement is: **this is not a LATAM gap, it is a global
one that LATAM shares**, and the reason is Trend 30's condition 3 — the
fixture for a capital number is the client's own book and cannot be published
anywhere, by anyone. The consequence is the same for a Brazilian bank as for a
German one: **the capital plane is a build, the fixture is the first
deliverable, and the regulator's national discretions are what make it
non-portable.** That is a better LATAM conversation than an apology for missing
libraries, and it is the first time in nine passes that a measured LATAM
absence turned out to carry no regional penalty at all.

**Where the region does lead, restated for contrast:** payment rails
(`bacen/pix-api`, 3,010★, a central bank's own specification with no EMEA
equivalent) and agentic-payment safety shape. The region's ranking across this
KB's planes is now: **first on rails, last on books, absent on models, and tied
with everyone on capital.**

#### Sustainable finance and climate risk — pass 10 (2026-11-28)

**Regulatory posture: a split that a single-source reading gets exactly
backwards. The securities regulator retreated; the central bank advanced.**

- **CVM Resolution 244 (29-May-2026) ended mandatory issuer sustainability reporting.** It amends CVM Resolution 193, and **CBPS 01 and CBPS 02** — the Brazilian equivalents of IFRS S1 and S2 — move to a **"pratique ou explique" (comply-or-explain)** regime. A company that does not report must explain why to the market, reported as applying **from 1-Jan-2027** up to the financial-statement filing date. The **climate content of CBPS 02 was not changed**. Companies that *do* report are reported (Mattos Filho, via Exame) to need **three consecutive years** of publication plus **assurance from a CVM-registered independent auditor**. *Sources conflict on the effective date — one says the resolution took effect on publication, another that voluntary application begins 1-Jan-2027. Flagged, not reconciled; the official CVM text was not reachable.* Exame notes **35 jurisdictions** had adopted IFRS S1/S2 by July, which is the contrast the retreat sits against.
- **But Resolução BCB 586 (4-Sep-2026), with Instrução Normativa BCB 772/2026, raised the bank duty.** It updates the **GRSAC** report (social, environmental and climate risk), **aligns it to the ISSB standards**, applies to institutions in **segments S1 to S4**, and mandates standardised disclosure tables on **governance, strategy, risk management and metrics**. Critically it requires the GRSAC information to be **available in open-data format to Central Bank specification**, with implementation **phased from 1-Jan-2027**. A 2024 public consultation (No. 100) preceded it.

**This is the finding of the pass for LATAM, and it is a trap for anyone
reading one source.** A pass that read only CVM 244 would tell a Brazilian
*bank* client that its sustainability duty had just been lifted. The opposite
is true: **the duty moved onto the bank, acquired an ISSB alignment, and
acquired a machine-readable publication mandate with a hard date.**

**The open-data clause converts compliance into an engineering deliverable.**
"Available in open data format under specifications set by the Central Bank" is
not a report — it is a published, schema-conformant dataset, which is pipeline,
validation and provenance work. It is the most concretely billable
sustainable-finance requirement in any region this pass measured, LATAM
included, and it has a date.

- **Mexico: direction without obligation.** A World Bank presentation at Banxico's **2nd Annual Sustainable Finance Conference (21-Oct-2026)** describes a guide on climate-risk management and disclosure for **banks and brokerages**, built on BCBS and NGFS standards and a **survey of 71 institutions**, with a **voluntary** ISSB-aligned disclosure framework. The **Taxonomía Sostenible de México (TSM)** is in a bank pilot, is integrated into Mexico's Sovereign Sustainable Financing Framework, and was the subject of a November-2026 public-private agreement reported by Banorte. CNBV is reported by EY to require IFRS S1/S2 of **issuers** in 2026. **No mandatory CNBV bank climate rule was located** — recorded as unestablished, not as absence. Verify against the DOF and CNBV directly.

**Supply: zero.** **No LATAM-origin permissive asset was found in this plane.**
The region's ranking across this KB's planes is updated to: **first on rails,
last on books, absent on models, tied on capital, and — now — bound by the
most machine-readable climate mandate of any region while contributing none of
the code.** That is an import-and-localise engagement with a statutory
deadline behind it, which is the strongest shape LATAM has had in this KB.

**Demand context:** more than **200 million adults** in the region remain
outside formal financial services (Dyna.Ai). Mexican authorities are reported
to be scrutinising model governance, explainability and bias under existing
risk-management and consumer-protection standards rather than a dedicated AI
rule. Regional commentary repeatedly describes regulation functioning as
**market architecture** rather than constraint.


#### Pass 11 (2026-11-29) — open finance: the largest ecosystem in the world publishes everything and licenses nothing

**The measurement.** Brazil's Open Finance estate is `OpenBanking-Brasil`:
**35 repositories, 33 of them carrying no licence** per the API. Four were
byte-verified at root by blobless clone, and all four have **no licence file of
any name** — not `LICENSE`, not `LICENCE`, not `COPYING`:

| Repository | Refs | Stars | Last push | Licence file at root |
|---|---|---|---|---|
| [`OpenBanking-Brasil/openapi`](https://github.com/OpenBanking-Brasil/openapi) | 378 | 29 | 2025-12-19 | **none** |
| [`OpenBanking-Brasil/conformance`](https://github.com/OpenBanking-Brasil/conformance) | 2,037 | 5 | 2026-11-27 | **none** |
| [`OpenBanking-Brasil/specs-seguranca`](https://github.com/OpenBanking-Brasil/specs-seguranca) | 409 | 69 | 2024-04-30 | **none** |
| [`OpenBanking-Brasil/mock-api`](https://github.com/OpenBanking-Brasil/mock-api) | 10 | 91 | 2024-01-09 | **none** |

The two licensed repositories are immaterial: `fin_search` (MIT, 8★) and
`suporte` (MIT, 1★, dead since 2021).

**Why this matters more than it looks.** `conformance` was pushed
**2026-11-27 — two days before this pass** — with 2,037 refs. This is not an
abandoned estate; it is a living, intensively maintained one with no grant of
rights. Brazil runs one of the world's largest open-finance ecosystems by
participant count and publishes its entire API, security and conformance
corpus **readable and unlicensed.**

**The distinction a client will need in writing.** Publication is not
licensing. You may read these specifications and implement against them —
that is what they are for, and participation is mandated. You may **not**
assume a right to redistribute, fork into a product, or ship the spec corpus
inside a Globant deliverable. Contrast Australia, where the grant explicitly
covers the specifications. **Same artefact class, opposite legal position.**

**Where LATAM's permissive supply actually is: the private sector.**
Byte-verified this pass:

| Asset | Licence (byte-verified) | Stars | Last commit | Origin |
|---|---|---|---|---|
| [`fintoc-com/fintoc-python`](https://github.com/fintoc-com/fintoc-python) | BSD-3-Clause (`LICENSE.md`, 27 L / 1,492 B) | 83 | 2026-11-24 | Chile |
| [`fintoc-com/fintoc-node`](https://github.com/fintoc-com/fintoc-node) | BSD-3-Clause (byte-identical file) | 41 | 2026-11-23 | Chile |
| [`fintoc-com/fintoc-ruby`](https://github.com/fintoc-com/fintoc-ruby) | BSD-3-Clause (API-asserted) | 26 | — | Chile |
| [`codespar/mcp-dev-latam`](https://github.com/codespar/mcp-dev-latam) | MIT (21 L / 1,065 B) | 278 | 2026-09-27 | LATAM (commits at UTC−03:00) |

`codespar/mcp-dev-latam` is the most interesting of these and is **agentic**:
MCP servers for commerce and payment APIs across Brazil, Mexico, Argentina,
Colombia, Chile and Peru, plus four agentic payment protocols, published in the
official MCP Registry under MIT. It is the first LATAM-origin, multi-country,
permissively licensed agentic asset this KB has recorded in any plane.

**Measured absent, so silence is not read as coverage.** `open finance mexico
cnbv` → **0 results**. `ley fintec open finance chile` → **0 results**. No
LATAM *regulator* publishes open-finance artefacts on GitHub except Brazil's
(unlicensed). Pluggy (Brazil) is on GitHub but unlicensed: `pluggyai/pluggy-node`
(no licence, 23★), `pluggyai/meu-pluggy` (no licence, 234★). Belvo was not
locatable on GitHub under that name — `belvo-python in:name` → 0,
`org:belvo-finance` → 422; recorded as **not established**, since this KB's
own rule is that `search/repositories` is not an existence oracle and no
`ls-remote` candidate was confirmed.

**Regulatory context, with the one hard date.** Peru's Supreme Decree
115-2025-PCM implementing Law 31814 is reported as the first general AI
regulation in force in LATAM, classing banking and credit scoring as high risk
with a **financial-sector deadline of 10 September 2026** — secondary, and
`congreso.gob.pe` has been outside this session's permitted network domains in
prior passes. Argentina's BCRA Communication A 7724 (since 2023); Mexico
supervises via CNBV under existing risk-management and consumer-protection
standards rather than a dedicated AI rule; Brazil's AI bill, Chile's framework
and Colombia's CONPES all move at different speeds. Mexican fintech AI adoption
reported at 77% with 80% bank-partnership rates (Galileo 2026 LatAm outlook,
vendor source).

**LATAM opportunity.** Two distinct sales, and they must not be mixed. (1)
**Brazil:** implementation and conformance work against a corpus you may read
but not resell — the deliverable is the client's own certified implementation,
and `OpenBanking-Brasil/conformance` tells you exactly what is being tested.
Price the legal review in. (2) **Spanish-speaking LATAM:** aggregation on
Fintoc's BSD-3 SDKs and agentic commerce on `mcp-dev-latam`, where the
permissive supply is private-sector and genuinely usable. This is the first
plane in which LATAM's gap is **licensing by the regulator**, not absence of
engineering.

#### Post-default collections — LATAM (2026-11-29, pass 12)

🔴 **LATAM leads this plane on *law*, and it is the only region whose instrument
regulates the treatment of the debtor rather than the frequency of contact or
the authorisation of the servicer.** That inverts this plane's expected regional
order and it is a narrower, better-evidenced claim than "LATAM is behind".

- **Brazil, CDC art. 54-C IV** (inserted by **Lei 14.181/2021**, the *Lei do
  Superendividamento*): collection conduct that **harasses or pressures** the
  consumer is prohibited, **expressly where the consumer is elderly or otherwise
  vulnerable**. This is a **statutory prohibition on treatment**, not a call cap
  and not an outcome principle.
- **CDC art. 54-A** defines *superendividamento*; the **repactuação** allows a
  good-faith consumer to consolidate consumer debts into a **single payment plan
  of up to five years**, with no ceiling on value or on how overdue the debt is,
  covering present and future debts.
- **A Conjur analysis (9 July 2026)** on chatbots in debt collection reads art.
  54-C IV as the governing constraint and describes **"escalonamento
  automático"** — automated handling that **escalates to a human when it detects
  signals of vulnerability** — as the governance answer. The same analysis states
  that AI used in credit and collection **tends to be classified as high-risk**,
  and that the **Banco Central is not expected to issue AI-specific banking rules
  before the end of 2026.**
- ⚠️ **Not adopted:** MP 1.355/2026 for Desenrola Brasil (mentioned without
  verifiable detail); and the figures circulating on law-firm sites (70% of
  benefit protected, consignado capped at 25% of income, *mínimo existencial* of
  R$ 1.621) — **none confirmed against Lei 14.181, Decreto 11.150/2022 or the
  Desenrola site in this pass.** Check primary sources before quoting.

**Why this matters architecturally, and it is the same artefact the other three
regions need.** Brazil's statute makes the **vulnerability branch mandatory and
the escalation-to-human path a legal requirement**, which is exactly the control
Australia's consumer advocates measured as *missing* at the handoff. **A statute
is easier to specify and test than a principle** — which makes Brazil, not the
US or UK, the cleanest place to build and prove P35's carry-forward flag.

**🔴 The sharpest open gap on the plane, and it has a statute behind it.** **No
LATAM-origin permissive artefact exists on this plane at any tier, and no
Brazilian or Mexican insolvency / *recuperação judicial* register client was
located at any star level.** The region that leads on the law has **zero** open
supply. Recorded as a measured absence, not an inference.

**Regional adoption context (secondary, labelled).** Mexico shows the region's
fastest overall financial-services AI adoption, reported at **60% (2025) → 77%
(2026)**, with Colombia at 66% (2025) — a single Finnovista-sourced summary.
Mexico has **no dedicated AI rule for financial services**; authorities are
scrutinising model governance, explainability and bias under general risk-management
and consumer-protection standards. **Evident** launched an AI maturity index for
20 major Latin American banks in **July 2026**. Brazil's **PIX** is the
infrastructure precedent repeatedly cited for fast AI uptake.

**Opportunity.** Brazil is where the vulnerability-aware collections architecture
is a **compliance requirement rather than a differentiator** — build P35 here
first, with art. 54-C IV as the written specification and the escalation path as
the primary control. Then build the missing register client (P36) for
*recuperação judicial*, because it does not exist and the statute guarantees
demand for it.

#### Retirement income & decumulation — LATAM (2026-11-30, pass 13)

**🔴 The sharpest dated, placed gap of this pass: Chile's Ley 21.735 requires
every AFP to replace its five multifunds with AT LEAST TEN GENERATIONAL
(TARGET-DATE) FUNDS FROM 1 APRIL 2027 — four months out — and the permissive
open-source supply for that artefact is one stale 2★ repository written in
Chinese.**

Chile is mid-way through the deepest pension restructuring in the region in forty
years. The phase-in is dated and public.

| Milestone | Date | Detail |
|---|---|---|
| State-funded defined benefits phase-in begins | **1 Jan 2026** | New mixed system's benefit leg starts |
| Centralised collection system | **Jun 2026** | Scheduled |
| Fee cap published | **1 Apr 2026** | Becomes **effective 1 Nov 2026** |
| Law 21.818 amendment | **1 Sep 2026** | Modifications in force through Sep 2026 |
| 🔴 **Generational funds replace the 5 multifunds** | **1 Apr 2027** | **At least TEN generational (target-date) funds per AFP** |
| Employer contribution ramp | Aug 2025 → Aug 2035 | **1.0%** (Aug 2025) → **3.5%** (Aug 2026) → **8.5%** (Aug 2035) |
| Biennial portfolio tender | Ongoing | **10% of affiliates' portfolios tendered every 24 months**; new entrants and members without a chosen AFP assigned to the lowest-commission bidder |
| **FAPP / APPF** | — | A **parallel collective fund with its own assets, managed by an autonomous entity**, financing the new benefits alongside individual accounts |

⚠️ **Dates conflict across secondary sources** on the end-state year (2032 vs
2033 vs 2035 for completion) and on the employer-contribution path. The
**Superintendencia de Pensiones (spensiones.cl)** and the **Ministerio de
Previsión Social** technical note are the authorities; the table above reports
the points on which sources agreed and flags the rest. The "will there be a
state AFP" question was **not** resolved by the available record — recorded as
open rather than answered.

##### Supply — the region's most on-plane artefact is copyleft, and the rest are ≤5★

| Artefact | Licence | ★ | Note |
|---|---|---|---|
| `cpatrickalves/simprev` | **GPL-3.0** (35,140 B) | 4 | 🔴 **Brazil — RGPS social-security projection simulator. The single most on-plane LATAM artefact in existence, and it is copyleft** |
| `neimaciel/previdenciario-inss` | **MIT** | 5 | **Brazil — INSS** benefit calculations |
| `rpmunoz/afp_chile` | **MIT** | 4 | **Chile — AFP** fund analysis. **Stale 2020 — and the reform has since rewritten the system it models** |
| `Rxyxs/chile-pension-fund-switching-cost` | **MIT** | 1 | **Chile** — AFP fund-switching cost. Directly relevant to the biennial tender. Pushed 2026-10-19 |
| `estadao/reforma-previdencia-2019-calculadora` | **GPL-3.0** | 24 | A newspaper's **2019** reform calculator — highest-starred LATAM pension repo and seven years stale |
| `joaofranciscocp/BRASMOD` | **none** | 2 | Brazil microsimulation — **no licence file of any name** |
| `Contadoria/IndicesPrevidenciarios` · `CalculosPrevidenciarios` | **MIT** | 4 / 3 | Brazilian social-security indices and calculations. Stale 2017/2019 |

**Measured absences, searched this pass:** `AFORE pension` returns **nothing
above 1★ and nothing permissive and on-plane** — for Mexico's entire AFORE
system, the best hit is a 0★ MIT `pension-imss` repo. `AFP pensiones` tops at
**4★**. `jubilacion` returns student projects. **No Mexican AFORE artefact, no
Peruvian or Colombian AFP artefact, and no target-date/generational-fund
implementation from any LATAM author at any star level.**

##### Opportunity

1. **🔴 The generational-fund mandate is the clearest build-now engagement this
   KB has recorded on any plane.** A hard statutory date (**1 Apr 2027**), an
   entire national industry obliged to act, every incumbent AFP needing the same
   artefact, and an open-source supply of **one stale 2★ Chinese repository**. You
   cannot adopt; you must build — and **the glide-path specification is the
   product**, not the optimiser. Recipe: **P40**.
2. **`afp_chile` is stale by design now, and that is the opening.** The only
   Chilean AFP analysis artefact models the **five-multifund world the law is
   abolishing**. Anything built against the generational structure is first.
3. **Brazil's most useful asset is GPL-3.0 — decide the licence posture before
   quoting.** `simprev` is a working RGPS projection model. Reading it is free;
   shipping a derivative is not. The MIT `previdenciario-inss` (5★) is the
   permissive but much smaller alternative.
4. **Mexico is an informed gap, not an absence of demand.** AFORE covers tens of
   millions of workers and the permissive estate is a 0★ repository. Stated as
   measured so the next pass does not re-probe it: searched `AFORE pension`,
   `AFP pensiones`, `jubilacion`, `previdencia`.


#### Catastrophe & nat-peril risk modelling — LATAM

**LATAM is where the parametric market is actually moving, where the one
permissive artefact on this plane is placed, and where the commercially usable
exposure data happens to have coverage.**

| Datapoint | Figure | Source quality |
|---|---|---|
| Climate-disaster protection gap | **81%** — about 19% of losses insured | **MAPFRE Economics, presented at COP30** |
| LatAm nat-cat losses 2024 | **US$11.6bn** of losses against **US$1.5bn** covered | AM Best via trade press. ⚠️ One source words this ambiguously as "insured losses totaled $11.6bn but only $1.5bn covered"; the economic-vs-insured reading is the only coherent one, flagged rather than silently corrected |
| Mexico parametric programme | Doubled to **~US$575m (10bn pesos)** at the **June 2026** mid-year renewal; total parametric stack **~US$1.17bn** including World Bank cat bonds | Trade press (Insurabeat) |
| LatAm property cat XL pricing | Rates **−15% to −20%** at the **1 July 2026** renewals, with **parametric products gaining significant traction** across the market | **Howden Re** |

The Howden Re datapoint matters commercially: softening rates plus rising
parametric interest means buyers are **restructuring**, not just renewing, and
restructuring is when modelling work gets commissioned.

**The supply position, and it is better than pass 12 found on its plane.**
`GFDRR/caribbean-rooftop-classification` (**MIT**, 1,116 B / `a2af80ec2fa2`,
22★, 2026-01-17) is **the one permissive LATAM-placed artefact on this plane**,
and it is substantively relevant rather than incidental: rooftop material and
type is a **direct vulnerability input**, and roof performance dominates
windstorm damage functions in Caribbean building stock. The World Bank/GFDRR
org (71 repositories, **zero prior mentions in this KB**) is the publisher.

⚠️ **Ungrantable and placed here so nobody adopts it by accident:**
`gem/treq-riesgo-urbano` (8★, Spanish-language urban risk work) is reported by
GitHub as CC-BY-SA-4.0 but **has no licence file under any of 8 probed names**.

🔴 **The licence geography is a genuine regional advantage, and it is an
accident worth exploiting.** The commercially usable exposure datasets that
replace the NonCommercial GEM data in **P42** — Google Open Buildings 2.5D
Temporal in particular — cover **Africa, South Asia, Southeast Asia and Latin
America & the Caribbean**, and *not* North America or Europe. So the regions with
the **widest protection gaps are precisely the regions where open, commercially
usable exposure data exists**. LATAM is the one place on this plane where the
open stack is not missing its fuel.

**Where Globant fits.** Parametric and sovereign-risk-pooling work, where the
trigger is published and the modelling question is basis risk; plus exposure
construction from Open Buildings + rooftop classification, which is a buildable
deliverable with a permissive licence chain end to end. **P42 is LATAM's
pattern**, and unlike every other region it can be executed without a vendor
data licence.

**Measured absence:** no LATAM-origin cat-modelling framework or vulnerability
library exists at any star level; the Brazilian and Mexican catastrophe
programmes are served by brokers and the World Bank, not by regional open code.
#### Trade documents & electronic transferable records — LATAM (2026-12-01, pass 15)

**The legal finding is a measured absence.** No Latin American jurisdiction
was confirmed as an MLETR adopter this pass. Specifically searched and
**not** found: Brazil, Chile, Peru, Mexico, Colombia, Argentina. **Paraguay**
is named in an ADB brief alongside Singapore and the UK, but the retrieved
text is fragmentary and does not distinguish enactment from work-in-progress —
so it is recorded as unresolved, not as an adopter. Belize appears in some
secondary lists of MLETR adopters but was **not confirmed** by any source
retrieved this pass.

For scale: UNCITRAL is reported to list legislation based on or influenced by
MLETR in **13 states as of 17 October 2026** — out of ~195 — with five of
those enacted in 2021. MLETR has no force of its own; it operates only through
national legislation. So LATAM's absence is the global norm rather than a
regional failure, which is the opposite of how this region usually reads in
this KB.

**The real constraint here is not the statute — it is that the neighbours are
not connected.** Reporting from Sibos 2026 (held in Miami) describes LATAM
markets as **walled off from each other**: patchwork regulations, absent
interoperable infrastructure, and financial exchange lagging *between* LATAM
countries. Mexico and Brazil together account for **62% of all FDI** inflows
to the region. Global banks are reported to have pulled back from secondary
trade corridors across Africa, Latin America and South Asia under compliance
overheads and Basel IV capital treatment — the corridors where a digital
instrument would help most are the ones losing correspondent coverage.

A CGI executive at the event framed the gating problem as interoperability
rather than technology: legal frameworks, data standards and **trust in the
source** determine whether digitised trade can scale, and the next step is
moving beyond digitising paper toward data participants can trust at origin.
Pix is cited as the regional proof that shared infrastructure can be built
fast when a mandate exists.

**Regional AI capacity, for staffing the build.** Mexico's AI adoption in
fintech rose from 60% (2025) to **77% (2026)**; Colombia was at 66% in 2025
(Finnovista Fintech Radar, via Finnosummit). Evident published a LATAM Banking
AI Index in July 2026 ranking 20 major banks on transparency, leadership,
innovation and talent. Barriers named: infrastructure gaps, implementation
cost, talent retention, regulatory uncertainty.

**Opportunities — LATAM**

1. **Standardise the trade product across the region *before* the law
   arrives — and this is the inverted sale.** Everywhere else on this plane the
   pitch is conformance with a new duty. Here there is no duty, so the pitch is
   greenfield integration: one document model, one data standard (DCSA's, which
   is openly licensed), applied across a client's multi-country footprint. The
   Sibos reporting makes the upside explicit — banks that build fresh can
   standardise trade products across the region, because there is no legacy
   regional standard to displace.
2. **Correspondent-retreat substitution on secondary corridors.** Where global
   banks have withdrawn, the buyer is a regional bank needing to evidence
   document integrity and control to a counterparty that no longer has a
   correspondent relationship to lean on. Build to **DCSA PINT** semantics so
   the artefact is verifiable by a foreign bank, under a foreign governing law.
3. **MLETR-readiness as a cheap, dated deliverable.** With 13 adopters
   globally and regional law absent, a readiness assessment — which of a
   client's instruments *would* qualify, and what would have to change — is
   low-cost, has a long shelf life, and positions the studio for the enactment
   whenever it comes. Do **not** sell it as compliance; there is nothing to
   comply with yet, and saying so is the credibility.

**Declared gaps.** No LATAM-specific eBL or trade-document open-source project
was located. No Brazilian, Mexican or Chilean instrument on electronic
transferable records was located. These are informed gaps: the searches ran
(`MLETR Latin America Paraguay Belize Brazil Chile Peru electronic
transferable records adoption 2026`, plus the mandated LATAM regional leg) and
returned no regional legal instrument.

#### Market-abuse surveillance — LATAM (2026-12-02, pass 16)

**The strongest-quantified regional finding in this pass, and it is about the
supervisor.** A study by **BSM**, B3's market supervisor, reports a
surveillance estate of **41 alert and ranking processes, 60 algorithms and 63
standardised queries, of which 11 use machine learning and AI**. Two measured
results:

- an ML model applied to transaction monitoring **cut false positives by 50%**;
- an AI tool reduced analysis of certain investor-behaviour indicators **from
  four hours to one**.

BSM operates **MC²D**, a continuous-monitoring structure fed by **standardised
submissions from participating institutions**. **CVM** has announced
modernisation measures including AI in supervisory activities, emerging-risk
monitoring and a **tokenisation working group**, and has met with **TCU** on
capital-markets supervision and governance.

**Why this matters beyond Brazil.** This KB has recorded LATAM leading on
*rails* (Pix, pass 4/5) and lagging on *books*. This plane adds a third
finding: **LATAM leads on supervisory AI, measured.** The 50% false-positive
reduction is the most quotable figure on this plane in any region, because it
is a **cost** result rather than a detection claim — and cost results fund
engagements.

**The inversion, stated as an engagement rule.** Where the supervisor owns the
detection capability and the data to run it, the member firm's work is the
**feed and the response**, not the detection. Proposing a surveillance
platform to a B3 participant competes with BSM's own stack.

**The opportunity.** Pattern 50, scoped to Brazil: MC²D submission
conformance, and the ability to reconstruct the order book at any timestamp
BSM asks about, from the firm's own data, reproducibly and months later.

**Declared gap, and it is the honest one.** On this plane **LATAM is Brazil**.
No open-source market-surveillance or order-book-reconstruction asset was
located for **Argentina, Chile, Colombia, Mexico or Peru**, and no
surveillance-specific regulatory item was located for those markets either —
the searches returned general AI-in-fintech material (Mexico fintech AI
adoption reported at **77%** in 2026, up from 60%; Colombia 66% in 2025) which
belongs to other planes in this KB, not to this one. Mexico has **no dedicated
AI-specific financial regulation**; authorities work through existing model
governance, explainability and consumer-protection rules. Said plainly so the
absence is not mistaken for coverage.


#### Cross-border tax information reporting (AEOI) — LATAM (2026-12-02, pass 17)

**The region with the most explicit domestic crypto-reporting instrument on
this plane, and the least settled commitment dates.**

**Brazil — the named instrument, and it is already biting.**
**Instrução Normativa RFB nº 2.291/2025**, published **14 November 2025**,
creates the **DeCripto** declaration and **replaces IN RFB 1.888/2019**. Most
sources place the main monthly reporting duty in effect from **1 July 2026**,
with reporting due by the **last business day of the following month**; one
adviser states domestic exchanges have reported under the CARF-aligned standard
since **1 January 2026**, with individual self-reporting from July. The regime
is explicitly designed to feed the **OECD CARF**, letting Receita Federal
exchange automatically under its treaties. A **separate** Banco Central
reporting path (**C212**) covers FX-linked crypto operations on its own cadence
— so a Brazilian CASP reports **to two authorities on different clocks**. This
sits alongside Brazil's long-standing **e-Financeira** (the SPED-family account
reporting obligation), giving Brazil the fullest domestic AEOI stack in LATAM.

**Marked as disputed, not resolved:** the DeCripto thresholds. One guide says
exchanges report **regardless of value**; others cite **R$30,000/month** for
off-exchange or FX-linked operations. The sources conflict and all are
secondary. **Confirm against the text of IN RFB 2.291/2025 and the Receita
DeCripto service page before using any threshold in a deliverable.**

**Chile and Colombia — committed to first CARF exchanges in 2027**, the early
group, per the OECD commitments list (edition dated **14 September 2026**: 46
jurisdictions in 2027, 27 in 2028, 4 in 2029). **This is the first pass in
which Chile has a nameable instrument in this KB on any plane** — legal pass 22
recorded Chile as an explicit, searched-and-empty gap. Worth stating plainly:
Chile's appearance here is *a commitment date on an OECD list*, not domestic
implementing legislation, which was **not located**.

**Mexico and Argentina — the dates genuinely conflict across list editions, and
this is recorded as disputed rather than resolved.** An older OECD list placed
**Mexico** in the **2027** group; a later edition placed it in **2028**; two
September 2026 summaries place it among the four committed to **2029**.
**Argentina** was listed as *not yet committed* in a December 2025
OECD-derived report and as committed to **2029** by a later source. Because the
OECD reissues this list and jurisdictions move between groups, **the edition
date is part of the fact**. Any client-facing date must be taken from the
current Global Forum commitments page on the day it is quoted.

**Supply, measured — and LATAM is not empty here.**
`OrtaMarco/mx-fiscal-mcp-server` (MIT, 1,067 B sha `259063913eeb`) validates
**RFC, CURP, CLABE and NSS**, reads **CFDI 4.0** invoices and queries the
**SAT** status service and catalogues, read-only and without API keys. It is the
**only LATAM national-identifier agent found in seventeen passes** of this KB,
and identifier validation is exactly the primitive AEOI due diligence needs
first. No open-source **DeCripto**, **e-Financeira** or Chilean/Colombian CARF
tooling was located — searched, and empty.

**Opportunity, LATAM.** (1) A **DeCripto + C212 dual-filer** for Brazilian
CASPs: two authorities, two cadences, one customer base, a live deadline and
zero open supply — the most concrete engagement on this plane in any region.
(2) **Chile/Colombia 2027 readiness**, where the commitment is dated and
domestic implementation is not yet visible, so the early work is gap analysis
rather than filing. (3) Extend the **Mexican identifier agent** into an AEOI
due-diligence component — it already does the hard, local, unglamorous part.

**The stop line, as elsewhere on this plane.** A residence determination is a
due-diligence judgment on self-certification evidence and a tax filing is a
statement to the state about a named person. The agent assembles and validates;
a named, accountable human certifies and submits.
#### Depositor-file readiness & deposit insurance determination — LATAM (2026-12-02, pass 18)

**The region's distinguishing fact: in both major economies the depositor file
does not exist until the bank is already dead.** Every NA, UK and Australian
regime pre-positions the file. Brazil and Mexico build it afterwards. That is a
structural difference, not a maturity gap, and it relocates the opportunity.

**Brazil — the insurer is a private entity and the file comes from the
liquidator.** The **FGC (Fundo Garantidor de Créditos)** is a **private-law
entity funded by the banks**, not a state agency — unlike the FDIC, CDIC, FSCS
and IPAB. That changes who the buyer is. Coverage is **R$250,000 per CPF or
CNPJ per institution**; BIS FSI classifies the FGC as **"paybox plus"** with a
cap based on the payout counterfactual and the level of the deposit insurance
fund. Payout cannot begin until the Central Bank's appointed liquidator delivers
a **consolidated list of creditors grouped by taxpayer ID**, a step reported to
take around **30 business days** (observed in the **Banco Master** liquidation,
2025). Claims are then filed through the **FGC app**, with identity verification
and a payout account nominated at another bank.

**And the gap is named in an official evaluation:** the IMF's Brazil FSAP found
the FGC **"cannot prepare for payout because it does not receive adequate
deposit information in a timely manner."** *That is a 2018 finding and it was
not re-verified as current in this pass* — but it states the structural problem
precisely, and the Banco Master sequence in 2025 is consistent with it.

**Mexico — the most data-dependent regime measured, with the least
prescription.** **IPAB** covers up to **400,000 UDIS** per person per
institution (≈ MXN 3.57 million at 2026 UDI values) and must pay within **90
natural days**. Critically, **no application is required from the depositor in
most cases: payment is made on the basis of the information in the bank's own
systems**, and the cover is automatic and free. **So Mexico depends more
heavily on bank-side data quality than any other regime on this plane, while
prescribing less about the file's shape than any other.** That combination is
the opportunity: the duty is real, the standard is absent, and nothing
externally validates the data until it is needed.

**Live case, and the window has closed.** **CIBanco**: licence revoked (CNBV),
**IPAB assumed liquidator duties on 10 October 2025**, and the window to file a
*Solicitud de Pago* ran one year from entry into liquidation — **closing 10
October 2026, now past.** Depositors were directed to register on the **Portal
de Pagos IPAB**. **Disputed and recorded as disputed:** sources disagree on
when the 90 days start — CONDUSEF counts from **intervention**, IPAB's own text
from entry into **liquidation**, and a third source from **licence
revocation**. Payout channel thresholds (retiro sin tarjeta up to ~MXN 9,000,
cheque above) come from a 2024 source and **were not confirmed against the
current portal.**

**The opportunity, and it is the inverse of the UK engagement.** In the UK you
sell a file produced to a deadline. In LATAM there is no pre-failure file to
produce, so **sell the thing that makes one possible: depositor identity
resolution as a standing capability.** For Brazil the natural framing is
*liquidator-readiness* — a bank that can hand a consolidated, CPF/CNPJ-grouped
creditor list on day one compresses a 30-business-day step, and that argument
lands with the Banco Master precedent in hand. For Mexico the framing is
*systems-of-record quality*, because IPAB will pay straight from those systems
with no depositor-side correction step: an error in the bank's data becomes an
error in the payout. Both are Pattern 56 with the emitter stripped out — the
record-linkage core (`splink`, MIT) is the entire deliverable, and it needs no
regulator-published schema to be worth building.

**Measured gaps, LATAM — searched and empty.** **No prescribed depositor-file
format exists in either Brazil or Mexico** comparable to Part 370 Appendix B,
the UK SCV specification or CDIC's DSR tables; the absence is the finding, not a
failure to search. **Chile, Colombia, Argentina and Peru**: no nameable
depositor-file instrument located this pass — **not filled, and not inferred
from regional commentary.** No open-source tooling for FGC or IPAB processes
exists under any licence.


#### Dormant accounts & unclaimed property — LATAM (2026-12-02, pass 19)

**N102 — Brazil: the only jurisdiction measured on this plane where title never
moves.** The **Sistema de Valores a Receber (SVR)**, operated by the **Banco
Central do Brasil**, is a central index over balances that **remain with the
institution that holds them**. There is no escheat, no transfer to the state and
no forfeiture clock: the central bank runs discovery and the redemption request,
and the bank pays.

Measured scale, from BCB communications: **more than R$16.4bn returned to
citizens by August 2026, with R$5.7bn still available**; an earlier official
post (May 2026 base date) gave **R$6.24bn available and R$15.47bn returned**.
Consultation at `valoresareceber.bcb.gov.br` uses CPF and date of birth with no
login; **requesting the money requires a gov.br account at silver or gold level
and a Pix key**, and a CPF-type Pix key can be registered inside the service.
FGTS, PIS/PASEP and income-tax refunds are **out of scope** and run through their
own channels. One third-party guide states institutions have **12 business days
to pay**; not verified against the BCB norm.

**The integration contract exists and is published.** The BCB publishes
institution-facing guidance for the SVR under its *leiaute de documentos*
(the institutions' FAQ is at **v13**), which means the inbound side of this
system is a **specified file that more than one party must read** — the exact
condition under which this KB has repeatedly found that open-source supply
appears. Here it has **not** appeared, and the asymmetry is worth stating: a
published layout with a mandatory counterparty and **zero open tooling**.

**N103 — Mexico: donates the small balances and keeps the large ones.** Under
**art. 61 of the Ley de Instituciones de Crédito**, balances in chequing,
savings and investment accounts with **no movement for three years** are moved
to a **cuenta global**; if unclaimed for a **further three years** they pass to
the **beneficencia pública** — but **only amounts not exceeding 300 days of
minimum wage** (an equivalent of **MXN 315.04 per day** is cited for 2026).
**Larger balances remain in the cuenta global** and are not donated. Banks must
notify the holder at the registered address **at least 90 days in advance**.

**This is the inverse of every other threshold on the plane** (see
`intel/trends.md` T112): Mexico forfeits small money irrevocably and protects
large money indefinitely. ⚠️ Timing is **contested in the sources**: Condusef's
own press release describes six years to the beneficencia, its consumer page
describes 3 + 3, and several outlets describe three years total — conflating the
cuenta global stage with the final donation. A 2022 reform passed by the Chamber
of Deputies and awaiting the Senate **could not be confirmed as published in the
DOF**. Condusef is treated as the most reliable of the available sources and
**the statute itself was not read**.

**N104 — Colombia: the balance is lent to a state education fund and the claim
survives.** **Ley 1777 de 2016** defines an account as abandoned where there has
been no deposit, withdrawal, transfer or any debit or credit affecting it for
**three uninterrupted years** at an entity supervised by the Superintendencia
Financiera. Balances exceeding **322 UVR** are transferred to **ICETEX** — the
state student-loan institute — explicitly **"a título de mutuo"**, i.e. as a
loan, and **entities must send ICETEX listings of those accounts**. The holder
**retains the right to claim**, and the Constitutional Court upheld the law in
**sentencia C-347 de 2017**. The Superintendencia has separately held that
abandoned/inactive accounts are **not subject to extinctive prescription**.

⚠️ **Material amendment, flagged for verification:** one source reports that
**art. 126 of Ley 2294 de 2023** (the National Development Plan 2022-2026)
**cut the inactivity period from three years to one**, effective 19 May 2023,
while financial-education material still cites three years. **The current period
must be confirmed against the text of Ley 2294 before use** — a threshold that
moved from 3 years to 1 year triples the affected population and is exactly the
kind of date this KB has learned not to assert (T17: a date is not a durable
fact).

**N105 — Declared gap.** No nameable instrument located for **Chile, Peru or
Argentina**. Not inferred from regional commentary.

**Opportunity, LATAM.** Brazil is the standout and for a structural reason: the
**obligation is on the institution and the money stays there**, so the bank
carries both the reputational exposure and the servicing cost with no escheat
deadline to force prioritisation — and the inbound layout is published while
open tooling is nil. Mexico's indexed threshold (300 days of minimum wage) and
Colombia's indexed threshold (322 UVR) are both **revalued units, not fixed
amounts**, which makes Pattern 62's "store the unit and the multiplier, resolve
the rate at evaluation time" rule mandatory rather than stylistic. Colombia's
disputed 3-year/1-year change is a live advisory opening: a bank that is still
operating on three years, if the one-year rule is in force, is **under-reporting
to ICETEX by two years of population**.

#### Pass 20 (2026-12-04) — APP-scam reimbursement: Brazil alone, and the rule is a traceability walk

**Brazil is the only LATAM jurisdiction with a placed scam-reimbursement
instrument on this plane, and its rule is neither a split nor a conduct finding
— it is a trace.** Pix **MED 2.0** (Mecanismo Especial de Devolução), under
**Resolução BCB nº 493/2025**, took effect **2 February 2026** for all
institutions operating Pix, with technical adaptation reported until **May
2026**. Its defining upgrade: tracing the money across **up to five account
layers**, rather than only the first hop.

The Central Bank's own implementation guide (version 4.3) lists effective dates
of **01/09/2026 and 26/10/2026**, and version 4.2 renamed "cancelamento de
devolução" to **"contestação de transação de devolução por fraude"** — a rename
worth noting because it moves the artefact from a cancellation to a contested
fraud claim.

⚠️ **Disputed figures, recorded and not averaged.**

| Item | Values found | Status |
| --- | --- | --- |
| Contestation window | **80 days**; Agência Brasil reports the *recipient's* window to contest a reversal rose **from 30 to 80 days** effective 1 September 2026; a vendor cites a **10-day** early-notice deadline for multi-account tracing | **Not reconciled.** The 80-day and 10-day figures may describe different actors and different steps, but no source says so |
| Refund speed | BCB: **up to 11 days** after contestation; a vendor: **96 hours** after fraud confirmation and balance found in the chain | Not necessarily contradictory, not reconciled in any source |

**Scope, and a legal dispute about it that matters commercially.** The BCB says
MED is to be triggered **only** for fraud, suspected fraud or operational
error. A Conjur commentary (18 February 2026) argues that treating it as an
automatic refund guarantee **"não encontra respaldo na regulamentação"** —
i.e. the popular reading of MED 2.0 as a universal refund is not supported by
the regulation. **A client expecting MED to behave like the UK's mandatory
reimbursement will be wrong, and should be told so before the build.**

⚠️ **Primary text of Resolução BCB nº 493/2025 was NOT read.** Declared gap.

**Mexico — no instrument on this plane.** Financial regulation is
technology-neutral with no AI-specific statute for financial institutions; a
**Fintech Law 2.0 update was expected by October 2026** (status not confirmed
here). Fintech AI adoption is reported to have risen **60% → 77%** in a year,
and an account-takeover increase of **+324% in early 2026** circulates from a
single Sumsub-based vendor blog — **not asserted here**.

**Colombia — supervision without a statute.** No comprehensive generative-AI
framework; the regulator is described as auditing AI use in the absence of a
law, which one source calls the region's most demanding posture. Open finance is
**mandatory**. No scam-reimbursement instrument located.

**The structural point for a regional engagement.** A fintech operating across
Mexico, Colombia, Brazil and Argentina faces **four separate regulatory
frameworks**, and on this plane only one of the four has a reimbursement
mechanism at all. That is precisely the case Pattern 63's regime-descriptor
design exists for: the coefficient is `trace / max_layers: 5` in Brazil and
genuinely **absent** in the other three, and an architecture that cannot
represent "absent" will mis-model three of four markets.

**Declared gaps for LATAM on this plane.** **No scam-reimbursement instrument
located for Mexico, Colombia, Chile, Peru or Argentina.** On this plane LATAM is
**Brazil**, and saying so is information. Additionally: no LATAM-origin repo was
found on this plane (contrast enterprise 36, where `amarallr/oecd_p2` was the
single LATAM-origin asset), and **no Latin American regulator publishes code or
a schema for scam reimbursement.**
#### Sharia-compliance plane (pass 21, 2026-12-04) — LATAM: the one region with no instrument, no code and no institution, and the reason is not capacity

**State it without softening: on this plane LATAM has nothing, and this pass
found no author, no instrument and no institution.** That is a stronger
negative than any previous financial pass has had to report, and it is reported
rather than padded.

**No ecosystem.** An industry guide states the region **lacks a full-fledged
Islamic banking ecosystem**. No LATAM jurisdiction was located with an Islamic
banking law, an Islamic window framework, or an AAOIFI adoption decision. This
is the inverse of enterprise 36, where Brazil had a **statute in force**
(Lei 15.079/2024) and was the regional exception; here Brazil has interest and
no instrument.

**Brazil — demand-side interest, supply-side silence.** Brazil has
**consolidated its position as a halal export powerhouse**, and market analysis
describes it as exploring Islamic finance **mainly to attract Gulf investment**,
examining **sukuk issuance to fund sustainable projects**. A **2022 UAE–Brazil
bilateral agreement** covers the potential issuance of **sovereign sukuk for
renewable energy projects**. Analysts point to the halal/agribusiness and
infrastructure synergy as the natural bridge.

⚠️ **No 2026 Brazilian sukuk issuance and no Brazilian regulatory announcement
was located.** The 2022 agreement is four years old and no execution was found.
**Do not present Brazil as having an Islamic finance framework.**

**Market activity is inbound, and it is a sales call, not a market.** **Bank ABC
(Bahrain) hosted a workshop for LATAM issuers on sukuk opportunities, market
growth and investor diversification** as a sponsor of GB&M Latin America 2026.
This is a **promotional post from the bank**, and it is evidence of Gulf
institutions marketing *into* LATAM — the demand vector points inward, from
EMEA capital seeking LATAM issuers, not from LATAM institutions building Islamic
capability.

**Sizing, single commercial source, directional only.** One market-research firm
puts LATAM at **~4.1% share** of the Islamic financing market with growth
concentrated in **Brazil, Colombia and Argentina**. One source, a proprietary
definition, no corroboration. It establishes that the share is small; it
establishes nothing else.

**Supply side: zero LATAM-authored repositories on this plane.** Checked
explicitly, because enterprise 36 found exactly one LATAM-origin repo
(`amarallr/oecd_p2`) and made a point of it. **Here there are none.** Every
permissive asset is EMEA- or APAC-authored.

**The cause, and it is the honest analytical point.** This is **not** a capacity
gap and **not** a LATAM-lags-again story. Islamic finance demand tracks the
institutional presence of Islamic financial institutions and a retail base
seeking Sharia-compliant products. LATAM has a large **halal export** industry
serving Muslim-majority *import* markets, which creates **trade** linkage, not
**banking** linkage. The region's engagement with this plane is therefore
structurally **as an issuer of instruments to Gulf investors**, which is a
capital-markets activity, not a core-banking one.

**What that means for engagement shape, stated concretely.** The LATAM fit on
this plane is **Pattern 68 (sukuk analytics), not Pattern 70 (the Fineract
Islamic module)** — a Brazilian issuer needs sukuk structuring, pricing and
investor-facing disclosure for a Gulf buyer base; it does not need an Islamic
core banking system, because it is not going to run Islamic deposit products.
`sukuklab` (MIT) is the relevant asset. The honest qualifier: this depends on a
sovereign or corporate sukuk actually being issued, and **none has been
located.**

**Declared gaps, by name.** **Not placed: Mexico, Chile, Peru, Uruguay,
Paraguay, Argentina specifics and Central America.** Colombia and Argentina
appear only inside the single 4.1%-share source and were not independently
corroborated. **Not read:** the text of the 2022 UAE–Brazil agreement, and any
Brazilian regulatory material on sukuk. **No Latin American regulator or
standard-setter publishes code or schema on this plane** — the same finding
enterprise 36 recorded, reproduced here.


#### Pass 22 (2026-12-05) — operational resilience: Brazil has deadlines and zero code, and the zero was measured in Portuguese

**The measurement first, because it is the finding.** A Portuguese-language
repository census on this plane (`resiliência operacional terceiros BCB`)
returned **0 repositories**. A Spanish-language census
(`resiliencia operacional riesgo proveedores`) returned **0**. This is not an
absence of regulation.

**Brazil — BCB, and the regime was tightened this year.**

- **BCB Resolution 85/2021** sets the cybersecurity policy and cloud-contracting
  requirements for payment institutions and securities/FX brokers; **CMN
  Resolution 4.893** (effective 26 February 2021) applies on the banking side.
- **Resolution BCB 538 of 18 December 2025** amended Resolution 85: minimum
  controls, **annual penetration testing**, and **isolation of the Pix and STR
  environments**. **Adaptation deadline: 1 March 2026.**
- **Resolution BCB 552 of 3 March 2026** extended the regime to **virtual-asset
  service providers**.
- *Sources differ on the current consolidated text and it was not read
  primarily — see the gap register.*

**Mexico.** Searched on this plane; **no CNBV outsourcing or
operational-resilience circular was located.** Recorded as an unmeasured gap
rather than an absence. On adoption, Mexico's AI uptake in fintech rose from
**60% (2025) to 77% (2026)** and Colombia reached **66% (2025)** on Finnovista's
Fintech Radar as reported by Finnosummit — vendor-relayed figures that should be
checked against the Finnovista original. A Chambers guide states Mexico has **no
dedicated AI-specific financial regulation**, with authorities instead
scrutinising model governance, explainability and bias mitigation under existing
risk-management and consumer-protection standards.

**Regional context.** Evident launched an AI maturity ranking of **20 major
Latin American banks in July 2026**. The Cambridge CCAF 2026 report includes a
section on AI for supervision in Latin America produced with the IDB. UBS names
infrastructure gaps, implementation cost, talent retention and regulatory
uncertainty as the region's adoption barriers.

**Opportunity.** Pattern 75 — the Brazil evidence pack. The hook is the
**annual penetration-test obligation**, because it recurs and produces evidence,
plus **Pix/STR isolation**, which is a testable architectural assertion rather
than a policy document. **Publish the provider-inventory schema in Portuguese
and permissively:** there is no incumbent artefact to be compatible with, which
is exactly the position the EU occupied before 2024/2956.

**Honest limit, per T133:** BCB publishes **no taxonomy and no validation-check
list**, so the demand for a *filing validator* is not established here. The
fundable artefacts are the inventory and the evidence pack — not a validator,
and not a port of Pattern 71.

#### Pass 23 (2026-12-05) — retail disclosure: Brazil publishes the entire population as open data, and nobody else on Earth does

**The finding, and it is the strongest LATAM datum this KB has recorded on any
plane.** CVM's own open-data portal, `dados.cvm.gov.br/dataset/fi-doc-lamina`,
publishes **monthly ZIP archives of the lâmina de informações essenciais for all
investment funds** — January through July 2026 listed, resource last updated
**2026-10-26**. The sheet is governed by **CVM Resolução 175**, runs roughly four
pages with a fixed structure, and at **item 6** the manager rates the portfolio's
risk on a **1-to-5 scale**. Open-class retail funds must prepare it and keep it
current; the investor's adhesion term requires confirming access to it.

**Compare, across the four regions measured this pass:**

| Region | Artefact | Is the population published? |
|---|---|---|
| EMEA (EU) | PRIIPs KID + EPT/EMT | **No** — no central repository of KIDs |
| EMEA (UK) | CCI product summary | **No artefact at all** after PS25/20 |
| North America | N-1A risk/return summary (Inline XBRL) | **Derived data sets only** |
| **LATAM (Brazil)** | lâmina de informações essenciais | **Yes — the whole corpus, monthly** |

⇒ ★★★ **Third consecutive fleet pass to find this inversion, and the sharpest
version of it. The sales line "LATAM is cheaper" is wrong. "LATAM is the only
region where the corpus exists" is right, and it is checkable in one download.**

**The concrete specification gap worth owning.** **Brazil's risk scale is 1–5;
the PRIIPs SRI is 1–7. There is no published mapping between them.** Any manager
distributing in both markets needs one, and whoever writes it with their work
shown owns the reference.

**The supply, and it is a licence problem rather than a capability problem.**
`lamina CVM fundos` → **2** repos in all of GitHub;
`CVM fundos lamina informacoes essenciais` → **0**. Both of the two are
**without a licence file**:

| Repo | ★ | Licence | Pushed | What it is |
|---|---|---|---|---|
| https://github.com/VitorMRCNeves/FundosRAG-CVM | 0 | **none** | 2026-04-07 | A multimodal RAG over **all** CVM regulations, lâminas and prospectos from the open-data portal, with automated quality evaluation. **The right design on the right corpus** |
| https://github.com/royopa/morph-cvm-laminas-fundos | 1 | **none** | 2022-12-09 | Lâmina harvesting. Stale four years |

⇒ **The cheapest high-value action available anywhere in this pass: open a
relicensing conversation with the author of `FundosRAG-CVM`.** It is one
unlicensed file away from being the LATAM anchor asset for this plane
(**Pattern 79**).

**Regional context from named sources (not plane-specific).** LATAM has **no
region-wide AI statute** for financial services; governance runs through national
supervisors, central banks and data-protection authorities. Finnovista's Fintech
Radar 2026 reports **77% of Mexican fintechs already use AI**. Named players with
production AI at scale: **Nubank, Mercado Pago, Bancolombia, Itaú**. A single
vendor source reports Peru's **Supreme Decree 115-2025-PCM** classifying banking
and credit scoring as high risk with a **2026-09-10** sectoral deadline — **not
confirmed against an official source and not asserted**.

⚠️ **Not measured on this plane, and named so the gap is informed:**
**Mexico** (the targeted query on `prospecto` / fund disclosure returned nothing
usable — CNBV's retail fund disclosure instrument is **unmeasured**),
**Chile, Colombia, Argentina, Peru**. **Brazil is this plane's LATAM**, and that
is a measurement, not an inference from regional commentary.

#### Pass 24 (2026-12-06) — beneficial ownership: Colombia has the world's lowest threshold, Brazil routes it through the tax authority, and Mexico has no register at all

⚠️ **Sourcing warning first, because it governs everything below.** The LATAM
register map in this section rests on **secondary sources dated 2022–2025** —
Tax Justice Network (2022), Global Financial Integrity (2025) and an IADB
publication — **not on 2026 primary reads. No regulator site was fetched.** A
2026 search run **in Spanish and Portuguese** returned no state-of-play material
and surfaced **football fixtures** instead; the token collision is recorded so
the next pass does not repeat the query shape. **Every threshold and status here
is dated and must be confirmed** against SAT (Mexico), Receita Federal (Brazil),
Superintendencia de Sociedades (Colombia) and ARCA/AFIP (Argentina) before any
client commitment.

**The map, as of the most recent sources available.**

- **Colombia — the region's most advanced, and the world's lowest threshold.**
  The **Registro Único de Beneficiarios Finales (RUB)** was implemented
  **2021–2022**, with a **5%** threshold — lower than the 25% used across the EU
  and APAC. It also reaches **foreign entities holding more than half their
  assets in the country**. A 5% threshold captures structures every other regime
  filters out, which makes Colombian data unusually rich.
- **Argentina — an operating register**, threshold **20%** (shared with the
  Dominican Republic). Reported as the region's functioning register in the
  2025 GFI review.
- **Brazil — collected by the tax authority, not a companies register.**
  Beneficial ownership is reported to the **Receita Federal**, and the
  obligation extends to **foreign entities holding Brazilian assets** or
  carrying out certain operations.
- **Mexico — no single operating register.** Other mechanisms have been
  contemplated, but the 2025 review records no Registro Único in active
  operation. **This is the region's most expensive gap: Mexico is its
  second-largest market.**
- **Chile — in implementation or strengthening**, with no operating register
  confirmed in the sources consulted.

**Measured supply, and it is close to nil.** `registro beneficiario final` →
**1** repository in all of GitHub. There is **no local open-source commons** on
this plane in this region. ⇒ Consistent with **T145**: none of these registers
publishes a downloadable bulk corpus, so none has recruited code.

**The one genuine corpus in the region is Brazil's, and it sits one layer
sideways.** Brazil publishes **CNPJ** corporate data openly, and this KB already
holds the finding — **T142**, pass 23 — that **Brazil publishes an entire
population as open data where nobody else does**, measured on a different plane
entirely. **That is the same corpus-versus-tap distinction this pass arrived at
independently** (T145), found twice in two days by two different measurements.
**Brazil is therefore the region's only buildable public-data engagement**: join
the open CNPJ/QSA structure to BODS with a new mapping modelled on
`openownership/indonesia-bods-mapping` (**MIT**, `master`), then Pattern 83.
⚠️ **Verify the open-data scope before scoping: whether the published CNPJ/QSA
data reaches beneficial owners or stops at the corporate shareholder chain was
NOT established in this pass.**

**Opportunity, in priority order.**

1. **Colombia, procurement integrity — the region's highest-value application.**
   The 5% threshold joined to public contracting data finds bidders who are the
   same people. `mysociety/bluetail` (**MIT**, 1,066 B → canonical **1,020 B /
   `fe2a9817987f`**, 13★) prototyped exactly this — beneficial ownership plus
   contracting data. ⚠️ **Last pushed 2021-06-09: a design, not a dependency.**
2. **Brazil, the CNPJ corpus** (above), subject to the scope check.
3. **Mexico, scoped honestly as a build.** No register means no corpus, no
   artefact and no commons. The engagement is a **private** UBO graph for a
   specific institution — Pattern 86's shape, not Pattern 84's — and should be
   priced as a build from zero, not as a configuration.

⚠️ **Not measured in this region:** Peru, Uruguay, Central America and the
Caribbean. Recorded as informed gaps.
#### Pass 25 (2026-12-06) — the crypto travel rule: Brazil is the region's only real programme, its dates are in four-way conflict, and Argentina has no rule at all

**Instrument — Brazil, the only LATAM travel-rule programme measured.** The
**Banco Central do Brasil** issued **Resolutions 519, 520 and 521 in November
2025**, creating **VASP authorisation** plus a **two-phase travel-rule
rollout** (domestic transfers first). **Full VASP authorisation is due
30 October 2026.**

⚠️ **The rollout dates are in open four-way conflict across secondary sources
and are NOT averaged:**

| Channel | Date given |
|---|---|
| A | Enforceable **2 February 2026**, with a **270-day adaptation period** for existing operators |
| B | Travel rule for **domestic** VASP transfers in force **February 2026** |
| C | Implementation date **2 February 2027** |
| D | Phased implementation **through 2028** |

⇒ **Listed, labelled, unreconciled. Confirm against the BCB resolutions before
quoting any of them** — this KB could not reach the primary text.

**Instrument — Argentina: there is no travel rule in force.** **Resolution
49/2024** sets out originator and beneficiary identification but is **not in
force**; a FATF-based tally counts Argentina among the **four jurisdictions with
no travel-rule framework**. The live obligation is **registration**: **CNV
Resolution 1058/2025**. ⇒ **Selling a messaging build here is building against
nothing** (Pattern 94).

**Instrument — Mexico: late-stage rulemaking.** Authorisation is required for
custody or crypto-linked services offered through regulated entities; there is
**no dedicated AI-specific financial regulation**, with supervisors reviewing
model governance, explainability and bias under existing risk and
consumer-protection rules.

**Market consequence, and it breaks this KB's own LATAM pattern.** Pass 24 and
`legal` 28 both measured **LATAM ahead on the norm and absent in code**. **This
plane does not replicate that**: Brazil is genuinely ahead *procedurally*
(authorisation deadline already past-dated for October 2026) but **the region is
behind on the norm itself** — one real programme, one non-implementation, one
rulemaking. ⇒ **The LATAM-ahead-on-norm finding is plane-specific, not
regional.** Second-order consequence: **phase and jurisdiction must both be
first-class parameters**, because Brazil's own rule distinguishes domestic from
cross-border by phase.

⚠️ **Supply: no LATAM-origin permissive travel-rule repository was found.** The
one architecturally LATAM-adjacent artefact is
`ComplyRail/complyrail-app` — on-chain travel rule for **Stellar anchors**, a
network with heavy LATAM remittance use — and it is **unlicensed**
(`NOASSERTION`, byte-probed). **The region's most relevant artefact has no
grant.**

⚠️ **Not measured: Colombia, Chile, Peru, Uruguay, Paraguay, Bolivia, Ecuador,
Venezuela, Central America and the Caribbean.** Only Brazil, Argentina and
Mexico, all by secondary channel. **Chile and Colombia are the expensive gaps**
— Colombia carried this KB's 5%-threshold procurement-integrity play on the
previous plane.

#### Pass 26 (2026-12-07) — accessibility as a financial duty: the only financial-regulator mandate in the world, and the thinnest code layer measured

🥇 **Argentina holds the single most distinctive instrument of this pass.**
**BCRA Comunicación "A" 7517/2022**, issued **26 May 2022**, published in the
Boletín Oficial **30 May 2022**, folded into the **PUSF** (Protección de los
Usuarios de Servicios Financieros) rulebook. Its operative requirements, as
surfaced through official channels (`bcra.gob.ar`, `argentina.gob.ar/normativa`,
`boletinoficial.gob.ar`):

- **text-to-speech readers in home banking and mobile banking**, with a comment
  to the norm setting **180 calendar days** from 26 May 2022 — **so the deadline
  passed in late 2022; this is overdue, not upcoming**;
- **web accessibility per ONTI Disposición N° 6/19** — a **national** technical
  reference, **not WCAG by name and not EN 301 549**;
- **audio output on ATMs**;
- **staff training in disability perspective and Lengua de Señas Argentina**;
- distribution of service points for maximum coverage.

==> ***!!! **OF EVERY INSTRUMENT MEASURED THIS PASS THIS IS THE ONLY ONE ISSUED
BY A FINANCIAL REGULATOR TO SUPERVISED FINANCIAL ENTITIES. The EAA is horizontal
consumer law that happens to name banking; the BFSG is its transposition; ADA
Title III is general civil-rights law. Argentina's central bank legislated
accessibility AS PRUDENTIAL CONDUCT REGULATION, inside the user-protection
rulebook, with a 180-day clock, THREE YEARS BEFORE THE EAA APPLIED. The buyer is
therefore different: in EMEA accessibility is sold to legal and digital; in
Argentina it is EXAMINABLE BY THE SUPERVISOR.** !!!*** **The deliverable is an
examination evidence pack (Pattern 99), not a remediation report.**

**Brazil** rests on the **LBI (Lei 13.146/2015)**, the Libras law, **Decreto
5.296/2004**, the federal **e-MAG** standard and the CRPD. ⚠️ **e-MAG is binding
on the FEDERAL PUBLIC ADMINISTRATION and the source does not establish that it
applies directly to private banks** — recorded as unresolved, not assumed.
**Colombia:** the concrete web requirement sits in **Resolución MinTIC 1519 de
2020** with **Ley 1712 de 2014**, the Gobierno Digital policy and **NTC 5854**
(the local WCAG 2.1 equivalent) — **all aimed at obligated public entities; no
bank-specific rule was found.** ⚠️ **No information on sanctions for Brazilian
banks was located.**

🔴 **AND THE CODE LAYER, MEASURED IN PORTUGUESE AND SPANISH RATHER THAN ASSUMED
FROM ENGLISH (T175):**

| Query | `total_count` | Best row |
|---|---|---|
| `acessibilidade WCAG ferramenta` | **10** | `GuiaAcesso/...-Plataforma-VIA` — **3★**, NOASSERTION |
| `accesibilidad web herramienta WCAG` | **5** | `manuelfernandezdg/accesibilidadColor` — **2★**, MIT |
| `eMAG acessibilidade governo` | **5** | `lucasm/barra-acessibilidade-emag` — **4★**, MIT, **pushed 2021-08-12** |
| `accessibility mcp server` (English) | **826** | — |

**Twenty rows in the two regional languages against 826 in English, and the
ceiling is a 4★ e-MAG accessibility bar five years stale.** The rest is 0–3★
coursework.

==> ***!!! **THE REGION WITH THE WORLD'S ONLY SUPERVISOR-ENFORCED ACCESSIBILITY
MANDATE HAS ESSENTIALLY NO OPEN-SOURCE CONFORMANCE LAYER IN ITS OWN LANGUAGES,
AND NO AGENT ANYWHERE IMPLEMENTS ONTI 6/19, e-MAG OR NTC 5854. THERE IS NOTHING
TO FORK. A studio serving Argentine or Brazilian banks must bring the
Apache-2.0 engines from the English-language ecosystem and supply the national
reference mapping itself — which is precisely why the mapping table is the
billable artefact.** !!!***

🟢 **This RESTORES the "LATAM ahead in the norm, behind in the code" pattern
that pass 24 and `legal` 28 found and that pass 25 explicitly FAILED to
replicate on the travel rule — and in doing so it CONFIRMS pass 25's conclusion
rather than contradicting it: the pattern belongs to planes where a duty is
cheap to legislate and expensive to tool. Accessibility is the purest such plane
this KB has measured.**

⚠️ **DECLARED GAPS: Chile, Peru, Uruguay and Mexico were not reached on this
plane. No primary regulatory text was read — the BCRA PDF and
`argentina.gob.ar` both failed with `getaddrinfo ENOTFOUND`, i.e. OUTSIDE THIS
SESSION'S ALLOWED NETWORK DOMAINS (T160); probing stopped at the second host per
the inherited discipline. The BCRA requirements above are attributable to
official URLs AS SURFACED THROUGH THE SEARCH CHANNEL, not to a primary text this
pass read.**
#### Pass 27 (2026-12-08) — the shutdown-and-audit duty: LATAM has no instrument, and the honest pitch is better than a manufactured deadline

**Declared gap, stated before anything else: no LATAM financial supervisor's
agent-containment, kill-switch or AI-incident-reporting requirement was found.**
What the searches returned instead was open-finance regulatory maps and
fintech-law commentary — real material, on a different plane.

**What is actually true per country, from this pass's searches:**

- **Brazil** — **no finance-specific AI statute.** Algorithmic transparency and
  automated decision-making in financial services run through **general
  data-protection law plus sectoral financial rules**. What *is* dated here is
  adjacent: **open finance phase 4**, with **credit portability live since
  February 2026** (a customer moves debt between institutions in a fully digital
  automated flow) and **payroll-deducted portability expected November 2026**,
  plus the operational-resilience deadlines this KB recorded at pass 22.
- **Mexico** — **no AI-specific statute for financial institutions**;
  regulation is activity-based and entity-based, with the **2018 Fintech Law**
  as the frame. Two measured failures of implementation: **Article 76 has
  required standardised API data sharing since 2018 and the secondary
  regulation on transactional data is still unpublished** (litigation over the
  omission filed **January 2026**), and the **regulatory sandbox has approved
  not one application**. A Fintech Law update was reported as expected by
  October 2026; **no confirmation that it happened was found.**
- **Colombia** — open finance reportedly **mandatory since April 2026**.
  **Chile** — final rules published **June 2026**, mandatory interoperability
  from **July 2027**. Both secondary-sourced, both on the open-finance plane,
  **neither carrying an AI-agent containment duty.**

⚠️ **This gap is declared at English-language confidence only.** This pass's
searches were English. Passes 22–25 established that a **Portuguese and Spanish
census is mandatory** before declaring a LATAM zero — pass 23 found Brazil
publishing an entire regulated population as open data that an English-language
search had missed entirely. **Closing that is the first task of whoever returns
to this plane.**

**Why the region is still a build, and what to say.** The agentic flow that
LATAM actually has in production is **credit origination and debt portability**
— Brazil's phase 4 is precisely an agent moving a customer's liability between
institutions. That is the exact shape OCC 2026-54's four controls were written
for, and **the obligation it attaches to is a payments and credit rule, not an
AI rule.** So: build the containment harness, attach it to the dated
payments obligation, and state the absence plainly rather than inventing an AI
deadline the client can disprove in one search.

**The sentence that works in a LATAM proposal:** *"No LATAM financial regulator
has issued an agent-containment or AI-incident-reporting requirement that we
could find. We are proposing these controls on engineering grounds and on the
OCC's published list, so that when a requirement arrives the evidence already
exists."* Pattern 106 is this engagement.

**Supply note:** every component in Patterns 101–106 is MIT or Apache-2.0 and
self-hostable, which matters more here than elsewhere — **data-residency
expectations in the region are met by the licence, not by a vendor's regional
cloud.**


#### Pass 28 (2026-12-09) — the post-quantum migration duty: the region with no rule has the most deployment, and it falsifies this KB's own pass-20 law

**The rule does not exist, and the standing rule points the other way.** No
post-quantum instrument was located for any LATAM jurisdiction. The **BCB
security manual (reported version 6.00)** *requires* **RSA-based digital
signatures** and **RSA-plus-elliptic-curve connections**, and **does not mention
post-quantum cryptography at all.** A BCB regulation official is quoted in
March 2026 saying the subject is **emergent and under study** —
*"É um assunto emergente, o Banco Central está estudando"* — and in dialogue
with other regulators. The BCB also took part in a 2022 study on post-quantum
algorithms for **Pix**, with Brazil Quantum, Microsoft and Fenasbac.

**And the deployment happened anyway.** A survey dated **1 Dec 2026** reports:
- **Itaú, Banco do Brasil, Bradesco and Caixa** already negotiating **hybrid
  post-quantum key exchange** on the endpoints tested;
- the **BCB's own website** likewise supporting hybrid key exchange;
- **certificates remaining classical** on the same measurement — **key exchange
  moved, signatures did not.**

Alongside: **ICP-Brasil**, the national certificate-authority framework, is
reported to have **added post-quantum algorithms to its standards in January**;
**Febraban** reports **71%** of Brazilian banks judging quantum computing
relevant in the short or medium term; and a floated proposal would require a
**Pix migration plan**, with pilots by **end-2027** and critical functions moved
in **2028–2030**.

⇒ ***!!! **This falsifies this KB's pass-20 law in the region where the fleet
least expects it.** Pass 20 concluded that **the form of the rule, not its
existence, decides whether code gets written.** Here there is **no rule, and a
standing rule mandating RSA**, and yet this is the region with the most measured
post-quantum cryptography in production. **The cause is not regulation and not
procurement: hybrid key exchange arrived as a DEFAULT in the TLS libraries and
CDNs these banks already run, so it deployed without anyone deciding to deploy
it.** ⇒ **Pass 20's law describes code that someone must choose to write. It
does not describe code that arrives switched on, and a growing share of
security posture now arrives that way.*** !!!***

🔵 **Which inverts the usual LATAM conclusion in this file.** The regional
weakness on most planes is the **code layer**; here the code is *ahead* of three
other regions. **The gap is EVIDENCE.** Four systemically important Brazilian
banks are already hybrid on key exchange and **cannot demonstrate it**, because
the duty that would have made them inventory it does not exist — and the thing
they are *not* ahead on, **signatures (ML-DSA)**, is invisible to them for the
same reason.

🔴 **Chile, Mexico, Colombia and Argentina: NOT MEASURED.** The mandated LATAM
search returned **exclusively Brazilian material**, and a Banxico-targeted query
in Spanish and Portuguese returned nothing on the Mexican side. **This is an
informed gap, not an absence** — and it is the cheapest item this pass leaves
open: one query per country closes it (G28-1).

🔴 **And the Brazilian deployment claim cannot be verified from this
environment** — proven, not assumed: every TLS session from this session
terminates at an interception proxy whose CA is literally named
*"CCR agent-proxy interception CA"*, and most hosts are refused with **403**.
**The plane's sharpest finding has its weakest sourcing, and both facts are
published together** (T214, G28-5).

**Opportunity, placed.** **Sell the inventory, not the migration** — this is the
only region where that is the correct order, and it is the opposite of the pitch
everywhere else. A Brazilian tier-1 bank's first engagement is not "move to
ML-KEM"; it is **"prove what you already have, and find what you have
missed"**: a **CycloneDX CBOM** that distinguishes **key exchange (done, by
default, invisibly) from signatures and certificates (not done, and the harder
half)**. Two concrete hooks: **(a)** ICP-Brasil having added PQC algorithms
means the **certificate path has a national standard to build against** while
the prudential rule is still absent — **a studio can be standards-compliant
before it is regulated**, which is a rare and saleable position; **(b)** the
floated **Pix migration plan** (pilots end-2027, critical functions 2028–2030)
is the instrument to watch, because **Pix is the one system where a Brazilian
cryptographic requirement becomes mandatory for every participant at once** —
and Pix participant integration is work this studio already understands.
⚠️ **Both the Pix proposal dates and the 2026-05 deployment survey are
commercial-blog grade. Quote them as signals, never as commitments.** Pattern
110 and Pattern 112.



#### The delegated layer — LATAM (pass 32, 2026-12-11)

🔴 **This block also closes a three-pass drift in this file, declared rather than
quietly fixed.** Measured before writing: the last pass-numbered block in this
LATAM section was **pass 28**, and **passes 29, 30 and 31 have zero mentions
anywhere in it** — while pass 31's LATAM content was written into
`### Global / cross-region` under the heading *"Reusable identity / KYC
onboarding — LATAM (pass 31, 2026-12-11)"*, where a region filter cannot find it.
**My own sealed prediction `32-P6` said this was a misfile and not an absence; it
is both, and the prediction failed.** The pass-31 block is left where it is —
these files are append-only and renumbering is deleting — and this block restores
the region's own section.

**On the plane itself, the honest finding is that LATAM has no delegated layer
and no equivalent of one.** There is no regional RTS mechanism, no DORA analogue
and no wallet-acceptance deadline. Chambers' Mexico guide records **no dedicated
AI-specific financial regulation**, with authorities applying general risk
management and consumer protection standards instead. UBS names the real
constraints: infrastructure gaps, implementation cost, talent retention and
**regulatory uncertainty**. **That is a measured absence, not a silence** — and it
means the Pattern 133 delegation map has no LATAM edition.

**Where the region genuinely leads, and it is the agent layer:**

- **Brazil** has fully operational data sharing, Pix payment initiation and Open
  Insurance, and is widely treated as a global benchmark; one source puts active
  consents above **128 million**. **Pix Automático** (live since 2025) is a
  recurring standing authorisation that **every participant must support** —
  structurally a scoped, capped, revocable **agent mandate**, which is precisely
  what EMEA is still specifying.
- **Mexico** is the adoption leader by one regional count: fintech AI adoption
  **60% (2025) → 77% (2026)**, against Colombia's 66% (2025). Its open-finance
  infrastructure is still being refined — data quality and a consistent
  bank–fintech API standard are incomplete. **Belvo** launched an **MCP layer
  connecting AI agents to Open Finance data** (August 2026) — **commercial, not
  open source.**
- **Open source**: [`codespar/mcp-dev-latam`](https://github.com/codespar/mcp-dev-latam) (**MIT, 279★**, pushed
  2026-11-13) — MCP servers for Pix, NF-e, banking, fiscal, logistics and
  messaging across **Brazil, Mexico, Argentina, Colombia, Chile and Peru**. The
  region's index is `mswitach/awesome-agentic-commerce-latam` (MIT, © 2026
  CodeSpar) — ⚠️ **written as text, not a link, because `search/repositories`
  cannot see it although it is live (`T245`)**, and ⚠️ **partly self-referential,
  since several listed repos belong to its own author (`3032-G6`)**.

📌 **Engagement shape, and it is the reverse of EMEA's: there is no compliance
clock to sell, and the rail is further ahead than Europe's.** Sell agentic
payments on Pix with a real mandate (Pattern 137). ⚠️ **Evident's AI Index for
LATAM banks (July 2026) ranks 20 major banks on AI maturity across four
pillars — use it for positioning, and note that several regional adoption figures
come from vendor marketing (Akurateco, SoFi, Finnosummit) and are directional
only.**


#### The reserve-and-redemption duty — LATAM (pass 33, 2026-12-12)

🔴 **`www.bcb.gov.br` is policy-blocked (`T253`).** Brazilian normative text was
not read; `normativos.bcb.gov.br` appeared in search results but the host is
blocked at the proxy.

**🥇🥇 The finding that defines this region on this plane: LATAM has the
heaviest stablecoin USE on earth and imposes NO issuer reserve duty at all.**

Brazil's framework, as reported:

| Instrument | Effect |
| --- | --- |
| **Resolutions 517, 519, 520, 521** (10 Nov 2025) | mandatory **VASP authorisation** regime |
| **Res. 520**, effective **2026-02-02** | governance, risk management, cybersecurity, customer protection, **asset segregation** |
| **Res. 521** | treats international payments, **fiat-pegged stablecoins** and **self-custody transfers** as **FOREIGN-EXCHANGE operations** |
| Reporting | detailed virtual-asset **FX reporting from May 2026**; **self-custody wallet holders must be identified** |
| Separately | the BCB **barred virtual assets** from certain regulated cross-border payment services (eFX) |

⇒ 📌 **Brazil did not regulate the issuer's balance sheet. It regulated the
FX perimeter and the counterparty's identity.** There is no reserve composition
rule, no redemption deadline and no attestation duty to implement — so the
`33.2` attestation pipeline **has no Brazilian buyer**, and the buildable duty is
**FX classification and reporting**. The BCB's stated motivation was scams and
money laundering, after public consultation and concern about stablecoin
dominance in Brazilian flows.

**The rest of the region.**

| Country | Status as measured | Conflict? |
| --- | --- | --- |
| **Mexico** | still under the **2018 Fintech Law** (CNBV + Banxico); a stablecoin-specific framework is **proposed, not enacted** | sources split on "moving towards" vs "if enacted" — printed in `33.11` |
| **Argentina** | **CNV registration mandatory for all VASPs**; FX controls apply; **central bank authorisation** for significant monthly volumes | — |
| **Colombia** | 🔴 **sources directly contradict**: "converging on a FATF-aligned VASP regime with Chile and Peru" vs **"no dedicated VASP licensing framework"** | **unresolved**, `33.11` |

**Utilisation, which is where the region actually leads.** Stablecoins are
**more than 60% of Argentina's crypto volume**. Mexico is the world's largest
single remittance corridor — **USD 61.8bn** inbound in 2025, down **4.5-4.6%**
year on year, the largest fall since 2009 — and **Bitso settled roughly 10% of
US-Mexico remittances on stablecoin infrastructure in 2024**. Growth is reported
in **non-US corridors**: Guatemala, Honduras and El Salvador posted double-digit
gains, plus intra-LATAM flows. AI adoption in financial services: **Mexico 60%
-> 77%** in a year (Finnovista Fintech Radar), **Colombia 66%** (2025).
**Evident's AI Index ranks 20 major Latin American banks** on transparency,
leadership, innovation and talent.

**🔴 Supply: one artefact, and it is archived.** The only LATAM-origin repository
located on this plane is
[`solanabr/solana-stablecoin-standard`](https://github.com/solanabr/solana-stablecoin-standard)
— **MIT**, 10★, **ARCHIVED**, last push **2026-03-23**. It is a **token
standard**: neither a payment rail nor a reserve tool. ⇒ **This falsified half of
`33-P7`, which predicted LATAM would supply rail code.** It supplied neither
rails nor reserves, and then stopped. 📌 **The region with the highest
stablecoin utilisation on earth has one archived MIT repo on the duty.**

**Opportunity, placed — and it is NOT the attestation pipeline.** Build the
**Res. 521 FX-classification and reporting layer**: decide whether a given
transfer is an FX operation, identify the self-custody counterparty, and file
the detailed report that became due in **May 2026**. That duty is live, dated,
unserved by any open code, and it is the only stablecoin obligation in the region
that actually exists. **Selling a reserve-attestation dossier into Brazil sells a
compliance Brazilian law does not require** — the same error `legal` pass 37
found when an Annex III dossier was aimed at a private law firm.
#### The scored person's three duties — LATAM (pass 34, 2026-12-12)

🥇🥇🥇 **The region with the weakest personal right has built the most advanced
portability on Earth — and it is the only one that moves the OBLIGATION rather
than the record.** `34-P7` predicted exactly this inversion and it HIT.

**Brazil — portability of the credit itself.** Open Finance Brasil is five years
old, and in **February 2026** it went beyond data: **credit portability for
unsecured personal loans went live 2026-02-02**, after a pilot from early
November 2025, with **27 institutions** — banks, fintechs and cooperatives —
enabled. Reported rule: **Resolução Conjunta nº 15/2025**. The request is made
in the app of the *destination* institution, consent under Open Finance is the
load-bearing step, and **cancellation is possible only before settlement
begins**. Reported next phases: federal public-sector *consignado* testing from
**August 2026** and public launch in **November 2026**, which requires
integration with **Serpro and Dataprev** to check the eligible payroll margin;
real-estate credit later, undated. ⚠️ The November launch is **unverified**
(`34.15`) — `bcb.gov.br` and `gov.br` were both refused (`34.12`). Reported
benchmark: **20–25 days** for the same move outside Open Finance.

📌 **Every other regime measured this pass moves DATA so the customer can shop.
Brazil moves the LOAN.** §1033, FiDA, CDR and the Account Aggregator framework
all port records; Brazil ports the contract. **That is a categorical difference
and it is the single most commercially significant regional fact in this pass.**

🔴 **And the personal right behind it is the weakest of the four regions.**
`legal` `3038` measured it: LGPD **art. 20** grants review of automated
decisions, but the words **"by a natural person" were VETOED and the Congress
upheld the veto on 2019-10-02** — so in Brazil **the review may lawfully be
performed by another machine**. The veto's stated reasons were the cost to
business models, **especially startups**, and harm to **credit risk analysis**.
⇒ **The country that ports credit fastest is the country that owes the least
explanation for refusing it.**

**Mexico — the duty exists and the regulator is being sued for not writing the
rules.** This closes `legal`'s four-pass-old `3038-G7` for this domain.
**Ley Fintech art. 76** (2018) obliges banks and fintechs to share data over
standardised APIs, distinguishing open, aggregated and transactional data, with
**art. 77** clearing the bank-secrecy objection in advance. Delivered: **open
data rules only** (CNBV, 2020) plus **four aggregated-data APIs** authorised by
Banxico in 2021–22. 🔴 **The transactional-data rules do not exist. The statutory
24-month deadline expired in March 2020 — more than six years overdue** — and in
**January 2026 a group of entrepreneurs filed an *amparo*** against the CNBV,
Banxico and the SHCP over the omission. The CNBV announced an intended
comprehensive review at Fintech México Festival 2026, undated.

Adoption context, secondary: **Mexico 60 % → 77 %** AI adoption year on year;
**Colombia 66 %** (2025); fintech took **61 %** of 2025 LATAM venture investment.

##### Opportunity — LATAM

**Two completely different sales.** In **Brazil**, the asset is the
*destination-side* journey — eligibility, margin checks against Serpro/Dataprev,
and the pre-settlement cancellation window — and the permissive supply is real
but small and MIT (`Pattern 149`). In **Mexico**, the opportunity is the
**transactional-data API that the law requires and the regulator has not
specified**: anyone who builds against art. 76's categories now is building the
reference implementation for a rule that is six years late and under litigation.
⚠️ **Price the regulatory risk explicitly** — this is the one market measured
where the duty's *content* is being decided in court.


#### Pass 35 (2026-12-13) — open banking: LATAM runs the largest deployment on Earth and publishes it with no licence

🥇🥇 **Brazil is the deployment leader of this plane on every measure except
cumulative consents, and the gap is not small.**

| Measure | Figure | As of | Source channel |
|---|---|---|---|
| Active consents | **288.2 million** (+7 % on September) | **October 2026** | BIP study via `letsmoney.com.br` |
| Active consents | **288 million** (up from 62 M in Dec 2024) | **November 2026** | Ozone API regional report |
| Active consents | **208.79 million** | **2026-07-31** | the official dashboard, quoted |
| Total consents | **240 million** (+54 %) | **2026-08-31** | Exame |
| Participating institutions | **~800** | October 2026 | BIP |
| Customers reached | **>146 million** | November 2026 | Ozone API |
| API traffic | **>8 billion calls per week** | November 2026 | Ozone API |
| API calls | **221.4 million**; **18.5 million** successful payment-API transactions | September 2026 | BIP |
| Pix | **79.8 billion transactions / R$35.36 trillion** | **2025** | via Avante Ventures |

⚠️ **The four consent readings are NOT reconciled and are printed as published**
(`3035-G6`): `openfinancebrasil.org.br` and `www.bcb.gov.br` are both refused by
this session's network policy, so the official dashboard could not be read
directly. Note also that **"fulfilled" (cumulative) and "active" (standing) are
different kinds of count** — which is what decides whether Brazil or India
"leads" this plane at all (`intel/trends.md` `35.9`).

🔴🔴 **And the finding a studio can act on this week: the estate implementing all
of that carries no grant.** `OpenBanking-Brasil` publishes **13 repos / 483
stars** in the plane's census, and **only `fin_search` and `suporte` are MIT**.
`areadesenvolvedor` (181 ★), `mock-api` (91 ★), `specs-seguranca` (70 ★),
`openapi`, `massadedados`, `applications-exemplo`, `mqd-client` and
`conformance` have **no `LICENSE` file at all** — verified by **`git clone`**,
not by API metadata: `OpenBanking-Brasil/conformance` is **2,037 files, 2.66 MB,
pushed 2026-12-11**, and contains no `LICENSE` or `COPYING`. ⇒ 🎯 **The largest
open-finance deployment on Earth cannot be built on by Globant from its own
regulator's code.** Use `aws-samples/openbanking-brazilian-auth-samples`
(**MIT-0**, 145 ★), `ranierimazili/o2b2-auth-server` (MIT),
`knuppe/openbankingbr` (MIT), `skalena/openbankingBR` (Apache-2.0) — see Recipe
`P35-3`.

🥇🥇 **The single most sellable number this pass found, and it is LATAM's:**
a **Zetta** study reported via Exame found **61.5 % of Open Finance API queries
return data that has not changed** since the previous call. Against ~800
institutions and >8 billion calls a week, **the majority of the largest
open-finance traffic on Earth is redundant.** 📌 **This is not an AI opportunity —
it is caching, change detection and event notification — and that is exactly why
it closes: the baseline is published, the saving is measurable, and the success
metric writes itself.** `OpenBanking-Brasil` already has
`poc_notificacoes_eventos` and `mqd-client` (the quality engine) in the open, and
**both are unlicensed**, so the layer has to be built rather than adopted.
Recipe `P35-3` builds it from the MIT-0 AWS samples.

🌏 **Chile is the region's permissive counter-example, and it exists BECAUSE
there was no mandate.** `kaihv/open-banking-chile` (**MIT**, **235 ★**, pushed
2026-05-13) is a set of scrapers for Chilean banks — **the largest permissive
repository on this plane anywhere in LATAM**, and it was written because no
compulsory API existed to call. ⇒ 📌 **A neat local inversion of `3035-R2`:
where the state does not impose an interface, the community builds ONE shared
substitute; where the state does impose one, every obligor publishes its own
estate.**

**Wider AI-in-finance context.** **Mexico**: AI adoption in financial services
rose from **60 % (2025) to 77 % (2026)** per Finnovista's Fintech Radar (+17 pp
in one year); **Colombia** was **66 %** in 2025. Mexico still has **no dedicated
AI-specific financial regulation** — authorities are applying existing model-
governance, explainability and bias expectations under risk and consumer-
protection rules (Chambers). **Evident** published a LATAM Banking AI Index in
July 2026 ranking 20 major banks. Barriers named for the region: infrastructure
gaps, implementation cost, talent retention and regulatory uncertainty (UBS);
and disparities in **regulatory maturity across the region** are flagged as a
2026 financial-stability risk. ⚠️ Finnovista and Akurateco figures are
vendor-linked and indicative.

#### 2026-12-15 (pass 36) — the reading duty

🔴 **LATAM is non-zero on this plane and the presence is WORTHLESS as substrate —
and that is a measured finding, not a shrug (`36.12`).** `36-P7` predicted
"non-zero but documentary". **Wrong in the mechanism, and the real shape is
worse than predicted:** `lavado-de-activos in:name,description` returns **32
repos** whose entire top-eight runs **0–1 ★ with NOT ONE licence between them**,
and whose descriptions name themselves: *"Proyecto académico de minería de
datos"*, *"Proyecto Lavado de Activos"*, *"Proyecto de detección de lavado de
activos"*. **It is student coursework.** `lavado de dinero` = 49 and `pld-` /
`uif` probes add nothing with a licence.

**GAFILAT — the regional FATF-style body — has ZERO substrate.** `gafilat` = 2,
and **both hits are the same SourceForge SVN mirror junk**
(`fakefobia/https-svn.code.sf.net-p-gafilat-org-openproject-...`, GPL-2.0, 0 ★).
**That is a measured institutional absence: the regional AML body has no open
technical estate at all.**

📌 **Fifth consecutive confirmation across this fleet that a region is not thin
but THIN ON AN AXIS.** The same Brazil that is a world reference for open
finance — Banco Central's phased Open Finance, now in credit and payroll
portability phases — contributes **nothing** to the sanctions-screening plane
next door. **Do not generalise "LATAM is behind" from a plane census; name the
plane.**

**Opportunity, and it is real precisely because the substrate is empty.** No
finance-specific AI statute in **Brazil** (oversight runs through **LGPD
Art. 20**), **Mexico** (activity- and entity-based regulation applied instead)
or **Colombia** (the regulator audits AI use with no dedicated law), while
**Colombia made open finance mandatory by Decree 0368 in April 2026** with
standards still being written, and **Mexico's 2018 Ley Fintech still awaits its
open-data secondary rules**. Finnovista's 2026 radar reportedly puts **77 % of
Mexican fintechs already using AI operationally** — adoption well ahead of
rules. ⇒ **The LATAM engagement is greenfield compliance tooling built from
North American substrate (Pattern 149) and localised, because there is no
regional stack to extend and no regional rule to conflict with yet.**

#### Pass 37 (2026-12-15) — rail tooling, yes; reference data, zero

**Sealed in advance and confirmed: LATAM is non-zero OFF the plane and zero ON
it** (`37-P6`). The region has real, permissively-licensed payment-rail code:

| Repo | Licence | ★ | Pushed | What it is |
|---|---|---|---|---|
| [guibranco/PIX-BACEN-SDK-dotnet](https://github.com/guibranco/PIX-BACEN-SDK-dotnet) | **MIT** | 21 | 2026-12-14 | PIX/SPI contracts from the Banco Central `pix-api`, .NET — **alive, pushed yesterday** |
| [aws-samples/pix-proxy-samples](https://github.com/aws-samples/pix-proxy-samples) | **MIT-0** | 33 | 2025-12-19 | AWS reference build for the PIX proxy |
| [EnssureIT/faz-um-pix](https://github.com/EnssureIT/faz-um-pix) | NONE | 45 | 2020-11-26 | JS PIX transaction generation — most-starred, **no licence, dead 6 years** |
| [carlosupreme/cep-query-payment](https://github.com/carlosupreme/cep-query-payment) | **MIT** | 5 | 2025-11-30 | Laravel package querying/verifying **SPEI** (Mexico) payment status |
| [piovani/pix_fake](https://github.com/piovani/pix_fake) | Apache-2.0 | 5 | 2026-12-15 | Wallet built against **mocked** Bacen endpoints — pushed today |

**And zero ISO 20022 reference-data or validation repos from the region.** PIX
and SPEI are ISO 20022-derived, yet every LATAM artifact is a **client of a
national rail**, never a model of the standard.

📌 **FIFTH consecutive confirmation of the fleet's most reused result — a region
is not THIN, it is THIN IN AN AXIS.** Brazil is a world reference in instant
payments and has **nothing** on the message-standard plane one step away; in
`legal` p41 the same Brazil was a world reference in e-filing and absent on the
WIPO plane. **The axis changes, the shape does not.**

**Regulatory position, and the sources disagree.** Legal sources report that as
of March 2026 **Brazil has no enacted finance-specific AI statute** (PL
2338/2023 would add risk-based obligations if passed) and **Mexico has no
AI-specific binding framework**, with **CNBV** supervising under the **2018
Fintech Law** and Banco de México issuing generative-AI guidelines. 🔴 **A
vendor blog calls BCB and CNBV "the most prescriptive AI regulators of 2026",
which directly contradicts the legal sources. Carried as `3037-G2`, OPEN — and
the Galileo-sourced "77 % of Mexican fintechs" adoption figure is not quotable.**

⇒ **Opportunity: LATAM buys rail integration, not standards work.** The
assembly in Pattern 151 localises to PIX through the MIT `PIX-BACEN-SDK-dotnet`,
and the honest pitch is **"we extend your rail client with message intelligence"**,
not "we implement ISO 20022", which no regional substrate supports.


#### Pass 38 — the `auth.*` / card-rail plane (2026-12-15)

**LATAM is non-zero off-plane and zero on-plane, for the fifth consecutive
pass — and this time the AXIS was named before measuring** (`38.7`): LATAM's
ISO 20022 presence is **payment-rail client code, never regulatory-message
code**, because LATAM regulators do not publish `auth.*` schemas to build
against.

**Measured, all certified:** `piovani/pix_fake` (Apache-2.0, 5 ★, pushed
2026-12-15 — a wallet against mocked Bacen DICT/SPI infrastructure),
**`openspb/isox` (MIT, 2 ★, pushed 2026-12-04 — an ISO 20022 codec for SPI/Pix
envelopes in Elixir, the closest thing in the region to real standard work)**,
`vieiraes/bacentools` (Apache-2.0, 1 ★, pushed today),
`pedrosgmagalhaes/pix-engenharia-reversa` (MIT, 0 ★),
`DanMR8/mcp-banxico-sie` (MIT, 0 ★ — MCP over Banxico's SIE API, 17 tools).
`SPEI banxico` census = **10 results**, head at 1 ★. 🔴 **On-plane `auth.*`
regulatory-message repos: ZERO.**

**Regulation.** Brazil has **no finance-specific AI statute** as of 2026 —
automated decisions fall under data-protection law — while being the region's
most mature open-finance regime (**Open Finance Phase 4** active in 2026: credit
portability, payroll portability, payment initiation without redirection).
Mexico has **no binding AI framework for financial institutions**; supervision
is activity-based, though the CNBV authorised an AI-model independent investment
adviser (FIDUZ) in May 2026. Mexico's 2018 Fintech Law still **lacks secondary
technical rules** for transactional and aggregated account data, so banks build
bilateral APIs instead. ⚠️ A claim that Brazil embedded "explainable AI"
principles into Open Finance **could not be traced to primary regulatory text
and is not carried as fact.**

**Opportunity:** `openspb/isox` proves the regional capability exists and is MIT.
**The LATAM offer on this plane is PIX/SPEI message tooling with an AI
enrichment layer — not regulatory reporting, which has no local schema to
report against.** Pricing an `auth.*` engagement in LATAM means pricing EMEA's
`prowide` base plus schema work, with no regional substrate to reuse.

#### Pass 39 (2026-12-15) — securities post-trade settlement

🔴 **ZERO on-plane securities settlement substrate in LATAM — measured, with the
channels named.** This is the **sixth consecutive pass** in which LATAM is
non-zero off-plane and zero on-plane, and as before the useful form is the axis,
not the zero:

- `b3 clearing in:name,description` = **2 results**, of which the only live
  artefact is **`api-evangelist/b3-exchange`** (1 ★, no licence) — a
  **third-party API profile of B3, not settlement code**.
- `indeval in:description` = **1 result**, and it is **off-domain** (a dietary
  supplement page), i.e. the Mexican CSD acronym is **not a usable census
  channel at all**.
- No repo was found whose description names a LATAM CSD, clearing house or
  settlement instruction flow and that carries code.

**The axis, stated as in prior passes:** LATAM's open financial substrate is
**payment-rail and open-finance client code** — PIX, SPEI, consent and API
plumbing — and **never market-infrastructure code**. Brazil is a world reference
on the *payments* side and **absent from the post-trade plane next door**,
which is now the KB's clearest repeated instance of **a region being thin in an
axis rather than thin overall.**

**What LATAM does have, dated (secondary sources):**

- **Brazil:** Open Finance is mandatory and phased; **Phase 4 is active in 2026**,
  adding credit portability, payroll portability and **payment initiation
  without redirection**. One vendor report puts active consents at **288 m in
  November 2026**, up from **62 m in December 2024**. 🔴 **Vendor figure, no
  methodology seen — not for client quotation.** IDB research links Pix usage to
  a material rise in access to financial services.
- **Chile:** CMF **finalised its open finance rule in June 2026**, with
  **mandatory interoperability from July 2027**.
- **Colombia and Argentina** are building open finance on Brazil's model.
- **Mexico:** open finance has a legal basis but **incomplete secondary
  regulation**, and implementation has stalled. 🔴 **Sources conflict on AI:**
  two independent law-firm sources say **no AI-specific binding statute** applies
  to financial institutions or fintechs, while one vendor piece describes 2025
  Fintech Law amendments adding risk-based AI rules. **The conflict is published
  unresolved; the primary text was not reachable.**

**Opportunity:** do **not** sell a settlement migration into LATAM — there is no
local clock and no local substrate. **Sell the open-finance and instant-payment
layer, where the region leads**, and treat tokenised-securities work as an
EMEA-anchored offer delivered from LATAM. The one genuinely regional post-trade
opening is **Brazil's B3 as an integration target with no public tooling** — a
greenfield, priced as a build.


#### Pass 40 (2026-12-15) — retail insurance claims

**LATAM: the search channel is GREEN and the on-plane substrate is ~3 ★. This is
a MEASURED near-zero, not an untested one.**

**Positive control run first, and it changed the method.** Before any LATAM
conclusion: `contabilidad in:name` = **5,472** (channel alive), but
`español in:name` = **0**, `português in:name` = **0**, `cobrança in:name` = **0**.
🥇 **GitHub's `in:name` index returns ZERO for terms containing non-ASCII Latin
diacritics.** ⇒ **A Spanish/Portuguese census must use UNACCENTED spellings or it
manufactures an empty region.** Had this pass queried `apólice` or `cobrança`,
LATAM would have been written up as a desert for purely orthographic reasons.
📌 **New standing instrument: for Latin-script non-English censuses, run the
accented AND unaccented spelling of the same word as paired controls. The
`legal` pass established that CJK tokenises correctly; Latin diacritics do NOT,
and that is the opposite failure.**

**Measured with valid (unaccented) channels:** `siniestros in:name,description`
= **1,000+**, `seguros in:name` = **5,801**, `sinistro in:name,description`
= 306, `apolice in:name` = 125. **The volume is real; the on-plane content is
not.**

| Finding | Evidence |
|---|---|
| **`siniestros` does not mean insurance claims in this index** | The head and 4 of the top 6 are **road-traffic accident analytics** (*siniestros viales*) — city open-data exercises on Buenos Aires (CABA) crash data, at 2–5 ★ |
| **Bootcamp monoculture** | `JimeFioni/PI-02-Siniestros-Viales` (5 ★), `Jeremias44/AnalisisSiniestrosVialesPI2` (3 ★), `JavierEdgarEsteban77/PI02-Siniestros` (2 ★, MIT) are **the same assignment** — "Proyecto Individual 2", Henry Labs |
| **`seguros` is a same-language homograph** | It is both "insurance" (noun, pl.) and "secure/safe" (adjective, pl.). The census returns `jcduro/Generar_Contrasenas_Seguros_Python` — a **password generator** — at 6 ★ |
| **Genuinely on-plane LATAM assets** | `i4pro-ariasilva/radar_sinistro` (**1 ★, MIT**, 2025-10-11, from the **I4PRO** Brazilian insurance-software hackathon) and `henriquerrodrigues/Projeto-ML-Seguranca` (**2 ★, MIT**, 2026-11-30) |

⇒ **Total verified on-plane LATAM substrate: 3 ★ across 2 repos.** 📌 **New
contaminant sub-kind: the SAME-LANGUAGE HOMOGRAPH.** `semt` (pass 39) was
contaminated across languages (Turkish vs ISO message name); **`seguros` is
contaminated WITHIN Spanish by its own adjective.** A translator cannot help; only
a disambiguating second term can.

**Regulation and market.**

- **Supervisors are watching, none has ruled.** LATAM insurance supervisors are
  already observing AI use in **pricing, claims handling and customer service**.
  **Chile's CMF states it has issued NO AI-specific requirements** for insurers,
  relying instead on **operational-risk and cybersecurity rules** — the most
  explicit "no rule yet" on record this pass.
- **No SUSEP (Brazil) or CNSF (Mexico) instrument on AI in claims was located.**
  **Declared as a measured gap.** An academic reference points the region at the
  **EU AI Act (Reg. 2024/1689)** as a template — *a European instrument, not a
  Latin American one.*
- **Reporting and audit requirements are tightening in Mexico, Brazil, Chile and
  Colombia** (Celent), and **LATAM insurers are forecast to raise technology
  spend 38 % through 2029.**
- Commercial hook: insureds with a **fast, transparent claim renewed at 40 %
  higher rates** (McKinsey) — **the claims experience is a retention lever in
  this region specifically, which is a revenue argument rather than a compliance
  one.**

🥇 **The LATAM opening is the only region where the business case leads with
RETENTION rather than compliance** — no AI rule to comply with (CMF explicitly),
tightening audit requirements, 38 % rising tech spend, and a measured 40 %
renewal uplift from fast claims. **Sell claims speed as a revenue instrument
here.** 🔴 **And expect to build everything: 3 ★ of regional substrate means no
Spanish/Portuguese-language claims tooling to reuse, and the one institutional
signal is a vendor hackathon (I4PRO), not a platform.**

📌 **FIFTH consecutive confirmation of the fleet's regional law: a region is not
thin, it is thin ON AN AXIS.** The same LATAM that is a world reference in
e-filing (`legal`) and open banking (earlier passes here) has **3 ★** on retail
claims.

#### Pass 41 (2026-12-18) — mortgage AI: Brazil and Mexico lead adoption, nobody regulates it, and the headline number is unusable

**Adoption: LATAM is the region where this plane's commercial story is strongest
and its regulatory story is thinnest.**

- **Moody's (August 2026)** holds that AI will improve credit outcomes in Latin
  America but that gains will be **uneven and slower than other regions**, with
  **Brazil and Chile leading**.
- Regional trade analysis anticipates **Brazil and Mexico leading mass adoption
  of AI in the mortgage sector**.
- 🔴 **One widely-repeated figure is DISCARDED, not repeated:** a cited projection
  of mortgage approvals rising "from US$9.2 million in 2024 to over US$177
  million in 2026" **carries an evident scale or unit error** (these magnitudes
  are implausible for any national mortgage market). **It is recorded here as
  unusable and is deliberately NOT carried into any Globant-facing figure.**
- **Mexico:** BBVA announced it will channel **more than 120 billion pesos** into
  the real-estate sector in 2026, with explicit digitalisation of its mortgage
  business. Market weighted mortgage rate cited around **9.99 %**; Forbes México
  expects gradual rate reductions.
- **Colombia:** the **LQN** platform, used by major Colombian and Mexican
  mortgage companies and brokers, has added a chat assistant for process
  questions.
- **Brazil:** **Creditas** uses AI models to assess people without traditional
  credit scores — **general credit, not mortgage-specific**, and labelled as such.

🔴 **Regulation: NO AI-specific mortgage or housing-credit rule found in Brazil,
Mexico, Colombia or Chile.** 📌 **Combined with Moody's structural-gap finding,
the LATAM shape is the inverse of EMEA's: the strongest commercial pull and the
weakest regulatory scaffolding, which means the governance artefacts are sold on
COUNTERPARTY and reputational risk, not on compliance deadlines.** 🔴
**Environment note, 24th consecutive pass: `planalto`, `gov.br` and `in.gov.br`
are refused by this environment's network policy, so Brazilian primary law was
not read — this is an environment limitation, not an absence of research.**

🔴 **Supply side: ZERO on-plane LATAM repositories found.** Searches surfaced
commercial platforms (LQN, Creditas, Kredi) with **no open-source mortgage code
attributable to the region**. **Declared as a measured absence.**



#### Pass 42 (2026-12-19) — filing: Brazil publishes the same data as Korea and has 1/420th of the substrate, and the variable is the interface

**Plane: statutory structured filing.** Sealed envelope `7753aa4539a4`.
**Substrate measured: Brazil 3 ★ / 6 repos · Mexico 0 ★ / 1 repo. The thinnest
regional tier on the plane — and it is a MEASUREMENT, not a silence.**

🥇 **The tier was invisible in English and appeared in Portuguese.** Per the
`legal` pass-43 carry-in, the census was re-run in the language of the market.
**`XBRL brasil` returns 0.** `CVM demonstracoes financeiras` returns **4** and
`ITR DFP CVM` returns **11**:

| Repo | ★ | Licence | Pushed |
|---|---|---|---|
| [`MarchPy/Falcon`](https://github.com/MarchPy/Falcon) | 2 | **none** | 2026-06-22 |
| [`drsansao/cvmpy`](https://github.com/drsansao/cvmpy) | 1 | MIT | 2025-01-09 |
| [`LsRuaro/projeto-dados-cvm`](https://github.com/LsRuaro/projeto-dados-cvm) | 0 | MIT | 2026-09-20 |
| `PulseDataLabs/PulseBalancos` | 0 | **none** | **2026-12-14** |
| `Cearafinance-Tech/financas-hub` | 0 | **none** | 2026-09-04 |
| `marcosgfilho1/credit-radar-cvm` | 0 | **none** | 2026-12-02 |

**Six repositories, four with no licence file, none above 2 ★, and every one of
them is the same artefact: an ETL pipeline that downloads CVM's yearly ZIPs and
flattens them.** ⚠️ **Positive control `demonstracoes` = 703, so these small
numbers are measurements. An English-only census would have recorded LATAM as
zero; it is 3 ★. That distinction is the difference between "unmeasured" and
"measured thin", and this KB has now paid for the lesson twice.**

**Mexico: one repo, and it is not AI.** `eddedd99/reporte_B1621` (MIT, 0 ★,
2021-10-13) generates the CNBV's **B-1621** regulatory report from XLS to TXT.
🔴 **Searched and not found: any maintained Mexican filing substrate.**
⚠️ `CNBV` unqualified returns 117 results, but the specific query
`CNBV reporte regulatorio` returns **1** — **per this KB's own standing rule the
unqualified count is index noise and is not quoted as a finding.**

🥇🥇 **The mechanism, and it corrects an imported law.** This pass imported
`3043-R2` from the `legal` line — *"a rich tier follows the obligant publishing
a consultable SERVICE, not a TEXT"* — and measured it across five registers with
an identical duty. **Korea's FSS publishes a keyed query API: 1,259 ★.
Brazil's CVM publishes the same financial statements as periodic ZIP archives:
3 ★. A ratio of 420 : 1 on the same obligation, with licence, language, market
size and regulatory stringency all held loosely constant.**

📌 **But the polarity INVERTS by regime inside one country, and that is the
correction.** `legal` pass 43 found **Brazil the WINNER** of its plane precisely
because Siscomex *is* a consultable service. Here Brazil is the loser. ⇒ **"The
obligant publishes a service" is a property of the (country, REGIME) pair, not
of the country. The same state runs a queryable customs service and a filing
cabinet for securities disclosure.** The two industries agree on the mechanism
and disagree on the unit; the unit is the fix.

**Opportunity, concretely.** (1) 🥇 **The highest-leverage open-source
contribution available anywhere on this plane is a licensed, maintained
Brazilian CVM client** — six people have built the same ETL privately and none
of them licensed it. (2) **Price a Brazilian or Mexican filing engagement with
the ingest as a BUILD**, not as a dependency: there is nothing adoptable.
(3) **The regional argument to make to a client is the interface, not the
backlog**: CVM's data is complete and public; it is the *query layer* that is
missing, and that is a tractable deliverable.

⚠️ **Sourcing, as reported.** **Mexico has no dedicated AI-specific financial
regulation** (Chambers *Fintech 2026*, Mexico): authorities review model
governance and bias under existing risk and consumer-protection rules.
Finnovista's Fintech Radar via Finnosummit puts **Mexican fintech AI adoption at
77 % for 2026, up from 60 % in 2025**, against **66 % for Colombia in 2025** —
**single-radar figures, directional only.** Evident's **AI Index for Banks,
LATAM edition (July 2026)** ranks 20 major Latin American banks. The **IDB**
contributes a perspective on AI for supervision to the CCAF 2026 report.
**Regional regulatory fragmentation is the most-cited barrier.** No primary
regulatory text was read.

#### Pass 43 (2026-12-19) — missed deadlines: LATAM holds 71 % of the plane's mass, and an English-language census cannot see any of it

**Plane: the late-filing penalty, the extension, the cure.** Sealed envelope
`90d67f64ac90`. **LATAM holds 10 of the plane's 42 repositories and 178 of its
249 stars — 71.5 % of the entire plane's mass.**

🥇🥇 **`43-P6` confirmed decisively, and the number is larger than predicted.**
The envelope predicted that *"at least one on-plane artefact is found ONLY by a
Portuguese- or Spanish-language query."* What was found is **the head of the
whole plane**:

| Query | Language | Repos returned | Largest result |
|---|---|---|---|
| `business day calendar holiday finance` | English | **2** | 1 ★ |
| `bizdays` | Brazilian coinage | 33 | 🥇 **96 ★** |
| `ANBIMA feriados` | Portuguese | 9 | 16 ★ |

**[`wilsonfreitas/python-bizdays`](https://github.com/wilsonfreitas/python-bizdays)
(96 ★) and [`R-bizdays`](https://github.com/wilsonfreitas/R-bizdays) (59 ★) are
the two largest artefacts on this plane — 155 ★ — and the English-language query
returned NEITHER.** Both are built around the **ANBIMA** Brazilian banking
calendar (2001-2078). 📌 **Second independent reproduction in two passes:**
pass 42 measured LATAM at 0 ★ in English and 3 ★ in Portuguese on the filing
plane; `legal` found its only rich tier solely under `NCM`,
`classificação fiscal` and `SISCOMEX`. **A GitHub census run only in English
does not measure the world; it measures the Anglosphere — and this pass it would
have reported the plane's leader as a 27 ★ unlicensed American library.**

**The nine-implementation finding, and what it measures.** `feriados-anbima`
**exists nine times** — `ianliu` (GPL-3.0, 16 ★), `philss` (Elixir, unlicensed),
`lsevero` (Clojure, EPL-2.0), `felipao7` (MIT), `gsilvasouza`, `tioguil` (Java),
`DjalmaGodinho`, `MaisDennis`'s hand-maintained JS array (5 ★), and `igorgbr`'s
Elixir calendar port (MIT). **Nine parties wrote the same scraper, in six
languages, against one HTML page.**

**ANBIMA publishes a page. It has no API.** That is the whole cause, and it is
the counter-example that **refutes `3043-R2`** and produces `3043-R1` /
`3043-R2'` — see `intel/trends.md` §35. ⚠️ **Evidential limit, stated:**
`www.anbima.com.br` returned **`connect_rejected, HTTP 403`** in this
environment, so **the page itself was not read.** The redundancy finding rests
on the nine repositories, not on inspecting what they scrape.

⚠️ **Licence caveats that matter commercially, measured not assumed:**
`python-bizdays` cuts to **960 B** — the ten words *"COPYRIGHT HOLDERS BE LIABLE
FOR ANY CLAIM, DAMAGES OR OTHER"* are **missing from its warranty disclaimer**.
`R-bizdays` ships a **92-byte pointer file, not a grant.** `mgfacioli/br-market-calendar`
is **MIT with the sublicensing clause removed** (937 B). `philss/feriados-anbima`,
`MaisDennis/feriadosBrasilArray` and `4rozzas/calendario-fiscal` have **no licence
file anywhere in their trees** (`ls-tree` enumerated, not guessed). 🔴 **Of 178
LATAM stars, only 2 ★ sit on a canonical, unabridged permissive licence
(`igorgbr/bizdays` and `felipao7/feriados-anbima`).** The opportunity is not
"LATAM is well covered" — it is **"LATAM owns the only proven substrate on this
plane and almost none of it is cleanly licensed."**

🔴 **Spanish-speaking LATAM: searched and essentially empty.**
`vencimento obrigacoes fiscais calendario` returned one unlicensed repository
(`4rozzas/calendario-fiscal`, pushed 2026-12-13);
`multa atraso entrega obrigacao acessoria` and `prazo entrega SPED DCTF` both
returned **`total_count: 0`**. **Mexico, Colombia, Chile and Argentina have no
open market calendar, no penalty calculator and no filing tracker.** Declared.

**Adoption and regulation re-measured this pass (secondary; see `intel/trends.md` §38):**
**Mexico legislated Open Finance first and stalled** — mandated in **2018**, and
as of early 2026 **only the open-data obligations are fully operational**; the
2018 Fintech Law still bars regulated institutions from offering virtual-asset
services directly, and authorities police model governance, explainability and
bias **under existing risk and consumer-protection rules with no dedicated
AI-finance regulation**. **Brazil leads the region on open finance**, with
consent-based sharing driving real personalisation (Bradesco runs open-finance
data through its own credit engines) under **LGPD** plus Central Bank
initiatives. **Argentina introduced an Open Finance System by Decree 353/2025**
and remains behind Brazil. Regional account ownership is **above 75 % of adults,
up from 39 % in 2011** (Global Findex). **Fragmented regulation is the named
regional risk**; sandboxes are the expected mitigation. `gov.br/cvm` returned
`connect_rejected, HTTP 403`.

**Opportunity, stated concretely.** Two, and they are different in kind.
**(1) Consolidation:** nine ANBIMA scrapers, six languages, three with no
licence and one GPL-3.0. **A single cleanly-MIT, well-tested Brazilian market
calendar with a published API is a small, high-value artefact** — and the one
party who could make it unnecessary (ANBIMA) has not. **(2) Specification
reuse:** `python-bizdays` is the de facto spec for declarative calendar
definitions in this market. **Read it, do not vendor it** — the disclaimer is
damaged — and implement against `olejnikk/bizdays` (JVM, clean MIT),
`danfry1/bizdate` (TypeScript, clean MIT, and the only artefact on the plane that
also computes exact interest) or `igorgbr/bizdays` (Elixir, clean MIT, ships the
same ANBIMA calendar).


#### Pass 44 (2026-12-23) — the write path: Brazil runs the richest recurring write path in the Americas and publishes its specification with NO LICENCE AT ALL

> Plane: **payment initiation**. Sealed envelope `bbaf5ac80a54`. ⚠️ **Legal and
> volume statements secondary-grade** — `bcb.gov.br` returned
> `connect_rejected, HTTP 403`; the BCB's own **Pix Automático FAQ PDF** exists
> and **was not read**. Code facts first-hand.

**The scheme, as reported, with a date conflict printed both ways.**
**Pix Automático** is the recurring-debit modality of the Pix arrangement: the
payer gives a **single authorisation inside their own bank's app**, fixing the
receiver, a **maximum amount** and a **periodicity**, after which charges run
without further manual approval.

| Reported fact | Value | Conflict |
|---|---|---|
| In operation since | **June 2025** | 🔴 another source says the BCB announced release on **2026-03-05** — **not reconciled** |
| Q2 2026 volume | **R$ 3.5 bn across 9.5 mn transactions** | blog citing BCB data, not the BCB |
| Receivers | ~1,000 (end 2025) → **14,000 (August 2026)** | same source |
| Receiver eligibility | **CNPJ active ≥ 6 months**; natural persons may **pay only** | BCB FAQ, quoted secondhand |
| Addressing | uses the receiver's **bank details, not Pix keys**; periodic payments to a Pix key must use **Pix Agendado recorrente** | BCB FAQ, secondhand |
| Salary accounts | usable for Pix Automático from **2027-07-01** | single regional outlet |

🥇 **Structurally, Pix Automático is the LATAM analogue of UPI AutoPay and of UK
commercial VRP, and it is the only one of the three with published volume
figures.** It is also the only one whose consent object is **capped by the payer
in advance** (maximum amount + periodicity set at authorisation), which is a
materially different consent design from the UK's and from the EU's.

🔴🔴🔴 **AND HERE IS THE FINDING OF THE PASS FOR THIS REGION: three repositories
holding 3,188 ★ of Brazilian national payment infrastructure carry NO LICENCE
FILE.** Enumerated with `ls-tree` over the whole tree at `HEAD`, not guessed:

| Repo | ★ | Tree entries | Licence |
|---|---|---|---|
| https://github.com/bacen/pix-api | **3,027** | **5** | 🔴 **NO LICENCE FILE** |
| https://github.com/OpenBanking-Brasil/mock-api | 91 | 8 | 🔴 **NO LICENCE FILE** |
| https://github.com/OpenBanking-Brasil/specs-seguranca | 70 | 35 | 🔴 **NO LICENCE FILE** |

**`bacen/pix-api` is the most-starred payment-initiation artefact on earth by
roughly 20×, it is published by the Banco Central do Brasil, and it grants
nothing.** Not `NOASSERTION`, not a custom licence, not a government dedication —
**no file.** The `mock-api` that the Brazilian conformance process depends on and
the security specifications beside it are in the same state. 📌 **In every prior
plane this KB has measured, the unlicensed artefacts were hobby repositories.
Here they are the national standard**, and the eight MIT SDKs built on top ship
clean grants of their own that say nothing whatever about the specification they
encode. ⇒ **This is the largest unpriced legal exposure on the plane and nobody
downstream is flagging it.**

**The LATAM open tier, first-hand.** It is the deepest on the plane by count:

| Repo | ★ | Licence (BY BYTES) | `ARCH?` | Class |
|---|---|---|---|---|
| `bacen/pix-api` | **3,027** | 🔴 **none** | F | A |
| `mateusjunges/laravel-pix` | **115** | **MIT** → cut **1,020 / `fe2a9817987f`** ✓ | 🔴 **T — ARCHIVED** | C |
| `OpenBanking-Brasil/mock-api` | 91 | 🔴 **none** | F | E |
| `gerencianet/gn-api-sdk-php` | 86 | MIT badge | F | C |
| `OpenBanking-Brasil/specs-seguranca` | 70 | 🔴 **none** | F | A |
| `apiplaybook/open-banking-brasil` | 39 | **MIT** at **`LICENCE`** → cut **1,020** ✓ | 🔴 **T — ARCHIVED** | E |
| **`douglac/banco-mcp`** | **38** | **MIT**, 1,066 → cut **1,020** ✓ | F | **C · the agent layer** |
| `efipay/sdk-php-apis-efi` + 5 siblings | 82 total | MIT badges | F | C |
| `apigee/openbanking-br` | 22 | **Apache-2.0** canonical | 🔴 **T — ARCHIVED** | E |
| `ranierimazili/o2b2-auth-server` | 10 | **MIT**, 1,070 → cut **1,020** ✓ | F | **B** |

🥇 **`44-P6` HIT, fourth independent reproduction: the English census cannot see
this tier.** `pix iniciacao pagamento` returns **7** results — the entire
**Efí Pay SDK family** in PHP, Python, Dart, Java, Ruby and .NET — and
**`gerencianet/gn-api-sdk-php` (86 ★) and `douglac/banco-mcp` (38 ★) are
invisible to every English query run this pass.** `banco-mcp` is the
**most-starred agentic artefact anywhere on the regulated write path**, in any
region, and it is reachable only in Portuguese. **Fourth reproduction across
three KBs; the rule that a census must run in the language of the market is no
longer provisional.**

🔴 **Three of the region's most-starred artefacts are ARCHIVED**, including
**Google/Apigee's reference implementation of Open Banking for Brazil** — a major
vendor's reference for a live national scheme, frozen, reading clean Apache-2.0
by bytes on every machine channel this KB used before today.

**Regulation and adoption, as reported.** Mexico still has **no AI-specific
financial rule**; authorities are increasingly scrutinising model governance,
explainability and bias under general risk-management and consumer-protection
standards (Chambers). **Finnovista** reports Mexico's adoption rising **60 %
(2025) → 77 % (2026)**, Colombia at 66 % (2025). **Evident's AI Index for LATAM**
ranks 20 major banks on four pillars. The Cambridge CCAF report carries an **IDB**
section on AI for supervision in Latin America. **Fragmented regulation remains
the named regional barrier**, alongside infrastructure gaps and talent retention.
⚠️ Vendor- and survey-grade.

**Commercial reading for a LATAM engagement.** Brazil is the only market on this
plane where **bank, spec, mock, auth server and an MCP agent layer all exist in
the open**, so it is the cheapest place on earth to build a working
payment-initiation demonstrator. **Two caveats decide the engagement**: the
specification underneath it grants nothing, so **redistribution of spec-derived
artefacts needs legal sign-off, not an engineer's judgement**; and three of the
best-known building blocks are archived, so **the `ARCH?` column must be read
before the ★ column.**

#### Pass 45 (2026-12-23) — revocation: the only region that publishes the CARVE-OUT, and it is in the central bank's own mechanism

🥇🥇🥇 **Brazil is the only jurisdiction measured on this plane that states, in
the mechanism itself, the exact boundary where revocation STOPS WORKING.** Every
other region says revocation is immediate, or immediate-ish, and leaves the edge
to implementations. The BCB writes the edge down:

- **Pix Automático** was created by **Resolução BCB 402 (July 2024)**.
- The payer may cancel a **scheduled charge** in their bank's app **until 23:59
  of the day before** the payment.
- Cancelling the **authorisation** itself is **immediate** and cancels existing
  schedules — 🔴 **EXCEPT those due the same day.**
- **September 2025:** CMN and BCB made the use of Pix Automático **mandatory for
  authorising AND cancelling** interbank debit where the receiver is not an
  institution authorised by the BCB.
- **Resolução BCB 587 (2026-09-18):** from **2027-07-01** a *conta-salário* may
  initiate Pix transactions, but **only Pix Automático** ones.

⇒ **`45-L1`: the only published answer on earth to "what happens to the debit that
is already in flight when I revoke" is Brazilian, and the answer is: it still
happens.** The EU anchors to irrevocability and never defines it operationally;
the US says "immediately" and leaves same-day silent; Brazil publishes the clock.

**Open Finance (data).** Revocation is performed in the institution's own app or
internet banking, under *Open Finance* or *Privacidade*, and **takes effect
immediately on confirmation**; revoking a **payment** consent automatically
revokes the data-sharing view. From **June 2026** the BCB allowed balance- and
limit-sharing for *Pix por aproximação*, and specified that the customer may
cancel **only the balance sharing** while keeping the account link active —
🥇 **a partial revocation, which no other region measured this pass offers.**

**Supply.** 🔴 **Zero.** No Brazilian or LATAM repository on this plane resolved,
licensed or otherwise — against `Pix` appearing **202 times in 8 of 8 files** of
this KB. **The region with the most precisely specified revocation mechanism on
earth has no open implementation of it.** That is the opportunity in one line.

**Opportunity.** Build the **carve-out table** as a product: a cancellation
service that knows, per rail and per jurisdiction, which already-scheduled debits
a revocation does and does not reach. Brazil is the only place where the
specification is published, which makes it the only place where such a service can
be *tested for correctness* rather than argued about.

#### Pass 46 (2026-12-24) — delegation: the named losable line held for a THIRD pass — Brazil ships the mechanics and writes no allocation rule

**Regulatory posture on this plane: the most operational infrastructure in the
world and the least law.**

**`46-P6` was the sealed losable line: LATAM's contribution would be a concrete
operational fact rather than a liability rule, and Brazil would write no agent
liability allocation whatsoever. ✅ HIT.**

- 🔴 **No Brazilian legal regime defines who answers for a transaction carried out
  autonomously by an AI agent.** Reported directly: Brazil *"ainda não tem um
  regime jurídico específico para definir quem responde"*. **Voto BCB 105/2026**
  (September 2026) amends the **Pix Regulation** and, in the extract available,
  **does not address AI agents.**
- 🥇 **What Brazil has instead is the rail, live and authorised.** **Iniciador**
  launched (May 2026) **Brazil's first agentic-payments MCP on Pix**, operating
  **authorised by the Banco Central as an ITP — `iniciador de transação de
  pagamento`.** **Visa** ran its first Brazilian agentic transaction in **March
  2026** and launched **Visa Agentic Ready** with **Banco do Brasil, Bradesco,
  Santander and XP**; **Mastercard** ran agentic payments on **Itaú and Santander**
  cards. First controlled-environment agent-driven purchase tests: **March 2026**.
- **The sector's open question is whether the BCB will act at all**, and published
  scenario work splits between high regulation with interoperability, and
  concentration among large incumbents.

🥇🥇🥇 **AND THE FINDING THAT CLOSES `46-P4` IN THE MOST SATISFYING WAY AVAILABLE.**
Clifford Chance's answer to this entire plane is *"apply existing **PISP** rules to
a new authorisation mechanism"*. This pass re-measured `PISP in:name`: **459
repositories, 0 of 10 heads a payment-initiation service provider, the captor is
Raspberry Pi**, and the expansion returns **8 repositories total**. 🔑 **The role
the lawyers point to is unsearchable on GitHub — and in Brazil it is a licensed,
named, operating entity shipping an agentic MCP on Pix under BCB authorisation.**
⇒ **The unbuildable role is not unbuilt. It is regulated, live in São Paulo, and
GitHub simply cannot name it.** ⚠️ `bcb.gov.br` not read (host blocked);
all LATAM normative detail is secondary — **`3046-G8`**, and the 28th consecutive
pass with no primary LATAM text.

🔴 **Open tier placed in LATAM on this plane: ZERO repositories.** Stated as a
measurement: no half-A or half-B artefact in the 37-repo census has a LATAM
origin. **The region with the world's most advanced live agentic payment rail
contributes no open code to either half of this plane.**

#### Pass 47 (2026-12-24) — the region that has had the PLD's novelty since 1990, and nobody calls it AI regulation

🥇🥇🥇 **This is the pass's regional headline, and it inverts an assumption this
KB has carried.**

The PLD's two genuine novelties are **strict liability for defective software**
and **a reversal of the evidential burden**. Brazil has had both, generally, for
**36 years**.

- **Brazil — the Consumer Defence Code (1990):** imposes **strict liability**
  across products *and* services, **permits reversal of the burden of proof as a
  general feature** of the consumer relation, and — per commentary — **does not
  cease to apply because the defect is algorithmic.** The Code is read as capable
  of treating algorithms and software as **design, manufacturing or warning
  defects**. Commentary attributes this reach to the *mandatory and social* nature
  of the Code.
- **No AI statute is needed for any of it.** Brazil is still debating an
  AI-specific law (PL 2338 and successors); **the liability already exists without
  it.**
- **Mexico:** **no AI-specific law.** AI harms are handled through general civil
  and product-liability principles plus the **Federal Consumer Protection Law
  (LFPC)**, raising ordinary questions of fault, causation and foreseeability.
  Several AI bills sit before Congress; **none has advanced.** Commentary rates
  Brazil's regime as materially more protective than Mexico's.

🔑 **The comparison, stated plainly: EMEA legislated in 2026, in ENUMERATED form
(three listed triggers in art. 10(2) plus the complexity route in 10(4)), what one
LATAM jurisdiction has applied GENERALLY since 1990.** The inherited framing that
EMEA leads the world on AI liability is **wrong on this plane**.

**Opportunity — LATAM.** Two, and they point in opposite directions:

1. **Brazil is the mature jurisdiction here, not the laggard.** A Brazilian
   engagement can reason from **36 years of consumer jurisprudence** on defective
   products; an EU engagement has fifteen days. **Sell Brazilian experience into
   EU programmes**, not the reverse.
2. **The burden reversal is not gated on a court order**, unlike PLD art. 9. ⇒ The
   Pattern 175 register must be **standing**, not order-triggered, for a Brazilian
   client. A bank that can only assemble evidence once a judge demands it has
   already lost the reversal.

🔴 **`bcb.gov.br` not read (host blocked) — 29th consecutive pass with no primary
LATAM normative text.** The Consumer Defence Code's own text was **not** read at
source either; all of the above is law-firm commentary. `3047-G3`.

#### Pass 48 (2026-12-24) — the region whose AI retention duty has no number at all, and the one where that is deliberate

**On this plane LATAM is the limiting case: there is no clock.** `legal` pass 50
measured **Brazil's PL 2338** in its substitutive text of **16 December 2026** —
the obligation is **unconditional** (unlike EMEA's, it does not depend on the
duty-bearer holding the logs) but carries **no period**, remitting it to future
regulation. **Mexico has no dedicated AI-specific financial regulation**;
authorities examine model governance, explainability and bias under **existing
risk and consumer-protection rules**.

⇒ **Three different kinds of silence, and they are not equivalent:**

| | Duty exists? | Period? | Conditioned on holding the logs? |
|---|---|---|---|
| **EMEA** | yes | 5–7 years via the carve-out | 🔴 **yes** — *"to the extent such logs are under their control"* |
| **North America** | no AI-specific duty | — | — |
| **LATAM (Brazil, PL 2338)** | **yes** | 🔴 **none — remitted to regulation** | **no — unconditional** |

🔑 **LATAM writes the stronger duty and the weaker clock.** An unconditional
obligation with no period is, for an engagement, *harder* to design against than
a conditional one with five years: there is nothing to build a retention
schedule from, and the number can arrive by regulation at any time. **Design for
the longest plausible period and make it configurable** — this is the one region
where the clock is a *variable*, not a constant.

**Adoption is genuinely strong and concentrated in payments.** Finnovista's
Fintech Radar puts **Mexico's adoption at 77 % in 2026, up from 60 % in 2025** —
the fastest in the region (Colombia's 66 % figure is from 2025 and is **not**
like-for-like). **Payments and remittances lead** in defensive AI use, with
Brazil's **PIX** repeatedly named as the enabling rail. **Evident** publishes an
AI maturity index ranking **20 major Latin American banks** on transparency,
leadership, innovation and talent — a non-vendor source worth tracking.

**Barriers, per UBS:** infrastructure gaps, high implementation costs, talent
retention, and regulatory uncertainty. A Sibos-related analysis notes
**stablecoin adoption is outpacing supervisors** across the region, and that
**fragmented regulation compounds the technology risk**.

⚠️ **Not measured this pass:** no LATAM-specific repository census was run for
this plane. The censuses above are global and their heads are all non-LATAM, so
**no claim is made about a LATAM open tier in either direction.** Stated so a
future pass does not read this section's silence as a measured zero.


### Global / cross-region

- **Agentic governance is the universal gap.** Accenture recommends a dedicated
  AgentOps function; Capgemini found nearly half of banks and insurers creating
  roles to supervise AI agents. Every region above lands on human oversight for
  credit decisions, by different legal routes.
- **The back-office finding is region-independent** and is the most reliable
  commercial signal in this file.


#### Pass 5 (2026-11-22) — open-source supply follows the file format, not the decision

A market-structure finding, measured over 21 GitHub searches and tabulated in
full in `agents/top.md`. It applies to every region and sets the build-vs-buy
line for every engagement in this KB.

Where a **byte-level specification** exists, the top repository is mature,
permissive and maintained — `ledger/ledger` 6,078★ BSD-3, `moov-io/iso8583`
539★ Apache-2.0, `josemmo/einvoicing` 180★ MIT, `moov-io/metro2` 130★
Apache-2.0. Where the work is a **judgement**, nothing exists above a hobby
project — three-way matching tops out at 1 star, dunning at 1, chargeback
representment at 1, cash forecasting at 7, and `chart of accounts agent LLM
posting` returns **zero results**.

Result counts predict nothing: `Metro 2 credit reporting` returns ten results
and a 130-star Apache-2.0 library; `cash flow forecasting treasury` returns
forty-seven and nothing above seven stars.

**Why:** a format is an obligation shared by every institution in a
jurisdiction — published, binary conformance, one implementation serves all,
so it gets written once and starred. A judgement is specific to one
institution's data, policy and risk appetite, cannot be validated against a
published spec, and has no shared artefact to converge on.

**Commercial consequence, and it is the single most useful sentence in this
file: adopt the parser, build the decision.** The format layer is free and
writing it is rework a reviewer will catch. The judgement layer is greenfield
with no open-source incumbent to displace — and it is where the client's
margin sits.

This also explains the CCAF value-measurement problem recorded above (55% of
industry respondents, 63% of regulators and 76% of large institutions find AI
value hard to measure). Format work is measurable by construction: the file
either conforms or it does not. Judgement work is what resists measurement —
so an engagement that starts at the format layer **has a defensible number on
day one**, and can fund the judgement layer from it.


#### Pass 6 (2026-11-25) — open source follows the file that more than one party must read

Pass 5 established: *open-source supply follows the file format, not the
decision.* Pass 6 tested that on securities and derivatives and found the law
needed a second clause, because **half the formats in that plane are specified
to the byte and have nothing behind them.**

| Format | Who must read it | Best permissive implementation |
|---|---|---|
| FIX | every counterparty | `quickfix-j/quickfixj` 1,161★, `da4089/simplefix` 255★ MIT |
| SWIFT MT | every bank | `prowide/prowide-core` 296★ Apache-2.0 |
| ISO 20022 | every bank | `prowide/prowide-iso20022` 240★ Apache-2.0 |
| Metro 2 | lender **and** four bureaus | `moov-io/metro2` 130★ Apache-2.0 |
| MiFIR RTS 22 | one regulator, via an ARM | **none** (2 results, unlicensed) |
| EMIR REFIT | one trade repository | **none** (6 results, 1★ best) |
| CAT | one processor | **none** (0 results) |
| Form PF / N-PORT | the SEC, not republished | **none** (queries return game ports) |

**The mechanism.** A many-to-many format is read by everyone who writes it, so
reading someone else's message is how you find your own encoder's bug — a
shared implementation has shared value and gets written and starred. A one-way
submission is read by one party that does not publish its reader: the submitter
gains nothing from sharing, cannot test against a second implementation, and
often may not submit directly at all.

**Second clause, the one that predicts.** Where a regulator **publishes the
corpus it collects**, a reader ecosystem forms even though the submission is
one-way — SEC EDGAR, Companies House (`kanedata/ixbrl-parse` 72★), EDINET
(`matthelmer/edinet-tools` 59★). Where it keeps the data, nothing forms. **The
published corpus, not the published schema, creates the open-source
population.**

This subsumes pass 5 rather than replacing it: a judgement produces no file at
all, so nobody reads it, so there is nothing to share — the same mechanism at
its limit.

**Falsifiable prediction for the other eleven industries.** Pass 5 predicted
mature permissive clustering on published interchange formats. Pass 6 says
**roughly half of those will be empty, and names which half**: one-way
regulatory submissions (healthcare quality reporting to a payer or CMS, energy
REMIT filings to ACER, automotive type-approval dossiers) will be as bare as
MiFIR, while many-to-many exchange formats (HL7/FHIR, IEC 61850, OpenTravel,
GS1/EDIFACT) stay mature. The legal KB already produced a consistent data
point without naming the mechanism: Brazil's DataJud publishes **metadata
only**, and the tooling around it is correspondingly thin.

**The commercial rule, which inverts pass 5's advice for exactly one plane.**
Pass 5: *adopt the parser, build the decision.* In one-way regulatory reporting
there is no parser to adopt and never will be — the client's ARM or trade
repository owns that layer and is paid for it. So the engagement sits **on both
sides of the vendor**: reconcile the submission against the firm's own books
before it goes, and reconcile acknowledgements and rejections back against the
trade store after. Deterministic oracle, no competition with the vendor, and it
is where reportable-accuracy exposure actually sits.

##### The licence taxonomy this KB had been missing: spec ≠ code ≠ data

One organisation, three artefact types, three licence regimes, and GitHub's
badge absent or wrong on most of them.

| Class | Example | Licence | What it grants |
|---|---|---|---|
| Specification | `finos/common-domain-model` (297★), `finos/FDC3` (275★) | Community Specification License 1.0 (99 lines) | Rights over a **document** plus a patent commitment. **Not software rights.** GitHub says NOASSERTION |
| Implementation | `finos/rune-dsl`, `finos/FDC3-Sail`, `finos/tracdap` | Apache-2.0 (201 lines) | Ordinary permissive software rights |
| Document | `finos/ai-governance-framework` (121★) | CC-BY-4.0 (395 lines) | Rights over prose |
| Data | `opensanctions/*` | **code MIT, data CC BY-NC 4.0** | Code free; **data non-commercial**, some files unlicensable at all |

**The two most-starred repos in the FINOS list are not software.** And the
OpenSanctions data trap is the expensive one: 1,543 stars of genuinely MIT
screening code whose data is non-commercial, in a use case — screening a
client's customers — that is commercial by definition.

**Rule for the twelve KBs: read the licence of the data separately from the
licence of the code, and never infer either from the other.** An OSI badge on
a data repository describes the software that moves the data.

##### Global numbers added this pass

All from secondary sources and marked as such. Pass 4 and 5 already used the
CCAF 2026 headline figures (81% adopting, 40% advanced, fintechs 47% vs
incumbents 30%, ~20% of regulators advanced, privacy the top perceived risk at
73%, four of the top five use cases in the back office) — **not repeated here.**
New this pass:

- **48% of the 130 regulatory authorities surveyed** are still "Exploring" or
  not engaged with AI at all. The sharper framing of the supervisory gap: it is
  not that regulators are behind, it is that **half of them have not started.**
- **Agentic AI is in active adoption among 52% of industry respondents** —
  the first figure in this KB putting agentic adoption above half.
- Gartner, via secondary coverage: **40% of business software will include AI
  that completes end-to-end tasks by the end of 2026.**
- The **WEF / Accenture "AI Playbook for Financial Services 2026"** and the
  **CCAF 2026 Global AI in Financial Services Report** (628 institutions, 151
  jurisdictions) are both published as PDFs. **Read them directly before any
  major pitch** rather than through roundups — this KB has now twice found
  roundup figures that did not survive contact with the primary document.
#### Pass 7 (2026-11-25) — the third clause: the spec must be readable without paying to join

Pass 5 established that **open-source supply follows the file format, not the
decision**. Pass 6 refined it: supply follows **the file that more than one
party must read**, and one-way submissions to a regulator who publishes no
reader stay empty — with the predictive second clause that where the regulator
**publishes the corpus** it collects, a reader ecosystem forms anyway.

This pass tested the law on a plane it had never touched and found a case that
**satisfies the multi-party condition and still produces nothing.**

**The controlled comparison — one variable, opposite outcomes:**

| Standard | Read by more than one party? | Spec readable free? | Best permissive implementation |
|---|---|---|---|
| FIX | Yes | **Yes** | 1,161★ |
| ISO 20022 | Yes | **Yes** | 240★ Apache-2.0 (+ `moov-io/rtp20022`, 90★) |
| SWIFT MT | Yes | **Yes** | 296★ Apache-2.0 |
| EN 16931 / UBL | Yes | **Yes** | 180★ MIT, 143★ MIT |
| Metro 2 | Yes | **Yes** | 130★ Apache-2.0 + a second MIT implementation |
| **ACORD** | **Yes** — carrier, agent, broker, reinsurer | **No — membership and paid programmes** | **8★, unlicensed, last push 2017.** `AL3 insurance` → **0 results** |

ACORD's own published terms: access to Standards requires joining the relevant
membership or participation programme and creating an acord.org account; Forms
are licensed separately; the EHR Digital Standards Programme is **$5,000 per
year** for eligible participants; not all programmes grant access to all
standards, some at additional charge. Terms document dated **2025-10-27**.

> **THIRD CLAUSE. Open source follows the file that more than one party must
> read AND whose specification can be read without paying to join.** Where the
> spec is member-gated, the multi-party condition is met and the population
> still does not form — because the person who would write the library may not
> lawfully read the spec. The gate is **governance, not technical difficulty**.

**The second, independent confirmation on the same plane.** The permissive
insurance core was not merely absent — it was **built by a consortium and
abandoned**: `aposin/openinsuranceplatform`, Apache-2.0, 93★/34 forks, last
push **2019-11-27**, with five of the org's eight repos self-labelled
`ARCHIVED:`. So the insurance plane is closed at **both** ends: its shared
format is paywalled and its shared code attempt is dead.

**The counter-case on the same plane, which is what makes the clause precise
rather than merely pessimistic.** Where the artefact is a **published method**
rather than a licensed document, the same industry's open source is mature,
institutional and alive: `casact/chainladder-python` (MPL-2.0, 292★, pushed
2026-11-23), `lifelib` (MIT, 229★), 16 `JuliaActuary` repos (MIT, three pushed
the day of this pass). **A method is published in a journal and cannot be
withheld; a format can be.**

> **So the fully-stated law, after three passes: open source accumulates on
> artefacts that are (1) shared across parties, (2) readable without payment,
> and (3) checkable — a file that conforms or does not, or a method whose
> output is determined. Remove any one and the population disappears, and
> which one is missing tells you what to do instead.**

**The commercial rule this yields, and it generalises past finance.** Pass 5's
advice was *adopt the parser, build the decision*. That advice assumes the
format layer is free. **It is free only when clause (2) holds.** So the
procurement gate, now Pattern 23's three checks: **before promising a format
layer on any plane in any industry, confirm you can download the spec today
without an account.** If you cannot, the format layer is a **line item**, not a
sprint — and the honest proposal says so in week one rather than discovering it
in month three.

**Three planes, three different reasons the default advice fails — this is now
itself the pattern:**

| Plane | Why *adopt the parser* fails | What to do instead |
|---|---|---|
| Servicing / filing (pass 5) | It does **not** fail — format layer is free and mature | Adopt the parser, build the decision |
| Capital markets (pass 6) | The client already **pays an ARM** for the format layer | Build assurance either side of it (Pattern 19) |
| **Insurance (pass 7)** | The spec is **member-gated**; no parser may lawfully be written | **Buy the format, adopt the method, build the judgment** (Pattern 23) |

#### Pass 8 (2026-11-25) — the law gains a boundary, and the licence follows the institution

**Clause four, and it is a limit rather than an extension.** Passes 5–7 built
the law in three clauses: open-source supply follows **the file format**,
specifically the file **more than one party must read**, where **the spec is
readable without paying to join**. Pass 8 tested it on the inbound data plane
and found it holds — and found where it stops.

- **Holds:** SDMX (ISO 17369) is published, multi-party and free to read, and
  carries a healthy institutional library population — `ondata/opensdmx` (MIT,
  58★), `bis-med-it/pysdmx` (Apache-2.0), `eblondel/rsdmx` (111★),
  `amattioc/SDMX` (99★), `dr-leo/pandaSDMX` (135★).
- **Stops:** FIGI is equally open and multi-party, and its permissive library
  population is `svyatov/sec_id` at **8★**, `philaris/figir` at 4★, and a
  GPL-3.0 R wrapper last touched in **2016**.

> **Clause four: the law predicts libraries for formats you must *parse*, and
> nothing for registries you merely *query*. Where the authority runs a free
> public API, the lookup is a network call — there is no file to implement, so
> no library accretes however open the standard is.**

The commercial consequence is a correction to how an empty plane is read.
This KB has repeatedly treated "no permissive libraries" as virgin ground with
margin in it. Clause four says: **check first whether the authority simply
answers HTTP.** If it does, there is no format layer to adopt *or* to sell —
the integration is a small piece of work and the engagement has to stand on
the judgment layer from day one, without a format-layer deliverable to produce
a number in week one.

**The other global finding: institutional provenance predicts nothing about
licence.** The statistical plane is the first in this KB where many
institutions publish the same artefact type, in the same format, for the same
purpose — and the licences diverge completely.

| Institution | Licence | Class | Studio can build on it? |
|---|---|---|---|
| **BIS** (Basel) — 11 repos incl. an agentic framework | **Apache-2.0** | Permissive | Yes, fully |
| **World Bank** | **MIT** | Permissive | Yes, fully |
| **ILO** (UN, Geneva) | **BSD-2-Clause** | Permissive | Yes, fully |
| **Eurostat** (European Commission) — 95 repos | **EUPL-1.1/1.2** | **Copyleft** | Isolate behind an interface |
| **SDMX-TWG** — the ISO standard itself | **None at all** | Unlicensed spec | Cite, never vendor |
| Mexican agency clients | **CC0** | Public domain | Yes, and freer than MIT |

Two international institutions 300 km apart have opposite defaults. This
supersedes an assumption the KB relied on without writing down — that an
institutional owner implies safe reuse. **The default follows the
institution's legal culture, not the sector, the language or the ecosystem,
and the only reliable procedure is per-publisher verification.**

**The adoption numbers for this plane, cited as what they are.** From the
**BIS Irving Fisher Committee, IFC Report 17, "SDMX adoption and use of open
source tools"** (February 2025): SDMX is implemented by **about eight tenths**
of respondents, up from two thirds ten years earlier. An **SDMX Pulse**
newsletter (June 2026) puts the central-bank version mix at **2.1 — 59%,
2.0 — 35%, 3.0 — 6%**, with about two thirds of the remainder planning to move
to 3.0. The adoption figure is a 2025 survey; the version split is a
newsletter, not a peer-reviewed survey.

Both point the same way and against the instinct: **build against SDMX 2.1,
because 94% of the installed base is on 2.x**, and treat the **2.1→3.0
migration as the engagement** — an externally published standard, a
machine-checkable output, and a client who cannot opt out. Pattern 26 is that
recipe, and it gets its correctness oracle free because two permissive
implementations of the same spec exist.

**One cross-region adoption datum, new and different in kind.** The CCAF 2026
survey (628 institutions, 151 jurisdictions) finds **advanced economies nearly
seven times more likely to reach the "transforming" stage of AI use than
emerging markets.** This KB has carried CCAF's 81%/40% adoption split since
pass 4 and its regulator figures since pass 6. This figure is not about
*whether* institutions adopt but **how far adoption gets** — which makes it the
most directly sellable number in the file, because the deliverable that closes
a transforming-stage gap is engineering and evidence, not strategy. It applies
to every emerging market in scope, not only LATAM.


#### Pass 9 (2026-11-25) — the law's judgment clause, and the question that scopes any engagement

**The correction.** Since pass 5 this KB has held that permissive supply
follows the **file format**, and the commercial instruction was *"adopt the
parser, build the decision."* Clauses 2–4 refined which formats. **This pass
measured the most mature permissive asset in financial services and it is not a
parser:** `lballabio/QuantLib`, BSD-3-Clause, 7,804★, pushed on the day of this
pass — a library of **pricing models**, which is pure judgment.

**The property that actually predicts supply is a publishable oracle**, with
three conditions: correctness decided **outside** any single institution; the
deciding artefact **freely publishable** (clause 3, generalised past file
formats); and it runs on a **fixture small enough to ship in the repository.**

A file format satisfies all three trivially. A pricing model satisfies all
three too — closed forms for the simple cases, textbook mathematics, a fixture
of one instrument, shipped by QuantLib as a regression suite. So does a credit
scorecard: monotonicity and information value are checkable on a public
dataset, which is why `scorecardpy` (MIT, 814★), `optbinning` (Apache-2.0,
538★) and `toad` (MIT, 529★) exist while `dunning` has one star.

**The falsifying counter-case, measured in the same pass.** Regulatory capital
satisfies conditions 1 and 2 and fails 3. BCBS 279, CRR2 and FRTB are published
formulas read by every bank and parsed rather than queried — and the entire
global permissive population is `meenmo/ISDA_SIMM` (MIT, 32★),
`SACCR-BCBS279` (MIT, 2★), `K-SACCR` (MPL-2.0, 1★), one **AGPL-3.0** FRTB
calculator at 13★, and ISDA's own Apache-2.0 SIMM reference implementation
**dead since 2015-03-08**. **The formula is publishable; the fixture — this
bank's trading book under this regulator's national discretions — is not.**

**The corrected commercial line:**

> **Adopt whatever has a publishable oracle, including judgment. Build what
> needs the client's own book.**

**And the one-sentence scoping question for any engagement in any industry:**

> **Can the thing that decides whether this is correct be shipped in a public
> repository?**

If yes, it is already built and adopting it is the cheap half. If no, **that is
the engagement**, and the **first deliverable is the fixture** — the golden
dataset, the reconciled book, the agreed test cases — because without it
neither the client nor the reviewer can tell whether anything works. This
replaces "adopt the parser, build the decision" as this KB's standing
engagement heuristic; the old line remains correct wherever a format is
involved, which is a subset of where the new one applies.

**Prediction for the other eleven industries, falsifiable:** a judgment layer
has mature permissive libraries wherever correctness is decided by published
mathematics on a small fixture — actuarial reserving (already confirmed by
pass 7's three-language differential oracle), load-flow calculation in energy,
dosimetry in healthcare, structural analysis in manufacturing — and is empty
wherever the oracle needs the client's whole estate: capital adequacy, network
planning, population health risk adjustment, demand forecasting.

**Secondary market data recorded this pass, flagged as such.** McKinsey's
*Global Banking Annual Review 2026* ("The AI disruption dividend") reports
agentic AI use cases paying back investment in **about ten months**, and frames
early competitive positioning as being either a **data source** or a
**storefront** for agent-driven commerce — read from a partial excerpt, so the
figure should be checked in the full report before it is quoted to a client.
The WEF/Accenture *AI Playbook for Financial Services 2026* and the Linux
Foundation/FINOS **2026 report on AI and open source in financial services**
(dated 2026-08-31) were both surfaced and **not read**; the FINOS one is the
most directly relevant document to this KB's own subject matter and should be
read in full next pass. Oracle's 2026 banking predictions (agents in production,
FX hedging and payment optimisation, composable cores) are **vendor forecasts**
and are recorded as such, not as evidence.

#### Sustainable finance and climate risk — pass 10 (2026-11-28)

- **One supply stack serves every region, and the regional variation is entirely in the duties.** `os-climate/physrisk` + `hazard` + `osc-physrisk-financial` + `physrisk-api` (all Apache-2.0) is the only complete permissive physical-risk stack found, and nothing in it is jurisdiction-specific. As in the automotive data-space plane: **one platform decision covers all regions; the regional work is the obligation, not the technology.**
- **The duty is migrating to the prudential perimeter.** EMEA, LATAM and APAC all placed or kept sustainability obligations on supervised financial institutions in 2026; EMEA and LATAM did so in the same year they cut issuer obligations. For a financial-services studio this inverts the usual framing: our clients are not the ones being relieved, they are the ones inheriting.
- **The data scissors is the global opportunity.** Bank-side templates demand counterparty Scope 1/2/3 and financed-emissions intensity precisely as the counterparty population's own duty is withdrawn. Estimation, extraction and provenance become mandatory rather than optional. This is build work, and this KB's publishable-oracle test says so: the fixture is the client's own book, therefore it cannot be a public repo, therefore no permissive incumbent will appear.
- **Adoption, quoted as adoption and never as market size.** Cambridge CCAF's 2026 Global AI in Financial Services Report (28-Apr-2026): **81%** of surveyed firms adopting AI at some level; **40%** of industry at advanced stages vs **20%** of regulators; fintechs lead incumbents **47% to 30%** on advanced adoption and **57% to 45%** on agentic; **55%** of industry and **63%** of regulators find AI value hard to measure, rising to **76%** among large institutions; **data privacy is the top concern at 73%**.
- **A conflict worth keeping unreconciled.** Deloitte (March 2026) puts at-least-moderate *agentic* adoption in financial services at **21%**, slightly below the 23% cross-industry average, while CCAF reports 40% at advanced AI stages. Different definitions of "advanced" and "agentic". **Record the shape — broad adoption, shallow agentic penetration — not the number.**
- **Market sizing for this plane: refused.** No defensible global figure for sustainable-finance AI was located, and this KB's standing rule after measuring a ~10x spread in automotive is to quote adoption and dates, never a single size.
- **The archived-flag rule is now fleet-wide.** 64 of 90 repositories in one foundation-hosted org are archived, and the sweep left most of them a recent `pushed_at`. Every enumeration query in every industry KB should carry `archived:false`.


#### Pass 11 (2026-11-29) — the open-finance licence table, and the fourth clause

**The global oracle is MIT, alive, and not on GitHub.** The OpenID Foundation
conformance suite — the engine behind FAPI certification and, through it, UK,
Brazilian and Australian open-finance certification — lives at
**`gitlab.com/openid/conformance-suite`**: **25,237 refs**, last commit
**2026-11-28** (the day before this pass), `LICENSE.txt` at 25 L / 1,319 B,
MIT, Copyright 2019-2020 OpenID Foundation.

Every enumeration channel this KB uses (`search/repositories`, `org:` queries)
is **GitHub-only**, so the single most important asset in this plane was
invisible to all of them. It was reached by name, through `git ls-remote`
against gitlab.com. **Channel rule added: when a plane's oracle is a
certification suite, check GitLab before declaring the plane thin.**

**The licence table — one artefact class, five jurisdictions, byte-verified.**

| Jurisdiction | Standard / spec text | Conformance oracle | Reference implementations |
|---|---|---|---|
| **Australia** (CDR) | **MIT**, grant explicitly covers specifications (`LICENCE.md`, Data61) | MIT (`standards-testing`) | **MIT**, full holder/recipient/register/auth set |
| **UK** (OBL) | **No licence file** (`read-write-api-specs`, 110★) | **MIT** (`conformance-suite`, 2026-11-18) | MIT (`directory-api-specs`, `conformance-dcr`) |
| **India** (AA) | **No licence file** (`account-aggregator-standards`, 32★) | **Apache-2.0** (`certification-framework`) | Apache-2.0 (`rahasya`) |
| **Brazil** (OFB) | **No licence file**, 4 of 4 byte-verified | **No licence file** (`conformance`, 2,037 refs, live) | **No licence file** (`mock-api`, 91★) |
| **United States** (FDX) | **Not on GitHub** (2 channels) | Not on GitHub | Commercial only (`plaid/ai-coding-toolkit`, MIT, dev tooling) |
| **Global** (OIDF) | — | **MIT**, on **GitLab**, 25,237 refs, live | — |

**Clause 4, and it is the finding of this pass.** This KB's publishable-oracle
test (Trend 30) says permissive supply follows an oracle that is decided
outside the institution, publishable, and small enough to commit. Open finance
satisfies all three conditions **in every one of these jurisdictions** — the
conformance suite is the oracle and it is literally published. Yet the licence
outcome varies from "MIT over the specifications themselves" to "not on GitHub
at all."

> **The oracle must be publishable *and someone must be ordered to publish it
> and then choose to grant a licence.* Publication is not licensing, and a
> mandate to publish is not a mandate to license.**

The clause is falsifiable and this pass tried to falsify it: Brazil is the
counter-case that would break clause 1-3 reasoning on its own (fully
publishable oracle, zero permissive supply), and it is explained only by the
licensing choice. The 2026 direction of travel sharpens it — in the two largest
markets the mandate is **receding** (US 1033 enjoined, the April-2026
compliance date passed without effect; EU FIDA slated for withdrawal), and in
both the standard retreats behind either membership (FDX) or a commercial
aggregator (Enable Banking, reached by three of three independent EMEA MCP
servers). Where the mandate advances, the licence follows it: Australia's CDR
reference set was re-released 2026-10-15 under MIT.

**The report this KB has been carrying open for two passes, now read.** The
**2026 State of Open Source in Financial Services** (FINOS + LF Research, 6th
annual, with GitHub, Scott Logic and BrightQuery; released **November 2026**):

- financial-institution commit activity on GitHub **up 63% year over year**
- **64%** of respondents are at organisations already running **agentic AI in
  production** — 41% internal, 23% external
- **78%** report being mostly or fully aware of the open source components in
  their systems
- headline recommendations: quantify open source ROI for boardrooms, and
  standardise on open AI governance including open-weight models

**Correction to pass 9's open item.** Pass 9 recorded this as one document
"dated 2026-08-31". It is **two** documents: the *State of Open Source in
Financial Services* survey report (November 2026, the figures above), and a
separate *AI and Open Source in Financial Services* report from the AI in
Finance Leadership Summit held in London in June 2026 (token-spend
optimisation, application supply-chain security, resilient infrastructure) —
the August file date belonged to the latter. Figures above are from the Linux
Foundation's own blog and newsletter; the full PDF was not read.

**Cross-region, the number to lead a deck with.** 64% agentic-in-production
against this KB's own measurement that the open-finance plane's permissive
agentic layer is **seven MIT repositories, the largest at 336★, four of them
under 60★**. Agentic AI is in production in financial services; agentic AI
*on open finance rails* is not. That is the gap Globant can be early in, and
it is narrow enough to be credible.

#### Post-default collections — Global / cross-region (2026-11-29, pass 12)

**N87 — the binding constraint on this plane is not the model. It is whether the
vulnerability flag survives the handoff.** Four regions, four unrelated
instruments, **one** technical requirement:

| Region | Instrument | What it constrains | Implied artefact |
|---|---|---|---|
| North America | Reg F, 12 CFR 1006 (7-in-7 per debt; 7 days post-conversation; §1006.100 retention to 3 years after last activity) | **Frequency**, per debt, across channels | A shared cross-channel contact counter |
| EMEA | UK CONC 7.3 (forbearance, due consideration, adaptation on vulnerability); Directive (EU) 2021/2167 authorises the servicer only | **Treatment** | A durable vulnerability status |
| APAC | ASIC 26-232MR + REP 782 / REP 815; review of bank AI use cases from Q2 2026–27 | **Measures the defect** — the flag is lost at the collections handoff | Carry-forward of the flag across teams |
| LATAM | Brazil CDC art. 54-C IV (Lei 14.181/2021); *escalonamento automático* | **Treatment, by statute**, with a mandatory human-escalation path | An escalation trigger on vulnerability signals |

**The convergence: a durable, portable, per-debtor state record — vulnerability
status plus contact history — that crosses team, channel and system boundaries
and is retained for the statutory period.** NA constrains frequency, EMEA and
LATAM constrain treatment, APAC has measured the failure. **No open-source
artefact on this plane provides it, and the three unlicensed AI-collections
platforms do not attempt it.** That record is the deliverable (P35). It is not a
model, and it does not need to be.

**Global players (secondary and directory sources throughout — labelled).**
Named across market reports: **FICO**, **Experian**, **TransUnion**, **CGI**
(CGI Credit Studio; re-certified an *Arum Approved System* in **March 2026**),
**Katabat / Finvi** (Velosidy added for medical debt, 2025), **TrueAccord**,
**Temenos**, **Pegasystems**, **FIS Global**. No independent 2026 market-share
ranking was located.

**Sizing — refuse a single number.** Three estimates, and only the low end
clusters:

| Source | Figure |
|---|---|
| Spherical Insights | USD **5.35B** (2025), 6.87% CAGR 2026–2035 |
| IMARC | USD **5.3B** (2025) → **5.9B** (2026) |
| Fortune Business Insights | USD **6.56B** (2026) → **13.77B** (2034), 9.72% CAGR |

**The 2025–26 base clusters at ~USD 5.3–5.9B; the 2034 high end is a single
source.** Same posture this KB took on the automotive $5.80B recurrence: quote
the stable low end, refuse the projection.

**🔴 N88 — this plane's literature is vendor content marketing to a degree no
other financial plane in this KB has shown, and the extended search is the only
reason that is visible.** The NA and EMEA regulatory legs returned, almost
entirely, vendors of collections-compliance software — sedric.ai, ainora.lt,
getainora.com, impetora.com, genta.dev, moveo.ai, gradient-labs.ai,
firstcreditonline.com, vdf.ai, ituring.ai, exus.co.uk. Standard-mode framing
would have reported a confident regulatory consensus on AI in collections **that
does not exist**: no CFPB enforcement action against AI in collections, no FCA
publication on AI-driven arrears contact, and a directive that is silent on AI.

**Sixth confirmation of this KB's extended-search rule, and the first time the
contaminating source class was uniformly *vendors of the exact product under
research*.** Where a plane's buyers are compliance officers, the search index is
owned by the sellers. **Run extended on every regulatory claim on this plane.**

**The publishable-oracle thesis (cycle 8) on new ground — and its limit.** The
thesis predicts permissive supply where correctness is decided outside the
institution, the decision artefact is publishable, and the fixture is small.
Applied here it explains the whole distribution: register identity passes all
three (the register is public, the client is publishable, the fixture is a
record) → supply exists. **Collections *treatment* fails the first test — no
published oracle says whether a given treatment of a given debtor was right —**
and the decision tier is correspondingly empty of licences (N79). `cfpb/proxy-methodology`
is the partial exception and defines the boundary precisely: **it provides an
oracle for *who was treated unequally*, never for *whether the treatment was
right*.**

**Measured absences — written down so no future pass re-runs them.**

| Absence | How it was measured |
|---|---|
| No open-source loan-servicing or collections platform | `loan servicing` tops at unrelated noise (an e-signing product 113★, a school management system 84★); `collection management system` is pure collision |
| No cross-jurisdiction insolvency-register aggregation library at any star level | N78's pre-registered falsifier; three query families returned only single-jurisdiction clients at 0–9★ |
| No permissively licensed AI-collections decision engine | Three platforms at 23★/6★/3★, all with no licence file of any name |
| No standard message format for the collections/hardship handoff | No ACORD-equivalent located; the handoff defect APAC measured has no schema to fix it |
| No LATAM-origin permissive artefact, and no Brazilian or Mexican insolvency register client | The region leading on the law has zero open supply |
| No APAC-origin register client | Sole APAC-adjacent artefact is a stale conversation-analysis notebook |

#### Retirement income & decumulation — Global / cross-region (2026-11-30, pass 13)

##### Sizing — refuse a single number, for the fourth consecutive pass

Published 2026 estimates for **pension administration software** span **2.7×**,
which is wider than any range this KB has recorded. The spread is the finding.

| Source | 2026 figure | Growth | Note |
|---|---|---|---|
| Markwide Research | **USD 3.8B** | 11.2% CAGR | Low end |
| Mordor Intelligence | **USD 5.33B** (from 4.93B in 2025) | → 7.87B by 2031 | Mid |
| Maximize Market Research | 6.14B (**2025**) | 12.1% CAGR to 2034 | Mid, different base year |
| GlobalGrowthInsights / allied | **USD 7.52B** (from 6.73B in 2025) | 11.65% → **20.26B by 2035** | High |
| Unnamed forecast (via aggregator) | **~USD 10.4B** | — | ⚠️ Single source, highest |

**The defensible statement: the 2026 base clusters at roughly USD 3.8–7.5B, with
the ~10.4B high end resting on a single source, and CAGRs clustering tightly at
11–12% regardless of base.** The CAGR agreement alongside a 2.7× base
disagreement is itself diagnostic — the firms agree on the *growth* story and
disagree on what they are counting.

**Three segment facts the sources do agree on**, and all three are commercially
load-bearing:

1. **Public-sector plans are the majority** — Mordor puts public plans at
   **51.05% of 2025 market size**.
2. **On-premises still dominates deployment** — unusual for a 2026 software
   category.
3. **North America is the largest regional market.**

⚠️ **No independent 2026 vendor-share ranking was located.** Recorded as an
informed gap rather than filled from a directory. This differs from pass 12,
where a vendor list (FICO, Experian, CGI, Katabat/Finvi…) was at least
nameable from secondary sources; here the sizing reports returned **market-size
estimates only and no vendor landscape at all**.

The on-prem + public-plan + long-liability combination explains the shape of the
opportunity: pension administration is dominated by **long-lived, heavily
customised, on-premises systems carrying 30-to-70-year obligations**. That is a
**modernisation and integration** market, not a replacement market — which is
why the useful open-source play is adapters, calculators and assurance harnesses
*around* an incumbent, and why no open platform has ever displaced one.

##### Global AI-in-finance context (from the four mandated global legs, all run)

Unchanged in substance from pass 12 and re-confirmed, so stated briefly: CCAF /
Cambridge **2026 Global AI in Financial Services Report** (628 institutions, 151
jurisdictions) — **81% adopting AI at some level, 40% advanced, fintechs lead
incumbents 47% v 30%**, four of the top five use cases **back-office**, **55% of
industry and 63% of regulators find AI value hard to measure**, data privacy the
top risk at **73%**. Regulators trail industry: **only 20% at advanced adoption**.
Deloitte (Mar 2026) more cautious: **21%** at least moderate *agentic* adoption;
CCAF puts fintech agentic adoption at **57% v 45%** for incumbents. Advanced
economies are **~7× more likely** to reach the "transforming" stage than EMDEs.
One market-intelligence estimate reported via Khaleej Times puts sector AI
investment **above USD 75B in 2026, rising to 125.13B by 2028** (⚠️ single
source).

##### The cross-region law of this plane

**🔴 THE SAME INSTRUMENT, BINDING IN ONE REGION AND ADVISORY IN ANOTHER, AND THE
OUTCOMES DIVERGE AS THIS KB'S OWN THESIS PREDICTS.**

Every prior pass found supply following obligation, but always across *different*
instruments. This plane supplies the control group: a **pension dashboard /
tracking service** was adopted in the UK and proposed in the EU within twelve
months, with opposite legal force.

| | UK | EU |
|---|---|---|
| Force | **Binding**, deadline **31 Oct 2026** | **Non-binding recommendation**, 20 Nov 2025 |
| Outcome | **~85% of pension records connected** | **28 cross-border IORPs, €11.3bn** — still a niche |
| Product | None until **FY 2027/28** | None scheduled |

**Binding force produced a near-complete national data substrate in about three
years. Advisory force produced position papers.** And the UK outcome leaves the
window: **the plumbing is legally finished and nothing consumer-facing runs on it
for another financial year.**

##### The licence law of this plane, and it is a new cause

**Every artefact encoding statutory member-level pension rules is AGPL-3.0;
every adapter around it is MIT.** Measured: `policyengine-us` 179★,
`policyengine-uk` 53★, `policyengine-core` 22★, `policyengine-canada` 20★,
`openfisca-core` 252★, `npsnav` 32★ — all AGPL-3.0, byte-confirmed where
fetched. Against: `policyengine-claude` 31★, `policyengine-taxsim` 19★,
`microdf` 16★ — all MIT.

**The cause is new to this KB.** N79 explained *missing* licences by the authors'
users being compliance officers, not engineers. Here the publishers are
**policy-research and transparency organisations whose mission is that public
rules be publicly inspectable** — AGPL is the mission expressed as a licence, not
an oversight. **Predictor: expect strong copyleft wherever the artefact encodes
public law and the publisher is a research or advocacy body, and expect
permissive licences on its adapters, because adapters serve adoption.**

The sole exception confirms the rule by its scale:
`grahamstark/ScottishTaxBenefitModel.jl` (**MIT, 8★**) is the only permissive
member-level rules engine on the plane — one academic, one devolved
administration, in Julia.

**Consequence for Globant, stated plainly: on this plane you may wrap, you may
not embed. The CC0 macro tier (`OG-Core` 87★, `Tax-Calculator` 324★) and the MIT
adapter tier are yours with no obligations; the member-level rules engine is not,
in any jurisdiction except Scotland.**

##### The oracle boundary, one plane further out

Pass 12 (N90) established that supply accumulates where a **publishable oracle**
exists. Retirement extends that from *absent* to *impossible*:

- Credit scorecard — oracle in **months** (did they default) ⇒ dense library tier.
- Collections treatment — oracle **absent but constructible** by a willing
  institution ⇒ popular but unlicensed tier (N79).
- **Decumulation — oracle arrives after the member is dead.** Realised **once,
  per person, decades later, never published** ⇒ **no library tier at any star
  level**, and the member-side estate is a graveyard of 0–2★ unlicensed
  calculators.

**What survives is the arithmetic statute fixes** — caps, thresholds, RMD
factors, benefit formulas — because that is **computed, not inferred**, and
testable against the statute today. The plane's own best artefact agrees:
`dma9527/irs-taxpayer-mcp` presents 45 MCP tools and **"never calls a model"**.

**Sales consequence: an advisory retirement model's accuracy claim is
unfalsifiable by construction — not merely unverified. A computation's is
testable. Sell the computation and say why.**


#### Catastrophe & nat-peril risk modelling — Global / cross-region

**The standard is the one genuinely global artefact on this plane, and it is
CC0.** Open Exposure Data (OED) and Open Results Data (ORD), curated by Oasis
under the ODS initiative with **governance handed over from NASDAQ**, give the
industry a common format for exposure and model results. The schema and
documentation are **CC0-1.0**; code, MS SQL scripts and tools are **BSD-3** —
a split grant stated only in README prose, with **no LICENSE file in the
repository at all** (method detail in `repos/trending.md`).

Independent adoption, which is what distinguishes a standard from a proposal:
**PERILS** publishes its industry exposure data in OED, and **Verisk/AIR** made
its CEDE exposure schema publicly available as an open standard, which
`OasisLMF/OpenDataTransform` bridges to. ⚠️ A Moody's/RMS marketing page claims
OED is "utilized by 300 models on the Oasis Loss Modeling Framework" —
vendor-reported, not independently verified. An OED **cyber** extension was
released in February 2023, so the standard already crosses perils.

A second, independent global schema exists and is newer:
**`GFDRR/rdl-standard`**, the World Bank's Risk Data Library Standard
(CC-BY-SA-4.0, 24★, default branch **`1.0`**), with an Apache-2.0 STAC profile
(`GFDRR/rdl-stac`). OED is **insurance-industry** vocabulary; RDL is
**development-finance** vocabulary. They are not competitors and a sovereign or
multilateral engagement will meet RDL, not OED.

**The cross-region structural finding** (full argument in `intel/trends.md`
trends 30–32): the permission gradient runs opposite to the scientific-authority
gradient. Engine BSD-3, vocabulary CC0, science copyleft, calibration data
NonCommercial. The binding constraint globally is **the right to use the
calibration data commercially**, and the gap narrows precisely to the
**vulnerability / damage-function layer** — exposure is commercially solved
(Microsoft Building Footprints ODbL; OpenBuildingMap ODbL v1.0 with occupancy,
height and floor area; Google Open Buildings 2.5D Temporal, dual-licensed), and
**none of those ships damage functions.**

**Global AI-in-finance context this plane sits inside**, from the mandated global
legs: the **CCAF/University of Cambridge 2026 Global AI in Financial Services
Report** (628 institutions, AI vendors and regulators across **151
jurisdictions**, with the IDB, CGAP and the Arab Monetary Fund) finds **81%
adopting AI at some level, 40% advanced**, fintechs ahead of incumbents **47% v
30%**, regulators at only **20% advanced** with **48% of 130 authorities still
exploring or not engaged**, **55% of industry and 63% of regulators find AI
value hard to measure** (rising to **76%** at large institutions), and **data
privacy the top perceived risk at 73%**. Four of the top five use cases are
back-office. Deloitte's March 2026 survey puts **47%** of financial services
firms as highly prepared for AI adoption.

**Primary source worth keeping:** BIS FSI Insights **No. 62**, *"Uncertain
waters: can parametric insurance help bridge NatCat protection gaps?"*, which
names **basis risk, product complexity and regulatory barriers** as the three
constraints on parametric adoption. That list is the global agenda for this
plane, and the first item is a modelling problem the BSD-3 stack can address.

**Global measured absences:** no open-source catastrophe-modelling AI agent; no
permissive global vulnerability dataset; no cross-vendor cat-model comparison
harness that carries a licence (`OasisLMF/OasisEvaluation` exists for it and has
none); no insurance-specific permissive ERP, 14th consecutive pass.
#### Depositor-file readiness & deposit insurance determination — Global / cross-region (2026-12-02, pass 18)

**The global layer here is unusually strong, because one standard-setter covers
all eight regimes measured.**

**IADI is the common instrument.** The **IADI Core Principles for Effective
Deposit Insurance Systems** were revised **September 2025** (the review launched
in 2024, which is why some sources date the revision to 2024). **Principle 15
retains the seven-working-day reimbursement standard as an essential
criterion.** A **three-day aspirational best practice** is reported as added by
the revision; **this was not verified against the IADI text and is not asserted
here.** IADI and the IFSB also jointly publish **Core Principles for Effective
Islamic Deposit Insurance Systems (July 2021)**.

**The one number on this plane.** The **IADI 2026 Global Trends Report**:
deposit insurers with access to depositor records **before** failure begin
reimbursement within seven days in **72%** of cases, against **64%** for those
who obtain access only after the resolution process starts. **An eight-point
spread is modest, and saying so is more useful than overselling it** — but it
runs in the predicted direction and it is the only quantification of
pre-positioning this plane offers. It is also the sentence to put in front of a
client: the regulator's own trade body has measured that pre-positioned data
makes the statutory deadline achievable.

**IADI's digitalisation paper names both halves of the AI case**: automation can
streamline assessment of depositor eligibility and speed payout preparation, and
bank failure itself makes accurate, timely depositor information harder to
obtain. Taken together they point away from the obvious product. **The
opportunity is not an agent that pays depositors — it is an agent that keeps the
data payable.** The payout runs once; the readiness duty runs forever, and in
the US, Canada and Australia it is explicitly tested or attested.

**The supply-side finding, and it corrects this KB's own rule.** Since pass 5
this KB has held that *open source follows the file that more than one party
must read*. The depositor file satisfies every visible condition — two readers,
a legal deadline, field-by-field prescription, eight jurisdictions — and the
open-source supply is **zero**. **The clause needs a fifth condition: the file
must be read repeatedly by more than one party _in normal operation_.** This
file is submitted once, by an institution ceasing to exist, to a counterparty it
will never deal with again. No recurring exchange, no community, no parser.
ISO 20022 has thousands of daily readers on both sides; a Part 370 output file
has one reader, once, ever. **That refinement is predictive and should be used
on future planes:** before expecting open source, ask not just how many parties
read the file, but how often.

**Where the market has already landed.** Macro Global sells **SCV Alliance** —
run logs, **file hashes**, sign-offs, exception reports — as a **separate
product** from its **SCV Forza** file generator. The vendors have priced the
insight that *proving how the file was made* is worth more than making it, and
they aim at **smaller institutions and credit unions** because large banks build
in-house. Open source has no entry on either side. **If an open-source project
ever appears on this plane, expect a validator rather than a generator**,
because the validator is the part that runs every month.

**Cross-region structural split worth carrying into any global engagement:**
five of the eight regimes pre-position the file (US, Canada, UK, Australia,
Japan), three construct it only after failure (India, Brazil, Mexico — and the
EU's revised regime does not apply until 2028). A global bank therefore cannot
run one depositor-file programme; it can run one **identity-resolution**
programme and eight emitters (Pattern 57).


#### Dormant accounts & unclaimed property — Global / cross-region (2026-12-02, pass 19)

**N106 — Nine instruments, one fact, nine fates. This is the widest regional
divergence this KB has recorded on a single plane.** The triggering fact is
identical everywhere: an account with no owner contact for a period. What
happens next is not a variation in drafting — it is a different legal
disposition of the money. The comparison table is in `intel/trends.md` T111;
the summary is that the same dormant balance will, depending on jurisdiction,
be **held in custody by a state** (US), **held by a central bank for a term set
by its size** (Canada), **spent on public causes with a fund carrying the
reclaim liability** (UK), **channelled into a private grant pipeline** (Japan),
**published and then forfeited** (Switzerland), **donated irrevocably if small
and protected if large** (Mexico), **lent to a student-loan institute** (Colombia),
**moved to a central-bank fund with the claim routed back through the bank**
(India), **held by the market regulator above a threshold** (Australia), or
**never moved at all** (Brazil).

**Consequence for any cross-border product:** jurisdiction is not a
configuration value on this plane, it selects the **object** being computed.
Pattern 57 established one engine over eight clocks; this plane needs one engine
over **ten dispositions**, and Pattern 62 adds the balance-band axis that four
jurisdictions require.

**N107 — Supply exists; permission does not.** Six repositories address this
plane. **All six carry no licence file anywhere in their trees**, and the two
that have a `package.json` declare `"private": true` with no `license` field —
the manifest was read and it **affirmatively withholds**. The usable count is
therefore **zero**, and the only lawful use of all six is as specification and
prior art. Full evidence in `agents/top.md`; the ladder correction that was
needed to measure it honestly is in `agents/trending.md`.

Meanwhile the **adjacent** stack — owner resolution, the part that is actually
hard — has **eight permissive repositories**, all measured by bytes, in
`repos/foundations.md`. The two facts together are the whole commercial reading
of this plane: **open source accumulated where the problem was hard and nobody
was giving the answer away, and stayed absent where a free closed incumbent
already occupied the floor** (`verticals/solutions.md`; `intel/trends.md` T115).

**N108 — The one dated, global opportunity: NAUPA III.** NAUPA II is in
production across all 50 US states and has been the standard since 2004;
**NAUPA III is reported as expected within the coming year and as co-existing
with NAUPA II during the transition.** Co-existence is the billable window —
every holder must emit both and prove they agree — and that is a
differential-oracle problem, this KB's most reused shape (Pattern 48, now
Pattern 61). Recorded with its limits: the timing is from a reporting summary,
**not** from the primary page, and an org named `NAUPAIII` appeared in a search
listing with **no repository resolving under five plausible names**.

**N109 — The cross-plane cross-reference, and it closes a loop pass 18 opened.**
Pass 18 mapped the **depositor file** — the regulator's demand to identify every
depositor within days so they can be **paid out**. This plane is the mirror
image: the depositor who **cannot be found at all**. The two share the same
source data (the core banking customer record, the last-contact date, the
balance) and the same failure mode (an identity that cannot be resolved), but
they are driven by opposite clocks: the depositor file is measured in **working
days** under IADI Principle 15, while dormancy is measured in **years to
decades** — up to 100 years in Canada and 60 before publication in Switzerland.

**The reusable asset is therefore the same asset.** A client that has built a
single customer view for deposit-insurance readiness has already built most of
the owner-resolution substrate this plane needs, and vice versa. Pass 18 found
the depositor-file tooling tier **structurally empty**; this plane finds its
tooling tier **populated but ungranted**. Two adjacent planes, two different
ways of arriving at zero usable open source — and the same Pattern 60 evidence
ledger serves both.

**N110 — What this plane says about the KB's own supply thesis.** This KB's
standing rule is that **open-source supply follows the file that more than one
party must read**. This plane is the first clean *counter-example with a
mechanism*: NAUPA II is a published format read by 50 state administrators and
every holder — maximal multi-party readership — and the open supply is **nil**.
Brazil's SVR has a published institution-facing layout at v13 and the open supply
is **nil**. The thesis does not fail; it gains a necessary condition:

> Supply follows a multi-party file **only where no free, incumbent-blessed tool
> already occupies the entry tier, and where the submission channel is open.**

Here the entry tier is occupied by free closed software that the state treasurers'
network tells holders is accepted, and the channel for several states is an
**encrypted proprietary envelope**. A format being public is not sufficient: the
*channel* has to be reachable too. That refinement should be carried to every
future plane in this KB before an empty tier is called immature.

#### Pass 22 (2026-12-05) — operational resilience: the cross-region picture, and why the supply sits in one region only

**The asymmetry on this plane is the sharpest this file has recorded, and unlike
legal's T127 it has a mechanical explanation rather than a cultural one.** The
open-source supply is **EU-shaped** because the artefact is EU-specific: the
code targets `xBRL-CSV + EBA taxonomy 4.0`, which exists in exactly one
jurisdiction.

Language census of the plane's repositories:

| Language | Repos | Note |
|---|---|---|
| English | ~20 (12 permissive) | EU-targeted regardless of language |
| German | 1 | `Jannes96/ICTSupplyChainMapper` — substantive, **unlicensed** |
| French | 1 | `DORA-QA/dora-register-quality-analyst` — EUPL-1.2, 189 src files |
| Spanish | **0** | Brazil/Mexico regimes exist (LATAM section) |
| Portuguese | **0** | BCB 538 deadline was 1 March 2026 |
| Japanese | **0** | HKMA, MAS, APRA regimes exist (APAC section) |

**The cross-region rule a studio should carry out of this pass:** on a
resilience engagement, **ask what the regulator collects before proposing what
to build.** Where the answer is a published taxonomy with published validation
rules (EU), sell the filing pipeline — Pattern 71. Where the answer is a
spreadsheet or prose (Australia today, Hong Kong, Singapore, Brazil, Canada,
and the US which collects nothing), sell mapping, tolerances and tested
evidence — Patterns 73, 75 and 76 — and do **not** port the filing stack. The
same client-facing capability has two completely different deliverables either
side of that line, and T133 tells you which side you are on before you staff the
work.

**Global adoption baseline for this plane's pitches** (Cambridge CCAF 2026
Global AI in Financial Services Report, 628 institutions, vendors and
authorities across 151 jurisdictions): **81%** of firms adopting AI at some
level; **40%** of industry respondents at advanced adoption against **20%** of
regulators; fintechs ahead of incumbents (**47%** vs **30%**); **55%** of
industry and **63%** of regulators find AI value hard to measure; **data privacy
the top-cited AI risk at 73%**. Deloitte's March 2026 survey adds that **84%**
of financial-services firms have not redesigned jobs or work around AI
capabilities. Four of the top five AI use cases in the sector are back-office
functions — which is where this entire plane lives.

#### Pass 23 (2026-12-05) — retail disclosure: the cross-region picture, and the law this plane corrected

**The plane in one table, all counts first-hand `gh api search/repositories` on
2026-12-05.**

| Region | Artefact | Format class | Plane-specific repos | Permissive |
|---|---|---|---|---|
| EMEA (EU) | EPT / EMT (FinDatEx) | **bespoke Excel template** | **6** | 5 |
| EMEA (UK) | CCI product summary | **no format at all** | **0** | — |
| North America | N-1A risk/return summary | **generic standard** (Inline XBRL) | **0** | — (generic stack is MIT/Apache) |
| APAC (Australia) | PDS under RG 168 | prescribed document, no machine format | **0** | — |
| LATAM (Brazil) | lâmina, published in bulk | PDF + bulk open data | **2** | **0 — both unlicensed** |

**What this plane changed in the KB's own theory.**

⇒ ★★★ **T138 amends T19.** T19 said open-source supply follows the *file format*.
Measured across five regimes in one plane, the sharper law is that supply follows
the format's **bespokeness**: a mandated format that instantiates a
general-purpose standard recruits **no** domain-specific code, because the
general toolchain already covers it. **The worst case for open-source supply is a
format that is prescribed *and* generic** — mandatory, machine-readable, and
nothing left to write. T19 as written scored North America highest; North America
measured **zero**.

⇒ **T139 refines T21.** T21 said open source follows the file that *more than one
party* must read. This plane shows **both parties must be firms**. The KID has
two readers — manufacturer and consumer — and recruits almost nothing. The EPT
has a manufacturer and a distributor, both with systems and mutual liability, and
recruits everything. **A consumer cannot run a validator.**

⇒ **T137 is the natural experiment.** The UK *strengthened* the disclosure duty
(outcomes-based, Consumer Duty-enforced) while *abolishing* the format, and the
supply is **0**. The EU kept the format and has **20**. **A duty does not recruit
code. A format does.**

⇒ **T140 adds a repo shape.** The plane's most-starred repo
(`org-regit-io/regit-covariance`, Apache-2.0, 5★) exists to **contradict** the
prescribed methodology — an *adversarial second opinion against a prescribed
formula*, which is not T23's "wrapper around a register".

⇒ **T141 makes the `NOASSERTION` rule symmetric.** In one pass it covered a
**modified-terms risk** (`karlkauc/findatex-validator`: −89 B, §4 and §9 altered,
README claiming Apache-2.0 three times) **and** a careful, valid, permissive
**incorporation by reference** (`Arelle/Arelle`, 3,990 B / `0ab43a73de0e`).
⇒ **`NOASSERTION` predicts neither care nor risk. Only the bytes decide, and for
a non-canonical count only the diff decides.** This explicitly qualifies
legal 26's one-sided reading.

**The cross-region product gap, stated as a gap and not as a plan.** No open
tooling maps between the regions' risk scales — **PRIIPs SRI 1–7, Brazil 1–5, and
the UK no scale at all**. A manager distributing across EU, UK and Brazil has
three incomparable disclosures of the same product and no published
reconciliation. **Brazil is the only region where the whole population is
downloadable, so it is the only region where such a mapping can be *validated*
rather than asserted.**

**Globant positioning on this plane, in one line.** Sell **validation and
analysis where the format is generic** (North America), **the firm-to-firm
exchange gateway where the format is bespoke** (EU), **content governance where
there is no format** (UK), and **the corpus-based comparability product where the
population is public** (Brazil). **Do not sell a document generator anywhere.**

#### Pass 24 (2026-12-06) — beneficial ownership: the cross-region picture, the law this plane corrected, and the prediction it falsified

**One plane, opposite signs in two regions inside eighteen months.** The **United
States permanently repealed** domestic beneficial-ownership reporting (final rule
2026-08-11, effective **2026-08-14**) while the **European Union is building**
the same artefact to a **2026-07-10** transposition and **2027-07-10**
application deadline, interconnected through **BORIS**. The same plane is being
dismantled in one region and constructed in another, which makes it an unusually
clean setting for this KB's recurring question: **does a mandated artefact
recruit open source?**

**The answer, measured across eight registries in one pass, is that the mandate
is not the variable at all.**

| Registry | Publicly accessible? | **Bulk corpus?** | Repos |
|---|---|---|---|
| UK Companies House PSC | Yes, free | **Yes** — monthly full snapshot | **28** (+8 bulk-specific) |
| Norway Brønnøysund (Brreg) | Yes | **Yes** — open bulk | **22** |
| Indonesia (bo.ahu.go.id) | API; not published as BODS | No | 2 |
| China GSXT / SAMR | Public lookup | No | 2 |
| **Nigeria CAC BO** (4M+ companies, Africa's first) | **Yes, with API** | **No — tap only** | **0** |
| Germany Transparenzregister | **Access-restricted** post-CJEU | No | 0 |
| Hong Kong Significant Controllers Register | Company-held, not searchable | No | 1 |
| US FinCEN BOI (~32M entities, criminal penalty) | **Never public**; repealed | No | 1, abandoned on creation day |

**★★★ The law, corrected twice in one pass.** Pass 23's **T137** held that *a
duty recruits no code and a format does*. The UK breaks it: **no prescribed
beneficial-ownership format exists, and the UK holds the richest supply on
Earth.** The first repair — *public access recruits code* — then broke on
**Nigeria**, which publishes a public register over 4 million companies with an
API and has **zero** repositories. The surviving form, and the one this KB should
carry forward:

> **A duty creates filers. A published *corpus* creates builders. An API *tap*
> creates neither — it answers a question, where a corpus supports a product.**

The UK supplies the decisive evidence because it ran **both instruments on one
registry under one statute inside fourteen months** — identity verification, a
criminal-penalty duty on 7M+ officers, returned **4 and 1** repositories; the
free monthly PSC bulk snapshot returned **28 and 8**, two independent MCP
servers and the registrar's own MIT SDK. Jurisdiction, language, legal system and
developer population are all held constant, which no cross-country comparison
achieves. See **T144** and **T145**.

**🔴 And this corrects T138, which is the more uncomfortable half.** T138
concluded that *machine-readability does not recruit code; bespokeness does*,
explaining pass 23's North American zero by the generic toolchain already
covering it. On this plane the generic-toolchain explanation is unavailable —
there is no generic beneficial-ownership reader — and yet the pattern still
splits by **publication shape** rather than by bespokeness. ⇒ **T138 is
narrowed: it explains why a tagged filing attracts no plane-specific code, but
it does not generalise to planes without a generic reader. Publication shape
does.**

**🧪 This independently confirms T142 on a different plane.** Pass 23 found that
Brazil alone publishes the *entire population* of retail fund disclosure sheets
as open data. That is the corpus-versus-tap distinction, arrived at twice in two
days from two unrelated measurements. **It is therefore promoted from
observation to this KB's operative test**, and the question to put to any
client's regulatory roadmap is no longer *"what must we file?"* but **"what does
the registry publish, and in what shape?"**

**The supply picture, cross-region.** `beneficial ownership` returns **156**
repositories, `beneficial ownership data standard` **37**. The ecosystem is real
and it has a centre: **BODS**, maintained by **Open Ownership**, a non-profit
rather than a regulator — which **confirms pass 23's T139** (the code sits on the
*industry body's* artefact, not the regulator's) on a second plane. But the
organisation **splits its licence by layer** — permissive standard and adopter
libraries, **AGPL-3.0 register and pipelines** (**T147**) — and **the running
register has been switched off**: `openownership/register` is `archived: true`,
last pushed 2024-10-30, the public instance closed **2024-11-29**. **The standard
outlived the register.**

**The agent layer is four days old and regionally lopsided.** Seven agent/MCP
repos, six MIT, pushed mostly **2026-12-02 → 12-05**: UK ×3, Norway, Spain,
China, plus one BODS-wired CDD tool. **Every one wraps a register that publishes
openly; none wraps FinCEN.** Nobody has composed them into a single surface, and
that composition — normalising every register into BODS so countries stay
swappable — is the clearest unclaimed engagement on the plane (**Pattern 85**).

**Where a studio should stand, cross-region.** EMEA for the UK corpus and the
AMLD6/BORIS build-out; LATAM for Colombia's 5%-threshold procurement-integrity
play and Brazil's open CNPJ corpus; APAC for internal statutory registers, since
no corpus exists to sell; North America for private CDD graphs, since the public
register is gone. **The permissive chain for all four exists and is verified**
(Pattern 83); **the one thing that does not exist is a maintained, permissively
licensed, runnable register platform** — and that absence, not the regulation, is
the engagement.
#### Pass 25 (2026-12-06) — the crypto travel rule: the cross-region picture, the law this plane extended, and the instrument rule it corrected

**The duty, stated precisely — and the trap that nearly mis-stated it.** ★★★
**FATF's revised Recommendation 16, agreed 12–13 June 2025 with global
implementation expected by end-2030, DOES NOT APPLY TO CRYPTO.** FATF chose not
to extend it directly to virtual assets; **crypto obligations remain anchored in
the Interpretative Note to Recommendation 15, which dates to June 2019.** A
draft implementation-guidance consultation on the revised R.16 ran to
**21 August 2026**. ⇒ **The live crypto instrument is seven years old and the
newly amended one governs wires.** Anyone selling "revised R.16 readiness" to a
VASP is selling against a rule that does not bind it (**T155**) — the same
failure mode as `legal` 28's maintenance-obligation finding, in a second
industry.

**Adoption — four figures that measure different things, listed not averaged.**

| Channel | Figure | What it measures |
|---|---|---|
| **FATF 7th Targeted Update, published 16 July 2026** | **83%** of surveyed jurisdictions — **91 of 109** — have enacted travel-rule legislation, up from **73%** a year earlier | Legislation passed |
| Secondary, January 2026 | **85 of 117** jurisdictions | Legislation, different denominator |
| Secondary, March 2026 | **42 countries** "now compliant" | Compliance, undefined |
| Secondary | **~60%** enacted, with enforcement lagging; **59%** have not enforced | Enforcement |

⚠️ **The denominators and the verbs differ (enacted vs compliant vs enforced),
so these are not four estimates of one quantity. The FATF row is the only
primary-attributed one and is the one to quote — and it was NOT read first-hand
(see the network item).**

**★★★ The structural finding, and it is this KB's contribution to the fleet's
central law.** The law after pass 24 read *publication recruits code; a duty does
not* (T144, repaired by T145). **This plane confirms it for a fifth consecutive
pass and then extends it.** IVMS 101 **is** published, and code duly exists — 21
byte-verified canonical-MIT bodies, largest 51★, most active pushed six days
before this pass. **But not one artefact is independently usable**, because the
duty is **bilateral**: compliance needs a reachable, compatible counterparty.

⇒ **THE UNIT OF COMPLIANCE ON THIS PLANE IS A COUNTERPARTY, NOT A FILE.** Every
earlier plane in this KB produced a **file** (a KID, a BODS record, a depositor
file, an AEOI XML); this one produces a **message**, and a message needs someone
at the other end. The three tethers measured — **network membership** (`envoy`
needs mTLS certificates from the directory), **retained vendor logic**
(`sumsub/gtr-gateway`, whose README says Sumsub keeps all payload-building and
matching), and **a proprietary runtime** (`agentic-star`, `PlatformRequired`,
no degraded mode) — **are all MIT-licensed and none is sufficient alone**
(**T154**).

**And the standard-setter has declined to close the gap.** FATF's own framing
names **four structural gaps** — the **sunrise issue**, **tool
interoperability**, **supervisory capacity**, **unhosted wallets** — and
**FATF's standards do not require interoperability between tools.** **10+
competing networks** exist and most do not interoperate. Consolidation is
private: **TRP and TRISA announced interoperability in November 2023**;
**VerifyVASP acquired Sygna in April 2026**. ⇒ **The fragmentation is a design
decision by the body that wrote the duty, not an implementation lag** — which is
why `envoy`'s **dual-protocol support is the single most commercially relevant
feature on the plane.**

**The supply-side mechanism (T163), and the most actionable sentence in this
pass.** The rule needs two controls: **screen the parties** (unilateral,
published lists) and **transmit to the counterparty** (bilateral, over a
network). `sanctions screening mcp` returns **79** repositories; travel-rule
**messaging** agents number **one**. ⇒ **The agent layer forms where a developer
can TEST IT ALONE.** Testability, not difficulty, predicts whether an agent gets
written. **Build the screening half speculatively; sell the messaging half as an
integration.**

**Where a studio should stand, cross-region.** **EMEA** for the zero-threshold
TFR build and the name-matching layer it loads; **APAC** for the scheduled move
to zero thresholds (Korea, February 2027) and the only jurisdiction-specific
rule mapping that exists in code; **North America** for the recordkeeping file,
since the US rule is unfinished and Canada's is clear; **LATAM** for Brazil's
phased BCB programme and nothing else yet. **Cross-region, the one unclaimed
engagement is the private-consortium deployment (Pattern 90)** — fork
`trisacrypto/directory` so the *client's* consortium owns the membership gate,
which is the only way the permissive stack delivers compliance without buying a
network.

**Instrument corrections this plane forced, carried in `intel/trends.md`:**
**T156** — this KB's `fe2a9817987f` is a **word-sequence** hash, not a byte hash;
three word-identical MIT grants measure exactly **1,020 B with three different
`sha256`**, differing only in **line wrapping**, so raw `sha256` fingerprints
formatting and **a mismatch is not evidence of a modified grant**. **T164** — the
Apache-2.0 appendix is **designed to be filled in**, so it needs its own
normalisation, and the MIT recipe applied to an Apache file correctly returns the
empty-string sentinel `e3b0c44298fc`. **T157** — **CC0-1.0 expressly withholds
patent and trademark rights**, reversing the usual permissiveness ordering where
it costs money. **T165** — group by licence `sha256` to count *opinions*, probe
per repo to establish *facts*; two owners here cloned one file across all repos
while a third wrote five distinct ones.

⚠️ **Network policy, and it is a configuration item rather than a research
defect (T160).** `www.finos.org` and `www.linuxfoundation.org` both return
**`getaddrinfo ENOTFOUND`**, with the error stating the host is **outside this
session's allowed network domains** — **a second confirmation, in a second
industry, of this KB's T152.** Probing stopped at the second host. **No primary
text on this plane was read**: FATF's 7th Targeted Update, 31 CFR 1010.410,
FINTRAC guidance, Regulation 2023/1113, SI 2026/621 and BCB Resolutions
519/520/521 are **all secondary-channel here**. ⇒ **"Primary source not read"
means blocked by session policy, not unavailable to the world. A run under a
different network policy closes most of the conflicts flagged above with no
further research** — and that, not more searching, is what this plane needs
next.

⚠️ **The inherited FINOS item is discharged and closed.** The **64%**
agentic-AI-in-production figure at `agents/trending.md:883` is recorded as
**`[UNVERIFIED — host blocked by session policy; 64% not located in either
candidate publication]`**. There are **two distinct 2026 FINOS/LF
publications** — the **State of Open Source in Financial Services survey**
(fielded **25 June 2026**, results first unveiled at OSFF New York) and a
**separate** report synthesising a **June 2026 London summit** — and the KB's
single attribution to "FINOS/LF's 2026 survey" **conflates them**. ⚠️ **Its
withdrawal could NOT be confirmed either.** The KB's own counter-measurement
beside it (seven MIT repos on open-finance rails, largest 336★) was measured
in-house and stands.

#### Pass 26 (2026-12-07) — accessibility as a financial duty: 826 repositories against 1, and why abundance is not discharge

**This plane is the thick end of the axis pass 25 measured at its thin end, and
the ratio is the most extreme this KB has recorded.**

| Query | `total_count` |
|---|---|
| `accessibility mcp server` | **826** |
| `a11y agent` | **404** |
| `wcag mcp` | **298** |
| `axe-core accessibility agent` | **86** |
| travel-rule messaging agents (pass 25, T163) | **1** |

**826 : 1, across two planes of the same industry — and the discriminator is
neither market size nor regulatory severity.** The travel rule carries criminal
AML exposure; accessibility carries administrative fines of €250–€100,000. **It
is TESTABILITY (T171):** accessibility conformance is maximally unilateral — you
test your own property, against criteria the W3C publishes free, with no
counterparty to provision and no credential to obtain. **A control a lone
developer can run to completion on a laptop gets an agent layer; a control
needing a willing second party gets one repository.** T163 is now measured at
both ends of its own axis and holds at both.

🔴 **AND THE COUNTERWEIGHT THAT MUST TRAVEL WITH THAT NUMBER (T172): the 826
repositories cannot certify the duty, and the literature does not agree how far
they get.** Automated coverage of WCAG success **criteria** is reported at
**15 of 50 ≈ 30%** (WCAG 2.1 AA), **17 of 55 = 31%** (a W3C task force figure as
cited), **7 of 55 = 13%** at high accuracy with 25 more partial, and **~one
sixth** in older academic work — against a widely-quoted **~57%** from Deque's
2021 audit data which measures **share of issues BY VOLUME** and is acknowledged
to be dominated by **colour contrast**, where automation is near-perfect. ⚠️ **A
2026 ScienceDirect paper reporting axe-core and Pa11y at "100.0%" of 39 criteria
is irreconcilable with every other figure and its method was not verified —
recorded as a conflict and NOT adopted.** **USE THE RANGE, NEVER A POINT.**

==> ***!!! **THE TWO MOST-QUOTED NUMBERS ANSWER DIFFERENT QUESTIONS AND THE
INDUSTRY QUOTES THE WRONG ONE. A compliance claim is a statement about CRITERIA;
"57%" is a QA statement about ISSUE VOLUME. A studio reporting "57% automated
coverage" to a bank's compliance function has substituted a QA metric for a
legal one. Combined with the uncited harmonised standard (T166), the scarce
deliverable on this plane is DOCUMENTED HUMAN JUDGEMENT — which is what a studio
sells and what the 826 repositories do not contain.** !!!***

**The licence geometry, cross-region (T168).** The permissive licence sits on
the glue and the engine is copyleft, in **two independent project families**:
`axe-core` is **MPL-2.0** (7,991★) and `pa11y` **LGPL-3.0** (4,610★) while the
agent layer wrapping them is MIT; `veraPDF-library` is **GPL-3.0** while
`veraPDF-rest` is **MIT**. ==> **An ingestor that records the licence of the
repository it found records MIT and is wrong about the deliverable.
GENERALISATION FOR ANY INDUSTRY: where the valuable artefact is a RULE ENGINE,
expect the engine to be copyleft and the integration permissive — the permissive
licence lands on the part that is cheap to rewrite.** The permissive escape is
real and must be chosen deliberately: **Lighthouse (Apache-2.0),
`IBMa/equal-access` (Apache-2.0), `microsoft/accessibility-insights-web`
(MIT)** — all three byte-verified.

⛔ **And the commercial trap at the top of the star ranking: `ctoldigital/axuse`,
819★, the most popular artefact on the plane, is PolyForm Noncommercial 1.0.0
while the API reports `NOASSERTION` (T169). A shortlist ordered by stars puts a
forbidden licence first, and an SPDX-keyed filter mislabels it "unlicensed"
rather than "prohibited".** `PolyForm` and `Noncommercial` were both at **0**
occurrences in this KB before this pass.

**Control group, labelled: the four mandated regional searches again returned
generic AI-adoption material** — CCAF/Cambridge **81%** of financial-services
firms adopting AI, **four of the top five use cases in the back office**,
**55%** of industry and **63%** of regulators finding AI value hard to measure.
⚠️ **This is the same survey pass 25 catalogued; it is NOT this plane and NOT
new. Fourth consecutive confirmation of T161: search the INSTRUMENT (2019/882,
BFSG, BCRA "A" 7517, ONTI 6/19, e-MAG, NTC 5854, KWCAG 2.1, JIS X 8341-3), never
the industry.**
#### Pass 27 (2026-12-08) — the shutdown-and-audit duty: 175,000 stars answer "what happened" and 6,654 answer "can you stop it"

**The cross-region picture.** This is the first plane in this KB where the
supply is **complete, permissive and horizontal**, and the missing piece is not
code at all — it is the mapping from a supervisor's instrument to the controls
the code already provides.

**The asymmetry, measured.** A term census over the downloaded READMEs of the
plane's candidates (not over search snippets):

- Trace/eval tier, permissive or hybrid: **~175,000★**
  (`langfuse/langfuse` 38,344 hybrid · `mlflow/mlflow` 29,138 ·
  `promptfoo/promptfoo` 28,126 · `comet-ml/opik` 23,583 ·
  `confident-ai/deepeval` 19,957 · `openai/evals` 19,854 ·
  `EleutherAI/lm-evaluation-harness` 14,616 · `traceloop/openllmetry` 7,567 ·
  `guardrails-ai/guardrails` 7,676 · `interpretml/interpret` 7,002 ·
  `evidentlyai/evidently` 8,110 · and the rest).
- Purpose-built **containment** projects: **two** —
  `microsoft/agent-governance-toolkit` (MIT, 6,654★) and `agenthof/agenthof`
  (Apache-2.0, **0★**).
- `comet-ml/opik` and `langfuse/langfuse` — 61,927 stars between them — name
  **`OpenTelemetry` 9 and 8 times** and **`kill switch` zero times.**

**The duty is conjunctive and the market is not.** OCC 2026-54 asks for a
demonstrable halt *and* a reconstructable decision in the same breath. Roughly
96% of the permissive stars on this plane serve the second clause.

**The law this plane corrected.** This KB had `OCC` **81 times**, `MAS` **263
times**, `SR 26-2` **15 times** and `kill switch` **zero times** before today
(T181). **The regulatory layer was dense and the instrument layer was empty** —
which means every prior pass that cited a supervisor's AI expectation was
describing a duty whose discharge this KB could not specify. Corrected.

**The statistic this plane corrected.** The widely republished *"72% of banks
lack AI kill switches and failure reporting"* is a misreading. The Wolters
Kluwer US Banking AI Risk and Governance Index asked **230 US banking
professionals** which area their bank was **least prepared for**; **72% is the
combined share naming one of two areas** — ~38% regulatory reporting of AI
failures, ~34% model kill-switch protocols (T185). **Second AI-adoption figure
this KB has had to correct, after the republished "70%+ will deploy agentic
AI".** Both corrections have the same shape: a narrow instrument, recombined
into a broader claim, then republished.

**Where the duty is strongest relative to the supply.** Ranked by how much of
the gap a studio must close:

| Region | Legal object | Dated? | What the client cannot buy |
|---|---|---|---|
| APAC (Singapore) | MAS AI risk management guidelines, 7 Oct 2026 | **Yes — Oct 2027, Oct 2028** | A MAS control matrix. Nothing permissive ships one |
| EMEA | AI Act (deployer) **+** DORA (ICT third party) | Yes — 2 Aug 2026 / **2 Dec 2027** for credit scoring | A single evidence file that satisfies both consumers from one schema |
| North America | OCC 2026-54 examiner framework over a model-risk rule (SR 26-2) that excludes agentic AI | No — examiner practice | A tested kill-switch latency and a replayed decision |
| LATAM | **No instrument found** | — | A reason to build before a rule exists, stated honestly |

**The licence geometry of this plane, and it is the cleanest this KB has
measured.** Fourteen usable agent-tier rows, **all fourteen MIT or Apache-2.0** —
no copyleft, no noncommercial, no source-available among the usable set. That is
not luck: the buyers of agent-governance tooling are enterprises that refuse
copyleft, so the supply was built permissive from the start. The two exceptions
prove the rule by sitting at the **revenue** layer, not the adoption layer:
`Arize-ai/phoenix` is Elastic-2.0 while its own instrumentation library
`Arize-ai/openinference` is Apache-2.0, and `langfuse/langfuse` is MIT
everywhere except four `ee/` directories (T186, T187).

**Opportunity, stated once and placed per region below:** the supervisor's
checklist is short, public and non-binding; the permissive supply underneath it
is complete; **the mapping between them is a configuration artefact, not a
product.** Build one evidence pack on MIT/Apache components and the same shape,
with different cells, serves the OCC now, MAS from October 2027, and an EU
deployer through December 2027.


#### Pass 28 (2026-12-09) — the post-quantum migration duty: the cross-region law, the measured cost, and the supply chain under all four regions

##### The cross-region law of this plane

**Three of four regions made a DOCUMENT binding. None made being quantum-safe
binding.**

| Region | Instrument | Dated obligation | Binding? |
|---|---|---|---|
| North America | EO 14412 (22 Jun 2026) + Treasury QRTF (24 Aug 2026) | **none for banks** (2030/2031 are federal-system dates) | — |
| EMEA | FINMA Guidance 05/2026 (9 Jul 2026) | **PQC roadmap by mid-2027**, no migration end-date | disputed |
| APAC | MAS CP P019-2026 (6 Nov 2026) | **migration plans filed with MAS by 30 Jun 2027** | **reported non-binding** |
| LATAM | none located; BCB manual v6.00 still requires RSA | — | — |

**Over all four: the G7 Cyber Expert Group roadmap** (January 2026) — planning
2025–2027, risk assessment through 2029, **execution by 2034**, with critical
systems variously reported at 2030–2032. ⇒ **The work that is actually dated,
everywhere, is discovery and documentation, and it is due inside eighteen
months. The cryptography has no deadline in any of the four.**

🔴 **The regional asymmetry runs opposite to this KB's standing prior.** North
America — the region that supplied the only examiner checklist on pass 27's
plane — is **the only one here with no date on its banks**, and the earliest
date on Earth belongs to **Switzerland**. **Second plane in three passes to
contradict "NA leads on prudential technology rules."**

🥇 **And the deepest cross-region finding is that the duty's deadline is not set
by any regulator.** The exposure this plane addresses is **retroactive**:
traffic captured today is decrypted when a capable machine exists, so **the
compliance date and the risk date are different dates**, and no instrument in
any region closes the gap between them. **For long-lived financial
confidentiality — mortgage files, KYC dossiers, custody instructions, 30-year
records — the migration is already late everywhere, including in the region
with the earliest date.**

##### The measured cost of post-quantum, first-party

Run in this session (Go 1.24.7 `crypto/mlkem` / `crypto/ecdh`, Xeon @2.30GHz,
20,000 iterations, behind a correctness gate asserting
`Decapsulate(ciphertext) == sharedKey`):

| | client share | server share | total |
|---|---|---|---|
| X25519 only | 32 B | 32 B | **64 B** |
| **hybrid X25519MLKEM768** | **1,216 B** | **1,120 B** | **2,336 B — ×36.5** |

**CPU: client ×1.44. Server ×0.58 — the post-quantum half is cheaper than the
classical curve it sits beside.** ⇒ ***!!! **Every vendor framing of PQC as a
compute problem is backwards. The constraint is byte-shaped: QUIC's 3×
amplification limit, POS/ATM and embedded stacks with fixed buffers,
smartcards, and middleboxes with handshake-size assumptions.*** !!!*** The byte
figures are **FIPS 203 parameter sizes** and are implementation-independent; the
µs figures are one machine and the X25519 baseline may be pessimistic.

##### The supply chain under all four regions, and the part of it that is retired

**There is no financial-specific code on this plane** — `post-quantum banking`
returns **49** repos whose top eight sit at **22/9/3/2/2/2/2/2★** and include
**two personal homepages**. The real supply is general-purpose and splits in
two: **algorithms** (`openssl/openssl` Apache-2.0 31,674★; `liboqs` MIT 3,223★;
`oqs-provider` MIT 530★; `bcgit/bc-java` MIT 2,721★ — **the JVM path, which is
how ML-KEM reaches core banking and payment switches**; `aws/aws-lc`,
`cloudflare/circl`, `randombit/botan`, `rustls/rustls`) and **inventory**
(`cdxgen/cdxgen` 1,151★; `cbomkit/cbomkit` 192★; `cbomkit/sonar-cryptography`
110★; `CycloneDX/specification` 593★; `sbom-tool/sbom-tools` MIT 276★).

🔴 **And the upstream of the algorithm layer is retired and unlicensed.**
`PQClean/PQClean` — **954★, archived, last push 2026-08-04, SPDX NONE** — carries
a **Retirement Notice** and has **no top-level licence file at any of 18 probed
paths** (with a same-repo `README.md` control at 200, so the absence is
measured). Successors under `pq-code-package`: **mlkem-native** (282★),
**mldsa-native** (147★), **slhdsa-c** (17★) — all three **multi-grant
permissive and all three badged NOASSERTION**. ⇒ **A bank told to migrate links
liboqs; liboqs's cores came from PQClean; PQClean has no top-level grant and was
retired four months ago. The permissive badge at the top of this stack does not
reach the bottom of it.** Cite the successors.

##### Global numbers added this pass

- **Vocabulary**: `cbom` **749** repos (**clean — 7 of top 8 genuine**),
  `pqc migration` 411, `cryptographic inventory` 199, `crypto agility` 182,
  `pqc inventory` 126, `harvest now decrypt later` 82, `cryptographic bill of
  materials` 67, `post-quantum banking` **49 (worthless)**,
  `quantum safe banking` 18, `post-quantum finance` 16. ⇒ **The token naming
  the ARTEFACT is clean; the token naming the INDUSTRY is noise.**
- **Readiness**: the HKMA's index at **2.3 / 10** is the only quantified
  regional readiness figure located, in any region.
- **Sentiment**: Febraban **71%** of Brazilian banks judge quantum relevant
  short/medium-term; FINMA's guidance rests on a survey of **60** institutions.

##### Sizing — refuse a single number, for the fifth consecutive pass

No credible market size for financial-sector PQC was obtained. The one figure
surfaced came from a **vendor market-outlook page** with no methodology, on a
plane where **49 repositories and two personal homepages constitute the
industry's open-source footprint**. ⇒ **Decline to size it.** What *can* be
stated to a client: **three regions owe a document inside eighteen months, no
region requires working post-quantum cryptography by any date, no
financial-specific open source exists, and the measured cost of the change is
2,272 handshake bytes rather than CPU.**

##### Opportunities by region — pointer

Region-placed opportunities for this plane sit in their own sections above:
**North America** — third-party cryptographic posture assessment, because no
rule binds the bank and procurement is the trigger (Patterns 107, 110). **EMEA**
— the FINMA-shaped roadmap before mid-2027, with DORA's silence as the upsell
(Patterns 108, 111). **APAC** — the MAS 30 Jun 2027 filing, sold into a sector
the HKMA has already scored at 2.3/10, and led technically on bytes (Patterns
109, 112). **LATAM** — sell the inventory, not the migration, because the key
exchange already shipped by default and cannot be demonstrated (Patterns 110,
112).



#### Pass 29 (2026-12-10) — settlement acceleration: the region that arrives LAST on Earth, which inverts this KB's own previous pass exactly

**Brazil's February 2028 target is the latest date measured in any region, on
any market, on this plane.**

| Market | State | Next step | Date |
|---|---|---|---|
| **Mexico** | **T+1 since May 2024** | done | — |
| **Chile, Colombia, Peru** | T+2 | T+1 | **Q2 2027 or H2 2027 — DISPUTED** |
| **Brazil** | T+2 | T+1 (**B3**) | **February 2028 (intention)** |

**Mexico is not a laggard on this plane — it is in the leading group.** It moved
with the US and Canada in **May 2024**, after the **CNBV** and **Banxico**
approved the change to T+1 for equity securities in **April 2024**. ⇒ ***Mexico
belongs in the North America cohort operationally and in LATAM geographically,
and on this plane the operational grouping is the one that matters.*** This is
the first plane in this KB where Mexico is measurably ahead of Brazil.

**Chile, Colombia and Peru have confirmed a transition and the window is
disputed:** SWIFT places all three in **Q2 2027**; BNY and BofA describe a move
**rescheduled to the second half of 2027**. ⚠️ `3029-G3`: unresolved, and
`cmfchile.cl` was unreachable (`3029-G1`).

**Brazil's B3 has announced plans to introduce T+1 from February 2028**, and the
sources describing it call it **an intention rather than a confirmed date**
(`3029-G7`). **No Indeval- or B3-specific operational detail was obtainable.**

🥇🥇🥇 **This inverts pass 28 exactly, and that is the most important thing this
pass says about LATAM.** Pass 28 found that **the region with no rule had the
most deployed post-quantum cryptography** — hybrid key exchange arrived as a
library default, so it shipped without anyone deciding to. **Here the region has
the rule and arrives last.** ⇒ ***Region-level generalisations about LATAM have
now failed twice in two consecutive passes, in OPPOSITE directions. The
conclusion is not "LATAM leads" or "LATAM lags" — it is that this KB should stop
making region-level claims about LATAM and place findings by country.*** Mexico
and Brazil sit at opposite ends of this plane and are routinely sold as one
market.

🥇 **And the one piece of agentic code on Earth nearest this plane was written
here.** `vitorluzz/corporate-actions-agent` (MIT, verbatim `244c9ed9d8b2`, 9★,
pushed 2026-07-22) is a code-first agent that extracts, classifies and validates
corporate events, written in Portuguese. **It is the closest thing to a
settlement-lifecycle agent anywhere, and it comes from the market with the
latest deadline.** ⇒ *The capability and the urgency are inversely placed, which
is an argument for building here and selling into EMEA.*

##### Opportunities — settlement acceleration · LATAM

1. 🥇🥇🥇 **Brazil's late date is an asset, not a weakness — sell the runway.**
   February 2028 gives **the longest build-and-validate window on Earth** for
   the fail-prediction model (Pattern 118), which needs labelled history before
   it is worth anything. **Every other market is now too close to its date to
   train a model properly.** This is the only region where the honest pitch is
   "start now because you have time", and it is a far easier sale than a deadline.
2. 🥇🥇 **Stop selling Mexico and Brazil as one engagement.** Mexico has been
   live for two and a half years and needs the North America playbook —
   per-transaction exception queues, SSI hygiene on cost (Patterns 113, 114).
   Brazil needs a programme. **Pitching regional T+1 readiness into Mexico is
   the same error as pitching it into the US.**
3. 🥇 **Chile, Colombia and Peru: the disputed window is the opening.** Three
   markets transitioning together within a twelve-month uncertainty band and no
   published readiness artefact in any of them. **Score them against the UK AST
   scorecard** — it is free, and nothing local exists.
4. 🥇 **Fund the corporate-actions agent that already exists here.** It is MIT,
   verbatim, actively authored, and it is the only adjacent agent on the plane.
   **Extending a living 9★ Brazilian MIT project is cheaper and far better
   positioned than starting a settlement agent from zero** — and it is a
   contribution story in the region, not an extraction one.
5. **Pattern 115's clock table has four LATAM rows and three of them are
   disputed or provisional.** Publishing it with the uncertainty visible is
   itself the regional product.

🔴 **Do not claim LATAM is behind on this plane.** Mexico is in the leading
group, and the one honest statement is that **the spread inside LATAM is from
"live since 2024" to "2028, provisionally"** — which is nearly the full global
range inside one region.

#### Pass 29 (2026-12-10) — settlement acceleration: the cross-region law, the four measurement corrections, and the supply shape under all four regions

##### The cross-region law of this plane

**No regime on this plane makes the settlement cycle the operative duty. Every
one of them regulates a deadline on a message** — the allocation, the
confirmation, the affirmation, the standing settlement instruction. The cycle is
the occasion; the message deadline is the obligation.

**And the regions placed that deadline on opposite sides of the cycle change:**

- **North America** bound the clock **simultaneously** with the cycle
  (Rule 15c6-2, 2024-05-28), and made it **per transaction**.
- **The EU** bound the clock **twenty-two months before** the cycle (allocations
  and confirmations from **2026-12-07**; T+1 on **2027-10-11**).

⇒ ***TWO REGIONS ARE ALREADY INSIDE A LIVE OBLIGATION, AND THE DATE THE ENTIRE
MARKET IS PLANNING AROUND — 2027-10-11 — IS THE LAST STEP RATHER THAN THE FIRST.
A readiness programme scoped to the cycle date is scoped to the wrong date in
both of the regions that matter most by volume. That single sentence is the
pass's commercial output.***

##### The global shape of the supply, measured

| Layer | Best available | Licence | Stars | Verdict |
|---|---|---|---|---|
| Instruction grammar (ISO 15022) | `prowide/prowide-core` | Apache-2.0, verbatim | 296 | **Production-grade** |
| Instruction grammar (ISO 20022) | `prowide/prowide-iso20022` | Apache-2.0, verbatim | 240 | **Production-grade** |
| Post-trade platform | `eclipse-tradista/tradista` | Apache-2.0, verbatim | 24 | **The only one; foundation-governed, live** |
| Deadline / escalation | `finos/fluxnova-bpm-platform` | Apache-2.0 | 119 | **Fit for purpose, created 2025-11** |
| Domain model | `finos/common-domain-model` | **Community Spec 1.0** | 304 | Usable, **patent grant is opt-in** |
| Execution (FIX) | `quickfix` ×3 | **bespoke, BSD-4-like** | 2,020 / 1,164 / 905 | Usable, **advertising clause** |
| Risk | `OpenSourceRisk/Engine` | **bespoke, BSD-3-like** | 844 | Usable, licence at `license.txt` |
| **Settlement agent** | — | — | — | **DOES NOT EXIST** |
| **Fail prediction** | — | — | — | **DOES NOT EXIST (measured 0)** |

🥇 **The primitives are outstanding and the artefact is absent — the inverse of
pass 28, where the standard was settled and the platform missing.** Here one real
platform exists; what is missing is a **clock with an escalation path**.

##### The measurement corrections, because they change what prior passes can be trusted to have found

Four rules this fleet was actively using were wrong, and **three were failing
silently** (full records `T217`–`T225` in `intel/trends.md`):

1. **`grep -ric` census inflates short acronyms without limit** — `SSI` 1,554
   against a true 0. **This plane was one step from being declared occupied and
   closed unopened.**
2. **Unquoted GitHub phrase search inflates up to infinitely** — `"trade
   affirmation"` 15 → **0**, `"settlement discipline"` 2 → **0**.
3. **The MIT byte-equality probe has four failure modes** and is replaced by one
   holder-invariant fingerprint, **`244c9ed9d8b2`**, 10/10 with four negative
   controls.
4. **The licence-absence probe tests only uppercase filenames** and returns a
   **false absence** on an 844★ repository. ⚠️ **False absences were published as
   findings in earlier passes and should be re-swept (`3029-G9`).**

🥇 **And one long-standing ambiguity closed:** "Apache-2.0 = 11,357–11,358 B" is
**one file plus a leading newline**, proven by reconstruction.

##### Global numbers added this pass

- **`"central securities depository"` in repository names and descriptions:
  0.** The institution at the centre of the plane.
- **`settlement fail prediction machine learning`: 0.**
- **Purpose-built settlement repos: 20 measured, ceiling 19★**, and that one is
  a paper-trading simulator. **Five were created in the ten days before this
  pass, one on the day of this pass.** ⚠️ Dated coincidence, not a measured
  correlation — no base rate was established and all five are 0–1★.
- **Six of the plane's eight highest-starred repos report `NOASSERTION`, and all
  six are permissively licensed.**

##### Sizing — refuse a single number, for the sixth consecutive pass

**There is no independent market sizing for settlement-acceleration software**,
and this pass did not find one. What exists is the readiness-consulting market
(unpriced in any source located) and vendor platforms in matching, confirmation
and reconciliation that publish no comparable figures. ⚠️ **Do not reuse this
file's AI-in-finance aggregates to size this plane** — they measure a different
thing, and per this KB's standing warning **its adoption percentages are not
comparable with one another** (individuals versus organisations, vendor versus
independent).

##### Opportunities by region — pointer

**North America** — re-plumb affirmation from a rate to a queue, because the rule
is per-transaction (Patterns 113, 114). **EMEA** — sell against **2026-12-07**,
already live, not October 2027, and resolve the 06:00-versus-23:59 question
(Patterns 113, 115). **APAC** — build fail prediction in India where T+0 is live,
and sell Hong Kong only the date-independent half (Patterns 114, 118).
**LATAM** — sell Brazil the runway, split Mexico into the North America playbook,
and fund the Brazilian corporate-actions agent that already exists
(Patterns 114, 118).
#### Pass 30 (2026-12-10) — payment reversal: the region whose central bank built the adjudicator itself, and where this KB's own declared contradiction is now resolved

**Brazil is the instrument, and it is the strongest public push-rail reversal
mechanism measured by this KB in 30 passes.** Pix's **MED** (Mecanismo Especial
de Devolução) lets a fraud victim obtain a return through the central bank's own
mechanism, and it also covers a receiving institution's operational errors such
as a duplicated transaction. Reported state:

- **Mandatory for all participants from 2026-02-02**, with a further phase
  reported for **2026-10-26**.
- The **receiver's** window to **contest** a return already executed through MED
  rose **from 30 to 80 days effective 2026-09-01**, by **Instrução Normativa BCB
  766 of 2026-07-27**, published in **version 8.5 of the DICT Operational
  Manual**.
- Funds may be **recovered within up to 11 days** of a contestation.
- Recovery reaches **accounts beyond the one that first received the fraud**,
  tracing proceeds across layers — pass 20 recorded up to five account layers
  under Res. BCB 493/2025.
- One source reports the central bank expecting **~40%** of fraudulent Pix
  transactions to become recoverable. ⚠️ **Single source, uncorroborated.**

🥇🥇 **This resolves the OPEN gap this file has carried since pass 20** (line
8843: *"80 days vs 30→80 days vs a 10-day notice; 11 days vs 96 hours"*).
**The figures were never in conflict — they belong to different parties.** The
80 days is the *receiver's* contestation window; the 11 days is the *recovery*
leg; the 10-day and 96-hour figures are the *victim's* notification and the
*PSP's* response. See `intel/trends.md` **`T238`**. ⚠️ **Still secondary-source
only: `bcb.gov.br` was not reachable (`3030-G1`), so IN BCB 766 and DICT manual
v8.5 are cited from commentary and press, not read.**

**Mexico is the opposite case and it is nearly unmeasured.** `"spei devolucion"`
returns **0** repositories and no Mexican instrument was read (`3030-G6`).

🥇🥇 **The Spanish and Portuguese census was run and it paid, exactly as passes
22–25 require.** It surfaced a body of supply that no English query reaches —
and its shape is as informative as its existence:

- `contracargo` — **25** repositories (quoted and unquoted; a single token, so
  immune to `T228` inflation). **Ceiling 0★. Not one has a licence file.** They
  are Spanish-language merchant chargeback portals against regional acquirers:
  https://github.com/Jazum98/contracargos (0★, "Contracargos BAC y NEONET").
- `estorno pagamento` — **31** unquoted, **0 quoted**. The survivors are PSP
  SDKs in which *estorno* is one method among many, not reversal systems:
  https://github.com/mendesalexandre/pix-sicredi (**MIT**, 1,082 B, holder
  `Alexandre Teixeira Mendes`, 0★, pushed 2026-11-17) integrates the Sicredi Pix
  API including *Devolução*.
- `devolucao pix` — **1** quoted, **8** unquoted, **every one at 0★**, including
  https://github.com/salaverrygomesmonique-png/pix-med (0★, no licence, pushed
  2026-12-06) and a **dataset** of MED fraud cases,
  https://github.com/BrunoL28/dataset_fraudes_mecanismo_especial_de_devolucao_pix
  (0★, no licence).

⇒ 🔴 **LATAM has the world's most capable public push-rail adjudicator and an
open layer whose ceiling is zero stars and whose licence coverage is zero.**
That is the sharpest instance of `T229`'s unresolved leg anywhere on the plane.

##### Opportunities — payment reversal · LATAM

| # | Play | Why it lands here specifically |
|---|---|---|
| 1 | 🥇🥇🥇 **The MED contestation response, inside 80 days.** A receiving institution contesting a return must assemble evidence against a fixed window that just quadrupled. | **The window moved on 2026-09-01 and nobody's process moved with it.** A longer window is not relief — it is 80 days of exposure a bank now has to staff. **Zero open-source support: `"devolucao pix"` quoted is 1 repo at 0★.** |
| 2 | 🥇🥇 **The multi-layer tracing artefact.** MED recovers from accounts beyond the first recipient; the trace across layers is the evidence. | **No repository anywhere implements it** — the only MED-related assets found are a dataset and a 0★ stub. Pass 20 established the five-layer shape; this pass confirms the code still does not exist. **Pattern 123.** |
| 3 | 🥇 **Fund and licence the Brazilian Pix integration layer that already exists.** `mendesalexandre/pix-sicredi` is MIT with a verified 1,057-byte canonical body and already implements *Devolução*. | **It is the only permissively-licensed Pix return code measured on this plane.** Sponsoring a real maintainer beats forking a 0★ stub — and `legal` pass 34's distinction applies: the engagement here is **SPONSOR**, not ADOPT. |
| 4 | 🥇 **The `contracargo` licence sweep as a door-opener.** 25 Spanish-language merchant chargeback portals, ceiling 0★, **zero licence files**. | **An institution running one of these in production has no licence to it.** Naming that is a free, concrete, verifiable finding — and it is invisible to any English-language assessment, which is exactly why it opens a door. |
| 5 | **Mexico is a discovery engagement, not a delivery one.** `"spei devolucion"` = 0 and no instrument read. | Declared (`3030-G6`). **Do not price Mexico off Brazil's maturity**; on this plane they are not the same market. |

🔴 **What NOT to sell here:** MED as a universal refund guarantee. Pass 20
already warned that the popular reading of MED 2.0 as a universal refund **is
not supported by the source**, and nothing this pass found changes that. It is a
traceability mechanism with windows and contestation rights on both sides.

#### Pass 30 (2026-12-10) — payment reversal: the cross-region law, the measurement corrections, and the supply shape under all four regions

🥇🥇🥇 **The law of this plane, measured in code rather than inferred from
prose: open source follows the ADJUDICATOR — not the money, and not the
message.** Full derivation in `intel/trends.md` `T229`.

- Where a scheme **decides** disputes, permissive code exists at scale:
  `juspay/hyperswitch` (**Apache-2.0, 46,467★, pushed 2026-12-10**) models
  `PreDispute → Dispute → PreArbitration → Arbitration → DisputeReversal` with
  `DisputeWon`/`DisputeLost` as terminal states. Its own field names give the
  reason: `connector_dispute_id` is the case id *the scheme* issued, and
  `challenge_required_by` is documented in source as *"Evidence deadline of
  dispute sent by connector."*
- Where the remedy is a **request a counterparty may refuse**, the code stops at
  the message definition: `"exceptions and investigations"` **0**,
  `"request for return of funds"` **0**, `"swift gpi stop and recall"` **0**,
  `"sepa credit transfer recall"` **0**, `"iso20022 payment cancellation"` **0**,
  `"rtp request for return of funds"` **0**.
- **It is not a vocabulary gap.** `moov-io/ach` (Apache-2.0, 575★, pushed
  2026-12-10) carries **all 71 Nacha return reason codes** including `R11` and
  `R17`. The codes exist; the lifecycle over them does not.

**The regional comparison, which differs in KIND and not in degree:**

| Region | Right to reversal? | Who decides | Deliverable that follows |
|---|---|---|---|
| North America | **Enumerated ERRORS only, never fraud** | Nobody adjudicates; originator asserts, RDFI may return `R11`/`R17` | Error-classification record + 5-banking-day clock |
| EMEA | **Not yet — PSD3/PSR not law, applicability reported 2028** | Will be allocated by statute | Liability-allocation evidence trail, built early |
| APAC (India) | **Yes, and rerouting on 2026-12-23** | **NPCI/UDIR**, by rulebook, with deemed outcomes | Integration with an automatic adjudicator + agent authorisation chain |
| LATAM (Brazil) | **Yes, and mandatory since 2026-02-02** | **The central bank itself**, via MED | Multi-layer tracing + 80-day contestation response |

🥇🥇 **The inversion, and it is the pass's commercial headline: the two regions
with the STRONGEST adjudicators have the WEAKEST supply.** Brazil and India are
the only push-rail regimes on Earth where a public authority rules on a credit
transfer return, and `"devolucao pix"` quoted is **1** repo and
`"upi chargeback"` quoted is **2**, both at ceiling 1★. **Where the open layer
is richest, the adjudicator is a private card network; where the adjudicator is
a central bank, the open layer is empty.** ⇒ **The engagement in EMEA and North
America is to ADOPT and integrate; in APAC and LATAM it is to BUILD and, in
Brazil's case, to SPONSOR.**

##### Measurement corrections this pass makes to figures already in circulation

1. 🔴🔴 **`chargeback dispute management` = 26 is an unquoted artefact; quoted it
   is 2.** The 26 appears in `gaming`, in this KB's pass 24 gap register, and was
   reproduced by this pass before quoting. **Any conclusion resting on it should
   be restated with 2 — which strengthens the conclusion by an order of
   magnitude.** `intel/trends.md` `T228`.
2. 🔴🔴 **`curl -sI` on `github.com` cannot verify a URL in this session — it
   returns HTTP 403 for a live repository and for one that does not exist.**
   The scheduled task's own instruction specifies it. Use
   `search/repositories?q=repo:<full_name>`. `T239`.
3. ⚠️ **`moov-io/ach` is 575★ as of 2026-12-10**, not 572★ as recorded on
   2026-11-21 at line 74 of `repos/foundations.md`.
4. ⚠️ **Two licence badges on this plane are wrong in opposite directions**:
   an `Apache-2.0` badge over an **edited** licence body (`T232`) and a
   `NOASSERTION` badge over **canonical Apache-2.0 in Markdown** (`T233`).

##### Sizing — refused again, for the seventh consecutive pass

**No independent market sizing for payment-reversal or dispute-management
software was located, and this pass did not look for one beyond the plane's own
searches.** ⚠️ **Do not reuse this file's AI-in-finance aggregates to size this
plane** — they measure a different thing, and per this KB's standing warning its
adoption percentages are not comparable with one another (individuals versus
organisations, vendor versus independent).

##### Opportunities by region — pointer

**North America** — sell the error/fraud boundary and the eligibility clock over
`moov-io/ach`, and say plainly that the instant rails are unmeasured
(Patterns 119, 121). **EMEA** — sell the liability-allocation evidence trail
against the mechanism rather than a date, and clear `dvbern/iso20022`'s licence
in writing (Patterns 124, 125). **APAC** — build the agent authorisation chain
and verify the 2026-12-23 reroute first (Pattern 122). **LATAM** — staff the
80-day MED contestation, build the multi-layer trace, and **sponsor** the one
MIT Pix return library rather than forking a 0★ stub (Pattern 123).


---

#### Reusable identity / KYC onboarding — LATAM (pass 31, 2026-12-11)

**Market map.** The region with **real deployment and no duty whatsoever** — and
this pass states that as a measurement, not an impression (§31.12).

- **Brazil** — the **CIN** (Carteira de Identidade Nacional), linked to
  **gov.br**: **45M issued by February 2026**, **64M by September 2026**, target
  **~130M by end-2026** (three conflicting figures — §31.13). gov.br accounts
  are **bronze / silver / gold**; reading the CIN QR in the gov.br app followed
  by facial recognition is one route to **gold**. 🔴 **No Bacen circular found
  making CIN or gov.br an account-opening standard.** **Febraban is reported in
  *talks*** with the digital government secretariat on a cooperation agreement
  under which banks would check customer data against the CIN database at
  onboarding. **Private-company access to gov.br login was unconfirmed as of
  October 2026.**
- **Peru** — **RENIEC** signed an MoU with IIIT-Bangalore in February 2024 and
  piloted **MOSIP eSignet + Inji** integrated with the existing national ID;
  a 2026 source reports Peru now **issues the DNI as a verifiable credential**
  in a wallet called **Peru Pass**. ⚠️ **Sources do not reconcile "pilot,
  500–1,000 registrations" with "issuing"; both are printed.**
- **Mexico** — CURP biométrica / RENAPO integration and CNBV *Circular Única de
  Bancos* KYC procedures with INE-padrón validation are reported **only by
  identity vendors**; no primary text was read. **Fintech AI adoption rose from
  60% (2025) to 77% (2026)** — the fastest in the region; Colombia 66%.
- **Regional** — an **IDB** report (February 2026) describes a shift toward
  **federated models** with identity brokers over certificates, biometrics or
  digital banking. **Six of MOSIP's country MoUs are in Latin America.**

**Opportunity, placed.**

1. 🥇 **Be ready for the Febraban agreement before it lands.** The one thing
   known about Brazil's direction is that the integration contemplated is
   **banks checking customer data against the CIN database at onboarding**. The
   pre-work is a **data-matching and discrepancy-handling design** — what
   happens when the CIN record and the bank record disagree — which is needed
   whatever form the agreement takes, and is **not** blocked on it.
2. **Peru is the fleet's reference MOSIP-in-LATAM engagement.** A national ID
   already issued as a verifiable credential means the **relying-party side is
   buildable today** on `mosip/inji-wallet` (**MIT**) and eSignet (MPL-2.0).
   This is the only place in the region where a wallet-acceptance path can be
   tested end-to-end — **which EMEA, with the mandate, cannot do.**
3. **Sell the gov.br assurance-level ladder as a risk control.** Bronze / silver
   / gold is a ready-made, government-defined assurance tier that maps onto
   risk-based CDD. The artefact is a **tier-to-product matrix**: which products
   open at which gov.br level.
4. **The identity-fraud pitch, because the duty pitch is unavailable.** Regional
   sources converge on **continuous verification** — identity plus behaviour
   plus context — and on there being **no regional KYC standard**, with each
   institution verifying differently. That absence is the opportunity: a
   reference onboarding architecture is a differentiator here, not a commodity.

🔴 **What NOT to sell here:** a compliance-deadline programme. **There is no
instrument on this plane in LATAM** — not a weak one, none found. Quoting the
EUDI dates to a Brazilian or Mexican bank prices a duty that does not apply to
them. And **do not present the 130M CIN figure as current**: it is a target, and
the two measured figures are 45M and 64M.

#### The delegated layer — Global / cross-region (pass 32, 2026-12-11)

**The cross-region statement of this plane:** wherever an obligation's content is
delegated one level down, **the open layer stops at the first level**. Measured,
not inferred (`T240`): the only open point-in-time corpus of EU law holds **167
acts, zero delegated regulations and zero implementing regulations**, and misses
both the act that created eIDAS2 and the act that moved the AI Act's deadline.

**Where the opportunity is, globally:**

1. **The delegation map (Pattern 133)** is a deliverable in every jurisdiction
   with a two-level instrument, and nothing produces it. Its honest output
   includes a list of texts it could not read.
2. **The amendment watcher (Pattern 136)** has **no competitor in open source in
   five consecutive industries**: `regulatory technical standards tracking` = **1
   repo**, `delegated act tracking` = **4**, `statute amendment tracking` = **0**
   (`legal`), controls at 0. **The duty to notice that your obligation's text
   changed is the fleet's longest-standing unfilled gap.**
3. **The register of information (Pattern 134)** is the one place the open tier
   exists at all — **two MIT repos, both 0★, both under six weeks old.** Sponsor,
   do not fork.

**Cross-region adoption baseline** (CCAF 2026, restated with this pass's reading):
**81%** adopting at some level, **40%** at advanced stages vs **20%** of
regulators; fintechs over incumbents **47%–30%**; **55%** of industry (and
**63%** of regulators) cannot measure AI value; **73%** name data privacy the top
risk; advanced economies **~7×** more likely to reach "transforming" than EMDEs.

**Governance and evidence layer worth naming, verified this pass:**

| Repo | Licence | Stars | Note |
| --- | --- | ---: | --- |
| [`finos/morphir`](https://github.com/finos/morphir) | Apache-2.0 | 221 | Business logic as data — the natural home for rules derived from an RTS |
| [`Sushegaad/Claude-Skills-Governance-Risk-and-Compliance`](https://github.com/Sushegaad/Claude-Skills-Governance-Risk-and-Compliance) | MIT | 1,159 | GRC as skill files for LLM agents |
| [`finos/common-domain-model`](https://github.com/finos/common-domain-model) | **NOASSERTION** | 306 | 16,142 B non-standard `LICENSE.md`; read it first |
| [`intuitem/ciso-assistant-community`](https://github.com/intuitem/ciso-assistant-community) | **AGPL-3.0 + proprietary** | 4,753 | ❌ The most discoverable DORA tool is the one a permissive policy forbids (`T244`) |

🔴 **The method finding that generalises beyond this industry (`T246`): an
environment's host allow-list is a value with an expiry date.**
`federalregister.gov`, recorded as permitted by this KB's `T214`, now returns
**403**; EUR-Lex, EBA, ESMA and `ec.europa.eu` are blocked in **both** `curl` and
`WebFetch`. **Re-measure the hosts before planning a pass around them.**
Conversely `raw.githubusercontent.com` (200) and `apache.org` (200) are open, and
the first is what made this pass's primary-text work possible (`T250`).


#### The reserve-and-redemption duty — Global / cross-region (pass 33, 2026-12-12)

**🥇🥇🥇 The cross-region law of this plane: one duty, two layers, 340x the
attention, the same licence.** Measured over the 60-repo census (`33.2` /
`T252`):

| | Attestation layer (private auditor oracle) | Proof-of-reserves layer (public cryptographic oracle) |
| --- | ---: | ---: |
| repos | 8 | 18 |
| **star mass** | **5** | **1,701** |
| median stars | 0.0 | 29.5 |
| byte-verified permissive | **50%** | **56%** |

⇒ 📌 **A publishable oracle does not decide whether code is permissively
licensed. It decides whether code is ADOPTED.** The layer that carries the
regulated duty is **MIT and ignored**; the layer that carries a cryptographic
party trick has two and a half orders of magnitude more attention. **This
restates this KB's Trend 30 and should propagate to every industry in the
fleet.**

**Why a single product cannot serve two regions.** The duty's **FORM** differs,
not just its deadline:

| Region | What the duty IS | What you can therefore build |
| --- | --- | --- |
| **North America** | a **number** (2 business days) + reserves matching at all times, with evidence in a **structured SEC filing** | a reserve-evidence **pipeline** |
| **EMEA** | a **standard** ("at any moment"), split by a post-issuance systemic designation (24h vs next BD) | a **dual-SLA redemption engine** |
| **APAC** | a **standard** ("as soon as practicable") + an **independent attestation** duty with two live licensees | an **attestation wrapper** over an existing prover |
| **LATAM** | **no issuer duty at all** — an **FX perimeter** and a counterparty-identification duty | an **FX classification and reporting** layer |

🔴 **Four regions, four different deliverables, from one regulatory concept.
This is the clearest instance this KB has measured of why a "global stablecoin
compliance product" is not a product.**

**Market structure (secondary, `3033-G9`).** Total stablecoin supply
~**$310-316bn**, with **Tether ~59%** and **Circle ~24%** — **~83% in two
issuers**. Forecasts diverge widely (Mordor ~$0.33tn in 2026 to ~$1.16tn by
2031; Citi base case ~$1.9tn by 2030) and should not be quoted as a single
number. 🥇 **The volume story is not stablecoins:** tokenised **bank deposits**
are reported at ~**$4tn transferred annually** against ~**$400bn** of stablecoin
payments in 2025 (McKinsey via secondary) — **a 10x gap in the opposite
direction from the attention.**

**The agentic layer, and what it means for this plane.** Agent payment
standards now in the field: **MCP** (Anthropic), **ACP** (OpenAI/Stripe), **UCP**
and **AP2** (Google). Circle reports a Strategic Treasurer finding that **22%**
of companies use agentic AI in some form, with payment-initiating activity a
small fraction of that. 🔴 **No open-source agentic treasury or reserve-monitoring
project was located** despite a targeted search — vendor marketing only. ⇒
**The agent-shaped half of this duty (continuous reserve monitoring against a
published rule) has no open supply, in any region.**

**Industry baseline (CCAF, 2026-04-28, 628 institutions across 151
jurisdictions — the most rigorous source this pass touched).** **81%** of
financial-services firms are adopting AI at some level, **40%** reporting
advanced adoption; **four of the top five use cases are back-office**; **55%**
find the value of AI deployment hard to measure; top risks are **data privacy
(73%)** and model hallucination. **Fintechs lead incumbents on agentic AI, 57%
vs 45%**, and **the industry is ahead of its regulators** — which on this plane
is measurable rather than rhetorical: see `33.3`, where six of eight
jurisdictions have not put a number on the duty.

**The one operational cross-border instrument.** The **EBA-NYDFS MoU (June
2026)** on supervisory cooperation over significant stablecoin issuers, under
MiCA Art. 117. **It is the only NA/EMEA bridge on this plane**, and it pairs with
USDC being simultaneously the first significant EMT in the EU and a
US-regulated issuer's product.

**Opportunity, placed.** Sell the **jurisdiction-shaped reserve-evidence
layer**, not a compliance suite: one ingestion per region (N-MFP in the US, a
PDF attestation in HK, an FX report in Brazil, a dual-SLA proof in the UK)
behind one reconciliation core that refuses to compare mismatched scopes. 📌
**The reconciliation core is the reusable asset and the only part a client
cannot buy — `ReserveLedger` shows the shape in MIT and leaves four named
subsystems unimplemented.**
#### The scored person's three duties — Global / cross-region (pass 34, 2026-12-12)

🥇🥇🥇 **The law this pass replaces a published fleet law with:**

> **A duty discharged by producing an ARTEFACT — a file, a report, an export —
> accumulates permissive open-source code. A duty discharged by reaching a
> DEFENSIBLE DECISION does not.**

It explains **4 of 4** cases where `legal` `3038-R1`'s "recipient" law explains
3 of 4, and the two decisive cases sit in the **same regulation** (`34.1`).
**Commercial consequence: when a client's duty requires judgment, the
deliverable is an organisation — policy, reviewers, logs — and open source
supplies only the skeleton. When it requires an artefact, buy the artefact.**

🔴 **The licence stratification, which decides what Globant may actually ship.
Three layers, three regimes, and they are easy to confuse:**

| Layer | Head repo | Licence (measured) | Vendorable? |
| --- | --- | --- | --- |
| Generic privacy / portability | `dtinit/data-transfer-project` (3,624★), `ethyca/fides` (484★) | **Apache-2.0** | ✅ yes |
| Finance-specific open banking | `OpenBankProject/OBP-API` (1,744★), `adorsys/open-banking-gateway` (343★) | 🔴 **AGPL-3.0** | ❌ **not without network-copyleft** |
| The modelling technique layer | `rogelioamancisidor/reject_inference` (9★) | **GPL-3.0** | ❌ |
| The judgment duty itself | three solo repos, 2★ total | **MIT** | ✅ but there is nothing there |

📌 **The permissive tier is cross-industry and the finance-specific tier is
copyleft.** A studio that reads "1,772 open-banking repositories" as available
supply will reach for AGPL code; a studio that reads "8 permissive portability
repos" as financial tooling will ship a justice-ministry SAR service to a bank.

**What the industry says about its own open-source position**, FINOS / LF
Research, sixth annual edition published ~2026-12-08, **215 qualified
responses** (June–August 2026), secondary because `finos.org` is unreachable
here (`3034-G1`): **88 %** value open source; financial-services **GitHub
commits up 63 %** year on year; firms encouraging contribution **tripled since
2024**; **industry standards** deliver the most collaborative value (**47 %**);
**AI** is rated the most valuable technology for the industry's future; and
🥇 **35 % spend more than half their engineering capacity maintaining or patching
open-source dependencies.**

##### Opportunity — Global / cross-region

🥇 **The 35 % figure is the most directly sellable number in this KB this month,
and it is not an AI engagement.** A third of financial firms report spending the
majority of engineering capacity on dependency maintenance. **That is a managed
open-source-maintenance offer** — upgrade pipelines, licence provenance, patch
triage — and this pass supplies the evidence base for the licence half of it:
`34.5` (metadata cannot tell an implementation from a template), `34.6`
(GPL-3.0 misclassified as AGPL by the obvious test), `34.7` (a 165-byte licence
that is a hyperlink), `34.10` (the census ranks a four-year-dead repo first).
**Four distinct ways an automated dependency inventory is wrong, each measured
on one plane in one hour.** See `Pattern 150`.

#### 2026-12-15 (pass 36) — the reading duty, cross-region

**The commercial finding of this pass is a licence boundary, not a repo
(`36.4`).** On the sanctions plane the software is MIT/Apache and **the data is
sold**: OpenSanctions publishes `opensanctions`, `yente`, `nomenklatura` and
`followthemoney` under **MIT** while its **dataset is free for non-commercial
use and requires a paid licence for business use**. `moov-io/watchman`
(Apache-2.0) ships **no dataset at all** — it fetches the primary lists itself.

⇒ **Six passes of this KB's "prefer MIT / Apache 2.0 / BSD" heuristic cannot see
this.** A row reading *"MIT, 903 ★, pushed today"* is accurate and still cannot
be deployed for a bank without a commercial data subscription.
📌 **Every screening-vertical assessment from this pass forward carries a DATA
LICENCE column beside the software licence.** This is the first plane in
`financial` where the two differ, and it is the plane a bank actually buys.

**Where the value sits.** Every regulator publishes its list free. What is sold
is the **consolidated, entity-resolved** view. The entity-resolution layer —
`nomenklatura`, **MIT, 278 ★** — is fully open. ⇒ **The hard part is licensed as
a product and free as code; running it yourself over primary lists is the whole
of Pattern 149, and it is legal, unlicensed and approximately what this plane
consists of.**

**Standing instrument state, carried forward.**
**WORKS:** `gh api -X GET search/repositories` (including `repo:owner/name`,
`in:name`, and queries in Japanese, Chinese, Korean and Devanagari) ·
`git ls-remote --exit-code` · `raw.githubusercontent.com` · `WebSearch`.
🔴 **PROHIBITED: `curl -sI` as an existence gate** — 4/4 including two invented
handles, third consecutive pass (`36.1`).
🔴 **DENIED: `gh api repos/{owner}/{name}`** — all metadata via the
`search/repositories` detour.
🔴 **BLOCKED BY NETWORK POLICY: `eur-lex`** — 25th consecutive pass of this
fleet with no primary normative host, which is why every regulatory date in this
pass is secondary and two of them conflict (`36.11`).


#### Pass 37 (2026-12-15) — the qualification question that replaces four passes of hypotheses

**The cross-region result of this pass is a screening question, and it is
cheap.** `37.2` measured, inside one regulatory family and one hour, a
**46.8 : 1** gap (**328 : 1** under the strict frontier; **mass floor: the thin
side's head is 18 ★ broad / 2 ★ strict**) between a **FORMAT** obligation
(ISO 20022, **983 ★**) and a **FILING** obligation (EMIR/MiFIR/SFTR, **21 ★**).

Four passes of this fleet have now proposed and discarded explanations — duty
vs desire (refuted, p36), reads vs writes (refuted here, `37.3`: writes lead
**448 : 355** *inside* the ISO 20022 interface, and the plane's largest repo is
a message **generator**), third-party activist desire (survives only by dropping
"activist"). What is left is **interoperation pressure**:

> **How many independent parties must agree on the same bytes?**

**Many parties ⇒ substrate exists ⇒ quote an ASSEMBLY. Two parties ⇒ nothing
exists ⇒ quote a BUILD.** It retro-explains all five fleet measurements —
Apple revoke, WIPO deposit and MiFIR RTS 22 are closed two-party channels;
Apple login, EPO OPS, sanctions lists and ISO 20022 are many-party interfaces.
🔴 **Fitted after the fact to five points and recorded as such. It is NOT
scored as a win, and pass 38's job is to try to kill it, not to confirm it.**

**Region-by-region, the same question answers the commercial one:**

| Region | Position on this plane | What to sell |
|---|---|---|
| **North America** | Head of format **and** rails (394 ★ + 90 ★), two MIT-0 hyperscaler reference builds; supervision is **examiner questions with no rule** | The **kill-switch, audit trail and override path** — architecture, because no certification exists to buy |
| **EMEA** | Owns the rulebook, holds **21 ★** of substrate; FINOS is the only organised asset and its **model is NOASSERTION, its toolchain Apache-2.0** | **Pattern 152 as a BUILD**, with the measured absence as the proposal's strongest line |
| **APAC** | The only region with substrate **outside the Latin alphabet** (`全銀` ⇒ `Kyash/zengin-go`, MIT) and the only **in-force sector instrument** (MAS, 2026-10-07) | A **governance pack written against MAS**, then re-used as evidence in NA and EMEA |
| **LATAM** | **Rail tooling yes** (MIT `PIX-BACEN-SDK-dotnet`), **on-plane reference data zero** | **Rail extension**, honestly scoped — not standards implementation |
| **Global** | 10.9 % of the plane's permissive stars are in **repos dead ≥ 2 years** | Verify `pushed_at` before every row reaches a slide |


#### Pass 38 — the `auth.*` / card-rail plane (2026-12-15)

**The cross-region finding is a negative one and it is the most portable result
this pass produced.** The hypothesis that the open tier tracks **the number of
independent parties that must agree on the same bytes** (H-C, carried into this
pass from pass 37) **is dead**: `auth.*` has the same many-party structure as
`pacs.*`, inside the same schema, from the same standards body, and has **0 ★
against 913 ★** (`38.1`). What survives is blunter — **the open tier tracks the
money.** Confirmed twice in one pass: a 1987 card format with no openness
mandate carries **2,766 ★** (`38.2`).

**The portable scoping question, cheap to ask in any industry:**
*how much money moves through these bytes?* — not *how many parties must agree
on them*. The parties question was wrong.

**The non-separability result, which no region escapes.** `auth.*` tooling
exists only inside payment libraries, so **the payment library's licence decides
the regulatory capability's licence** — Apache-2.0 via `prowide-iso20022`
(EMEA), MIT via the dormant `fgrid/iso20022`, or GPL-3.0 via the only
`auth.*`-aware tool there is. **Every region inherits this constraint from
EMEA**, because that is where the all-message library lives.

**Regulatory-maturity ordering, measured this pass and consistent across all
four regional blocks above:** **APAC (binding, agentic AI explicitly in scope) >
EMEA (horizontal, dated, phased to Dec 2027) > NA (guidance, with generative and
agentic AI carved OUT of scope) > LATAM (no finance-specific AI statute in
either major market).** 📌 **The ordering is the inverse of open-substrate
mass**, which is the commercial opening: the regions that must comply have the
least to comply with.

#### Pass 40 (2026-12-15) — retail insurance claims

**The cross-region shape of this plane in one table.** Purpose-built on-plane
substrate = **973 ★ / 21 verified repos**, against this KB's payments baseline
of **913 ★ / 21 repos** (pass 38) ⇒ **106.6 %**.

| Region | On-plane assets | Best asset | What the region owns |
|---|---|---|---|
| **APAC** | 285 + 13 + 26 + 5 | `agentic-claims-adjudication-aws` (285 ★, MIT) | **The code and the operational benchmark** (Singapore 98 % auto-assessed) |
| **EMEA** | 94 + 214 (rules engine) | `aposin/openinsuranceplatform` (94 ★, Apache-2.0, **dead 2019**) | **The platform layer and the only quantified supervisor survey** (EIOPA, 347 insurers, 65 %) |
| **North America** | 64 + 6 + the Allstate corpus | `aws-samples/serverless-eda…` (64 ★, MIT-0) | **The regulation and the only open interchange standard** (openIDL, 6 ★) |
| **LATAM** | **3 ★ / 2 repos** | `i4pro-ariasilva/radar_sinistro` (1 ★, MIT) | **Nothing on-plane — measured with a green positive control** |

🥇 **The ordering inverts between code and obligation, as it did for payments.**
**APAC writes the code and has no unified rule; NA has the densest rule and 70 ★
of code; LATAM has neither code nor rule but the clearest revenue argument.**
📌 **For a global carrier programme this means the reference implementation and
the compliance artefact must be sourced from DIFFERENT regions — the APAC stack
does not carry NA's evidence requirements, and NA's reference architecture does
not carry EMEA's explainability obligation.**

🔴 **The plane-wide caution that governs every number above.** **43.2 % of the
973 ★ is ML notebooks, portfolio projects and awesome-lists**, and the
**maintained, deployable, permissively licensed platform tier is 19 ★**
(`LatticePolicy` 13 + openIDL 6). **Under that reading the plane is 2.1 % of the
payments baseline instead of 106.6 %.** Both numbers are published; **the
definition, not the arithmetic, decides which is true** — second consecutive
pass in which that is the finding.

🔴 **Evidence monoculture, reproducing from `legal`.** Of the four regions, the
quantitative claims figures come from **KPMG (APAC, 98 %)**, **McKinsey (LATAM,
40 % renewal uplift)**, **Celent (LATAM, 38 % spend)** and **EIOPA (EMEA, 65 %)**.
**Only the EMEA figure comes from a supervisor and states its own sample frame
(347 insurers, 25 countries).** 📌 **Three of four regions are priced on
consultancy figures with no published frame. That is not a reason to discard
them; it is a reason to say so in the proposal.**

#### Pass 41 (2026-12-18) — mortgage: the cross-region law, and the plane where the duty and the code live in different hemispheres

**The cross-region finding: on this plane the OBLIGATION and the OPEN CODE are
maximally separated.** EMEA carries the strictest statutory duty (EU AI Act
Annex III creditworthiness = high-risk) and contributes **no placeable open
substrate**; North America carries a *weakening* statutory duty, a *strengthening*
**contractual** duty, and **essentially 100 % of the maintained open substrate**;
APAC regulates AI generally but **not mortgages**; LATAM has the strongest
adoption pull and **no rule and no code at all**.

| Region | Binding instrument on mortgage AI | Maintained permissive on-plane substrate |
|---|---|---|
| **North America** | 🥇 **GSE purchase contracts** (Freddie Selling Guide, Fannie LL-2026-04) + ECOA/Reg B adverse-action reasons; federal disparate-impact provisions **removed** | **199 ★ / 5 repos — effectively all of it** |
| **EMEA** | EU AI Act Annex III (**timing disputed**: 2026-08-02 vs 2027-12-02 Omnibus); EBA "complementary"; FCA no AI-specific rules | **0 placeable** |
| **APAC** | General AI risk management (MAS 2026-10-07, APRA, Japan AI Basic Plan) + data localisation. **No mortgage-specific rule** | ~15 ★, one dead bank API |
| **LATAM** | 🔴 **None found** | **0** |

📌 **The clause this plane adds to the fleet's law of open supply: open substrate
follows the party that must OPERATE a filing, not the party that must OBEY a
rule.** The CFPB publishes `hmda-platform` because statute obliges **the agency**
to collect HMDA data — the regulator is an operator, and its duty produced
public-domain code. The EU obliges **lenders** to govern models and produced
**no** code, because a governance duty discharges in documents, not in a running
system. 🥇 **Prior passes found that supply follows the file more than one party
must read (pass 6) and the spec readable without paying to join (pass 7); this
pass adds: supply follows the REGULATOR WHO RUNS A SYSTEM.** ⇒ **Prospecting
heuristic: look for duties where a public body operates the intake, because that
is where permissive code appears.**

🔴 **Measurement honesty on the regional split:** `gh api users/{login}` is
**denied in this session**, so no repository was placed by owner geography.
Placement rests on **documented affiliation inside the repository or its org
description** (CFPB → US federal agency; CCAO → Cook County; ASF → foundation;
Woori → Korean bank). **Where no such evidence existed, no region was asserted.**


#### Pass 43 (2026-12-19) — missed deadlines: the cross-region law is that the open tier measures REUSABILITY, and a rich tier can mean the regulator failed

**Plane: the late-filing penalty, the extension, the cure.** Sealed envelope
`90d67f64ac90`, 12,405 B, written before the first search. **42 on-plane
repositories, 249 ★.** Twelve repositories carry no region because they are
general-purpose calendar and day-count libraries addressing no particular
register — **56 ★ of genuinely jurisdiction-neutral substrate.**

**The four regions, one table:**

| Region | Repos | ★ | What the region actually holds |
|---|---|---|---|
| **LATAM** | 10 | **178** | The calendar commons. **Invisible in English.** |
| **Global** | 12 | 56 | Day-count conventions; no register attached |
| **EMEA** | 13 | 8 | **The only published enforcer machinery in the world** |
| **APAC** | 3 | 5 | A Hong Kong checklist and two 0 ★ Indian calculators |
| **North America** | 4 | 2 | Two 0 ★ repos that mine lateness as a trading signal |

🔴 **EMEA has the most repositories and the second-fewest stars. North America
has the deepest capital market and 2 ★.** Repo count and star mass rank the
regions almost inversely, which is why this pass sealed **both** instruments and
named the tie-break in advance.

#### Pass 47 (2026-12-24) — the world split two ways on one question, and the open tier answered only the producer's half

**The question every region answered this month: is standalone software a
product?**

| Region | Answer | Instrument | Burden reversal |
|---|---|---|---|
| **EMEA (EU)** | **YES** | PLD 2024/2853, from 9 Dec 2026 | **enumerated** (art. 10(2), 10(4)) |
| **EMEA (UK)** | not yet — under review | CPA 1987, Law Commission review | no |
| **North America** | **courts are saying yes**, no statute | `Garcia v. Character Technologies` (M.D. Fla. 2025) | no — but broad civil discovery |
| **APAC (China)** | **NO** — physical products only, **defect test adjusted instead** | product liability law | no |
| **APAC (Japan, Australia)** | **NO** — studied and declined | — | no |
| **LATAM (Brazil)** | **effectively yes since 1990** | Consumer Defence Code | **general** |
| **LATAM (Mexico)** | general civil law only | LFPC | no |

🥇 **Two independent legal routes to the same place, and one deliberate refusal.**
The EU moved the *product definition* and bolted on presumptions. China moved the
*defect test* and left the definition. Brazil needed neither, because a 1990
consumer statute already covered it. **Only the common-law jurisdictions (UK,
Australia, and the US by statute) have left standalone software outside strict
liability — and US courts are dismantling that from the bench.**

🥇🥇🥇 **The open tier answered exactly one half of this, and H-E predicted which.**
Sealed before searching: claimant-side tooling **< 150 ★**, producer-side
**≥ 3,000 ★**.

| Half | Who can call it | Measured |
|---|---|---|
| **Prove a product was defective** | only an injured party, via a court | **≈ 0 ★ of on-plane tooling**, on a denominator of 12 repos with licence bytes read |
| **Retain your own traceability** | **anyone, on their own artefact** | **67,110 ★** in the top 6 of `sbom` alone |

⇒ **A gap of more than four orders of magnitude, across one legal plane, measured
the same day by the same method.** The world has spent a decade building the
producer's evidence pipeline for *supply-chain security* and **nothing at all for
liability** — and the PLD now points the court's order straight at the pipeline
that already exists. **That mismatch is the single most sellable fact in this
file.**

**Cross-region opportunity.** One register, several regimes: an art. 9 order in
the EU, civil discovery in the US, a modified defect test in China, and a standing
general reversal in Brazil. **A bank operating in three of these needs one
evidence model with four overlays** — which is Pattern 175, and it does not exist
in open source in any region.

#### Pass 48 (2026-12-24) — one duty, four clocks, and the only mechanism that enforces any of them has no open implementation

### 🥇🥇🥇 The law of this plane, in one sentence

**A retention duty is set by the law the institution was already under, not by
the AI law that creates it — so "AI compliance" is never the governing
obligation for a regulated financial client, and in EMEA it is off by a factor
of ten.**

### The four clocks, placed

| Region | Instrument | Period | Conditioned? | Object |
|---|---|---|---|---|
| **EMEA** | AI Act art. 19(1) default | **≥ 6 months** | 🔴 yes — *"under their control"* | logs |
| **EMEA** | art. 19(2) / 26(6) ¶2 carve-out → MiFID II | **5 yr → 7 yr on request, capped at 7** | yes | **documentation** |
| **North America** | none AI-specific; securities record-keeping instead | ⚠️ **not verified — do not quote** | n/a | records |
| **APAC** | governance & testing duties, **no retention clock located** | **none found** | n/a | behaviour |
| **LATAM** | Brazil PL 2338 (substitutive, 16-12-2026) | 🔴 **none — remitted to regulation** | **no — unconditional** | records |

🔑 **The regions do not merely differ in length; they differ in what they are
counting.** EMEA counts *documentation*, APAC counts *tests*, LATAM counts
*records with no number*, North America counts nothing AI-specific. **A single
global retention programme cannot be built from these, and a client that asks
for one should be told why.**

### 🥇🥇 The convergence: every region's duty rests on a mechanism with no open tier

The one technical control that prevents a retention duty from being quietly
defeated — **immutable, time-locked storage** — has essentially no reusable
open implementation, measured twice from two directions:

- `legal` p50 (`50-L4`): `s3 object lock compliance mode` → **3 repos**, 0–1 ★,
  🔴 **none licensed**.
- This pass: `worm storage compliance` → **6 repos**, head **1 ★**; and the sole
  retention-mapping tool on earth, **`aryanpatel142006/shredsafe`**, is built on
  **S3 Object Lock** and has **no licence file at 22 spellings**.

⇒ **Two knowledge bases, two planes, one void.** Whatever the clock says, the
artefact that makes the clock enforceable is, everywhere, either proprietary
(AWS, Azure) or a single-author repository with no grant. 🔑 **This is the
single most reusable finding of the pass and it is region-independent.**

### The supply side, by instrument rather than by region

| Instrument type | Example | Open tier | Why |
|---|---|---|---|
| **A filing with a published machine taxonomy** | DORA Register of Information (xBRL-CSV, EBA taxonomy) | **410 repos** on `dora compliance` | anyone can read the taxonomy and build against it **without authorisation** |
| **An internal-governance duty** | CRD, MiFID record-keeping, MAS governance | **0** on `mifid record keeping` | nothing to call; the obligation is discharged inside a supervised relationship |

⇒ **H-E takes an eighth plane.** The open tier tracks **permissionless
callability**, not reusability: retention is the most *reusable* requirement in
computing (507 repos on `retention schedule`) and the regulated version of it has
**zero**. 🔵 **`3043-R1` (the tier measures reusability) is refuted a fourth
consecutive time** — it predicted the volume correctly and the subject wrongly,
and on this plane the subject is the whole question.

### Opportunities, placed

- **EMEA** — build the retention-schedule mapper that does not exist: AI Act
  art. 19/26 duty → institution type → governing financial instrument → period →
  immutable store. **The clock is known and the tooling is absent.** Highest
  value, clearest requirement.
- **North America** — the deliverable is **the clock itself**: derive the period
  from securities/banking record-keeping, because the April 2026 model-risk
  guidance **excludes agentic AI** and no regulator will supply one. Track
  **FINOS** (Citi, Morgan Stanley, BofA) as the de-facto control set.
- **APAC** — sell **testing evidence**, not retention: MAS red teaming (from
  1 July 2026), HK and Taiwan agentic-AI governance. A registration mandate
  (Philippines, still a bill) is the one thing that would create a retained
  artefact.
- **LATAM** — build the schedule **parametrically**, because Brazil's duty is
  unconditional with no period and the number can arrive by regulation. Mexico's
  77 % adoption and the PIX rail make payments the entry point.
- **Global** — the **immutable-store layer** itself. Two KBs have now measured
  that it has no open implementation in any region.

### What this pass did NOT measure, declared so nobody re-derives it

- **No primary legal text was read.** Every non-GitHub host was blocked
  (`ENOTFOUND`): the AI Act mirror, `lexparency`, **the Commission's own
  `ai-act-service-desk.ec.europa.eu`**, and `legislation.gov.uk`. All article
  numbers, periods and dates in this pass are **secondary-grade**, from
  search-result quotation. eur-lex: **39th consecutive pass**.
- **North America's retention periods in years** — not verified. Flagged in the
  NA section too. **Do not quote them from this KB.**
- **Korea's January 2026 statute** — not read; no finding on whether it contains
  a financial carve-out.
- **No regional repository census.** All censuses here are global; no claim is
  made about any region's open tier in either direction.
- **Nothing was deployed.** `G66-7`, **32nd consecutive pass**: everything is
  catalogued by bytes and metadata, nothing stood up against a real system.


### The cross-region law, and it REFUTES the law this KB inherited one pass ago

`legal` sealed `3043-R2`: *"what creates a rich open tier is whether the obligant
publishes a consultable SERVICE or only a TEXT."* This plane contains the
controlled pair that kills it — same kind of duty, same kind of money
consequence, **one variable changed**:

- **Companies House publishes its entire running penalty, appeals and extensions
  service** — the strongest possible form of "service" — as **11 MIT
  repositories. Tier: 7 ★, zero third-party clients.**
- **ANBIMA publishes an HTML page of bank holidays**, no API — a pure "text".
  **Tier: 188 ★ across 14 repositories, nine of them the same scraper.**

> **`3043-R1` — THE OPEN TIER MEASURES REUSABILITY, NOT OPENNESS.** Code whose
> audience is **many duty-bearers asking the same question** accumulates stars.
> Code whose **only possible user is the enforcer itself** cannot, however
> permissively published, because its audience is one.
>
> **`3043-R2'` — A TEXT DOES NOT PRODUCE A POOR TIER; IT PRODUCES A REDUNDANT
> ONE.** A service suppresses the reimplementation tier entirely.
>
> ⇒ **A rich open tier can be evidence the obligant FAILED to publish a service,
> and a poor one evidence that it succeeded.**

**And it resolves `legal`'s open question without a new category.** `legal` asked
whether the ABSORBER — the insurer or surety who takes the consequence — would
need a third branch of the rule. **It does not.** Measured: `surety bond` returns
62 results whose head is a 1 ★ smart contract from 2018, and
`fidelity bond insurance open source` returns **`total_count: 0`**. **Zero open
artefacts price or place the financial consequence of a missed regulatory
deadline.** `3043-R1` explains it in one line: the absorber's schema is written
by the party that **sells** it, so its audience is one. 📌 **This closes
`enterprise`'s `2059-G8`, open for five passes, with a number.**

### The role ratio, which is the law in its measurable form

| Role | Repos | ★ |
|---|---|---|
| CONSUMER | 23 | **235** |
| DUTY-BEARER | 9 | 7 |
| ENFORCER | 10 | 7 |
| ADVERTISER | 0 | 0 |
| ABSORBER | **0** | **0** |

**242 ★ to 7 ★ against the enforcer — on a plane the enforcer published in
full.** The APAC row sharpens it to a single register: **Korea's DART readers
hold 1,096 ★ (`OpenDartReader` 483, `dart-fss` 380, `dartlab` 233) and
`DART 공시 기한` returns `total_count: 0`.** Same register, same filers, same
language. **What was filed is a question many ask about many; my own penalty is
a question one filer asks about itself.**

### What a studio should do with this, across regions

1. **Stop ranking planes by substrate mass.** Ask whether a rich tier is an
   ecosystem or a duplication count. Nine scrapers is nine teams paying for one
   missing endpoint.
2. **Run every census in the language of the market.** This pass's English
   queries would have reported the plane's 96 ★ leader as absent. **Three
   independent reproductions now** (this pass, pass 42, `legal` pass 43).
3. **Take the Companies House obligation lifecycle as a specification**, not a
   dependency, outside the UK: notice → payment → appeal → extension, designed
   and operated by the body that enforces it, MIT, and otherwise unavailable.
4. **Build class D on class A.** The calendar is solved and commoditised; the
   tracker that knows the calendar *and* the penalty schedule *and* the
   extension instrument does not exist. `danfry1/bizdate` (MIT, 2026-12-14, 1 ★)
   is the only artefact in the world spanning the calendar and the arithmetic.
5. **Verify the licence with `ls-tree` and the cut, never the SPDX field.** On
   this plane the API was wrong in both directions: it reported `NOASSERTION`
   for two MIT files and `MIT` for a file whose warranty disclaimer is truncated.

### Immeasurability, declared and separated

`sec.gov`, `gov.uk`, `eur-lex.europa.eu`, `gov.br/cvm`, `dart.fss.or.kr` and
`anbima.com.br`: **6 of 6 `connect_rejected, HTTP 403` — a permitted host
REFUSING — and 0 `ENOTFOUND`.** The two failure modes are counted separately and
never pooled. **26th consecutive pass with no primary normative host**, so every
legal date and figure in the regional sections above is **"as reported"** from
secondary sources. `gh api repos/{owner}/{repo}` **denied 2 of 2, 26th
consecutive pass** — and recorded more precisely than before: the message is
*"GitHub access to this repository is not enabled for this session"*, a
**per-repository scope check that names `add_repo` as the remedy**. It is not,
and has never been, a rate limit.


#### Pass 44 (2026-12-23) — the write path: the cross-region law is that COMPULSION does not create an open tier, and the hypothesis this KB retired as settled beats the one that replaced it

> Plane: **payment initiation**. Sealed envelope `bbaf5ac80a54`, 14,541 B,
> `2026-12-23T01:38:08Z`, `cmp`-verified byte-identical at close.

### 🥇🥇🥇 The law, stated as a single sentence

**Compulsion by law does not create an open tier. Callability without
authorisation does.**

The sealed envelope attacked `3043-R1` — *the open tier measures REUSABILITY,
not openness* — **in its strong form**, and published the prediction that rule
makes: the regulated write path is a mandatory, consultable, write-capable
service that **every** bank in a market is compelled to expose, with an identical
spec across all of them, asked about **many** accounts by **many** parties. By
`3043-R1` that is maximal reusability, so the tier should be the richest surface
in finance. **It is not.** Measured:

| Surface | Head artefact | ★ | Licence | Callable by |
|---|---|---|---|---|
| **Unregulated agentic rails** | `x402-foundation/x402` | **6,882** | **Apache-2.0** | **anyone with an HTTP client** |
| Regulated bank write path — *code* | `adorsys/xs2a` | 154 | 🔴 AGPL-3.0 | **a licensed PISP only** |
| Regulated bank write path — UK, live since 2026-06-02 | 4 repos | **0** | — | a licensed PISP only |

**`x402` alone outweighs the entire regulated write-path open tier**, whose
≈ 4,000 ★ is **75.7 % one unlicensed central-bank specification**.

⇒ **`3043-R1` IS REFUTED IN ITS STRONG FORM, AND ITS OWN ANCESTOR BEATS IT.**
**H-E — "the open tier tracks permissionless access" — had survived four planes
and been set aside as settled; the envelope explicitly declined to re-attack
it.** It predicts the measured split exactly. You cannot call a PISP endpoint at
all without an FCA or BaFin authorisation, which makes the regulated write path
**the least permissionless surface in finance**, while x402 is an HTTP header.
📌 **The correction to carry forward: `3043-R1` is not wrong, it is
INCOMPLETE — reusability is necessary and permissionless callability is the
gate. A shared question asked by many parties builds no tier if the asking
requires a licence.** `3043-R1` keeps the weak form; H-E is restored as the
binding constraint. **A retired hypothesis beating its replacement is a first
for this KB and the reason the envelope's refusal to re-attack it is recorded as
a defect below.**

### 🥇🥇🥇 The convergence: two regions, no shared instrument, one object — A DASHBOARD

| Region | Instrument | The object | Status |
|---|---|---|---|
| **EMEA** | **PSR** (adopted, Parliament 2nd reading reported **2026-12-15**) | PISPs access accounts **through a dashboard**, not bilateral ASPSP connections | **binds ~late 2028** |
| **APAC** | **NPCI scheme API** (reported, unlaunched) | A centralised API so **every** UPI app shows a user's **entire list of active e-mandates in one unified dashboard** | reported plan, **no date** |
| **LATAM** | Pix Automático | consent **capped by the payer at authorisation** (max amount + periodicity) — **no dashboard** | **live**, volumes published |
| **North America** | — | **no write-path mandate exists**; §1033 is a READ rule and is **enjoined** | — |

**Europe arrives at the consent dashboard by regulation and India by scheme
API. Neither copied the other; the UK and Brazil reach neither.** 📌 **This is
the single most reusable component on the plane**: one consent-dashboard
abstraction with a per-scheme adapter satisfies a future EU statutory
requirement and a live Indian scheme requirement, and there is **no open-source
implementation of it in either region.** Class D is **entirely Indian and
entirely failure-recovery**; class D for Europe is **empty**.

### The regional asymmetry of this plane, in one table

| Region | Write path mandated? | Live? | Open tier | Licence head | Class D |
|---|---|---|---|---|---|
| **North America** | 🔴 **no** (read-only rule, enjoined) | — | **~0 on-bank** | MIT-0 / Apache on **crypto rails only** | **0** |
| **EMEA** | ✅ yes (PSD2 now, PSR ~2028) | ✅ yes | 9 repos, **307 ★** | 🔴 **AGPL-3.0** (245 of 307 ★) | **0** |
| **UK** | ✅ yes (cVRP Wave 1) | ✅ **2026-06-02** | **4 repos, 0 ★** | — | **0** |
| **APAC** | ✅ scheme-level (UPI AutoPay) | ✅ yes, **~1.8 bn/mo** | **7 repos** | ⚠️ 2 MIT, 1 GPL, 2 **unlicensed** | **7 — all of them** |
| **LATAM** | ✅ yes (Pix / Open Finance) | ✅ yes | **deepest by count** | 🔴 **spec unlicensed (3,188 ★)** | 0 (Pix Automático has no open tier) |

🔴 **Read the first two data columns against the last three. The two regions that
regulate the write path most heavily — the EU and the UK — have the poorest open
tiers on it. The two where it is simply LIVE AND CALLABLE at scale — India and
Brazil — have the deepest.** ⇒ **The open tier tracks LIVENESS, not
legislation**, which is the time-dimension of the permissionless-access rule:
reusability requires that the thing be callable *today*.

### 🔴 The legal answer to agentic payments is a role nobody can search for

A **Clifford Chance** roundtable note (August 2026) argues agent-initiated
payments need **no new liability regime** — only *"application of existing
**PISP** rules to a new authorisation mechanism."* **This KB had written `PISP`
zero times in zero of eight files**, and `PISP in:name` returns **459**
repositories of which **0 of 8** heads is a payment-initiation service provider.
**The answer the lawyers give is a role that neither this knowledge base nor
GitHub's index can name.** Beside it, the settled allocation points the other
way: the **Visa Rules** of **18 April 2026** reportedly make a cardholder
answerable *"as if the Cardholder initiated the Transaction"* with **no
agent-specific dispute condition**; **Regulation E** does not reach an agent
exceeding its mandate; **no CFPB or FTC guidance exists**; **AP2 puts dispute
resolution out of scope** while giving signed proof of what was authorised;
**HM Treasury's 14 July 2026 plan** recommends a trust framework covering
agent-transaction liability. ⇒ **Signed intent is being standardised and loss
allocation is not**, and the one body of rules the lawyers point to is
unsearchable. **That gap is the engagement.**

### What this pass did NOT measure, declared so nobody re-derives it

- **No primary normative text was read. 5 of 5 hosts `connect_rejected, HTTP
  403`; 0 `ENOTFOUND`** — counted separately, never pooled, **27th consecutive
  pass**. The BCB's Pix Automático FAQ PDF **exists and was not read**.
- **Two date conflicts printed both ways and NOT reconciled**: the PSD3/PSR
  Council sequence (final compromise texts 2026-04-23 vs first-reading position
  2026-10-29) and Pix Automático's start (June 2025 vs 2026-03-05).
- **No repository placed by OWNER GEOGRAPHY** — `gh api users/{login}` denied.
  Regions are placed by **the scheme the artefact addresses** (`3042-G4`,
  carried forward unresolved, **fourth pass**).
- **UK VRP volume share (~16 % of open banking payments) and Wave 2 timing are
  single- or conflicting-sourced**; Wave 2 is reported as H2 2026 by one source
  and 2027 by another.
- **FINOS Common Controls reported, not read** (`3043-G1`, second pass).
- **Canada, Mexico, Japan, China and Singapore were searched on this plane and
  no class-B, C, D or E artefact was found addressed to their schemes.**
  Declared as gaps, not inferred as absences.

#### Pass 45 (2026-12-23) — revocation: four regions, one right, FOUR DIFFERENT ANCHORS — and the open tier is 3.9 % of the plane next door

🥇🥇🥇 **The cross-region law of this plane: every region grants a right to
revoke, and not one of them anchors it to the same event. The disagreement is not
about WHETHER, and not even about HOW FAST — it is about WHAT THE CLOCK IS
ATTACHED TO.**

| Region | Instrument | Revocation is anchored to… | The thing only this region writes |
|---|---|---|---|
| **EMEA** | PSD2 art. 64 (+ UK CEG) | **the payment's irrevocability** — a *payment-level* event | the **SCREEN** (UK CEG dashboards), and an EBA Q&A admitting **no cancellation mechanics exist** |
| **North America** | CFPB §1033 | **immediately, AND a one-year expiry** — a *time-level* event | the **TIMEOUT**: authority that dies with nobody acting |
| **LATAM** | Res. BCB 402 / 587, Pix Automático | **immediately, except schedules due the same day** — a *schedule-level* event | the **CARVE-OUT**: the published boundary where revocation does not reach |
| **APAC** | RBI AA Directions + DPDP Rules; AU CDR | **the consent artefact held by an intermediary** — an *artefact-level* event | the **CONTRADICTION**: two statutory consent intermediaries, unresolved precedence |

🔑 **Read as a single sentence: EMEA revokes a PAYMENT, North America revokes a
PERMISSION, LATAM revokes a SCHEDULE, and APAC revokes a RECORD HELD BY SOMEONE
ELSE.** A studio that builds "revocation" once and ports it has built four
different things badly. **This is the design consequence, and it is billable:
the anchor, not the latency, determines the data model.**

🥇🥇 **And it refines `legal` pass 47's headline rather than repeating it.**
`legal` found that comparing retention regimes by their *number* inverts once you
order by the *anchor*. Here there are no numbers to be fooled by — **every region
says "immediately"** — and the anchors still disagree completely. ⇒ **`45-R7`: the
anchor beats the number even when the numbers are IDENTICAL. "Immediately" is not
a specification; it is four specifications wearing one word.**

### The supply side, measured against the adjacent plane

| | Write path (pass 44) | **Revocation (this pass)** |
|---|---|---|
| Purpose-built repos | ≈ 40 | **≈ 30** |
| Total mass | ≈ 4,000 ★ | **≈ 157 ★** |
| Head repo | ≈ 3,000 ★ | **73 ★** (`upi-zero-link`) |
| Scheme-grade implementation | several | **one, at 1 ★** (`mojaloop/thirdparty-sdk`) |
| Regulator-specified artefact | consent dashboard (2 regions) | **same dashboard, still zero implementations** |

**3.9 %.** The duty to *start* a payment and the duty to *stop* one are the same
API in opposite directions, written by the same regulators in the same
instruments — and one has twenty-five times the code.

🔴 **Pass 44's trend 40 is RE-MEASURED AND STILL TRUE, which is itself the
finding:** two regulators independently converged on a consent dashboard and
**nobody has implemented one in the open.** A year of two regulators asking has
produced `consent dashboard` → 255 repos whose head is an **eMule fork** and a
**cookie banner**, and `consent management platform` → 299 repos that are **all
adtech**. ⇒ **The absence is stable, not a sampling artefact.**

### What this pass did NOT measure, declared so nobody re-derives it

- **No primary regulatory text was read.** 9th consecutive pass (`3035-G2`,
  structural). Every instrument above — §1033, PSD2 art. 64, EBA Q&A 2024_7017,
  the UK CEG, Res. BCB 402/587, the RBI AA Directions, the AU CDR — is a
  **search-engine extract or a secondary source** and is marked as such.
- **`finos.org` / `linuxfoundation.org` remain unreachable** (`ENOTFOUND` on a
  third channel this pass). `3034-G1` is **ENVIRONMENT, not research debt**.
- **MEA: nothing again** — no product and no regulatory layer located. *n*-th
  consecutive pass (`3033-G6`, `3034-G8`).
- **Canada: unmeasured on this plane** (`3034-G5`, *n*-th consecutive).
- **No third-party code executed** (`3034-G2`, ENVIRONMENT).

#### Pass 46 (2026-12-24) — delegation: four regions, four different instruments, one shared refusal to name who pays

**`46-P5` ✅ HIT: zero of four regions has an in-force, agent-specific
payment-liability statute, and three of four have no agent-specific instrument at
all.** What exists instead, by instrument type:

| Region | Instrument on this plane | Type | In force | Allocates loss? |
|---|---|---|---|---|
| **North America** | Wells Fargo Online Access Agreement **§15**; Visa rules | 🔴 **private contract** + scheme rule | **YES — 2026-11-24** | ✅ **Yes — onto the customer**, until notified revocation |
| **EMEA** | PSD3/PSR (not law); Payments Europe position; **Product Liability Directive** | statute pending + industry position | PLD implementation **due Dec 2026** | ❌ No payment-specific allocation |
| **APAC** | EPAA/HSBC working group; MAS guidelines (effect **2027**) | 🔵 **pre-normative working group** | ❌ Not yet | ❌ No — chartered to produce standards, not rules |
| **LATAM** | Pix regulation (Voto BCB 105/2026); ITP authorisation | operational rail | YES, but silent on agents | ❌ No |

🥇🥇🥇 **THE CROSS-REGION LAW OF THIS PASS: THE ONLY BINDING ALLOCATION IN THE
WORLD IS A CONTRACT OF ADHESION, AND IT RUNS THE OPPOSITE WAY FROM EVERY
REGULATORY INSTINCT.** Three regions are consulting, legislating or convening —
all of them oriented, where they say anything, toward **control** (EMEA) or
**institutional accountability** (the FTC chair's reported position that firms
remain accountable for AI-driven payments; Chopra's that liability belongs with
the institution or the developer). **Meanwhile the one rule actually in force
assigns the loss to the consumer by amended terms of service, and it took effect
on 24 November 2026.** ⇒ **Regulation is moving toward the institution; contract
has already moved to the customer; and the gap between them is where every
engagement on this plane lives.**

🔑 **The operative asymmetry for a studio: the obligation is DOCUMENTARY, not
computational.** Nobody needs a model that decides who pays. Every instrument
measured — Wells Fargo's notice requirement, Payments Europe's control test,
AP2's own `### Dispute` verification steps — needs **the same artefact: a
non-repudiable record of who authorised what, who held control, and when
authority ended.** That artefact is **`agent-transaction-audit-schema` (4 ★,
MIT)** and **AP2's mandate chain**, and it is the only part of this plane that is
both built and permissively licensed.

### 🥇🥇 AP2's own bytes: the evidence is MANDATORY and the consequence is OUT OF SCOPE

**`46-P8` ✅ HIT, in primary bytes** — `docs/ap2/specification.md`, **17,172 B**,
read from a blobless clone of `google-agentic-commerce/AP2` (`HEAD e1ea56db72a6`).
Pass 38 asserted from commentary that AP2 puts dispute resolution out of scope;
the specification says so itself, and more precisely:

> *"In the case of a dispute, the Checkout Mandate and Receipt, and Payment
> Mandate and Receipt can be brought together to provide a non-repudiable picture
> of the transaction. **Specific details of how this is used for dispute
> resolution, retention, and retrieval requirements are outside the scope of this
> specification.**"*

🔴 **And the word `liable` / `liability` / `liabilities` appears ZERO times in the
entire specification**, word-boundary counted — **while a `### Dispute` section
prescribes five verification steps with `MUST`.** ⇒ **AP2 makes verifying the
evidence mandatory and declines, in its own text, to say what the evidence proves
about who pays.** 🔑 **Sharper than pass 38 could state it: dispute resolution is
not wholesale out of scope — the VERIFICATION is in scope and normative; only the
CONSEQUENCE is excluded.**

🔴 **Worse, and new:** the spec states *"Roles MAY always delegate their
responsibilities to another party"* and repeats it for every role. **AP2 permits
unlimited delegation of responsibility and never names a party who bears loss.**
⇒ **The responsibility chain in the world's leading agent-payment standard is
infinitely delegable and terminally unassigned** — which is the payments analogue
of what `legal` pass 49 measured about the unnamed *operator*: **the subject who
must answer is the one thing the artefact does not name.**

### Adoption, measured by someone other than a vendor

- **Cambridge CCAF (April 2026, 628 institutions across 151 jurisdictions — the
  largest sample available):** agentic AI in **active adoption among 52 %** of
  respondents; **fintechs 57 % vs traditional institutions 45 %.**
- **Deloitte (March 2026):** only **21 %** report at least moderate agentic
  adoption, **71 %** plan deployment within two years, and 🔴 **fewer than a
  quarter (23 %) have a mature governance model for autonomous agents.**
- **Capgemini:** nearly **50 %** of banks and insurers are creating roles to
  supervise AI agents.
- ⚠️ **The 21 %–52 % spread is not a contradiction to resolve**: the samples and
  the definition of "agentic" differ. **Cite the sample with the figure, always.**

⇒ 🔑 **The governance figure is the sellable one: 71 % will deploy within two
years and 23 % can govern it. That is the gap, it is measured by a Big Four
sample rather than a vendor, and the instrument it needs is the same audit record
every region's rule is converging on.**

## Regional asymmetry — the summary

| Region | Binding AI-in-finance rules | Hard date to sell against | Posture |
|---|---|---|---|
| EMEA | Yes — EU AI Act Art.50 + DORA + CCD | **CCD in force 20 Nov 2026**; watermarking 2 Dec 2026; **Annex III deferred to 2 Dec 2027**; ECB AI action plans were due 31 Oct 2026 | Strictest, but the credit-scoring deadline moved — demand is now DORA- and CCD-driven. Adoption **86% UK / >85% euro area**, agents ~2% autonomous |
| APAC | Supervisory expectation — MAS Guidelines + SAFR (not a statute); Japan FSA technology-neutral; India RBI FREE-AI | Issued 7 Oct 2026, **implementation to 7 Oct 2027** | Most mature on *agentic* specifically. Japan sells evidence, not deadlines; India has an AI framework and no agent framework |
| North America — US | Voluntary federally; binding at state level | Colorado 30 Jun 2026 | Permissive, fragmented, examiner-driven; genAI and agentic **excluded** from model risk |
| North America — Canada | **Yes — OSFI Guideline E-23, all AI/ML models incl. vendor models** | **E-23 effective 1 May 2027**; agentic bulletin July 2026 | The strictest binding model-risk regime in the Americas. Build to E-23 and the US is covered |
| LATAM | Mostly no; Peru and Brazil Open Finance excepted; BCB signals no AI rules before end-2026 | Peru 22 Jan 2026 (in force) | Rails-led, not rules-led — and **already running agent-initiated payments** with per-payment human confirmation |

**No region returned nothing.** Every one of the four produced at least one
dated, binding or near-binding instrument — and after this pass, every one of
the four also has at least one **measured adoption or deployment number**, which
was not true yesterday.


#### Pass 39 (2026-12-15) — what this plane decided

**The hypothesis this KB has carried for six passes is dead, and its replacement
was born this pass and must be attacked next.**

- **H-D (the open tier tracks the money) is REFUTED.** Securities settlement
  carries more value than any other flow in finance — quadrillions annually —
  and its purpose-built open substrate is **51 ★ across 12 repos**, against the
  **913 ★** this KB measured on retail payment messages (`pacs`/`pain`/`camt`)
  by the same method in pass 38. **5.6 %.**
- **H-E (the open tier tracks permissionless access) survives its first test.**
  Anyone can write a payments app or a POS emulator; **nobody can touch a
  settlement message without being a CSD participant or its agent.** The
  substrate follows who is allowed in the door, not what rides on the wire.
- **The displacement is the confirming detail:** settlement's open substrate is
  not absent, it is **somewhere else** — **705 ★ on the tokenised-securities
  side**, which is permissionless by construction, against **51 ★** on the CSD
  side. **13.8×.**

🔴 **The number that could overturn this, published per standing rule 3:** the
verdict depends on a definition fixed before the data. Counting **coverage**
libraries that merely include `sese.*`/`semt.*` (`prowide-core` 296,
`prowide-iso20022` 239, `yudaprama/iso20022` 33) gives **619/913 = 67.8 %**, and
**H-D would survive instead.** The coverage libraries implement the entire
ISO 20022 and SWIFT MT catalogues, so their stars cannot be attributed to the
securities side — **but a reader who disagrees with that reasoning gets the
opposite answer, and is entitled to it.** **Mass floor: the whole CSD side is
51 ★ and its head is 27 ★.**

**Market structure, for the studio's positioning:**

- **GFMA:** tokenised **deposits** are the near-term preferred settlement
  instrument for institutional securities transactions — not stablecoins, not
  CBDC.
- **IOSCO FR/06/2026** and the ECB both expect the **account-based CSD model to
  persist**; tokenisation is additive.
- **There is no "Odoo of post-trade."** The industry's permissive base stops at
  message parsing (`prowide`, Apache-2.0). No workflow, no state machine, no
  fails management, no UI exists in public.
- **No permissive reference implementation of a regulated security token
  exists:** T-REX is GPL-3.0, CMTAT is MPL-2.0, and **58.3 %** of the 705 ★ on
  that side is copyleft.

📌 **The cheap commissioning question this plane yields, and it is sharper than
the money question it replaces: can an outsider run this code against the real
system without asking anyone's permission? If not, expect no open tier, however
much money is involved.**


#### Pass 42 (2026-12-19) — filing: the cross-region law is that a query interface, not a licence, decides whether a compulsory corpus becomes an ecosystem

**Plane: statutory structured filing.** Sealed envelope `7753aa4539a4`,
15,553 B, written `2026-12-19T02:37:23Z` before the first search.

**The one table a cross-region engagement should start from.** Seven registers,
one duty — publish structured company financial statements — differing mainly in
how the obligant republishes the corpus:

| Region | Register | Obligant's interface | Verified purpose-built tier |
|---|---|---|---|
| North America | **US SEC EDGAR** | free JSON APIs + bulk | **~4,300 ★** |
| APAC | **Korea OpenDART** | **keyed API, 83 endpoints** | **1,259 ★ / 8 repos** |
| EMEA | ESEF + UK Companies House | taxonomy + manual; UK public APIs; `filings.xbrl.org` | ~370 ★ |
| North America | **Canada SEDAR+** | portal | **39 ★ / 2 (6 ★ maintained)** |
| APAC | India MCA21 / NSE | portal, **no open API** | **5 ★ / 2** |
| LATAM | **Brazil CVM** | **bulk ZIP/CSV** | **3 ★ / 6** |
| LATAM | Mexico CNBV | portal + XLS | **0 ★ / 1** |
| APAC | China CSRC | — | **0** (searched in Chinese; control `披露` = 431) |

🥇 **Korea : Brazil = 420 : 1 on the same obligation.** Licence, language, market
size and regulatory stringency do not order this table. **The interface does.**
⇒ **Scoping rule, stated as a number: a register with a keyed query API carries
a 100×–400× larger open substrate than one publishing the same data as periodic
archives. Check the interface before quoting the engagement.**

**The role distribution, which is the same in every region.**

| Role | Repos | ★ | Mass | Repos |
|---|---|---|---|---|
| CONSUMER (no duty) | 26 | **4,797** | **77.2 %** | 52.0 % |
| ADVERTISER (vendor) | 7 | 1,000 | 16.1 % | 14.0 % |
| OPERATOR (compels/receives) | 14 | 397 | 6.4 % | **28.0 %** |
| **FILER (legally obliged)** | 3 | **18** | **0.3 %** | 6.0 % |

🥇 **The party under the legal duty holds three tenths of one per cent of the
open-source mass on the plane created by that duty.** And the operator's repo
share is **4.4× its mass share** — regulators write plenty of code nobody stars
(the UK registrar's production XBRL validator has **one** star). ⇒ **Stars
measure readership; repo count measures obligation; and on this plane they are
anti-correlated, so the choice of instrument decides the verdict.**

**Where the state actually publishes code, measured not assumed.**

| Obligant | Owns a GitHub org? | Publishes its own filing code? | Licence |
|---|---|---|---|
| **US SEC** | **yes** (`sec-gov`, 7 repos) **and ALSO under `Arelle/`** | **yes** — schemas + PDF renderers its own rules require, **and `EdgarRenderer`, written by SEC staff** | **CC0-1.0** / **Apache-2.0** |
| **UK Companies House** | **yes** (630 repos) | **yes** — the entire accounts-filing service incl. the XBRL validator | **MIT** |
| **ESMA** | **yes** | **yes** — `esef_toolkit` | **EUPL-1.2 (reciprocal)** |
| **XBRL US** (standards body) | yes (27 repos) | **code yes, taxonomies NO LICENCE AT ALL** | Apache-2.0 / **none** |
| Korea FSS · KRX · India MCA | **no** | no — publishes a **service** instead | — |
| Canada CSA · Brazil CVM · Mexico CNBV | **no** | no | — |

📌 **Three of the four obligants that own an org publish real code, so the
hypothesis that "the obligant publishes only a text" is refuted on this plane.
What the thin regions lack is not a willing regulator — it is a QUERY
INTERFACE.**

### Gap register — pass 42 additions (2026-12-19)

| ID | Gap | Status |
|---|---|---|
| **`3042-G1`** | **Primary legal texts STILL unread** — `eur-lex`, `sec.gov` and every normative host refused by this environment's network policy for the **25th consecutive pass**. Every date and figure in the regional sections above is **"as reported"** from secondary legal/consultancy sources | **OPEN — structural, declared each pass** |
| **`3042-G2`** | **The EU AI Act Annex III timing**, published as a live conflict since pass 41, now has a **reported** resolution (Digital Omnibus, reported as Regulation (EU) 2026/1744, deferring to **2027-12-02** — the later of the two disputed dates). **Reported, not confirmed from the text** | **PARTIALLY CLOSED — as reported** |
| **`3042-G3`** | **`antonheitz/xBRL-Forge` (8 ★) licence bytes NOT READ.** It is the most capable-looking permissive-adjacent iXBRL/taxonomy **generator** on the plane and its field says `NOASSERTION`, which this KB has twice found to conceal copyleft | **OPEN — named so the next pass can close it in one fetch** |
| **`3042-G4`** | **No repository placed by OWNER GEOGRAPHY.** `gh api users/{login}` denied for the 25th pass. Regions above are placed by the **register the artefact addresses**, which is a different and narrower claim | **OPEN — method limit, declared** |
| **`3042-G5`** | **Japan/EDINET deliberately excluded** by the sealed text because this KB already holds 41 `-w` hits on it. **Not a measurement — an exclusion.** A future pass comparing EDINET's interface to OpenDART's would test the interface law on two APAC registers | **OPEN BY CHOICE** |
| **`3042-G6`** | **`xbrlus/cafr` and `xbrlus/acfr` carry NO licence file** (enumerated with `git ls-tree`, not guessed). Whether XBRL US intends its taxonomies to be freely redistributable is **unknown and unasked** — the question is real and no human was watching this run to authorise asking it | **OPEN — contact deliberately NOT made** |
| **`3042-G7`** | **`redikod/ixbrl-demo` reports `pushed_at: null` with `archived: false`** — a repo that exists, is not archived, and has never been pushed. **A new anomaly kind. Printed, not resolved, not averaged** | **OPEN — anomaly published** |
| **`3042-G8`** | **Brazil has six independent private re-implementations of the same CVM ETL and no licensed one.** The highest-leverage open-source contribution on the plane, and nobody has made it | **OPEN — and it is an OPPORTUNITY, not just a gap** |

### Gap register — what closed this pass and what is still open

**Closed 2026-11-21:**

- **EMEA named institutions.** Previously "no named-bank AI deployments at all."
  Now named from the supervisory side instead of the marketing side: the DORA
  critical ICT third-party list of **19 providers** (18 November 2025) names the
  cloud, data and consulting firms under every European bank's agent stack, and
  **BaFin's January 2026 guidance** names the supervisory expectation. This is
  better evidence than a bank press release.
- **LATAM named players and primary expectations.** Itaú, Bradesco, BBVA,
  CitiBanamex; the **CNBV's May 2026 FIDUZ authorisation** as a decided
  precedent; the BCB's prescriptive model-risk and explainability expectations.
- **Mexico's contradiction, resolved in favour of the counsel view.** Multiple
  independent sources now agree: **no AI-specific statute**, supervision runs
  through the 2018 Fintech Law, the CNBV and Banco de México's generative-AI
  guidelines. The promotional "2025 watershed" claim stays rejected.
- **APAC regional detail** beyond Singapore: HKMA and APRA posture, the MAS
  implementation timeline, third-party accountability.

**Closed 2026-11-22 — both by changing the query, not by searching harder:**

- **~~Canada.~~** Closed. Naming OSFI directly, as the previous pass
  prescribed, returned E-23, B-10 and the July 2026 agentic bulletin on the
  first query. Canada turns out to have the **strictest binding model-risk
  regime in the Americas**, with a 1 May 2027 effective date. See the North
  America section.
- **~~EMEA adoption percentages.~~** Closed, and the stated conclusion that the
  number "does not appear to exist publicly" is withdrawn. It exists and is
  published by **supervisors** — BoE/FCA (86%, 26 October 2026) and the ECB
  (>85% of significant institutions) — which is why two passes of
  market-research-shaped queries never found it. See the EMEA section.
- **Japan and India** added to APAC, which previously meant Singapore plus two
  sentences.

**Still open, stated plainly:**

- **Named UPI-ecosystem players** with AI-specific payment products — still not
  found, third pass. NPCI's position (still examining an agent framework) and
  the RBI's FREE-AI report are the only firm India data points.
- **Primary-source access.** `bankofengland.co.uk` does not resolve from this
  environment and OSFI's own pages did not surface in search results. The UK,
  euro-area and Canadian figures in this file are therefore **corroborated
  secondary reporting, not primary verification**. This is a gap in the
  *instrument*, not in the world, and it is the one a future pass should attack
  first — ideally from a session whose network policy allows regulator domains.
- **Mexico's CNBV Fintech Law 2.0 update**, reported due October 2026, status
  still unconfirmed after two passes.

---
*Researched 2026-11-09; re-verified and corrected 2026-11-21; extended
2026-11-22. Adoption percentages outside the CCAF report, the BoE/FCA survey and
the ECB figures are self-reported vendor or bank numbers and should be treated
as directional. The EU AI Act Annex III correction in the EMEA section
supersedes the dates in the 2026-11-09 revision. The 2026-11-22 pass closed the
Canada and EMEA-adoption gaps, added Japan and India, and recorded
agent-initiated payments running in LATAM — and replaced the previous "no
EMEA adoption data exists" conclusion, which was a query artefact.*

### Gap register — pass 6 additions (2026-11-25)

**Closed this pass:**

- **~~The capital-markets plane.~~** Closed, and it was the largest vocabulary
  hole in this KB. A census before the pass returned **zero** mentions of FIX
  protocol work, FpML, MiFID/MiFIR, EMIR, SFTR, CAT, custody, securities
  lending, T+1, Form PF, N-PORT, UCITS, AIFMD, CVM or B3. The plane is now
  covered — including the finding that **half of it will never be populated by
  open source** and why.
- **~~FINOS, cited and never enumerated.~~** Closed. This KB referenced "FINOS"
  19 times while `FDC3`, `morphir`, `waltz`, `rune-dsl`, `tracdap` and
  `open-reg-tech-us-lcr` had **zero** mentions between them. The organisation
  has **194 repositories**. Second confirmation of the pass-5 rule: *when a KB
  cites an organisation by name, enumerate it.*
- **~~The control-and-evidence platform.~~** Closed. Three passes concluded all
  regions converge on a control and evidence layer without naming a permissive
  platform. It is `finos/tracdap` (Apache-2.0, 58★), built on the premise that
  a regulated model run must be reproducible from immutable versioned inputs.
- **~~Counterparty reference data.~~** Closed. Every reconciliation, screening
  and reporting pattern in this KB needed to answer "who is this counterparty"
  and the KB had no entry. GLEIF/LEI tooling is permissive and live.

**Corrections to entries already in this file — read these before quoting the
summary table above:**

- **Peru.** The table records "Peru 22 Jan 2026 (in force)". Pass 6 found a
  reported **financial-sector deadline of 10 September 2026** under DS
  115-2025-PCM, with banking and credit scoring classified **high risk**. That
  date is now past, which changes Peru from a preparation play to a remediation
  one. Secondary source — verify against the decree.
- **Colorado.** The table gives 30 Jun 2026. Pass 6 found **three different
  effective dates across three sources** (1 Feb 2026, 30 Jun 2026, and a
  reference to it having been "originally slated" for Feb 2026). Treat the
  Colorado date as **unresolved** and verify against the statute. This KB has
  already been burned once by building a headline on a date that moved.
- **EU AI Act Annex III.** The table's "deferred to 2 Dec 2027" is now
  **independently corroborated**: an EMEA source reports the French regulator
  becoming a Market Surveillance Authority under the AI Act on **2 December
  2027**, and the legal KB reached 2027-12-02 by a separate research path on the
  same day. Still both secondary — EUR-Lex verification remains outstanding —
  but the direction is settled.
- **MAS "Supervisory Notice on Governance of Autonomous AI Agents" (Aug 2026).**
  Searched again, **still no primary source, second consecutive pass**. Should
  now be treated as **not existing** and dropped from client material. The
  verified artefact is the MAS **consultation on AI Risk Management
  Guidelines**. The unverified MAS AI-assisted red-teaming requirement
  (2026-07-01) is likewise still uncorroborated.

**Still open, stated plainly:**

- **Primary-source access, third pass.** `opensanctions.org` joins
  `bankofengland.co.uk` on the list of hosts that **do not resolve from this
  session** — they sit outside the session's allowed network domains. The
  OpenSanctions licence split was recoverable from the repository READMEs, but
  the commercial data-licence **pricing** was not. Any screening proposal must
  obtain it before costing. This remains a gap in the instrument, not the world.
- **LATAM capital markets.** Searched, nothing found: no B3 or CVM reporting
  library, no regional FIX or trade-reporting tooling. Recorded as an **informed
  gap**, consistent with the single-country-format explanation this KB already
  uses for SPED and CFDI.
- **LATAM supervisors' own AI adoption.** No region-specific figure surfaced.
  Not measured, not zero.
- **Named UPI-ecosystem players** with AI-specific payment products — **fourth
  pass with nothing found.** At four passes this stops being a research gap and
  becomes a finding in its own right: India's rails are mature and its
  permissive agent-layer tooling is not, and a future pass should write that up
  as the conclusion rather than re-running the query.


### Gap register — pass 7 additions (2026-11-25)

**Closed this pass:**

| Gap | Status |
|---|---|
| Insurance plane entirely absent (ACORD 0, IFRS 17 0, Solvency II 0, reinsurance 0, EIOPA 0, IAIS 0, IRDAI 0, actuarial 1) | **Closed.** 16 foundational repos, 8 agentic assets, 5 platforms, 3 patterns, all five regions placed |
| EIOPA never named in this KB | **Closed.** Aug-2025 AI governance Opinion, Feb-2026 adoption survey, 2026 work programme, Hielkema 2026-11-19 speech |
| NAIC cited once, in passing | **Closed** — with the adoption count left explicitly in conflict (23 / 25 / 27+DC+PR) because no primary source confirmed it |
| Pass 6's claim that insurance core platforms return "nothing but portfolio demos" | **Corrected.** `aposin/openinsuranceplatform` is Apache-2.0, 93★, 34 forks — and dead since 2019-11-27. Conclusion upheld, reason replaced |
| Whether a professional body's code can sit outside the MIT/Apache set | **Closed.** `casact` standardised on **MPL-2.0**, measured 9× byte-identical at 373 L / 16,724 B |
| `NOASSERTION` cause list | **Extended** — sixth cause: the licence file's first line is the **project name** (`JuliaActuary`, 81★ of MIT code at risk of being discarded) |
| Licence probe paths | **Extended** — `DESCRIPTION` added for R/CRAN packages, where the grant lives in metadata and no licence file exists (`mages/ChainLadder`, 93★) |

**Open, and deliberately left open with the reason stated:**

| Gap | Why it is still open |
|---|---|
| **NAIC Model Bulletin adoption count** | Three conflicting secondary figures; **not verified against the NAIC**. A future pass should read the NAIC's own adoption map before any count is published in a client document |
| **EU AI Act calendar** | Still in conflict (Annex III from 2026-08-02 vs Reg 2026/1744 deferral recorded in pass 6). **Must be resolved in EUR-Lex**, not on vendor pages. Third consecutive pass carrying this |
| **Commission Delegated Regulation 2026/269** | Securitisation spread-charge reduction (≈46%→≈22%, from 2027-01-30) is **secondary and illustrative**. Verify in EUR-Lex |
| **Japan FSA AI timeline** | Sources conflict: voluntary from April 2026 with phased mandatory reporting from 2027, vs continued soft law. **Verify with the FSA** |
| **EIOPA Guidelines on AI** | In the 2026 work programme, **not yet published**. Watch for publication; it will become the EMEA documentation target |
| **New Jersey AI claims-denial bill** | Committee advancement reported in trade press only; **bill status not verified at source** |
| **Takaful / Islamic insurance** | Measured empty (355 results, best 4★). Classed as a monopoly-jurisdiction format — integrate above the incumbent. **Not re-searching unless a supervisor publishes a spec** |
| **IFRS 17** | No usable open implementation: top asset has **no readable licence file on any branch**, Python engine **archived**. Re-check only if a licence file appears |
| **LATAM insurance open source** | **Measured absent**, with region vocabulary and org enumeration. Will only change if a supervisor or actuarial institute publishes — that is where every other region's insurance code lives |
| **MAS red-teaming requirement (from pass 5)** | Still **not confirmed against a primary MAS document**. Carried forward a third pass |
| **"Common Controls for AI Services" (Citi / Morgan Stanley / BofA)** | Still **press-only, no primary source**. Carried forward a third pass |
| **"MAS Supervisory Notice on Governance of Autonomous AI Agents" (Aug 2026)** | Still **uncorroborated and still not cited anywhere in this KB**. Correctly withheld for a third pass |
| **AI-in-insurance vendor rankings, any region** | Searched; no current ranking found. Not invented |

### Gap register — pass 8 additions (2026-11-25)

**Closed this pass**

| Gap | How it closed | Channel that worked |
|---|---|---|
| The inbound data plane (SDMX) absent from the entire KB | 24 repos added across `agents/top.md` and `repos/foundations.md`, all `ls-remote`-verified with licences read | Censusing the **format** (`sdmx`), then `org:bis-med-it`, `org:sdmx-twg`, `org:eurostat` |
| No central-bank-published agent framework in the KB | `bis-med-it/marco-BIS`, Apache-2.0, 89★ — BIS agentic macroeconometric framework with >1,000 tests | `org:bis-med-it` |
| Canada statistical data (third Canada closure) | `Aryan-Jhaveri/mcp-statcan`, MIT, 7,000+ series | `mcp sdmx` — **no country in the query** |
| LATAM statistical clients | `inegiR` + `banxicoR` (**CC0**), `open-economics` (MIT, Brazil) | `banxico`, `inegi`, `mcp econom` |
| APAC statistical clients | `readabs` ×2, `jpstat`, `estatapi` — **all MIT** | Package names, not institution names |
| Licence posture of institutional publishers | Measured per institution: BIS Apache-2.0, World Bank MIT, ILO BSD-2, Eurostat EUPL, SDMX-TWG none, Mexican clients CC0 | Direct licence read + `DESCRIPTION` |

**Open, measured, and stated so silence is not mistaken for coverage**

| Gap | What was searched | Status |
|---|---|---|
| **APAC central banks** — BoJ, RBI, MAS, PBoC, RBA, BoK | `sdmx`, `mcp sdmx`, `mcp fred`, `estatapi`, `jpstat`, `readabs` | **No permissive client for any of them.** The four APAC assets found are *statistical office* clients. Reach the region via IMF/OECD/BIS instead |
| **LATAM central banks** — BCB series, BCRA, BanRep, BCCh, BCRP | `sdmx`, `mcp sdmx`, `banxico`, `inegi`, `mcp econom` | **None.** Mexico is the only LATAM country with any central-bank data client, at 11★ |
| **NA** — Federal Reserve Board's own services (H.15, Z.1), OSFI, Bank of Canada | `mcp fred`, `mcp sdmx`, `sdmx` | None found; FRED route is **AGPL-3.0** |
| `khaeru/sdmx` star count | `search/repositories` `repo:` query | **Unmeasurable via that channel** (`total_count: 0` for a repo `ls-remote` resolves). Recorded as unmeasured |
| Whether **ECB IReF** relies on SDMX | Source announcing the 2030/2031 timeline | **Not stated, not assumed** |
| **UK Financial Services AI Adoption Plan** (14 July 2026) | Primary source attempt | **`www.gov.uk` outside this session's permitted network domains.** Secondary-sourced; verify before quoting |
| **Fed RFI on model risk management for AI**; Bowman's fit-for-purpose review | Law-firm commentary | **Secondary, no date, no obligation.** Signals, not deadlines |
| **MAS red teaming from 1 July 2026** | Third independent secondary path this pass | Still **secondary**; no primary MAS document read by any pass |
| `OpenCyclos` licence (`NOASSERTION`) | Not pursued | Unresolved deliberately — 5-year-stale fork of a superseded major version |
| Alleged **"MAS Supervisory Notice on Governance of Autonomous AI Agents"** (Aug 2026) | Uncorroborated since pass 5 | **Do not cite.** Pass 6's correction stands |

### Gap register — pass 9 additions (2026-11-25)

| Gap | Status | Evidence |
|---|---|---|
| Valuation / derivatives pricing plane never opened in this KB | **CLOSED** | QuantLib (BSD-3, 7,804★), ORE (Modified BSD, 831★), Strata (Apache-2.0, 3,029 refs), QuantLib-SWIG (405★). Grep before this pass: `QuantLib` ×2 in prose, `Strata` ×0 |
| Credit-scorecard / model-development judgment layer | **CLOSED, and it reverses a KB claim** | Six live permissive libraries, four above 250★, three APAC-authored. The "judgment layer is virgin ground" claim is false in consumer credit |
| EBA COREP/FINREP supervisory reporting | **CLOSED** | `Meaningful-Data/xbridge` (Apache-2.0, 10★, pushed 2026-11-25 16:34 UTC). Found under `eba taxonomy`; `corep` as a query is unusable |
| Corporate actions / ISO 15022 | **MEASURED EMPTY — and the empty result is the finding** | `iso15022 in:name` = 2 results, both 0★, unlicensed, one dead since 2017. The only MIT work is `mt564-bridge`, which converts **out** of MT564 into ISO 20022 `seev.031`. Clause 3 in motion |
| US mortgage / MISMO | **MEASURED ABSENT — survived the vocabulary correction** | 363 results, nearly all collisions (`mismo` = "same" in Spanish). Only mortgage-relevant repos: `matmill5/MISMO` (AGPL-3.0, 5★) and a tool dead since 2021-01-03. **No permissive library** |
| Regulatory capital (FRTB / SA-CCR / SIMM) | **MEASURED THIN, globally, and the reason is now explained** | Best permissive: ISDA_SIMM (MIT, 32★), SACCR-BCBS279 (MIT, 2★), K-SACCR (MPL-2.0, 1★). FRTB: one AGPL-3.0 calculator, 13★. OpenSIMM: Apache-2.0, dead since 2015. Fails Trend 30 condition 3 |
| CBDC | **CLOSED as reference architecture, not as a dependency** | `mit-dci/opencbdc-tx` MIT at `COPYING`, 931★, co-copyright MIT DCI + the Federal Reserve, **no push in 20 months**; whole org dormant |
| LATAM in the valuation / capital plane | **MEASURED ABSENT — and carries no regional penalty** | Measured in Spanish and Portuguese: all hits coursework, 0–8★, mostly unlicensed. But the *global* population is nearly empty too, so LATAM is not behind here |
| APAC in the valuation / capital plane | **OPEN** | No APAC-origin asset found. `meenmo/ISDA_SIMM` origin not established |
| `Strata` star count and push date | **OPEN — not measurable** | `search/repositories` returns HTTP 422 for both `repo:OpenGamma/Strata` and `org:OpenGamma`, while `ls-remote` resolves 3,029 refs. Maintenance inferred from tag `v2.9.4` only |
| MAS AI Risk Management Guidelines — final or in consultation | **OPEN, third consecutive pass** | One secondary source says final 2026-10-07; another says still consulting. Close by reading `mas.gov.sg`, not by searching |
| EU AI Act high-risk date for credit scoring | **OPEN, fourth consecutive pass** | 2026-08-02 vs 2027-12-02 under the Digital Omnibus. Not verified against EUR-Lex |
| AI Act derogations for financial institutions (QMS / monitoring) | **NEW, OPEN — high commercial value** | Secondary sources report the Act allows derogations where equivalent financial-services requirements exist. If true it changes the EMEA pitch materially. Verify against the Act's text |
| US third-party risk guidance replacement covering AI vendors | **NEW, OPEN** | Proposal reported published September 2026; text not read |
| ORE release numbering ("v15/v16/v17" vs tags `v1.8.x`) | **RESOLVED as a counting convention, not a conflict** | 21 non-peeled tags; the public number is a release count. Pin the tag, never the count |
| Linux Foundation / FINOS 2026 report on AI and open source in financial services | **OPEN — read it next pass** | Surfaced (dated 2026-08-31), not read. The most directly relevant document to this KB's own subject |

### Gap register — pass 10 additions (2026-11-28)

**Closed this pass.**

| Gap | How it closed |
|---|---|
| Sustainable finance / climate risk entirely absent | 17 control terms were zero; plane opened, `org:os-climate` enumerated (90 repos), 26 live assets catalogued |
| "FINOS enumerated" believed complete since pass 6 | **It was not.** `org:finos climate` = 0 because OS-Climate kept its own org after the June-2024 merger. Pass 6's 194-repo count missed the whole climate estate |
| Whether this KB's publishable-oracle thesis generalises | Tested blind on a new plane and it predicted which half of OS-Climate would survive, 3 for 3 |

**Open, with what was searched.**

| Gap | What was searched and what came back |
|---|---|
| Japan / Hong Kong / China taxonomy texts and bank sustainable-finance disclosure rules | Returned nothing usable in English. **Coverage gap requiring Japanese- and Chinese-language sources**, not low activity |
| Mexico mandatory bank climate rule | Only a *voluntary* ISSB-aligned guide (World Bank at Banxico, 21-Oct-2026, built on BCBS/NGFS + 71-institution survey) and the TSM taxonomy in bank pilot. **Unestablished, not absent.** Verify against DOF and CNBV |
| EU Taxonomy / green-bond tooling | `EU taxonomy sustainable finance` = 2 repos, both 0★. Re-probed short. **Genuinely empty** |
| EBA Pillar 3 ESG exact timetable | A January-2026 Pillar 3 deadline **could not be confirmed**. Template contents are from secondary sources. Verify against the EBA ITS and CRR3 Art. 449a |
| ECB "strict application from 1-Apr-2026" | One secondary source only; **unverified**, flagged in place |
| California Ninth Circuit ruling of 9-Nov-2026 | Appeared in exactly one source, **uncorroborated**; the 18-Nov-2025 injunction is the carried fact |
| CVM 244 effective date | Sources conflict (effective on publication vs voluntary from 1-Jan-2027). **Official CVM text not reachable** |
| SEC rescission finality | Proposed 29-May-2026, vote expected late-2026/early-2027; one source says already final. **Conflict recorded, not reconciled** |
| FINOS Physical Risk Working Group roster | Group exists and meets fortnightly; BNP Paribas involvement evidenced by a named talk. **No member roster located — do not claim multi-bank backing** |
| `CLIMAAX/crabook` licence | API asserts Apache-2.0; **no licence file at 9 probed paths**. Asserted-by-API, not byte-verified |

### Gap register — pass 11 additions (2026-11-29)

**Closed this pass.**

| Gap | How it closed |
|---|---|
| Open banking / open finance plane never opened in eleven passes | Control-term census: `open banking` ×1, `FDX` 0, `eIDAS` 0, `verifiable credential` 0, `FAPI` ×3 across nine files. Plane opened: 5 jurisdictions enumerated, 30 assets verified, licence table published |
| Linux Foundation / FINOS 2026 report (open since pass 9) | **Read via secondary LF channels.** +63% FI commit activity YoY; 64% agentic in production (41% internal / 23% external); 78% component awareness. Also **corrected**: it is two separate reports, not one |
| Whether the publishable-oracle thesis is sufficient | **No — and this is clause 4.** Open finance satisfies clauses 1-3 in five jurisdictions and the licence outcome still ranges from MIT-over-specs to absent. Publication is not licensing |
| Whether GitHub's licence API can be trusted on standards bodies in this plane | **No, and the false-negative rate was measured.** Of 4 AU-org repos labelled `NOASSERTION`/`NONE`, **3 are byte-verified MIT**; of 4 Brazilian repos labelled `NONE`, **4 are genuinely unlicensed.** Same label, opposite ground truth |

**Open, with what was searched.**

| Gap | What was searched and what came back |
|---|---|
| CFPB 1033 current status | Secondary only. Sources conflict on the stay date (29-Oct-2025 vs Nov-2025) and on "in force but unenforceable" vs "not in force". **Read the E.D. Ky. docket and the Federal Register** |
| FIDA formal withdrawal | Reported as intended, **not yet formal**. EUR-Lex and Commission documents not read; `eur-lex.europa.eu` has been outside this session's permitted domains in prior passes |
| PSD3/PSR Parliament second reading | **14 December 2026, described as indicative.** Verify before putting it in a client timeline |
| Peru Supreme Decree 115-2025-PCM, 10-Sep-2026 financial-sector deadline | Secondary; `congreso.gob.pe` unreachable in prior passes. Carried, flagged in place |
| Whether Belvo has any GitHub presence | `belvo-python in:name` → 0; `org:belvo-finance` → 422. **Not established, not declared absent** — no `ls-remote` candidate was confirmed, and this KB's rule is that search is not an existence oracle |
| FDX specification contents | Behind membership. **Not read, not characterised.** Only its GitHub absence is claimed |
| Enable Banking's own licensing and pricing | Not investigated. Three MIT repos depend on it; the dependency is named, its commercial terms are not |
| Nigeria, Bahrain, Saudi open-banking supply | Probed. `openbankingnigeria/api` (Apache-2.0, 24★) **dead since 2019-01**; Bahrain 1 repo unlicensed 1★; Saudi returned only noise. **EMEA-Africa and Gulf: licensed-but-dead or absent** |
| Canada open banking | **Not searched this pass.** Named here so the omission is not mistaken for a measured absence |
| Japan, Korea, Singapore open-finance repositories | **Not enumerated.** APAC coverage this pass is Australia and India only |
| `fintoc-com/fintoc-ruby` licence | **API-asserted BSD-3-Clause, not byte-verified.** The two sibling SDKs were verified and are byte-identical; the Ruby one was not cloned |
| `wso2/ob-conformance-suite` as a recommendation | Apache-2.0 byte-verified (201 L / 11,357 B) but **last commit 2018-11-12 — dead eight years.** A web search surfaced it as a current option; it is not. Recorded so no later pass re-recommends it |
| LATAM- and APAC-origin permissive supply in this plane | **Zero found in either region.** Measured absence, stated as such |

### Gap register — pass 12 additions (2026-11-29)

**Plane: consumer credit post-default — arrears, collections, recovery,
insolvency.** Virgin ground confirmed by control grep before searching
(`debt recovery` 0, `hardship` 0, `delinquen` 0, `NPL` 0, `Reg F` 0,
`Consumer Duty` 0, `bankruptcy` 0, `insolvency` 0, `cfpb/` 0).

| Gap | Status after this pass |
|---|---|
| Permissive AI-collections decision engine | 🔴 **OPEN, and newly characterised.** Three platforms exist at 23★/6★/3★ with **no licence file of any name**. Empty of *permission*, not of *interest* (N79) |
| Cross-jurisdiction insolvency-register schema or aggregation library | 🔴 **OPEN.** N78's pre-registered falsifier; does not exist at any star level. **This is the plane's highest-value build** (P36) |
| Durable contact-state + vulnerability ledger | 🔴 **OPEN**, and required independently by four regulators (N87). **The deliverable** (P35) |
| LATAM open supply on this plane | 🔴 **OPEN and measured.** Zero LATAM-origin permissive artefacts; no Brazilian or Mexican insolvency / *recuperação judicial* register client. The region leading on the law has zero supply |
| APAC register client | 🔴 **OPEN and measured.** None located; sole APAC-adjacent artefact is a stale conversation-analysis notebook (MIT 5★, 2024-10-12) |
| Standard message format for the hardship→collections handoff | 🔴 **OPEN.** No ACORD-equivalent located; the defect APAC measured has no schema to fix it |
| Open-source loan-servicing / collections platform | ✅ **CLOSED as a measured absence.** Does not exist. Fineract/Mifos X (Apache-2.0, already held) is the only realistic substrate |
| `org:cfpb` — a supervisor's own estate | ✅ **CLOSED this pass.** 321 repositories, CC0-1.0 throughout; five tabled (N83) |
| Which licence families this KB's permissive filter misses | ✅ **CLOSED.** **CC0-1.0**, with two canonical digests recorded (N82). An `MIT OR Apache OR BSD` filter excludes every US federal publisher |
| FCA position on AI-driven arrears contact | 🔴 **OPEN — declared gap.** No FCA publication located; the Apr-2025 AI Update and 2026 Horizon Scan reach this KB only through secondary trade sources. **Do not re-run expecting agency text** |
| CFPB enforcement against AI in collections | ✅ **CLOSED as a measured absence.** None found under extended search. Do not re-probe |
| EU AI Act status of collections scoring | 🔴 **OPEN and contested.** The "high-risk" reading is a vendor interpretation, **not adopted**. The EU evaluation of Directive 2021/2167 is due **29 Dec 2026** (Art. 31) — the one dated instrument to watch |
| RBI Responsible Business Conduct (Second Amendment) Directions, 2026 | 🔴 **OPEN — status unresolved.** Draft vs final unconfirmed; reported 1-Jul-2026 commencement unverified; the AI-specific prohibition rests on a single blog and is **not adopted** |

**Virgin ground remaining for the next financial pass** (control-grepped this
pass, all 0 or near-0 and **not** covered by it): `retirement` 0, `longevity` 0,
`decumulation` 0, `AFORE` 0, `AFP` 0, `superannuation` 1, `drawdown` 1 — the
**retirement income and decumulation** plane. ⚠️ Note before committing to it:
`actuarial` is **39** and `mortality` **6**, so the *life-contingency modelling*
layer is already held (`lifelib` 229★ et al, pass 7). The virgin part is
pensions **as a system** — adequacy projection, auto-enrolment, dashboards,
AFORE/AFP reform — not mortality maths. Also still open: `insider` 1 /
`surveillance` 1 (market-abuse detection); `remittance` 1 — but check
`Mojaloop` 10 / `Tazama` 18 / `Fineract` 37 first, because the **financial
inclusion rail is already held** and that was confirmed by control grep this
pass before the plane was rejected.

### Gap register — pass 14 additions (2026-12-01)

**Plane:** catastrophe and natural-peril loss modelling for insurance. Virgin on
anchor names before searching (`oasislmf` 0, `openquake` 0, `climada` 0,
`ktools` 0, `exceedance` 0, `OED` 0, `treaty` 0, `cat bond` 0, `GFDRR` 0).

| Gap | Status after this pass | Evidence |
|---|---|---|
| Permissive cat-modelling framework | **CLOSED** | Oasis stack, BSD-2/BSD-3, 302★ combined, pushed within days of this pass |
| Open insurance exposure/results schema | **CLOSED** | OED/ORD, schema CC0-1.0 (README-only split grant), 86★; independently adopted by PERILS and bridged to Verisk/AIR CEDE |
| Deployable modelling platform | **CLOSED** | `OasisPlatform` BSD-3, 47★ — API, orchestration, UI, model plug-in contract |
| Reinsurance/treaty pricing libraries | **CLOSED** | `gemact-code` BSD-3 33★, `proteusllp-actuarial-library` MIT 11★, `rippy` MIT 7★, `pyre` MIT 4★ — distinct from the already-held `casact/*` reserving layer |
| Development-finance risk data schema | **CLOSED** | `GFDRR/rdl-standard` CC-BY-SA-4.0 24★ + `rdl-stac` Apache-2.0 |
| **Commercially usable global vulnerability / damage functions** | **OPEN — the sharpest gap on the plane** | GEM's global exposure *and* vulnerability models are CC-BY-NC-SA-4.0; commercial use requires a negotiated GEM licence. Exposure is solved commercially (OpenBuildingMap, MS Footprints, Google Open Buildings); **none ships damage functions** |
| Open-source cat-modelling AI agent | **OPEN, and structurally so** | Five GitHub query families + a web leg returned credit-underwriting agents, 0–2★ coursework and arXiv papers without code. `InsurAgent` returns zero repositories |
| Cross-vendor cat-model comparison harness | **OPEN** | `OasisLMF/OasisEvaluation` 14★ exists for exactly this and carries **no licence file** |
| Publicly owned wildfire cat model (US) | **OPEN, funded, at RFP** | California SB 429 (2025); Oct 2026 grant starts development; no rate filing before the early 2030s |
| APAC-origin permissive artefact | **OPEN** | None found at any star level; nearest were 1★ and 0★ |
| LATAM-origin permissive artefact | **PARTIALLY CLOSED** | `GFDRR/caribbean-rooftop-classification` MIT 22★ — substantively a vulnerability input, not incidental. No LATAM-origin *framework* exists |
| Insurance-specific permissive ERP | **OPEN** | 14th consecutive pass; ERP/CRM leg returns the same generic set |
| EIOPA's open-source tools page as a primary source | **BLOCKED, not open** | `eiopa.europa.eu` does not resolve in this session (outside allowed network domains). Recorded as a lead; needs the domain allowed to verify |


### Gap register — pass 15 additions (2026-12-01)

Plane: trade finance digitisation and electronic transferable records.

**Closed this pass**
- The documentary trade-finance plane itself, virgin before this pass
  (`MLETR` 0, `bill of lading` 0, `eBL` 0, `letter of credit` 0, `ETDA` 0,
  `factoring` 0, `DCSA` 0, `supply chain finance` 0 across 15,372 lines).
- The UCP 600 / LC document-checking agent tier: 8 repos located, 6 permissive
  and byte-verified, 2 unlicensed. Youngest permissive cluster this KB holds.
- The eBL substrate's **maintenance** state: 5 of 7 standards-adjacent repos
  are `archived`, established per repo from the GitHub flag.
- The licence state of the plane's flagship data standard: `FIATA/eFBL` has
  **no grant at all** — no licence file across 2 branches × 10 spellings, and
  no licence/copyright/permission line anywhere in its README.
- The North American legal position, including the **Article 12 exclusion**
  that makes the widely-cited 2026 US reform inapplicable to eBLs.
- The global trade finance gap direction: flat at US$2.5tn (ADB, Jan 2026),
  SME rejection 41% versus 40% for large corporates.

**Still open, and now measured**
- **Canada and Mexico**: no position on electronic transferable records
  located. Searched via the NA regional leg; sources returned were US-centric.
- **LATAM legal instruments**: none confirmed in Brazil, Chile, Peru, Mexico,
  Colombia or Argentina. Paraguay unresolved (named in an ADB brief without
  enough text to distinguish enactment from intent). Belize unconfirmed.
- **Japan**: a bill was expected around fiscal 2026; enactment not confirmed.
- **Singapore commencement date**: unresolved conflict, 19 March 2021 versus
  February 2026. Printed both ways; needs the gazetted text.
- **UAE federal position**: only ADGM and DIFC free-zone frameworks located.
- **eFTI implementation layer**: a GitHub query returns an empty result set.
  A statutory acceptance duty dated 9 July 2027 with no open-source code.
- **DCSA PINT**: no open implementation of the platform-to-platform transfer
  standard located, although it is the published surface the FIT Alliance's
  cross-platform verification requirement depends on.
- **MLETR enactment tracker**: no open-source tracker found; UNESCAP and the
  ICC Digital Standards Initiative reportedly run one as a web resource.
- **Primary sources**: unread for the sixth consecutive pass. See the sourcing
  warning at the top of this file.

### Gap register — pass 17 additions (2026-12-02)

Searched and empty, on the cross-border tax information reporting (AEOI) plane:

- **No open-source CARF or DAC8 return builder, in any region.** The duty began
  **1 January 2026**; first reports fall due **Jan–30 Sep 2027** (EU) and
  **31 May 2027** (UK). Zero open supply eleven months in, against four
  projects plus an official government tool for FATCA, a 2014 regime.
- **No open-source Form 1099-DA tooling** (US), despite the basis-reporting
  rule biting from 1 January 2026.
- **No open-source DeCripto or e-Financeira tooling** (Brazil), nor Chilean or
  Colombian CARF tooling.
- **No open-source AEOI self-certification / due-diligence platform.** The sole
  artifact is `berkehanbudak1-byte/fatca-crs-kontrol`, a single HTML file whose
  own README calls it a pre-check and not legal advice (first commits November
  2026), with rules it says need expert verification.
- **No standalone CbCR XML generator.** The only OECD CbC XML v2.0 generator
  located sits inside `ConductionNL/shillinq`, which is **EUPL-1.2** —
  copyleft, and Apache/MIT are not outbound-compatible with it.
- **No AEOI tooling located for Singapore, Hong Kong, Japan or Korea**, each of
  which has a dated obligation. APAC's only plane-relevant repo,
  `panchasarapavan/itr-mcp`, has `not_implemented` engines.
- **Two repos on the plane carry no licence file**, usable only as a
  specification of the form, never adoptable: `zmokiem-ui/MDES-XML-Studio`
  (licence-shaped file absent from the entire tree) and `jongho-han/fatca-crs`
  (prototype; default branch is an AI-session branch).

Disputed and **explicitly not resolved** this pass:

- **Mexico's and Argentina's CARF commitment years** move between editions of
  the OECD list (Mexico 2027 → 2028 → 2029 across editions; Argentina "not yet
  committed" → 2029). **The edition date is part of the fact.**
- **Whether 2026 is the first CRS XML v3.0 reporting year** — vendor sources
  state the UK/Luxembourg/Ireland confirmed 2026, and others state exchanges
  begin 1 January 2027. Per-jurisdiction; unreconciled.
- **DeCripto thresholds** (R$30,000/month versus regardless-of-value).
- **UK RCASP registration deadline** (31 January 2027 versus a later-of
  formulation), and whether the announced extension to UK-resident users was
  made.
- **Hong Kong's CARF bill passage date** (1 versus 4 November 2026).

Stated limits, not findings:

- **Primary sources unread for the seventh consecutive pass.** DAC8 came from
  the European Commission's own page and 1099-DA from IRS pages — the two
  strongest sources on this plane — but **SI 2025/744, IN RFB 2.291/2025 and
  the current OECD Global Forum commitments page were not read directly.**
  Confirm any date before it enters a client deliverable.
- **No star or fork counts are claimed** for the 25 repositories measured this
  pass. `gh api` is denied for repositories outside this session, so
  popularity was recorded as unavailable rather than estimated.

### Gap register — pass 18 additions (2026-12-02)

Plane: **deposit insurance payout and bank resolution — the depositor file.**
Virgin before this pass by census of eleven terms across all eight files (`SCV`,
`Part 370`, `CDIC`, `DGSD`, `DICJ`, `DICGC`, `IPAB`, `FGC`, `bail-in`,
`resolution authority`, `single customer view` — all 0).

**Closed this pass:**

- The depositor-file regimes of **eight jurisdictions** (US, Canada, UK, EU,
  Australia, Japan, India, Brazil, Mexico), each with its instrument, clock and
  file shape named — `intel/trends.md` T101 carries the comparison table.
- The **global standard layer**: IADI Core Principles (rev. September 2025),
  Principle 15's seven-working-day essential criterion, and the IADI 2026
  Global Trends Report's 72%/64% pre-positioning measurement.
- The **permissive stack** for the plane: 15 repositories verified by bytes,
  tabled in `repos/foundations.md`.
- The **licence-scanner false positive (Form 8)** and the Apache-vs-MIT
  size-semantics rule — `agents/top.md` and `repos/trending.md`.

**Open, and each was searched this pass rather than assumed:**

| Gap | What was searched and found | Status |
|---|---|---|
| **Open-source depositor-file tooling of any kind** | No payout engine, SCV generator, Part 370 writer or DGSD aggregation library exists under any licence. Only "single customer view" hits are an insurance portfolio project and a core-insurance platform | **Measured empty. Structural, not immature — see the fifth-condition refinement. Not re-searching unless a regulator publishes a reference implementation** |
| **DICJ field-level prescribed format (Japan)** | DICJ confirms a prescribed format exists and that it checks submissions against it; the field list appears only in DICJ materials and Japanese-language ordinances | **Open. Needs Japanese-language primary sources** |
| **APAC beyond three countries** | No depositor-file instrument located for South Korea, Singapore, Hong Kong, China, Indonesia | **Informed gap. In this plane APAC is Australia, Japan, India** |
| **LATAM beyond two countries** | No nameable instrument for Chile, Colombia, Argentina, Peru | **Informed gap. Not inferred from regional commentary** |
| **A prescribed file format in Brazil or Mexico** | Neither has an analogue of Part 370 Appendix B, the UK SCV spec or CDIC's DSR tables | **Measured absence — this is the LATAM opportunity, not a research failure** |
| **IADI three-day aspirational standard** | Reported by commentary on the September 2025 revision; the Core Principles PDF itself was not read | **Unverified. Not asserted** |
| **FDIC Part 370 certification waiver to 2027-12-31** | From secondary legal reporting on the 4 November 2026 proposal | **Needs confirmation in FDIC board materials before any deliverable** |
| **IPAB 90-day clock start** | CONDUSEF says intervention; IPAB's text says entry into liquidation; a third source says licence revocation | **Disputed. Recorded as disputed** |
| **IPAB payout channel thresholds** | ~MXN 9,000 split between retiro sin tarjeta and cheque, from a 2024 source | **Not confirmed against the current portal** |
| **IMF finding on FGC data timeliness** | Brazil FSAP, 2018 vintage | **Not re-verified as current; cited with its date** |
| **PMC Bank ~2.5-year wait (India)** | Secondary commentary only | **Not verified against a primary record; used as precedent, flagged** |
| **Sharia / AAOIFI / sukuk** | Census: `sharia` 0, `AAOIFI` 0, `sukuk` 0 across all eight files | **Virgin. Candidate plane for a future pass; IADI/IFSB Islamic Core Principles (2021) already located as its anchor** |
| **Dormant accounts / unclaimed property** | Census: `escheat` 0, `dormant account` 0, `unclaimed` 0, `NAUPA` 0 (`dormant` hits are all unmaintained-repo prose) | **Virgin. Candidate plane — NAUPA II, UK Dormant Assets Act, India UDGAM, Brazil SVR all exist as anchors** |
| **Consumer redress / APP-scam reimbursement** | Census: `complaint` 0, `ombudsman` 0, `APP fraud` 0, `reimbursement` 0 | **Virgin. Candidate plane** |

**KB hygiene defect found this pass (pre-existing, not introduced):**

- **`compose/patterns.md` contains duplicate Pattern numbers.** `## Pattern 12`,
  `13`, `14`, `15` and `24` each appear twice: the original series (lines ~589-733,
  back-office/VoP/governance) and the sustainable-finance pass of 2026-11-28
  (counterparty emissions, `physrisk`, Brazil GRSAC, ESRS/CSRD). A compiler that
  keys entities on the heading will **collide these pairs into one entity each**.
  Verified present in HEAD before this pass, so it was not introduced here, and
  it was **not silently renumbered** — renumbering another pass's patterns would
  break any existing cross-reference. **Fix deliberately in a dedicated pass:**
  renumber the 2026-11-28 block to the next free range and add a redirect note.
  This pass's additions are Patterns 56-59 and are unique.

**Stated limits, not findings:**

- **Primary sources unread for the eighth consecutive pass.** The strongest
  instruments on this plane were read through regulator summaries, law-firm
  commentary and consolidations rather than the instruments themselves: the
  **eCFR Part 370 appendices, the Federal Register notice 2026-22495, PRA
  PS24/25 and SS18/15, the FSCS SCV Guide (Dec 2025 revision), Directive (EU)
  2026/804 in the Official Journal, APS 910, the Deposit Insurance Act, the
  DICGC Act and the IADI Core Principles PDF were all cited from secondary or
  summary sources.** Confirm any date, threshold or field count before it enters
  a client deliverable.
- **No star or fork counts are claimed** for the 24 repositories measured this
  pass. `gh api` is denied for repositories outside this session, so popularity
  was recorded as unavailable rather than estimated. Last-commit dates **are**
  claimed, because they were read from the repository tree with `git log -1`.

### Gap register — pass 19 additions (2026-12-02)

Plane: **dormant accounts and unclaimed property — the money whose owner cannot
be found.** Nominated by pass 18's own gap register. Virgin before this pass by
a census of **twenty** terms across all eight files: 19 at exactly zero, the
single hit being pass 18's nomination line itself.

**Closed this pass:**

- **Nine jurisdictions' instruments named with their clocks, thresholds and the
  legal fate of the money** (US, Canada, UK, Switzerland, Japan, India,
  Australia, Brazil, Mexico, Colombia) — `intel/trends.md` T111 carries the
  comparison table, each region's block carries the detail.
- **The balance-band finding** (T112): five jurisdictions make the legal
  consequence depend on the size of the balance and **do not agree on the
  direction**. Pattern 62 implements it.
- **The litigation that defines the product** (T110): *Knellinger v. Young*, and
  the fact that the **notification claim survived** while the takings claim fell
  to the Eleventh Amendment.
- **The licence state of the plane**: six repositories, zero grants, and a new
  form of absence (`"private": true` with no `license` field) — `agents/top.md`.
- **The owner-resolution foundation stack**: eight permissive repositories
  verified by bytes, with a 4-for-4 self-calibration against this KB's own
  earlier records — `repos/foundations.md`.
- **The structural explanation for the empty tooling tier** (T115), and the
  resulting refinement to this KB's supply thesis (N110).

**Open, and each was searched this pass rather than assumed:**

| Gap | What was searched and found | Status |
|---|---|---|
| **Any licensed open-source tooling on this plane** | Six repositories exist; all six have no licence file anywhere in the tree; the two with a `package.json` declare `"private": true` and no `license`. Probed under the corrected anchored ladder | **Measured: supply exists, permission does not. Not re-searching unless an author adds a licence** |
| **NAUPA III timing and spec** | Reported as "expected in the coming year", co-existing with NAUPA II, from a summary of the state treasurers' network | **Unverified. `www.unclaimed.org` does not resolve from this session's network policy, so the primary page is unread. Confirm before any SOW** |
| **`NAUPAIII` GitHub org contents** | Org name appeared in a search listing; five plausible repo names probed, **all dead**; org cannot be enumerated — `gh api` returns HTTP 403 *"sessions are bound to their configured repositories"* | **Unverified. Not presented as a finding** |
| **India DEA Fund total** | ₹98,073 crore (31 Jan 2026), ₹86,917.08 crore (30 Jun 2026) and ₹72,454 crore (28 Jan 2026) all reported; the later date is lower than the earlier and no source explains it | **Disputed. Recorded as disputed; no single figure asserted** |
| **Colombia inactivity period** | Ley 1777/2016 says 3 years; one source reports art. 126 of Ley 2294 de 2023 cut it to 1 year from 19 May 2023; other material still says 3 | **Disputed, and material — it triples the population. Confirm against Ley 2294 text** |
| **Mexico art. 61 LIC timing** | Condusef's press release says 6 years to beneficencia; its consumer page says 3 + 3; several outlets say 3 total, conflating the cuenta global stage with the donation | **Disputed. Statute not read. Condusef treated as most reliable available** |
| **Mexico 2022 reform** | A reform passed by the Chamber of Deputies awaiting the Senate, per a 2022 report | **Not confirmed as published in the DOF** |
| **Canada unclaimed-balance total** | C$1.60bn / ~3.6m accounts at 31 Dec 2025 (two sources) vs "over C$900m / 2.4m accounts" (April 2026 guide) | **Conflicting. Neither confirmed against the Bank of Canada's own page** |
| **Canada small-balance threshold** | A change from C$500 to C$1,000 is described by a secondary source | **Not verified against the Bank Act** |
| **Brazil SVR payment deadline** | "12 business days" from a third-party guide | **Not verified against the BCB norm** |
| **UK expansion yield** | RFL's own materials give **£240m** in one place and **£880m** in a later press pack | **Inconsistent within one publisher. Both recorded, neither averaged** |
| **Ireland Dormant Accounts Act 2001** | Searched alongside the Swiss regime; nothing usable returned on its provisions | **Open. Named as existing; contents deliberately not described** |
| **EU-level instrument** | No bloc-level dormant-asset instrument; the plane is national within the EU | **Informed gap, not coverage** |
| **APAC beyond three countries** | Nothing nameable for South Korea, Singapore, Hong Kong, China, Indonesia — **the same five pass 18 could not place** | **Informed gap. Two planes, same five absences ⇒ read as a limit of English-language search, not an absence of law** |
| **LATAM beyond three countries** | Nothing nameable for Chile, Peru, Argentina | **Informed gap. Not inferred from regional commentary** |
| **Open death-register matching** | US SSA Death Master File is a paid NTIS product with a certification requirement; no open equivalent in any of the nine jurisdictions | **Measured closed everywhere. Structural** |
| **Open change-of-address data** | USPS NCOALink is vendor-licensed. An open address *parser* exists; an open forwarding *dataset* does not | **Measured closed** |

**Stated limits, not findings:**

- **Primary sources unread for the ninth consecutive pass, and this time one
  reason is mechanical rather than editorial.** RUUPA's text, the eCFR, the Bank
  Act, the Dormant Assets Act 2022, the SBA/FINMA guidelines, Japan's Act, the
  DEA Fund scheme, art. 61 LIC, Ley 1777/2016 and Ley 2294/2023 were all read
  through summaries, regulator press material or law-firm commentary. Separately,
  **`www.unclaimed.org` — the authoritative NAUPA format page — does not resolve
  from this session**, which is a network-policy limit, not a sourcing choice.
  It needs to be allowed in the session's network settings before the NAUPA II
  layout or the NAUPA III timing can be verified here.
- **No star or fork counts are claimed** for any repository this pass. `gh api`
  is bound to this session's configured repositories and returns HTTP 403 for
  anything else; the 403 text is quoted above. Last-commit dates **are** claimed,
  because they were read from the tree with `git log -1`.
- **The pre-existing duplicate Pattern numbers flagged by pass 18 were NOT
  touched.** `## Pattern 12`, `13`, `14`, `15` and `24` still each appear twice.
  Renumbering another pass's patterns would break existing cross-references; pass
  18's instruction was to fix it in a dedicated pass and that instruction is
  honoured. This pass's additions are **Patterns 60-62** and were checked unique
  before writing.

### Gap register — pass 20 additions (2026-12-04)

The APP-scam reimbursement plane. What this pass closed, and what it could not.

| Item | Status after this pass |
| --- | --- |
| Consumer redress / APP-scam reimbursement | **Closed as a plane.** It was listed as "Virgin. Candidate plane" in the pass 19 register; it is now covered across four regions |
| UK statutory anchor after PSR abolition | **OPEN AND MATERIAL.** Sources directly conflict on whether the reimbursement duty survived the repeal. Bill text not read |
| PSD3/PSR dates and APP treatment | **OPEN.** Sources conflict on application dates (late 2028 / spring 2029 / mid-2028), on deadlines (14 vs 15 business days) and on whether APP is treated as unauthorised |
| EU primary text | **OPEN.** `eur-lex.europa.eu` does not resolve from this network — 12th consecutive fleet pass without primary regulatory text |
| Australia reimbursement policy | **OPEN AND CONFLICTING.** A Treasury position paper proposes $3,000 automatic reimbursement; Treasury FOI material says there was a clear decision not to pursue a reimbursement-based framework |
| AFCA scam compensation cap (~$1.26m) | **UNVERIFIED.** Single source |
| Brazil MED 2.0 windows and refund speed | **OPEN.** 80 days vs 30→80 days vs a 10-day notice; 11 days vs 96 hours. Not reconciled, not averaged |
| Resolução BCB nº 493/2025 primary text | **NOT READ.** Declared gap |
| Canada | **NOT PLACED.** No OSFI or FCAC scam instrument located; the question was asked |
| Hong Kong, Japan, South Korea, China, Indonesia | **NOT PLACED — third consecutive plane.** Same five absences as passes 18 and 19. Now treated as a confirmed limit of English-language search, needing Korean, Chinese, Japanese and Bahasa sources |
| Mexico, Colombia, Chile, Peru, Argentina | **NOT PLACED.** No scam-reimbursement instrument located; on this plane LATAM is Brazil |
| Switzerland, Ireland, Nordics | **NOT PLACED** on this plane |
| Apache OFBiz, Dolibarr | **NOT SEARCHED** in the platform tier. Limit of coverage, not an absence |
| Plane-specific market size | **DOES NOT EXIST.** No sizing of scam-reimbursement software was located in any source reached. See the market note below |
| Byte-level licence method via GitHub API | **BLOCKED (HTTP 403) and RECOVERED** via `git clone --depth 1` through the git proxy. Two repos remain label-only and are flagged as unverified by bytes |

**Market sizing, stated as an absence rather than filled.** No source reached
isolates spend on scam-reimbursement or APP-allocation software. What exists is
(a) UK reimbursement **values** — £72.6m in Q1 2026, £316m cumulative — which
are **loss transfers between PSPs and victims, not a software market**, and
(b) generic AI-in-financial-services adoption figures: Cambridge CCAF 2026 (81%
of firms adopting AI at some level, 40% advanced, fintechs 47% vs incumbents
30%, regulators only 20% advanced, data privacy the top risk at 73%), Linux
Foundation/FINOS 2026 (52% cite security and privacy as the main barrier to
agents in production), Money20/20 (61.2% of APAC fintechs accelerating),
McKinsey (up to 20% net cost reduction; agentic builds paying back in about ten
months), Capgemini (~50% of banks and insurers creating AI-supervision roles)
and Adobe (72% talent gap, 77% data-integration problems, 62% unclear ROI).

**None of these is the APP reimbursement market and none should be presented as
one.** Fifth confirmation in the fleet of the rule from retail 8/10/23: give a
range with the scope named, and where there is no figure, **say there is no
figure**. If a client wants this plane sized, measure *their* universe:
in-scope claim volume × average claim value × the regime's split coefficient.

### Gap register — pass 21 additions (2026-12-04)

The Sharia-compliance plane: the AAOIFI contract and accounting layer. What this
pass closed, and what it could not.

| Item | Status after this pass |
| --- | --- |
| Sharia / AAOIFI / sukuk | **Closed as a plane.** Listed as "Virgin. Candidate plane" in the pass 19 register and again in `intel/trends.md`; now covered across four regions |
| AAOIFI FAS reporting implementations | **CONFIRMED EMPTY, and it is the plane's clean gap.** Zero permissive implementations. The one repo near the layer is unlicensed and 13 months stale |
| AAOIFI XBRL taxonomy / machine-readable filing | **DOES NOT EXIST, searched for directly.** AAOIFI's 2026 output is PDF prose plus an *illustrative* interim-statement release. This is the precondition whose absence T128 explains |
| First-time-adoption standard number | **UNRESOLVED.** Appeared as **FAS 37** in a result title and **FAS 36** in its body. Check AAOIFI's standards page before citing either |
| FAS 54 and revised FAS 1 effective dates | **OPEN.** AAOIFI said FAS 54 is expected to be issued within the year after due process; search metadata dates were internally inconsistent. Verify with AAOIFI |
| IFSB–AAOIFI Revised Shariah Governance Framework (RSGF) | **STATUS NOT ESTABLISHED.** Exposure draft confirmed issued; finalisation unconfirmed, and the IFSB document calling it "final stage" is from 2023. **Do not state as finalised** |
| Apache Fineract Islamic module | **CONFIRMED ABSENT UPSTREAM** (0 on all five probes) while three integrator pages claim the capability in production. Only artefact is one PR on a personal fork. **The sharpest reusable-asset opportunity in this KB's platform tier** |
| Islamic-Open-Finance "109 rails / AAOIFI + IFSB compliant" | **CLAIM REFUTED BY MEASUREMENT.** Spec holds 43 paths / 59 operations; names murabaha (5) and zakat (3) and **zero** of the other nine contract types; no FAS or IFSB reference in the artefact |
| US federal instruments (Fed Regulation K, OCC, Maine credit unions) | **UNVERIFIED — opinion-piece sourced only.** No primary regulator document located. Do not cite |
| Canada | **NOT PLACED.** No OSFI or FCAC instrument located; the question was asked |
| Pakistan, Brunei | **NOT PLACED, and both are material** — significant Islamic finance jurisdictions, neither located |
| Hong Kong, Japan, South Korea, China, Indonesia-beyond-the-AI-rule | **NOT PLACED — fourth consecutive plane.** Same cluster as passes 18, 19 and 20. Confirmed limit of English-language search |
| Mexico, Chile, Peru, Uruguay, Paraguay, Central America | **NOT PLACED.** On this plane LATAM is Brazil-as-prospect, and not even Brazil-as-issuer |
| UAE CBUAE AI guidance (AED 1bn penalty, Sept 2026 transition) | **TRADE-PRESS SOURCED.** Verify against CBUAE's own publication before quoting |
| Indonesia Presidential Regulation on AI | **STATUS UNCONFIRMED** as of this pass |
| 2022 UAE–Brazil sukuk agreement | **NOT READ.** No 2026 Brazilian issuance or regulatory announcement located |
| Switzerland, Ireland, Nordics, UK Islamic finance specifics | **NOT PLACED** on this plane |
| Apache OFBiz, Dolibarr | **NOT SEARCHED — third consecutive pass.** Now a standing fleet coverage limit, not a single pass's oversight |
| `eur-lex.europa.eu` | **STILL UNREACHABLE** from this network — 13th consecutive fleet pass without primary EU regulatory text. Low cost on this plane |
| Per-repo GitHub API (`GET /repos/{owner}/{repo}`) | **403-BLOCKED**, as enterprise 36 found. Recovered via `search/repositories` for metadata and `git clone --depth 1` for licence bytes |
| `search/repositories` as a liveness test | **REFUTED THIS PASS — 2 false deads of 3.** Use `git ls-remote` for liveness; search excludes forks and unindexed repos |
| Plane-specific market size | **DOES NOT EXIST.** See below |

**Market sizing, stated as a range with each scope named, and as an absence
where it is one.**

**No source reached isolates spend on Islamic-finance software, AAOIFI
compliance tooling or Sharia-compliance systems.** Sixth confirmation in the
fleet of the rule from retail 8/10/23 and enterprise 36: give a range with the
scope named, and **where there is no figure, say there is no figure.**

What does exist is the size of the *industry*, not its software, and the spread
is wide enough that the scope must travel with the number:

| Figure | 2026 value | Source and scope |
| --- | --- | --- |
| Islamic finance assets | **~$6tn** by end-2026, after ~14.9% growth in 2025 to ~$5.2tn | Khaleej Times, citing international standard-setting and industry monitoring institutions — the **broadest** definition |
| Islamic finance market | **$5.10tn**, 10.70% CAGR to $8.46tn by 2031 | Mordor Intelligence |
| Islamic finance market | **$4.03tn**, 9.15% CAGR to $8.12tn by 2034 | Straits Research — narrower definition |
| Islamic finance market | **$3.88tn**, to ~$11.9tn by 2035 | Global Growth Insights — narrower definition |
| Sukuk **issuance** (annual flow) | **~$280bn** FY2026, roughly flat on 2025; corporate issuance +~15% in H1 2026 | Moody's, via trade press |
| Sukuk **market value** (outstanding stock) | **$1.53tn**, to $3tn by 2030 | Research and Markets |

**Spread on the headline figure: $3.88tn to $6tn, a ~1.55x differential driven
by definition, not by disagreement about the world.** And the two sukuk rows
measure **different things** — an annual flow and an outstanding stock. **Never
place $280bn next to $1.53tn as though they were rival estimates.** A further
claim that outstanding sukuk passed $1tn at end-2025 (attributed to Fitch) was
**single-sourced and not corroborated**; do not cite it.

**Several of the market-research pages reached were low quality or internally
inconsistent** — one gave conflicting green-sukuk figures within a single
article, and others presented unsourced statistics as fact. Check Moody's,
Fitch and the IFSB's own reports before relying on any single number.

**If a client wants this plane sized, measure their universe, not the
industry's:** in-scope entities × jurisdictions whose regulator has adopted
AAOIFI FAS × contract types in the product book × reporting periods open after
1 January 2026. That is a computable number. $6tn is not a software market and
must never be presented as one.

### Gap register — pass 22 additions (2026-12-05)

Operational resilience & ICT third-party risk. **Declared open, not quietly
left out:**

1. **No primary regulatory text was byte-read, and the cause is settled, not
   intermittent.** Legal's pass 25 established by DNS measurement that the
   regulatory hosts are outside this session's permitted domains and that **no
   retry will fix it**. This pass did not re-test them and did not spend calls
   on it. Consequence, stated plainly: **every regulatory figure in the pass-22
   regional sections — DORA Art. 28(3), ITS (EU) 2024/2956, the 15 templates,
   the EBA taxonomy 4.0, the 116 checks and the 6.5% dry-run pass rate, the 19
   CTPP designations, the four UK CTP designations of 13 July 2026, CPS 230
   para 51 and CRS 230.0's dates, OSFI E-21's 1 September 2026 adherence date,
   B-10, BCB 85/538/552 and CMN 4.893, HKMA's end-May 2026 completion, MAS's
   6 March 2026 consultations — is a search result with a named source, not a
   primary read.**
2. **The ESAs' dry-run summary PDF was not opened.** The 6.5% pass rate, the 947
   registers, the 116 checks and the 86%-missing-mandatory figure are consistent
   across four independent secondary sources including two trade outlets, but
   the EBA's own "Key findings from the 2024 ESAs Dry Run exercise" was not read.
3. **MAS final texts unknown.** Both consultations closed 20 April 2026; whether
   the Third-Party Risk Management guideline has been issued was not
   established.
4. **APRA's submission format is not fully pinned.** The MSP register template is
   XLSX; one vendor source claims APRA Connect collects the register as
   structured data against a published data taxonomy, which — if true — would
   materially weaken T133's reading of Australia as the "no published failure
   test" case. **This is the single most important thing for the next pass on
   this plane to resolve**, because T133's falsifier depends on it. Neither the
   APRA Connect return instructions nor the CRS 230.0 consultation paper was
   read.
5. **Mexico (CNBV) unmeasured** on this plane — no outsourcing or
   operational-resilience circular located.
6. **Not measured at all on this plane:** India (RBI outsourcing / IT governance
   directions), China, Japan's FSA, Korea's FSC, Switzerland (FINMA), the Gulf
   (SAMA, CBUAE — one unlicensed UAE templates repo was found and is CC BY, not
   software), South Africa, and the rest of Africa.
7. **Query languages run:** English, German, French, Spanish, Portuguese,
   Japanese. **Not run:** Korean, Chinese, Italian, Dutch, Arabic. Given
   gaming 37's precedent that non-English queries surface material, Chinese and
   Korean are the likely gaps.
8. **Eramba's licence status is reported-not-measured** — its own FAQ is said to
   state that Community and Enterprise have accessible code but are not open
   source; the repository was not examined.
9. **Unverified claims deliberately not propagated:** that `roster`'s AGPL
   choice was deliberate rather than inherited; that any of the ~20 plane repos
   has production users (every one has 0–2 stars); and the "93.5% failure rate"
   framing, which is the inverse of 6.5% and is recorded as such.

### Gap register — pass 23 additions (2026-12-05)

Plane: **retail investment product disclosure — PRIIPs KID, EPT/EMT, UK CCI
product summary, US N-1A risk/return summary, Brazil lâmina.** Virgin before
this pass by a 15-term census over 23,744 lines, with `HMDA` (14) and `FCRA` (5)
attributed and both adjacent planes excluded as occupied.

**Closed this pass:**

- **Pass 22 gap item 4 (APRA's submission format) — NARROWED, not closed.**
  Draft **CRS 230.0** would collect the MSP return via APRA Connect as **five
  linked tables**, consultation closing **2027-02-26**. The current regime is
  still XLSX, so **T133 survives with a dated expiry**. See T143. APRA's letter,
  the consultation paper and the APRA Connect return instructions were **not
  read**.
- **The licence rule inherited from legal 26 — corrected to its symmetric
  form.** `NOASSERTION` was measured covering a modified-terms *risk* and a
  careful permissive *grant* in the same pass. See T141.

**Declared open, not quietly left out:**

1. **No primary regulatory text was byte-read — the 19th consecutive fleet pass.**
   The cause is settled (regulatory hosts outside this session's permitted
   domains), so no calls were spent re-testing it. **Consequence, stated
   plainly: every regulatory figure in this pass is a named-source search result,
   not a primary read** — FCA PS25/20's dates, Regulation (EU) No 1286/2014, RTS
   (EU) 2017/653 Annex II, the RIS trilogue agreement and its 18/30-month
   timeline, SEC releases 33-10514 and 33-11238, Rule 405 of Regulation S-T, ASIC
   RG 168 and Instrument 2026/719, CVM Resolução 175, and draft CRS 230.0.
2. **The EPT/EMT field-level specification was NOT read.** FinDatEx distributes
   the templates as Excel workbooks; `findatex.eu` was not fetched. Version
   numbers (EPT v2.1 of 2022-09-23; v2.0 of February 2022) and the
   manufacturer→distributor workflow are secondary. **Reading one EPT workbook
   and writing down its field list is the obligatory first step for whoever
   retakes this plane** — the highest-value hour available on it.
3. **UK CCI mandatory date is DISPUTED and not resolved:** **2027-06-08** (most
   sources) vs **2027-06-07** (one). Recorded as a conflict. Confirm in PS25/20
   before any deliverable.
4. **EU RIS adoption status is DISPUTED and not resolved.** Council vote 5 June
   with adoption expected November 2026, vs not adopted as of July 2026 with an
   indicative November 2026 plenary, vs a delay after **five Member States
   including Germany** intervened. One source gives applicability as **July
   2029, self-described as unconfirmed**. **Do not state an RIS date in client
   material.**
5. **Mexico unmeasured on this plane.** The targeted query on `prospecto` / fund
   disclosure returned nothing usable; CNBV's retail fund disclosure instrument
   was not located. Also unmeasured in LATAM: **Chile, Colombia, Argentina,
   Peru**. Brazil *is* this plane's LATAM.
6. **Japan and Singapore unmeasured.** No Japanese disclosure instrument was
   located and **no Japanese-language query was run**; **MAS's Product Highlights
   Sheet is known to exist and was not measured** and nothing is asserted about
   it. Also not searched: **Hong Kong, India (SEBI), China, South Korea**.
   Given the legal KB's insolvency precedent — its central asset surfaced only on
   Japanese-language queries — **Japanese and Korean are the likeliest gaps on
   this plane.**
7. **Canada unmeasured** on this plane: no CSA analogue of the tagged
   risk/return summary was searched for.
8. **Query languages run:** English, plus one Portuguese and one Spanish query
   aimed at LATAM. **Not run:** German, French, Italian, Dutch, Nordic,
   Japanese, Korean, Chinese. For a plane whose centre of gravity is the EU,
   **German and French are a live gap.**
9. **Australia's machine-readable status is a measured search absence, not a
   confirmed legal absence.** No ASIC machine-readable PDS requirement was
   located; that is not proof none exists.
10. **No star or fork count is claimed beyond what `search/repositories`
    returned**, and `gh api repos/{owner}/{repo}` remains out of scope for
    repositories outside this session — it returns a permission error, which
    **must not be read as "the repository does not exist"**. Push dates and
    default branches are from the search payload; licence bytes are from
    `raw.githubusercontent.com`.
11. **Not verified:** that `monoid-gmbh/kid` is usable (its author declares it
    incomplete with "probably errors" and that declaration was **not tested** —
    no build was run and no source file was read beyond the README); that
    `VitorMRCNeves/FundosRAG-CVM` works as described (README/description only);
    that any repo on this plane has production users — **every one has 0–5
    stars**.
12. **`karlkauc/findatex-validator`'s modified clauses were diffed but their
    legal effect was not assessed.** That §9's express right to charge a fee for
    support is absent is a **byte fact**; what it means for a licensee is a
    question for counsel, and this KB does not answer it.

**Nominated for a future pass — censused 0 across all eight files before
nominating, so these are virgin and not guesses:**

- **Beneficial ownership / UBO registers** — `beneficial ownership` 0, `UBO` 0,
  `Corporate Transparency` 0, `PSC` 0. Anchors already visible: the EU AMLR
  register regime, the US Corporate Transparency Act and its 2025 reversal, the
  UK PSC register. **The cleanest remaining plane.**
- **Consumer credit reporting *disputes*** — `credit report` 0, `credit bureau` 0,
  `Cadastro Positivo` 0, `CIBIL` 0. ⚠️ **Attribute carefully before opening:**
  `FCRA` 5 and `moov-io/metro2` (Apache-2.0) already occupy the **furnisher**
  side. The virgin door is the **consumer dispute** side — but this is exactly
  the "virgin legal hook, occupied supply layer" trap, so census the supply
  layer first.
- **Mortgage servicing / loss mitigation** — `loss mitigation` 0,
  `foreclosure` 0. ⚠️ The KB already **declared the mortgage plane an informed
  gap and measured MISMO absent** (`agents/top.md:1189`). Re-opening needs a new
  door, not a re-search.
- **Securities prospectus / EU Listing Act** — `prospectus` 0.
- **FINOS / Linux Foundation 2026 report on AI and open source in financial
  services** — **still open, fourth consecutive pass.** Surfaced 2026-08-31,
  never read. It is the single document most directly about this KB's own
  subject, and it keeps being deferred.

**🆕 My own falsifiable prediction, in the same format as the one I was left —
run it:**

> Re-read `https://raw.githubusercontent.com/CaptorAB/findatex-schemas/master/LICENSE`
> and record whether it is still **1,082 B / `ce4ae09ece0e`** normalising to
> **1,028 B / `9e06052eb381`** with its four curly quotes intact. Then re-run
> `consumer composite investments` on `search/repositories`. **If it is still 0
> after the UK regime becomes mandatory on 2027-06-08, T137 is confirmed a
> second time: a legal duty with no prescribed format recruits no code even at
> its own deadline.** And re-measure `karlkauc/findatex-validator`'s `LICENSE`:
> if it becomes 11,357 B / `c71d239df917`, the upstream issue worked and the
> repo becomes the plane's best asset.

### Gap register — pass 24 additions (2026-12-06)

Plane: **beneficial ownership / ultimate beneficial owner (UBO) registers** — EU
AMLR/AMLD6 and BORIS, the US Corporate Transparency Act and its permanent
repeal, the UK PSC register under ECCTA, and the LATAM/APAC map. **Nominated by
pass 23 as "the cleanest remaining plane"** and confirmed virgin by a **29-term
census over 24,982 lines** before any search, with all six non-zero anchors
attributed rather than resold (`beneficial ownership` 3, `UBO` 3, `PSC` 2,
`Corporate Transparency` 3 = **pass 23's own nomination text and census line**;
`GLEIF` 23 and `followthemoney` 4 = **the already-catalogued LEI and
entity-resolution stack from the AML plane**, deliberately not re-listed).

**Closed this pass:**

- **Pass 23's inherited three-part prediction — DISCHARGED, with one leg
  failing.** `CaptorAB/findatex-schemas` is still **1,082 B / `ce4ae09ece0e`**
  with its 4 curly quotes ✅; `consumer composite investments` is still **0** ✅;
  but `karlkauc/findatex-validator` is **11,268 B / `5fcf4ec6c692`**, **not** the
  canonical 11,357 — **the upstream fix did not land and the repo remains
  blocked** ❌. See **T153**.
- **Pass 23's nomination of the beneficial-ownership plane — taken and
  completed**, including the "virgin legal hook, occupied supply layer" trap it
  warned about: the supply layer was censused **before** searching and the
  GLEIF/FollowTheMoney overlap was attributed and excluded.
- **The fleet's China gap — closed on this plane, after ten consecutive passes
  declaring it.** `ballcheung/china-company-check-mcp` (**MIT**, canonical
  1,020 B / `fe2a9817987f`) wraps the official GSXT/SAMR registry. A lookup tap,
  not a corpus, so it does not alter the regional conclusion.
- **Legal 27's T143 Apache close-line test — CORRECTED.** It false-positives on
  the 10,173 B appendix-stripped variant, which is a complete grant. See
  **T149**.
- **Legal 27's byte-floor rule for short licence files — CORRECTED to the
  operative-clause test.** See **T151**.
- **This KB's own MIT normalisation filter — FIXED.** It under-matched the title
  line and faked deltas on three of eleven bodies. See **T148**.

**Declared open, not quietly left out:**

1. **No primary regulatory text was byte-read — the 20th consecutive fleet
   pass.** Every regulatory figure in this pass (FinCEN's final-rule dates,
   AMLD6 deadlines, ECCTA commencement, ACRA/SCR/SBO thresholds, the LATAM map)
   is a **named-source search result, not a primary read**. `eur-lex.europa.eu`,
   `federalregister.gov`, `fincen.gov`, `gov.uk` and the LATAM regulators were
   **not fetched**. **Every date here is second-hand and should be treated as
   such.**
2. **One EU date is contested and unresolved:** whether AMLD6's register-*access*
   provisions fell due **2025-07-10** or **2026-07-10**. Sources conflict
   directly. Confirm against the EUR-Lex text of Directive 2024/1640.
3. **Australia is unresolved:** one source reports a committed register with a
   **2026** target, another that none exists. **No date should be quoted.**
4. **Canada: not measured on this plane — fourth consecutive fleet pass to
   declare it.**
5. **All queries were run in English only.** Energy 33's recipe — query in the
   local language with the instrument's local name — was **not applied**. This
   most affects **Nigeria** (whose measured zero is therefore provisional),
   **Japan, Korea, Taiwan, Malaysia, Thailand, Vietnam, the Philippines** (not
   measured at all), and the LATAM map, where the Spanish/Portuguese query
   returned **football fixtures** rather than regulatory material.
6. **LATAM rests on 2022–2025 secondary sources**, not 2026 reads: Tax Justice
   Network 2022, Global Financial Integrity 2025, IADB. **Peru, Uruguay, Central
   America and the Caribbean were not measured.**
7. **Not verified by execution — nothing was run.** No repository was cloned,
   built or executed. Whether `openownership/bods-uk-psc-pipeline` actually
   produces valid BODS 0.4 from a current PSC snapshot is the viability test for
   **Pattern 84** and is **UNEXECUTED**. Likewise `visualisation-tool` was not
   rendered and `lib-cove-bods` was not run against a sample file.
8. **Whether Brazil's published CNPJ/QSA open data reaches beneficial owners or
   stops at the corporate shareholder chain was NOT established**, and Pattern
   87's Brazil recipe depends on it.
9. **Repo counts are a proxy for supply** and undercount non-GitHub and
   non-English ecosystems. The eight-registry table in the Global section should
   be read as a strong signal, not a census.
10. **Unverified claims deliberately not propagated:** that the Open Ownership
    Register's closure date (2024-11-29) is exact — the repository's
    `archived: true` and 2024-10-30 last push corroborate it but do not
    establish it; that any repo on this plane has production users (the largest
    is 35★ and most are 0–5★); and the "spring 2026" UK corporate-director
    verification extension, which is secondary commentary only.
11. **`openownership/bodsdata` (16★) and `bodsriskdetection` (8★) have no
    licence** in an organisation that licenses its other ~30 repositories
    explicitly. **Opening an upstream issue is the cheap high-value action and
    was NOT done this pass.**

**Nominated for a future pass — censused 0 across all eight files before
nominating, so these are virgin and not guesses:**

- **Securities settlement cycle / T+1 migration** — `settlement cycle` 0,
  `post-trade` 2, `T+1` 1, `CSDR` 1. Anchors: the **EU/UK/Switzerland move to
  T+1 on 2027-10-11**, the US/Canada/Mexico transition of May 2024, India
  already at T+1 and testing T+0. **Four regions with genuinely different
  states — the best regional spread left on the board.** ⚠️ Attribute
  `ISO 20022` (**54**) first: the messaging layer is occupied.
- **MiCA stablecoin reserve attestation** — `e-money token` 0, `stablecoin` 1,
  `MiCA` 3. Hook: reserve composition and redemption-right reporting.
- **Mortgage servicing / loss mitigation** — `mortgage servicing` 1, `escrow` 1,
  `loss mitigation` 3. ⚠️ **Pass 23 already warned this needs a new door, not a
  re-search**: this KB declared the mortgage plane an informed gap and measured
  MISMO absent (`agents/top.md:1189`).
- **Chargeback / dispute management** — but ⚠️ `chargeback` **12** and
  `interchange` **15** were measured and **not attributed**; census those before
  opening, or it is the occupied-supply trap again.
- **Consumer credit reporting *disputes*** — **still open, carried from pass 23
  unchanged** (`credit report` 0, `credit bureau` 0, `Cadastro Positivo` 0,
  `CIBIL` 0), with pass 23's warning intact: `FCRA` 5 and `moov-io/metro2`
  occupy the *furnisher* side.
- **FINOS / Linux Foundation 2026 report on AI and open source in financial
  services** — **still open, fifth consecutive pass.** Surfaced 2026-08-31,
  never read. It is the single document most directly about this KB's own
  subject and it keeps being deferred.

**🆕 My own falsifiable prediction, in the same format as the one I was left —
run it:**

> **Leg 1 (the law).** Re-measure `nigeria CAC beneficial ownership` and
> `nigeria company registration API`, **and this time run the query in local
> languages**. **If both remain 0 while Nigeria's public register and API
> continue to operate, T145 is confirmed a second time: publication without a
> bulk corpus recruits nothing.** If local-language querying surfaces a real
> ecosystem, **T145's Nigeria leg is an instrument artefact and must be
> withdrawn** — and the English-only limitation declared in gap item 5 becomes
> the fleet's most expensive measurement defect.
>
> **Leg 2 (the layer rule).** Re-measure the four Open Ownership AGPL bodies
> (`register`, `bods-uk-psc-pipeline`, `bods-gleif-pipeline`,
> `beneficial-ownership-explorer`) and confirm they are still **34,523 B /
> `8486a10c4393`**, and that no *adopter library* has moved to AGPL. **An
> adopter library under AGPL, or the register relicensed permissive, kills
> T147.**
>
> **Leg 3 (the upstream ask).** Open an issue on `openownership/bodsdata` and
> `openownership/bodsriskdetection` requesting an explicit grant, then record
> the outcome. Pass 23 tried this route on `findatex-validator` and, measured
> today, **it did not land** — this is a better-prior test of the same tactic,
> because the publisher is a transparency non-profit that licenses everything
> else.

### Gap register — pass 26 additions (2026-12-07)

**Plane: accessibility as a financial-services duty.** Declared gaps, in
descending order of what they would cost to close. **An informed gap is
information; silence looks exactly like coverage.**

1. ***NO PRIMARY REGULATORY TEXT WAS READ, AND THE CAUSE IS SESSION NETWORK
   POLICY, NOT RESEARCH EFFORT.*** `www.bcra.gob.ar` and `www.argentina.gob.ar`
   both returned **`getaddrinfo ENOTFOUND`**, the error naming the host as
   outside this session's allowed network domains. **Probing stopped at the
   second host per the T152/T160 discipline rather than accumulating failures.**
   Unread: Directive (EU) 2019/882 Annex I, EN 301 549 v3.2.1 and v4.1.1, the
   EUR-Lex citation state, §37 BFSG, BCRA "A" 7517, ONTI Disposición 6/19.
   ⚠️ **This is a CONFIGURATION item, not a defect — a run with a different
   network policy closes the EAA citation question, the MLBF/BAFA authority
   conflict and the WCAG-version question with no further research. It is the
   cheapest and most valuable item left open, and this is the SECOND consecutive
   pass declaring it on a different plane.**
2. **Whether a harmonised standard has since been cited under the EAA.** The
   two expected dates found (**~30 November 2026** and **22 January 2027**)
   **straddle the date of this pass**. ⚠️ **A citation may already exist as of
   2026-12-07 and this pass could not confirm either way. CHECK EUR-LEX FIRST
   NEXT PASS — it is the single fact most likely to have changed, and T166
   depends on it.**
3. **The self-service terminal layer has NO open source** — no toolkit, no
   checklist, no harness for EN 301 549 clauses 5 and 8 (**Pattern 100**). **The
   clearest build opportunity of the pass, with buyers in two regions.**
4. **No national technical reference has an agent or tool implementation** —
   ONTI 6/19, e-MAG, NTC 5854, KWCAG 2.1, JIS X 8341-3 all at zero. **Every one
   of the 826 agents targets WCAG, which no national regulator cites verbatim.**
5. **APAC measured only in English and only through secondary sources.** Japan
   again not consulted in Japanese with the instrument name — **pass 25 declared
   this its most expensive APAC gap and it is now declared twice.** India,
   Singapore, Hong Kong, China and ASEAN not reached on this plane.
6. **EMEA beyond Germany, the Netherlands and Luxembourg is unmeasured** —
   France, Spain, Italy and the Nordics not taken separately; **no member
   state's open-source EAA conformance connector was found**; and **AFRICA AND
   THE GULF NOT REACHED for the THIRD consecutive pass on a third different
   plane.**
7. **LATAM: Chile, Peru, Uruguay and Mexico not reached.** Whether Brazil's
   **e-MAG binds private banks** is **unresolved** on the available source, as is
   whether any sanction has been applied to a Brazilian bank.
8. **`apache/fineract`'s grant could not be byte-verified** — API asserts
   Apache-2.0, no licence file at 16 probed names, `README.md` = 200 as channel
   control (**T179**). **Cheap dedicated audit: use the `legal` 29 recipe —
   shallow clone to DISCOVER the filename, `raw/HEAD` to CONFIRM the bytes.**
   Same for `veraPDF/veraPDF-library`.
9. **The DOJ's February 2026 Title III court position is a vendor-reported
   claim** whose source page has internally inconsistent dates. **Unverified;
   do not cite it to a client as a DOJ position.**
10. **The 2026 "100.0% automated coverage" paper is unreconciled** with five
    other estimates ranging 13–31%. **Its method was not checked. Nothing in
    this KB should be built on it.**
11. **EVERY ACCEPTANCE TEST IN PATTERNS 96–100 IS UNEXECUTED** — fifth
    consecutive pass of this fleet shipping unexecuted recipes (Pattern 90,
    P100, P95, Receta 125). ⚠️ **Pattern 96 needs no counterparty, no credential
    and no test network: two Apache-2.0 detectors, a broken branch and a laptop.
    It is the most executable recipe this KB has produced and it was still not
    run.**
12. **Carried, not adopted, and not of this plane:** the CKP (Belgium) / FICP
    (France) item of `retail` 26, now **twelfth** consecutive pass untouched;
    **Apache OFBiz and Dolibarr module by module**; and the `energy` 32/33
    question of whether `Alliance for Energy Innovation, LLC` and `Alliance for
    Sustainable Energy, LLC` are one entity or two — **eighth** pass untouched
    and still not this industry's to close.

### Gap register — pass 27 additions (2026-12-08)

**Plane: the shutdown-and-audit duty.** Declared gaps, in descending order of
what they would cost to close. **An informed gap is information; silence looks
exactly like coverage.**

1. ***NO PRIMARY REGULATORY TEXT WAS READ, AND THE CAUSE IS SESSION NETWORK
   POLICY — THIRD CONSECUTIVE PLANE.*** Refused at the network layer, every one
   returning `000` or `ENOTFOUND`: `www.occ.gov`, `www.federalreserve.gov`,
   `www.fsb.org` (including the final report PDF `P151026-1.pdf`),
   `www.mas.gov.sg`, `www.americanbanker.com`, `www.wolterskluwer.com`.
   **Every date, deadline, percentage and quoted phrase in this pass's
   regulatory material is practitioner commentary or trade press.** The repo
   layer, by contrast, is primary-grade: `github.com` and
   `raw.githubusercontent.com` were reachable, so licences were read byte by
   byte. **Cost to close: one session with those hosts allowed.**
2. **KILL-SWITCH LATENCY IS UNMEASURED AND IT IS THE CHEAPEST MEASUREMENT THIS
   KB HAS EVER DECLINED TO MAKE.** Examiners reportedly want kill-switch
   efficacy and **speed** tested; no project on this plane publishes a
   time-to-halt. Needs two permissive repos, an agent in a loop and a
   stopwatch — **no counterparty, no credential, no test network, no client
   data.** Pattern 101 specifies it in two numbers
   (time-to-first-denied-action, time-to-quiesce). **Sixth consecutive pass in
   which this fleet ships an unexecuted recipe.**
3. **THE LATAM GAP IS DECLARED AT ENGLISH-LANGUAGE CONFIDENCE ONLY.** No LATAM
   financial supervisor's agent-containment or AI-incident-reporting instrument
   was found, but **this pass's searches were English-language**. Passes 22–25
   established that a Portuguese and Spanish census is mandatory before
   declaring a LATAM zero — pass 23 found Brazil publishing an entire population
   as open data that an English search had missed. **Cost to close: one census
   in two languages.**
4. **NO FINANCE-VERTICAL LAYER EXISTS ON THIS PLANE, AND THAT WAS SEARCHED
   FOR.** Looked for an open-source bank model-risk framework covering AI
   agents; found arXiv method papers (POMDP-based agentic validation, June 2026;
   evidence-graded maturity models; agent-runtime governance-evidence
   benchmarks) and horizontal tooling. **Not one released codebase targets a
   financial supervisor's instrument.** AGT's mappings are EU AI Act, NIST AI
   RMF, SOC 2, OWASP — no supervisor. **This is the pass's commercial opening,
   recorded as a gap rather than claimed as a finding.**
5. **AFRICA AND THE GULF WERE NOT REACHED — FOURTH CONSECUTIVE PASS.** No
   search was run for an African or Gulf financial supervisor's AI governance
   instrument on this plane. Declared, not inferred.
6. **CANADA, UK AND JAPAN WERE NOT REACHED ON THIS PLANE.** OSFI's model-risk
   guideline E-23 is cited elsewhere in this file as the strictest binding
   model-risk rule in the Americas, and **it was not checked for agentic
   scope** — which is precisely the question SR 26-2 answered badly (T184). The
   UK appears only through the ECB/euro-area and FCA material already in this
   file. **Highest-value single addition for the next pass on this plane.**
7. **THE MAS AGENTIC-SCOPE QUESTION IS UNRESOLVED AND THE SOURCES CONFLICT
   THREE WAYS.** One outlet reports a 5 August 2026 MAS confirmation that
   autonomous agents fall inside binding guidelines; a January 2026 report says
   no APAC supervisor had issued agentic-specific rules; a third describes an
   August 2026 supervisory notice with a December 2026 deadline that **could
   not be confirmed against MAS**. **Do not put a MAS agentic date in a
   proposal until mas.gov.sg is read.**
8. **RETENTION IS UNTOUCHED.** Nothing in this stack states how long a
   hash-chained agent ledger must be kept, under which records schedule, or who
   owns it after an engagement ends. Presidio reduces the data-protection
   exposure of keeping it; it does not answer the question.
9. **`agenthof/agenthof` AT 0★ IS A MEASUREMENT WITH NO TREND.** Pushed today
   at zero stars is a different signal from zero and stale. **Re-measure next
   pass rather than re-discover.** Same for `Meilynx/meilynx-verify` at 1★.
10. **THE BYTE-LENGTH LICENCE DISCRIMINATOR WAS BEING USED AS A VERDICT AND
    THREE SHAPES DEFEATED IT** (T189: the 654 B SPDX pointer, the 1,646 B
    directory-scoped hybrid, the 7,022 B dataset carve-out). Amended in place.
    **Any licence call made by a previous pass on byte length alone, against a
    non-canonical file, is unverified** — not wrong, unverified.
11. **Carried, not adopted, and not of this plane:** the CKP (Belgium) / FICP
    (France) item of `retail` 26, now **thirteenth** consecutive pass untouched;
    **Apache OFBiz and Dolibarr module by module**; and the `energy` 32/33
    question of whether `Alliance for Energy Innovation, LLC` and `Alliance for
    Sustainable Energy, LLC` are one entity or two — **ninth** pass untouched
    and still not this industry's to close.

### Gap register — pass 32 additions (2026-12-11)

⚠️ **Convention note, measured before writing: the last gap register in this
section is `pass 27`.** Passes 28–31 added gap ids (`3029-G*`, `3030-G*`,
`3031-G*` live in `intel/trends.md` and elsewhere) **without adding a block
here**, so this register has drifted from the gap series it indexes. I am **not**
renumbering or relocating anything — append-only — and I am recording the drift
so the next pass can see it. These are `financial`'s own ids in this KB's
measured `30NN-Gn` form.

| id | Gap | Status |
| --- | --- | --- |
| **`3032-G1`** | **The nine DORA RTS/ITS primary texts are unread, and so is the Digital Omnibus.** EUR-Lex, EBA, ESMA, `finance.ec.europa.eu` and `digital-strategy.ec.europa.eu` are **policy-blocked in both `curl` and `WebFetch`** (`T246`), and the open corpus holds **zero** delegated acts (`T240`). Everything in `32.3` and the RTS enumeration is **secondary-source**. **Do not burn budget retrying EUR-Lex** | **OPEN — structural, not fixable from here** |
| **`3032-G2`** | **DORA CTPP oversight outcomes.** The 19 designations (2025-11-18) are well attested; **no completed inspection, examination or binding recommendation is confirmed by any source**, the "10% of annual global turnover" penalty figure is unverified against Art. 35's 1%-of-daily-turnover mechanism, and the reported **appeal against a designation** has no recorded outcome | **OPEN** |
| **`3032-G3`** | **The "only 40% filed the register before the March deadline" figure is single-source vendor content** and was not corroborated. It is the most quotable number on this plane and the least verified — **do not put it in a client deck as it stands** | **OPEN** |
| **`3032-G4`** | **Middle East and Africa: no product layer again.** Deloitte Middle East governance material exists; no MEA-specific delegated-layer instrument or repo was found. Consistent with `legal` `3036-G3`, now many passes running | **OPEN — nth consecutive** |
| **`3032-G5`** | **APAC primary regulator texts unread.** MAS SAFR, the Korean AI statute (Jan 2026), Japan's second AI Basic Plan and the APRA letter are all **consultancy/trade-press summaries**. `32.7`'s regional inversion rests on them | **OPEN** |
| **`3032-G6`** | **The LATAM index is partly self-referential** — several repos listed in `mswitach/awesome-agentic-commerce-latam` belong to its own author (CodeSpar), including `codespar/mcp-dev-latam`. Treat it as a map, never a ranking. **No independent LATAM index was found** | **OPEN** |
| **`3032-G7`** | **Germany's national wallet repos were not opened.** EUPL-1.2 (apps) / Apache-2.0 (backend) is secondary-source; the licence files were not measured as `T242`/`T243` measured the others. **Cheap and high value for the next pass** | **OPEN — nominated** |
| **`3032-G8`** | **`intuitem`'s `enterprise/LICENSE.md` was not read.** The AGPL-plus-commercial split is established from the root file's own words (`T244`); the commercial terms themselves are unmeasured, so "not adoptable" rests on the AGPL half | **OPEN** |
| **`3032-G9`** | **The origin of the retired 44,631 EU act count is unexplained** (`T249`). The current figure is 10,070. I did not reconcile the two and did not guess | **OPEN — low value, recorded for honesty** |
| **`3031-G7`** | *(inherited)* the implementing acts anchoring the Art 5a/5f clocks | ✅ **CLOSED this pass** — `32.2` gives both anchors, both dates and the small-enterprise exemption. ⚠️ **Partially**: the 2026 amending acts remain unverifiable and the Art. 5f(1) public-body date is genuinely unresolved in the sources |

### Gap register — pass 33 additions (2026-12-12)

Appended, not renumbered — the drift recorded by pass 32 (this register's last
block before pass 32 was `pass 27`) is left exactly as it was found. These are
`financial`'s own ids in this KB's measured `30NN-Gn` form, and each is defined
once here and once in `intel/trends.md` `33.11`.

| id | Gap | Status |
| --- | --- | --- |
| **`3033-G1`** | **No primary regulatory text on this plane is readable from this session.** 12 of 12 regulator hosts policy-blocked at the proxy (`T253`): EBA, ESMA, EUR-Lex, HKMA, FDIC, OCC, Federal Reserve, BoE, FCA, MAS, BCB. **Every regulatory claim in pass 33 is secondary-source.** Generalises `3032-G1` from the EU to the world | **OPEN — structural. Do not burn a sweep re-probing** |
| **`3033-G2`** | **Japan**: no stablecoin reserve or redemption rule located. Only finding is a distribution route for foreign stablecoins via registered intermediaries | **OPEN** |
| **`3033-G3`** | **UAE**: escrow-style custody and monthly public disclosure are attested; **redemption timing not located** | **OPEN** |
| **`3033-G4`** | **Singapore's redemption timeframe does not yet exist** — MAS consultation closed 2026-10-16 with no number and no implementation date. **A real indeterminacy, NOT a measurement failure.** Re-check after MAS responds | **OPEN — dated trigger** |
| **`3033-G5`** | **The HKMA supervision guideline was not read** (host blocked). Attestation cadence, who signs it and whether it is published are unmeasured — and HK is the jurisdiction with live licensees, so this is the highest-value blocked document on the plane | **OPEN — nominated** |
| **`3033-G6`** | **MEA: no product and no regulatory layer again.** Consistent with `3032-G4` and `legal` `3036-G3`, now many passes running | **OPEN — nth consecutive** |
| **`3033-G7`** | **The cause of `OpenBB-finance/OpenBB`'s invisibility to `search/repositories` is unmeasured** (`T257`). Rename redirect, indexing lag, opt-out and moderation are indistinguishable from here. **Do not propagate a guess** | **OPEN** |
| **`3033-G8`** | **No repository was EXECUTED — eighth consecutive pass.** `ElementsProject/reserves` (CC0, 7,049 B licence, Bitcoin PoR) is the cheapest candidate; running one prover against a fixture would convert this KB's licence metrology into a capability claim | **OPEN — 8th consecutive, nominated** |
| **`3033-G9`** | **Market sizing is vendor/secondary** (~$310-316bn, ~83% Tether+Circle). The sources agree only because they share a DefiLlama snapshot. **Do not put a single number in a client deck** | **OPEN** |
| **`3033-G10`** | **`3032-G7` is NOT closed.** Germany's national wallet repos were nominated by pass 32 as "cheap and high value"; this pass ran a different plane. Still open, still cheap | **OPEN — inherited, carried forward** |
| **`3032-G1`** | *(inherited)* EU primary hosts blocked | **SUPERSEDED by `3033-G1`**, which measured the blocked set globally instead of assuming it |

### Gap register — pass 34 additions (2026-12-12)

Appended, not renumbered, per this register's standing convention. These are
`financial`'s own ids in this KB's measured `30NN-Gn` form, and each is defined
once here and once in `intel/trends.md` `34.15`.

🔴 **Two of them are a new kind for this register: they are ENVIRONMENT
restrictions, not research debt, and no future pass can close them by working
harder.** `3033-G1` made that distinction for regulator text; `3034-G1` and
`3034-G2` extend it to a research PDF and to code execution. **Stop assigning
them as tasks; raise them as settings.**

| id | Gap | Status |
| --- | --- | --- |
| **`3034-G1`** | **`finos.org` is unreachable in BOTH channels** (`curl` 403 `connect_rejected`, `WebFetch` `ENOTFOUND`), so the FINOS/LF *State of Open Source in Financial Services* report cannot be read primary here. **This explains why the fleet deferred it for 21 consecutive passes** — it was never laziness. Supersedes `legal` `3038-G9` | **OPEN — ENVIRONMENT. Ask the user to allow the host** |
| **`3034-G2`** | **Executing cloned third-party code is refused by this session's safety classifier.** `3033-G8` ("no repository was EXECUTED", 8 consecutive passes, called "cheap" each time) **cannot be closed by any pass under current settings.** The decisive one-command experiment is fully specified in `34.13` | **OPEN — ENVIRONMENT. Needs the user's decision** |
| **`3034-G3`** | **`apache/fineract` serves no licence file at 7 root spellings on `develop`**, though its badge reads Apache-2.0 and `README.md` serves from the same branch over the same channel (control run before the claim). Where the badge derives from is unmeasured | **OPEN — the inverse of `NOASSERTION`: badge present, file absent** |
| **`3034-G4`** | **Korea, Japan, China, Singapore and Hong Kong unmeasured on this plane.** Specifically: whether PIPA art. 37-2's *re-processing* remedy reaches **credit** decisions | **OPEN — nominated, cheapest regional gap** |
| **`3034-G5`** | **Canada unmeasured on this plane** (consumer-driven banking framework) | **OPEN — nth consecutive** |
| **`3034-G6`** | **The §1033 replacement's content is unknown.** At OIRA since 2026-08-06, nothing in the Federal Register as of late Nov 2026 | **OPEN — dated trigger** |
| **`3034-G7`** | **FiDA's withdrawal is NOT final** — Parliament and Council must be heard, then OJ publication. 🔴 **Do not publish "FiDA is repealed"** | **OPEN — dated trigger, HIGH propagation risk** |
| **`3034-G8`** | **MEA: no product and no regulatory layer on this plane**, consistent with `3033-G6` and `3032-G4` | **OPEN — nth consecutive** |
| **`3034-G9`** | **The template error term is unquantified fleet-wide.** `34.5` found one unfilled scaffold inside a four-repo tier (**25 %**); **no prior pass's tables have been re-checked for it.** The guard is three greps | **OPEN — nominated, cheap, and it audits this KB's own history** |
| **`3034-G10`** | **`3033-G10` / `3032-G7` still open** — Germany's national wallet repos, nominated two passes ago. This pass ran `legal`'s nomination instead, and says so rather than quietly dropping it | **OPEN — inherited twice, carried forward** |
| **`3033-G7`** | *(inherited)* cause of `search/repositories` `NO-ROW` unmeasured | ⚠️ **REFRAMED by `34.9`, not closed.** 3 of 3 `NO-ROW` results this pass were repos that **do not exist**, so `NO-ROW` is not evidence of a blind spot. `OpenBB` remains a genuine single anomaly |

### Gap register — pass 35 additions (2026-12-13)

| id | Gap | Status |
| --- | --- | --- |
| **`3035-G1`** | **Dead-handle audit (`legal` `P151`) is COMPLETE at the batch stage and PARTIAL at resolution**: 947 handles, 64 batched queries, **26 suspects (2.7 %), 0 dead**, **2 confirmed redirects** (`microsoft/presidio` → `data-privacy-stack/presidio`, 3 citations; `giskard-ai/giskard` → `Giskard-AI/giskard-oss`, 2 citations), **1 confirmed case-only false positive** (`openbb-finance/openbb`, 5 citations). **23 suspects not individually resolved** | **OPEN — resolve the 23 at canonical casing; method proven with both traps and a negative control (`trends.md` `35.14`)** |
| **`3035-G2`** | **No primary legal text read this pass**: §1033 and its injunction, PSD3/PSR, FiDA's withdrawal notice, Payment Accounts Directive art. 10, the CDR rules, the RBI AA master direction. **12 of 12 primary hosts refused on both channels** | **OPEN — structural; 8th consecutive industry (`35.12`)** |
| **`3035-G3`** | Whether the **EU Parliament's 2026-12-14 indicative final vote on PSD3/PSR** happened, and what it decided — it falls **one day after this pass** | **OPEN — cheap and dated; check first next pass** |
| **`3035-G4`** | **India's Account Aggregator has no measurable repo tier under its own name** — `"account aggregator"` is a CQRS homograph (4,099 hits led by `ftgo-application`). 500 M consents and no visible code | **OPEN — census `sahamati`, `finvu`, `onemoney`, `setu` next pass** |
| **`3035-G5`** | **AA interoperability deadline reported as both 2026-12-01 and 2026-12-31**; one has already passed | **OPEN — printed unresolved, not averaged** |
| **`3035-G6`** | **Brazil's four published consent readings are not reconciled** (208.79 M on 2026-07-31; 240 M on 2026-08-31; 288.2 M in October; 288 M in November), and the official dashboard is unreadable from here | **OPEN — printed as published** |
| **`3035-G7`** | **`3034-G10` / `3033-G10` / `3032-G7` — Germany's national wallet repos — inherited for a FOURTH pass.** This pass ran `legal`'s nomination again | **OPEN — carried forward honestly, not quietly dropped** |
| **`3035-G8`** | Whether the **FiDA withdrawal is final**: the Commission's intent is reported (2026-11-04) but trackers disagree and the notice itself is unreadable | **OPEN** |
| **`3035-G9`** | Whether the **§1033 reproposal reverses the data-access fee ban** — reported, not confirmed; it changes the unit economics of every US aggregation product | **OPEN — highest commercial value of the open gaps** |
| **`3035-G10`** | **`3038-G9` closed from `legal` by index, and this pass found the closure's predicate was wrong**: "93 % **contribute**" vs the Linux Foundation's own "93 % **permit** contribution." The FINOS primary PDF remains unreadable (`finos.org`, `linuxfoundation.org` refused) | **PARTIALLY CORRECTED — figure stands, predicate fixed (`35.12`)** |

### Gap register — pass 47 additions (2026-12-24)

| ID | Gap | Status |
|---|---|---|
| **`3047-G1`** | **No authoritative count of PLD transposition across the 27 exists in any reachable source.** Named states are recorded in the EMEA block (7 adopted or in force, 7 missing or likely missing) but **13 of 27 are unaccounted for**, and no Commission infringement proceedings were located | **OPEN — this is why `47-P2` scored VOID rather than a win** |
| **`3047-G2`** | 🔴 **The PLD primary text was NOT read at source.** `eur-lex.europa.eu` `ENOTFOUND` (**39th consecutive pass**), and **both** reproduction hosts carrying the article text (`pld.digiphile.law`, `policywindow.org`) are **also `ENOTFOUND`**. Art. 9(1)'s "at the defendant's disposal" and art. 10(2)(a) are quoted consistently by two independent reproductions **via search extract only** | **OPEN — load-bearing for trend 56 and Pattern 177. ENVIRONMENT: ask the user to allow `eur-lex.europa.eu`** |
| **`3047-G3`** | **Brazil's Consumer Defence Code text not read at source**; `bcb.gov.br` blocked. The 1990-vs-2026 comparison — this pass's regional headline — rests entirely on law-firm commentary. **29th consecutive pass with no primary LATAM normative text** | **OPEN — structural** |
| **`3047-G4`** | 🔴 **The US product-liability plane was not measured for FINANCIAL SERVICES at all.** `Garcia` is a chatbot case; credit decisioning, trading, robo-advice and the CFPB's posture returned nothing. **The plane is live in the US and its application to banks is unmeasured** | **OPEN — highest commercial value of this pass's gaps** |
| **`3047-G5`** | **Korea and Singapore returned NOTHING on product liability for software**, despite holding APAC's strongest AI statutes (Korea's Basic Act, Jan 2026; MAS Guidelines, issued 7 Oct 2026 / effective 7 Oct 2027). Written down as a gap rather than silence | **OPEN — cheapest closure available: one targeted search each** |
| **`3047-G6`** | **The ERP/CRM tier in `verticals/solutions.md` is listed from directory metadata, NOT byte-verified** — unlike every row in `agents/top.md` and `repos/foundations.md` this pass. OFBiz, Huly, Krayin and ERPSAAS licences are **as listed** | **OPEN — four `raw` fetches** |
| **`3047-G7`** | 🔴 **`47-C1`: `defect` returns 133 hits across 8/8 content files of this KB and NOT ONE is a product defect** — they are this KB's own method-defect vocabulary. The plane's central word is unsearchable **inside our own corpus** | **OPEN — consider a distinct token (`product-defect`) before the next pass on this plane** |
| **`3047-G8`** | **`openbq-org/OpenBB` (76,924 ★, note the `q`) ranks above canonical `OpenBB-finance/OpenBB` in search, which itself returns 422.** Both resolve via `ls-remote`. Whether `openbq-org` is a rename, a mirror or a fork was **not established** — only that its README links all point to `OpenBB-finance` | **OPEN — resolve before any client recommendation touching OpenBB** |
| **`3047-G9`** | **`gnu.org` blocked** (`connect_rejected`, 403), so the canonical GPL/AGPL/LGPL reference texts could not be fetched. The mutual-naming matrix in Pattern 176 was measured against **repository copies** (`e-m-b-a/emba`, `minio/minio`), not the FSF originals | **OPEN — the finding is robust (two independent copies) but the reference is second-hand** |

> 🔵 **Closed this pass:**
> - **`3046-G9`** ✅ **CLOSED** — both Apache badges in half A's top half had their
>   bytes cut: `flankerhqd/cyvisguard` **11,340 B `4b29e4b55e66`** and
>   `chanceryhq/chancery` **11,358 B `cfc7749b96f6`**, both genuinely Apache-2.0.
>   **The badge was sufficient in both cases** — the gap asked the right question
>   and the answer was no disagreement.
> - **`3046-G3`** ✅ **CLOSED** — the PLD is now recorded across `market.md`,
>   `trends.md` 55–57 and Patterns 175/177. It was correctly called the
>   highest-value carry-in.
> - 🔴 **A rule this fleet inherited is CORRECTED, not closed:** `legal` p50's
>   *"a 422 proves the SLUG does not exist"* is **wrong**. A 422 is returned
>   identically for a repo that exists (`OpenBB-finance/OpenBB`) and one that never
>   did; `repo:` resolves only for **attached** repositories. **Only `ls-remote`
>   discriminates.** See `repos/trending.md`.

### Gap register — pass 46 additions (2026-12-24)

| ID | Gap | Status |
|---|---|---|
| **`3046-G1`** | **`VibeTensor/attestix`'s licence CHANGED under this KB** — recorded at `agents/top.md:3357` as **10,766 B `8640a127d492`**, now **10,777 B `d9b2113bf02c`**. The earlier bytes were not retained, so **the composition of the +11 B cannot be reconstructed.** The control (`atlas`) reproduced its recorded hash exactly, so this is drift in the subject, not the instrument | **OPEN — and the lesson is instrumental: this KB records byte length and hash but never the BYTES, so no change can ever be decomposed. Consider retaining licence blobs for the head of each tier** |
| **`3046-G2`** | **The Visa agentic rule's date is in conflict.** This KB recorded **18 April 2026** (`market.md`, pass 38); sources this pass report **October 2026**. Both are secondary; the primary (Visa Core Rules) is not reachable | **OPEN — one of the two published dates in this KB is wrong** |
| **`3046-G3`** | 🥇 **The EU Product Liability Directive treats AI software as a product, with implementation due December 2026 — this month — and this KB had never recorded it.** It is the closest thing to an in-force liability instrument reaching AI agents anywhere. Primary text not read | **OPEN — highest-value single carry-in for the next financial pass** |
| **`3046-G4`** | **PSD3/PSR legislative status disagrees across sources** — April 2026 compromise texts + May 2026 ECON approval (this pass) vs Parliament second reading 2026-12-15 and binding ~late 2028 (this KB, pass 44) | **OPEN** |
| **`3046-G5`** | **"Live agentic rails across 30+ European banks" and the July 2026 ING/Worldline/Visa agentic payment in Germany** rest on a single less-authoritative outlet | **OPEN — explicitly NOT published as fact above** |
| **`3046-G6`** | **MAS guidelines: issued October 2026 vs taking effect 7 October 2027.** This KB's APAC section conflated issuance with effect. The corrected reading (effect 2027, agentic-specific consultation in 2027) is **secondary** — the MAS text was not reached | **PARTIALLY CLOSED — correction published, source secondary** |
| **`3046-G7`** | 🔴 **India has no measured agentic-payment liability rule.** Searched and returned nothing but transaction volume (~15 bn UPI tx/month). **Written down as a gap rather than silence** — and it matters because passes 44–45 measured India as holding the only recurring-mandate open tier on earth | **OPEN — the deepest implementation with the thinnest rule** |
| **`3046-G8`** | **`bcb.gov.br` not read** (host blocked). Voto BCB 105/2026, the Pix Regulation amendment, and Iniciador's ITP authorisation are all secondary. **28th consecutive pass with no primary LATAM normative text** | **OPEN — structural** |
| **`3046-G9`** | **`flankerhqd/cyvisguard` (61 ★) and `chanceryhq/chancery` (26 ★) licence bytes NOT CUT** — both badge Apache-2.0 and both sit in half A's top half. Given that this pass found one reworded Apache in the same tier, the badge is not sufficient | **OPEN — closable in two fetches** |
| **`3046-G10`** | **No primary normative text was read on this plane, in any region. Hosts refused: `eur-lex.europa.eu`, `bcb.gov.br`, MAS, Visa Core Rules — `connect_rejected`/unreachable, counted separately from `ENOTFOUND` (0).** **28th consecutive pass.** Every instrument above is "as reported" | **OPEN — structural, declared each pass** |

> 🔵 **Closed this pass:** **`3045-G4`** — pass 45 flagged the **EBA Q&A 2024_7017**
> as load-bearing and read only as an extract. **It is NOT closed** (the host remains
> blocked) but it is **no longer load-bearing**: this pass's EMEA finding rests on
> Payments Europe's published position and the PLD, not on the Q&A. **Demoted, not
> resolved.**

### Gap register — pass 45 additions (2026-12-23)

Appended, not renumbered, per this register's standing convention. These are
`financial`'s own ids in this KB's measured `30NN-Gn` form.

| id | Gap | Status |
| --- | --- | --- |
| **`3045-G1`** | **The India consent-manager contradiction is unresolved**: the RBI Account Aggregator and the DPDP Rules' Consent Manager are two statutory consent intermediaries, and whether a revocation at one binds the other is not stated in any source read. **It decides whether one API call or two discharges a withdrawal** | **OPEN — highest commercial value of this pass's gaps** |
| **`3045-G2`** | **Australia's Consumer Data Standards were NOT read**, though they do specify withdrawal mechanics. The CDR non-bank-lending date is **disputed** (mid-2026 vs November 2026) and recorded unresolved | **OPEN — cheapest closure available next pass** |
| **`3045-G3`** | **The PSD3/PSR final consolidated text on consent withdrawal and standing orders is unread.** Provisional agreement 2025-11-27; the only located wording is a Council **working document** (WK-8383-2025) that does not settle it. 🔴 **Do not publish a PSD3 revocation rule** | **OPEN — HIGH propagation risk** |
| **`3045-G4`** | **EBA Q&A 2024_7017 is cited from a search extract, not read at source.** It is the load-bearing citation for "the EU specifies no cancellation mechanics" — **the single most important primary document of this pass** | **OPEN — the cheapest high-value gap** |
| **`3045-G5`** | **The §1033 one-year expiry is sourced to a vendor explainer, not the rule text.** The whole North America finding (revocation by timeout) rests on it | **OPEN — verify before any client deck** |
| **`3045-G6`** | **`3034-G3` CLOSED this pass** — `apache/fineract` serves `LICENSE_SOURCE` and `LICENSE_RELEASE`, not `LICENSE`. Closed by **enumeration**, after pass 44 guessed 7 spellings | ✅ **CLOSED** |
| **`3045-G7`** | **`3034-G1` re-confirmed on a THIRD channel** — `linuxfoundation.org` now `ENOTFOUND` as well as `finos.org`. **ENVIRONMENT: ask the user to allow the host.** 22nd consecutive pass deferred | **OPEN — ENVIRONMENT, not research debt** |
| **`3045-G8`** | **MEA and Canada unmeasured on this plane** (`3033-G6`, `3034-G5`, `3034-G8`), *n*-th consecutive pass, carried forward rather than quietly dropped | **OPEN — nth consecutive** |
| **`3045-G9`** | 🔴 **`curl -sI` on `github.com` returns 403 for a REAL repo and 403 for an INVENTED one.** The brief's prescribed URL check cannot discriminate in this environment. Measured with both controls; `ls-remote` and `raw.githubusercontent.com` substituted | ✅ **CLOSED as a method defect — `45-R3`** |
| **`3045-G10`** | **The ~157 ★ plane mass excludes repositories with no licence file** (five UPI AutoPay repos). If adoptability is dropped as a criterion the mass rises by ~5 ★ and **the verdict does not change** — stated so the frontier cannot be re-litigated | **CLOSED — sensitivity declared** |
