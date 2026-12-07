#!/usr/bin/env python3
"""Ship To in TMS (7 Dec 2026). Creates FINAL-DRAFTS.json cases under folder 10000170 "Ship To" (placed below Bill To), one subfolder per
draft folder_path, pictures uploaded once (picture-ids.json) and embedded under "Attached pictures" like Bill To. Gates first: Bill To's
draft gates, the Rule 138 readiness check, the Rule 141 gate. Cases marked no_manual are left out unless --no-manual-folder NAME is given
(then they go in that subfolder). Every write is read back and logged. Rule 142: a new folder, so no run entry or result can be touched;
the run is created separately (make_run.py) only if the QA lead asks.
  python3 write_st.py [--apply] [--no-manual-folder "Not runnable by a manual tester"] [--only KEY,KEY]"""
import sys, os, json, subprocess, time
H = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(f"{H}/../../../.."); T = f"{REPO}/build/testing-tools"
sys.path.insert(0, T); sys.path.insert(0, f"{REPO}/build/founder-mode/bill-to/tms-2026-12-01")
from tms_client import TMS, case_payload
import write_tms as W
APPLY = "--apply" in sys.argv
NMF = sys.argv[sys.argv.index("--no-manual-folder") + 1] if "--no-manual-folder" in sys.argv else None
ROOT = 10000170; ROOT_PATH = "Founder Mode (September 2026) > Ship To"
D = json.load(open(f"{H}/FINAL-DRAFTS.json"))
if "--only" in sys.argv: D = [c for c in D if c["key"] in sys.argv[sys.argv.index("--only") + 1].split(",")]
WRITE = [c for c in D if not c.get("no_manual") or NMF]
LOG = f"{H}/ops-write-2026-12-07.jsonl"; RES = f"{H}/write-result-2026-12-07.json"; PIC_IDS = f"{H}/picture-ids.json"
SCR = "/tmp/claude-0/-home-user-Manual-test-Cases/06e6c85d-c9b5-5e70-a786-f21cb2d333a2/scratchpad/st1207"


def gates():
    import html
    e = lambda s: html.escape(s or "", quote=False)
    W.D = WRITE; bad = W.gates(); P = {}
    for c in WRITE:
        P[c["key"]] = {"fields": {"title": c["title"], "custom_preconds": "<ul>" + "".join(f"<li>{e(p)}</li>" for p in c["preconditions"]) + "</ul>",
                                  "custom_steps": "<ol>" + "".join(f"<li>{e(s)}</li>" for s in c["steps"]) + "</ol>",
                                  "custom_expected": "".join(f"<p>Step {b['step']}:</p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>" for b in c["expected"]) + f"<p>{e(c['automation'])}</p>"}}
    os.makedirs(f"{SCR}/authoring", exist_ok=True); json.dump(P, open(f"{SCR}/authoring/proposals.json", "w"))
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", SCR, "--sample", "8"], capture_output=True, text=True)
    open(f"{H}/readiness-2026-12-07.txt", "w").write(r.stdout)
    print(r.stdout.splitlines()[0] if r.stdout else r.stderr[:300]); NM = {c["key"] for c in WRITE if c.get("no_manual")}
    bad += [l for l in r.stdout.splitlines() if l.startswith("PROBLEM") and not (": not manual:" in l and l.split()[1].rstrip(":") in NM)]   # not-manual is the point of the not-runnable folder (QA lead, 7 Dec)
    import rule141_gate as G; bad += [f"141 {k}" for k, v in P.items() if G.fails(v)]
    return bad


def main():
    g = gates(); print("cases to write:", len(WRITE), "| gates:", len(g)); [print("  ", x) for x in g[:30]]
    if g: sys.exit("REFUSED")
    folders = sorted({c["folder_path"] if not c.get("no_manual") else ROOT_PATH + " > " + NMF for c in WRITE}, key=lambda p: [c["folder_path"] for c in D].index(p) if p in [c["folder_path"] for c in D] else 999)
    print("folders:", [f.split(" > ")[-1] for f in folders])
    if not APPLY: print("dry run: nothing written"); return
    t = TMS(log_path=LOG)
    def subtree():
        def find(nodes):
            for n in nodes:
                if n["id"] == ROOT: return n
                r = find(n.get("children", []))
                if r: return r
        return {ROOT_PATH + " > " + n["name"]: n["id"] for n in (find(t.tree(1)) or {}).get("children", [])}
    by = subtree()
    for f in folders:
        if f in by: continue
        code, d = t.create_section(1, f.split(" > ")[-1], parent_id=ROOT); d = (d or {}).get("data", d) or {}
        if code >= 300 or not d.get("id"): sys.exit(f"folder create failed {f} {code}")
        by[f] = d["id"]
    ids = json.load(open(PIC_IDS)) if os.path.exists(PIC_IDS) else {}
    for p in sorted({p for c in WRITE for p in c.get("pictures") or []}):
        if p in ids: continue
        with open(f"{REPO}/{p}", "rb") as fh:
            r = t.s.post(t.base + "/projects/1/case-images", files={"file": (os.path.basename(p), fh, "image/png")}, timeout=120)
        d = r.json() if r.content else {}; d = d.get("data", d); t.log("upload_case_image", p, r.status_code)
        if r.status_code >= 300 or not d.get("id"): sys.exit(f"upload failed {p} {r.status_code}")
        ids[p] = d["id"]; json.dump(ids, open(PIC_IDS, "w"), indent=1)
    res = json.load(open(RES)) if os.path.exists(RES) else {"created": [], "mismatch": []}
    done = {k for k, _ in res["created"]}
    for c in WRITE:
        if c["key"] in done: continue
        body = W.render(c, [(p, ids[p]) for p in c.get("pictures") or []])
        sec = by[c["folder_path"] if not c.get("no_manual") else ROOT_PATH + " > " + NMF]
        code, d = t.create_case(sec, case_payload(template=1, priority=2, type=7, test_layer=1, **body)); d = (d or {}).get("data", d) or {}
        if code >= 300 or not d.get("id"): res["mismatch"].append((c["key"], code)); continue
        cid = d["id"]; res["created"].append((c["key"], cid))
        got = t.case(cid); got = got.get("data", got)
        bad = [f for f in ("title", "preconditions", "steps", "expected") if W.plain(got.get(f)) != W.plain(body[f])]
        t.log("verify", cid, 200, "OK" if not bad else "MISMATCH " + ",".join(bad))
        if bad: res["mismatch"].append((c["key"], cid, bad))
        json.dump(res, open(RES, "w"), indent=1)
        time.sleep(0.05)
    res["folders"] = by; json.dump(res, open(RES, "w"), indent=1)
    print({k: len(v) for k, v in res.items()}, res["mismatch"][:10])


if __name__ == "__main__":
    main()
