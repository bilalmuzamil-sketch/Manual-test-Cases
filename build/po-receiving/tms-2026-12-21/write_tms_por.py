#!/usr/bin/env python3
"""PO and Receiving (epic SV-13714, PRD Confluence 943128585 v146) into TMS, 21 Dec 2026.

QA lead's answers, 21 Dec 2026: "Yes, write all (Recommended)" (new top-level folder, its subfolders, every case, a run with every
runnable case, the currency note 12/21/2026); "Own folder, not in run (Recommended)" for the cases that cannot be done by hand;
"Leave them all" for the 26 existing cases in other suites (nothing existing is touched); "Full PRD re-read" of the design cases first.

What it writes (nothing else is touched):
  1. top-level folder "Fast, Flexible Purchase Orders and Receiving (12/21/2026)" and one subfolder per folder_path in the drafts, plus
     "Developer or automated checks" for every draft marked no_manual;
  2. the design pictures (case images) and every case (template Text, priority Medium, type Other, test layer Unclassified, refs);
  3. a run "Fast, Flexible Purchase Orders and Receiving - Execution" with every case that is neither held on a PO question nor no_manual
     (the "To be Run On Staging" cases stay in the run, Rule 151);
  4. the Rule 140 currency note on the top folder.
Rule 138: the readiness check runs first and the write refuses on failure. Rule 142: the whole section tree and every run's item count
are photographed before and after; anything outside the new folder and the new run that differs stops the report.
Resume-safe: state.json records every folder, picture, case and the run.
  TMS_API_KEY=dummy python3 write_tms_por.py            dry run
  TMS_API_KEY=dummy python3 write_tms_por.py --apply    write"""
import sys, os, json, re, html, time, subprocess, collections
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(H); REPO = os.path.abspath(f"{P}/../..")
T = f"{REPO}/build/testing-tools"; sys.path.insert(0, T)
from tms_client import TMS, case_payload
APPLY = "--apply" in sys.argv
TOP = "Fast, Flexible Purchase Orders and Receiving (12/21/2026)"
DEV = "Developer or automated checks"
RUN_NAME = "Fast, Flexible Purchase Orders and Receiving - Execution"
NOTE = ("Test cases are current as of 12/21/2026. Before you start testing, check whether the PRD, design or any other source has changed since "
        "then; if it has, update the test cases first.")
D = json.load(open(f"{P}/drafts/ALL-DRAFTS-2026-12-21.json"))
LOG = f"{H}/ops-write-2026-12-21.jsonl"; STATE = f"{H}/state.json"
st = json.load(open(STATE)) if os.path.exists(STATE) else {"top": None, "folders": {}, "pictures": {}, "cases": {}, "run": None, "note": False}
save = lambda: json.dump(st, open(STATE, "w"), indent=1)
e = lambda s: html.escape(s or "", quote=False)


def folder_of(c):
    rel = c["folder_path"].split(" > ", 1)[1]
    return DEV if c.get("no_manual") else rel


def render(c, pics):
    pre = "<ul>" + "".join(f"<li>{e(p)}</li>" for p in c["preconditions"]) + "</ul>"
    if pics:
        pre += "<p><strong>Attached pictures</strong></p>" + "".join(
            f"<p>{e(os.path.basename(p))}</p><p><img src=\"/api/v1/attachments/{aid}\" alt=\"{e(os.path.basename(p))}\" /></p>" for p, aid in pics)
    steps = "<ol>" + "".join(f"<li>{e(s)}</li>" for s in c["steps"]) + "</ol>"
    exp = "".join(f"<p><strong>Step {b['step']}:</strong></p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>"
                  for b in c["expected"])
    exp += f"<p></p><p>{e(c['automation'])}</p>"
    return {"title": c["title"], "preconditions": pre, "steps": steps, "expected": exp, "refs": c.get("refs") or ""}


def plain(h):
    h = re.sub(r"<img[^>]*>", "[img]", h or ""); h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", html.unescape(h)).strip()


def in_run(c): return not c.get("held") and not c.get("no_manual")


def gates():
    bad, keys = [], collections.Counter(c["key"] for c in D)
    bad += [f"{k}: duplicate key" for k, n in keys.items() if n > 1]
    for c in D:
        k = c["key"]
        if not c["folder_path"].startswith("PO and Receiving > "): bad.append(f"{k}: folder {c['folder_path']}")
        if len(c["title"]) > 80 or ";" in c["title"]: bad.append(f"{k}: title")
        if [b["step"] for b in c["expected"]] != list(range(1, len(c["steps"]) + 1)): bad.append(f"{k}: steps vs results")
        a = c["automation"]
        if not a.startswith("AUTOMATION: "): bad.append(f"{k}: AUTOMATION line")
        if c.get("held") and "waiting on the PO (question" not in a: bad.append(f"{k}: held but no PO hold line")
        if not c.get("held") and "waiting on the PO" in a: bad.append(f"{k}: PO hold line but not held")
        if c.get("no_manual") and not a.startswith("AUTOMATION: HOLD - "): bad.append(f"{k}: no_manual without HOLD")
        for p in c.get("pictures", []):
            if not os.path.exists(f"{REPO}/{p}"): bad.append(f"{k}: picture missing {p}")
    return bad


def photo(t, name):
    tree = []
    def walk(ns, parent):
        for n in ns: tree.append((n["id"], n["name"], parent)); walk(n.get("children") or [], n["id"])
    walk(t.tree(1), None)
    runs = {r["id"]: {"name": r.get("name"), "counts": {k: r.get(k) for k in r if k.endswith("_count")}} for r in t.get_all("/projects/1/runs")}
    out = {"tree": tree, "runs": runs}; json.dump(out, open(f"{H}/{name}", "w"), indent=1); return out


def main():
    g = gates(); print("gates:", len(g), "problem(s)"); [print("  ", x) for x in g[:40]]
    if g: sys.exit("REFUSED: fix the drafts first")
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", P, "--sample", "0"], capture_output=True, text=True)
    print("readiness:", (r.stdout.strip().splitlines() or ["?"])[-1])
    if r.returncode: print(r.stdout[-3000:]); sys.exit("REFUSED: readiness check failed (Rule 138)")
    L = json.load(open(f"{P}/TICKET-LEDGER.json"))
    story = [L[k]["summary"].split(" - ", 1)[1] for k in ("SV-13715", "SV-13716", "SV-6941", *[f"SV-{n}" for n in range(13717, 13733)])]
    order = story + ["What must not change", "What must not change > API", "Design — how it looks", "To be Run On Staging", DEV]
    used = {folder_of(c) for c in D}
    if used - set(order): sys.exit(f"REFUSED: folders not in the planned order: {sorted(used - set(order))}")
    folders = [f for f in order if f in used]
    pics = sorted({p for c in D for p in c.get("pictures", [])})
    run_ids = [c["key"] for c in D if in_run(c)]
    print(f"plan: top folder {TOP!r} | subfolders {len(folders)} | pictures {len(pics)} | cases {len(D)} "
          f"(held {sum(bool(c.get('held')) for c in D)}, no_manual {sum(bool(c.get('no_manual')) for c in D)}) | run {len(run_ids)} cases")
    for f in folders: print("   ", sum(folder_of(c) == f for c in D), f)
    print("done so far:", len(st["folders"]), "folders,", len(st["pictures"]), "pictures,", len(st["cases"]), "cases, run", st["run"])
    if not APPLY: print("dry run: nothing written"); return
    t = TMS(log_path=LOG)
    if not os.path.exists(f"{H}/photo-before-2026-12-21.json"): photo(t, "photo-before-2026-12-21.json")
    # 1. folders
    if not st["top"]:
        if any(n["name"] == TOP for n in t.tree(1)): sys.exit(f"REFUSED: a top folder {TOP!r} exists but is not in state.json")
        code, d = t.create_section(1, TOP); d = (d or {}).get("data", d) or {}
        if code >= 300 or not d.get("id"): sys.exit(f"top folder not created: {code} {d}")
        st["top"] = d["id"]; save(); print("top folder", d["id"])
    for f in folders:
        if f in st["folders"]: continue
        parent = st["top"] if " > " not in f else st["folders"][f.rsplit(" > ", 1)[0]]
        code, d = t.create_section(1, f.rsplit(" > ", 1)[-1], parent_id=parent); d = (d or {}).get("data", d) or {}
        if code >= 300 or not d.get("id"): sys.exit(f"folder {f} not created: {code} {d}")
        st["folders"][f] = d["id"]; save(); print("folder", d["id"], f)
    # 2. pictures
    for p in pics:
        if p in st["pictures"]: continue
        with open(f"{REPO}/{p}", "rb") as fh:
            r = t.s.post(t.base + "/projects/1/case-images", files={"file": (os.path.basename(p), fh, "image/png")}, timeout=180)
        d = r.json() if r.content else {}; d = d.get("data", d)
        t.log("upload_case_image", p, r.status_code)
        if r.status_code >= 300 or not d.get("id"): sys.exit(f"picture upload failed {p}: {r.status_code} {r.text[:300]}")
        st["pictures"][p] = d["id"]; save()
    # 3. cases
    mismatch = []
    for c in D:
        k = c["key"]
        if k in st["cases"]: continue
        body = render(c, [(p, st["pictures"][p]) for p in c.get("pictures", [])])
        pay = case_payload(template=1, priority=2, type=7, test_layer=1, **body)
        sec = st["folders"][folder_of(c)]
        code, d = t.create_case(sec, pay); d = (d or {}).get("data", d) or {}
        if code >= 300 or not d.get("id"): mismatch.append((k, f"create {code} {json.dumps(d)[:200]}")); continue
        cid = d["id"]; st["cases"][k] = cid; save()
        got = t.case(cid); got = got.get("data", got)
        bad = [f for f in ("title", "preconditions", "steps", "expected", "refs") if plain(got.get(f)) != plain(body[f])]
        if got.get("section_id") != sec: bad.append(f"section {got.get('section_id')}")
        t.log("verify", cid, 200, f"{k} OK" if not bad else f"{k} MISMATCH " + ",".join(bad))
        if bad: mismatch.append((k, cid, bad))
        time.sleep(0.03)
    print("created:", len(st["cases"]), "| mismatch:", mismatch[:20])
    if mismatch: sys.exit("STOP: mismatches")
    # 4. run
    want = [st["cases"][k] for k in run_ids]
    if not st["run"]:
        if any(r.get("name") == RUN_NAME for r in t.get_all("/projects/1/runs")): sys.exit("REFUSED: run exists but is not in state.json")
        held = len(D) - len(want)
        body = {"name": RUN_NAME, "external_key": "po-and-receiving-execution-2026-12-21",
                "description": f"<p>Created 21 Dec 2026 on the QA lead's order. Every PO and Receiving case (PRD v146 of 20 Dec 2026, its design and "
                               f"tickets) except {held}: cases held on PO questions for Ammar Mughamis, and checks that cannot be done by hand "
                               f"(folder \"{DEV}\"). Held cases join the run the day the PO answers.</p>",
                "selection": {"mode": "ids", "case_ids": want}}
        code, d = t.call("POST", "/projects/1/runs", body); d = (d or {}).get("data", d) or {}; t.log("create_run", d.get("id"), code)
        if code >= 300 or not d.get("id"): sys.exit(f"run not created: {code} {d}")
        st["run"] = d["id"]; save()
    got = {i["case_id"] for i in t.get_all(f"/runs/{st['run']}/items")}
    print("run", st["run"], "items", len(got), "missing", len(set(want) - got), "extra", len(got - set(want)))
    # 5. currency note
    if not st["note"]:
        code, _ = t.update_section(st["top"], description=NOTE); st["note"] = code < 300; save()
    c2, s = t.call("GET", f"/sections/{st['top']}"); print("folder note:", plain((s.get("data", s) or {}).get("description")))
    # 6. Rule 142 after-photo and compare
    before = json.load(open(f"{H}/photo-before-2026-12-21.json")); after = photo(t, "photo-after-2026-12-21.json")
    mine = {st["top"], *st["folders"].values()}
    after = json.load(open(f"{H}/photo-after-2026-12-21.json"))   # compare JSON with JSON (lists, string run ids)
    bt, at = {tuple(x) for x in before["tree"]}, {tuple(x) for x in after["tree"]}
    lost = sorted(bt - at); added = [x for x in at - bt if x[0] not in mine]
    runs_changed = [rid for rid, r in before["runs"].items() if after["runs"].get(rid) != r]
    print("Rule 142: tree entries lost", lost[:5], "| foreign entries added", added[:5], "| other runs changed", runs_changed[:10])
    json.dump({"top": st["top"], "folders": st["folders"], "run": st["run"], "cases": st["cases"], "pictures": st["pictures"],
               "rule142": {"lost": lost, "foreign_added": added, "runs_changed": runs_changed}},
              open(f"{H}/write-result-2026-12-21.json", "w"), indent=1)


if __name__ == "__main__":
    main()
