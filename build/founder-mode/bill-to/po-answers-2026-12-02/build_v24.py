#!/usr/bin/env python3
"""Bill To, 2 Dec 2026, PRD v23/v24 (Chris: question 28 "Please drop this test"; v23 "the locked Bill To field's toasts (M1, M4) show their
action button and "Close"; a user without the button's permissions sees "Close" only"). QA lead: "Named set (Recommended)".
Writes UPDATE-V24-2026-12-02.json: update / restore / delete entries."""
import json, copy
cur = json.load(open("/tmp/claude-0/-home-user-Manual-test-Cases/06e6c85d-c9b5-5e70-a786-f21cb2d333a2/scratchpad/bt-current.json"))
ONLY = 'The toast\'s only button is "Close".'
R = {  # tms id: [(old, new)] applied to title, preconditions, steps and results
 "10000695": [('The toast has no "Close" button: "Go To Invoice" is its only button.', 'The toast has two buttons: "Go To Invoice" and "Close".')],
 "10000700": [('The toast has no "Close" button: "Open Deposits" is its only button.', 'The toast has two buttons: "Open Deposits" and "Close".')],
 "10000698": [('with a "Go To Invoice" button.', 'with a "Go To Invoice" button and a "Close" button.')],
 "10000699": [('with a "Go To Invoice" button.', 'with a "Go To Invoice" button and a "Close" button.')],
 "10000704": [('with an "Open Deposits" button.', 'with an "Open Deposits" button and a "Close" button.')],
 "10000709": [("The toast has the same close button as the app's other error messages.", ONLY)],
 "10000710": [("The toast has the same close button as the app's other error messages.", ONLY)],
 "10000711": [("The toast has the same close button as the app's other error messages.", ONLY)],
 "10000712": [("The toast has the same close button as the app's other error messages.", ONLY)],
 "10000713": [("gets the Invoiced toast with no button", "gets the Invoiced toast with only Close"),
              ('even though this role can open the Finance tab. No customer list opens.', 'even though this role can open the Finance tab. ' + ONLY + ' No customer list opens.')],
 "10000714": [("gets the deposit toast with no button", "gets the deposit toast with only Close"),
              ('even though this role can open Deposits. No customer list opens.', 'even though this role can open Deposits. ' + ONLY + ' No customer list opens.')],
 "10005315": [("the toast has no button", "the toast shows only Close"),
              ('The toast has no "Go To Invoice" button. No customer list opens.', 'The toast has no "Go To Invoice" button. ' + ONLY + ' No customer list opens.')],
 "10005316": [("the deposit toast has no button", "the deposit toast shows only Close"),
              ('The toast has no "Open Deposits" button. No customer list opens.', 'The toast has no "Open Deposits" button. ' + ONLY + ' No customer list opens.')],
 "10000718": [('The toast has no "Open Deposits" button.', 'The toast has no "Open Deposits" button. ' + ONLY)],
 "10000715": [('with "Go To Invoice", and the field', 'with "Go To Invoice" and "Close", and the field')],
 "10000717": [('with "Go To Invoice", and no "Open Deposits" button.', 'with "Go To Invoice" and "Close", and no "Open Deposits" button.')],
 "10005381": [('There is no "Close" button in the toast: "Go To Invoice" is its only button.', 'The toast shows "Go To Invoice" and a "Close" button, as in the attached picture.'),
              ('Where the attached picture also draws a "Close" button, the picture is out of date.', None)],
 "10005383": [('There is no "Close" button in the toast: "Open Deposits" is its only button.', 'The toast shows "Open Deposits" and a "Close" button, as in the attached picture.'),
              ('Where the attached picture also draws a "Close" button, the picture is out of date.', None)],
 "10005384": [('No "Open Deposits" button shows.', 'No "Open Deposits" button shows; the toast\'s only button is "Close".')],
 "10005385": [('with no Open Deposits button;', 'with no Open Deposits button and a "Close" button;')],
}
AUTO = "AUTOMATION: Not available on Build to test Yet - Last checked 12/2/2026"
out = []
def apply(c, pairs):
    c = copy.deepcopy(c); hit = 0
    for old, new in pairs:
        if old in c["title"]: c["title"] = c["title"].replace(old, new); hit += 1
        for f in ("preconditions", "steps"):
            for j, x in enumerate(c[f]):
                if old in x: c[f][j] = x.replace(old, new); hit += 1
        for b in c["expected"]:
            rs = []
            for x in b["results"]:
                if x == old and new is None: hit += 1; continue
                if old in x: x = x.replace(old, new or ""); hit += 1
                rs.append(x)
            b["results"] = rs
    return c, hit
for i, pairs in R.items():
    c, hit = apply(cur[i], pairs)
    assert hit >= len(pairs), (i, hit, pairs)
    assert len(c["title"]) <= 80, c["title"]
    c["automation"] = AUTO; c["action"] = "update"; c["tms_id"] = int(i); c["held"] = False
    c["why"] = 'PRD v23 section 8 (Chris Ward, 2 Dec 2026, "as built"): the locked Bill To field\'s toasts show their action button and "Close"; without the permissions, "Close" only.'
    out.append(c)
d = copy.deepcopy(cur["10005421"])
d["preconditions"] = [("Sign in as a user whose role has 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data', at the test location (the last two make \"Go To Invoice\" show)."
                       if x.startswith("Sign in as") else
                       'Have two new customers for this test, "BT-D-68 Customer" and "BT-D-68 Payer".' if x.startswith('Have a new customer for this test, "BT-D-68 Payer"') else x)
                      for x in d["preconditions"]]
d["action"] = "restore"; d["tms_id"] = 10005421; d["held"] = False; d["automation"] = AUTO
d["why"] = 'Removed this morning when Q5 went against the design; PRD v23 restores the design\'s "Close" button. Restored and released.'
out.append(d)
for i, w in (("10005327", "PRD v24 removed S7-R5b and message N3: no screen opens Edit Work Order (Chris Ward, question 28)."),
             ("10005477", "Held on question 28; Chris: \"Please drop this test.\" PRD v24.")):
    out.append({"key": cur[i]["key"], "tms_id": int(i), "action": "delete", "title": cur[i]["title"], "why": w})
json.dump({"written": "2026-12-02", "entries": out}, open("UPDATE-V24-2026-12-02.json", "w"), indent=1, ensure_ascii=False)
print(len(out), [ (e["tms_id"], e["action"]) for e in out][-3:])
