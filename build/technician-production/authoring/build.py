#!/usr/bin/env python3
"""Build and check every Technician Production case.   python3 build.py   (exit 1 on any PROBLEM line)
Loads every authoring/cases_*.py, runs wsr_lib.check on each case, checks that every PRD requirement code, named item and §8 message is
covered by a case or listed in NOT_TESTABLE with its reason, that every §8 message is used word for word ([bracketed] words free) in a
step or result, and that every case's tester text passes the readiness and Rule 141 gates. Writes FINAL-DRAFTS.json and proposals.json."""
import sys as _s
if "--old" not in _s.argv: _s.exit("REFUSED: since 25 Dec 2026 authoring/FINAL-DRAFTS.json is the library itself (it follows TMS; changes go through source-check-*/changes.py). "
                                   "This script would overwrite it with the 14 Dec wording from cases_*.py.")
import sys, os, json, re, glob, importlib, subprocess
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import tp_lib as L
L.load_design_text()
ORDER = [f"cases_s{i}" for i in range(1, 12)] + ["cases_inv", "cases_design"]
MODS = sorted(os.path.basename(f)[:-3] for f in glob.glob(f"{D}/cases_*.py"))
for m in [m for m in ORDER if m in MODS] + [m for m in MODS if m not in ORDER]: importlib.import_module(m)
SEC = json.load(open(f"{D}/sections.json"))
probs = [p for c in L.CASES for p in L.check(c)]
titles = Counter(c["title"] for c in L.CASES)
probs += [f"duplicate title {t!r}" for t, n in titles.items() if n > 1]
for c in L.CASES:
    if c["sec"] not in SEC: probs.append(f"{c['key']}: section {c['sec']} unknown")
used = Counter(x for c in L.CASES for x in c["codes"])
items = set(L.CODE) | set(L.NAMED) | set(L.MSGS)
for k in sorted(items - set(used) - set(L.NOT_TESTABLE)): probs.append(f"PRD item {k} covered by no case and not listed as not testable")
for k in sorted(set(L.NOT_TESTABLE) & set(used)): probs.append(f"PRD item {k} listed as not testable but a case uses it")
tester_all = " \n ".join(" ".join(c["steps"] + [b for r in c["res"] for b in r]) for c in L.CASES)
for mid, (trig, msg, beh) in L.MSGS.items():
    if mid in L.NOT_TESTABLE: continue
    for q in re.findall(r'"([^"]+)"|“([^”]+)”', msg):
        q = q[0] or q[1]
        if q.startswith(" ") or q.startswith("[Name]") and len(q) < 9: continue
        rx = re.sub(r"\\\[[^\]]*\\\]", ".+?", re.escape(q).replace("\\ ", " "))
        rx = rx.replace("N", r"\d+") if q.startswith("Range: N") else rx
        if not re.search(rx, tester_all): probs.append(f"{mid}: message not used word for word in any step or result: {q!r}")
drafts, props = [], {}
for c in L.CASES:
    d = L.draft(c, SEC[c["sec"]]); drafts.append(d)
    r = L.render(d)
    props[c["key"]] = {"fields": {"title": r["title"], "custom_preconds": r["preconditions"], "custom_steps": r["steps"],
                                  "custom_expected": r["expected"], "refs": r["refs"]}}
json.dump(drafts, open(f"{D}/FINAL-DRAFTS.json", "w"), indent=1, ensure_ascii=False)
json.dump(props, open(f"{D}/proposals.json", "w"), indent=1, ensure_ascii=False)
for p in probs: print("PROBLEM", p)
print(f"cases {len(L.CASES)} | by section {dict(Counter(c['sec'] for c in L.CASES))} | held {sum(c['held'] for c in L.CASES)} | "
      f"PRD items {len(items)} covered {len(items & set(used))} not testable {len(L.NOT_TESTABLE)} | problems {len(probs)}")
sys.exit(1 if probs else 0)
