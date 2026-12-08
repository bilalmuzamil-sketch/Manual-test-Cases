"""Draft gates for the 8 Dec 2026 Ship To and Bill To drafts, plus a proposals.json for tester_readiness_check.py.
python3 gates.py <DRAFTS.json> <work folder>   (run from build/founder-mode). Read-only apart from <work folder>/suite/authoring/."""
import json, re, sys, os, html
src, work = sys.argv[1], sys.argv[2]
D = json.load(open(src)); D = D["new"] if isinstance(D, dict) else D
BLAME = r"\b(wrong|stale|out of date|outdated|blame|mistake|error in the PRD|contradict)\w*"
BUNDLE = r"\b(and then|, then|then click|and click|and save|and open|and pick|and type)\b"
probs = []
props = {}
for d in D:
    k = d["key"]; t = d["title"]; S = d["steps"]; X = d["expected"]
    if len(t) > 80: probs.append(f"{k}: title {len(t)} chars")
    if ";" in t: probs.append(f"{k}: semicolon in title")
    if [b["step"] for b in X] != list(range(1, len(S) + 1)): probs.append(f"{k}: steps {len(S)} vs result blocks {[b['step'] for b in X]}")
    if any(not b["results"] for b in X): probs.append(f"{k}: empty result block")
    if not d["automation"].startswith("AUTOMATION: "): probs.append(f"{k}: automation line")
    body = "\n".join([t] + d["preconditions"] + S + [r for b in X for r in b["results"]])
    if re.search(r"[<>]", body): probs.append(f"{k}: angle bracket")
    if re.search(r"\bC\d{5,6}\b|\b100\d{5}\b", body): probs.append(f"{k}: case id in tester text")
    if re.search(BLAME, body, re.I) and d.get("owner_format", "ours").startswith("ours"): probs.append(f"{k}: blame word: {re.search(BLAME, body, re.I).group(0)}")
    for s in S:
        if re.search(BUNDLE, s, re.I): probs.append(f"{k}: bundled step? {s}")
    if "AUTOMATION" in body: probs.append(f"{k}: AUTOMATION inside tester text")
    e = lambda s: html.escape(s, quote=False)
    exp = "".join(f"<p><strong>Step {b['step']}:</strong></p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>" for b in X)
    exp += f"<p></p><p>{e(d['automation'])}</p>"
    if not exp.rstrip().endswith(e(d["automation"]) + "</p>"): probs.append(f"{k}: AUTOMATION not last")
    props[k] = {"fields": {"title": t, "custom_preconds": "<ul>" + "".join(f"<li>{e(p)}</li>" for p in d["preconditions"]) + "</ul>",
                           "custom_steps": "<ol>" + "".join(f"<li>{e(s)}</li>" for s in S) + "</ol>", "custom_expected": exp}}
os.makedirs(f"{work}/suite/authoring", exist_ok=True)
json.dump(props, open(f"{work}/suite/authoring/proposals.json", "w"), indent=1, ensure_ascii=False)
print(f"drafts {len(D)} | gate problems {len(probs)}"); [print("GATE", p) for p in probs]
