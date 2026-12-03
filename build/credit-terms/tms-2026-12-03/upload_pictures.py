#!/usr/bin/env python3
"""Upload each Credit Terms design picture a case uses to TMS once (POST /projects/1/case-images); ids cached in picture-ids.json."""
import sys, json, os
sys.path.insert(0, "/home/user/Manual-test-Cases/build/testing-tools")
from tms_client import TMS
B = "/home/user/Manual-test-Cases/build/credit-terms"; IMG = f"{B}/design-2026-10-23/images"; OUT = f"{B}/tms-2026-12-03/picture-ids.json"
names = set(json.load(open(sys.argv[1])) if len(sys.argv) > 1 else [])
P = json.load(open(f"{B}/tms-2026-12-03/REPAIR-PLAN.json"))["plan"]
for e in P.values(): names |= set(e["pictures"])
t = TMS(); ids = json.load(open(OUT)) if os.path.exists(OUT) else {}
for n in sorted(names):
    if n in ids: continue
    with open(f"{IMG}/{n}", "rb") as fh:
        r = t.s.post(t.base + "/projects/1/case-images", files={"file": (n, fh, "image/png")}, timeout=120)
    d = r.json() if r.content else {}; d = d.get("data", d)
    t.log("upload_case_image", n, r.status_code)
    if r.status_code >= 300 or not d.get("id"): sys.exit(f"upload failed {n}: {r.status_code} {r.text[:300]}")
    ids[n] = d["id"]; json.dump(ids, open(OUT, "w"), indent=1)
print("pictures with TMS ids:", len(ids))
