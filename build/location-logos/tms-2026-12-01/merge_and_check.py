#!/usr/bin/env python3
"""Location Logos, 1 Dec 2026: merge the drafts of REVIEW-A.json and REVIEW-B.json into FINAL-DRAFTS.json (folder "Miscellaneous" under
TMS 10000106; Mudassir's 84 cases are never edited, QA lead 1 Dec) and run the gates: tester readiness (Rule 138), Rule 141, one action per
step heuristics, a "Step N:" result for every step, titles, banned lines, record names unique to one case (Rule 137), pictures exist."""
import json, os, re, sys, html, subprocess, collections
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.abspath(f"{H}/../../testing-tools"); SHOTS = os.path.abspath(f"{H}/../design-2026-12-01/files/project/shots")
SCR = "/tmp/claude-0/-home-user-Manual-test-Cases/06e6c85d-c9b5-5e70-a786-f21cb2d333a2/scratchpad/llcheck"
D = []
for f in ("REVIEW-A.json", "REVIEW-B.json"):
    for r in json.load(open(f"{H}/{f}"))["rows"]:
        if r.get("key") and (r.get("verdict") == "NEW" or "--all" in sys.argv): D.append(r)   # QA lead 2 Dec: only NEW cases go to TMS
bad = []
keys = collections.Counter(c["key"] for c in D); bad += [f"{k}: duplicate key" for k, n in keys.items() if n > 1]
owner = collections.defaultdict(set)
for c in D:
    t = " ".join([c["title"]] + c["preconditions"] + c["steps"] + [r for b in c["expected"] for r in b["results"]])
    k = c["key"]
    if len(c["title"]) > 80 or ";" in c["title"]: bad.append(f"{k}: title")
    if re.search(r"mark (the|this) test Blocked|mark only this check Blocked", t, re.I): bad.append(f"{k}: Blocked line")
    if sorted(b["step"] for b in c["expected"]) != list(range(1, len(c["steps"]) + 1)) and sorted(set(b["step"] for b in c["expected"])) != list(range(1, len(c["steps"]) + 1)):
        bad.append(f"{k}: steps {len(c['steps'])} vs results {[b['step'] for b in c['expected']]}")
    if "<" in t: bad.append(f"{k}: \"<\" in tester text (TMS cuts text after an unescaped <; \">\" in menu paths is escaped on write)")
    if re.search(r"\bC?100\d{5}\b", t): bad.append(f"{k}: case id in tester text")
    if not str(c.get("automation", "")).startswith("AUTOMATION:"): bad.append(f"{k}: AUTOMATION line")
    if c.get("folder") != "Miscellaneous": bad.append(f"{k}: folder {c.get('folder')}")
    if not c.get("refs"): bad.append(f"{k}: refs")
    for p in c.get("pictures") or []:
        if not os.path.exists(f"{SHOTS}/{os.path.basename(p)}"): bad.append(f"{k}: picture missing {p}")
    for n in set(re.findall(r"\bLL-[A-Z0-9]+-\d+[a-z]?\b", " ".join(c["preconditions"]))): owner[n].add(k)
shared = {n: sorted(v) for n, v in owner.items() if len(v) > 1}
e = lambda s: html.escape(s or "", quote=False); P = {}
for c in D:
    P[c["key"]] = {"fields": {"title": c["title"], "custom_preconds": "<ul>" + "".join(f"<li>{e(p)}</li>" for p in c["preconditions"]) + "</ul>",
                              "custom_steps": "<ol>" + "".join(f"<li>{e(s)}</li>" for s in c["steps"]) + "</ol>",
                              "custom_expected": "".join(f"<p>Step {b['step']}:</p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>" for b in c["expected"]) + f"<p>{e(c['automation'])}</p>"}}
os.makedirs(f"{SCR}/authoring", exist_ok=True); json.dump(P, open(f"{SCR}/authoring/proposals.json", "w"))
r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", SCR, "--sample", next((a for a in sys.argv[1:] if a.isdigit()), "0")], capture_output=True, text=True)
sys.path.insert(0, T); import rule141_gate as G
r141 = [(k, G.fails(v)) for k, v in P.items() if G.fails(v)]
json.dump(D, open(f"{H}/FINAL-DRAFTS{'-ALL' if '--all' in sys.argv else ''}.json", "w"), indent=1, ensure_ascii=False)
print("drafts", len(D), dict(collections.Counter(c["verdict"] for c in D)), "held", sum(1 for c in D if c.get("held")))
print("gate problems", len(bad)); [print("  ", x) for x in bad[:30]]
print("record names in more than one case:", len(shared)); [print("  ", n, v) for n, v in list(shared.items())[:20]]
print("\n".join(l for l in r.stdout.splitlines() if not l.startswith("READ-CONTROL"))[:6000])
print("Rule 141 failing", len(r141)); [print("  ", k, f) for k, f in r141]
