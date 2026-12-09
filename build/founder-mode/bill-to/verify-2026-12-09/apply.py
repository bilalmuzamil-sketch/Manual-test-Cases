#!/usr/bin/env python3
"""Bill To FULL source verification, 9 Dec 2026 (QA lead: "Full pass (Recommended)"). DRAFTS-MERGED.json from workers A-D.
--set main = every draft except the 11 Internal Work Orders cases; --set iwo = those 11 (needs the QA lead's decision; 10005187 is Vladimir's).
Run 62: EVERY new case is added (held ones too, QA lead 9 Dec: the run holds the whole library); updated cases move to their latest version.
Based on: Bill To named set, 8 Dec 2026 (QA lead: "Named set (Recommended)"): Chris Ward's Slack answers to Nikola Milosevic (5 points) and PRD v26.
DRAFTS.json: 2 updates (full rewrites of our cases 10000792, 10005480) and 6 new cases. Edit lock: live version_no must equal
tms-live-2026-12-08.json. Gates: Bill To draft gates, Rule 138 readiness, Rule 141, one field per step. Rule 142: run snapshots before/after
(around this script). Run 62: new cases that are not on HOLD are added; updated cases move to their latest version (status and results stay).
  python3 apply_slack.py [--apply]"""
import sys, os, json, subprocess, html, re
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(H); REPO = os.path.abspath(f"{B}/../../..")
T = f"{REPO}/build/testing-tools"; sys.path.insert(0, T); sys.path.insert(0, f"{B}/tms-2026-12-01")
from tms_client import TMS, case_payload
import write_tms as W
APPLY = "--apply" in sys.argv
SET = next((a.split("=")[1] for a in sys.argv if a.startswith("--set=")), "main")
_all = json.load(open(f"{H}/DRAFTS-MERGED.json"))["new"]
D = [c for c in _all if bool(c.get("recommend_section_id")) == (SET == "iwo") and not c.get("needs_permission")]  # 10005187: QA lead "No, leave it"
print("set", SET, len(D), "drafts")
LIVE = {c["id"]: c for c in json.load(open(f"{H}/tms-live-2026-12-09.json"))}
PIC_IDS = f"{B}/tms-2026-12-01/picture-ids.json"; LOG = f"{H}/ops-write-2026-12-09.jsonl"; RES = f"{H}/write-result-2026-12-09-{SET}.json"
SCR = "/tmp/claude-0/-home-user-Manual-test-Cases/06e6c85d-c9b5-5e70-a786-f21cb2d333a2/scratchpad/bt-verify-1209"
RUN = 62
e = lambda s: html.escape(s or "", quote=False)
pic = lambda p: p if p.startswith("build/") else f"build/founder-mode/bill-to/{p}"


def gates():
    W.D = D; bad = W.gates(); P = {}
    for c in D:
        P[c["key"]] = {"fields": {"title": c["title"], "custom_preconds": "<ul>" + "".join(f"<li>{e(p)}</li>" for p in c["preconditions"]) + "</ul>",
                                  "custom_steps": "<ol>" + "".join(f"<li>{e(s)}</li>" for s in c["steps"]) + "</ol>",
                                  "custom_expected": "".join(f"<p>Step {b['step']}:</p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>" for b in c["expected"]) + f"<p>{e(c['automation'])}</p>"}}
    os.makedirs(f"{SCR}/authoring", exist_ok=True); json.dump(P, open(f"{SCR}/authoring/proposals.json", "w"))
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", SCR, "--sample", "4"], capture_output=True, text=True)
    open(f"{H}/readiness-2026-12-09-{SET}.txt", "w").write(r.stdout); print(r.stdout.splitlines()[0])
    bad += [l for l in r.stdout.splitlines() if l.startswith("PROBLEM")]
    import rule141_gate as G; bad += [f"141 {k}" for k, v in P.items() if G.fails(v)]
    bad += [f"{c['key']}: several fields in one step" for c in D for s in c["steps"] if re.match(r'^(Fill in|Enter) ', s) and len(re.findall(r'"[^"]*"', s)) >= 2]
    return bad


def main():
    g = gates(); print("gates:", len(g), g[:20])
    if g: sys.exit("REFUSED")
    t = TMS(log_path=LOG)
    lock = []
    for c in D:
        if c.get("tms_id"):
            live = t.case(c["tms_id"]); live = live.get("data", live)
            if live["version_no"] != LIVE[c["tms_id"]]["version_no"]: lock.append((c["tms_id"], live["version_no"], live["updated_by"]))
    print("edited since the export (stop):", lock)
    if lock: sys.exit("REFUSED")
    if not APPLY: print("dry run: nothing written"); return
    ids = json.load(open(PIC_IDS))
    for p in sorted({pic(p) for c in D for p in c.get("pictures") or []}):
        if p in ids: continue
        with open(f"{REPO}/{p}", "rb") as fh:
            r = t.s.post(t.base + "/projects/1/case-images", files={"file": (os.path.basename(p), fh, "image/png")}, timeout=120)
        d = r.json() if r.content else {}; d = d.get("data", d); t.log("upload_case_image", p, r.status_code)
        if r.status_code >= 300 or not d.get("id"): sys.exit(f"upload failed {p}")
        ids[p] = d["id"]; json.dump(ids, open(PIC_IDS, "w"), indent=1)
    res = {"updated": [], "created": [], "mismatch": [], "moved": []}
    for c in D:
        if SET == "iwo" and c.get("recommend_section_id"):
            mc, _ = t.move_case(c["tms_id"], c["recommend_section_id"]); res["moved"].append((c["tms_id"], c["recommend_section_id"], mc))
        body = W.render(c, [(pic(p), ids[pic(p)]) for p in c.get("pictures") or []])
        if c.get("tms_id"):
            cid = c["tms_id"]; code, _ = t.update_case(cid, body)
            if code >= 300: res["mismatch"].append((c["key"], code)); continue
            res["updated"].append(cid)
        else:
            code, d = t.create_case(c["section_id"], case_payload(template=1, priority=2, type=7, test_layer=1, **body)); d = (d or {}).get("data", d) or {}
            if code >= 300 or not d.get("id"): res["mismatch"].append((c["key"], code)); continue
            cid = d["id"]; res["created"].append((c["key"], cid))
        got = t.case(cid); got = got.get("data", got)
        bad = [f for f in ("title", "preconditions", "steps", "expected") if W.plain(got.get(f)) != W.plain(body[f])]
        t.log("verify", cid, 200, "OK" if not bad else "MISMATCH " + ",".join(bad))
        if bad: res["mismatch"].append((c["key"], cid, bad))
    items = {i["case_id"] for i in t.get_all(f"/runs/{RUN}/items")}
    add = [cid for k, cid in res["created"] if cid not in items]
    if add:
        code, _ = t.call("POST", f"/runs/{RUN}/items", {"selection": {"mode": "ids", "case_ids": add}}); t.log("add_run_items", RUN, code, json.dumps(add)); res["run_added"] = (add, code)
    upd = [c for c in res["updated"] if c in items]
    miss = [c for c in res["updated"] if c not in items]
    if miss:
        code, _ = t.call("POST", f"/runs/{RUN}/items", {"selection": {"mode": "ids", "case_ids": miss}}); t.log("add_run_items", RUN, code, json.dumps(miss)); res["run_added_updated"] = (miss, code)
    if upd:
        code, _ = t.call("POST", f"/runs/{RUN}/items/update-version", {"case_ids": upd}); t.log("update_run_item_versions", RUN, code, json.dumps(upd)); res["run_versions"] = (upd, code)
    res["run_total"] = len(t.get_all(f"/runs/{RUN}/items"))
    json.dump(res, open(RES, "w"), indent=1, default=str)
    print({k: (len(v) if isinstance(v, list) else v) for k, v in res.items()}, res["mismatch"][:10])


if __name__ == "__main__":
    main()
