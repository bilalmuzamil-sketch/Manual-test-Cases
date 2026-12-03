#!/usr/bin/env python3
"""After write_ct.py --apply (3 Dec 2026). QA lead: "make sure that the test cases which you update also appear updated in the test runs
too, and updating the test runs do not ever cause the test run results to be lost" and "do not care about the nightly runs".
- Runs 59 "Credit Terms - Execution" (Vladimir's, 342 entries) and 8 "Credit terms - Execution" (ours, 323): every changed case still in the
  run is moved to its latest version (POST /runs/{id}/items/update-version: status and results stay; neither run has any result today).
- Every NEW case is added to run 59. Deleted cases leave runs by themselves.
- Nightly runs are not touched. Rule 142: snap before write_ct, snap after this script, compare.
python3 sync_runs.py [--apply]"""
import sys, json
sys.path.insert(0, "/home/user/Manual-test-Cases/build/testing-tools")
from tms_client import TMS
H = "/home/user/Manual-test-Cases/build/credit-terms/tms-2026-12-03"
APPLY = "--apply" in sys.argv
W = json.load(open(f"{H}/write-result-2026-12-03.json"))
S = json.load(open(f"{H}/snap-before-2026-12-03.json"))
changed = sorted({int(d[2]) for d in W["done"] if d[0] in ("repair", "update")})
created = sorted({int(d[2]) for d in W["done"] if d[0] == "create"})
inrun = {r: {v["case"] for v in S["items"].values() if v["run"] == r} for r in (8, 59)}
plan = {r: sorted(set(changed) & inrun[r]) for r in (8, 59)}
print("update-version", {r: len(v) for r, v in plan.items()}, "| add to run 59:", len(created))
if not APPLY: sys.exit()
t = TMS(log_path=f"{H}/ops-write-2026-12-03.jsonl"); res = {}
for r, ids in plan.items():
    for i in range(0, len(ids), 200):
        code, d = t.call("POST", f"/runs/{r}/items/update-version", {"case_ids": ids[i:i + 200]})
        t.log("update_run_item_versions", r, code, json.dumps(ids[i:i + 200])); res.setdefault(f"run{r}_versions", []).append((code, d))
if created:
    code, d = t.call("POST", "/runs/59/items", {"selection": {"mode": "ids", "case_ids": created}})
    t.log("add_run_items", 59, code, json.dumps(created)); res["run59_add"] = (code, d)
json.dump(res, open(f"{H}/sync-runs-result-2026-12-03.json", "w"), indent=1); print(res)
