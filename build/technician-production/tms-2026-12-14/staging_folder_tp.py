#!/usr/bin/env python3
"""FM - Sales by Technician: Rule 151 (QA lead 14 Dec 2026). Create the folder "To be Run On Staging" directly under the suite's main folder
(10000216) if it does not exist, and move S3-13 C10006237 and S4-20 C10006263 into it. Both are held and in no run (before-snapshot
snapshot-before-v23-10000216.json). A move changes no case text and no result.
  python3 staging_folder_tp.py [--apply]"""
import sys, os, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(f"{H}/../../testing-tools"))
from tms_client import TMS
NAME = "To be Run On Staging"; ROOT = 10000216; MOVE = {"S3-13": 10006237, "S4-20": 10006263}
t = TMS(log_path=f"{H}/ops-staging-folder-2026-12-14.jsonl")
c0 = t.case(MOVE["S3-13"]); c0 = c0.get("data", c0); pid = c0["project_id"]
def find(nodes):
    for n in nodes:
        if n.get("id") == ROOT: return n
        r = find(n.get("children") or [])
        if r: return r
root = find(t.tree(pid)); kids = root.get("children") or []
print("project", pid, "| root", root.get("name"), "| children", [(k["id"], k["name"]) for k in kids])
ex = [k for k in kids if k["name"].strip().lower() == NAME.lower()]
items = {i["case_id"] for i in t.get_all("/runs/90/items")}
for k, cid in MOVE.items():
    c = t.case(cid); c = c.get("data", c); print(k, cid, "section", c.get("section_id"), "v", c.get("version_no"), "in run 90:", cid in items)
if "--apply" not in sys.argv: sys.exit("dry run: nothing written")
sid = ex[0]["id"] if ex else t.create_section(pid, NAME, parent_id=ROOT, description=(
    "Cases that need a record today's app cannot create. The record is set up on staging; run these on staging once the feature is "
    "deployed there."))
if isinstance(sid, tuple): sid = sid[1].get("data", sid[1]).get("id") if isinstance(sid[1], dict) else sid
print("folder", sid)
res = {"folder": sid, "moved": {}}
for k, cid in MOVE.items():
    code, d = t.move_case(cid, sid); c = t.case(cid); c = c.get("data", c)
    res["moved"][k] = (cid, code, c.get("section_id")); print(" move", k, cid, code, "now in", c.get("section_id"))
json.dump(res, open(f"{H}/staging-folder-result-2026-12-14.json", "w"), indent=1, default=str)
