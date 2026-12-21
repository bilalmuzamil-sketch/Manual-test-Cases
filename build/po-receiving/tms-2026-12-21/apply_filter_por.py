#!/usr/bin/env python3
"""PO and Receiving: apply the pre-send question filter (skill 07 §6.0) to TMS, 21 Dec 2026.

QA lead, 21 Dec 2026: "Filter now, update TMS (Recommended)". Only our own cases written today (write-result-2026-12-21.json) are touched;
none has a result (run 99 created today, held cases were never in it).
  1. every case whose draft now renders differently from TMS is updated (renumbered hold lines, released or rewritten cases);
  2. every draft marked "remove" (a design-version case whose question was settled against the design) is deleted;
  3. run 99 gets every case that is now neither held, nor no_manual, nor removed (union only: nothing is taken out of the run);
  4. Rule 142: tree + every run photographed before and after; run 99's items and results photographed before and after.
Rule 138: readiness check first.  python3 apply_filter_por.py [--apply]   (TMS_API_KEY=dummy; the proxy adds the key)"""
import sys, os, json, re, html, subprocess
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(H); REPO = os.path.abspath(f"{P}/../..")
T = f"{REPO}/build/testing-tools"; sys.path.insert(0, T); sys.path.insert(0, H)
from tms_client import TMS, case_payload
from write_tms_por import render, plain, folder_of
APPLY = "--apply" in sys.argv
R = json.load(open(f"{H}/write-result-2026-12-21.json")); C, PIC, RUN = R["cases"], R["pictures"], R["run"]
D = json.load(open(f"{P}/drafts/ALL-DRAFTS-2026-12-21.json"))
LOG = f"{H}/ops-filter-2026-12-21.jsonl"; STATE = f"{H}/filter-state.json"
st = json.load(open(STATE)) if os.path.exists(STATE) else {"updated": [], "deleted": [], "run_added": False}
save = lambda: json.dump(st, open(STATE, "w"), indent=1)


def photo(t, name):
    tree = []
    def walk(ns, parent):
        for n in ns: tree.append([n["id"], n["name"], parent]); walk(n.get("children") or [], n["id"])
    walk(t.tree(1), None)
    runs = {str(r["id"]): {"name": r.get("name"), "counts": {k: r.get(k) for k in r if k.endswith("_count")}} for r in t.get_all("/projects/1/runs")}
    items = {str(i["case_id"]): {k: i.get(k) for k in ("status_id", "assigned_to", "case_version", "latest_result_id") if k in i}
             for i in t.get_all(f"/runs/{RUN}/items")}
    out = {"tree": tree, "runs": runs, "run99_items": items}; json.dump(out, open(f"{H}/{name}", "w"), indent=1); return out


def main():
    keys = {c["key"] for c in D}
    missing = [k for k in keys if k not in C and not next(c for c in D if c["key"] == k).get("remove")]
    if missing: sys.exit(f"REFUSED: drafts with no TMS case: {missing[:10]}")
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", P, "--sample", "0"], capture_output=True, text=True)
    if r.returncode: print(r.stdout[-3000:]); sys.exit("REFUSED: readiness check failed (Rule 138)")
    t = TMS(log_path=LOG)
    todo_upd, todo_del = [], []
    for c in D:
        cid = C[c["key"]]
        if c.get("remove"): todo_del.append((c["key"], cid)); continue
        body = render(c, [(p, PIC[p]) for p in c.get("pictures", [])])
        got = t.case(cid); got = got.get("data", got)
        diff = [f for f in ("title", "preconditions", "steps", "expected", "refs") if plain(got.get(f)) != plain(body[f])]
        if diff: todo_upd.append((c["key"], cid, body, diff))
    want = {C[c["key"]] for c in D if not c.get("held") and not c.get("no_manual") and not c.get("remove")}
    have = {i["case_id"] for i in t.get_all(f"/runs/{RUN}/items")}
    add = sorted(want - have); stray = sorted(have - want)
    print(f"plan: update {len(todo_upd)} | delete {len(todo_del)} | run {RUN}: add {len(add)}, in run but should not be {len(stray)}")
    for k, cid, _, diff in todo_upd[:400]: print("  update", k, cid, diff)
    for k, cid in todo_del: print("  delete", k, cid)
    if stray: sys.exit(f"REFUSED: cases in run {RUN} that are now held/removed: {stray[:20]} (decide with the QA lead; never remove silently)")
    if not APPLY: print("dry run: nothing written"); return
    if not os.path.exists(f"{H}/filter-photo-before.json"): photo(t, "filter-photo-before.json")
    bad = []
    for k, cid, body, _ in todo_upd:
        if k in st["updated"]: continue
        code, d = t.update_case(cid, case_payload(template=1, priority=2, type=7, test_layer=1, **body))
        got = t.case(cid); got = got.get("data", got)
        miss = [f for f in ("title", "preconditions", "steps", "expected", "refs") if plain(got.get(f)) != plain(body[f])]
        t.log("verify_update", cid, code, f"{k} OK" if not miss and code < 300 else f"{k} MISMATCH {miss}")
        if code >= 300 or miss: bad.append((k, cid, code, miss)); continue
        st["updated"].append(k); save()
    for k, cid in todo_del:
        if k in st["deleted"]: continue
        code, d = t.delete_case(cid); t.log("delete_case", cid, code, k)
        if code >= 300: bad.append((k, cid, code, "delete")); continue
        st["deleted"].append(k); save()
    if add and not st["run_added"]:
        for i in range(0, len(add), 200):
            code, d = t.call("POST", f"/runs/{RUN}/items", {"selection": {"mode": "ids", "case_ids": add[i:i + 200]}}); t.log("run_add_items", RUN, code, f"{len(add[i:i+200])} cases")
            if code >= 300: sys.exit(f"run add failed: {code} {json.dumps(d)[:300]}")
        st["run_added"] = True; save()
    # updated cases already in run 99 move to their new version only when the item has no result (Rule 142)
    items = {i["case_id"]: i for i in t.get_all(f"/runs/{RUN}/items")}
    upd_in_run = [C[k] for k in st["updated"] if C[k] in have and not items[C[k]].get("latest_result_id")]
    if upd_in_run:
        code, d = t.call("POST", f"/runs/{RUN}/items/update-version", {"case_ids": upd_in_run}); t.log("update_run_item_versions", RUN, code, json.dumps(upd_in_run))
    have2 = set(items)
    print("bad:", bad[:20], "| run items", len(have2), "missing", len(want - have2), "extra", len(have2 - want))
    b = json.load(open(f"{H}/filter-photo-before.json")); a = photo(t, "filter-photo-after.json")
    bt, at = {tuple(x) for x in b["tree"]}, {tuple(x) for x in a["tree"]}
    runs_changed = [rid for rid, v in b["runs"].items() if rid != str(RUN) and a["runs"].get(rid) != v]
    items_changed = [cid for cid, v in b["run99_items"].items() if a["run99_items"].get(cid) != v]
    print("Rule 142: tree lost", sorted(bt - at)[:5], "added", sorted(at - bt)[:5], "| other runs changed", runs_changed[:10],
          "| run 99 existing items changed", items_changed[:10], "| new items", len(set(a["run99_items"]) - set(b["run99_items"])))
    json.dump({"updated": st["updated"], "deleted": st["deleted"], "run_added": add, "bad": bad,
               "rule142": {"tree_lost": sorted(bt - at), "tree_added": sorted(at - bt), "runs_changed": runs_changed, "run99_items_changed": items_changed}},
              open(f"{H}/filter-result-2026-12-21.json", "w"), indent=1)


if __name__ == "__main__":
    main()
