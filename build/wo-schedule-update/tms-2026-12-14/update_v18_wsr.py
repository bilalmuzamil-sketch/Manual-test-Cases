#!/usr/bin/env python3
"""WO/Schedule Update (Work Order / Scheduler Relationship, epic SV-13008): PRD v18 named-set update in TMS.

QA lead, 14 Dec 2026: "I will follow your suggestion" (named set after Chris Ward's answers 1-11; PRD v16 -> v18).
UPDATE (18 of OUR cases, each rewritten top to bottom from authoring/FINAL-DRAFTS.json, Rule 134):
  released from a PO hold, rewritten to the ruling: S2-30, S5-29, S5-30, S6-36, S6-38, S6-39, S6-40, S7-23, S8-24, S8-25, INV-07, INV-08, D-90
  "Reset Order" label (Q2 (a)): S2-06, S2-10, D-06, D-07 | rename clash shows no error toast (S2-E1 v18): S2-22
DELETE (soft, restorable): D-91 (design version "Start Time"; Chris ruled (b) "Start time", QA lead approved the delete).
D-92 and D-93 stay held: Chris ruled for the PRD; deleting them waits for the QA lead's yes.
RUN 89: released cases join it (union only, Rule 34); changed cases already in it move to their new version (update-version);
D-91 was held, so it is not in the run (checked).
Rule 138 readiness check first. Rule 142: each case must still be at the snapshot version and last edited by us (user 4).
  python3 update_v18_wsr.py            dry run
  python3 update_v18_wsr.py --apply    write"""
import sys, os, json, re, html, subprocess
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(H); REPO = os.path.abspath(f"{P}/../..")
T = f"{REPO}/build/testing-tools"; sys.path.insert(0, T); sys.path.insert(0, f"{P}/authoring")
from tms_client import TMS, case_payload
from wsr_lib import render, fig_name
APPLY = "--apply" in sys.argv
UPD = ["S2-06", "S2-10", "S2-22", "S2-30", "S5-29", "S5-30", "S6-36", "S6-38", "S6-39", "S6-40", "S7-23", "S8-24", "S8-25",
       "INV-07", "INV-08", "D-06", "D-07", "D-90"]
DEL = ["D-91"]
RUN = 89
ALL = {c["key"]: c for c in json.load(open(f"{P}/authoring/FINAL-DRAFTS.json"))}
st = json.load(open(f"{H}/state.json"))
LOG = f"{H}/ops-v18-2026-12-14.jsonl"; RES = f"{H}/v18-result-2026-12-14.json"
SNAP = f"{H}/snapshot-before-v18-10000203.json"


def plain(h):
    h = re.sub(r"<img[^>]*>", "[img]", h or ""); h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", html.unescape(h)).strip()


def in_run(c): return not c["held"] and "HOLD" not in c["automation"]


def main():
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", P], capture_output=True, text=True)
    print("readiness:", (r.stdout.strip().splitlines() or ["?"])[0])
    if r.returncode: sys.exit("REFUSED: readiness check failed (Rule 138)")
    if not os.path.exists(SNAP): sys.exit("REFUSED: no before-snapshot (Rule 142)")
    for k in DEL:
        if not ALL[k]["held"]: sys.exit(f"REFUSED: {k} is not a held case")
    snap = json.load(open(SNAP))
    t = TMS(log_path=LOG)
    who = []
    for k in UPD + DEL:
        cid = st["cases"][k]; got = t.case(cid); got = got.get("data", got)
        s = snap["case_state"].get(str(cid), {})
        if got.get("updated_by") != 4 or got.get("version_no") != s.get("version_no"):
            who.append((k, cid, got.get("updated_by"), got.get("version_no"), s.get("version_no")))
        print(" ", k, "C%d" % cid, "v%s" % got.get("version_no"), "by", got.get("updated_by"), "|", ALL[k]["title"] if k in ALL else "")
    if who: sys.exit(f"STOP: changed since the snapshot or not ours: {who}")
    items = {i["case_id"]: i for i in t.get_all(f"/runs/{RUN}/items")}
    print("run", RUN, "items", len(items), "with results", sum(1 for i in items.values() if i.get("latest_result")))
    if any(st["cases"][k] in items for k in DEL): sys.exit("STOP: a case to delete is in run 89")
    upd_in_run = [st["cases"][k] for k in UPD if st["cases"][k] in items]
    add = [st["cases"][k] for k in UPD if in_run(ALL[k]) and st["cases"][k] not in items]
    print("re-pin in run:", len(upd_in_run), "| add to run:", add, "| still out of run:", [k for k in UPD if not in_run(ALL[k])])
    if not APPLY: print("dry run: nothing written"); return
    res = {"updated": [], "deleted": [], "run_added": None, "run_versions": None}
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
    if bad: json.dump(res, open(RES, "w"), indent=1); sys.exit(f"STOP: {bad}")
    for k in DEL:
        cid = st["cases"][k]; code, d = t.delete_case(cid); t.log("delete_case", cid, code, k)
        print(" del", k, cid, code); res["deleted"].append((k, cid, code))
    if add:
        code, _ = t.call("POST", f"/runs/{RUN}/items", {"selection": {"mode": "ids", "case_ids": add}}); t.log("add_run_items", RUN, code, json.dumps(add))
        res["run_added"] = (add, code)
    if upd_in_run:
        code, d = t.call("POST", f"/runs/{RUN}/items/update-version", {"case_ids": upd_in_run}); t.log("update_run_item_versions", RUN, code, json.dumps(upd_in_run))
        res["run_versions"] = (upd_in_run, code)
    after = {i["case_id"]: i for i in t.get_all(f"/runs/{RUN}/items")}
    res["run_total"] = len(after)
    res["run_check"] = {"added_present": all(a in after for a in add), "lost": sorted(set(items) - set(after)),
                        "not_latest": [c for c in upd_in_run + add if c in after and not after[c].get("is_latest_version")]}
    json.dump(res, open(RES, "w"), indent=1, default=str)
    print(json.dumps(res, default=str)[:1500])


if __name__ == "__main__":
    main()
