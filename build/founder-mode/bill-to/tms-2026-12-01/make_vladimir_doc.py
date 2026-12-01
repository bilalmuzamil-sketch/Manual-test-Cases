#!/usr/bin/env python3
"""Builds the doc for Vladimir (QA lead, 1 Dec 2026: "where you update correct something which Vlad created I would need the google doc
to tell Vlad where he was wrong and what I updated and based on what"). Source: the doc rows in REVIEW-A/B/C.json, the final drafts,
write-result-2026-12-01.json (new case ids) and fix_rule141.py (the second pass). Output: VLADIMIR-DOC-2026-12-01.html (uploaded as a Google Doc)."""
import json, re, html, os
H = os.path.dirname(os.path.abspath(__file__)); e = lambda s: html.escape(str(s or ""), quote=False)
A = json.load(open(f"{H}/REVIEW-A.json")); B = json.load(open(f"{H}/REVIEW-B.json")); C = json.load(open(f"{H}/REVIEW-C.json"))
raw = json.load(open(f"{H}/FINAL-DRAFTS.json")); D = raw if isinstance(raw, list) else raw.get("cases") or raw.get("entries")
RES = json.load(open(f"{H}/write-result-2026-12-01.json")) if os.path.exists(f"{H}/write-result-2026-12-01.json") else {}
NEWID = {k: i for k, i in RES.get("created", [])}
FIN = {str(c.get("tms_id") or c["key"]): c for c in D}; BYKEY = {c["key"]: c for c in D}
TAGS = [  # generic format findings: (sentence pattern, short tag)
    (r"title was longer than 80|joined two checks|message code a tester", "title shortened to one check, 80 characters or fewer"),
    (r"mark (?:it|the test) Blocked", "the \"mark the test Blocked\" line removed"),
    (r"two (?:or more )?things at once", "steps split to one action each"),
    (r"no \"Step N:\" result|not tied to (?:the steps|a step)|did not start with \"Step N:\"", "a \"Step N:\" result for every step"),
    (r"checked two separate behaviours", "split into separate cases"),
    (r"only run on production around the Bill To release but had no hold", "marked as a release-day case (AUTOMATION: HOLD)"),
    (r"compared with production or with a pre-release copy", "comparison now names the same conditions on both sides"),
    (r"\(\"today\"\) without naming the time zone", "time zone and midday rule added for the day-based result"),
]
GEN_CHANGED = r"Shortened the title|Removed (?:that line|every such sentence)|Split them so each step|Added a (?:result for every step|\"Step)|Preconditions now open|everything else Vladimir wrote|AUTOMATION|folded a look-only"
def sents(t): return [s.strip() for s in re.split(r'(?<=[.!?])\s+(?=[A-Z"(])', t or "") if s.strip()]
def rows():
    for r in A["rows"]:
        d = r.get("doc_row")
        if d: yield str(r["tms_id"] or r.get("draft_key")), r["verdict"], r.get("live_title") or r.get("title"), d.get("what_was_wrong"), d.get("what_we_changed"), d.get("based_on")
    for r in B["rows"]:
        d = r.get("doc")
        if d: yield str(r["tms_id"] or r.get("key")), r["verdict"], r.get("live_title") or r.get("title"), d.get("wrong"), d.get("changed"), d.get("based_on")
def short(b, n=230):
    """source reference + its quote cut to the first n characters (the full quotes are in the repo's review files)"""
    b = re.sub(r"\s+", " ", str(b)).strip()
    b = re.sub(r"PRD \"?Bill To\"? v21 \(Confluence 1003585538[^)]*\),?", "PRD v21,", b)
    b = re.sub(r"[Tt]ech plan \"?Bill To\"?,? (?:rev(?:ision)? 4)? ?\([^)]*\),?", "Tech plan rev 4,", b)
    return b if len(b) <= n else b[:n].rsplit(" ", 1)[0] + " …\""
def link(tid):
    return f'<a href="https://tms.shopview.com/cases/{tid}">{tid}</a>'
R141 = {"10000722","10000727","10000728","10000729","10000730","10000746","10000750","10000922","10005184","10000767","10005180","10000774","10000784",
        "10000785","10000789","10000804","10005185","10000838","10000837","10000841","10000844","10005189","10000846","10005190","10000851","10000853",
        "10000855","10000857","10000860","10000881","10005191","10005192","10005193","10000877","10000878","10000880","10000889","10005195","10005179"}
corr, new, ret = [], [], []
for tid, v, title, wrong, changed, based in rows():
    if v == "RETIRE": ret.append((tid, title, wrong, changed, based)); continue
    if v == "NEW": continue
    if v != "CORRECT": continue
    tags, rest = [], []
    for s in sents(wrong):
        t = next((tg for p, tg in TAGS if re.search(p, s)), None)
        (tags.append(t) if t else rest.append(s)) if not (t and t in tags) else None
    rch = [s for s in sents(changed) if not re.search(GEN_CHANGED, s)]
    corr.append((tid, title, tags, rest, rch, based))
out = []
w = out.append
w("<h1>Bill To test cases in TMS: what we changed in your cases, and why</h1>")
w("<p>For Vladimir Tomovic, from Bilal Muzamil's QA work on Bill To, 1 December 2026.</p>")
w("<p>On 27 November you reworked every Bill To case in TMS against PRD v18. Since then the PRD moved to v21 (30 November), the design "
  "changed on 1 December, and the engineering tech plan (revision 4, 27 November) was shared with us. We checked every one of your 231 "
  "cases against all of them, kept what was right (including your record names and much of your data), corrected what was out of date "
  "or mistaken, and added what no case covered. No run had any result on a Bill To case, so no result was lost; runs keep the case "
  "version they were created with.</p>")
w("<h2>Sources we checked against</h2><ul>"
  "<li>PRD \"Bill To\" v21, Confluence page 1003585538, Chris Ward, last changed 30 Nov 2026 (read in full 1 Dec 2026).</li>"
  "<li>Tech plan \"Bill To\" revision 4, 27 Nov 2026 (written against PRD v18; where it and the PRD differ, the PRD wins).</li>"
  "<li>Design version 1796113750-b233 (1 Dec 2026): pages 4 and 5 changed, pages 1-3, 6 and 7 unchanged since 9 Nov.</li>"
  "<li>Epic SV-12289, its 19 stories and verification tasks (the stories lag the PRD; the PRD wins).</li>"
  "<li>Chris Ward's answers in the Bill To question sheet.</li></ul>")
nfmt = sum(1 for c in corr if not c[3] and not c[4]); ncont = len(corr) - nfmt
w(f"<h2>Summary</h2><ul><li>Kept as you wrote them: 6 (pictures and the AUTOMATION line added).</li><li>Corrected: {len(corr)} "
  f"({ncont} where what the tester checks changed, {nfmt} format only).</li><li>Retired: {len(ret)}.</li>"
  f"<li>New cases: {len([c for c in D if c['action']=='create'])}, including a new folder \"Design — how it looks\".</li></ul>")
w("<h2>Changes made to every case</h2><ul>"
  "<li>Design pictures are attached to every case again, under \"Attached pictures\" in the Preconditions (the rework had dropped them).</li>"
  "<li>Every case ends with an AUTOMATION line.</li>"
  "<li>Preconditions start \"Sign in as a user whose role has …\" and name the exact permissions the steps need (your practice, now our standard).</li>"
  "<li>Records keep a unique per-case name such as \"BT-S1-1 Payer\" (your practice, now our standard).</li>"
  "<li>Each step is one action, and each step has its own \"Step N:\" result.</li>"
  "<li>No case tells the tester to mark it Blocked.</li></ul>")
w("<h2>Where what the tester checks changed</h2>")
for tid, title, tags, rest, rch, based in corr:
    if not rest and not rch: continue
    f = FIN.get(tid, {})
    w(f"<h3>{link(tid)} {e(f.get('title') or title)}</h3>")
    if title and f.get("title") and title != f.get("title"): w(f"<p><em>Your title:</em> {e(title)}</p>")
    w(f"<p><strong>What was wrong:</strong> {e(' '.join(rest) or 'See the changes below.')}</p>")
    if rch: w(f"<p><strong>What we changed:</strong> {e(' '.join(rch))}</p>")
    if tags: w(f"<p><strong>Also:</strong> {e('; '.join(tags))}.</p>")
    bl = [short(b) for b in (based if isinstance(based, list) else [based] if based else []) if not re.match(r"\s*(?:Rule|Rules)\b", str(b))]
    if bl: w("<p><strong>Based on:</strong></p><ul>" + "".join(f"<li>{e(b)}</li>" for b in dict.fromkeys(bl)) + "</ul>")
w("<h2>Format-only corrections</h2><p>What the tester checks is unchanged in these cases; only the shape changed, as listed.</p><ul>")
for tid, title, tags, rest, rch, based in corr:
    if rest or rch: continue
    f = FIN.get(tid, {})
    w(f"<li>{link(tid)} {e(f.get('title') or title)}: {e('; '.join(tags) or 'shape brought to the standard')}.</li>")
w("</ul>")
w("<h2>Second pass on 1 December: comparisons and dates</h2><p>These cases were changed again so that a comparison or a date result "
  "cannot be judged under different conditions: wording such as \"as today\" or \"as before\" was replaced by the exact text where a source "
  "gives it; a release-day comparison now names the same user, the same location, the same app and computer time zone, the same as-of "
  "date, the before-release copy open side by side in the same sitting, and a screenshot of both sides; a result that depends on the day "
  "says to run the test around midday with the app's time zone matching the computer's.</p><ul>")
for tid in sorted(R141):
    f = FIN.get(tid) or BYKEY.get(tid) or {}; i = NEWID.get(tid, tid)
    w(f"<li>{link(i) if str(i).isdigit() else e(i)} {e(f.get('title'))}</li>")
w("</ul>")
w("<h2>Retired</h2>")
for tid, title, wrong, changed, based in ret:
    w(f"<h3>{link(tid)} {e(title)}</h3><p><strong>Why:</strong> {e(wrong)}</p><p>{e(changed)}</p>")
    bl = based if isinstance(based, list) else [based] if based else []
    if bl: w("<ul>" + "".join(f"<li>{e(b)}</li>" for b in bl) + "</ul>")
w("<h2>New cases</h2><p>Each one covers something a current source requires and no case covered.</p><ul>")
why = {}
for r in A["rows"]:
    if r["verdict"] == "NEW" and r.get("doc_row"): why[r.get("draft_key")] = r["doc_row"]
for r in B["rows"]:
    if r["verdict"] == "NEW" and r.get("doc"): why[r.get("key") or r.get("tms_id")] = {"what_was_wrong": r["doc"].get("wrong"), "based_on": r["doc"].get("based_on")}
for r in C["new_design_cases"]: why[r["key"]] = r.get("doc_row") or {}
def src_name(b):
    b = (b[0] if isinstance(b, list) and b else b) or ""; b = re.sub(r"<[^>]+>", " ", html.unescape(str(b)))
    return re.split(r":\s*\"", short(b, 400), 1)[0][:160].strip()
for c in D:
    if c["action"] != "create": continue
    d = why.get(c["key"], {}); i = NEWID.get(c["key"])
    reason = sents(d.get("what_was_wrong"))[:1]
    held = " (held until the PO answers)" if c.get("held") else ""
    w(f"<li>{link(i) if i else e(c['key'])} {e(c['title'])}{held}. {e(' '.join(reason))} <em>Based on:</em> {e(src_name(d.get('based_on')))}</li>")
w("</ul>")
w("<h2>What we took from your cases</h2><ul>"
  "<li>Unique per-case record names (\"BT-S1-1 Payer\" instead of \"customer A\"): adopted everywhere.</li>"
  "<li>The exact permissions in the sign-in line instead of \"an Admin\": adopted everywhere.</li>"
  "<li>Data chosen so the result proves itself, with a control record beside it; reload after an immediate save; two browser tabs to test a "
  "refusal by hand; a screenshot first, then \"nothing moved\": kept wherever you used them.</li></ul>"
  "<p>One practice we did not keep: asking the tester to write the app's current text in the result comment when no source gives that text. "
  "The expected result has to come from a source; where none gives the text, we ask Chris Ward instead.</p>")
open(f"{H}/VLADIMIR-DOC-2026-12-01.html", "w").write("<html><head><meta charset='utf-8'></head><body>" + "\n".join(out) + "</body></html>")
print("content", ncont, "format", nfmt, "retired", len(ret), "bytes", sum(len(x) for x in out))
