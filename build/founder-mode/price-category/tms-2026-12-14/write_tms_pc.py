#!/usr/bin/env python3
"""Price/Category (epic SV-11258) in TMS, 14 Dec 2026 — full pass on the QA lead's rulings: "Full pass (Recommended)",
"Fixed Rules; park other 24 (Recommended)", "claude.ai page (Recommended)".

What it writes (all under TMS section 20438 "Price/Category", our own cases only — every case touched was created and last updated by us):
  1. folders "Design — how it looks" and "Not in this release - moved to Tiered Pricing" under 20438;
  2. sections 20465 (S1 Categories, 15 cases) and 20466 (S2 Pricing Matrices, 9 cases) moved into the parked folder (kept, not deleted;
     if TMS will not move a section, the 24 cases are moved into same-named subfolders of the parked folder instead);
  3. the 13 existing Story 3 cases rewritten top to bottom (Rule 134) from authoring/FINAL-DRAFTS.json;
  4. the 22 new cases created (15 Story 3, 7 design) with refs and the design pictures;
  5. the Rule 140 currency note on 20438.
No run is written: there is no Pricing run of ours (14 Oct decision), and the nightly "include all" runs belong to GitHub Actions (Rule 47).

Rule 138: the readiness check runs first and the write refuses on failure. Rule 142: snapshot before (taken) and after (run separately).
Resume-safe: state.json records every folder, picture and case written.
  python3 write_tms_pc.py            dry run
  python3 write_tms_pc.py --apply    write"""
import sys, os, json, re, html, time, subprocess
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(H); REPO = os.path.abspath(f"{P}/../../..")
T = f"{REPO}/build/testing-tools"; sys.path.insert(0, T); sys.path.insert(0, f"{P}/authoring")
from tms_client import TMS, case_payload
from pc_lib import render
APPLY = "--apply" in sys.argv
PC, S1, S2 = 20438, 20465, 20466
NOTE = ("Test cases are current as of 12/14/2026. Before you start testing, check whether the PRD, design or any other source has changed since "
        "then; if it has, update the test cases first.")
D = json.load(open(f"{P}/authoring/FINAL-DRAFTS.json"))
SECTIONS = json.load(open(f"{P}/authoring/sections.json"))
BEFORE = json.load(open(f"{H}/snapshot-before-20438.json"))["case_state"]
LOG = f"{H}/ops-write-2026-12-14.jsonl"; STATE = f"{H}/state.json"
st = json.load(open(STATE)) if os.path.exists(STATE) else {"folders": {}, "pictures": {}, "cases": {}, "updated": {}, "parked": None}
save = lambda: json.dump(st, open(STATE, "w"), indent=1)


def plain(h):
    h = re.sub(r"<img[^>]*>", "[img]", h or ""); h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", html.unescape(h)).strip()


def gates():
    bad = []; keys = set(); cids = [c["cid"] for c in D if c["cid"]]
    if len(cids) != 13 or len(set(cids)) != 13: bad.append(f"expected 13 distinct existing C-ids, got {len(set(cids))}")
    for c in D:
        k = c["key"]
        if k in keys: bad.append(f"{k}: duplicate key")
        keys.add(k)
        if c["action"] != ("update" if c["cid"] else "create"): bad.append(f"{k}: action {c['action']}")
        if c["folder_path"] not in (SECTIONS["S3"], SECTIONS["DESIGN"]): bad.append(f"{k}: folder {c['folder_path']}")
        if len(c["title"]) > 80 or ";" in c["title"]: bad.append(f"{k}: title")
        if sorted(b["step"] for b in c["expected"]) != list(range(1, len(c["steps"]) + 1)): bad.append(f"{k}: steps vs results")
        if not c["automation"].startswith("AUTOMATION:"): bad.append(f"{k}: AUTOMATION line")
        for p in c["pictures"]:
            if not os.path.exists(f"{REPO}/{p}"): bad.append(f"{k}: picture missing {p}")
        if c["cid"]:
            b = BEFORE.get(str(c["cid"]))
            if not b or b["section_id"] != 20467 or b["updated_by"] != 4: bad.append(f"{k}: C{c['cid']} not ours in S3 at the before-snapshot")
    for cid, b in BEFORE.items():
        if b["updated_by"] != 4: bad.append(f"C{cid}: last updated by someone else ({b['updated_by']})")
    return bad


def main():
    g = gates(); print("gates:", len(g), "problem(s)"); [print("  ", x) for x in g[:40]]
    if g: sys.exit("REFUSED: fix the drafts first")
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", P], capture_output=True, text=True)
    print("readiness:", (r.stdout.strip().splitlines() or ["?"])[-1])
    if r.returncode: print(r.stdout[-3000:]); sys.exit("REFUSED: readiness check failed (Rule 138)")
    pics = sorted({p for c in D for p in c["pictures"]})
    print("plan: folders 2 | park sections", S1, S2, "| update", sum(bool(c["cid"]) for c in D), "| create", sum(not c["cid"] for c in D),
          "| pictures", len(pics), "| done so far:", len(st["updated"]), "updated,", len(st["cases"]), "created")
    if not APPLY: print("dry run: nothing written"); return
    t = TMS(log_path=LOG)
    # 1. folders
    def find(nodes):
        for n in nodes:
            if n["id"] == PC: return {k["name"]: k["id"] for k in n.get("children") or []}
            r = find(n.get("children") or [])
            if r is not None: return r
    kids = find(t.tree(1)) or {}
    for key in ("DESIGN", "PARKED"):
        if key in st["folders"]: continue
        name = SECTIONS[key].rsplit(" > ", 1)[1]
        if name in kids: sys.exit(f"REFUSED: a folder {name!r} already exists under {PC} ({kids[name]}) and is not in state.json")
        code, d = t.create_section(1, name, parent_id=PC); d = (d or {}).get("data", d) or {}
        if code >= 300 or not d.get("id"): sys.exit(f"folder {name} not created: {code} {d}")
        st["folders"][key] = d["id"]; save(); print("folder", d["id"], name)
    # 2. park S1 and S2: move the sections; fall back to moving their cases
    if not st["parked"]:
        moved = {}
        for sid in (S1, S2):
            code, d = t.call("POST", f"/sections/{sid}/move", {"parent_id": st["folders"]["PARKED"]}); t.log("move_section", sid, code, json.dumps(d)[:300] if code >= 300 else "")
            code2, got = t.call("GET", f"/sections/{sid}"); got = (got or {}).get("data", got) or {}
            moved[sid] = got.get("parent_id") == st["folders"]["PARKED"]
            t.log("verify_park_section", sid, code, "OK" if moved[sid] else f"parent still {got.get('parent_id')}")
        if not all(moved.values()):
            for sid in (S1, S2):
                if moved[sid]: continue
                code2, got = t.call("GET", f"/sections/{sid}"); name = ((got or {}).get("data", got) or {}).get("name")
                code, d = t.create_section(1, name, parent_id=st["folders"]["PARKED"]); d = (d or {}).get("data", d) or {}
                if code >= 300 or not d.get("id"): sys.exit(f"parked subfolder {name} not created: {code} {d}")
                for cid, b in BEFORE.items():
                    if b["section_id"] == sid:
                        code, _ = t.move_case(int(cid), d["id"])
                        if code >= 300: sys.exit(f"move C{cid} failed: {code}")
                moved[sid] = f"cases moved to {d['id']}"
        st["parked"] = {str(k): v for k, v in moved.items()}; save(); print("parked:", st["parked"])
    sec_of = {SECTIONS["S3"]: 20467, SECTIONS["DESIGN"]: st["folders"]["DESIGN"]}
    # 3. pictures
    for p in pics:
        if p in st["pictures"]: continue
        with open(f"{REPO}/{p}", "rb") as fh:
            r = t.s.post(t.base + "/projects/1/case-images", files={"file": (os.path.basename(p), fh, "image/png")}, timeout=120)
        d = r.json() if r.content else {}; d = d.get("data", d)
        t.log("upload_case_image", p, r.status_code)
        if r.status_code >= 300 or not d.get("id"): sys.exit(f"picture upload failed {p}: {r.status_code} {r.text[:300]}")
        st["pictures"][p] = d["id"]; save()
    # 4. update the 13, create the 22
    mismatch = []
    for c in D:
        k = c["key"]
        if k in st["updated"] or k in st["cases"]: continue
        body = render(c, [(p, st["pictures"][p]) for p in c["pictures"]])
        pay = case_payload(template=1, priority=2, type=7, test_layer=1, **body)
        if c["cid"]:
            code, d = t.update_case(c["cid"], pay); cid = c["cid"]
            if code >= 300: mismatch.append((k, f"update {code} {json.dumps(d)[:200]}")); continue
            st["updated"][k] = cid
        else:
            code, d = t.create_case(sec_of[c["folder_path"]], pay); d = (d or {}).get("data", d) or {}
            if code >= 300 or not d.get("id"): mismatch.append((k, f"create {code} {json.dumps(d)[:200]}")); continue
            cid = d["id"]; st["cases"][k] = cid
        save()
        got = t.case(cid); got = got.get("data", got)
        bad = [f for f in ("title", "preconditions", "steps", "expected", "refs") if plain(got.get(f)) != plain(body[f])]
        if got.get("section_id") != sec_of[c["folder_path"]]: bad.append(f"section {got.get('section_id')}")
        t.log("verify", cid, 200, "OK" if not bad else "MISMATCH " + ",".join(bad))
        if bad: mismatch.append((k, cid, bad))
        time.sleep(0.05)
    print("updated:", len(st["updated"]), "| created:", len(st["cases"]), "| mismatch:", mismatch[:20])
    if mismatch: sys.exit("STOP: mismatches")
    # 5. currency note
    code, _ = t.update_section(PC, description=NOTE)
    c2, s = t.call("GET", f"/sections/{PC}"); print("folder note:", plain((s.get("data", s) or {}).get("description")))
    json.dump({"folders": st["folders"], "parked": st["parked"], "updated": st["updated"], "created": st["cases"], "pictures": st["pictures"]},
              open(f"{H}/write-result-2026-12-14.json", "w"), indent=1)


if __name__ == "__main__":
    main()
