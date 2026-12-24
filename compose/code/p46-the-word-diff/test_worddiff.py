#!/usr/bin/env python3
"""
Adversarial test for the p46 word-diff gate.

Method commitment 8 of the pass-46 envelope: fabricate defects against a
throwaway copy and prove each gate control catches one. A gate that has never
caught a planted defect is not a gate.

Run offline: python3 -I test_worddiff.py
"""
import os
import sys

# python3 -I strips the script's own directory from sys.path, so put it back
# explicitly: the documented invocation in the docstring above must actually work.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import worddiff as wd

# A stand-in for the reference form. The real reference is the Apache-2.0 text
# reproduced byte-identically by a2a-x402, a-comm-evidence-protocol, syft and
# OpenLineage (sha256-12 c71d239df917); the gate's logic is text-length-agnostic,
# so the test uses a compact surrogate plus the real clause 4(d) wording.
REFERENCE = (
    b"                                 Apache License\n"
    b"                           Version 2.0, January 2004\n"
    b"\n"
    b"   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION\n"
    b"\n"
    b"   1. Definitions.\n"
    b"\n"
    b'      "Contribution" shall mean any work of authorship that is intentionally\n'
    b"      submitted to Licensor for inclusion in the Work by the copyright owner\n"
    b"      or by an individual or Legal Entity authorized to submit on behalf of\n"
    b"      the copyright owner.\n"
    b"\n"
    b"   4. Redistribution.\n"
    b"\n"
    b"      (d) If the Work includes a NOTICE text file as part of its\n"
    b"          distribution, then any Derivative Works that You distribute must\n"
    b"          include a readable copy of the attribution notices contained\n"
    b"          within such NOTICE file, excluding those notices that do not\n"
    b"          pertain to any part of the Derivative Works.\n"
    b"\n"
    b"   END OF TERMS AND CONDITIONS\n"
    b"\n"
    b"   APPENDIX: How to apply the Apache License to your work.\n"
    b"\n"
    b"      Copyright [yyyy] [name of copyright owner]\n"
)

# The real Apache-2.0 is ~11.3 kB; the surrogate above is under 1 kB, and
# collapsing its whitespace drops it below MIN_GRANT_BYTES. That is a true
# property of the ladder v3 floor (it is checked on raw bytes, BEFORE
# classification, so a suppressed file is never mis-judged -- only unjudged),
# but it makes the reflow control test the floor instead of the reflow. Pad the
# body with real licence prose to a realistic length so the control tests what
# it is for. Recorded in agents/trending.md: this test FAILED on its first run
# and the failure was this line's absence.
_PAD = (b"      7. Disclaimer of Warranty. Unless required by applicable law or\n"
        b"         agreed to in writing, Licensor provides the Work on an AS IS\n"
        b"         BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either\n"
        b"         express or implied, including, without limitation, any\n"
        b"         warranties or conditions of TITLE, NON-INFRINGEMENT,\n"
        b"         MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE.\n") * 3
REFERENCE = REFERENCE.replace(b"   END OF TERMS AND CONDITIONS",
                              _PAD + b"\n   END OF TERMS AND CONDITIONS")

FAILURES = []


def check(label, got, want):
    ok = got == want
    print("  %-7s %-52s got=%s want=%s" % ("PASS" if ok else "FAIL", label, got, want))
    if not ok:
        FAILURES.append(label)


def main():
    print("ADVERSARIAL TESTS — p46 word-diff gate\n")

    print("control 1 — the reference against itself must be IDENTICAL")
    v, _, _ = wd.classify(REFERENCE, REFERENCE)
    check("identical bytes", v, "IDENTICAL")

    print("\ncontrol 2 — POSITIVE CONTROL: reflow every line, change no word")
    reflowed = b" ".join(REFERENCE.split()) + b"\n"
    v, detail, diffs = wd.classify(reflowed, REFERENCE)
    check("whitespace-only change is REFLOWED", v, "REFLOWED")
    check("reflow reports zero word diffs", len(diffs), 0)

    print("\nplanted defect 1 — attestix's REAL 4(d) departure: 'those' -> 'any'")
    d1 = REFERENCE.replace(b"excluding those notices", b"excluding any notices")
    v, detail, diffs = wd.classify(d1, REFERENCE)
    check("single word inside 4(d) is caught", v, "REWORDED")
    check("exactly one departure reported", len(diffs), 1)
    if diffs:
        check("the changed word is named", diffs[0]["candidate"], "any")

    print("\nplanted defect 2 — attestix's REAL clause-1 departure: 'the Licensor'")
    d2 = REFERENCE.replace(b"submitted to Licensor", b"submitted to the Licensor")
    v, _, diffs = wd.classify(d2, REFERENCE)
    check("inserted word is caught", v, "REWORDED")

    print("\nplanted defect 3 — appendix FILLED IN must NOT be flagged (pass 45's rule)")
    d3 = REFERENCE.replace(b"Copyright [yyyy] [name of copyright owner]",
                           b"Copyright 2026 VIBETENSOR PRIVATE LIMITED")
    v, detail, diffs = wd.classify(d3, REFERENCE)
    check("filled appendix alone is REFLOWED, not REWORDED", v, "REFLOWED")

    print("\nplanted defect 4 — appendix filled in AND a body word changed")
    d4 = d3.replace(b"excluding those notices", b"excluding any notices")
    v, _, diffs = wd.classify(d4, REFERENCE)
    check("body change is still caught behind a filled appendix", v, "REWORDED")
    check("and only the body change is reported", len(diffs), 1)

    print("\nplanted defect 5 — the ladder v3 floor: a 756 B pointer file")
    pointer = b"# LICENSE\n\nSee NOTICE.md.\n" + b"x" * 700
    v, detail, _ = wd.classify(pointer, REFERENCE)
    check("sub-900 B file is SUPPRESSED, never judged", v, "SUPPRESSED")

    print("\nplanted defect 6 — a 1,542 B MIT with a carve-out is NOT silently passed")
    carve = (b"MIT License\n\nThis MIT license applies ONLY to the authored parts "
             b"of this package. It does NOT apply to anything under vendored/.\n\n"
             + b"Permission is hereby granted, free of charge, " * 20)
    v, _, _ = wd.classify(carve, REFERENCE)
    check("a different licence family is REWORDED (never REFLOWED)", v, "REWORDED")

    print()
    if FAILURES:
        print("RESULT: %d FAILURE(S): %s" % (len(FAILURES), ", ".join(FAILURES)))
        return 1
    print("RESULT: all controls green, all 6 planted defects caught.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
