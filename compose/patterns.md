---
industry: financial
region: Global
updated: 2026-12-24
---

# Composition Patterns — Financial Services

> Concrete recipes using only repos verified in this KB on 2026-11-09.
> Replaces the prior revision, whose single recipe read
> `### Receta 1: [Por definir]` with every field set to `—`.
>
> Licence rule applied throughout: the **base platform and every agent is
> MIT / Apache-2.0 / BSD**, so the client owns the result outright.


> ### ⚠️ Duplicate pattern IDs — documented, deliberately NOT renumbered
>
> **`Pattern 12`, `Pattern 13`, `Pattern 14` and `Pattern 15` each appear
> twice in this file.** An earlier pass restarted the sequence at 12 instead of
> continuing it, so there are two batches:
>
> - **First occupants** (lines ~553–697): back-office agent pilot,
>   bank-statement reconciliation, Verification of Payee, second-line
>   governance pack.
> - **Second occupants** (lines ~1945–2068): counterparty-emissions estimation
>   for EBA Pillar 3, physical-risk valuation on `physrisk`, Brazil GRSAC
>   open-data publisher, ESRS/CSRD filing validation.
>
> They are **not renumbered here**, because five existing cross-references
> already resolve to specific occupants and silently shifting the IDs would
> break them. Each reference is disambiguated by its own wording — resolved
> and recorded so nobody has to re-derive it:
>
> | Reference | Resolves to |
> |---|---|
> | `compose/patterns.md:638` — "Pattern 13 … close calendar / CCAF AI value" | **First** Pattern 13 (reconciliation) |
> | `compose/patterns.md:1989` — "Pattern 12" in the physrisk block | **Second** Pattern 12 (counterparty emissions) |
> | `compose/patterns.md:2050` — "Pattern 13's `physrisk` stack" | **Second** Pattern 13 (physical-risk valuation) |
> | `compose/patterns.md:2051` — "Pattern 12's extraction chain" | **Second** Pattern 12 (counterparty emissions) |
> | `intel/market.md:1338` — "Pattern 12" in the EBA Pillar 3 / emissions context | **Second** Pattern 12 (counterparty emissions) |
>
> `Pattern 24` is **not** a duplicate: it has three `addendum` headings
> (`## Pattern 24 addendum`, `addendum 2`, `addendum 3`) that a naive
> `grep -oE '^## Pattern [0-9]+'` truncates to look like repeats.
>
> **Numbering rule for future passes:** take the maximum with a *numeric*
> sort, never file order —
> `grep -oE '^## Pattern [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1`.
> A `tail -3` on file order reports 43 as the last heading only by accident of
> layout; pass 15 numbered 44–47 from the true maximum of 43.
---

## Pattern 1 — Agentic lending assistant on an open core

**Target:** microfinance and SME lenders. Strongest fit: **LATAM** (Fineract's
original microfinance heritage) and **APAC** (India, Southeast Asia).

**Stack**

| Layer | Component | License |
|---|---|---|
| System of record | https://github.com/apache/fineract | Apache-2.0 |
| Front end | https://github.com/openMF/web-app | MPL-2.0 |
| Ledger (high-throughput option) | https://github.com/tigerbeetle/tigerbeetle | Apache-2.0 |
| Agent runtime | https://github.com/AI4Finance-Foundation/FinRobot | Apache-2.0 |

**Wiring**

1. Stand up Fineract; **do not touch its schema**. Its REST API is the only
   integration surface — this is what keeps upgrades possible.
2. Wrap five Fineract endpoints as typed agent tools: `client.lookup`,
   `loan.application.create`, `loan.repaymentSchedule.get`,
   `account.statement.get`, `loan.arrears.list`.
3. Point FinRobot at those tools for the document-and-narrative work: income
   document extraction, affordability narrative, draft credit memo.
4. **Keep every write behind human approval.** `loan.application.create` is the
   only state-changing tool in the list and it submits for review — it does not
   decide.
5. Emit one audit record per agent action, keyed to the Fineract entity ID.

**Why the approval gate is not optional:** credit scoring is **EU AI Act Annex III
high-risk** from **2 Aug 2026**, the US **ECOA adverse-action reason duty
survives** the April 2026 Regulation B change, and **MAS's 7 Oct 2026
guidelines** expect human oversight. Every target region lands in the same place
by a different legal route.

**Effort:** Fineract deployment is the long pole, not the agent — budget most of
the time there and on the audit trail.

---

## Pattern 2 — EU AI Act conformity pack for an existing credit model

**Target:** **EMEA** only.

> **CORRECTED 2026-11-21.** This pattern previously opened "the sharpest
> time-boxed opportunity in this KB — the deadline is external and
> non-negotiable." **The deadline moved.** The Digital Omnibus, Regulation (EU)
> 2026/1744, deferred Annex III obligations (credit scoring included) to
> **2 December 2027**. The pattern is still valid and still sellable — but lead
> with the **recast Consumer Credit Directive, in application since 20 November
> 2026**, which is binding today, and with **DORA**, which never moved. Sell
> the AI Act part as a properly-scoped 12-month programme, not a scramble. See
> `intel/market.md` EMEA.

**Stack**

| Layer | Component | License |
|---|---|---|
| Model/portfolio analytics | https://github.com/goldmansachs/gs-quant | Apache-2.0 |
| Risk measures | https://github.com/dcajasn/Riskfolio-Lib | BSD-3-Clause |
| Pipeline-native modelling | https://github.com/skfolio/skfolio | BSD-3-Clause |
| Backtesting | https://github.com/stefan-jansen/zipline-reloaded | Apache-2.0 |

**Wiring**

1. Inventory the client's credit models against **Annex III** — creditworthiness
   assessment and credit scoring are named; life and health insurance
   underwriting are named. Fraud detection is *not* an Annex III item despite
   vendor claims, so do not scope it in by default.
2. Re-express each model in an sklearn pipeline via **skfolio** so that feature
   provenance is inspectable rather than asserted.
3. Generate the technical documentation set: intended purpose, risk
   classification, data governance, accuracy and robustness metrics,
   human-oversight design.
4. Add **DORA** artefacts in the same pass — the AI system is an ICT asset, so
   incident reporting and third-party-provider registers are in scope. Doing AI
   Act and DORA separately is duplicated work.
5. Add **GDPR Art. 22** handling for solely-automated decisions, and the recast
   **Consumer Credit Directive** path for automated creditworthiness — **in
   application since 20 Nov 2026, so this is the binding leg today**.
6. Use **AI Act Art. 9(10)** deliberately: it permits folding AI risk management
   into existing DORA ICT procedures, so the dossier should extend the client's
   DORA artefacts rather than sit beside them. Note also that the AI Act grants
   derogations where equivalent financial-services requirements already exist —
   scope the overlap before quoting the work.
7. Check **substantial modification** status for every model already on the
   market: post-Omnibus, legacy systems are caught only if substantially
   modified after the new dates. "Is this change substantial?" is a live
   advisory question and a cheap first engagement.

**Deliverable:** a conformity dossier, not a model. The engagement is
documentation and evidence generation — which is why it is sellable to clients
who will not buy an AI build.

---

## Pattern 3 — SAFR-aligned agentic payments control layer

**Target:** **APAC**, Singapore first. Singapore is the only jurisdiction with a
published AI-agent framework for finance (SAFR, July 2026).

**Stack**

| Layer | Component | License |
|---|---|---|
| Transaction store | https://github.com/tigerbeetle/tigerbeetle | Apache-2.0 |
| Multi-party settlement | https://github.com/hyperledger/fabric | Apache-2.0 |
| Agent orchestration | https://github.com/AI4Finance-Foundation/FinRobot | Apache-2.0 |

**Wiring**

1. TigerBeetle holds double-entry state; it is the thing an auditor reads.
2. Every agent-initiated transfer carries an **agent identity, a mandate
   reference and a spend limit** — these are the SAFR safeguards made concrete,
   and they are schema fields, not policy prose.
3. Mandates are enforced in the ledger layer, not in the prompt. An agent cannot
   exceed a limit it has no ability to write past.
4. Hyperledger Fabric only where participants are known and need shared state —
   trade finance, interbank settlement. Not for single-institution builds.

**Carry-forward:** build it once for MAS and it becomes the template for
jurisdictions still drafting. **NPCI has said it is still examining an AI-agent
framework**, and the UPI–PayNow linkage makes agent authorisation an open
question somebody will have to answer.

**Updated 2026-11-22 — the "mandate reference" in step 2 now has a protocol
behind it.** When this pattern was written, the mandate was a schema field with
no standard shape. AP2's signed Intent / Cart / Payment mandates are that shape,
and `decionis/agent-safe-pipeline` is an off-the-shelf enforcement point. Build
step 2 from **Pattern 11**, which carries the repos, the licences and the
measured caveat that AP2's repository has been cold since 2026-06-17.

---

## Pattern 4 — Cross-rail reconciliation agent (Pix ↔ Bre-B)

**Target:** **LATAM**. Addresses a named, verified gap: **Pix and Bre-B are not
interoperable** — payments cannot move between them.

**Stack**

| Layer | Component | License |
|---|---|---|
| Ledger | https://github.com/tigerbeetle/tigerbeetle | Apache-2.0 |
| Accounting app (if the client needs a UI) | https://github.com/frappe/erpnext | GPL-3.0 |
| Agent runtime | https://github.com/AI4Finance-Foundation/FinRobot | Apache-2.0 |

**Wiring**

1. Normalise both rails into one internal transfer representation in
   TigerBeetle. Scale context: **Pix did 3.09bn P2B transactions in March 2026
   alone**, so this is a throughput problem before it is an AI problem — which is
   the reason for TigerBeetle rather than a general-purpose database.
2. The agent's job is exception handling, not the happy path: match unmatched
   legs, propose a reconciliation entry, escalate what it cannot explain.
3. Attach Brazil's **Open Finance explainable-AI** requirement to every proposed
   match — the explanation is a deliverable, not a debug log.
4. **Licence note:** ERPNext is GPL-3.0. Fine for a self-hosted client
   deployment; a blocker if Globant intends to ship a proprietary derivative.
   Drop it and build the UI fresh if that is the case.

---

## Pattern 5 — Research and market-intelligence desk

**Target:** **North America** first — asset managers and the examiner-driven
explainability market.

**Stack**

| Layer | Component | License |
|---|---|---|
| Data access | https://github.com/OpenBB-finance/OpenBB | Apache-2.0 |
| Prototype price feed | https://github.com/ranaroussi/yfinance | Apache-2.0 |
| Indicators | https://github.com/TA-Lib/ta-lib-python | BSD-2-Clause |
| Pricing / curves | https://github.com/lballabio/QuantLib | BSD-3-Clause |
| Multi-agent debate | https://github.com/TauricResearch/TradingAgents | Apache-2.0 |
| Report generation | https://github.com/AI4Finance-Foundation/FinRobot | Apache-2.0 |

**Wiring**

1. OpenBB is the data layer — it is explicitly positioned for "analysts, quants
   and AI agents", so the tool surface already exists.
2. TradingAgents supplies the analyst/researcher/risk-manager debate structure.
   **Run it for the argument, not the trade.** It is a research simulation
   framework; nothing here is authorised to move money.
3. FinRobot turns the debate transcript into a cited research note.
4. **Replace yfinance before production.** It is a Yahoo scraper, not a licensed
   data source — fine for the prototype, a compliance and continuity problem
   live.

**Why North America:** federal model-risk guidance **excludes** generative and
agentic AI from scope as of April 2026, so there is no model-risk ceiling here —
and no safe harbour either. The sellable artefact is the defensible reasoning
trail an examiner will ask for.

---

---

## Pattern 6 — Permissive AML triage that can be tested before it is trusted

**Target:** all regions; **LATAM first** (account-takeover reportedly +324% in
early 2026 in Mexico), then **EMEA** where DORA makes the audit trail mandatory.
**Premise superseded 2026-11-22 — read Pattern 10 first.** This pattern was
built for the gap this KB had verified open by function: no permissive,
maintained AML platform. **Tazama is that platform**, it is Apache-2.0, and
Pattern 10 is the version of this build that uses it. What survives here and is
inherited by Pattern 10 is the method — synthetic topology before agent, rules
and agent strictly separated, every claim anchored to a ledger entry. Use this
pattern unchanged only where the client refuses a 57-star dependency and wants
the triage layer without a platform underneath it.

**Stack**

| Layer | Component | License |
|---|---|---|
| Synthetic test data | https://github.com/SantanderAI/gen-fraud-graph | Apache-2.0 |
| Ledger of record | https://github.com/formancehq/ledger | MIT |
| High-throughput txn store | https://github.com/tigerbeetle/tigerbeetle | Apache-2.0 |
| Agent value benchmark | https://github.com/kingdee/lingee-bench | Apache-2.0 |
| Reference design only (do not ship) | https://github.com/jube-home/aml-fraud-transaction-monitoring | **AGPL-3.0** |

**Wiring**

1. **Generate the graph before writing the agent.** `gen-fraud-graph` produces
   synthetic fraud *topology*, not just rows — mule networks, layering chains,
   shared-device clusters. This is the step every AML engagement stalls on,
   because real customer data cannot leave the bank and row-level fakes do not
   contain the structure fraud actually has.
2. **Keep rules and agent strictly separate.** Deterministic rules raise the
   alert; the agent only *investigates* it — gathers the counterparty history,
   the device overlap, the prior dispositions, and writes a cited case file. A
   human decides. This split is what makes the output defensible, and it is
   also the design the only permissive demos in this space converged on
   independently.
3. **Anchor every claim in the case file to a ledger entry id.** Formance or
   TigerBeetle holds the entry; the agent cites it. An assertion with no entry
   id behind it does not go in the file.
4. **Read `jube-home` for the domain model, do not deploy it.** It is AGPL-3.0,
   so hosting it for a client triggers source obligations — but it is the only
   maintained open AML platform, and its feature and outcome modelling is worth
   a day of reading before designing your own.
5. **Benchmark the thing honestly.** Run `lingee-bench` to answer the question
   the client will actually ask — does the agent deliver business value — rather
   than demoing a happy path.

**Deliverable:** an alert-triage agent with a synthetic-data test harness that
exists before the agent does. **Sales framing:** the testability *is* the
product. Any vendor can show an AML demo; almost none can show you the
synthetic adversarial graph they tested it against.

---

## Pattern 7 — EMEA open-banking agent, developed without a bank sponsor

**Target:** **EMEA**. Solves the problem that kills most PSD2 prototypes: you
cannot get a bank sandbox credential until you have something to show, and you
cannot build something to show without a sandbox.

**Stack**

| Layer | Component | License |
|---|---|---|
| PSD2 bank emulator | https://github.com/adorsys/XS2A-Sandbox | **AGPL-3.0** (test rig only) |
| Account read over MCP | https://github.com/noskillish/bankmcp | MIT |
| Alternative MCP server | https://github.com/open-banking-io/mcp-server | MIT |
| Personal-finance agent | https://github.com/machulav/accountant24 | Apache-2.0 |
| Ledger | https://github.com/formancehq/ledger | MIT |

**Wiring**

1. **Stand up XS2A-Sandbox as the bank.** It emulates a PSD2 bank on the Berlin
   Group **NextGenPSD2** standard — the actual EMEA interface specification, not
   a mock of one. AGPL-3.0 is near-zero risk here because **you never ship the
   sandbox**: it is your test double, and the obligation attaches to
   distribution, not to running it on a laptop.
2. **Point an MIT MCP server at it.** BankMCP (327 stars) is the more proven;
   `open-banking-io/mcp-server` (0 stars, MIT verified at 1,072 B) is the
   alternative if you want the open-banking.io API shape. Both are **read-only
   by design**, which matches what a bank will approve first.
3. **Keep the agent on the read path for the whole first phase.** Balances,
   transactions, categorisation, cash-flow questions. `accountant24` is a
   working Apache-2.0 reference for the agent side and runs against local
   models, which matters for a client that will not send statements to a hosted
   API.
4. **Mirror into Formance** so the agent reasons over your own normalised
   ledger rather than re-querying the bank for every question — and so you have
   a per-decision audit trail that satisfies DORA.
5. **Only then seek a real credential.** You arrive with a working read-only
   agent and a DORA-shaped audit trail, which is a completely different
   conversation from arriving with a slide.

**Deliverable:** a working EMEA open-banking agent built entirely on public
code. **Caveat to state up front:** payment *initiation* is not covered by any
permissive asset in this KB; it is a deliberate product choice across the space,
so plan that phase as custom work against a specific bank's API.

---

## Pattern 8 — LATAM Pix-native agent grounded on the central bank's own spec

**Target:** **LATAM** (Brazil). Uses the strongest official-source asset set in
this entire KB — Brazil is better tooled at the regulator level than EMEA is.

**Stack**

| Layer | Component | License |
|---|---|---|
| Authoritative API contract | https://github.com/bacen/pix-api | badge-declared Apache-2.0, **no LICENSE file** |
| Open Finance consent + Pix initiation | https://github.com/OpenFin8/openfin8-br | Apache-2.0 (verified 12,066 B) |
| Pix market analytics | https://github.com/StrategicProjects/pixbr | MIT |
| Regulatory corpus index | https://github.com/ciro-maciel/awesome-open-finance-brasil | CC0-1.0 |
| Ledger | https://github.com/formancehq/ledger | MIT |

**Wiring**

1. **Generate, do not vendor.** Fetch `openapi.yaml` (release 2.11.0-rc1) from
   BCB at build time and generate a typed client plus agent tool definitions
   from it. Do **not** copy the file into a client repository as Apache-licensed
   code: the grant is a shields.io badge in `readme.md`, not a filed licence.
   The generated client is your own work and carries your own licence. This one
   decision is the difference between a clean deliverable and an unanswerable
   question in a client's legal review.
2. **Take consent handling from OpenFin8:BR.** It implements Open Finance
   consent resources, Pix initiation and **Pix Automático** on the **FAPI-BR**
   security profile. At 0 stars it is a reference implementation, not a
   dependency — read it, then implement consent yourself against the spec.
3. **Satisfy the BCB's actual expectation, which is explainability on credit
   *and fraud* decisions.** Every agent decision needs a written reason, a
   documented human-oversight point and a monitoring record. This is more
   concrete than most of what EMEA requires today, and Brazil has no AI statute
   — it comes from supervision.
4. **Use `pixbr` for the market layer**, not the transaction layer: it reads the
   BCB Pix **Open Data** API into pandas, which is how you size a market or
   benchmark a client against the rail.
5. **Reconcile in Formance**, and if the engagement spans Colombia, see
   Pattern 4 — **Pix and Bre-B are not interoperable** and that gap is the build.

**Deliverable:** a Pix-native agent whose every API claim traces to the central
bank's own published contract. **Sales framing:** "grounded on BACEN's spec, not
on our interpretation of it" is a claim very few integrators can make, and it is
verifiable by the client in about two minutes.

---

## Pattern 9 — Licence-hygiene gate (copy this to every industry KB)

**Target:** every region, every industry. **Costs zero network calls per repo
beyond one HEAD request each**, and it catches the failure mode that cost this
KB a real asset for twelve days.

**The failure it prevents.** This KB declared "no permissive ledger library
exists" as a *genuine gap* for twelve days. `formancehq/ledger` had been MIT the
whole time; the prior pass probed a `github.com/.../blob/main/LICENSE` web path,
which this proxy answers 403/404 regardless of truth, and honestly reported it
could not verify. The gap was an artefact of the probe. In the other direction,
`virattt/dexter` (27,975 stars) is recorded in older rotation notes as plain
"MIT" when no LICENSE file was ever filed. **Both errors are invisible without
a byte-level check.**

**The gate**

```bash
#!/usr/bin/env bash
# For every github.com/<owner>/<repo> URL in the KB, verify the licence by bytes.
# Classifies into: VERIFIED | DECLARED-NOT-FILED | ABSENT | BLIND
grep -rhoE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' . --include='*.md' \
  | sed 's|github\.com/||' | sort -u | while read -r slug; do
  # control first: if no known file resolves, the probe is BLIND, not the file absent
  ctl=0
  for c in README.md readme.md Readme.md README.rst package.json pyproject.toml; do
    [ "$(curl -s -o /dev/null -w '%{http_code}' \
        "https://raw.githubusercontent.com/$slug/HEAD/$c")" = 200 ] && { ctl=1; break; }
  done
  found=""
  # case variants matter: raw.githubusercontent.com IS case-sensitive
  for p in LICENSE LICENSE.md LICENSE.txt License License.md license license.md \
           LICENCE COPYING NOTICE; do
    code=$(curl -s -o /tmp/lic -w '%{http_code}' \
      "https://raw.githubusercontent.com/$slug/HEAD/$p")
    [ "$code" = 200 ] && { found="$p $(wc -c </tmp/lic)B"; break; }
  done
  if   [ -n "$found" ];  then echo "VERIFIED            $slug  $found"
  elif [ "$ctl" = 0 ];   then echo "BLIND               $slug  (no control file resolved)"
  else echo "ABSENT-OR-DECLARED  $slug  (no LICENSE file; check README/badge)"
  fi
done
```

**Byte bands for classifying what you find** — these let you spot a composite
licence without reading 11,000 lines:

| Licence | Canonical bytes | Reading |
|---|---|---|
| MIT | ~1,050–1,100 | Above the band = extra terms appended |
| Apache-2.0 | ~11,347 | Slightly above = copyright preamble (benign). Far above = composite, read it |
| BSD-3-Clause | ~1,500 | — |
| AGPL-3.0 | ~34,500 | — |
| GPL-3.0 | ~35,000 | — |
| Far below a band | — | A **pointer** to a licence, not the licence; read it |

**Rules the gate enforces**

1. `ABSENT-OR-DECLARED` is **not** a reason to drop a row. Check the README and
   any badge, then record it as **declared-but-not-filed** — a third category,
   neither safe nor unusable. `agents/top.md` has the table.
2. `BLIND` is never evidence of anything. Fix the probe and re-run.
3. Never discard on SPDX `NOASSERTION`. It resolved to genuine Apache-2.0 in
   2 of 2 cases opened this pass.
4. Never discard on a `search/repositories` miss — that channel returns false
   negatives on live repos (measured on OpenBB, FinAegis and zipline-reloaded).
   Existence is `git ls-remote`, and nothing else.

**Deliverable, for a client rather than for the KB:** this same gate run across
a client's dependency tree is a licence-provenance audit with byte-level
evidence per component. For any EMEA client it drops straight into the DORA
third-party register, which has to be produced anyway.

---

## Pattern 10 — Real-time financial crime stack on Tazama, with the agent outside the decision path

**Target:** all regions; strongest where a **national switch, a PSP or a
central bank** is the client — LATAM and Africa for Mojaloop-shaped rails, EMEA
where DORA makes the per-decision audit trail mandatory.

**This supersedes the premise of Pattern 6, not its method.** Pattern 6 was
built for a world with no permissive AML platform. That platform exists
(`verticals/solutions.md`), so the synthetic-data discipline and the
rules/agent separation below are inherited from Pattern 6 and the AGPL
workaround is dropped.

**Stack**

| Layer | Component | License |
|---|---|---|
| Transaction monitoring core | https://github.com/tazama-lf/tms-service | Apache-2.0 (SPDX header + `package.json`; no LICENSE file) |
| Routing | https://github.com/tazama-lf/event-director | Apache-2.0, same form |
| Rules as deployable units | https://github.com/tazama-lf/rule-901, https://github.com/tazama-lf/rule-902 | Apache-2.0 |
| Typology scoring | https://github.com/tazama-lf/typology-processor | Apache-2.0, same form |
| Rule authoring + simulation | https://github.com/tazama-lf/rule-studio, https://github.com/tazama-lf/simulation-service | Apache-2.0 |
| Investigation workflow | https://github.com/tazama-lf/case-management-system | Apache-2.0 |
| Sanctions / watchlist screening | https://github.com/moov-io/watchman | Apache-2.0 |
| Synthetic fraud topology | https://github.com/SantanderAI/gen-fraud-graph | Apache-2.0 |
| Payment switch (optional) | https://github.com/mojaloop/central-ledger via https://github.com/tazama-lf/payment-platform-adapter | Apache-2.0 by reference |
| Deployment | https://github.com/tazama-lf/tazama-stack (Compose), https://github.com/tazama-lf/tazama-helm (K8s) | Apache-2.0 |

**Wiring**

1. **Stand the platform up before writing a line of AI.** `tazama-stack` gives
   you the whole pipeline on Compose; `tazama-helm` is the same for a cluster.
   A demo that monitors real traffic shapes beats a slide about one.
2. **Screen the parties, score the transaction.** `watchman` answers "is this
   counterparty on a list" over HTTP with fuzzy matching; Tazama answers "is
   this transaction behaviour a known typology". They are different questions
   and a client will ask for both; nobody should build either.
3. **Give the agent the two jobs that are safe.** (a) **Rule drafting:** the
   agent proposes a new rule repository from an investigator's description of a
   pattern, `simulation-service` replays it against historical traffic, a human
   merges it. (b) **Case assembly:** the agent writes the case file in
   `case-management-system` — counterparty history, device overlap, prior
   dispositions, every claim carrying the transaction id it came from. **The
   agent never participates in the live scoring decision.**
4. **Test on topology, not rows.** Keep Pattern 6's rule: generate the mule
   networks and layering chains with `gen-fraud-graph` first. Tazama's
   typologies are structural, so row-level fakes will not exercise them.
5. **Hand counsel the licence note, unprompted.** Three runtime repos carry no
   LICENSE file and are Apache-2.0 by SPDX header and `package.json`. Say so
   before the client's lawyer finds it; `verticals/solutions.md` has the
   measurement to attach.

**Deliverable:** a running, permissively-licensed financial-crime platform with
an agent that drafts rules and assembles cases and touches no live decision.
**Sales framing:** the audit evidence is structural. Every rule is a versioned
repository with a history and a simulation record — that is what a supervisor
asks for, and it is almost impossible to retrofit onto a monolithic engine.
**Open risk to state up front:** Tazama's busiest repo has 57 stars. The
licence question is settled; the adoption question is the client's call.

---

## Pattern 11 — Agent-initiated payment with an approval rail that can be audited

**Target:** **LATAM first** — agent-initiated payments are reported live with
17 banks and processors since March 2026, and the region has already settled on
per-payment human confirmation. Then **APAC** (MAS SAFR is the published
framework this maps onto) and **Canada** (OSFI's July 2026 bulletin asks for
approval checkpoints before high-impact actions in so many words).

**Stack**

| Layer | Component | License |
|---|---|---|
| Authorisation model | https://github.com/google-agentic-commerce/AP2 | Apache-2.0 — **spec only, repo cold since 2026-06-17** |
| Settlement | https://github.com/x402-foundation/x402 | Apache-2.0 |
| Agent-to-agent payment bridge | https://github.com/google-agentic-commerce/a2a-x402 | Apache-2.0 |
| Enforcement point | https://github.com/decionis/agent-safe-pipeline | Apache-2.0 |
| Ledger of record | https://github.com/formancehq/ledger or https://github.com/blnkfinance/blnk | MIT / Apache-2.0 |
| US rail formats, if ACH is in scope | https://github.com/moov-io/ach, https://github.com/moov-io/fed | Apache-2.0 |
| Screening before release | https://github.com/moov-io/watchman | Apache-2.0 |

**Wiring**

1. **Model the authority, then stop using AP2's code.** Implement the three
   mandates — Intent ("the user wants a flight under 400 USD"), Cart ("this
   flight, this price"), Payment ("release these funds") — as signed artefacts.
   AP2 is the right shape and the wrong maintenance profile; take the shape.
2. **Put the gateway in front of every action, not every payment.**
   `agent-safe-pipeline` authorises *actions*. Payments are the obvious ones;
   the dangerous ones are the quiet steps before — changing a payee, widening a
   limit, resolving an ambiguous merchant.
3. **Make the human confirmation a protocol step, not a UI afterthought.** This
   is what Iniciador, Bipa and Fintoc do and it is the only configuration a
   LATAM bank has already approved. Confirmation happens in the customer's own
   banking app or by biometrics, and the mandate records which human released
   which cart at what time.
4. **Assume the mandate can be sound and the reasoning poisoned.** The
   published red-team result on AP2 is that signing preserves execution
   correctness while prompt injection manipulates the pre-signature reasoning.
   So the mandate must be rendered back to the human in **their** words at
   confirmation time — amount, payee, purpose — never as a hash or an opaque
   token. The signature proves what was authorised; the render is what makes
   the authorisation informed.
5. **Settle, then screen, then post.** `watchman` before release;
   `formance`/`blnk` as the entry of record; the mandate id on the ledger entry.

**Deliverable:** an agent that can assemble and submit a payment it cannot
release on its own, with a per-payment record linking human, mandate, screening
result and ledger entry. **Sales framing:** this is the ~2% question with a
defensible answer. The BoE/FCA measured ~2% of firms running agents with broad
autonomy; this pattern sells the 98% configuration as an engineering deliverable
instead of a limitation.

---

## Pattern 12 — Back-office agent pilot, lifted from a reference implementation

**Target:** all regions. This is the pattern that matches where the money
actually is — four of the top five financial-services AI use cases are
back-office (`intel/market.md`), and 57% of banking executives expect agents
embedded in risk, compliance, audit, fraud and transaction monitoring within
three years.

**Stack**

| Layer | Component | License |
|---|---|---|
| Workflow decomposition + prompts | https://github.com/anthropics/financial-services | Apache-2.0 |
| System of record | https://github.com/apache/fineract | Apache-2.0 |
| Ledger for reconciliation targets | https://github.com/formancehq/ledger | MIT |
| Enforcement point for write actions | https://github.com/decionis/agent-safe-pipeline | Apache-2.0 |
| Honest evaluation | https://github.com/kingdee/lingee-bench | Apache-2.0 |

**Wiring**

1. **Start from GL Reconciler and Month-End Closer, not from a chatbot.** Those
   two agents in the reference repo describe a break-finding and root-cause
   workflow and an accruals/roll-forward/variance-commentary workflow. The
   decomposition is the valuable part and it is Apache-2.0.
2. **Re-implement against the client's stack and the client's model provider.**
   The repo is a Claude-specific distribution; the *workflow* is portable and
   the licence permits taking it. MAS's third-party accountability expectation
   makes provider substitutability an architectural requirement anyway
   (`intel/market.md`, APAC), so do not hard-wire one vendor at the bottom.
3. **Point the agent at Fineract's REST API, never at its schema.** Same rule
   as Pattern 1: stay out of the core's tables so upgrades remain possible.
4. **Stage every output for sign-off.** The reference repo states its agents
   draft work product and do not post to a ledger or approve onboarding — the
   same boundary `verticals/solutions.md` recommends, reached independently.
   Keep it, and enforce it with the gateway rather than with a prompt.
5. **Measure value, not fluency.** `lingee-bench` asks whether the agent
   delivered business value. A reconciliation agent's metric is breaks closed
   per hour with a correct root cause, not tokens produced.

**Deliverable:** a month-end or reconciliation agent running against a real
ledger, with a measured before/after on close time. **Sales framing:** the
workflow map came from people who sell into these desks, the licence lets the
client own the implementation outright, and the first deliverable is a number
the CFO already tracks.

---

## Pattern 13 — Bank-statement reconciliation agent that only shows you the exceptions

**For:** any corporate or mid-market client whose finance team reconciles bank
statements to a ledger by hand. This is the single most common instance of the
back-office work CCAF measures at four of the top five AI use cases, and it was
the largest hole in this KB before pass 4.

**The architectural rule, inherited from the legal KB and unchanged here:**
`MODELS READ, RULES DECIDE`. A statement file either parses or it does not; two
amounts either tie or they do not. **Nothing deterministic goes to a model.**

| Layer | Component | License |
|---|---|---|
| Ingest, any format | https://github.com/sebastienrousseau/bankstatementparser | Apache-2.0 OR MIT |
| Same, as agent tooling | https://github.com/sebastienrousseau/bankstatementparser-mcp | Apache-2.0 |
| EMEA statement formats | https://github.com/viafintech/camt_parser, https://github.com/wolph/mt940 | MIT, BSD-3-Clause |
| US formats | https://github.com/ministryofjustice/bai2, https://github.com/moov-io/ach | MIT, Apache-2.0 |
| LATAM returns | https://github.com/openboleto/OpenCnabPHP | MIT |
| Ledger of record | https://github.com/formancehq/ledger or https://github.com/blnkfinance/blnk | MIT, Apache-2.0 |
| Triage design to copy | https://github.com/FoundrySoftHQ/agent-for-accounting | MIT |

**Wiring:**

1. **Parse deterministically.** The statement goes through the parser for its
   format. A file that fails to parse is an **operational incident**, not an
   agent prompt — route it to a person with the parser's own error.
2. **Match deterministically.** Exact matches on amount + date + reference
   clear without a model ever seeing them. In most books this is the large
   majority of lines, and every one of them is free.
3. **The agent sees only the residue** — the lines that did not match — through
   the MCP server, as structured transactions. Its job is to *propose* a
   match or an explanation, each one citing the statement line id and the
   ledger entry id.
4. **A verifier drops any proposal whose cited ids do not resolve.** Same
   mechanism as Pattern 6 and the legal KB's P29.
5. **A human accepts or rejects.** Nothing posts to the ledger unattended.

**Why it sells:** the baseline already exists in the client's close calendar —
unmatched-line count, touch rate, days-to-close. Pattern 13 is the direct answer
to the CCAF finding that **76% of large institutions cannot measure AI value**.

**Honest limitation:** `billing-lint`'s README finding from the legal KB applies
here verbatim — **batch LLM review is inconsistent**: the same defect gets
flagged on line 3 and missed on line 47, and two runs over one extract
disagree. In reconciliation that inconsistency is money. It is the reason steps
1 and 2 are not negotiable.

---

## Pattern 14 — Verification of Payee: a mandated obligation with no incumbent

**For:** any euro-area PSP, and the clearest greenfield opening this KB has
measured in EMEA.

**The demand is legal, dated and in force.** VoP has been mandatory for
euro-area payment service providers since **9 October 2025** under the Instant
Payments Regulation, on standard and instant transfers, with the result returned
within **five seconds**. The supply, measured: **two repositories worldwide,
both zero stars.**

| Layer | Component | License |
|---|---|---|
| Scheme-aligned matcher to start from | https://github.com/softvasco/payee-match | MIT (1,068 B) |
| Second reference implementation | https://github.com/untitledfinancial/dpx-compliance-public | BSD-3-Clause |
| Name-matching engine (reuse, do not rebuild) | https://github.com/moov-io/watchman | Apache-2.0 |
| Scoring API | https://github.com/apognu/motiva | MIT |
| Recall measurement | https://github.com/Divine16/Sanctions-screening-benchmark | MIT |
| Initiation files | https://github.com/sebastienrousseau/pain001, https://github.com/inisos/bank4j | Apache-2.0, MIT |

**Wiring:**

1. **Do not build a name matcher.** `moov-io/watchman` already does fuzzy name
   matching at production quality for sanctions screening; VoP is the same
   primitive against a different list. Reuse the engine, swap the corpus.
2. **Make the outcome explainable by construction.** The EPC scheme needs
   match / close-match / no-match, and a close match must be presentable to a
   payer in the time they are staring at a confirmation screen.
   `payee-match` is built around exactly this and is the reason to start there
   rather than from scratch.
3. **Budget the five seconds explicitly**, end to end, and test it as a hard
   gate in CI. The latency budget is the requirement most likely to fail late.
4. **Measure recall before anyone asks.** Adapt the sanctions benchmark's
   method — transliteration, spelling and ordering variants — to payee names.
   **A match engine without a published recall figure cannot clear a second-line
   risk review**, and this is the cheapest part of the whole build.
5. **Keep the model out of the decision.** It drafts the explanation shown to
   the payer; deterministic scoring decides the outcome.

**Where the care is needed:** the non-euro-area extension date is **contested
in the sources** — the ECB gives 9 July 2027 for VoP in non-euro Member States,
KPMG writes 1 January 2027 for the EEA. Cite the regulation text or the national
supervisor, not a consultancy page, and note §17: **a date is not a durable
fact.** The euro-area obligation, already in force, is the leg that does not
move.

---

## Pattern 15 — Governance pack a bank's second line will actually accept

**For:** the review that decides whether anything else in this file ships. Four
passes of this KB catalogued what to build with and nothing about what gets
approved.

| Layer | Component | License |
|---|---|---|
| Control catalogue | https://github.com/finos/ai-governance-framework | **CC-BY-4.0** |
| Catalogue, queryable by the agent | https://github.com/finos/aigf-mcp-server | Apache-2.0 |
| Reference architectures | https://github.com/finos/ai-reference-architecture-library | Apache-2.0 |
| Licence provenance evidence | Pattern 9 in this file | — |
| Honest evaluation | https://github.com/Divine16/Sanctions-screening-benchmark, https://github.com/kingdee/lingee-bench | MIT, Apache-2.0 |

**Wiring:**

1. **Start from the FINOS catalogue, not from your own control list.** Its
   authority is that **Citigroup, Morgan Stanley and Bank of America** back the
   Common Controls work — the client's competitors wrote it. This is the same
   dynamic the legal KB found with Singapore MinLaw's guidance: the short,
   peer-authored, sector-specific document becomes the buying criterion.
2. **Serve it through `aigf-mcp-server`** so the controls are queryable during
   design and review, by the agent under review. "Show me the control that
   applies to this component" becomes a tool call rather than a meeting.
3. **Consolidate, do not duplicate.** EU AI Act Article 9(10) lets AI risk
   management fold into existing **DORA** ICT processes. Map once, cite twice;
   quoting the same obligation as two separate work packages is how a proposal
   loses credibility with a second line that knows its own regime.
4. **Attach licence provenance.** Pattern 9's byte-evidence audit drops
   straight into the DORA third-party register the client must produce anyway —
   and after this pass it must also resolve **seven** tiers of licence evidence,
   including `NOASSERTION` rows like `quickfix-j/quickfixj`, whose
   advertising clause creates a documentation deliverable nobody budgets for.
5. **Attach a measured recall or accuracy figure.** See §16: the institutions
   themselves say they cannot measure value. Arriving with the measurement is
   the differentiator.

**Two things to state plainly to the client, because they will find out
anyway:** `ai-governance-framework` is **CC-BY-4.0, a content licence** — you
adopt and attribute a document, you do not import a dependency. And **FINOS
publishes a framework, not a certification**; no supervisor has endorsed it. Its
value is as a defensible starting point in a space where **SR 26-2 and OCC
Bulletin 2026-13 leave agentic AI outside model-risk guidance entirely**, so
there is no examiner playbook to inherit and the first credible framework sets
the de facto standard.

---

## Cross-pattern rules

1. **Never let an agent hold write access to the ledger.** Patterns 1, 3 and 4
   all route writes through a gate; in Pattern 3 the limit is enforced in the
   schema.
2. **Do not build on an archived repo.** `maybe-finance/maybe` (54.2k stars,
   archived 2025-07-27), `google/tf-quant-finance` (archived) and
   `quantopian/zipline` (stalled) are the traps — all three look strong by star
   count. See `repos/foundations.md`.
3. **Generic frameworks go underneath, not in the catalogue.** LangChain,
   LangGraph, CrewAI, AutoGen and Pydantic AI (all MIT) are legitimate
   orchestration choices under any pattern above — they are simply not financial
   agents, and `agents/top.md` says why.
4. **Pitch the back office.** Four of the top five financial-services AI use
   cases are back-office. Patterns 2 and 4 are back-office by construction and
   are the easier sells.
5. **~~Resolve `formancehq/ledger`'s license~~ — RESOLVED 2026-11-21: it is
   MIT** (1,083 B, canonical, identical on HEAD/main/master; 1,482 stars, pushed
   2026-11-21). It is now cleared for use in any pattern and is used in P8
   below. The prior block was a measurement artefact — a `github.com/.../blob/...`
   probe, which this proxy answers 403/404 regardless of truth.
6. **Verify a licence by reading its bytes, never by trusting the badge or the
   classifier.** Two of the biggest assets in this space declare a permissive
   licence in prose and ship no LICENSE file (`virattt/dexter` 27,975 stars;
   `bacen/pix-api` 3,010 stars), while SPDX `NOASSERTION` meant genuine
   Apache-2.0 in 2 of 2 cases opened. P9 below makes this a CI gate.
7. **Prefer `pushed_at` over stars when choosing a component.** Stars pick
   archived repos; `pushed_at` does not. Four archived-or-stalled traps are
   named in rule 2 and in `repos/foundations.md`. Added 2026-11-22: this now
   cuts against a *protocol* as well — `google-agentic-commerce/AP2` has 3,283
   stars and no push since 2026-06-17, while `x402-foundation/x402` has 6,820
   and was pushed this week.
8. **Take the shape from the spec, the code from whatever is maintained.**
   Patterns 3, 11 and 12 all do this: AP2's mandate model without AP2's SDK,
   `anthropics/financial-services`' workflow decomposition re-implemented
   against the client's own provider, FinAegis's tool model implemented against
   Fineract's API. Permissive licences are what make this legitimate — it is
   lifting a design, not a dependency.
9. **The agent proposes; a human releases.** A supervisor (OSFI, July 2026), a
   central bank (ECB FSR, November 2026), a survey (BoE/FCA: ~2% of firms run
   agents with broad autonomy) and a live market (Iniciador, Bipa, Fintoc
   requiring per-payment confirmation) converge on this independently. Every
   pattern in this file that writes anything puts an enforcement point in the
   path — not a prompt instruction, an enforcement point.
10. **Before believing a gap, re-run the query in the practitioners' own
    words.** The AML gap in this KB survived three passes because the searches
    said "AML" and "transaction monitoring" while the platform says "financial
    crime risk management". The agentic-payment tier was missing because the
    discovery metric said "finance AI agent". Both gaps closed on vocabulary,
    not on effort. A gap that has survived three passes is evidence about the
    query.
11. **A repository's death is not a category's death.** Pass 3 measured
    `moov-io/iso20022` as archived — correctly — and concluded "do not start an
    ISO 20022 build here". Fourteen permissive, maintained message-layer
    repositories say otherwise, including a direct replacement
    (`prowide/prowide-iso20022`, Apache-2.0, 240 stars). The archived repo is a
    fact about a repo. **Generalising it took one sentence and cost a
    category**, in the same pass that correctly refused to generalise a
    zero-result query into a missing platform.
12. **Deterministic components first, and prefer the plane where correctness is
    checkable.** A pain.001 validates or it does not; a CNAB segment parses or
    it does not; two amounts tie or they do not. Patterns 13 and 14 put models
    strictly downstream of components that cannot be wrong in an interesting
    way. This is also the commercial argument: it is the plane where the client
    already has a baseline, and §16 records that **76% of large institutions
    say they cannot measure AI value**.

---

## Pattern 16 — Metro 2 bureau-file assurance with a differential oracle

**Problem.** Every US lender sends a Metro 2 file to Equifax, Experian and
TransUnion each month. FCRA accuracy liability attaches to its contents, and
the bureaus' own validators are not something the lender can run in CI. Defects
surface as consumer disputes months later, by which time the wrong data has
propagated to three bureaus and any number of downstream decisions.

**Why this is the best first engagement in the KB.** The obligation is
external, the output is machine-checkable, the client cannot opt out, and —
uniquely — **two independently written permissive implementations exist**, so
correctness can be demonstrated rather than asserted.

**Wiring.**

1. **Two generators, one spec.**
   `moov-io/metro2` (Go, Apache-2.0, 130★) and `teamupstart/metro_2`
   (Ruby, MIT, 23★) build the same Metro 2 file from the same published
   layout. Feed both from one canonical account extract.
2. **Differential oracle.** Diff the two outputs field by field. A divergence
   is either a spec ambiguity or a bug in one library — both are findings, and
   neither requires the bureaus. This is the whole trick and it costs one
   afternoon.
3. **Deterministic validation first.** Field-level rules — date coherence,
   account-status transitions that the layout forbids, balance versus
   scheduled-payment arithmetic, required-field presence per segment — run as
   code. **No model involved.** The arithmetic must be reproducible to the
   cent and the same input must always produce the same verdict.
4. **Model only where there is judgement.** Narrative and free-text segments,
   and the triage of *which* divergences matter, go to a model that must cite
   the specific account id and segment it is talking about. A verifier drops
   any finding whose citation does not resolve.
5. **Human gate.** Divergences are proposals. A credit-operations analyst
   accepts or rejects; the decision and its evidence are written to an
   append-only log keyed by account id and cycle date.
6. **Run it in CI, on the extract** — not at submission time. The point is to
   fail before the file leaves the building.

**Deliverable the client keeps.** A conformance harness with a dated evidence
trail per cycle. It is directly usable as FCRA reasonable-procedures evidence
and it is the kind of artefact a second line and an examiner can both read.

**Expectation setting.** `moov-io/metro2` is production-grade. `teamupstart/metro_2`
at 23 stars is adopted here as an **oracle, not a dependency** — if it is wrong,
the diff tells you, which is exactly the job it is being given.

**Transfers to:** ISO 20022 (`moov-io/rtp20022` vs `prowide/prowide-iso20022`),
EN 16931 (`josemmo/einvoicing` vs `num-num/ubl-invoice`), ACH
(`moov-io/ach` vs `RiverFinancial/nacha`). **Any format with two permissive
implementations gets a free correctness oracle.** Check for a second
implementation before writing a validator.

---

## Pattern 17 — Dispute and chargeback triage on a deterministic clock

**Problem.** A card dispute has two separable halves that firms routinely merge
and then get wrong. One half is **arithmetic**: Regulation E §1005.11 sets hard
clocks — acknowledgement, provisional credit, investigation windows — and
missing one is a compliance failure regardless of the dispute's merits. The
other half is **judgement**: whether a chargeback is worth representing, and
what evidence supports it.

**The architecture rule, stated once: clocks are code, merits are judgement,
and they never share a code path.**

**Wiring.**

1. **Clock engine — deterministic, no model.**
   `dleonard-data/reg-e-timing` (MIT, 1★) expresses §1005.11 timing as
   institution-configurable testable code. **Read it, do not depend on it** —
   one star and one contributor. Lift the rule shapes and the test cases,
   reimplement against the client's calendar, product set and cut-off times.
   Every clock gets a unit test with a named regulatory citation.
2. **Case intake and reason-code taxonomy.**
   `opensyndicate/dispute-agent` (MIT, 1★) triages by reason code and
   assembles representment evidence. Same status: **design reference**. Its
   value is the taxonomy and the evidence checklist per reason code, which is
   otherwise scattered across scheme manuals.
3. **Ground every case in the ledger.** Each dispute references a posted
   entry. With `moov-io/iso8583` for the original authorisation message and
   `moov-io/ach` or `moov-io/imagecashletter` for the settlement leg, the
   agent can cite **the actual message fields**, not a summarised description
   of them. An assertion that does not resolve to a message field is dropped.
4. **Model proposes, never decides.** The model drafts the representment
   narrative and ranks cases by expected recovery. It may not start a clock,
   stop one, issue provisional credit, or close a case.
5. **Two queues.** Clock-driven actions execute automatically and are logged.
   Merit decisions go to a human with the evidence pack attached.

**Why build rather than buy.** Per trend #19, this is a judgement layer: the
best open-source asset in the category has **one star**. There is no incumbent
to displace and no community to keep pace with — and the client's own dispute
history is the asset that makes it work.

**Sales line that is true.** Not "AI resolves disputes faster". It is **"no
clock is ever missed, and every representment cites the message field it rests
on"** — the first half is a compliance guarantee and the second is a recovery
argument, and both are verifiable by the client in an afternoon.

---

## Pattern 18 — Statutory filing agent, regionalised

**Problem.** A financial institution or its corporate client must file
machine-readable statutory documents on an external deadline. The format is
published, conformance is binary, and nobody gets to skip it. This is the
highest-certainty agent workload in the KB and it is **the same engagement in
four regions with a different format library swapped in**.

**The invariant pipeline.**

```
system of record  ->  format library (permissive, separate)  ->  conformance
gate (deterministic)  ->  judgement layer (model, cited)  ->  human sign-off
->  append-only filing log
```

Keep the format library **outside** the core. It isolates country-specific
churn and any copyleft, and it lets the conformance gate be tested against the
library's own fixtures without standing up the platform.

**The regional swap — everything else is identical.**

| Region | Filing | Format library | Licence |
|---|---|---|---|
| North America | Metro 2 to the bureaus; FinCEN SAR/CTR | `moov-io/metro2`, `moov-io/fincen` | Apache-2.0 |
| EMEA | EN 16931 / Peppol BIS e-invoice; UK iXBRL accounts; SAF-T | `josemmo/einvoicing`, `num-num/ubl-invoice`, `kanedata/ixbrl-parse`, `SimansoftMZ/SAF-T` | MIT |
| APAC | Japan EDINET disclosures | `matthelmer/edinet-tools`, `ajtgjmdjp/edinet-mcp` | MIT, Apache-2.0 |
| LATAM | SPED/ECD (BR), contabilidad electrónica (MX) | **no viable permissive library — integrate the client's fiscal emitter** | — |

**LATAM is not a gap to fill, it is a different shape.** The only candidates
are one stale LGPL-3.0 library (4★, no commit since July 2024) and one
abandoned in 2015. The structural reason is in `intel/market.md`: EN 16931,
Peppol and SAF-T are multi-country formats and attract permissive libraries;
SPED and CFDI are single-country and the ground is owned by commercial fiscal
emitters the client is already obliged to use. **Integrate above the emitter;
do not rebuild it.** The pipeline is unchanged — only the first box is a
vendor API instead of a library.

**Where APAC has an unfair advantage.** `ajtgjmdjp/edinet-mcp` ships the
regulator's corpus **behind an MCP server** under Apache-2.0. For a Japanese
engagement the data source is a configuration step, not a build.

**Licence discipline, measured.** `OpenPeppol/peppol-bis-invoice-3` (158★) has
**no determinable licence** — every root-path probe 404s on all four branches,
so absence is not even measured. It is the normative spec: read it, never
vendor it. Build against the two MIT libraries. Apply the same rule to
`moov-io/awesome-fintech` (409★, no licence file) — a useful index, not a
dependency.

**Why this closes better than a judgement pattern.** The deliverable is a
conformance gate with a dated evidence trail. It produces a number in week one
— files conforming, defects caught before submission — which per trend #19 is
exactly what the 76% of large institutions who cannot measure AI value are
missing, and it is what funds the judgement work above it.

---

## Pattern 19 — Reporting assurance either side of the ARM (the pattern for a plane with no parser)

**Applies to:** MiFIR RTS 22, EMIR REFIT, SFTR (EMEA); CAT, Form PF, N-PORT
(North America); ASIC/MAS/HKMA derivative reporting rewrites (APAC).

**Why this pattern exists.** Every other reporting pattern in this KB starts by
adopting a permissive format library. Here there is none and there never will
be — pass 6 measured it (MiFIR 2 results, EMIR 6 with a 1-star best, CAT zero)
and `intel/trends.md` §21 explains why: these are one-way submissions to a
single destination that publishes no reader, usually reached through a licensed
ARM or trade repository that sells exactly that layer.

**So do not build the format layer.** The client already pays for it. Build on
**both sides of it**, where the client's actual exposure is: reportable
accuracy, not transport.

**The wiring.**

1. **Trade store → pre-submission reconciliation.** Before the extract goes to
   the ARM, reconcile it against the firm's own books: does every reportable
   trade appear, does every appearing trade exist, do notional, counterparty,
   venue, timestamp and instrument identifier agree with the front-office
   record? This is deterministic and needs no model.
2. **Field-level validation from a design reference.**
   `amol-vishwarupe/EMIR` (1★, **no licence file**, pushed 2026-08-08) packages
   50 ESMA-style functional validation rules. **Read it for the rule shapes and
   reimplement** — unlicensed means not adoptable, and this KB's maturity rule
   bars a 1-star repo from a client deliverable regardless.
   `shyamramamoorthy/mifir-transaction-reporting-engine` (0★, unlicensed) is the
   equivalent design reference for RTS 22's field set.
3. **Counterparty identity resolved, not guessed.** `ggravlingen/pygleif` (MIT,
   23★) or `olgasafonova/gleif-mcp-server` (MIT, 8★) against the GLEIF register.
   A reporting break caused by a stale or wrong LEI is one of the most common
   and most avoidable rejection classes.
4. **Submit through the client's existing ARM / TR.** Unchanged. Do not touch
   it.
5. **Post-submission acknowledgement reconciliation — the half everyone
   skips.** Pull the ARM/TR acknowledgements, rejections and reconciliation
   feedback and match each one back to the originating trade. An unmatched
   acknowledgement is an open item; a rejection that nobody routed back to an
   owner is an unreported trade.
6. **Model, strictly on the narrative side.** The LLM triages rejection
   clusters, drafts the explanation of *why* a class of trades is failing, and
   proposes the mapping fix. It is **obliged to cite the trade id and the
   field**; a finding whose citation does not resolve is discarded by the
   verifier. The model never edits a report, never submits and never closes an
   item.
7. **Append-only reporting log** keyed by trade id and reporting date, with the
   human decision recorded against each item.

**Why this closes.** The deliverable is a reconciliation with a number in it —
*N trades reportable, N submitted, N acknowledged, N rejected, N unmatched* —
available in week one, defensible to a reviewer, and not competing with any
incumbent. It is the §21 corollary applied: the format layer is bought, the
judgement layer is built.

**Platform note.** Run the deterministic half on `finos/tracdap` (Apache-2.0)
if the client will have it: immutable versioned inputs mean each reporting run
is reproducible on demand, which is the question a regulator asks after a
reportable-accuracy finding.

## Pattern 20 — Sanctions screening with a differential oracle and an honest data licence

**Applies to:** all regions. The licence constraint is global.

**The assets, and the split that has to be understood before anything is
proposed.**

| Component | Repo | Licence | Stars |
|---|---|---|---|
| Screening API (self-hosted) | https://github.com/opensanctions/yente | MIT **(code)** | 189 |
| Second implementation of the same scoring contract | https://github.com/apognu/motiva | MIT | 16 |
| Entity resolution / dedup | https://github.com/opensanctions/nomenklatura | MIT | 274 |
| Entity data model | https://github.com/opensanctions/followthemoney | MIT | 122 |
| Name/identifier cleaning | https://github.com/opensanctions/rigour | MIT | 74 |
| Recall benchmark harness | https://github.com/Divine16/Sanctions-screening-benchmark | MIT | 33 |
| Alternative screener, 35+ lists | https://github.com/AbgarSim/sieve-aml | MIT | 16 |
| **The data** | OpenSanctions datasets | **CC BY-NC 4.0**, some files unlicensable | — |

**Step zero, before any technical work: price the data licence.** The code is
MIT and genuinely free. The data is **non-commercial**, and screening a
client's customers is commercial by definition — `yente`'s own README says
commercial use "may require a data licence for OpenSanctions data". A pilot
that works on CC-BY-NC data and cannot go to production is the worst possible
place to discover this. (`opensanctions.org/licensing` does not resolve from
this session's network policy, so the tiers must be obtained directly.)

**The differential oracle, which is what makes this pattern worth a number.**
`yente` and `motiva` implement **the same matching and scoring contract
independently**, both MIT. Feed both the same entity set and the same query
load and **diff the scores and the match sets**. Divergence is a free
correctness signal on the hardest part of screening — fuzzy name matching
across transliterations, orderings and corporate suffixes — with no vendor
oracle required.

This is Pattern 16's mechanism (two permissive implementations of one
specification give a correctness oracle for free) applied to a **scoring
contract** rather than a file format, which is the first time this KB has been
able to do that.

**Then calibrate against a published benchmark.**
`Divine16/Sanctions-screening-benchmark` (MIT, 33★) measures **recall** for
name screening. Recall is the number that matters and the number vendors avoid:
a screener with a conveniently low false-positive rate may simply be missing
people. Run it before and after any threshold change, and keep the series.

**Where the model goes, and where it does not.**

- Deterministic: list ingestion, name normalisation (`rigour`), candidate
  generation, scoring, threshold application, the audit record.
- Model: **alert narrative and triage ordering only** — drafting why a
  candidate resembles a listed entity, ranking a queue by likely relevance. It
  must cite the list, the entry id and the matched field.
- **The model never clears an alert, never adjusts a threshold, and never
  decides a relationship.** A cleared sanctions alert is a regulatory decision
  with personal liability attached.

**What the client gets in week one:** a recall figure for their current
screening configuration, measured on a published benchmark, plus a diff between
two independent implementations of the matching contract. Both are numbers, and
neither requires the client to have adopted anything yet.

## Pattern 21 — Depend on the implementation, not the standard (a procurement gate, not an architecture)

**Applies to:** every engagement that touches FINOS, and by extension any
standards-body repository.

**The failure this prevents.** An architect adds `finos/common-domain-model` to
a build. It has 297 stars, 142 forks, a push dated today and a `LICENSE.md`.
Nothing looks wrong. But that file is the **Community Specification License
1.0** (99 lines) — it governs a *specification document* and makes a patent
commitment to implementers. It is **not** a software licence and does not grant
what an Apache-2.0 grant grants. GitHub's API reports `NOASSERTION`, which most
tooling renders as "unknown" and most reviewers read as "probably fine".

**The gate — three checks, mechanical, add to Pattern 9's script.**

1. **Read the licence name from the FIRST NON-BLANK LINE.** Not from a
   body-wide grep. Pass 6 caught its own probe labelling `danielep71/K-CVA` as
   **AGPL** when it is **MPL-2.0**, because MPL-2.0's Exhibit B names the GNU
   GPL, LGPL and AGPL as secondary-licence options. Any licence with a
   compatibility exhibit trips a body grep.
2. **Classify the artefact before classifying the licence.** If the first line
   is `# Community Specification License 1.0` (99 lines) the repo is a
   **standard**; if it is `Attribution 4.0 International` (395 lines) it is a
   **document**; if `Mozilla Public License Version 2.0` (373 lines) it is
   weak-copyleft **code**. Only Apache-2.0 (201–202 lines), MIT (19–23) and
   BSD-3 (~28) are permissive code grants.
3. **If the artefact is a standard, find its implementation repo.** It is
   almost always a sibling in the same org, lower-starred, properly
   Apache-2.0:

| Standard (do not depend on) | Implementation (depend on this) |
|---|---|
| `finos/common-domain-model` (CSL-1.0, 297★) | `finos/rune-dsl`, `finos/rune-common`, `finos/cdm-object-builder` — all Apache-2.0 |
| `finos/FDC3` (CSL-1.0, 275★) | `finos/FDC3-Sail`, `finos/fdc3-dotnet`, `finos/backplane` — all Apache-2.0 |
| `finos/ai-governance-framework` (CC-BY-4.0, 121★) | `finos/aigf-mcp-server` — Apache-2.0 |

**The generalisation, because it is not about FINOS.** In a standards
organisation **the repo with the stars is the standard and the repo with the
rights is the implementation**, and they are different repos with different
licences. Star count is a popularity signal for the *standard*, which is
exactly backwards as a dependency signal.

**Fourth check, for data repositories.** If the repository ships or produces
**data**, read the data licence separately. `opensanctions/opensanctions` is
MIT code producing **CC BY-NC 4.0** data with some third-party files its own
maintainers state they cannot license at all. An OSI badge on a data repository
describes the software that moves the data. See Pattern 20.

## Pattern 22 — Loss-reserving assurance with a three-language differential oracle

**Applies to:** P&C / general insurers and reinsurers, all regions. The method
is global; only the regulatory sign-off differs.

**Why this pattern is the strongest-shaped insurance engagement in this KB.**
Reserving is the rare insurance workload that is **arithmetic on a published
method**, not a private judgment. Given the same development triangle and the
same method — chain ladder, Bornhuetter-Ferguson, Cape Cod, Mack — the answer
is determined. That means, uniquely on this plane, **a free correctness
oracle exists**, and this KB's standing rule (pass 5: *check whether a second
permissive implementation exists before writing a validator*) is satisfied
three times over.

**The assets, and the licence split that must be settled before day one.**

| Role | Repo | Licence (read) | Note |
|---|---|---|---|
| Primary engine | https://github.com/casact/chainladder-python | **MPL-2.0** (373 L, 16,724 B) | Casualty Actuarial Society. Pushed 2026-11-23 |
| Oracle A | https://github.com/mages/ChainLadder | **GPL (>= 2)** via `DESCRIPTION`, no `LICENSE` file | R, on CRAN since 2008 |
| Oracle B | https://github.com/JuliaActuary/ChainLadder.jl | **MIT** | 6 stars, dormant since 2022 — use as a third opinion only |
| Cross-language harness | https://github.com/actuarialopensource/benchmarks | **MIT** (20 L, 1,087 B) | Exists expressly to compare implementations |
| ML reserving comparator | https://github.com/casact/tryangle | **MPL-2.0** | Automatic development-factor selection |
| Stochastic / Bayesian | https://github.com/casact/rp-bnn-claims | **MPL-2.0** | CAS research-paper code |
| Data model | https://github.com/casact/PCDM | **MPL-2.0** | Open P&C data model — the triangle's schema |
| Clean-licence fallback | https://github.com/casact/actsim | **Apache-2.0** (200 L, 11,341 B) | The only fully permissive `casact` repo |

**Step zero — settle MPL-2.0 with counsel, in writing, before any code.**
MPL-2.0 is **file-level** copyleft: shipping it inside a commercial deliverable
is permitted, and the obligation attaches only to the MPL-licensed files
themselves. **Architecture consequence, and it is mechanical: wrap, do not
patch.** Call `chainladder-python` across a process or module boundary, keep
every line of client logic in client-owned files, and the copyleft never
touches the client's IP. If counsel refuses MPL outright, the method is
*published* — reimplementing chain ladder is lawful, is roughly two weeks, and
Oracles A and B make it testable from the first commit. **Say the price out
loud rather than discovering it in month three.**

**The wiring.**

1. **Triangle extraction, deterministic.** Claims transactions from the
   carrier's PAS → development triangle, on the `casact/PCDM` schema. No model.
   Every cell traceable to the claim and transaction rows that produced it.
2. **The oracle gate, and this is the deliverable.** Run the *same* triangle
   through `chainladder-python` and through `mages/ChainLadder`, method by
   method, and **diff factor-by-factor and ultimate-by-ultimate**. Agreement to
   rounding is the pass condition. Wire it into CI on the carrier's own
   historical triangles. Disagreement is a bug in the pipeline, in the data, or
   in a method selection — all three are findings worth money.
3. **Diagnostics, deterministic.** Negative incrementals, triangle holes,
   late-reported distortion, tail factors outside a configured band, calendar
   effects. Rules, not a model, each with a named actuarial reference.
4. **Model only where judgment lives, and only with a citation.** Narrative
   drafting of the reserve memo, candidate explanations for diagnostic
   failures, and triage of which accident years need an actuary's attention.
   **The model must cite accident year, development period and method**, and a
   verifier drops any finding whose citation does not resolve to a triangle
   cell.
5. **The model never selects the booked reserve.** It proposes; the signing
   actuary selects. The reserve is a regulatory filing with personal
   professional liability attached — same posture this KB takes on Reg E clocks
   and procedural deadlines.
6. **Append-only log** keyed on valuation date, segment and method, holding the
   triangle hash, both engines' outputs, the diff, the diagnostics and the
   actuary's acceptance.

**Why this closes.** The week-one deliverable is **a number**: the count of
segments where two independent implementations of the same published method
disagree on the carrier's own historical data. That is measurable by
construction — the corollary pass 5 derived for format work applies here even
though this is a *method*, because the method is published and therefore
checkable. It funds the judgment layer from inside the engagement.

**What this pattern is not.** It is not reserve-setting automation, and it must
not be sold as one. It is assurance of the reserving *pipeline*.

---

## Pattern 23 — The insurance engagement: buy the format, adopt the method, build the judgment

**Applies to:** P&C, life and specialty carriers, all regions. **This pattern
exists to stop an architect applying Pattern 18 to insurance**, where it fails
for a reason no other plane in this KB shares.

**The failure this prevents.** Pattern 18 (statutory filing agent) and pass 5's
headline advice — *adopt the parser, build the decision* — both assume the
format layer is **free**, because a published format attracts permissive
implementations. On the insurance plane that assumption is false, and the
measurement is unambiguous:

| Check | Measured 2026-11-25 |
|---|---|
| `ACORD in:name,description`, by stars | 37 results; best relevant **8 stars**, no licence, last push 2017 |
| `AL3 insurance` | **0 results** |
| Why | ACORD gates Standards behind **membership and paid programmes** (EHR programme **$5,000/yr**; Forms licensed separately; terms dated 2025-10-27) |
| Permissive insurance core | `aposin/openinsuranceplatform`, Apache-2.0, 93★/34f — **last push 2019-11-27**. Consortium-built, abandoned |

**The third clause, which is what this pattern encodes:** open source follows
the file that more than one party must read **and whose specification can be
read without paying to join**. Insurance satisfies the first condition and
fails the second, so the population never forms.

**The gate — run these three checks before promising any format layer, on any
plane, in any industry.**

1. **Can you download the spec, today, without an account?** If not, the format
   layer is a **procurement line item**, not a sprint.
2. **Does a permissive implementation exist above ~50 stars with a push inside
   12 months?** If not, assume none is coming — a member-gated spec does not
   grow one.
3. **Has a consortium already tried?** Search the standards body's own GitHub
   org and read `pushed_at` and `archived`. A dead consortium repo is the
   cheapest due diligence available and it reframes the whole proposal.

**The corrected composition.**

| Layer | What goes here | Licence |
|---|---|---|
| System of record | The carrier's existing PAS. **Not replaced** — that is what `aposin` attempted | Commercial |
| Interchange | **ACORD membership.** Priced, scheduled, owned by the client | Commercial |
| Method | `casact/chainladder-python` (MPL-2.0), `lifelib` (MIT), `JuliaActuary/*` (MIT), `pyliferisk` (GPL — reference only) | MPL / MIT — **wrap, do not patch** |
| Correctness oracle | `mages/ChainLadder` + `actuarialopensource/benchmarks` | GPL / MIT — CI only, never shipped |
| Judgment | Built, client-owned. References in `agents/top.md` pass 7 | Client |
| Health / social protection schemes only | openIMIS — **AGPL-3.0 with a Swiss governing-law and Berne-forum rider** | AGPL + rider |

**Life vs P&C — a real procurement fork to put in front of the client.** A
**life** engagement can be executed **entirely under MIT** (`lifelib`, all of
`JuliaActuary`). A **P&C reserving** engagement cannot avoid MPL-2.0 without
reimplementing a published method. Two different conversations with counsel;
know which one you are in before the kickoff.

**The sales sentence that is true:** not "AI modernises your core insurance
platform" — the one consortium that tried that is seven years dead — but
**"your reserving pipeline gets a correctness oracle two independent
implementations agree on, and your actuaries keep the signature."**

---

## Pattern 24 — The licence probe, corrected twice (supersedes the Pattern 9 gate's licence step)

**Applies to:** every pass of every industry KB. Pattern 9 ships as an
executable gate in eight KBs; pass 5 corrected it from byte bands to line
counts, pass 6 corrected it to read the **title line**, and this pass adds two
cases that break it again. **Replace the licence step with the order below.**

**The order of operations — the title line is the authority, the line count
only corroborates.**

1. **Fetch**, trying these paths in order on
   `raw.githubusercontent.com/<slug>/HEAD/<path>`:
   `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `LICENSE.rst`,
   `COPYING`, and — **added this pass** — `DESCRIPTION` for R/CRAN packages,
   where the grant lives in a `License:` metadata field and there is no licence
   file at all (`mages/ChainLadder`, 93 stars, `License: GPL (>= 2)`).
2. **Read the first non-empty line** and match it against the table.
3. **If the title line is not a recognised licence name, do not stop — grep the
   body for the grant clause.** *New cause this pass, the sixth:*
   `JuliaActuary/MortalityTables.jl` and `LifeContingencies.jl` report
   `NOASSERTION` because their licence files begin with the **project name**
   under a `====` underline, with plain MIT beneath. 81 stars of permissive code
   would otherwise be discarded. Known `NOASSERTION` causes now: a `.md`
   extension (`ledger/ledger`, 6,078★, BSD-3); a licence referenced rather than
   reproduced plus a rider (openIMIS); a project-name title line (this pass).
4. **Never let a body marker override the title line.** MPL-2.0 §1.12 defines
   "Secondary License" by naming the GNU GPL, LGPL **and AGPL**, so any
   precedence-ordered body grep reports MPL-2.0 as AGPL-3.0. This pass
   reproduced that failure on **nine** `casact` repositories after pass 6 had
   already documented it. It is settled: title line first.
5. **Use the line count only to decide whether to read the file.** It is stable
   *per rendering*, not per licence — MPL-2.0 measures **373 lines / 16,724 B**
   canonically (nine byte-identical readings this pass, zero dispersion) and
   **150 lines / 14,847 B** reflowed in `casact/raw_package`. Apache-2.0 showed
   the same split in pass 5 (201 vs 176 lines). **A count outside the table is a
   prompt to read, never grounds to downgrade an asset** — the expensive error
   is silently discarding a genuinely permissive asset.
6. **A licence badge with no file is `undetermined`, not `absent`.**
   `Systemorph/IFRS17CalculationEngine` reports MIT on the API while `LICENSE`
   and `LICENSE.md` 404 on both `main` and `master`.
7. **Never infer an org-wide licence.** `lifelib-dev/lifelib` is MIT;
   `lifelib-dev/lifelib-products`, pushed the same week, has **no licence
   file**. Probe every slug you intend to write.

**Line table, consolidated** (merging pass 6's and this pass's measurements):

| Licence | Lines | Bytes | Title-line marker |
|---|---|---|---|
| MIT | 19–23 | ~1,055–1,130 | `MIT License` / `The MIT License (MIT)` |
| MIT under a project-name header | 26 | ~1,349 | *project name* + `====`, grant in body |
| BSD-3-Clause | ~28 | ~1,500 | `Redistribution and use in source and binary forms` |
| QuickFIX Software License 1.0 | 45 | — | `The QuickFIX Software License, Version 1.0` |
| Community Specification License 1.0 | 99 | — | `# Community Specification License 1.0` |
| CC0-1.0 | 120 | 7,047 | `Creative Commons Legal Code` |
| MPL-2.0 (reflowed) | 150 | 14,847 | `Mozilla Public License` |
| Apache-2.0 without appendix | 176 | ~10,179 | `Apache License` |
| LGPL-3.0 | 187 | — | `GNU LESSER GENERAL PUBLIC LICENSE` |
| Apache-2.0 with appendix | 200–202 | 11,341–11,677 | `Apache License` + `APPENDIX: How to apply` |
| MPL-2.0 (canonical) | 373 | 16,724 | `Mozilla Public License Version 2.0` |
| CC-BY-4.0 | 395 | — | `Attribution 4.0 International` |
| LGPL-2.1 (as `.md`) | 503 | — | `GNU LESSER GENERAL PUBLIC LICENSE Version 2.1` |
| AGPL-3.0 | 660–661 | 34,522 | `GNU AFFERO GENERAL PUBLIC LICENSE` |
| GPL-3.0 | 673 | 35,130 | `GNU GENERAL PUBLIC LICENSE` |

**And the discovery rule that keeps paying, now five passes running:** when a
topic query returns nothing, **enumerate the organisation**. `org:moov-io` gave
60 repos in pass 5, `org:finos` 194 in pass 6, `org:casact` 45 in this one —
and in every case the topic query had already returned a false negative,
because a professional body names its code after the **agency**, the
**standard** or the **method**, never after the industry.

## Pattern 25 — Macro grounding that cannot state a figure without a key

**The problem this solves.** Any agent that touches credit provisioning,
stress testing, treasury forecasting or market commentary needs
authoritative macro series — unemployment, HICP, policy rates, FX. The failure
mode is not that the model fetches the wrong number; it is that **it states a
number with no resolvable provenance**, and a second line reviewer cannot
distinguish a fetched observation from a recalled one. Every figure in a
supervised institution needs to resolve to a publisher, a dataflow and a
period.

**The structural fix: make the key mandatory.** SDMX series are addressed by a
dataflow key, so an architecture that requires the key *before* the fetch makes
provenance a precondition rather than a prompt instruction.

**Wiring, concrete:**

1. **Metadata registry as the resolver.** Stand up the **Fusion Metadata
   Registry** (https://github.com/bis-med-it/FMR-releases, Apache-2.0, BIS) and
   load the data structure definitions, codelists and dataflows for the
   publishers in scope. This is the typed description of every series the
   engagement may cite.
2. **Resolution step, deterministic, no model.** The agent's request
   ("unemployment, Spain, monthly, seasonally adjusted") goes to a resolver
   that returns **an exact dataflow key or an error**. A natural-language
   phrase that does not resolve to a key is rejected here — it never reaches a
   fetch. The model may *propose* a phrase; it may not invent a key.
3. **Fetch over a permissive client.** `ondata/opensdmx`
   (https://github.com/ondata/opensdmx, MIT, 58★, any SDMX 2.1 REST API) or
   `bis-med-it/pysdmx` (https://github.com/bis-med-it/pysdmx, Apache-2.0,
   the BIS's own). Pin one; both are permissive, so the choice is engineering,
   not legal.
4. **Per-publisher access via the MCP layer**, where a server exists and is
   permissive: `ondata/istat_mcp_server` (MIT),
   `cyanheads/oecd-mcp-server` (Apache-2.0), `cyanheads/imf-mcp-server`
   (Apache-2.0, SDMX 3.0), `scka-de/ecb-mcp` (MIT),
   `Aryan-Jhaveri/mcp-statcan` (MIT),
   `felipegambettadesouza6-jpg/open-economics` (MIT, Brazil),
   `lzinga/us-gov-open-data-mcp` (MIT).
5. **Citation gate.** Every figure that reaches a human or a document carries
   `{publisher, dataflow key, period, retrieval timestamp}`. A verifier drops
   any claim whose key does not resolve against the registry — the same
   discipline Pattern 16 applies to account IDs and Pattern 17 to message
   fields.
6. **Analysis, if it is econometric, on a published reference.** For
   macroeconometric work use **MaRCo@BIS**
   (https://github.com/bis-med-it/marco-BIS, Apache-2.0, 89★) rather than
   writing the workflow: it already enforces human confirmation at model
   selection, variables, lags, identification and sample, states the source of
   each choice, and flags price puzzle, explosive root and weak instrument
   before results are reported. Its reference library carries **more than
   1,000 tests** and its replication suite is a command
   (`pytest tests/test_replications_smoke.py --runslow`).

**Do not use:** `hanlulong/openecon-data`, `daniel3303/Equibles` or
`stefanoamorelli/fred-mcp-server` as a dependency — all **AGPL-3.0**. They are
good reading for the aggregation design and bad choices for a client codebase.
`orhoncan/tuik-mcp` has **no licence file**; if Turkish data is in scope, write
the TÜİK client rather than adopting it.

**What you can say to a client, and it is true:** *"no figure appears in a
deliverable without a publisher, a dataflow key and a timestamp, and the
registry is what decides whether the key is real."*

**Operational caution:** MaRCo@BIS does **not** distribute the FRED data CSVs
(they are downloaded once, and the raw download needs metadata rows stripped
before the loader reads it), and the authors state it is **not tested on
macOS** — budget a container.

## Pattern 26 — SDMX 2.1→3.0 migration assurance with a differential oracle

**Why this pattern exists.** The measured installed base is **SDMX 2.1 at 59%,
2.0 at 35%, 3.0 at 6%** among central banks (SDMX Pulse, June 2026), with about
two thirds of the rest planning to migrate, against overall SDMX adoption of
roughly eight tenths (BIS IFC Report 17, February 2025). So the common client
situation is: **on 2.x, obliged to move, with no way to prove the move is
lossless.** That proof is the deliverable.

**This KB's standing rule applies first:** *check whether a second permissive
implementation exists before writing a validator.* On this plane it does —
which means the oracle is free.

**Wiring:**

1. **Two independent permissive readers of the same spec.**
   `ondata/opensdmx` (**MIT**, Python, 58★) and `bis-med-it/pysdmx`
   (**Apache-2.0**, Python, the standards-adjacent implementation).
   Licences are compatible, so both can sit in one test harness.
   Where a JVM/Excel path is in scope, `amattioc/SDMX`
   (https://github.com/amattioc/SDMX) is a third reader — but it is
   **EUPL-1.2 copyleft**, so it belongs in the *test* harness, isolated,
   never linked into the product.
2. **Differential read.** Feed both readers the same 2.1 payloads and diff the
   parsed result **observation by observation and attribute by attribute**.
   Disagreements are either a bug in one reader or an ambiguity in the client's
   data — both are findings worth money, and neither needs the regulator's
   validator to surface.
3. **Round-trip gate for the migration itself.** For each dataflow: read 2.1 →
   emit 3.0 → read 3.0 → compare against the original parse. **Series identity,
   observation values, periods and attribute completeness must match exactly.**
   This is the machine-checkable claim the migration is sold on.
4. **Structure first, data second.** Load the institution's DSDs and codelists
   into the **Fusion Metadata Registry** (Apache-2.0) and diff the 2.1 and 3.0
   structural representations before touching observations. Most migration
   surprises are structural — codelist cardinality, hierarchy, attribute
   attachment levels — and they are cheaper to find in metadata than in a
   billion observations.
5. **Model strictly outside the comparison.** The diff is arithmetic and
   deterministic. The model's only jobs are triaging the diff into
   human-readable classes and drafting the migration note, **obliged to cite
   dataflow key and observation period**; a finding whose citation does not
   resolve is dropped.
6. **Run it in CI over the extract**, not at submission time — the same
   placement Pattern 16 argues for the Metro 2 file.

**What this produces in week one:** a count of dataflows that round-trip
cleanly and a list of those that do not, with reasons. That is a number a CFO
can read and a supervisor can be shown, which is exactly the property pass 5
identified in format-layer work and could not find in judgment-layer work.

**Transfers to:** every format in this KB with two permissive implementations —
Metro 2 (`moov-io/metro2` Go vs `teamupstart/metro_2` Ruby), ISO 20022
(`moov-io/rtp20022` vs `prowide/prowide-iso20022`), EN 16931
(`josemmo/einvoicing` vs `num-num/ubl-invoice`), ACH (`moov-io/ach` vs
`RiverFinancial/nacha`).

## Pattern 27 — The per-publisher mesh: rebuild the aggregation, adopt the clients

**The decision this settles.** An engagement needs macro data from six
publishers. There is an off-the-shelf aggregator that already does all six —
and it is **AGPL-3.0** (`daniel3303/Equibles` 248★,
`hanlulong/openecon-data` 95★ with 330K indicators). Adopting it puts copyleft
in the client's data path; refusing it appears to mean building six
integrations.

**The measurement that makes the choice easy.** The per-publisher layer is
**already permissive and already written**: ISTAT, ECB, StatCan, Brazil and
US-gov servers are **MIT**; OECD and IMF are **Apache-2.0**. Seven of eight
single-institution servers carry a permissive licence. **The only thing the
AGPL projects add is the aggregation — a resolver, a normaliser and a cache.**
That is days of work, not months, and it is the part you want to own anyway
because it encodes the client's series taxonomy.

**Wiring:**

1. **Adopt, do not write, the publisher clients.** Permissive per-publisher MCP
   servers and SDMX clients as listed in Pattern 25 step 4, plus the R/Python
   clients where the analyst workflow is R: `rOpenGov/eurostat` (**BSD-2**),
   `ilostat/Rilostat` (**BSD-2**), `expersso/OECD` (**CC0**),
   `Eflores89/inegiR` and `banxicoR` (**CC0**, Mexico),
   `MattCowgill/readabs` (**MIT**, Australia), `UchidaMizuki/jpstat`
   (**MIT**, Japan).
2. **Check the manifest, not the badge, for every R component.** All seven of
   those were reported `NONE`/`NOASSERTION` by GitHub and resolve via
   `DESCRIPTION` to five different licences. Two of them are **copyleft** —
   `eblondel/rsdmx` is **GPL-2+** at 111★ and `eurostat/restatapi` is **EUPL** —
   so the most obvious R SDMX reader is the one you must not embed.
3. **Own the resolver.** One normalised series identity across publishers,
   backed by the Fusion Metadata Registry, with the client's own taxonomy. This
   is the asset; keep it.
4. **Cache with provenance.** Store `{publisher, dataflow key, period, value,
   retrieval timestamp}`. Never store a value without its key.
5. **Isolate anything reciprocal behind a process boundary**, per Pattern 18's
   rule for country-specific format libraries: EUPL and GPL components run as
   separate services or test-harness-only, never linked into the core.

**The sentence that wins the architecture review:** *"we adopted seven
permissively licensed publisher clients and built the one component that
encodes your series taxonomy — the aggregator we did not adopt is AGPL, and it
is also the only part that had to be yours."*

## Pattern 24 addendum (2026-11-25) — two more tiers and a marker-first rule

Pattern 24 corrected the licence probe twice (bytes → lines; `.md` variants).
Pass 8 breaks it twice more. **Apply these to the gate in all twelve industry
KBs:**

1. **Probe the package manifest, always, not only when no LICENSE is found.**
   R → `DESCRIPTION` (`License:`), Python → `pyproject.toml`/`setup.py`,
   Node → `package.json`, Rust → `Cargo.toml`, Java → `pom.xml`. Measured: **7
   of 7** R repositories reported `NONE`/`NOASSERTION` by GitHub resolved via
   `DESCRIPTION`, to **five distinct licences** spanning permissive, copyleft
   and public domain. A `LICENSE` file may exist and still name no licence —
   the CRAN stub (`YEAR:` / `COPYRIGHT HOLDER:`, 62 B) is a file that teaches
   you nothing, which is worse than no file.
2. **Accept the short-form grant.** A **14-line, ~648-byte** file reading
   `Copyright (c) YYYY, <holder>` + `licensed under the Apache License, Version
   2.0` + disclaimer **is a valid Apache-2.0 grant by incorporation**
   (`bis-med-it/pysdmx`, `bis-med-it/sdmx-rest4js`). A gate calibrated on
   175–201 lines rejects a clean institutional asset. Below-band now resolves
   to one of three outcomes: pointer to a fetchable full text, self-contained
   short grant, or a notice granting nothing.
3. **Marker first, length second — this is the hard one.** Probing
   `sdmx-twg/sdmx-rest` returned a **non-404 body of 44 lines / 1,522 bytes**
   that was **not a licence file at all**; direct re-fetch returned 404 on
   every licence name across `main`, `master` and `develop`. A length-based
   classifier would have recorded it. **Never measure a body until a licence
   marker has matched; "marker unknown" means re-fetch and read, never record.**

Line bands, consolidated (±1 line for trailing newline, measured across 14
files this pass): **MIT 20–21** · **Apache-2.0 short-form 14** ·
**Apache-2.0 no appendix 175–176** · **Apache-2.0 full 200–201** ·
**BSD-3 ~28** · **LGPL-3.0 187** · **EUPL-1.2 286** · **AGPL-3.0 660–661** ·
**GPL-3 ~674**.

Markers: MIT `Permission is hereby granted, free of charge` · Apache
`APPENDIX: How to apply the Apache License` (full) or `Apache License` (short
or no-appendix) · BSD `Redistribution and use in source and binary forms` ·
LGPL `GNU LESSER GENERAL PUBLIC LICENSE` · AGPL `GNU AFFERO GENERAL PUBLIC
LICENSE` · **EUPL `EUROPEAN UNION PUBLIC LICENCE`** · MPL `Mozilla Public
License` · **CC0 `CC0 1.0 Universal`**.

**And one existence rule, reconfirmed:** `gh api search/repositories` with
`q='repo:<slug>'` returned `total_count: 0` for `khaeru/sdmx`, a repository
`ls-remote` resolves and whose LICENSE fetches cleanly. **`ls-remote` is the
only existence oracle; `search/repositories` is a metadata channel that can be
silently incomplete.**

---

## Pattern 28 — XVA and valuation assurance with an independent differential oracle

**When to use it.** A bank or asset manager wants AI in the valuation or risk
function. This is the pattern to lead a **North American** engagement with,
because it is the one plane where the second line of defence already has a
framework to review it under (SR 26-2 / OCC 2026-13 covers valuation models;
it does **not** cover agentic workflows — see Trend 31).

**What you adopt, not build.**

| Layer | Component | Licence |
|---|---|---|
| Pricing core | `lballabio/QuantLib` | BSD-3-Clause |
| Language binding | `lballabio/QuantLib-SWIG` (pushed 2026-11-25) | same grant |
| Exposure / XVA / sensitivities | `OpenSourceRisk/Engine` (ORE), XML-configured | Modified BSD |
| **Independent cross-check** | `OpenGamma/Strata` (Java, **not** a QuantLib derivative) | Apache-2.0 |

**Explicitly excluded:** `FinancePy-Org/FinancePy` (3,239★, **GPL-3.0**) and
`frtb-net/FRTB` (**AGPL-3.0**). Both are the easiest thing to `pip install` in
their niche, and both are copyleft. Run Pattern 24's probe **before** the
prototype.

**The wiring.**

1. **Trade and market data** from the client's system of record into ORE's XML
   configuration — portfolio, netting sets, CSAs, scenario definitions. This is
   configuration, not code, which is what makes ORE a platform.
2. **Deterministic valuation** through QuantLib/ORE. No model in this path.
3. **The differential oracle.** For every instrument class both stacks cover,
   price it in **ORE and Strata** and diff. Independent implementations of the
   same published mathematics under compatible permissive licences give a free
   correctness oracle — the same construction as Pattern 16 (Metro 2) and
   Pattern 22 (loss reserving), now available in valuation for the first time.
   Set tolerances per instrument class and **fail the build on a breach**, not
   on a report.
4. **QuantLib's own regression suite as the floor.** It ships closed-form
   benchmarks; run them in CI on the client's build of the library, so a
   compiler or version change cannot silently move a number.
5. **The agent sits outside the pricing call.** It triages which trades moved
   and why, drafts the calibration commentary, explains sensitivities, and
   flags named pathologies — a calibration that failed to converge, a
   discounting curve with a negative forward, an instrument priced by a
   fallback engine. **Every claim must cite a trade id and a pricing engine
   name**, and a verifier drops any claim whose citation does not resolve.
6. **Human sign-off** before anything reaches a valuation committee, and an
   **append-only log** keyed by trade id and valuation date.

**What the model must never do:** choose the pricing engine, set a calibration
parameter, override a tolerance breach, or be in the code path that produces a
number that leaves the system. The model explains valuations; it does not
produce them.

**Why it closes.** The deliverable is a reconciled valuation with a documented
challenger implementation — which is precisely the artefact an independent
model validation function asks for, under guidance that already exists. It
produces a defensible number in week one, and the governance artefacts it
generates (differential benchmarking, reproducible suites, documented
challengers) are the same ones the client's later agentic work will need and
cannot yet justify on its own.

---

## Pattern 29 — The regulatory-capital engagement: the fixture IS the deliverable

**When to use it.** FRTB, SA-CCR, IFRS 9 / CECL, or any capital or provisioning
number. This pattern exists because the previous one does **not** transfer
here, and understanding why is the whole value.

**The measurement that defines the pattern.** Published formula (BCBS 279,
CRR2, FRTB standards), read by every bank in the jurisdiction, parsed not
queried — and the global permissive population is: `meenmo/ISDA_SIMM` (MIT,
32★), `henrik-lauritsen-ch/SACCR-BCBS279` (MIT, 2★), `danielep71/K-SACCR`
(MPL-2.0, 1★), `sa-ccr/SACCR` (**GPL-3.0**, 7★), `frtb-net/FRTB` (**AGPL-3.0**,
13★, the only FRTB calculator anywhere), and ISDA's own Apache-2.0 reference
implementation `Sleto/OpenSIMM`, **untouched since 2015-03-08**.

**Why: the formula is publishable and the fixture is not.** An FRTB charge
cannot be checked against a closed form — only against *this bank's trading
book under this regulator's national discretions*. No shared fixture can exist,
so no shared library accretes. (Trend 30, condition 3.)

**Therefore the engagement is inverted. Do not start with the calculator.**

1. **Deliverable one is the fixture**, and say so in the proposal: an agreed
   portfolio extract, a frozen market-data snapshot, a documented set of
   national discretions and model-approval boundaries, and a set of expected
   numbers signed off by the client's risk function. This is normally treated
   as preparation. **It is the asset**, it is what nobody can give the client
   off the shelf, and it is what every later number is judged against.
2. **Read, do not depend on, the permissive implementations.** `ISDA_SIMM`
   (MIT, 32★) is the best-shaped: lift its rule structure and test cases,
   reimplement against the client's product taxonomy. `SACCR-BCBS279` (MIT) and
   `K-SACCR` (MPL-2.0 — file-level copyleft, so keep it out of the core and
   behind a process boundary if used at all) are references for the add-on
   decomposition. **Do not link the GPL-3.0 or AGPL-3.0 ones into a hosted
   platform at all.**
3. **The capital calculation is deterministic code with a unit test and a named
   citation per rule** — the same construction Pattern 17 uses for Reg E
   clocks. A capital rule is arithmetic; the liability is total; the model has
   no place in it.
4. **The agent works on the inputs and the explanation, never the number:**
   reconciling the trade population against the source system, flagging
   positions whose risk-factor mapping is missing or ambiguous, explaining
   period-on-period movement by attributing it to named drivers, drafting the
   documentation pack. Each finding cites a trade id and a rule reference.
5. **Human sign-off, append-only log keyed by reporting date and legal entity.**

**The honest sentence for the client:** *"Nobody has an off-the-shelf capital
engine you can adopt — the one open implementation of FRTB in the world is
AGPL-licensed with thirteen stars, and ISDA's own reference implementation has
been abandoned for eleven years. What we build first is the thing that tells
you whether any engine is right."* That is a stronger position than claiming an
accelerator, and it is verifiable.

**Regional note:** this is the one plane where LATAM is **not** behind — the
global population is as thin as the regional one, so a Brazilian or Mexican
engagement starts level with a German one. The national discretions differ; the
absence of libraries does not.

---

## Pattern 30 — Corporate actions: bridge the closed format, build on the open one

**When to use it.** Custody, asset servicing, fund administration — anywhere
SWIFT MT564 corporate-action messages arrive and entitlements must be computed.

**The measurement that sets the architecture.** `iso15022 in:name` returns
**2 results**, both 0★, both unlicensed, one dead since **2017-02-09**. ISO
20022 has twelve Apache-2.0 libraries in `moov-io` alone. Both are multi-party
interchange formats. The difference is that ISO 20022's message definitions are
published and ISO 15022's MT definitions sit behind SWIFT's licensing — this
KB's clause 3, in its cleanest measurement.

**What open source actually did about it** — and it is the architecture,
handed over:

| Repo | Licence | What it is |
|---|---|---|
| `roberts-rudzitis/mt564-bridge` | MIT, 1★, 2026-11-01 | MT564 → ISO 20022 **`seev.031`** converter with **XSD validation** and conversion reports |
| `roberts-rudzitis/mt564-lens` | MIT, 1★, 2026-11-01 | Generator of **synthetic** MT564 messages — fixtures without a live SWIFT feed |

Both are single-author and three weeks old: **design references and prototype
seeds, not dependencies.**

**The wiring.**

1. **Treat MT564 as an inbound edge, not a domain model.** Convert at the
   boundary to `seev.031` and make the ISO 20022 form the only representation
   anything downstream reads. The target has a published schema, so every
   message can be XSD-validated in CI — a correctness gate the MT form cannot
   give you.
2. **Build your fixture corpus synthetically**, following `mt564-lens`. Real
   corporate-action traffic is client-identifying and usually cannot be
   redistributed even inside the client, which is why the open-source author
   wrote a generator rather than shipping samples. Cover the message's hard
   cases deliberately: mandatory vs voluntary events, multiple options,
   revisions and cancellations, fractional entitlements.
3. **Entitlement calculation is deterministic code** — ratio, rounding
   convention, record-date eligibility, tax withholding — with a unit test per
   event type and a citation to the event terms. **The model is not in this
   path.** Fractional-share rounding is arithmetic, and the error is a
   mis-paid client.
4. **The agent does the triage and the reading:** classifying inbound events,
   flagging messages that fail XSD validation or whose terms are internally
   inconsistent, comparing an event's terms against the issuer announcement and
   reporting discrepancies, drafting client notifications for human approval.
   Every claim cites a message reference and a field tag.
5. **Append-only log keyed by corporate-action reference and version**, because
   revisions are the common failure mode and the audit question is always
   "what did we know when we paid?"

**The sentence that sells it:** not *"AI automates corporate actions"* but
**"every inbound message is schema-validated before it reaches your
entitlement logic, every event revision is logged with what changed, and the
calculation that moves money is code with a test — not a model."**

---

## Pattern 31 — Credit scorecard assurance on a three-way differential oracle

**When to use it.** A lender asks for "an AI credit scorecard". **In most cases
the modelling layer is already built and permissively licensed, and proposing
to build it again is rework a reviewer will catch.** This pattern sells the
layer that is actually missing.

**What you adopt.** Three independent implementations of the same binning and
WOE mathematics, under compatible permissive licences:

| Component | Licence | ★ | Role |
|---|---|---|---|
| `guillermo-navas-palencia/optbinning` | Apache-2.0 | 538 | Optimal monotonic binning with constraints; batch and streaming; counterfactual explanations |
| `ShichenXie/scorecardpy` | MIT | 814 | End-to-end scorecard development |
| `amphibian-dev/toad` | MIT | 529 | Scorecard toolchain, feature selection |
| `itlubber/scorecardpipeline` | MIT | 266 | Pipeline modelling, rule mining, PMML export, Excel reporting |
| `eddyzzl/marvis-risk-agent` | MIT | 397 | **Design reference** for the agent surface: model development, validation, strategy workflows |

**The wiring.**

1. **Binning is computed by a library, never by the model.** Run the same
   feature set through `optbinning`, `scorecardpy` and `toad` and **diff the
   resulting bin edges and WOE values.** Three independent implementations of
   published mathematics give a differential oracle for free — the same
   construction as Patterns 16, 22, 26 and 28. Material disagreement on a
   feature is a signal about the *feature*, not about the libraries: it means
   the variable is unstable at the boundaries, and that is exactly what you
   want surfaced before the model is fit.
2. **Monotonicity and information value are the gate, and they are
   deterministic.** `optbinning` enforces monotonic constraints directly; make
   violation a build failure rather than a chart in a report. A scorecard that
   scores a worse borrower better is a fair-lending exposure, not a
   performance issue.
3. **Hold the oracle out properly.** Fit on train, select on validation, and
   keep a time-shifted out-of-time sample the agent never sees. A scorecard's
   oracle is only publishable because it is statistical — which means it is
   only valid if the holdout is genuinely held out.
4. **The agent's job is everything around the fit:** proposing candidate
   features with a stated rationale, explaining why a bin was merged, drafting
   the model development document, producing adverse-action reason codes from
   the WOE contributions, and monitoring drift per feature against the
   development sample. **Every claim cites a feature name and a bin index**;
   the verifier drops claims whose citation does not resolve.
5. **The model proposes, the constraint decides, the human signs.** No model
   output sets a cut-off, a bin edge, or an approval threshold.
6. **Append-only log keyed by model version and scoring date**, with the PMML
   export (`scorecardpipeline` produces one) as the immutable artefact of what
   was actually deployed.

**Regional note that changes the pitch.** Three of the four libraries are
**APAC-authored**, maintained, and widely used. In an APAC lending engagement,
the modelling stack is incumbent — **sell governance, drift monitoring,
adverse-action explanation and the supervisory evidence trail.** In North
America the same stack is adoptable but the regulatory frame is ECOA/Reg B
explainability, so lead with reason codes. In EMEA, `optbinning` is the local
asset and the frame is the AI Act's credit-scoring high-risk classification —
whose date this KB still has unresolved (2026-08-02 vs 2027-12-02).

---

## Pattern 24 addendum 2 (2026-11-25) — the licence probe, corrected a third time

Pattern 24 replaced byte bands with line counts after bytes misread
`moov-io/fincen`. **The line rule broke this pass on a larger asset, and a
second defect was found that no counting scheme can fix.** Both are
reproducible; both are now in the gate.

**Defect A — a contributor roster breaks the count.**
`lballabio/QuantLib`: licence at **`LICENSE.TXT`** (uppercase extension),
**239 lines / 8,960 B**, GitHub SPDX `NOASSERTION`. Published BSD-3 band ≈ 28
lines — **8.5× out**. Contents: 180 lines of contributor copyrights running to
`Copyright (C) 2026`, then attribution notes (Peter Jäckel's *Monte Carlo
Methods in Finance*, Argonne National Laboratory, the Joe–Kuo number sets),
then a verbatim three-clause BSD grant. **It is BSD-3-Clause**, and a
count-driven gate would have rejected a 7,804★ library.

**Defect B — a body grep for `GNU AFFERO` matches GPL-3.0.**
`FinancePy-Org/FinancePy` (3,239★): **673 lines / 35,148 B**, SPDX `GPL-3.0`,
title line `GNU GENERAL PUBLIC LICENSE` — and "GNU Affero General Public
License" appears at lines **552, 556 and 559**, because **GPL-3.0 §13 is titled
"Use with the GNU Affero General Public License."** Counts cannot separate
them: GPL-3 ≈ 673 lines, AGPL-3 ≈ 660, **13 apart**. Verified against a true
AGPL file — `Fincept-Corporation/FinceptTerminal`, title line `GNU AFFERO
GENERAL PUBLIC LICENSE`, 660 lines.

**This is the expensive confusion.** GPL-3.0 vs AGPL-3.0 is the difference
between shipping a modified binary with source and being obliged to publish
your source because you host the thing. Resolving AGPL as GPL creates an
unbudgeted obligation; resolving GPL as AGPL kills a usable asset.

**The corrected procedure.**

```bash
#!/bin/bash
# Pattern 24 licence probe, rev 3. Identify by TITLE LINE; counts only say "read it".
probe_licence() {
  local slug="$1" p out code body title lines
  # Filename tiers measured across nine passes of this KB:
  for p in LICENSE LICENSE.md LICENSE.txt LICENSE.TXT license license.txt \
           LICENCE LICENCE.md COPYING COPYING.txt NOTICE; do
    out=$(curl -s --max-time 25 -w '\n%{http_code}' \
          "https://raw.githubusercontent.com/$slug/HEAD/$p") || continue
    code=$(printf '%s' "$out" | tail -1)
    [ "$code" = "200" ] || continue
    body=$(printf '%s' "$out" | sed '$d')

    # 1. IDENTIFY: first non-blank line, whitespace stripped. This is the ruling.
    title=$(printf '%s' "$body" | grep -m1 -v '^[[:space:]]*$' | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')
    lines=$(printf '%s' "$body" | wc -l)

    case "$title" in
      "GNU AFFERO GENERAL PUBLIC LICENSE") echo "$slug AGPL-3.0 COPYLEFT-NETWORK ($p, $lines L)"; return;;
      "GNU GENERAL PUBLIC LICENSE")        echo "$slug GPL-3.0 COPYLEFT ($p, $lines L)";        return;;
      "GNU LESSER GENERAL PUBLIC LICENSE") echo "$slug LGPL COPYLEFT-WEAK ($p, $lines L)";      return;;
      "Mozilla Public License"*)           echo "$slug MPL-2.0 COPYLEFT-FILE ($p, $lines L)";   return;;
      "Apache License")                    echo "$slug Apache-2.0 PERMISSIVE ($p, $lines L)";    return;;
      "MIT License")                       echo "$slug MIT PERMISSIVE ($p, $lines L)";           return;;
    esac

    # 2. FALL BACK to a body marker ONLY for licences with no title line.
    #    BSD has none at all; MIT's header is sometimes omitted.
    #    Read the TAIL: a roster sits at the top, the grant at the bottom.
    if printf '%s' "$body" | grep -q "Redistribution and use in source and binary forms"; then
      if printf '%s' "$body" | grep -q "Neither the name"; then
        echo "$slug BSD-3-Clause PERMISSIVE ($p, $lines L)"
      else
        echo "$slug BSD-2-Clause PERMISSIVE ($p, $lines L)"
      fi
      return
    fi
    printf '%s' "$body" | grep -q "Permission is hereby granted" && {
      echo "$slug MIT PERMISSIVE ($p, $lines L)"; return; }

    echo "$slug UNRESOLVED-READ-IT-BY-HAND ($p, $lines L, title='$title')"
    return
  done
  echo "$slug NO-LICENCE-FILE-AT-ANY-PROBED-PATH -- see absence rule below"
}
```

**Rules that go with it, and they are the part that matters more than the
script:**

- **Never grep the body for `AFFERO`.** GPL-3.0 §13 names it. Title line only.
- **Never treat a count as an identification.** A count out of band means
  *read the file*, in both directions: **below** band suggests truncation,
  **above** band suggests prepended text — a copyright roster, a preamble, or
  added terms that change the grant. Both must be read.
- **`wc -l` counts terminators**, so canonical Apache-2.0 reads **200 or 201**
  depending on the trailing newline. The band is 200–201.
- **Read the tail to confirm a BSD or MIT grant.** The roster is at the top.
- **Probe every filename tier.** Measured across nine passes: `LICENSE`,
  `LICENSE.md` (`ledger/ledger`), `LICENSE.txt` (Strata), **`LICENSE.TXT`**
  (QuantLib), **`license.txt`** (ORE), **`COPYING`** (`opencbdc-tx`), plus case
  variants. Three of these were added by this pass alone.
- **Absence is only measurable with a control.** A repo that keeps no files at
  the repository root (`OpenPeppol/peppol-bis-invoice-3`) returns 404 for
  every path, and `raw.githubusercontent.com` cannot distinguish "no licence"
  from "nothing at this path". Record **licence not determinable**, never
  "unlicensed", unless a control file in the same repo returned 200.
- **`NOASSERTION` is not a finding.** Five consecutive passes of this KB have
  resolved it to a real permissive grant — this pass: QuantLib (BSD-3 behind a
  roster), ORE (BSD at a lowercase filename), `opencbdc-tx` (MIT at `COPYING`).
- **A repo `search/repositories` refuses is not absent.** `OpenGamma` returns
  HTTP 422 for both `repo:` and `org:` queries while `ls-remote` resolves 3,029
  refs and the licence file serves canonical Apache-2.0. **`ls-remote` is the
  only existence oracle.**

**Where to run it:** on every candidate **before** the prototype, not after.
This pass found three high-traction copyleft assets sitting exactly where a
developer reaches first — `FinancePy` (3,239★, GPL-3.0, the easiest
`pip install` in derivatives pricing), `FinceptTerminal` (34,209★, AGPL-3.0)
and `frtb-net/FRTB` (the only FRTB calculator in existence, AGPL-3.0). Each
one is a week of rework if it is found at review instead of at selection.

**This script was executed, not just written.** Ten cases, including both
defects it exists to fix:

| Slug | Probe output | Why it is in the test set |
|---|---|---|
| `lballabio/QuantLib` | `BSD-3-Clause PERMISSIVE (LICENSE.TXT, 239 L)` | **Defect A** — 239 lines against a 28-line band, resolved correctly |
| `FinancePy-Org/FinancePy` | `GPL-3.0 COPYLEFT (LICENSE, 673 L)` | **Defect B** — body names Affero, title line rules it GPL |
| `Fincept-Corporation/FinceptTerminal` | `AGPL-3.0 COPYLEFT-NETWORK (LICENSE, 660 L)` | The true AGPL control for defect B |
| `OpenGamma/Strata` | `Apache-2.0 PERMISSIVE (LICENSE.txt, 201 L)` | Repo that `search/repositories` refuses with 422 |
| `OpenSourceRisk/Engine` | `BSD-3-Clause PERMISSIVE (license.txt, 29 L)` | All-lowercase filename tier |
| `mit-dci/opencbdc-tx` | `MIT PERMISSIVE (COPYING, 21 L)` | `COPYING` filename tier |
| `danielep71/K-SACCR` | `MPL-2.0 COPYLEFT-FILE (LICENSE, 372 L)` | File-level copyleft, correctly separated from the others |
| `NickCrews/mismo` | `LGPL COPYLEFT-WEAK (LICENSE.txt, 70 L)` | **70 lines, not the 187 this KB had recorded** — LGPL ships as a short additional-permissions grant over GPL as well as as full text, so the LGPL band is bimodal. The title line resolved it either way |
| `ShichenXie/scorecardpy` | `MIT PERMISSIVE (LICENSE, 20 L)` | MIT band is 20–21 lines (trailing newline) |
| `wilsonfreitas/awesome-quant` | `NO-LICENCE-FILE-AT-ANY-PROBED-PATH` | 30,903★ and genuinely unlicensed — the absence rule applies, and a control file is needed before calling it unlicensed rather than not determinable |

**Terminology note:** ORE describes its own licence as "Modified BSD" and the
probe returns `BSD-3-Clause`. These are the same grant — BSD with the
advertising clause removed. Both names appear in this KB; neither is an error.

## Pattern 12 — Counterparty-emissions estimation for EBA Pillar 3 (the data-scissors pattern)

**Who it is for.** A bank inside EBA/GL/2025/01 (large institutions since
**11-Jan-2026**, SNCIs by **11-Jan-2027**) that must populate Pillar 3 ESG
templates with counterparty Scope 1/2/3 and financed-emissions intensity by
sector — from a counterparty population that Omnibus I (Directive (EU)
2026/470) just released from reporting it.

**Why build rather than adopt.** Apply this KB's publishable-oracle test: the
artefact that decides whether an estimate is right is *the bank's own
counterparty book under its own supervisor's discretion*. It cannot be sent to
a public repo. **Therefore no permissive incumbent exists and none will
appear** — which the measurement confirms: the entire agent tier of this plane
has a median of 1 star.

**Wiring, all Apache-2.0 unless noted.**

| Step | Component | Why this one |
|---|---|---|
| 1. Ingest | https://github.com/os-climate/osc-transformer-presteps | PDF → structured JSON. This is the step that actually breaks on real filings; it is already written |
| 2. Deterministic pass | https://github.com/os-climate/osc-rule-based-extractor | Rules **first**. Every datapoint a rule can resolve is a datapoint a model cannot hallucinate |
| 3. Model pass | https://github.com/os-climate/osc-transformer-based-extractor | Runs **only** on what step 2 left unresolved |
| 4. Entity resolution | *(build)* — `os-climate/financial-entity-cleaner` is **ARCHIVED**; read it for method, do not depend on it | Counterparty matching is where financed-emissions numbers go wrong |
| 5. Exchange schema | https://github.com/openccf/openccf-data-model (CC0-1.0) | Public-domain carbon-footprint exchange model; no attribution condition at all |
| 6. Filing validation | https://github.com/Arelle/Arelle (Apache-2.0 by reference) | Validate what you emit. **Inspect the specific plug-in's licence** — Arelle's plug-ins carry author-specific terms in each `__init__.py` |

**Mandatory controls.**

- `needs_review` is **non-optional** on every datapoint that enters a Pillar 3 template, and on every proxy. A supervisor will ask which numbers were estimated; the answer must be a field, not a recollection.
- Record, per datapoint: source document, extraction method (rule vs model), and whether the counterparty had a reporting obligation at all. **Post-Omnibus, "no disclosure" and "non-compliance" are different facts** and conflating them is the error this pattern exists to prevent.
- Do **not** wire `databricks-industry-solutions/csrd_assistant`. It forbids derivative works, is Databricks-platform-locked, and terminates with a deletion obligation.

**Sell it in NA too, differently.** There is no US federal duty (90 FR 51756).
Sell the same pipeline as a **counterparty-data inventory** driven by EU/APAC
lenders and investors, plus California SB 253's live **10-Nov-2026** deadline.

---

## Pattern 13 — Physical-risk valuation on `physrisk`, deployed as a service

**Who it is for.** Any lender, insurer or asset owner that must put a number on
physical climate exposure — EMEA under EBA/GL/2025/01's physical-risk
concentration, Brazil under BCB 586, APAC under AASB S2 or SSBJ.

**Why adopt rather than build.** Inverse of Pattern 12. The oracle here is
*public climate science*, the hazard indicator sets are publishable, and the
fixtures commit. So the permissive supply is mature — and a tier-1 bank is
already insourcing on it: a June-2026 FINOS talk by **Joe Moorhouse of BNP
Paribas**, *"Physical risk and resilience: using open-source to bring the
system in-house"*, describes the project as a co-operative building
**pre-competitive** blocks. **There is no platform decision to argue.**

**Wiring, all Apache-2.0, all byte-verified and ls-remote-live.**

```
os-climate/hazard                 ->  hazard indicator onboarding/derivation
        |
        v
os-climate/physrisk               ->  the calculation engine            (72*)
        |
        +--> os-climate/osc-physrisk-financial  ->  hazard to financial impact
        |
        +--> os-climate/physrisk-api            ->  expose as a service
                     |
                     v
             os-climate/physrisk-ui             ->  React front end
```

Schemas from `os-climate/osc-physrisk-metadata` (Apache-2.0 **behind a 23-byte
REUSE pointer** — the grant is real, it is at `LICENSES/Apache-2.0.txt`).
Deployment scaffolding in `os-climate/osc-physrisk-deployment` (quiet since
2025-01-22). Crop-specific vulnerability in `os-climate/physrisk-crop`
(live-but-quiet, 2024-06-26) — relevant to LATAM agribusiness lending.

**Cross-check, do not replace:** `bloomberg/climate-credit-risk` (Apache-2.0)
for the credit-portfolio view, and `CLIMAAX/crabook` (21★) as methodology
reading — **its Apache-2.0 is asserted by the API and was not confirmed by
byte-read at nine probed paths**, so read it, do not vendor it.

**Three things not to wire, each of which looks right:**

- `os-climate/ITR` — **ARCHIVED** 2026-07-10, with `ITR-examples` and `ITR_api`. The portfolio-alignment layer is gone.
- `hyperledger-labs/blockchain-carbon-accounting` — 220★ and **ARCHIVED**.
- `os-climate/OS-Climate-Community-Hub` — 133★, the org's most-starred repo, and it is a **collaboration space, not code**.

---

## Pattern 14 — Brazil GRSAC open-data publisher (LATAM, with a statutory date)

**Who it is for.** A Brazilian institution in **segments S1–S4** under
**Resolução BCB 586 (4-Sep-2026)** and **Instrução Normativa BCB 772/2026**,
phased from **1-Jan-2027**.

**Why this is the most billable sustainable-finance requirement in any region
this pass measured.** BCB 586 does not ask for a PDF. It aligns GRSAC to the
**ISSB** standards, prescribes standardised tables on governance, strategy,
risk management and metrics, and requires the information to be **available in
open-data format to Central Bank specification**. "Open data to a regulator's
specification" is a published, schema-conformant dataset — pipeline,
validation and provenance work with a deadline attached.

**Wiring.**

| Step | Component | Role |
|---|---|---|
| Physical-risk metrics | Pattern 13's `physrisk` stack | The quantitative metrics GRSAC's metrics table needs |
| Counterparty emissions | Pattern 12's extraction chain | The portfolio-side numbers |
| ISSB-shaped output | *(build against the BCB specification)* | CBPS 01/02 are the Brazilian IFRS S1/S2; **the climate content of CBPS 02 was not changed by CVM 244**, so the taxonomy work is reusable across both regimes |
| Schema validation | https://github.com/Arelle/Arelle | Validate the structured output before it is published |
| Agribusiness exposure | https://github.com/os-climate/physrisk-crop | Crop vulnerability — materially relevant to Brazilian lending books |

**The briefing note that earns the engagement.** Tell the client both halves:
**CVM 244 relieved them as an issuer and BCB 586 bound them as a bank.** A
single-source reading of 2026 Brazilian regulation produces precisely the wrong
conclusion, and the two instruments are four months apart.

**Reusability:** the same ISSB-shaped output serves Mexico's **voluntary**
ISSB-aligned bank guide (World Bank/Banxico, 21-Oct-2026) and any APAC entity
under AASB S2 or SSBJ. **Build once against ISSB, publish per jurisdiction** —
that is the only part of this plane that is genuinely jurisdiction-portable.

---

## Pattern 15 — ESRS/CSRD filing validation for the population still in scope

**Who it is for.** The companies still inside CSRD after Omnibus I — above
**1,000 employees and €450M turnover** — and the banks and auditors that
consume their filings. Smaller: ~10–20% of the previously in-scope population.

**Wiring.**

| Step | Component | Licence | Note |
|---|---|---|---|
| XBRL platform | https://github.com/Arelle/Arelle | Apache-2.0 by reference | 262★, pushed 2026-11-27, branch `master` |
| ESEF validation | Arelle `validate/ESEF` plug-in | **per-plug-in terms** | Documented: takes a report package + taxonomy package |
| ESRS structures | https://github.com/aimabel-ai/esrs-xbrl-parser | ISC | 12★, the only permissive ESRS-specific code located, **dormant ~24 months** |

**Two refusals this pattern must carry, written so they reach the SOW:**

1. **Do not promise ESRS validation on Arelle.** ESEF support is documented; **ESRS support is not**. The only evidence located is a 2024 mailing-list thread referencing a Eurofiling presentation about a *draft* taxonomy. Test against the taxonomy the client actually files before the proposal commits.
2. **Do not treat Arelle's licence as covering the plug-in you run.** Its notice states plug-ins "have author-specific licensing terms noted in each `__init__.py` header and `__pluginInfo__` structure". SEC-contributed modules are additionally US-government work, "not subject to domestic copyright protection. 17 U.S.C. 105."

**Scope honestly.** Mandatory sector-specific ESRS were **removed** by Omnibus I
and mandatory reasonable assurance was **dropped**. A proposal built on
sector-specific ESRS or on an assurance mandate is selling a requirement that
no longer exists.

## Pattern 32 — Open-finance conformance assurance as a product (the licensed-oracle pattern)

**Where it applies.** Any client that must certify an open-banking or
open-finance implementation: a bank standing up a data-holder API, a fintech
becoming an accredited data recipient, or a vendor whose product must pass
certification in more than one jurisdiction.

**Why this one is sellable and most assurance work is not.** The artefact that
decides correctness is permissively licensed, so it can be **embedded in a
Globant deliverable** rather than merely run as someone else's tool. That is
not true of the specifications it tests — three of the five jurisdictions
measured publish their specs with no licence at all.

**Wiring, concretely.**

1. **Oracle layer — pick by jurisdiction, all licensed:**
   - Security/FAPI, everywhere: [`gitlab.com/openid/conformance-suite`](https://gitlab.com/openid/conformance-suite)
     (MIT, 25,237 refs, last commit 2026-11-28). **Note it is on GitLab**, not
     GitHub.
   - UK functional behaviour: [`OpenBankingUK/conformance-suite`](https://github.com/OpenBankingUK/conformance-suite)
     (MIT, Docker image, 2026-11-18) plus
     [`OpenBankingUK/conformance-dcr`](https://github.com/OpenBankingUK/conformance-dcr)
     (MIT) for Dynamic Client Registration.
   - Australia: [`ConsumerDataStandardsAustralia/standards-testing`](https://github.com/ConsumerDataStandardsAustralia/standards-testing) (MIT).
   - India AA: [`Sahamati/certification-framework`](https://github.com/Sahamati/certification-framework)
     (Apache-2.0) — licensed, but last touched 2025-05-27; budget to maintain it.
2. **Environment layer — the Australian MIT mock ecosystem**, even for
   non-Australian work, used as a harness:
   [`mock-register`](https://github.com/ConsumerDataRight/mock-register) +
   [`mock-data-holder`](https://github.com/ConsumerDataRight/mock-data-holder) +
   [`mock-data-recipient`](https://github.com/ConsumerDataRight/mock-data-recipient) +
   [`authorisation-server`](https://github.com/ConsumerDataRight/authorisation-server)
   (all MIT, all re-released 2026-10-15). Swap the payload schemas; keep the
   topology and the consent model.
3. **Identity layer:** [`adorsys/keycloak-config-cli`](https://github.com/adorsys/keycloak-config-cli)
   (Apache-2.0, 1,227★, 2026-11-24) to configure the FAPI-compliant
   authorisation server declaratively, so the conformance run is reproducible
   from source rather than from somebody's console clicks.
4. **CI layer:** every oracle above runs headless. Wire them as required checks
   so a failed certification criterion blocks a merge. **This is the
   deliverable** — not a report, a gate.
5. **Agent layer, optional and last:** an MCP server over the client's own
   sandbox (shape of [`noskillish/bankmcp`](https://github.com/noskillish/bankmcp),
   MIT) so an agent can explore and explain failures. Add it only after step 4
   passes; an agent over an unverified implementation produces confident prose
   about broken APIs.

**Licence boundaries to state in the SOW.** The oracles are MIT/Apache and may
be embedded. The **UK Read/Write specifications, the India AA core standard and
the entire Brazilian corpus carry no licence** — implement against them, never
redistribute them inside the deliverable. Do not vendor
`OpenBanking-Brasil/openapi` into a client repository.

**Pricing note.** Jurisdiction count, not endpoint count, is the cost driver:
the FAPI layer is shared, the functional layer is not.

---

## Pattern 33 — Brazil Open Finance implementation against an unlicensed corpus

**Where it applies.** Brazilian engagements — the ecosystem is mandatory for
participants and one of the largest in the world by participant count, so this
is high-volume work.

**The constraint that shapes the whole engagement.** Brazil publishes
everything and licenses nothing: 33 of 35 repositories in
`org:OpenBanking-Brasil` carry no licence, and **4 of 4 probed have no licence
file of any name** — including
[`OpenBanking-Brasil/conformance`](https://github.com/OpenBanking-Brasil/conformance)
(2,037 refs, pushed 2026-11-27, i.e. intensely alive) and
[`specs-seguranca`](https://github.com/OpenBanking-Brasil/specs-seguranca)
(409 refs, 69★).

**Wiring.**

1. **Read, do not vendor.** Use
   [`OpenBanking-Brasil/openapi`](https://github.com/OpenBanking-Brasil/openapi)
   and `specs-seguranca` as the authoritative reference. Keep them in a
   reference checkout **outside** the client's product repository, pinned by
   commit for auditability.
2. **Generate, then own.** Produce client/server stubs from the OpenAPI
   documents into the client's repo as **the client's** generated code, with the
   generation step recorded. The spec stays out; the output is the client's.
3. **Use the live conformance repo as the test inventory.** `conformance`
   carries the conformance tables and phase data — read it to know exactly what
   will be tested, and mirror each case as a test you own.
4. **Run FAPI from the licensed oracle.** Brazilian certification runs on the
   OpenID Foundation suite: [`gitlab.com/openid/conformance-suite`](https://gitlab.com/openid/conformance-suite)
   (MIT) is the piece you may embed, and it is the same engine the official
   process uses.
5. **Domain model shortcut, with eyes open:**
   [`zdzcode-projects/ZDZCode.OpenFinanceBrasil.Domain`](https://github.com/zdzcode-projects/ZDZCode.OpenFinanceBrasil.Domain)
   (MIT, 6★) is a .NET OFB domain model — permissive, tiny, and last touched
   2023-08. Adopt as code you will maintain, or read and discard.
6. **Agentic surface for the Spanish/Portuguese-speaking stack:**
   [`codespar/mcp-dev-latam`](https://github.com/codespar/mcp-dev-latam)
   (MIT, 278★) covers commerce and payment APIs across six LATAM countries plus
   four agentic payment protocols.

**Put the legal review in the plan and the price.** The deliverable is the
client's own certified implementation plus a test suite you may license. The
specification corpus is not yours to resell, and a client asking for "the spec
bundled in" is asking for the one thing this pattern forbids.

---

## Pattern 34 — Personal-finance agent on open-banking rails, with the aggregator priced as a vendor

**Where it applies.** Retail banks, neobanks and wealth apps that want an
assistant over real balances and transactions — the use case
`bankmcp`, `EU-Open-Banking-MCP`, `bank-mcp` and `fungible` were each built for
independently, which is itself evidence of demand.

**Wiring, by region, with the boundary made explicit.**

| Layer | EMEA | North America | LATAM |
|---|---|---|---|
| Agent/MCP surface | [`noskillish/bankmcp`](https://github.com/noskillish/bankmcp) (MIT, 336★) or [`cver-me/EU-Open-Banking-MCP`](https://github.com/cver-me/EU-Open-Banking-MCP) (MIT, Cloudflare Workers) | [`tomfunk/fungible`](https://github.com/tomfunk/fungible) (MIT, 114★; TUI + desktop + MCP) | [`codespar/mcp-dev-latam`](https://github.com/codespar/mcp-dev-latam) (MIT, 278★) |
| Multi-provider option | [`elcukro/bank-mcp`](https://github.com/elcukro/bank-mcp) (MIT, 5 providers, 15,000+ institutions) | same repo covers US | [`fintoc-com/fintoc-python`](https://github.com/fintoc-com/fintoc-python) (BSD-3, 83★, 2026-11-24) |
| Build-time acceleration | — | [`plaid/ai-coding-toolkit`](https://github.com/plaid/ai-coding-toolkit) (MIT — mock data + docs search, **not** account access) | — |
| **Regulated access** | **Commercial: authorised TPP / aggregator** | **Commercial: Plaid or peer** | **Commercial: Fintoc, Pluggy, Belvo** |

**The one architectural rule.** The MIT layer stops at the regulated-access
boundary. Three independently authored EMEA servers all route through the same
commercial aggregator because PSD2 account access requires an authorised TPP
and **a licence to operate cannot be forked.** So:

1. Put the aggregator contract on slide one as a vendor line item with its own
   cost and SLA. It is not a library and it will not be removed by better
   engineering.
2. Build everything above it — categorisation, reconciliation, forecasting,
   consent UX, agent tools — as owned code on the MIT substrate.
3. Keep the agent **read-only** at first, as all four reference repos do. None
   of them initiate payments, and that is a deliberate risk posture worth
   inheriting rather than re-deciding.
4. Verify against a conformance oracle (Pattern 32) before connecting live
   data. An agent that reasons over a non-conformant API is confidently wrong.

**Do not use** [`craigdsouza/account-aggregator-india-mcp`](https://github.com/craigdsouza/account-aggregator-india-mcp)
(no licence file, byte-verified) or
[`apelabs-dev/hermes-finance`](https://github.com/apelabs-dev/hermes-finance)
(AGPL-3.0) in client work, and do not present
[`Borelli-7/berlin-group-spec-mcp-g`](https://github.com/Borelli-7/berlin-group-spec-mcp-g)
as a Berlin Group compliance oracle — its shipped corpus is **synthetic and
marked `authority: test`** by its own README. The engine is the asset; the
corpus is the work.

---

## Pattern 24 addendum 3 (2026-11-29) — the licence probe, corrected a fourth time

Three corrections, all from assets verified this pass, all of which would have
produced wrong rows.

**1. Identify by the grant sentence, not the first line.** Passes 6-10 settled
on "identify by title line". Four permissive assets this pass have no title
line: `OpenBankingUK/conformance-suite` and `conformance-dcr` open with
`Copyright 2019/2020 Open Banking Limited`; `gitlab.com/openid/conformance-suite`
opens with `This software is provided 'as is' with no support.`;
`fintoc-com/fintoc-python` opens with a copyright line containing Markdown link
syntax. Match the operative text instead:

```
Permission is hereby granted, free of charge            -> MIT / ISC family
Redistribution and use in source and binary forms       -> BSD (count the
   + "All rights reserved" + N numbered conditions         conditions: 3 or 2)
Licensed under the Apache License, Version 2.0          -> Apache-2.0
   (canonical file: 201 L / 11,357 B)
Title line "GNU AFFERO GENERAL PUBLIC LICENSE"          -> AGPL-3.0, and ONLY
   (~661 L / ~34.5 KB)                                     the title separates
                                                           it from GPL-3.0
```

Keep the title-line rule for copyleft; it worked again on `adorsys/xs2a` and
`OpenBankProject/OBP-API`, both resolved as AGPL-3.0 at 661 L / ~34.5 KB.

**2. Match the filename case-insensitively and allow the British spelling.**
Use `grep -iE '^(licen[sc]e|copying)'`. A probe matching only `LICENSE*` would
have discarded **343★ of MIT-licensed national standard** —
`ConsumerDataStandardsAustralia/standards` keeps its grant in `LICENCE.md`, with
a C, and holds no `LICENSE*` file at all.

**3. The channel changed.** `gh api repos/{owner}/{repo}` returns **403** for
this session and `raw.githubusercontent.com` returns **404**. Byte verification
now runs as:

```bash
git clone -q --depth 1 --filter=blob:none --no-checkout \
    "https://github.com/$REPO" "$DIR"       # or gitlab.com
cd "$DIR"
F=$(git ls-tree --name-only HEAD | grep -iE '^(licen[sc]e|copying)' | head -1)
git show "HEAD:$F"                          # the bytes
git log -1 --format=%cI HEAD                # real last-commit date
```

Ten assets were verified this way in one pass. It also works against GitLab,
which matters because this plane's most important repository is there.

**4. The reason all of this is worth the trouble, measured.** Of four
repositories in `org:ConsumerDataStandardsAustralia` labelled `NOASSERTION` or
`NONE` by the API and probed this pass, **three are byte-verified MIT**. Of four
repositories in `org:OpenBanking-Brasil` labelled `NONE` and probed this pass,
**four are genuinely unlicensed.** Identical API label, opposite ground truth,
and the difference decides whether a national standard can ship inside a client
deliverable.

## Pattern 35 — The contact-state ledger: the artefact four regulators independently require

**The pattern that N87 names.** Four regions constrain post-default collections
four different ways and all four need the same record. Build the record, not a
model.

**What it is.** A durable, portable, per-debtor state record — **vulnerability
status plus contact history** — that crosses team, channel and system boundaries
and is retained for the statutory period. It answers exactly one question:
*may this contact be made, and on what basis?*

**Wiring, concretely:**

1. **Contact event log, channel-agnostic.** Every voice call, SMS, email, chat
   and portal message, keyed **per debt** (not per customer — Reg F's
   presumption is per debt). Reg F counts *calls*; CONC 7.3 and CDC art. 54-C IV
   judge the *whole treatment*; so log everything and evaluate per rule.
2. **The Reg F counter.** Enforce the **7-calls-in-7-days** presumption and the
   **7-days-after-a-conversation** bar. Both are rebuttable, so the ledger
   records the **rebuttal basis** alongside the decision, or the record is
   worthless in an examination.
3. **The vulnerability flag, write-once and carry-forward.** This is the control
   that matters. Australia's consumer advocates measured that the flag is lost
   when an account is referred from hardship back to collections; Brazil's
   statute makes escalation-to-human on vulnerability signals a legal
   requirement. **The flag must be an attribute of the debt record, not of the
   team's queue** — that single design decision is the whole pattern.
4. **Escalation trigger.** On a vulnerability signal, automated handling stops
   and routes to a person (*escalonamento automático*). Signals are logged with
   the decision so the escalation itself is evidence.
5. **Retention.** §1006.100 requires compliance records to 3 years after last
   collection activity; other jurisdictions differ. **Retention is a
   jurisdiction parameter, not a constant.**
6. **Disclosure content** from `cfpb/debt-collection-files` (CC0-1.0) — the
   model validation notice as published by the agency that mandates it, so the
   notice is not re-drafted by a vendor.

**Written refusals — state these to the client before build:**

- It does **not** decide a settlement amount.
- It does **not** score the debtor. (Scoring is the pre-default plane and this
  KB already holds four permissive libraries for it; conflating them is the
  error `DavieObi/Smart-Loan-Recovery-System` makes by name.)
- It does **not** initiate contact. It emits **PERMIT / DENY plus a reason** on a
  contact another system proposes.
- It does **not** create a consumer-facing model disclosure, because none of the
  four instruments requires one — inventing one manufactures a duty the client
  never accepted.

**Parameterised by jurisdiction**, because the cap is American, the vulnerability
duty is Brazilian and British, the supervisory review is Australian, and the
retention period is statutory and differs in each.

**Why it sells.** It is testable before it is trusted, it produces the evidence
an examiner asks for, and it is the one thing on this plane with **no open-source
competitor and no vendor lock** — see N79.

## Pattern 36 — Post-default register identity on a common schema (the N78 deliverable)

**The premise.** N78 established that register-tier open source scales with the
register's geographic reach, so on a plane with ~50 national insolvency
registers no artefact accumulates. **The clients are nearly free; the schema is
the product.**

**Wiring:**

1. **Thin client per register**, using the five existing MIT examples as the
   worked shape rather than as dependencies:
   - https://github.com/AsisTeam/isir — Czech **ISIR** (PHP, `master`)
   - https://github.com/NDelventhal/InsolvencyAnnouncementsGer — German
     insolvency announcements (Python)
   - https://github.com/datadmon/uk-insolvency-monitor — **The Gazette**
     (Python, pushed 2026-11-10)
   - https://github.com/baverstockj/IRR_Demo — UK **Individual Insolvency
     Register** (Python)
   - https://github.com/joenobody25/bankruptcy-discharge-screener — US federal
     districts, §1328(f) (Python)
   - https://github.com/Nolpak14/getregdata — business registries (JS, pushed
     2026-11-27)
2. **One normalised event schema** behind them all:
   `{subject identity, register, proceeding type, status, effective date,
   discharge or stay effect, source citation}`. **This is the deliverable.** It
   does not exist in open source — N78's falsifier searched for it and found
   nothing.
3. **Source citation is mandatory per event**, because the downstream use is
   evidential and a register entry is the only defensible basis for stopping
   collection activity.

**Stop line — and it is the architectural point.** The pipeline establishes
**whether a proceeding exists and what it bars.** It does **not** decide whether
to pursue the debt. The discharge or stay *effect* is a legal conclusion:
`joenobody25/bankruptcy-discharge-screener` frames its own output as
**screening**, not adjudication, and the deliverable must keep that framing.

**Where to build it first.** EMEA, where a servicer authorised under Directive
(EU) 2021/2167 operates across precisely these registers, and five of the six
client examples already exist. **Then Brazil, where no client exists at all and
the statute guarantees the demand.**

## Pattern 37 — Collections fair-lending assurance on the supervisor's own published method

**The publishable-oracle thesis landing on new ground.** Correctness decided
outside the institution ✓ — **the regulator published the method**. Decision
artefact freely publishable ✓ — **CC0-1.0**. Fixture small enough to commit ✓.

**Wiring:**

1. **The oracle:** https://github.com/cfpb/proxy-methodology (CC0-1.0, 75★,
   Stata) — the CFPB's own BISG proxy for race and ethnicity, as used in
   fair-lending analysis.
2. **The subject:** the client's collections *treatment* assignment — who gets
   called, who gets a plan offered, who gets escalated, who gets sued.
3. **The test:** disparate-impact measurement of treatment assignment, run
   against **the supervisor's method rather than a vendor's**, so the result is
   arguable in an examination instead of being a vendor's claim about itself.
4. **The fixture:** committed, versioned, and small — the posture P29 established
   (*the fixture IS the deliverable*).
5. **The evidence pack** joins P35's ledger, because frequency fairness and
   treatment fairness are different tests over the same log.

**🔴 The limit, stated up front, because it is this plane's signature.** The
oracle answers **who was treated unequally**. It does **not** answer **whether
the treatment was right**. No published oracle exists for the second question —
which is precisely why the collections decision tier has no licences (N79) and
why P35 refuses to decide settlement amounts. **Scope the engagement to the
question the oracle can answer and say plainly that the other one is open.**

## Pattern 38 — The statutory calculator: an agent interface over a model-free core

**Plane:** retirement income, any jurisdiction. **Origin:** pass 13 (2026-11-30).

**The observation this is built on.** The best artefact on the retirement plane,
`dma9527/irs-taxpayer-mcp` (**MIT**, 1,063 B `223d8b4ffa9a`, 15★, 2026-11-24),
presents **45 MCP tools** over deterministic US individual tax estimates and
states in its own description that it **"never calls a model"** and is **"not
filing software"**. It is the first artefact in this KB where the author
deliberately separated the *agent* layer from the *decision* layer, and it is
correct to do so here: a contribution cap, a Roth catch-up threshold, an RMD
factor and a benefit formula are **fixed by statute and computed, not inferred**.

### Wiring

| Layer | Component | Licence | Why this one |
|---|---|---|---|
| Agent / tool surface | `dma9527/irs-taxpayer-mcp` as the **shape to copy**, not a dependency | MIT | 45 MCP tools over a deterministic core; the refusal is in the README |
| Statutory arithmetic (US) | `PSLmodels/Tax-Calculator` | **CC0** (1,299 B, `a9d0c8f1c8b6`) | 324★, federal income + payroll/Social Security contribution base. No obligations at all |
| Parameter versioning | `PSLmodels/ParamTools` | **MIT** (1,067 B, `bdddb2808578`) | **This is what makes a scenario reproducible** — statute changes by year, so parameters are data with a vintage |
| Cashflow projection | `acturtle/cashflower` | **MIT** (1,055 B, `3d95837865d7`) | 64★, standalone Python actuarial cashflow engine; no `modelx` dependency |
| Decumulation draw rules | `wichtounet/swr-calculator` | **MIT** (1,085 B, `1db54d6af5be`) | 74★, the highest-starred on-plane permissive artefact |
| Member-level benefit rules (non-US) | `PolicyEngine/policyengine-*` **behind its MIT adapters** | **AGPL-3.0 core** | 🔴 **Wrap via `policyengine-claude` / `policyengine-taxsim` / `microdf` (all MIT) — do NOT embed the AGPL core** |
| Reform / system-level questions | `PSLmodels/OG-Core` + `OG-USA` / `OG-UK` | **CC0** (7,047 B / 1,283 B) | Overlapping-generations GE. Answers *system* questions only |

### The architectural rule

**The model collects inputs and explains the output. It never produces the
number.** Every figure the member sees traces to a statutory parameter with a
vintage, computed by code that can be tested against the statute today. The LLM's
jobs are: elicit missing inputs, select the applicable rule set, and render the
explanation — each of which is checkable.

### Four written refusals

1. **Does not produce a benefit, contribution or tax figure from a model.** Every
   number is computed; if the computation is unavailable the answer is "cannot
   compute", never an estimate.
2. **Does not recommend annuitisation, a withdrawal rate, or a deferral
   decision.** Those have no oracle (see P38's note below) — it presents computed
   consequences of options the member or adviser names.
3. **Does not file, submit or transact.** Same boundary `irs-taxpayer-mcp` draws.
4. **Does not embed an AGPL rules engine.** Where member-level rules are needed
   outside the CC0/MIT set, it calls them across a process boundary through the
   MIT adapters, and the deployment records which engine version answered.

### Why the refusals are commercial, not cautious

**A decumulation recommendation's oracle arrives after the member is dead** —
realised once, per person, decades later, never published. There is no fixture,
so **any accuracy claim for an advisory retirement model is unfalsifiable by
construction**, not merely unverified. A statutory computation's claim is
testable. P38 sells the testable half and says plainly that the other half is
judgment.

---

## Pattern 39 — The vulnerability flag as a member attribute, generalised off the collections plane

**Plane:** retirement / superannuation member communications. **Region:** APAC
first (Australia), then anywhere with a vulnerability duty. **Origin:** pass 13,
generalising **P35** after a cross-pass convergence.

**Why this exists.** P35 built a contact-state ledger for collections, whose
central design decision was that **the vulnerability flag is a write-once
carry-forward attribute of the *debt record*, not of the team's queue**. Pass 13
found the same defect, in the same region, on an unrelated plane — and this time
**the regulator wrote it down**:

> **ASIC REP 818: some superannuation trustees used one-size-fits-all retirement
> communications, and *none* had developed tailored communications for vulnerable
> members.**

Pass 12's collections instance was a consumer-advocate submission (labelled as
such). This one is a **regulator's own finding**, which is stronger evidence, and
it sits against an obligation **in force since 1 July 2022** — the Australian
retirement income covenant — that ASIC and APRA have both signalled they intend
to enforce **as implementation, not documentation**.

### The pattern

**Make vulnerability an attribute of the member record and make every outbound
communication a function of it.**

| Element | Specification |
|---|---|
| Flag ownership | Attribute of the **member**, not of the campaign, segment or queue. Write-once, carry-forward, survives team and system boundaries |
| Communication binding | Every outbound retirement communication resolves its template, channel, timing and reading level **from the member's flag state at send time** — not from a list built earlier |
| Evidence of operation | Each send logs: flag state read, template selected, **and the rule that selected it**. This is what converts a documented strategy into an **operationalised** one, which is the stated breach boundary under the SIS Act covenants |
| Escalation | A vulnerability signal detected in any channel escalates to a human and **writes back to the member record**, so the next send inherits it |
| Retention | Jurisdiction parameter, not a constant (carried from P35) |
| Reporting hook | Emits the per-member retirement-product and treatment fields APRA's **Retirement Reporting Framework** proposes to publish annually **from 2028** |

### Written refusals

1. **Does not infer vulnerability from a model.** It carries a flag set by a
   human, a disclosure, or a documented rule. A model-inferred vulnerability
   label is a new risk, not a control.
2. **Does not decide the member's retirement strategy.** It decides **how** the
   member is communicated with, never **what** they should do.
3. **Does not delete or downgrade a flag automatically.** Write-once
   carry-forward; removal is a logged human act.

### Stop line

P39 proves that the communication *reached the right member in the right form
with the reason recorded*. It does **not** prove the strategy was suitable — that
has no oracle. Scope the engagement to the question the evidence can answer.

---

## Pattern 40 — The generational-fund glide path as a specification, for Chile's 1 April 2027 mandate

**Plane:** target-date / generational funds. **Region:** LATAM (Chile), reusable
wherever a lifecycle default is mandated. **Origin:** pass 13.

**The situation, and it is the clearest build-now case this KB has recorded.**
**Ley 21.735 requires every Chilean AFP to replace its five multifunds with at
least TEN generational (target-date) funds from 1 April 2027** — four months from
this pass. Every incumbent AFP needs the same artefact on the same date. The
permissive open-source supply is:

- `Kaoriefly/TDF-Design` — **MIT** (1,065 B, `3f75f1ff841d`), **2★**, **stale
  2024-08-15**, Chinese-language. Designs an equity glide curve from human
  capital + Ibbotson portfolio theory + risk parity. **The only permissive worked
  example in existence.**
- `glide path` as a GitHub query is a **total vocabulary collision** — top hits
  are spam repositories and a 3D glider game.
- Pension ALM's best permissive artefact has **0★**.

**You cannot adopt. You must build — and the build is small, because the
specification is the product.**

### Wiring

| Layer | Component | Licence | Role |
|---|---|---|---|
| Glide-path specification | **Your deliverable.** A versioned, parameterised declaration: cohort → horizon → asset-class weights → rebalancing rule → transition rule between adjacent cohorts | — | 🔴 **THIS IS THE PRODUCT.** Ten funds mean ten curves plus the rules for moving members between them |
| Worked reference | `Kaoriefly/TDF-Design` | MIT 2★ | Read it for the human-capital + risk-parity construction. Do not depend on it — stale, tiny, undocumented in Spanish or English |
| Parameter vintage | `PSLmodels/ParamTools` | **MIT** | Each curve is regulated data with an effective date. The 1 Apr 2027 version and its successors must both be reconstructible |
| Cashflow / projection | `acturtle/cashflower` or `lewisfogden/heavylight` | **MIT** | Member-level projection under each curve |
| Outcome distribution | `engineerinvestor/monteplan` (Apache-2.0) · `wichtounet/swr-calculator` (MIT) | permissive | Decumulation-phase outcome spread per cohort |
| Switching cost | `Rxyxs/chile-pension-fund-switching-cost` | **MIT** 1★ | Directly relevant to the **biennial 10% portfolio tender** and to inter-cohort transitions |
| Local context | `rpmunoz/afp_chile` | **MIT** 4★ | ⚠️ **Stale 2020 and models the five-multifund world the law abolishes.** Read as history, not as a base |

### Why the specification is the deliverable, not the optimiser

This is the **N78 register-tier law** applying one plane over. There, ~50 national
insolvency registers with no common schema fragmented effort so nothing reached
escape velocity, and **the common schema was the product**. Here the same shape:
a glide path is **reusable only inside the jurisdiction that mandates it**, so no
global library accumulates — and the scarce artefact is not the mathematics
(well-published since Ibbotson) but **the auditable, versioned, regulator-legible
declaration of which curve applied to which cohort on which date**.

### Written refusals

1. **Does not select investments.** It declares weights by cohort and horizon;
   security selection is the AFP's mandate.
2. **Does not claim an optimal curve.** Outcome distributions decades out have no
   oracle. It makes the curve **explicit, versioned and comparable** — which is
   what a supervisor can actually examine.
3. **Does not move members between cohorts silently.** Every transition is a
   logged, rule-derived event with the governing parameter version attached.

### Stop line and sequencing

Build **Chile first** — the mandate is dated, universal across the industry, and
nothing exists. The same specification then ports to any jurisdiction with a
mandated lifecycle default; **APAC is the natural second** (Australia's
MySuper-style defaults, and `Kaoriefly/TDF-Design` is the region's own worked
example), **not** NA, where target-date funds are a mature commercial product
with no open gap to fill.

---

## Pattern 41 — The OED conformance gate, with the model kept out of the loss path

**The problem it solves.** Every Oasis-based engagement begins with a client
exposure file that is nearly, but not quite, OED. Occupancy and construction
codes are free text, geocoding precision is inconsistent, financial terms sit in
the wrong columns, and currency is implied. This is weeks of manual work, and it
is the one place on this plane where a language model earns its keep **without
touching a filed number**.

### Wiring

| Step | Component | Licence | Why this one |
|---|---|---|---|
| 1. Schema truth | https://github.com/OasisLMF/ODS_OpenExposureData | Schema **CC0-1.0** (README-only grant) | The OED/ORD column definitions and code lists. CC0 means the vocabulary itself carries no obligation |
| 2. Validation | https://github.com/sr-murthy/oedtools | BSD-3-Clause, 3★ | The only open OED validator. **Stale since 2020 — fork it and expect to maintain it** |
| 3. Format bridging | https://github.com/OasisLMF/OpenDataTransform | BSD-3-Clause, branch `master` | Maps vendor formats (Verisk/AIR CEDE) to OED. Also stale (2024-03-04) |
| 4. The LLM step | Any model; nothing to clone | — | Maps messy client columns onto OED columns and proposes code-list values |
| 5. Execution | https://github.com/OasisLMF/OasisLMF + `ktools` (branch **`develop`**) | BSD-3-Clause | Consumes the conformant file |

### The architectural rule

The model emits a **proposed mapping as a diff**, which a human approves before
anything is written. The loss calculation then runs on an approved, validated,
schema-conformant file. **The language model is upstream of the model boundary
and never inside it** — so no filed number is traceable to a non-deterministic
step.

### Four written refusals

1. **Does not estimate a loss.** It prepares an input; `ktools` computes.
2. **Does not invent missing exposure attributes.** An unmapped occupancy code
   is returned as *unmapped*, not guessed into the nearest OED value — a guessed
   construction class silently changes the vulnerability curve and therefore the
   loss.
3. **Does not geocode.** Coordinate precision is an OED field with audit
   consequences; a model that improves precision without a source is fabricating
   evidence.
4. **Does not write to the exposure file.** It proposes; the pipeline writes
   only what a human approved, and the approval is retained with the run.

### Stop line

Hands over a **conformant OED file plus a validation report plus the approved
mapping diff**. Everything downstream of that file is deterministic.

---

## Pattern 42 — The permission-partitioned cat pipeline: BSD pipes, copyleft science behind a process boundary

**The problem it solves.** The scientifically authoritative artefacts on this
plane are GPL-3.0 and AGPL-3.0, and the best global exposure/vulnerability data
is NonCommercial. Teams discover this *after* building, and the usual outcome is
either a licence violation or a thrown-away prototype. This pattern fixes the
partition before any code is written.

### The partition

| Zone | Contents | Licence posture | Rule |
|---|---|---|---|
| **Product zone** | `OasisLMF`, `OasisPlatform`, `ktools`, `OasisUI`, `OasisPiWind`, `oedtools`, `gemact-code`, `rippy`, `pyre`, `proteusllp-actuarial-library` | BSD-2 / BSD-3 / MIT | Link freely, ship in the deliverable |
| **Vocabulary zone** | OED/ORD schema (**CC0-1.0**), `GFDRR/rdl-standard` (CC-BY-SA-4.0) | Public domain / attribution-sharealike | Adopt as the interchange format. **Attribute RDL; CC0 needs nothing** |
| **Science zone** | `climada_python` (GPL-3.0), `oq-engine` (AGPL-3.0), `thinkhazard`, `CCDR-tools` | Copyleft | **Separate process, invoked across a data boundary (files/CLI/container), never linked.** AGPL additionally reaches network use — if OpenQuake is exposed as a service, that service is AGPL |
| **Barred zone** | `gem/global_exposure_model`, `gem/global_vulnerability_model`, `gem/risk-profiles`, `OasisLMF/UCLFitter`, `zhu-xlab/GlobalBuildingAtlas` | CC-BY-NC-SA-4.0; MIT **+ Commons Clause** | **Do not ingest at all in commercial work.** Commercial use of GEM data requires a negotiated licence from GEM |

### The substitution that makes it work

Replace the barred exposure data with commercially usable sources —
**OpenBuildingMap** (ODbL v1.0; carries occupancy, height and floor area, which
are the attributes a vulnerability curve actually needs), Microsoft Building
Footprints (ODbL), or Google Open Buildings 2.5D Temporal (dual-licensed,
covering LATAM/Caribbean, Africa, South and SE Asia). Note ODbL's share-alike
reaches the **derived database**, not the client's loss results — scope that
boundary explicitly in the contract.

**The damage functions remain the gap.** No permissive global vulnerability
dataset exists. The honest options are the client's own claims history
(preferred, and it is also the only defensible calibration in a filing), a
licensed vendor model, or a negotiated GEM licence. **The deliverable is the
partition plus a calibration sourced from client data** — not a pretence that
open data closes this.

### Stop line

Produces a **loss pipeline and a written licence partition** naming every
artefact and its zone. It does **not** certify a model for a rate filing; that
is P43.

---

## Pattern 43 — Filing-ready model provenance, built for California's §2644.4.5 and reusable under Solvency II

**The problem it solves.** On this plane a model's output is only worth what its
provenance is worth, because the output enters a **regulatory filing that names
the model and its version**. California made this concrete: 10 CCR §2644.4.5
(effective 2 January 2025) created the first legal basis for using cat-model
output in a California rate filing, and the burden of showing the model meets
§2644.4.5(f) sits with the **insurer**. An open-source model has no vendor to
carry that burden, so the engagement must manufacture it.

### What the artefact is

A **model provenance record**, emitted by the pipeline and versioned with it:

| Field | Content | Why a regulator needs it |
|---|---|---|
| Model identity | Name, version, commit SHA, **default branch** | Filings name a version. Note `ktools` lives on `develop` and `GFDRR/rdl-standard` on `1.0` — a provenance record that assumes `main` is wrong |
| Licence basis | SPDX + **byte digest** of the licence file as used | Establishes the right to use it commercially, which for this plane is the live question |
| Event set | Source, period, regeneration method | The loss distribution is an artefact of the event set |
| Vulnerability basis | Damage functions and **what they were calibrated on** | The disclosable weak point; California additionally requires models to **credit mitigation at property, community and landscape level** |
| Exposure basis | Dataset, licence, geocoding precision distribution | Precision drives loss; licence drives admissibility |
| Result schema | ORD version | Makes the output comparable across runs |

### Wiring

`OasisLMF` + `ktools` for execution; **ORD** (CC0) as the result schema;
`gemact-code`/`rippy` for the treaty layer so gross-to-net is reproducible;
the P42 partition record as the licence section. `OasisLMF/OasisEvaluation`
exists for cross-model comparison and is **unlicensed** — reimplement, do not
vendor it.

### Written refusals

1. **Does not assert the model is adequate.** It evidences what the model is and
   how it was built; adequacy is the regulator's finding.
2. **Does not produce a rate.** It produces the cat load's provenance; rate
   construction is the actuary's filing.
3. **Does not claim a licence the artefact does not grant.** The digest is
   recorded so a reviewer can check — and where no grant exists
   (`ODS_Tools`, `OasisEvaluation`, `CatRiskTools`) the record says *no grant*.
4. **Does not present open-source provenance as equivalent to a certified
   vendor model.** Three wildfire models cleared California's pre-application
   review in 2025 — Verisk (24 July), Karen Clark & Co v3.0 (1 August), Moody's
   v2.0 (4 August) — and **none is open source.**

### Sequencing, and why it is not the US first

Build it **EMEA first**: Solvency II internal-model documentation is a
standing, well-specified obligation, EIOPA recalibrated the nat-cat standard
formula and ran a 2026 consultation on adaptation measures, so the evidentiary
format is already understood by the buyer. **California is the second and the
larger prize** — SB 429 (2025) created a state-owned open wildfire model now at
RFP stage, funded from an October 2026 grant, and a public model will need
exactly this provenance apparatus with no vendor to supply it. **LATAM third,
where parametric structures make provenance simpler** (a published index rather
than a vulnerability curve) and the protection gap guarantees demand.


## Pattern 44 — Cross-platform eBL verification, built to the FIT Alliance's own requirement

**Region:** EMEA primary; reusable wherever the instrument is legally
recognised. **Plane:** electronic transferable records.

**The requirement, quoted from the demand side.** The FIT Alliance 2026 eBL
survey (published 21 October 2026, 190 cleaned records from the ICC, BIMCO,
DCSA, FIATA and Swift networks) names interoperability and platform
fragmentation as the most-cited concern, and states what banks need: assurance
that an eBL's **control, status and transfer can be verified across the
ecosystem, not just within one platform.** That sentence is the acceptance
criterion for this pattern.

**Why it is a gap and not a product.** In June 2026 five platforms — CargoX,
edoxOnline, TradeGo, WaveBL, eTEU — implemented v2 of the DCSA Standard Annex
for eBL platform interoperability. All five are proprietary. **No open
implementation of DCSA PINT** (the platform-to-platform transfer standard) was
located. So the standard is published and openly licensed, the platforms have
adopted it, and the verifier that a bank would trust *because it is not a
platform* does not exist.

**Wiring.**

1. **Standard surface** — build against DCSA's open APIs: **Issuance** and
   **Surrender** (carrier ↔ platform) and **PINT** (platform → platform).
   DCSA publishes conformance tools and sandboxes; use them as the test oracle.
   Code lists come from
   [`dcsaorg/DCSA-Code-Lists`](https://github.com/dcsaorg/DCSA-Code-Lists)
   (Apache-2.0, 11,356 B `43070e2d4e53`, live as of 2026-10-12) — the only
   live DCSA repo, so pin it and vendor the lists rather than calling them.
2. **Document framework** — OpenAttestation/TradeTrust for the document and
   proof format:
   [`TradeTrust/tradetrust-website`](https://github.com/TradeTrust/tradetrust-website)
   (Apache-2.0, 11,368 B `ba8a3bc2d14a`, pushed 2026-12-01) as the live
   reference. ⚠️ **Treat
   [`Open-Attestation/token-registry`](https://github.com/Open-Attestation/token-registry)
   and [`oa-verify`](https://github.com/Open-Attestation/oa-verify) as
   reference only — both are `archived`.** Fork, do not depend.
3. **Uniqueness enforcement** — the MLETR property that is hardest to assert
   is singularity of control.
   [`vishnugovind10/cargo-anchor`](https://github.com/vishnugovind10/cargo-anchor)
   (Apache-2.0, 10,759 B `7c551cfd3495`) does exactly this — deterministic
   uniqueness and divergence enforcement — and is 0★, so read it as a design
   sketch to absorb, not a dependency to carry.
4. **The verifier** — the deliverable. Given a reference to an eBL, report:
   who holds control, what the current status is, the transfer history, and
   **which of those facts the platform could not prove**. The fourth output is
   the product; the first three are available from any single platform already.

**Stop line.** The verifier reports; it does not transfer. Issuing, endorsing
and surrendering stay with the platform of record and the parties. Also: a
verification failure must be reported as *unproven*, never as *invalid* — the
two have opposite legal consequences and only one of them is a statement this
system is entitled to make.

---

## Pattern 45 — UCP 600 discrepancy checking, with the rulebook as data and the examiner as issuer

**Region:** Global; deploy first where documentary volume is highest (EMEA,
APAC). **Plane:** letter-of-credit documentary examination.

**The opening.** Documentary examination is the highest-volume, most
labour-intensive and most rule-dense task in trade finance, and the rules are
**enumerable**. Six permissive, byte-verified agents already exist (see
`agents/top.md`), all pushed within eight weeks of this pass. The incumbents
are three named vendors — Cleareye (JPMorgan, Lloyds), Traydstream (Deutsche
Bank, SMBC), Conpend (BNP Paribas, ING) — plus HSBC's in-house *Smart
Checking*.

**Wiring.**

1. **Rules as data, not as prompt.** Start from
   [`trafttt1-crypto/danzhitong`](https://github.com/trafttt1-crypto/danzhitong)
   (MIT, 1,061 B `2108bb0ba8a1`), which encodes UCP 600 + ISBP as **60
   executable rules** checked individually. This is the only shape in which a
   reviewer can be shown *which clause fired*, and therefore the only shape a
   bank's second line can sign off. Every other repo on the plane puts the
   rulebook in a prompt and cannot answer that question.
2. **Message-level intake** —
   [`jeonghoheo/lc-checker`](https://github.com/jeonghoheo/lc-checker)
   (MIT, 1,067 B `49de9aa202ea`) extracts fields from an **MT700**. Prefer the
   structured SWIFT message over OCR of a scanned LC wherever the client has
   it; this KB already holds the ISO 20022 / MT–MX plane, so the message layer
   is a known quantity here.
3. **Document-set discrepancy pass** —
   [`portable-genai/trade-finance-checker`](https://github.com/portable-genai/trade-finance-checker)
   (Apache-2.0, 11,343 B `0000378f6d11`) for LC-versus-UCP-600 detection
   across the set, or
   [`PerryLink/dsh-lc-doc-check`](https://github.com/PerryLink/dsh-lc-doc-check)
   (Apache-2.0, 11,338 B `476c9e32fbd5`) which additionally checks document
   types, copy counts and deadlines.
4. **Skill packaging** —
   [`Alpha-Park/genpark-…-discrepancy-curator-skill`](https://github.com/Alpha-Park/genpark-agentic-commerce-cross-border-letter-of-credit-discrepancy-curator-skill)
   is **MIT by byte-read** (642 B `9eaa00de058a`) despite a `NOASSERTION` API
   label — usable, and a reminder to read the file.
5. **HS-code adjacency, kept advisory** —
   [`hpratik2004/tradecheck-ai`](https://github.com/hpratik2004/tradecheck-ai)
   (MIT, 1,075 B `51ed650bc82d`) suggests HS codes *for a broker to review*.
   Keep that scope; tariff classification is a declaration with penalties
   attached.

**Budget the rulebook as a line item.** UCP 600 and ISBP are ICC copyright;
ISO 5909:2026 is CHF 204. The permissive licences cover the implementations,
never the specification. Price the texts into the SOW on day one — this KB has
recorded the cost of discovering a commercial-licence dependency late on
another plane.

**Stop line, and it is a legal one.** The agent drafts, extracts and flags.
A **discrepancy notice is a legal act with a deadline**, and the experienced
documentary examiner issues it. Reported bank practice in 2026 keeps final
validation human across every deployment located. The agent checks; the
examiner refuses.

---

## Pattern 46 — The governing-law gate: refusing the transfers the chosen law will not carry

**Region:** North America primary (because US law does **not** support the
instrument); APAC secondary (because China's alignment is partial).
**Plane:** electronic transferable records, choice of law.

**The problem nobody open source has touched.** Whether an electronic transfer
of title is *effective* depends on the governing law, and the map is ragged:

| Jurisdiction | Position | Consequence for a transfer |
|---|---|---|
| UK | ETDA 2023, commenced 20 September 2023 | Supported |
| France | Decree No. 2025-811, full MLETR transposition | Supported |
| Netherlands | eBL Act in force 1 July 2026, eBLs only | Supported, narrow scope |
| China | Maritime Code in force 1 May 2026, Arts 82–86 | Supported **but not full MLETR** — lineage traced to Rotterdam Rules ECC/MLES/MLEC |
| USA | **No MLETR.** UCC Article 12 (NY, 3 June 2026) **excludes** electronic trade documents; they stay under Article 7 | **Not supported** as a document of title |
| India | Draft bill published 9 February, follows MLETR closely, recognises foreign-created documents | **Not yet law** |
| Malaysia, Thailand, Vietnam, Indonesia | Not adopted | Not supported |

Globally, UNCITRAL is reported to list MLETR-based or MLETR-influenced
legislation in only **13 states as of 17 October 2026**.

**Wiring.**

1. **Jurisdiction table as versioned, dated data** — one row per jurisdiction,
   each carrying the instrument, its commencement date, its scope limits, and
   a **source grade**. Every row in this pass is secondary-grade; the schema
   must carry that field, because the Singapore commencement date is in open
   conflict (2021 vs February 2026) and the India bill may become law at any
   time. A hardcoded date is the defect; a dated, graded row is the design.
2. **Transfer pre-flight** — before an endorsement or transfer is attempted,
   evaluate: governing law of the instrument, law of each party, scope limits
   (the Dutch act covers eBLs only), and whether the transfer type is within
   the recognised set. Emit **allow / refuse / unproven**, never a silent pass.
3. **Document-model anchor** — DCSA's openly licensed data standard for the
   document itself, so the gate's inputs are standard-shaped, and
   [`xpallares1987-ai/Atlas-Logistics`](https://github.com/xpallares1987-ai/Atlas-Logistics)
   (MIT, 1,088 B `0fa9f97667ac`) as a worked reference for DCSA title transfer
   plus MLETR endorsement chains — 2★, so a reference, not a dependency.
4. **The NA-specific output.** For a US party, the gate's most valuable answer
   is often *"this transfer does not work under US law; it works under English
   law, and here is what the document set must say for that choice to hold."*
   That is a sellable artefact in a region with no statute.

**Why this is Globant-shaped.** It is pure integration and domain
encoding — no model risk, no regulated decision — and it is the one layer that
a platform vendor **cannot** sell, because the answer frequently is "not on
this platform, not under this law."

**Stop line.** The gate is a pre-flight check, not legal advice, and it says
so in its output. A refusal routes to counsel; it does not substitute for
counsel.

---

## Pattern 47 — The eFTI acceptance pack: a dated duty with no open-source layer

**Region:** EMEA (EU member states). **Plane:** electronic freight transport
information. **Highest-conviction greenfield located this pass.**

**Why this one is unusual.** Three conditions hold simultaneously: a
**dated statutory duty** (from 9 July 2027, every member-state competent
authority must accept freight transport information shared electronically
through a *certified* eFTI platform), a **certification regime** that makes
platform choice legally material, and **zero open-source supply** — a GitHub
query for `eFTI freight electronic information` returns an *empty result set*,
and no implementation was found under any adjacent vocabulary.

**The subtlety that defines the scope.** The duty falls on **authorities, not
operators.** Economic operators may keep presenting paper; going electronic is
voluntary at this stage. So this is **not** a compliance sale to hauliers and
forwarders — it is an *option* sale: the operator who can produce
authority-acceptable eFTI data gets faster roadside and border handling, and
the one who cannot is unaffected legally. Pricing it as mandatory compliance
would be dishonest and would not survive the first client question.

**Wiring.**

1. **Dataset builder** — map the client's existing transport documents onto
   the eFTI dataset. Where the consignment note is the anchor, the eCMR is the
   neighbouring artefact and the same mapping serves both.
2. **Certified-platform adapter, with certification as state.** The duty
   attaches to data arriving *through a certified platform*, so the adapter
   must record **which platform, certified on what date, under which member
   state's competent authority** — and alert when a certification lapses. This
   is the same failure shape a sister KB recorded on another plane: equipment
   working while its certificate had expired, with nothing watching the
   certificate.
3. **Per-state scope, not per-region.** The competent authority differs by
   member state. Build the authority as a configuration dimension from the
   start; retrofitting it is the expensive version.
4. **Regulatory source register** — carry
   [`adelaparras/eu-logistics-compliance-resources`](https://github.com/adelaparras/eu-logistics-compliance-resources)
   as a reading list only (**no licence file**, 2★, 2026-11-06). Do not vendor
   it.

**Print the date dispute in the deliverable.** Sources disagree on how
9 July 2027 is derived — most cite Article 5(1) running 30 months from entry
into force of the first delegated and implementing acts, one says the date is
not in the regulation at all, and one claims application since August 2024.
No primary text was readable this pass (see the sourcing warning in
`intel/market.md`). A build that depends on the date must verify it against
EUR-Lex before a milestone is contracted.

**Stop line.** The pack produces and evidences data. It does not certify a
platform, and it does not assert that an authority will accept a dataset —
only that the dataset conforms to the specification the client was given.

## Pattern 48 — The CAT dual-regime reconciliation harness, built for a transition that has not happened yet

**Region: North America.** Numbered from the real maximum (Pattern 47); this
file contains duplicate IDs at 12, 13, 14, 15 and 24 and was **not**
renumbered, because cross-references resolve to the earlier occupants.

**The situation.** Secondary reporting says the SEC proposed on **20 Nov 2026**
(Federal Register **24 Nov 2026**) to rescind Rule 613 and the CAT NMS Plan and
adopt **Rule 17a-26**, moving CAT reporting from an SRO-run plan to a direct
Commission obligation on broker-dealers, with substantially the same data.
Two differences matter operationally: clock-synchronisation log retention
drops **5 years → 3 years**, and the **5% maximum error rate** in the CAT NMS
Plan has **no counterpart** in the proposed rule. FINRA's 6800 series would be
rescinded later.

**The trap this avoids.** A firm that re-platforms CAT reporting now against
the proposal will have built for a rule that is **not final**. A firm that
ignores it will re-do the work. Both are avoidable, because the data is the
same under either regime.

### Wiring

1. **Regime as configuration, not code.** One rule-set file per regime
   (`rule-613.yaml`, `rule-17a-26.yaml`) carrying retention windows, error
   thresholds and the obligation holder. The harness asserts against whichever
   is loaded, and can assert against both in one run. *This is pass 15's
   "court-policy as configuration" rule — and legal pass 21's P71 — applied to
   a rule change rather than a jurisdiction.*
2. **Reconstruct the firm's own book** from its order lifecycle using
   `Crypto-toolbox/HFT-Orderbook` (MIT, 1,072 B `1d9b1b228924`) or
   `Kautenja/limit-order-book` (MIT, 1,073 B `f9d7389616b3`), and decode wire
   traffic with `da4089/simplefix` (MIT, 1,036 B `508a77d2e7b5`).
3. **Reconcile both directions** — the submitted report against the firm's own
   books, and acknowledgements/rejections back against the trade store. This is
   pass 6's standing conclusion for NA capital markets: the opportunity is
   **beside the submission, not inside it.**
4. **Clock-sync evidence as a first-class artefact.** Retention is the one
   requirement that *changes* under the proposal, so keep synchronisation logs
   in their own store with their own retention policy, settable to 3 or 5
   years without touching anything else.
5. **`markuskimius/catviewer` (GPL-2.0, 17,984 B `edaef632cbb6`) as an
   out-of-process oracle only** — run it as a separate binary for differential
   testing of CAT file parsing; never link it into the deliverable.
   `jcape/cat-refdata` has **no licence file** and must not be used at all.

### Written refusals

- The deliverable **does not submit to CAT** and is not a reporting agent.
- It does not assert that a submission will be accepted — only that it
  reconciles to the firm's books under a named regime.
- No error-rate target is promised under Rule 17a-26, because the proposed
  rule sets none; the harness **measures** the rate and the firm sets its own.
- Nothing in the harness relies on the proposal becoming final.

**Stop line.** Rule 613 and FINRA's 6800 series are in force today. The harness
reports accuracy; a human signs the regulatory submission.

## Pattern 49 — The STOR pre-filing dossier, where the duty is suspicion and the subject is a person

**Region: EMEA.** MAR **Article 16** requires market operators, venue-operating
investment firms and any person professionally arranging or executing
transactions to notify the competent authority **without delay** on *reasonable
suspicion* — a lower bar than proof — and the duty covers **orders that were
never executed**. Secondary reporting puts the template at **six sections**
under Delegated Regulation (EU) **2016/957**, and ESMA's fourth annual report
(**14 Oct 2026**) at **7,179** STORs and related notifications for 2025 against
**6,763** for 2024, mostly from investment firms, concerning shares then
derivatives, with suspected insider dealing a slight majority.

**What the deliverable is.** A dossier builder: given an alert, it assembles
the six-section 2016/957 template, attaches the reconstructed order and trade
evidence, and writes a **legible rationale** a compliance officer can adopt,
amend or reject. It does not decide and it does not file.

### Wiring

1. **Unexecuted orders are in scope**, so the evidence store must retain the
   full order lifecycle — placements, amendments and cancellations — not just
   fills. Most trade stores do not. Fix this first; it is the commonest reason
   a STOR dossier cannot be built at all.
2. Reconstruct order-book state at the material timestamps with the MIT LOB
   libraries above; decode FIX with `simplefix` or `truefix-labs/truefix`
   (**take the MIT leg**, 1,069 B `16131726f7fd` — the API advertises only
   Apache-2.0).
3. **Thresholds are client-owned configuration with a written rationale.** The
   regulator will ask the firm to justify its calibration; an answer of "the
   library's default" is not one. No threshold in this pattern comes from an
   open-source detector.
4. **Measure order-flow toxicity out of process** if VPIN is wanted — see
   Pattern 51 for the licence partition.
5. Emit a **decision record**: who reviewed, what they saw, what they decided,
   and when — including decisions *not* to file, which are the ones a
   supervisor later questions.

### Written refusals

- The agent **never files a STOR.** Filing is a regulated act naming a person.
- The agent does not conclude that abuse occurred; it reports that a pattern
  matched a configured threshold.
- No "auto-dismiss" path. A suppressed alert is a decision and needs an owner.
- Insider-dealing dossiers touch employment and criminal exposure for a named
  individual; access is restricted and the dossier is not a general analytics
  artefact.

**Stop line.** *Reasonable suspicion* is a human judgement that the regulation
assigns to a person. The agent assembles the file; the compliance officer
suspects, and signs.

## Pattern 50 — The supervisor-facing member feed: conformance where the authority owns the detection

**Region: APAC and LATAM.** The one pattern in this KB where the counterparty
is a regulator running its own AI.

**Why it exists.** BSM (Brazil) runs **MC²D** continuous monitoring on
standardised participant submissions, with 41 alert/ranking processes, 60
algorithms and 11 ML/AI processes; SEBI (India) runs AI-assisted surveillance
and, per its 2026 master circular, requires **quarterly surveillance reporting
by members** alongside algo identifiers and order-spoofing measures. In both
markets the detection capability sits at the centre.

**The scope error this prevents.** Selling "a surveillance platform" into
Brazil or India competes with the supervisor's own stack and loses. The member
firm's actual obligations are a **feed** and a **response**.

### Wiring

1. **Submission conformance gate** — field-level validation, completeness and
   timeliness against the supervisor's published layout, with a dated
   acceptance pack per submission. Same shape as pass 15's eFTI pack and pass
   9's supervisory-reporting work.
2. **Reproducibility of any submitted figure.** The binding requirement is
   that the firm can regenerate, months later, any number it sent. Version the
   inputs, not just the outputs.
3. **Alert-response workbench.** When BSM or SEBI asks about a specific order,
   reconstruct the book at that timestamp from the firm's own data (MIT LOB
   libraries) and produce a dated, reproducible narrative.
4. **Per-market, not per-region.** The submission layout, calendar and
   credentialing differ by market. Scope **N markets × N layouts**, exactly as
   legal pass 21's P74 scoped the Brazilian MNI per tribunal.

### Written refusals

- No claim to detect market abuse better than the supervisor.
- No single "LATAM" or "APAC" integration; each market is its own deliverable.
- No automated reply to a supervisory enquiry: a human answers the regulator.

**Stop line.** The firm answers for its own data. The deliverable makes the
answer fast, complete and reproducible — it does not become the answer.

## Pattern 51 — The permission-partitioned toxicity service: AGPL science behind a process boundary

**Region: Global.** This **generalises Pattern 42** off the catastrophe plane.
Pattern 42 partitioned BSD pipes from copyleft science; the same partition is
now required on microstructure, and here it is harder, because of *how*
surveillance is delivered.

**The licence fact.** The best-adopted VPIN implementation,
`yt-feng/VPIN`, is **AGPL-3.0** (32,341 B `2fe22e66f66e`, 105★, 43 forks). The
permissive alternative at comparable adoption, `hanxixuana/flowrisk` (**MIT**,
1,067 B `3d3a3d1350d3`, 100★), was last pushed **2021-01-01** — about five
years stale.

**Why AGPL bites here specifically.** Surveillance is delivered as a **hosted
service** to a compliance desk. AGPL-3.0's network clause is written for
exactly that deployment, so the usual escape — "we never distribute a binary"
— does not apply. This is the first plane in this KB where the network clause
is the operative risk rather than a footnote.

### The partition

1. **In process (permissive):** order-book reconstruction and wire decoding —
   `HFT-Orderbook` / `Kautenja/limit-order-book` / `simplefix` /
   `itchcpp`, all MIT, all read by bytes.
2. **Out of process (AGPL), or not at all:** the toxicity estimator. Three
   lawful options, in order of preference:
   - **Reimplement VPIN from the published method.** It is academic work
     (volume bucketing + bulk volume classification); the *paper* is not
     AGPL, only this implementation is. Cleanest, and cheap.
   - **Fork `flowrisk` (MIT) and maintain it.** Permissive, but inherits five
     years of rot — budget the maintenance explicitly.
   - **Run `yt-feng/VPIN` as a separate service** and accept that the AGPL
     obligation attaches to that service. Viable only if the client will offer
     its source; in a proprietary hosted deliverable, usually not.
3. **Never** link AGPL toxicity code into the deliverable's own process.
   `Lunyn-HFT/lunary` (AGPL-3.0, 34,523 B `8486a10c4393`) is excluded for the
   same reason, and `bbalouki/itchcpp` (MIT) does the same ITCH job.

### Written refusals

- No AGPL or GPL code inside the deliverable's process boundary.
- `nautechsystems/nautilus_trader` (LGPL-3.0, 7,651 B `ee907919ec88`) is a
  **dependency, not a codebase**: link and configure, do not patch internals.
- The licence choice is recorded in writing at the point it is made, including
  for `truefix`'s MIT-or-Apache election.

**Stop line and sequencing.** Decide the toxicity option in **week one**,
before any detector work: it determines the deployment model, and discovering
the network clause after the service is built is a re-architecture, not a
licence note. Reimplementation is the default recommendation.

## Pattern 52 — The CARF/DAC8 filer, built on FATCA plumbing because CARF has none

**Region: EMEA first (nearest deadline), then APAC.** The duty began
**1 January 2026**; EU reports fall due **1 January–30 September 2027** and UK
reports **31 May 2027**. Open-source CARF/DAC8 tooling located: **zero**. So
the pattern is explicitly *build the new regime on the old regime's substrate*.

### Wiring

1. **Transport, signing and encryption — do not rewrite.** Take
   `IRSgov/IDES-Data-Preparation-Java` or
   `IRSgov/IDES-Data-Preparation-Dot-Net` (**CC0-1.0**, 6,555 B sha
   `36ffd9dc085d`, byte-identical). CC0 is a worldwide, irrevocable dedication
   with a licence fallback, so this vendors into a client deliverable in any
   jurisdiction. It is FATCA/IDES-shaped, but packaging-signing-encrypting a
   schema-valid return against a government gateway is the same problem.
2. **Schema validation — two versions at once.** `rante-corporation/FatcaValidator`
   (**MIT**, 1,074 B sha `1b42f4116dfd`) bundles **FATCA v2.0.1, CRS v2.0 and
   CRS v3.0** and runs offline as a single native binary or a .NET library.
   The v2.0→v3.0 migration overlaps CARF's first cycle, so a filer must hold
   both: Cayman's DITC guidance alone has a **31 July 2026** v2.0 deadline and
   a **30 June 2027** v3.0 deadline for the 2026 year.
3. **Business rules — Schematron, client-owned.** `itplr-kosit/validator`
   (**Apache-2.0**, 10,173 B sha `a6cba85bc92e`) is an XSD **+ Schematron**
   engine that **ships no rules**. The CARF/DAC8 rule set goes here as client
   configuration with a written rationale per rule. Python shops substitute
   `sissaschool/xmlschema` (**MIT**, 1,131 B sha `de71695b2db6`) for XSD and
   keep Schematron in kosit.
4. **Return assembly from flat input — copy the shape, not the schemas.**
   `backmarket-oss/dac7` (code **Apache-2.0**, `cli/LICENSE.md` 11,307 B sha
   `13ab8e999fe9`) demonstrates the right architecture: flat JSON in →
   validated, named, **GnuPG-encrypted** national XML out.
5. **Conformance target — the authority's own code.** Test the registration and
   submission contract against `hmrc/crs-fatca-registration`,
   `-registration-frontend`, `-fi-management` and `-manual-submission` (all
   **Apache-2.0**). This is the only plane in this KB where the supervisor's
   side is published as running code.
6. **Agent layer, narrow.** An MCP tool surface over steps 2–4 only: *validate
   this file*, *explain this rejection*, *diff this return against the last
   period*. Borrow the **mandatory verification gate** from
   `Ryanczj0306/taxfill-mcp` (**MIT**, 1,296 B sha `c43a3ddd430f`) — no output
   leaves the agent unvalidated.

### Written refusals

- **Do not vendor `backmarket-oss/dac7`'s `schemas/` or `examples/` without the
  Etalab attribution.** They are **Etalab Open Licence 2.0** (6,706 B sha
  `4eef97f9166b`, both directories byte-identical), not Apache-2.0, and Etalab
  requires naming the Grantor **and the date of last update**. Record the
  *Cahier des charges DPI-DAC7* version and retrieval date **at build time**;
  reconstructing it later means re-deriving which revision shipped.
- **Do not ship `zmokiem-ui/MDES-XML-Studio`.** No licence file exists anywhere
  in its tree. Read it as a specification of the form; never link it.
- **Do not adopt `jongho-han/fatca-crs`.** No licence file, self-described
  prototype, default branch is an AI-session branch.
- **Do not take a first-reporting-year date from a vendor blog.** Sources
  conflict on whether 2026 is the first CRS v3.0 year; it is per-jurisdiction.

**Stop line.** The agent assembles, validates and explains. A named,
accountable human certifies the residence determination and submits. No step
above permits an agent to file.

## Pattern 53 — The licence-truth gate: a CI step that reads bytes, not badges

**Region: Global.** This pattern exists because **this pass produced both
failure directions on one plane**, and neither was visible to a badge reader.

**The two failures, measured.**

- **False positive.** `uchit/mcp-regulated-ai-compliance` presents an
  "Apache 2.0" badge and a canonical first line. Its `LICENSE` is **12,227 B
  sha `6828b74db122`** — 870 bytes larger than canonical — and after
  `END OF TERMS AND CONDITIONS` it adds a **`DATASET LICENSE (separate from
  code)`** section placing `src/data/**` under **CC BY 4.0 with attribution to
  a named individual**. For an MCP knowledge server **the dataset is the
  deliverable**, so the operative grant on the valuable half is not the one the
  badge reports.
- **Wrong-source failure.** A roundup called `Invaro/opentax-engine` AGPL-3.0.
  The file reads **`Business Source License 1.1`** (6,151 B sha
  `3d788bd570ab`) — *source-available, not open source*, with production use
  barred until a per-version Change Date. "Copyleft, keep at arm's length" and
  "not licensed for production at all" require different decisions, and only
  one of those errors is safe.

### The gate

1. **Discover licence files without downloading blobs:**
   `git clone --depth 1 --filter=blob:none --no-checkout` then
   `git ls-tree -r HEAD --name-only | grep -iE 'licen[cs]e|copying|notice|unlicen|legal'`.
   Cheap, and it is what found dac7's **four** licence paths and
   MDES-XML-Studio's **zero**.
2. **Resolve the default branch, never assume `main`:**
   `git ls-remote --symref <url> HEAD`. Four repos this pass were `master` and
   one was an AI-session branch; assuming `main` would have manufactured five
   false "no licence" results.
3. **Record `(size, sha256, first non-blank line)` on the file** — `wc -c` on
   the file, never on `$(curl ...)`.
4. **Fail the build on a sha change**, not on a name change. Then **read the
   diff and decide whether it matters**: this pass found HMRC's four repos
   split into two Apache variants whose entire difference is bracket style and
   a missing trailing newline **inside the non-operative appendix** — a sha
   change that means nothing. Hash to detect drift; read to decide.
5. **Scan past `END OF TERMS AND CONDITIONS`.** A naive parser stops there.
   Two grants in one file is now a recorded form.
6. **Check the package manifest** before declaring a licence absent
   (`Cargo.toml`, `pom.xml`, `package.json`, `pyproject.toml`) — carried
   forward from legal passes 18 and 22.
7. **Add `LICENCE` (British spelling) and the licence's own canonical document
   name to the filename ladder** — `WithSecureLabs/chainsaw` and
   `sleuthkit/autopsy` (`LICENSE-2.0.txt`) in legal pass 22.

**Refusal.** No dependency enters a client deliverable on the strength of a
GitHub badge, an SPDX field, or a third-party roundup. The bytes, or it does
not ship.

## Pattern 54 — The Brazilian dual-filer: two authorities, two clocks, one customer base

**Region: LATAM.** The most concrete engagement on this plane in any region,
because the obligation is live, domestic, explicit and completely unserved.

**The duty.** **IN RFB nº 2.291/2025** (published **14 November 2025**,
replacing **IN RFB 1.888/2019**) creates the **DeCripto** declaration, with the
main monthly reporting duty from **1 July 2026** and filing due the **last
business day of the following month**. It is built to feed the OECD **CARF** so
Receita Federal can exchange automatically under its treaties. **Separately**,
Banco Central's **C212** covers FX-linked crypto operations on its own cadence.
Alongside **e-Financeira** for accounts, Brazil has the fullest domestic AEOI
stack in the region.

**The architecture this forces.** One customer base, **two authorities, two
schedules, two formats** — and the failure mode is not a rejected file but an
*inconsistency between two filings about the same transaction*. So the design
point is a **single normalised transaction ledger** with two renderers, never
two pipelines reading the same source twice.

### Wiring

1. **One canonical event store** for crypto and FX-linked operations, with the
   period-close boundary explicit and immutable once filed.
2. **Two renderers** over it: DeCripto (monthly, Receita) and C212 (Banco
   Central cadence). Share the normalisation; share nothing else.
3. **A reconciliation assertion** that is itself a deliverable: for any period,
   every transaction appears in exactly the filings it belongs to, with a
   reproducible figure. Pass 16's BSM finding and pass 9's supervisory-reporting
   asset both landed on the same conclusion — *the firm's product is the
   submission, and its value is reproducibility on demand.*
4. **Identifier validation at the edge.** `OrtaMarco/mx-fiscal-mcp-server`
   (**MIT**, 1,067 B sha `259063913eeb`) is Mexican — RFC, CURP, CLABE, NSS,
   CFDI 4.0, SAT catalogues, read-only, no API keys — and it is the **only
   LATAM national-identifier agent found in 17 passes**. It is not Brazilian,
   so it is the **template**, not the component: identifier validation is the
   primitive AEOI due diligence needs first, and this shows its shape.
5. **Schematron rules** as in Pattern 52, step 3, with the Brazilian rule set
   client-owned.

### Written refusals

- **Do not hardcode a DeCripto threshold.** Sources conflict (R$30,000/month
  versus regardless-of-value) and all are secondary. Make it configuration,
  and have the client's tax counsel set it against the text of IN RFB
  2.291/2025.
- **Do not let an agent sign or submit.** Legal pass 22's crossing applies
  directly here: in Brazil, acts reserved to a qualified professional are
  reserved, and a tax filing about a named person is a statement to the state.

**Sequencing.** Build the ledger and the reconciliation assertion first, the
renderers second. A client that can reproduce any filed figure on request has
the asset; one with two pipelines and no reconciliation has two liabilities.

## Pattern 55 — The Hong Kong offset filer: one firm, two standards, a year apart

**Region: APAC.** Recorded because it is the cleanest instance on this plane of
a *single* obliged entity facing two migrations at once.

**The facts.** Hong Kong's CARF amendments passed in **November 2026** (sources
give 1 or 4 November; unresolved). Reporting providers **collect from 2027**;
the IRD **exchanges from 2028**. Separately, the **amended CRS takes effect in
2028, with exchanges from 2029**. Singapore is adjacent but not aligned:
regulations enacted **11 August 2026**, exchanges from **September 2028**.

**Why this is a pattern and not a note.** The naive response is two projects.
That is wrong for the same reason Pattern 54's two pipelines are wrong: the two
standards describe **overlapping populations with different field sets and
different clocks**, so the duplication lands in due diligence — the part that
involves customers and cannot be run twice without contradicting itself.

### Wiring

1. **One due-diligence and self-certification record per customer**, versioned,
   with the *regime applicability* as derived data rather than a stored flag —
   because applicability changes when a commitment date moves, and on this
   plane dates move (Mexico has shifted across three OECD list editions).
2. **Regime-versioned renderers**: CARF-2027 and amended-CRS-2028 as two
   outputs of one determination, with the schema version pinned per
   jurisdiction per year.
3. **Validation across both** with `rante-corporation/FatcaValidator` (MIT) for
   CRS v2.0/v3.0 coverage, plus client-owned Schematron in
   `itplr-kosit/validator` (Apache-2.0) for the rules the schemas cannot state.
4. **No APAC-specific component exists to adopt.** `panchasarapavan/itr-mcp`
   (**MIT**, 1,079 B sha `148d241598db`) is the only plane-relevant APAC repo
   located and its reconciliation, tax and capital-gains engines are
   **`not_implemented`** — it is a useful shape for an Indian tax MCP surface
   and nothing more. This is a build on the Pattern 52 substrate.

### The India corollary, stated because it inverts a prior finding

India is listed by the OECD as **not committed** to CARF (alongside El
Salvador, Georgia and Viet Nam), with no published implementation timeline,
while remaining a full CRS and FATCA participant. Legal pass 22 found the
opposite asymmetry — **India had a published form (BSA §63) where the US had
only a practice**. Here India has the practice and no CARF form.

**The rule this establishes: readiness is per-duty, never per-country.** An
APAC engagement plan with one readiness level for "India" will be wrong in both
directions at once. For India the correct product today is CRS/FATCA
due-diligence quality, not a CARF filer — and the OECD commitments list is a
**dated** artifact to re-read, not a fact to cache.

---

### Known defect in this file — recorded, deliberately not fixed in pass 17

`grep -ohE '^## Pattern [0-9]+' compose/patterns.md | sort | uniq -cd` reports
**duplicate pattern numbers that pre-date this pass** and are identical in
`git show HEAD`: **Pattern 12, 13, 14 and 15 appear twice each, and Pattern 24
appears four times.** Patterns 52–55 added in pass 17 are each unique.

**Not repaired here, on purpose.** Other files in this KB — and patterns within
this one — cite patterns *by number* ("generalises Pattern 42", "see Pattern
51"). Renumbering would silently redirect those citations to different content,
which is a worse defect than the duplication. A fix must renumber **and** update
every inbound reference in the same change, and should be its own pass with the
reference graph verified before and after.

## Pattern 56 — The standing depositor-file monitor (the product on this plane, not the payout)

**The insight from pass 18:** every deposit-insurance regime obliges a bank to
keep depositor data *fit to produce*, and three (US, Canada, Australia) require
periodic testing or attestation. The payout happens once; the readiness duty is
continuous. Build for the duty.

**Wire it up:**

1. **Extract** from the core. On `Fineract` (already tabled on this KB) read the
   deposit tables directly; elsewhere land a daily snapshot.
2. **Land it in `duckdb/duckdb`** (MIT, 1,072 B `075c33400ffc`). A 2-million-account
   aggregation — the exact Part 370 "larger covered institution" threshold —
   runs in-process without a cluster.
3. **Resolve depositors with `moj-analytical-services/splink`** (MIT, 1,076 B
   `b985d2c0fca6`), DuckDB backend. This is the core step: accounts → one
   depositor, with no shared key. Pre-block with
   `Bergvca/string_grouper` (MIT, 1,075 B `49a43f6d7e27`) to keep candidate
   pairs tractable, and score with `rapidfuzz/RapidFuzz` (MIT, 1,092 B
   `f34ccdffdff5`).
4. **Declare the output shape as a schema, per jurisdiction**, in
   `unionai-oss/pandera` (MIT, 1,071 B `142d0a4e2b2a`) for typed dataframe
   contracts, and `frictionlessdata/frictionless-py` (MIT, 1,097 B
   `5f9048803ee2`) for the flat-file layer — Part 370 output files are
   **pipe-delimited ASCII with no padding of leading/trailing spaces or zeros**,
   which is a Table Schema problem, not a dataframe problem.
5. **Assert the standing duty with `great-expectations/great_expectations`**
   (Apache-2.0, 11,357 B `b40930bbcf80` — **pin the `develop` branch, not
   `main`**). The suite encodes "fields that *would* be required are populated
   today", and runs nightly. This is the part that is worth money every month.
6. **Diff each run against the last with `capitalone/datacompy`** (Apache-2.0,
   11,357 B `58d1e17ffe51`). Part 370 expects **multiple sequential submissions
   with iterative recalculation as information arrives** — so run-to-run
   reconciliation is a first-class requirement, not a nicety. Using a bank's own
   library for it is also an easy thing to defend in a procurement review.
7. **Make derivation auditable with `dbt-labs/dbt-core`** (Apache-2.0, 11,343 B
   `aaec0fc491a8`). When the regulator asks how a field was derived, the answer
   is a versioned, tested model — which is also, in substance, what Macro
   Global sells separately as "SCV Alliance".
8. **Agent layer, gated.** Expose steps 5–7 to an agent via
   `motherduckdb/mcp-server-motherduck` (MIT, 1,067 B `4e3ebcc3d8c2`) and
   `MammothGrowth/dbt-cli-mcp` (MIT, 1,071 B `ee6184bcff5b`, dormant ~20 mo —
   vendor it). Copy the write-gating default from
   `dbett4/regulated-reporting-mcp` (MIT, 1,069 B `fb7f4d7cd700`): **the agent
   investigates and drafts; a human confirms anything that writes or submits.**

**Do not use `sodadata/soda-core`** here however well it fits: Elastic License
2.0 (3,804 B, `572dca2c34e2`) forbids providing the software to third parties as
a hosted or managed service. If Globant operates the platform for the client,
that is the prohibited shape. `great_expectations` and `deequ` do the same job
under Apache-2.0.

---

## Pattern 57 — The jurisdiction emitter: one engine, eight clocks

**The pass-18 finding this implements:** the depositor file is nearly the same
artefact everywhere; what differs is **when it must exist and who computes it**.
So build one resolution engine and treat the regime as configuration.

**Shape:** a shared core (Pattern 56 steps 1–3) plus a per-regime emitter
module. Each module declares three things, and only three:

- **The trigger and the clock.** `US`: on demand, continuously computable.
  `UK`: 24h from unavailability or PRA/FSCS request, clock starting at **end of
  the business day of the request**. `AU`: 48h. `IN`: 45 days post-All-Inclusive
  Directions. `BR`: on the liquidator's list, ~30 business days. Encode the
  clock as data — it is the field most likely to be wrong in a hand-built
  system.
- **The aggregation rule.** Not uniform, and about to be less so: under
  **Directive (EU) 2026/804 Article 8b** a DGS **does not aggregate a client's
  own deposits held at the same institution**, conditional on each client being
  *identified or identifiable*. Model aggregation as a predicate over
  (depositor, capacity, product), never as a `GROUP BY` on a customer id.
- **The file shape.** `US`: four linked pipe-delimited ASCII tables with the
  unique identifier present in **all four**, plus an Appendix C credit-balance
  file. `UK`: **two** files — SCV **and Exclusions View** — plus an SCV
  Effectiveness Report. `CA`: CDIC tables including 0130 Deposit Account Data
  and 0237 Trust Account Type. `JP`: the DICJ's prescribed format.

**Build order, driven by where the money and the deadlines actually are:**
**UK first** (hardest live deadline at 24h, largest addressable set of small
institutions, and the £120,000 disclosure deadline of 31 May 2026 is already
past, so there is a live finding to lead with). **US second**, but build to the
**4 November 2026 proposal**, not to Part 370 as it stands — 21 of the 26
proposed fields are already required, so the delta is modest and the client who
builds to the old rule rebuilds. **Canada third** (closest to the US target
model). **EU last**: the EBA technical standard under Article 16a(7) is not due
until **11 May 2027** and the rule applies from **2028** — anything built now
is built against an unwritten spec.

---

## Pattern 58 — The licence-truth gate, extended for Form 8 (vendored-licence false positives)

Pattern 53 on this KB built a CI step that reads licence bytes rather than
badges. Pass 18 found a failure mode it does not catch, so extend it.

**The gap:** Pattern 53 asks "what licence does this repo have?" A tree-walking
scanner answered **Apache-2.0** for `wdavalos/compliance-intelligence-mcp`,
whose author granted **nothing** — the only licence documents in its 5,815-file
tree belong to vendored `@apify/*` dependencies (11,355 B, `3034918b01d6`),
because `node_modules/` is committed. Forms 6 and 7 were false negatives, where
a real grant hid from the scanner. **This is the inverse, and the inverse is
worse: it manufactures permission that was never given.**

**The added checks, in order:**

1. **Enumerate licence paths without downloading blobs:**
   `git clone --depth 1 --filter=blob:none --no-checkout <url>` then
   `git ls-tree -r HEAD --name-only | grep -iE 'licen[cs]e|copying|notice'`.
   Cheap, definitive, and it does not guess filenames.
2. **Reject any grant not at the repository root.** A licence under
   `node_modules/`, `vendor/`, `third_party/` or `thirdParty/` speaks only for
   that directory. **Fail the build if the *only* licence found is nested.**
   (`zinggAI/zingg` legitimately carries both: a real root AGPL-3.0 **and** a
   `thirdParty/` set. Root presence is the discriminator.)
3. **Read the package manifest before declaring a gap.** `kosukeimai/fastLink`
   has **no licence file at all**; its grant is `License: GPL(>= 3)` in the R
   **`DESCRIPTION`** (1,508 B, `4ec39b50b81b`). Check `DESCRIPTION` (R),
   `Cargo.toml` (Rust), `pom.xml` (Maven), `package.json`, `pyproject.toml`.
   Three ecosystems have now produced manifest-only grants on this fleet.
4. **Extend the filename ladder** with `LICENCE` (British spelling, which is how
   the legal KB found `WithSecureLabs/chainsaw`), `LICENSE.txt`, `LICENSE.md`
   and `LICENSE-2.0.txt`.
5. **Record `(size, sha256-12)`, and trust only the sha.** Measured this pass:
   two Apache-2.0 files of **exactly 11,357 bytes with different sha**
   (`b40930bbcf80`, `58d1e17ffe51`), and two MIT files of **exactly 1,071 bytes
   with different sha** (`142d0a4e2b2a`, `ee6184bcff5b`). **Size never
   identifies a file.**
6. **Classify by family before worrying about the delta.** For **Apache-2.0**
   the varying bytes are whitespace and `{}`-vs-`[]` placeholder style and mean
   nothing. For **MIT** the varying bytes are the copyright line and mean
   everything. So an Apache size mismatch is noise; an MIT size mismatch is a
   different owner. Encode that distinction or the gate will cry wolf.
7. **Fail on source-available licences explicitly, by name.** Elastic License
   2.0, BUSL, SSPL and the Confluent Community Licence are not open source.
   `sodadata/soda-core` is the live example on this plane: its
   no-hosted-or-managed-service limitation is incompatible with Globant
   operating the platform for a client.

---

## Pattern 59 — The disclosure-drift check: a one-day engagement opener for UK deposit takers

**Why this exists:** PRA **PS24/25** (18 November 2025) raised the FSCS limit
**£85,000 → £120,000** for failures on or after **1 December 2025**, with the
temporary high balance limit **£1m → £1.4m**, and required firms to update
disclosure materials and deposit compensation information by **31 May 2026** —
**six months ago as of this pass.** Stale disclosure is a breach that is
cheap to find and embarrassing to leave.

**The recipe, deliberately small:**

1. Crawl the client's public surfaces — product pages, PDF terms, branch
   posters, in-app compensation screens, onboarding flows — and extract every
   monetary figure near deposit-protection language.
2. Flag any surviving `£85,000` or `£1 million`, and any missing FSCS
   information sheet. Use `rapidfuzz/RapidFuzz` (MIT) for the near-miss
   phrasings; the figures themselves need no model.
3. Cross-check the **Exclusions View** logic while you are in there: the same
   PRA Depositor Protection part governs both, and a firm whose disclosures
   drifted has usually not revisited its exclusions mapping either.
4. Deliver a findings list mapped to PRA rule references, then propose
   Pattern 56 as the standing control that prevents recurrence.

**Why it opens doors:** it is verifiable from outside the client, needs no data
access, no procurement and no NDA to *produce*, and it lands on the desk of the
person who owns the 24-hour SCV obligation. Then note the second, larger fact:
the **FDIC's 4 November 2026 proposal** moves the US to the same
regulator-computes model, so a group with UK and US entities has one programme,
not two. **Check the current FSCS SCV guide and the PRA Rulebook before the
deliverable goes out** — the FSCS guide was revised in December 2025 and this
pass read it only through secondary sources.

## Pattern 60 — The owner-search evidence pack: build the proof, not the filer

**Plane:** dormant accounts / unclaimed property. **Regions:** all; the
evidence obligation differs per jurisdiction but the artefact does not.

**Why this and not a NAUPA writer.** The client already has a filer — HRS Pro
free, or Kelmar/Sovos/Tracker paid (`verticals/solutions.md`). Competing with
free closed software to emit a fixed-width file is a losing engagement. What
nobody sells, and what *Knellinger v. Young* made legally salient
(`intel/trends.md` T110), is **proof that the owner search and the statutory
notice were actually performed**. The surviving claim in that litigation is that
officials did not follow the statutory notification process. Build the evidence.

**The stack — all MIT/BSD, all measured by bytes in `repos/foundations.md`:**

1. **Normalise the owner name.** `datamade/probablepeople` (MIT, 2,123 B
   `151548d98dab`) parses the owner string into components *and* classifies
   person vs company. Do this first: the NAUPA owner-name fields cannot be
   populated from an unsegmented string, and a company is not a missing person.
2. **Normalise the address.** `datamade/usaddress` (MIT, same 2,123 B file) for
   US records; `openvenues/libpostal` (MIT, 1,078 B `ec06571cf67b`) for anything
   non-US — it is trained on OpenStreetMap and handles non-US address forms,
   which is what lets this pattern leave the United States.
3. **Block cheaply.** `rapidfuzz/RapidFuzz` (MIT, 1,092 B `f34ccdffdff5`) for
   candidate generation, plus `jamesturk/jellyfish` (MIT, 1,067 B
   `684bda4f0009`) for phonetic keys (NYSIIS/Metaphone). Phonetics earns its
   place here specifically: genuinely old dormant records carry
   transcription-era misspellings that edit distance alone misses.
4. **Link probabilistically.** `moj-analytical-services/splink` (MIT, 1,076 B
   `b985d2c0fca6`) as the primary matcher — Fellegi-Sunter with unsupervised EM,
   DuckDB backend for a single-node engagement.
5. **Second opinion, independent implementation.** `J535D165/recordlinkage`
   (BSD-3, 1,499 B `2418e3a4fda0`) scores the same candidate pairs. **Disagree →
   human review.** This is the differential-oracle discipline this KB has used
   since Pattern 20; here the oracle protects against a false *negative*, which
   is the expensive direction: a missed match becomes an escheated account.
6. **Human sign-off where the law expects a person.** `dedupeio/dedupe` (MIT,
   1,118 B `b56e9035c983`) for the active-learning review queue. Keep the
   reviewer's decision, the model version and the timestamp.

**The deliverable is the ledger, not the match.** Emit one immutable record per
owner per cycle: input record hash, parser versions, candidate set, both
scores, the disagreement flag, the reviewer identity if any, the address the
notice was sent to, the send date, and the return/undeliverable outcome. That
ledger is what answers a *Knellinger*-shaped question, an escheat audit, and a
Brazilian or Colombian claimant query, from one artefact.

**Keep the model out of the decision path.** The agent drafts the notice and
ranks candidates; it does not decide that an owner is unreachable. Same
boundary as Patterns 41 and 51.

**What you may not do.** Do not fork `RonKat2008/escheat-agent` or any of the
six repositories in `agents/top.md`. They have **no licence**, and two
affirmatively declare `"private": true`. Read them as specification — the
`docs/naupa-format.md` and `rules/{CA,DE,TX}.json` layout is genuinely
instructive — and write your own.

---

## Pattern 61 — The NAUPA II → NAUPA III co-existence harness (build it before the transition, not during)

**Plane:** US unclaimed property. **Region:** North America.

**The dated opening.** NAUPA II is the format in production and every state has
used the NAUPA standard since 2004. **NAUPA III is reported as expected within
the coming year, and as co-existing with NAUPA II through the transition.**
A versioned prescribed format with a stated co-existence window is Pattern 48's
exact shape (CAT dual-regime), and the engagement window opens *before* the
cutover, not after.

**The recipe.**

1. **One canonical internal model**, holder-side, version-free. Owner, property
   type, dormancy trigger date, amount, relationship, last-contact evidence.
   Neither NAUPA version is the internal model — both are emitters.
2. **Two emitters, one source.** `emit_naupa2()` and `emit_naupa3()` over the
   same canonical record.
3. **The differential oracle is the whole product.** For every holder record,
   emit both, parse both back into the canonical model, and **assert the
   round-trips are equal**. Any field that cannot survive both round-trips is a
   migration finding — and migration findings are the billable output during a
   co-existence window, because every holder has to produce them and none of
   them has tooling.
4. **Pin the rules per state, per version, with history.** The one substantial
   (unlicensed) repository on this plane got this part right and it is worth
   copying as a *design*: versioned per-state rule packs with a history
   directory. Reimplement it; do not copy the files.
5. **Gate in CI** with Pattern 53's licence-truth step and Pattern 58's
   vendored-licence false-positive extension — and with this pass's correction:
   the licence ladder must anchor to a path segment, `(^|/)(licen[cs]e|copying|
   unlicense)([.-][a-z0-9]+)?$`, never a substring, because on this plane
   `notice.ts` is domain code and will otherwise be reported as a licence file.

**Do not assert the NAUPA III date to a client.** It is from a reporting summary;
the primary page could not be fetched from this session. Confirm it at
`unclaimed.org` before it enters a statement of work.

---

## Pattern 62 — The balance-band router: amount is a routing key, not a column

**Plane:** dormant accounts, cross-border. **Regions:** all four.

**The finding this implements.** `intel/trends.md` T112: five jurisdictions
independently made the legal fate of dormant money depend on **how much of it
there is**, and they do not agree on the direction. A system that stores the
balance as a display field will be wrong in most of them.

**The routing table — encode it as data, verify each row against primary
sources before use:**

| Jurisdiction | Band | Consequence |
|---|---|---|
| **Canada** | < C$1,000 | Bank of Canada holds **30 years** |
| **Canada** | ≥ C$1,000 | Bank of Canada holds **100 years** |
| **Australia** | < A$500 | Claim is made **at the bank** |
| **Australia** | ≥ A$500 | Held by **ASIC** |
| **Switzerland** | ≤ CHF 500 | Transferred **without publication** |
| **Switzerland** | > CHF 500 or unknown value | **Published** on `dormantaccounts.ch`; publication is a legal step |
| **Mexico** | ≤ 300 days of minimum wage | **Donated** to *beneficencia pública* |
| **Mexico** | > 300 days of minimum wage | **Stays in the *cuenta global*** — never donated |
| **Colombia** | > 322 UVR | Transferred to **ICETEX** *a título de mutuo* |

**Build it as Pattern 57's jurisdiction emitter plus a band dimension.** Pattern
57 established one engine over eight clocks; this adds the second axis. The
engine takes `(jurisdiction, last_contact_date, balance, currency, as_of)` and
returns the regime, the clock, the next statutory action and **the citation**.

**Three mechanical traps, all real:**

- **Two of the thresholds are indexed, not fixed.** Mexico's is *300 days of
  minimum wage* (≈MXN 315.04/day in 2026) and Colombia's is *322 UVR* — a
  daily-revalued unit. Hardcoding a peso figure silently decays. Store the
  **unit and the multiplier**, resolve the rate at evaluation time, and keep the
  rate's as-of date in the output. This is the same discipline as Pattern 25
  (no figure without a key).
- **Mexico's direction is inverted** relative to intuition and to its
  neighbours: the small balances leave and the large ones stay. Any shared
  "escheat threshold above which money is taken" abstraction encodes the wrong
  sign for Mexico.
- **Brazil and India have no band because they have no transfer of title.**
  Brazil's SVR leaves the money at the institution entirely; India's UDGAM is a
  search portal and **not** a claim-settlement portal, so the claim routes back
  through the bank. Model "no transfer" as a first-class regime, not as a
  threshold of infinity.

**Deliverable.** A rules library plus a conformance fixture per jurisdiction —
and per Pattern 29, the **fixture is the deliverable**: a client's second line
will accept a dated, cited fixture set and will not accept a model's assurance.

## Pattern 63 — The allocation coefficient: parameterise the regime instead of encoding it

**Problem.** A bank operating in more than one of the five jurisdictions on this
plane cannot encode "the" reimbursement rule, because the five rules are not
variants of each other: one is arithmetic, two are conduct findings by a third
party, one is a traceability walk, one does not exist.

**Recipe.** Take the design from `junekashif/Kreaton` (MIT) rather than its
code: `types.ts:444` exposes *"Share of unrecovered loss borne by the PSP"* as a
float. Lift that into a routing layer:

1. Detection and scoring: `tazama-lf/frms-coe-lib` (Apache-2.0) into the Tazama
   engine, or `portable-genai/app-fraud-interdiction` if you want the
   deterministic citation core.
2. One **regime descriptor** per market, as data, never as a branch:
   - `UK` — `split: {sending: 0.5, receiving: 0.5}`, `cap_gbp: 85000`,
     `claim_window_months: 13`, `pay_within_business_days: 5`.
   - `SG` — `waterfall: [bank, telco, customer]`, gated on duty findings;
     scope limited to phishing with credential entry.
   - `AU` — `allocator: external`, `forum: AFCA`, `multilateral: true`; no
     reimbursement right, so the coefficient is *unknown until determined*.
   - `BR` — `allocator: trace`, `max_layers: 5` (Pix MED 2.0).
   - `US` — `statutory_share: 0`, with a separate voluntary-scheme descriptor.
3. Claim workflow: `tazama-lf/case-management-system` (Apache-2.0, 12★).
4. The engine resolves the coefficient per transaction; it never knows which
   country it is in.

**Why this and not a rules engine per market.** Three of the five coefficients
are not computable at payment time — `AU` is literally unknown until a
determination lands. A design that treats the share as *data with a
provenance* models that correctly; a rules engine per market has to pretend the
answer exists.

**Caveat to state to the client.** Kreaton's corpus is UPI/India
(`Faster Payments` appears in zero files). Use it as a design and a test
corpus, not as a UK asset.

## Pattern 64 — Supply the instruments to the engine that ships fictional ones

**The opportunity, stated plainly: the engine is built and its law is a
placeholder.** `portable-genai/app-fraud-interdiction` (Apache-2.0) has the
architecture a second-line function will accept — pure deterministic decision,
PII redacted before audit, a citation on every result, consequential outcomes
routed to a human by rule R8, and all policy numbers held as data so the engine
carries no threshold literal and no market branch. Its own
`docs/faq/compliance-faq.md` and `docs/ADOPTING.md` then declare that the cited
instruments are **fictional**.

**Recipe.**

1. Fork it. Leave `src/` alone — the point is that you do not touch the engine.
2. Replace the fictional instruments in `rulepacks/sg_app.yaml` and
   `rulepacks/au_scam_duty.yaml`:
   - `MAS-PSN08-FICTIONAL` → the real MAS/IMDA Shared Responsibility Framework
     duty references, with the waterfall's actual gating (bank liable on any
     duty breach; telco only if the bank met all duties, the telco breached an
     SMS duty, and the lure arrived by SMS).
   - `AU-SPF-DUTY-FICTIONAL` → the Scams Prevention Framework obligations, with
     the commencement reality: rules in force 31 August 2026, SPF entities in
     AFCA from 1 September 2026, most substantive obligations from
     31 March 2027.
3. Keep `MAX_WARNING_CHARS` and the coached-phrase lexicon as the client's own
   policy; these are the parts their conduct team will argue about.
4. Run `make gate` (lint, type, test, eval) as the acceptance gate, and
   `make audit` in CI. The repo already treats the dependency audit as a hard
   gate — inherit that rather than rebuilding it.
5. Ship the **instrument map** as the deliverable: clause locator, duty, the
   rule that cites it, the evidence field that proves it.

**Scoping honesty.** This is a weeks-scale mapping engagement on top of someone
else's Apache-2.0 engine, not a platform build. Say so; it is the reason it
closes.

## Pattern 65 — The scaffold-licence probe: read `package.json` before citing any repo

**Why.** `dwp/confirmation-of-payee` has a government owner, a correctly spelled
British `LICENCE.txt`, and Crown copyright — and contains **no Confirmation of
Payee code at all**. It is an unmodified GOV.UK Prototype Kit instance whose
`package.json` declares `"name": "govuk-prototype-kit"`. The MIT grant is the
kit's, inherited. Licence-defect tier 14 for this KB: **the licence describes
the scaffold, not the repo.**

**The probe, in order, before any repo enters a deliverable.**

1. **Identity.** `jq -r .name package.json` (or the language equivalent:
   `pyproject.toml` `[project].name`, `Cargo.toml` `[package].name`). If it
   differs from the repo name, **the tree is a scaffold** — the licence and the
   dependency set describe the template, and the subject matter may be absent.
2. **Licence file, with the corrected matcher.** `^(licen[cs]e|copying|unlicense|notice)[^/]*$`
   — case-insensitive, British spelling, suffixes, and `NOTICE` included.
   `LICENCE.txt` fails a naive `LICENSE` glob.
3. **Bytes, not labels.** Hash the file. If the API refuses the repo (HTTP 403
   in this session), `git clone --depth 1` through the git proxy still works —
   that is how this pass measured four repos the API would not describe.
4. **Subject-matter confirmation in the tree, never from the README.** Grep the
   plane's own vocabulary against source files only.
5. **Numeric probes need units and boundaries.** This pass nearly recorded that
   Kreaton implements the £85,000 statutory cap: `85000` matched five files, but
   four were `data/*.json` floats — `0.3638285000003669` contains `85000`.
   **Fifth consecutive substring trap in the fleet and the first inside a
   number.** Probe `85,000` and `85000` with word boundaries, exclude generated
   data directories, and sample the hits.

## Pattern 66 — The duty-evidence pack for a waterfall regime

**Where it applies.** Singapore and Australia, and any future conduct-based
regime. **Not** the UK, where the split is arithmetic and this pack has no
buyer.

**The commercial fact that makes it urgent.** Under the Singapore waterfall the
bank bears the entire loss **if it breached any of its duties — even if the
telco also failed.** Liability does not apportion by fault; it falls to the
first party that cannot prove compliance. A bank that cannot evidence its duties
loses claims it would otherwise have won.

**Recipe.**

1. Enumerate each duty as a testable assertion with a retention period. The
   SRF's concrete example: the **12-hour cooling-off period on new device
   setup**. The assertion is not "we have cooling-off" but "for this customer,
   on this device, the window opened at T and the disputed payment left at
   T+n".
2. Emit a per-payment evidence record at decision time, not at dispute time.
   Use `app-fraud-interdiction`'s citation-per-result shape (Pattern 64) so each
   record already names the duty it discharges.
3. Route the consequential cases to a human and keep the routing decision
   (rule R8) — a determination forum will read the escalation, not just the
   score.
4. File the pack into `tazama-lf/case-management-system` so the claim, the
   evidence and the outcome live in one case.
5. For Australia, model the allocator as **external and multilateral**: AFCA has
   had jurisdiction over *receiving* banks since 12 March 2026 and can allocate
   across parties. The receiving bank's recall-and-block responsiveness is
   reported to carry significant weight, so **timestamp the recall request and
   the block, inbound and outbound.**

**Do not promise a reimbursement outcome.** The SPF creates no reimbursement
right, and if both bank and telco met their duties under the SRF, no payout is
required and the victim bears the loss. The pack buys defensibility, not a
result.

## Pattern 67 — The AAOIFI FAS 45/46/47 disclosure pack, built because nothing exists to buy

**The gap this fills.** FAS 45 (quasi-equity including investment accounts),
FAS 46 (off-balance-sheet assets under management) and FAS 47 (transfers between
investment pools) are effective for periods beginning **on or after 1 January
2026**. T127 establishes that permissive implementations number **zero**. This
is the cleanest build-not-buy case on the plane.

**Why it is tractable despite the emptiness.** The three standards share one
underlying problem: **investment-account money is not the institution's own
money, and the disclosure has to prove where it sat and where it moved.** That
is a ledger-partition-and-transfer problem, which is a solved shape.

**Wiring, concretely.**

1. **Substrate:** [apache/fineract](https://github.com/apache/fineract)
   (Apache-2.0). Model unrestricted and restricted investment accounts as
   distinct product types with their own GL partitions. Fineract's accounting
   layer already separates portfolios; what it has never carried is the
   *quasi-equity* classification FAS 45 requires — verified zero (`AAOIFI` 0,
   `shariah` 0).
2. **Transfer register (FAS 47):** every movement between investment pools as an
   append-only event with pool-in, pool-out, basis of allocation and the
   approving authority. FAS 47 exists because these transfers are the classic
   site of cross-subsidy between investors; the artefact a reviewer wants is the
   **sequence**, not the closing balance.
3. **Off-balance-sheet register (FAS 46):** AUM managed but not owned, keyed to
   the mandate that authorises it. This is the one of the three that most
   resembles conventional custody reporting, so look there for prior art rather
   than at Islamic-specific repos, which have none.
4. **Presentation:** render against AAOIFI's **Accounting Technical Release of
   illustrative condensed interim financial statements** (issued to support
   FAS 41). It is prose and illustrative, not a schema — so it is a target to
   match by eye, and the matching is the deliverable's acceptance criterion.
5. **Do not** reach for `mahmut808/aaoifi-shariah-compliance-engine` here. It is
   AGPL-3.0 and, per T130, an **SS** engine — wrong licence and wrong half of
   AAOIFI.

**State plainly to the client what this is not.** There is no filing portal, no
XBRL taxonomy and no central ingestor (T128). The deliverable's consumer is the
institution's own auditor and Shariah Supervisory Board, which means the
acceptance test is **a human reading a statement**, and the pack must be built
to be read, not to validate.

## Pattern 68 — Sukuk analytics on a genuinely permissive base

**Start from [FaiyazEnayet/sukuklab](https://github.com/FaiyazEnayet/sukuklab)**
(MIT, 1070 B licence, pushed 2026-12-03). Verified in the tree: `curve.jl`,
`curve_risk.jl`, `quote_risk.jl`, `marketdata.jl`, `numerics.jl`, `reports.jl`,
with `_bullet_price`, `_cashflow_dprice_dyield`, `_curve_price_at`,
`_bisect_zero` and `_check_bump_shock`. Pricing, yield derivatives, curve risk
and bump shocks are already there.

**Wiring.**

1. **Pricing and risk:** `sukuklab` as the engine. It is Julia — a staffing
   constraint to name up front, not a technical defect. Wrap it behind a thin
   service boundary so the language choice stays an implementation detail.
2. **What you must add, because no permissive repo supplies it:** the
   **structure layer**. A sukuk's cash flows derive from an underlying asset and
   contract (ijarah, murabaha, musharakah, wakala), and the profit rate is not
   interest. `sukuklab` prices cash flows; it does not derive them from the
   contract. **That derivation is the proprietary value and it is unbuilt
   everywhere** — `ijarah` returns 37 repos total, `musharakah` 22, and the top
   results are 0–3★.
3. **Contract invariants:** use Pattern 69 as the acceptance oracle.
4. **Market context for sizing a mandate, not for a market slide:** Moody's
   forecasts roughly **$280bn** of global sukuk issuance for full-year 2026,
   about flat on 2025, with corporate issuance up ~15% in H1 2026. Do **not**
   mix that with the **$1.53tn** "sukuk market value" figure from Research and
   Markets — one is annual issuance, the other is an outstanding-stock measure.
   See `intel/market.md` for the full spread and its scopes.

## Pattern 69 — Use the Lean 4 Murabaha proofs as an acceptance oracle over a custom core-banking module

**This is the pattern that only exists because of one 0★ repo, and it is the
most defensible artefact on the plane.**

[sayyadirfanali/murabaha](https://github.com/sayyadirfanali/murabaha) (MIT,
1073 B) is a **Lean 4 formalisation of a Murabaha contract**. Verified in
`Murabaha/Model.lean` and `Murabaha/Theorems.lean`: `def WellFormed`,
`def PriceInvariant`, and the theorems `run_preserves`,
`scheduledTotal_le_price`, `priceInvariant_init`, `penaltyInvariant_init`,
`late_iff_behind`.

**`scheduledTotal_le_price` is a machine-checked proof that the payment schedule
can never exceed the agreed sale price.** In Murabaha that is not a nicety: a
schedule that can grow past the agreed price is riba, and the whole contract
fails its Shariah basis. The proof turns "we assert no riba creep" into "we
proved no riba creep".

**Wiring.**

1. **Extract the invariants, not the code.** Read the Lean model and lift its
   invariants into an executable property-test suite over whatever module you
   actually ship — the Fineract custom product of Pattern 70, or a service.
   `scheduledTotal_le_price`, `priceInvariant_init` and `penaltyInvariant_init`
   become properties; `late_iff_behind` becomes the definition of delinquency,
   which is usually where implementations quietly disagree with the contract.
2. **Why bother:** approval on this plane runs through **legal, compliance,
   audit *and* Shariah scholars** (EMEA reporting, `verticals/solutions.md`).
   A scholar cannot read your Java. A stated invariant with a mechanical proof
   behind it, and a test suite demonstrating the implementation satisfies it, is
   the one artefact that addresses that gate on its own terms.
3. **Honest limits.** It is one contract type (murabaha), one author, 0★, and
   the Lean proofs constrain the *model*, not your implementation — the test
   suite is what connects them, and writing it is the actual work. Do not sell
   the proof as covering shipped code.

## Pattern 70 — The Islamic product module for Fineract, and the licence routing that decides its shape

**The opportunity, measured.** Apache Fineract scores **zero** on `murabaha`,
`sukuk`, `AAOIFI`, `ijarah` and `shariah`. Integrators (Intelligrow, Fiter,
CoorB) advertise Murabaha and Tawarruq on Fineract/Mifos X. The only public
artefact is [one PR on a personal
fork](https://github.com/wkigenyi/fineract/pull/1). **The capability has been
built privately several times and exists in the commons zero times.**

**Wiring.**

1. **Contract mechanics, taken from working code rather than from a standard
   PDF:** [syakirinpahimi/tawarruq-system](https://github.com/syakirinpahimi/tawarruq-system)
   (MIT) encodes an explicit **four-step commodity workflow** — the bank buys
   the commodity, then sells it on. The `wkigenyi` PR contributes the guard that
   matters most in practice: **block disbursal until the purchase is recorded.**
   That single ordering rule is what separates a Murabaha from a loan, and it is
   an ordering constraint, which is cheap to enforce and easy to prove.
2. **Product definition in Fineract:** a custom product type per contract
   (murabaha, ijarah, tawarruq) with the purchase-before-disbursal guard as a
   hard precondition, following the fork's approach of adding under a custom path
   rather than patching upstream — it keeps you upgradeable.
3. **Correctness gate:** Pattern 69.
4. **Screening, if the engagement needs it — route by licence, and the routing
   is the point:**
   - **Proprietary deliverable →**
     [goww7/halalterminal-claude-skills](https://github.com/goww7/halalterminal-claude-skills)
     (Apache-2.0). **Read its 208 B NOTICE first:** it carries *"Powered by
     Halal Terminal"*, and Apache §4(d) obliges you to reproduce it in
     derivatives. A client who will not ship a third-party brand line must be
     told before you adopt it, not after.
   - **Internal or AGPL-tolerant →**
     [mahmut808/aaoifi-shariah-compliance-engine](https://github.com/mahmut808/aaoifi-shariah-compliance-engine)
     (AGPL-3.0), the most substantial engine available, trilingual AR/TR/EN.
   - **Solver-backed reasoning →**
     [Ashmaawyy/Sanad-Fintech-Sharia-Compliance-Automation](https://github.com/Ashmaawyy/Sanad-Fintech-Sharia-Compliance-Automation)
     (Apache-2.0), which pairs LLM extraction with a **Z3** consistency check and
     keeps a human reviewer in the loop.
5. **Integration surface:** the
   [Islamic-Open-Finance](https://github.com/Islamic-Open-Finance/iof-openapi)
   Apache-2.0 OpenAPI 3.1 spec (43 paths, 59 operations) and its typed
   Python/TypeScript SDKs are a reasonable external contract to borrow. **Do not
   repeat its "109 Shariah-native rails / AAOIFI + IFSB compliant" claim** — the
   artefact names only murabaha and zakat, and no FAS or IFSB reference appears
   anywhere in it.

**Upstreaming is the strategic move, not a nicety.** Mifos contributed Mifos X
to the ASF in 2015; there is no technical or licensing barrier to an Islamic
product module upstream, only the absence of a funder. A studio that upstreams
it stops re-selling the same private build to each client and starts owning the
reference implementation every integrator then configures.

## Pattern 71 — The fully permissive DORA Register of Information pipeline, with nothing copyleft in the chain

**The opportunity, measured.** The ESAs' 2024 dry run screened **947 registers**
against **116 data-quality checks**; **6.5% passed all of them**, and **86% of
all errors were missing mandatory information**. The next reference date is
**31 December 2026**, submission by **31 March 2027**. The most complete open
implementation on the plane, `afkzonagroup/roster`, is **AGPL-3.0** — fine
internally, fatal if the client's register becomes a hosted service. A
completely permissive route exists and nobody has published it as a route.

**Wiring.**

1. **Generate and validate:**
   [philippru/theodora](https://github.com/philippru/theodora) (Apache-2.0,
   54 files / 35 src). It builds all 15 templates (B_01.01–B_99.01) and writes
   the xBRL-CSV package. **Provision `spec/its/`, `spec/dpm/` and
   `spec/validation/` first** — the clone ships them as empty `.gitkeep`
   directories, because the EBA taxonomy is not redistributed. This is a real
   setup step, not a README flourish.
2. **Cross-check against the reference processor:**
   [Arelle/Arelle](https://github.com/Arelle/Arelle) (Apache-2.0, 265★, **branch
   `master`**) via Theodora's `--extra arelle`. Two independent validators
   disagreeing is the cheapest possible bug detector on a 15-template relational
   filing.
3. **Preflight the 116 checks before you ever touch the portal:**
   [plusultra-tools/dora-roi-validator](https://github.com/plusultra-tools/dora-roi-validator)
   (MIT) runs them as a gate; add
   [manea/doracheck](https://github.com/manea/doracheck) (MIT) for the
   relational integrity across templates, which is where "missing mandatory
   information" usually actually originates.
4. **Fix the LEI column separately, because it fails on its own:**
   [kakoullig-hue/dora-lei-check](https://github.com/kakoullig-hue/dora-lei-check)
   (MIT) validates every LEI against GLEIF locally. ISO 17442 validity and
   *GLEIF-registered* are different predicates; the register needs the second.
5. **Package writer, if you need your own emitter rather than Theodora's:**
   [anisgodev/xbrl-csv](https://github.com/anisgodev/xbrl-csv) (Apache-2.0),
   a standalone Java library with no Spring dependency.
6. **Agentic layer, optional:** Theodora's own `agent/` module already
   implements extract → reconcile → remediate. Point it at the client's contract
   repository rather than writing a new extraction agent.

**Licence result: Apache-2.0 + MIT end to end.** The client owns the pipeline
outright and can expose it as a service. **Do not substitute `roster` for
Theodora to save time** — it is the better tool and the wrong licence, and the
GitHub API reports it as NOASSERTION, so this is a trap a procurement scanner
will not catch.

## Pattern 72 — The product nobody has built: a GRC asset model that emits the regulator's artefact

**The opportunity, measured.** Four open GRC platforms model risks, controls,
assets and vendors — CISO Assistant (4,716★), OpenGRC (168★), SimpleRisk
(107★), MONARC (131★). **Not one of them emits an xBRL-CSV report package
against the EBA DORA taxonomy.** The register tools emit the package and have no
asset model. Entities therefore maintain the register in a spreadsheet beside
their GRC platform — which is precisely what `roster`'s README says it was
written for, and precisely why 86% of dry-run errors were missing mandatory
fields.

**Wiring, and the licence routing decides the architecture.**

1. **Do not fork CISO Assistant** unless the engagement tolerates AGPL. Its
   repository is AGPL-3.0 **and everything under `enterprise/` is under the
   intuitem Commercial Licence** — a dual-licence boundary inside one tree,
   which the GitHub API reports as NOASSERTION. OpenGRC is **Elastic License
   2.0** and may not be offered as a managed service at all.
2. **Build the control/asset spine on
   [usnistgov/OSCAL](https://github.com/usnistgov/OSCAL)** (981★, **US
   worldwide public domain** — no obligations of any kind). Component
   definitions and assessment results map cleanly onto DORA's
   function→provider→contract chain.
3. **Emit with Pattern 71's stack.** OSCAL component definitions → the 15
   templates. The join key is the critical-or-important-function identifier,
   which is the field clients most often cannot produce.
4. **Where the client already runs CISO Assistant or MONARC**, integrate rather
   than fork: read via their APIs, keep the emitter in your own
   permissively-licensed service, and the copyleft boundary stays on their side
   of the wire.

**Strategic note.** This is the only gap on the plane that is a *product* rather
than a script. Everything in Pattern 71 is a filing utility that a competitor
can rebuild in a quarter; an asset model that emits the regulator's artefact is
the thing the four incumbent platforms have each declined to build.

## Pattern 73 — Register-driven resilience testing: wire the filing stack to the chaos stack, which nobody has done

**The opportunity, measured.** DORA Arts. 24–27 require a digital
operational-resilience testing programme and, for significant entities,
threat-led penetration testing. Art. 28 requires a register naming every ICT
provider supporting a critical or important function. The chaos-engineering
commons is large, mature and uniformly Apache-2.0 —
[chaos-mesh](https://github.com/chaos-mesh/chaos-mesh) (8,009★),
[litmus](https://github.com/litmuschaos/litmus) (5,752★),
[chaostoolkit](https://github.com/chaostoolkit/chaostoolkit) (2,036★).
**No repo on this plane reads the register to decide what to break.** The two
stacks have never been connected, and the register is already a machine-readable
dependency map — which is what a chaos experiment plan needs as input.

**Wiring.**

1. **Parse the submitted register** with Pattern 71's validated package as the
   source of truth, not a spreadsheet export.
2. **Select targets:** every provider flagged as supporting a critical or
   important function, ranked by the register's own substitutability and
   concentration fields. Those fields exist precisely to express "this one is
   hard to replace" and are currently written for a supervisor and read by
   nobody.
3. **Generate experiments:**
   [chaostoolkit](https://github.com/chaostoolkit/chaostoolkit) experiment
   definitions per dependency (Apache-2.0, orchestration-level, the right layer
   for this); execute on Kubernetes workloads with
   [chaos-mesh](https://github.com/chaos-mesh/chaos-mesh) or
   [litmus](https://github.com/litmuschaos/litmus).
4. **Feed results back as evidence** into the Art. 24–27 testing programme, and
   into the register's exit-plan fields —
   [jvch0512/dora-ict-register](https://github.com/jvch0512/dora-ict-register)
   (MIT) already finds *missing* exit plans; a chaos run produces evidence that
   an exit plan was actually exercised.
5. **Do not build on
   [Netflix/chaosmonkey](https://github.com/Netflix/chaosmonkey)** despite its
   17,297★ — last push **2025-01-06**. Cite it as provenance; build on the
   maintained three.

**Strategic note.** The register makes this cheap: the hard part of chaos
engineering in a bank is agreeing what is critical, and a DORA filer has already
had to write that down, get it signed off and submit it to a supervisor.

## Pattern 74 — Pre-position for APRA CRS 230.0, and treat it as a dated bet rather than a guess

**The opportunity, dated.** Australia today has a CPS 230 para 51 material
service provider register, submitted annually through APRA Connect as an **XLSX
template** (first submission 1 October 2025; amendments effective 1 July 2026).
**The open-source commons for it is empty** — `CPS 230` returns 127 repositories
of which essentially all are *CpS 230 Computer Systems* coursework, and the one
real hit has no licence. APRA is consulting on **CRS 230.0**, which would make
the register a formal reporting standard: commencing **31 October 2027**, first
submission due **1 December 2027**, consultation closing **26 February 2027**.

**Why this is a bet with a stated mechanism rather than a hunch.** T133 holds
that permissive code appears when a dated obligation acquires a machine-readable
artefact, an obliged ingestor **and a public failure test**. Australia already
has the first two. CRS 230.0 is the event that could supply the third.

**Wiring.**

1. **Reuse the EU engine, discard the EU taxonomy.** Theodora's architecture —
   domain templates, a validation engine, an emitter — is Apache-2.0 and
   taxonomy-agnostic in shape. The EBA taxonomy is the EU-specific part.
2. **Model the MSP register and the exempt-provider categories** from the
   April 2026 template revision, which added exempt service providers and
   revised instructions.
3. **Build the validator first, not the UI.** The EU lesson is that the
   validator is what the market pays for: 6.5% of filers passed on their first
   public attempt.
4. **Hold until the consultation closes (26 February 2027)** before committing
   to a schema; APRA has said it will issue an updated APRA Connect return.

**Honest risk, stated.** If CRS 230.0 lands as a formalised spreadsheet with no
published validation-rule list, T133 predicts the commons stays empty — and this
pattern should not be built, because the demand signal that makes it fundable
will not exist. **This pattern is explicitly contingent on the falsifier
registered in T133.**

## Pattern 75 — The Brazil operational-resilience evidence pack, for a regime that has deadlines and zero code

**The opportunity, measured.** Brazil has a real, dated, recently tightened
regime and **zero repositories in any language**: a Portuguese-language census
(`resiliência operacional terceiros BCB`) returned **0**. **BCB Resolution
85/2021** with **CMN Resolution 4.893** governs cybersecurity policy and cloud
contracting; **Resolution BCB 538 of 18 December 2025** amended it with minimum
controls, **annual penetration testing** and **isolation of the Pix and STR
environments**, adaptation deadline **1 March 2026**; **Resolution BCB 552 of
3 March 2026** extended the regime to virtual-asset service providers.

**Wiring.**

1. **Contract and provider inventory:** reuse Pattern 72's OSCAL spine
   (public domain) rather than a GRC fork — Brazilian institutions here are
   frequently payment institutions and VASPs without an incumbent GRC platform.
2. **The annual penetration-test obligation is the hook**, because it recurs and
   it produces evidence. Drive it with Pattern 73's Apache-2.0 chaos stack for
   the availability half, and keep the pentest evidence against the provider
   inventory.
3. **Pix/STR isolation is a testable architectural assertion**, not a policy
   document: prove segmentation with injected faults and keep the run as
   evidence.
4. **Publish the inventory schema in Portuguese, permissively.** There is no
   incumbent to displace and no artefact to be compatible with — which is
   exactly the position the EU was in before 2024/2956.

**Honest caveat.** Unlike the EU, **BCB publishes no taxonomy and no validation
checks**, so per T133 the demand for a *validator* is not established. The
fundable artefact here is the evidence pack and the inventory, not a filing
validator.

## Pattern 76 — Canada: OSFI E-21 and B-10 without a filing artefact, and the restraint that implies

**The opportunity, dated.** OSFI's **E-21 Operational Risk Management and
Resilience** guideline reached **full-adherence expectation on 1 September 2026**
— i.e. already in force at this pass — and works alongside **B-10 Third-Party
Risk Management** (September 2023), which requires prompt notification of
material issues affecting critical operations delivered through third parties.
OSFI's **April 2026 frontier-AI technology bulletin** explicitly ties its
recommendations back to E-21 and B-10 and warns that third parties may struggle
to maintain services under sustained operational stress. **This closes a
regional gap this KB had declared open more than once: Canada now has a
measured, dated position on this plane.**

**Wiring, and what *not* to sell.**

1. **There is no Canadian register filing and no taxonomy.** Do not port Pattern
   71. Selling a filing validator into Canada is selling an artefact the
   regulator does not collect.
2. **Sell the mapping and the tolerances**, which is what E-21 actually
   requires: critical operations identified, dependencies mapped, tolerances for
   disruption set. OSCAL (public domain) for the model; Pattern 73's chaos stack
   to demonstrate that a tolerance is real rather than asserted.
3. **B-10 notification is an event pipeline, not a document.** Wire provider
   incident detection to a notification path with timestamps you can defend
   later.
4. **Carry the EU evidence discipline, not the EU deliverable.** The transferable
   asset from DORA engagements is the habit of treating resilience claims as
   things that must pass a test.

**Strategic note.** The frontier-AI bulletin is the opening: OSFI has put in
writing that AI dependence raises third-party and supply-chain risk and pointed
institutions at B-10's expectations about providers operating during
disruptions. That is a regulator-authored reason for an AI-using institution to
re-map its dependencies — and it arrived four months before E-21's adherence
date.

## Pattern 77 — Independent SRI validation, on an Apache-2.0 engine, sold as evidence rather than as a number (EMEA)

**Who buys it.** A UCITS or structured-product manufacturer that must publish a
Summary Risk Indicator of 1–7 on every KID and must be able to defend it to a
supervisor or a complaints body.

**The wiring, concretely.**

1. **`org-regit-io/regit-covariance`** (Apache-2.0, 11,357 B / `c71d239df917`,
   Rust, `main`) as the computation core. It takes a returns matrix, applies
   Marchenko–Pastur denoising and Ledoit–Wolf shrinkage, and emits VaR, SRI and
   **divergence flags** against the prescribed recipe.
2. **`monoid-gmbh/kid-annexes`** (MIT) as the *reference* implementation of the
   RTS (EU) 2017/653 Annex II path — sample covariance → Cornish-Fisher VaR →
   VaR-equivalent volatility against seven thresholds. Run both.
3. **`CaptorAB/findatex-schemas`** (MIT, branch `master`) to parse the EPT inputs
   so the engine is fed from the same file the distributor receives.
4. A thin agent layer — and this is the *only* place an LLM belongs in this
   pattern — that **writes the divergence memo**: which funds diverge, by how
   many SRI buckets, and which statistical condition triggered it (q = T/N < 1,
   rank deficiency, eigenvalue collapse).

**The deliverable is not an SRI.** It is a dated, reproducible file showing that
the published SRI was computed per the RTS **and** independently stress-tested,
with the disagreements enumerated. That is second-line evidence.

**The boundary a studio must state in writing.** The engine's own thesis is that
the prescribed recipe is unreliable when q = T/N < 1 (N = 500, T = 252 ⇒ q = 0.504,
≥ 248 exact-zero eigenvalues). **That does not relieve the manufacturer of
publishing the prescribed number.** Sell validation, never substitution.

**Why it closes.** The SRI is a single integer that is published, contestable,
and attached to a named legal duty. The engine is Apache-2.0 with per-algorithm
primary citations, so a regulator or auditor can trace every number.

## Pattern 78 — The EPT/EMT exchange gateway, which is the real integration point in EMEA (EMEA)

**The insight it monetises (T139).** The KID is a PDF for a consumer and it
recruits almost no code. The **EPT** is a file two *firms* must exchange, and it
recruits everything. Build on the file the firms exchange.

**The wiring.**

1. **`CaptorAB/findatex-schemas`** (MIT) — schema definitions for the FinDatEx
   templates. The fork target.
2. **`karlkauc/fund-data-converter`** (MIT, 1,066 B / `adb74fbd1628`) — format
   conversion between template versions. This matters because FinDatEx versions
   the templates and counterparties sit on different versions.
3. A validation layer **you write**, because the one that exists
   (`karlkauc/findatex-validator`) has a **modified-Apache licence defect**
   (T141a) and must not enter a client stack until it is fixed.
4. An agent that **reconciles manufacturer EPT against distributor
   expectations** and files the exceptions — the same exception-only shape as
   Pattern 13, which this KB has already validated.

**Why not just buy it.** Commercial KID services exist and are proprietary. The
reason to build is that the *gateway* is where a distributor's own product
governance, Consumer Duty evidence and target-market data live, and that is not
something a manufacturer's vendor will own for you.

**Dated risk to price in.** The EU Retail Investment Strategy's PRIIPs amending
regulation **modernises the KID**; per the Council's phased timeline PRIIPs
changes apply **18 months after publication** and general application at **30
months**. Formal adoption status is **disputed across sources** (see T137 and
the gap register). **Scope the gateway so the template version is data, not
code** — this is Pattern 125's "parameterise the regime; do not encode it",
applied to a template rather than a rule.

## Pattern 79 — Brazil: the only region where cross-fund comparability is buildable, because only Brazil publishes the corpus (LATAM)

**The asset (T142).** `dados.cvm.gov.br/dataset/fi-doc-lamina` publishes
**monthly ZIP archives of every investment fund's lâmina de informações
essenciais** (Jan–Jul 2026 listed; resource updated 2026-10-26), under **CVM
Resolução 175**. Four pages, fixed structure, and at **item 6** a manager-assigned
risk rating on a **1-to-5 scale**.

**The wiring.**

1. Ingest the monthly ZIPs directly — no scraping, no licence question on the
   data, no rate limit.
2. **Do not fork `royopa/morph-cvm-laminas-fundos`** (1★, stale 2022-12-09, **no
   licence file**) or **`VitorMRCNeves/FundosRAG-CVM`** (0★, 2026-04-07, **no
   licence file**). The second is genuinely the right design — a multimodal RAG
   over all CVM regulations, lâminas and prospectos with automated quality
   evaluation. **Open a relicensing conversation with the author instead of
   forking.** This is the cheapest high-value action in this whole pass.
3. Extraction: the lâmina is a PDF with a *fixed* structure, so a deterministic
   parser carries the load and the LLM handles only the free-text fields.
4. The product: **a comparability index across the whole Brazilian retail fund
   population**, which no other jurisdiction's data permits.

**The specification gap that is worth owning.** **Brazil's risk scale is 1–5;
the PRIIPs SRI is 1–7, and there is no published mapping between them.** Any
manager distributing in both markets needs one. Write it, show your work, and it
becomes a reference.

## Pattern 80 — North America: do not build a disclosure tool; build on the generic stack and sell the analysis (North America)

**The restraint this pattern encodes (T138).** The US has the strongest retail
disclosure artefact in the plane — Form N-1A Items 2–4 tagged in **Inline XBRL**
(Rule 405 Reg S-T; release 33-10514 of 2018-06-28), extended to Item 4 by the
2023 Names rule (33-11238), with Item 9(b) going to **N-PORT in XML** instead —
plus the SEC's own **Mutual Fund Prospectus Risk/Return Summary Data Sets**.

**And the plane-specific open-source supply is zero:** `risk return summary
XBRL` 0, `N-1A XBRL` 0, `open-end fund taxonomy XBRL` 0.

**That is not an opportunity. It is a warning.** The work is already done by:

| Component | Repo | Licence |
|---|---|---|
| XBRL processing | https://github.com/Arelle/Arelle | Apache-2.0 **by reference**, 3,990 B / `0ab43a73de0e` |
| EDGAR access & parsing | https://github.com/dgunning/edgartools | MIT, 2,911★ |

**The wiring.** `edgartools` to pull N-1A exhibits → `Arelle` to validate and
extract the tagged facts → your own comparison and outlier layer → an agent that
writes the narrative. **Nothing in this stack is plane-specific, and that is the
point.**

**What to sell.** Fee and risk-disclosure **analysis across the tagged
population** — outliers, peer comparison, year-on-year drift. Not a filing tool.
**A studio that proposes to build an N-1A tagging product in 2026 is proposing
to rebuild a 2,911-star MIT library.**

## Pattern 81 — The UK CCI engagement, scoped as content and governance because there is no artefact (EMEA)

**The measurement that defines the scope (T137).** FCA **PS25/20** (2025-12-08)
replaces the PRIIPs KID and UCITS KIID with a **product summary**, effective
**2026-04-06**, mandatory **2027-06-08** (one source says 2027-06-07 — recorded as
a conflict, confirm against PS25/20 before any deliverable). It **removed the
prescribed templates, page limits and rigid formatting**. UCITS funds move
KIID → product summary without ever adopting a KID.

`consumer composite investments` returns **0 repositories in all of GitHub.**

**So the pattern is a negative one, and naming it is the value.** Do not scope a
generator. Scope:

1. **A content-governance workflow** — the summary must be reviewed and updated
   **at least every 12 months**, which is a recurring obligation with an owner,
   a deadline and an audit trail. That is a workflow product.
2. **Consumer Duty evidence linkage** — because the FCA's enforcement hook is
   outcomes, not format, the defensible artefact is the *reasoning* behind the
   summary, not the summary.
3. **A transition register** — between 2026-04-06 and the mandatory date,
   manufacturers may use either the old KID or the new summary. Which products
   are on which basis, and when they switch, is a real tracking problem with a
   hard end date.
4. **An LLM drafting assistant with human sign-off** — appropriate here
   precisely *because* the output is prose with no machine consumer.

**Why this is the right call commercially.** Every competitor will pitch a
"CCI document generator". The format was abolished; the generator is a word
processor. **Pitching the governance of a recurring prose obligation is the
engagement that actually exists.**

## Pattern 82 — The licence gate, extended for the two failure modes this pass measured (Global / cross-region)

This supersedes nothing; it **adds two checks** to the probe that Patterns 24,
24-addendum, 24-addendum-2 and 24-addendum-3 already define. Both are cheap and
both caught a real error today.

**Check A — if the normalised byte count is not the canonical constant, DIFF it.
Never merely record the delta.** This pass produced two non-canonical deltas
with **opposite** consequences:

| Specimen | Delta | Attribution | Verdict |
|---|---|---|---|
| `CaptorAB/findatex-schemas` | **+8 B** | **4 curly quotes** (2× U+201C, 2× U+201D), 0 ASCII `"`; 4 × 2 bytes = 8 B exactly | **True canonical MIT.** Safe |
| `karlkauc/findatex-validator` | **−89 B** | **Altered operative text in §4 and §9**; §9's right to *charge a fee for* support deleted | **Not Apache-2.0.** Blocked |

The MIT filter, restated so it stays re-derivable: drop lines equal to
`MIT License` and lines starting with `Copyright`; collapse whitespace runs to a
single space; strip ⇒ **1,020 B / `fe2a9817987f`**.

**Check B — read `default_branch` from the search payload before probing for a
licence file.** I recorded a false absence for `CaptorAB/findatex-schemas` by
probing `main`; its default branch is **`master`** and the file is there. **A
12-variant filename sweep on the wrong branch produces a confident, wrong "no
licence".**

**And the rule that now governs `NOASSERTION`, stated symmetrically (T141).**
In this one pass `NOASSERTION` covered a **modified-terms risk**
(`findatex-validator`) and a **careful, valid, permissive grant by incorporation
by reference** (`Arelle/Arelle`, Apache-2.0 pointing at apache.org plus a
dependency attribution list). ⇒ **`NOASSERTION` is an absence of signal and
nothing more. It predicts neither care nor risk. Only the bytes decide — and for
a non-canonical count, only the diff decides.**
## Pattern 83 — The BODS-native ownership-graph service, on a fully permissive chain (Global / cross-region)

**The gap this fills, stated as a measurement:** the one repository on the plane
that advertises exactly this product — `cloudbadal007/ubo-detection-system`,
"UBO detection with semantic contracts, graph reasoning, and agent memory" —
**has no licence file** (proven, 5 names on `master`, `README.md` = 200
control). The capability is described and unavailable. Build it.

**Every component permissive, so the client owns the result outright:**

| Role | Repo | Licence (verified bytes) |
|---|---|---|
| Target schema | https://github.com/openownership/data-standard | **Apache-2.0** for the schema (31,729 B compound `LICENSE`; prose is GFDL — use the schema only) |
| Source-agnostic library | https://github.com/openownership/register-sources-bods | **Apache-2.0** 11,357 B / `c71d239df917` |
| BODS → RDF bridge | https://github.com/openownership/bodsld | **MIT** → 1,020 B / `fe2a9817987f` |
| Graph UI | https://github.com/openownership/visualisation-tool | **Apache-2.0** 10,173 B / `a6cba85bc92e` |
| Entity resolution | https://github.com/opensanctions/nomenklatura | **MIT** (already in this KB, `repos/foundations.md:576`) |
| Entity data model | https://github.com/opensanctions/followthemoney | **MIT** (already in this KB, `repos/foundations.md:575`) |
| Agent surface | https://github.com/aicayzer/companies-house-mcp | **MIT** → 1,020 B / `fe2a9817987f` |

**Wiring.** `register-sources-bods` normalises each source into BODS 0.4 →
`bodsld` projects BODS into RDF → load into any triple store or property graph →
`followthemoney` supplies the entity/relationship model and `nomenklatura`
deduplicates across sources → `visualisation-tool` renders the ownership
structure → `companies-house-mcp` is the agent's tool surface for live lookups
that fill gaps in the corpus.

**What the agent actually does, because "graph reasoning" is not a deliverable:**
(1) **unwind the chain** to natural persons and report the depth at which it
terminates or fails; (2) **flag circularity** (A owns B owns A) which registers
accept and humans miss; (3) **compute effective control** through multi-path
holdings rather than reporting direct percentages; (4) **detect nominee
patterns** — one address or one director across many unrelated companies;
(5) **report what is missing**, since on this plane the absence of a declared
owner is the finding.

⚠️ **Do not skip the AGPL decision.** The pipeline that would make this trivial
for the UK — `openownership/bods-uk-psc-pipeline` — is **AGPL-3.0 (34,523 B /
`8486a10c4393`)** and is excluded from this chain on purpose. See Pattern 89.

## Pattern 84 — The UK PSC corpus product: the only plane-region pair where the data layer is already solved (EMEA)

**Why the UK and not elsewhere:** per T144/T145 the UK is the single jurisdiction
publishing a **free monthly full bulk snapshot** of beneficial-ownership data,
and it has the supply to prove it (`companies house psc` **28**,
`companies house bulk data` **8**). Under ECCTA, Companies House is now the
**sole** PSC register — companies no longer keep their own — so one corpus is
the whole national picture.

**Recipe.** Ingest the monthly PSC snapshot with
`openownership/register-ingester-psc` (**Apache-2.0, 11,357 B /
`c71d239df917`**) → statements in BODS via
`openownership/register-sources-psc` (Apache-2.0, per API) → graph and agent
layer per Pattern 83 → live top-ups through `companieshouse/api-sdk-node`
(**MIT** → 1,020 B / `fe2a9817987f`, the registrar's **own** SDK, 1,490 refs,
pushed 2026-12-04).

**The product is longitudinal, which is what only a corpus allows.** Monthly
snapshots back-to-back give **ownership change over time**: who was swapped out
of a structure and when, which companies lost their PSC declaration, which
declarations became "no individual has significant control". A tap cannot answer
any of these, which is the whole of T145.

**The ECCTA angle to sell alongside it, and its honest limit.** Identity
verification became mandatory for new directors and PSCs on **2025-11-18**, with
a 12-month transition for **7M+ existing officers** running through the annual
confirmation statement. The register shows **that** verification happened, not
the underlying documents. ⇒ **A new, dated, machine-visible trust signal is
appearing across the whole corpus during 2026** — "unverified PSC on a company
with these characteristics" is a risk feature that did not exist before and that
no commercial dataset has had time to productise. ⚠️ **Verify the corporate-
director/corporate-PSC extension timing against GOV.UK before quoting it: our
source for "spring 2026" is secondary commentary and was not confirmed.**

## Pattern 85 — The registry-MCP fleet: one agent surface over many public registers (Global / cross-region)

**This pattern exists because the supply arrived four days ago.** Five of the
seven agent repos on this plane were pushed between 2026-12-02 and 2026-12-05,
all MIT bar one, each wrapping a *different* national register. Nobody has
composed them. That composition is the engagement.

| Register | Repo | Licence | What it uniquely gives |
|---|---|---|---|
| UK Companies House | https://github.com/aicayzer/companies-house-mcp | **MIT** 1,020 B / `fe2a9817987f` | Ownership, officers, filings, due diligence; 35★ |
| Norway Brreg | https://github.com/apier-no/apier-mcp | **MIT** 1,020 B / `fe2a9817987f` | **Signing authority** (`signaturrett`, `prokura`) — the control question most registers never expose |
| Spain BORME | https://github.com/ENTIA-IA/entia-mcp-server | **MIT** 1,020 B / `fe2a9817987f` | Commercial-gazette identity + VAT + **GLEIF** join |
| China GSXT/SAMR | https://github.com/ballcheung/china-company-check-mcp | **MIT** 1,020 B / `fe2a9817987f` | Official mainland-China verification — the fleet's first measured China registry asset |
| LEI + BODS + open corporate data | https://github.com/StephenAbbott/opencheck | **MIT** (code) 1,262 B / `8aa4a7d8acec` | An existing CDD workflow already wired to BODS |

**Wiring.** Run them as parallel MCP tools behind one orchestrator; normalise
every response into **BODS statements** (Pattern 83) rather than into a bespoke
shape, so the registers stay swappable and a new country is a new mapping rather
than a new product — `openownership/indonesia-bods-mapping` (**MIT**, `master`)
is the worked template for adding one.

**Where the value is: the disagreements.** Per-register answers conflict —
different thresholds (5% Colombia, 10% India SBO, 20% Argentina, 25% Singapore /
Hong Kong / Indonesia), different definitions of control, different staleness.
**An orchestrator that reports the conflict and its cause is worth more than one
that silently picks a winner**, and it is the only honest output when the inputs
disagree by design.

⚠️ **Two cautions, both measured.** (1) Four of these are at 0–4★ with as few as
2 refs: read the code before depending on it, and expect to fork rather than
consume. (2) `stefanoamorelli/companies-house-mcp` (31★) does the same job as
the `aicayzer` row but is **AGPL-3.0** — a drop-in substitution would change the
licence of the client's service. See Pattern 89.

## Pattern 86 — North America after the repeal: sell the CDD workflow, not the register (North America)

**Do not scope a US beneficial-ownership filing product.** FinCEN's final rule of
**2026-08-11, effective 2026-08-14**, permanently exempts **all** domestic
reporting companies and US persons. The artefact is gone, and the measured
supply across the mandate's entire life was **one unlicensed repo abandoned on
its creation day** (T146).

**What survives is the buyer, not the register.** The **CDD Rule** still
obliges covered financial institutions to collect and verify beneficial
ownership at account opening. The duty moved from *the company filing* to *the
bank asking* — and the bank's problem is now **harder**, because the federal
register it might have reconciled against no longer collects domestic data.

**Recipe — a private UBO graph, built because the public one was switched off.**
Pattern 83's permissive chain, with three changes: (1) the corpus is the
institution's **own** onboarding records plus commercial and foreign-register
sources, not a national file; (2) `opensanctions/nomenklatura` (**MIT**, already
in this KB) carries more weight, because entity resolution across inconsistent
private records is the whole difficulty; (3) the deliverable is an **evidence
pack per account** — what was asked, what was answered, what could not be
verified and why — because the examinable artefact is now the bank's own file.

**Sell it as examination readiness, not as transparency.** The client's risk is
a CDD finding, and the agent's job is to make the "could not verify" population
small, explained and auditable rather than to produce a beautiful graph.

⚠️ **Canada is unmeasured on this plane — fourth consecutive fleet pass to say
so.** Do not extend this pattern north without measuring: Canada holds the
strictest binding model-risk rule in the Americas per this KB's own North
America section, and its federal/provincial BO regimes were **not searched**.

## Pattern 87 — LATAM: Colombia and Brazil are buildable, Mexico is a build from zero (LATAM)

**The regional asymmetry, and it is sharper than elsewhere.** Colombia runs the
region's most advanced register (**RUB**, implemented 2021–2022) with the
**lowest threshold in the world at 5%**, which means its data captures
structures every other regime filters out. Argentina has an operating register
at a **20%** threshold. Brazil collects beneficial ownership through the **tax
authority** (Receita Federal) rather than a companies register, and extends the
obligation to foreign entities holding Brazilian assets. **Mexico has no single
operating register** — and it is the region's second-largest market.

⚠️ **Sourcing warning, declared rather than hidden: the LATAM register map above
rests on secondary sources dated 2022–2025** (Tax Justice Network 2022, Global
Financial Integrity 2025, IADB), **not on 2026 primary reads.** No regulator site
was fetched. **A 2026 search in Spanish and Portuguese returned no state-of-play
material and surfaced football fixtures instead** — the token collision is
recorded so the next pass does not repeat the query shape. **Treat every
threshold and status here as dated, and confirm against SAT (Mexico), Receita
Federal (Brazil), Superintendencia de Sociedades (Colombia) and ARCA/AFIP
(Argentina) before a client commitment.**

**Recipe where a corpus plausibly exists — Brazil.** Brazil already publishes
CNPJ company data openly, and this KB holds the Brazil-publishes-the-whole-
population finding on another plane (T142). Join the open CNPJ/QSA corporate
structure to the BODS model via a new mapping modelled on
`openownership/indonesia-bods-mapping` (**MIT**, `master`), then Pattern 83.
**Verify the open-data scope first:** `registro beneficiario final` returns **1**
repository in all of GitHub, so there is no local commons to stand on and this
is a genuine build.

**Recipe for Colombia — procurement integrity, the region's highest-value
application.** The 5% threshold plus public contracting data is exactly what
`mysociety/bluetail` (**MIT** → 1,020 B / `fe2a9817987f`) prototyped — beneficial
ownership joined to contracting data to find bidders who are the same people.
⚠️ **It was last pushed 2021-06-09: use it as a design, not a dependency.**

**Mexico, stated plainly:** with no register there is no corpus, no artefact and
no commons. An engagement there is a **private** UBO graph for a specific
institution (Pattern 86's shape, not Pattern 84's), and should be scoped and
priced as a build.

## Pattern 88 — APAC: the registers are closed, so the product is the client's own register (APAC)

**The regional fact that decides the pattern:** APAC's registers largely exist
and are largely **not public**. Singapore's register of registrable controllers
is filed with **ACRA** (since 2020-07-30) and **access is limited to
authorities**; Hong Kong's **Significant Controllers Register** has been
mandatory since 2018-03-01 but is **kept by each company** and is not publicly
searchable; India requires **significant beneficial owner** declarations
(Companies Act 2013 + SBO Rules 2018, 10% threshold) without confirmed public
access. Measured supply follows exactly: `significant controllers register`
**1** repo in all of GitHub.

⇒ **Nobody will sell an APAC client access to a corpus, because there isn't
one. What a Hong Kong or Singapore company needs is to keep its own statutory
register correctly** — which is a software product, just not the one the other
regions need.

**Recipe — the statutory-register system of record.** A BODS-shaped internal
register (`register-sources-bods`, **Apache-2.0, 11,357 B /
`c71d239df917`**) + validation on every change (`lib-cove-bods` — ⚠️ **AGPL by
reference, 990 B notice**, see T151 and Pattern 89) + the agent layer doing the
work humans get wrong: **chase the chain to natural persons, diff this quarter's
register against last quarter's, and produce the inspection-ready extract**.
Keeping BODS as the internal shape is the arbitrage — the client gets a register
that is already in the format the rest of the world publishes, so later
cross-border reconciliation is a mapping and not a migration.

**Where a corpus does exist, say so precisely.** **Indonesia** publishes via
`bo.ahu.go.id` (register 2019, 25% threshold) with API access, and
`openownership/indonesia-bods-mapping` (**MIT**, `master`) already maps it —
**but it is not published as BODS and the API is a tap, not a corpus**
(`indonesia beneficial ownership` → 2 repos). **China** is reachable through the
official GSXT/SAMR registry via `ballcheung/china-company-check-mcp` (**MIT**,
1,020 B / `fe2a9817987f`) — per-entity lookup only.

⚠️ **Declared gaps:** Australia's commitment to a register with a **2026** target
is **unconfirmed and our sources conflict** — one states a 2026 go-live, another
that no register exists; do not quote a date. **Japan, Korea, Taiwan, Malaysia,
Thailand, Vietnam and the Philippines were not measured.** Queries were run in
**English only**; energy 33's recipe (query in the local language with the
instrument's local name) was **not applied** here and is the cheapest available
improvement for the next pass.

## Pattern 89 — The licence gate for this plane: route by layer, and three instrument fixes this pass forced (Global / cross-region)

This **adds to** the probe defined by Patterns 24, 24-addendum-1/2/3 and 82. It
does not supersede them. Each item below cost a real error today.

**Gate A — route by LAYER, because this plane's best components are copyleft on
purpose (T147).** Open Ownership licenses the standard and adopter libraries
permissively and the **running register and pipelines AGPL-3.0**. That is a
coherent position, not an oversight, so it cannot be negotiated away — it must
be routed around:

| Client requirement | Take | Do **not** take |
|---|---|---|
| Client owns the result outright, closed distribution | `register-sources-bods` (Apache 11,357 B), `register-ingester-psc` (Apache 11,357 B), `bodsld` / `bodsanalysis` (MIT 1,020 B), `visualisation-tool` (Apache 10,173 B), the MIT MCP servers | `bods-uk-psc-pipeline`, `bods-gleif-pipeline`, `beneficial-ownership-explorer`, `register` (**all AGPL 34,523 B / `8486a10c4393`**), `stefanoamorelli/companies-house-mcp` (AGPL 34,510 B) |
| Internal use, or the client accepts AGPL for a hosted service | The AGPL pipelines — **they are the fastest path and genuinely better**; `bods-uk-psc-pipeline` is the most valuable single repo on the plane | — |

**Gate B — the MIT filter as written under-matches the title line. Fix it
(T148).** Pattern 82's filter drops lines equal to `MIT License`; the common
variants `The MIT License` and `The MIT License (MIT)` survive and fake a
**+16 B / +22 B** delta. Three of eleven bodies tripped it, and **two
independent repos produced the identical false hash** `dcdd5bec314a`, which is
what proves it is the instrument. Corrected:

```
grep -vE '^(The )?MIT License( \(MIT\))?$' LICENSE | grep -v '^Copyright' \
  | tr -s ' \t\n' ' ' | sed 's/^ //; s/ $//'
# true canonical MIT ⇒ 1,020 B / fe2a9817987f
```

With the fix, **11 of 11 MIT bodies this pass are canonical.** And: `chwrapper`
measures **1,082 B raw — identical in length to `findatex-schemas`, different
body**. ⇒ **Length screens; only the hash identifies.**

**Gate C — accept both Apache close-lines, and locate every delta relative to
the end-of-grant marker (T149, T152).** Apache-2.0 appears in **at least three
valid lengths** — **11,357** (full), **10,731** (appendix header stripped),
**10,173** (appendix stripped entirely, ends `END OF TERMS AND CONDITIONS`).
Legal 27's "must end in `limitations under the License.`" test **false-positives
on the 10,173 variant**. ⇒ Test for the presence of `END OF TERMS AND
CONDITIONS`; treat everything after it as template. Same logic for GPL/AGPL: a
13-byte delta inside "How to Apply These Terms" is the author filling in the
blanks (`stefanoamorelli`, T152), while an 89-byte delta inside §4 and §9 is a
modified grant (`findatex-validator`, still modified at **11,268 B /
`5fcf4ec6c692`** as re-measured today). **Diff, then classify by position.**

**Gate D — three absence rules, all exercised today.** (1) Read `default_branch`
from the search payload: it was **`live`** for `OpenDataServices/cove` and
**`master`** for `indonesia-bods-mapping`. (2) Prove every absence with a
**second-path control** on the same branch — `README.md` or `.gitignore` = 200 —
so "no licence" is the repo's and not the branch's. (3) **Measure bytes on a
file on disk, never through `$(curl ...)`**: command substitution strips trailing
newlines and silently shortens every body by one byte, invalidating every hash
in the run. Carry the positive control (`apache/.github` = **11,357 B /
`c71d239df917`**) and the empty-file hash (`e3b0c44298fc`) in the **same**
execution — it is the only thing that distinguishes "the file changed" from "my
instrument is broken".

**Gate E — a short file that names a licence may still grant (T151).** Test for a
permission sentence, a named licence **with a version**, and a warranty
disclaimer — not for a byte count. `lib-cove-bods` is **990 B**, below legal
27's floor, and is a valid AGPL-3.0 grant by incorporation by reference; legal
27's 3-byte specimen failed for having **no clause at all**. Where the grant is
by reference, flag it for counsel rather than treating it as missing.

## Pattern 90 — The private-consortium travel-rule node: the one shape the permissive stack fully supports today (Global / cross-region)

**Problem.** A client must comply with a bilateral duty, and no amount of
software makes its counterparties reachable (**T154**). Global reachability is
sold by commercial networks; a *defined group* of counterparties is not.

**Recipe — all MIT, all byte-verified this pass.**

1. **Fork `trisacrypto/directory`** (MIT 1,086 B / `564976e4a5b2`) and run it as
   the **consortium's own** registration + discovery + **mTLS certificate
   authority**. This is the move: the directory is the membership gate, and
   forking it means *the consortium* decides membership instead of inheriting a
   global network's.
2. **Deploy `trisacrypto/envoy`** (MIT, pushed 2026-11-30) as each member's
   node. It is self-hostable and exposes **REST/JSON over IVMS 101**, so members
   integrate against HTTP, not protobuf.
3. **Validate payloads with `trisacrypto/ivms101`** (MIT, 42 KB, pushed
   2026-12-02) inside each member's own systems *before* transmission — cheapest
   possible conformance gate.
4. **Stand up `trisacrypto/testnet`** (MIT) as the consortium's integration
   environment. ★ **Do not skip this.** T163 shows a bilateral control is
   untestable alone; the testnet is what makes the whole build verifiable.
5. **Wire the screening control separately** with
   `cyanheads/sanctions-screening-mcp-server` (**Apache-2.0**, express patent
   grant, OFAC + EU + UK + UN) called before any transfer is released.
6. **Copy the trust boundary from `sumsub/gtr-gateway`** (MIT): credential auth,
   **Ed25519 PII encryption** and egress all inside the member's perimeter.

**Who this is for.** A bank with subsidiaries across jurisdictions; an exchange
group; a national VASP association; a CBDC/tokenised-deposit pilot whose
participants are known in advance.

**Acceptance test (⚠️ NOT EXECUTED — see the open items).** Two `envoy`
instances registered in a forked `directory`, exchanging an IVMS 101 payload
over mTLS on `testnet`, where (a) the payload validates against
`trisacrypto/ivms101`, (b) a deliberately malformed `originator` is rejected,
and (c) the screening MCP blocks a seeded OFAC-listed name.

## Pattern 91 — North America: sell the recordkeeping file, not the message (North America)

**The regional fact that decides the architecture.** The US has **no final
crypto-specific travel-rule rule**; FinCEN applies the **wire-transfer
recordkeeping standard** (31 CFR 1010.410(f), threshold **$3,000**) to
virtual-currency transmittals, and the proposal to cut the cross-border
threshold to **$250 is not final** (sources conflict on its status — see
`intel/market.md`). Canada is the opposite: **FINTRAC**, **CAD 1,000**, in force
since **June 2021**, MSB registration mandatory.

**Recipe.** The deliverable in this region is an **auditable record**, not a
network connection.

1. `trisacrypto/ivms101` (MIT) as the **canonical internal schema** even where no
   transmission occurs — it gives a defensible field set and survives a later
   rule change.
2. `cyanheads/sanctions-screening-mcp-server` (Apache-2.0) + `mambalabsdev/mcp-sanctions-list-screening` (MIT, pushed 2026-12-04) for the screening control, which **is** squarely in force.
3. `ahmeraza/fraud-ai-investigator` (MIT, LangGraph, **human-in-the-loop**) for
   the exception file: Canada has issued **no specific verification requirements
   for self-hosted-wallet transfers**, so the output must be a *documented
   judgement*, which is exactly this repo's shape.
4. **Threshold as configuration, never as code.** Two live thresholds
   ($3,000 / CAD 1,000) and one pending ($250) in one region ⇒ parameterise by
   jurisdiction **and effective date**.

**Why not a TRISA node first.** With no binding transmission mandate in the US,
a node is a cost without a regulatory driver; the record is the obligation.

## Pattern 92 — EMEA: the zero-threshold build, and the one divergence that breaks a shared codebase (EMEA)

**The regional fact.** **Regulation (EU) 2023/1113** has applied since
**30 December 2024** alongside MiCA and carries **no de minimis for crypto
transfers** — every transfer, any amount, full data set. A separate **€1,000**
trigger governs the **ownership assessment for self-hosted wallets**
(Arts 14(5), 16(2)). The UK runs **Part 7A MLR 2017** since **1 September 2023**
on a **different** basis, and the **£800** figure reported from 30 June 2026 is
**contested** between sources as a travel-rule trigger versus a CDD trigger
(**unresolved — do not hard-code it**).

**Recipe.**

1. `trisacrypto/envoy` (MIT) as the node — **and here the dual-protocol support
   is the requirement, not a nicety**, because EU counterparties are spread
   across several commercial networks that do not interoperate.
2. **Configure the EU leg with no threshold at all.** The commonest defect this
   plane invites is a `if amount > threshold` guard inherited from a wire-transfer
   codebase; under the TFR that guard is a compliance failure.
3. Implement the **€1,000 self-hosted-wallet ownership assessment as a distinct
   control** with its own evidence trail — it is a *different* obligation from
   the transfer data, and conflating them is the second commonest defect.
4. **Keep the UK as a separate ruleset, not a parameter.** ⚠️ Different
   instrument, different trigger basis, and a **genuinely unresolved threshold**.
   A shared EU/UK rule table is where this engagement goes wrong.
5. `Global-Travel-Rule/pii-matching-tools` (MIT, 3★) for name matching — the
   operational bottleneck once thresholds stop filtering volume.

## Pattern 93 — APAC: build for threshold *elimination*, because it is already scheduled (APAC)

**The regional fact, and it is a dated migration.** **South Korea** approved
rules on **11 August 2026** extending the travel rule from the **KRW 1 million**
threshold to **transfers of all amounts between registered VASPs from February
2027**. **Japan** has had the rule since **June 2023**, **updated its
cross-border scope in August 2026**, and a **July 2026** law brought
crypto-assets under **securities-law** rules. **Singapore** requires an
**approved travel-rule solution** (threshold reported as **SGD 1,500** under the
PSA or **$1,000** under MAS **PSN02** — sources conflict). **Pakistan's** VASP
regulations took effect **21 August 2026**; **Australia** extended transfer-
information obligations in **July 2026**.

**Recipe.**

1. **Design for zero threshold from day one.** Korea's own migration makes the
   thresholded design obsolete on a known date — build the end state, then gate
   it by effective date, exactly as Pattern 91 requires.
2. `trisacrypto/envoy` + `trisacrypto/ivms101` (MIT) for the transport and model.
3. **Use the one plane-specific agent as a field-rule reference.**
   `tvcuong1802/agentic-star-fatf-travel-rule-vasp-compliance-check-agent` (MIT)
   encodes the **R.16 + Japan Payment Services Act** field requirements
   explicitly. ⛔ **Do not deploy it** — it requires SoftBank's AGENTIC STAR
   platform and raises `PlatformRequired` without it (**T154**). **Read it;
   reimplement its rule mapping against `trisacrypto/ivms101`.**
4. **Singapore needs a vendor-approval step in the plan**, not just code: an
   "approved solution" requirement means the regulator, not the architect,
   picks part of the stack.

**Declared gap:** **India** — `FIU-IND` handles VASP registration and **no
travel-rule threshold or implementation detail was located this pass.** Do not
quote one.

## Pattern 94 — LATAM: Brazil is a dated build and Argentina is not a build at all (LATAM)

**The regional fact.** **Brazil** is the region's only real travel-rule
programme: **BCB Resolutions 519, 520 and 521 (November 2025)** create VASP
authorisation plus a **two-phase travel-rule rollout**, with **full VASP
authorisation due 30 October 2026**. ⚠️ **The rollout dates are in open conflict
across four secondary sources** (enforceable 2 Feb 2026 with a 270-day
adaptation window / domestic VASP transfers in force Feb 2026 / implementation
2 Feb 2027 / phased through 2028) — **they are listed, not averaged.**
**Argentina** has **no travel-rule framework in force**: Resolution 49/2024
sets originator/beneficiary identification but is **not in force**, and CNV
Resolution **1058/2025** requires only VASP *registration*. **Mexico** is in
**late-stage rulemaking**.

**Recipe.**

1. **Brazil — build the phased engine, and make the phase itself a parameter.**
   `trisacrypto/envoy` + `trisacrypto/ivms101`, with the domestic-vs-cross-border
   distinction as a first-class rule dimension (the two-phase structure is
   explicitly domestic-first). ⚠️ **Confirm the phase dates against the BCB
   resolutions before quoting** — this KB could not resolve them.
2. **Argentina — sell registration and readiness, not transmission.** Building a
   messaging layer against a rule that is not in force is building against
   nothing. The sellable artefact is the **CNV 1058/2025 registration** workflow
   plus the internal record that makes a later switch-on cheap.
3. **Mexico — the window is the rulemaking itself.** Late-stage rulemaking is
   when a parameterised engine can be specified before the parameters are fixed.
4. Across the region, `cyanheads/sanctions-screening-mcp-server` (Apache-2.0)
   remains in force regardless of travel-rule status — **the screening control
   does not wait for the messaging control** (T163).

**Declared gaps:** **Colombia, Chile, Peru, Uruguay and Central America were
not measured on this plane.** Only Brazil, Argentina and Mexico, all by
secondary channel.

## Pattern 95 — The licence and runnability gate for this plane: route by tether, not by licence (Global / cross-region)

**The decision rule this pass forces.** On every prior plane the licence decided
whether a repo was usable. **Here it does not**, and a studio that routes by
SPDX identifier alone will ship a dependency it cannot run.

**Apply in this order.**

1. **Is the grant real?** Verify by **word sequence**, not bytes. Collapse
   whitespace from `^Permission` to EOF; canonical MIT is **`fe2a9817987f`**.
   **21/21 MIT bodies on this plane passed.** A differing raw `sha256` means
   different *line wrapping*, not a different grant (**T156**). For Apache-2.0
   use a different normalisation that **excludes the appendix placeholder**, or
   every correctly-filled-in file reads as deviant (**T164**).
2. **Does it grant patents?** **Apache-2.0 yes; MIT silent; CC0 expressly
   withholds them** (**T157**). On a messaging/matching layer — patentable
   subject matter — prefer **Apache-2.0**. This is why
   `cyanheads/sanctions-screening-mcp-server` and
   `TravelRule/Attestation-Registry` outrank their MIT equivalents **for that
   layer specifically**.
3. **Can it run without buying something?** ⛔ **The new gate.** Check for a
   proprietary runtime (`agentic-star`: `PlatformRequired`, no degraded mode),
   a network membership (`envoy`: mTLS certificates from the directory), or a
   retained-logic vendor split (`gtr-gateway`: payload building stays with
   Sumsub). **All three are MIT. None is independently sufficient.**
4. **Is it one opinion or many?** Group by licence `sha256` before counting:
   `Global-Travel-Rule`'s four repos are **one** file (`827abb5711e4`),
   `TravelRule`'s three MIT repos are **one** (`5fb3d1a28d74`), but
   `trisacrypto`'s five repos are **five distinct files** — so probe every repo
   even inside a tidy organisation (**T165**).
5. **Is there a grant at all?** `codevasp-lab/IVMS101` (2★, the best
   documentation on the plane), `s-bhole/ivms101-java-validator`,
   `ComplyRail/complyrail-app` and `OpenVASP/ovips` are **all unlicensed** —
   including the standards association's own proposals repo. **Byte-probed, not
   API-assumed.**

## Pattern 96 — The permissive-only accessibility gate for a banking front end (Global)

**Problem.** A studio must put an accessibility gate in a client bank's CI and
ship it as part of the deliverable. The default choice — any of the 826
`accessibility mcp server` repos — pulls in **axe-core (MPL-2.0)** or
**pa11y (LGPL-3.0)** transitively (**T168**), putting copyleft inside a
proprietary engagement.

**Recipe — three named permissive components, no copyleft anywhere.**

1. **Detector A: `GoogleChrome/lighthouse`** (Apache-2.0, 11,358 B /
   `cfc7749b96f6`). Run `lighthouse --only-categories=accessibility
   --output=json`. ⚠️ **Do not report its score to the client as conformance** —
   it is a weighted subset. Use the individual audit failures only.
2. **Detector B: `IBMa/equal-access`** (Apache-2.0, 11,362 B / `9da592e47301`).
   Run its CI runner over the same URL set. **The reason for two detectors is
   not coverage, it is corroboration:** a finding both independent rule sets
   report is real; a finding only one reports goes to human triage.
3. **The human half: `microsoft/accessibility-insights-web`** (MIT, 1,092 B /
   `46fd53997e81`). Its guided manual assessment is the only permissive
   structure found for the **69–87% of criteria automation cannot reach**
   (**T172**).
4. **Carry decisions to the agents: `mgifford/ACCESSIBILITY.md`** (MIT,
   1,086 B). Write the bank's decisions — chosen WCAG version, known
   exceptions, component conventions — into `ACCESSIBILITY.md` so every coding
   agent in the estate inherits them.
5. **Gate on change, not on report: `Community-Access/accessibility-agents`**
   (MIT, 1,069 B, 466★) supplies the **edit gate** pattern.

**Acceptance test.** Introduce a known 1.4.3 contrast failure and a known 4.1.2
name/role/value failure into a branch. **Both detectors must flag the contrast
failure; at least one must flag the name/role/value failure; the edit gate must
block the merge; and the manual-assessment checklist must list the criteria
NEITHER detector covered.** 🧪 **UNEXECUTED — see the closing note.**

**Licence posture.** Apache-2.0 + Apache-2.0 + MIT + MIT + MIT. **Zero
copyleft, every grant byte-verified, every stage of identity reported
(T178).**

## Pattern 97 — The EAA evidence file: conformance without a harmonised standard to cite (EMEA)

**Problem.** Under **T166** the EAA has bound consumer banking services since
**28 June 2025**, yet on the evidence available through this session's channels
**no harmonised standard has been cited in the Official Journal under
Directive (EU) 2019/882**. **EN 301 549 v4.1.1** (published **2 September
2026**, taking web requirements to **WCAG 2.2**) is not cited; the previously
cited **v3.2.1** rests on **WCAG 2.1**; expected citation dates conflict
(**~30 November 2026** vs **22 January 2027**); and the **Web Accessibility
Directive (2016/2102)** still points at v3.2.1. **A supplier therefore cannot
discharge a conformance claim by citing a standard.**

**Recipe — build the artefact that survives "against what?".**

1. **Enumerate Annex I functional requirements directly**, not WCAG criteria.
   The directive's requirements are functional (perceivable, operable,
   understandable, robust, plus service-specific duties); WCAG is one possible
   *means* of satisfying them.
2. **Declare the chosen technical reference AND the reason**, in writing: state
   whether the bank is conforming to **EN 301 549 v3.2.1 / WCAG 2.1 AA** or
   **v4.1.1 / WCAG 2.2 AA**, and record that the choice is the supplier's
   because no citation exists. **Recommend v4.1.1 / WCAG 2.2 AA** — it is the
   superset, so conformance to it satisfies the older reference, and it survives
   the citation whenever it lands.
3. **Map each Annex I requirement to evidence of three kinds** — automated
   (Pattern 96 detectors, with the stage of corroboration), manual (Accessibility
   Insights assessment), and **design/process** (the decisions in
   `ACCESSIBILITY.md`). **Any requirement with only automated evidence is
   flagged as weakly evidenced**, because 13–31% criteria coverage cannot carry
   a requirement alone.
4. **Record the conflicts as conflicts** inside the file: the uncited standard,
   the two expected citation dates, and — for Germany — the **European
   Commission's reasoned opinion of March 2026 over incomplete transposition of
   2019/882** and the unresolved **MLBF vs BAFA** authority question (**T177**).
   ⚠️ **Conform to the directive's Annex I, not to a national checklist that is
   itself under infringement proceedings.**

**Acceptance test.** Hand the file to someone who has not seen the build and ask
them to answer, for one Annex I requirement: *what was tested, by what, against
which WCAG version, and who decided?* **If any of the four cannot be answered
from the file, the file is not yet the deliverable.**

## Pattern 98 — The accessible statement pipeline: the document half of the duty (EMEA / Global)

**Problem.** The EAA reaches the documents a banking service hands a consumer.
A bank can have a conformant portal and still fail, because its **statements,
terms and fee schedules are untagged PDFs** — unreadable by a screen reader.
No row in the web-oriented agent layer tests this.

**Recipe — gate, then repair, and keep the copyleft out of the deliverable.**

1. **Gate: `visionably/outloud`** (Apache-2.0, 11,358 B / `cfc7749b96f6`) —
   **PDF/UA-1 + WCAG** checking, permissive, runs anywhere. Put it in the
   statement-generation pipeline so an untagged statement never reaches a
   customer.
2. **Authoritative second opinion: `veraPDF`** (PDF/A + **PDF/UA, ISO 14289**),
   the industry-supported validator. ⚠️ **It is GPL-3.0 per the API and its
   licence file could not be located at 16 probed names (T179), so DO NOT VENDOR
   IT.** Run it via **`veraPDF/veraPDF-rest`** (**MIT**, 1,080 B /
   `649c4c96f880`) as a **separate service**, with the studio's own MIT client
   against that interface. **This is the architecture the licence split forces,
   and it is legitimate.**
3. **Repair: `adamopoulosa1980/pdf_accessibility`** (Apache-2.0) for AI
   structural tagging of the back catalogue. **Reference implementation, not a
   dependency** — 9★ and last pushed 2026-05-26.
4. **Fix the generator, not the output.** Tagging a generated statement after
   the fact is unbounded work; the durable fix is the template in the
   statement-composition engine. **Use step 3 for the archive and step 1 as the
   permanent gate.**

**Acceptance test.** Take one real (synthetic-data) statement template through
the pipeline: **`outloud` must fail the untagged original, pass the remediated
one, and `veraPDF` over REST must agree on both verdicts.** Disagreement between
the two is the interesting result and must be recorded, not averaged.
🧪 **UNEXECUTED.**

## Pattern 99 — The BCRA "A" 7517 conformance harness: accessibility as prudential conduct regulation (LATAM)

**Problem.** **Argentina's BCRA Comunicación "A" 7517/2022** (issued **26 May
2022**, Boletín Oficial **30 May 2022**, folded into the **PUSF** rulebook) is
the only instrument measured this pass that was **issued by a financial
regulator to supervised financial entities** (**T174**). Its requirements are
**not WCAG-shaped**, and **no agent or tool found implements them** (**T175**:
the best Brazilian e-MAG asset is 4★ and five years stale; the top
Spanish-language tool is 2★ in a `total_count` of 5).

**Recipe — four evidence streams, because the norm has four limbs.**

1. **Text-to-speech in home banking and mobile banking.** The comment to the
   norm sets **180 calendar days** from 26 May 2022, so this is **long
   overdue, not upcoming** — build the evidence pack for an examination that
   can already happen. Test with a real screen reader on both channels; the
   automated detectors do **not** cover this.
2. **Web accessibility per ONTI Disposición N° 6/19** — the **national**
   technical reference. ⚠️ **Do not substitute WCAG and assume equivalence.**
   Build an explicit mapping table from ONTI 6/19 to the WCAG criteria your
   Pattern 96 detectors emit, and **mark every ONTI requirement with no
   detector coverage as manual.**
3. **ATM audio output.** Covered by **Pattern 100**; the Argentine norm gives it
   a second, non-EU buyer.
4. **Staff training in disability perspective and Lengua de Señas Argentina.**
   **Not a software control** — but it is in the same norm, so the evidence pack
   is incomplete without it. Record it as a process artefact and say plainly
   that no repository addresses it.

**Why it sells differently from EMEA.** In the EU this is bought by legal and
digital. In Argentina it is **examinable by the supervisor under the
user-protection rules**, which is a different budget and a different urgency.
**The deliverable is an examination evidence pack, not a remediation report.**

**Acceptance test.** For each of the four limbs, produce one artefact a
supervisor could read. **Limb 4 will have no automated artefact — that is the
correct answer, and recording it is the test.**

## Pattern 100 — The EN 301 549 clauses 5 and 8 terminal procurement gate (EMEA)

**Problem.** **The self-service terminal layer has no open source at all** — no
toolkit, no checklist, no harness (measured, `verticals/solutions.md`). And it
is the layer with the longest exposure: terminals in use before **28 June 2025**
may remain in service to the end of their **economically useful life, capped at
20 years**, while every terminal **ordered after** that date must conform.
==> **ATM accessibility is decided at purchase and cannot be patched later.**

**Recipe — a procurement and acceptance gate, since there is no code to run.**

1. **Write EN 301 549 clauses 5 (generic hardware) and 8 (self-service
   terminals) into the tender** as acceptance criteria, itemised: **speech
   output; support for a personal headset for private listening via standard
   wired or wireless connection; tactile controls; time-limit extension;
   contrast.** ⚠️ Some widely-repeated specifics (tactile keypad details, reach
   ranges) **appear only in vendor sources and are not confirmed** — tender
   against the clause, not against a blog.
2. **Require the supplier's conformance evidence per clause**, not a blanket
   statement, and require it **before acceptance** — this is the one point of
   leverage in a 20-year asset life.
3. **Keep a terminal register** recording, per unit, the **in-service date**
   (before or after 28 June 2025), so the grandfathering position is a fact
   rather than an argument. **This register is the artefact a market-surveillance
   authority will ask for**, and Germany's work plan reportedly prioritises
   terminal conformance.
4. **Reuse the gate outside the EU.** Argentina's BCRA "A" 7517 requires **ATM
   audio output** (**Pattern 99**, limb 3), so one procurement gate serves two
   regions.

**Why this is the pass's clearest build opportunity.** **No open-source
competitor exists**, the control is procurement-shaped rather than
code-shaped — which is why the 826-repo agent layer never reached it
(**T171**: the agent layer forms where a lone developer can test the control,
and nobody can test an ATM on a laptop) — and it has buyers in two regions.

**Acceptance test.** Run the gate against one real tender document. **It passes
when a terminal that lacks a headset jack is rejected BEFORE purchase.**

---

🧪 **CLOSING NOTE ON EXECUTION — THE FLEET'S STRUCTURAL GAP, FIFTH CONSECUTIVE
PASS.** The acceptance tests in Patterns 96, 98, 99 and 100 are **UNEXECUTED**,
exactly like `Pattern 90` (pass 25), `P100` (legal 28), `P95` (legal 27) and
`Receta 125` (gaming 40). **Pass 25 noted that its plane was the first to bring
its own test bench, so "nothing to test against" no longer applied. On THIS
plane the excuse is weaker still:** Pattern 96 needs no counterparty, no
credential and no test network — **two Apache-2.0 detectors, a deliberately
broken branch and a laptop.** ⚠️ **It is the most executable recipe this KB has
produced, and it was still not run. A dedicated execution pass on Pattern 96 is
the cheapest high-value work available to the next run of this industry.**

## Pattern 101 — The OCC 2026-54 containment harness: four controls, four permissive components, one measured latency (North America)

**Buyer.** A national bank, federal savings association or federal branch whose
examiner will reference OCC Bulletin 2026-54 at the next examination. Sponsor is
the Chief Risk Officer or Head of Model Risk; internal audit is a **separate**
stakeholder by the framework's own design and must not be the sponsor.

**The duty, as four buildable controls.** OCC 2026-54 names circuit breakers,
rate limits, least-privilege permissions and kill switches, and commentary adds
that **efficacy and speed must be tested**.

| Control named by the framework | Component | Licence | Wiring |
|---|---|---|---|
| Least-privilege permissions | `microsoft/agent-governance-toolkit` policy kernel + `open-policy-agent/opa` | MIT 1,074 B / Apache-2.0 11,358 B | Every tool call, message send and delegation is intercepted in deterministic code **before** the model's intent reaches the wire. Rego policies are the reviewable artefact |
| Kill switch | AGT `agent-governance-toolkit-sre` + `agenthof/agenthof` control plane | MIT / Apache-2.0 11,318 B | AGT for the in-process halt; Agenthof for a per-agent scoped identity whose flip is itself ledgered. **Agenthof is 0★ — use it as the second opinion, not the primary** |
| Circuit breakers, rate limits | AGT Agent SRE (SLOs, error budgets, chaos) | MIT | The SRE package is the only one in the permissive set that ships these as agent controls rather than as HTTP middleware |
| Reconstructable decision | `temporalio/temporal` + `comet-ml/opik` + `microsoft/presidio` | MIT 1,152 B / Apache-2.0 11,391 B / MIT 1,084 B | Temporal makes the run **replayable**; Opik stores the trace; Presidio redacts PII before retention |

**Human intervention, because the framework asks whether a reviewer *can*
actually intervene:** `humanlayer/humanlayer` (Apache-2.0, 11,358 B) for the
approval call, `langchain-ai/langgraph` (MIT, 1,072 B) interrupts for the point
in the graph where the gate sits.

**Acceptance test — and this one is the point of the pattern.** Run an agent in
a tool-calling loop. Flip the kill switch. Measure **two** numbers separately:

1. **time-to-first-denied-action** — from flip to the first tool call refused.
2. **time-to-quiesce** — from flip to no in-flight request outstanding.

They are different, and an agent with an in-flight payment instruction has not
stopped when (1) is satisfied. **No project on this plane publishes either
number** (T197). Produce them and the engagement has an artefact no competitor
is carrying.

**What to sell.** Not "SR 26-2 compliance for agents" — SR 26-2 excludes
generative and agentic AI (T184). Sell **the evidence pack**: the policy
bundle, the two latency measurements, the replay of a disputed decision, and the
audit-separation note. Build once, re-sell across the examination cycle.

⚠️ **Every regulatory claim here is secondary-grade (T196).** Read OCC Bulletin
2026-54 before quoting its contents, and note that commentators disagree even on
its title.

---

## Pattern 102 — The replayable decision file: the schema first, the platform second (Global)

**Problem it solves.** A bank that instruments its agents with a vendor's SDK
produces evidence that is vendor-shaped. Change the backend in year three of a
seven-year retention obligation and the earlier evidence is not comparable with
the later evidence — a defect no examiner has to name for it to be fatal.

**The order of assembly, which is the whole pattern:**

1. **Fix the schema.** `open-telemetry/semantic-conventions` (Apache-2.0,
   11,357 B, **704★**) — the GenAI conventions. Agree the span kinds and
   tool-call attributes **before** choosing a backend. This repo has the lowest
   star count in this plane's set and is structurally its most important
   component.
2. **Emit through a neutral SDK.** `traceloop/openllmetry` (Apache-2.0, 11,357
   B) or `Arize-ai/openinference` (Apache-2.0, 11,357 B). Both OTel-native, both
   permissive.
3. **Redact before storage.** `microsoft/presidio` (MIT, 1,084 B). A retail
   agent's decision log contains customer data; satisfying the audit duty must
   not create a data-protection exposure of equal size.
4. **Store.** `comet-ml/opik` (Apache-2.0 11,391 B, backend included, no
   open-core carve-out) for a greenfield deployment the client owns outright, or
   `mlflow/mlflow` (Apache-2.0 11,382 B) where the model-risk function already
   runs MLflow — the cheapest path through a validation committee is the tool
   the validator already opens.
5. **Make the run replayable, not just logged.** `temporalio/temporal` (MIT,
   1,152 B).

**Licence gate applied at step 4, and it is not optional.**
`langfuse/langfuse` is the market leader at 38,344★ and is **open core by
directory**: MIT Expat outside `ee/`, `web/src/ee/`, `worker/src/ee/` and
`packages/shared/src/server/ee/`, which route to a 2,633 B commercial licence;
copyright **ClickHouse, Inc.** (T186). **The question is never "is Langfuse
MIT" — it is "do the files our build imports resolve under one of those four
paths".** `Arize-ai/phoenix` is **Elastic-2.0** and may not be shipped inside a
studio-managed offering at all (T187).

**Acceptance test.** Take one disputed decision. Reconstruct it end to end from
the store alone — policy in force at the time, inputs, tool calls, approvals,
output — with no access to the running system. If a human has to ask an engineer
a question, the pattern has not been implemented.

---

## Pattern 103 — The adverse-action file after Reg B: the duty that survived the rule change (North America)

**The regulatory fact.** The CFPB's Regulation B rule effective **21 July 2026**
eliminated disparate-impact liability under ECOA — the fair-lending theory most
often applied to AI credit models — **and kept the duty to give specific,
accurate adverse-action reasons.**

**Why that is a build, not a relief.** The theory that was removed was the one a
bank defended statistically, in aggregate, after the fact. The duty that remains
is **per-decision, contemporaneous and textual**: this applicant, this reason,
this true reason. An agentic origination flow makes that harder, not easier,
because the decision is now distributed across tool calls.

**Stack, all MIT:**

- `interpretml/interpret` (MIT, 1,085 B, 7,002★) — Explainable Boosting
  Machines. A glassbox model yields a reason that is **the model's actual
  reason**, not a post-hoc attribution that happens to sound plausible.
- `fairlearn/fairlearn` (MIT, 1,168 B, 2,313★) — fairness assessment retained
  **even though disparate impact was removed**, because the bank's own policy
  and its reputational exposure did not change when the liability theory did.
- `confident-ai/deepeval` (Apache-2.0, 11,352 B) — pytest-shaped assertions that
  the generated reason text matches the model's top attributions. This is the
  test that catches the real failure mode: a fluent reason that is not the
  reason.
- `comet-ml/opik` + `microsoft/presidio` — store the reason, the attribution and
  the model version together; redact the applicant.

**Acceptance test.** Sample 50 declines. For each, assert that the reason given
to the applicant appears in the model's top attributions for that decision.
**Report the failure count, not a pass/fail** — the count is the finding.

⚠️ **Not run.** Needs a lending model and real decisions; cannot be executed
from a KB session.

---

## Pattern 104 — The MAS phase-in as a project plan, because it is the only dated requirement on this plane (APAC)

**Why this region first, despite smaller budgets.** MAS issued AI risk
management guidelines on **7 October 2026** covering banks, insurers and payment
providers, all forms of AI, scaled to risk, with **phased compliance from
October 2027 and sections 5 and 6 due by October 2028.** Everywhere else on this
plane the requirement is a principle, a non-binding framework or an examiner's
practice. **Here it is a date**, and a date is what converts a governance
discussion into a funded programme.

**Second lever:** firms remain accountable for risks from **third-party** AI
tools, and Singapore-regulated operations of multinational banks must meet MAS
expectations **even when the system was built elsewhere**. For a global bank
this makes the Singapore entity the binding constraint on a group-wide agent
platform — which is exactly the kind of asymmetry that gets a regional
engagement funded centrally.

**Build.** Pattern 101's stack unchanged. What changes is the **mapping
artefact**: a control matrix whose rows are the MAS guideline sections and whose
cells cite the component and the evidence it emits. AGT ships mappings for EU AI
Act, NIST AI RMF, SOC 2 and OWASP Agentic Top 10 — **no financial supervisor's
instrument, MAS included** — so the matrix is net-new work and is the
deliverable the client cannot buy elsewhere.

**Sequencing against the dates.** Oct 2027 for the first tranche means a
discovery in Q1-2027 is already late for a bank that must also run procurement;
the sales conversation is therefore **H1 2027**, and the asset to have ready
before it is Pattern 101's measured kill-switch latency.

⚠️ **Verify before quoting.** Sources conflict on whether MAS's guidelines bind
**agentic** AI specifically, and one widely cited "August 2026 supervisory
notice with a December 2026 deadline" **could not be confirmed against MAS**
(T194). `mas.gov.sg` was unreachable from this session (T196). **Read the
guidelines before putting a date in a proposal.**

---

## Pattern 105 — The double-entry evidence pack: one agent, two European regimes (EMEA)

**The shape of the duty here is unique and it is the reason this pattern
exists.** An EU bank running a credit-scoring agent is simultaneously:

- an **AI Act deployer** — general application **2 August 2026**, with
  credit-scoring high-risk obligations deferred to **2 December 2027** by the
  Digital Omnibus; and
- a **DORA** regulated entity — in force since January 2025 — whose **AI
  provider is an ICT third party**, with the register, the incident reporting
  and the resilience testing that follow.

**Two regimes, one agent, two different evidence consumers.** The AI Act
consumer wants logging, human oversight and explainability. The DORA consumer
wants the third-party register entry, the incident classification and the
tested-resilience file. **Most vendors address one and leave the client to
discover the other.**

**Build.**

- AI Act half: `microsoft/agent-governance-toolkit` (MIT) — it is the only
  permissive project found that ships an **in-repo EU AI Act mapping with
  automated evidence export** — plus the Pattern 102 trace file for the logging
  obligation and `humanlayer/humanlayer` for demonstrable human oversight.
- DORA half: the same trace file re-cut as an **incident record**, plus
  `open-policy-agent/opa` policy bundles as the tested control, plus AGT's
  chaos-testing package for the resilience evidence.
- **The join:** one OTel GenAI schema (Pattern 102 step 1) feeding both. **If
  the two halves are instrumented separately the bank pays twice and the records
  do not reconcile** — which is itself a DORA finding.

**The window is the selling point.** The deferral of credit-scoring high-risk
duties to **2 Dec 2027** is roughly a year of build time with a hard edge, and
the ECB's figure that **more than 85% of large supervised banks already use AI**
means the installed base to retrofit already exists. **The deferral is not
relief; it is the implementation window, and this KB's market file has already
had to correct itself once on this deadline (see the EMEA section).**

**Forward signal, not a rule:** a Paris conference on 2 December 2026 raised
DORA eventually reaching specialist AI companies under the same framework that
covers major cloud providers. **Direction, not law. Do not build on it; do
mention it when a client asks what comes next.**

---

## Pattern 106 — The LATAM build with no instrument to cite, and how to open it honestly (LATAM)

**State the gap first, because the pitch depends on it.** Searching this plane
for LATAM returned open-finance regulatory maps and fintech-law commentary and
**no agent-containment rule, no AI-incident-reporting duty and no
kill-switch expectation from any LATAM financial supervisor.** Brazil has no
finance-specific AI statute; algorithmic transparency and automated
decision-making run through general data-protection law and sectoral financial
rules. Mexico has no AI-specific statute for financial institutions and
regulates by activity and entity; its 2018 Fintech Law remains the frame, its
Article 76 transactional-data secondary regulation is **still unpublished**
(litigation over the omission filed January 2026), and its regulatory sandbox
has **approved not one application**.

**So do not sell compliance. Sell the two things that are real:**

1. **Attachment to a dated obligation that already exists.** Brazil's
   operational-resilience deadlines (recorded in this KB at pass 22) and open
   finance phase 4 — **credit portability live February 2026**, payroll-deducted
   portability expected November 2026 — are where agentic credit origination is
   actually arriving. An agent that moves a customer's debt between institutions
   is the exact shape the containment controls were designed for, and **the
   obligation it attaches to is a payments/credit rule, not an AI rule.**
2. **The first-mover evidence file.** Build Pattern 101's harness against the
   **OCC 2026-54 control list** even though no LATAM supervisor has issued one.
   Rationale to give the client plainly: the four controls are generic
   engineering, a regional supervisor that acts later will name some subset of
   them, and the alternative — waiting — means retrofitting containment onto a
   live origination flow.

**Method requirement inherited from passes 22–25, and it is not optional:**
**run the term census in Portuguese and Spanish before declaring a LATAM gap.**
This pass's searches were English-language. The gap above is therefore declared
**at English-language confidence only**, and closing that is the first task of
whoever returns to this plane.

**Honest statement for a proposal:** *"No LATAM financial regulator has issued
an agent-containment or AI-incident-reporting requirement that we could find.
We are proposing the controls on engineering grounds and on the OCC's published
list, so that when a requirement arrives the evidence already exists."* **That
sentence is more persuasive than a manufactured deadline and it survives the
client checking it.**

---

## Pattern 107 — The cryptographic discovery orchestrator: the one agent-shaped job on the post-quantum plane (Global)

**Why this pattern exists.** The post-quantum duty splits into two jobs and only
one of them is agent-shaped. **Replacing algorithms** is deterministic library
work — `oqs-provider` under OpenSSL, Bouncy Castle on the JVM — and a
probabilistic component there adds only risk. **Finding the cryptography** is a
search-and-classification problem over a bank's whole estate: source,
configuration, TLS endpoints, certificate inventories, HSM policies, vendor
attestations, and COBOL nobody has compiled in a decade. **The open supply for
the second job is deterministic-only and nothing orchestrates it**
(`agents/top.md`, pass 28).

**Build — four permissive components, all verified in pass 28**
(fingerprints `tr -d '[:space:]' | sha256sum | cut -c1-12`):

- **Eyes on code:** `cbomkit/sonar-cryptography` (**Apache-2.0** 11,365 B
  `b42beaedf240`, 110★) — a SonarQube plugin that detects cryptographic usage.
  **Choose it over a bespoke scanner for a political reason, not a technical
  one: it runs inside a scanner the bank already has in CI**, so there is no new
  platform to procure and no new agent on a server.
- **Reach beyond one language:** `cdxgen/cdxgen` (**Apache-2.0** 11,357 B
  `a049d520f910`, 1,151★) for broad BOM generation across ecosystems.
- **Output format:** `cbomkit/cbomkit` (**Apache-2.0** 11,365 B
  `b42beaedf240`, 192★) assembling findings into a **CycloneDX Cryptography
  Bill of Materials** — the format is a standards-body document type
  (`CycloneDX/specification`, Apache-2.0), so the artefact outlives the
  engagement.
- **Evidence of progress:** `sbom-tool/sbom-tools` (**MIT** 1,067 B
  `9765b95d7725`, 276★) for semantic BOM **diff** and scoring.

**The orchestration layer is what Globant builds**, and it is three specific
jobs, none of which any of the above does: **(1)** fan the scanners across a
heterogeneous estate and normalise their outputs into one CBOM; **(2)**
**reconcile their disagreements** — a config file claiming TLS 1.2 with
RSA-only ciphers against a source scan finding an ML-KEM-capable library is two
true facts and one unanswered question, and this is where an LLM genuinely
earns its place; **(3)** draft the roadmap document the supervisor asked for,
with every assertion carrying a pointer back into the CBOM.

⚠️ **Two hard constraints to design in from day one.**
- **Never let the agent touch cryptographic code paths.** It inventories and
  drafts; humans change ciphers. Write that boundary into the statement of work,
  because a client will ask for the migration to be automated and the answer is
  no.
- **Slug hygiene:** `cbomkit/*` is the **canonical** owner. `IBM/cbomkit` and
  `PQCA/cbomkit` are **stale redirects that still resolve in git and 422 in the
  API** (T209), and **`IBM/CBOM` is a different, 15-months-stale repository**
  (T210). Pin the canonical slug and the commit.

---

## Pattern 108 — The FINMA-shaped roadmap, built so the payload outlives the wrapper (EMEA)

**The dated obligation is a document, and that is the opportunity, not a
complaint.** FINMA Guidance 05/2026 (9 Jul 2026) expects a **PQC roadmap in
place by mid-2027** and is reported to prescribe **no end-date for the migration
itself**. DORA, meanwhile, requires **"state-of-the-art" cryptography and names
no algorithm and no date** — so a documented position is the only way a bank can
be demonstrably reasonable about an instrument that will never say what it
wanted.

**The build order matters, because it is the reverse of how clients ask for it.**
Clients ask for the roadmap. **Build the inventory first and generate the
roadmap from it**, or the document becomes a one-off deliverable with no second
year.

1. **Version census first** (Pattern 110). Without it the roadmap's dates are
   fiction, because ML-KEM hybrid groups require **OpenSSL 3.5** and every box
   below it is a scheduling dependency rather than a configuration change.
2. **CBOM second** — Pattern 107's orchestrator, emitting CycloneDX.
3. **Roadmap third**, generated from the CBOM, with each milestone traceable to
   the inventory entries it closes.
4. **Diff quarterly** with `sbom-tool/sbom-tools` (MIT), so the roadmap ships
   with movement rather than a snapshot.

**The reuse is the commercial case, and it is measured rather than asserted.**
The **same CycloneDX CBOM** satisfies **FINMA's mid-2027 roadmap**, **MAS's
30 Jun 2027 filing** (Pattern 109) and the **US Treasury's vendor-posture
question** (Pattern 110) with **different cover documents only**. This is
pass 27's OCC/MAS evidence-pack economics repeated — **but with a standards-body
payload instead of a hand-rolled schema**, which is strictly better: the client
can change consultancies without losing the artefact, and will pay more for
that, not less.

🔴 **Do not cite `BaFin Supervisory Communication 11/2026` in a German
proposal.** It appears in one secondary roundup and a targeted search returned
nothing for it, **while returning FINMA 05/2026 cleanly in the same query**
(G28-2). **Cite FINMA, the ECB's "must start now" letter and DORA Article-level
cryptography language; leave BaFin out until someone reads the primary.**

---

## Pattern 109 — The MAS 30 June 2027 filing, and why a non-binding instrument raises the quality bar instead of lowering it (APAC)

**This is the cleanest fixed-scope engagement on the plane** because every
variable is named: **MAS CP P019-2026** (6 Nov 2026) proposes that **CIIOs,
D-SIBs and NETS submit migration plans to MAS by 30 Jun 2027.** Named filer,
named recipient, named date.

**And the instrument being non-binding changes the pitch in a way most
competitors will get backwards.** Nobody will be penalised for a thin plan ⇒
**compliance is not the differentiator, quality is.** A plan with a real
CycloneDX CBOM behind it and a plan that is a slide deck both satisfy the
filing; **only one of them is still useful in the second year**, when the
supervisor asks what moved. Sell the second year at the first meeting.

**Build.** Pattern 107's orchestrator producing the CBOM; the MAS plan as a
wrapper over it; **CSA's Quantum-Safe Migration Handbook** as the stated
technical reference, because MAS points firms at it and citing the regulator's
own reference costs nothing and buys credibility.

**The Hong Kong variant is the same artefact in an easier room.** The
HKMA/HKUST **PQC Toolkit** (2 Nov 2026) exists, **links no repository** (it is a
planning document — G28-3), and the sector scored **2.3 / 10** on the HKMA's own
readiness index while the HKMA simultaneously said current cryptography
**"remains secure and effective."** ⇒ **The regulator has published the client's
gap on the client's behalf, with no incident attached.** That is the rarest
selling condition on any plane in this KB: urgency without blame.

⚠️ **Lead the technical conversation with bytes, not compute** — see Pattern 112.
APAC's POS, ATM, QR-payment and embedded-terminal density is exactly where a
2,272-byte handshake increase breaks things, and it is the question the client's
engineers will actually have.

---

## Pattern 110 — The version census and the vendor CBOM: the first invoice, and the only one that needs no regulation (North America, LATAM)

**This pattern exists because of one measurement.** ML-KEM hybrid groups arrived
in **OpenSSL 3.5**. Measured in this session: the local toolchain is **OpenSSL
3.0.13 and cannot negotiate post-quantum key exchange at all** — not
misconfigured, **incapable**. ⇒ **Before any roadmap, the deliverable is an
inventory of OpenSSL, JDK and Bouncy Castle versions across the estate**,
because long-lived appliances, POS terminals, ATMs and vendor black boxes are
exactly where old versions live, and each one is a scheduling dependency.
**This is the most defensible first invoice on the plane and it requires no
instrument to justify.**

**Why it sells in North America specifically.** EO 14412 binds **federal
systems** (31 Dec 2030 key establishment, 31 Dec 2031 signatures) and
**sets no deadline for banks**; the **Treasury Quantum-Readiness Task Force**
(24 Aug 2026) is organised around exactly this question, with **Third-Party &
Vendor Readiness** as one of its three workstreams, and is reported to carry
**no budget, timeline or binding mandate.** ⇒ **The buyer is procurement and
vendor risk, not compliance** — budget that is already open, with no filing date
to slip.

**Build.**
- **Vendor-facing CBOM, not a questionnaire.** `cbomkit/cbomkit` +
  `cbomkit/sonar-cryptography` (both Apache-2.0) over whatever source,
  containers and SBOMs the supplier will hand over. **A CBOM the studio
  generates beats an attestation the vendor writes about itself**, and that
  distinction is the whole product.
- **Version census** across the estate, correlated into the same CycloneDX
  document so the roadmap and the vendor file share one payload.

**The LATAM variant inverts the pitch, and this is the only region where it
inverts.** Brazilian tier-1 banks are reported to **already negotiate hybrid
post-quantum key exchange** (Itaú, Banco do Brasil, Bradesco, Caixa) **with
certificates still classical** — deployed by library and CDN default, with **no
rule requiring it** and therefore **no inventory proving it.** ⇒ **Open with
"prove what you already have, and find the half you have missed."** The missed
half is **signatures (ML-DSA)**, and it is invisible to the client for exactly
the same reason the key-exchange win is.

⚠️ **Sourcing discipline for both variants.** The Brazilian deployment claim is
**secondary and cannot be verified from this environment** (T214, G28-5), and
the Pix migration-plan dates (pilots end-2027, critical functions 2028–2030) are
**commercial-blog grade**. **Present them as signals; never put them in a
contract.**

---

## Pattern 111 — The CBOM diff as the retained service: turning a 2027 filing into a quarterly product (EMEA, Global)

**The problem with every artefact on this plane** is that three regions asked
for a document due once, in 2027, and a document due once is a one-off invoice.
**The fix is to make the inventory a data product with a diff**, so the same
engagement produces evidence of progress every quarter against a roadmap that
has no end-date (FINMA prescribes none).

**Build.**

1. **Baseline CBOM** in CycloneDX (Pattern 107), committed to the client's own
   repository — **their artefact, not the studio's**, which is what makes the
   retainer defensible rather than captive.
2. **`sbom-tool/sbom-tools`** (**MIT** 1,067 B `9765b95d7725`, 276★) for
   **semantic diff and quality scoring** between quarters.
3. **Three standing metrics**, reported to the board, each a count over the
   CBOM: endpoints on a PQC-capable library version; endpoints **negotiating**
   hybrid key exchange; **certificates and signing paths still classical** —
   which, on current evidence, is approximately all of them everywhere.
4. **Gate it in CI** with `sonar-cryptography`, so a new RSA-only dependency
   fails a build rather than appearing in next quarter's diff.

**Why step 3's third metric is the one to lead with.** Every measurement located
in pass 28 shows the same split: **key exchange has moved and signatures have
not.** A board that has been told "we are post-quantum ready" because its CDN
negotiates X25519MLKEM768 is **half right in a way nobody has quantified for
them.** Quantifying it is this pattern's pitch, and it needs no regulation.

---

## Pattern 112 — The byte-budget acceptance test, because the cost of post-quantum is bytes and not CPU (APAC, LATAM)

**This pattern is built on a first-party measurement rather than vendor
material.** Measured in this session with Go 1.24.7 `crypto/mlkem` and
`crypto/ecdh` on a Xeon @2.30GHz, 20,000 iterations per operation, behind a
correctness gate asserting `Decapsulate(ciphertext) == sharedKey`:

| | client share | server share | total |
|---|---|---|---|
| X25519 only | 32 B | 32 B | **64 B** |
| **hybrid X25519MLKEM768** | **1,216 B** | **1,120 B** | **2,336 B — ×36.5** |

**CPU: client ×1.44; server ×0.58 — the post-quantum half costs less than the
classical curve it sits beside.** ⇒ **PQC is not a compute problem. It is a
2,272-byte problem**, and the byte figures are **FIPS 203 parameter sizes**, so
they hold on every implementation.

**The acceptance test, and it is cheap enough to run in a week.** For each
constrained device class in the estate — **POS terminals, ATMs, QR-payment
readers, HSM clients, smartcard middleware, embedded branch kit** — assert:

1. the TLS handshake completes at all with a **2,336-byte** key-exchange
   exchange;
2. no **fixed receive buffer** is exceeded (this is where old terminals fail,
   and they fail by truncation, not by timeout);
3. **QUIC paths respect the 3× amplification limit** with the larger server
   share;
4. handshake **latency under the client's worst real network**, not a lab one —
   because 2.3 kB is one extra round trip on a bad link and zero on a good one,
   and the difference decides whether the migration is invisible or a customer
   complaint.

**Build.** `openssl/openssl` **3.5+** (Apache-2.0) or `oqs-provider` (MIT) over
`liboqs` (MIT) for the server side; `bcgit/bc-java` (MIT) for JVM clients, which
is how most payment-terminal stacks will actually get there;
`rustls/rustls` where a memory-safe edge is already in place.

🔴 **And the finding that makes this pattern more than a performance test.**
Proven in pass 28 (T214): **a TLS-terminating middlebox breaks end-to-end
post-quantum protection by construction.** This session's own container is an
instance — every outbound TLS session terminates at an interception proxy whose
CA is named *"CCR agent-proxy interception CA"*. ⇒ **A bank with hybrid ML-KEM
at its CDN edge and a classical inspection proxy behind it has moved its
harvest-now-decrypt-later exposure inside its own perimeter, where the external
scans that produced every published "bank X is hybrid" claim cannot see it.**
**Add step 5: inventory every TLS-terminating hop — inspection proxies, WAFs,
load balancers, service meshes, API gateways — and record its key-exchange
capability.** Nobody has measured any institution's inspection layer, in any
region. **It is the highest-value unasked question on this plane and the client
owns the only vantage point from which it can be answered.**

## Pattern 113 — The affirmation clock: a BPMN timer over an ISO 15022 instruction, which is the artefact this plane does not have (North America, EMEA)

**Problem.** The duty on this plane is *"allocate, confirm and affirm by a time
on trade date"* — SEC Rule 15c6-2 in North America since 2024-05-28, the EU
settlement-discipline rules on allocations and confirmations since 2026-12-07.
**Measured: `"trade affirmation"` returns 0 repositories worldwide.** No open
source expresses the deadline.

**Wiring — three pieces, all Apache-2.0, all verified verbatim this pass.**

1. **[`prowide/prowide-core`](https://github.com/prowide/prowide-core)**
   (Apache-2.0, `ddacef491153`, 296★) parses and constructs the **MT54x**
   settlement instruction and the MT51x confirmation. Use
   **[`prowide/prowide-iso20022`](https://github.com/prowide/prowide-iso20022)**
   (Apache-2.0, same fingerprint, 240★) for the `sese.*` equivalents where the
   counterparty is on ISO 20022.
2. **[`finos/fluxnova-bpm-platform`](https://github.com/finos/fluxnova-bpm-platform)**
   (Apache-2.0, 119★, pushed 2026-12-09) holds the clock. A BPMN **boundary
   timer event** on the "awaiting affirmation" task *is* the regulation,
   expressed executably: fire at the cut-off, route to the exception path.
3. **[`finos/fluxnova-modeler`](https://github.com/finos/fluxnova-modeler)**
   (**MIT**, verbatim `244c9ed9d8b2`, 32★) so the operations team edits the
   cut-off time without a deployment. **This matters commercially: cut-offs
   differ per counterparty and per market, and a hard-coded time is a change
   request every time a broker moves its deadline.**

**Build the timer against the stricter of the two standards, not the local one.**
Rule 15c6-2 is a **per-transaction** obligation — a reported SEC staff position
is that a 90% same-day affirmation rate does not satisfy it. **Design for 100%
with an escalation path, not for a rate.**

⚠️ **Do not let the agent affirm.** Affirmation is an assertion that the trade's
economics are agreed. Put the LLM on *proposing* the fix to a mismatch and a
human on accepting it — the same boundary `legal` pass 32 found the world's only
conflicts agent drawing deliberately.

---

## Pattern 114 — The SSI hygiene sweep: the cheapest first engagement on this plane, and it needs no regulation to justify (Global)

**Problem.** Most settlement fails trace to a wrong or stale **standing
settlement instruction** — which account at which custodian. Compressing the
cycle removes the slack in which someone fixed it by phone. **Measured: `SSI`
returns 1,554 substring hits across this KB and **zero** at word boundary
(`T217`); `"settlement instruction"` returns 17 repos, ceiling 1★.** There is no
product.

**Wiring.**

1. **Extract** every SSI the firm holds, per counterparty, per market, per
   security type.
2. **Validate structurally** with **Prowide** — a `:95P:` BIC that is not a
   valid BIC, a missing place of settlement, a safekeeping account that does not
   match the depository. This is pure parsing and it is free.
3. **Validate semantically** with the LLM against the counterparty's own
   published custody details and the client's contract set. This is the step
   that cannot be done with a schema.
4. **Reconcile against outcomes** — join to historical fails. An SSI that
   precedes a cluster of fails is wrong regardless of whether it parses.
5. **Rank by exposure**, not by count: one wrong SSI on a high-volume
   counterparty outweighs fifty dormant ones.

🥇 **Why this is the right opening move: it is justified by cost, not by
compliance, so it sells in all four regions on the same day — including the
twelve APAC and LATAM markets with no date at all.** A fail costs funding,
interest claims and buy-in risk today, under T+2, in every market.

---

## Pattern 115 — The jurisdiction clock table, published as the artefact three planes have now asked for (Global)

**Problem.** `gaming` cycle 44 asked for a jurisdiction-aware clock, cycle 45
for a per-jurisdiction threshold table, `legal` pass 32 for a per-jurisdiction
sweep domain — and now this plane needs a per-market **cut-off and cycle**
table. **Four independent planes across three industries converge on the same
absent primitive, and it does not exist in the open in any of the twelve KBs.**

**Seed it with the rows this pass measured. One row per market; the parameter,
not the prose, is the deliverable.**

| Market | Cycle today | Cycle date | Instruction/affirmation deadline | Source quality |
|---|---|---|---|---|
| US | T+1 | live 2024-05-28 | same-day allocation/confirmation/affirmation, **per transaction** | secondary, strong |
| Canada | T+1 | live May 2024 | aligned with US | secondary |
| Mexico | T+1 | live May 2024 | not located | secondary |
| EU | T+2 | **2027-10-11** | allocations/confirmations duty **live 2026-12-07**; 23:59 instruction deadline from 2027-10-11 | secondary; reg. number single-sourced (`3029-G2`) |
| UK | T+2 | **2027-10-11** | instructions to CSDs by **06:00 on T+1** | secondary |
| Switzerland | T+2 | 2027-10-11 (voluntary, SIX) | not located | secondary |
| Saudi Arabia | **T+2** (negotiated T+0–T+5, default T+2) | none announced | not located | secondary; one source conflicts (`3029-G5`) |
| India | **T+1 + optional T+0 (top 500)** | T+0 phased from 2025-01-31 | not located | secondary |
| Hong Kong | T+2 | **Q4 2027 or H2 2028 — DISPUTED** | not located | secondary, conflicting (`3029-G3`) |
| Australia | T+2 | **none set** (CHESS replacement 2029) | n/a | secondary |
| Japan | T+2 | **none** | n/a | secondary |
| Chile / Colombia / Peru | T+2 | **Q2 2027 or H2 2027 — DISPUTED** | not located | secondary, conflicting (`3029-G3`) |
| Brazil | T+2 | **Feb 2028 (intention)** | not located | secondary (`3029-G7`) |

**Thirteen rows, every one measured this pass, every source-quality column
filled honestly.** 📌 **Ship it as data — YAML or a table — with a
`source_quality` field per row, so the eight "not located" cells are visible to
whoever uses it rather than silently defaulting.** The empty cells are the
product roadmap.

---

## Pattern 116 — The CDM adoption with its patent grant actually accepted, which is a one-line step nobody is selling (EMEA, Global)

**Problem.** A client adopting the **FINOS Common Domain Model** for post-trade
lifecycle events gets a real, royalty-free patent grant — **but only if it
performs one of three affirmative acts** (§2.1.3). Apache-2.0 grants patents on
receipt; the Community Specification License 1.0 does not. **An implementer who
does nothing has no patent licence.**

**Wiring — four steps, the first three are paperwork and the fourth is code.**

1. **Pin the version deliberately and record why.** `NOTICE.md` states that CDM
   **before 4.0.0** is under the **ISDA CDM™ License**, not the Community
   Specification License. **Pinning a pre-4.0.0 tag changes which licence
   governs** (`T221`). Pin **≥ 4.0.0** unless there is a reason not to.
2. **Accept the licence, by the route that leaves a public record:** open a pull
   request to the repository's acceptance register adding licensee name,
   authorized individual with system identifier, and specification version.
   ⚠️ **The licence text cites `Notices.md`; the file in the repository is
   `NOTICE.md` and its own prose calls it `Notice.md` — three spellings
   (`T222`). Use the file that exists.** Consider adding *"or later"* after the
   version, which the register explicitly permits.
3. **Also ship the licence in the source root**, which is independently
   sufficient under §2.1.3.1 and costs nothing. **Belt and braces, because the
   PR route depends on a maintainer merging.**
4. **Know which obligation you are under.** §1.2 requires attribution to the
   Working Group for **derivative works of the model** and **explicitly does not
   require it for implementations.** Generating code from the CDM is an
   implementation; forking and editing the model files is a derivative work.

🥇 **Sell this as a deliverable line item.** It is twenty minutes of work, it is
checkable, it is the difference between having and not having a patent licence on
the domain model that ISDA, ISLA and ICMA sponsor — and no consultancy is
putting it on a statement of work.

---

## Pattern 117 — Shipping on the bespoke-licence execution layer without tripping the advertising clause (Global)

**Problem.** The securities execution layer is excellent, permissive and
**unreadable by SPDX**: six of this plane's eight highest-starred repos report
`NOASSERTION` (`T223`). Two of them impose obligations MIT and Apache-2.0 do
not, and those obligations land on the **client deliverable**, not the source.

**The compliance steps, by component.**

| Component | Licence in substance | What you must actually do |
|---|---|---|
| [`quickfix/quickfix`](https://github.com/quickfix/quickfix), [`quickfix-j/quickfixj`](https://github.com/quickfix-j/quickfixj), [`quickfixgo/quickfix`](https://github.com/quickfixgo/quickfix) | QuickFIX Software License 1.0, **BSD-4-Clause-like** | **§3: put *"This product includes software developed by quickfixengine.org (http://www.quickfixengine.org/)"* in the END-USER DOCUMENTATION** (or in the software itself where third-party acknowledgments normally appear). **§4/§5: do not use the QuickFIX name to endorse the deliverable and do not name it "QuickFIX".** Record which engine you shipped — the three copies have **three different rights holders** |
| [`OpenSourceRisk/Engine`](https://github.com/OpenSourceRisk/Engine) | bespoke, **BSD-3-Clause in substance** | Retain the notice in source, reproduce it in binary documentation, **do not use the holders' names or "Open Source Risk Group" to endorse the deliverable.** No advertising clause |
| [`finos/common-domain-model`](https://github.com/finos/common-domain-model), [`finos/FDC3`](https://github.com/finos/FDC3) | Community Specification License 1.0 | Pattern 116 |
| Prowide, Tradista, FluxNova BPM | **Apache-2.0, verbatim** | `NOTICE` propagation only. Nothing unusual |

📌 **Put the attribution block in the deliverable's documentation template at
project start, not at handover.** The BSD advertising clause is the single most
commonly violated open-source obligation in financial software, and it is
violated by omission in a document, not by anything in the code.

🔵 **And set the licence screen correctly for this plane:** `NOASSERTION` means
*"GitHub could not classify it"*, **never** *"unlicensed"*. Read the file. The
probe must include **lowercase paths** — ORE's licence is at `license.txt` and
eight uppercase probes returned 404 (`T224`).

---

## Pattern 118 — The fail-prediction model, which is the one genuinely unbuilt thing with a measured zero (APAC, LATAM)

**Problem.** `settlement fail prediction machine learning` returns **zero
repositories.** The plane's highest-value predictive question — *which of
today's trades will fail, early enough to fix it* — has never been attempted in
the open, while the EU is about to require **CSDs to report settlement-fails
data from 2027-07-01** and the UK has published a readiness **scorecard**.

**Wiring, and the order matters because step 1 is what makes the rest honest.**

1. **Label the data first, from the firm's own settlement outcomes.** Fails are
   recorded; this is a supervised problem with a free label. Do not start from
   features.
2. **Features that are available BEFORE the cut-off, and only those.** Anything
   known only after the deadline leaks. Candidates: counterparty, market,
   security type, SSI age and edit history (Pattern 114), allocation timestamp,
   whether the confirmation matched first time, size versus the counterparty's
   usual, and whether the security is on loan.
3. **Score at the allocation step, not at end of day** — a prediction that
   arrives after the cut-off has no action attached to it.
4. **Route, do not decide.** The output is a work queue ranked by expected cost
   of failure, consumed by Pattern 113's exception path.
5. **Gate on a correctness assertion before reporting any metric**, per this
   KB's `T213`: a model timed on the error path measures nothing.

🥇 **Why APAC and LATAM.** India already runs **optional T+0 on its top 500
stocks** — the only market on Earth where same-day settlement is live at scale,
which means **the shortest fix window and therefore the highest value per
correct prediction.** Brazil, arriving in **February 2028**, has the longest
runway to build and validate the model before its cycle compresses. **These are
the two markets where the economics are best, and both are outside the regions
that normally get sold this work.**

⚠️ **The ceiling, stated because it bounds the sale:** many fails originate in
the **counterparty's** reference data, which no first-party model observes.
Predict the firm's own contribution and say so — this reproduces pass 25's law
that *the unit of compliance is a counterparty, not a file*. **Never quote a
fail-rate guarantee.** 🪦 **And note `3029-G8`: nothing in Patterns 113–118 was
executed this pass. The pieces are verified; their interoperation is not.**

## Pattern 119 — The error-classification record and the 5-banking-day eligibility clock, over a library that already knows all 71 return codes (North America)

**The problem.** A US institution that needs to undo an ACH credit has one
narrow door: a reversal on **enumerated error grounds** — duplicate entry, wrong
receiver, wrong amount, two wrong-date cases — reaching the RDFI within
**5 banking days** of the erroneous entry's settlement date, with `Company ID`,
`SEC Code` and `Amount` identical to the original and the description reading
`REVERSAL`. **Fraud is not a ground.** Institutions attempt ineligible reversals,
get `R11` or `R17` back, and burn the window.

**What to compose.**

| Role | Repo | Licence (measured) |
|---|---|---|
| ACH read/write/validate + all 71 return reason codes | https://github.com/moov-io/ach | Apache-2.0 (575★, pushed 2026-12-10) |
| Reg E clock reference for the *unauthorised* branch | https://github.com/dleonard-data/reg-e-timing | MIT (1,071 B) |

**How to wire it.**

1. **Read the codes, do not retype them.** `moov-io/ach`'s `addenda99.go`
   carries `R01`–`R47`, `R50`–`R53`, `R61`–`R77` and `R80`–`R85`. 🔵 **The file
   is `addenda99.go`, not `returnCodes.go` — in the Nacha format a return *is*
   an addenda record, and the three plausible filenames all 404.**
2. **Classify before you originate a reversal.** A deterministic predicate over
   the original entry: which enumerated error, which evidence, who asserted it,
   timestamped. **Output a record, not a boolean.**
3. **Clock from the settlement date of the erroneous entry**, not from discovery.
   Five banking days, with a banking-day calendar the client owns.
4. **Route fraud away from this path explicitly.** If the classifier finds no
   enumerated error, it must say which remedy *does* apply — Reg E §1005.11 for
   an unauthorised transfer, the card networks for a card payment, or none — and
   **"none" must be an allowed, logged outcome.**
5. **Model proposes, never decides.** An agent may draft the classification and
   assemble evidence; a human asserts the error, because asserting an error you
   cannot substantiate is itself a rules violation.

**Acceptance test.** Feed a duplicate entry, a wrong-amount entry and an
authorised-but-regretted payment. **Pass = the first two classify with grounds
and a clock; the third returns "no reversal right" and names the alternative
remedy.** ⚠️ **Unexecuted (`3030-G8`).**

**What the client gets in week one:** a written determination, per payment type,
of which of the four remedies applies — the question this pass found every US
institution gets wrong because the four remedies have four different owners
inside the bank and nobody owns the boundary.

## Pattern 120 — The representment bundle on Hyperswitch, with the scheme's clock read and never recomputed (Global)

**The problem.** The adjudicated half of the plane has a real platform, and
teams still rebuild its clock badly.

**What to compose.**

| Role | Repo | Licence (measured) |
|---|---|---|
| Dispute and refund lifecycle, evidence submission, connector webhooks | https://github.com/juspay/hyperswitch | Apache-2.0 (11,358 B; body 9,129 B / `59d8f0ba87ad`), 46,467★ |
| Reason-code triage and evidence assembly reference | https://github.com/opensyndicate/dispute-agent | MIT (1,076 B) |

**How to wire it.**

1. **Ingest the scheme's dispute webhook into Hyperswitch.** Built in; do not
   write a parallel case store.
2. **Read `challenge_required_by` from the connector. Never compute it.** The
   field is documented in source as *"Evidence deadline of dispute sent by
   connector"* — ⚠️ **the scheme owns this clock, and a locally derived deadline
   that disagrees with it loses the dispute while looking correct.**
3. **Key every case on `connector_dispute_id`**, which is the scheme's
   identifier, so that the platform's state and the adjudicator's state can be
   reconciled at any time.
4. **Agent drafts the bundle against `EvidenceType`**, and every assertion cites
   the specific message field it rests on.
5. **Respect the state machine as given**: `PreDispute → Dispute →
   PreArbitration → Arbitration → DisputeReversal`, with `DisputeWon` /
   `DisputeLost` terminal. 🔵 **`DisputeAccepted` is a commercial decision and
   must not be an agent's.**

**Acceptance test.** Replay a dispute webhook; assert the platform's
`challenge_required_by` is byte-equal to the connector's value and that no code
path derives it. ⚠️ **Unexecuted (`3030-G8`).**

## Pattern 121 — Generate a `camt.056` and validate it against the XSD: the one recipe on this plane runnable on a laptop today (Global)

**Why this one first.** `3030-G8` records that this fleet has shipped unexecuted
recipes for seven consecutive passes. **This recipe needs no counterparty, no
credential, no test network and no client data — two Apache-2.0 repositories and
a laptop.**

**What to compose.**

| Role | Repo | Licence (measured) |
|---|---|---|
| camt.056 generation, XSD-valid, living | https://github.com/sebastienrousseau/camt-exceptions | Apache-2.0 badge, **text altered** (10,287 B) — see `T232` |
| The full reversal message family as Go types | https://github.com/prog-nov/iso20022-messages-for-go | Apache-2.0 (11,358 B; body 9,129 B / `59d8f0ba87ad`) |
| ISO 8583 ↔ ISO 20022 bridge, for the card-to-push leg | https://github.com/SuricatoAviones/isobridge | Apache-2.0 (11,357 B; body 9,129 B / `59d8f0ba87ad`) |

**How to wire it.**

1. **Generate a `camt.056`** (FI-to-FI Payment Cancellation Request) with
   `camt-exceptions` and validate it against the published XSD.
2. **Round-trip it** through `prog-nov/iso20022-messages-for-go`'s types. ⚠️
   **That library is Apache-2.0 and complete across `pacs.004`, `camt.029`,
   `camt.056` and `camt.087` — and has not been pushed since 2022-07-25. Treat
   it as a reference, not a dependency; vendor it or fork it deliberately.**
3. **Then build the only thing neither repo has: the response.** A `camt.029`
   Resolution of Investigation carrying a **refusal**, because on a push rail
   refusal is the normal outcome and no project on this plane models it.
4. **Record the licence state before you ship.** `camt-exceptions` reports
   Apache-2.0 and its body differs from canonical by two edits (`T232`). 🟢
   **Note it, and raise it upstream — `3030-G9` exists because this pass did
   not.**

**Acceptance test, and it is two commands.** Generate; validate against the XSD;
assert exit 0. Then assert that the generated `camt.056` and the round-tripped
Go struct agree field for field. **Pass = both.** ⚠️ **Unexecuted — and it is
the cheapest item in this KB.**

## Pattern 122 — The agent authorisation chain for a rail with no adjudicator (APAC)

**The problem, and it is the newest on the plane.** India is reported to be
opening UPI to AI-agent-initiated payments via NPCI's **Unified Agent Protocol**,
while **UPI has no chargeback right for an agent-initiated payment**: a
cardholder's right predates the agent and a scheme adjudicates it; UPI has
nothing equivalent to inherit. ⚠️ **Secondary reporting only, one source stating
NPCI declined to comment (`3030-G4`) — scope this as a design engagement until
NPCI primary text is read.**

**Why the usual artefact is the wrong one.** There is no dispute form to build,
because there is no adjudicator to file it with. **The artefact that settles "my
agent paid the wrong person" is the authorisation chain, produced at payment
time.**

**What to compose.**

| Role | Repo | Licence (measured) |
|---|---|---|
| ISO 20022 `pacs` routing switch, APAC-shaped | https://github.com/amirizalrahmat0799/instant-transfer-switch | MIT (1,078 B, holder `Ahmad Amirizal Rahmat`) |
| Dispute lifecycle to compare against, for the card leg | https://github.com/juspay/hyperswitch | Apache-2.0, 46,467★ |

**How to wire it.**

1. **A registry of authorised agents** — identity, scope, limits, and the
   consent record that created the authority, each versioned and timestamped.
2. **Bind every payment to a scope assertion at origination**, not at dispute
   time. **A scope reconstructed after the fact is not evidence.**
3. **Make the authority replayable.** Given a payment id, return the exact
   consent, scope and agent version in force at that instant.
4. **Write the refusal path.** With no adjudicator, the outcome is the
   beneficiary's agreement or nothing — so the chain's job is to make the
   institution's own liability decision defensible, not to win a case.
5. **Use Hyperswitch's enums as the negative reference**: `DisputeWon` /
   `DisputeLost` have no referent here. 🔵 **If a design uses them, it has
   silently assumed an adjudicator that does not exist.**

**Acceptance test.** For a payment chosen at random, reconstruct the
authorisation in force without consulting any mutable store. ⚠️ **Unexecuted.**

## Pattern 123 — The MED multi-layer trace and the 80-day contestation response (LATAM)

**The problem.** Brazil's MED has been mandatory for all Pix participants since
**2026-02-02**; the **receiver's** window to contest a return already executed
rose **from 30 to 80 days on 2026-09-01** (IN BCB 766 of 2026-07-27, DICT
Operational Manual v8.5), and funds may be recovered within up to **11 days** of
a contestation. ⚠️ **All secondary (`3030-G1`).** **A longer window is not
relief — it is 80 days of exposure a receiving institution now has to staff.**

**What to compose.**

| Role | Repo | Licence (measured) |
|---|---|---|
| Pix API integration including *Devolução* | https://github.com/mendesalexandre/pix-sicredi | MIT (1,082 B, holder `Alexandre Teixeira Mendes`) |
| MED fraud case data for calibration | https://github.com/BrunoL28/dataset_fraudes_mecanismo_especial_de_devolucao_pix | **No licence file** — do not redistribute |

**How to wire it.**

1. **Start from the MIT integration, not from a stub.** `pix-sicredi` is the
   only permissively-licensed Pix return code this pass measured, with a
   verified canonical 1,057-byte MIT body. 🟢 **The engagement is to SPONSOR a
   real maintainer, not to fork a 0★ repository** — `legal` pass 34's
   adopt-versus-sponsor distinction applies exactly.
2. **Build the layer trace**, following proceeds across receiving accounts (pass
   20 recorded up to five layers under Res. BCB 493/2025). **No repository
   anywhere implements this; it is the build.**
3. **Staff the contestation clock at 80 days** with escalation at the 11-day
   recovery leg. ⚠️ **Confirm both windows against BCB before contracting —
   they are commentary-sourced here.**
4. **Keep the victim's leg and the receiver's leg separate.** `T238` shows this
   KB itself spent ten passes treating three different parties' windows as one
   contradictory number. **Label every clock with whose it is.**
5. ⚠️ **Treat the fraud dataset as unlicensed.** Calibrate against it locally;
   do not ship it, and do not train a client-delivered model on it.

**Acceptance test.** Given a contested return, produce the layer trace and the
evidence pack within the window, with every clock attributed to a party.
⚠️ **Unexecuted.**

## Pattern 124 — The licence clarification artefact: turning a `NOASSERTION` badge into an adoption decision (EMEA, Global)

**The problem.** A client's counsel refuses a dependency because GitHub reports
`NOASSERTION`. The refusal is usually wrong, and occasionally it is the only
thing standing between the client and an unusable licence. **Both directions
appeared on this plane.**

**The recipe, which is pure measurement and needs no counterparty.**

1. **Probe the licence filename across 24 names and casings**, with
   `README.md` as a positive control. 🔵 **Pass 29's `T224` showed an
   uppercase-only probe returns a FALSE ABSENCE on a real repository; this pass
   applied the fix and confirmed two genuine absences with the control at 200.**
2. **Strip `CR`, then fingerprint.** Apache-2.0: cut at `APPENDIX: How to
   apply`, `re.sub(rb'[ \t\n]+', b' ')`, `.strip()` → canonical body **9,129 B /
   `59d8f0ba87ad`** (6/6 this pass). MIT: `bytes(no CR) − indent − bytes(HOLDER
   NAME)` → **1,057** (4/4 this pass, residue 0).
3. ⚠️ **If the appendix marker is absent, say so — do not let the recipe fall
   through and hash the whole file.** That is the defect `T232` found in
   `legal`'s otherwise-correct recipe, and it turns an identifiable licence into
   an unknown one.
4. **On a fingerprint miss, run a word-level diff before issuing any verdict.**
   `camt-exceptions` differs from canonical Apache-2.0 by exactly two opcodes —
   one inserted article in §1 and an inlined, filled-in appendix. **Length flags;
   the fingerprint adjudicates; the diff explains. No single instrument is
   sufficient.**
5. **Write the one-page determination** naming the file, its bytes, the
   fingerprint, the arithmetic and the conclusion.

**Worked examples from this pass, both deliverable as-is.**

| Repo | Badge | Determination |
|---|---|---|
| https://github.com/dvbern/iso20022 | `NOASSERTION` | **Substantively Apache-2.0.** Markdown-reformatted; body 9,180 B decomposes as 9,129 + 36 (`###`) − 16 (clause markers) + 22 (heading) + 9 (fences), residue 0. **Adoptable.** |
| https://github.com/ChRotsides/reconcile | `NOASSERTION` | **PolyForm Noncommercial 1.0.0.** Commercial use by separate agreement only. **Not adoptable.** |

🟢 **This is the cheapest credibility artefact in the EMEA region**: it unblocks
a 16★ Swiss payments library an engagement would plausibly want, and it costs an
afternoon.

## Pattern 125 — The liability-allocation evidence trail, built before PSD3 applies (EMEA)

**The problem.** PSD3 and the PSR reallocate who bears a fraud loss between
payer, payee and PSPs. ⚠️ **They are not law**: Council first-reading texts are
reported as adopted **2026-10-29**, with applicability reported around
**Q2/Q3 2028**, and sources conflict on the timeline (`3030-G1`). **The evidence
that will decide an allocation is generated at payment time — years before the
rule applies.**

**Why this is the rare case where early work is strictly cheaper.** A
liability rule with a 2028 applicability date and a payment-time evidence
requirement cannot be retrofitted: the payments it will judge are being made
now.

**What to compose.**

| Role | Repo | Licence (measured) |
|---|---|---|
| ISO 20022 message layer, European centre of gravity | https://github.com/dvbern/iso20022 | **Apache-2.0 in substance** (`NOASSERTION` badge — Pattern 124) |
| Verification-of-payee / routing substrate | https://github.com/juspay/hyperswitch | Apache-2.0, 46,467★ |

**How to wire it.**

1. **Sell it against the mechanism, never against a date.** 🔴 **A PSD3
   readiness programme priced on a firm deadline is priced on a secondary
   source.**
2. **Capture, per payment: who initiated, what verification of payee returned,
   what the payer was shown, and what they confirmed.** Those four facts are
   what any allocation rule will reach for.
3. **Justify it on fraud reduction today.** Verification of payee lowers the
   number of recalls a client ever has to send — **a cost case that stands with
   no regulation at all**, which is what makes it sellable in 2026.
4. **Keep the trail rule-agnostic.** The allocation is still being drafted; a
   trail shaped to a draft becomes a migration. **Store facts, not verdicts.**
5. **State the recall reality to the client in writing.** Today a SEPA recall is
   a **request to the beneficiary's PSP with no entitlement**
   (`"sepa recall"` quoted = **0** repositories). ⚠️ **Clients routinely
   describe their recall capability to customers as a guarantee.**

**Acceptance test.** For any payment, produce the four facts above from
immutable storage, with no derived liability conclusion anywhere in the record.
⚠️ **Unexecuted.**

### 🧭 What NOT to propose on this plane (measured in pass 30)

- 🔴 **A "chargeback platform" for ACH, FedNow, SEPA credit transfer or Pix.**
  There is no chargeback on a credit-push rail. The word belongs to the card
  networks, and using it tells a payments operations lead the vendor does not
  know the rails.
- 🔴 **MED as a universal refund guarantee.** Pass 20 already found the popular
  reading unsupported; this pass confirms it. It is a traceability mechanism
  with windows and contestation rights **on both sides**.
- 🔴 **Any of the three "AI-native payment exception management platforms"**
  (`ExceptionZero`, `payrecon-ai`, `PayRecon`). All 0★, all unlicensed, all
  pushed within eleven weeks. **That is not supply (`T237`).**
- 🔴 **`ChRotsides/reconcile` as a starting point.** PolyForm Noncommercial —
  it cannot be used commercially, and it is the only hit for the plane's
  standard-family name, so it *will* be found by anyone searching (`T234`).
- 🔴 **A locally computed dispute deadline where a scheme supplies one.** See
  Pattern 120 step 2.
- ⚠️ **Any US instant-rail claim at all** until `3030-G3` closes. This pass
  located no source on FedNow or RTP returns.

## Pattern 126 — The Article 5b registration dossier, with the data allowlist enforced in CI (EMEA)

**Why it exists.** Art 5b(1) of Regulation (EU) 910/2014 as amended triggers
registration on **intent to rely**, not on the 36-month clock — so this is
billable now, and it is a prerequisite to lawful use. Art 5b(2)(c) requires the
filing to state "the data to be requested", and **Art 5b(3) then forbids
requesting anything else**. That turns a compliance filing into a **machine-
checkable constraint on the bank's own code**, which nobody is selling.

**Repos.** `eu-digital-identity-wallet/eudi-srv-verifier-endpoint` (Apache-2.0,
69★) as the relying-party endpoint; `eudi-lib-jvm-openid4vp-kt` (Apache-2.0,
37★) for the presentation requests; `eudi-srv-pid-issuer` (Apache-2.0, 43★) as
the **test counterparty**, because there is no certified wallet to integrate
with (`§31.3`).

**Wiring.**

1. Produce the registration dossier: Member State of establishment, legal name
   and official-record registration number, contact details, **intended use**,
   and the **enumerated attribute list** (Art 5b(2)(a)–(c)).
2. Express that attribute list as a **single machine-readable allowlist file**
   committed to the repo — one source of truth, versioned with the filing date.
3. In `eudi-srv-verifier-endpoint`, build every presentation request from that
   file. No literal attribute identifiers anywhere else in the codebase.
4. **The CI gate:** a test that enumerates every presentation definition the
   service can emit and asserts each requested attribute ∈ allowlist. Fail the
   build on any superset. This is the Art 5b(3) duty as a unit test.
5. Add the Art 5b(6) hook: a documented procedure to notify the Member State
   "without delay" when the allowlist changes — i.e. **the allowlist file's
   change log is the notification trigger**.
6. Add `Balanov/mcp-attest` (MIT, 13★) if agents will drive the endpoint: it
   tests a live MCP server against your policy **as every identity** and emits
   auditor-verifiable evidence.

**Deliverables.** The dossier, the allowlist file, the CI gate, the
change-notification runbook. **Also satisfies Art 5b(8)** (relying party
identifies itself to the user) and **Art 5b(9)** (pseudonyms must not be refused
where identification is not legally required) — two requirements absent from
every vendor deck read this pass.

**Do not** price this against 2027-12-24. See Pattern 131.

## Pattern 127 — The mDL accept path for CIP, on the library that is still alive (North America)

**Why it exists.** On **2026-09-08** FinCEN with Fed/FDIC/NCUA/OCC staff
confirmed a state **mDL** can satisfy documentary verification under the CIP
Rule, **including remote account opening**, if the bank can read the credential
and **its own CIP permits it**. There is **no obligation** — so this is a
conversion and fraud-loss project, not a compliance one.

🔴 **The trap this pattern exists to avoid:** the top-ranked ISO 18013-5 parser,
`auth0-lab/mdl` (91★, Apache-2.0), is **archived** — last push 2026-05-21, four
months *before* the FAQ (`§31.7`).

**Repos.** `spruceid/isomdl` (**Apache-2.0 OR MIT**, 18★, pushed 2026-12-04) —
the only live ISO 18013-5 implementation; `openwallet-foundation/multipaz`
(Apache-2.0, 305★) for the mdoc/credential SDK surface;
`facenox/face-antispoof-onnx` (Apache-2.0, 286★) if a liveness check is needed
alongside — **the only cleanly-licensed, alive liveness repo in a 52-repo
cluster** (`§31.5`).

**Wiring.**

1. **Deliver the CIP amendment first.** The FAQ conditions acceptance on the
   bank's own CIP allowing it, and most CIPs predate mDLs. Artefact: the CIP
   language plus a "can we read it" technical attestation. Small, fast, and a
   hard prerequisite to every later phase.
2. Build the reader on `isomdl`: parse and validate the mdoc, verify the issuer
   signature chain against the state's trust list, check expiry, and extract
   only the CIP-required elements.
3. **Design dual-path, not replacement.** 20 states + 1 territory issue mDLs
   (GSA, March 2026), so an mDL-only path serves a minority of applicants.
   Publish the measured per-state coverage matrix as part of the design.
4. Keep the unchanged standards explicit in the control narrative: the FAQ does
   **not** alter BSA requirements, the fraud standard or "reasonable belief".

**Deliverables.** CIP amendment + technical attestation; the reader service;
the coverage matrix; a conversion-lift measurement plan. **Never cite
`auth0-lab/mdl` in a proposal** — check `archived` before every recommendation
(`T234`).

## Pattern 128 — The boolean-predicate KYC MCP server (Global)

**Why it exists.** An agent that performs onboarding must not have customer
biometrics, OTPs or demographic records in its context, and under **Art 5b(10)**
an intermediary in an EU wallet flow **may not store transaction content at
all**. The design that solves both is already prototyped by a 31★ repo —
`izzy-Ti/fayda-mcp`, an MCP bridge to Ethiopia's Fayda national ID
(`agents/top.md`, this pass). 🔴 **Copy the shape, not the code: its licence
contradicts itself across three channels and is unusable until clarified.**

**Repos.** `eu-digital-identity-wallet/eudi-srv-verifier-endpoint` (Apache-2.0)
or `mosip/esignet` (MPL-2.0) as the verification backend;
`openwallet-foundation/acapy-vc-authn-oidc` (Apache-2.0, 157★) to expose
credential presentation **behind standard OIDC** so the bank's existing IdP
consumes it unchanged; `Balanov/mcp-attest` (MIT) as the conformance harness.

**Wiring.**

1. The MCP server exposes **predicates only**: `identity_verified`,
   `age_over_18`, `credential_signature_valid`, `holder_authenticated`,
   `issuer_trusted`. **No attribute values cross the boundary.** Names and dates
   of birth are compared *inside* the service and reported as booleans.
2. **Fail-closed on replayed credentials.** A scanned or photographed QR proves
   issuer provenance and credential integrity but **not holder presence**: set
   `holder_authenticated=false` and never assert `identity_verified` without
   live authentication. This is the screenshot-replay threat model, and it is
   the one most implementations get wrong.
3. **Offline verification path.** Verify the credential signature against the
   authority's public key / trust bundle only — **no OIDC callback, no webhook,
   no client private signing key**. This makes the agent deployable at a branch
   or in a van.
4. **Store nothing but the predicate set and the decision.** That is both the
   privacy design and the Art 5b(10) compliance posture (Pattern 129).
5. Tenant isolation: enforce that caller A cannot read caller B's verification
   records, and test it with `mcp-attest` *as every identity*.

**Deliverable.** An MCP server a bank's agents can call, whose entire
observable surface is booleans, plus the `mcp-attest` evidence bundle.

## Pattern 129 — The Article 5b(10) intermediary opinion: which of your vendors may legally sit in the path (EMEA)

**Why it exists.** One sentence of primary law: *"Intermediaries acting on behalf
of relying parties shall be deemed to be relying parties and **shall not store
data about the content of the transaction**."* The prevailing identity-verification
vendor model **stores verification records**. Every bank that intends to
outsource wallet acceptance needs this assessed, and **nobody is selling the
assessment.**

**Inputs.** Art 5b(1)–(10) read from primary text (`§31.2`); the bank's vendor
inventory for onboarding; each vendor's retention schedule and data-processing
terms.

**Method.**

1. Classify each vendor in the acceptance path: **intermediary (deemed relying
   party)** vs pure processor outside the wallet flow. The test is whether it
   acts *on behalf of* the relying party **in the wallet transaction**.
2. For every deemed intermediary, extract the retention position and test it
   against "shall not store data about the content of the transaction".
   **Record the clause reference, not an opinion.**
3. Flag the licence-channel findings as procurement risk alongside the legal
   ones: a vendor whose GitHub presence is **unlicensed** (`FaceOnLive/IDV-Agent`,
   729★, no licence file, "engines license themselves on first start") or an
   **MIT wrapper around an activation-keyed engine** (`-Flutter`,
   `-ReactNative`, 254★ each) is not open source and must not be diligenced as
   if it were (`§31.5`–`31.6`).
4. Recommend the architecture that removes the question: the
   **boolean-predicate boundary** of Pattern 128, under which the intermediary
   holds no transaction content to begin with.
5. Note the two registration consequences: the intermediary must itself be
   registered (5b(1)), and it inherits the 5b(3) allowlist.

**Deliverable.** A vendor-by-vendor classification table with retention findings
and clause citations, plus one recommended architecture. **This is the
highest-margin artefact on the plane and it is derived from one line of law.**

## Pattern 130 — The relying party in a MOSIP country, built on the half that is MIT (LATAM, APAC)

**Why it exists.** **Peru already issues its DNI as a verifiable credential** on
MOSIP eSignet + Inji, and Cambodia is deploying eSignet alone. **This is the only
place on Earth where a wallet-acceptance path can be tested end-to-end today —
which the EU, with the mandate, cannot do** (`§31.3`). ⚠️ Peru's stage is
genuinely unclear: sources say both "pilot, 500–1,000 registrations" and
"issuing via Peru Pass". **Confirm with RENIEC before scoping.**

**Repos.** `mosip/esignet` (**MPL-2.0**, 44★) — the OIDC front door you
integrate with, not modify; `mosip/inji-wallet` (**MIT**, 1,093 B) — forkable
and rebrandable; `openwallet-foundation/acapy-vc-authn-oidc` (Apache-2.0) to
land the credential behind the bank's existing OIDC IdP;
`openwallet-foundation/multipaz` (Apache-2.0, 305★) for credential handling.

**Wiring.**

1. Integrate with eSignet **over OIDC**. MPL-2.0 is **file-level** copyleft:
   calling the service triggers nothing. **Modifying MOSIP's own files and
   shipping them is the only part legal must clear** — so design the
   integration to require zero upstream edits, and say so in the proposal.
2. If a branded holder wallet is in scope, **fork `inji-wallet` (MIT)** rather
   than writing one. This is the exact inverse of the EU posture, where the
   wallet app is EUPL-1.2 and the server is Apache-2.0 (`§31.4`).
3. Put Pattern 128's predicate boundary in front of any agent.
4. Reuse before verify: where a national credential exists, the margin is in
   **orchestrating reuse and reconciling the existing record**, not in buying
   another liveness engine.

**Deliverable.** A tested relying-party path against a live national credential
— and the reference engagement the EMEA programmes cannot yet produce.

## Pattern 131 — The regulatory anchor memo, which replaces the countdown slide (EMEA, Global)

**Why it exists.** Nine secondary sources state the EUDI deadlines as
**2026-12-24** and **2027-12-24**. The primary text contains **no calendar
date**: Art 5a(1) says "**within 24 months of the date of entry into force of
the implementing acts**" and Art 5f(2) says "**no later than 36 months**" from
the same event, anchored on **two separate sets of acts** (Art 5a(23) and Art
5c(6)). The only date in Art 5a is **21 November 2024**, the deadline for the
Commission to *adopt* them (`§31.1`). **Pricing an engagement against a derived
date nobody has shown the arithmetic for is the risk this pattern removes.**

**Method — reusable on any regulated plane.**

1. **Grep the primary text for dates before quoting one.**
   `grep -o -E "[0-9]{1,2} [A-Z][a-z]+ 20[0-9]{2}" art-005-a.md | sort -u`
   returned exactly one line, and it was not a compliance deadline.
2. If the clause is **relative**, identify the anchor event, the instruments
   that create it, and their entry into force — then show the arithmetic.
3. Read primary law over **git transport**, not from the publisher.
   `eur-lex.europa.eu` is unreachable from this environment;
   `lexifina/european-union-law` (HEAD `cee7ccdd5d7f`) serves consolidated EU
   law over `raw.githubusercontent.com`, article by article, with the CELEX
   reference in its index. Record **bytes + `sha256`** per article:
   `art-005-a.md` 13,402 B `8a36a45bf5a4`, `art-005-f.md` 2,530 B
   `9bb1acf253b2`, `art-005-b.md` 2,806 B `220fdd8253de`.
4. **State the grade honestly:** *citable git mirror*, not the Official Journal.
   The digest proves integrity **from the mirror**.
5. Publish the memo with the derivation, the conflicting secondary dates, and
   the clause text — and let the client's counsel set the planning date.

**Deliverable.** A two-page anchor memo that replaces a countdown slide, plus
the per-article evidence table. 🔵 **The channel is the `legal` KB's pass-35
lesson applied: don't ask the publisher, ask git — and test the transport, not
the host.**

## Pattern 132 — The CIN discrepancy design: the Brazil pre-work that is not blocked on the Febraban agreement (LATAM)

**Why it exists.** The one thing known about Brazil's direction is the shape of
the integration under discussion: **banks checking customer data against the CIN
database at onboarding**, per Febraban's reported talks with the digital
government secretariat. 🔴 **There is no Bacen circular making CIN or gov.br an
account-opening standard, and gov.br private-company login access was
unconfirmed as of October 2026** (`§31.12`). So the compliance project cannot be
scoped — **but the hard engineering problem can, and it is needed whatever form
the agreement takes.**

**The problem.** When the CIN record and the bank's record disagree, what
happens? This is the question every data-matching onboarding integration fails
on, and it is independent of the legal instrument.

**Wiring.**

1. Build the **discrepancy taxonomy**: name variants and diacritics, name order,
   married/maiden names, address staleness, date-of-birth transposition, CPF–CIN
   linkage mismatch. Classify each as *auto-resolve*, *soft-block + evidence*,
   or *hard-block*.
2. Map the **gov.br assurance ladder (bronze / silver / gold)** onto risk-based
   CDD and publish a **tier-to-product matrix**: which products open at which
   level. Gold is reachable by reading the CIN QR in the gov.br app plus facial
   recognition — a government-defined assurance tier the bank gets for free.
3. Hold every comparison behind the **predicate boundary** of Pattern 128, so
   the matching service reports `name_match`, `dob_match`, `address_match` and
   never emits the underlying values to an agent.
4. Instrument the discrepancy rates from day one. **They are the input to the
   business case and nobody in the region has published them.**

**Deliverable.** A discrepancy taxonomy with resolution policy, the
tier-to-product matrix, and a matching service that emits booleans. ⚠️ **Do not
present the ~130M CIN figure as current: it is an end-2026 target, and the two
measured figures are 45M (February 2026) and 64M (September 2026).**

## Pattern 133 — The delegation map: the deliverable that replaces "we read the regulation" (EMEA, Global)

**Problem.** A client asks for a DORA or AI Act readiness assessment. The
instinct is to read the regulation. `T240` and `T241` show why that produces a
document with a hole in it: **ten of DORA's 64 articles delegate their content to
nine Commission acts, and no open corpus holds any of them.**

**Wire it up.**

1. **Pull the primary text.** `lexifina/european-union-law` over
   `raw.githubusercontent.com` (`T250`): `dora/README.md` is the article index,
   `dora/art-NNN.md` the articles — one file per article, 64 files, 193,375 B.
   No clone and no repo attachment needed.
2. **Detect delegation, with the widened instrument.** Per article, count
   `regulatory technical standards`, `implementing technical standards`,
   `delegated act`, `Power is delegated`, **and** `Annex`. 🔴 **Do not grep
   `Annex` alone — on DORA it returns 5 hits in 2 peripheral articles and
   certifies a false clean (`T241`).**
3. **Emit one row per delegating article**: article → delegation verb →
   the act that fills it → **that act's OJ number, version and date** → whether
   your corpus holds it (for DORA today: **0 of 9**).
4. **Mark every unfilled row `CONTENT NOT READ`.** Not "compliant", not
   "reviewed" — the honest status is that the obligation's text was not available.
5. **Ship the map as the deliverable**, with the article hashes so the client can
   prove which text you read (`art-015.md` = 2,939 B / `1b18c272c0bb`,
   `art-028.md` = 9,625 B / `44ea5a6e3e33`).

**Deliverable.** A 10-row delegation map for DORA with 9 rows marked unread, and
the one-line reason. ⚠️ **A readiness report that does not contain this table is
claiming to have read law it has not read.**

## Pattern 134 — The register of information, built on the only open rule set (EMEA)

**Problem.** DORA Art. 28(3) requires a maintained register of ICT contractual
arrangements, structured by the ESAs' template as **14 coded tables**
(`B_01.01`, `B_05.01`, …). Clients want a tool. `agents/top.md` this pass shows
the whole open tier is **two MIT repos at zero stars, both under six weeks old.**

**Wire it up.**

1. **Start from [`crayfisher92/dora-roi-toolkit`](https://github.com/crayfisher92/dora-roi-toolkit)** (MIT, pushed 2026-11-23).
   Its **69 validation rules** are the only open encoding of the register's
   validation logic this pass found. ⚠️ Its *programme* modules are marked
   experimental by the author — use the validation and export paths, not those.
2. **Layer [`jvch0512/dora-ict-register`](https://github.com/jvch0512/dora-ict-register)** (MIT) as the
   second pass: exit plans, audit-and-access rights, LEI validity, undeclared
   subcontractors, non-EEA data location, contract expiry. **It audits a register
   it does not create, so the two compose rather than compete.**
3. **Resolve LEIs against GLEIF, not against the client's spreadsheet.** Both
   tools check LEI *validity*; neither owns the authority.
4. **Put the agent on the exceptions, never on the submission.** The agent
   drafts explanations for failed rules and proposes field values; **a human
   files.** Same proposer/accepter boundary as Pattern 128.
5. **Do not fork `intuitem/ciso-assistant-community`** however well it ranks —
   AGPL-3.0 plus a proprietary commercial tier, scoped by directory (`T244`).

**Deliverable.** A register pipeline whose validation rules are traceable to an
MIT repo, plus a sponsorship line item for that repo. 📌 **`legal` pass 34's
adopt-versus-sponsor distinction: on this plane the answer is SPONSOR —
two maintainers at 0★ carry the whole open rule set.**

## Pattern 135 — The thirteen-day relying party (EMEA)

**Problem.** eIDAS2's Member State wallet duty binds **2026-12-24** and private
relying-party acceptance **2027-12-24** (`32.2`). A bank needs to accept wallet
credentials and has one year, not three.

**Wire it up.** All five implementations are Apache-2.0 and all were pushed within
the last two weeks (`agents/top.md`):

1. **JVM shop** → [`eu-digital-identity-wallet/eudi-lib-jvm-openid4vp-kt`](https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-openid4vp-kt) (37★), or
   [`su-engineering/eudiw-adapter`](https://github.com/su-engineering/eudiw-adapter) (Apache **verbatim and canonical**) for a
   self-hosted Java verifier that returns **minimised claims** over OpenID4VP + HAIP.
2. **Web/TypeScript shop** → [`eudi-verify/eudi-verify`](https://github.com/eudi-verify/eudi-verify) (web component,
   typed client SDK, React wrapper, Node handlers, OpenAPI).
3. **Kotlin reference** → [`a-sit-plus/wallet-relying-party`](https://github.com/a-sit-plus/wallet-relying-party) — ⚠️ **default branch
   `develop`**, OpenID4VP 1.0.
4. **Hold the predicate boundary of Pattern 128**: the verifier returns
   `identity_verified`, `age_over_18`, `credential_signature_valid` — booleans
   only. No biometric, OTP or demographic value enters an agent context. 🥇 **A
   predicate is not content**, which is also how Art. 5b(10) is satisfied.
5. **Record the licence state in the SBOM, not the badge.** Two of these five
   ship a degraded Apache file (`T243`): the grant is intact, **and a document
   citing "Apache-2.0 §4(c)" has no referent in the copy the EU ships.** Cite
   `apache.org` as the canonical text.

**Deliverable.** A verifier accepting wallet credentials behind a boolean API,
with the branch and licence facts written down. ⚠️ **Do not promise "certified":
the index position this KB carries is that no Member State had a certified wallet
as of 2026-11-30, and acceptance under Art. 5f attaches to certification, not
delivery.**

## Pattern 136 — The amendment watcher, which is the gap nobody has filled (Global)

**Problem.** `32.5` measures it: `regulatory technical standards tracking` = **1
repo**, `delegated act tracking` = **4**, and the fifth consecutive industry
confirms that **nothing watches the instrument that carries your obligation.**
Every tool detects or validates a *current* state.

**Wire it up** — this is a build, not an adoption, and it is small:

1. **Pin what you relied on.** For each obligation, store the delegating article
   **and the delegated act's identifier, version and date** — Pattern 133's map
   is the input. A status with no `as_of` is `legal` `3036-R1`'s trap.
2. **Watch the second level, not the first.** DORA 2022/2554 has not changed
   since 2023-01-16; **its nine RTS are what move**, and eIDAS2's five
   implementing acts were amended in 2026 (`32.2`). Watching the regulation finds
   nothing; watching the delegated acts finds everything.
3. **Where the source is reachable, diff it; where it is not, say so.** EUR-Lex,
   EBA and ESMA are policy-blocked from this environment in **both** `curl` and
   `WebFetch` (`T246`), and the open corpus holds **zero** delegated acts
   (`T240`). ⇒ **The watcher's honest output today is a list of instruments it
   cannot see.** Publish that list; it is the finding.
4. **Notify the artefact, not the inbox.** When a delegated act moves, the thing
   that must change is the register, the assessment or the control — so the
   watcher writes to the deliverable's issue tracker, not to a digest nobody reads.
5. **Switch it on.** `legal` pass 36's gate was that the only corpus with change
   detectors has them *"built and tested, but not switched on yet."* **The loop
   fails for want of being enabled, not for want of code.**

**Deliverable.** A pinned obligation→act→version table, a watcher over the
delegated layer, and an explicit unwatchable list. 🥇 **This is the only pattern
in this file with no competitor in open source, in any of five industries.**

## Pattern 137 — The agentic-payments mandate on a LATAM rail (LATAM)

**Problem.** The region's rail is Pix, not a card, and an autonomous agent needs
a **scoped, capped, revocable mandate** rather than a bearer credential. Brazil's
Open Finance has payment initiation and **Pix Automático** is a recurring
standing authorisation that every participant must support.

**Wire it up.**

1. **Read the region's index first** — `mswitach/awesome-agentic-commerce-latam`
   (MIT, © 2026 CodeSpar; **19,757 B README, 16 distinct repo links**). ⚠️ **Not
   a link: `search/repositories` cannot see this repo (`T245`), though
   `ls-remote` and `raw` both serve it.** ⚠️ **And it is partly
   self-referential — several listed repos belong to its own author — so treat it
   as a map, not a ranking (`3032-G6`).**
2. **Take the rails layer from [`codespar/mcp-dev-latam`](https://github.com/codespar/mcp-dev-latam)** (MIT, 279★,
   pushed 2026-11-13): MCP servers for **Pix, NF-e, banking and fiscal across
   Brazil, Mexico, Argentina, Colombia, Chile and Peru**. This is the most
   substantial permissive LATAM agent-rails repo this pass verified.
3. **Keep the layering straight**, as the index itself insists: the **commerce
   layer** (ACP, UCP, AP2) is where an agent discovers and checks out; the
   **rails** (Pix, cards, stablecoins, x402) move money. Any protocol plugs into
   any rail. **Choose the rail from the corridor, not from the protocol.**
4. **Make Pix Automático the mandate primitive.** It is structurally what an
   agent mandate needs — signed, capped, revocable, recurring — and it is already
   live and mandatory for participants. **Do not invent a mandate format when the
   rail ships one.**
5. **Emit the fiscal document.** A purchase in Brazil legally needs an NF-e; the
   MCP servers above cover it. **An agent that pays and does not invoice has not
   completed the transaction.**

**Deliverable.** An agent that initiates a capped recurring Pix under a signed
mandate and emits the fiscal document, with the mandate's scope auditable.
⚠️ **Belvo's Open Finance MCP layer is commercial, not open source** — name it as
a buy option, never as a fork.

## Pattern 138 — The N-MFP reserve-evidence pipeline, which only the US makes possible (North America)

**Why here and nowhere else.** The US is the only one of eight censused
jurisdictions where reserve evidence exists as a **structured public filing**
rather than a PDF addressed to a regulator (`33.3`). Circle's reserves sit in a
registered money-market fund, so they surface in **SEC Form N-MFP**.

**Wiring.**

1. **Ingest.** Fork [`ranajahanzaib/genius-act-stablecoin-attestation-reconciler`](https://github.com/ranajahanzaib/genius-act-stablecoin-attestation-reconciler)
   (**MIT**, 3★, pushed 2026-12-11). Its N-MFP adapter already discovers and
   parses **Circle Reserve Fund series `S000077205`, registrant CIK
   `0000844779`**, and stores **hash-addressed immutable source artefacts** with
   manifests. Keep that storage model — it is the audit trail.
2. **Arithmetic.** Keep its `Money` type (signed ten-thousandths in `i128`).
   **Do not substitute a float.** A reserve shortfall measured in floats is not
   evidence.
3. **Settle against the ledger.** Reconcile fund holdings to issued supply using
   [`apache/fineract`](https://github.com/apache/fineract) (**Apache-2.0**,
   2,719★) as the account/ledger surface, and on-chain supply read from
   [`circlefin/stablecoin-evm`](https://github.com/circlefin/stablecoin-evm)
   (**Apache-2.0 canonical**, 815★) — the real USDC contract suite, so `totalSupply`
   semantics come from the issuer's own code rather than a block explorer.
4. **Build the four missing subsystems.** The repo states plainly that
   **Circle/Tether report extraction, blockchain indexing, regulatory
   evaluation and report generation are NOT implemented.** Those four are the
   engagement; the skeleton is free.
5. **Agent boundary.** Put the LLM on *report extraction* and *applicability*
   only. The comparison itself must stay deterministic and must be able to
   return `NOT_COMPARABLE`.

**What you sell.** A two-business-day redemption attestation that survives an
examiner asking "as of when, and against which scope?" — the OCC cap and the
FDIC rule (approved 2026-12-10, effective **2027-01-18**) both bite on that
number.

## Pattern 139 — The dual-SLA redemption engine (EMEA)

**The requirement nobody has built, and it is an architecture problem, not a
compliance document.** The same sterling token owes **24 hours** (BoE systemic
regime) or **end of the next business day** (FCA regime) depending on whether HM
Treasury has recognised it as systemic — **a decision taken after issuance**
(`33.3`). The issuer cannot know its own SLA at build time.

**Wiring.**

1. **Build for the stricter number and prove the looser one.** One redemption
   queue with a **24-hour** internal deadline, emitting evidence against both
   clocks so the same engine satisfies either designation without a migration.
2. **Start the clock correctly.** The FCA adjusted timelines so **KYC completes
   before the redemption period begins** — so the engine needs two timestamps
   (`request_received`, `cdd_complete`) and must report against the second. Most
   implementations will have one and be wrong.
3. **Evidence the trust.** Both regimes impose a **statutory trust** over
   backing assets (FCA PS26/10; BoE confirmed). Per-request segregation
   evidence, not a month-end reconciliation.
4. **Model the backing split as arithmetic.** BoE: **30% unremunerated
   central-bank deposits** (reduced from 40%), **70% short-term gilts**, plus a
   temporary **£40bn per-coin issuance guardrail**. That is a deterministic
   liquidity model — build it as a constraint solver, not a dashboard.
5. **Substrate.** [`besu-eth/besu`](https://github.com/besu-eth/besu)
   (**Apache-2.0 canonical**, 1,875★) for a permissioned issuance chain — note
   this has **moved out of the `hyperledger` org**.

🔴 **Do not reuse `AAH20/mica-stablecoin-reserve-auditor` without a licence
review**: its Apache-2.0 is modified in **§8**, re-admitting **consequential
damages** (`T259`). For a MiCA engagement that is the exposure category that
matters.

## Pattern 140 — The attestation wrapper over an MIT prover, sold where the licences already exist (APAC)

**Why Hong Kong.** It is the only jurisdiction on the plane with **licences
actually granted** (two entities, HKMA, 2026-04-10) **and** a published
**independent attestation and audit** duty on reserve assets. The buyer is
named.

**Wiring.**

1. **Take the prover as given.** [`binance/zkmerkle-proof-of-solvency`](https://github.com/binance/zkmerkle-proof-of-solvency)
   (**MIT**, 1,064 B licence, 204★, pushed 2026-11-23) is a complete zk-SNARK
   solvency prover. **Do not reimplement it** — the cryptographic half of this
   duty is finished and permissive.
2. **Alternative prover** if Halo2/Solidity verification fits better:
   [`summa-dev/summa-solvency`](https://github.com/summa-dev/summa-solvency)
   (**MIT file**, badge says Apache-2.0 — cite the file, not the badge).
3. **Build the wrapper, which is the whole deliverable.** Map prover output onto
   an **attestation an auditor will sign**: reserve asset classes per Schedule 2,
   segregation from issuer assets, per-stablecoin-type management, and the
   as-of-date discipline from Pattern 138.
4. **Honour the standard, not a number.** HK redemption is *"as soon as
   practicable"*, so the engine must evidence **promptness** rather than hit a
   deadline — a materially different report. Singapore's number **does not exist
   yet** (MAS consultation closed 2026-10-16, `3033-G4`), so do not hard-code
   one; make it configuration.
5. **Reserve currency constraint.** MAS's proposal requires reserves in the
   **peg currency** — model currency-of-peg as a first-class field, because the
   HK/SG split will force it.

⚠️ **`www.hkma.gov.hk` is policy-blocked from this session** (`3033-G5`), so the
guideline's paragraph numbers and attestation cadence are **unmeasured**. Read
the guideline before quoting a frequency to a client.

## Pattern 141 — The Res. 521 FX-classification layer, which is the only live stablecoin duty in the region (LATAM)

🔴 **Start by not selling the wrong thing.** Brazil's Resolutions 517/519/520/521
impose **no issuer reserve duty, no redemption deadline and no attestation
obligation** (`33.3`). **Selling a reserve-attestation dossier into Brazil sells
a compliance Brazilian law does not require** — the same error `legal` pass 37
caught when an EU Annex III dossier was aimed at a private law firm.

**What is actually due.** Res. 521 treats international payments, **fiat-pegged
stablecoins** and **self-custody transfers** as **foreign-exchange operations**;
detailed virtual-asset FX **reporting began May 2026**; **self-custody wallet
holders must be identified**. Res. 520 (effective **2026-02-02**) adds
governance, risk, cybersecurity, customer protection and **asset segregation**.

**Wiring.**

1. **Classifier.** Decide per transfer whether it is an FX operation under Res.
   521. This is the agent-shaped component: the inputs are counterparty,
   corridor, instrument and custody model, and the rule is prose.
2. **Counterparty identification.** Attach identity to self-custody
   counterparties — reuse the identity-plane substrate from pass 31 rather than
   rebuilding it.
3. **Reporting.** Emit the detailed FX report. Treat the schema as versioned
   external input; `www.bcb.gov.br` is **policy-blocked from here**
   (`3033-G1`), so the normative text must be read on the client side.
4. **Segregation evidence** under Res. 520, which *is* reusable from Pattern
   138's trail.
5. 🔴 **Do not build on [`solanabr/solana-stablecoin-standard`](https://github.com/solanabr/solana-stablecoin-standard)**
   (**MIT**, 10★) — it is the only LATAM-origin artefact on the plane and it is
   **ARCHIVED** since 2026-03-23.

**Why the region is worth it anyway.** Stablecoins are **>60% of Argentina's
crypto volume**; **Bitso settled ~10% of US-Mexico remittances** on stablecoin
rails in 2024; Mexico is the largest single remittance corridor on earth
(USD 61.8bn in 2025). **The highest utilisation on earth, with one archived MIT
repo on the duty.**

## Pattern 142 — The licence-recipe audit, which this KB needed for five passes (Global)

**The problem.** Pass 28 recorded that this KB's fingerprint column *"reproduces
under none of ~90 recipe/digest combinations despite exact byte matches"* and the
defect stayed open for five passes. **The cause is that two recipes are in use
under one published name** (`T251`).

**The recipe, executable. Run it; do not reimplement it.**

```
# 1. canonical Apache slice: strip \r, cut TERMS AND CONDITIONS -> END OF ...,
#    EXCLUDING the 27-byte marker
# 2. two fingerprints of that slice, because this KB uses BOTH:
#      plain      : sha256(slice)[:12]                  -> Apache constants
#      stripped   : sha256(re.sub(r'\s+','',slice))[:12] -> the MIT column
# 3. collapsed variant: ' '.join(slice.split()) then the same two
```

| Normalisation | Bytes | Plain `sha256` | Strip-all-whitespace |
|---|---:|---|---|
| Apache canonical | **9,984** | **`2fe6060f4405`** ✅ constant | `c3268f7aaefe` |
| Apache collapsed | **9,028** | **`efc42672d5e2`** ✅ constant | `c3268f7aaefe` |
| MIT (`sbom-tool/sbom-tools`) | 1,067 raw | `b94d24cbb394` | **`9765b95d7725`** ✅ constant |

**Decision rule.** Canonical match -> *Apache-2.0 canonical*. Canonical fails but
collapsed matches -> *verbatim grant, non-canonical wrapping* (**not** a modified
licence). Both fail -> **word-diff against `apache.org` primary** and name the
clause. That last step is what located the §8 alteration in `T259`, and it is
the only step that distinguishes a re-wrapped licence from an altered one.

📌 **Verified 4 of 4 this pass** across raw sizes 11,357 / 11,358 / 11,476 B.
**Two files of identical 11,357 B length gave different strip-hashes while both
normalised to the canonical constant** — the Appendix differs, the operative
terms do not. **Byte-length is not a licence test, in either direction.**

## Pattern 143 — The two-channel repository verification harness, replacing an instruction that does not work (Global)

**Why.** This KB's operating instructions say to verify repository URLs with
`curl -sI`. **Measured this pass: HTTP 403 on 33 of 33 repositories**, including
`apache/fineract` and `hyperledger/fabric` (`T256`). The channel carries **zero
bits**: treat 403 as failure and you discard every real repo; treat "not 404" as
success and you accept every invented one.

**The harness.**

| Channel | Use it for | Measured this pass |
|---|---|---|
| **`git ls-remote https://github.com/<slug>`** | existence | **32 LIVE / 1 DEAD** — discriminates |
| **`raw.githubusercontent.com/<slug>/<branch>/<file>`** | licence **content**, 8 spellings x 2 branches | served every licence that exists |
| **`search/repositories` with `repo:<slug>`** | stars, push date, archived flag | ⚠️ **missed 4 of 12** live hand-named repos |
| `curl -sI https://github.com/<slug>` | **nothing** | 🔴 403 x 33 |

**Four verification states, and the fourth is the dangerous one.**

1. `ls-remote` LIVE + search visible -> **exists**
2. `ls-remote` DEAD + search 422 -> **does not exist** (e.g. `poloniex/tools-go-merkle-verify`)
3. `ls-remote` LIVE + search 422 -> **exists but is invisible to search**
   (`OpenBB-finance/OpenBB`, `hyperledger/besu`) — and `ls-remote` **follows
   rename redirects**, so this state often means **MOVED**
4. search visible + no licence file served -> **exists, no grant** (46.7% of
   this plane)

🥇🥇 **The methodological warning that belongs in every census:** all 60 repos in
this pass's census came **from** `search/repositories`, so 60 of 60 are
search-visible **by construction**. **A search-built census cannot measure its
own blind spot** — it is only findable by naming repos from outside the sampling
frame. Always report a census share as *"of the search-visible population"*.

**Invented controls are mandatory.** Three nonsense phrases
(`"frobnicated reserve attestation"`, `"quantumreserve parlay"`,
`"zxqvw stablecoin"`) returned **0/0/0**, which is what licenses the plane's real
zeros — above all `"redemption at par"` **= 0 repositories** (`T260`).

## Pattern 144 — The applicability engine: one reconciliation core, four regional adapters (Global)

**The law this pass measured.** One regulatory concept produces **four
different deliverables**, because the duty's **FORM** differs by region, not just
its deadline (`33.2`, `intel/market.md`):

| Region | The duty IS | Adapter |
|---|---|---|
| **North America** | a **number** (2 business days) + a **structured SEC filing** | N-MFP ingestion (Pattern 138) |
| **EMEA** | a **standard**, split by post-issuance systemic designation | dual-SLA engine (Pattern 139) |
| **APAC** | a **standard** + an **independent attestation** duty | attestation wrapper (Pattern 140) |
| **LATAM** | **no issuer duty** — an **FX perimeter** | FX classifier (Pattern 141) |

⇒ 🔴 **A "global stablecoin compliance product" is not a product.** Sell the
**reconciliation core** — the part a client cannot buy — and one adapter per
engagement.

**The core's three invariants**, taken from the only open artefact that gets
them right:

1. **No financial conclusion without reconciliation.** Scopes and as-of dates
   must match or the answer is `NOT_COMPARABLE`.
2. **No regulatory finding without applicability.** Whether a rule binds a token
   depends on designations made **after** issuance (HM Treasury systemic
   recognition; EBA significance — USDC designated the EU's first significant
   EMT on 2026-10-14, dual supervision from 2026-11-12). **The applicability
   check is a first-class component, not a config flag.**
3. **No finding without evidence.** Hash-addressed immutable sources; honest
   empty states (`NOT_CONFIGURED`) instead of placeholder figures.

🥇 **Why this is a build and not a fork.** The attestation layer's entire open
supply is **four permissive repos with five stars between them**, against
**1,701** on the cryptographic layer beside it — **at the same permissive share
(50% vs 56%)**. The licence is not the obstacle and the code is not the
obstacle. **Nobody has integrated it**, in any region, and **no open-source
agentic reserve-monitoring project exists at all** (`33.12`).

## Pattern 145 — The defensible reasons pipeline: the duty as the deliverable (North America)

**Duty:** ECOA / Regulation B **12 CFR 1002.9** — give the applicant the
**principal reasons** for a denial, within **30 days**, no size exemption, in
force **fifty years**.

**Why this is a pattern and not a model project.** The measured supply for this
duty is **three solo repos with two stars between them** (`34.2`), while the
export duty next door has 4,132. The artefact-vs-judgment law (`34.1`) says why:
**a duty discharged by a defensible decision cannot be bought, so it must be
assembled.** The engagement is organisational, and the code is the skeleton.

**Wiring, concretely:**

1. **Start from** https://github.com/subhasishgoswami02/regulated-credit-decision-sandbox
   (**MIT**, 387 LOC). Take its four design decisions wholesale, because they
   are the duty's actual shape: reason codes as **versioned YAML**
   (`policy/adverse_action_codes.yaml`, `AA01`–`AA08`); a **content-hashed
   policy version** on every decision; an **append-only** `audit_log.jsonl`; and
   an explicit **`REVIEW`** outcome distinct from approve/decline.
2. **Attach it to the decision events of** https://github.com/apache/fineract
   (Apache-2.0) so the reason record is produced by the same transaction that
   produces the decision — never reconstructed afterwards. A reason assembled
   later is a narrative, not a record.
3. **Generate the notice** with https://github.com/mehtavishwa30/adverse-action-notice-copilot
   (**MIT**, 3,363 LOC) — **with the model outside the decision path.** It
   renders the notice from the stored reason codes; it does not choose them.
   This is `Pattern 10`'s discipline applied to the explanation duty.
4. **Do not** reach for https://github.com/rogelioamancisidor/reject_inference
   (**GPL-3.0**) for this: reject inference is a *modelling technique* and the
   licence is copyleft.

**Written refusals** — state these in the SOW, because they are what the
regulator asks about:

- the notice **will not** say "did not meet internal standards" or "scored below
  threshold"; secondary sources agree Reg B rejects both.
- 🔴 **Open conflict, do not resolve it silently: whether Reg B caps the reasons
  at FOUR is unsettled** (one source says yes, another says the four-item cap is
  **FCRA** score disclosure and Reg B sets no number). The sandbox implements the
  **four-cap** reading. **Make the cap a configuration value, flag it to
  counsel, and record which reading the client chose** (`34.15`, `3034-G2`).
- the CFPB **withdrew its AI adverse-action circulars in May 2025** and the duty
  in the regulation is unchanged. **Do not let a client treat the withdrawal as
  relief**; a **$2.5 m Massachusetts settlement** over non-specific notices is
  the reported counter-example.

## Pattern 146 — The Article 15(1)(h) explanation artefact, for a score that "determines preponderantly" (EMEA)

**Duty:** GDPR **art. 15(1)(h)**, made operative by *Dun & Bradstreet Austria*
(**C-203/22**, Feb 2025) — art. 22(3) itself contains no explanation right. And
*SCHUFA* (**C-634/21**, Dec 2023) puts the **credit reference agency** in scope
where its score **determines preponderantly** the lender's decision.

**Why it is open:** the only repository on Earth named for this right,
https://github.com/abhis-s/xai-eu-right-to-explanation (Apache-2.0, pushed
2026-12-07), is an **unfilled template** (`34.5`). The tier is empty and the
duty is eight years old.

**Wiring:**

1. **Scope test first, in code, not in prose.** *SCHUFA*'s trigger is
   *preponderant determination*. Implement it as a measured statistic over
   historical decisions — the rate at which the score's recommendation equals
   the final decision. **A CRA that cannot produce this number cannot know
   whether it is in scope.** This is the reusable core; everything else is
   presentation.
2. **Explanation store** on https://github.com/ethyca/fides (Apache-2.0, 484★):
   it already models data subjects, requests and fulfilment. Add the explanation
   as a first-class request type beside access and erasure.
3. **Deliver the explanation as an artefact, because artefacts are what the
   format tier proves get built** (`34.1`): a per-decision, per-person document
   with the factors, their direction, the policy version and the contest route.
4. **Authorisation** via https://github.com/ory/keto (Apache-2.0) so a CRA can
   serve an explanation to the data subject without exposing the lender's file.

**Written refusals:**

- **not** an XAI dashboard. SHAP values for a model are not an explanation owed
  to a person; the artefact is addressed to the applicant and must stand alone.
- 🔴 **do not cite the explanation right to *SCHUFA***. Sources that do are the
  least reliable; cite **C-203/22** and **art. 15(1)(h)** (`34.15`).
- ⚠️ **the Annex III high-risk clock moved.** Reported: **Regulation (EU)
  2026/1744** pushes the AI Act's high-risk obligations — expressly including
  **credit scoring** — to **2027-12-02**. **Sell art. 15(1)(h) (in force now),
  not AI Act readiness (in force 2027).** All secondary: `eur-lex` and `curia`
  are unreachable here (`34.12`).

## Pattern 147 — The two-rulebook consent reconciler (APAC)

**Problem, measured:** in India the **same financial data** can move under the
RBI's **Account Aggregator** framework or under the **DPDP consent-manager**
regime (reported effective **2026-11-13**, user right under s. 6(7) from **May
2027**), with **two regulators and no settled answer** on whether an AA *is* a
consent manager (`34.15`). Commentators flag the arbitrage openly. Australia's
CDR has the opposite problem: a working regime whose own regulator is reported
to say **screen scraping "can still be easier" than complying**.

**Wiring:**

1. **One consent ledger, two adapters.** Model consent once —
   purpose, scope, expiry, revocation — then adapt outward. Reuse
   https://github.com/ory/keto (Apache-2.0) for the decision layer, and the
   MCP-shaped rails for retrieval: https://github.com/brunopedrazza/pluggy-mcp-server
   (MIT) is the closest working reference for *"regulated rail behind an agent
   tool"*, even though it is LATAM.
2. **Make the compliant path cheaper than scraping.** That is the entire
   Australian opportunity and it is a latency-and-DX problem, not a legal one:
   cache product data, pre-warm consent, and measure time-to-first-byte against
   the scraper the client is replacing.
3. **Record which rulebook each flow ran under, per request.** When the
   AA/consent-manager question is settled, the client needs to re-label history,
   not rebuild it.

**Written refusals:**

- **do not** promise an Indian portability *right*. 🔴 **The DPDP Act contains no
  express data-portability right** — the Schedule 1 Part B illustrations are an
  analogue, not a right. Sell the **rails**, not the right.
- **do not** assume CDR scope is growing. The 2025 reform **removed** niche
  products and cut retention from **7 years to 2**, while adding BNPL.
- ⚠️ **two dates are unverified**: the CDR non-bank phase-in
  (**2026-11-09**) and whether it commenced (`34.15`).

## Pattern 148 — The portability layer that outlives its own mandate (Global)

🔴 **The lesson first, because it is expensive: both great financial-portability
mandates collapsed inside fourteen months.** US **§1033 is enjoined**
(*Forcht Bank v. CFPB*, stay 2025-10-29; replacement at OIRA since 2026-08-06;
nothing in the Federal Register). EU **FiDA is being withdrawn** (announced
2026-11-04). **A 2025 engagement built on either is now building against
nothing** (`34.4`).

**The pattern: build against the GENERIC right, adapt to the sectoral one.**
This is why the permissive supply is cross-industry (`34.1`) — the code that
survived was written against GDPR art. 20, not against a financial mandate.

**Wiring:**

1. **Core:** https://github.com/dtinit/data-transfer-project (**Apache-2.0**,
   3,624★, pushed 2026-12-08) for transport and adapters. Write the *financial*
   adapter; inherit the rest.
2. **Request lifecycle:** https://github.com/ethyca/fides (**Apache-2.0**, 484★).
   🔴 **Not `ethyca/fidesops`**, which the census ranks first and which has been
   **dead since 2022-11-30** (`34.10`).
3. **Reference implementation of a duty done properly:**
   https://github.com/ministryofjustice/hmpps-subject-access-request-api and
   https://github.com/ministryofjustice/hmpps-subject-access-request-worker
   (**MIT**, pushed 2026-12-08 / **2026-12-11**). A national government's own
   SAR service, split API/worker — **read it before designing yours.**
4. **Retrofit path for an existing product:**
   https://github.com/jeffersongoncalves/laravel-gdpr-dsar (**MIT**) or
   https://github.com/harrytyp/elabftw-gdpr (**MIT**) — both are the realistic
   "bolt art. 20 onto what we already ship" shape.
5. 🔴 **Keep the open-banking layer at arm's length.**
   https://github.com/OpenBankProject/OBP-API and
   https://github.com/adorsys/open-banking-gateway are **AGPL-3.0**. Permissive
   alternatives exist but are an order of magnitude smaller
   (`kaihv/open-banking-chile`, MIT, 235★).

**Written refusals:**

- **do not** write "FiDA is repealed." The withdrawal is **not final** —
  Parliament and Council must be heard, then OJ publication (`3034-G7`).
- **do not** quote a §1033 compliance date. The content of the replacement is
  **unknown** (`3034-G6`).
- **do** say which right each deliverable is built against, in writing. On this
  plane that sentence is the difference between an asset and a write-off.

## Pattern 149 — The Brazilian destination desk: the only regime that ports the obligation (LATAM)

🥇 **Measured distinction: every other regime moves DATA so the customer can
shop. Brazil moves the LOAN.** Credit portability for unsecured personal loans
went live **2026-02-02** with **27 institutions** (reported rule: **Resolução
Conjunta nº 15/2025**), against **20–25 days** for the same move outside Open
Finance.

**Where the money is: the request is made in the app of the *destination*
institution.** Whoever owns that journey wins the loan. That is the engagement.

**Wiring:**

1. **Rails:** https://github.com/brunovicco/openfinance-br-mcp (**MIT**) or
   https://github.com/brunopedrazza/pluggy-mcp-server (**MIT**) for consented
   retrieval; https://github.com/zdzcode-projects/ZDZCode.OpenFinanceBrasil.Domain
   (**MIT**, stale 2023 — treat as a schema reference, not a dependency) for the
   domain model.
2. **Eligibility and margin:** the *consignado* phase requires integration with
   **Serpro and Dataprev** to check the eligible payroll margin. ⚠️ Reported
   public launch **November 2026, unverified** (`34.15`). **Build the margin
   check as a pluggable oracle** so the integration can land late without
   reshaping the product.
3. **The cancellation window is a product feature, not a footnote:**
   cancellation is possible **only before settlement begins**. Model the state
   machine around that boundary and show it to the customer.
4. 🔴 **Do not depend on** https://github.com/pluggyai/meu-pluggy (237★) — **no
   licence file at 10 spellings.** Use the licensed MCP servers above.

**Written refusals:**

- **do not** sell a human-review guarantee in Brazil on the strength of LGPD
  art. 20. **"By a natural person" was vetoed and the veto was upheld
  2019-10-02** — review may lawfully be done by another machine. The veto's
  stated reasons were startup business models and **credit risk analysis**
  itself (`market.md`, LATAM).
- **Mexico is the opposite sale.** **Ley Fintech art. 76** (2018) mandates
  standardised APIs; only **open-data** rules exist (CNBV 2020) plus four
  aggregated-data APIs (Banxico 2021–22); **the transactional rules are more
  than six years past their statutory deadline and an *amparo* was filed in
  January 2026** against CNBV, Banxico and SHCP over the omission. **Build
  against art. 76's categories to own the reference implementation — and price
  the regulatory risk explicitly, because the duty's content is in court.**

## Pattern 150 — The dependency inventory that knows the four ways it is wrong (Global)

**The demand side, from the industry's own survey** (FINOS / LF Research, sixth
edition, ~2026-12-08, **215 qualified responses**, secondary because
`finos.org` is unreachable here): 🥇 **35 % of respondents spend more than half
their engineering capacity maintaining or patching open-source dependencies.**
**That is a managed-maintenance offer, and it is not an AI engagement.**

**The supply side: this pass measured four distinct ways an automated inventory
is wrong, all on one plane in one hour.** Build the auditor so it detects each:

| Failure | Detector | Evidence |
| --- | --- | --- |
| **The empty repository** — licence, liveness, freshness and name all real, **no content** | README still has `[`-bracketed placeholders; notebooks have **zero outputs**; **no file mentions the duty the repo is named after** | `34.5` — `abhis-s/xai-eu-right-to-explanation`, Apache-2.0, 5 days old |
| **GPL-3.0 reported as AGPL-3.0** | classify on the **title block**, not substring presence; corroborate with bytes (**GPL 35,149 B** vs **AGPL 34,520/34,523 B**) | `34.6` — **GPL-3.0 §13 contains "GNU Affero General Public License"** |
| **The licence by reference** | gate any licence file **under ~400 bytes** for human reading | `34.7` — a **165-byte** `LICENSE.md` that is a hyperlink |
| **The dead repo ranked above its live successor** | treat **push date** as a finding, not metadata; resolve renames | `34.10` — `fidesops` (2022) returned, `fides` (2026) absent |

**Wiring:** run the four detectors over the client's SBOM; join to
`git ls-remote --exit-code` for liveness (**never `curl -sI`** — it returns
`200 Connection Established` for repositories that do not exist, `34.8`) and to
`raw.githubusercontent.com` over **10 filename spellings × the measured default
branch** (`main`, `master`, `develop` **and** `dev` all occurred here). Ship the
**function and the identity measured under**, never a bare byte count — the same
licence measured 34,520 B and 34,523 B in two repositories this hour.

**Written refusals:**

- **do not** report a licence from GitHub's badge alone; and **do not** report
  `NOASSERTION` as "unlicensed". It is the **absence of a signal** and hides both
  the best cases (dual MIT/Apache) and the worst (BSL, CC, a hyperlink).
- **do not** promise execution-based verification from this environment:
  **running cloned code is refused by this session's safety classifier**
  (`3034-G2`). The auditor above is deliberately **static** for that reason.

## Pass 35 (2026-12-13) — recipes on the account-switching / open-banking-access plane

Every repo named below was verified alive this pass with
`git ls-remote --exit-code` and its licence read from the cloned file. **`curl -sI`
was not used and must not be: it returns an identical `200 Connection
Established` for a real and an invented handle** (`trends.md` `35.8`). Licence
rule unchanged: where a recipe must ship inside a closed deliverable, every
component is **MIT / Apache-2.0 / BSD / MIT-0**.

### Recipe `P35-1` — CDR data-holder conformance harness with an agentic defect triage (APAC / Australia)

**The one place on this plane you can build the whole thing from MIT code
before the client's API exists.**

| Layer | Component | Licence |
|---|---|---|
| Data holder under test | `ConsumerDataRight/mock-data-holder` | MIT |
| Consuming client | `ConsumerDataRight/mock-data-recipient` | MIT |
| Trust / registry | `ConsumerDataRight/mock-register` | MIT |
| Identity (FAPI 1.0 Advanced) | `ConsumerDataRight/authorisation-server` | MIT |
| Test corpus | `ConsumerDataStandardsAustralia/standards-testing` | MIT |
| Schema of record | `ConsumerDataStandardsAustralia/standards` | NOASSERTION (reference) |
| Agent layer | `noskillish/bankmcp` as the read-only MCP surface | MIT |

**Wiring.** 1) Stand up `mock-register`, then `mock-data-holder` and
`authorisation-server` registered against it; 2) drive it with
`mock-data-recipient` so both sides of the consent handshake are yours;
3) load the `standards-testing` case definitions as the expected-results corpus;
4) point `bankmcp` at the mock holder — **the agent now reads a CDR-shaped
account over MCP with no live bank and no real customer data**; 5) the agent's
job is **defect triage**: for each failing case definition, read the holder's
response, classify the deviation against the `standards` schema, and emit a
conformance-report entry. 🎯 **Deliverable is a conformance result, not a demo** —
which is the one financial-AI engagement whose value needs no narrative
(`trends.md` `35.13`).

### Recipe `P35-2` — PSD2/XS2A multi-bank connector with a permissive-only path (EMEA)

**Built specifically to avoid the plane's AGPL head.** `OpenBankProject/OBP-API`
(1,744 ★) and `adorsys/xs2a` (154 ★) are the natural choices and are
**AGPL-3.0**; this recipe reaches the same capability under permissive terms.

| Layer | Component | Licence |
|---|---|---|
| Bank-difference absorption (UK) | `finlabsuk/open-banking-connector` | **MIT** |
| NextGenPSD2 client (EU) | `petafuel/styx` | **Apache-2.0** |
| XS2A connector reference | `adorsys/xs2a-connector-examples` | **Apache-2.0** |
| eIDAS request signing | `enablebanking/open_banking_eidas_broker` | **Apache-2.0** |
| JWS for OB message integrity | `TBCBank/TBC.OpenBanking.Jws` | **MIT** |
| Conformance oracle | `OpenBankingUK/conformance-suite` | **MIT** |
| Spec of record | `OpenBankingUK/read-write-api-specs` | 🔴 **none — reference only** |

**Wiring.** `styx` or `open-banking-connector` holds the per-ASPSP quirks;
`open_banking_eidas_broker` signs with the QWAC/QSEAL so the call is admissible;
`TBC.OpenBanking.Jws` covers detached-signature verification; every build runs
`conformance-suite` in CI as the gate. ⚠️ **Read `read-write-api-specs` and
`External_Internal_CodeSets` as documentation only — they carry no grant
(`35.3`).** 🔴 **Scope note: PSD3/PSR final texts were agreed 2026-04-23 and the
Parliament's indicative final vote is 2026-12-14, one day after this pass, with
applicability H2 2027 – Q2 2028. Build against PSD2 today and treat PSD3 as a
migration, not a target** (`3035-G3`).

### Recipe `P35-3` — Brazil Open Finance change-detection layer (LATAM)

🎯 **Targets the largest measured waste on the plane: a Zetta study reported via
Exame found 61.5 % of Open Finance API queries return data that has not
changed**, against ~800 participating institutions and >8 billion API calls a
week (`intel/market.md` LATAM). **This is not an AI problem — it is caching,
change detection and event notification — and that is exactly why it sells.**

| Layer | Component | Licence |
|---|---|---|
| Auth flows (Brazil profile) | `aws-samples/openbanking-brazilian-auth-samples` | **MIT-0** |
| Auth server | `ranierimazili/o2b2-auth-server` | **MIT** |
| Public-data extraction | `knuppe/openbankingbr` | **MIT** |
| Reference architecture | `aws-samples/openbanking-brazilian-reference-architecture` | **MIT-0** |
| Agent surface | `douglac/banco-mcp` (Itaú, Bradesco, Santander, Nubank, Inter, BB, Caixa, C6) | **MIT** |
| Ledger for the deltas | `formancehq/ledger` | (already in this KB) |

**Wiring.** 1) `openbanking-brazilian-auth-samples` + `o2b2-auth-server` for the
Brazil-profile consent and mTLS handshake; 2) hash each resource response and
store `(consent_id, resource, sha256, fetched_at)`; 3) **serve from cache and
re-fetch only on a changed hash — the 61.5 % figure is your baseline saving and
your success metric**; 4) write only the *deltas* into `formancehq/ledger`;
5) `banco-mcp` gives the agent a multi-bank read surface over the cache, not
over the bank. 🔴 **Do NOT build on `OpenBanking-Brasil/*`: 13 repos, 483 stars,
and `conformance` alone is 2,037 files — all with no `LICENSE` file, verified by
clone** (`35.3`). Use them to read the spec and nothing else.

### Recipe `P35-4` — the suitability agent, which has no substrate and therefore IS the deliverable

On the judgement side of this plane there are **four repositories and
thirty-five stars** (`trends.md` `35.4`), so there is nothing to stand on.
That inverts the recipe: the agent is not a layer on a platform, it is the whole
artefact, and the engagement is about **evidence**, not integration.

| Layer | Component | Licence |
|---|---|---|
| Suitability reference logic | `0xzhang-888/multi-agent-robo-advisor` | **MIT** |
| Tiering model (C1–C5) | `Bruce848647703/Atlas-MultiAsset-Advisor` | **Apache-2.0** |
| Advisor workflow scaffold | `anthropics/claude-for-financial-advisors` | **Apache-2.0** |
| Deterministic rebalancing checks | `manoj652/robo-advisor-agent` | **MIT** |
| Rule-based control arm | `fabianfladischer/candor-robo-advisor` | **MIT** |
| RTS as executable reference | `bwbadger/mifid2-rts` | **BSD-3-Clause** ⚠️ last pushed **2018-06-17** |

**Wiring.** `candor-robo-advisor` is the **deterministic control arm**: run it
beside the LLM path on the same client profile and diff the recommendations —
that diff is the explainability artefact a regulator will ask for.
`Atlas-MultiAsset-Advisor` supplies the C1–C5 risk tiering;
`multi-agent-robo-advisor` supplies the suitability→portfolio→compliance chain;
`robo-advisor-agent` supplies concentration and ESG gates as **code, not
prompt**. ⚠️ **`mifid2-rts` is eight and a half years stale — treat it as a
historical reading of the RTS and re-derive from current text.** 📌 **The pattern
to sell here is the control arm, because `55 %` of industry and `76 %` of large
institutions cannot measure AI value (`35.13`) and a deterministic diff is a
measurement.**

### 🔴 Two anti-patterns this pass measured, not guessed

1. **Do not census or scaffold this plane from the token `psd2`.** 1,279 hits,
   eleven of the top twenty are Photoshop converters, and the second-biggest is
   a **Live2D model rigger** at 1,337 stars (`35.6`). Use `xs2a` or
   `"berlin group" nextgenpsd2`.
2. **Do not treat an unlicensed regulator repo as public domain.** 27 of the 85
   repos on this plane (24.2 % of its stars) carry **no grant**, including the
   most-starred repo in the UK regulator's org and almost the whole Brazilian
   estate. **"Published by a government on GitHub" is not a licence.**

## 2026-12-15 (pass 36) — recipes for the reading duty

### Pattern 149 — Self-hosted sanctions screening without a data subscription

**Problem.** A bank must screen against OFAC/EU/UN/UK lists. The obvious
answer (OpenSanctions) is MIT in code and **licensed in data** (`36.4`), so the
obvious answer has a per-seat invoice attached.

**Recipe, all MIT/Apache, no data licence:**

1. **`moov-io/watchman`** (Apache-2.0, 537 ★) as the screening service. It
   **fetches the primary lists itself** — Treasury SDN, EU consolidated, UK
   OFSI, UN — so no third-party dataset is redistributed.
2. **`opensanctions/followthemoney`** (MIT, 130 ★) as the entity schema, so
   customer records and list records share one model.
3. **`opensanctions/nomenklatura`** (MIT, 278 ★) for entity resolution and
   deduplication across those primary sources. **This is the layer that is
   normally sold; here you run it yourself over free inputs.**
4. **`opensanctions/yente`** (MIT, 195 ★) if an air-gapped match API is needed —
   it serves the FtM model and the Reconciliation API spec.
5. The LLM agent sits **above** step 1 and never decides: it drafts the
   disposition narrative and cites the matched fields. `SR 26-2` / OCC 2026-54
   contemplate AI in screening but create no safe harbour, and practitioner
   guidance is uniform that **a named human remains approver of record**.

**Wiring.** Watchman exposes HTTP; the agent calls it as a tool, receives
scored candidates with the matched aliases/DOB/programme, and emits a
justification. Store evidence in **`alephdata/aleph`** (MIT, 2,532 ★) when the
engagement also needs document search. **Determinism stays in Watchman;
language stays in the agent. Never let the agent compute the match score.**

**Licence posture:** Apache-2.0 + MIT throughout. **Do not substitute Jube
(AGPL-3.0) into a hosted derivative without legal review** — it is the better
*product* and the worse *licence* for this shape of engagement.

### Pattern 150 — Beneficial ownership: buy the schema, build the register

**Problem.** A client wants UBO risk screening. The CJEU revoked public
register access in 2022 (`36.5`), and the one open running register
(`openownership/register`, AGPL-3.0) has been cold since 2024-10-30.

**Recipe:**

1. **`openownership/data-standard`** (BODS) as the interchange format.
   🔴 **NOASSERTION — get written confirmation before depending on it.**
2. **`openownership/visualisation-tool`** (**Apache-2.0**, 29 ★) for ownership
   -chain rendering. **The only cleanly-licensed piece of this sub-plane.**
3. **`openownership/bodsanalysis`** (MIT, 13 ★) for analysis notebooks.
4. Ingest per-jurisdiction under **AMLD6 legitimate-interest access** (deadline
   2026-07-10) — the access tier, not the public tier. **Design for
   access-controlled ingest from day one; the public-read design is dead law.**
5. Resolve entities with `nomenklatura`, then screen the resolved beneficial
   owners through **Pattern 149**. UBO and sanctions compose exactly here: the
   UBO plane tells you *who*, the sanctions plane tells you *whether*.

**Honest scoping note.** Steps 1–3 total **129 ★ across three repos, two of
them without a usable licence**. Compared to Pattern 149's 2,043 ★ of
MIT/Apache substrate this is a **build**, not an assembly, and it should be
priced as one.

## Pattern 151 — ISO 20022 message intelligence, assembled not built

**When:** a client is mid-CBPR+ migration and needs to explain, validate and
query payment messages, with an LLM in the loop but **no message leaving the
bank**.

**Why this is an assembly:** the whole stack below is **MIT or Apache-2.0 and
hash-verified**, and totals **771 ★** of permissive substrate.

1. **Parse / model** — [`prowide/prowide-iso20022`](https://github.com/prowide/prowide-iso20022)
   (Apache-2.0, 239 ★, pushed 2026-12-14). Full business model for every ISO
   20022 message on the JVM. Worked examples live in the sibling repo
   [`prowide/prowide-iso20022-examples`](https://github.com/prowide/prowide-iso20022-examples)
   (Apache-2.0, 32 ★) — start there, not in the library.
2. **Generate / initiate** — [`svapnil/iso20022.js`](https://github.com/svapnil/iso20022.js)
   (MIT, 394 ★) for ACH/SEPA/FedNow/SWIFT/RTP initiations where the client is
   Node-side, or [`moov-io/rtp20022`](https://github.com/moov-io/rtp20022)
   (Apache-2.0, 90 ★) for US RTP in Go.
3. **Query the archive** — [`lunateque/quackiso`](https://github.com/lunateque/quackiso)
   (MIT, 8 ★) puts `camt`/`pacs`/`pain` behind **SQL via DuckDB**. This is the
   single highest-leverage piece: it converts "ask the LLM to read XML" into
   "ask the LLM to write SQL", which is the difference between a demo and
   something that survives an audit.
4. **Agent surface** — [`Raafet57/Payment-intelligence-Plugin`](https://github.com/Raafet57/Payment-intelligence-Plugin)
   (MIT, 38 ★). Explain/scrub/inspect tools **offline by design**. Use its
   scrub step as the boundary: messages are redacted *before* any model call.
5. **Counterparty reference data** — [`olgasafonova/gleif-mcp-server`](https://github.com/olgasafonova/gleif-mcp-server)
   (MIT, 8 ★) for LEI lookup as MCP tool calls, with
   [`ggravlingen/pygleif`](https://github.com/ggravlingen/pygleif) (MIT, 24 ★)
   underneath if a Python path is preferred.

**Wiring:** quackiso is the retrieval layer, Prowide is the validator, the
Plugin is the tool surface, GLEIF-MCP is the enrichment call. The LLM **never
sees a raw message** — it sees SQL results over scrubbed data plus validator
output. **The kill-switch and decision log demanded by the OCC, ECB and MAS
examiner questions (see `intel/trends.md`, pass 37) sit at the step-4 boundary**,
which is the only place every call passes through.

🔴 **Do not substitute `moov-io/iso20022` (78 ★, Apache-2.0) for step 1.**
Unmaintained since **2023-01-12**. Same family, same licence, four years cold.

---

## Pattern 152 — EMIR/MiFIR reporting: priced as a build, because it is one

**When:** the client must submit EMIR REFIT or MiFIR RTS 22 reports and wants
agent assistance with reconciliation and rejection triage.

**The honest starting position:** the entire measured open tier for this
obligation is **21 ★ across eight repos, six of them at 0–1 ★, and the only
MIT one is a coursework simulator** (`37.2`). There is no library to adopt.

1. **Model the trade, not the report** — [`finos/common-domain-model`](https://github.com/finos/common-domain-model)
   (**NOASSERTION**, 309 ★, pushed 2026-12-14) is the only industry-governed
   model of trades and lifecycle events. ⚠️ **Clear the licence before use.**
2. **Take the generator, which IS licensed** — [`finos/rune-dsl`](https://github.com/finos/rune-dsl)
   (**Apache-2.0**, 51 ★, pushed 2026-12-15). The DSL and code generator behind
   the CDM. **This split is the whole trick: the model's grant is unclear, the
   toolchain's is clean, and the toolchain is the reusable asset.**
3. **Validation corpus** — [`amol-vishwarupe/EMIR`](https://github.com/amol-vishwarupe/EMIR)
   (1 ★, **no licence**) carries 50 ESMA-style EMIR REFIT validation cases, and
   [`skupriienko/emir-upi`](https://github.com/skupriienko/emir-upi)
   (0 ★, NOASSERTION, pushed 2026-12-12) targets pre-T+1 rejection triage.
   **Read these as specifications, never as dependencies** — neither carries a
   usable grant.
4. **Everything else is yours.** Reconciliation, UPI/LEI enrichment (reuse
   Pattern 151 step 5), submission and rejection handling.

**Scoping note, stated as a number:** Pattern 151 starts from **771 ★ of
permissive substrate**; Pattern 152 starts from **51 ★** of it. 🔴 **Searching
for "the EMIR library" is not a research step a studio should budget for — this
pass established it does not exist, with `EMIR regulation in:description` = 0.**

---

## Pattern 153 — screening the plane before quoting it (the 47 : 1 test)

**A reusable qualification step, not a build.** Before quoting any
compliance-adjacent engagement, ask one question:

> **How many independent parties must agree on the same bytes?**

- **Many** (a format, a schema, a public interface: ISO 20022, EPO OPS, sanctions
  lists) ⇒ expect **substrate**, quote an **assembly**, verify liveness with
  `pushed_at` because 10.9 % of this plane's permissive stars are dead repos.
- **Two** (a firm reporting to its regulator: MiFIR RTS 22, EMIR REFIT, WIPO
  deposit, Apple account revocation) ⇒ expect **nothing**, quote a **build**,
  and put the absence in the proposal as a finding rather than discovering it
  in sprint 1.

**How to run it in ten minutes**, exactly as this pass did:

```
gh api -X GET search/repositories -f q='<term> in:description' -f sort=stars -f per_page=10
git ls-remote --exit-code https://github.com/<owner>/<repo>   # existence
```

🔴 **Three instrument rules that this pass re-earned the hard way:**
`curl -sI` is **useless as an existence gate** — this session returns **HTTP 403
for real and invented repos alike** (`37.4`), so a 403-vs-200 reading would have
classified every repo on this plane identically. Run **two real and two invented
controls before any verdict**. And a term census needs its **token hazard named
in advance**: `emir in:name` returns **10,161** results because `emir` is a
**user handle and a given name**; `pacs in:name` returns **2,791** because of
**Arch/Ubuntu package managers**; `mifir` and `sftr` are polluted as **prefixes**
(`miFirst…`, `sftrack`, `sftrace`) (`37.5`).

## Pass 38 — recipes on the `auth.*` / card-rail plane (2026-12-15)

Every repo named below was certified with `git ls-remote --exit-code` this pass
and its licence read by **fetching and hashing the file**, not from API
metadata. **Licence is stated per component because on this plane the licence,
not the capability, is what fails a deal.**

### Recipe 38-A — ISO 20022 payment repair and enrichment agent (the one with demand)

**The market signal (`14.4`) is enrichment, repair and reconciliation of payment
messages ahead of SWIFT's November 2026 structured-address cutover. This recipe
is buildable today with a clean grant end to end.**

| Layer | Component | Licence | Why this one |
|---|---|---|---|
| Message model | [prowide/prowide-iso20022](https://github.com/prowide/prowide-iso20022) | Apache-2.0 | Parses and validates every ISO 20022 message; the only library that will not need replacing when scope widens to `camt` or `auth` |
| Rail adapters | [moov-io/rtp20022](https://github.com/moov-io/rtp20022) + [moov-io/fedwire20022](https://github.com/moov-io/fedwire20022) | Apache-2.0 | Go structs for the two US rails actually migrating; pushed within the last five days |
| Statement ingest | [sebastienrousseau/bankstatementparser](https://github.com/sebastienrousseau/bankstatementparser) | Apache-2.0 | CAMT.053 / MT940 / BAI2 / OFX in one place — the reconciliation side of repair |
| Outbound generation | [sebastienrousseau/pain001](https://github.com/sebastienrousseau/pain001) | Apache-2.0 | Generates and validates `pain.001` v03–v12 from CSV/SQL; closes the loop |
| Agent surface | [Raafet57/Payment-intelligence-Plugin](https://github.com/Raafet57/Payment-intelligence-Plugin) (MIT, pass 37) + [lunateque/quackiso](https://github.com/lunateque/quackiso) (MIT) | MIT | Offline explain/scrub/inspect, plus SQL-over-messages so the agent can *ask questions of* an archive rather than re-parse it |

**Wiring.** `bankstatementparser` normalises inbound `camt.053` to rows →
`quackiso` exposes the archive as DuckDB SQL → the agent queries for messages
failing the structured-address rule → `prowide` validates candidate repairs
against the schema → `pain001`/`rtp20022` emit the corrected message →
**every repair is schema-validated before it leaves, so the agent proposes and
the parser decides.** 📌 **Deterministic validation downstream of the model is
what makes this shippable into a payment flow at all** — it matches the analyst
consensus that agents work *around* deterministic payment processing, not inside
it. **Licence surface: Apache-2.0 + MIT throughout. The client owns the result.**

### Recipe 38-B — `auth.*` regulatory reporting, priced honestly as a build

🔴 **There is no assembly for this. State that in the scoping call.** `auth.*`
has **zero purpose-built repositories** (`38.1`), so the only honest recipe is:

| Layer | Component | Licence | Reality |
|---|---|---|---|
| Message model | [prowide/prowide-iso20022](https://github.com/prowide/prowide-iso20022) | Apache-2.0 | **The only permissive artefact that reaches `auth.*` at all.** Non-negotiable base |
| Type reference | [mgruener/iso20022tpl](https://github.com/mgruener/iso20022tpl) | Apache-2.0 | Generated `auth.016.001.01` structs. **Unmaintained since 2021 — copy the types, do not depend on it** |
| Lab only, never shipped | [L0C4RD/iso20022-playset](https://github.com/L0C4RD/iso20022-playset) | **GPL-3.0** | The only hands-on `auth.016`/`auth.017` tool. **Use it to learn the messages; do not link it** |
| Reporting agent shell | [dbett4/regulated-reporting-mcp](https://github.com/dbett4/regulated-reporting-mcp) | MIT | Reporting-API tools with **writes gated behind confirmation** — the right default for a filing agent |
| Duty discovery | [jsdavids/reglab-regulatory-agents](https://github.com/jsdavids/reglab-regulatory-agents) | **NOASSERTION** | eCFR-based duty research. **Clear the grant or reimplement; 0 ★ and no licence** |

**Wiring.** Learn the message family in the GPL-3.0 playset **in a lab that
ships nothing** → generate types from `iso20022tpl` → implement validation on
`prowide` → expose filing as confirmation-gated MCP tools via
`regulated-reporting-mcp`. 🔴 **The estimate is schema work plus validation
work, with one Apache-2.0 library as the only reuse. Anyone who quotes this as
an integration has not measured the plane.**

### Recipe 38-C — card authorisation analytics without an AGPL deliverable

**The trap:** jPOS (740 ★, AGPL-3.0) and both simulators (GPL-3.0, AGPL-3.0) are
the polished artefacts on the card rail, so a shortlist by maturity picks
copyleft four times out of five (`38` verticals).

| Layer | Component | Licence | Why |
|---|---|---|---|
| Message codec | [moov-io/iso8583](https://github.com/moov-io/iso8583) | Apache-2.0 | The permissive substitute for jPOS, pushed 2026-12-14 |
| Connection/framing | [moov-io/iso8583-connection](https://github.com/moov-io/iso8583-connection) | Apache-2.0 | Binary framing and message matching — the part teams underestimate |
| JVM alternative | [kpavlov/jreactive-8583](https://github.com/kpavlov/jreactive-8583) | Apache-2.0 | If the shop is Java, this is the permissive path instead of jPOS |
| Gateway reference | [juks/iso-8583-socket-queue](https://github.com/juks/iso-8583-socket-queue) | MIT | A working gateway to read before writing your own |
| Test harness | [bassrehab/ISO8583-Simulator](https://github.com/bassrehab/ISO8583-Simulator) | **AGPL-3.0** | **Lab only.** Keep it out of the deliverable and out of any hosted service |

**Wiring.** `iso8583-connection` terminates the acquirer link → `moov-io/iso8583`
decodes to structs → decline reasons and authorisation outcomes stream to the
model for triage and narrative → **`ISO8583-Simulator` drives the test traffic in
a lab the client never receives.** 📌 **The copyleft/permissive boundary here is
a DEPLOYMENT boundary, not a dependency list: AGPL on the test bench is free,
AGPL in the switch is the whole contract.**

## Pass 39 (2026-12-15) — recipes for the securities post-trade settlement plane

Every repo named below was certified this pass (`git ls-remote --exit-code`,
controls green first) with its licence read from the file. **Star counts and
licences are stated so the wiring decision can be made without re-measuring.**

### Pattern 39-A — ISO 15022 → ISO 20022 securities migration harness

**The problem it solves:** a bank moving MT5xx securities settlement traffic to
`sese.*`/`semt.*` has no public test rig and no public translator for the
securities families, and T+1 removes the slack that used to absorb breaks.

**Wiring:**

1. **Parse both dialects.** `prowide/prowide-core` (296 ★, **Apache-2.0**) for
   MT/FIN including MT540–548; `prowide/prowide-iso20022` (239 ★,
   **Apache-2.0**) for `sese.*`/`semt.*`. These are the only permissive bases on
   the plane — everything else is built.
2. **Second opinion on the legacy side.** `pstodulka/swift-parser` (27 ★,
   **MIT**) parses ISO 15022 including field values, in JavaScript. Use it as a
   **differential oracle**: the same message through two independent parsers,
   disagreements queued for human review. This is the cheapest correctness
   mechanism available here and it costs one afternoon.
3. **Generate traffic.** `APshenkin/swift-mock` (10 ★, **MIT**) emulates the
   SWIFT network and generates ISO 15022 messages — **the only public test rig
   on this plane.** Without it the harness has no input and the project waits on
   the bank's own UAT environment.
4. **Translate.** `Payment-Components/demo-translator-cbpr` (20 ★, **no
   licence**) demonstrates MT↔MX translation. 🔴 **Read it, do not link it** —
   no licence means no grant, and the payments (CBPR+) families are not the
   securities ones anyway.
5. **Agent layer — the part that does not exist.** Put an LLM step on **break
   triage only**: classify a parser disagreement or a settlement fail into
   {reference-data, SSI mismatch, quantity/price, timing}, cite the two field
   values that differ, and never mutate the message. Pattern after
   `iaamirx/settlement-process-mining` (process mining over a simulated
   securities settlement process) for the event model, and
   `paras1234-eng/ssi-validation-engine` (**MIT**) for the SSI rule shape.

**Licence position:** Apache-2.0 + MIT throughout ⇒ a hosted derivative is clean.
**Build estimate honesty:** steps 1–4 are integration; step 5 is the product, and
nothing public does it.

### Pattern 39-B — tokenised security token, with the licence decision made first

**The problem it solves:** an issuer or market-infrastructure client wants a
regulated (permissioned, transfer-restricted) token. **The licence choice is
irreversible and must be made before any code is written.**

| Route | Base | Licence | Consequence |
|---|---|---|---|
| ERC-3643 reference | `TokenySolutions/T-REX` (269 ★) | **GPL-3.0** | Contracts and anything linked inherit GPL-3.0. Viable when the client publishes, fatal for a proprietary platform. |
| CMTAT reference | `CMTA/CMTAT` (84 ★) | **MPL-2.0** | **File-level** copyleft: modifications to CMTAT files must be published, surrounding proprietary code need not be. **The pragmatic default.** |
| Restriction engine | `CMTA/RuleEngine` (9 ★) | **MPL-2.0** | Transfer/mint/burn restrictions for **both** CMTAT and ERC-3643 — reusable across the two routes above. |
| Learn, don't link | `Quillhash/Real-World-Assets-RWA` (99 ★) | **MIT** | Handbook + reference implementation. The permissive mass on this side is documentation, not a base. |
| Confidentiality | `CMTA/CMTAT-Confidential` (6 ★) | **MPL-2.0** | Encrypted balances via Zama FHE — the live design question, arriving copyleft. |
| Non-EVM | `CMTA/CMTAT-Solana` (no licence), `airgap-it/CMTAT-FA2` (**MPL-2.0**) | mixed | Solana port carries **no grant**; Tezos port does. Check per chain. |

**Recipe:** CMTAT (MPL-2.0) as the token + `RuleEngine` (MPL-2.0) for
restrictions + the client's own KYC/identity oracle behind an interface + a
`finos/common-domain-model` mapping for lifecycle events. 🔴 **CDM is
`NOASSERTION` at 309 ★ — treat the mapping as a specification to reimplement,
not a dependency to vendor.**

**Settlement instrument:** follow **GFMA** and use **tokenised deposits**, not
stablecoins —  `proofofian/treasury-deposit-tokens` (118 ★, **MIT**) is the
permissive reference for the maker-checker control pattern.

### Pattern 39-C — T+1 fails-prediction service

**The problem it solves:** in T+1 a predicted fail is actionable and a reported
fail is not. NA is already living this; the EU gets CSD fails reporting on
**2027-07-01** and the 23:59 deadline on **2027-10-11**.

**Wiring:** `Nishit-Fin/equity-settlement-recon` (**MIT**) for the three-way
reconciliation shape (trade / broker / depository, NSE T+1) →
`noxinsun-source/settle-recon` (**MIT**) for a deterministic reconciliation
service skeleton → features (counterparty, instrument, SSI completeness,
instruction timestamp vs cutoff, partial-settlement eligibility) →
`microsoft/qlib` (51,092 ★, **MIT**) as the modelling harness, used for
**tabular time-series infrastructure, not alpha** → `formancehq/ledger` (1,514 ★,
**MIT**) to book predicted-fail provisions.

🔴 **Do not wire `jontymayhew/quantum-settlement-optimisation` (MIT, 0 ★) into a
delivery.** It is a QUBO/QAOA benchmark for batch settlement optimisation —
genuinely on-plane and genuinely interesting as a reference for the batch
formulation, published once and never touched. **Read the formulation, write
your own solver.**

### Pattern 39-D — the AI inventory that satisfies three regulators at once

**The problem it solves:** HKMA is consulting on a **registry of material AI
agents** (2026-11-02); MAS requires governance over **all AI including
third-party** (2026-10-07); the EU lets AI risk management be folded into
**DORA** procedures (Art 9(10)). Three regimes, one artefact.

**Wiring:** derive the inventory from **deployment reality, not a spreadsheet** —
enumerate model/agent endpoints from CI and runtime configuration, attach for
each one {purpose, data classes, human-in-the-loop point, third-party provider,
DORA ICT-vendor record, Annex III applicability}, and emit **two renderings from
one store**: the HKMA-style registry entry and the DORA ICT third-party register
row. Use `apache/fineract` (2,728 ★, **Apache-2.0**) or
`OpenBankProject/OBP-API` (1,746 ★, **AGPL-3.0** — 🔴 poor base for a hosted
derivative) only as the system-of-record example; the inventory itself is a
small, boring service and **its value is entirely in being derived rather than
declared.**

📌 **Cross-pattern note:** every recipe above has the same shape — **a permissive
parsing/ledger base, a copyleft or unlicensed domain model, and an agent layer
that does not exist in public.** The studio's margin is in the third; the
licence risk is all in the second.

## Pass 40 (2026-12-15) — retail claims recipes: wire the rules engine to the agent, not the agent to the carrier

Every component below was verified PRESENT this pass and its licence hashed
from the file. Star counts and licences as measured 2026-12-15.

### Pattern 40.1 — Motor FNOL-to-adjudication, permissive end to end

**Problem.** A motor carrier wants AI-assisted FNOL intake and first-pass
adjudication, and will not accept copyleft in the delivered artefact.

**Recipe.**

1. **Agent layer:** fork `anandapurva55/agentic-claims-adjudication-aws`
   (**285 ★, MIT**, pushed 2026-12-14) — Bedrock + Strands agents, RAG,
   AgentCore memory, guardrails and a human-in-the-loop step already wired, with
   React/FastAPI/CDK scaffolding. **MIT, so the derivative stays closed.**
2. **Event pipeline:** lift the topology from
   `aws-samples/serverless-eda-insurance-claims-processing` (**64 ★, MIT-0**).
   MIT-0 drops even the attribution requirement, so it can be absorbed wholesale.
3. **Policy/product model:** extend `kishorjakkula/LatticePolicy`
   (**13 ★, Apache-2.0**, pushed 2026-12-14) for multi-tenant policy
   administration. **Apache-2.0 brings an explicit patent grant**, which matters
   because rating logic is the most patent-exposed layer in insurance.
4. **Rules:** **do NOT embed OpenL Tablets here** — see 40.2. For a
   permissive-only deliverable, implement eligibility and reserve rules directly
   against the LatticePolicy model.
5. **Damage assessment:** treat as a **build**. The 91 ★
   `louisyuzhe/car-damage-detector` is trained on **68 images total**
   (50 train / 16 validation / 2 test, per its own README) and is NOASSERTION.
   **It is a demonstration, not a model; quote annotation of a real corpus.**

**Licence envelope:** MIT + MIT-0 + Apache-2.0. **No reciprocity anywhere.**

### Pattern 40.2 — Where OpenL Tablets belongs, and the one question to ask first

**OpenL Tablets (214 ★, LGPL-3.0, pushed 2026-12-15)** is the only maintained
rules engine on this plane and the correct choice whenever business-readable
decision tables matter — which in rating and adjudication is almost always.

**The LGPL-3.0 contract, stated plainly:**

- **Dynamic linking from proprietary code is fine.** Run OpenL as a service or
  link the unmodified library and the carrier's code stays closed.
- **Modifying the engine triggers reciprocity.** A forked, patched OpenL must be
  published under LGPL-3.0.
- **The rule tables themselves are the carrier's data**, not derivative works of
  the engine — but **this must be confirmed by counsel per jurisdiction, not
  assumed from this note.**

📌 **The question that decides the architecture, asked in week one: will we need
to modify the engine, or only author tables on top of it?** Answer "tables only"
and OpenL is free and correct. Answer "modify" and either the fork is published
or the engine is replaced. **Discovering this in month six is a re-architecture.**

### Pattern 40.3 — Regulatory/statistical reporting: openIDL is a specification, not a dependency

**Problem.** A US carrier must file statistical data and wants to know whether
the open industry rail is usable.

**Recipe.** **Read `openidl-org/openidl-data-specification` (5 ★) for the
schema; do NOT take `openidl-org/openidl-main` (1 ★, Apache-2.0) as a runtime
dependency.** Its README states a backlog remains *"to get everything running
from github as open source"* and it has not been pushed since **2023-12-28**.

⇒ **Use openIDL as the data model and build the pipeline.** The AAIS/Linux
Foundation sponsorship makes the *schema* a defensible choice with a regulator
in the room; the *code* is not a going concern. **Price the pipeline as a build
and the schema as free.**

### Pattern 40.4 — The FNOL land-grab

**Observation, not a recommendation dressed as one:** the entire `fnol`
substrate is **≤ 2 ★ and unlicensed** (`SANKETBARDE/FNOL_Claim_Extraction`,
`Rakshitha-a18/llm-fnol-assistant`), while FNOL is the step where claims
economics are actually decided — triage accuracy at intake sets reserve
accuracy downstream.

**Recipe.** Build an FNOL intake agent (multimodal: photo, voice, free text →
structured loss record), license it **Apache-2.0**, and publish it. There is **no
incumbent to displace on this plane — only an absence.** 🔴 **Caveat that must
travel with this pattern: an absence at 2 ★ may mean nobody has built it, or it
may mean carriers build it in-house and never publish. This pass cannot tell
those apart**, and the second reading would make the land-grab worthless.
**Validate against one carrier before investing.**

### Pattern 40.5 — What NOT to build on

🔴 **Openkoda / Superkoda.** Marketed as an MIT-licensed insurance platform;
measured as **two README-only repositories at the identical commit
`5f62772927d0` with no licence file in either tree**. **Get the licence in
writing before any estimate rests on it.**

🔴 **`aposin/openinsuranceplatform` (94 ★, Apache-2.0)** — read it as Allianz's
reference model for a core insurance domain; **do not deploy it.** Last push
**2019-11-27**.

🔴 **ACORD** remains **BUY**, unchanged from this KB's earlier passes:
membership and paid programmes, best open implementation 8 ★ and last pushed
2017.

## Pass 41 (2026-12-18) — mortgage origination and servicing recipes

> Every repo named below was verified this pass: existence by
> `git ls-remote --exit-code` with real/invented controls, metadata by
> `search/repositories`, **licences by byte read**. Branches are stated because
> three of these repos are not on `main`.

### Pattern 41.1 — The US origination stack, and the honest shape of it

**The finding this pattern encodes: you cannot start from a mortgage platform.**
The only open purpose-built LOS at scale (DigiFi, 32 ★, Apache-2.0) died in
**2019**; everything maintained is either a generic core or a regulator's filing
engine.

1. **Core ledger and loan products** — [`apache/fineract`](https://github.com/apache/fineract)
   (2,738 ★, Apache-2.0, branch **`develop`** — *not* `main` or `master`).
   Model the mortgage as a Fineract loan product; amortisation and escrow
   schedules are yours to configure.
2. **Origination workflow** — [`apache/fineract-loan-origination`](https://github.com/apache/fineract-loan-origination)
   (20 ★, Apache-2.0, `main`, pushed 2026-12-17). Small, but it is the only
   *maintained permissive* origination component and it is lineage-compatible
   with (1).
3. **The HMDA filing duty** — [`cfpb/hmda-platform`](https://github.com/cfpb/hmda-platform)
   (107 ★, **CC0-1.0**, branch `master`, pushed **2026-12-18**). Do **not**
   reimplement LAR validation: the regulator publishes the validator it runs, in
   the public domain. Pair with [`cfpb/hmda-test-files`](https://github.com/cfpb/hmda-test-files)
   for synthetic LAR fixtures.
4. **The corpus for model work** — [`cfpb/HMDA_Data_Science_Kit`](https://github.com/cfpb/HMDA_Data_Science_Kit)
   (45 ★, CC0-1.0) or [`truan/hmda_database`](https://github.com/truan/hmda_database)
   (DuckDB over 40+ years of HMDA).
5. **Agentic layer** — build it. See 41.4 for why nothing here is forkable.

🔴 **Licence note that changes the bill of materials: do NOT reach for
`larsiusprime/openavmkit` (101 ★) for valuation.** Its `license` field says
`NOASSERTION`; its bytes say **AGPL-3.0 OR Commercial**, with a CLA.

### Pattern 41.2 — The GSE AI-governance pack (the duty that is a CONTRACT, not a law)

**This is the highest-value North American recipe this pass found**, because the
obligation is **enforceable against the lender by its loan purchaser** regardless
of where federal enforcement goes.

1. **Scope the duty from the instruments, not from statute:** Freddie Mac's
   Selling Guide AI-governance requirements (reported effective **2026-03-03**)
   and Fannie Mae **Lender Letter LL-2026-04** (reported effective
   **2026-08-06**), whose vendor clause requires vendor AI governance **"no less
   protective"** than the seller/servicer's own. *(Both cited from secondary
   legal/trade reporting — the primary GSE documents were not read in this
   environment.)*
2. **Produce the artefacts the duty names:** model inventory, documented
   challenger models, differential benchmarking against an independent
   implementation, reproducible regression suites, adverse-action reason
   traceability.
3. **Wire the adverse-action trace** — CFPB **Circular 2026-03** (reported
   2026-05-05) holds that a complex/ML underwriting model must still yield
   **specific, accurate** adverse-action reasons under ECOA/Reg B. Instrument the
   decision path so each declination carries its reason codes.
4. **Reuse the conformity scaffolding this KB already built** for the EU AI Act
   in Pattern 2 — **the artefacts overlap almost completely**, which is the
   cross-sell: one governance pack, two jurisdictions.

📌 **Why this is sellable even while the CFPB retreats:** disparate-impact
provisions were removed from Reg B (reported effective **2026-07-21**) and
enforcement staffing is reported cut ~80 %, **but the GSE requirements are
contractual conditions of sale and the state regimes (NJ, CA, NY, CO, IL)
persist.** The buyer of the loan is now a stricter regulator than the regulator.

### Pattern 41.3 — Valuation / AVM, with the licence fork in the road

1. **Method reference (copyleft, production-proven):**
   [`ccao-data/model-res-avm`](https://github.com/ccao-data/model-res-avm)
   (74 ★, AGPL-3.0, `master`, pushed 2026-12-17) — an actual county assessor's
   residential AVM. **Read the methodology; do not link the code.**
2. **Permissive but dead:** [`rlowrance/re-avm`](https://github.com/rlowrance/re-avm)
   (37 ★, **BSD-3-Clause**, last push 2017-02-06) and
   [`jayshah5696/AutomaticValuationModel`](https://github.com/jayshah5696/AutomaticValuationModel)
   (38 ★, MIT, 2019). **These are the only permissive AVM starting points and
   both are archaeological.**
3. **Decision:** for a deliverable that must ship under a client's proprietary
   terms, **the AVM is a build**, informed by (1) and scaffolded from (2).

### Pattern 41.4 — Read-don't-fork: the agentic mortgage assets

**All three maintained agentic assets on this plane are teaching artefacts or
side projects.** Treat them as design references:

- [`confluentinc/workshop-mortgage-underwriting-agentic-system`](https://github.com/confluentinc/workshop-mortgage-underwriting-agentic-system)
  (40 ★, Apache-2.0, `master`) — event-driven underwriting topology.
- [`rh-ai-quickstart/multi-agent-loan-origination`](https://github.com/rh-ai-quickstart/multi-agent-loan-origination)
  (20 ★, Apache-2.0, `main`) — inquiry → underwriting multi-agent orchestration.
- [`leduykhuong-daniel/agentic-los`](https://github.com/leduykhuong-daniel/agentic-los)
  (10 ★, Apache-2.0, `main`) — LangChain/LangGraph/LangFuse + RAG LOS.

📌 **A vendor workshop is maintained for exactly as long as the product it
advertises. Harvest the topology, own the code.**

### Pattern 41.5 — What NOT to build on, with the reason

| Asset | ★ | Why not |
|---|---|---|
| `larsiusprime/openavmkit` | 101 | 🔴 **AGPL-3.0 OR Commercial + CLA** — the `license` field says `NOASSERTION` |
| `ftsboy1/credibility-gated-underwriting-xai` | 106 | **Commercial AUTO underwriting** — off-plane, and it looks on-plane in any automated sweep |
| `agentic-ops/real-estate-mcp` | 75 | AGPL-3.0 |
| `getsan4u/loan-origination-system` | 32 | Apache-2.0 but **dead since 2019-08-07** |
| `thoughtbot/appraisal` | 1,323 | A **Ruby dependency-testing library** — the top hit for `appraisal` |
| `google/loaner` | 172 | **Chromebook** loaner management, archived |
| `macadmins/escrow-buddy` | 307 | **FileVault key** escrow, not financial escrow |

### Pattern 42.1 — The filing-intake build, and the honest shape of it

**Plane:** statutory structured filing (XBRL / iXBRL / xBRL-CSV).
**Shape: fork the regulator's validator, compose the standards body's rules,
BUILD the filer-side generator.** Every component below is `ls-remote` rc=0 and
licence-verified by bytes this pass.

| Layer | Component | Licence | ★ | Why this one |
|---|---|---|---|---|
| Validation | [`companieshouse/account-validator-api`](https://github.com/companieshouse/account-validator-api) | **MIT** (1,072 B → 1,020 B / `fe2a9817987f`) | 1 | The UK registrar's **own** XBRL validation backend, pushed 2026-12-15. You are forking the thing the regulator actually runs |
| Intake | [`companieshouse/accounts-filing-api`](https://github.com/companieshouse/accounts-filing-api) + [`accounts-filing-web`](https://github.com/companieshouse/accounts-filing-web) | MIT | 0 · 2 | Zip-upload submission path, front end and API, as separate services |
| Rules | [`xbrlus/xule`](https://github.com/xbrlus/xule) | **Apache-2.0** (11,357 B raw, verbatim) | 38 | Filing rules as **rules**, not as code. This is the layer a client's deviations live in |
| Processing | [`Arelle/Arelle`](https://github.com/Arelle/Arelle) | Apache-2.0 by reference (3,989 B / `861a085eb200`) | 269 | The reference processor. ⚠️ **Check each plug-in's licence separately — ESEF and ESRS validation are plug-ins** |
| Rendering | [`Arelle/EdgarRenderer`](https://github.com/Arelle/EdgarRenderer) | **Apache-2.0** (3,206 B / `8c51bb2d3293`) | 163 | Written by SEC staff. If the deliverable must look like EDGAR, this *is* EDGAR |
| Reading | [`greedo/python-xbrl`](https://github.com/greedo/python-xbrl) | **Apache-2.0** | 235 | **Use this, not `py-xbrl` (GPL-3.0, 156 ★)**, when the parser ships to a client |
| Agent surface | [`cyanheads/secedgar-mcp-server`](https://github.com/cyanheads/secedgar-mcp-server) | Apache-2.0 | 12 | MCP over EDGAR filings and XBRL financials, STDIO or HTTP |

**Wiring:** `accounts-filing-web` → `accounts-filing-api` → `account-validator-api`
(which calls Arelle) → `xule` for the client-specific rule pack → EdgarRenderer
or `ixbrl-viewer` for human review → MCP server for the agentic layer over the
accepted corpus. **The one box you must build is the generator** — see 42.2.

🔴 **Price it honestly: there are 50 maintained permissive repos on this plane
and 6,212 ★, but 2,983 of those stars are ONE repo (`edgartools`, 48.0 %) and
the entire FILER-side tier is 18 ★ across 3 repos.** The substrate is rich for
*reading* filings and nearly empty for *producing* them.

### Pattern 42.2 — The generator is the deliverable, because nobody has published one

**The gap, measured not asserted.** Permissive + maintained + deployable
filer-side generators found: **zero**. The whole tier:

| Repo | ★ | Licence | Status |
|---|---|---|---|
| [`antonheitz/xBRL-Forge`](https://github.com/antonheitz/xBRL-Forge) | 8 | `NOASSERTION` — **bytes not read, so not claimed** | pushed 2026-12-16 |
| [`JacquesUrlusNBA/ReportPackageHashGenerator`](https://github.com/JacquesUrlusNBA/ReportPackageHashGenerator) | 2 | Unlicense | narrow: report-package hashing only |
| [`iarsslen/xbrl-parser`](https://github.com/iarsslen/xbrl-parser) | 1 | NONE | **dead since 2019-02-08** |

The capable generators are copyleft or single-jurisdiction:
[`cybermaggedon/ixbrl-reporter`](https://github.com/cybermaggedon/ixbrl-reporter)
(**GPL-3.0**, 36 ★ — the most complete generator in existence on this plane) and
[`nKiNk/openKINDart`](https://github.com/nKiNk/openKINDart) (Apache-2.0, 5 ★,
**Korea only**, and the only maintained filer-side *agent* anywhere on the plane).

**Recipe.** Take the client's ledger → map to the regulator's taxonomy (hand-built;
`xbrlus/cafr` and `xbrlus/acfr` show the shape, **and carry no licence file at
all**, so treat them as reference, not as input) → emit iXBRL → validate against
`account-validator-api`/Arelle → cross-check the output with `xule` rules →
submit. **The mapping and the emitter are the billable build. Say so in the
estimate: the reading side is a dependency, the writing side is a project.**

### Pattern 42.3 — Reading a regulator's corpus: pick the register by its INTERFACE, not its market

**The single most actionable finding of this pass.** The size and quality of the
open substrate over a filing register tracks **whether the obligant exposes a
keyed query API**, not the market's size:

| Register | Interface | Substrate to stand on |
|---|---|---|
| **US SEC** | free JSON APIs | [`edgartools`](https://github.com/dgunning/edgartools) **MIT, 2,983 ★** — take it and go |
| **Korea FSS** | **OpenDART keyed API** | [`OpenDartReader`](https://github.com/FinanceData/OpenDartReader) MIT 483 ★ · [`dart-fss`](https://github.com/josw123/dart-fss) MIT 380 ★ · [`dartlab`](https://github.com/eddmpython/dartlab) Apache-2.0 233 ★ (**DART + EDGAR in one interface**) · [`korean-dart-mcp`](https://github.com/chrisryugj/korean-dart-mcp) MIT 133 ★ |
| **EU / ESMA** | taxonomy + `filings.xbrl.org` | [`pyesef`](https://github.com/ggravlingen/pyesef) MIT 13 ★ · [`xbrl-filings-api`](https://github.com/lsalmela/xbrl-filings-api) MIT 4 ★ · [`eurofin`](https://github.com/pm-alexandre/eurofin) MIT 4 ★ — **thin; budget for the adapter** |
| **UK** | Companies House public APIs | [`kanedata/ixbrl-parse`](https://github.com/kanedata/ixbrl-parse) MIT 72 ★ |
| **Canada CSA** | SEDAR+ portal | [`SEDARPlus`](https://github.com/andrewharrop/SEDARPlus) **MIT, 6 ★, dormant 40 months** — a starting point, not a dependency |
| **India** | MCA21 portal | [`nse-xbrl`](https://github.com/ShantanuAnant/nse-xbrl) MIT 5 ★ (NSE integrated filing only) |
| **Brazil CVM** | **bulk ZIP/CSV only** | **nothing adoptable: 3 ★ across 6 repos, 4 with no licence file.** Budget the ingest as a build |

**Rule of thumb for scoping, stated as a number: a register with a keyed query
API carries a 100×–400× larger open substrate than one that publishes the same
data as periodic archives.** Check the interface before quoting the engagement.

### Pattern 42.4 — The Korean filing stack, which is the best-served non-US register in the world

Not obvious, and worth naming because it inverts the usual regional assumption.
**Korea has four permissive libraries over its filing register at 133 ★ and
above**, a cross-register library, an MCP server with 83 endpoints behind 15
tools, a disclosure dataset carrying **receipt time** (what event studies
actually need), and **the only maintained filer-side agent on the plane**.

```
openKINDart (Apache-2.0)        <- WRITE: .dsd/.ksd disclosure files + FS validation
      ^
OpenDART keyed API (FSS)        <- the regulator's consultable service
      v
OpenDartReader (MIT, 483)  dart-fss (MIT, 380)   <- READ: two mature clients
      v
dartlab (Apache-2.0, 233)       <- normalise DART *and* SEC EDGAR into one schema
      v
korean-dart-mcp (MIT, 133)      <- 83 endpoints -> 15 MCP tools, + HWP/PDF -> Markdown
aikstockdata (MIT, 6)           <- disclosures WITH RECEIPT TIME + post-filing price paths
```

**Why it composes:** `dartlab` is the join — one schema over two registers — so a
Korea engagement and a US engagement can share an analytics layer.
⚠️ **Korea's FSS owns no GitHub organisation**: every component above is
third-party, so there is no upstream to escalate to. Plan maintenance
accordingly.

### Pattern 42.5 — What NOT to build on, with the reason

- 🔴 **Anything keyed on the strings `DART`, `MCA` or `OIM`.** `dart in:name` =
  107,910 with **0 of the top 5 on-plane** (the Dart language SDK, `dart-sass`,
  two unrelated `darts` libraries). `mca` = 35,970, 0 of 5 (Minecraft tooling,
  `mCaptcha`). `oim` = 1,784, 0 of 5 (a 3D physics engine). **Use `OpenDART`,
  `전자공시`, `MCA21`, `Open Information Model`.**
- 🔴 **`xbrlus/cafr` and `xbrlus/acfr` as code dependencies.** `git ls-tree`
  enumerated **no licence file at all** in either, inside the same org whose
  processor is clean Apache-2.0. **A taxonomy is a normative text, not a
  library.**
- 🔴 **`European-Securities-Markets-Authority/esef_toolkit` as a vendored
  component.** EUPL-1.2 is OSI-approved but **reciprocal**. Read it; do not ship
  it inside a closed deliverable without advice.
- 🔴 **Any Arelle plug-in whose licence you have not read separately.** Arelle's
  own notice is clean; **ESEF and ESRS validation are plug-ins** and this KB has
  warned about them since pass 24. The warning survives this pass unchanged.
- 🔴 **`antonheitz/xBRL-Forge`** until someone reads its bytes. It is the most
  capable-looking permissive-adjacent generator on the plane and its licence
  field says `NOASSERTION`, which this KB has repeatedly found to conceal
  copyleft (`larsiusprime/openavmkit`, 101 ★, turned out AGPL + commercial).
- 🔴 **`SEC-API-io/sec-api-python` (327 ★) and `agentii-ai/agentii-investment-intelligence`
  (217 ★)** as *substrate*. Both are MIT/Apache-2.0 and both are **ADVERTISER**
  rows: SDKs for the owner's paid hosted data. The licence is clean; the
  **dependency is a subscription**.

## Pattern 154 — The deadline-and-consequence tracker, built on the only clean substrate that exists

**Problem.** A regulated client needs to know, per obligation: when it is due,
what each day of lateness costs, whether an extension instrument exists, and who
to tell. **Class D is the thinnest licensed class on the missed-deadline plane —
2 repositories, 2 ★ — so there is nothing to fork. There IS something to stand
on.**

**Stack, all verified MIT/Apache-2.0 BY BYTES on 2026-12-19:**

| Layer | Repo | Licence (cut bytes) | Why this one |
|---|---|---|---|
| Business-day + day-count engine | https://github.com/danfry1/bizdate | **MIT**, 1,067 → 1,020 B / `fe2a9817987f` | **The only artefact on the plane that spans the calendar AND exact interest.** TypeScript, pushed 2026-12-14 |
| JVM alternative | https://github.com/olejnikk/bizdays | **MIT**, 1,074 → 1,020 B | Clean canonical MIT, business days + working time |
| Rust alternative | https://github.com/org-regit-io/regit-daycount | **Apache-2.0**, 10,778 → 9,531 B / `23c5c3b17859` | ISDA + ICMA day counts **and** business-day calendars |
| Brazilian calendar data | https://github.com/igorgbr/bizdays | **MIT**, 1,072 → 1,020 B | Ships the ANBIMA calendar 2001-2078 under a **clean, unabridged** MIT file |
| Agent-safe date math | https://github.com/qinisolabs/bizdays | **Apache-2.0**, 11,336 → 10,056 B / `bc84cb6435e7` | *"not guesses"* — per-country weekends; **put this between your LLM and any date** |
| Tracker skeleton | https://github.com/nattarw-tech/regtech-compliance-dashboard | **MIT**, 1,081 → 1,020 B | Deadline + compliance-status dashboard; 1 ★, treat as scaffolding |
| Obligation catalogue (India) | https://github.com/Sreenivas-Sadhu-Prabhakara/roc-mca-llp-filing-deadline-penalty | **MIT**, 1,079 → 1,020 B | AOC-4, MGT-7, DIR-3 KYC, DPT-3 **with penalties**, pushed 2026-12-18 |
| Statutory interest arithmetic | https://github.com/CrmLeaf/epfo-penalty-calculator | **MIT**, 1,064 → 1,020 B | s.7Q interest + s.14B damages — **the only verified-permissive penalty calculator on the plane** |

**Wiring.**

1. **Model the obligation, not the date.** One record per `(register, form,
   period, filer)` with four fields the plane proves are separable: `due_rule`,
   `penalty_rule`, `extension_instrument`, `cure_instrument`. **Classes A, C, B
   and E of the sealed taxonomy map 1:1 onto these fields** — that is what
   justifies four fields instead of one `due_date`.
2. **Resolve `due_rule` through `bizdate`/`bizdays`, never through arithmetic on
   a timestamp.** Market calendars are the one thing on this plane that is
   solved; re-deriving them is how a tracker ships a São Paulo deadline on a
   Brazilian bank holiday.
3. **Put `qinisolabs/bizdays` between the agent and the calendar.** Its entire
   reason for existing is that an LLM will state a settlement date with total
   confidence and no calendar. **Do not let the model compute a due date.**
4. **Implement `penalty_rule` as `epfo-penalty-calculator` does it** — statutory
   interest and statutory damages as two separate accruals with their own
   day-count bases — then feed both through `bizdate`'s exact-interest path.
5. **Represent `extension_instrument` as a first-class state, not a nullable
   date.** Model it on `companieshouse/lfp-extensions-prototype` (Pattern 155).

**Licence rule applied.** Every row is MIT or Apache-2.0 **read byte by byte,
with the file name enumerated by `ls-tree`.** 🔴 **Explicitly EXCLUDED despite
being the plane's leaders:** `wilsonfreitas/python-bizdays` (96 ★ — warranty
disclaimer truncated, 960 B), `wilsonfreitas/R-bizdays` (59 ★ — 92 B pointer, no
grant), `miradulo/isda_daycounters` (27 ★ — **no licence file anywhere in the
tree**), `ianliu/feriados-anbima` (16 ★ — GPL-3.0). **Read them. Do not vendor
them.**

**Estimate honestly.** This is a **build**, not an assembly: the substrate gives
you dates and arithmetic and nothing else. The obligation catalogue is the cost,
and it is per-jurisdiction and per-form.

## Pattern 155 — The obligation lifecycle, taken as a specification from the regulator that enforces it

**Problem.** A client owes a regulator money for being late and needs a journey:
notice → view → pay → contest → defer. Teams invent this state machine every
time, and it is subtly wrong every time, because the interesting states are the
ones nobody wants to design (partial payment of a contested penalty; an appeal
lodged after an extension lapsed).

**It has already been designed, operated nationally, and published under MIT.**

| Stage | Repo | Licence (BY BYTES) | Note |
|---|---|---|---|
| Collection backend | https://github.com/companieshouse/penalty-payment-api | **MIT**, 1,072 → 1,020 B | Pushed **2026-12-17** — live |
| Debtor front end | https://github.com/companieshouse/penalty-payment-web | **MIT**, 1,072 → 1,020 B | 2 ★ — the most-starred repo in the set |
| Operational telemetry | https://github.com/companieshouse/penalty-payment-error-reporter | **MIT**, 1,072 → 1,020 B | What breaks when people pay fines |
| **Appeal** workflow | https://github.com/companieshouse/lfp-appeals-api | **MIT**, 1,072 → 1,020 B | **The only open statutory appeal workflow anywhere** |
| Appeal UI | https://github.com/companieshouse/lfp-appeals-frontend | **MIT** via **`LICENCE`**, 1,071 → 1,020 B | Note the spelling |
| 🥇 **Extension** service | https://github.com/companieshouse/lfp-extensions-prototype | **MIT** via **`LICENCE.txt`**, 1,105 → 1,020 B | **The only open implementation of the instrument that STOPS a statutory clock** |
| Journey research | `lfp-pay-prototype`, `lfp-appeal-prototype`, `appeal-a-late-penalty-prototype`, `sanctions-payment-prototype` | **MIT** via `LICENCE.txt`, 1,105 → 1,020 B each | Four UX prototypes of the hardest journeys |

**Wiring.**

1. **Read the four prototypes before the four services.** They are the cheapest
   available UX research on an obligation nobody enjoys paying, and they show
   which states the registrar found users could not understand.
2. **Lift the STATE MACHINE, not the code.** Node/Java bound to GOV.UK Design
   System patterns and Companies House internal services. **For a UK engagement
   it is forkable. Everywhere else it is the reference specification.**
3. **Model the extension as a state that suspends accrual, with its own
   eligibility test and its own expiry** — this is the part teams omit, and it
   is the part that is published.
4. **Keep appeal and payment independent.** The two services are separate APIs
   in the original for a reason: an appeal does not stop a payment and a payment
   does not withdraw an appeal.

🔴 **The honest caveat, and it is the whole of Pattern 157.** This set has **7 ★
across 11 repositories.** That is not a maturity signal and must not be read as
one — **it is an audience-of-one signal.** The only party for whom this code is
directly useful is a registrar. **Its value to a studio is as a
specification**, and specifications do not get starred.

## Pattern 156 — Consolidating a redundant tier: the ANBIMA calendar as a productisable artefact

**Problem.** A Brazilian engagement needs a reliable bank-holiday calendar.
There are **nine implementations of the same ANBIMA scraper**, in Python, R,
Java, Clojure, Elixir and one hand-maintained JavaScript array — three with no
licence file at all, one GPL-3.0, and the two largest carrying damaged MIT text.

**This is not an ecosystem. It is nine teams paying for one missing endpoint**
(`3043-R2'`, `intel/trends.md` §35).

**The recipe is consolidation, and it is small and high-value:**

1. **Take the calendar DEFINITION from `wilsonfreitas/python-bizdays`** (96 ★) —
   it is the de facto specification for declarative calendar definitions in this
   market. **Read it; do not vendor it** (warranty disclaimer truncated, 960 B
   after the cut).
2. **Take the DATA from `igorgbr/bizdays`** — MIT, canonical and unabridged at
   1,020 B / `fe2a9817987f`, and it already ships ANBIMA 2001-2078. **Of the 178
   LATAM stars on this plane, only 2 sit on a clean permissive licence, and this
   is one of them.**
3. **Cross-check against `felipao7/feriados-anbima`** — the one scraper with a
   clean canonical MIT file — and against `MaisDennis/feriadosBrasilArray`
   (unlicensed, so **as a test oracle only, never as a dependency**).
4. **Publish one calendar as an API with a stable schema**, covering the markets
   the nine scrapers cover. **The one party who could make this unnecessary —
   ANBIMA — publishes an HTML page and no API, and has not changed that while
   nine reimplementations accumulated.**
5. **Ship the day-count layer with it** (`org-regit-io/regit-daycount`,
   Apache-2.0, or `moshejs/day-count`, MIT) so consumers get
   ACT/360, ACT/365F, 30/360 and ACT/ACT against the same calendar.

⚠️ **Evidential limit, published:** `www.anbima.com.br` returned
`connect_rejected, HTTP 403` in this environment, so **the source page was not
read.** The redundancy is measured from the nine repositories, not from
inspecting what they scrape.

**Where this generalises.** The same shape applies anywhere an obligant
publishes a table as prose: **count the reimplementations before quoting the
work.** A high reimplementation count is a demand signal for an endpoint, and a
warning that your client will be the tenth to build it.

## Pattern 157 — Screening a plane by the ROLE its code serves, not by its star mass

**Problem.** Pattern 153 screens a plane by the ratio of on-plane to off-plane
mass. It would have ranked the ANBIMA calendar plane (188 ★) far above the
Companies House penalty plane (7 ★) — and would have been **ranking the size of
a problem as if it were the size of an opportunity.**

**The screen, runnable in one pass before a single line is quoted:**

1. **Classify every candidate artefact by the ROLE it serves**, using the five
   roles this plane proved exhaustive: **DUTY-BEARER, ENFORCER, CONSUMER,
   ADVERTISER, ABSORBER.**
2. **Compute `reusable_mass = ★(DUTY-BEARER) + ★(CONSUMER)` against
   `captive_mass = ★(ENFORCER)`.** On the missed-deadline plane this is
   **242 : 7.**
3. **Ask what the obligant published, and read the tier accordingly:**

| Obligant published | Tier is | Read it as | Action |
|---|---|---|---|
| **A text / a page** | **Rich and REDUNDANT** | The obligant left a gap; the stars count duplicated spend | **Consolidate** (Pattern 156) |
| **A running service** | **Poor** | The obligant succeeded; low stars ≠ immature | **Build on it / lift the spec** (Pattern 155) |
| **Nothing at all** | **Empty** | Audience of one, and that one sells it | **Do not quote an open starting point** |

4. **Never quote "mature ecosystem" from star mass alone.** On this plane the
   four largest artefacts are abridged-MIT, a 92 B pointer, unlicensed and
   GPL-3.0 — **83 % of the mass is in rows a studio cannot vendor.**

**Worked example, both directions.** Korea's DART register: readers hold
**1,096 ★** (`OpenDartReader` 483, `dart-fss` 380, `dartlab` 233, all MIT) and
`DART 공시 기한` — the same register's filing *deadlines* — returns
**`total_count: 0`.** Same register, same filers, same language. **What was
filed is a question many parties ask about many companies; my own penalty is a
question one filer asks about itself.** The screen predicts both numbers from
the role alone.

## Pattern 158 — Verifying a licence so the row can be written: enumerate, then cut

**Problem.** The SPDX field was wrong in **both directions** on this plane, and a
name-guessing probe was wrong five times in twenty-eight. Writing a row on
either is how a KB publishes an unlicensed repository as adoptable.

**The procedure, in order, with the measured failure rate of each shortcut:**

1. **Existence by EXIT CODE.** `git ls-remote --symref --exit-code
   https://github.com/<slug> HEAD`. Gives existence, default branch and HEAD
   SHA in one call. **42 of 42 rc=0 this pass; 2 invented controls rc≠0.**
   🔴 **Never pipe it through `head`** — the exit code then belongs to the
   formatter, a defect this KB has now reproduced three times.
2. **ENUMERATE the licence file. Do not guess the name.**
   `git clone --depth 1 --no-checkout` then `git ls-tree -r --name-only HEAD`.
   🔴 **A six-name probe including both `LICENCE` and `LICENSE.txt` still missed
   `LICENCE.txt` — their cross product — and reported five live MIT
   repositories as unlicensed.** Enumeration: right 9 of 9. Guessing: wrong 5 of
   28. It also finds shapes no list would ask for: **`TechnoOptics/legal-data`
   carries `LICENSE-CODE` (MIT) AND `LICENSE-DATA` (CC BY 4.0)** — two licences
   split by artefact type, where the API reports one value.
3. **Read the bytes and APPLY THE CUT.** `financial`'s recipe: strip the title
   line in **both** spellings, strip the copyright line, fold typographic
   punctuation, then the WORDS cut. **Canonical MIT ⇒ 1,020 B /
   `fe2a9817987f`** — **25 of 28 this pass.**
4. **Treat a MISS as a FINDING, not as noise.** This is the step that pays.
   The three misses were each a **mutilated grant**, located to the word with
   `difflib`: `python-bizdays` is missing *"COPYRIGHT HOLDERS BE LIABLE FOR ANY
   CLAIM, DAMAGES OR OTHER"*; `br-market-calendar` is missing *"and to permit
   persons to whom the Software is furnished to do so"* — **the sublicensing
   grant.** 🥇 **`python-bizdays` reads 1,090 B RAW, INSIDE the conformant
   1,064-1,105 raw range, while being 60 B short after the cut. A raw byte count
   cannot flag it, because every raw value is plausible.**
5. **A file under 400 B is a POINTER, not a grant** (pass 34's
   `POINTER_LICENCE_MAX`). `R-bizdays` ships 92 bytes and 59 ★.
6. **For Apache-2.0, strip the APPENDIX too.** The body is **bimodal**:
   **9,531 B / `23c5c3b17859`** without the 84-word *"APPENDIX: How to apply the
   Apache License to your work…"* (3 of 3 this pass) and **10,056 B /
   `bc84cb6435e7`** with it. Within each mode the cut is exact.

**Two inheritance rules this pass learned the hard way:**

- **`3043-R3` — a constant is only a constant relative to its RECIPE.**
  `financial` cuts MIT to 1,020 B / `fe2a9817987f`; `legal` cuts it to 1,022 B /
  `21a2121221d2`. **Never carry a numeric constant between industry KBs. Carry
  the recipe and re-measure.**
- **A prescribed-but-unrun fix is a liability.** Pass 38 specified an NFKC fold
  *"for the next pass to run as written"*; four passes cited it as the known
  remedy and **it is a no-op** — `U+201C`/`U+201D` have no compatibility
  decomposition. **A fix is not a fix until a gate has failed without it.**

## Pattern 159 — Pricing an engagement on a plane where the absorber does not exist

**Problem.** A client asks what it costs to be late, and the honest commercial
answer has three parts: the penalty, the remediation, and **who carries the
residual**. The third part has **no open artefact anywhere in the world.**

**Measured, not assumed:** `surety bond` returns **62** results whose head is a
**1 ★ smart contract last touched in 2018**; `fidelity bond insurance open
source` returns **`total_count: 0`**. **Zero repositories price or place the
financial consequence of a missed regulatory deadline.** 📌 This closes
`enterprise`'s `2059-G8`, open for five passes, and answers `legal`'s pass-44
nomination with a number.

**What to do instead of pretending there is a starting point:**

1. **Price the first two parts from code and the third from counsel.** Penalty
   arithmetic: Pattern 154. Remediation workflow: Pattern 155. **Residual
   risk: there is no substrate; it is an advisory line, not a build line.**
2. **Say so in the proposal.** `3043-R1` explains why there will never be one:
   the absorber's schema is written by the party that **sells** it, so its
   audience is one. **A client waiting for an open-source D&O or fidelity-bond
   model is waiting for something structurally impossible, not something
   early.**
3. **Use the statute-of-limitations artefacts as the nearest adjacent
   substrate** — `TechnoOptics/legal-data` (**MIT code + CC BY 4.0 data**, 51 US
   jurisdictions) and `kro-ma/LegalStatuteOfLimitationsCalculator` (MIT, German
   limitation periods). They bound *how long* exposure lasts, which is the one
   quantitative input to residual risk that open source does supply.
4. **Do not quote the ADVERTISER tier either.** It is also zero: not one
   licensed vendor-published deadline tracker exists on this plane.

## Pattern 160 — The agentic payment initiator, built on the only permissive regulated substrate that exists

**Problem.** A client wants an agent that can *pay*, not just *read*, against
European bank accounts under PSD2 today and the PSR from ~2028.

**The constraint that decides everything, measured in pass 44:** the reference
implementation of European payment initiation is **AGPL-3.0**
(`adorsys/xs2a`, 154 ★; `XS2A-Sandbox`, 81 ★; `bankproxy`, 10 ★ — **all three
shipping the byte-identical 34,523 B body, cut 33,449 / `beb168f408de`**), and a
payment initiation service is network-served by definition. **245 ★ copyleft
against 62 ★ permissive.**

**The permissive stack, and it is three parts:**

| Layer | Repo | Licence (BY BYTES) | ★ |
|---|---|---|---|
| TPP-side client | `petafuel/styx` | ⚠️ **Apache-2.0, APPENDIX absent** — 10,763 → 9,525 / `e95aadc7eaa9` | 22 |
| Bank-side reference | `OpenBankingToolkit/openbanking-aspsp` | **Apache-2.0** canonical, 11,357 → 10,056 / `bc84cb6435e7` | 8 |
| Message signing | `TBCBank/TBC.OpenBanking.Jws` | ⚠️ **MIT, non-canonical** — 1,124 → **1,063 / `d81be8908a89`** | 16 |
| JS client (alternative) | `diegojfer/js-nextgen-psd2` | **MIT** → cut **1,020 / `fe2a9817987f`** ✓ | 8 |
| Agent surface | `modelcontextprotocol` + `douglac/banco-mcp` as the worked example | **MIT** → cut **1,020** ✓ | 38 |

**Wiring.** `styx` holds the Berlin Group NextGenPSD2 conversation; wrap its
initiation call as a **single MCP tool with a hard-coded consent ceiling**, and
sign with `TBC.OpenBanking.Jws`. Develop against `XS2A-Sandbox` **as a sandbox
only** — running it in production is what triggers the AGPL network clause — then
point the same client at the real ASPSP. `openbanking-aspsp` is the permissive
bank-side reference if the client *is* the bank.

🔴 **Two licence warnings that a badge reader will not give you.** `styx`'s Apache
body has **no `APPENDIX:` line** — 594 B short of canonical — so it is a
**mutilated grant** and should go to legal before it ships in a deliverable.
`TBC.OpenBanking.Jws` cuts **43 B over** this KB's MIT constant: a modified or
extended MIT. **Both read clean on GitHub's licence badge.**

📌 **Do not start from `adorsys/xs2a` because it is the most-starred.** On this
plane the star order and the licence order are inverted, and `xs2a`'s HEAD is
**`support-22.x`**, not `main` — a default clone takes the wrong branch.

## Pattern 161 — The mandate lifecycle service, which is the only thing APAC's write path is short of

**Problem.** Indian UPI AutoPay volume is reported at ~**1.8 bn** e-mandate
transactions/month across the top ten banks (~**3×** year on year) with
reportedly ~**70 % failing**, mostly for want of funds at the instant the mandate
fires. Regulators are reported to have asked NPCI about unauthorised deductions
and about difficulty cancelling.

**What exists (pass 44, first-hand), and why it is not a platform:** seven
class-D repositories, **six created September–December 2026**, and **five of the
seven exist to handle a mandate that already failed** — `Exohubb/mandateops`
("Retry Sequencer", MIT ✓), `shraddha-1210/avirata` ("Silent Mandate Death
Recovery Agent", **no licence file**), `Kiran460309/ai-revenue-recovery`
("Autonomous, Policy-Bounded Recurring Billing Recovery Engine", **no licence
file**), `AdityaWagh19/Aegis`, `Yashvbhasme/AutoPaise`.
**Only `wangshen233/upi-zero-link` (73 ★, MIT ✓, protocol-level mandate link
extraction, no browser) and `mandateops` (MIT ✓) are safely buildable-on.**

**The recipe — build, do not fork:**
1. **Mandate store** keyed on the scheme's mandate identifier, with the payer's
   cap and periodicity as first-class fields (take the shape from **Pix
   Automático**, which is the only scheme that caps consent at authorisation).
2. **Pre-flight balance probe** before the debit window — this single step
   addresses the dominant reported failure cause and no open artefact does it.
3. **Retry scheduler** — take the sequencing idea from `mandateops` (MIT) rather
   than the code, which is hackathon-grade.
4. **Revocation + audit trail** answering the regulator's two named complaints:
   every deduction traceable to an authorisation, and cancellation that
   completes in one call.
5. **Agent surface** last: expose 2–4 MCP tools over the store, never over the
   rail.

🥇 **Why this is sellable:** seven independent teams built a fragment of this in
four months and **not one shipped it under a licence a client can take** (2 of 7
clean MIT, 1 GPL-3.0, 2 with no licence file, 2 unread). **The demand is
demonstrated and the supply is unusable — which is the definition of a build
engagement.**

## Pattern 162 — The consent dashboard, specified by two regulators and implemented by nobody

**Problem.** Two regions converged independently on the same object (pass 44,
`intel/trends.md` §40): the **PSR** is reported to have PISPs access accounts
**through a dashboard** rather than bilateral ASPSP connections, and **NPCI** is
reported to be building a centralised API so every UPI app shows a user's
**entire list of active e-mandates in one unified dashboard.**

**There is no open-source implementation in either region. Class D for Europe is
empty.**

**The recipe:** one **scheme-agnostic consent core** — `{payer, payee, cap,
periodicity, scheme, mandate_id, status, created, revoked}` — plus a thin adapter
per scheme:

| Adapter | Build against | Licence of the substrate |
|---|---|---|
| Berlin Group / PSD2 | `petafuel/styx` (Apache, mutilated) + `XS2A-Sandbox` for tests | ⚠️ sandbox is AGPL — **tests only** |
| UK Open Banking / cVRP | **nothing exists** — 4 repos, 0 ★ | — |
| UPI AutoPay | `wangshen233/upi-zero-link` (MIT ✓) | ✓ |
| Pix Automático | `ranierimazili/o2b2-auth-server` (MIT ✓) + `bacen/pix-api` spec | 🔴 **spec unlicensed** |

📌 **Sequence the adapters by LIVENESS, not by market size**: UPI and Pix first
(live, callable, volumes published), Berlin Group second (live, copyleft
substrate), PSR third (adopted, binds ~2028), UK fourth (live since 2026-06-02
but Wave 1 sector-restricted and with a zero-star open tier), **North America
never — there is no write-path mandate to adapt to.**

## Pattern 163 — Reading the agentic rails without betting the engagement on them

**The measurement (pass 44):** the unregulated agentic write path is **richer
than the regulated one by 20×** — `x402-foundation/x402` **6,882 ★ Apache-2.0**,
pushed 2026-12-22, now in a **Linux Foundation**-hosted foundation (July 2026);
`google-agentic-commerce/a2a-x402` **574 ★ Apache-2.0**; `qntx/r402` **155 ★**
with a **double grant** (`LICENSE-APACHE` + `LICENSE-MIT`, both canonical by
bytes); `daydreamsai/lucid-agents` **199 ★ MIT ✓**; `vishalmysore/ap2java`
**MIT ✓**; `aws-samples/sample-agentic-serverless-payments` **MIT-0** (947 →
cut **796 / `35fc34e76861`**).

**What to take and what to leave.**
- **Take the CONSENT MODEL.** AP2's signed-mandate shape (Intent/Cart, and
  v0.2's *"Human Not Present"* from 28 April 2026) is the best-specified
  statement of *what the human agreed to* on either side of the plane. **AP2
  moved to the FIDO Alliance**; treat the spec as stable.
- **Leave the SETTLEMENT RAIL** unless the client wants crypto. x402 settles
  machine-to-machine over HTTP 402; it does not touch a bank account and is not
  a PISP.
- 🔴 **Do not let it decide liability.** **AP2 puts dispute resolution out of
  scope.** The **Visa Rules** of 18 April 2026 reportedly make the cardholder
  answerable *"as if the Cardholder initiated the Transaction"*, with **no
  agent-specific dispute condition**; **Regulation E** does not reach an agent
  exceeding its mandate; **no CFPB or FTC guidance exists**. ⇒ **Signed intent
  is being standardised and loss allocation is not.**

🥇 **The composition that actually pays:** use **AP2's mandate object as the
internal consent schema** of Pattern 162, and bind it to a **regulated rail** via
`styx` or `upi-zero-link`. The client gets the agentic industry's authorisation
semantics on a rail a regulator recognises — **which is exactly the combination
neither half of the plane ships today.**

## Pattern 164 — Auditing a licence on this plane, where three machine channels disagree with each other

**Why a pattern and not a note:** on this plane a badge, a byte count and a
resolvable `HEAD` can all be green while the artefact is unusable. Pass 44
measured four distinct ways that happens.

1. **ENUMERATE the filename, never guess.** `ls-tree` on a blobless
   `--no-checkout` clone. Guessing scored 5 wrong of 28 in pass 43. This pass it
   found **`LICENCE`** bare (`apiplaybook/open-banking-brasil`), **`LICENSE.md`**
   (`tuatarapl/polish-api-aspsp-mock`), **two grants in one repo**
   (`qntx/r402`), and — on the Apache Software Foundation's own flagship —
   **`APACHE_LICENSETEXT.md` as a 749-byte POINTER with the real 12,387-byte
   grant at `LICENSE_RELEASE`.** A guess list of any length picks the wrong one.
2. **CUT, then compare.** This KB's MIT constant is **1,020 B /
   `fe2a9817987f`** (`agents/top.md`). Thirteen of fourteen MIT-family bodies
   reached it **from eleven distinct raw byte counts**. 🔴 **Never import a
   sister KB's constant** — `legal`'s is 1,022 / `21a2121221d2` and pass 43 lost
   a sealed prediction by carrying it across (`3043-R3`).
3. **A CUT MISS IS A FINDING.** `TBCBank/TBC.OpenBanking.Jws` cuts to **1,063 /
   `d81be8908a89`**, 43 B over the constant; `petafuel/styx`'s Apache body has
   **no `APPENDIX:` line**. **Both read clean on the badge.** And the Apache
   appendix strip is **ONE-WAY**: it reconciles a body that *extends* the
   appendix (`apache/fineract`, 12,387 → **9,007 / `f87b9863f290`**, exactly
   canonical) and is a **no-op** on one that deletes its header (`styx`,
   9,525 either way).
4. **READ THE GRANT PHRASE, NOT THE TITLE — with a word boundary.** Canonical
   bodies exist that never name themselves (`2059g-R2`), **and the title anchor
   does not merely miss them: `LIMITATION` contains `MIT`, so it fires on the
   MIT grant sentence itself.** A false positive from the wrong evidence is
   worse than a miss.
5. **Add the `ARCH?` cell.** Three rows on this plane resolve, read clean
   permissive grants, and are **archived** — including **Google/Apigee's
   reference implementation of Open Banking for Brazil**. `search/repositories`
   carries `archived` first-hand; **no HTML needed**, contrary to the
   nomination that asked for the cell.
6. 🔴 **Walk the audit to the SPEC, not just the SDK.** Eight Pix SDKs ship clean
   MIT over **three unlicensed repositories holding 3,188 ★ of Brazilian national
   payment infrastructure**. **Nothing in a package manifest takes an auditor
   there.**

Instrument: `compose/code/p44-the-write-path/writepath.py` — **17 gates, GREEN
17/17**, importable (`3043-R6`), inheriting `cut`/`cut_id`/`exists` from pass 43
rather than re-implementing them (`3042-R1`).

## Pattern 165 — Pricing an engagement on a plane whose open tier is rich, legal, and in the wrong place

**The commercial shape of the write path, by region, from pass 44's
measurements:**

| Region | What a studio can FORK | What it must BUILD | What kills the deal |
|---|---|---|---|
| **EMEA** | `styx` + `openbanking-aspsp` (**30 ★ permissive**) | conformance, PSR-dashboard migration | 🔴 starting from the 235 ★ AGPL reference on a network-served service |
| **LATAM** | `o2b2-auth-server`, 6 Efí SDKs, `banco-mcp` (**all MIT ✓**) | Pix Automático mandate lifecycle | 🔴 the **spec at the root grants nothing**; 3 of the best-known blocks are **archived** |
| **APAC** | effectively nothing (2 of 7 clean MIT) | the whole mandate lifecycle | ⚠️ treating a 4-month-old hackathon tier as substrate |
| **UK** | nothing — **4 repos, 0 ★** | everything, against a live scheme | ⚠️ Wave 2 timing is **unsettled** (H2 2026 vs 2027) |
| **North America** | nothing on bank rails | the **policy layer** the card rules leave to the account holder | 🔴 selling "build to the mandated interface" — **there is none** |

**The pricing rule this plane teaches:** on a compelled interface, **the open
tier is poorest exactly where the regulation is densest**, so the fork-versus-
build ratio inverts relative to market size. **Price EMEA and the UK as build
engagements with a compliance surface; price LATAM as a fork engagement with a
legal review at the root; price APAC as a build engagement against demonstrated
demand; and price North America as a contract-and-policy engagement, because its
write path is private network rules rather than an API.**

📌 **And say the licence sentence before the architecture is drawn, not after.**
On this plane the star order and the licence order are inverted in three regions
out of five.

## Pattern 166 — The payer-facing revocation surface, built on the one scheme-grade implementation that exists

**Problem.** A bank or AISP must let a customer see and stop every ongoing
authority over their account. The UK CEG specifies the screen; Brazil's Open
Finance requires it in the institution's own app; §1033 requires access to end
immediately on request. **No open-source financial consent dashboard exists**
(measured: `consent dashboard` → 255 repos, head is an eMule fork; `consent
management platform` → 299 repos, all adtech).

**Wiring — three repositories, all permissive, all licence-verified this pass:**

1. **Consent store** — `github.com/microsoft/Consent-Package` (**MIT**, 1,141 B).
   Gives you consent records, scopes, expiry and withdrawal as a data model.
   🔴 **Take the CODE only: `LICENSE_DOCS` is CC-BY-SA-4.0 (20,138 B)** — do not
   paste its documentation into a client deliverable.
2. **Scheme-grade consent lifecycle** — `github.com/mojaloop/thirdparty-sdk` +
   `thirdparty-api-svc` (**Apache-2.0 by 616-byte application notice**, 1 ★ each).
   Account linking, consent grant and **revocation**, already modelled the way a
   scheme models it. 🔴 **Do NOT start from `thirdparty-api-bc` — DEPRECATED and
   archived.** Expect your SCA/licence scanner to report `NOASSERTION`; attach the
   616-byte notice to the architecture decision record pre-emptively.
3. **System of record** — `github.com/apache/fineract` (**Apache-2.0**, via
   `LICENSE_SOURCE`). Holds the standing instruction being revoked.
   🔴 If you vendor a **release** rather than the source, your third-party
   obligations are in `LICENSE_RELEASE` and are **not enumerable until you run the
   `generateLicenseReport` Gradle task** — run it in CI and commit the output.

**Do NOT wire in** `OpenBankProject/OBP-Hola` for a SaaS product: it is
**AGPL-3.0** (34,523 B, verified). Fine for an in-bank deployment, fatal for a
multi-tenant consent service unless the client accepts network copyleft.

**Acceptance criteria are written by the regulator, which is the rare part:** the
UK CEG (AIS consent dashboard, v4.0 draft1, 2026-03-18) gives you the *manage*
control, the revoke-or-reconfirm choice, the ASPSP access dashboard and the CBPII
dashboard. **Test against the guideline, not against a story.**

## Pattern 167 — The carve-out engine: what a revocation does NOT reach, per rail

**Problem.** Every region says revocation is "immediate". None of them means the
same thing, and the question a payer actually asks — *"what about the debit due
tomorrow?"* — has a different answer per rail. A revocation product that answers
it wrongly fails in the direction of taking money after being told to stop.

**The table the engine encodes (measured pass 45, every row a published rule):**

| Rail / regime | Revocation takes effect | What it does NOT reach |
|---|---|---|
| **Pix Automático (BR)** | immediately on the authorisation | 🔴 **schedules due the SAME DAY**; a scheduled charge is cancellable only **until 23:59 the day before** |
| **PSD2 art. 64 (EU)** | up to the point of **irrevocability** | any payment already past irrevocability; **the EBA states no cancellation mechanics exist** (Q&A 2024_7017) |
| **CFPB §1033 (US)** | immediately, deletion as default | — but the authority **also dies by itself at one year** unless renewed |
| **UPI AutoPay (IN)** | per NPCI mandate lifecycle | unmeasured — `3045-G1`, and the AA/DPDP consent-manager precedence is unresolved |

**Build.** A pure function `reach(rail, mandate, now) → {cancelled[], surviving[]}`
with the carve-outs as data, not code, plus a per-rail fixture suite. **Brazil is
the only jurisdiction where this can be tested for correctness rather than argued
about, because it is the only one that publishes the boundary** — so build and
validate on Pix Automático first, then generalise.

**Sell it as** the thing that stops the support ticket "I cancelled and you still
took the money", which is a complaint with a regulator attached in all four
regions.

## Pattern 168 — The renewal clock (North America only, and nobody has open-sourced one)

**Problem.** §1033 makes a third-party authorisation **expire after one year**,
renewable. This is the only revocation-by-timeout in the world and it is a
*product* requirement disguised as a compliance clause: every US aggregation
product needs a pre-expiry notice, a renewal journey, and evidence that access
actually stopped on the day the authority lapsed.

**Wiring.** `microsoft/Consent-Package` (MIT) for the record and its expiry field;
`github.com/gvdiniz/consent-tracker` (MIT, 1,056 B) or
`github.com/Royalpuskar/consent-ledger` (MIT, 1,077 B) as a reference for
expiry-and-revocation policy at toy scale — **read them, do not depend on them**
(1 ★ each). The clock itself is ~200 lines and does not exist in the open.

🔴 **Scope caveat that must appear in the proposal:** the §1033 compliance
schedule is **enjoined and under reconsideration**, with a replacement proposal at
OIRA since 2026-08-06 and two incompatible published compliance dates
(2026-04-01 phase-in; 2026-06-30 after a court order). **Price the clock as
build-now-activate-later**, and say why in writing.

## Pattern 169 — The licence cut, anchored to the LAST clause (supersedes the cut step of Pattern 24 and Pattern 158)

**Why it changed.** Pattern 24 and Pattern 158 cut licences at the head: match the
canonical opening, compare the byte count, decide. **Pass 45 broke that with two
files that are identical at the head and opposite in meaning.**

**The procedure, in order, with the fixtures that prove each step:**

1. **Enumerate, never guess.** `git clone --filter=blob:none --no-checkout` then
   `git ls-tree HEAD --name-only | grep -iE '^(licen[cs]e|copying|notice|unlicense)'`.
   **Fixture: `apache/fineract` — 7 guessed spellings returned 0 files; one
   enumeration returned `LICENSE_SOURCE`, `LICENSE_RELEASE`, `NOTICE_SOURCE`,
   `NOTICE_RELEASE`.**
2. **Read the bytes.** `raw.githubusercontent.com/<slug>/<default-branch>/<file>`.
   Positive control: a real file returns **200**. Negative control: an invented
   filename returns **404**. 🔴 **Never use `curl -sI https://github.com/<slug>`:
   it returns 403 for a real repository and 403 for an invented one.**
3. 🥇 **Cut at the LAST clause, not the first.** For MIT, require the liability
   sentence (`IN NO EVENT SHALL…`), not just `MIT License`.
   **Fixture: `Ritu-parna-j/mandate-mirror` — 687 B, header says MIT, grant
   intact, `IN NO EVENT SHALL…` ABSENT.** A head-anchored cut passes it.
4. **Treat a sub-1,000-byte file that names a licence by URL as an APPLICATION
   NOTICE, i.e. permissive-and-decidable, not as an absence.**
   **Fixture: `mojaloop/thirdparty-sdk/LICENSE.md`, 616 B, Apache-2.0.**
5. **Never assert from size.** **Fixture: three AGPL-3.0 files at 34,519 /
   34,523 / 35,140 B; two Apache-2.0 files at 11,345 / 11,358 B where the short
   one is short BECAUSE IT COMPLIED** with the appendix instruction.
6. **Word-boundary every uppercase needle** (`MIT` inside `LIMITATION`).

## Pattern 170 — Probing a plane whose vocabulary belongs to someone else

**Problem.** Before quoting a client "there is nothing open source for this", you
have to distinguish *empty* from *unsearchable*. On the revocation plane the three
obvious probe words are each owned by a different industry, so every probe returns
a busy list and none of it is yours.

**The gate, three greps and a read:**

1. **Probe the term, then READ the head of the list** — do not count it.
   `revocation` → 2,808 repos, **16 of the top 20 are PKI**; `consent management
   platform` → 299, **all adtech**; `VRP` → 10,842, **vehicle routing AND bug
   bounty simultaneously**.
2. **Probe the PERIPHRASIS nobody else wants.** `mandate cancellation` → **3
   repos** and all three are on-plane. **The small number is the good signal**
   (`legal` `3047-R4`).
3. **Probe the expansion, never an acronym under five characters** (`44-R1`) —
   and note that under five characters there may be **no single captor to
   subtract**.
4. **Probe in the language of the market** (fifth reproduction): the Brazilian
   mechanism is findable as *revogação / cancelamento do Pix Automático* and not
   otherwise.
5. **Write the zero down.** `standing order cancellation` → **0 repositories**.
   A measured zero is a finding; an unrun query is not.

## Pattern 171 — The notified-revocation receipt: the artefact Wells Fargo just made load-bearing and nobody has built (North America, Global)

**The duty.** Wells Fargo's Online Access Agreement **§15, effective 2026-11-24**,
reportedly runs a customer's liability for an AI agent's transactions **until the
bank is NOTIFIED that authorisation is revoked** — not until the agent is switched
off. Citi is reported to have followed. **The burden of proving notice sits with
the customer.** Pass 45 measured that the open tier builds agent-authority
revocation (**552 ★**) and payment-mandate revocation (**1 ★**); pass 46 measures
that **nothing records the NOTICE.**

**Wire it from parts that exist, all permissive:**

1. **Revocation trigger** — [`zalando-incubator/agentic-identity-broker`](https://github.com/zalando-incubator/agentic-identity-broker)
   (85 ★, **MIT 1,067 B `3baf0ed60987`**). Its OAuth2 delegation + consent
   management already models grant and withdrawal; emit a domain event on
   withdrawal.
2. **Canonical record** — [`harpd-dev/agent-transaction-audit-schema`](https://github.com/harpd-dev/agent-transaction-audit-schema)
   (4 ★, **MIT 1,062 B `4f4d42c88bc3`**). It normalises x402/MPP/AP2 into one
   audit record. **Add one field it does not have: `authority_revoked_notice`
   = {`notified_at`, `notified_to`, `channel`, `receipt_hash`}.**
3. **Non-repudiation** — AP2's mandate/receipt machinery
   ([`google-agentic-commerce/AP2`](https://github.com/google-agentic-commerce/AP2),
   3,311 ★, **Apache-2.0 11,359 B `b1d2870f1a00`**). Sign the revocation notice
   the same way AP2 signs a Payment Mandate, so it verifies under the spec's own
   `### Dispute` steps.
4. **Account of record** — [`apache/fineract`](https://github.com/apache/fineract)
   (2,751 ★, **read `LICENSE_SOURCE` 12,315 B `7e3b13f42d05`**) holds the mandate
   and the balance the agent spends from.

**Deliverable.** A timestamped, signed, independently verifiable receipt reading
*"authority for agent X was revoked at T and the institution was notified at T+δ
through channel C"* — and a reconciliation report of every transaction that
settled after T. 🔑 **This is the single most directly sellable artefact this KB
has measured in six passes: the duty is in force, it is contractual rather than
regulatory (so no one is waiting for a rulemaking), the burden is explicitly on
the customer, and the open tier contains every component except the receipt
itself.**

⚠️ **Licence boundary:** all four components are MIT or Apache-2.0, so the client
owns the result outright. **Do not pull `attestix` into this recipe** — see
Pattern 173.

## Pattern 172 — The control ledger: EMEA's "whoever exercises control" test, made into evidence (EMEA, Global)

**The duty.** Payments Europe's position is that liability should rest with
**the institution or individual exercising control over the relevant function or
decision** — and `legal` pass 49 measured the EU AI Act anchoring the deployer's
log duty *"insofar as the logs are under their control"*. 🔑 **Two planes, two
instruments, one test: CONTROL. Nothing in the open tier records it.**

**Recipe.**

1. **Capability scoping** — [`Raj-glitch-max/atlas`](https://github.com/Raj-glitch-max/atlas)
   (142 ★, **Apache-2.0 11,347 B `447e21005671`, REFLOWED — canonical words,
   safe**). Scoped, attenuable tokens bound to SPIFFE identity: an attenuable
   token *is* a machine-readable statement of how much control was handed over.
2. **Authority envelope** — [`agent-passport-system`](https://github.com/agent-passport-system/agent-passport-system)
   (161 ★, **Apache-2.0 10,768 B `c6276a9c8c67`**) for scoped delegation +
   enforcement.
3. **Policy decision point** — `open-policy-agent/opa` (already verified in this
   KB, Pattern 133's stack) to evaluate, per transaction, **which party's policy
   was binding at the moment of the act**.
4. **Emit a control record per decision**: `{actor, scope, attenuation_chain,
   policy_version, decided_by, timestamp}`.

**Deliverable.** A per-transaction ledger answering *"who was exercising control
over this decision"* in the exact terms the region's supervisors use. **Sell it
before PSD3/PSR applies** — this KB has recommended the liability-allocation
evidence trail for EMEA since pass 38; Pattern 172 is that trail with the control
test made explicit.

⚠️ **`3046-G4`:** PSD3/PSR status disagrees across sources. **Scope this as
anticipatory evidence work, never as compliance with an applicable rule.**

## Pattern 173 — The word diff: the licence gate that separates REFLOWED from REWORDED (fleet-wide, all industries)

**Why.** This pass measured three files all badged Apache-2.0: one byte-identical
to the canonical form, one **reflowed** (`atlas` — line wrapping only, zero words
changed, legally identical), one **reworded** (`attestix` — three word-level
departures, one inside **§4(d)**). **Byte length flags the reflowed and the
reworded equally; `sha256` says all three differ.** Length and hash cannot make
this distinction. A word diff can.

**The gate, in order:**

1. **Enumerate** the licence filename with `ls-tree` on a blobless clone — never
   guess spellings. *(Pass 45 and this pass both caught `apache/fineract` this
   way; a 7-spelling probe returns "NO LICENCE" on Apache's flagship.)*
2. **Suppress below 900 B** — a short file is a pointer or a receipt, not a grant
   (anchored ladder v3; it fired on `mojaloop/pisp-project`'s 756 B this pass).
3. **Normalise whitespace, then diff the WORDS** against a reference form, where
   the reference is one reproduced byte-identically by **≥ 3 independent
   projects** (here `c71d239df917`, reproduced by `a2a-x402`,
   `a-comm-evidence-protocol`, `syft` and `OpenLineage`).
4. **Classify:** 0 word differences ⇒ **REFLOWED, safe**. ≥ 1 word difference ⇒
   🔴 **REWORDED — read the changed clause and name it**.
5. **Diff `LICENSE_SOURCE` against `LICENSE_RELEASE`** wherever both exist.

**Shipped** with its adversarial test in `compose/code/p46-the-word-diff/`: the
gate is proven against a planted defect (a single word changed inside §4(d) of a
throwaway copy) **and** against `atlas`, which it must pass as safe. **A gate that
has never caught a planted defect is not a gate.**

## Pattern 174 — Fork Internet Court's router, never its `vendored/` tree (Global)

**The trap.** `internet-court/internet-court-skill` is **7,380 ★** and badged
**`NOASSERTION`**. Its bytes are **MIT, 1,542 B `dd02d7a872ad`** — and the first
170 bytes are a carve-out:

> *"This MIT license applies ONLY to the Internet Court–authored parts of this
> package: the root `SKILL.md` router, `README.md`, and everything under
> `integrations/`. It does NOT apply to anything under `vendored/`."*

`vendored/` carries skills from **33 consortium members** (GenLayer, MetaMask,
OKX, NEAR, Starknet, Kleros, Privy, 1inch, BNB Chain, …), **each under its own
licence with its own `LICENSE` file**, plus a `NOTICE.md` per-component manifest.

**The recipe.** Take the **router and `integrations/`** under MIT — that is a real,
permissively licensed six-layer map of agentic commerce, and it is the best
starting artefact on this plane. **Then replace `vendored/` with your own
integrations**, or review all 33 licences individually. 🔴 **A studio that forks
the repository wholesale inherits 33 licence reviews, not one** — and `legal`
pass 49 measured the same shape in `tractorjuice/arc-kit` (one repo, three
regimes). **Here it is one repo and up to 34.**

🔑 **And know what you are buying: Internet Court routes to a judge the parties
pick (GenLayer, Kleros, UMA) and allocates no loss. It is forum selection, not
liability allocation.** For a regulated payment it answers nothing — the
adjudicator it names has no authority over a bank. **Use it for agent-to-agent
commercial disputes; do not sell it as a Reg E, PSD3 or Pix answer.**

## Pattern 175 — The art. 9 disclosure register: turn an SBOM platform into evidence a court will accept (EMEA, with a LATAM variant)

**Problem it solves.** From 9 December 2026 a bank's model is a *product*. On a
plausible claim a court can order disclosure of **"relevant evidence that is at
the defendant's disposal"** (PLD art. 9(1)), and **failure to disclose presumes
the product defective** (art. 10(2)(a)). An SBOM answers *"what is in it"*. The
court asks *"what do you hold bearing on whether it was defective"*. **Nothing
open bridges the two** — measured this pass across five probes, zero repositories.

**Wire it together.**

1. **Generate** — `anchore/syft` (Apache-2.0, 11,357 B `c71d239df917`) in-process
   at build time; `aquasecurity/trivy` (Apache-2.0, same bytes) as the CI gate.
   Emit CycloneDX per release.
2. **Hold** — `DependencyTrack/dependency-track` (Apache-2.0, 11,357 B
   `b40930bbcf80`) as the standing register. It already has the server, schema,
   API and UI; do not rebuild it.
3. **Extend** — add two entities Dependency-Track does not have:
   - `Defect` — a claim or incident, with the alleged harm and the date.
   - `DefectEvidence` — a join from `Defect` to a specific `Component@version`,
     plus the design documents, test records and model-card fields relied on.
4. **Model provenance** — `cisco-ai-defense/model-provenance-kit` (Apache-2.0,
   11,357 B `c71d239df917`) for the AI-specific half: which weights, which data,
   which training run. An SBOM will not tell you this.
5. **Express** — serialise a disclosure bundle with `trungdong/prov` (MIT,
   1,142 B `79ac56d179c4`), the W3C PROV model, so the bundle has a schema rather
   than being a zip of PDFs.
6. **Honour recital 42** — the duty extends to documents you must **create *ex
   novo*** by compiling material already at your disposal. ⇒ Build the
   *compilation step* as a first-class report generator, not an export button.
   **This is the requirement teams miss.**
7. **Protect** — art. 9(5) preserves trade secrets and art. 9(3)–(4) impose
   necessity and proportionality. Tag every field with a confidentiality class at
   write time so the proportionality argument can be made per field, in court,
   without a re-review.

**LATAM variant.** In Brazil the Consumer Defence Code has imposed strict
liability and permitted burden reversal since 1990, generally rather than through
enumerated triggers. ⇒ **Ship the same register, but do not gate it on an art. 9
order** — there may not be one, and the reversal is not conditioned on the three
PLD triggers. The register is the defence either way.

🔴 **Do not promise art. 9 compliance on this stack alone.** The primary text was
not read at source this pass (`eur-lex` `ENOTFOUND`, 39th consecutive pass); the
article wording is from two independent reproductions via search extract. **Have
counsel confirm the article text before any client commitment.**

## Pattern 176 — The licence gate, corrected: anchor on the TITLE, never on a keyword in the body (fleet-wide, all industries)

**Copy this to every industry KB. It replaces any body-wide keyword ladder.**

**The defect.** The three GNU licences **name each other in their own body text**,
measured this pass:

| File | names "GNU General Public License" | names "Affero" | names "Lesser" |
|---|---|---|---|
| GPL-3.0 (35,144 B) | 11 | **3** | **1** |
| AGPL-3.0 (34,523 B) | **5** | 14 | 0 |

⇒ **No grep order is safe.** Check GPL first and every AGPL file reads as GPL;
check AGPL first and every GPL file reads as AGPL. This pass's v1 gate returned
**`LGPL` for a plain GPL-3.0 file** (`e-m-b-a/emba`) by matching line 673 —
*"use the GNU Lesser General Public License instead of this License"* — inside
GPL-3.0's own closing paragraph. **The badge was right and the instrument was
wrong.**

**The recipe.**

```bash
# 1. EXISTENCE is decided by ls-remote, never by search.
#    A 422 from search/repositories `repo:` is returned IDENTICALLY for a repo
#    that exists and one that never did; `repo:` resolves only for repositories
#    attached to the session. Measured this pass.
git ls-remote "https://github.com/$R" HEAD >/dev/null 2>&1 || exit  # absent

# 2. BYTES come from raw.githubusercontent.com. `curl -sI` on github.com
#    returns 403 for a real repo AND an invented one (3045-G9) — useless.
#    Enumerate spellings; treat only 404 as absence, anything else as UNKNOWN.
for br in main master; do for f in LICENSE LICENSE.md LICENSE.txt LICENCE \
    COPYING LICENSE-APACHE UNLICENSE NOTICE LICENSE_SOURCE LICENSE_RELEASE; do
  code=$(curl -sSL -o L -w '%{http_code}' "https://raw.githubusercontent.com/$R/$br/$f")
  [ "$code" = 200 ] && { wc -c <L; sha256sum L; }          # record BOTH
  [ "$code" != 200 ] && [ "$code" != 404 ] && echo "UNKNOWN: HTTP $code, NOT an absence"
done; done

# 3. IDENTITY comes from the TITLE LINE only — first ~1200 bytes, whitespace
#    collapsed. Affero before Lesser before GPL, because AGPL's and LGPL's
#    titles both contain "GENERAL PUBLIC LICENSE".
```

**Three rules the gate must enforce, each paid for by a measured error:**

1. **Length is not identity, and equal length is not identity either.** Two
   Apache-2.0 files of **exactly 11,357 B** differ by **four bracket characters**
   in the Appendix. Seven distinct lengths were measured for one licence this
   pass: 10,862 / 11,340 / 11,344 / 11,357 / 11,358 / 11,476 / 11,552.
   ⇒ **Record length AND hash, and treat a hash inequality as "look", not
   "different licence".**
2. **A short file is a pointer, not a grant.** `virattt/ai-financial-agent` serves
   **552 B** that is the Apache *application notice* — and names **"Vercel, Inc."**
   as holder. **Suppress the verdict; do not record Apache-2.0.** Floor: a file
   under ~900 B claiming Apache or GPL is a pointer until proven otherwise.
3. **Never score a prediction before its denominator closes.** This pass wrote
   `47-P7` down as REFUTED on 6 repositories and it was a **HIT** on 12.

## Pattern 177 — The two-qualifier briefing: why an AI Act compliance programme is dangerous under the PLD (EMEA, client-facing)

**Use this with any EU bank that says "we are AI Act compliant".**

Both instruments condition a duty on **possession** of the evidence, in nearly the
same words. **The consequences are opposite.**

| | AI Act art. 19(1) / 26(6) | PLD art. 9(1) + 10(2)(a) |
|---|---|---|
| Wording | "to the extent such logs are **under their control**" | "relevant evidence that is **at the defendant's disposal**" |
| Retention | **6 months** minimum (art. 19(1)) | no period — the limitation clock governs |
| You do not hold it | duty does not reach it | **defectiveness presumed** |
| Sanction | administrative penalty | **the claim is lost** |
| Financial-sector carve-out | **yes** — art. 19(2) and art. 26(6) ¶2 remit financial entities to Union financial law (`legal` p50, `50-L5`) | **none located** |

**The brief, in four sentences a client will act on.**

1. Under the AI Act, *not holding* a log narrows your exposure. Under the PLD it
   **decides the case against you**. A retention policy tuned to the first is a
   liability under the second.
2. The AI Act's six-month floor is **not** a PLD ceiling. The PLD has no retention
   period at all; what governs is how long a claim can be brought.
3. **Recital 42** obliges you to *create* documents by compiling material you
   already hold. An "we don't produce that report" answer fails.
4. Your financial-sector carve-out does not travel. The AI Act remits bank logs to
   Union financial law; **the PLD does not remit anything to anyone.**

🔵 **Deliverable:** a two-column retention map — every model artefact against both
instruments, with the **longer** of the two clocks applied and the art. 9(5)
confidentiality class recorded per field. Build it on Pattern 175's register.

## Pattern 178 — The retention-schedule resolver: the artefact AI Act art. 19(2) requires and nobody has built (EMEA, client-facing)

**The gap, measured:** `regulatory retention mapping` → **0 repos**.
`record retention policy engine` → **0**. `mifid record keeping` → **0**. The one
adjacent tool, `aryanpatel142006/shredsafe`, is **unlicensed** and has one commit.

**What it resolves.** AI Act art. 19(2) / 26(6) ¶2 do not give a period; they
hand the duty to "Union financial services law". The resolver turns that into a
number.

```
input:  { system: high-risk AI, entity_type, jurisdiction, role: provider|deployer }
step 1  is the entity a financial institution subject to internal-governance
        requirements under Union financial services law?
          no  -> art. 19(1): >= 6 months, CONDITIONED on "under their control"
          yes -> step 2
step 2  which instrument governs the entity?  (investment firm -> MiFID II;
        credit institution -> CRD; ICT register -> DORA)
step 3  emit { period, ceiling, artefact: "documentation", supervisor }
          MiFID II -> 5 years, extensible to 7 on request, HARD CAP 7
output: a retention schedule + the immutable-store policy to enforce it
```

**Wire it from:**
- **Rules as code** — fork [`bwbadger/mifid2-rts`](https://github.com/bwbadger/mifid2-rts)
  (**BSD-3-Clause**, 1,512 B `002c9399b8a8`, 18 ★) for the MiFID II RTS
  structure. ⚠️ **Last pushed 2018-06-17** — treat it as a *schema donor*, not a
  dependency, and vendor it.
- **Evidence store** — [`linus10x/agent-evidence-ledger`](https://github.com/linus10x/agent-evidence-ledger)
  (**MIT**, 1,071 B `037df8cb655d`) for the append-only, tamper-evident log.
- **Control mapping** — the **AGPL tree only** of
  [`intuitem/ciso-assistant-community`](https://github.com/intuitem/ciso-assistant-community).
  🔴 **Never fork it wholesale** — see Pattern 181.
- **Frame** — `pandas-dev/pandas` (BSD) to assemble the schedule.

**Why Globant can ship it:** every component above is BSD or MIT except the
optional AGPL control-mapping layer, which is separable.

## Pattern 179 — The two-clock briefing: why an AI Act programme understates a bank's duty by a factor of ten (EMEA, client-facing)

A one-session deliverable for a regulated client who believes AI Act compliance
is the obligation. Put these side by side and let the client read the gap.

| | What the AI programme assumes | What actually governs |
|---|---|---|
| Source | AI Act art. 19(1) | art. 19(2) → Union financial services law |
| Period | **6 months** | **5 years → 7 on request, capped at 7** |
| Artefact | machine logs | **"documentation kept under" financial law** |
| Supervisor | AI authority | **the financial supervisor — already theirs** |
| Deadline | Annex III high-risk deferred to **2 Dec 2027** (Reg. (EU) 2026/1744) | **the record-keeping duty is in force now** |

**The closing line:** *the deferral moved the commercial clock, not the
retention clock. The AI Act's own carve-out points at an instrument you have
been under for years, and its period is ten times longer.*

⚠️ **Mark the deck secondary-grade.** No primary text was read this pass; every
non-GitHub host was blocked. **Verify every number against EUR-Lex and ESMA
before it goes to a client.**

## Pattern 180 — The licence gate, v5.3: title first, structure as a labelled fallback, and a refusal to answer when the bytes do not support one answer (fleet-wide, all industries)

**Supersedes the cut step of Pattern 24, Pattern 158, Pattern 169 and Pattern
176.** Implementation: `compose/code/p48-the-duty-that-changes-law/licence.py`.

```
1  DEP-5 manifest?        >= 3 "License:" lines      -> MULTI-DEP5:n, STOP
2  prose per-directory map? scoping language AND
   (>= 2 licence families OR a commercial grant)     -> MULTI-PROSE:n, STOP
3  title in first 40 non-empty lines?                -> that family
   3a GNU family: read the version from the line
      AFTER the title, accepting "June 1991",
      "29 June 2007" and "19 November 2007"
   3b Apache but < 5,000 B -> SUPPRESS: it is the
      APPLICATION NOTICE, not the 11,357 B grant
4  no title anywhere? clause structure, LABELLED     -> BSD-3/BSD-2 TIER=structure
5  otherwise                                         -> UNKNOWN
```

**Each step exists because a real repository broke the step before it:**

| Step | Repository that forced it |
|---|---|
| 1 | `ceph/ceph` — 29 licences in one `COPYING` (`legal` p50) |
| 2 | **`intuitem/ciso-assistant-community`** — AGPL + MIT + Commercial, by directory; the ladder returned a flat `MIT` |
| 3a | `fit2cloud/riskscanner` — GPL-2.0 published as GPL-3.0 (`legal` p50); LGPL-3.0 read as bare `LGPL` here |
| 3b | `virattt/ai-financial-agent`, `LetzCodeLuxembourg/k8s-eu-audit` — 552 B and 747 B Apache *notices* |
| 4 | **`lballabio/QuantLib`** — BSD-3 with **no title anywhere**, behind 205 lines of copyright roster |

**Two mandatory harness rules, both learned the hard way this pass:**
1. **Fetch bytes to a FILE, never to a shell variable.** `$(curl …)` strips every
   trailing newline; Apache read **11,356** against canonical **11,357**, which
   would have silently broken every cross-pass byte comparison in the fleet.
2. **Put a known-canonical control in every batch** (`TauricResearch/TradingAgents`
   = Apache-2.0 at exactly 11,357 B). **Without it an off-by-one is invisible.**

## Pattern 181 — Reading an open-core trap before you fork it (fleet-wide, all industries)

`intuitem/ciso-assistant-community` is the most attractive system on the DORA
plane: 4,817 ★, pushed today, head of `dora compliance` (410 repos), and it does
what a DORA/AI Act evidence engagement needs. **Its badge is `NOASSERTION` and
its 965 B `LICENSE.md` is a map, not a grant.**

```bash
# 1. never trust the badge, and never trust the FIRST licence name in the file
curl -sfL -o LIC https://raw.githubusercontent.com/<slug>/<branch>/LICENSE.md
# 2. look for SCOPING language before classifying
grep -Ei 'files within the|directory are released under|variously licensed|outside the top-level' LIC
# 3. look for a commercial carve-out explicitly
grep -Ei 'Commercial (Software )?License|proprietary|valid contract' LIC
# 4. if either hits: there is NO single verdict. Enumerate per directory.
```

**The rule for a studio:** a repository whose licence file names a **directory**
is an open-core product. **Fork the permissive subtree, never the repository.**
For this one: the AGPL tree is usable with network-copyleft accepted; the
top-level **`enterprise/` directory is proprietary and off-limits** without a
contract with intuitem.

## Pattern 182 — Pinning the artefact you actually ship, on a project with two grants (fleet-wide; measured on Apache Fineract)

`apache/fineract` serves **no `LICENSE`**. It serves `LICENSE_SOURCE` (12,315 B)
and `LICENSE_RELEASE` (12,387 B), and the release file **enumerates nothing**.

```bash
# day one of any Fineract engagement
./gradlew generateLicenseReport          # the binary's manifest does not exist until this runs
cp -r build/reports/licenses  artefacts/licenses-$(git rev-parse --short HEAD)/
sha256sum artefacts/licenses-*/**        # pin it
```

**Three reasons this is not housekeeping:**
1. `LICENSE_RELEASE` says the third-party list lives in a `licenses` directory
   *"if the `generateLicenseReport` Gradle task has been run"*. **If nobody runs
   it, the artefact you deploy has no licence manifest at all.**
2. The generated report **is retention evidence** — exactly the documentation
   art. 19(2) remits to financial law. The build step and the compliance duty are
   the same step.
3. **Fork the source and you know your dependencies by name; ship a build and you
   do not.** Pin the report to the commit, archive it with the build, and keep it
   for the *financial* retention period, not the AI Act's six months.

## Pattern 183 — Probing a plane whose entire vocabulary is sub-five-character acronyms (fleet-wide, all industries)

**Measured on this plane: all three core acronyms are unusable at once.**

| Acronym | Intended | Repos | Actual captor |
|---|---|---|---|
| `roi` | Register of Information (DORA) | 32,764 | **Return On Investment** |
| `crd` | Capital Requirements Directive | 10,382 | **Custom Resource Definition** (Kubernetes) |
| `worm` | Write Once Read Many | 17,599 | **the wormhole** (23,177 ★) |

**The procedure, which `44-R1` now predicts rather than explains:**
1. **Count the characters before you run the probe.** Under five → do not run it.
2. **Expand to the full phrase** — `register of information` (35 repos) is a
   usable probe; `roi` (32,764) is not.
3. **Pair the expansion with a regime word** — `dora register of information`.
4. **Never probe a qualifier word.** `disposal` → 4,645 repos, headed by
   **RxJava stream teardown**, though it is the operative word of PLD art. 9(1)'s
   *"at the defendant's disposal"*.
5. **Check for an intra-industry homonym.** `retention` means **keeping records**
   *and* **keeping customers**, both native to finance — `audit log retention`
   is headed by a **customer-analytics** tool at 955 ★. **A census cannot
   separate senses that both belong to the client's own industry.**
6. **Expect the paperwork captor.** Any probe built from commercial-contract
   vocabulary returns boilerplate dumps: `Rastaman4e/-1` (NiceHash Terms of Use,
   87 ★) now heads **both** `product liability` (pass 47) and `records management
   regulatory` (this pass).

**Deliverable for an engagement lead:** when a plane's vocabulary is acronymic,
**say so in the discovery estimate.** A structurally unsearchable plane costs
more to survey and will return a thinner open tier — not because the tier is
thin, but because the probes cannot reach it.
