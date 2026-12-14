#!/usr/bin/env python3
"""Runs and milestone for the three 14 Dec 2026 suites (QA lead, 14 Dec 2026: "Make sure that when you update the test cases for these three,
you also update their Test Runs Too and create a NEW milestone - Name it after these features and add those test runs in them." and "Both
the test cases and test run for the testing suites prefixed with FM should be assigned to Mudassir.").

  1. milestone "WO/Schedule Update | FM - Sales by Technician | FM - Price/Category (Dec 2026)" (named like milestones 4 and 10000000);
  2. new run "Price/Category (Fixed Rules sorting) - Execution": every Price/Category case of this pass except the 6 held on PO questions and
     the one marked HOLD (no run of ours existed: the 14 Oct decision; the QA lead now asks for one), assigned to Mudassir Qamar (user 6);
  3. runs 89 (WO/Schedule, stays with Bilal Muzamil: not an FM suite) and 90 (Sales By Technician) and the new run put in the milestone;
  4. run 90 and every test in run 90 and in the new run assigned to Mudassir (TMS cases have no assignee field; a case is assigned through
     its test in the run). Before this, all 497 tests in runs 89/90 were unassigned with 0 results (read 14 Dec 2026), so nobody's assignee
     or result can be lost (Rule 142); snapshots before and after are taken separately.
Resume-safe through runs-state.json.
  python3 runs_and_milestone.py            dry run
  python3 runs_and_milestone.py --apply    write"""
import sys, os, json
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(H); REPO = os.path.abspath(f"{P}/../../..")
sys.path.insert(0, f"{REPO}/build/testing-tools")
from tms_client import TMS
APPLY = "--apply" in sys.argv
MUDASSIR, BILAL = 6, 4
MS_NAME = "WO/Schedule Update | FM - Sales by Technician | FM - Price/Category (Dec 2026)"
MS_DESC = ("<p>Created 14 Dec 2026 on the QA lead's order. Holds the execution runs of the three suites written on 14 Dec 2026: Work Order / "
           "Scheduler Relationship (epic SV-13008; run owner Bilal Muzamil), FM - Sales By Technician (epic SV-12778; Mudassir Qamar) and FM - "
           "Price/Category, Fixed Rules sorting (epic SV-11258; Mudassir Qamar).</p>")
D = json.load(open(f"{P}/authoring/FINAL-DRAFTS.json")); W = json.load(open(f"{H}/write-result-2026-12-14.json"))
IDS = {**W["updated"], **W["created"]}
IN_RUN = [IDS[c["key"]] for c in D if not c["held"] and "HOLD" not in c["automation"]]
OUT = [c["key"] for c in D if c["held"] or "HOLD" in c["automation"]]
STATE = f"{H}/runs-state.json"; LOG = f"{H}/ops-runs-2026-12-14.jsonl"
st = json.load(open(STATE)) if os.path.exists(STATE) else {"milestone": None, "pc_run": None}
save = lambda: json.dump(st, open(STATE, "w"), indent=1)
unwrap = lambda d: (d or {}).get("data", d) or {}


def main():
    print("plan: milestone", repr(MS_NAME), "| Price/Category run", len(IN_RUN), "cases; left out", OUT, "| runs 89, 90 + new -> milestone",
          "| run 90 + new run and their tests -> Mudassir")
    if not APPLY: print("dry run: nothing written"); return
    t = TMS(log_path=LOG)
    if not st["milestone"]:
        if any(m["name"] == MS_NAME for m in t.get_all("/projects/1/milestones")): sys.exit("REFUSED: milestone exists but not in state")
        code, d = t.call("POST", "/projects/1/milestones", {"name": MS_NAME, "description": MS_DESC, "start_on": "2026-12-14"}); d = unwrap(d)
        t.log("create_milestone", d.get("id"), code)
        if code >= 300 or not d.get("id"): sys.exit(f"milestone not created: {code} {d}")
        st["milestone"] = d["id"]; save()
    ms = st["milestone"]
    if not st["pc_run"]:
        body = {"name": "Price/Category (Fixed Rules sorting) - Execution", "milestone_id": ms, "assigned_to": MUDASSIR,
                "external_key": "price-category-fixed-rules-execution-2026-12-14",
                "description": "<p>Owner: Mudassir Qamar. Created 14 Dec 2026 on the QA lead's order. Every Price/Category Fixed Rules sorting case "
                               f"(PRD v23 of 14 Oct 2026 and its design), except {len(OUT)} held cases: 6 waiting on PO answers and 1 that cannot be "
                               "set up by hand (thousands of fixed rules). The Categories and Pricing Matrices cases are parked (moved to Tiered "
                               "Pricing) and are not in this run.</p>",
                "selection": {"mode": "ids", "case_ids": IN_RUN}}
        code, d = t.call("POST", "/projects/1/runs", body); d = unwrap(d); t.log("create_run", d.get("id"), code)
        if code >= 300 or not d.get("id"): sys.exit(f"run not created: {code} {d}")
        st["pc_run"] = d["id"]; save()
    for run, who in ((89, None), (90, MUDASSIR), (st["pc_run"], MUDASSIR)):
        body = {"milestone_id": ms}
        if who: body["assigned_to"] = who
        code, d = t.call("PATCH", f"/runs/{run}", body); t.log("update_run", run, code, json.dumps(body))
        if code >= 300: sys.exit(f"run {run} not updated: {code} {d}")
        if who:
            items = t.get_all(f"/runs/{run}/items")
            todo = [i["case_id"] for i in items if i["assigned_to"] != who]
            for k in range(0, len(todo), 200):
                code, d = t.call("POST", f"/runs/{run}/items/assign", {"case_ids": todo[k:k + 200], "assigned_to": who})
                t.log("assign_items", run, code, f"{len(todo[k:k + 200])} items" + ("" if code < 300 else " " + json.dumps(d)[:300]))
                if code >= 300: sys.exit(f"assign failed on run {run}: {code} {d}")
    # read back
    out = {"milestone": ms, "runs": {}}
    for run in (89, 90, st["pc_run"]):
        code, r = t.call("GET", f"/runs/{run}"); r = unwrap(r); items = t.get_all(f"/runs/{run}/items")
        out["runs"][run] = {"name": r.get("name"), "milestone_id": r.get("milestone_id"), "assigned_to": r.get("assigned_to"), "items": len(items),
                            "item_assignees": sorted({str(i["assigned_to"]) for i in items}), "results": sum(bool(i["latest_result"]) for i in items),
                            "not_latest": sum(not i["is_latest_version"] for i in items)}
    got = {i["case_id"] for i in t.get_all(f"/runs/{st['pc_run']}/items")}
    out["pc_run_missing"] = sorted(set(IN_RUN) - got); out["pc_run_extra"] = sorted(got - set(IN_RUN))
    code, m = t.call("GET", f"/milestones/{ms}"); out["milestone_read"] = unwrap(m)
    json.dump(out, open(f"{H}/runs-result-2026-12-14.json", "w"), indent=1, default=str)
    print(json.dumps(out["runs"], indent=1), "\nmissing", out["pc_run_missing"], "extra", out["pc_run_extra"])


if __name__ == "__main__":
    main()
