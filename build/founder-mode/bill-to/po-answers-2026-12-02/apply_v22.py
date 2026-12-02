#!/usr/bin/env python3
"""Bill To, 2 Dec 2026: write UPDATE-2026-12-02.json to TMS (QA lead: "Named set + new cases (Recommended)"; Chris's answers, PRD v22).
update = PATCH (edit lock: live version_no and updated_by must equal our 1 Dec write, from results-snapshot-after-write-2026-12-01.json);
create = new case in its folder, then added to run 62 (additive); delete = soft delete (restorable). Every write read back. Gates first.
  python3 apply_v22.py           dry run + gates
  python3 apply_v22.py --apply   write"""
import sys, os, json, re, html, subprocess, time
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(f"{H}/.."); T = os.path.abspath(f"{H}/../../../testing-tools"); sys.path.insert(0, T)
sys.path.insert(0, f"{B}/tms-2026-12-01")
from tms_client import TMS, case_payload
import write_tms as W   # render(), plain(), pic_path() of the 1 Dec write
APPLY = "--apply" in sys.argv
E = json.load(open(f"{H}/UPDATE-2026-12-02.json"))["entries"]
work = [c for c in E if c.get("action") in ("update", "create", "delete")]
AFTER = json.load(open(f"{B}/tms-2026-12-01/results-snapshot-after-write-2026-12-01.json"))["case_state"]
LOG = f"{H}/ops-write-2026-12-02.jsonl"; RES = f"{H}/write-result-2026-12-02.json"
SCR = "/tmp/claude-0/-home-user-Manual-test-Cases/06e6c85d-c9b5-5e70-a786-f21cb2d333a2/scratchpad/btv22"
def gates():
    bad = []; e = lambda s: html.escape(s or "", quote=False); P = {}
    for c in work:
        if c["action"] == "delete": continue
        k = c["key"]; t = " ".join([c["title"]] + c["preconditions"] + c["steps"] + [r for b in c["expected"] for r in b["results"]])
        if len(c["title"]) > 80 or ";" in c["title"]: bad.append(f"{k}: title")
        if re.search(r"mark (the|this) test Blocked", t, re.I): bad.append(f"{k}: Blocked line")
        if sorted({b["step"] for b in c["expected"]}) != list(range(1, len(c["steps"]) + 1)): bad.append(f"{k}: step results")
        if "<" in t: bad.append(f"{k}: <")
        if not c.get("refs"): bad.append(f"{k}: refs")
        for p in c.get("pictures") or []:
            if not os.path.exists(W.pic_path(p)): bad.append(f"{k}: picture {p}")
        P[k] = {"fields": {"title": c["title"], "custom_preconds": "<ul>" + "".join(f"<li>{e(p)}</li>" for p in c["preconditions"]) + "</ul>",
                           "custom_steps": "<ol>" + "".join(f"<li>{e(s)}</li>" for s in c["steps"]) + "</ol>",
                           "custom_expected": "".join(f"<p>Step {b['step']}:</p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>" for b in c["expected"]) + f"<p>{e(c['automation'])}</p>"}}
    os.makedirs(f"{SCR}/authoring", exist_ok=True); json.dump(P, open(f"{SCR}/authoring/proposals.json", "w"))
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", SCR, "--sample", "0"], capture_output=True, text=True)
    hard = [l for l in r.stdout.splitlines() if l.startswith("PROBLEM")]; print(r.stdout.splitlines()[0]); bad += hard
    import rule141_gate as G
    bad += [f"Rule 141 {k}: {G.fails(v)}" for k, v in P.items() if G.fails(v)]
    return bad
def main():
    g = gates(); print("gates:", len(g)); [print("  ", x) for x in g[:30]]
    if g: sys.exit("REFUSED")
    from collections import Counter; print("plan:", dict(Counter(c["action"] for c in work)))
    t = TMS(log_path=LOG); skip = []
    for c in work:
        if c["action"] in ("update", "delete"):
            live = t.case(int(c["tms_id"])); live = live.get("data", live); a = AFTER.get(str(c["tms_id"]), {})
            if live.get("version_no") != a.get("version_no") or live.get("updated_by") != 4: skip.append((c["tms_id"], a.get("version_no"), live.get("version_no"), live.get("updated_by")))
    print("edited by anyone since our 1 Dec write (skipped):", skip)
    if not APPLY: print("dry run: nothing written"); return
    skipped = {str(x[0]) for x in skip}
    ids = json.load(open(W.PIC_IDS)) if os.path.exists(W.PIC_IDS) else {}
    for p in sorted({p for c in work for p in c.get("pictures") or []} - set(ids)):
        with open(W.pic_path(p), "rb") as fh:
            r = t.s.post(t.base + "/projects/1/case-images", files={"file": (os.path.basename(p), fh, "image/png")}, timeout=120)
        d = r.json() if r.content else {}; d = d.get("data", d); t.log("upload_case_image", p, r.status_code)
        if r.status_code >= 300 or not d.get("id"): sys.exit(f"picture upload failed {p}")
        ids[p] = d["id"]; json.dump(ids, open(W.PIC_IDS, "w"), indent=1)
    res = json.load(open(RES)) if os.path.exists(RES) else {"updated": [], "created": [], "deleted": [], "skipped": sorted(skipped), "mismatch": [], "run62_added": []}
    done = {str(x) for x in res["updated"]} | {k for k, _ in res["created"]} | {str(x) for x, _ in res["deleted"]}
    for c in work:
        key = str(c.get("tms_id") or c["key"])
        if key in skipped or key in done or c["key"] in done: continue
        if c["action"] == "delete":
            code, _ = t.delete_case(int(c["tms_id"])); res["deleted"].append((c["tms_id"], code)); json.dump(res, open(RES, "w"), indent=1); continue
        body = W.render(c, [(p, ids[p]) for p in c.get("pictures") or []])
        if c["action"] == "update":
            code, d = t.update_case(int(c["tms_id"]), body); cid = int(c["tms_id"])
            if code >= 300: res["mismatch"].append((key, f"update {code}")); break
            res["updated"].append(cid)
        else:
            code, d = t.create_case(int(c["section_id"]), case_payload(template=1, priority=2, type=7, test_layer=1, **body)); d = (d or {}).get("data", d) or {}
            if code >= 300 or not d.get("id"): res["mismatch"].append((c["key"], f"create {code} {json.dumps(d)[:200]}")); break
            cid = d["id"]; res["created"].append((c["key"], cid))
        json.dump(res, open(RES, "w"), indent=1)
        got = t.case(cid); got = got.get("data", got)
        bad = [f for f in ("title", "preconditions", "steps", "expected") if W.plain(got.get(f)) != W.plain(body[f])]
        t.log("verify", cid, 200, "OK" if not bad else "MISMATCH " + ",".join(bad))
        if bad: res["mismatch"].append((c["key"], cid, bad))
        time.sleep(0.05)
    new = [cid for _, cid in res["created"] if cid not in res["run62_added"]]
    if new:
        code, d = t.call("POST", "/runs/62/items", {"case_ids": new}); t.log("add_run_items", 62, code, json.dumps(new))
        if code < 300: res["run62_added"] += new
    json.dump(res, open(RES, "w"), indent=1)
    print({k: len(v) for k, v in res.items()}); print("mismatch:", res["mismatch"])
if __name__ == "__main__": main()
