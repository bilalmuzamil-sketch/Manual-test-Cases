#!/usr/bin/env python3
"""WO/Schedule Update: soft-delete the held design-version cases D-92 C10006195 and D-93 C10006196 (Chris Ward ruled for the PRD on
questions 4 (a) and 5 (a); QA lead 14 Dec 2026: "I will follow your recomendation"). Rule 142: the before-photo is
snapshot-after-v18-10000203.json (taken right after the v18 write); each case must still be at that version, last edited by us (user 4),
and not in run 89. POST /cases/{id}/restore undoes a delete.
  python3 delete_d92_d93.py [--apply]"""
import sys, os, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(f"{H}/../../testing-tools"))
from tms_client import TMS
DEL = {"D-92": 10006195, "D-93": 10006196}
snap = json.load(open(f"{H}/snapshot-after-v18-10000203.json"))
t = TMS(log_path=f"{H}/ops-delete-d92-d93-2026-12-14.jsonl")
items = {i["case_id"] for i in t.get_all("/runs/89/items")}
bad = []
for k, cid in DEL.items():
    c = t.case(cid); c = c.get("data", c); s = snap["case_state"].get(str(cid), {})
    print(k, cid, "v", c.get("version_no"), "snap v", s.get("version_no"), "by", c.get("updated_by"), "in run 89:", cid in items, "|", c.get("title"))
    if c.get("updated_by") != 4 or c.get("version_no") != s.get("version_no") or cid in items: bad.append(k)
if bad: sys.exit(f"STOP: {bad}")
if "--apply" not in sys.argv: sys.exit("dry run: nothing written")
res = {}
for k, cid in DEL.items():
    code, _ = t.delete_case(cid); t.log("delete_case", cid, code, k); res[k] = (cid, code)
    c = t.case(cid); c = c.get("data", c) if isinstance(c, dict) else c
    print("deleted", k, cid, code, "| read-back deleted_at:", (c or {}).get("deleted_at") if isinstance(c, dict) else c)
json.dump(res, open(f"{H}/delete-d92-d93-result-2026-12-14.json", "w"), indent=1)
