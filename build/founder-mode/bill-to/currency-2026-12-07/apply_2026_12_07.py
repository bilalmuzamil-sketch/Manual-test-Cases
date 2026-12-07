#!/usr/bin/env python3
"""Bill To named set, 7 Dec 2026 (QA lead: "Named set (Recommended)").
NAMED-SET-2026-12-07.json: 5 new cases (D21 + 4 "Design:") and new design pictures added to 6 cases we created (only the picture block and
the "Last checked" date change on those). Edit lock: each existing case's live version_no must equal the 7 Dec export
(scratchpad billto_live_2026-12-07.json copied to live-before-2026-12-07.json). Rule 138 readiness check and Rule 141 gate on the new cases.
Rule 142: snapshot every run holding a Bill To case before and after (run_write.sh), compare. Run 62: new cases added, updated cases'
items moved to the latest version (status and results stay).
  python3 apply_2026_12_07.py [--apply]"""
import sys, os, json, re, html, subprocess, time
H = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(f"{H}/../../../.."); T = f"{REPO}/build/testing-tools"
sys.path.insert(0, T); sys.path.insert(0, os.path.abspath(f"{H}/../tms-2026-12-01"))
from tms_client import TMS, case_payload
import write_tms as W
APPLY = "--apply" in sys.argv
N = json.load(open(f"{H}/NAMED-SET-2026-12-07.json"))
LIVE = json.load(open(f"{H}/live-before-2026-12-07.json"))
PIC_IDS = f"{H}/../tms-2026-12-01/picture-ids.json"
LOG = f"{H}/ops-write-2026-12-07.jsonl"; RES = f"{H}/write-result-2026-12-07.json"
SCR = "/tmp/claude-0/-home-user-Manual-test-Cases/06e6c85d-c9b5-5e70-a786-f21cb2d333a2/scratchpad/bt1207"
e = lambda s: html.escape(s or "", quote=False)


def gates():
    W.D = N["new"]; bad = W.gates(); P = {}
    for c in N["new"]:
        P[c["key"]] = {"fields": {"title": c["title"], "custom_preconds": "<ul>" + "".join(f"<li>{e(p)}</li>" for p in c["preconditions"]) + "</ul>",
                                  "custom_steps": "<ol>" + "".join(f"<li>{e(s)}</li>" for s in c["steps"]) + "</ol>",
                                  "custom_expected": "".join(f"<p>Step {b['step']}:</p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>" for b in c["expected"]) + f"<p>{e(c['automation'])}</p>"}}
    os.makedirs(f"{SCR}/authoring", exist_ok=True); json.dump(P, open(f"{SCR}/authoring/proposals.json", "w"))
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", SCR, "--sample", "0"], capture_output=True, text=True)
    print(r.stdout.splitlines()[0] if r.stdout else r.stderr[:300]); bad += [l for l in r.stdout.splitlines() if l.startswith("PROBLEM")]
    import rule141_gate as G; bad += [f"141 {k}" for k, v in P.items() if G.fails(v)]
    for cid in N["add_pictures"]:
        for p in N["add_pictures"][cid]:
            if not os.path.exists(f"{REPO}/{p}"): bad.append(f"{cid}: picture missing {p}")
    return bad


def add_pics(pre, pics):
    blk = "".join(f"<p>{e(os.path.basename(p))}</p><p><img src=\"/api/v1/attachments/{aid}\" alt=\"{e(os.path.basename(p))}\" /></p>" for p, aid in pics)
    return pre + blk if "<strong>Attached pictures</strong>" in pre else pre + "<p><strong>Attached pictures</strong></p>" + blk


def main():
    g = gates(); print("gates:", len(g), g[:20])
    if g: sys.exit("REFUSED")
    t = TMS(log_path=LOG)
    lock = []
    for cid in N["add_pictures"]:
        live = t.case(int(cid)); live = live.get("data", live)
        if live["version_no"] != LIVE[cid]["version_no"]: lock.append((cid, LIVE[cid]["version_no"], live["version_no"], live["updated_by"]))
    print("edited since the 7 Dec export (stop):", lock)
    if lock: sys.exit("REFUSED: re-read those cases first")
    if not APPLY: print("dry run: nothing written"); return
    ids = json.load(open(PIC_IDS))
    for p in sorted({p for c in N["new"] for p in c["pictures"]} | {p for v in N["add_pictures"].values() for p in v}):
        if p in ids: continue
        with open(f"{REPO}/{p}", "rb") as fh:
            r = t.s.post(t.base + "/projects/1/case-images", files={"file": (os.path.basename(p), fh, "image/png")}, timeout=120)
        d = r.json() if r.content else {}; d = d.get("data", d); t.log("upload_case_image", p, r.status_code)
        if r.status_code >= 300 or not d.get("id"): sys.exit(f"upload failed {p} {r.status_code}")
        ids[p] = d["id"]; json.dump(ids, open(PIC_IDS, "w"), indent=1)
    res = {"created": [], "updated": [], "mismatch": []}
    for c in N["new"]:
        body = W.render(c, [(p, ids[p]) for p in c["pictures"]])
        code, d = t.create_case(c["section_id"], case_payload(template=1, priority=2, type=7, test_layer=1, **body))
        d = (d or {}).get("data", d) or {}
        if code >= 300 or not d.get("id"): res["mismatch"].append((c["key"], code)); continue
        cid = d["id"]; res["created"].append((c["key"], cid))
        got = t.case(cid); got = got.get("data", got)
        bad = [f for f in ("title", "preconditions", "steps", "expected") if W.plain(got.get(f)) != W.plain(body[f])]
        t.log("verify", cid, 200, "OK" if not bad else "MISMATCH " + ",".join(bad))
        if bad: res["mismatch"].append((c["key"], cid, bad))
    for cid, pics in N["add_pictures"].items():
        live = LIVE[cid]
        body = {"title": live["title"], "preconditions": add_pics(live["preconditions"], [(p, ids[p]) for p in pics]),
                "steps": live["steps"], "expected": live["expected"].replace("Last checked 12/2/2026", "Last checked 12/7/2026"), "refs": live["refs"] or ""}
        code, d = t.update_case(int(cid), body)
        if code >= 300: res["mismatch"].append((cid, code)); continue
        got = t.case(int(cid)); got = got.get("data", got)
        bad = [f for f in ("title", "preconditions", "steps", "expected") if W.plain(got.get(f)) != W.plain(body[f])]
        t.log("verify", cid, 200, "OK" if not bad else "MISMATCH " + ",".join(bad))
        (res["mismatch"].append((cid, bad)) if bad else res["updated"].append(int(cid)))
    items = {i["case_id"] for i in t.get_all("/runs/62/items")}
    newids = [cid for _, cid in res["created"] if cid not in items]
    if newids:
        code, d = t.call("POST", "/runs/62/items", {"selection": {"mode": "ids", "case_ids": newids}}); t.log("add_run_items", 62, code, json.dumps(newids)); res["run62_added"] = (newids, code)
    upd = [c for c in res["updated"] if c in items]
    if upd:
        code, d = t.call("POST", "/runs/62/items/update-version", {"case_ids": upd}); t.log("update_run_item_versions", 62, code, json.dumps(upd)); res["run62_versions"] = (upd, code)
    json.dump(res, open(RES, "w"), indent=1, default=str); print({k: (len(v) if isinstance(v, list) else v) for k, v in res.items()})


if __name__ == "__main__":
    main()
