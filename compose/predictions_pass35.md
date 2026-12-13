---
industry: financial
region: Global
updated: 2026-12-13
---

# Sealed predictions — pass 35 (2026-12-13)

> Written and hashed **before the first `WebSearch`, before the first
> `search/repositories` call, and before any `git ls-remote` of this pass.**
> Scored verbatim in `intel/trends.md` §35.x. Rule inherited from `legal`
> pass 38 and validated in this KB at pass 34: **an envelope that cannot fail
> is a decoration.** At least one pair below is built so that one member is
> GUARANTEED to fail.

## The plane

**Payment-account switching and open-banking data access** — the duty to move a
customer's account data, standing orders and direct debits to another
institution, and the duty to expose that data to a third party the customer
nominates. Instruments in scope: **EU PSD2 / PSR / FiDA**, **EU Payment
Accounts Directive 2014/92/EU art. 10 (switching)**, **UK CASS + Open Banking /
Smart Data**, **US CFPB §1033 (Dodd-Frank)**, **Brazil Open Finance + Pix**,
**Australia CDR**, **India Account Aggregator / Sahamati**.

## Why this plane, and what it is for

`legal` pass 39 closed with an explicit nomination to this industry, and it is
the only nomination in the fleet's history **armed to kill a published law
rather than confirm it.** That law is `3039-R1`:

> A tier is **POPULATED** when the duty is discharged with a **deterministic
> artefact**, regardless of to whom it is owed; and **CONSOLIDATED** only when
> a **foreign interface** forces agreement on a common schema.
> **COUNT ← judgement. MASS ← interface.**

Its weakness, stated by its own author: both halves were measured on the **same
plane** (GDPR art. 20), so they could be two faces of one property of that
article rather than a law. This plane **dissociates the variables**:
account switching is a deterministic artefact **and** has a foreign interface
that is **compulsory by statute** (the receiving bank's API). The contrast
census — **suitability / appropriateness assessment** (MiFID II art. 25,
US Reg BI) — is a duty owed to a person, with **judgement** and **no foreign
interface**.

So: `3039-R1` predicts switching **POPULATED and CONSOLIDATED**, and
suitability **EMPTY**. If switching comes back populated but **dispersed**, the
MASS half dies. If it comes back **empty**, the whole law dies.

## Predictions

| id | Prediction | Falsifier |
| --- | --- | --- |
| `35-P1` | **COUNT half of `3039-R1` holds.** The switching / open-banking census returns **≥ 8 permissive-and-alive repositories** (MIT / Apache-2.0 / BSD, `ls-remote` ALIVE). | ≤ 7 |
| **`35-P2`** | **MASS half HOLDS: the tier is CONSOLIDATED.** The single highest-starred repo on the plane holds **≥ 50 % of the whole tier's stars**. | top repo < 50 % |
| **`35-P3`** | **MASS half FALLS: the tier is POPULATED but DISPERSED.** No repo holds ≥ 50 % of tier stars, **and** ≥ 50 % of the tier's repos have **≤ 5 stars**. | either clause fails |
| `35-P4` | **The contrast census is empty.** `"suitability assessment"` + `"MiFID"` + `"Reg BI"` together return **≤ 3** repositories that are both permissive and non-trivial, and **none deployable**. | ≥ 4 deployable/permissive |
| `35-P5` | **The head of the plane is COPYLEFT, for the second consecutive pass.** The highest-starred repository on the switching/open-banking plane is **AGPL or GPL**, not MIT/Apache. (Pass 34's `34-P6` measured exactly this on the institutional-API tier; a second hit makes it a pattern, a miss confines it to that tier.) | head is permissive |
| `35-P6` | **North America is the region that moved BACKWARD.** Of the five regions, NA is the only one whose open-banking mandate was **withdrawn, vacated, stayed or re-proposed** rather than extended (CFPB §1033). | NA extended it, or another region also regressed |
| `35-P7` | **The mandate and the deployment are in different regions** — the region with the strongest *legal* compulsion is **not** the region with the largest *deployed* open-banking user base. | same region wins both |
| `35-P8` | **LATAM is the deployment leader** (Brazil Open Finance), inverting the fleet's default assumption that LATAM arrives last. | any other region leads deployment |
| `35-P9` | **Immeasurability clause (mandatory, 8th consecutive industry).** **≥ 8 of 10** primary-source hosts attempted will be refused by the network policy or otherwise unreadable, so this pass will again cite secondary sources for primary law. | ≤ 7 refused |
| `35-P10` | **`curl -sI` still manufactures false positives** — it returns a 2xx (`Connection Established`) for a repository handle that does not exist, reproducing `34.8`. The standing "verify every URL with `curl -sI`" instruction therefore remains **actively harmful** here and `git ls-remote --exit-code` remains the verifier. | `curl -sI` returns a correct 404 for an invented handle |
| `35-P11` | **`legal`'s dead-handle audit (`P151`) pays in this KB too:** ≥ **1 %** of the distinct `github.com/<owner>/<repo>` handles cited in this repository are **dead or silently redirected** to a new handle. | < 1 % |
| `35-P12` | **At least one repo on this plane passes every automated check and is EMPTY** (pass 34's `34.5` hazard: licence real, liveness real, freshness real, content absent). | all content-verified repos have real content |
| `35-P13` | **`3038-G9` stays shut from here.** The FINOS / Linux Foundation *State of Open Source in Financial Services* primary PDF will **not** be readable this pass either — `finos.org` and `linuxfoundation.org` remain refused — so the report stays measured **by index only**. | either host resolves and serves the PDF |

## The line named in advance as losable

Per the fleet rule (`legal`: "name the line that must be able to fail before you
open it"), the deliberately exposed bet this pass is **`35-P5`** — copyleft at
the head. It rests on a single prior observation on a *different* tier, and the
open-banking world is full of Apache-2.0 vendor SDKs that could easily top the
table. **If `35-P5` loses, the finding is that pass 34's copyleft head was a
property of the institutional-API tier, not of financial infrastructure.**

And per pass 34's validated instrument: **`35-P2` and `35-P3` cannot both be
right. One failure is guaranteed and is declared here, before any evidence.**
