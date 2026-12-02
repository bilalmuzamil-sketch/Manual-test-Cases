#!/usr/bin/env python3
"""Write UPDATE-V24-2026-12-02.json (PRD v23/v24). Lock: live version_no/updated_by must equal results-snapshot-after-write-2026-12-02.json.
restore = POST /cases/{id}/restore, then update. Run 62 kept in step: updated items moved to latest, restored case added, deleted removed.
  python3 apply_v24.py [--apply]"""
import sys, os, json, re, html, subprocess, time
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.abspath(f"{H}/../../../testing-tools"); sys.path.insert(0, T); sys.path.insert(0, os.path.abspath(f"{H}/../tms-2026-12-01"))
from tms_client import TMS
import write_tms as W
APPLY = "--apply" in sys.argv
E = json.load(open(f"{H}/UPDATE-V24-2026-12-02.json"))["entries"]
AFTER = json.load(open(f"{H}/results-snapshot-after-write-2026-12-02.json"))["case_state"]
LOG = f"{H}/ops-write-v24-2026-12-02.jsonl"; RES = f"{H}/write-result-v24-2026-12-02.json"
SCR = "/tmp/claude-0/-home-user-Manual-test-Cases/06e6c85d-c9b5-5e70-a786-f21cb2d333a2/scratchpad/btv24"
def gates():
    e = lambda s: html.escape(s or "", quote=False); P = {}; bad = []
    for c in E:
        if c["action"] == "delete": continue
        k = str(c["tms_id"]); t = " ".join([c["title"]] + c["preconditions"] + c["steps"] + [r for b in c["expected"] for r in b["results"]])
        if len(c["title"]) > 80 or ";" in c["title"]: bad.append(f"{k}: title")
        if sorted({b["step"] for b in c["expected"]}) != list(range(1, len(c["steps"]) + 1)): bad.append(f"{k}: step results")
        if "<" in t: bad.append(f"{k}: <")
        P[k] = {"fields": {"title": c["title"], "custom_preconds": "<ul>" + "".join(f"<li>{e(p)}</li>" for p in c["preconditions"]) + "</ul>",
                           "custom_steps": "<ol>" + "".join(f"<li>{e(s)}</li>" for s in c["steps"]) + "</ol>",
                           "custom_expected": "".join(f"<p>Step {b['step']}:</p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>" for b in c["expected"]) + f"<p>{e(c['automation'])}</p>"}}
    os.makedirs(f"{SCR}/authoring", exist_ok=True); json.dump(P, open(f"{SCR}/authoring/proposals.json", "w"))
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", SCR, "--sample", "0"], capture_output=True, text=True)
    print(r.stdout.splitlines()[0]); bad += [l for l in r.stdout.splitlines() if l.startswith("PROBLEM")]
    import rule141_gate as G; bad += [f"141 {k}" for k, v in P.items() if G.fails(v)]
    return bad
def main():
    g = gates(); print("gates:", len(g), g[:10])
    if g: sys.exit("REFUSED")
    t = TMS(log_path=LOG); skip = []
    for c in E:
        live = t.case(c["tms_id"]); live = live.get("data", live); a = AFTER.get(str(c["tms_id"]), {})
        if c["action"] == "restore":
            ours = any(json.loads(l).get("op") == "delete_case" and json.loads(l).get("target") == c["tms_id"] for l in open(f"{H}/ops-write-2026-12-02.jsonl"))
            if not (live.get("deleted_at") and live.get("updated_by") == 4 and ours): skip.append((c["tms_id"], "restore refused", live.get("deleted_at"), live.get("updated_by")))
            continue
        if live.get("version_no") != a.get("version_no") or live.get("updated_by") != 4: skip.append((c["tms_id"], a.get("version_no"), live.get("version_no"), live.get("updated_by"), live.get("deleted_at")))
    print("changed since our 2 Dec write (skipped):", skip)
    if not APPLY: print("dry run"); return
    sk = {x[0] for x in skip}; res = {"updated": [], "restored": [], "deleted": [], "mismatch": []}
    for c in E:
        cid = c["tms_id"]
        if cid in sk: continue
        if c["action"] == "delete":
            code, _ = t.delete_case(cid); res["deleted"].append((cid, code)); continue
        if c["action"] == "restore":
            code, d = t.call("POST", f"/cases/{cid}/restore"); t.log("restore_case", cid, code); res["restored"].append((cid, code))
            if code >= 300: res["mismatch"].append((cid, f"restore {code} {str(d)[:200]}")); continue
        ids = json.load(open(W.PIC_IDS)); missing = [p for p in c.get("pictures") or [] if p not in ids]
        if missing: res["mismatch"].append((cid, f"picture not uploaded {missing}")); continue
        body = W.render(c, [(p, ids[p]) for p in c.get("pictures") or []])   # the same pictures the case was written with
        code, d = t.update_case(cid, body)
        if code >= 300: res["mismatch"].append((cid, f"update {code}")); continue
        res["updated"].append(cid)
        got = t.case(cid); got = got.get("data", got)
        bad = [f for f in ("title", "preconditions", "steps", "expected") if W.plain(got.get(f)) != W.plain(body[f])]
        t.log("verify", cid, 200, "OK" if not bad else "MISMATCH " + ",".join(bad))
        if bad: res["mismatch"].append((cid, bad))
        time.sleep(0.05)
    items = {i["case_id"]: i for i in t.get_all("/runs/62/items")}
    if any(i.get("latest_result") or i.get("current_status") not in (3, None) for i in items.values()): res["mismatch"].append("run 62 has results: not touched")
    else:
        rest = [cid for cid, code in res["restored"] if code < 300 and cid not in items]
        if rest: code, d = t.call("POST", "/runs/62/items", {"selection": {"mode": "ids", "case_ids": rest}}); t.log("add_run_items", 62, code, json.dumps(rest)); res["run62_added"] = (rest, code)
        upd = [c for c in res["updated"] if c in items]
        if upd: code, d = t.call("POST", "/runs/62/items/update-version", {"case_ids": upd}); t.log("update_run_item_versions", 62, code, json.dumps(upd)); res["run62_versions"] = (len(upd), code, d)
        dels = [c for c, code in res["deleted"] if c in items]
        if dels: code, d = t.call("DELETE", "/runs/62/items", {"case_ids": dels}); t.log("remove_run_items", 62, code, json.dumps(dels)); res["run62_removed"] = (dels, code)
    json.dump(res, open(RES, "w"), indent=1, default=str); print({k: (len(v) if isinstance(v, list) else v) for k, v in res.items()})
if __name__ == "__main__": main()
