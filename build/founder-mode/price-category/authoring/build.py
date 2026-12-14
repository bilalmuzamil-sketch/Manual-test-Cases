#!/usr/bin/env python3
"""Build and check every Fixed Rules case.   python3 build.py   (exit 1 on any PROBLEM line)
Runs pc_lib.check on each case and checks that every Story 3 code and named PRD item is covered by a case, listed in NOT_TESTABLE with its
reason, or parked (Stories 1-2, moved to Tiered Pricing). Writes FINAL-DRAFTS.json and proposals.json."""
import sys, os, json, glob, importlib
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import pc_lib as L
L.load_design_text()
for m in ["cases_s3", "cases_design"]: importlib.import_module(m)
SEC = json.load(open(f"{D}/sections.json"))
probs = [p for c in L.CASES for p in L.check(c)]
probs += [f"duplicate title {t!r}" for t, n in Counter(c["title"] for c in L.CASES).items() if n > 1]
for c in L.CASES:
    if c["sec"] not in SEC: probs.append(f"{c['key']}: section {c['sec']} unknown")
used = Counter(x for c in L.CASES for x in c["codes"])
items = (set(L.CODE) - set(L.PARKED)) | set(L.NAMED)
for k in sorted(items - set(used) - set(L.NOT_TESTABLE)): probs.append(f"PRD item {k} covered by no case and not listed as not testable")
for k in sorted(set(L.NOT_TESTABLE) & set(used)): probs.append(f"PRD item {k} listed as not testable but a case uses it")
cids = [c["cid"] for c in L.CASES if c["cid"]]
if len(cids) != 13 or len(set(cids)) != 13: probs.append(f"expected the 13 existing Fixed Rules C-ids once each, got {sorted(cids)}")
drafts, props = [], {}
for c in L.CASES:
    d = L.draft(c, SEC[c["sec"]]); drafts.append(d)
    r = L.render(d)
    props[c["key"]] = {"cid": c["cid"], "fields": {"title": r["title"], "custom_preconds": r["preconditions"], "custom_steps": r["steps"],
                                                   "custom_expected": r["expected"], "refs": r["refs"]}}
json.dump(drafts, open(f"{D}/FINAL-DRAFTS.json", "w"), indent=1, ensure_ascii=False)
json.dump(props, open(f"{D}/proposals.json", "w"), indent=1, ensure_ascii=False)
for p in probs: print("PROBLEM", p)
print(f"cases {len(L.CASES)} (update {len(cids)}, new {len(L.CASES) - len(cids)}) | by section {dict(Counter(c['sec'] for c in L.CASES))} | "
      f"held {sum(c['held'] for c in L.CASES)} | Story 3 + named items {len(items)} covered {len(items & set(used))} not testable "
      f"{len(L.NOT_TESTABLE)} parked codes {len(L.PARKED)} | problems {len(probs)}")
sys.exit(1 if probs else 0)
