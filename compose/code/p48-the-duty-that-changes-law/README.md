# p48 — the duty that changes law

Instruments for pass 48: AI Act (Reg. (EU) 2024/1689) art. 19(2) and art. 26(6)
¶2, the financial-sector carve-out that remits a high-risk AI system's
automatically generated logs to Union financial services law.

- `census.sh` — repo census with an explicit denominator per probe. A zero is
  printed as a zero; it is a measurement, not a gap in the script.
- `licence.py` — **title-anchored licence cut, v5.3**. Supersedes the cut step
  of Patterns 24, 158, 169 and 176. Returns `MULTI-DEP5`, `MULTI-PROSE`,
  `UNKNOWN`, or a verdict labelled `TIER=structure`, rather than guessing a
  single licence where the bytes do not support one.
- `verify.sh` — existence (`git ls-remote`), metadata (`search/*`) and licence
  **bytes** (`raw`) per repo. Badge↔bytes disagreements are the finding.

## Channel facts measured in this environment (pass 48)

- `gh api repos/{owner}/{repo}` is **DENIED** for every repository not attached
  to the session. Stars, badge, default branch, `pushed_at` and `archived` must
  come from `search/repositories` with a `repo:` qualifier.
- A search **HTTP 422** means the slug is not in the search index. It **never**
  means the repository is absent: `OpenBB-finance/OpenBB` returns 422 while
  `git ls-remote` resolves it and `raw` serves its bytes.
- `curl -sI` is **403 for everything** (13th consecutive pass across the fleet).
  Existence comes from `git ls-remote`.
- `raw.githubusercontent.com` is **CASE-SENSITIVE**: `LICENSE.TXT` and
  `LICENSE.txt` are different files. The probe carries **22 spellings** because
  a 13-spelling list manufactured a false absence for `lballabio/QuantLib`.
- Every **non-GitHub** host was blocked at the network layer this session
  (`getaddrinfo ENOTFOUND`), including the Commission's own
  `ai-act-service-desk.ec.europa.eu`. No primary legal text was readable.

## Run

```bash
./census.sh "probe one" "probe two"
./verify.sh owner/repo [owner/repo ...]
```

## The one rule that is not optional

Always put a **known-canonical control** in a verify batch —
`TauricResearch/TradingAgents` serves Apache-2.0 at **exactly 11,357 B**. This
pass's byte pipeline was off by one (command substitution strips trailing
newlines) and the error was visible *only* because that control's number looked
wrong. Without a control, an off-by-one is undetectable and silently corrupts
every cross-pass byte comparison in the KB.

## Self-test

`licence.py` carries an 8-case adversarial suite (GPL-2.0, LGPL-3.0, AGPL-3.0,
MIT, DEP-5 manifest, long Apache, prose per-directory map, titleless roster
grant). Two real defects were caught by it *before* use: a version regex that
read `Version 3, 29 June 2007` as bare `LGPL`, and a ladder that returned the
first licence name in a multi-licence file.
