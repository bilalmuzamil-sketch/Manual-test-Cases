#!/usr/bin/env python3
"""FM - Sales by Technician INV-02..06 (QA lead 14 Dec 2026: "1. Yes"; Rule 151 amendment): rewrite top to bottom (Rule 134) around the
staging "before" pictures we took on 14 Dec 2026 (build v26.50.1-d05a5e0, BEFORE-STATE.md), upload and attach them, move the five cases
to "To be Run On Staging" (10000232), add them to run 90 and assign to Mudassir (user 6), union only (Rule 34).
Rule 138 readiness first; Rule 142: before-snapshot snapshot-before-stg-10000216.json, each case still at its snapshot version, ours.
  python3 update_stg_inv.py [--apply]"""
import sys, os, json, re, html, subprocess
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(H); REPO = os.path.abspath(f"{P}/../..")
T = f"{REPO}/build/testing-tools"; sys.path.insert(0, T); sys.path.insert(0, f"{P}/authoring")
from tms_client import TMS, case_payload
from tp_lib import render, fig_name
APPLY = "--apply" in sys.argv
UPD = ["INV-02", "INV-03", "INV-04", "INV-05", "INV-06"]
RUN, ASSIGNEE, STAGING = 90, 6, 10000232
ALL = {c["key"]: c for c in json.load(open(f"{P}/authoring/FINAL-DRAFTS.json"))}
st = json.load(open(f"{H}/state.json")); save = lambda: json.dump(st, open(f"{H}/state.json", "w"), indent=1)
LOG = f"{H}/ops-stg-inv-2026-12-14.jsonl"; RES = f"{H}/stg-inv-result-2026-12-14.json"; SNAP = f"{H}/snapshot-before-stg-10000216.json"
def plain(h):
    h = re.sub(r"<img[^>]*>", "[img]", h or ""); h = re.sub(r"<[^>]+>", " ", h); return re.sub(r"\s+", " ", html.unescape(h)).strip()
r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", P], capture_output=True, text=True)
print("readiness:", (r.stdout.strip().splitlines() or ["?"])[0])
if r.returncode: sys.exit("REFUSED: readiness check failed (Rule 138)")
snap = json.load(open(SNAP)); t = TMS(log_path=LOG); who = []
for k in UPD:
    cid = st["cases"][k]; got = t.case(cid); got = got.get("data", got); s = snap["case_state"].get(str(cid), {})
    if got.get("updated_by") != 4 or got.get("version_no") != s.get("version_no"): who.append((k, cid, got.get("updated_by"), got.get("version_no")))
    print(" ", k, "C%d" % cid, "v%s" % got.get("version_no"), "section", got.get("section_id"), "|", ALL[k]["title"], "| pics", len(ALL[k]["pictures"]))
if who: sys.exit(f"STOP: changed since the snapshot or not ours: {who}")
items = {i["case_id"]: i for i in t.get_all(f"/runs/{RUN}/items")}
add = [st["cases"][k] for k in UPD if st["cases"][k] not in items]
print("run", RUN, "items", len(items), "with results", sum(1 for i in items.values() if i.get("latest_result")), "| to add", add)
if not APPLY: sys.exit("dry run: nothing written")
res = {"pictures": {}, "updated": [], "moved": {}, "run_added": None}
for k in UPD:
    for p in ALL[k]["pictures"]:
        if p in st["pictures"]: continue
        with open(f"{REPO}/{p}", "rb") as fh:
            rr = t.s.post(t.base + "/projects/1/case-images", files={"file": (fig_name(p), fh, "image/png")}, timeout=120)
        d = rr.json() if rr.content else {}; d = d.get("data", d); t.log("upload_case_image", p, rr.status_code)
        if rr.status_code >= 300 or not d.get("id"): sys.exit(f"picture upload failed {p}: {rr.status_code} {rr.text[:300]}")
        st["pictures"][p] = d["id"]; save(); res["pictures"][p] = d["id"]
bad = []
for k in UPD:
    c = ALL[k]; cid = st["cases"][k]
    body = render(c, [(fig_name(p), st["pictures"][p]) for p in c["pictures"]])
    code, d = t.update_case(cid, case_payload(template=1, priority=2, type=7, test_layer=1, **body))
    got = t.case(cid); got = got.get("data", got)
    diff = [f for f in ("title", "preconditions", "steps", "expected", "refs") if plain(got.get(f)) != plain(body[f])]
    t.log("verify", cid, code, "OK" if not diff and code < 300 else "MISMATCH " + ",".join(diff)); print(" upd", k, cid, code, diff or "OK")
    if code >= 300 or diff: bad.append(k); continue
    res["updated"].append(cid)
    mc, _ = t.move_case(cid, STAGING); got = t.case(cid); got = got.get("data", got)
    res["moved"][k] = (cid, mc, got.get("section_id")); print(" move", k, cid, mc, "now in", got.get("section_id"))
if bad: json.dump(res, open(RES, "w"), indent=1); sys.exit(f"STOP: {bad}")
if add:
    code, _ = t.call("POST", f"/runs/{RUN}/items", {"selection": {"mode": "ids", "case_ids": add}}); t.log("add_run_items", RUN, code, json.dumps(add))
    code2, _ = t.call("POST", f"/runs/{RUN}/items/assign", {"case_ids": add, "assigned_to": ASSIGNEE}); t.log("assign_run_items", RUN, code2, json.dumps(add))
    res["run_added"] = (add, code, code2)
after = {i["case_id"]: i for i in t.get_all(f"/runs/{RUN}/items")}
res["run_total"] = len(after)
res["run_check"] = {"lost": sorted(set(items) - set(after)), "added_present": all(a in after for a in add),
                    "assignees": {c: after[c].get("assigned_to") for c in add if c in after},
                    "latest": {c: after[c].get("is_latest_version") for c in add if c in after}}
json.dump(res, open(RES, "w"), indent=1, default=str); print(json.dumps(res, default=str)[:1500])
