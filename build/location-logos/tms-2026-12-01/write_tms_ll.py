#!/usr/bin/env python3
"""Location Logos, 2 Dec 2026 (QA lead: "OK Go ahead with the 36 Location Logo cases"). Creates folder "Miscellaneous" under TMS 10000106
"Location Logos" and the 36 NEW cases of FINAL-DRAFTS.json in it. Mudassir Qamar's cases (folders 10000107-10000115) are never touched.
Rule 142: tms_results_snapshot.py snap before and compare after (run around this script). Every create is read back.
  python3 write_tms_ll.py            dry run
  python3 write_tms_ll.py --apply    write"""
import sys, os, json, re, html, time
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.abspath(f"{H}/../../testing-tools"); sys.path.insert(0, T)
from tms_client import TMS, case_payload
SHOTS = os.path.abspath(f"{H}/../design-2026-12-01/files/project/shots")
APPLY = "--apply" in sys.argv; SUITE = 10000106; FOLDER = "Miscellaneous"
NOTE = ("Test cases are current as of 12/02/2026. Before you start testing, check whether the PRD, design or any other source has changed since "
        "then; if it has, update the test cases first. Holds the Location Logos cases that Mudassir's folders 1-9 do not cover (PRD v17, design, "
        "tech plan of 21 Nov 2026), added by Bilal on 2 Dec 2026.")
D = json.load(open(f"{H}/FINAL-DRAFTS.json")); assert all(c["verdict"] == "NEW" for c in D) and len(D) == 36, "expected the 36 NEW drafts"
LOG = f"{H}/ops-write-2026-12-02.jsonl"; PIC = f"{H}/picture-ids.json"
e = lambda s: html.escape(s or "", quote=False)
def render(c, pics):
    pre = "<ul>" + "".join(f"<li>{e(p)}</li>" for p in c["preconditions"]) + "</ul>"
    if pics:
        pre += "<p><strong>Attached pictures</strong></p>" + "".join(f"<p>{e(n)}</p><p><img src=\"/api/v1/attachments/{a}\" alt=\"{e(n)}\" /></p>" for n, a in pics)
    steps = "<ol>" + "".join(f"<li>{e(s)}</li>" for s in c["steps"]) + "</ol>"
    exp = "".join(f"<p><strong>Step {b['step']}:</strong></p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>" for b in c["expected"])
    exp += f"<p></p><p>{e(c['automation'])}</p>"
    return {"title": c["title"], "preconditions": pre, "steps": steps, "expected": exp, "refs": c.get("refs") or ""}
def plain(h):
    h = re.sub(r"<img[^>]*>", "[img]", h or ""); h = re.sub(r"<[^>]+>", " ", h); return re.sub(r"\s+", " ", html.unescape(h)).strip()
def main():
    pics = sorted({os.path.basename(p) for c in D for p in c.get("pictures") or []})
    missing = [p for p in pics if not os.path.exists(f"{SHOTS}/{p}")]
    print("cases", len(D), "pictures", len(pics), "missing", missing)
    if missing: sys.exit("REFUSED: picture missing")
    t = TMS(log_path=LOG)
    kids = [n for n in t.tree(1) for n in [n]]
    def find(nodes):
        for n in nodes:
            if n["id"] == SUITE: return n
            r = find(n.get("children", []))
            if r: return r
    suite = find(t.tree(1)); existing = {k["name"]: k["id"] for k in suite.get("children", [])}
    print("suite subfolders:", existing)
    if not APPLY: print("dry run: nothing written"); return
    sec = existing.get(FOLDER)
    if not sec:
        code, d = t.create_section(1, FOLDER, parent_id=SUITE, description=NOTE); d = (d or {}).get("data", d) or {}
        print("create folder", code, d.get("id")); sec = d["id"]
    ids = json.load(open(PIC)) if os.path.exists(PIC) else {}
    for p in pics:
        if p in ids: continue
        with open(f"{SHOTS}/{p}", "rb") as fh:
            r = t.s.post(t.base + "/projects/1/case-images", files={"file": (p, fh, "image/png")}, timeout=120)
        d = (r.json() if r.content else {}); d = d.get("data", d); t.log("upload_case_image", p, r.status_code)
        if r.status_code >= 300 or not d.get("id"): sys.exit(f"picture upload failed {p}: {r.status_code} {r.text[:200]}")
        ids[p] = d["id"]; json.dump(ids, open(PIC, "w"), indent=1)
    res = {"folder": sec, "created": [], "mismatch": []}
    done = {}
    if os.path.exists(f"{H}/write-result-2026-12-02.json"): done = dict(json.load(open(f"{H}/write-result-2026-12-02.json")).get("created", []))
    for c in D:
        if c["key"] in done: res["created"].append((c["key"], done[c["key"]])); continue   # never write twice after a dropped run
        body = render(c, [(os.path.basename(p), ids[os.path.basename(p)]) for p in c.get("pictures") or []])
        code, d = t.create_case(sec, case_payload(template=1, priority=2, type=7, test_layer=1, **body)); d = (d or {}).get("data", d) or {}
        if code >= 300 or not d.get("id"): res["mismatch"].append((c["key"], f"create {code} {json.dumps(d)[:200]}")); break
        cid = d["id"]; res["created"].append((c["key"], cid)); json.dump(res, open(f"{H}/write-result-2026-12-02.json", "w"), indent=1)
        got = t.case(cid); got = got.get("data", got)
        bad = [f for f in ("title", "preconditions", "steps", "expected", "refs") if plain(got.get(f)) != plain(body[f])]
        t.log("verify", cid, 200, "OK" if not bad else "MISMATCH " + ",".join(bad))
        if bad: res["mismatch"].append((c["key"], cid, bad))
        time.sleep(0.05)
    json.dump(res, open(f"{H}/write-result-2026-12-02.json", "w"), indent=1)
    print({k: (len(v) if isinstance(v, list) else v) for k, v in res.items()}); print("mismatch:", res["mismatch"])
if __name__ == "__main__": main()
