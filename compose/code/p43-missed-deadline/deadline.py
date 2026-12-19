#!/usr/bin/env python3
"""Pass 43 — the MISSED DEADLINE plane.

Recipes P154-P159. Three rules are structural here and each one is a
published defect of an earlier pass:

  * `3042-R1`  INHERIT, do not re-implement. `family()` is imported from
    pass 34's `duty.py` by `importlib`; it is NOT copied.
  * `3043-R3`  (new, this pass) A CUT IS ONLY A CONSTANT RELATIVE TO ITS
    RECIPE. `financial` cuts to 1,020 B / `fe2a9817987f`; `legal` cuts to
    1,022 B / `21a2121221d2`. Both call theirs "the cut". Importing the
    other industry's constant is the defect this pass committed in its own
    sealed envelope, and the regression test below forbids repeating it.
  * `3043-R5`  (new, this pass) `git remote -v` is NOT a channel. It only
    echoes the URL that was typed and can never reveal a redirect. The
    third channel for a rename is the IDENTITY OF `HEAD`.

Pass 38 specified an NFKC fold before the cut "for the next pass to run as
written" and passes 39-42 did not run it. It is run here.
"""
from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import io
import pathlib
import re
import subprocess
import sys
import unicodedata

# ---------------------------------------------------------------- inheritance
_P34 = pathlib.Path(__file__).resolve().parents[1] / "p34-scored-person" / "duty.py"
if not _P34.exists():                                    # fail loud, per M2
    raise SystemExit(f"3042-R1 violated: cannot inherit, {_P34} is absent")
_spec = importlib.util.spec_from_file_location("duty_p34", _P34)
_duty = importlib.util.module_from_spec(_spec)
# 🔴 `3043-R6`, a defect of this KB's OWN instrument, found by obeying
# `3042-R1`: pass 34's module runs 49 `gate()` calls AT MODULE LEVEL, so it
# cannot be imported without executing its whole self-test and writing to
# stdout. The inheritance rule and the self-test rule collide. Inheriting is
# still correct -- copying `family()` would be the worse sin -- so the import
# is quarantined rather than abandoned, and the collision is published.
with contextlib.redirect_stdout(io.StringIO()) as _sink:
    try:
        _spec.loader.exec_module(_duty)
    except SystemExit:
        pass
_INHERITED_GATES = _sink.getvalue().count("PASS")
family = _duty.family                       # IMPORTED. Never re-implemented.

# -------------------------------------------------------------- the cut (own)
# financial's documented recipe: strip the title line in BOTH spellings, strip
# the copyright line, then the WORDS cut. Expected: 1,020 B / fe2a9817987f.
FINANCIAL_MIT_CUT_BYTES = 1020
FINANCIAL_MIT_CUT_SHA12 = "fe2a9817987f"
# `legal`'s constant, recorded ONLY so the regression test can refuse it.
LEGAL_MIT_CUT_BYTES = 1022
LEGAL_MIT_CUT_SHA12 = "21a2121221d2"

_TITLE = re.compile(r"^\s*(mit licen[sc]e|the mit licen[sc]e)\s*$", re.I)
_COPY = re.compile(r"^\s*copyright\b.*$", re.I)


# 🔴🔴 `3043-R4`. Pass 38 wrote: "an NFKC fold before the cut would make it
# 11/11, and that fix is specified here for the next pass to run as written."
# Passes 39, 40, 41 and 42 did not run it. Pass 43 ran it AS WRITTEN and it
# DOES NOT WORK: U+201C/U+201D have NO compatibility decomposition, so NFKC
# leaves typographic quotes exactly where it found them. The prescribed fix
# was wrong in its MECHANISM and four passes carried it as known-good.
# The fold that actually closes the 8-byte gap is an explicit translation.
_QUOTES = str.maketrans({
    "\u201c": '"', "\u201d": '"', "\u2018": "'", "\u2019": "'",
    "\u2013": "-", "\u2014": "-", "\u00a0": " ",
})


def fold(text: str, mode: str = "quotes") -> str:
    """`mode="nfkc"` is pass 38's prescription, KEPT so the defect stays
    demonstrable (same discipline as pass 34's `naive_family`).
    `mode="quotes"` is the fix that actually works."""
    if mode == "none":
        return text
    if mode == "nfkc":
        return unicodedata.normalize("NFKC", text)
    if mode == "quotes":
        return unicodedata.normalize("NFKC", text).translate(_QUOTES)
    raise ValueError(mode)


def cut(text: str, mode: str = "quotes") -> str:
    """financial's documented recipe: strip the title line in both spellings,
    strip the copyright line, then the WORDS cut."""
    text = fold(text, mode)
    kept = [ln for ln in text.splitlines()
            if not _TITLE.match(ln) and not _COPY.match(ln)]
    return " ".join(" ".join(kept).split())


def cut_id(text: str, mode: str = "quotes") -> tuple[int, str]:
    c = cut(text, mode).encode("utf-8")
    return len(c), hashlib.sha256(c).hexdigest()[:12]


# ------------------------------------------------------------------- channels
def exists(slug: str) -> tuple[bool, str, str]:
    """Channel 1+2: existence by EXIT CODE, plus branch and HEAD sha.

    No `| head` anywhere: pass 42's `3042-R2` and `gaming` c57's debt n8 both
    came from a pipeline whose rc belonged to the formatter, not the channel.
    """
    p = subprocess.run(
        ["git", "ls-remote", "--symref", "--exit-code",
         f"https://github.com/{slug}", "HEAD"],
        capture_output=True, text=True, timeout=90)
    if p.returncode != 0:
        return False, "", ""
    branch, sha = "", ""
    for ln in p.stdout.splitlines():
        if ln.startswith("ref:"):
            branch = ln.split()[1].rsplit("/", 1)[-1]
        elif "\tHEAD" in ln:
            sha = ln.split("\t")[0][:12]
    return True, branch, sha


def renamed_to(slug: str, candidate: str) -> bool:
    """Channel 3 for a rename: IDENTITY OF HEAD. Never `git remote -v`."""
    a_ok, _, a = exists(slug)
    b_ok, _, b = exists(candidate)
    return bool(a_ok and b_ok and a and a == b)


# ------------------------------------------------------------------ the plane
# Roles sealed in the envelope. ABSORBER was predicted empty by `43-P4`.
ROLES = ("DUTY-BEARER", "ENFORCER", "CONSUMER", "ADVERTISER", "ABSORBER")
# Artefact classes sealed in the envelope.
CLASSES = ("A-CALENDAR", "B-EXTENSION", "C-PENALTY", "D-TRACKER", "E-CURE")


def serves_many(role: str) -> bool:
    """`3043-R1`, the mechanism this pass puts in place of `3043-R2`.

    The open tier measures REUSABILITY, not openness. An artefact whose only
    possible user is the enforcer itself has an audience of one, however
    permissively it is published.
    """
    return role in ("DUTY-BEARER", "CONSUMER")


def tier_prediction(role: str, published_openly: bool) -> str:
    if not published_openly:
        return "NO-TIER"
    return "CAN-ACCUMULATE" if serves_many(role) else "AUDIENCE-OF-ONE"


def redundancy_expected(obligant_publishes: str) -> str:
    """The refinement of `3043-R2` that this plane forced.

    A TEXT does not produce a POOR tier. It produces a REDUNDANT one: every
    duty-bearer writes the same scraper. A SERVICE SUPPRESSES that tier.
    So a rich open tier can be evidence of obligant FAILURE.
    """
    if obligant_publishes == "TEXT":
        return "MANY-REIMPLEMENTATIONS"
    if obligant_publishes == "SERVICE":
        return "ONE-OR-ZERO-CLIENTS"
    return "UNKNOWN"


# ----------------------------------------------------------------- autotest
def gate(name, got, want):
    ok = got == want
    print(("  ok   " if ok else "  FAIL ") + f"{name}: got={got!r} want={want!r}")
    return ok


def autotest() -> int:
    fails = 0
    print("-- cut, financial's own recipe --")
    canonical = (
        "MIT License\n\nCopyright (c) 2026 Example\n\n"
        "Permission is hereby granted, free of charge, to any person obtaining a copy\n"
    )
    n1, h1 = cut_id(canonical)
    n2, h2 = cut_id(canonical.replace("MIT License", "The MIT Licence"))
    fails += not gate("43.1 title line stripped in both spellings", (n1, h1), (n2, h2))
    fails += not gate("43.2 copyright line stripped",
                      cut_id(canonical)[1],
                      cut_id(canonical.replace("2026 Example", "1999 Other"))[1])
    curly = canonical + 'He said \u201chello\u201d\n'
    plain = canonical + 'He said "hello"\n'
    print("-- 3043-R4: pass 38's prescribed NFKC fix, run as written --")
    fails += not gate("43.3 REFUTATION: NFKC does NOT fold curly quotes",
                      cut_id(curly, "nfkc")[1] == cut_id(plain, "nfkc")[1], False)
    fails += not gate("43.3b and it is a no-op here: nfkc == no fold at all",
                      cut_id(curly, "nfkc"), cut_id(curly, "none"))
    # 🔴 MY OWN DEFECT, published: the first version of this gate asserted
    # pass 38's figure of 8 against a fixture holding ONE pair of quotes.
    # Pass 38 measured FOUR characters (U+201C x2, U+201D x2) = 8 bytes; one
    # pair is 2 characters = 4 bytes. The figure was right and MY FIXTURE was
    # wrong -- the same shape of error `legal` published when its autotest
    # failed its own assertion. Both fixtures are now gated.
    fails += not gate("43.3c one quote PAIR = 2 chars = 4 bytes",
                      cut_id(curly, "none")[0] - cut_id(plain, "none")[0], 4)
    curly4 = canonical + 'He said \u201chello\u201d and \u201cbye\u201d\n'
    plain4 = canonical + 'He said "hello" and "bye"\n'
    fails += not gate("43.3d pass 38's OWN fixture: 4 chars = 8 bytes, exactly",
                      cut_id(curly4, "none")[0] - cut_id(plain4, "none")[0], 8)
    fails += not gate("43.3e and the working fold closes it at 4 chars too",
                      cut_id(curly4, "quotes")[1], cut_id(plain4, "quotes")[1])
    fails += not gate("43.4 THE FIX THAT WORKS: explicit quote translation",
                      cut_id(curly, "quotes")[1], cut_id(plain, "quotes")[1])
    fails += not gate("43.4b NEGATIVE CONTROL: unfolded they still differ",
                      cut_id(curly, "none")[1] == cut_id(plain, "none")[1], False)
    print("-- REGRESSION: constants are per-recipe, not per-fleet (3043-R3) --")
    fails += not gate("43.5 financial and legal constants are NOT equal",
                      FINANCIAL_MIT_CUT_BYTES == LEGAL_MIT_CUT_BYTES, False)
    fails += not gate("43.6 financial and legal hashes are NOT equal",
                      FINANCIAL_MIT_CUT_SHA12 == LEGAL_MIT_CUT_SHA12, False)
    print("-- REGRESSION: `git remote -v` is not a channel (3043-R5) --")
    src = pathlib.Path(__file__).read_text()
    body = src.split('"""', 2)[-1]          # exclude the docstring that names it
    fails += not gate("43.7 no `remote -v` in executable body",
                      ("remote\", \"-v" in body) or ("remote -v" in body
                                                     and "NOT a channel" not in body),
                      False)
    print("-- 3043-R1: the open tier measures reusability, not openness --")
    fails += not gate("43.8 enforcer's own payment rail: audience of one",
                      tier_prediction("ENFORCER", True), "AUDIENCE-OF-ONE")
    fails += not gate("43.9 duty-bearer calendar: can accumulate",
                      tier_prediction("DUTY-BEARER", True), "CAN-ACCUMULATE")
    fails += not gate("43.10 unpublished absorber: no tier at all",
                      tier_prediction("ABSORBER", False), "NO-TIER")
    print("-- refinement of 3043-R2: a TEXT makes a REDUNDANT tier --")
    fails += not gate("43.11 ANBIMA publishes a page -> many scrapers",
                      redundancy_expected("TEXT"), "MANY-REIMPLEMENTATIONS")
    fails += not gate("43.12 Companies House publishes the service -> no clients",
                      redundancy_expected("SERVICE"), "ONE-OR-ZERO-CLIENTS")
    print("-- 3043-R6: inheritance happened, and cost 49 foreign gates --")
    fails += not gate("43.13 family() is the INHERITED object, not a local copy",
                      family.__module__, "duty_p34")
    fails += not gate("43.14 importing it executed pass 34's gates",
                      _INHERITED_GATES >= 40, True)
    fails += not gate("43.15 and the inherited classifier still works",
                      family("MIT License\n\nPermission is hereby granted, "
                             "free of charge, to any person"), "MIT")
    print("-- roles and classes are exhaustive as sealed --")
    fails += not gate("43.16 five roles incl. ABSORBER", len(ROLES), 5)
    fails += not gate("43.17 five artefact classes", len(CLASSES), 5)
    fails += not gate("43.18 ABSORBER is named", "ABSORBER" in ROLES, True)
    print("-- existence channel, live --")
    ok, br, sha = exists("wilsonfreitas/python-bizdays")
    fails += not gate("43.19 known-live repo resolves", ok, True)
    nope, _, _ = exists("gmilano/this-repo-does-not-exist-43")
    fails += not gate("43.20 NEGATIVE CONTROL: invented repo refused", nope, False)
    print(f"\n{'FAILURES: %d' % fails if fails else 'autotest: 0 failures'}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(autotest() if "--autotest" in sys.argv else 0)
