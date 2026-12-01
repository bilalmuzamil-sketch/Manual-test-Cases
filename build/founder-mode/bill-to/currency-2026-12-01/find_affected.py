#!/usr/bin/env python3
"""Bill To currency check, 1 Dec 2026 (QA lead: V1). For every library case: (1) quotes not word for word in PRD v21
(sources/CONFLUENCE-1003585538-read-2026-12-01.md, change log excluded); (2) codes whose rule changed or that a new rule extends;
(3) tester text using wording the PRD dropped; (4) design references to page 4/5 pictures that changed or were replaced.
python3 find_affected.py -> affected.json + summary"""
import sys, os, re, json, glob, importlib
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(H); D = f"{P}/authoring"
sys.path.insert(0, D); import bt_lib as L
for m in sorted(os.path.basename(f)[:-3] for f in glob.glob(f"{D}/cases_*.py")): importlib.import_module(m)
MD = open(f"{P}/sources/CONFLUENCE-1003585538-read-2026-12-01.md").read().split("## 9. Change Log")[0]
MD = re.sub(r"<(https?://[^>\s]+)>", r"\1", MD)
W = L.ws(L.md_to_text(MD)); RW = L.ws(re.sub(r"<[^>]+>", "", re.sub(r"\[([^\]]*)\]\((https?:[^)]*)\)", r"\1", MD).replace("*Basis:*", "Basis:")))
def in_new(t): w = L.ws(t); return w in W or w in RW
# rules changed or extended by v16-v21 (PRD change log 24-30 Nov + the 17/19 Nov Customer-block decision)
CHANGED = {"S2-R2", "S5-R6", "S5-R1", "S6-R1", "S6-N1", "S7-R1", "S7-R4", "S7-R5", "S7-R11", "S9-R2", "S10-R6", "S10-N1", "S10-R9",
           "S11-R1", "S11-R2", "S11-R3", "S11-R4", "S14-R6", "DEP-S15", "DEP-S16", "S17-R4", "S18-R2", "S19-R1", "S19-R5", "S19-R6", "S19-R7",
           "S19-R10", "KD-BAND", "KD-API", "KD-AH", "CORE-7", "INT-4", "INT-5", "EH-S1-1", "EH-S1-2", "EH-S1-3", "EH-S3-1", "EH-S3-2"}
OLD_WORDS = re.compile(r"Service For|SERVICE FOR|\bthe band\b|\bband\b|Over Credit|marked Billing|Remit payment to|\" · \"", re.I)
CHANGED_PICS = {"after-p4-batch", "after-p4-legacy-estimate-billed-to-other", "after-p4-legacy-invoice-billed-to-other",
                "after-p4-legacy-part-sale-no-vehicle", "after-p4-modern-estimate-billed-to-other", "after-p4-modern-invoice-billed-to-other",
                "after-p4-modern-part-sale-no-vehicle", "after-p5-aj-invoices", "after-p5-aj-rows-selected", "after-p5-phone-aj-invoices",
                "after-p5-valders-invoices-all"}
out = {}
for c in L.CASES:
    k = c["key"]; why = []
    for lab, t in L.quotes(c):
        if lab.startswith("Jira"): continue
        if not in_new(t): why.append(f"quote not in v21: {lab}")
    codes = set(L.codes_of(c))
    hit = sorted(x for x in codes if x in CHANGED or x.startswith("S8-") or x.startswith("S11-") or x.startswith("REL-"))
    if hit: why.append("codes " + ", ".join(hit))
    tester = " ".join([c["title"]] + c["pre"] + c["steps"] + [b for r in c["res"] for b in r] + [c.get("note") or ""])
    ow = sorted(set(m.group(0) for m in OLD_WORDS.finditer(tester)))
    if ow: why.append("tester text: " + ", ".join(ow))
    blob = json.dumps(L.design_for(c) or {}, ensure_ascii=False)
    pics = sorted(p for p in CHANGED_PICS if p in blob) + sorted(set(re.findall(r"bt-p[45]-\d\d-(?:before|after)-[a-z0-9-]+\.png", blob)))
    if pics or 'page 4' in blob or 'page "4' in blob or 'page 5' in blob or 'page "5' in blob:
        why.append("design refs p4/p5: " + ", ".join(sorted(set(pics)))[:200])
    if why: out[k] = {"title": c["title"], "held": bool(c["held"]), "sec": c["sec"], "why": why}
json.dump(out, open(f"{H}/affected.json", "w"), indent=1, ensure_ascii=False)
from collections import Counter
print(len(out), "of", len(L.CASES), "cases affected | by section:", dict(Counter(v["sec"] for v in out.values())))
print("quote not in v21:", sum(any(w.startswith("quote") for w in v["why"]) for v in out.values()),
      "| tester words:", sum(any(w.startswith("tester") for w in v["why"]) for v in out.values()),
      "| design p4/p5:", sum(any(w.startswith("design") for w in v["why"]) for v in out.values()))
