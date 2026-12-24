# p46 — the word diff

Separates a **REFLOWED** licence (line wrapping changed, zero words changed,
legally identical) from a **REWORDED** one (words changed inside the operative
clauses). Built in `financial` pass 46, 2026-12-24.

## Why it exists

Three files, all badged `Apache-2.0`, measured the same day:

| File | Bytes | sha256-12 | Verdict |
|---|---|---|---|
| `google-agentic-commerce/a2a-x402` | 11,357 | `c71d239df917` | **IDENTICAL** |
| `Raj-glitch-max/atlas` | 11,347 | `447e21005671` | **REFLOWED** — 10 B differ, **0 words** |
| `VibeTensor/attestix` | 10,777 | `d9b2113bf02c` | 🔴 **REWORDED** — 3 departures, one in §4(d) |

**Byte length flags `atlas` and `attestix` equally. `sha256` says all three
differ. Neither can tell you `atlas` is safe and `attestix` is not.**

`legal` pass 49 established *length does not identify the form; `sha256` proves
identity*. This tool is the corollary: **`sha256` proves identity but cannot
prove equivalence. Equivalence needs a diff of the words.**

## Run it

```sh
# reference should be a form reproduced byte-identically by >= 3 independent projects
python3 -I worddiff.py <reference-LICENSE> <candidate-LICENSE>
# exit 0 = IDENTICAL or REFLOWED (safe) · exit 1 = REWORDED or SUPPRESSED (read it)
python3 -I test_worddiff.py          # adversarial suite, offline, no network
```

## Design notes

- **Ladder v3 floor (900 B), inherited from `legal` pass 49.** Checked on raw
  bytes *before* classification, so a short file is **never mis-judged, only
  unjudged**. It fires on `mojaloop/pisp-project`'s 756 B pointer.
- **The appendix is excluded from the comparison.** Apache-2.0's appendix
  placeholders are *meant* to be filled in; `financial` pass 45 decomposed
  `caracal`'s −11 B as exactly that and called it **compliance, not mutilation**.
  Planted defect 3 asserts a filled appendix alone is not flagged; defect 4
  asserts a body change hiding behind a filled appendix still is.
- **Whitespace is collapsed before comparison** — that is what makes the test
  blind to wrapping, which is the one difference it must ignore.

## 🔴 This test FAILED on its first run

The positive control (reflow every line, change no word) returned `SUPPRESSED`
instead of `REFLOWED`: the compact surrogate reference was under 1 kB, and
collapsing its whitespace pushed it below the 900 B floor. **The control was
testing the floor instead of the reflow.** Fixed by padding the surrogate to a
realistic Apache-2.0 length.

The failure is kept on the record because it is informative: **the floor is
evaluated on raw bytes ahead of everything else, so for genuinely short grants
(0BSD, short permissive notices) this gate returns "unjudged", not "safe".**
That is the intended conservative behaviour, and now it is a tested one.
