#!/usr/bin/env python3
"""After the 1 Dec 2026 Bill To write (QA lead: "New run, assign to me (Recommended)"; close run 36; Rule 140 currency note).
  python3 after_write.py check     snapshot after + compare (Rule 142) + list live cases
  python3 after_write.py apply     new run with every live Bill To case (milestone 10000000, Bilal), close run 36 if it still has 0 results,
                                   currency note on folder 10000025"""
import sys, os, json, subprocess
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.abspath(f"{H}/../../../testing-tools"); sys.path.insert(0, T)
from tms_client import TMS
t = TMS(log_path=f"{H}/ops-write-2026-12-01.jsonl")
AFTER = f"{H}/results-snapshot-after-write-2026-12-01.json"
def live_ids():
    ids = []
    tree = t.tree(1); sec = set()
    def find(nodes, inside=False):
        for n in nodes:
            i = inside or n["id"] == 10000025
            if i: sec.add(n["id"])
            find(n.get("children", []), i)
    find(tree)
    for s in sorted(sec):
        for c in t.get_all("/projects/1/cases", {"section_id": s}):
            if not c.get("deleted_at"): ids.append(c["id"])
    return sorted(set(ids)), sec
if sys.argv[1] == "check":
    subprocess.run([sys.executable, f"{T}/tms_results_snapshot.py", "snap", "--tms-section", "10000025", "--out", AFTER], check=True)
    r = subprocess.run([sys.executable, f"{T}/tms_results_snapshot.py", "compare", f"{H}/results-snapshot-before-write-2026-12-01.json", AFTER])
    ids, sec = live_ids(); print("live Bill To cases:", len(ids), "in", len(sec), "folders"); sys.exit(r.returncode)
if sys.argv[1] == "apply":
    ids, _ = live_ids()
    c, run36 = t.call("GET", "/runs/36"); run36 = run36.get("data", run36)
    items = t.get_all("/runs/36/items")
    with_results = [i for i in items if i.get("latest_result") or i.get("current_status") not in (3, None)]
    print("run 36:", run36["counts"], "items with a result:", len(with_results))
    body = {"name": "Bill To - Execution", "milestone_id": 10000000, "assigned_to": 4, "external_key": "bill-to-execution-2026-12-01",
            "description": "<p>Owner: Bilal Muzamil. Created 1 Dec 2026 on the QA lead's order. Every Bill To case in TMS folder 10000025 as "
                           "brought up to PRD v21 (30 Nov 2026), the 1 Dec 2026 design and the tech plan (rev 4). Replaces run 36, which "
                           "held the 27 Nov 2026 versions and had no results.</p>",
            "selection": {"mode": "ids", "case_ids": ids}}
    c, run = t.call("POST", "/projects/1/runs", body); run = (run or {}).get("data", run) or {}
    t.log("create_run", run.get("id"), c); print("new run", c, run.get("id"), run.get("counts"))
    if c >= 300: sys.exit("run not created")
    got = {i["case_id"] for i in t.get_all(f"/runs/{run['id']}/items")}
    print("new run items:", len(got), "missing:", sorted(set(ids) - got)[:10], "extra:", sorted(got - set(ids))[:10])
    if with_results: print("run 36 NOT closed: it has results")
    else:
        c, _ = t.call("POST", "/runs/36/close"); t.log("close_run", 36, c); print("close run 36:", c)
    note = ("Test cases are current as of 12/01/2026. Before you start testing, check whether the PRD, design or any other source has "
            "changed since then; if it has, update the test cases first.")
    c, _ = t.call("PATCH", "/sections/10000025", {"description": note}); t.log("update_section_description", 10000025, c)
    c, s = t.call("GET", "/sections/10000025"); print("folder note:", (s.get("data", s) or {}).get("description"))
    json.dump({"new_run": run.get("id"), "case_ids": ids}, open(f"{H}/run-2026-12-01.json", "w"))
