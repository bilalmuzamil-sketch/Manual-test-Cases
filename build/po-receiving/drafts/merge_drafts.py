#!/usr/bin/env python3
"""Merge DRAFTS-W1..W9 into ALL-DRAFTS-2026-12-21.json and authoring/proposals.json; print a self-check summary."""
import json, glob, os, re, html, collections
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(H)
e = lambda s: html.escape(s or "", quote=False)
allc, keys, probs = [], collections.Counter(), []
for f in sorted(glob.glob(os.path.join(H, "DRAFTS-W*-2026-12-21.json"))):
    d = json.load(open(f)); d = d if isinstance(d, list) else d.get("drafts", d.get("cases", []))
    for c in d: c["_worker"] = os.path.basename(f)[7:9]; allc.append(c); keys[c["key"]] += 1
for k, n in keys.items():
    if n > 1: probs.append(f"duplicate key {k} x{n}")
P = {}
for c in allc:
    k = c["key"]
    st, ex = c.get("steps", []), c.get("expected", [])
    if [b.get("step") for b in ex] != list(range(1, len(st) + 1)): probs.append(f"{k}: steps {len(st)} vs expected blocks {[b.get('step') for b in ex]}")
    if len(c.get("title", "")) > 80 or ";" in c.get("title", ""): probs.append(f"{k}: title {len(c['title'])} chars")
    if not str(c.get("automation", "")).startswith("AUTOMATION: "): probs.append(f"{k}: automation")
    P[k] = {"fields": {"title": c["title"],
        "custom_preconds": "<ul>" + "".join(f"<li>{e(p)}</li>" for p in c.get("preconditions", [])) + "</ul>",
        "custom_steps": "<ol>" + "".join(f"<li>{e(s)}</li>" for s in st) + "</ol>",
        "custom_expected": "".join(f"<p>Step {b['step']}:</p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>" for b in ex) + f"<p>{e(c.get('automation'))}</p>",
        "refs": c.get("refs", "")}, "folder_path": c.get("folder_path"), "held": c.get("held", False)}
json.dump(allc, open(os.path.join(H, "ALL-DRAFTS-2026-12-21.json"), "w"), indent=1, ensure_ascii=False)
json.dump(P, open(os.path.join(ROOT, "authoring", "proposals.json"), "w"), indent=1, ensure_ascii=False)
fold = collections.Counter(c.get("folder_path", "?") for c in allc)
print("drafts", len(allc), "held", sum(1 for c in allc if c.get("held")), "no_manual", sum(1 for c in allc if c.get("no_manual")))
print("per worker", dict(collections.Counter(c["_worker"] for c in allc)))
for f_, n in sorted(fold.items()): print(f"  {n:4} {f_}")
print("problems", len(probs)); [print("  ", p) for p in probs[:60]]
