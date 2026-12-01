#!/usr/bin/env python3
"""Bill To in TMS, 1 Dec 2026 (QA lead: "All of it (Recommended)"; quotes and design references left out of TMS; pictures on every case;
"Per-case record names" and "Exact permissions in sign-in" adopted). Writes FINAL-DRAFTS.json to TMS folder 10000025 "Bill To".

Rule 142: run tms_results_snapshot.py snap before and compare after (done by run_write.sh around this script).
Edit lock: an existing case is written only if its live version_no and updated_by still equal the 1 Dec export
(live-cases-2026-12-01.json); anything edited since is listed and skipped. Rule 138: the readiness check runs on the drafts first.
Pictures: uploaded once each (POST /projects/1/case-images), ids cached in picture-ids.json, embedded at the end of the preconditions
under "Attached pictures" (the block our 14 Nov cases used). Every write is read back and logged (ops-write-2026-12-01.jsonl).

python3 write_tms.py            dry run: plan + gates, no write
python3 write_tms.py --apply    write"""
import sys, os, json, re, html, time
H = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(f"{H}/../../../..")
sys.path.insert(0, f"{REPO}/build/testing-tools")
from tms_client import TMS, case_payload
APPLY = "--apply" in sys.argv
ROOT = 10000025
DESIGN_FOLDER = "Design — how it looks"
D = json.load(open(f"{H}/FINAL-DRAFTS.json"))
D = D if isinstance(D, list) else D.get("cases") or D.get("entries")
ONLY = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None   # trial on named keys first
if ONLY: D = [c for c in D if c["key"] in ONLY]
LIVE = {c["id"]: c for c in json.load(open(f"{H}/live-cases-2026-12-01.json"))}
LOG = f"{H}/ops-write-2026-12-01.jsonl"
PIC_IDS = f"{H}/picture-ids.json"
e = lambda s: html.escape(s or "", quote=False)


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


def gates():
    bad = []
    keys = set()
    for c in D:
        k = c["key"]
        if k in keys: bad.append(f"{k}: duplicate key")
        keys.add(k)
        if c["action"] == "delete": continue
        t = " ".join([c["title"]] + c["preconditions"] + c["steps"] + [r for b in c["expected"] for r in b["results"]])
        if len(c["title"]) > 80 or ";" in c["title"]: bad.append(f"{k}: title")
        if re.search(r"mark (the|this) test Blocked|mark only this check Blocked", t, re.I): bad.append(f"{k}: Blocked line")
        if c["action"] != "keep" and sorted(b["step"] for b in c["expected"]) != list(range(1, len(c["steps"]) + 1)):
            bad.append(f"{k}: steps {len(c['steps'])} vs results {[b['step'] for b in c['expected']]}")
        if re.search(r"[<>]", t): bad.append(f"{k}: angle bracket in tester text")
        if re.search(r"\bC?100\d{5}\b", t): bad.append(f"{k}: case id in tester text")
        if not c.get("automation", "").startswith("AUTOMATION:"): bad.append(f"{k}: AUTOMATION line")
        for p in c.get("pictures") or []:
            if not os.path.exists(f"{REPO}/build/founder-mode/bill-to/{p}" if not p.startswith("build/") else f"{REPO}/{p}"):
                bad.append(f"{k}: picture missing {p}")
    return bad


def pic_path(p): return f"{REPO}/{p}" if p.startswith("build/") else f"{REPO}/build/founder-mode/bill-to/{p}"


def main():
    g = gates()
    print("gates:", len(g), "problem(s)"); [print("  ", x) for x in g[:40]]
    if g: sys.exit("REFUSED: fix the drafts first")
    from collections import Counter
    print("plan:", dict(Counter(c["action"] for c in D)))
    t = TMS(log_path=LOG)
    # edit lock: re-read every existing case now
    changed = []; live_sec = {}
    for c in D:
        if c.get("tms_id") and c["action"] in ("update", "keep", "delete"):
            live = t.case(c["tms_id"]); live = live.get("data", live)
            x = LIVE.get(c["tms_id"], {}); live_sec[c["tms_id"]] = live.get("section_id")
            if live.get("version_no") != x.get("version_no") or live.get("updated_by") != x.get("updated_by"):
                changed.append((c["tms_id"], x.get("version_no"), live.get("version_no"), live.get("updated_by")))
    print("edited since the 1 Dec export (skipped):", changed)
    skip = {x[0] for x in changed}
    if not APPLY:
        print("dry run: nothing written"); return
    # folders
    tree = t.tree(1)
    def find(nodes, pid=None):
        for n in nodes:
            yield n, pid
            yield from find(n.get("children", []), n["id"])
    by_path = {}
    def walk(nodes, path=""):
        for n in nodes:
            p = (path + " > " if path else "") + n["name"]; by_path[p] = n["id"]; walk(n.get("children", []), p)
    walk(tree)
    root_path = next(p for p, i in by_path.items() if i == ROOT)
    dpath = root_path + " > " + DESIGN_FOLDER
    if dpath not in by_path:
        code, d = t.create_section(1, DESIGN_FOLDER, parent_id=ROOT,
                                   description="Bill To: how the screens and printed documents should look, checked against the design (1 Dec 2026).")
        d = (d or {}).get("data", d) or {}
        print("create folder", code, d.get("id")); by_path[dpath] = d["id"]
    # pictures
    ids = json.load(open(PIC_IDS)) if os.path.exists(PIC_IDS) else {}
    for p in sorted({p for c in D for p in (c.get("pictures") or [])}):
        if p in ids: continue
        with open(pic_path(p), "rb") as fh:
            r = t.s.post(t.base + "/projects/1/case-images", files={"file": (os.path.basename(p), fh, "image/png")}, timeout=120)
        d = r.json() if r.content else {}
        d = d.get("data", d)
        t.log("upload_case_image", p, r.status_code)
        if r.status_code >= 300 or not d.get("id"): sys.exit(f"picture upload failed {p}: {r.status_code} {r.text[:300]}")
        ids[p] = d["id"]; json.dump(ids, open(PIC_IDS, "w"), indent=1)
    print("pictures uploaded:", len(ids))
    res = {"updated": [], "created": [], "deleted": [], "moved": [], "skipped": sorted(skip), "mismatch": []}
    for c in D:
        if c.get("tms_id") in skip: continue
        if c["action"] == "delete":
            code, _ = t.delete_case(c["tms_id"]); res["deleted"].append((c["tms_id"], code)); continue
        body = render(c, [(p, ids[p]) for p in (c.get("pictures") or [])])
        sec = by_path.get(c["folder_path"]) or c.get("section_id")
        if not sec: res["mismatch"].append((c["key"], "no folder " + c["folder_path"])); continue
        if c["action"] in ("update", "keep"):
            code, d = t.update_case(c["tms_id"], body)
            cid = c["tms_id"]
            if code >= 300: res["mismatch"].append((c["key"], f"update {code} {json.dumps(d)[:200]}")); continue
            if live_sec.get(cid) != sec:   # live folder from the edit-lock read (the export has no section_id)
                mc, _ = t.move_case(cid, sec); res["moved"].append((cid, mc))
            res["updated"].append(cid)
        else:
            p = case_payload(template=1, priority=2, type=7, test_layer=1, **body)   # same as every live Bill To case (1 Unclassified); Manual (4) is a QA-lead choice not yet made
            code, d = t.create_case(sec, p)
            d = (d or {}).get("data", d) or {}
            if code >= 300 or not d.get("id"): res["mismatch"].append((c["key"], f"create {code} {json.dumps(d)[:200]}")); continue
            cid = d["id"]; res["created"].append((c["key"], cid))
        got = t.case(cid); got = got.get("data", got)
        bad = [f for f in ("title", "preconditions", "steps", "expected") if plain(got.get(f)) != plain(body[f])]
        t.log("verify", cid, 200, "OK" if not bad else "MISMATCH " + ",".join(bad))
        if bad: res["mismatch"].append((c["key"], cid, bad))
        time.sleep(0.05)
    json.dump(res, open(f"{H}/write-result-2026-12-01{'-only' if ONLY else ''}.json", "w"), indent=1)
    print({k: len(v) for k, v in res.items()}); print("mismatch:", res["mismatch"][:20])


if __name__ == "__main__":
    main()
