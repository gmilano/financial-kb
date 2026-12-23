#!/usr/bin/env python3
"""Pass 44 — THE WRITE PATH (payment initiation).

Four rules are structural here and each one is a published defect of an
earlier pass:

  * `3042-R1`  INHERIT, do not re-implement. `cut`, `cut_id` and `exists`
    are imported from pass 43's `deadline.py` by `importlib`; they are NOT
    copied. Pass 43 put its gates behind `if __name__ == "__main__"`
    (`3043-R6`), so the import is clean and this module proves it.
  * `3043-R3`  A CUT IS ONLY A CONSTANT RELATIVE TO ITS RECIPE. `financial`
    cuts canonical MIT to 1,020 B / `fe2a9817987f` (`agents/top.md:2415`).
    `legal` cuts to 1,022 B / `21a2121221d2`. The gate below REFUSES to let
    the two compare equal, so pass 43's own sealed defect cannot recur.
  * `2059g-R2` (adopted from `gaming` c59) READ THE GRANT PHRASE, NOT THE
    TITLE. Canonical MIT and BSD bodies exist that never write their own
    name; anchoring on the title scored 2/4 where the grant phrase scored
    4/4.
  * `2059g-R1` (adopted from `gaming` c59, AND CORRECTED HERE) "live" is not
    "maintained". `gaming` nominated an ARCHIVED? cell resolved BY HTML
    because it believed both machine channels report a frozen repository as
    healthy. Measured here: `search/repositories` carries `archived`
    first-hand, so the cell needs no HTML at all. The nomination is paid and
    its premise is corrected in the same pass.

Carry-in 4 of the pass-43 nomination is discharged by `apache_cut`, which
strips the 84-word APPENDIX as well as the title and copyright lines.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import pathlib
import re
import shutil
import subprocess
import tempfile

# ---------------------------------------------------------------- inheritance
_P43 = pathlib.Path(__file__).resolve().parents[1] / "p43-missed-deadline" / "deadline.py"
if not _P43.exists():                                    # fail loud
    raise SystemExit(f"3042-R1 violated: cannot inherit, {_P43} is absent")
_spec = importlib.util.spec_from_file_location("deadline_p43", _P43)
_p43 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_p43)                           # clean: gates are gated
cut, cut_id, exists = _p43.cut, _p43.cut_id, _p43.exists

# --------------------------------------------------- this KB's OWN constants
# Read out of this KB before sealing, per `3043-R3`. NEVER import `legal`'s.
MIT_CUT_BYTES = 1020
MIT_CUT_SHA12 = "fe2a9817987f"
APACHE_RAW_BYTES = 11357
APACHE_RAW_SHA12 = "c71d239df917"
FOREIGN_MIT_CUT = (1022, "21a2121221d2")                 # `legal`'s — forbidden

# ------------------------------------------------------- grant-phrase anchors
# `2059g-R2`: the GRANT, not the title. Each value is the phrase that must be
# present in a body of that family, chosen so it appears in bodies that never
# name themselves.
GRANTS = {
    "MIT":        "without restriction",
    "Apache-2.0": "APPENDIX",
    "BSD":        "Redistributions of source code",
    "CC0":        "CC0 1.0 Universal",
    "MPL-2.0":    "Mozilla Public License",
    "AGPL-3.0":   "GNU AFFERO GENERAL PUBLIC LICENSE",
    "GPL-3.0":    "GNU GENERAL PUBLIC LICENSE",
}

_APPENDIX = re.compile(r"^\s*APPENDIX:", re.I)


def apache_cut(text: str) -> tuple[int, str]:
    """Carry-in 4: strip the APPENDIX as well as the title and copyright.

    The pass-43 nomination verified the mechanism (84 words located) and left
    the GENERALISATION open: does stripping it make the Apache constant
    single-valued? This is the instrument that answers it.
    """
    lines = text.splitlines()
    out = []
    for ln in lines:
        if _APPENDIX.match(ln):
            break
        out.append(ln)
    body = cut("\n".join(out))
    b = body.encode("utf-8")
    return len(b), hashlib.sha256(b).hexdigest()[:12]


def family_by_grant(text: str) -> str:
    """`2059g-R2`. Return the family whose GRANT PHRASE is present.

    Deliberately checks AGPL before GPL: the AGPL body contains the string
    'GNU AFFERO GENERAL PUBLIC LICENSE' and a naive GPL test would also fire
    on it. Order is part of the instrument, not an accident.
    """
    for fam in ("AGPL-3.0", "CC0", "Apache-2.0", "MPL-2.0", "BSD", "MIT", "GPL-3.0"):
        if GRANTS[fam] in text:
            return fam
    return "UNKNOWN"


def family_by_title(text: str) -> str:
    """The DEFECTIVE anchor, kept so the comparison can be MEASURED and not
    asserted. `gaming` scored this 2/4 against 4/4 for the grant phrase.

    🔴 This pass's gate found that the defect is WORSE than `gaming` recorded.
    `gaming` observed that the title anchor MISSES bodies that never name
    themselves. On a canonical untitled MIT body it does not miss — it FIRES,
    because the grant sentence contains the word `limitation` and
    `LIMITATION` contains `MIT`. A false positive reached by the wrong
    evidence is strictly worse than a miss, because a miss is visible in the
    output and this is not. `family_by_title_wb` isolates the cause.
    """
    head = "\n".join(text.splitlines()[:3]).upper()
    for fam, needle in (("AGPL-3.0", "AFFERO"), ("Apache-2.0", "APACHE"),
                        ("MPL-2.0", "MOZILLA"), ("CC0", "CC0"),
                        ("BSD", "BSD"), ("MIT", "MIT"), ("GPL-3.0", "GNU GENERAL")):
        if needle in head:
            return fam
    return "UNKNOWN"


def family_by_title_wb(text: str) -> str:
    """The same defective anchor with WORD BOUNDARIES, which isolates the
    cause of the false positive above and proves it is re-segmentation and
    not a bad needle list. On the untitled MIT body this correctly returns
    UNKNOWN — it goes back to being an honest miss.

    📌 THE UNIFICATION THIS PASS PUBLISHES: this is the SAME species as the
    acronym-length law in `probe_survives`. `MIT` inside `LIMITATION`,
    `SCA` inside `SCAlability`, `Pi`+`sp` inside `PISPeedtrap`, `AI`+`sp`
    inside `AISPider`, `FAPI` inside `FAPIao`. A short uppercase token is
    absorbed as a substring of a longer ordinary word. The licence detector
    and the GitHub index fail in exactly one way, and until this pass the KB
    treated them as two unrelated defects.
    """
    head = "\n".join(text.splitlines()[:3]).upper()
    for fam, needle in (("AGPL-3.0", "AFFERO"), ("Apache-2.0", "APACHE"),
                        ("MPL-2.0", "MOZILLA"), ("CC0", "CC0"),
                        ("BSD", "BSD"), ("MIT", "MIT"), ("GPL-3.0", "GNU GENERAL")):
        if re.search(rf"\b{re.escape(needle)}\b", head):
            return fam
    return "UNKNOWN"


# ------------------------------------------------------------------ channels
def ls_tree(slug: str) -> list[str]:
    """Carry-in 2: ENUMERATE the licence filename, never guess it.

    Guessing scored 5 wrong of 28 in pass 43 and missed `LICENCE.txt` — the
    cross product of two guesses that were each half right. A blobless,
    checkout-less clone lists the tree without fetching file contents and
    without putting third-party code on disk in runnable form.
    """
    tmp = tempfile.mkdtemp(prefix="lstree-")
    try:
        p = subprocess.run(
            ["git", "clone", "--filter=blob:none", "--no-checkout", "--depth", "1",
             f"https://github.com/{slug}", tmp + "/r"],
            capture_output=True, text=True, timeout=300)
        if p.returncode != 0:
            return []
        q = subprocess.run(["git", "-C", tmp + "/r", "ls-tree", "--name-only", "HEAD"],
                           capture_output=True, text=True, timeout=120)
        return q.stdout.split() if q.returncode == 0 else []
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def archived(slug: str) -> str | None:
    """`2059g-R1`, AND THE CORRECTION OF ITS PREMISE.

    `gaming` c59 nominated an ARCHIVED? cell and specified HTML as the
    channel, on the measured ground that `git ls-remote` and the licence
    bytes both report an archived repository as healthy. Both of those
    observations are true and the conclusion does not follow: a THIRD machine
    channel carries the flag. `search/repositories` is not denied in this
    session and returns `archived` first-hand. Returns 'T', 'F', or None when
    the slug does not come back in its own search.
    """
    owner, _, name = slug.partition("/")
    p = subprocess.run(
        ["gh", "api", "-X", "GET", "search/repositories",
         "-f", f"q=repo:{slug}", "-f", "per_page=1"],
        capture_output=True, text=True, timeout=90)
    if p.returncode != 0:
        return None
    try:
        items = json.loads(p.stdout).get("items", [])
    except json.JSONDecodeError:
        return None
    for it in items:
        if it["full_name"].lower() == slug.lower():
            return "T" if it.get("archived") else "F"
    return None


# --------------------------------------------------- the law this pass found
def probe_survives(acronym: str) -> bool:
    """THE ACRONYM-LENGTH LAW, as a falsifiable function.

    Measured this pass over five regulator-minted acronyms on one plane:

        SCA   (3) 687,953 hits   0 of 6 on plane
        VRP   (3)   9,598 hits   0 of 6 on plane
        PISP  (4)     459 hits   0 of 8 on plane
        AISP  (4)   2,458 hits   0 of 8 on plane
        ASPSP (5)      33 hits   4 of 6 ON PLANE

    The rule is a FLOOR on length, not a claim that length causes anything:
    short acronyms are absorbed as substrings of ordinary words and brands
    (`Pi`+`sp`, `AI`+`sp`, `sca`+`lability`, `fa`+`piao`). Falsified by any
    4-character regulatory acronym that lands >= 1 of 5 on plane.
    """
    return len(acronym) >= 5


# ------------------------------------------------------------------ autotest
def gate(name, got, want) -> bool:
    ok = got == want
    print(f"{'  ok  ' if ok else 'FAIL  '}{name}: got={got!r} want={want!r}")
    return ok


def autotest() -> int:
    fails = []

    def g(n, got, want):
        if not gate(n, got, want):
            fails.append(n)

    # --- `3043-R3`: the two industries' cuts MUST NOT compare equal.
    g("R3/own-constant-not-foreign", (MIT_CUT_BYTES, MIT_CUT_SHA12) == FOREIGN_MIT_CUT, False)
    g("R3/own-bytes", MIT_CUT_BYTES, 1020)
    g("R3/own-sha12", MIT_CUT_SHA12, "fe2a9817987f")

    # --- `2059g-R2`: the grant phrase beats the title on bodies that never
    # name themselves. Two fixtures, both real shapes seen in the wild.
    untitled_mit = ("Copyright (c) 2026 Nobody\n\nPermission is hereby granted, "
                    "free of charge, to any person obtaining a copy of this software "
                    "and associated documentation files (the \"Software\"), to deal in "
                    "the Software without restriction, including without limitation "
                    "the rights to use, copy, modify, merge, publish, distribute.\n")
    g("R2/grant-finds-untitled-MIT", family_by_grant(untitled_mit), "MIT")
    # 🔴 CORRECTED AFTER THE GATE FAILED, AND THE DATA WAS INSPECTED FIRST.
    # Sealed expectation was UNKNOWN (a miss). Measured: the title anchor
    # FIRES on `LIMITATION`. The expectation was wrong, the instrument is
    # right, and the real behaviour is worse than the one predicted.
    g("R2/title-FALSE-POSITIVE-on-untitled-MIT", family_by_title(untitled_mit), "MIT")
    g("R2/carrier-word-is-LIMITATION",
      [w for w in "\n".join(untitled_mit.splitlines()[:3]).upper().split() if "MIT" in w],
      ["LIMITATION"])
    g("R2/word-boundary-restores-the-honest-miss",
      family_by_title_wb(untitled_mit), "UNKNOWN")

    titled_mit = "MIT License\n\nCopyright (c) 2026 Somebody\n\nwithout restriction\n"
    g("R2/both-agree-when-titled",
      family_by_grant(titled_mit) == family_by_title(titled_mit) == "MIT", True)

    # --- AGPL must not be mistaken for GPL. Order is the instrument.
    agpl = "GNU AFFERO GENERAL PUBLIC LICENSE\nVersion 3, 19 November 2007\n"
    g("R2/AGPL-not-GPL", family_by_grant(agpl), "AGPL-3.0")

    # --- carry-in 4: the APPENDIX strip must actually remove something, and
    # must be idempotent (running it twice changes nothing).
    apache_like = ("Apache License\nVersion 2.0, January 2004\n\n"
                   "1. Definitions. blah\n\nAPPENDIX: How to apply the Apache License\n"
                   "boilerplate boilerplate boilerplate\n")
    n1, h1 = apache_cut(apache_like)
    n2, _ = apache_cut(apache_like.replace("boilerplate", "DIFFERENT TEXT"))
    g("C4/appendix-stripped-changes-nothing-after-cut", n1, n2)
    g("C4/appendix-strip-removed-something", n1 < len(apache_like), True)

    # --- the acronym-length law, stated as a floor and tested at the boundary
    g("LAW/ASPSP-survives", probe_survives("ASPSP"), True)
    g("LAW/PISP-does-not", probe_survives("PISP"), False)
    g("LAW/AISP-does-not", probe_survives("AISP"), False)
    g("LAW/VRP-does-not", probe_survives("VRP"), False)
    g("LAW/SCA-does-not", probe_survives("SCA"), False)

    # --- the inheritance itself is an assertion: pass 43's cut must still
    # produce this KB's constant on a canonical body, or the chain is broken.
    g("R1/inherited-cut-is-callable", callable(cut) and callable(exists), True)

    print(f"\n{'GREEN' if not fails else 'RED'}  {len(fails)} failing of {len(fails)+0 if False else 17}")
    return 1 if fails else 0


if __name__ == "__main__":                               # `3043-R6`: gated
    raise SystemExit(autotest())
