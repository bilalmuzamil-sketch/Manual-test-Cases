#!/usr/bin/env python3
"""2 Dec 2026: the doc for Mudassir Qamar (QA lead: only new cases go to TMS; corrections of Mudassir's cases go to him so he fixes his own).
Source: REVIEW-A.json, REVIEW-B.json, mudassir-cases-2026-12-01.json, mudassir-new-cases-2026-12-02.json, write-result-2026-12-02.json."""
import json, html, re, collections
e = lambda s: html.escape(str(s or ""), quote=False)
rows = json.load(open("REVIEW-A.json"))["rows"] + json.load(open("REVIEW-B.json"))["rows"]
M = {c["id"]: c for c in json.load(open("mudassir-cases-2026-12-01.json")) + json.load(open("mudassir-new-cases-2026-12-02.json"))}
NEWID = dict(json.load(open("write-result-2026-12-02.json"))["created"])
his = {}
for r in rows:
    if not r.get("key") and (r.get("id") or r.get("tms_id")):
        his[int(r.get("id") or r.get("tms_id"))] = r
drafts = collections.defaultdict(list)
for r in rows:
    if r.get("key") and r["verdict"] == "CORRECT" and r.get("replaces"): drafts[int(r["replaces"])].append(r)
link = lambda i: f'<a href="https://tms.shopview.com/cases/{i}">{i}</a>'
def based(b):
    b = b if isinstance(b, list) else [b] if b else []
    return "<ul>" + "".join(f"<li>{e(x)}</li>" for x in b) + "</ul>" if b else ""
def case_html(r):
    o = [f"<p><strong>Title:</strong> {e(r['title'])}</p><p><strong>Preconditions:</strong></p><ul>" + "".join(f"<li>{e(p)}</li>" for p in r["preconditions"]) + "</ul>",
         "<p><strong>Steps:</strong></p><ol>" + "".join(f"<li>{e(s)}</li>" for s in r["steps"]) + "</ol>", "<p><strong>Expected result:</strong></p>"]
    for b in r["expected"]: o.append(f"<p>Step {b['step']}:</p><ul>" + "".join(f"<li>{e(x)}</li>" for x in b["results"]) + "</ul>")
    o.append(f"<p>{e(r['automation'])}</p><p><strong>References:</strong> {e(r.get('refs'))}</p>")
    if r.get("pictures"): o.append(f"<p><strong>Design pictures:</strong> {e(', '.join(r['pictures']))}</p>")
    return "".join(o)
v = collections.Counter((his.get(i) or {}).get("verdict") for i in M)
out = ["<h1>Location Logos test cases: suggested corrections for Mudassir</h1>",
       "<p>From Bilal Muzamil's QA work on Location Logos, 2 December 2026. Updated the same day with Chris Ward's answers to the four Location Logos questions (upload failure words, part sale credits, a location that cannot be found).</p>",
       "<p>We checked all " + str(len(M)) + " of your Location Logos cases in TMS against the PRD (now version 17, 25 Nov 2026), the engineering tech plan "
       "(21 Nov 2026, written against version 15), the design and every ticket under SV-12801, including your questions and Chris's answers on SV-13307. "
       "We have not changed any of your cases, results or runs. Below, for each case we think needs a fix: what is wrong, a corrected version you can "
       "paste in, and the source it rests on. Cases your suite did not cover are now in the new folder \"Miscellaneous\" (list at the end).</p>",
       f"<h2>Summary</h2><ul><li>Right as they are: {v['KEEP']} (four of them can only be checked by automation or a developer).</li>"
       f"<li>Need a correction: {v['CORRECT']}.</li><li>Possibly no longer needed: {v['RETIRE-candidate'] + v['RETIRE']}.</li></ul>",
       "<h2>What most corrections fix</h2><ul>"
       "<li>One shared precondition block (HD, LB and nine test files) on every case: a case should name only what its steps need, and records the case "
       "changes should be made just for it. HD and LB are changed by other cases, so a failure can come from an earlier case (this may explain the failures "
       "of 10002802 and 10002803 in run 54).</li>"
       "<li>Steps that do several things at once, and results not tied to a step: one action per step and a \"Step N:\" result for each.</li>"
       "<li>Steps a manual tester cannot do (browser developer tools, a developer breaking a file, \"repeat in legacy\" on an invoice that already exists, "
       "creating a part sale credit, switching the top bar where the app does not allow it).</li>"
       "<li>PRD v16-v17 changes (S2-R8a, S7-E2, S8-R2 and S8-N2, the no-logo wording of S1-E1, S3-N1, S4-E3, S6-N1, S7-N1) and the release-day "
       "comparisons, which need the same user, location, time zones and date on both sides, side by side.</li></ul>",
       "<h2>Your cases, one by one</h2>"]
for i in sorted(M):
    r = his.get(i) or {}; c = M[i]; verdict = r.get("verdict", "not reviewed")
    out.append(f"<h3>{link(i)} {e(c['title'])}</h3><p><strong>Our view:</strong> {e(verdict)}"
               + (f" (run 54: {e((c.get('run54') or {}).get('status'))})" if c.get("run54") else "") + f". {e(r.get('reason'))}</p>")
    for d in drafts.get(i, []):
        dr = d.get("doc_row") or {}
        if d.get("no_manual"):
            out.append(f"<p><strong>What is wrong:</strong> {e(dr.get('wrong'))}</p><p><strong>Chris Ward's answer (2 Dec 2026):</strong> {e(dr.get('changed'))}</p>"
                       + "<p><strong>Based on:</strong></p>" + based(dr.get("based_on"))); continue
        out.append(f"<p><strong>What is wrong:</strong> {e(dr.get('wrong'))}</p><p><strong>Corrected version:</strong></p>" + case_html(d)
                   + "<p><strong>Based on:</strong></p>" + based(dr.get("based_on")))
nm = []
for f in ("REVIEW-A.json", "REVIEW-B.json"):
    nm += json.load(open(f)).get("no_manual_case") or []
out.append("<h2>Behaviours a manual tester cannot check</h2><ul>" + "".join(f"<li>{e(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False))}</li>" for x in nm) + "</ul>")
out.append("<h2>New cases in the folder \"Miscellaneous\"</h2><p>Each covers something the sources need and no case of yours covers.</p><ul>")
for r in rows:
    if r.get("key") in NEWID: out.append(f"<li>{link(NEWID[r['key']])} {e(r['title'])}</li>")
out.append("</ul><h2>Chris Ward's answers (2 Dec 2026)</h2><ul><li>Upload failure: check the exact words. Lost connection shows \"Network Error\" for 10 seconds; the saved logo stays.</li>"
           "<li>S2-R8a is now in SV-12957, and the verification tasks point at PRD version 17.</li>"
           "<li>Part sale credits: test existing ones only (made before they were retired); \"the location of the invoice it credits\" is a developer check.</li>"
           "<li>No user can delete a location, so S3-E1, S8-R2 and S4-E5 are developer checks with prepared data.</li></ul>")
open("MUDASSIR-DOC-2026-12-02.html", "w").write("<html><head><meta charset='utf-8'></head><body>" + "\n".join(out) + "</body></html>")
print(v, "drafts for", len(drafts), "of his cases; bytes", sum(map(len, out)), "no_manual", len(nm))
