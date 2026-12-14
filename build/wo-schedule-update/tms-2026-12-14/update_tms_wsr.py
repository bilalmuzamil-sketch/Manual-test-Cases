#!/usr/bin/env python3
"""Work Order / Scheduler Relationship: named-set update in TMS (QA lead 14 Dec 2026: "WO checks" = "Yes, named set (Recommended)",
"Case fixes" = "Named set (Recommended)").

UPDATE (9 of OUR cases, each rewritten top to bottom from authoring/FINAL-DRAFTS.json, Rule 134):
  S5-01, S10-01, S10-02, S10-03, S10-04, S10-06, S10-08, D-01  Rule 149: before/after pictures on staging, both sides; no "since the release"
  S4-11                                                       Rule 147 check 4: the "unchanged" Sort By is checked with colored work orders
CREATE (12, Rule 147 checks 1-3): S2-29, S2-30, S2-31, S5-29, S5-30, S6-38, S6-39, S6-40, S7-23, S8-25, INV-07, INV-08 (via write_tms_wsr.py --only).
RUN 89 (0 results): the new cases not held on a PO question join it (union only, Rule 34); the changed cases already in it move to their new
version with POST /runs/89/items/update-version ("status and results stay").

Rule 138: the readiness check runs first. Rule 142: before the write, each case to update must still be at the version we created and last
edited by us (user 4); snapshots of folder 10000203 are taken before and after by the operator.
  python3 update_tms_wsr.py            dry run
  python3 update_tms_wsr.py --apply    write"""
import sys, os, json, re, html, subprocess
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(H); REPO = os.path.abspath(f"{P}/../..")
T = f"{REPO}/build/testing-tools"; sys.path.insert(0, T); sys.path.insert(0, f"{P}/authoring")
from tms_client import TMS, case_payload
from wsr_lib import render, fig_name
APPLY = "--apply" in sys.argv
UPD = ["S5-01", "S10-01", "S10-02", "S10-03", "S10-04", "S10-06", "S10-08", "D-01", "S4-11"]
NEW = ["S2-29", "S2-30", "S2-31", "S5-29", "S5-30", "S6-38", "S6-39", "S6-40", "S7-23", "S8-25", "INV-07", "INV-08"]
RUN = 89
ALL = {c["key"]: c for c in json.load(open(f"{P}/authoring/FINAL-DRAFTS.json"))}
st = json.load(open(f"{H}/state.json"))
LOG = f"{H}/ops-update-2026-12-14.jsonl"; RES = f"{H}/update-result-2026-12-14.json"
SNAP = f"{H}/snapshot-before-upd-10000203.json"


def plain(h):
    h = re.sub(r"<img[^>]*>", "[img]", h or ""); h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", html.unescape(h)).strip()


def in_run(c): return not c["held"] and "HOLD" not in c["automation"]


def main():
    missing = [k for k in UPD + NEW if k not in ALL]
    if missing: sys.exit(f"keys not in drafts: {missing}")
    if any(k in st["cases"] for k in NEW): sys.exit(f"REFUSED: already created: {[k for k in NEW if k in st['cases']]}")
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", P], capture_output=True, text=True)
    print("readiness:", (r.stdout.strip().splitlines() or ["?"])[0])
    if r.returncode: sys.exit("REFUSED: readiness check failed (Rule 138)")
    if not os.path.exists(SNAP): sys.exit("REFUSED: no before-snapshot (Rule 142)")
    snap = json.load(open(SNAP))
    t = TMS(log_path=LOG)
    # Rule 142/123: re-prove "only ours" right before the write
    who = []
    for k in UPD:
        cid = st["cases"][k]; got = t.case(cid); got = got.get("data", got)
        s = snap["case_state"].get(str(cid), {})
        if got.get("updated_by") != 4 or got.get("version_no") != s.get("version_no"): who.append((k, cid, got.get("updated_by"), got.get("version_no"), s.get("version_no")))
        print(" ", k, "C%d" % cid, "v%s" % got.get("version_no"), "by", got.get("updated_by"), "|", ALL[k]["title"])
    if who: sys.exit(f"STOP: changed since the snapshot or not ours: {who}")
    items = {i["case_id"]: i for i in t.get_all(f"/runs/{RUN}/items")}
    res_items = [i for i in items.values() if i.get("latest_result")]
    print("run", RUN, "items", len(items), "with results", len(res_items))
    upd_in_run = [st["cases"][k] for k in UPD if st["cases"][k] in items]
    add_new = [k for k in NEW if in_run(ALL[k])]
    print("update in run (re-pin):", upd_in_run, "| new into run:", add_new, "| new held:", [k for k in NEW if not in_run(ALL[k])])
    if not APPLY: print("dry run: nothing written"); return
    res = {"updated": [], "created": {}, "run_added": None, "run_versions": None}
    bad = []
    for k in UPD:
        c = ALL[k]; cid = st["cases"][k]
        body = render(c, [(fig_name(p), st["pictures"][p]) for p in c["pictures"]])
        code, d = t.update_case(cid, case_payload(template=1, priority=2, type=7, test_layer=1, **body))
        got = t.case(cid); got = got.get("data", got)
        diff = [f for f in ("title", "preconditions", "steps", "expected", "refs") if plain(got.get(f)) != plain(body[f])]
        t.log("verify", cid, code, "OK" if not diff and code < 300 else "MISMATCH " + ",".join(diff))
        print(" upd", k, cid, code, "OK" if not diff and code < 300 else diff)
        if code >= 300 or diff: bad.append(k)
        else: res["updated"].append(cid)
    if bad: sys.exit(f"STOP: {bad}")
    w = subprocess.run([sys.executable, f"{H}/write_tms_wsr.py", "--apply", "--only", ",".join(NEW)], capture_output=True, text=True)
    print(w.stdout[-1500:]); print(w.stderr[-800:])
    st2 = json.load(open(f"{H}/state.json"))
    res["created"] = {k: st2["cases"].get(k) for k in NEW}
    if w.returncode or not all(res["created"].values()): json.dump(res, open(RES, "w"), indent=1); sys.exit("STOP: create failed")
    add = [res["created"][k] for k in add_new if res["created"][k] not in items]
    if add:
        code, _ = t.call("POST", f"/runs/{RUN}/items", {"selection": {"mode": "ids", "case_ids": add}}); t.log("add_run_items", RUN, code, json.dumps(add))
        res["run_added"] = (add, code)
    if upd_in_run:
        code, d = t.call("POST", f"/runs/{RUN}/items/update-version", {"case_ids": upd_in_run}); t.log("update_run_item_versions", RUN, code, json.dumps(upd_in_run))
        res["run_versions"] = (upd_in_run, code, d)
    after = {i["case_id"]: i for i in t.get_all(f"/runs/{RUN}/items")}
    res["run_total"] = len(after)
    res["run_check"] = {"added_present": all(a in after for a in add), "lost": sorted(set(items) - set(after)),
                        "repinned_latest": {c: after[c].get("is_latest_version") for c in upd_in_run if c in after}}
    json.dump(res, open(RES, "w"), indent=1, default=str)
    print(json.dumps(res, default=str)[:1500])


if __name__ == "__main__":
    main()
