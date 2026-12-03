#!/usr/bin/env python3
"""Rule 138 readiness check + Rule 141 gate on every body write_ct.py would write (named set, new cases and the repaired cases)."""
import json, os, sys, subprocess
H = os.path.dirname(os.path.abspath(__file__)); T = "/home/user/Manual-test-Cases/build/testing-tools"
sys.argv = ["x"]; sys.path.insert(0, H); import write_ct as W
OUT = "/tmp/claude-0/-home-user-Manual-test-Cases/06e6c85d-c9b5-5e70-a786-f21cb2d333a2/scratchpad/ctcheck"
dmap = {str(c["tms_id"]): c for c in W.DR["cases"] if c.get("tms_id")}
P = {}
for cid, r in W.RP.items():
    if r["skip"] and not (cid in dmap): continue
    c = dmap.get(cid)
    b = W.render(c) if c and c["verdict"] == "UPDATE" else {**{k: r["live"][k] for k in ("title", "preconditions", "steps")}, **W.repair(cid, r)}
    P[cid] = {"fields": {"title": b["title"], "custom_preconds": b["preconditions"], "custom_steps": b["steps"], "custom_expected": b["expected"]}}
for c in W.DR["cases"]:
    if not c.get("tms_id"):
        b = W.render(c); P[c["key"]] = {"fields": {"title": b["title"], "custom_preconds": b["preconditions"], "custom_steps": b["steps"], "custom_expected": b["expected"]}}
os.makedirs(f"{OUT}/authoring", exist_ok=True); json.dump(P, open(f"{OUT}/authoring/proposals.json", "w"))
r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", OUT, "--sample", "0"], capture_output=True, text=True)
print("\n".join(l for l in r.stdout.splitlines() if not l.startswith("READ-CONTROL"))[:6000]); print("exit", r.returncode, r.stderr[-500:])
sys.path.insert(0, T); import rule141_gate as G
bad = [(k, G.fails(v)) for k, v in P.items() if G.fails(v)]
print("cases checked", len(P), "| Rule 141 failing:", len(bad)); [print("  ", k, f) for k, f in bad[:30]]
# 18 Nov 2026 baseline, matched by library key (the temp folder's keys are TMS ids): a repaired case changes only by the TMS picture block and
# the AUTOMATION line, so a baseline case stays "fix pending"; any other failure refuses the write.
import csv
m = {r[1]: r[0] for r in list(csv.reader(open(f"{H}/../testrail-id-map.csv")))[1:]}
base = {k.split("|")[1] for k in json.load(open(f"{T}/rule141-baseline-2026-11-18.json")) if k.startswith("credit-terms|")}
real = [k for k, f in bad if m.get(k) not in base or k in dmap]
other = [l for l in r.stdout.splitlines() if l.startswith("PROBLEM") and "Rule 141" not in l]
print(f"fix pending (18 Nov baseline): {len(bad) - len(real)} | real Rule 141 failures: {real} | other hard problems: {len(other)}")
sys.exit(1 if real or other else 0)
