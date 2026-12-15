#!/usr/bin/env python3
"""WO/Schedule Update S10 (QA lead 15 Dec 2026: "5. OK"; Rule 151 + amendment): rewrite S10-01/02/03/04/06/08 top to bottom (Rule 134) around
the staging records and "before" pictures of 14 Dec 2026 (staging-before-2026-12-14/BEFORE-STATE.md), split S10-08 (Rule 136): the Explore
AccountingHub check becomes new case S10-09 for the DEV MODE Tech user (QA lead accepted the recommendation). Create folder "To be Run On
Staging" under 10000203 if missing, move the 7 cases there, add them to run 89 (union only, Rule 34).
Rule 138 readiness first; Rule 142: before-snapshot snapshot-before-stg-10000203.json, each case ours and at its snapshot version, no results.
  python3 update_stg_s10.py [--apply]"""
import sys, os, json, re, html, subprocess
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(H); REPO = os.path.abspath(f"{P}/../..")
T = f"{REPO}/build/testing-tools"; sys.path.insert(0, T); sys.path.insert(0, f"{P}/authoring")
from tms_client import TMS, case_payload
from wsr_lib import render, fig_name
APPLY = "--apply" in sys.argv
UPD = ["S10-01", "S10-02", "S10-03", "S10-04", "S10-06", "S10-08"]; NEW = ["S10-09"]
RUN, ROOT, NAME = 89, 10000203, "To be Run On Staging"
ALL = {c["key"]: c for c in json.load(open(f"{P}/authoring/FINAL-DRAFTS.json"))}
st = json.load(open(f"{H}/state.json")); save = lambda: json.dump(st, open(f"{H}/state.json", "w"), indent=1)
LOG = f"{H}/ops-stg-s10-2026-12-15.jsonl"; RES = f"{H}/stg-s10-result-2026-12-15.json"; SNAP = f"{H}/snapshot-before-stg-10000203.json"
def plain(h):
    h = re.sub(r"<img[^>]*>", "[img]", h or ""); h = re.sub(r"<[^>]+>", " ", h); return re.sub(r"\s+", " ", html.unescape(h)).strip()
r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", P], capture_output=True, text=True)
print("readiness:", (r.stdout.strip().splitlines() or ["?"])[0])
if r.returncode: sys.exit("REFUSED: readiness check failed (Rule 138)")
snap = json.load(open(SNAP)); t = TMS(log_path=LOG); who = []
for k in UPD:
    cid = st["cases"][k]; got = t.case(cid); got = got.get("data", got); s = snap["case_state"].get(str(cid), {})
    if got.get("updated_by") != 4 or got.get("version_no") != s.get("version_no") or got.get("automation_status") == 3:
        who.append((k, cid, got.get("updated_by"), got.get("version_no")))
    print(" ", k, "C%d" % cid, "v%s" % got.get("version_no"), "section", got.get("section_id"), "|", ALL[k]["title"], "| pics", len(ALL[k]["pictures"]))
for k in NEW: print("  NEW", k, "|", ALL[k]["title"], "| pics", len(ALL[k]["pictures"]), "| already", st["cases"].get(k))
if who: sys.exit(f"STOP: changed since the snapshot, automated or not ours: {who}")
items = {i["case_id"]: i for i in t.get_all(f"/runs/{RUN}/items")}
print("run", RUN, "items", len(items), "with results", sum(1 for i in items.values() if i.get("latest_result")))
def find(nodes):
    for n in nodes:
        if n.get("id") == ROOT: return n
        x = find(n.get("children") or [])
        if x: return x
kids = find(t.tree(1)).get("children") or []; ex = [k for k in kids if k["name"].strip().lower() == NAME.lower()]
print("folder exists:", [(k["id"], k["name"]) for k in ex])
if not APPLY: sys.exit("dry run: nothing written")
res = {"pictures": {}, "updated": [], "created": {}, "moved": {}, "run_added": None}
for k in UPD + NEW:
    for p in ALL[k]["pictures"]:
        if p in st["pictures"]: continue
        with open(f"{REPO}/{p}", "rb") as fh:
            rr = t.s.post(t.base + "/projects/1/case-images", files={"file": (fig_name(p), fh, "image/png" if p.endswith(".png") else "image/jpeg")}, timeout=120)
        d = rr.json() if rr.content else {}; d = d.get("data", d); t.log("upload_case_image", p, rr.status_code)
        if rr.status_code >= 300 or not d.get("id"): sys.exit(f"picture upload failed {p}: {rr.status_code} {rr.text[:300]}")
        st["pictures"][p] = d["id"]; save(); res["pictures"][p] = d["id"]
if ex: sid = ex[0]["id"]
else:
    code, d = t.create_section(1, NAME, parent_id=ROOT, description=("Cases that compare a screen before and after this feature: the \"before\" "
        "pictures were taken on staging before the feature was deployed there and are attached. Run these on staging once the feature is deployed there."))
    d = (d or {}).get("data", d) or {}; sid = d.get("id"); t.log("create_section", NAME, code, str(sid))
    if not sid: sys.exit(f"folder create failed {code} {d}")
st["folders"]["STAGING"] = sid; save(); res["folder"] = sid; print("folder", sid)
bad = []
for k in UPD + NEW:
    c = ALL[k]; body = render(c, [(fig_name(p), st["pictures"][p]) for p in c["pictures"]])
    pay = case_payload(template=1, priority=2, type=7, test_layer=1, **body)
    if k in NEW and not st["cases"].get(k):
        code, d = t.create_case(sid, pay); d = (d or {}).get("data", d) or {}; cid = d.get("id")
        if not cid: bad.append(k); print(" create FAILED", k, code, str(d)[:200]); continue
        st["cases"][k] = cid; save(); res["created"][k] = cid
    else:
        cid = st["cases"][k]; code, _ = t.update_case(cid, pay)
    got = t.case(cid); got = got.get("data", got)
    diff = [f for f in ("title", "preconditions", "steps", "expected", "refs") if plain(got.get(f)) != plain(body[f])]
    t.log("verify", cid, code, "OK" if not diff and code < 300 else "MISMATCH " + ",".join(diff)); print(" write", k, cid, code, diff or "OK")
    if code >= 300 or diff: bad.append(k); continue
    res["updated"].append(cid)
    if got.get("section_id") != sid:
        mc, _ = t.move_case(cid, sid); got = t.case(cid); got = got.get("data", got)
        res["moved"][k] = (cid, mc, got.get("section_id")); print(" move", k, cid, mc, "now in", got.get("section_id"))
if bad: json.dump(res, open(RES, "w"), indent=1, default=str); sys.exit(f"STOP: {bad}")
add = [st["cases"][k] for k in UPD + NEW if st["cases"][k] not in items]
if add:
    code, _ = t.call("POST", f"/runs/{RUN}/items", {"selection": {"mode": "ids", "case_ids": add}}); t.log("add_run_items", RUN, code, json.dumps(add))
    res["run_added"] = (add, code)
after = {i["case_id"]: i for i in t.get_all(f"/runs/{RUN}/items")}
res["run_total"] = len(after)
res["run_check"] = {"lost": sorted(set(items) - set(after)), "added_present": all(a in after for a in add),
                    "latest": {c: after[c].get("is_latest_version") for c in add if c in after}}
json.dump(res, open(RES, "w"), indent=1, default=str); print(json.dumps(res, default=str)[:1500])
