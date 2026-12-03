#!/usr/bin/env python3
"""3 Dec 2026: did Vladimir's 30 Nov edits to Credit Terms cases change what a test checks, or only the format?
For each case he last edited: compare his version with the version before it (ours), after removing what he removed on purpose
(section headings, the "Exact quotes from the source" block and everything after it, the AUTOMATION line)."""
import sys, json, re, html
sys.path.insert(0, "/home/user/Manual-test-Cases/build/testing-tools")
from tms_client import TMS
t = TMS(); L = json.load(open("/home/user/Manual-test-Cases/build/credit-terms/tms-live-2026-12-03.json"))
pl = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()
def norm(k, s):
    s = pl(s)
    if k == "expected":
        s = re.split(r"Exact quotes from the source|References from Design|AUTOMATION:", s)[0]
        s = re.sub(r"^Expected Results?\s*", "", s)
    if k == "preconditions": s = re.sub(r"^Preconditions\s*", "", s)
    return s.strip()
out = {}
for cid, f in L.items():
    if f["updated_by"] != 2: continue
    n = f["version_no"]; a = t.call("GET", f"/cases/{cid}/versions/{n-1}")[1]; a = a.get("data", a)
    d = {k: (norm(k, a.get(k)), norm(k, f.get(k))) for k in ("title", "preconditions", "steps", "expected", "refs")}
    diff = {k: v for k, v in d.items() if v[0] != v[1]}
    out[cid] = {"prev_version": n - 1, "prev_by": a.get("updated_by") or a.get("created_by"), "diff": diff}
json.dump(out, open("/home/user/Manual-test-Cases/build/credit-terms/tms-2026-12-03/VLAD-DIFF.json", "w"), indent=1, ensure_ascii=False)
s = [c for c, v in out.items() if v["diff"]]
print("Vladimir-edited cases", len(out), "| with a change beyond the removed parts:", len(s))
for c in s[:15]: print(c, {k: (v[0][:140], v[1][:140]) for k, v in out[c]["diff"].items()})
