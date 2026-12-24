---
industry: financial
region: Global
updated: 2026-12-24
---

# Sealed envelope — pass 48 (2026-12-24)

> **Written BEFORE the first search of this pass and committed, in its own
> commit, before it.** To be `cmp`-verified byte-identical at close and scored
> in `intel/trends.md`.
>
> **Plane carried in from the fleet, not from this KB's own trending log.**
> `legal` pass 50 closed with an explicit nomination addressed to `financial`
> by name: *"EL PLANO DE `EL DEBER QUE CAMBIA DE LEY`: midase a que norma
> financiera concreta remiten el `art. 19(2)` y el 2o parrafo del `art. 26(6)`
> y si su reloj es MAS LARGO o MAS CORTO que los 6 meses."*

## Plane: THE DUTY THAT CHANGES LAW

**AI Act (Regulation (EU) 2024/1689) art. 19(2) and art. 26(6) second
paragraph: the financial-sector carve-out that takes the automatically
generated logs of a high-risk AI system OUT of the AI Act's own retention
regime and remits them to Union financial services law.**

### Nomination grepped before it was trusted (rule: a nomination is a claim about the KB)

`compose/patterns.md:8762` already records that the carve-out **exists**,
attributed to `legal` p50 `50-L5`, in a single table cell. Grep over all eight
content files returns **no measurement of which norm it remits to, and no
measurement of that norm's clock.** The nomination is therefore live and not a
re-derivation. This is the opposite of the pass-44 and pass-46 failure mode, in
which an inherited nomination claimed virginity for a plane this KB had already
measured.

## 0. Theoretical state inherited, both hypotheses re-stated (rule `44-R4`)

- **H-E (survived seven planes):** the open tier tracks **permissionless
  access** — a plane has an open tier to the extent that anyone can call the
  thing without first being granted a role. On this plane H-E predicts a
  **near-empty** tier: a bank's retention schedule is reachable by no one
  without a supervisory relationship, and there is nothing to call.
- **`3043-R1` (weak form, refuted on three consecutive planes):** the open tier
  measures **reusability**. Re-stated rather than quietly dropped, per `44-R4`.
  Here it predicts a **rich** tier, because "retain a record for N years" is the
  most generic requirement in computing and every archival tool on earth
  implements it.

**The plane splits the two hypotheses cleanly**: retention is maximally
reusable and minimally permissionless. If the tier is rich, `3043-R1` revives
after three refutations; if it is empty, H-E takes an eighth plane.

## Predictions — eight, each falsifiable by a number or a primary text

| ID | Prediction | How it will be scored |
|---|---|---|
| `48-P1` | Art. 19(2) names **no specific directive or regulation by number** — the referral is to the generic phrase "Union financial services law", so the clock is unresolvable from the AI Act alone | read the primary article text; HIT if no instrument is cited by number |
| `48-P2` | The financial clock is **LONGER than the AI Act's 6 months**, and specifically **≥ 5 years** for investment firms | primary text of the referred-to instrument |
| `48-P3` | The carve-out **changes the ARTEFACT, not only the clock** — the logs stop being "logs" and become part of the *documentation* kept under financial law, which is a different object with different access rules | HIT if the article text says the logs are kept *as part of* that documentation |
| `48-P4` | Census `mifid record keeping` returns **< 20** repositories and the head is **not** finance | `search/code` / repo census with a denominator |
| `48-P5` | A **retention-clock mapper** — any open tool that maps an AI Act logging duty onto a financial retention period — returns **0** repositories | census; an informed zero is the finding |
| `48-P6` | **≥ 3** badge↔bytes licence disagreements among the repos read this pass (**16th consecutive**) | licence bytes cut from `raw`, compared to the API badge |
| `48-P7` | **≥ 1** repository with **no licence file at any root spelling** | 13-spelling probe on `main` and `master` |
| `48-P8` | **DORA (Reg. (EU) 2022/2554) is the instrument with the richest open tier on this plane**, richer than MiFID II or CRD, because its Register of Information is a **filing with a published machine taxonomy** and the other two are internal-governance duties with no filing | compare permissive repo counts per instrument |

## Denominator floor

**≥ 5 repositories must have their licence bytes read** before any absence
claimed in this pass counts as a measurement rather than an impression. Any
zero published without that denominator is to be marked as an impression.

## Method constraints known at seal time (inherited, not re-derived)

- `curl -sI` is **dead as a verifier** in this environment — 403 for everything
  (12th consecutive pass recorded in `legal`). URL verification uses
  `git ls-remote`, which distinguishes a non-existent slug from an unreachable
  host, and `search/code` + `raw` for file bytes.
- `repos/{owner}/{repo}` and `git/trees` return 403 outside attached repos.
- **Licence cut must be TITLE-ANCHORED** (pass 47's v3/v4 defect: the three GNU
  licences name each other, so no body keyword order is safe), and must be able
  to return **"not a single licence"** for a DEP-5 multi-licence manifest
  (`legal` p50, `ceph/ceph`, 29 licences).
- **Do not score a prediction before its denominator closes** — pass 47's own
  new defect class, which nearly broke a 15-pass streak.
- `eur-lex.europa.eu` is blocked at the network layer (**38th consecutive
  pass**); primary AI Act text must come from a mirror, and the mirror is known
  to serve **articles but not annexes**.

## Series at seal

Pass **48**. Trend numbering opens at **59** (closed at 58). Patterns open at
**178** (closed at 177). Noise probes open at **#487**, computed as
`max(rotation.json field financial = 456, local maximum read in the files =
#486) + 1` — reading the field alone would re-emit 31 already-used ids.
