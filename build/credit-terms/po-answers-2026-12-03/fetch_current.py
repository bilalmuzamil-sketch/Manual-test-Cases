#!/usr/bin/env python3
"""GET only: current text of every Credit Terms case (sections under suite folder 91454), saved as tms-current-2026-12-03.json."""
import json, sys
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, flat_tree
t = TMS()
tree = t.tree(1)
def walk(nodes, inside=False, out=None):
    out = [] if out is None else out
    for n in nodes:
        ins = inside or n.get("id") == 91454
        if ins: out.append((n["id"], n.get("name")))
        walk(n.get("children") or [], ins, out)
    return out
secs = walk(tree if isinstance(tree, list) else tree.get("sections", []))
print("sections", secs)
cases = {}
for sid, name in secs:
    for c in t.cases(1, section_id=sid):
        cases[str(c["id"])] = {"section_id": sid, "section": name, **{k: c.get(k) for k in ("title", "preconditions", "steps", "expected", "refs", "version_no", "updated_by", "created_by", "template", "custom_fields")}}
json.dump(cases, open('/home/user/Manual-test-Cases/build/credit-terms/po-answers-2026-12-03/tms-current-2026-12-03.json', 'w'), indent=1, ensure_ascii=False)
print("cases", len(cases))
