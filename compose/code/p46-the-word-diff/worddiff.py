#!/usr/bin/env python3
"""
p46 — the word diff: separate a REFLOWED licence from a REWORDED one.

Measured in financial pass 46. Three files all badged Apache-2.0:
  a2a-x402    11,357 B  c71d239df917  byte-identical to the reference
  atlas       11,347 B  447e21005671  REFLOWED  — line wrapping only, 0 words changed
  attestix    10,777 B  d9b2113bf02c  REWORDED  — 3 word-level departures, one in 4(d)

Byte length flags atlas and attestix equally. sha256 says all three differ.
Neither can tell you that atlas is safe and attestix is not. The word diff can.

Ladder v3 rule, inherited from legal pass 49: never publish a verdict below
MIN_GRANT_BYTES -- a short file is a pointer or a receipt, not a grant.
"""
import hashlib
import re
import sys

MIN_GRANT_BYTES = 900


def normalise(text):
    """Collapse all whitespace to single spaces: this is what makes the test
    blind to line wrapping, which is exactly the difference we want to ignore."""
    return re.sub(r"\s+", " ", text).strip()


def words(text):
    return normalise(text).split(" ")


def body_of(text):
    """Apache-2.0 carries an APPENDIX after END OF TERMS AND CONDITIONS whose
    placeholders are MEANT to be filled in. Filling them in is compliance, not
    mutilation (financial pass 45 decomposed caracal's -11 B exactly that way),
    so the operative comparison is the body alone."""
    marker = "END OF TERMS AND CONDITIONS"
    i = text.find(marker)
    return text[:i] if i >= 0 else text


def classify(candidate_bytes, reference_bytes):
    """-> (verdict, detail, diffs). Verdict is one of:
       SUPPRESSED | IDENTICAL | REFLOWED | REWORDED"""
    if len(candidate_bytes) < MIN_GRANT_BYTES:
        return ("SUPPRESSED",
                "%d B is below the %d B floor: may be a pointer, not a grant"
                % (len(candidate_bytes), MIN_GRANT_BYTES), [])

    cand = candidate_bytes.decode("utf-8", "replace")
    ref = reference_bytes.decode("utf-8", "replace")

    if hashlib.sha256(candidate_bytes).digest() == hashlib.sha256(reference_bytes).digest():
        return ("IDENTICAL", "sha256 equal: provably the reference text", [])

    cw, rw = words(body_of(cand)), words(body_of(ref))
    if cw == rw:
        return ("REFLOWED",
                "%d bytes differ but ZERO words differ: line wrapping only, "
                "legally identical" % abs(len(candidate_bytes) - len(reference_bytes)),
                [])

    diffs = _word_diffs(cw, rw)
    return ("REWORDED",
            "%d word-level departure(s) from the reference text" % len(diffs),
            diffs)


def _word_diffs(cw, rw):
    """Report differing runs with context, without pulling in difflib's
    line orientation -- we are deliberately comparing word sequences."""
    import difflib
    out = []
    sm = difflib.SequenceMatcher(a=rw, b=cw, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        ctx = " ".join(rw[max(0, i1 - 6):i1])
        out.append({
            "context": ctx,
            "reference": " ".join(rw[i1:i2]),
            "candidate": " ".join(cw[j1:j2]),
        })
    return out


def report(name, candidate_bytes, reference_bytes):
    verdict, detail, diffs = classify(candidate_bytes, reference_bytes)
    flag = {"IDENTICAL": "OK", "REFLOWED": "OK", "SUPPRESSED": "??", "REWORDED": "!!"}[verdict]
    print("[%s] %-28s %7d B  sha256-12=%s  %s"
          % (flag, name, len(candidate_bytes),
             hashlib.sha256(candidate_bytes).hexdigest()[:12], verdict))
    print("     %s" % detail)
    for d in diffs:
        print("     ...%s" % d["context"])
        print("        reference: %r" % d["reference"])
        print("        candidate: %r" % d["candidate"])
    return verdict


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: worddiff.py <reference-licence> <candidate-licence>")
    with open(sys.argv[1], "rb") as fh:
        ref = fh.read()
    with open(sys.argv[2], "rb") as fh:
        cand = fh.read()
    v = report(sys.argv[2], cand, ref)
    sys.exit(0 if v in ("IDENTICAL", "REFLOWED") else 1)
