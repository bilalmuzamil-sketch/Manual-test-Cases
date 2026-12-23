#!/usr/bin/env python3
"""question_gate.py: no question for a developer or product owner is drafted until its proof is on file (L0065).
On 23 Dec 2026 two questions for a developer were drafted and both were wrong. This gate reads a claim file and checks
the proof itself: evidence files must exist and must CONTAIN the words quoted from them.
  python3 build/testing-tools/question_gate.py --new > claim.json      then fill it in
  python3 build/testing-tools/question_gate.py --check claim.json      exit 0 = may be drafted, 1 = must not
"""
import json, os, re, sys
NEW = {"question": "", "for": "developer | product owner", "facts": [{"fact": "", "how": "seen on the site | read in the code", "file": "", "words": ""}],
 "times_seen": 0, "control": {"what": "the same thing working somewhere", "file": "", "words": ""},
 "requirement": {"file": "", "words": ""}, "searched": {"notes": "", "requirements": "", "answered questions": "", "slack": ""},
 "without_the_feature": {"does_the_same": None, "how_checked": "", "where": ""},
 "deliberate": {"is_deliberate": None, "how_checked": "", "where": ""}, "why_this_person": "", "why_i_could_be_wrong": "", "how_ruled_out": ""}
N = lambda s: re.sub(r'[\W_]+', ' ', s.lower()).strip()
def proof(e, name, bad):
    f, w = (e or {}).get("file", ""), (e or {}).get("words", "")
    if not f or not os.path.isfile(f): bad.append(f"{name}: no such proof file ({f or 'none named'})")
    elif len(N(w)) < 8 or N(w) not in N(open(f, errors='ignore').read()): bad.append(f"{name}: the quoted words are not in {f}")
def check(c):
    bad = []; dev = c.get("for") == "developer"
    if c.get("for") not in ("developer", "product owner"): bad.append("for: say developer or product owner")
    if len(c.get("question", "")) < 20 or "?" not in c.get("question", ""): bad.append("question: missing, or not a question")
    if not c.get("facts"): bad.append("facts: none listed")
    for i, f in enumerate(c.get("facts") or [], 1):
        proof(f, f"fact {i}", bad)
        if f.get("how") != "seen on the site": bad.append(f"fact {i}: only read in the code or assumed; see it on the site or take it out of the question")
    if (c.get("times_seen") or 0) < 2: bad.append("times_seen: must be seen at least twice, on separate records")
    proof(c.get("control"), "control", bad); proof(c.get("requirement"), "requirement", bad)
    for k in NEW["searched"]:
        if len((c.get("searched") or {}).get(k, "")) < 10: bad.append(f"searched: {k} not searched (write what was searched and found)")
    for k, y in (("without_the_feature", "does_the_same"), ("deliberate", "is_deliberate")):
        d = c.get(k) or {}
        if d.get(y) not in (True, False) or len(d.get("how_checked", "")) < 10 or len(d.get("where", "")) < 5: bad.append(f"{k}: not checked")
        elif d[y] and dev: bad.append(f"{k}: yes, so this is not a developer's mistake; at most a product owner's decision")
    for k in ("why_this_person", "why_i_could_be_wrong", "how_ruled_out"):
        if len(c.get(k, "")) < 20: bad.append(f"{k}: not answered")
    return bad
if __name__ == "__main__":
    if sys.argv[1:] == ["--new"]: print(json.dumps(NEW, indent=1)); sys.exit(0)
    if len(sys.argv) != 3 or sys.argv[1] != "--check": sys.exit(__doc__)
    b = check(json.load(open(sys.argv[2]))); print("\n".join("NOT READY  " + x for x in b) or "PROVED: the question may be drafted (his yes is still needed to send or post it)"); sys.exit(1 if b else 0)
