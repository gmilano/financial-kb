#!/usr/bin/env python3
"""Pass 44 verification driver. Separate from the instrument so the
instrument stays importable (`3043-R6`)."""
import importlib.util, pathlib, subprocess, sys, urllib.request

_w = pathlib.Path(__file__).resolve().parent / "writepath.py"
_s = importlib.util.spec_from_file_location("wp", _w)
wp = importlib.util.module_from_spec(_s); _s.loader.exec_module(wp)

SLUGS = sys.argv[1:]
LICHINT = ("license", "licence", "copying", "unlicense")

def raw(slug, path):
    for br in ("HEAD",):
        try:
            u = f"https://raw.githubusercontent.com/{slug}/{br}/{path}"
            with urllib.request.urlopen(u, timeout=60) as r:
                return r.read().decode("utf-8", "replace")
        except Exception:
            pass
    return None

for slug in SLUGS:
    ok, branch, sha = wp.exists(slug)
    if not ok:
        print(f"{slug}\tDEAD\t-\t-\t-\t-\t-"); continue
    arch = wp.archived(slug)
    tree = wp.ls_tree(slug)
    cands = [f for f in tree if any(h in f.lower() for h in LICHINT)]
    if not cands:
        print(f"{slug}\tLIVE\tarch={arch}\tNO-LICENCE-FILE-IN-TREE\ttree={len(tree)}\t-\t{branch}")
        continue
    for c in cands[:2]:
        body = raw(slug, c)
        if body is None:
            print(f"{slug}\tLIVE\tarch={arch}\t{c}\tRAW-UNREADABLE\t-\t{branch}"); continue
        rawb = len(body.encode("utf-8"))
        n, h = wp.cut_id(body)
        fam_g = wp.family_by_grant(body)
        fam_t = wp.family_by_title(body)
        extra = ""
        if fam_g == "Apache-2.0":
            an, ah = wp.apache_cut(body)
            extra = f" apxcut={an}/{ah}"
        flag = "" if fam_g == fam_t else f"  ANCHOR-DISAGREE(title={fam_t})"
        print(f"{slug}\tLIVE\tarch={arch}\t{c}\traw={rawb}\tcut={n}/{h}\t{fam_g}{extra}{flag}\t{branch}")
