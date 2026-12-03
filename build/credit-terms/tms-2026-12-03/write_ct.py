#!/usr/bin/env python3
"""Credit Terms in TMS, 3 Dec 2026 (QA lead: "Named set + TMS repairs (Recommended)"). One write per case:
- named set (V10-DRAFTS-2026-12-03.json, reviewed): UPDATE = full rewrite in the live shape; DELETE = soft delete; NEW = create.
- every other case of ours: repair only -- the "stored in TestRail" picture links replaced by the pictures attached in TMS, and the
  AUTOMATION line put back at the end of Expected (AUTO-OVERRIDES.json can change it, e.g. a hold released by the PO re-check).
- Vladimir's two cases and any case flagged Automated are not touched.
Edit lock: a case is written only if its live version_no/updated_by still equal REPAIR-PLAN.json's read. Every write is read back.
python3 write_ct.py             dry run (plan + gates)
python3 write_ct.py --apply     write"""
import sys, os, json, re, html, time
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(H)
sys.path.insert(0, "/home/user/Manual-test-Cases/build/testing-tools")
from tms_client import TMS, case_payload
APPLY = "--apply" in sys.argv
ONLY = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else None
RP = json.load(open(f"{H}/REPAIR-PLAN.json"))["plan"]
DR = json.load(open(f"{H}/V10-DRAFTS-2026-12-03.json")) if os.path.exists(f"{H}/V10-DRAFTS-2026-12-03.json") else {"cases": []}
OV = json.load(open(f"{H}/AUTO-OVERRIDES.json")) if os.path.exists(f"{H}/AUTO-OVERRIDES.json") else {}
PIC = json.load(open(f"{H}/picture-ids.json"))
LOG = f"{H}/ops-write-2026-12-03.jsonl"
e = lambda s: html.escape(s or "", quote=False)
BLOCK = re.compile(r'<p><strong>Attached pictures \(stored in TestRail[^<]*</strong></p><ul>.*?</ul>', re.S)

def picblock(names):
    if not names: return ""
    return "<p><strong>Attached pictures</strong></p>" + "".join(
        f"<p>{e(n)}</p><p><img src=\"/api/v1/attachments/{PIC[n]}\" alt=\"{e(n)}\" /></p>" for n in names)

def render(c):
    pre = "<ul>" + "".join(f"<li>{e(p)}</li>" for p in c["preconditions"]) + "</ul>" + picblock(c.get("pictures") or [])
    steps = "<ol>" + "".join(f"<li>{e(s)}</li>" for s in c["steps"]) + "</ol>"
    exp = "".join(f"<p>Step {b['step']}:</p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>" for b in c["expected"])
    if c.get("note"): exp += f"<p></p><p>{e(c['note'])}</p>"
    if c.get("automation"): exp += f"<p></p><p>{e(c['automation'])}</p>"   # Vladimir's own cases carry none (Rule 143)
    return {"title": c["title"], "preconditions": pre, "steps": steps, "expected": exp, "refs": c.get("refs") or ""}

def repair(cid, r):
    lv = r["live"]; pre = lv["preconditions"] or ""
    if r["pictures"]: pre = BLOCK.sub(lambda m: picblock(r["pictures"]), pre)
    a = OV.get(cid, r["automation"])
    exp = (lv["expected"] or "") + f"<p></p><p>{e(a)}</p>"
    return {"preconditions": pre, "expected": exp}

def plain(h):
    h = re.sub(r"<img[^>]*>", "[img]", h or ""); h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", html.unescape(h)).strip()

def gates(cases):
    bad = []
    for c in cases:
        if c["verdict"] not in ("UPDATE", "NEW"): continue
        k = c["key"]; t = " ".join([c["title"]] + c["preconditions"] + c["steps"] + [x for b in c["expected"] for x in b["results"]] + [c.get("note") or ""])
        if len(c["title"]) > 80 or ";" in c["title"]: bad.append(f"{k}: title")
        if re.search(r"mark (the|this) test Blocked", t, re.I): bad.append(f"{k}: Blocked line")
        if sorted(b["step"] for b in c["expected"]) != list(range(1, len(c["steps"]) + 1)): bad.append(f"{k}: steps vs results")
        if re.search(r"[<>]", t): bad.append(f"{k}: angle bracket")
        if re.search(r"\b(C?7\d{5}|100\d{5})\b", t): bad.append(f"{k}: case id in tester text")
        if c.get("owner_format") != "vladimir" and not (c.get("automation") or "").startswith("AUTOMATION:"): bad.append(f"{k}: AUTOMATION line")
        if not c.get("refs"): bad.append(f"{k}: refs")
        for p in c.get("pictures") or []:
            if p not in PIC: bad.append(f"{k}: picture not uploaded {p}")
    return bad

def main():
    dmap = {str(c["tms_id"]): c for c in DR["cases"] if c.get("tms_id")}
    new = [c for c in DR["cases"] if not c.get("tms_id")]
    g = gates(DR["cases"])
    plan = []
    for cid, r in RP.items():
        if ONLY and cid not in ONLY: continue
        c = dmap.get(cid)
        if r["skip"] and not (c and c.get("owner_format") == "vladimir" and r["live"]["automation_status"] != 3): continue
        if c and c["verdict"] == "DELETE": plan.append(("delete", cid, None))
        elif c and c["verdict"] == "UPDATE": plan.append(("update", cid, render(c)))
        else: plan.append(("repair", cid, repair(cid, r)))
    for c in new:
        if ONLY and c["key"] not in ONLY: continue
        plan.append(("create", c["key"], (c["folder"], render(c))))
    from collections import Counter
    print("plan", Counter(p[0] for p in plan), "| gate failures", len(g)); [print("  ", x) for x in g[:40]]
    if not APPLY or g: return
    t = TMS(log_path=LOG); res = {"done": [], "skipped_locked": [], "mismatch": []}
    FOLD = {}
    def folder(name):   # "Miscellaneous" / "Miscellaneous/Design — how it looks" under suite folder 91454 (QA lead 3 Dec: a separate folder)
        if str(name).isdigit(): return int(name)
        if name in FOLD: return FOLD[name]
        parent = 91454
        for part in name.split("/"):
            kids = {n["name"]: n["id"] for n in walk(t.tree(1)) if n.get("parent_id") == parent}
            if part not in kids:
                code, d = t.create_section(1, part, parent_id=parent); d = (d or {}).get("data", d) or {}
                if code >= 300: sys.exit(f"folder create failed {part}: {code}")
                kids[part] = d["id"]
            parent = kids[part]
        FOLD[name] = parent; return parent
    def walk(nodes):
        for n in nodes:
            yield n; yield from walk(n.get("children", []))
    for op, cid, body in plan:
        if op != "create":
            got = t.case(int(cid)); got = got.get("data", got); lv = RP[cid]["live"]
            if got.get("version_no") != lv["version_no"] or got.get("updated_by") != lv["updated_by"] or got.get("automation_status") == 3:
                res["skipped_locked"].append(cid); continue
        if op == "delete":
            code, _ = t.delete_case(int(cid)); res["done"].append((op, cid, code)); continue
        if op == "create":
            sec, b = body; code, d = t.create_case(folder(sec), case_payload(template=1, priority=2, type=7, test_layer=1, **b))
            d = (d or {}).get("data", d) or {}
            if code >= 300 or not d.get("id"): res["mismatch"].append((cid, f"create {code}")); continue
            key, cid, body = cid, str(d["id"]), b
        else:
            code, d = t.update_case(int(cid), body)
            if code >= 300: res["mismatch"].append((cid, f"{op} {code} {json.dumps(d)[:200]}")); continue
        got = t.case(int(cid)); got = got.get("data", got)
        bad = [f for f in body if f != "refs" and plain(got.get(f)) != plain(body[f])]
        t.log("verify", cid, 200, "OK" if not bad else "MISMATCH " + ",".join(bad))
        res["done"].append((op, key if op == "create" else cid, cid, "OK" if not bad else bad))
        if bad: res["mismatch"].append((cid, bad))
        time.sleep(0.05)
    json.dump(res, open(f"{H}/write-result-2026-12-03{'-only' if ONLY else ''}.json", "w"), indent=1)
    print({k: len(v) for k, v in res.items()}); print("mismatch:", res["mismatch"][:20], "locked:", res["skipped_locked"][:20])

if __name__ == "__main__":
    main()
