#!/usr/bin/env python3
"""Prove a TestRail -> TMS case sync did not touch any test result in TMS.

QA lead, 2026-11-04: syncs must "not reset the progress/pass/fail etc marking and comments for the results
of those test runs in TMS". Take a snapshot BEFORE the sync and one AFTER, then compare. Read-only.

    python3 tms_results_snapshot.py snap --section 19397 --out /tmp/tms/before.json
    python3 tms_results_snapshot.py snap --section 19397 --out /tmp/tms/after.json
    python3 tms_results_snapshot.py compare /tmp/tms/before.json /tmp/tms/after.json   # exit 1 if anything changed

`--section` is a TestRail folder; its whole subtree's cases (mapped to TMS numbers) are tracked in EVERY TMS
run. Per run item it records status, latest result, assignee and pinned case version; per result: status,
comment, defects and timestamp. Run totals are recorded for every run that holds one of the cases.
"""
import argparse, time
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tms_client import TMS  # noqa: E402
try:   # the TestRail-era helpers (TMS session's tms_sync.py); not needed for --tms-section (1 Dec 2026: TMS replaces TestRail, Rule 142)
    from tms_sync import TestRail, id_map, section_map, tms_subtree  # noqa: E402
except ImportError:
    section_map = None


def tms_folder_cases(tms, folder):
    """TMS case numbers in TMS folder `folder` and every folder under it (TMS ids, no TestRail mapping)."""
    want, stack = set(), list(tms.tree(1))
    def walk(nodes, inside):
        for n in nodes:
            ins = inside or n["id"] == folder
            if ins: want.add(n["id"])
            walk(n.get("children", []), ins)
    walk(stack, False)
    if not want: raise SystemExit("TMS folder %s not found" % folder)
    ids = set()
    for sid in want:
        ids |= {c["id"] for c in tms.get_all("/projects/1/cases", {"section_id": sid})}
    return ids


def tracked_cases(tms, section):
    """TMS case numbers in the TMS mirror of the TestRail folder `section` (whole subtree)."""
    root = section_map().get(section, section)
    ids = set()
    for sid in tms_subtree(tms, root):
        ids |= {c["id"] for c in tms.get_all("/projects/1/cases", {"section_id": sid})}
    return ids


def all_items(tms, rid):
    """Every item of a run, 4 pages at a time (25 Dec 2026: one page at a time took ~12 minutes with four 14,000-item nightly runs).
    The number read must equal the total TMS reports, or it raises: nothing is left out silently."""
    get = lambda p: tms.ok("GET", "/runs/%d/items" % rid, params={"page": p, "per_page": 250})
    d = get(1); total, out = d["meta"]["total"], list(d["data"])
    pages = range(2, (total + 249) // 250 + 1)
    with ThreadPoolExecutor(4) as ex:
        for x in ex.map(get, pages): out += x["data"]
    if len({i["id"] for i in out}) != total: raise RuntimeError("run %d: read %d of %d items" % (rid, len({i["id"] for i in out}), total))
    return out


def snap(section, out, tms_folder=None, state_ids=None):
    tms = TMS()
    cases = tms_folder_cases(tms, tms_folder) if tms_folder else tracked_cases(tms, section)
    s = {"section": section, "tms_folder": tms_folder, "cases": sorted(cases), "runs": {}, "items": {},
         "case_state": {}}   # 1 Dec 2026 (Rule 142): each case's version, editor and time, so a person's edit made meanwhile is caught
    def state(cid):   # 24 Dec 2026: 8 at a time (one by one took ~16 minutes for 1,300 cases)
        c = tms.case(cid); c = c.get("data", c)
        return str(cid), {k: c.get(k) for k in ("version_no", "updated_by", "updated_at", "section_id", "deleted_at")}
    with ThreadPoolExecutor(8) as ex:
        s["case_state"].update(ex.map(state, sorted(set(state_ids) if state_ids else cases)))   # 29 Dec 2026: --state-ids = only the cases about to be written; a failed read raises, so nothing is left out silently
    for r in tms.get_all("/projects/1/runs"):
        hit = False; t0 = time.time()
        for it in all_items(tms, r["id"]):
            if it["case_id"] not in cases:
                continue
            hit = True
            rec = {"run": r["id"], "case": it["case_id"], "status": it["current_status"],
                   "latest": it["latest_result"], "assigned_to": it["assigned_to"],
                   "case_version_id": it["case_version_id"], "results": []}
            if it["latest_result"]:
                rec["results"] = [{k: x.get(k) for k in ("id", "status", "comment", "defects", "created_at", "created_by")}
                                  for x in tms.get_all("/run-items/%d/results" % it["id"])]
            s["items"][str(it["id"])] = rec
        print("  run %d read in %.0fs" % (r["id"], time.time() - t0), flush=True)
        if hit:
            s["runs"][str(r["id"])] = {"name": r["name"], "counts": r["counts"], "is_closed": r["is_closed"]}
    json.dump(s, open(out, "w"))
    n = sum(len(v["results"]) for v in s["items"].values())
    print("snapshot %s: %d cases, %d runs, %d run items, %d results" % (out, len(cases), len(s["runs"]), len(s["items"]), n))


def compare(a, b):
    A, B = json.load(open(a)), json.load(open(b))
    bad = []
    for iid, x in A["items"].items():
        y = B["items"].get(iid)
        if y is None:
            bad.append("run item %s (case %s, run %s) disappeared" % (iid, x["case"], x["run"]))
            continue
        for k in ("status", "latest", "assigned_to"):
            if x[k] != y[k]:
                bad.append("run item %s (case %s, run %s): %s %r -> %r" % (iid, x["case"], x["run"], k, x[k], y[k]))
        before = {r["id"]: r for r in x["results"]}
        after = {r["id"]: r for r in y["results"]}
        for rid, r in before.items():
            if rid not in after:
                bad.append("result %s on case %s (run %s) disappeared" % (rid, x["case"], x["run"]))
            elif r != after[rid]:
                bad.append("result %s on case %s (run %s) changed" % (rid, x["case"], x["run"]))
    for rid, r in A["runs"].items():
        if B["runs"].get(rid, {}).get("counts") != r["counts"]:
            bad.append("run %s '%s' totals %s -> %s" % (rid, r["name"], r["counts"], B["runs"].get(rid, {}).get("counts")))
    for cid, x in A.get("case_state", {}).items():
        y = B.get("case_state", {}).get(cid)
        if y and x != y:
            bad.append("case %s changed: %r -> %r (expected only if WE edited it; check the op log)" % (cid, x, y))
    new_results = sum(len(v["results"]) for v in B["items"].values()) - sum(len(v["results"]) for v in A["items"].values())
    pinned = sum(1 for i, x in A["items"].items() if i in B["items"] and x["case_version_id"] != B["items"][i]["case_version_id"])
    print("compared %d run items: %d problem(s); results added meanwhile: %d; run items now pointing at a newer case version: %d"
          % (len(A["items"]), len(bad), new_results, pinned))
    for x in bad[:50]:
        print("  ", x)
    return 1 if bad else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s1 = sub.add_parser("snap")
    s1.add_argument("--section", type=int)
    s1.add_argument("--tms-section", type=int, help="a TMS folder id (whole subtree); use instead of --section")
    s1.add_argument("--state-ids", help="comma list: read version and editor of only these cases (the ones about to be written)")
    s1.add_argument("--out", required=True)
    s2 = sub.add_parser("compare")
    s2.add_argument("a")
    s2.add_argument("b")
    a = ap.parse_args()
    sys.exit(snap(a.section, a.out, getattr(a, "tms_section", None), [int(x) for x in a.state_ids.split(",")] if a.state_ids else None) if a.cmd == "snap" else compare(a.a, a.b))
