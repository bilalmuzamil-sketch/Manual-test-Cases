#!/usr/bin/env python3
"""Coordinator fixes to UPDATE-2026-12-02.json after reading the worker's flagged points (2 Dec 2026):
1. NEW-D2-06: PRD v22 S7-R5b "otherwise the prompt reads as today" vs tech plan Phase 4 (edit mode uses the work order's receivable): the sources
   disagree on whether today's prompt still shows when only the customer is on Credit Hold -> held, new question 28 for Chris (Rule 58).
2. NEW-D2-07, NEW-D2-08: changed the shared "Location A" Remit To address (Rule 137) -> a location created for each test.
3. 10005347: tester text said "its Q1 reason" (internal code, Rule 7) -> the Q1 message words (PRD v22 section 8, Q1)."""
import json, copy
P = "UPDATE-2026-12-02.json"; U = json.load(open(P)); E = U["entries"]; by = {str(x.get("key")): x for x in E}
c = by["NEW-D2-06"]; c["held"] = True
c["automation"] = ("AUTOMATION: HOLD - waiting on the PO: does saving Edit Work Order still show today's Credit Hold prompt when only the "
                  "customer is on Credit Hold and someone else is billed (question 28)")
c["why"] += " | Coordinator 2 Dec: PRD v22 S7-R5b \"otherwise the prompt reads as today\" can mean today's prompt still shows; the tech plan says it does not. Held on question 28 (Rule 58)."
for k, n in (("NEW-D2-07", "BT-S8-22"), ("NEW-D2-08", "BT-S8-23")):
    c = by[k]; loc = f"{n} Coast"
    c["preconditions"] = [p for p in c["preconditions"]]
    for i, p in enumerate(c["preconditions"]):
        if p.startswith('"Location A" has a Remit To set'):
            c["preconditions"][i] = (f'Have a location created for this test, "{loc}", that your user can work at, with a Remit To set whose address has the '
                                     f'city "Port Peterchester Heights North", province British Columbia and postal code "V8W 1N6". Work at "{loc}"; the work order below is created there.')
        if p.startswith("Sign in as"): c["preconditions"][i] = p.rstrip(".") + f', at "{loc}".'
    c["why"] += " | Coordinator 2 Dec: uses a location made for this test instead of changing Location A's shared Remit To address (Rule 137)."
src = json.load(open("../tms-2026-12-01/FINAL-DRAFTS.json")); src = src if isinstance(src, list) else src.get("cases")
base = [x for x in src if x["key"] == "NEW-B15"][0]
old = next((x for x in E if str(x.get("tms_id")) == "10005347"), None)
e = copy.deepcopy(base); e["action"] = "update"; e["tms_id"] = 10005347; e["key"] = "NEW-B15"
for b in e["expected"]:
    b["results"] = [r.replace("Work order BT-S17-10-1's invoice is listed with its Q1 reason.",
                              "Work order BT-S17-10-1's invoice is listed with the reason \"QuickBooks customer BT-S17-10 Twin Fleet is already linked to another ShopView customer.\"") for r in b["results"]]
e["automation"] = "AUTOMATION: Not available on Build to test Yet - Last checked 12/2/2026"
e["why"] = "Coordinator 2 Dec: the tester text named the internal code \"Q1 reason\"; it now gives the PRD v22 section 8 Q1 message words (Rule 7). Nothing else changed."
E[E.index(old)] = e
json.dump(U, open(P, "w"), indent=1, ensure_ascii=False); print("done", [by["NEW-D2-06"]["held"], "07/08 fixed", "10005347 ->", e["action"]])
# 2 Dec: design-folder creates without section_id set to 10000165 (the "Design — how it looks" folder made on 1 Dec, write_tms.py log)
