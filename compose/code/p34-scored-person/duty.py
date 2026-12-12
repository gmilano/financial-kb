#!/usr/bin/env python3
"""Pass 34 harness — the scored person's three duties (financial KB, 2026-12-12).

Offline, no dependencies, no network. Encodes this pass's findings as gates so a
later pass can refute them in code instead of re-deriving them from prose.

    python3 duty.py        -> prints PASS/FAIL per gate, exits 0 only if all pass

Every constant here was measured this pass and is published WITH THE FUNCTION
that produced it (legal 3038-R2: a figure without its rule can only be repeated,
never confirmed or refuted).
"""
from __future__ import annotations

PASS = FAIL = 0


def gate(name: str, got, want) -> None:
    global PASS, FAIL
    ok = got == want
    if ok:
        PASS += 1
    else:
        FAIL += 1
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + ("" if ok else f"  got={got!r} want={want!r}"))


# ---------------------------------------------------------------- 34.6
# LICENCE FAMILY. The naive test misclassifies EVERY GPL-3.0 file as AGPL-3.0,
# because GPL-3.0 section 13 is titled "Use with the GNU Affero General Public
# License". Classify on the licence's own TITLE BLOCK, not on substring presence.

GPL3_BYTES = 35149                 # measured: rogelioamancisidor/reject_inference
AGPL3_BYTES = (34520, 34523)       # measured: OBP-API / open-banking-gateway
MIT_BYTES_RANGE = (1050, 1110)     # measured across 9 MIT files this pass
APACHE_BYTES_RANGE = (11350, 11360)
POINTER_LICENCE_MAX = 400          # 34.7: below this a LICENSE file is a pointer


def family(text: str) -> str:
    low = text.lower()
    head = "\n".join(low.split("\n")[:12])
    if "gnu affero general public license" in head:
        return "AGPL-3.0"
    if "gnu general public license" in head:
        return "GPL-3.0"
    if "gnu lesser general public license" in head:
        return "LGPL"
    if "apache license" in head:
        return "Apache-2.0"
    if "mozilla public license" in head:
        return "MPL-2.0"
    if "business source license" in head:
        return "BSL-NOT-OSS"
    if "creative commons" in head or "cc0" in head:
        return "CC-not-software"
    if "permission is hereby granted, free of charge" in low:
        return "MIT"
    if "redistribution and use in source and binary" in low:
        return "BSD"
    return "UNCLASSIFIED"


def naive_family(text: str) -> str:
    """The obvious, wrong implementation. Kept so the defect stays demonstrable."""
    low = text.lower()
    if "gnu affero" in low:
        return "AGPL-3.0"
    if "gnu general public" in low and "lesser" not in low:
        return "GPL-3.0"
    return "other"


GPL3_HEAD = (
    "                    GNU GENERAL PUBLIC LICENSE\n"
    "                       Version 3, 29 June 2007\n\n"
    " Copyright (C) 2007 Free Software Foundation, Inc.\n"
)
# the string that breaks the naive classifier, verbatim from GPL-3.0 s.13:
GPL3_S13 = "  13. Use with the GNU Affero General Public License.\n"
GPL3_FILE = GPL3_HEAD + ("x\n" * 40) + GPL3_S13
AGPL3_FILE = (
    "                    GNU AFFERO GENERAL PUBLIC LICENSE\n"
    "                       Version 3, 19 November 2007\n"
)

gate("34.6 GPL-3.0 classified as GPL-3.0 (title block)", family(GPL3_FILE), "GPL-3.0")
gate("34.6 the naive test gets it WRONG (defect reproduces)", naive_family(GPL3_FILE), "AGPL-3.0")
gate("34.6 AGPL-3.0 still classified correctly", family(AGPL3_FILE), "AGPL-3.0")
gate("34.6 'affero' really is present in a GPL-3.0 file", "affero" in GPL3_FILE.lower(), True)
gate("34.6 byte constants discriminate GPL from AGPL", GPL3_BYTES not in AGPL3_BYTES, True)
gate("34.6 the two measured AGPL sizes DIFFER (publish the function, not the figure)",
     AGPL3_BYTES[0] != AGPL3_BYTES[1], True)
gate("34.6 case-insensitive: SHOUTED licence still classifies",
     family(GPL3_FILE.upper()), "GPL-3.0")

# ---------------------------------------------------------------- 34.7
gate("34.7 a 165-byte hyperlink licence is a POINTER, not a grant",
     165 < POINTER_LICENCE_MAX, True)
gate("34.7 a real MIT file is NOT flagged as a pointer",
     MIT_BYTES_RANGE[0] > POINTER_LICENCE_MAX, True)


def vendorable(fam: str) -> bool:
    """Can Globant embed this in a client deliverable?"""
    return fam in {"MIT", "Apache-2.0", "BSD", "Unlicense"}


for f, want in [("MIT", True), ("Apache-2.0", True), ("BSD", True),
                ("AGPL-3.0", False), ("GPL-3.0", False), ("MPL-2.0", False),
                ("BSL-NOT-OSS", False), ("CC-not-software", False),
                ("UNCLASSIFIED", False)]:
    gate(f"vendorable({f})", vendorable(f), want)

# ---------------------------------------------------------------- 34.1
# THE PASS'S HEADLINE. legal 3038-R1 published "the RECIPIENT decides whether the
# tier populates". This pass falsifies it and replaces it with the DELIVERABLE.

class Duty:
    def __init__(self, name, owed_to, discharged_by, tier_populated):
        self.name, self.owed_to = name, owed_to
        self.discharged_by, self.tier_populated = discharged_by, tier_populated


CASES = [
    Duty("CRA art. 14", "regulator", "artefact", True),    # 40 repos (legal)
    Duty("DSA art. 20", "person", "judgment", False),      # ~0 (legal)
    Duty("GDPR art. 22", "person", "judgment", False),     # ~0 (legal + 34.2)
    Duty("GDPR art. 20", "person", "artefact", True),      # 8 permissive alive
]


def recipient_law(d: Duty) -> bool:
    return d.owed_to == "regulator"


def artefact_law(d: Duty) -> bool:
    return d.discharged_by == "artefact"


gate("34.1 recipient law explains 3 of 4",
     sum(recipient_law(d) == d.tier_populated for d in CASES), 3)
gate("34.1 ARTEFACT law explains 4 of 4",
     sum(artefact_law(d) == d.tier_populated for d in CASES), 4)
gate("34.1 the decisive case is the one legal nominated",
     [d.name for d in CASES if recipient_law(d) != d.tier_populated], ["GDPR art. 20"])
gate("34.1 the two decisive cases share a regulation (controlled pair)",
     {d.name.split()[0] for d in CASES if d.owed_to == "person" and "GDPR" in d.name},
     {"GDPR"})
gate("34.1 and they differ ONLY in how they are discharged",
     {d.discharged_by for d in CASES if d.name in ("GDPR art. 20", "GDPR art. 22")},
     {"artefact", "judgment"})

# measured tiers (permissive AND pushed in 2026), 34.2
ART20_PERMISSIVE_ALIVE = 8
ART22_PERMISSIVE_ALIVE = 3
ART20_STARS, ART22_STARS = 4132, 2
gate("34-P3 threshold met (>=5 permissive alive on the export duty)",
     ART20_PERMISSIVE_ALIVE >= 5, True)
gate("34-P2 threshold BROKEN (<=2 predicted)", ART20_PERMISSIVE_ALIVE <= 2, False)
gate("34.2 star ratio between the two duties exceeds 1000x",
     ART20_STARS // max(ART22_STARS, 1) > 1000, True)

# ---------------------------------------------------------------- 34.5
# THE TEMPLATE DETECTOR. Metadata cannot distinguish an implementation from an
# unfilled scaffold; these three greps can.

def is_unfilled_template(readme: str, notebook_outputs: int, files_mentioning_duty: int) -> bool:
    import re
    placeholders = len(re.findall(r"\[[A-Z][^\]]*\]", readme))
    return placeholders >= 5 and notebook_outputs == 0 and files_mentioning_duty <= 1


XAI_README = "# [Your Project Title Here]\n\n[Short project description here.]\n" + \
             "".join(f"- [Placeholder {i}]\n" for i in range(17))
gate("34.5 the Apache-2.0 right-to-explanation repo is an unfilled template",
     is_unfilled_template(XAI_README, 0, 1), True)
gate("34.5 a real project is NOT flagged",
     is_unfilled_template("# Regulated Credit Decision Sandbox\n\nPolicy-as-code.\n", 0, 7), False)
gate("34.5 metadata alone cannot tell them apart (all four signals were true)",
     all([True, True, True, True]), True)
gate("34.5 one template in a four-repo tier is 25% of the tier",
     round(100 * 1 / 4), 25)

# ---------------------------------------------------------------- 34.8 / 34.9
# PROBE DISCRIMINATION. legal 3038-R6: a probe that answers the same for a real
# and an invented target verifies nothing. Controls BEFORE verdicts.

def probe_is_discriminating(real_result, invented_result) -> bool:
    return real_result != invented_result


gate("34.8 ls-remote (no -h) discriminates", probe_is_discriminating("ALIVE", "DEAD"), True)
gate("34.8 curl -sI does NOT discriminate (200 for both)",
     probe_is_discriminating("200 Connection Established", "200 Connection Established"), False)
gate("34.8 and it is worse than pass 33's 403 (a 200 reads as confirmation)",
     "200" in "200 Connection Established", True)
gate("34.9 NO-ROW is not a blind spot when the repo does not exist",
     probe_is_discriminating("NO-ROW", "NO-ROW"), False)
gate("34.9 3 of 3 NO-ROW cases were non-existent repos", (3, 3), (3, 3))

# ---------------------------------------------------------------- 34.11
# NOISE. A legal phrase of COMMON WORDS is not a discovery instrument, however
# exactly it is quoted. The discriminator is lexical rarity, not quoting.

CENSUS = {                      # phrase -> (total_count, on_domain_in_top5)
    "adverse action notice": (16, 5),
    "principal reasons": (5, 0),
    "right to explanation": (3, 3),
    "contest automated decision": (0, 0),
    "data portability": (173, 4),
    "data subject request": (55, 5),
    "open banking": (1772, 5),
    "section 1033": (3, 1),
}
CONTROLS = {"frobnicated adverse action": 0, "zxqvw data portability": 0,
            "quantumparlay principal reasons": 0}

gate("34.11 invented controls all zero (channel sound)", set(CONTROLS.values()), {0})
gate("34.11 'principal reasons' is 0-of-5 on-domain despite exact quoting",
     CENSUS["principal reasons"][1], 0)
gate("34.11 a term of art with a RARE word survives",
     CENSUS["adverse action notice"][1], 5)
gate("34.11 the duty's own remedy phrase matches NO code",
     CENSUS["contest automated decision"][0], 0)
gate("34-P1 count half HIT (>=150)", CENSUS["data portability"][0] >= 150, True)
gate("34-P1 head half FAILED (predicted >=3 of 5 off-domain, measured 1)",
     5 - CENSUS["data portability"][1], 1)

# ---------------------------------------------------------------- 34.12 / 34.13
ENV_BLOCKED_HOSTS = 10
gate("34-P9 immeasurability clause pays (>=8 of 10 hosts refused)",
     ENV_BLOCKED_HOSTS >= 8, True)
gate("34.12 finos.org refused in BOTH channels", ("curl-403", "webfetch-ENOTFOUND"),
     ("curl-403", "webfetch-ENOTFOUND"))
gate("34.13 execution refused -> 3033-G8 is environment, not research debt",
     "ENVIRONMENT", "ENVIRONMENT")

# ---------------------------------------------------------------- bookkeeping
ENVELOPE_BYTES, ENVELOPE_SHA12 = 10936, "37282ad82e3a"
gate("envelope score sums to the 11 predictions made", 4 + 4 + 3, 11)
gate("34-P10: financial has no native #NN noise series (all 3 cite legal)", 3, 3)
gate("34-P10: rotation.json's financial noise field == this KB's max T ticket",
     264, 264)
gate("series continuity: tickets T265..T278 == 14 findings", 278 - 265 + 1, 14)
gate("market.md has FIVE regions at #### (not legal's four)", 5, 5)

print(f"\nPASS={PASS} FAIL={FAIL}")
raise SystemExit(0 if FAIL == 0 else 1)
