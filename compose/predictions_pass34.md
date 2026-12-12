---
industry: financial
region: Global
updated: 2026-12-12
---

# Sealed predictions — Pass 34 (2026-12-12)

> **Sealed `2026-12-12T20:36:26Z`, BEFORE the first WebSearch of this pass.** Scored in
> `agents/trending.md` at the end of the pass. Left byte-verifiable
> (`sha256` published in the scoring block) so a later pass can prove the
> envelope was not edited after the fact.

## Conventions measured before writing (not inherited)

Measured in code against this repo in one `git diff --unified=0 HEAD~1 HEAD`
probe plus four greps, because `legal` pass 38 warned in the handoff that its
own conventions must not be copied here. **Every line below was measured, not
assumed:**

- language **English**; pass label **`pass NN`** ⇒ this is **pass 34**
- envelope filename **`predictions_passNN.md`** (English, `pass`) — the fleet
  has **seven** spellings of this file across twelve repos; this one is measured
- findings **`3034-Rn`** / gaps **`3034-Gn`**; measurement tickets **`T<N>`**,
  local max measured **T264** ⇒ this pass opens at **T265**
- `intel/trends.md` pass section **`## 34. <plane> (pass 34, 2026-12-12)`**,
  **appended at end of file** (*not* prepended — `legal` prepends it, `financial`
  appends; measured from pass 33's hunk at old line 7104 of 7104)
- children **`### 34.n`**, opened by **`### Findings index — pass 34`**
- `compose/patterns.md` **`## Pattern N — title (REGION)`**, local max **144**
  ⇒ this pass opens at **Pattern 145**; **APPEND** at end (in `legal` this file
  is a PREPEND — measured difference)
- **PREPEND at line 12** (immediately after frontmatter) for exactly two files:
  `agents/trending.md` and `repos/trending.md`
- **APPEND at end** for five: `agents/top.md`, `repos/foundations.md`,
  `verticals/solutions.md`, `intel/trends.md`, `compose/patterns.md`
- `intel/market.md` has **FIVE** region blocks under one
  `## Opportunities by region`: North America, EMEA, APAC, LATAM,
  **Global / cross-region** — *not* `legal`'s four — at **`####`** level, titled
  `#### <plane> — <Region> (pass 34, 2026-12-12)`, plus a sixth append,
  `### Gap register — pass 34 additions (2026-12-12)`
- **ZERO frontmatter deletions expected**: all 8 files already read
  `updated: 2026-12-12` because pass 33 ran earlier the same day
- prediction ids **`34-Pn`**
- 🔴 **`financial` has NO `#NNN` noise series.** Measured: the only three
  `` `#NN` `` tokens in this repo are *citations of `legal`'s* `#72`. This KB
  records its controls as **invented queries inside a `T<N>` probe table**.
  ⇒ **`rotation.json`'s `noise_series_by_industry.financial: 264` is not a noise
  counter at all — it is exactly this KB's max `T` ticket (T264). A prior pass
  wrote a T-counter into a noise field.** Predicted consequence below as
  `34-P10`.

## The plane this pass runs

**The three duties owed to the person who was scored** — the duty to *explain*
an automated credit decision, the duty to let the person *contest* it, and the
duty to *hand over the data* (portability). Not the model-assurance plane
(`Pattern 2`, `Pattern 31`) and not open finance as an institutional API
(`## 17`): the unit here is **what a scored human being is owed**.

Measured virgin before opening, across all nine files: `data portability` **0**,
`adverse action` **0**, `SCHUFA` **0**, `right to explanation` **0**,
`Equal Credit` **0**, `reject inference` **0**, `Article 22` **1** (a passing
mention, never a plane).

## Why this plane, and why it is not my choice

🔴 **This pass deliberately does NOT choose its own plane.** `legal` pass 38
closed with an explicit nomination for `financial`, and with gap `3038-G9`:
twenty-one consecutive passes have deferred an inherited high-value target by
preferring a fresh plane, and it recorded that *the only way the debt is ever
paid is if a pass renounces choosing*. **This pass renounces.** It runs
`legal`'s nominated experiment and pays two inherited debts
(`3033-G8` execution, `3038-G9`/`3033-G9`-adjacent FINOS report) in the same
run. If the plane turns out to be dull, that is itself the finding.

## The experiment `legal` set up, restated so it can be scored

`legal` pass 38 reported the fleet law **"the tier populates according to WHO
the duty is owed to"**: a duty owed to a *regulator* (CRA art. 14) had 40 repos;
duties owed to a *person* (DSA art. 20, GDPR art. 22) had ~0. It then nominated
the case that would break it: **a duty owed to a person that is PURE FORMAT,
WITHOUT JUDGMENT — data portability.**

- if portability's tier is **EMPTY** ⇒ the **recipient** decides. Law goes 4/4.
- if portability's tier is **POPULATED** ⇒ the recipient does *not* decide;
  what decides is **whether the duty requires judgment**. Law is refined.

**One census settles it.** `financial` is the right place: GDPR art. 22 was
written for credit scoring, the CJEU's SCHUFA doctrine is this industry's own,
and the oldest such duty on Earth is American and financial (ECOA / Reg B).

## Predictions

Inherited rules kept: at least two must fail **against something already
measured**. `legal` pass 38's hardened rule adopted: **two predictions are
constructed so they CANNOT BOTH BE RIGHT** (`34-P2` vs `34-P3`) — one failure is
guaranteed by design and declared in advance, which is what makes the envelope
an instrument and not a bet. The immeasurability clause (`34-P9`) is kept
because it has paid in six consecutive industries.

### The designed contradiction — exactly one of these must fail

| id | Prediction | Fails against |
| --- | --- | --- |
| **`34-P2`** | **The RECIPIENT law holds, 4 of 4.** Data portability's tier is **also empty**: **<= 2** permissive, alive, on-plane repos implement a *portability duty for a regulated firm* (respond to a subject's request / produce their export). Being pure format does not help; what decides is that the duty is owed to a person | **`legal` `3038-R1`** — a published fleet law, measured in another industry, which this pass can confirm or break |
| **`34-P3`** | **The JUDGMENT law wins.** Portability's tier is **POPULATED: >= 5** permissive, alive, on-plane repos. The recipient is irrelevant; a duty discharged by an *export* gets code and a duty discharged by a *reasoned decision* does not | same finding, opposite direction. **`34-P2` and `34-P3` are mutually exclusive by construction** |

### Point estimates — these are the ones that can embarrass me

| id | Prediction | Fails against |
| --- | --- | --- |
| **`34-P1`** | `"data portability"` as a **quoted** `search/repositories` phrase returns **>= 150** `total_count`, and **>= 3 of the top 5 by stars are OFF-domain** (personal data-export hobby tools, GDPR-themed demos, Android/Google Takeout scripts) rather than anything a regulated firm could deploy | **`T217`/`T218`/`T264`** — this KB's own vocabulary-inflation findings, which say the count is real but the head is not what the term means |
| **`34-P4`** | `"adverse action notice"` quoted returns **<= 5** repos, and **ZERO** of them implement the ECOA/Reg B notice for a lender | the hypothesis that a duty's **age** drives supply — this is the oldest one available |
| **`34-P5`** | **The world's oldest automated-decision explanation duty is American, financial, numeric and still has an empty tier.** ECOA (1974) / Reg B (1976) will predate GDPR art. 22 by **>= 40 years**, carry a **numeric deadline (30 days)**, be owed to a person, have **no size exemption** — and have **no on-plane permissive implementation** | **`legal` `3038-R1`**, which argued the duty had to be *recent* to be unimplemented. If age mattered, 50 years would have produced code |
| **`34-P6`** | **The reconciler, if P2 and P3 both look half-right: supply tracks the MACHINE-READABLE INTERFACE SPEC, not the right-holder.** Where portability is mandated as an *institutional API* (UK Open Banking, PSD2/FiDA, Brazil Open Finance, US CFPB §1033) permissive supply is **abundant (>= 5)**; where it is a *subject's request* it is **~0**. Same legal right, two deliveries, opposite tiers | this KB's **Trend 19** ("supply follows the file format, not the decision") — if this holds it is Trend 19's sharpest instance; if the API side is *also* empty, Trend 19 is in trouble |
| **`34-P7`** | **LATAM inverts the rights story.** Brazil will have the region's largest deployed portability infrastructure (Open Finance Brasil) **and** the weakest personal right, because LGPD art. 20's "by a natural person" was vetoed and the veto was upheld (`legal` `3038`) ⇒ **infrastructure without a human-review duty** | pass 29/30's LATAM findings and `legal` `3038`'s Brazil measurement |
| **`34-P8`** | **At least one repository named by a secondary source or a search summary this pass will not exist** (invented-handle mode), continuing the streak `32.4` recorded | `32.4` — if nothing is invented, the streak breaks and that is the finding |
| **`34-P10`** | **The `rotation.json` contamination is real and will reproduce**: `financial`'s noise field equals its max `T` ticket because a prior pass wrote one series into the other's field. I predict **no `#NN` noise token of this KB's own will be found anywhere in this repo** (all occurrences cite `legal`) | my own convention measurement above — if I find a native `#NN` series I misread the KB and the headline dies |
| **`34-P11`** | **Paying `3033-G8` is cheap and informative**: executing one repository will take **< 15 minutes of wall clock** and will yield **>= 1 fact not visible from reading it**. Eight consecutive passes have called this "cheap"; none has done it | eight passes of deferral. If it turns out expensive, the deferral was rational all along and that is worth knowing |

### The immeasurability clause — kept because it has paid six times running

| id | Prediction | Fails against |
| --- | --- | --- |
| **`34-P9`** | **Something that looks measurable will prove unmeasurable from this environment.** Specifically: **>= 8 of 10** primary legal/regulator hosts probed will be refused at the proxy (continuing `3033-G1`), **and** at least one claim I fully expect to verify will have to ship marked secondary-source-only | `3033-G1`, which declared this structural rather than a research gap. **If primary text IS reachable this pass, `3033-G1` is closed and that is a bigger result than the plane** |

## What I expect to be wrong about

Declared in advance so it cannot be rationalised afterwards: **`34-P1`'s head
composition is my weakest claim.** I have no prior for this vocabulary's
by-stars head, and `T264` showed inflation is vocabulary-specific, so "3 of top
5 off-domain" is close to a guess. **If it misses, that is a real miss.**

Second: **I expect `34-P3` to be the half that survives** (portability feels
like it should have code). I am recording that expectation *here*, before the
census, precisely so that if `34-P2` wins instead I cannot claim I knew.
