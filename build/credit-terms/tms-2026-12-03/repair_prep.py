#!/usr/bin/env python3
"""3 Dec 2026, Credit Terms TMS repairs (QA lead: "Named set + TMS repairs (Recommended)").
Prepares, without writing: (1) the design pictures re-attached in TMS in place of the "stored in TestRail" link block,
(2) the AUTOMATION line put back at the end of Expected (from each case's last TestRail body in ../applied, stale
"(no build yet)" dropped because the QA branch exists since 3 Dec). Reads every case live first (edit lock + Automated flag).
Vladimir's own two cases (10005197, 10005198) are hands-off (Rule 38/123). Output: REPAIR-PLAN.json."""
import sys, json, re, os, html
sys.path.insert(0, "/home/user/Manual-test-Cases/build/testing-tools")
from tms_client import TMS
B = "/home/user/Manual-test-Cases/build/credit-terms"
t = TMS(); L = json.load(open(f"{B}/tms-live-2026-12-03.json"))
FOREIGN = {"10005197", "10005198"}
BLOCK = re.compile(r'<p><strong>Attached pictures \(stored in TestRail[^<]*</strong></p><ul>.*?</ul>', re.S)
plan = {}; problems = []
for cid, f in L.items():
    code, r = t.call("GET", f"/cases/{cid}"); r = r.get("data", r)
    live = {k: r.get(k) for k in ("title", "preconditions", "steps", "expected", "refs", "version_no", "updated_by", "automation_status", "section_id")}
    if live["version_no"] != f["version_no"] or live["updated_by"] != f["updated_by"]:
        problems.append((cid, "changed since 3 Dec export", f["version_no"], live["version_no"]))
    if live["automation_status"] == 3: problems.append((cid, "flagged Automated (Rule 71) - not touched"))
    e = {"live": live, "pictures": [], "automation": None, "skip": None}
    if cid in FOREIGN: e["skip"] = "Vladimir's own case (Rule 38/123)"
    elif live["automation_status"] == 3: e["skip"] = "Automated"
    m = BLOCK.search(live["preconditions"] or "")
    if m: e["pictures"] = [html.unescape(x) for x in re.findall(r'>([^<>]+\.png)</a>', m.group(0))]
    a = None; p = f"{B}/applied/C{cid}-after.json"
    if os.path.exists(p):
        ms = re.findall(r'AUTOMATION: [^<\\"\n]+', json.dumps(json.load(open(p)), ensure_ascii=False))
        a = ms[-1].strip() if ms else None
    a = a or "AUTOMATION: HOLD - not yet build-verified"
    a = a.replace(" (no build yet)", "")
    if "AUTOMATION:" in (live["expected"] or ""): problems.append((cid, "already has an AUTOMATION line"))
    e["automation"] = a
    plan[cid] = e
json.dump({"plan": plan, "problems": problems}, open(f"{B}/tms-2026-12-03/REPAIR-PLAN.json", "w"), indent=1, ensure_ascii=False)
from collections import Counter
print("cases", len(plan), "| with pictures", sum(1 for e in plan.values() if e["pictures"]), "| skip", [k for k, e in plan.items() if e["skip"]])
print(Counter(e["automation"] for e in plan.values() if not e["skip"]).most_common())
print("problems", problems[:20], len(problems))
