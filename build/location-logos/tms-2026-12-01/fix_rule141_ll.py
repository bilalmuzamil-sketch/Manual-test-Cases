#!/usr/bin/env python3
"""1 Dec 2026: Rule 141 wording in REVIEW-A.json / REVIEW-B.json (the gate's 7 failures)."""
import json
n = 0
for f in ("REVIEW-A.json", "REVIEW-B.json"):
    R = json.load(open(f))
    for r in R["rows"]:
        if not r.get("key"): continue
        new = [p.replace("and the as-of date is the same;", "and use the same as-of date;") for p in r["preconditions"]]
        if new != r["preconditions"]: r["preconditions"] = new; n += 1
        if r["key"] == "LL-A-02":
            r["preconditions"] = [p.replace("signed in as the same user on both days.", "signed in as the same user at the same location on both days.") for p in r["preconditions"]]
            r["preconditions"].append("In the same sitting as the check, keep the day-before screenshot open side by side with the screen.")
            n += 1
    json.dump(R, open(f, "w"), indent=1, ensure_ascii=False)
print("cases changed", n)
