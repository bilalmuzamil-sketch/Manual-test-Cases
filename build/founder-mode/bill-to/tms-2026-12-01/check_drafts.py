#!/usr/bin/env python3
"""Rebuild the readiness-check input from FINAL-DRAFTS.json and run the readiness check (Rule 138) and the Rule 141 gate on it."""
import json, os, html, sys, subprocess
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.abspath(f"{H}/../../../testing-tools")
OUT = "/tmp/claude-0/-home-user-Manual-test-Cases/06e6c85d-c9b5-5e70-a786-f21cb2d333a2/scratchpad/btcheck"
raw = json.load(open(f"{H}/FINAL-DRAFTS.json")); D = raw if isinstance(raw, list) else raw.get("cases") or raw.get("entries")
e = lambda s: html.escape(s or "", quote=False); P = {}
for c in D:
    if c["action"] == "delete": continue
    pre = "<ul>" + "".join(f"<li>{e(p)}</li>" for p in c["preconditions"]) + "</ul>"
    st = "<ol>" + "".join(f"<li>{e(s)}</li>" for s in c["steps"]) + "</ol>"
    ex = "".join(f"<p>Step {b['step']}:</p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>" for b in c["expected"]) + f"<p>{e(c['automation'])}</p>"
    P[c["key"]] = {"fields": {"title": c["title"], "custom_preconds": pre, "custom_steps": st, "custom_expected": ex}}
os.makedirs(f"{OUT}/authoring", exist_ok=True); json.dump(P, open(f"{OUT}/authoring/proposals.json", "w"))
r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", OUT, "--sample", "0"], capture_output=True, text=True)
lines = [l for l in r.stdout.splitlines() if not l.startswith("READ-CONTROL")]
print("\n".join(lines[:40]))
sys.path.insert(0, T); import rule141_gate as G
bad = [(k, G.fails(v)) for k, v in P.items() if G.fails(v)]
print("Rule 141 failing:", len(bad)); [print("  ", k, f) for k, f in bad]
