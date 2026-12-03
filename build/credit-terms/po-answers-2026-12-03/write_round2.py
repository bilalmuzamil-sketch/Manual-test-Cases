#!/usr/bin/env python3
"""3 Dec 2026 PM, Credit Terms round 2: answers 20-22, PRD v12, design version 1796303444-b88a (3 pictures redrawn).
- uploads the 3 redrawn pictures (picture-ids.json now points their names at the new uploads; old ids kept under "superseded")
- ROUND2-DRAFTS: R-01 10005507, R-02 10005515, R-03 724164 rewritten (our format)
- pictures_to_replace: in the other cases only the attachment id of the redrawn picture changes
Edit lock on version_no (tms-current-2026-12-03.json, refreshed by the worker); readiness + Rule 141 first; runs 59/8 moved to the new version.
python3 write_round2.py [--apply]"""
import sys, os, json, subprocess, re
H = os.path.dirname(os.path.abspath(__file__)); T = "/home/user/Manual-test-Cases/build/testing-tools"; B = os.path.dirname(H)
sys.path.insert(0, T); sys.path.insert(0, f"{B}/tms-2026-12-03"); _a = sys.argv; sys.argv = ["x"]
import write_ct as W
sys.argv = _a
from tms_client import TMS
APPLY = "--apply" in sys.argv
R = json.load(open(f"{H}/ROUND2-DRAFTS-2026-12-03.json")); D = R["cases"]; REPL = {k: v for k, v in R["pictures_to_replace"].items() if not k.startswith("_")}
CUR = json.load(open(f"{H}/tms-current-2026-12-03.json"))
PIDS = f"{B}/tms-2026-12-03/picture-ids.json"
OUT = "/tmp/claude-0/-home-user-Manual-test-Cases/06e6c85d-c9b5-5e70-a786-f21cb2d333a2/scratchpad/ctr2"
P = {}
for c in D:
    b = W.render(c); P[c["key"]] = {"fields": {"title": b["title"], "custom_preconds": b["preconditions"], "custom_steps": b["steps"], "custom_expected": b["expected"]}}
os.makedirs(f"{OUT}/authoring", exist_ok=True); json.dump(P, open(f"{OUT}/authoring/proposals.json", "w"))
r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", OUT, "--sample", "0"], capture_output=True, text=True)
print(r.stdout.splitlines()[0]); g = W.gates(D); print("gates", g)
targets = sorted({x for v in REPL.values() for x in v} | {str(c["tms_id"]) for c in D})
print("cases to write", targets)
if not APPLY or g or r.returncode: sys.exit(0 if not APPLY else 1)
t = TMS(log_path=f"{H}/ops-round2-2026-12-03.jsonl"); res = {"updated": [], "locked": [], "mismatch": []}
ids = json.load(open(PIDS)); ids.setdefault("superseded", {})
old = {n: ids[n] for n in REPL}
for n in REPL:
    with open(f"{B}/design-2026-12-03/images/{n}", "rb") as fh:
        rr = t.s.post(t.base + "/projects/1/case-images", files={"file": (n, fh, "image/png")}, timeout=120)
    d = rr.json(); d = d.get("data", d); t.log("upload_case_image", n, rr.status_code)
    if rr.status_code >= 300 or not d.get("id"): sys.exit(f"upload failed {n}")
    ids["superseded"][n + "@2026-10-23"] = ids[n]; ids[n] = d["id"]
json.dump(ids, open(PIDS, "w"), indent=1); W.PIC.update({n: ids[n] for n in REPL})
dmap = {str(c["tms_id"]): c for c in D}
for cid in targets:
    live = t.case(int(cid)); live = live.get("data", live)
    if str(live.get("version_no")) != str(CUR[cid]["version_no"]) or live.get("automation_status") == 3: res["locked"].append(cid); continue
    if cid in dmap: body = W.render(dmap[cid])
    else:
        pre = live["preconditions"]
        for n in REPL:
            if cid in REPL[n]: pre = pre.replace(f"/api/v1/attachments/{old[n]}\"", f"/api/v1/attachments/{ids[n]}\"")
        if pre == live["preconditions"]: res["mismatch"].append((cid, "picture not found")); continue
        body = {"preconditions": pre}
    code, d = t.update_case(int(cid), body)
    got = t.case(int(cid)); got = got.get("data", got)
    bad = code >= 300 or any(W.plain(got.get(f)) != W.plain(v) for f, v in body.items() if f != "refs") or any(f"attachments/{old[n]}\"" in got["preconditions"] for n in REPL if cid in REPL[n])
    t.log("verify", cid, code, "MISMATCH" if bad else "OK"); (res["mismatch"] if bad else res["updated"]).append(cid)
RUNS = {rid: {it["case_id"]: it["id"] for it in t.get_all("/runs/%d/items" % rid)} for rid in (59, 8)}
retest = []
for rid, m in RUNS.items():
    ids_ = [int(x) for x in res["updated"] if int(x) in m]
    for x in ids_:
        rs = t.get_all("/run-items/%d/results" % m[x])
        if rs: retest.append((rid, x, [(y.get("status"), y.get("created_by"), y.get("created_at")) for y in rs]))
    if ids_:
        code, d = t.call("POST", f"/runs/{rid}/items/update-version", {"case_ids": ids_}); t.log("update_run_item_versions", rid, code, json.dumps(ids_)); res[f"run{rid}"] = (code, d)
res["retest"] = retest
json.dump(res, open(f"{H}/write-round2-result-2026-12-03.json", "w"), indent=1); print(res)
