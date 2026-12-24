#!/usr/bin/env python3
"""Title-anchored licence cut, v5.

Defect history this supersedes:
  v1 (pass 47)  body keyword ladder -> returned LGPL for a plain GPL-3.0 file,
                because the three GNU licences NAME EACH OTHER. No grep order
                over the body is safe.
  v3/v4         title-anchored, but returned a single verdict for a DEP-5
                multi-licence manifest (`legal` p50, ceph/ceph: 29 licences).
  v5 (here)     anchors on the TITLE REGION ONLY (first 40 non-empty lines),
                and can return MULTI:<n> or NONE. A single verdict is refused
                where the bytes do not support one.

Reads from stdin. Never guesses: UNKNOWN is a legitimate answer.
"""
import sys, re, hashlib

TITLES = [
    (r'\bApache License\b.*\n?.*Version 2\.0', 'Apache-2.0'),
    (r'\bMIT License\b',                        'MIT'),
    (r'\bGNU AFFERO GENERAL PUBLIC LICENSE\b',  'AGPL-3.0'),
    (r'\bGNU LESSER GENERAL PUBLIC LICENSE\b',  'LGPL'),
    (r'\bGNU GENERAL PUBLIC LICENSE\b',         'GPL'),
    (r'\bMozilla Public License\b',             'MPL-2.0'),
    (r'\bBusiness Source License\b',            'BUSL-1.1'),
    (r'\bThe Clear BSD License\b',              'BSD-3-Clear'),
    (r'\bBSD\b',                                'BSD'),
    (r'\bISC License\b',                        'ISC'),
    (r'\bThe Unlicense\b|\bUnlicense\b',        'Unlicense'),
    (r'\bCreative Commons\b',                   'CC'),
    (r'\bEclipse Public License\b',             'EPL'),
]

def classify(raw: bytes):
    text = raw.decode('utf-8', 'replace')
    n = len(raw)
    sha = hashlib.sha256(raw).hexdigest()[:12]

    # DEP-5 / multi-licence manifest: count declared grants before anything else.
    dep5 = re.findall(r'^License:\s*(\S+)', text, re.M)
    if len(dep5) >= 3:
        return f'MULTI-DEP5:{len(dep5)}', n, sha, 'DEP-5 manifest; a single verdict would be a lie'

    # v5.2 — the PROSE PER-DIRECTORY LICENCE MAP.
    # v5.1 returned a flat "MIT" for intuitem/ciso-assistant-community, whose
    # LICENSE.md scopes AGPLv3, a COMMERCIAL licence and MIT to different
    # directories. It is not DEP-5, so the branch above never fired, and the
    # ladder simply reported whichever name it reached first. A repo like this
    # has no single licence, and the proprietary subtree is the whole risk.
    scoping = re.search(r'files within the|directory are released under|'
                        r'variously licensed|outside the top-level', text, re.I)
    families = set()
    for pat, name in TITLES:
        if re.search(pat, text, re.I):
            families.add(name.split('-')[0])
    commercial = re.search(r'Commercial (Software )?License|proprietary', text, re.I)
    if scoping and (len(families) >= 2 or commercial):
        tag = 'MULTI-PROSE:' + str(max(len(families), 2))
        note = 'per-directory licence map; NO single verdict exists'
        if commercial:
            note += ' — and one subtree is COMMERCIAL/PROPRIETARY: not usable wholesale'
        return tag, n, sha, note

    lines = [l for l in text.splitlines() if l.strip()][:40]
    head = '\n'.join(lines)

    hits = []
    for pat, name in TITLES:
        if re.search(pat, head, re.I):
            hits.append(name)
    if not hits:
        if n < 200:
            return 'UNKNOWN', n, sha, 'too short to carry a grant; likely a pointer'
        # v5.3 — the TITLELESS GRANT, behind a copyright ROSTER.
        # lballabio/QuantLib ships 9,081 B whose first 205 non-empty lines are
        # copyright holders; the grant is at the END and never states a title.
        # Title-anchoring stays the primary rule (pass 47 proved a body keyword
        # ladder is unsafe), but a file with NO title needs clause structure.
        # The verdict is labelled with its evidence tier so a reader can tell
        # a title-read from a structure-read.
        bsd3 = (re.search(r'Redistribution and use in source and binary forms', text, re.I)
                and re.search(r'Neither the name', text, re.I)
                and re.search(r'AS IS', text))
        bsd2 = (re.search(r'Redistribution and use in source and binary forms', text, re.I)
                and re.search(r'AS IS', text))
        if bsd3:
            return 'BSD-3-Clause', n, sha, 'TIER=structure (titleless grant behind a copyright roster; no title anywhere in the file)'
        if bsd2:
            return 'BSD-2-Clause', n, sha, 'TIER=structure (titleless grant; no title anywhere in the file)'
        return 'UNKNOWN', n, sha, 'no licence title and no recognised clause structure'

    verdict = hits[0]
    # GPL family: the VERSION lives on the title's following line, not in the body.
    if verdict in ('GPL', 'LGPL', 'AGPL-3.0'):
        # The date after the version takes several forms: "June 1991",
        # "29 June 2007", "19 November 2007". Anchor on the version digit and
        # accept any date tail. v5.1 — v5 returned a bare "LGPL" for LGPL-3.0.
        m = re.search(r'Version\s+([123])(?:\.\d)?,\s*[0-9A-Za-z ]*?(\d{4})', head)
        if m:
            verdict = f'{verdict.replace("-3.0","")}-{m.group(1)}.0'
    note = ''
    if verdict == 'Apache-2.0' and n < 5000:
        note = f'SUPPRESSED: {n} B is too short for the Apache grant (11,357 B) — likely the APPLICATION NOTICE, not the licence'
        verdict = 'Apache-NOTICE-only'
    return verdict, n, sha, note

if __name__ == '__main__':
    raw = sys.stdin.buffer.read()
    v, n, s, note = classify(raw)
    print(f'{v}\t{n}\t{s}\t{note}')
