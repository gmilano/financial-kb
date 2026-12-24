---
industry: financial
region: Global
updated: 2026-12-24
---

# Vertical Platforms — Financial Services

> Working systems to start from and put an agentic layer on top of — the
> Fineract-for-banking equivalent of Odoo for ERP or OpenMRS for health.
> Verification method is in `agents/top.md`.

## Pass 48 (2026-12-24) — the forkable systems that can hold a retention duty, and the flagship's grant depends on whether you fork or ship

**The brief asks this file for real systems to put an agentic layer on — the
Fineract-for-banking equivalent of Odoo for ERP.** This pass measured the
licence bytes of every candidate, and the headline is about the flagship.

| Platform | Repo | Licence (badge) | Licence (BYTES) | ★ | Pushed | What you can actually do with it |
|---|---|---|---|---|---|---|
| **Apache Fineract** | https://github.com/apache/fineract | Apache-2.0 | 🔴 **no `LICENSE`; `LICENSE_SOURCE` 12,315 B + `LICENSE_RELEASE` 12,387 B** | 2,754 | 2026-12-24 | Core banking: clients, loans, savings, real-time accounting, open APIs. **Forkable — with the artefact caveat below.** |
| **Open Bank Project** | https://github.com/OpenBankProject/OBP-API | AGPL-3.0 | **AGPL-3.0** 34,520 B `57c8ff33c9c0` | 1,748 | 2026-12-24 | RESTful open-banking API layer over a core. 🔴 **AGPL — network copyleft. For a client who will not open their fork, this is a blocker, not a licence.** |
| **CISO Assistant** | https://github.com/intuitem/ciso-assistant-community | ⚠️ `NOASSERTION` | 🔴 **MULTI-PROSE** 965 B — AGPLv3 + MIT + **intuitem Commercial** | 4,817 | 2026-12-24 | GRC: risk register, control mapping, audit evidence. **Head of `dora compliance` (410 repos).** See the trap below. |
| **MiFID II RTS, executable** | https://github.com/bwbadger/mifid2-rts | BSD-3-Clause | **BSD** 1,512 B `002c9399b8a8` | 18 | 🔴 **2018-06-17** | The RTS reporting rules as runnable code. **Permissive and genuinely on-plane — and untouched for 8½ years.** |
| **k8s-eu-audit** | https://github.com/LetzCodeLuxembourg/k8s-eu-audit | ⚠️ `NOASSERTION` | 🔴 **Apache NOTICE only**, 747 B — grant **not in the repo** | 12 | 2026-03-17 | Scans Kubernetes and maps findings to NIS2/DORA. **Do not build on it until the grant is resolved.** |
| **DORA Register of Information** | https://github.com/lesleyxyz/dora-register-of-information | Unlicense | **Unlicense** 1,211 B `6b0382b16279` | 1 | 2024-07-02 | A **spreadsheet**, not a system: a password-removed copy of the RoI template. Useful as a schema reference only. |

### 🔴 The Fineract caveat, stated for an engagement lead

`apache/fineract` serves **two** licence files and they differ in their
exceptions clause:

- **`LICENSE_SOURCE`** enumerates the non-Apache code **by name** — one MIT
  library (jQuery v1.7/v1.7.1), with its URL.
- **`LICENSE_RELEASE`** enumerates **nothing**. It points to a `licenses`
  directory that exists only *"if the `generateLicenseReport` Gradle task has
  been run."*

⇒ **Forking the source gives you a complete picture of what you are taking.
Shipping a build does not — and the manifest for the thing you deploy has to be
generated before it exists.** Put `./gradlew generateLicenseReport` in the
pipeline on day one of any Fineract engagement, and archive its output with the
build. **That artefact is itself retention evidence**, which is the whole point
of this plane.

### 🔴 The open-core trap, which reads as permissive

`intuitem/ciso-assistant-community` is the most attractive system on this plane:
4,817 ★, pushed today, head of `dora compliance`, and it does exactly what a
DORA/AI Act evidence engagement needs. **Its `LICENSE.md` is a per-directory
map, not a licence:**

> *"Source code in this repository is variously licensed under the GNU Affero
> General Public License (AGPL), or the intuitem Commercial License … All the
> files within the top-level `enterprise` directory are released under the
> intuitem Commercial Software License … requires a valid contract between the
> licensee and intuitem."*

**Three grants in one 965-byte file, scoped by directory, one of them
proprietary.** A single-verdict licence check — including this pass's own
detector before it was fixed — reports **`MIT`**, because MIT is the first
licence name the file mentions.

**Usable for Globant:** the AGPL tree, with the network-copyleft consequence
understood and accepted by the client. **Not usable:** `enterprise/`, at all,
without a commercial contract. **Never fork the repository wholesale.**

### What this pass did NOT measure, declared so nobody re-derives it

- **No ERP/CRM layer was re-measured.** Odoo, ERPNext, OFBiz and Dolibarr are
  covered in earlier passes; this pass's plane is retention, not ERP. The
  licence picture there is unchanged and **mostly copyleft** (Dolibarr GPLv2,
  ERPNext GPLv3), as pass 47 recorded.
- **No deployment was performed.** Every row above is catalogued by bytes and
  metadata. **Nothing here has been stood up and tested against a real core
  banking dataset** — the fleet's `G66-7` execution debt, now in its **32nd
  consecutive pass**.

## Pass 47 (2026-12-24) — the forkable systems on this plane are build-pipeline tools, not business systems, and the ERP layer the brief asks for is mostly copyleft

**The PLD makes a producer liable for a defective software product. The systems
that can be customised to discharge that duty are not financial systems at all —
they are release-engineering platforms.** Verified this pass, licence bytes cut.

### 1. Dependency-Track — the only one that is a SYSTEM rather than a CLI

https://github.com/DependencyTrack/dependency-track · **Apache-2.0**, bytes
**11,357 B `b40930bbcf80`** · 4,665 ★ · maintained

A server with a database, an API and a UI that holds a **standing register** of
every component in every version of every product you ship. ⇒ **This is the
closest open artefact to an art. 9 disclosure register.** Fork point: it records
*components*; the PLD asks about *defects*. Add a defect/claim entity that joins a
component version to an incident, and the register becomes evidence.

### 2. Trivy + Syft — the generators that feed it

https://github.com/aquasecurity/trivy (**Apache-2.0**, 11,357 B `c71d239df917`,
41,357 ★) and https://github.com/anchore/syft (**Apache-2.0**, 11,357 B
`c71d239df917`, 10,122 ★). Both permissive, both maintained, both embeddable.
**Use Syft in-process and Trivy at the gate.**

### 3. ScanCode Toolkit — licence and provenance of what you shipped

https://github.com/aboutcode-org/scancode-toolkit · badge **`NOASSERTION`**,
`NOTICE` **2,333 B `9049f9f2fca9`**, **no `LICENSE` at root** · 2,710 ★
🔴 **Adopt with advice**: the grant recites Apache-2.0 but is not in a file any
automated reader will find. **Get the grant confirmed in writing before vendoring
it into a client deliverable.**

### 4. The ERP / CRM layer — measured, and the permissive half is thin

The brief asks for systems "like Odoo" that can be customised with AI on top.
Measured this pass against the licence requirement:

| Platform | Licence | Forkable by Globant? |
|---|---|---|
| **Apache OFBiz** — ERP/CRM/e-commerce suite, accounting ledger included | **Apache-2.0** | ✅ **yes — the strongest permissive option on this list** |
| **Huly Platform** — projects, CRM, HR, tracker | **Apache-2.0** (per listing) | ✅ yes, verify at source |
| **Krayin CRM** — Laravel CRM | **MIT** (per listing) | ✅ yes, verify at source |
| **ERPSAAS** — Laravel double-entry accounting, Plaid bank feeds | **MIT** (per listing) | ⚠️ yes, but **solo maintainer** |
| **ERPNext** | **GPL-3.0** | 🔴 copyleft — read before vendoring |
| **Akaunting** | **GPL-3.0** | 🔴 copyleft |
| **Odoo** (community) | **LGPL-3.0** | 🔴 reciprocal — the canonical example is **not** permissive |
| **Opentaps** | **GPL-2.0** | 🔴 copyleft, and long stale |

🔴 **Licences in this table are as listed by the directories searched and were NOT
byte-verified this pass** — unlike every row in `agents/top.md` and
`repos/foundations.md` above. **Declared rather than implied.** Byte-verifying the
ERP tier is nominated for the next pass; it is four `raw` fetches.

🔑 **The brief's own example undercuts the brief:** Odoo, the archetype, is
**LGPL-3.0**. The ERP/CRM tier that a studio would actually fork for a bank is
**majority copyleft**, and the permissive half (OFBiz, Huly, Krayin) is where a
Globant engagement has to start.

### 🔴 The gap between what these do and what the rules require — that gap is the engagement

None of the systems above knows what a **defect** is. They know what a
**component** is. The PLD's art. 10(2)(a) makes failure to disclose a presumption
of defectiveness, so a bank's exposure is not "do we have an SBOM" but **"can we
produce, on a court's order, the material bearing on whether this model was
defective, including documents we have not yet written"** (recital 42).
**No open system does that, in any region.** That is a build, and it is the
clearest engagement this plane offers.

## Pass 46 (2026-12-24) — four forkable systems touch this plane; the one that adjudicates is crypto, and the one that holds the account has five licences

> The brief asks for the **Odoo / OpenMRS / Moodle** class — real systems a studio
> can fork and put an agentic layer on. On the delegation plane there are **four**,
> they sit at **different layers of the same transaction**, and none of them
> allocates a loss. Licences **enumerated then read as bytes**; method in
> `agents/top.md`.

| Platform | Repo | Licence (bytes) | ★ | ARCH? | Region | What a studio gets |
|---|---|---|---|---|---|---|
| **Apache Fineract** | [`apache/fineract`](https://github.com/apache/fineract) | 🔴 **no `LICENSE`; `LICENSE_SOURCE` 12,315 B `7e3b13f42d05` ≠ `LICENSE_RELEASE` 12,387 B `c86b4df35bc4`** | **2,751** | active, `develop` | Global | **The account the agent spends from.** Core banking: clients, accounts, loans, savings, a real ledger. The only platform here that can hold a regulated balance. |
| **Internet Court Skill** | [`internet-court/internet-court-skill`](https://github.com/internet-court/internet-court-skill) | 🔴 **badge `NOASSERTION`; bytes MIT 1,542 B `dd02d7a872ad` with a `vendored/` CARVE-OUT** | **7,380** | active | Global | **A ready-made six-layer agentic-commerce stack** with 33 consortium members' skills vendored in, plus forum selection. **Fork the router; you do NOT get the vendored skills under MIT.** |
| **Kleros v2** | [`kleros/kleros-v2`](https://github.com/kleros/kleros-v2) | **MIT**, 1,063 B `5a6e80b540a1`, canonical | 83 | active, `dev` | EMEA | **A deployed arbitration system** — juror staking, voting, evidence on IPFS, Curate. A named judge in Internet Court's own table. |
| **Mojaloop PISP** | [`mojaloop/pisp-project`](https://github.com/mojaloop/pisp-project) | ⚠️ **756 B — SUPPRESSED (< 900 B)**, `c655d345b00f` | 9 | 🔴 **stale, pushed 2026-02-15** | Global | Payment-initiation integration for Mojaloop. **The only forkable artefact named for the PISP role.** Ten months cold. |

### 🔴 The gap between what these do and what the rules require — that gap is the engagement

Every one of the four handles **authorisation and evidence**. **Not one of them
implements an allocation rule**, and the instruments measured this pass
(`intel/market.md`) now require exactly that:

- **North America** — Wells Fargo's Online Access Agreement **§15, effective
  2026-11-24**, makes liability run **until the bank is NOTIFIED that the agent's
  authority is revoked**. 🔑 **None of these four platforms emits a notified-revocation
  receipt.** Fineract can hold the mandate; it has no concept of *"and here is
  proof I told you I revoked it, timestamped."*
- **EMEA** — Payments Europe's position is that liability should rest with
  **whoever exercises control over the function or decision**. **None of the four
  records who held control at the moment of the act.**
- **APAC** — EPAA/HSBC's working group exists precisely because the legal
  ambiguity is unresolved; **there is nothing to implement yet.**
- **LATAM** — Brazil has the **mechanics** (Pix + Open Finance + a BCB-authorised
  ITP) and **no allocation rule at all.**

### 🥇 The forkable stack this pass actually recommends, and its licence boundary drawn exactly

**Fineract (`LICENSE_SOURCE`) for the account · AP2 for the mandate chain ·
`agent-transaction-audit-schema` for the normalised record · Kleros v2 only if
the client genuinely wants private arbitration.**

🔴 **Do NOT fork `internet-court` wholesale.** Its MIT covers *"the root `SKILL.md`
router, `README.md`, and everything under `integrations/`"* and explicitly **not**
`vendored/`, where each of 33 members' skills carries its own licence and its own
`LICENSE` file. **The 7,380 ★ is a consortium index, and a studio that forks it
inherits 33 licence reviews, not one.**

🔴 **And do NOT read `apache/fineract`'s `LICENSE`** — there isn't one (pass 45
established this, closing `3034-G3`). Read **`LICENSE_SOURCE` 12,315 B
`7e3b13f42d05`** if you fork, **`LICENSE_RELEASE` 12,387 B `c86b4df35bc4`** if you
ship a build. 🔴 **Pass 46's addition: they are not just different names, they are
different CONTENTS — +72 B and a different hash — so the two must be diffed, not
assumed equivalent.**

## Pass 45 (2026-12-23) — four forkable systems hold a mandate; not one of them ships the screen two regulators ordered

> The brief asks for the **Odoo / OpenMRS / Moodle** class — real systems a
> studio can fork and put an agentic layer on. On the revocation plane there are
> **four**, and the gap between what they do and what the rules require is the
> engagement. Licences **enumerated then read as bytes**; method in
> `agents/top.md`.

### 1. Apache Fineract — the system that actually holds the standing instruction
**`github.com/apache/fineract` · Apache-2.0 · `ARCH?` active**
🔴 **Licence is `LICENSE_SOURCE` (12,315 B) *and* `LICENSE_RELEASE` (12,387 B);
there is no `LICENSE`** — see `repos/foundations.md` this pass, which closes gap
`3034-G3`. Fineract is where a mandate, a standing instruction or a recurring
deposit lives in a real institution. **What it does not have is a payer-facing
revocation surface**; cancelling is an operator action through the admin API.
⇒ The fork is: expose cancellation as a *customer* right with an audit trail.

### 2. Mojaloop third-party (PISP) — the only scheme-grade consent lifecycle in the open
**`github.com/mojaloop/thirdparty-sdk` + `thirdparty-api-svc` · Apache-2.0 **by
616-byte application notice** · `ARCH?` active · **1 ★ each**
Account linking, consent grant, consent **revocation** — specified at scheme
level, implemented, deployable, and carrying **one star**. 🔴 **`thirdparty-api-bc`
is DEPRECATED and archived**, so do not start there. This is the single most
underweighted artefact this KB has found: **national-scheme-grade code for
exactly the duty every region writes, at 1 ★, reporting `NOASSERTION`.**

### 3. Open Bank Project (OBP-Hola) — the consent flow you can run against a bank API today
**`github.com/OpenBankProject/OBP-Hola` · AGPL-3.0, 34,523 B · `ARCH?` active · 13 ★**
Java/Spring Boot, demonstrates and tests open-banking consent end to end.
🔴 **AGPL-3.0 is the licence fork that decides the engagement**: fine for an
internal bank deployment, fatal for a SaaS consent product unless the client
accepts network copyleft. Pair it with Fineract (Apache-2.0) rather than building
on it.

### 4. Microsoft Consent-Package — the consent store, with a double grant
**`github.com/microsoft/Consent-Package` · `LICENSE` MIT (1,141 B) + `LICENSE_DOCS`
CC-BY-SA-4.0 (20,138 B) · `ARCH?` active · 2 ★**
An OSS, developer-focused consent-management platform sample: consent records,
scopes, expiry, withdrawal. **Generic, not financial** — which on this plane is an
advantage, because nothing financial exists. 🥇 **The double grant is the
engagement risk nobody reads: the CODE is MIT and the DOCS are share-alike.**
Lift the code; do not lift the docs into a client deliverable.

### 🔴 The thing that does not exist, stated as an absence because an absence is information

**There is no forkable, maintained, open-source CONSENT DASHBOARD for financial
services.** Measured, not assumed:

- `consent dashboard` → **255 repos**; the head of the list is `108api` (a Python
  file), an **eMule fork**, and a cookie-consent widget. **Zero financial.**
- `consent management platform` → **299 repos**; the head is `Never-Consent`
  (257 ★, MIT, **archived** — a tool to *refuse* consent), IAB TCF reference
  implementations (`appnexus/cmp`, Apache-2.0, 82 ★) and `guardian/consent-management-platform`.
  **Every one of them is adtech/cookies. Zero financial.**
- `standing order cancellation` → **0 repositories. Total zero.**

Meanwhile **the UK Open Banking Customer Experience Guidelines require an AIS
consent dashboard with a revoke control, and an ASPSP access dashboard**, and
**Brazil's Open Finance requires revocation in the institution's own app**.
⇒ **Two regulators ordered the same screen and the open tier contains a cookie
banner.** That is the vertical opportunity on this plane, and it is the whole of it.

## Pass 44 (2026-12-23) — a deployable mock bank, a core banking system, and the one recurring-mandate tier on earth (it is Indian)

> The brief asks for real customisable systems — the **Odoo / OpenMRS / Moodle**
> class, something a studio can fork and put an agentic layer on. On the write
> path there are **three** such things and they sit at different layers.
> Licences read **byte by byte** after the filename was **enumerated with
> `ls-tree`**. New cell: `ARCH?`.

### 1. The deployable ASPSP you can develop a PISP against — and it is AGPL-3.0

**`adorsys/XS2A-Sandbox` is a whole PSD2-compatible banking system emulator**:
an ASPSP you run yourself, exposing the Berlin Group NextGenPSD2 interface, so a
third-party initiation client can be built and tested without a bank in the
loop. This is the closest thing on the plane to "fork it and build on top".

| Component | Repo | Licence (BY BYTES) | ★ | `ARCH?` | Branch | Layer |
|---|---|---|---|---|---|---|
| Bank emulator | https://github.com/adorsys/XS2A-Sandbox | 🔴 **AGPL-3.0**, 34,523 → cut **33,449 B / `beb168f408de`** | 81 | F | **`support-14.x`** | **The mock ASPSP — runnable** |
| XS2A core | https://github.com/adorsys/xs2a | 🔴 **AGPL-3.0**, byte-identical | 154 | F | **`support-22.x`** | The interface implementation |
| TPP-side client | https://github.com/petafuel/styx | ⚠️ **Apache-2.0, APPENDIX ABSENT** — 10,763 → 9,525 / `e95aadc7eaa9` | 22 | F | `main` | The initiating client |
| Bank-side reference | https://github.com/OpenBankingToolkit/openbanking-aspsp | **Apache-2.0** canonical, 11,357 → 10,056 / `bc84cb6435e7` | 8 | F | `master` | ForgeRock ASPSP |

🔴 **Read the licence column before the star column.** The two artefacts that
make this a *platform* rather than a *library* are **AGPL-3.0**, and a payment
initiation service is network-served by definition — **the exact deployment
shape the AGPL's network clause was written for.** A client engagement that
forks `XS2A-Sandbox` for anything beyond a development sandbox inherits a
source-disclosure obligation over the running service.
📌 **The permissive escape is `OpenBankingToolkit/openbanking-aspsp` (8 ★) on
the bank side and `petafuel/styx` (22 ★) on the client side.** That is a
30-star permissive platform against a 235-star copyleft one. **State this to a
client before the architecture is drawn, not after.**

### 2. The core banking system underneath — Apache Fineract, and the licence-file trap in it

**Apache Fineract** remains the Fineract-for-banking answer to Odoo-for-ERP: a
cloud-ready core banking system covering customer data, loan and savings
portfolios, real-time accounting and payments orchestration, donated by
**Mifos.org** and an **Apache Top-Level Project since April 2017**, used by small
and medium financial institutions in dozens of countries.

| Component | Repo | Licence (BY BYTES) | ★ | `ARCH?` | Branch | Layer |
|---|---|---|---|---|---|---|
| Core | https://github.com/apache/fineract | **Apache-2.0** — ⚠️ **the real grant is `LICENSE_RELEASE` (12,387 B → appendix-cut **9,007 / `f87b9863f290`**, canonical); `APACHE_LICENSETEXT.md` is a **749-byte POINTER**, not a grant | — | F | **`develop`** | Core banking |
| Web app | https://github.com/openMF/web-app | **MPL-2.0**, 16,725 → cut **15,565 B / `a7fae6cb34ec`** | — | F | **`dev`** | Operator UI |
| PISP app | https://github.com/openMF/mifos-x-open-banking-pisp-app | **MPL-2.0**, 16,726 → cut **15,566 B / `e8ba82e63ba9`** | 6 | F | `main` | **Third-party payment initiation (PISP, Open Banking, 3PPI)** |

🥇 **`openMF/mifos-x-open-banking-pisp-app` is the only open-source artefact
found anywhere that names itself a PISP application and resolves.** Six stars.
It sits on a core banking system that a studio can deploy, which makes it the
one place where the *whole* write path — bank, ledger and initiator — is
forkable from a single family. **MPL-2.0: file-level copyleft, far more
tractable than AGPL for a commercial engagement.**

⚠️ **Two MPL bodies, 16,725 B and 16,726 B, cutting to `a7fae6cb34ec` and
`e8ba82e63ba9` — one byte apart in raw and DIFFERENT after the cut.** Printed as
found, not reconciled. **A one-byte raw difference that survives normalisation
is a different document, and this KB does not average.**

### 3. The recurring-mandate tier — it exists, it is agentic, and it is entirely Indian

**The envelope sealed `44-P3` as a declared losable line: that the recurring
write (class D) would be barer than the one-off write by ≥ 10 repositories,
with a floor that the line is LOST if class D reaches 5. CLASS D REACHED SEVEN.
THE LINE IS LOST OUTRIGHT, AND IT IS LOST IN A REGION THE ENVELOPE DID NOT
NAME.**

The envelope expected the loss to come from **UK commercial VRP**, which went
live on **2 June 2026**. UK VRP's open tier is **nine repositories and zero of
eight heads on plane**. The loss came from **UPI AutoPay** instead.

| Repo | Licence (BY BYTES) | ★ | `ARCH?` | What it does |
|---|---|---|---|---|
| https://github.com/wangshen233/upi-zero-link | **MIT**, 1,083 → **cut 1,020 / `fe2a9817987f`** ✓ | **73** | F | ₹0 UPI AutoPay **mandate link extractor — protocol-level, no browser**. The head of the class |
| https://github.com/Exohubb/mandateops | **MIT**, 1,080 → **cut 1,020 / `fe2a9817987f`** ✓ | 1 | F | *"AI-assisted UPI AutoPay **Mandate Retry Sequencer**"* |
| https://github.com/AyishikD/PayP | 🔴 **GPL-3.0**, 35,149 → cut **34,042 B / `ebd05ddbbfe1`** | 1 | F | *"UPI-style payments API: transfers, **AutoPay mandates**, row-locked balances"* |
| https://github.com/Kiran460309/ai-revenue-recovery | 🔴 **NO LICENCE FILE IN TREE** (`ls-tree`: 8 entries) | 1 | F | *"Autonomous, Policy-Bounded Recurring Billing Recovery Engine for India's 850M+ UPI AutoPay"* |
| https://github.com/shraddha-1210/avirata | 🔴 **NO LICENCE FILE IN TREE** (`ls-tree`: 20 entries) | 1 | F | *"**Silent Mandate Death** Recovery Agent that catches UPI AutoPay mandates before they die"* |
| https://github.com/AdityaWagh19/Aegis | no licence badge (bytes unread) | 1 | F | Recovery and diagnosis platform for **failed Razorpay UPI AutoPay** mandates |
| https://github.com/Yashvbhasme/AutoPaise | no licence badge (bytes unread) | 0 | F | UPI AutoPay Mandate Management Platform |

🥇🥇🥇 **THE SHAPE OF THIS TABLE IS THE FINDING. Five of the seven exist to
handle a mandate that FAILED, and four of those five call themselves agents.**
"Retry sequencer", "silent mandate death", "recovery engine", "recovery and
diagnosis platform". ⇒ **The open-source recurring-write tier is not an
initiation tier at all — it is a FAILURE-RECOVERY tier.**

📌 **And the reported numbers say why.** Secondary coverage of NPCI data puts the
top ten banks at roughly **1.8 billion UPI e-mandate transactions in July 2026**,
about **3× the 585 million** a year earlier — with one report stating that
**around 70 % fail**, predominantly because funds are not there at the moment the
mandate fires. **A tripling volume with a majority-failure rate is exactly the
market that produces seven independent recovery agents and no initiation
library.** ⚠️ Volume and failure figures are **secondary-grade** — NPCI's own
host is refused from this environment (see the sourcing note below).

🔴 **The licence picture is poor and must be said: of the seven, two are MIT by
bytes, one is GPL-3.0, two have NO LICENCE FILE and two were not byte-read.**
**Only `upi-zero-link` and `mandateops` are safely buildable-on**, and six of the
seven were created between **September and December 2026**. This is a tier three
months old, and Globant should treat it as a signal of demand rather than as
dependable substrate.

### What a studio actually gets, by region — stated as capability, not as hope

| Region | Forkable platform on the write path | Licence reality |
|---|---|---|
| **EMEA** | `XS2A-Sandbox` + `xs2a` (runnable mock bank) | 🔴 **AGPL-3.0** — permissive escape is 30 ★ total |
| **LATAM** | `o2b2-auth-server` + the six Efí SDKs; `bacen/pix-api` as the spec | ⚠️ MIT code **on an unlicensed spec** (3,188 ★ of Brazilian infrastructure with no grant) |
| **APAC** | the seven UPI AutoPay recovery agents | ⚠️ 2 of 7 clean MIT, 2 with no licence file |
| **North America** | 🔴 **NOTHING.** There is no US write-path platform, because there is no US write-path mandate — §1033 is a READ-access rule and it is **enjoined** | — |

**That last row is the informed gap this pass exists to write down.** North
America's absence from this table is not a search failure; it is the measured
consequence of a regulatory fact, and it is set out in `intel/market.md`.

## Pass 43 (2026-12-19) — a complete running government penalty service, MIT, forkable today

> The brief asks for real customisable systems — the Odoo / OpenMRS / Moodle
> class. This pass found one that nobody in this KB had looked at: **a national
> registrar's live statutory-penalty service, published whole, under MIT.**

### Companies House Late Filing Penalty service — the whole thing, 11 repositories, all MIT

**Companies House (UK) publishes the running service by which it levies,
collects, appeals and extends statutory late-filing penalties.** Licences read
**byte by byte** after the file name was **enumerated with `ls-tree`**; the
org's 630-repo estate was already noted in pass 42 for filing intake, but the
**consequence** half had never been measured.

| Component | Repo | Licence (BY BYTES) | ★ | Pushed | Layer |
|---|---|---|---|---|---|
| Penalty payment API | https://github.com/companieshouse/penalty-payment-api | **MIT**, 1,072 → 1,020 B / `fe2a9817987f` | 1 | **2026-12-17** | **Collection backend — live** |
| Penalty payment web | https://github.com/companieshouse/penalty-payment-web | **MIT**, 1,072 → 1,020 B | 2 | 2026-10-12 | Debtor-facing front end |
| Payment error reporter | https://github.com/companieshouse/penalty-payment-error-reporter | **MIT**, 1,072 → 1,020 B | 1 | 2025-12-01 | Operational telemetry |
| Appeals API | https://github.com/companieshouse/lfp-appeals-api | **MIT**, 1,072 → 1,020 B | 1 | 2026-10-28 | **Statutory appeal workflow** |
| Appeals frontend | https://github.com/companieshouse/lfp-appeals-frontend | **MIT** via **`LICENCE`**, 1,071 → 1,020 B | 1 | 2026-12-09 | Appeal submission UI |
| **Extensions service** | https://github.com/companieshouse/lfp-extensions-prototype | **MIT** via **`LICENCE.txt`**, 1,105 → 1,020 B | 1 | 2020-09-04 | 🥇 **The instrument that STOPS the clock** |
| Sanctions payment | https://github.com/companieshouse/sanctions-payment-prototype | **MIT** via `LICENCE.txt`, 1,105 → 1,020 B | 0 | 2025-11-10 | Powers & Sanctions penalties |
| Pay prototype | https://github.com/companieshouse/lfp-pay-prototype | **MIT** via `LICENCE.txt`, 1,105 → 1,020 B | 0 | 2020-09-04 | Payment-journey UX research |
| Appeal prototype | https://github.com/companieshouse/lfp-appeal-prototype | **MIT** via `LICENCE.txt`, 1,105 → 1,020 B | 0 | 2021-10-14 | Appeal-journey UX research |
| Appeal-a-late-penalty prototype | https://github.com/companieshouse/appeal-a-late-penalty-prototype | **MIT** via `LICENCE.txt`, 1,105 → 1,020 B | 0 | 2024-10-09 | Later appeal redesign |

**Ten repositories, every one MIT by bytes, 7 stars in total.** Three spellings
of the licence file name across one org: `LICENSE`, `LICENCE`, `LICENCE.txt`.

**Why this belongs in `verticals/`, not just in a trending log:** it is not a
library. It is a **working, deployed, nationally-operated obligation lifecycle**
— notice, payment, appeal, extension — with the state machine, the journey
design and the error handling already solved by the regulator that enforces it.
For any engagement that has to build *"we owe a regulator money and need to
contest or defer it"*, this is the Fineract of statutory penalties, and it is
sitting at one star.

**What a studio should actually take from it:** the **state machine and the
journeys**, not the code. It is Node/Java bound to GOV.UK Design System patterns
and Companies House internal services, so a fork is only sensible for a UK
engagement. Everywhere else it is **the reference specification for a penalty
lifecycle** — and the four prototype repos are the cheapest UX research
available on an obligation nobody enjoys paying.

### 🔴 The warning this discovery carries, and it is the pass's main commercial point

**Companies House published more than any obligant in this KB and got the
smallest tier on the plane: 7 ★ and zero third-party clients.** ANBIMA published
**an HTML page of bank holidays** and the open tier built **14 repositories and
188 ★** to scrape it — nine of them the same scraper in six languages.

> **Do not read a rich open tier as a healthy plane to build on.** It is often a
> count of how many teams independently paid for one missing endpoint. Ask which
> of the two you are looking at:
>
> - **Rich tier + no official service** ⇒ the obligant left a gap. There is real
>   money in closing it, and real duplication to consolidate. (ANBIMA.)
> - **Poor tier + full official service** ⇒ the obligant already did the work.
>   Build *on* it, do not rebuild it, and do not read the low star count as
>   immaturity. (Companies House.)
>
> `3043-R1` — **the open tier measures REUSABILITY, not openness.** Code whose
> only possible user is the enforcer itself has an audience of one.

### Platforms searched on this plane and NOT found — declared, not padded

- **No open ERP or accounting platform ships a statutory filing calendar.**
  Checked against the platforms already carried in this file: Odoo, Aureus ERP,
  Apache OFBiz and ERPNext all model *accounting periods*; none models a
  *filing obligation with a penalty attached*. The closest artefact in the world
  is `Sreenivas-Sadhu-Prabhakara/roc-mca-llp-filing-deadline-penalty`
  (0 ★, MIT, pushed **2026-12-18**) — a calendar of AOC-4, MGT-7, DIR-3 KYC and
  DPT-3 obligations for Indian companies and LLPs. **A 0 ★ repository pushed
  yesterday is the global state of the art for "which filings do I owe and what
  does each one cost me late."**
- **No open platform for the ABSORBER role at all.** `surety bond` returns 62
  results whose head is a 1 ★ smart contract last touched in 2018;
  `fidelity bond insurance open source` returns **`total_count: 0`**. There is
  no open system anywhere for placing or pricing the financial consequence of a
  missed regulatory deadline. **This closes `enterprise`'s `2059-G8` and
  `legal`'s pass-44 nomination with a measurement rather than another
  restatement: the plane is empty, and `3043-R1` explains why.**
- **No regulator outside the UK publishes its penalty machinery.** `org:`
  censuses and plain-term searches against SEC, CVM, MAS, FSS/DART and the EBA
  returned nothing in classes B, C or E. Companies House is **1 of 1**.

## Permissive — safe to fork and build on

| Platform | Repo | License | Stars | Stack | Use case |
|---|---|---|---|---|---|
| Krayin CRM | https://github.com/krayin/laravel-crm | MIT | 24,188 | Laravel / PHP | **The permissive CRM.** Fully MIT, actively pushed 2026-11-17. Leads, contacts, deals, quotes, activity timeline. For a relationship-management front end to a lending or wealth build this is the clean-license starting point |
| Aureus ERP | https://github.com/aureuserp/aureuserp | MIT | 12,265 | Laravel 12 / FilamentPHP | **The permissive ERP with real accounting.** MIT and pushed 2026-11-20. Plugin architecture. This is the answer to "we need ERPNext but cannot take GPL" — fewer third-party extensions is the trade. Note the slug: `aureus-erp/aureus-erp` does **not** exist |
| Apache Fineract | https://github.com/apache/fineract | Apache-2.0 | 2,638 | Java / Spring, REST, multi-tenant | **The core banking platform of record for open source.** Clients, loans, savings accounts and accounting entries behind a REST API. Donated to the ASF by the Mifos Initiative; built for microfinance and lending. Pushed 2026-11-20 |
| Hyperledger Fabric | https://github.com/hyperledger/fabric | Apache-2.0 | 16,800 | Go, modular consensus | Enterprise permissioned distributed ledger. Relevant for trade finance, settlement and multi-party reconciliation where participants are known and privacy matters |
| FinAegis | https://github.com/FinAegis/finaegis | Apache-2.0 | 212 | PHP 8.4 / Laravel 12, event sourcing, CQRS, GraphQL | **MCP-native core banking — new this pass.** 61 domain modules (Account, Lending, Compliance, Treasury, Wallet, Card Issuance, RegTech, Multi-Tenancy, Key Management, Privacy) plus an explicit **AI Framework** domain shipping an MCP server with 20+ banking tools, and an Agent Protocol domain for A2A messaging and escrow. Apache-2.0 verified at 11,242 B. **212 stars — early, and the architecture is opinionated** |
| Apache OFBiz | https://github.com/apache/ofbiz-framework | Apache-2.0 | 1,151 | Java | Full ERP framework with accounting, suited to a Java-bound engagement. Pushed 2026-11-20 |
| Mifos X Web App | https://github.com/openMF/web-app | MPL-2.0 | 402 | Angular | The ready-made front end for Fineract. MPL-2.0 is file-level copyleft — weaker than GPL, generally workable for a client deployment, but have legal confirm before shipping modified files |

### Fineract vs FinAegis — they are not substitutes

Fineract is the safe institutional choice: ASF governance, a decade of
production deployments, and the integration surface a bank's architects already
recognise. FinAegis is the interesting one: it was designed after agents
existed, so the MCP server and the tool definitions are first-class rather than
bolted on, and event sourcing gives you the per-decision audit trail that EU
deployments need **by construction** instead of by discipline.

Recommendation: **Fineract as the system of record, FinAegis as the reference
design for the agent layer.** Read how FinAegis models banking operations as
tools, and implement that shape against Fineract's REST API. At 212 stars,
putting FinAegis itself under a client's ledger is a decision to make with eyes
open, not a default.

## Financial crime and payment switching — new 2026-11-22

Two Apache-2.0 platforms that between them cover the two things a central bank,
a national switch or a digital-payments client actually asks for: **move the
payment**, and **stop the bad one in real time**. Neither was in this KB before
today. Both are low-star and institutionally backed, which is an unusual
combination and has to be read carefully.

| Platform | Repo / org | License | Stars | Stack | Use case |
|---|---|---|---|---|---|
| Tazama | https://github.com/tazama-lf | Apache-2.0 | 57 (docs), 26 (stack), 12 (case management) | TypeScript microservices, NATS, ArangoDB, Docker/Helm | **Real-time financial crime risk management.** Open source transaction monitoring at payment-switch scale: rules, typologies, case management, rule authoring UI. A Linux Foundation project |
| Mojaloop | https://github.com/mojaloop | Apache-2.0, by reference | 328 (hub), 60 (central-ledger) | Node.js microservices, ISO 20022 alignment, Kubernetes | **Interoperable instant-payment switch.** The open source reference implementation behind several national real-time payment schemes, aimed at interoperability between banks, mobile money and fintechs |
| openIMIS | https://github.com/openimis | **AGPL-3.0 + Swiss-law rider** | 19 (docker dist), 13 (backend) | Python/Django backend, React frontend, modular | Health insurance and social-protection scheme administration: enrolment, policies, claims. Deployed in national schemes; the only maintained open source *insurance* core found |

### Tazama — the gap this KB named as its biggest, measured closed

`repos/foundations.md` carried this as "the single biggest build-vs-buy opening
in the financial KB": no permissive, maintained AML/transaction-monitoring
platform exists. **It exists.** The reason three passes missed it is worth more
than the finding: the searches said *AML* and *transaction monitoring*, and the
project calls itself **FRMS — financial crime risk management**. The vocabulary
chose the result.

What is actually in the org, all pushed within the last week unless noted:

| Component | Repo | What it does |
|---|---|---|
| Transaction monitoring service | `tazama-lf/tms-service` | The ingress: accepts ISO 20022-shaped transaction messages and starts evaluation |
| Event director | `tazama-lf/event-director` | Routes a transaction to the rules that the active network map says apply to it |
| Rule processors | `tazama-lf/rule-901`, `tazama-lf/rule-902`, … | **One rule per repository** — e.g. 901 "amount of transactions debtor made", 902 "number of transactions creditor received". Rules are deployable units, not rows in a table |
| Typology processor | `tazama-lf/typology-processor` | Combines rule outcomes into a typology score — the "is this a known fraud shape" layer |
| Case management | `tazama-lf/case-management-system` | Investigation queue and case workflow for the humans downstream |
| Rule Studio | `tazama-lf/rule-studio`, `tazama-lf/simulation-service` | Authoring and **simulation** of rules before they go live |
| Configuration / connection studios | `tazama-lf/configuration-studio`, `tazama-lf/connection-studio` | Web UIs for platform and integration configuration |
| BI and analytics | `tazama-lf/biar` | Reporting layer |
| Payment platform adapter | `tazama-lf/payment-platform-adapter` | **Adapter for Mojaloop** — the two platforms in this section are designed to meet |
| Deployment | `tazama-lf/tazama-stack`, `tazama-lf/tazama-helm` | Docker Compose and Helm for the whole platform |

**Why the architecture matters for an AI engagement.** Rules are repositories
and typologies are composed from rule outcomes, which means a rule is a
versioned, reviewable, independently deployable artefact with its own history.
That is exactly the audit surface a supervisor asks for when a model influences
an outcome — and it is the shape an agent can safely *propose into*: an agent
drafts a rule, Rule Studio simulates it against historical traffic, a human
approves the merge. The agent never touches the live decision path. Compare the
contortions needed to get the same evidence out of a monolithic rules engine.

**The licence defect, measured in both directions.** The periphery is cleanly
licensed — `docs`, `rule-studio`, `admin-service`, `case-management-system`,
`biar`, `frms-coe-lib` and the rule repos all carry Apache-2.0 and GitHub
classifies them correctly. **Three runtime repos — `tms-service`,
`typology-processor`, `event-director` — plus `tazama-stack` have no LICENSE
file at all.** Six filename and case variants were probed on each; all 404
while control files in the same repos returned 200, so the absence is measured,
not assumed.

They are **not** unlicensed. Both machine-readable channels agree:

- `package.json` carries `"license": "Apache-2.0"` in all three service repos.
- Source files open with `// SPDX-License-Identifier: Apache-2.0`, verified in
  `tms-service/src/index.ts` and `event-director/src/index.ts`; the READMEs
  carry the same tag as an HTML comment.

A per-file SPDX identifier plus a package manifest is the form the SPDX and
REUSE specifications actually prescribe, so this is **stronger** evidence than
the README-prose case (`virattt/dexter`) this KB already separates out, and much
stronger than a shields.io badge (`bacen/pix-api`). **Globant verdict:
Apache-2.0, usable.** Two process notes: tell the client's counsel where the
grant is before they go looking for a file that is not there, and raise the
upstream issue — for a Linux Foundation project this is a defect its own
governance would want fixed, and it is a cheap, visible contribution.

### Mojaloop — and the same grant-by-reference pattern

Every `mojaloop/*` repo reports SPDX `NOASSERTION` because `LICENSE.md` is
**756 bytes**: a copyright line for the Mojaloop Foundation and the standard
"made available … under the Apache License, Version 2.0 … you may obtain a copy
of the License at" paragraph. Apache-2.0 by reference, the same shape as
`coinbase/agentkit` (`agents/top.md`). Not a concern; just not something a
classifier can see.

`mojaloop/central-ledger` was pushed 2026-11-20 and the org is active. The
combination that is interesting for a LATAM or African engagement is
**Mojaloop as the switch, Tazama as the real-time fraud layer** — the adapter
between them is maintained by the Tazama side, so the integration is not
speculative.

### openIMIS — read the rider, not just the badge

`openimis/openimis-be_py` and `openimis-fe_js` both report `NOASSERTION`. The
file is 1,852 bytes and is **AGPL-3.0 by reference** — plus a disclaimer of
warranty, a limitation of liability, **and a clause the AGPL does not contain**:
"In case of dispute arising out or in relation to the use of the program, it is
subject to the public law of Switzerland. The place of jurisdiction is Berne."

So it is not plain AGPL-3.0; it is AGPL-3.0 with a governing-law and forum
rider. For an engagement that means two separate questions for counsel — the
AGPL network-copyleft question this KB already flags on Firefly III and
Ghostfolio, and a jurisdiction question that is unusual enough that nobody will
have a template answer. Both repos were pushed 2026-11-21, so the project is
alive.

### Insurance — a measured gap, not an unsearched one

Searching GitHub for insurance core platforms (policy, claims, underwriting,
actuarial) sorted by stars returns, below openIMIS, **nothing but portfolio
demos**: the top results were 0–2 stars, several of them the same ASP.NET or
Django coursework project under different owners. There is no permissive
insurance equivalent of Fineract.

Stated precisely so a future pass does not re-walk it: **openIMIS is the only
maintained open source insurance core found, it is AGPL-3.0 with a Swiss-law
rider, and it is scoped to health and social protection — not P&C, not life,
not commercial lines.** For a P&C or life insurer engagement there is no open
starting point; the composition is a general ERP or CRM (Aureus, Krayin — both
MIT, above) plus a custom domain model. That is a build, and it should be
priced as one.

## Corrections to the previous revision

| Platform | Claim being corrected | Measured 2026-11-21 |
|---|---|---|
| Apache OFBiz | Third-party listicles recommend `apache/ofbiz` | **`apache/ofbiz` is ARCHIVED**, last pushed 2020-04-27, 804 stars; its description says main development moved. The live repo is `apache/ofbiz-framework` (Apache-2.0, 1,151 stars, pushed 2026-11-20). A naive "search and take the top hit" lands on a repo frozen for six years |
| iDURAR ERP/CRM | Listicles cite it as MIT | **AGPL-3.0**, 8,963 stars, pushed 2026-08-14. Not permissive. Listed license claims in ERP roundups were wrong on this row and on Aureus's slug in the same article |

## Copyleft or restricted — usable, but a licensing decision first

| Platform | Repo | License | Stars | Note |
|---|---|---|---|---|
| ERPNext | https://github.com/frappe/erpnext | GPL-3.0 | 41,100 | Full ERP with a real double-entry accounting module. Fine self-hosted for a client, a problem for a proprietary derivative |
| Firefly III | https://github.com/firefly-iii/firefly-iii | AGPL-3.0 | 25,200 | Personal finance manager. AGPL reaches across the network boundary — offering it as a hosted service triggers source obligations |
| Ghostfolio | https://github.com/ghostfolio/ghostfolio | AGPL-3.0 | 9,700 | Open source wealth management (Angular + NestJS + Prisma). Good bones for a wealth-management demo; same AGPL network caveat |
| iDURAR ERP/CRM | https://github.com/idurar/idurar-erp-crm | AGPL-3.0 | 8,963 | Node/React ERP+CRM with invoicing and accounting. See the correction above |
| open-net-worth | https://github.com/open-net-worth-ai/open-net-worth | AGPL-3.0 | 610 | Self-hosted personal-finance AI assistant, positioned against hosted assistants. Pushed 2026-11-21 — the fastest-moving new asset this pass |
| Jube | https://github.com/jube-home/aml-fraud-transaction-monitoring | AGPL-3.0 | 116 | **Real-time AML and fraud transaction monitoring with ML.** The only maintained open source AML *platform* found (pushed 2026-11-18). AGPL-3.0, so hosting it for a client triggers source obligations — but for an on-premises bank deployment, which is where AML runs anyway, that is far less of an obstacle than it first sounds |
| XS2A Sandbox | https://github.com/adorsys/XS2A-Sandbox | AGPL-3.0 | 81 | PSD2-compatible banking **emulator** following Berlin Group NextGenPSD2. AGPL-3.0 (34,523 B verified), and for a *test rig* that is near-zero risk: you do not ship the sandbox. The cheapest way to develop an EMEA open-banking agent without a bank sponsor |
| Akaunting | https://github.com/akaunting/akaunting | **BSL — not OSI** | 10,300 | Online accounting. Business Source License is *not* an open source license. Do not treat it as one |
| Odoo | https://github.com/odoo/odoo | open-core, LGPL-3 community | 55,700 | ERP/CRM suite, open-core since v9.0: community modules plus proprietary enterprise apps. Confirm per module. For a finance engagement that needs permissive, Aureus ERP above is the cleaner answer |

## FINOS — the governance layer, written by the banks themselves

**Added 2026-11-22 (pass 4).** Four passes of this KB have catalogued what to
*build* with and nothing about what a bank's second line will **accept**. That
artefact exists, it is open, and it is written by the institutions that do the
accepting. FINOS (the Fintech Open Source Foundation, a Linux Foundation
project) runs an AI governance effort whose **Common Controls for AI Services**
work is backed by Citigroup, Morgan Stanley and Bank of America.

| Asset | Repo | License (bytes) | Stars | Forks | Last push | What it is |
|---|---|---|---|---|---|---|
| AI Governance Framework | https://github.com/finos/ai-governance-framework | **CC-BY-4.0** (18,650) | 120 | 82 | 2026-11-18 | Catalogue of AI **risks and mitigations** for financial services, structured for onboarding, development and deployment of AI in a regulated institution. 82 forks |
| AIGF MCP server | https://github.com/finos/aigf-mcp-server | Apache-2.0 (11,336) | 10 | 6 | 2026-11-09 | **The framework as an MCP server** — an agent can query the control catalogue directly while designing or reviewing a system |
| AI reference architecture library | https://github.com/finos/ai-reference-architecture-library | Apache-2.0 (11,357) | 18 | 13 | 2026-11-19 | Reference architectures for AI systems in financial services |
| AI Readiness (SIG) | https://github.com/finos/ai-readiness | CC-BY-4.0 | 66 | — | 2026-08-13 | Cross-member working group on shared AI adoption obstacles |
| Common Domain Model | https://github.com/finos/common-domain-model | **Community Specification License 1.0** (16,142) | 296 | 142 | 2026-11-20 | Standard model for financial products, trades and lifecycle events. A *specification* licence — see the note below |
| Legend | https://github.com/finos/legend | Apache-2.0 | 1,557 | — | 2026-11-22 | Data modelling and governance platform, originally Goldman Sachs. The largest FINOS codebase; pushed today |

### Read the licences before planning the deliverable

**`ai-governance-framework` is CC-BY-4.0 — a *content* licence, not a software
licence.** This is the right choice for a control catalogue and it changes how
you use it: you may redistribute and adapt the material, including commercially,
**with attribution**. You are adopting a document, not importing a dependency,
and a client deliverable that reproduces its controls must credit FINOS.
`common-domain-model` ships the **Community Specification License 1.0**, a
standards instrument with patent and contribution terms — again a specification,
not a code grant. GitHub reports `NOASSERTION` for it.

### Why this belongs in a solutions file at all

Everything else in this KB is a thing you install. This is a thing you **cite**,
and in a regulated engagement the citation is often the harder half. The
commercial logic is the same one the legal KB found in Singapore's MinLaw
guidance: *the short, sector-specific, peer-authored document is what the client
uses as a buying criterion*, and it beats a vendor's assurances precisely
because the client's competitors wrote it.

It also composes with obligations this KB already tracks. The EU AI Act's
Article 9(10) allows AI risk management to fold into existing **DORA** ICT
processes; a control catalogue that is already mapped to financial-services
risks is the natural carrier for that consolidation. And an
`aigf-mcp-server`-shaped control catalogue is queryable **by the agent being
governed**, which is the cheapest available answer to "show me the control that
applies to this component" during a review.

**Caveat, stated rather than hidden:** FINOS publishes a framework, not a
certification. No supervisor has endorsed it. Its value is as a defensible
starting point and a shared vocabulary with the client's risk function — which
is exactly what pass 2 argued is available to whoever writes a credible agent
control framework first, given that US SR 26-2 and OCC Bulletin 2026-13 place
agentic AI **outside** existing model-risk guidance.

## Regional rails — LATAM

| Asset | Repo | License | Stars | Note |
|---|---|---|---|---|
| Pix API (official) | https://github.com/bacen/pix-api | **badge-declared Apache-2.0, no LICENSE file** | 3,010 | The **Banco Central do Brasil's own** OpenAPI 3.0 specification for Pix, latest release 2.11.0-rc1, pushed 2026-10-29, 306 forks. This is the authoritative contract for Brazil's instant-payment rail. Security is explicitly out of scope of the repo and lives in separate BCB manuals |
| OpenFin8:BR | https://github.com/OpenFin8/openfin8-br | Apache-2.0 | 0 | Brazilian Open Finance adapter: consent resources, Pix payment initiation, Pix Automático, on the FAPI-BR security profile. SPDX reads `NOASSERTION` only because three copyright lines precede the Apache text (12,066 B verified). **0 stars, early-stage** |
| pixbr | https://github.com/StrategicProjects/pixbr | MIT | 0 | Python client for the BCB Pix **Open Data** API, pandas-friendly. Useful for market-level Pix analytics rather than transacting |

**How to use the BACEN spec without a licensing problem.** Ground an agent on it
by *consuming* `openapi.yaml` to generate a typed client and tool definitions —
do not vendor the file into a client repository as though it were Apache-licensed
code, because the grant is a badge, not a filed license. The spec content is a
public regulatory artefact; the clean path is to fetch it from BCB's developer
area at build time and keep the generated client as your own work.

### LATAM batch rails — CNAB and boleto, the layer Pix did not replace

**Added 2026-11-22 (pass 4).** The three rows above are all Pix. Pix is the
story, and it is not the whole rail. Brazilian corporate collections and
payables still run on **CNAB 240/400 remessa and retorno files** and on
**boletos**, and that is where a client's accounts-receivable reconciliation
pain actually sits. These are the LATAM counterparts of NACHA (US) and
BAI2/MT940 (EMEA), and unlike those two the ecosystem is large, permissive and
has real traction.

| Asset | Repo | License (bytes) | Stars | Forks | Last push | Note |
|---|---|---|---|---|---|---|
| laravel-boleto | https://github.com/eduardokum/laravel-boleto | MIT (1,123) | 629 | 434 | 2026-11-03 | **The highest-traction LATAM payments asset found in any pass of this KB.** Generates boletos *and* CNAB remessa files, multi-bank. 434 forks is production usage, not curiosity |
| OpenCnabPHP | https://github.com/openboleto/OpenCnabPHP | MIT (1,109) | 214 | 129 | 2026-06-08 | Multi-bank generation **and reading** of CNAB 240 and CNAB 400 remessa/retorno files. The reading half is what a reconciliation agent needs |
| CnabPHP | https://github.com/andersondanilo/CnabPHP | MIT (1,081) | 325 | 192 | 2022-03-10 | Widely forked CNAB library. **Last push 2022-03-10 — stale, listed for its forks and as a format reference, not as a dependency** |
| boleto_bancario | https://github.com/tomas-stefano/boleto_bancario | MIT (1,093) | 69 | — | 2026-02-03 | Boleto issuing in Ruby, for a stack that is not PHP |
| sat-cfdi | https://github.com/Angle/sat-cfdi | MIT (1,059) | 2 | 7 | 2026-10-23 | **Mexico.** Parses and validates **CFDI 4.0** invoices against SAT rules. Low traction, but CFDI is the fiscal artefact every Mexican payable is settled against |

**Why this matters for an engagement, and it is a point the legal KB reached
first.** That KB found that porting a US billing standard (LEDES) into LATAM was
the wrong work, because the region's functional equivalent is **the national
electronic fiscal invoice** — CFDI in Mexico, NF-e/NFS-e in Brazil — not a
sector standard. The same rule holds here in the opposite direction: do not
assume a LATAM reconciliation build needs ISO 20022 tooling. **It needs CNAB and
boleto parsing and CFDI matching**, all of which exist under MIT today, and
`eduardokum/laravel-boleto` has more forks (434) than any ISO 20022 repository
found this pass.

**Caution on the PHP concentration.** Four of the five rows are PHP, which
reflects the Brazilian SMB web stack rather than a bank-grade runtime. For a
tier-1 bank engagement, treat these as **executable format specifications** —
the authoritative answer to "what exactly goes in position 63 of a CNAB 240
segment" — and port the layout, rather than deploying the library.

## How to put AI on top of these

The pattern that works is to leave the system of record alone and wrap it:

1. **Do not fork the ledger.** Fineract's REST API is the integration surface;
   stay out of its schema so upgrades stay possible.
2. **Expose the domain as tools, not as SQL.** Wrap the endpoints (client
   lookup, loan application, repayment schedule, account statement) as typed
   tool definitions an agent can call. FinAegis's AI Framework domain is a
   working reference for exactly this shape.
3. **Keep the agent out of the write path, initially.** Read and advise first;
   put every state-changing call behind an approval step. This is also what the
   regulators in `intel/market.md` expect — MAS's 7 October 2026 Guidelines put
   accountability on the firm including for third-party AI, and the EU AI Act
   lands on human oversight for credit decisions. Both PSD2 MCP servers in
   `agents/top.md` are read-only by design, which is the same lesson from the
   other direction.
4. **Log every agent action against the ledger entry it touched.** DORA has
   applied since 17 January 2025 and supervisors treat AI systems as ICT assets
   with incident-reporting duties. An agent that cannot produce an audit trail
   per decision is not deployable in the EU. Event-sourced cores give you this
   for free; a CRUD core does not.

Concrete wiring, with named repos, is in `compose/patterns.md`.

---
*Re-verified and extended 2026-11-22 (prior passes 2026-11-21, 2026-11-09).
This pass: **Tazama** added and the KB's largest named gap closed with it;
**Mojaloop** added as the switching half of the same build; **openIMIS** added
with its non-standard Swiss-law rider read out of the file; insurance declared a
**measured** gap rather than an open question; the grant-by-reference licence
pattern documented across three unrelated projects.*

---

## Compliance filing and e-invoicing platforms — new 2026-11-22 (pass 5)

Every platform in this file so far is a system a bank *runs*: core banking,
CRM, ERP, financial crime. This section covers the systems a financial
institution — or the corporate client it serves — is **obliged to file into**.
It is the most under-rated engagement surface in the KB because the deadline
is external, the output is machine-checkable, and the client cannot decide to
skip it.

| Platform / library | Repo | License | Stars | Region | What it covers |
|---|---|---|---|---|---|
| einvoicing | https://github.com/josemmo/einvoicing | MIT | 180 | EMEA | **EN 16931** — the European electronic-invoicing semantic standard. Read and create compliant invoices in PHP |
| ubl-invoice | https://github.com/num-num/ubl-invoice | MIT | 143 | EMEA | UBL and **Peppol BIS 3** document construction and validation |
| ixbrl-parse | https://github.com/kanedata/ixbrl-parse | MIT | 72 | EMEA | Inline XBRL extraction — UK statutory accounts as filed to Companies House and HMRC |
| edinet-tools | https://github.com/matthelmer/edinet-tools | MIT | 59 | APAC | Japan EDINET, 42 disclosure document types as typed Python objects |
| SAF-T | https://github.com/SimansoftMZ/SAF-T | MIT | 8 | EMEA | OECD Standard Audit File for Tax generator in .NET |
| metro2 | https://github.com/moov-io/metro2 | Apache-2.0 | 130 | North America | Metro 2 consumer credit-history reporting to the US bureaus |
| metro_2 | https://github.com/teamupstart/metro_2 | MIT | 23 | North America | Ruby Metro 2 file construction. Permissive second implementation — useful as a cross-check oracle |
| fincen | https://github.com/moov-io/fincen | Apache-2.0 | 36 | North America | FinCEN BSA E-Filing forms — SAR and CTR |

### Two implementations of one format is a testing asset, not redundancy

`moov-io/metro2` (Go, Apache-2.0) and `teamupstart/metro_2` (Ruby, MIT) build
the same file from the same spec under compatible licences. For a format where
the regulator's validator is not something you can run in CI — and FCRA
accuracy liability attaches to what you file — **generating a batch through
both and diffing the output is a correctness oracle you get for free.** The
same move is available for ISO 20022 (`moov-io/rtp20022` vs
`prowide/prowide-iso20022`, already in this KB) and for EN 16931
(`josemmo/einvoicing` vs `num-num/ubl-invoice`).

This belongs in the engagement as a deliverable, not just a technique: a
differential conformance harness is something a client's second line can read
and a regulator can be shown.

### Where this plugs into the platforms above

`apache/fineract` and `FinAegis/finaegis` are systems of record with no
statutory-filing layer — Fineract keeps the loan, it does not write the Metro 2
file the bureaus need, nor the SAR. `odoo/odoo`, `frappe/erpnext` and
`aureuserp/aureuserp` keep the books but ship country-specific fiscal modules
of wildly uneven quality under mixed licences.

The shape that works is **system of record → format library → filing agent**,
with the format library permissive and separate. It keeps the copyleft and the
country-specific churn out of the core, and it means the filing agent can be
tested against the format library's own fixtures without standing up the
platform.

### Measured: the accounting-filing gap is regional, and it inverts the rails picture

| Region | Payment rails in this KB | Accounting/statutory filing in this KB |
|---|---|---|
| North America | ACH, Fedwire, RTP, ISO 8583 — all Apache-2.0, maintained | Metro 2 ×2, FinCEN BSA — all permissive, maintained |
| EMEA | PSD2/XS2A, SEPA, `pain.001`, `camt.053` | EN 16931, Peppol BIS, iXBRL, SAF-T — all MIT |
| APAC | thin: `fzn0x/idx` (Indonesia), `kingdee/lingee-bench` | EDINET ×2 (Japan only) — MIT and Apache-2.0 |
| LATAM | **strongest in the KB**: `bacen/pix-api` (3,010★), CNAB, boleto, `sat-cfdi` | **effectively nothing** — see `repos/foundations.md` |

LATAM leads the KB on payment rails and is last on accounting filing. Brazil's
SPED/ECD returns six repositories, the best of them LGPL-3.0 with four stars
and no commit since July 2024; Mexico's contabilidad electrónica returns three,
the best GPL-2.0 and last touched in 2015. Both mandates predate Pix.

The reason is structural and worth stating before anyone treats it as an
opportunity: **EN 16931, Peppol and SAF-T are multi-country formats, SPED and
CFDI are single-country ones.** A permissive library for a multi-country format
is written once and used in a dozen jurisdictions; one for a single-country
format serves one market, where commercial fiscal-emitter vendors already own
the ground. For a LATAM engagement the realistic shape is **integrate with the
fiscal emitter the client is already obliged to use** and put the agent layer
above it — not rebuild the emitter.

---

## Pass 6 (2026-11-25) — the capital-markets stack, and a deployable screening service

Earlier passes of this file answered "what is the Fineract of banking" for
retail and payments. This pass answers it for **capital markets**, where the
assembled answer is not one platform but a FINOS stack whose pieces are each
Apache-2.0 and independently adoptable.

### Deployable platforms added this pass

| Platform | Repo | Licence | Stars | Pushed | What you get out of the box |
|---|---|---|---|---|---|
| TracDAP | https://github.com/finos/tracdap | Apache-2.0 | 58 | 2026-11-22 | A data/analytics platform whose premise is regulated use: immutable, versioned models and datasets so every run is reproducible by construction |
| Legend | https://github.com/finos/legend | Apache-2.0 | 1,558 | 2026-11-25 | Model a financial domain once, then generate stores, APIs, transformations and lineage from that model |
| TraderX | https://github.com/finos/traderX | Apache-2.0 | 110 | 2026-11-25 | A full reference trading application across many services — a realistic integration target to put an agent into |
| Vuu | https://github.com/finos/vuu | Apache-2.0 | 63 | 2026-11-25 | View server plus HTML5 grid for large, fast-updating tabular data: the blotter |
| TimeBase CE | https://github.com/finos/TimeBase-CE | Apache-2.0 | 132 | 2026-11-25 | Time-series store built for market data rates |
| yente | https://github.com/opensanctions/yente | MIT (code) | 189 | 2026-11-25 | A self-hostable screening API: entity search and bulk matching against sanctions/PEP data. **Data licensed separately — see the warning below** |
| sieve-aml | https://github.com/AbgarSim/sieve-aml | MIT | 16 | 2026-11-16 | Screening across 35+ official lists with a nightly-refreshed database and a dashboard |
| Fluxnova (BPM) | https://github.com/finos/fluxnova-bpm-platform | Apache-2.0 | 116 | 2026-11-25 | BPMN/DMN process and decision engine under FINOS governance — the deterministic workflow spine an agent should propose into rather than replace |

### Why TracDAP is the one to lead with

This KB spent three passes establishing that the deliverable all regions
converge on is a **control and evidence layer**, and had no permissive platform
to name. TracDAP is built on the assumption that a model run must be
reconstructible from versioned inputs — so the audit trail is a property of the
platform rather than a reporting exercise performed later under deadline.

The practical difference in an engagement: on a general ML platform, "show the
examiner how this decision was reached" is a project. Here it is a query.

Pair with `finos/morphir` (219★, Apache-2.0) so the rule itself is a readable,
portable IR rather than Python a reviewer has to take on trust. Together they
answer the two questions a model-risk function actually asks — *what was the
rule*, and *what exactly ran*.

### Fluxnova, and the architectural point it makes

`finos/fluxnova-bpm-platform` (116★) and `finos/fluxnova-modeler` (32★, MIT)
give a BPMN/DMN engine under foundation governance. This matters for agent
design more than it looks: everything this KB has learned about financial
agents says the **deterministic** parts — clocks, limits, segregation of
duties, approval chains — must live outside the model. A BPMN/DMN engine is
where they live. The agent proposes a transition; the engine decides whether
that transition is permitted; the engine, not the model, holds the state.

That is the same conclusion Patterns 16 and 17 reached from the dispute and
Metro 2 planes, arrived at from the platform side.

### The warning that has to travel with the screening row

`yente` is **MIT code that is not much use without data**, and the data is
**CC BY-NC 4.0** — non-commercial — with some files under `datasets/` being
third-party material OpenSanctions states it "cannot license at all". Its own
README says commercial use "may require a data licence".

For a client engagement this means: **the software is free, the screening is
not.** Price the data licence as a line item at proposal time. A screening
pilot that works beautifully on CC-BY-NC data and then cannot go to production
is the worst possible discovery point, and it is entirely avoidable by reading
two paragraphs of a README.

The same split applies to any reference-data platform: `pygleif` and
`gleif-mcp-server` are MIT, and GLEIF's LEI data is genuinely open — but that
is a fact about GLEIF's terms, **not** an inference from the repo's badge.
Check each one.

### Verification gap, declared

`opensanctions.org/licensing`, which carries the commercial data tiers, **does
not resolve from this session** — the host sits outside the session's allowed
network domains. The licence *split* above is quoted from the repositories'
own READMEs, which state it explicitly. The *pricing* of the commercial tier
is not in this KB and must be obtained before any screening proposal is costed.

### Fluxnova provenance — worth knowing before you propose it

`finos/fluxnova-modeler`'s licence file is MIT and reads
`Copyright (c) 2015-2025 Camunda Services GmbH`, and
`finos/fluxnova-bpm-platform`'s is Apache-2.0 (177 lines, the no-appendix
variant). Fluxnova is the **FINOS-hosted continuation of the Camunda 7
community platform**, built from that codebase under foundation governance.

That is a concrete answer to a question that comes up in a lot of financial
engagements: a client standing on Camunda 7 has a **governed open-source
continuation path** rather than only a commercial migration. Confirm the
project's own current statement of scope and support before committing a client
to it — the provenance here is read from licence headers and org membership,
which establishes lineage, not a roadmap.

## Pass 7 (2026-11-25) — the insurance core: correcting the *reason*, not the conclusion

Pass 6 wrote, under "Insurance — a measured gap, not an unsearched one":

> "Searching GitHub for insurance core platforms (policy, claims, underwriting,
> actuarial) sorted by stars returns, below openIMIS, **nothing but portfolio
> demos** … There is no permissive insurance equivalent of Fineract."

and closed it "so a future pass does not re-walk it". This pass re-walked it
anyway, because the probe used a **multi-word query containing the sector
noun** — the pattern rule **G-L19** already records as an AND that returns
nothing. **The conclusion survives. The supporting claim does not, and the
replacement is more useful to an engagement.**

### What a corrected search finds

| Platform | Repo | Licence (read, title line + lines) | Stars / forks | Last push | Verdict |
|---|---|---|---|---|---|
| **Open Insurance Platform** | https://github.com/aposin/openinsuranceplatform | **Apache-2.0** (202 L, 11,474 B) | 93 / 34 | **2019-11-27** | A **fully permissive core insurance platform** — policy, claims, all lines of business, B2C/B2B/B2B2C — from the **Open Source Insurance Alliance**. Dead seven years |
| **CalculusPrime-PnC** | https://github.com/aposin/CalculusPrime-PnC | **Apache-2.0** (202 L, 11,677 B) | 6 | **2019-11-28** | P&C **rating engine** — tariff calculation. Dead seven years |
| open_insure | https://github.com/daxaxelrod/open_insure | **no licence file** | 53 / 13 | 2024-01-22 | Policy management for self-insurance / group pools. 53 stars and **unlicensed** — unusable regardless of fit |
| ai-insurance-ops | https://github.com/adamblansett/ai-insurance-ops | **MIT** (20 L, 1,069 B) | 0 / 0 | 2026-11-24 | Self-hosted AI insurance ops: policy intake, claims triage, coverage verification, underwriting support. **0 stars, published the day before this pass.** A sighting, not a starting point |
| openIMIS | https://github.com/openimis | **AGPL-3.0 + Swiss-law rider** (see the pass-6 section above) | 19 / 13 | 2026-11-21 | Unchanged, and still the only *maintained* open insurance core. Health and social protection only |

### The corrected statement, written so it can be quoted to a client

**There is no maintained permissive insurance core. There was one. It was
Apache-2.0, it was built by an industry consortium, and it was abandoned in
November 2019.** Five of `aposin`'s eight repositories open their own
description with the word `ARCHIVED:`.

That changes the conversation in a specific way. "Nothing exists" invites a
client to assume nobody tried and that Globant can be first. The measured truth
is that the insurance industry's **collective** attempt at a shared permissive
core was made, published under the most permissive practical licence, attracted
34 forks, and stopped. The risk to price is **not novelty — it is a known
failure mode**, and the engagement should be shaped to avoid repeating it:
build for one carrier's lines of business, not as a would-be industry asset.

### Why the plane is closed — and it is governance, not technology

Two independent measurements converge, and together they are the central
finding of pass 7:

1. **The shared format is behind a membership fee.** ACORD — read by carrier,
   agent, broker and reinsurer — gates its Standards behind membership and paid
   programmes (programme fees; the EHR Digital Standards Programme at **$5,000
   per year**; Forms licensed separately; terms dated **2025-10-27**). GitHub
   has **no** permissive ACORD library above 8 stars, and `AL3 insurance`
   returns **0 results**.
2. **The shared code attempt is dead** (above).

So insurance fails pass 6's law for a reason pass 6 did not anticipate: the
multi-party condition *is* met and the population still does not form, because
**the specification cannot be read without paying to join**. Full statement of
the third clause in `agents/top.md` pass 7.

### What IS alive, and it is the part to compose on

The profession ships code — just not platform code, and not under the sector
noun. **Loss reserving, mortality, life contingencies, economic scenario
generation and experience analysis are all mature, maintained and permissive
or weak-copyleft**, owned by the Casualty Actuarial Society (`casact`, 45
repos), `JuliaActuary` (16 repos, three pushed the day of this pass),
`lifelib-dev` (12 repos) — fully tabulated in `repos/foundations.md` pass 7.

**So the composition for an insurer engagement is not "ERP + custom domain
model" as pass 6 proposed.** It is:

| Layer | What to use | Licence posture |
|---|---|---|
| Policy / claims **system of record** | The carrier's existing commercial PAS. **Do not attempt to replace it** — that is what `aposin` tried | n/a |
| Interchange format | **Buy it.** ACORD membership is a line item, not an engineering task | Commercial |
| **Actuarial method layer** | `casact/chainladder-python`, `lifelib`, `JuliaActuary/*` | MPL-2.0 / MIT — **wrap, do not patch** |
| Reserving correctness oracle | `mages/ChainLadder` (R) + `actuarialopensource/benchmarks` | GPL / MIT — oracle only, never shipped |
| Judgment + narrative layer | Built. See `agents/top.md` pass 7 for the seven agentic references | Client-owned |
| Scheme administration *if* health / social protection | openIMIS — **and read the Swiss-law rider** | AGPL-3.0 + rider |

**The inversion worth naming:** everywhere else in this KB the advice is
*adopt the parser, build the decision* (pass 5). On the insurance plane there
is no parser to adopt and none that may lawfully be written, so the advice
inverts to **buy the format, adopt the method, build the judgment** — and the
method layer, unusually, comes with a free correctness oracle. Pass 6 found a
different inversion in capital markets (the client already pays an ARM). Three
planes, three different reasons the default advice fails. That is now a pattern
in its own right: **check who owns the spec before assuming the format layer is
free.**

## Pass 8 (2026-11-25) — a deployable metadata registry, and a platform whose UI is open and whose core is not

Three additions, each a real system that can be stood up and have an agentic
layer put on it, plus one correction to how this file should describe Fineract.

### Fusion Metadata Registry — the deployable SDMX server

**What it is:** a structural metadata registry for SDMX — the component that
holds an institution's data structure definitions, codelists, concept schemes
and dataflows, and serves them over the SDMX REST API. It is the piece that
makes "our statistical data is governed" true rather than aspirational.

| Field | Value |
|---|---|
| Release channel | https://github.com/bis-med-it/FMR-releases |
| Licence | Apache-2.0 (175 lines, verified) |
| Owner | **Bank for International Settlements** |
| ★ / push | 4 / 2026-11-24 |
| Region | Global |

**Why four stars is not a reason to dismiss it.** This is the standing rule for
institutional software restated: the repo is a *release channel* for a server
run by central banks, not a community project competing for attention. The
signal is **owner + push date + archive flag**, and all three are good. The
same BIS org's `SDMX-dashboard-generator` (18★, Apache-2.0) is **archived** —
that is the contrast the flag exists to show.

**The agentic layer that belongs on top:** a registry is a *typed* description
of every series an institution holds. An agent given the registry can resolve
"unemployment, Spain, monthly, seasonally adjusted" to an exact dataflow key
before it fetches a single observation — which is the difference between a
cited figure and a plausible one. Wire it as described in Pattern 25.

### Cyclos — the licence shape this file has not recorded before

**What it is:** a payment platform for communities, complementary-currency
schemes, cooperatives and large organisations — the "member-to-member payments"
system that sits where Fineract sits for lending.

| Component | Repo | Licence (verified) | ★ | Push |
|---|---|---|---|---|
| Official frontend | https://github.com/cyclosproject/cyclos4-ui | **MIT** (20 lines) | 47 | 2026-11-13 |
| Fork of the last open core | https://github.com/mateli/OpenCyclos | `NOASSERTION` — unresolved | 17 | **2021-11-06** |
| Deployment package | https://github.com/jelastic-jps/cyclos | Apache-2.0 | 17 | 2025-11-27 |

**The shape, stated so it can be quoted to a client: the user interface is
open source and the engine is not.** `cyclos4-ui` is a genuine MIT frontend
published by the vendor, for a Cyclos 4 server that is commercially licensed.
`OpenCyclos` is a community fork of **Cyclos 3**, the last open-source core,
and it has not been touched since **2021**.

This is a **fourth licence shape** for this file, alongside pass 7's three. Not
"open core" in the usual sense (free core, paid add-ons) but its mirror: **free
shell, paid core.** The practical consequence is specific — you may freely fork,
rebrand and extend the Cyclos UI for a client, including putting an agentic
layer in it, but the ledger underneath is a commercial dependency and must
appear in the client's licence register and cost model from day one. Do **not**
propose `OpenCyclos` as the engine: a five-year-dormant fork of a superseded
major version is a migration project disguised as a platform.

### Apache Fineract — current state, and the gap the community itself names

This file has cited Fineract since its first revision; this pass measures it
rather than assuming it.

| Field | Value |
|---|---|
| Repo | https://github.com/apache/fineract |
| Licence | **Apache-2.0** |
| ★ / push | 2,661 / **2026-11-25** |
| Current stable | **1.15.0** (1.14.0 end-of-life) |
| Standing | **Recertified as a UN Digital Public Good** by the Digital Public Goods Alliance (announced by the ASF, November 2025) |

**The actionable gap, and it comes from the project's own community.** A May
2026 Fineract community note recorded on the Apache GSoC 2026 page states that
Fineract provides **core banking APIs but has no community-maintained
end-user layer**, the former Self-Service API having been removed, and proposes
a standalone Spring Boot **backend-for-frontend** application as the fix.

That is an unusually clean engagement opening, for three reasons: the gap is
**named by the maintainers** rather than inferred by a vendor; it sits at the
**BFF layer**, which is where an agentic interface naturally lives; and it does
not require touching the core banking engine, so it carries none of the
regulatory risk that core changes carry. A studio proposing a conversational or
agentic member-servicing layer for a credit union, cooperative or neobank on
Fineract is building the component the project says is missing — and
Apache-2.0 end to end.

**One caution to carry:** a commercial distribution exists (BaaSFlow, whose CEO
is a Fineract PMC member) which simplifies deployment. That is not a conflict,
but a client comparing "open source Fineract" against a vendor's packaged
Fineract should be told the vendor is a project insider — it changes the support
conversation, not the licence.

### What this pass could not verify, declared

The Fineract 1.15.0 version, end-of-life status and the UN Digital Public Good
recertification come from the project's own site and the ASF news entry via
search results; the BFF gap comes from the Apache GSoC 2026 wiki page. The
repository figures (stars, licence, push date) were measured directly. No
primary-source confirmation was obtained for the UK and commercial items in
this section, and `www.gov.uk` is **outside this session's permitted network
domains**, so any UK government document referenced in `intel/market.md` this
pass is secondary-sourced and marked as such there.

---

## Pass 9 (2026-11-25) — the analytics platforms you customise rather than replace

Previous passes catalogued the systems of record a financial AI engagement sits
on top of: Apache Fineract (core banking), Tazama (real-time financial crime),
Cyclos, the ledger tier. **This pass adds the analytics tier — platforms that
are not systems of record but are just as much "the thing already installed",
and which an AI layer customises rather than replaces.**

### QuantLib — the valuation platform

| | |
|---|---|
| Repo | https://github.com/lballabio/QuantLib |
| Licence | BSD-3-Clause (239-line `LICENSE.TXT`; 180-line copyright roster then a verbatim 3-clause grant) |
| Scale | 7,804★, 2,532 refs, latest tag `v1.44`, pushed 2026-11-25 |
| Bindings | `lballabio/QuantLib-SWIG` (405★, pushed 2026-11-25) — Python, Java, C#, R |

**Why it belongs in this file and not only in `repos/foundations.md`:**
QuantLib is to derivatives valuation what Odoo is to ERP — the open platform
that a serious installation extends rather than replaces, with a plugin surface
(instruments, pricing engines, term structures) that is explicitly designed for
extension. The engagement shape is identical to the ERP one: **do not rebuild
the platform, add the layer the client's business actually needs on top of it,
and use the platform's own test suite as the acceptance gate.**

Customisation surface for an AI layer: instrument and payoff definitions,
calibration routines, market-data adapters, scenario generation. The agent
belongs **outside** the pricing call — proposing calibrations, explaining
sensitivities, triaging which trades moved and why — and never inside it,
because the pricing call is the part with an oracle and the part a validator
will reproduce.

### ORE — the risk platform on top of the valuation platform

| | |
|---|---|
| Repo | https://github.com/OpenSourceRisk/Engine |
| Licence | Modified BSD (`license.txt`, 29 lines, 1,627 B) |
| Scale | 831★, 248 refs, 21 release tags, latest `v1.8.9.1`, pushed 2026-09-15 |
| UI/exploration | `OpenSourceRisk/explORE` (Apache-2.0, 1★) |

ORE extends QuantLib with exposure simulation, XVA, sensitivities and capital
analytics, and is configured by XML rather than programmed — which makes it a
**platform** in this file's sense: the client's portfolio, netting sets,
collateral agreements and scenario definitions are configuration, not code.
LSEG's post-trade group publishes about it, so it is not a lone academic
project.

**The scoping fact to put in any ORE proposal:** `ORE-SWIG`, the Python
binding, has not been pushed since **2024-06-14** while the C++ engine is
current to September 2026. **A Python-first ORE engagement includes binding
maintenance as scope.** `QuantLib-SWIG` carries no such debt.

### Strata — the independent second implementation

| | |
|---|---|
| Repo | https://github.com/OpenGamma/Strata |
| Licence | Apache-2.0 (`LICENSE.txt`, 201 lines, 11,357 B — canonical with appendix) |
| Scale | 3,029 refs, latest tag `v2.9.4`. **Star count not measurable** — `search/repositories` returns HTTP 422 for this org |

Java, from OpenGamma, and **not a QuantLib derivative.** That independence is
its value: it is the only permissive library that can serve as a **differential
oracle** against the QuantLib/ORE stack for the instruments both cover. Two
independent implementations under compatible permissive licences is the
precondition for this KB's differential-oracle patterns (16, 22, 26), and this
is the first time the valuation plane has had one.

### Credit scorecard platforms — the judgment tier that is already built

| Platform | Repo | Licence | ★ |
|---|---|---|---|
| scorecardpy | https://github.com/ShichenXie/scorecardpy | MIT | 814 |
| optbinning | https://github.com/guillermo-navas-palencia/optbinning | Apache-2.0 | 538 |
| toad | https://github.com/amphibian-dev/toad | MIT | 529 |
| scorecardpipeline | https://github.com/itlubber/scorecardpipeline | MIT | 266 |

These are end-to-end scorecard **toolchains**, not algorithms: binning,
WOE/IV transformation, feature selection, model fitting, performance reporting,
PMML export, and in `scorecardpipeline`'s case Excel report generation and
hyperparameter search across the whole pipeline. `optbinning` adds batch and
streaming optimal binning plus counterfactual explanations.

**Engagement consequence:** a client asking for "an AI credit scorecard" in
most cases needs the **governance, monitoring and explanation layer** around one
of these, not a new modelling stack. Three of them are independent
implementations of the same binning mathematics, which makes the acceptance
gate cheap to build (Pattern 31).

### EBA supervisory reporting — the filing path

| | |
|---|---|
| Repo | https://github.com/Meaningful-Data/xbridge |
| Licence | Apache-2.0 (200 lines, 11,356 B) |
| Scale | 10★, 129 refs, pushed **2026-11-25 16:34 UTC** |

Converts XBRL-XML to XBRL-CSV for EBA taxonomies — the COREP/FINREP submission
path, sitting on the EBA's own migration between the two encodings. Small,
current, permissive, and squarely on a mandated obligation with a
machine-checkable output. Customise around it; do not write a second one.

### Recorded as reference architecture, explicitly not a platform to build on

- **`mit-dci/opencbdc-tx`** (MIT at `COPYING`, 931★) — Project Hamilton's
  retail CBDC transaction processor, co-copyright *MIT Digital Currency
  Initiative and the Federal Reserve*. **No push in 20 months**; the whole
  organisation is dormant. The best public description of a high-throughput
  two-phase payment core available under a permissive licence, and not
  maintained. Read and cite; do not link.
- **`FinancePy-Org/FinancePy`** (3,239★, **GPL-3.0**) — the most convenient
  Python derivatives-pricing install in the ecosystem, and copyleft. A team
  reaching for `pip install` lands here rather than on BSD-licensed QuantLib.
  **Run the licence probe before the prototype, not after.**
- **`frtb-net/FRTB`** (13★, **AGPL-3.0**) — the only FRTB capital calculator
  found anywhere. Network copyleft, so unusable as a component in a hosted
  client platform. The FRTB plane has no permissive option at all.
- **`Fincept-Corporation/FinceptTerminal`** (34,209★, **AGPL-3.0**) — a
  terminal-style analytics application. Thirty-four thousand stars does not
  make network copyleft safe inside a client product.

### What this pass did not verify, declared

ORE's association with LSEG post-trade, the ORE release-count numbering and
QuantLib's "de facto standard" status come from project pages and vendor posts
reached through search results, which are self-reported. **Every repository
figure in this section — stars, licence text, line and byte counts, push dates,
ref counts — was measured directly** via `search/repositories`,
`raw.githubusercontent.com` and `git ls-remote`, except `Strata`'s star count
and push date, which are recorded as not measurable.

## Climate and sustainability platforms — new 2026-11-28 (pass 10)

The Odoo-equivalent question for this plane: **which of these is a system you
can stand up, configure and put an agent on top of**, rather than a library
you import? Three qualify, and one that looks like it qualifies is a graveyard.

### `physrisk` + its service tier — the deployable physical-risk platform

| Component | Repo | Licence | ★ | Role in a deployment |
|---|---|---|---|---|
| Engine | https://github.com/os-climate/physrisk | Apache-2.0 | 72 | Physical climate risk calculation |
| Hazard inputs | https://github.com/os-climate/hazard | Apache-2.0 | 15 | Onboarding/derivation of hazard models |
| Service | https://github.com/os-climate/physrisk-api | Apache-2.0 | 3 | Hosts the engine behind an API |
| UI | https://github.com/os-climate/physrisk-ui | Apache-2.0 | 10 | React front end |
| Valuation | https://github.com/os-climate/osc-physrisk-financial | Apache-2.0 | 3 | Converts hazard exposure into financial impact |
| Schemas | https://github.com/os-climate/osc-physrisk-metadata | Apache-2.0 (REUSE pointer) | 0 | Metadata and standardisation |
| Deployment | https://github.com/os-climate/osc-physrisk-deployment | Apache-2.0 | 0 | Deployment tooling (last push 2025-01-22) |

**Engine, inputs, API, UI, valuation layer and deployment tooling all exist and
all are Apache-2.0.** That is a genuine platform, not a notebook. It is the
only complete, permissive, maintained stack this plane offers.

The commercial posture is unusual and worth stating plainly to a client: a
June-2026 FINOS talk by **Joe Moorhouse of BNP Paribas** is titled *"Physical
risk and resilience: using open-source to bring the system in-house"*, and
describes the project as **"a co-operative to create the pre-competitive
building blocks for physical climate risk models."** A tier-1 bank is
publicly insourcing on this stack. **There is no platform licence to sell and
no platform decision to argue** — which moves the whole engagement to
modelling, calibration, data and the agent layer.

### SoSTrades — a configurable modelling platform, Capgemini origin

| Component | Repo | Licence | ★ | Pushed |
|---|---|---|---|---|
| Core | https://github.com/os-climate/sostrades-core | Apache-2.0 | 12 | 2026-10-26 |
| Web API | https://github.com/os-climate/sostrades-webapi | Apache-2.0 | 7 | 2026-09-15 |
| Web GUI | https://github.com/os-climate/sostrades-webgui | Apache-2.0 | 5 | 2026-10-19 |
| Ontology | https://github.com/os-climate/sostrades-ontology | Apache-2.0 | 5 | 2026-09-15 |
| Dev env | https://github.com/os-climate/sostrades-dev-tools | Apache-2.0 | 0 | 2026-10-19 |

Core + API + GUI + ontology + local deployment: a system-of-systems modelling
platform where scenarios are configured rather than coded. **Note the
asymmetry with physrisk: `sostrades-optimization-plugins` is archived**, so
the extension point is partly abandoned while the platform is maintained.

### Arelle — the XBRL platform for anything that must be *filed*

`Arelle/Arelle` (Apache-2.0 by reference, **262★**, pushed 2026-11-27, branch
`master`) is the end-to-end open XBRL platform: GUI, CLI, plug-in manager,
and a `validate/ESEF` disclosure-system plug-in that takes a report package
plus a taxonomy package and validates it.

Two riders that change a statement of work:

1. **Per-plug-in licensing.** Arelle's notice states that plug-ins "have author-specific licensing terms noted in each `__init__.py` header and `__pluginInfo__` structure". The validator you actually run is a plug-in. Inspect it individually.
2. **ESRS support is unverified.** Arelle's ESEF support is documented. For **ESRS** the only evidence located is a 2024 mailing-list thread referencing a Eurofiling presentation about a *draft* taxonomy, with no confirmation in the official docs. **Do not promise ESRS validation on Arelle without testing it against the taxonomy the client actually files.** `aimabel-ai/esrs-xbrl-parser` (ISC, 12★) is the only ESRS-specific permissive code found, and it is ~24 months dormant.

### What is *not* a platform, despite appearances

- **`os-climate/ITR` is ARCHIVED.** The Implied Temperature Rise tool, with `ITR-examples` (UI) and `ITR_api`, read exactly like a deployable portfolio-alignment platform. All three are buried as of 2026-07-10.
- **`hyperledger-labs/blockchain-carbon-accounting` (220★) is ARCHIVED** — the most-starred carbon-accounting project on GitHub.
- **`databricks-industry-solutions/csrd_assistant` is proprietary**, not a platform you may fork: no derivative works, platform-locked, auto-terminating.
- **`os-climate/OS-Climate-Community-Hub` (133★)** is the most-starred repo in the org and is a **collaboration space**, not software. Starting there is reading, not building.

## Open-finance platforms — new 2026-11-29 (pass 11)

Real, deployable systems for open banking / open finance, with the licence read
from the bytes and the maintenance state stated honestly. The pattern of this
plane is unusual: the best-licensed platform is a government sandbox, and the
most capable platform is copyleft.

### The Australian CDR mock ecosystem — the deployable platform to lead with

Five MIT repositories that together stand up a complete open-finance ecosystem
— register, data holder, accredited data recipient, authorisation server and
shared test automation:

| Component | Repo | Licence | Role when deployed |
|---|---|---|---|
| Register | [`ConsumerDataRight/mock-register`](https://github.com/ConsumerDataRight/mock-register) | MIT (byte-verified) | The participant directory the other components trust |
| Data holder | [`ConsumerDataRight/mock-data-holder`](https://github.com/ConsumerDataRight/mock-data-holder) | MIT (byte-verified) | Stands in for the bank exposing accounts |
| Data recipient | [`ConsumerDataRight/mock-data-recipient`](https://github.com/ConsumerDataRight/mock-data-recipient) | MIT (byte-verified) | Stands in for the fintech consuming them |
| Authorisation server | [`ConsumerDataRight/authorisation-server`](https://github.com/ConsumerDataRight/authorisation-server) | MIT (byte-verified) | Consent and token issuance |
| Test automation | [`ConsumerDataRight/mock-solution-test-automation`](https://github.com/ConsumerDataRight/mock-solution-test-automation) | MIT | Shared harness across the four above |

A Java data holder exists for shops that will not run .NET
([`mock-data-holder-java`](https://github.com/ConsumerDataStandardsAustralia/mock-data-holder-java),
MIT, 13★, 2025-02-28).

**Why this one leads.** It is the only open-finance platform measured in any
jurisdiction where the specification *and* the reference implementations *and*
the test tooling carry the same permissive grant from the same public body —
`LICENCE.md`, MIT, Copyright 2018 Data61, grant text explicitly covering *"all
specifications and downloadable reference applications"*. The five mock repos
were re-released together on 2026-10-15.

**What it is not.** These are *mocks*. They are a conformance and development
substrate, not a production data-holder product. Use them to build and certify;
do not propose them as the bank's runtime.

**The portability caveat, stated plainly.** The data model is CDR's, which is
Australian. The architecture, the consent model and the test approach port
anywhere; the schemas do not. For a non-Australian engagement the value is the
*harness*, not the payload.

### Open Bank Project — the most capable platform in the plane, and it is AGPL

[`OpenBankProject/OBP-API`](https://github.com/OpenBankProject/OBP-API) —
**AGPL-3.0 byte-verified** (661 L / 34,520 B, title line `GNU AFFERO GENERAL
PUBLIC LICENSE`), **1,745★**, 2,518 refs, last commit **2026-11-28** — the day
before this pass. It is the most-starred and most actively maintained
open-source open-banking platform in existence, with an API manager
(`API-Manager`, AGPL-3.0) and an explorer alongside it.

**Read the licence before the architecture.** AGPL-3.0's network clause means
offering OBP-API as a service obliges you to make the corresponding source
available to its users. For a bank running it internally that may be
acceptable; for a Globant-delivered SaaS product it is usually the thing that
kills the proposal. Establish the deployment model **before** the first demo,
and if the client needs closed derivative work, this platform is the wrong
starting point no matter how good it is.

### The conformance suites, deployed as platforms rather than read as specs

| Platform | Repo | Licence | State |
|---|---|---|---|
| OpenID Foundation conformance suite | [`gitlab.com/openid/conformance-suite`](https://gitlab.com/openid/conformance-suite) | MIT (byte-verified) | **Alive — last commit 2026-11-28**, 25,237 refs. The engine behind FAPI certification and, through it, UK/Brazil/Australia certification |
| UK Functional Conformance Tool | [`OpenBankingUK/conformance-suite`](https://github.com/OpenBankingUK/conformance-suite) | MIT (byte-verified) | Alive — 2026-11-18. Runs as a Docker image; v1.11.0 targets UK v4.0.1 |
| UK Dynamic Client Registration | [`OpenBankingUK/conformance-dcr`](https://github.com/OpenBankingUK/conformance-dcr) | MIT (byte-verified) | 2026-05-20 |
| Australian standards test suites | [`ConsumerDataStandardsAustralia/standards-testing`](https://github.com/ConsumerDataStandardsAustralia/standards-testing) | MIT (byte-verified) | 2026-08-28 |
| India AA certification framework | [`Sahamati/certification-framework`](https://github.com/Sahamati/certification-framework) | Apache-2.0 (byte-verified) | 2025-05-27 — stale but licensed |

These are the highest-value items in this file for a consultancy, and the reason
is commercial rather than technical: a permissively licensed conformance suite
can be **embedded in a Globant assurance product** and run against a client's
implementation as a deliverable. That is not true of the specifications they
test, three of which are unlicensed.

### Berlin Group / PSD2 platforms — capable, European, and mostly copyleft

[`adorsys/open-banking-gateway`](https://github.com/adorsys/open-banking-gateway)
(AGPL-3.0, 344★), [`adorsys/xs2a`](https://github.com/adorsys/xs2a) (AGPL-3.0
byte-verified, 154★, 2026-07-20) and
[`adorsys/XS2A-Sandbox`](https://github.com/adorsys/XS2A-Sandbox) (AGPL-3.0,
81★) are the deployable NextGenPSD2 stack. The same vendor's
[`xs2a-connector-examples`](https://github.com/adorsys/xs2a-connector-examples)
is **Apache-2.0** (byte-verified) and is the piece you can adapt into closed
work, and [`keycloak-config-cli`](https://github.com/adorsys/keycloak-config-cli)
(Apache-2.0, 1,227★, 2026-11-24) is how you configure the FAPI-compliant
authorisation server in a repeatable way.

[`petafuel/styx`](https://github.com/petafuel/styx) (Apache-2.0 byte-verified,
22★) is the permissive aggregation middleware option and is **stale since
2022-03** — adopt it as code you will own, not as an upstream.

### How to put AI on top of these

The agent layer exists and is MIT, but it is thin — seven repositories, largest
336★ (see `agents/top.md`). The composition that works today:

1. **Stand up the Australian MIT mock ecosystem** as the environment.
2. **Put a conformance suite in CI** — OIDF for FAPI, the UK suite or
   `standards-testing` for functional behaviour. This is the publishable oracle,
   and it is what makes agent output verifiable rather than plausible.
3. **Add the agent above the data boundary only** — an MCP server in the shape
   of `bankmcp` or `EU-Open-Banking-MCP` reading accounts and transactions.
4. **Buy the regulated access.** In EMEA, PSD2 account access requires an
   authorised TPP; three of three independent MIT MCP servers route through the
   same commercial aggregator for exactly this reason. Open source publishes the
   client, never the authorisation.

### What this pass could not verify, declared

`OpenBankingUK/conformance-suite-v2` (a reported Python rebuild of the UK suite)
was **not located or verified** — it is reported by a secondary source only.
`conformance-suite` v1.11.0's claim to target UK standard v4.0.1 is also
secondary; the repository was cloned and its licence read, but release contents
were not inspected. Enable Banking's own licensing and commercial terms were
**not investigated**, despite three catalogued agents depending on it.

## Post-default and collections platforms — new 2026-11-29 (pass 12)

**🔴 This tier does not exist in open source, and the honest entry is the
measurement rather than a padded table.**

There is **no open-source loan-servicing or collections platform** — nothing
that plays the role Odoo plays for ERP, OpenMRS for healthcare or Moodle for
education. Measured this pass:

| Query | Result |
|---|---|
| `loan servicing` | Top hits are unrelated: an e-signing product for loan *applications* (113★ MIT), a school management system (84★ GPL-3.0), a crypto bank (37★). **No servicing platform.** |
| `collection management system` | Pure collision — awesome-lists, CMSs, a stormwater model (387★). |
| `debt collection` | Top permissive hit is `openstack/debtcollector` — a Python **technical-debt** deprecation library (Apache-2.0, 51★). Eponymous and irrelevant. |

**What plays the platform role instead, and it is held already.** **Apache
Fineract** / **Mifos X** (Apache-2.0) is the open core-banking and lending
platform this KB already holds, and it is the only realistic substrate for a
collections build: it carries the loan account, and its API surface already
exposes arrears (`loan.arrears.list`). The plug-in
`openMF/mifos-x-credit-bureau-plugin` (pushed 2026-11-29) is the bureau bridge —
but it is **MPL-2.0**, weak copyleft, so it is a licensing decision before it is
an architecture decision.

**What the regulator publishes, which is the genuinely new entry in this file.**
A US federal supervisor has published 321 repositories under **CC0-1.0** (N83),
and four of them are directly usable as *platform components* rather than as
reference reading:

| Component | Licence | ★ | Role in a build |
|---|---|---|---|
| https://github.com/cfpb/hmda-platform | CC0-1.0 | 107 | A **working regulated-filing intake platform** in Scala, published by the agency that receives the filings. The reference architecture for "system that accepts a regulated submission" |
| https://github.com/cfpb/proxy-methodology | CC0-1.0 | 75 | The fair-lending proxy method — a drop-in oracle (P37) |
| https://github.com/cfpb/amortize | CC0-1.0 | 59 | Amortisation arithmetic for payment-plan construction |
| https://github.com/cfpb/debt-collection-files | CC0-1.0 | 16 | The **model validation notice** content, as mandated. Branch `gh-pages` |

**CC0 belongs in this file's licence vocabulary** and was absent from it: it is a
public-domain dedication, **more** permissive than MIT since it waives even
attribution (N82). A permissive filter written as `MIT OR Apache-2.0 OR BSD`
excludes every US federal publisher.

**How to put AI on top of these.** Fineract (or the client's existing servicing
core) holds the account; **P35's contact-state ledger sits beside it as a
separate durable record**, because the one thing four regulators independently
require is that the vulnerability flag and contact history survive the handoff
*between* systems — which means it cannot live inside any one of them. The
register clients of P36 feed it stop-events. `cfpb/proxy-methodology` tests it.

## Retirement and pension platforms — new 2026-11-30 (pass 13)

### The honest headline: there is no Odoo for pensions, and there is exactly one near-miss

This file's purpose is to name real, customisable platforms — the Odoo / OpenMRS
/ Moodle tier. **For pension administration that tier does not exist.** What
exists is one small cooperative's production system, two copyleft rules engines,
and a public-domain macro model. Named below with their actual limits, because
an informed gap is worth more than a padded table.

| Platform | Repo | Licence | ★ | Pushed | Region | What it really is, and its limit |
|---|---|---|---|---|---|---|
| **Tuleva** | https://github.com/TulevaEE/onboarding-service | **MIT** (1,062 B, `faa376f15681`) | 33 | **2026-11-30** | EMEA | 🔴 **The closest thing on earth to an open pension-administration platform: the live backend of an Estonian member-owned pension fund cooperative**, Java, pushed today, with an MIT frontend (`onboarding-client`, 9★). **Limit: it is one fund in one country with a 1.3M-person population and Estonia's II-pillar rules wired in.** It is a *reference implementation of how a pension provider can be open*, not a multi-jurisdiction product. Read it for shape; do not expect to deploy it elsewhere. |
| **PolicyEngine** | https://github.com/PolicyEngine/policyengine-us | **AGPL-3.0** (34,519 B, `127c562a1168`) | 179 | 2026-11-30 | NA + EMEA | A genuine member-level tax-and-benefit rules engine covering US, UK, Canada and Nigeria, actively developed (pushed today). **Limit: AGPL-3.0. Wrappable through its MIT adapters (`policyengine-claude`, `policyengine-taxsim`, `microdf`), not embeddable in a closed product.** |
| **OpenFisca** | https://github.com/openfisca/openfisca-core | **AGPL-3.0** | 252 | 2026-11-28 | EMEA | The French-origin rules-as-code engine; country packages for France, Czechia and others. **Two limits: AGPL-3.0 core, and `openfisca-france` — the 320★ flagship country package — has no licence file of any name.** |
| **OG-Core** | https://github.com/PSLmodels/OG-Core | **CC0-1.0** (7,047 B, `3853e2a78a24`) | 87 | 2026-11-23 | Global | Overlapping-generations general-equilibrium core, with `OG-USA` (32★) and `OG-UK` (8★) calibrations. **The only pension-relevant platform-scale asset on this plane that Globant can build on with no obligations at all.** Limit: it answers *macro reform* questions (what does this contribution change do to the system), **never** member-level ones (what does it do to this person). |
| **Apache Fineract / Mifos X** | https://github.com/apache/fineract | **Apache-2.0** | — | — | Global | **Already held in this KB.** Named again because it remains the only realistic permissive substrate for member accounts, contributions and payouts — but it is **core banking, not pension administration**: no entitlement rules, no vesting, no decumulation, no scheme accounting. You would be building the pension layer yourself on top. |

### What the commercial tier looks like, and why that matters here

No independent 2026 market-share ranking for pension administration software was
located — recorded as an informed gap, not filled with a vendor directory.
What the sizing sources do agree on:

- **Public-sector plans are the majority of the market** — Mordor puts public
  plans at **51.05% of 2025 market size**.
- **On-premises still dominates deployment** (multiple sources), unusual for a
  2026 software category and a direct consequence of the next point.
- **North America is the largest regional market** (consistent across sources).

The on-prem majority is the commercially important fact for a studio: pension
administration is dominated by **long-lived, heavily customised, on-premises
systems holding 30-to-70-year liabilities**. That is a modernisation and
integration market, not a replacement market — and it is why the useful
open-source play here is **adapters, calculators and assurance harnesses around
an incumbent system**, not a platform that proposes to replace it.

### The platform-shaped gap with a statutory deadline behind it

**Chile's Ley 21.735 obliges every AFP to replace its five multifunds with at
least ten generational (target-date) funds from 1 April 2027.** That is a
national industry rebuilding its entire fund structure, on a hard date, four
months out. The open-source supply for the required artefact is **one stale 2★
repository** (`Kaoriefly/TDF-Design`, MIT, 2024, Chinese-language). There is no
platform, no library and no reference implementation. Detail in
`intel/market.md` under LATAM; the build recipe is **P40** in `compose/patterns.md`.

---

## Pass 14 (2026-12-01) — the catastrophe-modelling platform tier exists, and it is BSD-3

Pass 12 had to report honestly that **no open-source loan-servicing or
collections platform exists**. This plane is the opposite case and it is worth
stating plainly, because the two conclusions came from the same method: a real,
deployable, permissively licensed vertical platform is sitting here with an API,
a Kubernetes deployment, a UI and 300+ models built against its schema.

### The platform — Oasis, the Odoo-equivalent of this plane

| Component | Repo | ★ | Licence | Role |
|---|---|---|---|---|
| Framework / engine | https://github.com/OasisLMF/OasisLMF | 174 | BSD-3-Clause | Model execution, financial module, CLI |
| Deployable platform | https://github.com/OasisLMF/OasisPlatform | 47 | BSD-3-Clause | REST API, job orchestration, multi-model server. **This is the installable product** |
| Compute kernels | https://github.com/OasisLMF/ktools | 29 | BSD-3-Clause (branch `develop`) | C++ ground-up loss and financial module |
| Web UI | https://github.com/OasisLMF/OasisUI | 18 | BSD-3-Clause | R/Shiny front end |
| Reference model | https://github.com/OasisLMF/OasisPiWind | 34 | BSD-2-Clause | The worked example a new model is cloned from |
| Data standard | https://github.com/OasisLMF/ODS_OpenExposureData | 86 | Schema CC0-1.0 / code BSD-3 (README-only) | OED exposure + ORD results schema |
| Format conversion | https://github.com/OasisLMF/OpenDataTransform | 13 | BSD-3-Clause (branch `master`) | Maps between OED and vendor formats such as Verisk/AIR CEDE. **Stale since 2024-03-04** |

**Why this is a genuine platform and not a library collection:** it has a
server, a job model, a UI, a published schema with independent adopters, and a
plug-in contract for models (PiWind is the worked example). Oasis is
insurer-funded, which is exactly why it is permissive — see the funder/licence
mechanism in `repos/trending.md`.

**Vendor-reported adoption, labelled as such:** a Moody's/RMS marketing page
states the OED standard is "utilized by 300 models on the Oasis Loss Modeling
Framework". ⚠️ Vendor source, not independently verified. Independently
corroborated adoption: **PERILS** publishes its industry exposure data in OED,
and **Verisk/AIR** made its CEDE exposure schema publicly available as an open
standard, which is what `OpenDataTransform` bridges to.

### What you still cannot get from the platform

The platform is the pipes. It ships **no calibrated hazard or vulnerability
data**, and the authoritative open datasets for those are either copyleft
(CLIMADA GPL-3.0, OpenQuake AGPL-3.0) or **NonCommercial** (GEM's global
exposure and vulnerability models, CC-BY-NC-SA-4.0). So an Oasis deployment is
a working engine with **no fuel that is free to use commercially** —
specifically no damage functions. A client engagement must therefore arrive
with one of: the client's own claims history, a licensed vendor model, a
negotiated GEM commercial licence, or a peril model built from public hazard
data and the client's own loss experience. **Say this at the start of an
engagement, not after the platform is stood up.**

### Adjacent platforms, placed honestly

| Platform | Licence | Region bias | Why it is on this list |
|---|---|---|---|
| https://github.com/GFDRR/thinkhazard | GPL-3.0, 46★ | Global, development-finance framing | World Bank hazard screening web application. **GPL-3.0 — deployable as-is, not embeddable in a proprietary product** |
| https://github.com/GFDRR/CCDR-tools | GPL-3.0, 35★ | Global South | Country Climate and Development Report analytics; the World Bank's own risk-screening notebooks |
| https://github.com/CLIMADA-project/climada_python | GPL-3.0, 500★ | Global, EMEA-origin (ETH Zurich) | The most complete open impact-modelling platform in existence, and the reason it is not the recommendation above is solely its licence |

### The substrate question, answered the same way as pass 12

For the **policy, claims and billing** systems that sit around a cat model,
there is still no insurance-specific permissive ERP — the mandated ERP/CRM leg
returned the generic set (OFBiz Apache-2.0, Odoo, Dolibarr, ERPNext, Tryton
GPL-3.0, opentaps GPLv2) for the 14th pass running. Oasis replaces the
**modelling** platform, not the policy administration system.


## Pass 15 (2026-12-01) — the trade-documents platform tier: the standards are open, the platforms are not

Plane: **trade finance digitisation and electronic transferable records**.
This is the first plane in this KB where the *standards body* ships
Apache-2.0 code and the *operating platforms* are uniformly proprietary.

### The open tier — a standards body behaving like an open-source project

**DCSA (Digital Container Shipping Association)** publishes its standards and
APIs free and open, and its GitHub artefacts are byte-verified Apache-2.0
(`dcsaorg/DCSA-Code-Lists`, `DCSA-EBL`, `DCSA-Edocumentation` — see
`repos/foundations.md`). The standard set that matters for an eBL build is
three modules: **Issuance** and **Surrender** (carrier ↔ platform) and
**PINT** (platform → platform transfer). DCSA also publishes conformance tools
and sandboxes for testing.

**TradeTrust** (`TradeTrust/tradetrust-website`, Apache-2.0, pushed
2026-12-01) is the live reference implementation, built on the
OpenAttestation document framework. Its title-transfer contracts
(`Open-Attestation/token-registry`) are **archived**, which is the central
caveat for anyone planning to build on it.

### The proprietary tier — what an engagement will actually integrate with

| Platform | Role | Standards position |
|---|---|---|
| CargoX | eBL platform | Implemented DCSA Standard Annex for eBL platform interoperability **v2**, reported June 2026 |
| edoxOnline | eBL platform | Implemented interoperability v2, June 2026 |
| TradeGo | eBL platform | Implemented interoperability v2, June 2026 |
| WaveBL | eBL platform | Implemented interoperability v2, June 2026 |
| eTEU | eBL platform | Implemented interoperability v2, June 2026 |

And the bank-side document-checking tier, which is the layer a studio is most
likely asked to replace or wrap:

| Vendor | Reported users | Function |
|---|---|---|
| Cleareye | JPMorgan, Lloyds | LC/trade document checking |
| Traydstream | Deutsche Bank, SMBC | LC/trade document checking |
| Conpend | BNP Paribas, ING | LC/trade document checking |
| Aurionpro *Fintra* | Pilots reported with banks in India, the Middle East and Southeast Asia | AI-native trade finance platform; vendor describes six autonomous workers with human oversight at defined checkpoints |
| HSBC *Smart Checking* | HSBC | Built in-house |

(Vendor-to-bank mappings are trade-press sourced — see the grading block in
`intel/market.md`. Treat them as directional, not contractual.)

### There is no Odoo for trade documents, and the shape of the gap is specific

The pattern this KB uses — take a permissive vertical platform, customise, put
AI on top — **has no candidate here**. There is no open-source trade-finance
back office. What exists instead is:

1. **Open standards with archived reference code** (DCSA, OpenAttestation).
2. **A live reference website** (TradeTrust) that demonstrates the document
   format rather than running a bank's operation.
3. **Proprietary platforms** holding the actual transactions.

The useful consequence is that the integration surface is *published*: DCSA's
Issuance, Surrender and PINT are open APIs with conformance tooling, so a
studio can build against the standard without licensing a platform, then
certify against whichever platform the client's counterparties use. That is a
materially better position than the fleet-telematics plane, where the
equivalent surface was a vendor SDK under NDA.

### The constraint is not the platform tier, it is the bank

The FIT Alliance 2026 eBL survey (published 21 October 2026; 190 cleaned
records drawn from the ICC, BIMCO, DCSA, FIATA and Swift member networks)
found that a majority of respondents now use eBLs in some capacity, and that
**interoperability and platform fragmentation** are the most-cited concern.
Its stated requirement is the design brief for this plane: banks need
assurance that an eBL's **control, status and transfer can be verified across
the ecosystem**, not merely within one platform.

One widely-repeated framing of the 2026 numbers puts overall adoption at 51.1%
against bank adoption of 22.2% (21.1% in 2024). Those decimals are
**single-sourced** and a second search could not reproduce them; one article
carrying a similar "only a fifth of banks" line appears to date from 2023.
What is robust across sources is the *shape*: roughly half of firms are
eBL-ready, bank uptake is far lower and roughly flat, and the constraint on a
digital-trade transaction is the counterparty's bank rather than the carrier.
Carrier capability is no longer the binding constraint.

## Pass 16 (2026-12-02) — the surveillance platform tier: the supervisors run platforms, the vendors sell them, open source has none

Pattern of this KB's platform tiers so far: a real customisable system exists
(Odoo, OpenMRS, Moodle, Hyperledger Fabric) and AI goes on top. **On the
market-abuse surveillance plane there is no such system.** Ten distinct query
formulations returned no open-source surveillance platform at any level of
adoption. This is recorded as a measured absence, not a silence.

### What occupies the platform slot instead

| Layer | Who owns it | Open source? | Engagement consequence |
|---|---|---|---|
| Detection + case management | Vendors: Nasdaq SMARTS, NICE Actimize, Eventus, Steeleye | **None found** | The client already has one. Do not propose replacing it |
| Supervisory surveillance | **BSM (Brazil), SEBI (India)** — built in-house | No | The supervisor is the counterparty, not the competitor |
| Order-book / market-data plane | Open source, permissive | **Yes, abundant** | This is where a deliverable is built |
| Trading engine | `nautilus_trader` (LGPL-3.0, 31,972★) | Yes, copyleft | Likely already in the client's stack |

### The one platform-shaped open-source asset, and its licence

`https://github.com/nautechsystems/nautilus_trader` — **LGPL-3.0** (7,651 B
`ee907919ec88`), **31,972★ / 4,390 forks, pushed 2026-12-01**. A
production-grade, Rust-native, event-driven trading platform with
deterministic replay. Deterministic replay is exactly what a surveillance
reconstruction needs, which makes it the closest thing to a customisable
platform on this plane.

**Licence boundary, stated plainly.** LGPL-3.0 permits *use and linking* in a
proprietary deliverable; it constrains *modification* of the library itself,
which must stay LGPL and be shipped as such. So: build adapters and
configuration around it, keep client logic in separate modules, and do not
carry patches to Nautilus internals into a closed deliverable. If a change to
the engine is genuinely required, upstream it.

### What the Brazilian supervisor's own platform tells a member firm

BSM, B3's market supervisor, reports running **41 alert and ranking processes,
60 algorithms and 63 standardised queries, of which 11 use machine learning
and AI** — with one ML model cutting false positives **50%** and one AI tool
reducing an investor-behaviour analysis **from four hours to one**. It operates
**MC²D**, continuous monitoring fed by **standardised submissions from
participating institutions**.

A member firm's customisable surface is therefore the **submission**, not the
surveillance: field-level conformance, completeness, timeliness and the
ability to reproduce any submitted figure on request. That is a platform
integration problem with a specification attached — the shape this KB has
repeatedly found to be fundable (pass 9's supervisory-reporting asset, pass
15's eFTI acceptance pack).

### Honest gap

No open-source equivalent of a surveillance **case-management** system was
located either: `case management` returns nothing on this plane. Firms use the
vendor's case module or a generic ticketing system. If a client needs an
auditable case trail, it is a build on a generic workflow engine, not a
customisation of a surveillance platform — because none exists to customise.

## Pass 17 (2026-12-02) — the AEOI plane: the customisable surface is a *government service*

This KB's standing question for a vertical plane is: what real, customisable
platform exists that AI can sit on top of — an Odoo, an OpenMRS, a Moodle?

On the AEOI plane the answer is unusual and better than the question assumes.
There is **no open-source AEOI platform** a firm can deploy. What exists
instead is **a tax authority's own production service, published under
Apache-2.0** — which is not a platform to customise, but something arguably
more valuable: *the other end of the wire, readable.*

### The platform that exists: HMRC's CRS/FATCA service

| Component | Repo | Licence |
|---|---|---|
| Registration backend | https://github.com/hmrc/crs-fatca-registration | Apache-2.0 (11,357 B sha `c71d239df917`) |
| Registration frontend | https://github.com/hmrc/crs-fatca-registration-frontend | Apache-2.0 (11,356 B sha `c5accbbd8546`) |
| Manual submission | https://github.com/hmrc/crs-fatca-manual-submission | Apache-2.0 (11,357 B sha `c71d239df917`) |
| FI record management | https://github.com/hmrc/crs-fatca-fi-management | Apache-2.0 (11,357 B sha `c71d239df917`) |

Four components, four licence files read by bytes. HMRC publishes the whole
MDTP-style service: a Scala/Play backend-plus-frontend pair, an FI management
service and a manual submission path.

**What a member firm can actually do with it.** Not fork it — a UK firm has no
use for running HMRC's registration journey. The value is **conformance**:
these repositories define, in executable form, what the authority accepts —
field validity, the registration state machine, the manual-submission
envelope. A filer-side product can therefore be **tested against the
authority's real contract** instead of against an adviser's summary of it.

This is the same shape pass 9 found in supervisory reporting and pass 16 found
in B3/BSM's MC²D: **the firm's customisable surface is the submission, not the
supervision.** Three independent planes, one conclusion. The difference here is
that for the first time the supervisor's side is not merely *specified* but
**published as running code under a permissive licence.**

### The filer-side substrate that can be customised

| Platform / tool | Repo | Licence | Customisation surface |
|---|---|---|---|
| IRS IDES data preparation (Java and .NET) | https://github.com/IRSgov/IDES-Data-Preparation-Java · https://github.com/IRSgov/IDES-Data-Preparation-Dot-Net | **CC0-1.0** (6,555 B sha `36ffd9dc085d`, identical) | Packaging, signing and encryption for the FATCA gateway — the plumbing nobody should rewrite |
| Offline FATCA/CRS validator | https://github.com/rante-corporation/FatcaValidator | MIT (1,074 B sha `1b42f4116dfd`) | Bundles **FATCA v2.0.1 + CRS v2.0 + CRS v3.0**; the version-straddling validator the 2026/27 migration needs |
| French DAC7 builder | https://github.com/backmarket-oss/dac7 | Apache-2.0 code + **Etalab-2.0** schemas | Generalising one member state's return to many — the per-state divergence *is* the work |
| Schema + Schematron engine | https://github.com/itplr-kosit/validator | Apache-2.0 (10,173 B sha `a6cba85bc92e`) | **Ships no rules.** You supply the AEOI business rules — which is exactly the customisable asset |
| Python XSD substrate | https://github.com/sissaschool/xmlschema | MIT (1,131 B sha `de71695b2db6`) | Validation + XML↔Python conversion under a Python AEOI builder |

### Why Schematron, not XSD, is the asset on this plane

AEOI rejections are mostly **business-rule** failures, not schema failures: a
TIN omitted where the schema permits omission but the regime does not; a
residence country inconsistent with a self-certification; a mandatory
`DocRefId` reused across periods. XSD cannot express these; **Schematron can.**

`itplr-kosit/validator` ships an engine with **no rules at all**, which makes it
the ideal base: the rule set becomes **client-owned configuration with a
written rationale** — the same conclusion pass 16 reached about surveillance
thresholds, for the same reason. A regulator will ask the firm to justify the
rule, so the firm must own it, not inherit it from a repository.

### Honest gaps on this plane

- **No deployable open-source AEOI platform.** There is no Odoo of AEOI. The
  category is served by commercial vendors, and that is a market fact, not an
  absence of demand.
- **No CARF or DAC8 platform of any kind in the open**, for a duty live since
  **1 January 2026**.
- **No open self-certification / due-diligence workflow.** The only artifact is
  a single HTML pre-check file that disclaims itself.
- **`zmokiem-ui/MDES-XML-Studio`** bundles official CRS/FATCA/CbCR XSDs and
  mirrors MDES validation rules, which makes it a genuinely useful **reading**
  of the form — but it carries **no licence file anywhere in its tree**, so it
  is a specification to study and **never** a component to ship.
- **`ConductionNL/shillinq`** holds the only CbCR generator located and is
  **EUPL-1.2**: run it across a process boundary, do not vendor it.

## Pass 18 (2026-12-02) — the depositor-file plane: the platform tier is proprietary, and the customisable surface is the core banking system

On the trade-documents plane (pass 15) this KB found open standards and closed
platforms. On the surveillance plane (pass 16) it found supervisors running
platforms and vendors selling them. The depositor-file plane is the starkest
yet: **the standards are published by regulators, the platforms are entirely
proprietary, and open source has nothing — not a product, not a component.**

### The real platform tier — all proprietary, named so the market map is honest

| Platform | Vendor / origin | Jurisdiction | What it does | Licence |
|---|---|---|---|---|
| SCV Forza | Macro Global (UK) | UK (PRA/FSCS) | Generates the FSCS **SCV and Exclusions View** files from any core banking system; scheduled runs, controlled re-runs, validations, reconciliation workflows | Proprietary |
| SCV Alliance | Macro Global (UK) | UK (PRA/FSCS) | The audit companion: evidence packs with run logs, **file hashes**, sign-offs, exception reports. Aimed at the PRA/FSCS review programme | Proprietary |
| IRIS iDEAL | IRIS RegTech | South Africa (CODI) | Aggregates depositor data across multiple core banking systems into a unified depositor view for South Africa's deposit insurance scheme reporting | Proprietary |
| IRIS DIS | IRIS RegTech | Multi-jurisdiction | Deposit-insurance platform marketed end-to-end from data ingest to payout. **Vendor claim, not independent evidence** | Proprietary |

Two observations that matter for positioning. First, **Macro Global sells the
audit trail as a separate product from the file generator** — which tells you
where the client's actual pain is: not producing the file once, but *proving*
how it was produced. Second, these vendors target **smaller institutions,
credit unions included**, because large banks build in-house. That splits the
market cleanly and the open-source-plus-services play sits on the small end.

### The customisable surface: there is no vertical platform to extend, so extend the core

With no open platform for deposit protection, the surface a studio can
customise is the **core banking system that holds the deposit records** — and
on that, this KB already has a verified permissive asset tier. `Fineract`
(already tabled on this KB, 47 hits across six files) is the relevant one: an
open core whose deposit tables you control, which is exactly what you need to
emit a prescribed depositor file without fighting a vendor's data model.

**The honest architecture, and it is the inverse of the usual advice:** do not
look for a deposit-insurance platform to fork. Build a thin, jurisdiction-aware
**emitter + validator** on top of whatever core the client already runs, using
the permissive record-linkage and validation stack in `repos/foundations.md`.
The domain logic that matters is small — aggregation rules, exclusion rules,
field maps — and it is *published by the regulator for free*. What is expensive
is the data quality underneath it, and that is a generic problem with excellent
permissive tooling.

### Why no open-source platform will appear here, stated as a prediction

A vertical platform needs recurring revenue or recurring use. The depositor
file has neither: a bank runs it in anger once, and the rest is testing. The
*testing* is recurring — annually in the US and Canada, continuously in Japan,
with CEO attestation in Australia — which is why the proprietary products that
do exist (SCV Forza, SCV Alliance) are **sold as assurance tooling, not as
payout tooling**. If an open-source project ever appears on this plane, expect
it to be a **validator** rather than a generator, because the validator is the
part that runs every month. That is the shape to build, and the shape to watch
for.

## Pass 19 (2026-12-02) — the dormant-money plane: a free closed incumbent is sitting on the floor of the market

The platform tier on this plane is proprietary, and for once the *reason* is
measurable rather than inferred. It is not immaturity and it is not a missing
format — the format is public and has been stable since 2004. It is that **the
entry-level product is already free, already endorsed by the states, and
closed.**

### The incumbent that explains the absence

| Platform | What it is | Licence / model | Why it matters to the open-source question |
|---|---|---|---|
| **HRS Pro** (`hrspro.unclaimedproperty.com`) | Holder reporting software that emits the NAUPA standard electronic format | **Closed source. Basic/Standard edition free; Enterprise paid (desktop or web)** | The National Association of State Treasurers' unclaimed-property network states that state programs **accept the free HRS Pro basic version**. A free, state-blessed tool occupies exactly the slot an open-source NAUPA writer would occupy. The free tier is capped — reported as one company and one user, ~100 properties, no export — so the paid upgrade path, not an open competitor, is the designed exit |
| **Kelmar, Sovos, Tracker (Eagle Technology Group)** | Enterprise unclaimed-property compliance suites, multi-state, audit-facing | **Proprietary, commercial** | These sell the thing that does not commoditise: 50+ jurisdictions of rule drift, and audit defence |

**The encryption detail is the real moat, and it is concrete.** HRS Pro's own
documentation describes producing an **encrypted `.hde` file** for states able
to accept encrypted submissions; Mississippi's treasury describes the tool as
creating "a naupa-encrypted hde file". An open-source project can emit the plain
fixed-width NAUPA record from a published layout. It cannot unilaterally emit a
proprietary encrypted envelope that a state system will accept. **The open part
of the pipeline ends exactly where the submission channel begins** — which is
the same shape pass 18 found on the depositor-file plane and the same shape
pass 15 found where the specification was the unfree layer.

### The customisable surfaces that do exist

There is no platform to fork here, so the engagement attaches to something else.
Three real surfaces, in order of how much of the work they carry:

1. **The core banking system** — the dormancy flag, the last-contact date and
   the balance all originate here, and pass 18 reached the same conclusion from
   the depositor-file side. For a client on an open core, `apache/fineract`
   (already tabled in this KB) is the integration point: dormancy is a field and
   a clock, not a product.
2. **The owner-resolution stack** — the eight permissive repositories in
   `repos/foundations.md`. This is where a differentiated deliverable is
   actually built, because matching owners is the part that is both hard and
   unserved.
3. **The public discovery portals** — these are **government services, not
   platforms**, and cannot be customised. They are listed because they define
   the integration contract on the owner's side, and because the per-region
   differences in `intel/market.md` are visible in them:

| Jurisdiction | Portal | What it actually does |
|---|---|---|
| US (multi-state) | `missingmoney.com` | NAUPA-affiliated multi-state search |
| Canada | `unclaimedproperties.bankofcanada.ca` | Central-bank register, name search |
| Switzerland | `dormantaccounts.ch` | Publication platform — publication is a *legal step* here, not a convenience |
| India | RBI **UDGAM** | Search only. Explicitly **not** a claim-settlement portal |
| Brazil | **SVR** (`valoresareceber.bcb.gov.br`) | Search plus redemption request; money never leaves the institution |
| Australia | ASIC **Moneysmart** unclaimed money | Search against ASIC's national register |

### The shape to build, and the shape to expect

Pass 18 predicted that if open source ever appears on a plane like this it will
be a **validator rather than a generator**, because the validator is the part
that runs every month. This plane gives the prediction its first test and the
result is mixed in an informative way: the one substantial repository on the
plane (`escheat-agent`, unlicensed) contains **both** a writer and a validator
plus versioned per-state rule packs — so the generator *was* built — but it was
built as a hackathon entry and never licensed, which leaves the validator
prediction intact in practice if not in intent.

**For a Globant engagement the product is the assurance layer, not the filer.**
The client keeps HRS Pro or Kelmar for submission. What they cannot buy is proof
that the owner search and the statutory notice were done properly — and that is
precisely the claim that survived dismissal in *Knellinger v. Young*
(`intel/trends.md` T110). Sell the evidence trail, not the file.

## Pass 20 (2026-12-04) — the APP-scam reimbursement plane: the customisable surface is an open detection platform, and the allocation layer is a spreadsheet nobody has replaced

### The platform tier

| Platform | Repo / home | Licence | Customisable surface for this plane |
| --- | --- | --- | --- |
| Tazama | https://github.com/tazama-lf | Apache-2.0 | **The one real open platform here.** 4.0 (July 2026) added case management, rule authoring, data onboarding and analytics to the real-time monitoring engine. Linux Foundation Charities, Gates Foundation support, registered Digital Public Good, no licence cost. Joined the Global Anti-Scam Alliance 30 July 2026 |
| Apache Fineract | https://github.com/apache/fineract | Apache-2.0 | Core banking ledger. Already carried in this KB; relevant here only as the account substrate a claim posts against |
| Mojaloop | https://github.com/mojaloop | Apache-2.0 | Interoperable switch. Relevant where the scam crosses PSPs on a switch you operate |

**Tazama is the Odoo-shaped asset on this plane**: a complete, permissive,
customisable system that an AI layer sits on top of. The build is
**rules and typologies in Rule Studio plus the claim workflow in case
management**, not a new platform.

### What is proprietary, and what that means for the allocation layer

No open platform computes a reimbursement allocation. Commercially, scam and
APP fraud is a crowded category — fraud detection is the single most-cited AI
use case in the APAC adoption surveys — but the specific act of **deciding and
splitting the loss** sits inside bank-internal process and vendor case tools.

Honest reading for an engagement: the client almost certainly already buys
detection. **The gap is between detection and payment**: the decision record
that says why this claim was reimbursed, under which limb, with which evidence,
inside the regime's clock. In the UK that clock is five business days; in
Singapore and Australia there is no clock but there is a third party who will
read the file.

### Declared gaps in this tier

- **Apache OFBiz and Dolibarr were not searched** on this plane. Recorded as a
  limit of coverage, not as an absence.
- **No open-source AFCA or MAS/IMDA submission tooling located.** Unlike HMRC on
  the Pillar Two plane (enterprise 36), **no scam regulator in any of the five
  jurisdictions publishes code or a schema.** The asymmetry is worth naming: tax
  authorities publish reference implementations; scam regulators publish
  dashboards and determinations.

## Pass 21 (2026-12-04) — the Sharia-compliance plane: no open platform produces an Islamic contract, and Fineract is the one that should

The platform tier on this plane is **measured empty, not assumed empty.** Every
figure below is a `search/code` count against the named repository, run this
pass.

### The measurement

| Platform | Licence | `murabaha` | `sukuk` | `AAOIFI` | `ijarah` | `shariah` |
| --- | --- | --- | --- | --- | --- | --- |
| [apache/fineract](https://github.com/apache/fineract) | Apache-2.0 | **0** | **0** | **0** | **0** | **0** |
| [odoo/odoo](https://github.com/odoo/odoo) | LGPL-3.0 | **0** | 1 — see below | — | — | — |
| [frappe/erpnext](https://github.com/frappe/erpnext) | GPL-3.0 | **0** | — | **0** | — | — |

Repository-level census: `odoo islamic finance` → **0 repos**,
`erpnext islamic sharia` → **0 repos**, `islamic banking core banking system`
→ **TOTAL = 1** (`Geesey054/islamic-mfi`, 0★, no licence, 2026-07-26).

**The single Odoo `sukuk` hit is `addons/l10n_ke/data/l10n_ke.item.code.csv` —
the Kenyan localisation item-code table.** It is a customs/item code list, not
Islamic finance. Sampling that one hit instead of counting it is the only reason
this pass did not report Odoo as partially covered. Third homonym trap of the
plane; see T132.

### ★ Fineract is the sharpest gap in this KB's platform tier

Apache Fineract is the obvious substrate: Apache-2.0, a real core banking
system, built for exactly the institution sizes that dominate Islamic
microfinance. It scores **zero on all five probes.** Meanwhile:

- Integrator marketing pages claim the capability already exists. **Intelligrow**
  (Mifos/Fineract implementer, Dubai) says it configures the platform for
  "Sharia-compliant products such as Murabaha, Ijarah". **Fiter** says Murabaha
  lending is already running on Fineract at its clients, with no technical
  detail. **CoorB** lists Apache Fineract / Mifos X among the systems its
  Murabaha and Tawarruq modules connect to. All three are vendor pages —
  **unverified, and flagged as such.**
- The only artefact located is [a pull request on a personal
  fork](https://github.com/wkigenyi/fineract/pull/1): a Salaam Murabaha
  proof-of-concept adding a deal API for purchase, sale and rebate plus a guard
  blocking disbursal before the purchase is recorded. It sits under a custom
  path and modifies no upstream file. **It is one person's POC for one bank's
  product, not an Apache-released feature.** Note that this fork is invisible to
  `search/repositories` because search excludes forks.

**So the capability exists in the field and nowhere in the commons.** Every
Islamic Fineract deployment has apparently been re-implemented privately by its
integrator. That is a reusable-asset opportunity with an unusually clear shape:
the contract mechanics are published (AAOIFI SS), the substrate is Apache-2.0,
and the work has demonstrably been done several times over behind NDAs. Mifos
contributed Mifos X to the ASF in 2015; there is no technical barrier to an
upstream Islamic product module, only the absence of anyone funding it.

### What is actually available to customise, by tier

| Tier | Option | Licence / status | Reality |
| --- | --- | --- | --- |
| Core banking substrate | [apache/fineract](https://github.com/apache/fineract) | Apache-2.0 | Zero Islamic support upstream. Customisable, and that is the entire proposition |
| API / integration layer | [Islamic-Open-Finance](https://github.com/Islamic-Open-Finance/iof-openapi) spec + SDKs + Helm | Apache-2.0, 0★, stale since May 2026 | Real OpenAPI 3.1 spec (43 paths, 59 ops) and typed SDKs. Names only murabaha and zakat. Skeleton, not a standard |
| Screening / fatwa layer | [mahmut808/aaoifi-shariah-compliance-engine](https://github.com/mahmut808/aaoifi-shariah-compliance-engine) | **AGPL-3.0** | The most substantial open AAOIFI engine (58 KB core, trilingual AR/TR/EN) — and AGPL blocks proprietary embedding |
| Screening, permissive | [goww7/halalterminal-claude-skills](https://github.com/goww7/halalterminal-claude-skills) | Apache-2.0 + NOTICE | Usable, but its NOTICE carries "Powered by Halal Terminal" into your derivative |
| Sukuk analytics | [FaiyazEnayet/sukuklab](https://github.com/FaiyazEnayet/sukuklab) | MIT | Genuine pricing/curve/risk library. Julia, which is a staffing constraint, not a technical one |
| Accounting / FAS reporting | **nothing** | — | **No permissive implementation exists. The clean gap of the plane** |
| Microfinance CBS | [Geesey054/islamic-mfi](https://github.com/Geesey054/islamic-mfi) | no licence, 0★ | The entire `islamic banking core banking system` result set, in one unlicensed repo |

### The proprietary incumbents, named as what they are

**Temenos T24** is the system the open alternatives position themselves
against. **CoorB** sells Murabaha and Tawarruq modules as components.
**Emirates Islamic** runs *EI SmartFinance*, offering instant approvals for
Sharia-compliant personal finance with automated checks. **Blade Labs** is
building *Ask Ali*, an AI assistant for Islamic finance. These are trade-press
and vendor-page sourced and are listed as market context, **not as verified
capability**.

One structural note from the EMEA reporting that bears directly on
customisation effort: Islamic product approval involves **more stakeholders than
a conventional one** — legal, compliance, audit *and* Shariah scholars. Any
agentic workflow on this plane inherits a human approval gate that does not
exist in the conventional equivalent, and the gate is a scholar, not a
reviewer. Design for it rather than around it.

### Declared limits of this tier's coverage

**Apache OFBiz and Dolibarr were not probed** — the same two platforms
enterprise 36 and pass 20 also left unprobed. This is now the **third
consecutive pass** leaving the same two gaps, which makes it a standing
coverage limit of the fleet rather than an oversight of one pass. **Temenos,
Oracle FLEXCUBE and Path Solutions iMAL were not assessed** for Islamic module
depth; only Temenos is named above and only as a competitive reference point.

## Pass 22 (2026-12-05) — the operational-resilience plane: four "open source GRC platforms" and only one of them is open source

This plane's customisable surface is the GRC platform — the thing a studio puts
an agentic layer on, the Fineract of this plane. There are four obvious
candidates. **Every licence below was fetched as bytes from the repository and
read; the GitHub API was wrong about three of them.**

| Platform | Repo | What the API says | What the file says | Buildable for a client? |
|---|---|---|---|---|
| CISO Assistant | https://github.com/intuitem/ciso-assistant-community | NOASSERTION | **Dual: AGPL-3.0 for the repo, intuitem Commercial Licence for everything under `enterprise/`** | Self-host yes; embedding in a proprietary deliverable **no** |
| OpenGRC | https://github.com/LeeMangold/OpenGRC | NOASSERTION | **Elastic License 2.0** — may not be offered to third parties as a hosted or managed service | **No.** Source-available, not open source |
| SimpleRisk | https://github.com/simplerisk/code | NONE | **No licence file at any of LICENSE, LICENSE.md, LICENSE.txt, COPYING, license.txt** on `master`. Only the satellite repos `simplerisk/docker` and `simplerisk/setup-scripts` carry MPL-2.0 | **Not as it stands** — the core has no grant |
| MONARC | https://github.com/monarc-project/MonarcAppFO | AGPL-3.0 | AGPL-3.0 (131★, pushed 2026-12-04) | Self-host yes; service exposure triggers §13 |

**So the honest answer for this plane is that there is no permissive GRC
platform.** The closest thing to a safe base is not a GRC platform at all:
`https://github.com/usnistgov/OSCAL` (981★, **US worldwide public domain**),
which gives control catalogues and an assessment-results format with no licence
obligations whatsoever, and `Arelle/Arelle` (Apache-2.0) for the filing side.
A studio that needs a UI ships its own on top of those two rather than forking
CISO Assistant and discovering the `enterprise/` directory later.

**Eramba, named in every roundup, is excluded on its own evidence:** its current
FAQ states the Community and Enterprise editions have accessible code but are
**not** open source. This was not verified at the repository level this pass and
is recorded as a reported-not-measured item.

**What the platforms do not do, and it is the whole plane:** none of the four
produces the artefact the regulator actually collects. CISO Assistant, OpenGRC,
SimpleRisk and MONARC all model risks, controls and assets; **not one of them
emits an xBRL-CSV report package against the EBA DORA taxonomy.** The register
tools in `repos/foundations.md` emit the package but have no asset model. The
gap between them is a product, and it is Pattern 72.

## Pass 23 (2026-12-05) — the retail-disclosure plane: there is no platform, and the "platform" is Excel

This KB's purpose for `verticals/solutions.md` is to name **working systems a
studio can fork and put an agentic layer on** — the Fineract-for-banking, Odoo-
for-ERP role. On this plane, measured rather than assumed:

**There is no open-source retail-disclosure platform in any region.** Not one.
The queries, first-hand `gh api search/repositories`, 2026-12-05:
`European PRIIPs Template` **0**, `EMT MiFID template` **0**,
`consumer composite investments` **0**, `UCITS KIID` **0**, `KIID generator`
**0**, `product disclosure statement ASIC` **0**, `risk return summary XBRL`
**0**. `PRIIPs` returns 20 repositories of which **2** have 3 or more stars.

**What occupies the platform slot is a private Excel template.** FinDatEx — a
consortium, not a regulator — maintains the EPT and EMT and distributes them as
workbooks. The commercial layer on top is proprietary (AlphaOmega and similar
KID-production services). **The customisable surface a studio would normally
fork does not exist; what exists is a file format somebody else versions.**

### So what *can* be built on, honestly ranked

1. **`CaptorAB/findatex-schemas` (MIT, bytes verified, branch `master`)** — the
   only artefact on the plane that behaves like a foundation: machine-readable
   schemas for the templates. **Fork target.** It is schemas, not a platform;
   you are building the platform.
2. **`monoid-gmbh/kid-annexes` + `kid` (MIT)** — the only open implementation of
   the RTS annex methodology. Haskell and Futhark, which is a real staffing
   constraint, and **the author declares it incomplete and possibly wrong**.
   Treat as a *specification in executable form*, i.e. read it to build, do not
   ship it.
3. **`org-regit-io/regit-covariance` (Apache-2.0)** — ships as a Rust crate with
   a clean dependency story and primary-source citations per algorithm. **The
   most production-shaped code on the plane**, and it solves the *validation*
   problem rather than the *production* problem.
4. **The generic filing stack for North America** — `Arelle/Arelle` +
   `dgunning/edgartools`. For the US arm this is not a compromise, it is the
   right answer: the artefact is Inline XBRL and these read Inline XBRL.
5. **Brazil only: the corpus itself.** `dados.cvm.gov.br/dataset/fi-doc-lamina`
   publishes monthly ZIPs of every fund's lâmina (Jan–Jul 2026 listed, resource
   updated 2026-10-26), under CVM Resolução 175. **No other region publishes the
   population.** The two repos that touch it —
   `royopa/morph-cvm-laminas-fundos` (1★, stale 2022) and
   `VitorMRCNeves/FundosRAG-CVM` (0★, a multimodal RAG over all CVM
   regulations, lâminas and prospectos) — are **both unlicensed**, so the asset
   is the dataset, not the code.

### 🔴 The one to keep away from the compose list

**`karlkauc/findatex-validator`** is, functionally, the platform piece this
plane is missing — a FinDatEx validator, 199 refs, pushed 2026-11-30. **Its
licence is a modified Apache-2.0 (−89 B; §4 and §9 operative text altered; the
right to charge a fee for support deleted) while its README asserts Apache-2.0
three times.** See T141a for the diff. **Do not put it in a client stack.** One
upstream issue could fix it, and that issue is worth opening.

### What this means for a studio engagement, stated without hedging

**On this plane you are not customising a platform; you are writing the platform
nobody wrote.** That is a larger engagement and a better one, but it must be
scoped as a build, not a configuration. **And do not scope it for the UK:** the
FCA's CCI regime (PS25/20, effective 2026-04-06, mandatory 2027-06-08) **removed
the prescribed templates, page limits and formatting entirely**, so there is no
artefact to produce. See T137.
## Pass 24 (2026-12-06) — the beneficial-ownership plane: the platform exists, it is AGPL, and the one that was running has been switched off

This file's job is to name **working systems a studio can fork and put an
agentic layer on** — the Fineract-for-banking, Odoo-for-ERP role. On this plane,
measured rather than assumed, the answer is unusually specific: **a forkable
platform does exist, which is more than pass 23 could say — but the two best
pieces are copyleft, and the hosted instance is dead.**

### What occupies the platform slot

| Candidate | Licence (bytes) | ★ | Status | Verdict for a studio |
|---|---|---|---|---|
| https://github.com/openownership/register | **AGPL-3.0** 34,523 B / `8486a10c4393` | 20 | **ARCHIVED** (`archived: true`, last push 2024-10-30) | **The only full transnational register implementation in the open — and it is switched off.** Ran over UK, Denmark, Slovakia and Armenia data; the public instance closed 2024-11-29. Forkable as an architecture reference; **not** forkable as a maintained base |
| https://github.com/openownership/bods-uk-psc-pipeline | **AGPL-3.0** 34,523 B / `8486a10c4393` | 5 | Live (2026-04-13) | **The most functionally valuable component on the plane.** Turns the UK PSC bulk corpus into BODS v0.4 statements. AGPL, so it governs the service built around it — route per Pattern 89 |
| https://github.com/openownership/beneficial-ownership-explorer | **AGPL-3.0** 34,523 B / `8486a10c4393` | 3 | 2025-10-15 | Web app for dynamic querying of BO APIs. The nearest thing to a ready front end, also copyleft |
| https://github.com/openownership/register-sources-bods | **Apache-2.0** **11,357 B / `c71d239df917`** | 1 | 2024-08-05 | **The permissive route.** A library explicitly designed for inclusion against any BODS source. Lower level than the archived register, and the correct base when the client needs to own the result outright |
| https://github.com/openc/WhoControlsIt | **GPL-3.0** 35,120 B / `fe3eea6c599e` (`LICENSE.md`) | 10 | 2026-07-15 | A proof-of-concept BO database, independent of Open Ownership. GPL-3.0; useful as a second architecture opinion |
| https://github.com/mysociety/bluetail | **MIT** 1,066 B → norm **1,020 B / `fe2a9817987f`** | 13 | **Stale** — last push 2021-06-09 | Combines beneficial ownership **with contracting data** — the procurement-integrity use case, which is the highest-value LATAM application of this plane. **Permissive but five years cold:** treat as a design, not a dependency |

### The honest conclusion, stated as the licence routing it actually is

**There is no permissively-licensed, maintained, runnable beneficial-ownership
platform.** The choices are: a **permissive library** at too low a level
(`register-sources-bods`), a **copyleft pipeline** at exactly the right level
(`bods-uk-psc-pipeline`), an **archived** full implementation, or a **stale MIT**
prototype. **This is a build with a strong head start, not a configuration** —
and which of the four you start from is decided by the client's licence
tolerance, not by engineering preference. Pattern 89 makes that routing explicit.

**What you are not short of is the data layer and the agent layer.** The UK
publishes a free monthly PSC corpus; Norway and Denmark publish bulk; BODS gives
a target schema with an Apache-2.0 grant; `visualisation-tool` (Apache-2.0, 29★)
gives the graph UI; and seven MCP/agent repos already wrap live registers. **The
missing middle is the register service itself** — and that is the engagement.

**Do not scope this for the United States.** The Corporate Transparency Act's
reporting duty was **permanently repealed for all domestic entities and US
persons** by FinCEN's final rule of 2026-08-11, effective **2026-08-14**. There
is no domestic register artefact left to produce, populate or validate. What
survives is the **CDD Rule** obligation on financial institutions to collect
beneficial ownership at account opening — a *private* KYC workflow, not a
register — and that is a different product with a different buyer. See T146 and
Pattern 86.

## Pass 25 (2026-12-06) — the crypto travel-rule plane: the platform exists, it is MIT, it is self-hostable, and joining it is somebody else's decision

**This is the first plane in this KB where the permissive platform is not the
problem.** Pass 23 found the "platform" was Excel; pass 24 found the running
register had been switched off. Here there is a genuine, actively developed,
**MIT-licensed, self-hostable platform** — and the obstacle is downstream of the
software entirely.

### The permissive platform tier — real, current, forkable

| Platform | Repo / home | Licence (verified bytes) | Customisable surface for this plane |
|---|---|---|---|
| **TRISA Envoy** | https://github.com/trisacrypto/envoy | **MIT** 1,088 B / `1552af3fb786` → canonical | **The Fineract-equivalent of this plane.** A complete travel-rule node: self-hosted in the institution's own environment, **REST/JSON API over IVMS 101**, and it speaks **both TRISA and TRP**. Put an agent layer on the REST API and you have a travel-rule product. Pushed **2026-11-30**; stewarded by the OpenVASP Association since ~Oct 2026 |
| **TRISA Global Directory** | https://github.com/trisacrypto/directory | **MIT** 1,086 B / `564976e4a5b2` → canonical | The registration, discovery and **mTLS certificate** service. Forkable for a **private consortium** — which is the single most important customisation on this plane, because a closed-group deployment (one bank, its subsidiaries, its named counterparties) sidesteps the global reachability problem entirely |
| **OpenKYCAML** | https://github.com/Lazy-Jack-Ltd/OpenKYCAML | **Apache-2.0** 11,357 B / `c71d239df917`, byte-identical to canonical | Open-source KYC/AML platform that **advertises itself as an IVMS 101 superset supporting TRISA, TRP and OpenVASP**. If that claim holds it is the only single platform spanning both the screening and messaging controls. ⚠️ **Claim unverified functionally this pass — licence verified, capability not.** Needs a dedicated audit before any client commitment |
| **Sumsub GTR gateway** | https://github.com/sumsub/gtr-gateway | **MIT** 1,078 B / `cf2a38bdce7b` → canonical | Not a platform but the **reference trust boundary**: it shows exactly which functions must execute inside the VASP perimeter (credential auth, Ed25519 PII encryption, egress IP) and which may leave. **Use it as the architecture diagram for any build**, whoever the vendor is |
| **ComplyRail** | https://github.com/ComplyRail/complyrail-app | ⛔ **No grant** (`NOASSERTION`, byte-probed) | The only **on-chain** approach found: a Soroban contract holding a VASP registry and thresholds for **Stellar anchors**. Architecturally the most novel thing on the plane. **Unusable in client work without a licence** — worth one email to the author |

### The proprietary tier, and why it matters more here than on other planes

**On a bilateral duty the market structure *is* a technical constraint**, so the
closed platforms cannot be dismissed as competitors — a client's counterparties
are probably on them.

- **10+ competing travel-rule networks exist and most do not interoperate**
  (secondary channel, consistent across sources). **FATF does not require tool
  interoperability** — one of the four structural gaps it names, alongside the
  sunrise issue, supervisory capacity and unhosted wallets.
- Named commercial networks and vendors encountered: **Notabene**,
  **VerifyVASP**, **Sygna**, **Global Travel Rule (GTR)**, **21 Analytics**,
  **CoolBitX**. Consolidation is under way **by acquisition** —
  **VerifyVASP acquired Sygna in April 2026** — and **by bridge** — **TRP and
  TRISA announced interoperability in November 2023**.
- ⚠️ **The open platform's advantage is specifically that `envoy` speaks two
  protocols.** In a market where the standard-setter declines to mandate
  interoperability, **multi-protocol support is the feature**, and it is the one
  the MIT option already has.

### What a studio should actually sell here

**Not "travel-rule compliance" — a client cannot buy that from a software
vendor, because half of it is a counterparty's behaviour.** Three sellable
shapes, in descending order of how well the open source supports them:

1. **A private-consortium deployment** (fork `directory` + `envoy`): a defined
   group of VASPs, intra-group transfers fully compliant, no global reachability
   problem. **Fully supported by the permissive stack today.**
2. **A perimeter/integration engagement**: keep the client's existing commercial
   network membership, and build the internal plumbing — payload construction,
   name matching, exception queues — against `envoy`'s API shape and
   `gtr-gateway`'s trust boundary.
3. **The exception desk**: the sunrise gap, unhosted wallets and
   failed name-matches are **documented human decisions**, and that is where
   `ahmeraza/fraud-ai-investigator`'s human-in-the-loop pattern and the
   screening agents in `agents/top.md` compose. **This is the layer the open
   source does NOT cover and the one every regime leaves to the firm.**

⚠️ **Not measured this pass:** whether any of the named commercial networks
publishes a conformance test suite a studio could build against, and whether
`OpenKYCAML`'s multi-protocol claim is real. Both are cheap, both are declared
open rather than guessed.

## Pass 26 (2026-12-07) — the accessibility vertical: the platforms a bank actually exposes to a consumer, and the one layer with no open source at all

**Plane: accessibility as a financial-services duty** (EAA / Directive (EU)
2019/882 Annex I, EN 301 549, BFSG, BCRA "A" 7517/2022, ADA Title III, e-MAG,
MinTIC 1519/2020, KWCAG 2.1, JIS X 8341-3). Reasoning in `intel/trends.md`
**T166–T179**.

**The EAA does not regulate a bank's core ledger. It regulates the surfaces a
consumer touches** — the web channel, the mobile app, the documents the service
hands over, and the **self-service terminal**. That maps onto four platform
layers, and they are in very different states.

### Layer 1 — The banking platform a studio would customise

| Platform | Licence | ★ | What it is | Accessibility state |
|---|---|---|---|---|
| **Apache Fineract** — https://github.com/apache/fineract | **Apache-2.0 per API; licence file NOT located at 16 probed names** (`README.md` = 200 channel control) | 2,713 | The leading open-source core banking platform; the ERP-equivalent of this industry | **Backend. Largely out of EAA scope** — it exposes no consumer surface. Its grant could not be byte-verified this pass (**T179**) |
| **Mifos X Web App** — https://github.com/openMF/web-app | **MPL-2.0** 16,725 B / `1f256ecad192`, canonical at ladder **S3** | 406 | The web UI over Fineract — **the actual consumer-facing surface** of the leading open banking stack | ⚠️ **This is where the entire duty lands, and it is the COPYLEFT layer.** A studio's accessibility remediation work would be done on MPL-2.0 files; modifying them triggers disclosure of those files |
| **Mifos Pay** — https://github.com/openMF/mifos-pay | **MPL-2.0** (same family) | 353 | Reference wallet and payment capabilities | Payment services are squarely in EAA Annex I scope |

==> ***!!! **THE VERTICAL FINDING, AND IT IS A LICENCE-ARCHITECTURE PROBLEM
RATHER THAN A TECHNICAL ONE: in the leading open-source banking stack the
backend is permissive and the consumer surface is copyleft — which is the exact
inverse of what an accessibility engagement needs, because the backend carries
no duty and the surface carries all of it. A studio taking Mifos X to an EAA
engagement must plan its remediation as separable components around the MPL
files, not as edits to them.** !!!***

⚠️ **And the measured scarcity that frames the layer: the query `banking core
open source accessibility` returns a `total_count` of 1, and that single row is
a 0★ abandoned project. No open-source core-banking platform advertises
accessibility conformance.**

### Layer 2 — The conformance platforms that sit on top

| Platform | Licence | ★ | Why it belongs here |
|---|---|---|---|
| **IBM Equal Access Accessibility Checker** — https://github.com/IBMa/equal-access | **Apache-2.0** 11,362 B / `9da592e47301` | 789 | A full toolkit — engine, browser extension, CI runner — and **the only permissive ALTERNATIVE rule set to axe-core**. Two independent rule sets agreeing is the cheapest evidence a finding is real |
| **Microsoft Accessibility Insights** — https://github.com/microsoft/accessibility-insights-web | **MIT** 1,092 B / `46fd53997e81` | 964 | **The only platform here that structures HUMAN assessment** via guided manual checks — i.e. the 69–87% of criteria the engines cannot reach (**T172**). On this plane that is the product, not the fallback |
| **Lighthouse** — https://github.com/GoogleChrome/lighthouse | **Apache-2.0** 11,358 B / `cfc7749b96f6` | 31,332 | Already in most CI estates, permissive, zero adoption cost. ⚠️ Its score is a **weighted subset**, never a conformance statement |

### Layer 3 — Documents: the statement, the terms, the fee schedule

**The EAA reaches what a banking service HANDS a consumer, not only the page it
renders.** A bank statement is a PDF, and an untagged PDF is unreadable by a
screen reader regardless of how conformant the portal is.

| Platform | Licence | ★ | Role |
|---|---|---|---|
| **veraPDF** — https://github.com/veraPDF/veraPDF-library | **GPL-3.0 per API; no licence file at 16 names** | 354 | The industry-supported **PDF/A + PDF/UA (ISO 14289)** validator — the reference answer to "is this statement an accessible document?" **Copyleft and byte-unverified: catalogue, do not derive** |
| **veraPDF REST** — https://github.com/veraPDF/veraPDF-rest | **MIT** 1,080 B / `649c4c96f880` | 30 | **The escape hatch.** MIT services over the GPL engine: ship your own client, run the engine as a separate service |
| **outloud** — https://github.com/visionably/outloud | **Apache-2.0** 11,358 B / `cfc7749b96f6` | 18 | PDF/UA-1 + WCAG checker, permissive, runs anywhere — **the gate to put in a statement pipeline** |
| **pdf_accessibility** — https://github.com/adamopoulosa1980/pdf_accessibility | **Apache-2.0** 11,358 B / `cfc7749b96f6` | 9 | AI structural tagging plus validation — **the repair half**. Low stars: reference implementation, not a dependency |

### Layer 4 — Self-service terminals: the layer with NO open source, and the longest exposure

⛔ **Declared gap, measured rather than assumed: no open-source project was
found addressing EN 301 549 clause 5 (hardware) or clause 8 (self-service
terminal) conformance for ATMs or payment terminals.** Not a toolkit, not a
procurement checklist, not a test harness.

**And this is the layer where a wrong decision persists longest.** Member states
may allow terminals in use before **28 June 2025** to remain in service to the
end of their **economically useful life, capped at 20 years**. ==> **ATM
conformance is a PROCUREMENT control, not a remediation project: the
specification of terminals ordered after 28 June 2025 — speech output, headset
jack for private listening, tactile controls, time extension, contrast —
determines a bank's exposure for up to two decades.** A single-source claim
worth testing is that Germany's market-surveillance work plan for 2025–2026
explicitly prioritises **ATM and self-service terminal conformance** alongside
banking-app accessibility and online-banking checkout.

🟢 **For a studio this is the clearest build opportunity on the plane: an
EN 301 549 clauses 5 and 8 procurement and acceptance harness has no open-source
competitor, and the regional instruments (ONTI 6/19's ATM audio requirement,
BCRA "A" 7517) give it a second buyer outside the EU.**

### What is NOT in scope, recorded so a later pass does not re-derive it

- **Insurance is excluded** from the EAA's consumer banking services category
  per one source — a bank's insurance arm is governed differently from its
  banking arm. **Single-source; verify before relying on it.**
- **The criteria themselves are not redistributable** (`w3c/wcag`'s licence is a
  155-byte pointer to the W3C Document License, **T170**). Cite them; do not
  ship the spec prose in a deliverable.

## Pass 27 (2026-12-08) — the shutdown-and-audit vertical: the platform layer is a GRC platform, and the agent half of it does not exist yet

On most planes this file answers "what working system do we start from and put
an agentic layer on top of?" On this plane the question inverts: **the platform
is the thing that supervises the agents**, so the honest answer is a split one.

### Permissive — safe to fork and build on

| Platform | Repo | Licence (bytes) | ★ | Stack | Use case |
|---|---|---|---|---|---|
| Agent Governance Toolkit | https://github.com/microsoft/agent-governance-toolkit | **MIT** 1,074 B | 6,654 | Python 3.11+, also npm `@microsoft/agent-governance-sdk` and NuGet `Microsoft.AgentGovernance` | **The closest thing to a platform on this plane.** Policy kernel, agent identity, tamper-evident ledger, Agent SRE (kill switch, circuit breakers, SLOs, chaos). Published specs (Agent Hypervisor Execution Control; Agent SRE Governance) make it something a bank's architecture board can review before adoption, which is rare in this tier. In-repo compliance mappings: EU AI Act, NIST AI RMF, SOC 2, OWASP Agentic Top 10 |
| Opik | https://github.com/comet-ml/opik | **Apache-2.0** 11,391 B | 23,583 | Java/Python backend + React UI, Docker/K8s self-host | **The permissive evidence store.** Traces, datasets, experiments, online scoring. Apache-2.0 *including the backend*, so the client owns the deployment outright. The self-hosted build has no user management — wire the bank's IdP |
| MLflow | https://github.com/mlflow/mlflow | **Apache-2.0** 11,382 B | 29,138 | Python, tracking server, SQL backend | **The model-risk platform banks already have.** Putting agent traces and eval runs next to existing model artefacts is the cheapest path through a validation committee |
| Temporal | https://github.com/temporalio/temporal | **MIT** 1,152 B | 24,946 | Go server, polyglot SDKs | Durable-execution platform. Replayable agent runs as a platform property rather than an application concern |
| Agenthof | https://github.com/agenthof/agenthof | **Apache-2.0** 11,318 B | **0** | Go, OIDC + RBAC control plane | Control plane with kill switch, least privilege and a hash-chained control ledger. **Zero stars — listed with the zero shown.** Watch, do not stake |

### Restricted or unusable — the licence boundary runs *through* this tier

| Platform | Repo | Licence (bytes) | Verdict |
|---|---|---|---|
| Langfuse | https://github.com/langfuse/langfuse | **hybrid** 1,646 B (MIT Expat outside `ee/`; `ee/LICENSE` 2,633 B) | **Usable with a directory audit.** 38,344★, the market leader, copyright now **ClickHouse, Inc.** per the LICENSE file itself. The carve-out is `ee/`, `web/src/ee/`, `worker/src/ee/`, `packages/shared/src/server/ee/`. **The question is never "is Langfuse MIT" — it is "does the feature we need live under `ee/`".** Have legal read `ee/LICENSE` before a managed-service deal |
| Arize Phoenix | https://github.com/Arize-ai/phoenix | **Elastic-2.0** 3,794 B | **Not OSI-approved.** Free to self-host; forbids offering it as a hosted service to third parties. A bank running it internally is likely fine. A studio putting it inside a managed offering is not. Substitute: `Arize-ai/openinference` (Apache-2.0) for instrumentation plus Opik or MLflow for the store |
| `systempromptio/awesome-ai-agent-governance` | — | **NOASSERTION** — no licence file on five probed paths | A 60★ index, not a platform and not redistributable content |

### The honest gap in this file

**There is no vertical — no financial-services agent-governance platform.**
Every row above is horizontal. The Fineract-for-banking equivalent of this plane
does not exist: nothing ships an OCC 2026-54 control map, a MAS phase-in
checklist, or a DORA incident register binding. AGT comes closest and its
mappings are **EU AI Act, NIST AI RMF, SOC 2** — none of which is a financial
supervisor's instrument.

**That gap is the engagement.** The supervisor's checklist is short, public and
non-binding; the permissive supply underneath it is complete; the mapping
between them is a configuration artefact, not a product. A studio that builds
one OCC-2026-54 evidence pack on MIT/Apache components builds it once and sells
it to every national bank in the examination cycle — and the same shape, with
different cells, serves MAS from October 2027.

## Pass 28 (2026-12-09) — the post-quantum plane: the standard is settled, the platform does not exist, and the regulators' "toolkits" are PDFs

**The vertical question for this plane** is not "which platform do we
customise" but "what does a bank already run that the new duty can be hung
on". Three answers, measured.

| Platform / standard | Repo or source | Licence | What it is, and why it is the hook |
|---|---|---|---|
| **CycloneDX** | https://github.com/CycloneDX/specification | **Apache-2.0** 11,341 B `d441ae35eb47` (593★) | **The CBOM is a CycloneDX document type.** The inventory *format* the supervisors are implicitly asking for is already standardised and permissive — unusually early in a duty's life. Build to it and the artefact outlives the engagement |
| **SonarQube** (as host) | https://github.com/cbomkit/sonar-cryptography | plugin **Apache-2.0** 11,365 B `b42beaedf240` (110★) | **The discovery layer plugs into a scanner the bank already runs in CI.** No new platform to procure, no new seat licences, no new agent on a server — the single biggest reason this path gets approved |
| **OpenSSL / Bouncy Castle** (as estate) | https://github.com/openssl/openssl · https://github.com/bcgit/bc-java | **Apache-2.0** 10,175 B `26a80964959b` (31,674★) · **MIT** 1,171 B `b1fb4a1fbe85` (2,721★) | The two libraries that actually sit under a bank's TLS and its JVM core-banking and payment stack. **The migration is a version-and-configuration programme in these two, for most institutions** |

🔴 **The hard version-gate nobody puts in a proposal.** ML-KEM hybrid groups
arrived in **OpenSSL 3.5**. Measured in this very session: the local toolchain
is **OpenSSL 3.0.13**, which **cannot negotiate PQC at all** — not
misconfigured, incapable. ⇒ **Before any PQC roadmap, the real first
deliverable is an inventory of OpenSSL (and JDK, and Bouncy Castle) versions
across the estate**, because every box below 3.5 is a scheduling dependency,
and long-lived appliances, POS terminals and ATMs are exactly where old
versions live. **This is the most defensible first invoice on the plane.**

### What does NOT exist, measured

- **No vertical PQC platform for financial services.** Nothing ships a FINMA
  05/2026 roadmap template, a MAS P019-2026 plan structure, or a Treasury
  vendor-readiness questionnaire. The 49 repos under `post-quantum banking` top
  out at 22★ and include two personal homepages (`intel/trends.md` **T205**).
- **The regulators' toolkits are documents, not systems.** The **HKMA/HKUST PQC
  Toolkit** (2 Nov 2026) links **no repository** — a targeted search surfaced
  only unrelated projects. MAS points firms at **CSA's Quantum-Safe Migration
  Handbook**, a handbook. **Where other planes give a studio a checklist to
  encode, this one gives a PDF to read** (G28-3).
- **The two GitHub projects calling themselves PQC toolkits are five days old**:
  `0-to-1-Labs/post-quantum-toolkit` (0★, created 2026-12-04) and
  `HuffmanMainNode/Huffman-Cryptographic-Readiness-Kit` (1★, created
  2026-12-04). Both Apache-2.0. **Existing, not usable.**

### The honest gap in this file, for this plane

**The engagement is not a platform build.** It is: version inventory →
cryptographic inventory in CycloneDX → roadmap document → vendor attestations.
**Three of those four are documents**, which is exactly what T200 found the
regulators made binding. A studio that resents writing documents will
mis-price this plane; one that treats the CBOM as a **data product with a diff**
(`sbom-tools`, MIT) sells it twice — once as the 2027 filing, and again every
quarter as evidence of progress.

🟢 **And the reusable asset is unusually portable.** FINMA wants a roadmap by
mid-2027, MAS wants a plan by 30 Jun 2027, Treasury wants vendor posture. **The
same CycloneDX inventory feeds all three** with different wrappers — the same
economics as pass 27's OCC/MAS evidence pack, but with a standardised payload
instead of a hand-rolled one.

## Pass 29 (2026-12-10) — the settlement vertical: one real platform, and the "platform" everyone actually runs is a vendor network you cannot self-host

**Plane: securities settlement acceleration.** The Odoo-for-ERP question on this
plane — *what working system do we start from and put an agentic layer on?* —
has an unusually clean answer in two halves, and the halves point in opposite
directions.

### Half one: there is exactly one self-hostable, permissive, living platform

| Platform | Repo | License | Stars | Push | Stack | Use case |
|---|---|---|---|---|---|---|
| Eclipse Tradista | [eclipse-tradista/tradista](https://github.com/eclipse-tradista/tradista) | Apache-2.0 (verbatim, `ddacef491153`) | 24 | 2026-12-06 | Java, Jakarta EE | Cross-asset capital-markets platform: trading, risk, **post-trade**. Eclipse Foundation governance, so the IP provenance is clean and the project outlives its founders |
| Tradista demo | [oasuncion/tradista-demo](https://github.com/oasuncion/tradista-demo) | Apache-2.0 | 8 | 2026-12-06 | Docker | Pre-configured environment — the cheapest way to evaluate the above |
| FluxNova BPM | [finos/fluxnova-bpm-platform](https://github.com/finos/fluxnova-bpm-platform) | Apache-2.0 | 119 | 2026-12-09 | Java, BPMN/DMN | Not settlement-specific, but it is the **workflow engine with escalation and timers** that this plane's duty actually needs. FINOS-governed, created 2025-11-13 |

🟢 **Tradista is the real answer to "what do we fork".** 24★ is small, but it is
Apache-2.0, actively pushed four days before this pass, under a foundation, and
it already models post-trade. Everything else measured on this plane at platform
scale is either proprietary or a 0★ portfolio project.

### Half two: the thing a bank calls "the settlement platform" is not software it can hold

**Settlement happens at a CSD, and a CSD is not forkable.** Census result that
makes this concrete: `"central securities depository" in:name,description`
returns **0 repositories**. Not few — zero. The institutions in the critical
path are:

| Layer | Who | Can Globant self-host it? | What is open |
|---|---|---|---|
| CSD / settlement finality | DTCC (US), Euroclear, Clearstream, CREST (UK), Edaa (Saudi), B3 (Brazil), Indeval (Mexico) | **No** | Nothing. Zero repos name the institution class |
| CCP / clearing | NSCC, Muqassa (Saudi), and national equivalents | **No** | Nothing |
| Network / messaging | SWIFT (MT and MX) | **No** — but the *grammar* is open | **Prowide, Apache-2.0** — full MT and ISO 20022 model and parser |
| Matching / confirmation | Vendor platforms (CTM-class services) | **No** | Nothing permissive measured |
| **The firm's own instruction pipeline** | the client | **Yes** | **This is the whole opportunity** |

⇒ ***The vertical "platform" on this plane is the client's own side of the wire,
and it is the only part that is both unregulated as to implementation and
mandatory as to outcome.*** The regimes do not tell a firm what software to run.
They tell it that an allocation, a confirmation and an affirmation must be
**done by a time**. Everything on the client's side of that boundary is a
greenfield build on permissive foundations — and everything past it is somebody
else's network.

### What "customise with AI on top" means here, concretely

The agentic layer that fits is **not** a settlement engine. It is an
**exception-triage loop with a clock**, sitting on three permissive pieces that
all exist today:

1. **Prowide** (Apache-2.0) to parse and construct the MT54x / `sese.*`
   instruction and to validate it structurally before it is sent.
2. **FluxNova BPM** (Apache-2.0) for the deadline itself — BPMN timer events are
   the native expression of *"affirm by 21:00 on trade date or escalate"*.
3. **An LLM agent** for the only genuinely judgemental step: reading a mismatched
   allocation or a stale standing settlement instruction and proposing the fix,
   with a human approving it.

Recipes with the wiring are **Patterns 113–118** in `compose/patterns.md`.

⚠️ **The honest limitation, stated because it bounds every sale on this plane:**
a firm can build all three and still fail, because **settlement failure is
frequently the counterparty's fault, and no amount of first-party software
reaches the counterparty's reference data.** That is the same structural ceiling
pass 25 measured on the crypto travel rule — *the unit of compliance is a
counterparty, not a file* — and this plane reproduces it independently. Sell the
firm's own readiness, never a fail-rate guarantee.

### Regulator and industry "toolkits" on this plane, assessed

Following pass 28's finding that regulators' toolkits are PDFs: **the UK is the
exception, partially.** The Accelerated Settlement Taskforce Technical Group has
published a **Code of Conduct**, an **implementation plan** (reported
2026-10-16), a **T+1 Implementation Toolkit** containing a scorecard and a
readiness checklist, and committed to a **transition-weekend Playbook** covering
a "happy day" scenario plus exceptions including heightened volatility and
cyber-attack. ⚠️ **All of this is secondary-sourced: `acceleratedsettlement.co.uk`
returned HTTP 403 from this session (see `3029-G1`), so the documents were not
read and the Playbook's publication could not be confirmed.** It is still the
richest published readiness artefact on the plane in any region, and it is free —
**a Globant readiness assessment should be scored against the UK scorecard even
for a non-UK client**, because no other region published one.

## Pass 30 (2026-12-10) — the reversal vertical: there IS a permissive platform with critical mass, and it is a client of someone else's adjudicator

**This is the first plane in this KB where the answer to "is there an Odoo
here?" is YES, with a qualification that decides the engagement.** Twenty-nine
passes have mostly found either nothing self-hostable or nothing permissive. On
this plane there is a 46,467★ Apache-2.0 platform that models the dispute
lifecycle end to end — and it only works where a payment scheme supplies the
verdict.

### The one platform, and it is real

| Platform | Repo | Licence (measured) | ★ | Pushed | Self-hostable | What it covers on this plane |
|---|---|---|---|---|---|---|
| Hyperswitch | https://github.com/juspay/hyperswitch | Apache-2.0 (11,358 B; body 9,129 B / `59d8f0ba87ad`) | 46,467 | 2026-12-10 | Yes | Payments orchestration with first-class **disputes** and **refunds** cores, evidence submission, connector webhooks, and a dispute state machine |

**The dispute model, read from the source rather than the README:**

- `DisputeStage` = `PreDispute`, `Dispute`, `PreArbitration`, `Arbitration`,
  `DisputeReversal`
- `DisputeStatus` = `DisputeOpened`, `DisputeExpired`, `DisputeAccepted`,
  `DisputeCancelled`, `DisputeChallenged`, `DisputeWon`, `DisputeLost`
- `connector_dispute_id` — the case identifier **the scheme** issued
- `challenge_required_by` — documented in source as *"Evidence deadline of
  dispute sent by connector"*

🥇🥇🥇 **That is the qualification, and it is the commercial point of the whole
pass.** `PreArbitration` and `Arbitration` are the card networks' escalation
ladder; `DisputeWon`/`DisputeLost` presuppose a third party that rules. **The
platform does not adjudicate — it tracks an adjudication happening elsewhere.**
Point it at a push rail and every one of those states is undefined, because
nobody issues a verdict on a credit transfer.

### What "customise with AI on top" means here, concretely

Hyperswitch is the base; the agentic layer is the judgement Pattern 17 already
describes, now with a real platform under it instead of a 1★ repo:

1. **Ingest** the scheme's dispute webhook into Hyperswitch (built in).
2. **Agent drafts** the representment bundle against `EvidenceType`, citing the
   specific message field each assertion rests on.
3. **Clock is deterministic, not modelled** — read `challenge_required_by` from
   the connector rather than computing it. **Pass 30's rule: never recompute a
   deadline a scheme hands you.**
4. **Human accepts or challenges.** `DisputeAccepted` is a business decision and
   must not be an agent's.

See **Patterns 120 and 121**.

### Half two: on push rails the platform does not exist, and this is measured not assumed

| Query (quoted) | Repos | Ceiling | State |
|---|---|---|---|
| `payment exception management` | 2 | 0★ | Both unlicensed |
| `exceptions and investigations` | **0** | — | The ISO 20022 family name returns nothing |
| `request for return of funds` | **0** | — | The US instant-rail remedy has no code |
| `camt.056` | 6 | 13★ | Ceiling dead since 2022-07-25 |

🔴 **The three repos that claim to be this platform are an unlicensed cluster
three months old.** All describe themselves as payment reconciliation and
exception-management platforms; all are 0★; none has a licence file:

| Repo | ★ | Created/pushed | Licence |
|---|---|---|---|
| https://github.com/darshilpatel16/ExceptionZero | 0 | 2026-09-11 | None |
| https://github.com/gaurvijain75/payrecon-ai | 0 | 2026-11-20 | None |
| https://github.com/gowthamkilari/PayRecon | 0 | 2026-11-30 | None |

📌 **Three self-described "AI-native" platforms for the same niche inside eleven
weeks, none licensed, none starred.** This is the same shape `legal` pass 34
found in licence resale, where ten of the top twelve results were one bootcamp
exercise for a fictional company. **The pattern is now cross-industry: on a
plane with a real duty and no adjudicator, the open layer fills with
freshly-generated unlicensed scaffolding rather than with maintained code.**
⚠️ **Do not cite any of the three to a client as an option.**

### The thing a bank actually calls "the reversal platform"

As on pass 29's plane, it is not software the institution can hold. The ACH
return path runs through the **ACH operator**; the card dispute path runs
through **Visa and Mastercard's own case systems**; the Pix return path runs
through **DICT and the BCB's MED**; UPI's runs through **NPCI's UDIR**. Every
one of these is a network service with a rulebook, not a deployable artefact.
🟢 **So the honest vertical answer on this plane is: adopt Hyperswitch for the
adjudicated half, and on the push half the deliverable is an integration and an
evidence discipline, not a platform.** Anyone selling a self-hosted "payment
recall platform" is selling the integration with extra steps.

### Verdict for this plane

**The "Odoo" of payment reversal EXISTS and it is `juspay/hyperswitch` — for
card and PSP rails only.** For irrevocable credit transfers there is no
platform, no permissive lifecycle, and the one project that names the standard
family is noncommercially licensed. **Two engagements, not two configurations.**

## Pass 31 (2026-12-11) — the identity platform layer: MOSIP is the OpenMRS of national ID

**Plane:** reusable digital identity as the KYC onboarding channel
(`intel/trends.md` **§31**). These are the *working systems* on this plane — the
Fineract-for-banking equivalents — rather than the libraries, which are in
`repos/foundations.md`.

🥇 **MOSIP is the clearest "real platform you customise with AI on top" this KB
has added since Fineract.** It is to national identity what **OpenMRS** is to
health records and **Odoo** to ERP: a complete, deployed, production system that
governments run at population scale, with an integration surface rather than a
blank page. ⚠️ **And unlike Fineract, its licence is copyleft at the layer you
integrate with** — see the layer rule below.

### The platforms

| Platform | Repo | Licence (verified) | Stars | Stack | Use case |
|---|---|---|---|---|---|
| **MOSIP** (Modular Open Source Identity Platform) | https://github.com/mosip/mosip | **MPL-2.0** | 90 | Java / Spring, Kubernetes, modular | **The core national-ID platform of record for open source.** Registration, UIN issuance, ID authentication, pre-registration. **Deployed or deploying in the Philippines, Morocco, Sri Lanka, Ethiopia, Guinea, Togo and others; up to 29 signed country MoUs, mostly APAC and Africa, six in Latin America.** Uganda's NIRA completed the first **brownfield** migration — **28M+ records migrated plus ~6.7M new registrations**; **Nigeria is migrating ~120M people**, the largest yet. 2026 roadmap: technical-debt reduction, **quantum-safe cryptography**, policy-driven UIN updates |
| **MOSIP eSignet** | https://github.com/mosip/esignet | **MPL-2.0** · 16,725 B `1f256ecad192` | 44 | Java, OIDC | **The authentication front door, and the piece adopted on its own.** OIDC-based verification and authentication at national scale. **Cambodia is rolling out eSignet only; Peru piloted eSignet + Inji against its existing national ID.** This is the component a bank integrates with in a MOSIP country |
| **MOSIP Inji Wallet** | https://github.com/mosip/inji-wallet | **MIT** · 1,093 B `fa668fc3547b` | — | React Native | The holder wallet. **MIT — fork it freely.** The citizen-side app in the MOSIP world, and the licence mirror-image of the EU's EUPL-1.2 wallet |
| **EUDI relying-party stack** | https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint (+ `eudi-srv-pid-issuer`, `eudi-web-verifier`) | **Apache-2.0** · 9,425 B `30251107b551` | 69 / 43 / 38 | Kotlin / Spring, OpenID4VP + OpenID4VCI | **Not a platform to run a business on — the reference implementation of the bank's own side of the EU duty.** Deploy the verifier as the acceptance endpoint and the PID issuer as the **test counterparty**, because **no certified wallet exists to integrate against** (`§31.3`) |
| **ACA-Py + VC-AuthN-OIDC** | https://github.com/openwallet-foundation/acapy · `/acapy-vc-authn-oidc` | **Apache-2.0** · 11,402 B `177aa43a6265` | 495 / 157 | Python, server-side | **The shortest path from a credential to an existing bank IdP.** ACA-Py is the server-side identity agent framework; `acapy-vc-authn-oidc` puts verifiable-credential presentation **behind a standard OIDC flow**, so the bank's existing identity provider consumes it without being rewritten. **Linux Foundation / OpenWallet governance** |
| **Procivis One Core** | https://github.com/procivis/one-core | **Apache-2.0** · 11,340 B `d3685c06c1d8` | 163 | Rust | Issue, hold and verify with **eIDAS 2.0, ISO 18013-5 mdoc, IETF SD-JWT VC, OID4VC and W3C VC in a single core** — the widest standards surface measured. Useful where one codebase must serve both the EU and the mdoc world |
| **walt.id Community Stack** | https://github.com/walt-id/waltid-identity | **Apache-2.0** · 11,357 B `c71d239df917` | 332 | Kotlin/JVM | Issuer, wallet and verifier services positioned explicitly for **eIDAS 2**. ⚠️ **Open-core: this is the Apache-2.0 community edition of a commercial product** — map the feature boundary before architecting on it |

### 🔴 The layer rule, because it decides the engagement

**MOSIP's platform is MPL-2.0 and its client apps are MIT. The EU's server and
libraries are Apache-2.0 and its client app is EUPL-1.2.** The two stacks put
copyleft on **opposite layers** (`§31.4`), so:

- **In a MOSIP country** (most of APAC, Africa, and Peru in LATAM): *integrating*
  with eSignet is unproblematic — MPL-2.0 is **file-level** copyleft, so calling
  it over OIDC triggers nothing. **Modifying MOSIP's own files and shipping them
  is what legal must clear.** The wallet, by contrast, can be forked and
  rebranded freely under MIT.
- **In the EU**: the bank-side components are **all Apache-2.0** and can be
  forked outright. The **only** copyleft component is the citizen wallet app,
  and a bank has no reason to touch it.

📌 **Therefore the same studio policy — "permissive only" — permits forking the
app and not the server in one hemisphere, and the server and not the app in the
other.** State the layer in the proposal, not the licence.

### What AI goes on top

The platforms above **verify identity; they do not decide anything.** The
agentic layer worth building on them is the one `fayda-mcp` prototypes
(`agents/top.md`, this pass): an MCP surface that exposes **boolean predicates
only** — `identity_verified`, `age_over_18`, `credential_signature_valid` — so
that biometrics, OTPs and demographic records never enter an LLM context.
🥇 **That design is also the cleanest way to satisfy Art 5b(10) of the EU
Regulation, which forbids an intermediary from storing transaction content: a
predicate is not content.**

## Pass 32 (2026-12-11) — the customisable surface for a delegated duty is a spreadsheet, not a platform

**The pattern this KB keeps finding — Fineract for banking, MOSIP for national
ID, OpenMRS for health — does not repeat on the delegated layer.** There is no
"Odoo of DORA". What exists instead is a **published template with a published
schema**, and the customisable surface is the validation logic over it.

That is not a disappointment; it is a cheaper engagement shape, and it is worth
saying precisely why.

### The register of information is the platform

DORA Art. 28(3) requires each financial entity to maintain a register of
information on all contractual arrangements for ICT services. The ESAs' template
(Implementing Regulation **(EU) 2024/2956**, per secondary sources — the primary
text was not reachable, see `3032-G1`) structures it as **14 tables** with coded
identifiers such as `B_01.01` (the entity maintaining the register) and
`B_05.01` (ICT third-party service providers).

**A 14-table schema with coded fields is exactly the kind of artefact an agent
layer sits on well**, and it is why the only real tier this pass found is
register-shaped. The open encodings of that schema:

| Platform / tool | Licence | Stars | Customisable surface | Verdict for a studio |
| --- | --- | ---: | --- | --- |
| [`crayfisher92/dora-roi-toolkit`](https://github.com/crayfisher92/dora-roi-toolkit) | **MIT** | 0 | **69 validation rules**, template generation, export | **The one to build on.** Permissive, current, and the rules are the asset |
| [`jvch0512/dora-ict-register`](https://github.com/jvch0512/dora-ict-register) | **MIT** | 0 | six contract-hygiene checks over a CSV | Complementary: it audits a register it does not create |
| [`intuitem/ciso-assistant-community`](https://github.com/intuitem/ciso-assistant-community) | **AGPL-3.0 + proprietary** | 4,753 | full GRC platform, framework library | ❌ **Do not fork.** Directory-scoped multi-licence with a commercial tier (`T244`) |
| [`arnoldwender/wm-wp-dora-ict-register`](https://github.com/arnoldwender/wm-wp-dora-ict-register) | GPL-2.0 | 0 | WordPress CPT + CSV export | ❌ Copyleft, and the author says it is not the register |

🔴 **The honest shape of this tier: two MIT repos at zero stars, both under six
weeks old, and the best-known platform in the space is one a permissive-only
policy forbids.** That is the whole customisable surface. Reporting five would
require inventing three.

### The identity platform layer — what pass 31 found, with the licences now measured

Pass 31 established MOSIP as "the OpenMRS of national ID" and recorded the
split-hemisphere licence policy. **This pass adds the relying-party half**, which
is the part a bank actually deploys, and all five implementations are Apache-2.0
(`agents/top.md`, this pass). The platform conclusion is unchanged and now
better evidenced: **the bank-side components are permissive everywhere; only the
citizen wallet app carries copyleft, and a bank has no reason to touch it.**

⚠️ **Germany's national wallet is the exception worth knowing**: its source was
mirrored to GitHub in 2026 under **EUPL-1.2 for the iOS and Android apps** and
Apache-2.0 for the backend and libraries (secondary source; the repos themselves
were not opened this pass — `3032-G7`). EUPL-1.2 is copyleft with an explicit
compatibility list. **Same rule as pass 31: state the layer, not the licence.**

### Core banking and ERP, for the engagement that starts one layer down

| Platform | Licence | Stars | Branch | What it gives you | Watch out |
| --- | --- | ---: | --- | --- | --- |
| [`apache/fineract`](https://github.com/apache/fineract) | Apache-2.0 | 2,719 | `develop` | Core banking: accounts, loans, accounting, **business events over Kafka/JMS** | **No official AI agent layer exists.** The mailing list has opened the discussion and reached no policy; the MCP integration circulating for Mifos X is a **third-party vendor offering**, not an Apache or Mifos release |
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | Apache-2.0 | 1,182 | **`trunk`** | ERP: accounting, orders, purchasing, inventory, manufacturing | **Use this handle.** `apache/ofbiz` is archived (`T248`) |
| [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | MIT | 24,336 | **`2.2`** | CRM, Laravel | Default branch is `2.2` |
| [`frappe/erpnext`](https://github.com/frappe/erpnext) | GPL-3.0 | 42,084 | `develop` | Full ERP | Copyleft |
| [`hcengineering/platform`](https://github.com/hcengineering/platform) | **EPL-2.0** | 28,310 | `develop` | Project/work management | **Widely mis-cited as Apache-2.0** |

📌 **The event bus is the integration point, and it is already there.** Fineract
emits business events to Kafka or any JMS broker. An agent layer on Fineract does
not need to be invasive: subscribe to the event stream, never patch the core.
That keeps the Apache-2.0 fork boundary clean and is the same predicate-boundary
discipline Pattern 128 established for identity.

## Pass 33 (2026-12-12) — the customisable surface for the reserve duty is an issuer's own contract suite, and the "Odoo" of this plane is published by the issuer

**Plane: the stablecoin reserve-and-redemption duty.** The question this page
always asks: **what real, customisable platform does a studio put AI on top
of?** On this plane the answer is unusual, and it is the fourth distinct shape
this page has recorded.

### The platform layer, verified 2026-12-12

| Platform | Repo / home | Licence (measured) | What it is | Customisable? |
|---|---|---|---|---|
| **USDC contract suite** | https://github.com/circlefin/stablecoin-evm | **Apache-2.0 CANONICAL** (-> 9,984 B / `2fe6060f4405`) | The **actual issuance, minting, blacklisting and upgrade contracts** behind USDC, published by Circle | ✅ **Yes, and this is the finding** — the issuer of the EU's first designated significant EMT ships its token platform permissively |
| **Apache Fineract** | https://github.com/apache/fineract | **Apache-2.0** | Core banking: accounts, ledger, clients, loans. 2,719★, pushed **2026-12-11** | ✅ The settlement surface a redemption engine must debit |
| **Hyperledger Fabric** | https://github.com/hyperledger/fabric | **Apache-2.0** | Permissioned ledger, 16,798★ | ✅ Where **tokenised deposits** actually live — ~$4tn/yr transferred vs ~$400bn stablecoin payments |
| **Daml / Canton** | https://github.com/digital-asset/daml | **Apache-2.0** | Smart-contract language for institutional settlement, 922★, pushed **2026-12-12** | ✅ Three independent Canton artefacts appeared in this plane's census |
| **Besu** | https://github.com/besu-eth/besu | **Apache-2.0 CANONICAL** | EVM client for a permissioned issuance chain, 1,875★ | ✅ 🔴 **Moved out of the `hyperledger` org — correct the old row** |
| **ReserveLedger** | https://github.com/ranajahanzaib/genius-act-stablecoin-attestation-reconciler | **MIT** | Reserve-disclosure reconciler: Next.js dashboard + Axum API + Rust CLI, SEC N-MFP ingestion | ⚠️ **Yes but early** — four named subsystems explicitly unimplemented |
| **MiCA reserve auditor** | https://github.com/AAH20/mica-stablecoin-reserve-auditor | 🔴 **Apache-2.0 MODIFIED** (§8) | The only MiCA-specific reserve auditor / JIT liquidity stress tester | 🔴 **Not without legal review** — see `T259` |

### 🔴 The layer rule, because it decides the engagement

This page has now recorded four distinct answers to "what do you customise?",
and this plane gives the fourth:

1. **A platform exists and is permissive** (pass 31's identity layer, in part)
2. **A platform exists and is published by a COURT** (`legal` pass 37's `ef-cms`)
3. **The customisable surface is a spreadsheet, not a platform** (pass 32's register of information)
4. 🥇 **The customisable surface is the REGULATED PARTY'S OWN PRODUCT** — here,
   `circlefin/stablecoin-evm`. **The issuer open-sourced the thing it is
   regulated on.**

⇒ 📌 **Verdict for this plane, and it is the SEVENTH verdict this page carries:
the platform problem is solved and the EVIDENCE problem is not.** Token
issuance, core banking, permissioned ledgers and the cryptographic prover are
all Apache-2.0 or MIT, mature, and actively pushed. **What has no platform is
the reconciliation between a reserve disclosure and a regulatory rule** — and
that layer's entire open supply is four MIT repos holding **five stars between
them** (`T252`).

### What AI goes on top

🔴 **Not the prover.** The zk-SNARK solvency proof is deterministic
cryptography; a probabilistic component there adds risk and nothing else — the
same conclusion this page reached for PQC in pass 28.

✅ **The agent-shaped work is EVIDENCE RECONCILIATION, and it is unserved in
every region:**

1. **Read a disclosure nobody standardised.** Circle and Tether publish on
   different cadences and scopes; SEC Form N-MFP reports *fund* holdings, not
   issuer-level liabilities; an HKMA attestation is a PDF addressed to a
   regulator. **Classifying and aligning these is search-and-judgement work over
   unstructured sources — agent-shaped.**
2. **Decide applicability.** Whether a rule even binds a given token depends on
   designation decisions taken *after* issuance (HM Treasury systemic
   recognition; EBA significance). **An applicability engine is the deliverable
   `ReserveLedger` names and does not implement.**
3. **Refuse to answer.** The hardest requirement is negative: return
   `NOT_COMPARABLE` when scopes or as-of dates do not match, instead of a
   number. 📌 **This is the one place where the open artefact is ahead of the
   vendors** — `ReserveLedger`'s core invariant is *"no financial conclusion
   without reconciliation, no regulatory finding without applicability, no
   finding without evidence."*

🔵 **Recorded, not endorsed:** no open-source agentic treasury or
reserve-monitoring project was located despite a targeted search — the entire
"AI agents + stablecoin treasury" literature this pass found is vendor
marketing (`33.12`). **The agent-shaped half of this duty has no open supply in
any region, which is the clearest build-not-fork signal on the page.**

## Pass 34 (2026-12-12) — the platforms the scored person's duties attach to: one is Apache and customisable, the biggest is AGPL, and the most-starred has no licence file

Real, self-hostable systems that can carry explanation / contest / portability
work on top — the Odoo-for-this-plane question. All `git ls-remote` ALIVE
2026-12-12; licences read **by content** over the **measured** default branch.

| Platform | Repo | License (measured) | Stars | Last push | Branch | What you would customise on it |
| --- | --- | --- | ---: | --- | --- | --- |
| **Apache Fineract** | https://github.com/apache/fineract | Apache-2.0 *(badge; see caveat)* | **2,721** | 2026-12-11 | **`develop`** | The core-banking substrate: loan products, decisions and the record the duty is *about*. The reasons pipeline of `Pattern 145` bolts onto its decision events |
| **Mifos X web app** | https://github.com/openMF/web-app | **MPL-2.0** (file-level copyleft) | 407 | **2026-12-12** | **`dev`** | The customer- and officer-facing surface. MPL is file-level, so **your new files stay yours** — the practical middle ground between Apache and AGPL |
| **Ethyca Fides** | https://github.com/ethyca/fides | **Apache-2.0** (11,357 B, `c71d239df917`) | 484 | 2026-08-06 | `main` | 🥇 **The portability/subject-rights platform to actually build on**: data mapping, consent, request orchestration. Customise the connectors for a bank's core and you have an art. 20 service |
| **Data Transfer Project** | https://github.com/dtinit/data-transfer-project | **Apache-2.0** (11,358 B, `cfc7749b96f6`) | **3,624** | 2026-12-08 | `master` | The adapter framework for provider-to-provider export. Write a financial adapter; the transport is done |
| **Ory Keto** | https://github.com/ory/keto | **Apache-2.0** | **5,428** | 2026-09-04 | `master` | Permission decisions as a service — the substrate a consent dashboard needs to answer *who may see this account* |
| **Open Bank Project** | https://github.com/OpenBankProject/OBP-API | 🔴 **AGPL-3.0** (34,520 B, `57c8ff33c9c0`) | **1,744** | 2026-12-11 | **`develop`** | The most complete open-banking API platform in existence — **and the licence decision has to be made before the architecture one** |

🔴 **Three caveats that change procurement, each measured rather than assumed:**

1. **`apache/fineract` serves no licence file at 7 root spellings on `develop`**,
   although `README.md` serves from the same branch over the same channel (the
   control was run **before** the claim). Its badge reads Apache-2.0 and pass 33
   verified the project independently, so this is a **provenance gap, not a
   licence problem** — but a client's automated scan will flag it, and you should
   know that before they do (`3034-G3`).
2. **`OpenBankProject/OBP-API` is AGPL-3.0.** It is the best platform on this
   list by coverage and the worst by licence for a Globant deliverable: network
   copyleft reaches a hosted service. **Position it as a buy/host decision the
   client makes, never as a fork inside a client's proprietary stack.**
3. **`pluggyai/meu-pluggy` (237★) carries no licence file at 10 spellings.** It is
   the most-starred LATAM open-finance consumer app and it is **not vendorable at
   any price** until its author adds a grant. ⚠️ **Not contacted — an action
   toward the outside world needs the user's approval.**

🔵 **And the platform trap this pass added to the catalogue: the census will
offer you `ethyca/fidesops` (49★, Apache-2.0) instead of `ethyca/fides` (484★).**
The first is the archived predecessor, **dead since 2022-11-30**; the second is
the live product and **never appears in the phrase census at all** (`34.10`).
**On this plane the push date is not metadata, it is the finding.**

## Pass 35 (2026-12-13) — the mandated-interface platforms: what a regulator publishes IS the vertical platform

The Odoo-for-ERP / OpenMRS-for-health pattern has an unusual form on this plane.
**The customisable base system is published by the regulator or its standards
body**, not by a community or a vendor, because the schema is compulsory
(`trends.md` `35.1`–`35.3`). That changes the build-on calculus: the platform is
guaranteed to match the law, guaranteed to be the one the client is audited
against — and **its licence was chosen by a government, which is why it varies
so wildly.**

| Platform | Repo | License (measured) | Stars | Region fit | Customise with AI on top of… |
|---|---|---|---|---|---|
| **CDR Mock Solutions** (data holder + recipient + register + auth server) | https://github.com/ConsumerDataRight/mock-data-holder | **MIT** (1,081 B) | 20 (+16/+28/+8) | **APAC** (Australia) | 🥇 A complete, runnable CDR ecosystem under MIT. Build consent UX, data-quality agents and conformance reporting against it **offline, before the client's API exists**. |
| **Open Bank Project** | https://github.com/OpenBankProject/OBP-API | **AGPL-3.0** | **1,744** | **Global / EMEA** | The most complete open banking core (XS2A, PSD2, Open Finance). ⚠️ **AGPL: usable for a client's own platform, not inside a closed Globant product.** |
| **OBIE Functional Conformance Tool** | https://github.com/OpenBankingUK/conformance-suite | **MIT** (1,068 B) | 24 | **EMEA** (UK) | 601 files / 73.6 MB. Wrap it as the test oracle for a UK migration; add agents that read its reports and open the defects. |
| **WSO2 Financial Services Accelerator** | https://github.com/wso2/financial-services-accelerator | **Apache-2.0** | 25 | **Global** | A vendor accelerator you may actually ship. Pairs with `docker-open-banking` and `kubernetes-open-banking`, both Apache-2.0. |
| **adorsys XS2A stack** | https://github.com/adorsys/xs2a | **AGPL-3.0** | 154 | **EMEA** | Berlin Group NextGenPSD2 reference. ✅ Its `xs2a-connector-examples` is **Apache-2.0** — the permissive door into the same stack. |
| **Apache Fineract** | https://github.com/apache/fineract | **Apache-2.0** | — | **Global / LATAM / APAC** | The core-banking base this KB has cited 21 times. On this plane it is what sits *behind* the open-banking façade. |
| **Brazil Open Finance estate** | https://github.com/OpenBanking-Brasil/mock-api | **none** | 91 | **LATAM** | 🔴 **Reference only — no grant.** For buildable Brazilian work use `aws-samples/openbanking-brazilian-auth-samples` (**MIT-0**, 145 ★). |

🔴 **The build-not-fork signal on this plane is a licence signal, and it points
in three different directions at once.** Australia: fork the regulator. UK: fork
the tools, read the specs. Brazil: **do not fork the regulator — fork AWS's
samples instead.** North America: there is nothing to fork, because the mandate
is enjoined (`trends.md` `35.9`), so the only substantial artefact is
`Mastercard/open-banking-us-openapi` (**Apache-2.0**, 64 ★, pushed 2026-12-03).

📌 **Why this is the clearest platform page in this KB:** on every other plane
the question "will the regulator accept this?" is a judgement call. Here the
platform **ships the conformance suite**, so the answer is a test result. 🎯
**That is also the answer to the measurement problem in `35.13` — 76 % of large
institutions cannot measure the value of their AI deployments, and a conformance
pass is a number you can put in a statement of work.**

## 2026-12-15 (pass 36) — platforms on the reading duty

| Platform | Repo / home | Licence (measured) | ★ | Customisable with AI on top? |
|---|---|---|---|---|
| **Moov Watchman** | `github.com/moov-io/watchman` | **Apache-2.0** | 537 | **Yes — the pick.** Self-hosted screening service with an HTTP API. An agent wraps the API; the engine stays deterministic and auditable. |
| **yente** | `github.com/opensanctions/yente` | **MIT** | 195 | Yes, and it runs air-gapped. The constraint is the *data* licence, not the code. |
| **Aleph** | `github.com/alephdata/aleph` | **MIT** | 2532 | Yes — document+entity search platform; the natural evidence store behind an investigation agent. |
| **Jube** | `github.com/jube-home/aml-fraud-transaction-monitoring` | **AGPL-3.0** ⚠️ | 120 | Technically yes, and it already ships an agent layer — but AGPL makes a hosted derivative a disclosure event. Legal review before any client build. |
| **CoVE / cove-bods** | `github.com/OpenDataServices/cove` | **NOASSERTION** ⚠️ | 47 | Convert/validate/explore for BODS data. Useful, unclear licence. |
| **BODS visualisation-tool** | `github.com/openownership/visualisation-tool` | **Apache-2.0** | 29 | Yes — ownership-structure rendering, and the one cleanly-licensed piece of the UBO sub-plane. |

🔴 **The defining fact of this vertical, and it is not a code fact (`36.4`).**
OpenSanctions ships **MIT code and non-free data**: free for non-commercial use,
**a paid data licence for businesses**. Watchman is Apache-2.0 but ships *no*
consolidated dataset — it fetches the primary lists itself.

⇒ **On this plane the licence that decides a Globant engagement is the DATA
licence, not the software licence**, and six passes of this KB's "prefer
MIT/Apache" heuristic do not see it. A row reading "MIT, 903 ★" is true and
still cannot be deployed for a bank without a commercial data subscription.
**Add a DATA-LICENCE column to any screening-vertical assessment.**

## Pass 37 — customisable platforms under the payments plane (2026-12-15)

The Odoo-equivalents for this plane: real systems a studio can deploy and extend
with AI, rather than libraries to link against. All certified by `git ls-remote`.

| Platform | Repo | Licence | ★ | Pushed | Customisation surface |
|---|---|---|---|---|---|
| **open-bank-oss** | [JiRaska/open-bank-oss](https://github.com/JiRaska/open-bank-oss) | Apache-2.0 | 48 | 2026-12-15 | 70+ Kotlin/Quarkus microservices for retail banking. Newest credible permissive core; ISO 20022 in scope |
| **FinAegis core banking** | [FinAegis/core-banking-prototype-laravel](https://github.com/FinAegis/core-banking-prototype-laravel) | Apache-2.0 | 212 | 2026-12-15 | 61 DDD domains, Laravel. Reference platform — explicitly a prototype, so treat as a skeleton, not a product |
| **BankSystem** | [banksystembg/BankSystem](https://github.com/banksystembg/BankSystem) | MIT | 310 | 2026-11-13 | ASP.NET Core banking system with secure inter-bank communication. Most-starred permissive core banking repo found |
| **pgledger** | [pgr0ss/pgledger](https://github.com/pgr0ss/pgledger) | MIT | 517 | 2026-12-15 | Double-entry ledger **implemented inside PostgreSQL**. The cheapest correct ledger to put under a payments product |
| **OpenCBS Cloud** | [OpenCBS/OpenCBS-Cloud](https://github.com/OpenCBS/OpenCBS-Cloud) | **GPL-3.0** | 110 | **2023-01-27** | Core banking for microfinance. 🔴 **Copyleft AND unmaintained since 2023 — listed for completeness, not recommended** |
| **django-ledger** | [arrobalytics/django-ledger](https://github.com/arrobalytics/django-ledger) | **GPL-3.0** | 1,401 | 2026-12-07 | Most-starred open accounting engine in Python. 🔴 **GPL-3.0: a derivative work must be opened. Decisive for a client deliverable** |

📌 **The licence split on this vertical is the finding.** The two largest
platforms by stars (`django-ledger` 1,401 and `OpenCBS` 110) are **GPL-3.0**;
every platform Globant can embed in a closed client deliverable
(`pgledger` 517, `BankSystem` 310, `FinAegis` 212, `open-bank-oss` 48) is
**MIT or Apache-2.0**. **Permissive mass = 1,087 ★ vs copyleft mass = 1,511 ★.**
The copyleft side is bigger, better known and the wrong answer for most
engagements — which is exactly the kind of row that gets picked by star count
and discovered at contract review.

## Pass 38 — platforms to build AI on, card-rail and core-banking (2026-12-15)

Verified this pass with `git ls-remote` plus `search/repositories` metadata.
**Licences corrected against web-search claims where they differed.**

| Platform | Repo | Licence | ★ | Last push | What you customise on top |
|---|---|---|---|---|---|
| Apache Fineract | [apache/fineract](https://github.com/apache/fineract) | Apache-2.0 | 2,728 | 2026-12-15 | The core-banking engine (clients, loans, savings, accounting) behind most open financial deployments. **Apache-2.0, not MIT** — several roundups this pass implied MIT. AI layer goes on the REST API: credit decisioning, collections triage, statement reconciliation. |
| Mifos X web app | [openMF/web-app](https://github.com/openMF/web-app) | **MPL-2.0** | 408 | 2026-12-15 | The front end for Fineract. **MPL-2.0, weak copyleft at file level** — a different grant from the Apache-2.0 core it sits on. Modifying its files obliges you to publish those files; adding alongside does not. **The stack is licence-mixed and nobody writes that down.** |
| jPOS | [jpos/jPOS](https://github.com/jpos/jPOS) | **AGPL-3.0** | 740 | 2026-12-14 | The card-switch platform. Mature, pushed yesterday, and **AGPL-3.0: running it as a network service triggers the source obligation.** Viable only as a commercially licensed deployment or an internal tool — never inside a client deliverable. |
| moov-io card stack | [moov-io/iso8583](https://github.com/moov-io/iso8583) + [iso8583-connection](https://github.com/moov-io/iso8583-connection) | Apache-2.0 | 544 + 122 | 2026-12-14/15 | The permissive substitute for jPOS. Build the switch yourself from marshalling plus connection handling; AI sits on authorisation decisioning, declines analysis and fraud triage. **More work than jPOS, and the only version a client can own.** |
| Prowide ISO 20022 | [prowide/prowide-iso20022](https://github.com/prowide/prowide-iso20022) | Apache-2.0 | 239 | 2026-12-14 | The all-messages Java model. The platform layer for any payment-message product, **and the only permissive path that reaches `auth.*` regulatory messages at all** (`38.1`). |
| ISO 8583 Simulator | [bassrehab/ISO8583-Simulator](https://github.com/bassrehab/ISO8583-Simulator) | **AGPL-3.0** | 60 | 2026-10-03 | Modern simulator with CLI, Python SDK and notebooks — excellent for testing, **AGPL-3.0 so it stays in your lab.** Paired with `adelbs/ISO8583` (GPL-3.0, 65 ★), the entire *test-harness* layer of this plane is copyleft. |

**Six rows, six real repos**, all certified before writing.

🔴 **The pattern a star count hides: on this plane the copyleft repos are the
polished ones.** jPOS, the two simulators and the playset are the artefacts with
documentation, GUIs and notebooks; the permissive ones (moov-io, prowide) are
libraries you assemble yourself. **An engagement that shortlists by "looks most
finished" shortlists AGPL-3.0 four times out of five here.** Shortlist by grant
first, polish second.

## Pass 39 (2026-12-15) — what can actually host a settlement workload

Certified this pass by `git ls-remote --exit-code`; licences read from the file.
The question asked of each platform was narrow: **can a post-trade / settlement
workload sit on it, or is it a front-office or general-ledger system wearing a
finance label?**

| Platform | Repo | ★ | Licence | Customisable for settlement? |
|---|---|---|---|---|
| Apache Fineract | https://github.com/apache/fineract | 2,728 | Apache-2.0 | **Partly.** Core banking / loan & savings ledger. Accounts and postings yes; securities settlement messaging no. The strongest permissive base in the industry. |
| Formance Ledger | https://github.com/formancehq/ledger | 1,514 | MIT | **Yes, as the ledger half.** Programmable core ledger for fintech — the right place to book a settlement leg; carries no market-side semantics. |
| Open Bank Project | https://github.com/OpenBankProject/OBP-API | 1,746 | **AGPL-3.0** | **API layer only**, and AGPL-3.0 makes it a poor base for a hosted derivative. Open Banking / XS2A. |
| Odoo | https://github.com/odoo/odoo | 56,513 | NOASSERTION | **ERP, not market infrastructure.** Useful for the corporate-actions *accounting* tail, never for the instruction flow. Licence is split (community LGPL-3.0 / enterprise proprietary) and reports as `NOASSERTION`. |
| ERPNext | https://github.com/frappe/erpnext | 42,190 | **GPL-3.0** | Same scope as Odoo, copyleft. Accounting tail only. |
| Hyperledger Fabric | https://github.com/hyperledger/fabric | 16,798 | Apache-2.0 | **Yes, for the DLT settlement track.** Permissioned ledger — the base most CSD pilots use where they are not on EVM. |
| Firefly III | https://github.com/firefly-iii/firefly-iii | 25,500 | AGPL-3.0 | No. Personal finance manager. Listed to close it off: it recurs in "open source finance" lists and is irrelevant to this plane. |
| Actual Budget | https://github.com/actualbudget/actual | 30,876 | MIT | No. Local-first personal finance. Same reason. |

**8 rows, 8 real repos, 8 verified URLs.**

📌 **The honest verdict: there is no Odoo of post-trade.** Healthcare has
OpenMRS, education has Moodle, ERP has Odoo — securities settlement has
**nothing above the message-parsing layer**. The nearest thing to a platform is
`prowide-core` + `prowide-iso20022` (Apache-2.0), which are **libraries, not
systems**: no workflow, no state machine, no fails management, no UI. A studio
proposing a settlement platform is proposing to build one, and should price it
that way.

🔴 **One candidate removed rather than published: `LerianStudio/midaz`** (a
ledger frequently cited in 2026 lists) returned **ABSENT from
`git ls-remote --exit-code`** and is therefore **not certifiable from this
session and not published.** Fewer real rows beat padding.

## Pass 40 (2026-12-15) — retail insurance claims: what can actually be customised

Real systems on this plane, with the licence that governs what Globant may do
with them. Verified PRESENT; licences hashed from the file, not read from
metadata.

| Platform | Repo | ★ | Licence | Maintained | What it gives an engagement |
|---|---|---|---|---|---|
| **OpenL Tablets BRMS** | `github.com/openl-tablets/openl-tablets` | 214 | **LGPL-3.0** | **Yes — pushed 2026-12-15** | Decision-table rules engine. Business-readable rating, eligibility and adjudication rules in spreadsheets, versioned and testable. The closest thing on this plane to a production component |
| **LatticePolicy** | `github.com/kishorjakkula/LatticePolicy` | 13 | **Apache-2.0** | **Yes — pushed 2026-12-14** | P&C underwriting + multi-tenant policy administration framework. Permissive, so it can be embedded and closed |
| **Open Insurance Platform** | `github.com/aposin/openinsuranceplatform` | 94 | **Apache-2.0** | **No — 2019-11-27** | Core insurance platform (policy, product, reporting, B2C/B2B). A reference model to read, not a base to deploy |
| **openIDL** | `github.com/openidl-org/openidl-main` | 1 | **Apache-2.0** | **No — 2023-12-28** | Regulatory/statistical reporting ledger, AAIS + Linux Foundation. The only openly licensed interchange-layer asset that exists |
| **AWS claims reference architecture** | `github.com/aws-samples/serverless-eda-insurance-claims-processing` | 64 | **MIT-0** | — | Event-driven claims pipeline; MIT-0 removes even the attribution obligation |

**Five rows, five real systems.**

🔴 **DO NOT START FROM OPENKODA ON THE STRENGTH OF ITS LICENCE.** The platform
marketed as *"Openkoda Core … under the MIT license"* resolves to
`openkoda/openkoda` and `superkoda/superkoda`, which are **README-only
repositories at the same commit with no licence file in either tree** (see
`repos/trending.md` this pass). **It may well be a good product; it is not, on
this evidence, an open-source starting point.** Treat it as a commercial vendor
and price it as one.

📌 **The honest shape of this plane for a studio.** Retail claims has **no Odoo**
and **no OpenMRS** — there is no mature, permissive, maintained, full-stack
system to customise. What exists is:

1. **A rules engine that works** (OpenL Tablets) — but **LGPL-3.0**, so the
   engine and its tables carry reciprocity while dynamic linking stays clean.
2. **A permissive policy-admin skeleton** (LatticePolicy, 13 ★) — new, small,
   and the only one; a base to extend, not a product to configure.
3. **A reference architecture** (AWS, MIT-0) for the event pipeline.
4. **An interchange standard that is institutionally blessed and practically
   dead** (openIDL, 1 ★).

⇒ **The claims engagement is a BUILD, and the only genuinely reusable pieces are
the rules layer and the event pipeline.** That is a materially different offer
from "configure the open platform", and quoting it as the latter is how the
estimate goes wrong. **The interchange format remains a BUY** — ACORD membership
and paid programmes, exactly as this KB recorded in earlier passes, and nothing
measured this pass changes it.

## Pass 41 (2026-12-18) — mortgage: what can actually be customised, and the honest answer is "a banking core and a regulator's filing engine"

**Sealed envelope** `c7448a58fe51`, written before the first search.

The question this file exists to answer is the Odoo/OpenMRS/Moodle question:
**what working system can a studio fork and put an agentic layer on?** For US
residential mortgage the measured answer is **three systems, and only one of
them was built for mortgages.**

| Platform | ★ | Licence | Maintained | Customisable as… | Verdict |
|---|---|---|---|---|---|
| **[Apache Fineract](https://github.com/apache/fineract)** | **2,738** | Apache-2.0 | ✅ 2026-12-17 (branch **`develop`**) | A banking core with loan products; mortgage is modelled **as a loan product**, not as its own domain | 🟢 **The only credible fork base.** Permissive, large, alive. **Coverage, not purpose-built** — amortisation, servicing and escrow are yours to model. |
| **[`cfpb/hmda-platform`](https://github.com/cfpb/hmda-platform)** | 107 | **CC0-1.0** | ✅ **2026-12-18** (branch `master`) | A submission/validation engine for HMDA LAR filings | 🟢 **Fork-ready and effectively unencumbered.** Narrow: it does the *filing duty*, not origination. |
| **[`ccao-data/model-res-avm`](https://github.com/ccao-data/model-res-avm)** | 74 | 🔴 AGPL-3.0 | ✅ 2026-12-17 | A residential AVM that a county assessor actually runs | 🟡 **Reference-grade, copyleft.** Read the method; do not link the code into a proprietary deliverable. |
| [`getsan4u/loan-origination-system`](https://github.com/getsan4u/loan-origination-system) (DigiFi LOS) | 32 | Apache-2.0 | ❌ **2019-08-07** | A full LOS | 🔴 **Permissive and seven years dead.** The only open *purpose-built* LOS of any size, and it is abandoned. |
| [`OpenCBS/Loan-Origination-Solution`](https://github.com/OpenCBS/Loan-Origination-Solution) | 18 | 🔴 GPL-3.0 | ❌ 2023-01-28 | Loan-application workflow | 🔴 Copyleft **and** stale. |

### 🔴 The gap, stated as a gap: there is no Odoo of mortgage lending

**The one open purpose-built loan-origination platform at meaningful scale
(DigiFi, 32 ★, Apache-2.0) has not been pushed since 2019-08-07.** Everything
maintained on this plane is either a **generic banking core** (Fineract) or a
**regulator's filing engine** (CFPB). 📌 **So the vertical answer for mortgage is
structurally different from retail banking, health or education: Globant cannot
start from a mortgage platform, because the maintained ones are not mortgage
platforms and the mortgage ones are not maintained.** The engagement shape that
follows is **Fineract + a built origination layer + CFPB's filing engine for the
HMDA duty**, which is Pattern 41.1.

### Measured and excluded, in writing

`chandachewe10/loan-management-system` (151 ★) is **`NOASSERTION`** and generic
micro-credit. `google/loaner` (172 ★) manages **Chromebook loaners** and is
archived. `OPTIMUM-LINKUP/Latest-Optimum-School-System` (84 ★) surfaced on
`"loan management"` and is a **school** management system — **the industry
vocabulary is contaminated too, which is why the positive control was run in
both registers.**

## Pass 42 (2026-12-19) — filing: the platform to customise is a REGULATOR'S production service, and it is MIT

**Plane:** statutory filing intake. Sealed envelope `7753aa4539a4`. The question
this file exists to answer is *"what real system can we fork and put an agentic
layer on?"* — the Odoo-for-ERP question. On this plane the answer is unusual:
**the forkable system is published by the regulator that runs it.**

### Permissive — safe to fork and build on

| Platform | Repo | Licence | ★ | Stack | Use case |
|---|---|---|---|---|---|
| **Companies House accounts-filing stack** | https://github.com/companieshouse/accounts-filing-web · https://github.com/companieshouse/accounts-filing-api · https://github.com/companieshouse/account-validator-api · https://github.com/companieshouse/company-accounts.api.ch.gov.uk · https://github.com/companieshouse/company-accounts-library | **MIT** (validator verified by bytes: 1,072 B → 1,020 B / `fe2a9817987f`) | 1–4 each, **630 repos in the org** | Java / Node, service-per-concern | 🥇 **The whole running statutory filing service of the UK registrar, in parts you can read and fork: a web front end that takes a zip upload, a filing API behind it, an XBRL **validation** backend, an accounts API and a shared library. Pushed between 2026-11-18 and 2026-12-17.** This is the only end-to-end intake implementation on the plane that is both permissive and operated in production by its author |
| **Xule — the rules processor** | https://github.com/xbrlus/xule | **Apache-2.0**, 11,357 B raw = `apache/.github` verbatim | 38 | Python, Arelle plug-in | **The business-RULES layer.** Filing rules, rendering and custom reports expressed as rules rather than code. The piece you customise when a client's validation differs from the regulator's defaults |
| **Arelle + EdgarRenderer** | https://github.com/Arelle/Arelle · https://github.com/Arelle/EdgarRenderer · https://github.com/Arelle/ixbrl-viewer | **Apache-2.0 by bytes** (Arelle 3,989 B / `861a085eb200`; EdgarRenderer 3,206 B / `8c51bb2d3293`; viewer 16,647 B / `54d11351ff18`) | 269 · 163 · 131 | Python, plug-in architecture | The reference processor plus **the SEC's own renderer** and the interactive viewer. ⚠️ **The standing warning in `agents/top.md:1324` still applies and now applies harder: ESEF and ESRS validation are PLUG-INS, so adopting Arelle does not tell you the licence of the component you actually run.** Verify per plug-in |
| **SEC DERA code** | https://github.com/sec-gov/python-for-dera-financial-datasets · https://github.com/sec-gov/python-for-dera-mutual-fund-risk-return-datasets | **CC0-1.0** | 114 · 31 | Python | Public-domain worked code over the SEC's XBRL data sets. **CC0 is the cleanest grant in this whole KB — there is nothing to comply with** |
| **SEC schema+renderer repos** | https://github.com/sec-gov/oes · https://github.com/sec-gov/oh · https://github.com/sec-gov/ndsp · https://github.com/sec-gov/dmdr | **CC0-1.0** (two licence files in `oes`; see `repos/foundations.md`) | 7 · 9 · 6 · 6 | XSD + PDF renderers | 🥇 **The schema, sample files and PDF renderer that 17 CFR 242.606, 242.825, Rule 605 and Form 19b-4e REQUIRE filers to use — published by the body that requires them.** Not a product; a compliance primitive you can depend on without asking |

### Reciprocal / copyleft — read, do not vendor without advice

| Platform | Repo | Licence | ★ | Note |
|---|---|---|---|---|
| ESMA ESEF toolkit | https://github.com/European-Securities-Markets-Authority/esef_toolkit | **EUPL-1.2** (13,827 B / `faa91abbc2c4`) | 9 | OSI-approved but **reciprocal**, with the EUPL's own compatibility list. The EU supervisor's own tooling; treat as reference, not as a dependency |
| Xoxo | https://github.com/dgm9704/Xoxo | LGPL-3.0 | 31 | Read, write, compare and convert XBRL reports — .NET. LGPL is workable as a linked library, not as a fork |
| ixbrl-reporter | https://github.com/cybermaggedon/ixbrl-reporter | GPL-3.0 | 36 | Generates iXBRL accounts from templates + ledger data. **The most complete FILER-side generator that exists, and it is GPL** |
| py-xbrl | https://github.com/manusimidt/py-xbrl | GPL-3.0 | 156 | Carried from earlier passes. **Now has a permissive alternative: `greedo/python-xbrl` (Apache-2.0, 235 ★)** |

### 🔴 The gap, stated rather than padded

**There is no permissive, maintained, deployable FILER-side filing platform.**
The whole filer tier is **three repositories and 18 stars**:
`antonheitz/xBRL-Forge` (8 ★, `NOASSERTION` — unread, so unclaimed),
`JacquesUrlusNBA/ReportPackageHashGenerator` (2 ★, Unlicense) and
`iarsslen/xbrl-parser` (1 ★, dead since 2019-02-08). The capable generators
(`ixbrl-reporter`, `openKINDart`) are GPL-3.0 or single-jurisdiction.
📌 **So the shape of a filing engagement is: fork the REGULATOR's validator
(MIT/CC0), compose the REGULATOR's rules (Apache-2.0), and BUILD the filer-side
generator — because nobody has published one you can take.** The commercial
reading is in `compose/patterns.md`, Pattern 42.2.
