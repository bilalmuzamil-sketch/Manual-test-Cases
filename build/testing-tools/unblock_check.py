#!/usr/bin/env python3
"""unblock_check.py: Rule 131. Every route of our own is tried and written down before a hold or a question.
Used by question_gate.py (every question) and tms_client.py (every NEW "AUTOMATION: HOLD").
  python3 build/testing-tools/unblock_check.py --new > build/hold-proofs/<case id>.json     then fill it in
  python3 build/testing-tools/unblock_check.py --check <file>                               exit 0 = every route tried
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KINDS = ("on the screen", "behind the screen", "our own data", "another role or setting", "another test site", "earlier notes or code")
ONLY_THEY = ("a decision about what the product should do", "a sign-in or key", "work on a system we cannot reach", "a feature that is not on the site yet")
NEW = {"only_they_can_give": " | ".join(ONLY_THEY), "routes": [{"kind": k, "what_was_done": "", "what_came_back": "", "file": ""} for k in KINDS]}
def check(u):
    u = u or {}; bad = []; ok = []
    if u.get("only_they_can_give") not in ONLY_THEY: bad.append("unblock: say what only that person can give: " + " | ".join(ONLY_THEY))
    for i, r in enumerate(u.get("routes") or [], 1):
        f = r.get("file", "")
        if r.get("kind") not in KINDS: bad.append(f"unblock route {i}: kind must be one of {KINDS}")
        elif len(r.get("what_was_done", "")) < 15 or len(r.get("what_came_back", "")) < 10: bad.append(f"unblock route {i} ({r['kind']}): not tried, or not written down")
        elif not f or not os.path.isfile(os.path.join(ROOT, f)): bad.append(f"unblock route {i} ({r['kind']}): no proof file ({f or 'none named'})")
        else: ok.append(r)
    if len(ok) < 5: bad.append(f"unblock: {len(ok)} routes tried and proved, at least 5 needed (Rule 131)")
    for k in KINDS[:2]:
        if k not in [r["kind"] for r in ok]: bad.append(f"unblock: nothing tried {k}")
    return bad
def hold_problems(case_id, new_expected, live_expected):
    """Problems with putting a NEW hold on a test; [] when it is no new hold."""
    m = "AUTOMATION: HOLD"
    if m not in (new_expected or "") or m in (live_expected or ""): return []
    p = os.path.join(ROOT, "build/hold-proofs/%s.json" % case_id)
    return check(json.load(open(p))) if os.path.isfile(p) else ["no build/hold-proofs/%s.json: try to unblock it first (Rule 131)" % case_id]
if __name__ == "__main__":
    if sys.argv[1:] == ["--new"]: print(json.dumps(NEW, indent=1)); sys.exit(0)
    if len(sys.argv) != 3 or sys.argv[1] != "--check": sys.exit(__doc__)
    b = check(json.load(open(sys.argv[2]))); print("\n".join("NOT READY  " + x for x in b) or "TRIED: every route is written down"); sys.exit(1 if b else 0)
