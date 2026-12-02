#!/usr/bin/env python3
"""2 Dec 2026: three batch-A NEW drafts duplicate Mudassir cases in his folders 6 and 9, which the 1 Dec export missed.
They become CORRECT (doc for Mudassir, not written to TMS: QA lead 2 Dec "Only the 65 new ones")."""
import json
R = json.load(open("REVIEW-A.json")); M = {c["id"]: c for c in json.load(open("mudassir-new-cases-2026-12-02.json"))}
MAP = {"LL-A-02": 10002887, "LL-A-18": 10002901, "LL-A-43": 10002901}
for r in R["rows"]:
    if r.get("key") in MAP:
        mid = MAP[r["key"]]; r["verdict"] = "CORRECT"; r["replaces"] = mid
        d = r.setdefault("doc_row", {})
        d["case"] = f"{mid} https://tms.shopview.com/cases/{mid} — {M[mid]['title']}"
        d["wrong"] = ("One line of steps and one line of results with no 'Step N:' results; " +
                      ("it checks on deploy day without saying which location, user and before-copy to compare with (Rule 141)."
                       if mid == 10002887 else "'Role with App Settings vs role without' names no role, no permissions and no records, so a tester cannot set it up; both pages are checked in one step."))
        d["changed"] = "Corrected copy " + r["key"] + ": " + r["title"] + "."
print([(r["key"], r["verdict"], r.get("replaces")) for r in R["rows"] if r.get("key") in MAP])
json.dump(R, open("REVIEW-A.json", "w"), indent=1, ensure_ascii=False)
