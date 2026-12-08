"""Bill To, 8 Dec 2026: verdicts for all 372 live cases against PRD v27 and Chris Ward's sheet answers 29 and 30, and the drafts that
follow. Read-only on every system; writes only answers-2026-12-08/bill-to/. Run from build/founder-mode."""
import json, re, os, sys, html
from collections import Counter
OUT = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/..")
live = json.load(open('bill-to/tms-live-2026-12-08b.json'))
L = {c["id"]: c for c in live}
AUTO = "AUTOMATION: Not available on Build to test Yet - Last checked 12/8/2026"
HOLD = "AUTOMATION: HOLD - runs only when Internal Work Orders ships with Bill To (Story 15 is deferred otherwise)"
PRD = "PRD v27 (Confluence 1003585538, 2026-12-08T13:12Z, Chris Ward)"
I1 = "{n} is the Bill To for other customers or for open work orders or part sales. Remove it as their Bill To before making it internal."
IWO = "Use a build that has Internal Work Orders (internal customers and No Charge work orders)."
DEL_SIGN = ("Sign in as a user whose role can delete customers and has 'Customers → Create & Edit' and 'View and Manage AP/AR Data' "
            "(an Admin will do).")
SRC_I1 = (f"Sheet answer 30 (a), Chris Ward, 8 Dec: \"Refused while it is someone's saved default Bill To, or the Bill To on an open work order "
          f"or open part sale. Allowed when it is the Bill To only on invoiced work orders, since each invoice keeps its Bill To.\" {PRD} S15-R6: "
          "\"Making a customer internal is refused with I1 while it is another customer's saved default Bill To, or the Bill To on an open "
          "work order or open part sale. Being the Bill To only on invoiced work orders does not block it; each invoice keeps its Bill To.\" "
          "I1: \"[Name] is the Bill To for other customers or for open work orders or part sales. Remove it as their Bill To before making it "
          "internal.\" (Standard error toast; the customer is not saved.)")
SRC_D8 = (f"Sheet answer 29 (a), Chris Ward, 8 Dec: \"A to Z by customer name, the same order as the window's links, for any number of "
          f"customers.\" {PRD} D8: \"Three or fewer: ... The names are A to Z by customer name, the same order as the window's links.\"")


def E(*blocks):
    return [{"step": i + 1, "results": list(b)} for i, b in enumerate(blocks)]


def pics(i):
    return re.findall(r'<img[^>]*alt="([^"]*)"', L[i]["preconditions"] or "")


def lis(h):
    return [html.unescape(re.sub(r"<[^>]+>", "", x)) for x in re.findall(r"<li>(.*?)</li>", h or "", re.S)]


drafts = []
# ---- 10000795: two dependents, now A to Z (answer 29, D8 v27)
i = 10000795; old = lis(L[i]["steps"]); oldx = L[i]["expected"]
drafts.append(dict(
    key="UPD-10000795", action="update", tms_id=i, section_id=L[i]["section_id"], owner_format="ours (Bill To shape)",
    title=L[i]["title"],
    preconditions=[DEL_SIGN,
                   "Three customers exist that no other test uses, created in this order: \"BT-S12-2 Payer\", then \"BT-S12-2 Zulu Branch\", "
                   "then \"BT-S12-2 Alpha Branch\" (Zulu before Alpha, so the A to Z order of the names can be checked). \"BT-S12-2 Payer\" "
                   "has no work orders, part sales, assets or contacts and is not the Bill To on any work order or part sale.",
                   "Both branches have \"Bill Invoices To\" saved as \"BT-S12-2 Payer\", and no other customer has \"BT-S12-2 Payer\" as its "
                   "default.",
                   "The attached picture after-p6-blocked.png shows the window with one customer; the message for two customers is in the "
                   "results below."],
    steps=old,
    expected=E(["The card shows a \"Pays for\" counter showing 2."],
               ["Edit Customer opens and \"Delete\" is offered."],
               ["A \"Confirmation\" window asks \"Are you sure you want to delete this company?\" with \"Cancel\" and \"Delete\"."],
               ["The \"Delete Customer\" window reads \"This customer is the default Bill To for BT-S12-2 Alpha Branch, BT-S12-2 Zulu Branch. "
                "Remove it from those customers first.\": Alpha before Zulu, A to Z.",
                "The window lists the two customers as links in the same order: \"BT-S12-2 Alpha Branch\", then \"BT-S12-2 Zulu Branch\"."],
               ["A window titled \"Remove as default Bill To\" reads \"Remove BT-S12-2 Payer as the default Bill To for 2 customers? Open work "
                "orders keep their Bill To.\" with the buttons \"Cancel\" and \"Remove\", in that order from left to right."],
               ["The window closes and the delete \"Confirmation\" window (\"Are you sure you want to delete this company?\") shows again."],
               ["The \"Confirmation\" window closes."],
               ["The page of \"BT-S12-2 Payer\" opens (not deleted); its card shows the Contacts and Assets counters and no \"Pays for\" "
                "counter."],
               ["The card shows its Contacts and Assets counters and no \"Bill Invoices To\" line."],
               ["The card shows its Contacts and Assets counters and no \"Bill Invoices To\" line."]),
    automation=AUTO, refs=L[i]["refs"], pictures=pics(i),
    per_part={"title": "CONFIRMED", "preconditions": "CHANGED (creation order Zulu before Alpha; picture line added)",
              "steps": "CONFIRMED", "results": "CHANGED (step 4: A to Z order of the message and the links; \"either order\" removed)",
              "pictures": "CONFIRMED (kept; the one-customer picture is named as such)", "refs": "CONFIRMED (D8 already listed)",
              "automation": "CHANGED (Last checked 12/8/2026)", "sources": "PRD v27 D8; sheet answer 29"},
    source=SRC_D8))

# ---- 10001739 (design): three dependents, now A to Z
i = 10001739; p = lis(L[i]["preconditions"])
p[3] = ("Three customers that no other test uses, created in this order, have \"Bill Invoices To\" saved as that payer: \"BT-S12-10 Northern "
        "Plains Heavy Truck and Trailer Repair Services West\"; then one named BT-S12-10 Short Branch; then one whose name is exactly BT-S12-10 "
        "A&B \"Fleet\" O'Neil (1[less-than sign]2) & 3[greater-than sign]1 Sons (below, the symbols customer). If a name field stops before "
        "the end of a name, use the longest name it takes.")
X = [{"step": n + 1, "results": r} for n, r in enumerate([
    ["The customer page opens and shows a \"Pays for\" counter showing 3."],
    ["Edit Customer opens and \"Delete\" is offered."],
    ["A \"Confirmation\" window asks \"Are you sure you want to delete this company?\" with \"Cancel\" and \"Delete\"."],
    ["The \"Delete Customer\" window names the three dependent customers A to Z, comma separated: the symbols customer first, then "
     "\"BT-S12-10 Northern Plains Heavy Truck and Trailer Repair Services West\", then \"BT-S12-10 Short Branch\"; the links list them in the "
     "same order.",
     "Every name stays inside the window: no part of a name runs past the window's edge or covers another name.",
     "The symbols customer's name shows exactly as saved: the & \" ' [less-than sign] [greater-than sign] characters appear as typed, not "
     "turned into other characters or codes.",
     "The \"Cancel\" and \"Remove As Default Bill To\" buttons are fully visible."],
    ["The \"Remove as default Bill To\" window reads \"Remove BT-S12-10NorthernPlainsHeavyTruckandTrailerRepairServicesWest as the default "
     "Bill To for 3 customers? Open work orders keep their Bill To.\"; the whole question stays inside the window and does not cover the "
     "buttons.",
     "The \"Remove\" and \"Cancel\" buttons are fully visible."],
    ["The \"Remove as default Bill To\" window closes."],
    ["The \"Delete Customer\" window closes."],
    ["The page opens (not deleted) and shows a \"Pays for\" counter showing 3, one per dependent customer: no default was removed."]])]
drafts.append(dict(
    key="UPD-10001739", action="update", tms_id=i, section_id=L[i]["section_id"], owner_format="ours (Bill To shape)",
    title=L[i]["title"], preconditions=p, steps=lis(L[i]["steps"]), expected=X, automation=AUTO, refs=L[i]["refs"], pictures=pics(i),
    per_part={"title": "CONFIRMED", "preconditions": "CHANGED (creation order stated, so A to Z differs from it)", "steps": "CONFIRMED",
              "results": "CHANGED (step 4: names A to Z and links in the same order)", "pictures": "CONFIRMED",
              "refs": "CONFIRMED (D8 listed)", "automation": "CHANGED (Last checked 12/8/2026)", "sources": "PRD v27 D8; sheet answer 29"},
    source=SRC_D8))

# ---- NEW: exactly three dependents, all named A to Z, no "and N more"
drafts.append(dict(
    key="NEW-S12-12", action="create", tms_id=None, section_id=10000037, owner_format="ours (Bill To shape)",
    title="Delete Customer names all three dependents A to Z when there are three",
    preconditions=[DEL_SIGN,
                   "Have a customer created for this test, \"BT-S12-12 Payer\", with no work orders, part sales, assets or contacts, and not "
                   "the Bill To on any work order or part sale, so only the default can stop the delete.",
                   "Have three customers created for this test, in this order, each with \"Bill Invoices To\" saved as \"BT-S12-12 Payer\": "
                   "\"BT-S12-12 Charlie Branch\", \"BT-S12-12 Alpha Branch\", \"BT-S12-12 Bravo Branch\" (created out of A to Z order, so "
                   "the order of names can be checked).",
                   "No other customer has \"BT-S12-12 Payer\" as its default."],
    steps=["Open the customer page of \"BT-S12-12 Payer\".", "Click \"Edit Customer\".", "Click \"Delete\".",
           "Click \"Delete\" in the \"Confirmation\" window."],
    expected=E(["The card shows a \"Pays for\" counter showing 3."],
               ["Edit Customer opens and \"Delete\" is offered."],
               ["A \"Confirmation\" window asks \"Are you sure you want to delete this company?\" with \"Cancel\" and \"Delete\"."],
               ["A window titled \"Delete Customer\" opens reading \"This customer is the default Bill To for BT-S12-12 Alpha Branch, "
                "BT-S12-12 Bravo Branch, BT-S12-12 Charlie Branch. Remove it from those customers first.\": all three are named, A to Z, "
                "with no \"and … more\".",
                "The window lists the three customers as links in the same order: \"BT-S12-12 Alpha Branch\", \"BT-S12-12 Bravo Branch\", "
                "\"BT-S12-12 Charlie Branch\".",
                "The window has \"Cancel\" and \"Remove As Default Bill To\" buttons."]),
    automation=AUTO, refs="SV-12314 (S12-R1 S12-R2 S12-R3 D8)", pictures=["after-p6-blocked.png"],
    per_part={"all": "NEW"}, source=SRC_D8 + " Three is the largest count that names everyone (\"Three or fewer\")."))

# ---- 10005911, 10005912: I1 wording (S15-R6)
for i, n, extra in [(10005911, "BT-S15-8 Payer", None), (10005912, "BT-S15-9 Payer", None)]:
    st = lis(L[i]["steps"]); pr = lis(L[i]["preconditions"])
    if i == 10005911:
        X = E(["The card shows a \"Pays for\" counter showing 1."],
              ["Edit Customer opens with \"Internal customer\" not ticked."],
              ["\"Internal customer\" is ticked."],
              [f"An error toast reads \"{I1.format(n=n)}\"", "The customer is not saved."],
              ["The page opens and still shows the \"Pays for\" counter showing 1."],
              ["Edit Customer opens with \"Internal customer\" not ticked: the customer was not made internal."])
    else:
        X = E(["The customer page of \"BT-S15-9 Payer\" opens."],
              ["Edit Customer opens with \"Internal customer\" not ticked."],
              ["\"Internal customer\" is ticked."],
              [f"An error toast reads \"{I1.format(n=n)}\"", "The customer is not saved."],
              ["Work order BT-S15-9 opens for \"BT-S15-9 Fleet\"."],
              ["The \"Bill To\" field still reads \"BT-S15-9 Payer\"."])
    drafts.append(dict(
        key=f"UPD-{i}", action="update", tms_id=i, section_id=10000049, owner_format="ours (Bill To shape)", title=L[i]["title"],
        preconditions=pr, steps=st, expected=X, automation=HOLD, refs="SV-12317 (S15-R6 I1 S15-R4)", pictures=[],
        per_part={"title": "CONFIRMED", "preconditions": "CONFIRMED", "steps": "CONFIRMED",
                  "results": "CHANGED (step 4: message I1 of v27 as an error toast, and \"the customer is not saved\")",
                  "pictures": "CONFIRMED (none)", "refs": "CHANGED (S15-R6 and I1 added)",
                  "automation": "CONFIRMED (HOLD: Story 15 still ships with Internal Work Orders in v27)",
                  "sources": "PRD v27 S15-R6, I1; sheet answer 30"},
        source=SRC_I1))

# ---- NEW: open part sale refused, invoiced work order only allowed
drafts.append(dict(
    key="NEW-S15-10", action="create", tms_id=None, section_id=10000049, owner_format="ours (Bill To shape)",
    title="Making a payer internal is refused while it bills an open part sale",
    preconditions=[IWO,
                   "Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit', 'View and Manage AP/AR Data' and "
                   "'Part sales → Create & Edit'.",
                   "Have two customers created for this test: \"BT-S15-10 Fleet\" (billable, bills itself) and \"BT-S15-10 Payer\" (billable, "
                   "not internal, no customer's saved default, and not the Bill To on any work order).",
                   "Have an open part sale for \"BT-S15-10 Fleet\" whose \"Bill To\" was picked as \"BT-S15-10 Payer\" (part sale "
                   "BT-S15-10)."],
    steps=["Open the customer page of \"BT-S15-10 Payer\".", "Click \"Edit Customer\".", "Tick \"Internal customer\".", "Click \"Save\".",
           "Open part sale BT-S15-10.", "Expand the Customer card."],
    expected=E(["The customer page of \"BT-S15-10 Payer\" opens."],
               ["Edit Customer opens with \"Internal customer\" not ticked."],
               ["\"Internal customer\" is ticked."],
               [f"An error toast reads \"{I1.format(n='BT-S15-10 Payer')}\"", "The customer is not saved."],
               ["Part sale BT-S15-10 opens for \"BT-S15-10 Fleet\"."],
               ["The \"Bill To\" field still reads \"BT-S15-10 Payer\"."]),
    automation=HOLD, refs="SV-12317 (S15-R6 I1)", pictures=[], per_part={"all": "NEW"},
    source=SRC_I1 + " No case covered an open part sale."))

drafts.append(dict(
    key="NEW-S15-11", action="create", tms_id=None, section_id=10000049, owner_format="ours (Bill To shape)",
    title="A payer billed only on an invoiced work order can be made internal",
    preconditions=[IWO,
                   "Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit', 'View and Manage AP/AR Data' and "
                   "'Work orders → Create & Edit'.",
                   "Have two customers created for this test: \"BT-S15-11 Fleet\" (billable, bills itself, with an asset \"BT-S15-11 "
                   "Unit\") and \"BT-S15-11 Payer\" (billable, not internal, no customer's saved default).",
                   "Have a work order for \"BT-S15-11 Fleet\" on \"BT-S15-11 Unit\" whose \"Bill To\" was picked as \"BT-S15-11 Payer\", "
                   "then invoiced (work order BT-S15-11). \"BT-S15-11 Payer\" is the Bill To on no other work order or part sale."],
    steps=["Open the customer page of \"BT-S15-11 Payer\".", "Click \"Edit Customer\".", "Tick \"Internal customer\".", "Click \"Save\".",
           "Click \"Edit Customer\".", "Click \"Cancel\".", "Open work order BT-S15-11.", "Expand the Customer card."],
    expected=E(["The customer page of \"BT-S15-11 Payer\" opens."],
               ["Edit Customer opens with \"Internal customer\" not ticked."],
               ["\"Internal customer\" is ticked."],
               ["The window closes and no error toast shows: the customer is saved."],
               ["Edit Customer opens with \"Internal customer\" ticked: the customer is now internal."],
               ["The window closes."],
               ["Work order BT-S15-11 opens for \"BT-S15-11 Fleet\", invoiced."],
               ["The \"Bill To\" field reads \"BT-S15-11 Payer\": the invoice keeps its Bill To."]),
    automation=HOLD, refs="SV-12317, SV-12307 (S15-R6 S5-R1a)", pictures=[], per_part={"all": "NEW"},
    source=SRC_I1 + " Bill To PRD v27 S5-R1a: \"While Invoiced, the field shows the invoice's Bill To...\" No case covered the allowed case."))

# ---- verdicts for all 372
dmap = {d["tms_id"]: d for d in drafts if d["tms_id"]}
SPEC = {
    10000794: "D8 with one customer (\"that customer\"); order does not arise; v27 D8 unchanged for it.",
    10000800: "D8 with one customer; unchanged.",
    10005910: "D8 with four customers; already expects the first three A to Z and \"and 1 more\" (v26); v27 keeps that wording.",
    10005409: "Design: D8 with one customer; unchanged.",
    10005185: "Vladimir Tomovic's case (user 2, his format kept): D8 with one customer after the contact refusal; unchanged in v27.",
    10000830: "S15-R4 (internal customer never offered); unchanged in v27; HOLD (Story 15) kept.",
    10005187: "Vladimir Tomovic's case (user 2, his format kept): S15-R4 in Edit Customer; unchanged in v27; HOLD kept.",
    10000826: "S15-R1; unchanged in v27; its internal customer is a Bill To nowhere, so S15-R6 does not refuse its setup.",
    10000827: "S15-R1 to R3; unchanged; setup makes no Bill To internal.",
    10000828: "S15-R2, R3; unchanged.", 10000829: "S15-R1, R2: changing the work order to an internal customer, not making a payer internal; unchanged.",
    10000831: "S15-R5; unchanged.",
    10000804: "D8 with one customer (after the work order refusal, S12-R8); unchanged in v27.",
    10000805: "D8 with one customer; S12-N1 unchanged in v27.",
    10000806: "D8 with one customer; S12-N1 unchanged in v27.",
    10005410: "Design: the removal confirmation (second D8 row), one customer; unchanged in v27.",
}
V = []
for c in live:
    i = c["id"]; own = "Vladimir Tomovic (user 2)" if c["created_by"] == 2 else "ours (user 4)"
    v = {"tms_id": i, "owner": own, "section_id": c["section_id"], "title": c["title"]}
    if i in dmap:
        x = dmap[i]; v.update(verdict="CHANGE", reason={10000795: "Two dependents: the case accepted either order; v27 D8 and answer 29 make "
                                                                 "the names A to Z, the order of the window's links.",
                                                      10001739: "Three dependents: the case checked only that all three are named; v27 D8 "
                                                                "and answer 29 make them A to Z.",
                                                      10005911: "Expects the as-built message from Slack answer 1; v27 adds I1 with new wording "
                                                                "(\"...or for open work orders or part sales...\") and S15-R6.",
                                                      10005912: "Same as 10005911: I1 wording and S15-R6."}[i],
                              per_part=x["per_part"], source=x["source"])
    elif i in SPEC:
        v.update(verdict="CONFIRMED", reason=SPEC[i])
    else:
        refs = c["refs"] or ""
        body = (c["expected"] or "") + (c["preconditions"] or "")
        if re.search(r"\bD8\b|S15-|default Bill To for|[Ii]nternal", refs + body):
            sys.exit(f"unreviewed topic case {i}")
        codes = " ".join(sorted(set(re.findall(r"S\d{1,2}-[A-Z]{1,2}\d+[a-z]?|\b[A-Z]\d\b", refs))))
        v.update(verdict="CONFIRMED", reason=f"Rests on {codes or refs}; PRD v27 changes only D8's order for three or fewer names and adds "
                                             "S15-R6 and I1, none of which this case uses." + (" Owner's format kept (Rule 143)." if c["created_by"] == 2 else ""))
    V.append(v)
for d in drafts:
    if d["action"] == "create":
        V.append({"tms_id": None, "owner": "ours (new)", "section_id": d["section_id"], "title": d["title"], "verdict": "NEW",
                  "key": d["key"], "reason": d["source"]})
summ = Counter(f"{v['owner']} / {v['verdict']}" for v in V)
json.dump({"created": "2026-12-08",
           "summary": {"cases_checked": len(live), "by_owner_and_verdict": dict(summ),
                       "updates": [d["tms_id"] for d in drafts if d["tms_id"]],
                       "new_cases": [d["key"] for d in drafts if d["action"] == "create"], "retire": [],
                       "sources": {"prd": "Confluence 1003585538 v27, 2026-12-08T13:12:12Z, Chris Ward, 'Bilal QA 29-30: D8 order, "
                                          "internal payer refusal'",
                                   "answers": "slack-2026-12-08/NIKOLA-CHRIS-THREAD-2026-12-08.md, sheet answers 29 and 30"},
                       "vladimir_cases": "25 cases by Vladimir Tomovic (user 2): all CONFIRMED; none uses D8 with two or three names, S15-R6 "
                                         "or I1, so none changes and his format is untouched.",
                       "hold": "Story 15 dependency unchanged in v27 (\"If Internal Work Orders is in when Bill To is built, this story ships "
                               "with Bill To. If not, it is deferred...\"), so 10005911, 10005912 and the two new S15 cases keep the HOLD line.",
                       "run_62": "after a write: add NEW-S12-12 (runnable); NEW-S15-10 and NEW-S15-11 are HOLD like 10005911/10005912 (run "
                                 "membership as those two); version update for 10000795 and 10001739 (and 10005911/10005912 if they are in "
                                 "the run).",
                       "folder_note": "re-stamp 12/08/2026 after the write (Rule 140)."},
           "verdicts": V}, open(f"{OUT}/CASE-VERDICTS.json", "w"), indent=1, ensure_ascii=False)
json.dump({"created": "2026-12-08", "schema": "slack-2026-12-08/DRAFTS.json shape (update/create entries with owner_format, per_part, source)",
           "new": drafts}, open(f"{OUT}/DRAFTS.json", "w"), indent=1, ensure_ascii=False)
print(dict(summ), "drafts", len(drafts))
