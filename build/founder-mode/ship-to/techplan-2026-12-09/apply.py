#!/usr/bin/env python3
"""Ship To, 9 Dec 2026: updated tech plan (8 Dec, PRD v25) + PRD v26 + Verify Phase tasks. 2 full rewrites (10005929, 10005930) and 6 new cases.
Based on the earlier pass script: Ship To named set 2, 7 Dec 2026 evening (QA lead: "Named set (Recommended)"): Chris Ward's answers 16-25, PRD v23.
DRAFTS-2026-12-07.json: 32 updates (full rewrites) and 21 new cases. no_manual drafts go to "Not runnable by a manual tester".
Edit lock: each updated case's live version_no must equal tms-live-2026-12-07.json. Gates: Bill To draft gates, Rule 138 readiness,
Rule 141. Rule 142: snapshot runs before/after (done around this script). Run 70 kept in step: every Ship To case that is not held and
not in the not-runnable folder is in the run; a case leaving the run is removed only if its run entry has no result.
  python3 apply_answers.py [--apply]"""
import sys, os, json, subprocess, html
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.abspath(f"{H}/.."); REPO = os.path.abspath(f"{S}/../../..")
T = f"{REPO}/build/testing-tools"; sys.path.insert(0, T); sys.path.insert(0, f"{REPO}/build/founder-mode/bill-to/tms-2026-12-01")
from tms_client import TMS, case_payload
import write_tms as W
APPLY = "--apply" in sys.argv
_raw = json.load(open(f"{H}/DRAFTS.json")); D = _raw if isinstance(_raw, list) else (_raw.get("cases") or _raw.get("drafts"))
LIVE = {c["id"]: c for c in json.load(open(f"{H}/tms-live-2026-12-09.json"))}
R0 = json.load(open(f"{S}/tms-2026-12-07/write-result-2026-12-07.json")); FOLD = R0["folders"]
CREATED = dict(R0["created"]); CREATED.update(dict(json.load(open(f"{S}/answers-2026-12-07/write-result-2026-12-07.json"))["created"])); CREATED.update(dict(json.load(open(f"{S}/answers2-2026-12-07/write-result-2026-12-07.json"))["created"])); A8 = f"{S}/../answers-2026-12-08"
for _p in ("ship-to", "ship-to-v25", "ship-to-q28"): CREATED.update(dict(json.load(open(f"{A8}/{_p}/write-result-2026-12-07.json"))["created"]))
NMF = "Founder Mode (September 2026) > Ship To > Not runnable by a manual tester"
FD = json.load(open(f"{S}/tms-2026-12-07/FINAL-DRAFTS.json"))
PIC_IDS = f"{S}/tms-2026-12-07/picture-ids.json"; LOG = f"{H}/ops-write-2026-12-09.jsonl"; RES = f"{H}/write-result-2026-12-09.json"
SCR = "/tmp/claude-0/-home-user-Manual-test-Cases/06e6c85d-c9b5-5e70-a786-f21cb2d333a2/scratchpad/st-techplan-1209"
RUN = 70
e = lambda s: html.escape(s or "", quote=False)


def gates():
    W.D = D; bad = W.gates(); P = {}
    for c in D:
        P[c["key"]] = {"fields": {"title": c["title"], "custom_preconds": "<ul>" + "".join(f"<li>{e(p)}</li>" for p in c["preconditions"]) + "</ul>",
                                  "custom_steps": "<ol>" + "".join(f"<li>{e(s)}</li>" for s in c["steps"]) + "</ol>",
                                  "custom_expected": "".join(f"<p>Step {b['step']}:</p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>" for b in c["expected"]) + f"<p>{e(c['automation'])}</p>"}}
    os.makedirs(f"{SCR}/authoring", exist_ok=True); json.dump(P, open(f"{SCR}/authoring/proposals.json", "w"))
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", SCR, "--sample", "6"], capture_output=True, text=True)
    open(f"{H}/readiness-2026-12-09.txt", "w").write(r.stdout); print(r.stdout.splitlines()[0])
    NM = {c["key"] for c in D if c.get("no_manual")}
    bad += [l for l in r.stdout.splitlines() if l.startswith("PROBLEM") and not (": not manual:" in l and l.split()[1].rstrip(":") in NM)]
    import rule141_gate as G; bad += [f"141 {k}" for k, v in P.items() if G.fails(v)]
    return bad


def main():
    g = gates(); print("gates:", len(g), g[:20])
    if g: sys.exit("REFUSED")
    t = TMS(log_path=LOG)
    lock = []
    for c in D:
        if c["action"] == "update":
            live = t.case(c["tms_id"]); live = live.get("data", live)
            if live["version_no"] != LIVE[c["tms_id"]]["version_no"]: lock.append((c["tms_id"], live["version_no"], live["updated_by"]))
    print("edited since the export (stop):", lock)
    if lock: sys.exit("REFUSED")
    if not APPLY: print("dry run: nothing written"); return
    ids = json.load(open(PIC_IDS))
    for p in sorted({p for c in D for p in c.get("pictures") or []}):
        if p in ids: continue
        with open(f"{REPO}/{p}", "rb") as fh:
            r = t.s.post(t.base + "/projects/1/case-images", files={"file": (os.path.basename(p), fh, "image/png")}, timeout=120)
        d = r.json() if r.content else {}; d = d.get("data", d); t.log("upload_case_image", p, r.status_code)
        if r.status_code >= 300 or not d.get("id"): sys.exit(f"upload failed {p}")
        ids[p] = d["id"]; json.dump(ids, open(PIC_IDS, "w"), indent=1)
    res = {"updated": [], "created": [], "moved": [], "mismatch": []}
    for c in D:
        body = W.render(c, [(p, ids[p]) for p in c.get("pictures") or []])
        sec = FOLD[NMF if c.get("no_manual") else c["folder_path"]]
        if c["action"] == "update":
            cid = c["tms_id"]; code, _ = t.update_case(cid, body)
            if code >= 300: res["mismatch"].append((c["key"], code)); continue
            if LIVE[cid]["section_id"] != sec:
                mc, _ = t.move_case(cid, sec); res["moved"].append((cid, sec, mc))
            res["updated"].append(cid)
        else:
            code, d = t.create_case(sec, case_payload(template=1, priority=2, type=7, test_layer=1, **body)); d = (d or {}).get("data", d) or {}
            if code >= 300 or not d.get("id"): res["mismatch"].append((c["key"], code)); continue
            cid = d["id"]; res["created"].append((c["key"], cid))
        got = t.case(cid); got = got.get("data", got)
        bad = [f for f in ("title", "preconditions", "steps", "expected") if W.plain(got.get(f)) != W.plain(body[f])]
        t.log("verify", cid, 200, "OK" if not bad else "MISMATCH " + ",".join(bad))
        if bad: res["mismatch"].append((c["key"], cid, bad))
    # run 70 in step
    state = {}
    for c in FD:
        state[c.get("tms_id") or CREATED[c["key"]]] = c
    for c in D:
        cid = c["tms_id"] or dict(res["created"]).get(c["key"])
        if cid: state[cid] = c
    want = {cid for cid, c in state.items() if not c.get("held") and not c.get("no_manual")}
    items = {i["case_id"]: i for i in t.get_all(f"/runs/{RUN}/items")}
    add = sorted(want - set(items)); drop = sorted(set(items) - want)
    keep_drop = [c for c in drop if items[c].get("latest_result") or items[c].get("current_status") not in (None, 3)]
    drop = [c for c in drop if c not in keep_drop]
    if add:
        code, _ = t.call("POST", f"/runs/{RUN}/items", {"selection": {"mode": "ids", "case_ids": add}}); t.log("add_run_items", RUN, code, json.dumps(add)); res["run_added"] = (add, code)
    if drop:
        code, _ = t.call("DELETE", f"/runs/{RUN}/items", {"case_ids": drop}); t.log("remove_run_items", RUN, code, json.dumps(drop)); res["run_removed"] = (drop, code)
    res["run_kept_with_result"] = keep_drop
    upd = [c for c in res["updated"] if c in items and c not in drop]
    if upd:
        code, _ = t.call("POST", f"/runs/{RUN}/items/update-version", {"case_ids": upd}); t.log("update_run_item_versions", RUN, code, json.dumps(upd)); res["run_versions"] = (upd, code)
    res["run_total"] = len(t.get_all(f"/runs/{RUN}/items"))
    json.dump(res, open(RES, "w"), indent=1, default=str)
    if not res["mismatch"]:
        newid = dict(res["created"]); byk = {c["key"]: c for c in D}
        out = []
        for c in FD:
            if c["key"] in byk: c = dict(byk.pop(c["key"])); c["tms_id"] = c["tms_id"] or CREATED.get(c["key"])
            out.append(c)
        for k, c in byk.items(): c = dict(c); c["tms_id"] = newid[k]; out.append(c)
        json.dump(out, open(f"{S}/tms-2026-12-07/FINAL-DRAFTS.json", "w"), indent=1, ensure_ascii=False); print("FINAL-DRAFTS:", len(out))
    print({k: (len(v) if isinstance(v, list) else v) for k, v in res.items()}, res["mismatch"][:10])


if __name__ == "__main__":
    main()
