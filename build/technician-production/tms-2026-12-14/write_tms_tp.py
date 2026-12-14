#!/usr/bin/env python3
"""Sales By Technician (Technician Production, epic SV-12778) in TMS, 14 Dec 2026 (QA lead: "Create test cases for the following in TMS now
and once you are done creating them, give me the link"; quotes and design references left out (answer "No (Recommended)"); pictures on every
case that has one). FM squad, so the top folder goes under Founder Mode, section 20434 (Rule 148, QA lead 14 Dec 2026).

Creates folder "Sales By Technician (12/14/2026)" under 20434 (Rule 140 currency note), its 13 subfolders (authoring/sections.json), the
287 cases of authoring/FINAL-DRAFTS.json (all NEW; nobody else's case is touched), and one run with every case except those held on PO
questions and the release-day cases that need screenshots taken before the release (precedent: held cases stay out of runs).

Rule 138: the readiness check runs first and the write refuses on failure. Rule 142: run_write.sh snapshots before and after.
Resume-safe: every created folder/case/picture is recorded in state.json; a re-run never writes the same thing twice.
  python3 write_tms_wsr.py            dry run: gates + plan, no write
  python3 write_tms_wsr.py --apply    write"""
import sys, os, json, re, html, time, subprocess
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(H); REPO = os.path.abspath(f"{P}/../..")
T = f"{REPO}/build/testing-tools"; sys.path.insert(0, T); sys.path.insert(0, f"{P}/authoring")
from tms_client import TMS, case_payload
from tp_lib import render, fig_name
APPLY = "--apply" in sys.argv
ROOT_NAME = "Sales By Technician (12/14/2026)"
FOUNDER_MODE = 20434
NOTE = ("Test cases are current as of 12/14/2026. Before you start testing, check whether the PRD, design or any other source has changed since "
        "then; if it has, update the test cases first.")
D = json.load(open(f"{P}/authoring/FINAL-DRAFTS.json"))
SECTIONS = json.load(open(f"{P}/authoring/sections.json"))
ONLY = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
if ONLY: D = [c for c in D if c["key"] in ONLY]
LOG = f"{H}/ops-write-2026-12-14.jsonl"; STATE = f"{H}/state.json"
st = json.load(open(STATE)) if os.path.exists(STATE) else {"folders": {}, "pictures": {}, "cases": {}, "run": None}
save = lambda: json.dump(st, open(STATE, "w"), indent=1)


def plain(h):
    h = re.sub(r"<img[^>]*>", "[img]", h or ""); h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", html.unescape(h)).strip()


def gates():
    bad = []; keys = set()
    for c in D:
        k = c["key"]
        if k in keys: bad.append(f"{k}: duplicate key")
        keys.add(k)
        if c["action"] != "create": bad.append(f"{k}: action {c['action']}")
        if c["folder_path"] not in SECTIONS.values(): bad.append(f"{k}: folder {c['folder_path']}")
        if len(c["title"]) > 80 or ";" in c["title"]: bad.append(f"{k}: title")
        if sorted(b["step"] for b in c["expected"]) != list(range(1, len(c["steps"]) + 1)): bad.append(f"{k}: steps vs results")
        if not c["automation"].startswith("AUTOMATION:"): bad.append(f"{k}: AUTOMATION line")
        for p in c["pictures"]:
            if not os.path.exists(f"{REPO}/{p}"): bad.append(f"{k}: picture missing {p}")
    return bad


def in_run(c): return not c["held"] and "HOLD" not in c["automation"]


def main():
    g = gates(); print("gates:", len(g), "problem(s)"); [print("  ", x) for x in g[:40]]
    if g: sys.exit("REFUSED: fix the drafts first")
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", P], capture_output=True, text=True)
    print("readiness:", (r.stdout.strip().splitlines() or ["?"])[-1])
    if r.returncode: print(r.stdout[-3000:]); sys.exit("REFUSED: readiness check failed (Rule 138)")
    pics = sorted({p for c in D for p in c["pictures"]})
    print("plan: folders 1 +", len(SECTIONS), "| cases", len(D), "| pictures", len(pics), "| run items", sum(in_run(c) for c in D),
          "| already done:", len(st["cases"]), "cases,", len(st["pictures"]), "pictures")
    if not APPLY: print("dry run: nothing written"); return
    t = TMS(log_path=LOG)
    # folders: the top folder under Founder Mode (20434), then the 13 subfolders in sections.json order
    if "ROOT" not in st["folders"]:
        from tms_client import flat_tree
        if any(path.split(" > ")[-1] == ROOT_NAME for _, _, path in flat_tree(t.tree(1))):
            sys.exit(f"REFUSED: a folder named {ROOT_NAME!r} already exists; not in state.json")
        code, d = t.create_section(1, ROOT_NAME, parent_id=FOUNDER_MODE, description=NOTE); d = (d or {}).get("data", d) or {}
        if code >= 300 or not d.get("id"): sys.exit(f"top folder not created: {code} {d}")
        st["folders"]["ROOT"] = d["id"]; save(); print("top folder", d["id"])
    for key, path in SECTIONS.items():
        if key in st["folders"]: continue
        name = path.split(" > ", 1)[1]
        code, d = t.create_section(1, name, parent_id=st["folders"]["ROOT"]); d = (d or {}).get("data", d) or {}
        if code >= 300 or not d.get("id"): sys.exit(f"folder {name} not created: {code} {d}")
        st["folders"][key] = d["id"]; save(); print("folder", d["id"], name)
    sec_of = {path: st["folders"][key] for key, path in SECTIONS.items()}
    # pictures: uploaded once each under a readable name
    for p in pics:
        if p in st["pictures"]: continue
        ext = os.path.splitext(p)[1].lower(); mime = "image/jpeg" if ext in (".jpg", ".jpeg") else "image/png"
        with open(f"{REPO}/{p}", "rb") as fh:
            r = t.s.post(t.base + "/projects/1/case-images", files={"file": (fig_name(p), fh, mime)}, timeout=120)
        d = r.json() if r.content else {}; d = d.get("data", d)
        t.log("upload_case_image", p, r.status_code)
        if r.status_code >= 300 or not d.get("id"): sys.exit(f"picture upload failed {p}: {r.status_code} {r.text[:300]}")
        st["pictures"][p] = d["id"]; save()
    print("pictures uploaded:", len(st["pictures"]))
    mismatch = []
    for c in D:
        if c["key"] in st["cases"]: continue
        body = render(c, [(fig_name(p), st["pictures"][p]) for p in c["pictures"]])
        code, d = t.create_case(sec_of[c["folder_path"]], case_payload(template=1, priority=2, type=7, test_layer=1, **body))
        d = (d or {}).get("data", d) or {}
        if code >= 300 or not d.get("id"): mismatch.append((c["key"], f"create {code} {json.dumps(d)[:200]}")); continue
        cid = d["id"]; st["cases"][c["key"]] = cid; save()
        got = t.case(cid); got = got.get("data", got)
        bad = [f for f in ("title", "preconditions", "steps", "expected", "refs") if plain(got.get(f)) != plain(body[f])]
        t.log("verify", cid, 200, "OK" if not bad else "MISMATCH " + ",".join(bad))
        if bad: mismatch.append((c["key"], cid, bad))
        time.sleep(0.05)
    print("cases created:", len(st["cases"]), "| mismatch:", mismatch[:20])
    if mismatch: sys.exit("STOP: mismatches; no run created")
    if ONLY: return
    if not st["run"]:
        ids = [st["cases"][c["key"]] for c in D if in_run(c)]
        held = [c["key"] for c in D if not in_run(c)]
        npo = sum(1 for c in D if "waiting on the PO" in c["automation"])
        body = {"name": "Sales By Technician - Execution", "assigned_to": 4, "external_key": "sales-by-technician-execution-2026-12-14",
                "description": "<p>Owner: Bilal Muzamil. Created 14 Dec 2026 on the QA lead's order. Every Sales By Technician (Technician "
                               f"Production) case (PRD v21 of 13 Dec 2026 and its design), except {len(held)} held cases: {npo} waiting on PO "
                               "answers and the release-day cases that need screenshots taken before the release. They join this run when released.</p>",
                "selection": {"mode": "ids", "case_ids": ids}}
        code, run = t.call("POST", "/projects/1/runs", body); run = (run or {}).get("data", run) or {}
        t.log("create_run", run.get("id"), code)
        if code >= 300 or not run.get("id"): sys.exit(f"run not created: {code} {run}")
        st["run"] = run["id"]; save()
        got = {i["case_id"] for i in t.get_all(f"/runs/{run['id']}/items")}
        print("run", run["id"], "items", len(got), "missing", sorted(set(ids) - got)[:10], "extra", sorted(got - set(ids))[:10])
    c2, s = t.call("GET", f"/sections/{st['folders']['ROOT']}"); print("folder note:", plain((s.get("data", s) or {}).get("description")))
    json.dump({"folders": st["folders"], "cases": st["cases"], "run": st["run"]}, open(f"{H}/write-result-2026-12-14.json", "w"), indent=1)


if __name__ == "__main__":
    main()
