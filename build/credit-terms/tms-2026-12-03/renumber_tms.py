#!/usr/bin/env python3
"""3 Dec 2026: the QA lead renumbered Chris Ward's Credit Terms sheet 1-19 after the deletions (Rule 131 amendment 3 Dec). Every TMS case that
names a question number is corrected (old -> new from QUESTION-RENUMBER-MAP); 723867 named a removed question (old 2) and is reworded to the topic.
"(to be sent)" is dropped: the question is on the sheet. Edit lock on version_no; read back; runs 59 and 8 moved to the new version.
python3 renumber_tms.py [--apply]"""
import sys, json, re, html
sys.path.insert(0, "/home/user/Manual-test-Cases/build/testing-tools")
from tms_client import TMS
H = "/home/user/Manual-test-Cases/build/credit-terms/tms-2026-12-03"
APPLY = "--apply" in sys.argv
M = {int(k): v for k, v in json.load(open(f"{H}/QUESTION-RENUMBER-MAP-2026-12-03.json"))["old_to_new"].items()}
refs = json.load(open(f"{H}/question-refs-live.json"))
t = TMS(log_path=f"{H}/ops-write-2026-12-03.jsonl")
OLD2 = ("question 2 on Chris Ward&#039;s sheet (shared with him 23 Oct 2026) asks which terms those are.",
        "no term a shop can create today falls there (the engineers&#039; plan gives a term only five kinds: COD, Due on Receipt, Credit Hold, Net days and day of the following month).")
def fix(s):
    s = s.replace(*OLD2) if OLD2[0] in s else s
    s = s.replace(" (to be sent)", "")
    return re.sub(r"([Qq]uestion) (\d+)", lambda m: f"{m.group(1)} {M[int(m.group(2))]}" if int(m.group(2)) in M else m.group(0), s)
plan, res = {}, {"done": [], "mismatch": [], "locked": []}
for cid in refs:
    c = t.case(int(cid)); c = c.get("data", c)
    body = {f: fix(c[f]) for f in ("title", "preconditions", "steps", "expected") if c.get(f) and fix(c[f]) != c[f]}
    left = [m.group(0) for f in ("title", "preconditions", "steps", "expected") for m in re.finditer(r"[Qq]uestion \d+", (body.get(f) or c.get(f) or ""))]
    plan[cid] = (c["version_no"], body, left)
    print(cid, "fields", list(body), "| question refs after:", left)
if not APPLY: sys.exit()
for cid, (ver, body, _) in plan.items():
    c = t.case(int(cid)); c = c.get("data", c)
    if c["version_no"] != ver: res["locked"].append(cid); continue
    code, d = t.update_case(int(cid), body)
    g = t.case(int(cid)); g = g.get("data", g)
    ok = code < 300 and all(g.get(f) == v or html.unescape(re.sub("<[^>]+>", "", g.get(f) or "")) == html.unescape(re.sub("<[^>]+>", "", v)) for f, v in body.items())
    t.log("verify", cid, code, "OK" if ok else "MISMATCH"); (res["done"] if ok else res["mismatch"]).append(cid)
ids = [int(x) for x in res["done"]]
for r in (59, 8):
    code, d = t.call("POST", f"/runs/{r}/items/update-version", {"case_ids": ids}); res[f"run{r}"] = (code, d)
json.dump(res, open(f"{H}/renumber-result-2026-12-03.json", "w"), indent=1); print(res)
