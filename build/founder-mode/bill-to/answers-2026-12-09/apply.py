#!/usr/bin/env python3
"""Bill To, Chris Ward's answers to questions 31-35 and PRD v28 (9 Dec 2026). QA lead: "Named set of 3 (Recommended)" and
"Delete, keep a copy (Recommended)".
  10005947  release (Q31 (a), PRD v28 release-day list, 10th change): hold removed, rewritten top to bottom.
  10005419  rewrite (Q34 (c)): the app's own tooltip, a dark grey box just under the field, no arrow, kept inside the window.
  10000869  drop (Q33 (a), PRD v28 S19-R10: Public API invoice create stays switched off): copy kept, out of run 62, deleted.
Gates: Bill To draft gates, Rule 138 readiness, Rule 141, one field per step. Edit lock: live version_no must equal the export
tms-live-2026-12-09b.json. Rule 142: results snapshots before/after (around this script).
  python3 apply.py [--apply]"""
import sys, os, json, subprocess, html, re
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(H); REPO = os.path.abspath(f"{B}/../../..")
T = f"{REPO}/build/testing-tools"; sys.path.insert(0, T); sys.path.insert(0, f"{B}/tms-2026-12-01")
from tms_client import TMS
import write_tms as W
APPLY = "--apply" in sys.argv
LIVE = {c["id"]: c for c in json.load(open(f"{H}/tms-live-2026-12-09b.json"))}
LOG = f"{H}/ops-write-2026-12-09.jsonl"; RES = f"{H}/write-result-2026-12-09.json"; RUN = 62
SCR = "/tmp/claude-0/s/009377708766/scratchpad/bt-answers-1209"
SHOTS = "build/founder-mode/bill-to/design-2026-11-09/files/project/shots/"
DROP = 10000869

D = [
 {"key": "Q31-10005947", "tms_id": 10005947, "action": "update",
  "title": "On release day Change Customer stays available while a deposit is held",
  "preconditions": [
   "Sign in as a user whose role has 'Work orders → Create & Edit', on the production test account at \"Location A\", right after the Bill To release.",
   "Customer \"BT-REL-13 Solo\" exists on production, bills itself, has no saved \"Bill Invoices To\", and has two contacts, \"BT-REL-13 Contact 1\" and \"BT-REL-13 Contact 2\".",
   "Work order BT-REL-13, for \"BT-REL-13 Solo\" with contact \"BT-REL-13 Contact 1\", was created before the release, is Approved, and holds one $10.00 deposit taken on its Finance tab before the release, not reversed. Before the release, a screenshot of its Customer card was saved (Change Customer greyed out), by the same user, at the same location you use now.",
   "The attached pictures show a work order billed to someone else; this test uses a work order that bills itself.",
   "Use the same user and the same location, and make sure the app's time-zone setting and your computer's time zone are both the same as when the before-release copy above was made (and the same as-of date, where one applies).",
   "In this same sitting, keep the before-release copy open side by side with the screen, and take a screenshot of both sides for each result."],
  "steps": [
   "Open work order BT-REL-13's Finance tab.",
   "Expand the Customer card.",
   "Click \"Change Customer\" (the two arrows at the top right of the Customer card).",
   "Pick contact \"BT-REL-13 Contact 2\", keeping \"BT-REL-13 Solo\" as the customer.",
   "Confirm the change."],
  "expected": [
   {"step": 1, "results": ["Work order BT-REL-13 is for \"BT-REL-13 Solo\", status Approved, and its Finance tab lists the $10.00 deposit, not reversed."]},
   {"step": 2, "results": ["\"Bill To\" reads \"This customer\" and is read-only.",
                           "The \"Change Customer\" button is shown and enabled, not greyed out as in the before-release screenshot."]},
   {"step": 3, "results": ["The customer picker opens with \"BT-REL-13 Solo\" picked."]},
   {"step": 4, "results": ["\"BT-REL-13 Contact 2\" is picked."]},
   {"step": 5, "results": ["The change goes through with no error. The Customer card shows contact \"BT-REL-13 Contact 2\", and \"Bill To\" still reads \"This customer\"."]}],
  "automation": "AUTOMATION: HOLD - runs on production after the Bill To release, against a work order made before it",
  "refs": "SV-12308 (S6-R3), SV-12289 (Release day)",
  "pictures": [SHOTS + "after-p2-wo77-change-customer.png", SHOTS + "before-p3-deposits-card.png"]},
 {"key": "Q34-10005419", "tms_id": 10005419, "action": "update",
  "title": "Design: Bill To lock tooltip opens under the field with no arrow",
  "preconditions": [
   "Sign in as a user whose role has 'Work orders → Create & Edit', at the test location.",
   "Use a desktop browser window 1440 pixels wide, at 100% zoom.",
   "Have a new customer for this test, \"BT-D-64 Payer\".",
   "Have a new work order for this test for \"BT-D-64 Customer\", billed to \"BT-D-64 Payer\", invoiced.",
   "Start on the work order's page (type its number in the search box at the top of the page and click its row in the results)."],
  "steps": ["Hover over the \"Bill To\" field on the work order's Customer card."],
  "expected": [
   {"step": 1, "results": [
    "A dark grey box with white text opens just under the \"Bill To\" field, as in the attached picture.",
    "The box has no arrow pointing at the field.",
    "The whole box is inside the browser window. The Customer card is at the left of the page, so the box starts at the window's left edge."]}],
  "automation": "AUTOMATION: READY",
  "refs": "SV-12307 (S5-R1)",
  "pictures": [SHOTS + "after-p3-invoiced-tooltip.png"]},
]


def render(c):
    ids = json.load(open(f"{B}/tms-2026-12-01/picture-ids.json"))  # already uploaded, reused
    b = W.render(c, [(p, ids[p]) for p in c["pictures"]])
    if c["tms_id"] == 10005419:  # keep the build-check sentence the case already carried (Rule 54)
        b["expected"] = b["expected"].replace("<p></p><p>AUTOMATION", "<p></p><p>Last checked against build v26.48.3-eb29626 (QA site qb1) on 12/9/2026.</p><p>AUTOMATION")
    return b


def gates():
    W.D = D; bad = W.gates(); P = {}
    for c in D:
        P[c["key"]] = {"fields": {"title": c["title"], "custom_preconds": "<ul>" + "".join(f"<li>{html.escape(p)}</li>" for p in c["preconditions"]) + "</ul>",
                                  "custom_steps": "<ol>" + "".join(f"<li>{html.escape(s)}</li>" for s in c["steps"]) + "</ol>",
                                  "custom_expected": "".join(f"<p>Step {b['step']}:</p><ul>" + "".join(f"<li>{html.escape(r)}</li>" for r in b["results"]) + "</ul>" for b in c["expected"]) + f"<p>{html.escape(c['automation'])}</p>"}}
    os.makedirs(f"{SCR}/authoring", exist_ok=True); json.dump(P, open(f"{SCR}/authoring/proposals.json", "w"))
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", SCR, "--sample", "2"], capture_output=True, text=True)
    open(f"{H}/readiness-2026-12-09.txt", "w").write(r.stdout); print(r.stdout.splitlines()[0] if r.stdout else r.stderr[-400:])
    bad += [l for l in r.stdout.splitlines() if l.startswith("PROBLEM")]
    import rule141_gate as G; bad += [f"141 {k}" for k, v in P.items() if G.fails(v)]
    bad += [f"{c['key']}: several fields in one step" for c in D for s in c["steps"] if re.match(r'^(Fill in|Enter) ', s) and len(re.findall(r'"[^"]*"', s)) >= 2]
    return bad


def main():
    g = gates(); print("gates:", len(g), g[:20])
    if g: sys.exit("REFUSED")
    t = TMS(log_path=LOG)
    lock = []
    for cid in [c["tms_id"] for c in D] + [DROP]:
        live = t.case(cid); live = live.get("data", live)
        if live["version_no"] != LIVE[cid]["version_no"]: lock.append((cid, live["version_no"], live["updated_by"]))
    print("edited since the export (stop):", lock)
    if lock: sys.exit("REFUSED")
    if not APPLY: print("dry run: nothing written"); return
    res = {"updated": [], "mismatch": []}
    for c in D:
        body = render(c); cid = c["tms_id"]
        code, _ = t.update_case(cid, body)
        if code >= 300: res["mismatch"].append((c["key"], code)); continue
        res["updated"].append(cid)
        got = t.case(cid); got = got.get("data", got)
        bad = [f for f in ("title", "preconditions", "steps", "expected") if W.plain(got.get(f)) != W.plain(body[f])]
        t.log("verify", cid, 200, "OK" if not bad else "MISMATCH " + ",".join(bad))
        if bad: res["mismatch"].append((c["key"], cid, bad))
    code, _ = t.call("POST", f"/runs/{RUN}/items/update-version", {"case_ids": res["updated"]}); t.log("update_run_item_versions", RUN, code, json.dumps(res["updated"]))
    res["run_versions"] = (res["updated"], code)
    # 10000869: copy kept (drop-copy-10000869.json), then out of every run where untested with no result, then deleted
    json.dump(LIVE[DROP], open(f"{H}/drop-copy-10000869.json", "w"), indent=1, ensure_ascii=False)
    it = [i for i in t.get_all(f"/runs/{RUN}/items") if i["case_id"] == DROP]
    assert all(i.get("latest_result") is None and i.get("current_status") == 3 for i in it), it
    if it:
        code, _ = t.call("DELETE", f"/runs/{RUN}/items", {"case_ids": [DROP]}); t.log("remove_run_items", RUN, code, json.dumps([DROP])); res["run_removed"] = (DROP, code)
    code, _ = t.delete_case(DROP); res["deleted"] = (DROP, code)
    res["deleted_at"] = (t.call("GET", f"/cases/{DROP}")[1] or {}).get("deleted_at")
    res["run_total"] = len(t.get_all(f"/runs/{RUN}/items"))
    json.dump(res, open(RES, "w"), indent=1, default=str)
    print(json.dumps(res, default=str))


if __name__ == "__main__":
    main()
