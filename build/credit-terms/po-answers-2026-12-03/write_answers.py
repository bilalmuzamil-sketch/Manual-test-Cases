#!/usr/bin/env python3
"""3 Dec 2026, Credit Terms: Chris Ward's answers 1-19 and PRD v11 (QA lead: "Named set (Recommended)", run 59: "Move + list to re-test").
ANSWER-DRAFTS-2026-12-03.json: UPDATE (edit lock on version_no from tms-current-2026-12-03.json), DELETE (soft; only if no run entry of the case
holds a result), NEW (folder Miscellaneous 10000167). Then runs 59 and 8: changed cases moved to their new version (status and results stay),
new cases added to run 59. Entries that had a result before the change are listed for re-test. Readiness check + Rule 141 first (Rule 138).
python3 write_answers.py [--apply]"""
import sys, os, json, subprocess, re
H = os.path.dirname(os.path.abspath(__file__)); T = "/home/user/Manual-test-Cases/build/testing-tools"
sys.path.insert(0, T); sys.path.insert(0, f"{H}/../tms-2026-12-03"); _a = sys.argv; sys.argv = ["x"]
import write_ct as W   # render(), gates(), picture ids
sys.argv = _a
from tms_client import TMS, case_payload
APPLY = "--apply" in sys.argv
D = json.load(open(f"{H}/ANSWER-DRAFTS-2026-12-03.json"))["cases"]
CUR = json.load(open(f"{H}/tms-current-2026-12-03.json"))
MISC = 10000167

def readiness():
    OUT = "/tmp/claude-0/-home-user-Manual-test-Cases/06e6c85d-c9b5-5e70-a786-f21cb2d333a2/scratchpad/ctans"
    P = {}
    for c in D:
        if c["verdict"] == "DELETE": continue
        b = W.render(c); P[c["key"]] = {"fields": {"title": b["title"], "custom_preconds": b["preconditions"], "custom_steps": b["steps"], "custom_expected": b["expected"]}}
    os.makedirs(f"{OUT}/authoring", exist_ok=True); json.dump(P, open(f"{OUT}/authoring/proposals.json", "w"))
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", OUT, "--sample", "0"], capture_output=True, text=True)
    print(r.stdout.splitlines()[0]); [print(l) for l in r.stdout.splitlines() if l.startswith("PROBLEM")]
    return r.returncode == 0

g = W.gates(D); ok = readiness()
print("gates", len(g), g[:10], "| readiness ok", ok)
if not APPLY or g or not ok: sys.exit(0 if not APPLY else 1)
t = TMS(log_path=f"{H}/ops-answers-2026-12-03.jsonl")
RUNS = [{"id": r["id"], "items": t.get_all("/runs/%d/items" % r["id"])} for r in t.get_all("/projects/1/runs")]   # fresh, every run
res = {"updated": [], "deleted": [], "created": [], "locked": [], "kept_has_results": [], "mismatch": []}
for c in D:
    cid = c.get("tms_id")
    if c["verdict"] in ("UPDATE", "DELETE"):
        live = t.case(int(cid)); live = live.get("data", live)
        if str(live.get("version_no")) != str(CUR[str(cid)]["version_no"]) or live.get("automation_status") == 3:
            res["locked"].append(cid); continue
    if c["verdict"] == "DELETE":
        held = [(r["id"], it["id"]) for r in RUNS for it in r["items"] if it.get("case_id") == int(cid) and t.get_all("/run-items/%d/results" % it["id"])]
        if held: res["kept_has_results"].append((cid, held)); continue   # a delete would remove someone's result (Rule 142)
        code, _ = t.delete_case(int(cid)); res["deleted"].append((cid, code)); continue
    body = W.render(c)
    if c["verdict"] == "UPDATE":
        code, d = t.update_case(int(cid), body)
        if code >= 300: res["mismatch"].append((cid, code)); continue
        res["updated"].append(cid)
    else:
        code, d = t.create_case(MISC, case_payload(template=1, priority=2, type=7, test_layer=1, **body)); d = (d or {}).get("data", d) or {}
        if code >= 300 or not d.get("id"): res["mismatch"].append((c["key"], code)); continue
        cid = d["id"]; res["created"].append((c["key"], cid))
    got = t.case(int(cid)); got = got.get("data", got)
    bad = [f for f in ("title", "preconditions", "steps", "expected") if W.plain(got.get(f)) != W.plain(body[f])]
    t.log("verify", cid, 200, "OK" if not bad else "MISMATCH " + ",".join(bad))
    if bad: res["mismatch"].append((cid, bad))
json.dump(res, open(f"{H}/write-answers-result-2026-12-03.json", "w"), indent=1); print({k: len(v) for k, v in res.items()}, res["mismatch"], res["locked"])

# runs 59 and 8: move changed cases to their new version (status and results stay); add new cases to run 59; list entries with results
before = {}
for r in RUNS:
    if r["id"] in (59, 8):
        for it in r["items"]:
            if str(it.get("case_id")) in {str(x) for x in res["updated"]}:
                rs = t.get_all("/run-items/%d/results" % it["id"])
                if rs: before.setdefault(r["id"], []).append((it.get("case_id"), [(x.get("status"), x.get("created_by"), x.get("created_at")) for x in rs]))
for rid in (59, 8):
    inrun = {it.get("case_id") for r in RUNS if r["id"] == rid for it in r["items"]}
    ids = [int(x) for x in res["updated"] if int(x) in inrun]
    if ids:
        code, d = t.call("POST", f"/runs/{rid}/items/update-version", {"case_ids": ids}); t.log("update_run_item_versions", rid, code, json.dumps(ids)); res[f"run{rid}_versions"] = (code, d)
new = [cid for _, cid in res["created"]]
if new:
    code, d = t.call("POST", "/runs/59/items", {"selection": {"mode": "ids", "case_ids": new}}); t.log("add_run_items", 59, code, json.dumps(new)); res["run59_add"] = (code, d)
res["retest"] = before
json.dump(res, open(f"{H}/write-answers-result-2026-12-03.json", "w"), indent=1); print({k: (len(v) if isinstance(v, list) else v) for k, v in res.items()})
