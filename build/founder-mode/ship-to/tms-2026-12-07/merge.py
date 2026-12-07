#!/usr/bin/env python3
"""Merge worker A (library) and worker B (design) drafts into FINAL-DRAFTS.json; attach design pictures to A's cases by PRD code
(PICTURE-MAP.json), preferring "after" pictures, at most 3 per case."""
import json, re, os
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.dirname(H)
L = lambda f: (lambda d: d if isinstance(d, list) else d.get("cases") or d.get("drafts"))(json.load(open(f"{S}/{f}")))
A, B = L("DRAFTS-LIBRARY-2026-12-07.json"), L("DRAFTS-DESIGN-2026-12-07.json")
PM = json.load(open(f"{S}/design-2026-12-07/PICTURE-MAP.json"))["map"]
for c in A:
    if c.get("pictures"): continue
    codes = re.findall(r"\bS\d+-[A-Z]+\d+[a-z]?\b", c.get("refs") or "")
    pics = []
    for k in codes:
        for p in (PM.get(k) or {}).get("pictures", []):
            if p not in pics: pics.append(p)
    order = {p: i for i, p in enumerate(pics)}; pics.sort(key=lambda p: ("before" in os.path.basename(p), order[p]))
    c["pictures"] = pics[:3]
D = A + B
def fix(x): return x.replace(" > ", " → ").replace("&<'>\"", "&'\"#").replace("<", "").replace(">", "")
for c in D:
    c["title"] = fix(c["title"]); c["preconditions"] = [fix(p) for p in c["preconditions"]]; c["steps"] = [fix(p) for p in c["steps"]]
    for b in c["expected"]: b["results"] = [fix(r) for r in b["results"]]
for c in D:
    if c["key"] == "ST-S6-23": c["title"] = "If the suggestions cannot load, Name works as a plain text field"
keys = [c["key"] for c in D]; assert len(keys) == len(set(keys)), "duplicate keys"
json.dump(D, open(f"{H}/FINAL-DRAFTS.json", "w"), indent=1, ensure_ascii=False)
print(len(A), len(B), len(D), "with pictures:", sum(1 for c in D if c["pictures"]), "held:", sum(1 for c in D if c.get("held")), "no_manual:", sum(1 for c in D if c.get("no_manual")))
