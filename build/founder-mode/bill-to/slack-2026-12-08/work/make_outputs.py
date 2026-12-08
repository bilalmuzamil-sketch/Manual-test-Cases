#!/usr/bin/env python3
"""Bill To, 8 Dec 2026: verdicts for all 366 live cases against PRD v26 (Confluence 1003585538, 7 Dec 20:35Z) and Chris Ward's five
Slack answers (#fs-bill-to-ship-to, 8 Dec), plus drafts in the NAMED-SET-2026-12-07.json schema. Read and draft only; writes nothing
outside slack-2026-12-08/. Run: python3 -I work/make_outputs.py"""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(f"{H}/.."); REPO = os.path.abspath(f"{H}/../../../../..")
P = json.load(open(f"{H}/plain.json"))
BYID = {c["id"]: c for c in P}
AUTO = "AUTOMATION: Not available on Build to test Yet - Last checked 12/8/2026"
HOLD15 = "AUTOMATION: HOLD - runs only when Internal Work Orders ships with Bill To (Story 15 is deferred otherwise)"
SH = "build/founder-mode/bill-to/design-2026-11-09/files/project/shots/"
SH1201 = "build/founder-mode/bill-to/design-2026-12-01/files/project/shots/"
SH1207 = "build/founder-mode/bill-to/design-2026-12-07/files/project/shots/"

# ---------- source sentences (verbatim) ----------
Q = {
 "D8_v26": 'PRD v26 §8 D8: Three or fewer: "This customer is the default Bill To for [names, comma separated]. Remove it from [that customer / those customers] first." More than three: "This customer is the default Bill To for [first three names, comma separated] and [N] more. Remove it from those customers first." The three named are the first three A to Z by customer name, the same order as the window\'s links.',
 "D8_confirm": 'PRD v26 §8 D8 Confirm removal: "Remove [customer] as the default Bill To for [N] [customer / customers]? Open work orders keep their Bill To." (unchanged since v24)',
 "M7_v26": 'PRD v26 S11-R5a: "the window reads M7 with "Open Payments" beside "Close"; "Open Payments" opens the Payments tab of the invoice\'s Bill To. Reversing that payment leaves the deposit on the Bill To\'s account." M7: "This invoice has a deposit from [Bill To] applied. Reverse the payment that applied it before reversing."',
 "M6": 'PRD v26 M6 (unchanged): "This invoice has been paid by [Bill To]. Delete the payment before reversing." with "Open Payments" and "Close"; S11-R6/S11-R7 unchanged.',
 "M1": 'PRD v26 S5-R5 (unchanged): "Clicking or tapping that field shows M1 as an error toast with an "Open Deposits" button." Only M7\'s button changed in v26.',
 "S15R4": 'PRD v26 S15-R4 (unchanged): "An internal customer is never offered or accepted as a Bill To."',
 "SL1": 'Slack 8 Dec, answer 1 (Chris Ward): "A as built. Refuse with the message; it\'s rare and the message tells them exactly what to fix." Message as built: "[Name] is the Bill To for other customers or open work orders. Remove it as their Bill To before making it internal." (not in PRD v26)',
 "SL2": 'Slack 8 Dec, answer 2 (Chris Ward): "A, keep both. Ship To has the same "Change" link on that card, so they stay consistent." PRD v26 S1-R2 (unchanged): "Users who may set the default see "Change" beside the name; it opens the "Bill Invoices To" window."',
 "SL3": 'Slack 8 Dec, answer 3 (Chris Ward): "A, no warning. Same as Credit Hold today, and the banner on each work order explains it." (PRD v26 silent)',
 "UNTOUCHED": "PRD v24 to v26 diff changes only D8 and S11-R5a/M7 (sources/PRD-DIFF-v24-to-v26-2026-12-08.txt); the case expects neither, nor anything about making a payer internal, putting a payer on Credit Hold or the Change link.",
}

def txt(c): return " ".join([c["title"], c["pre"], c["steps"], c["exp"]])

# ---------- verdicts ----------
CHANGE = {
 10000792: ("CHANGE", "Expects old M7 text and \"OPEN DEPOSITS\" opening the payer's Deposits tab; v26 M7 reads \"Reverse the payment that applied it before reversing.\" with \"Open Payments\" opening the Bill To's Payments tab. Attached design picture shows the old text (named as outdated).", Q["M7_v26"]),
 10005480: ("CHANGE", "Expects old M7 text and \"no OPEN DEPOSITS button\"; v26 M7 text changed and the button the user lacks is now \"Open Payments\" (S11-R7 applies to both buttons).", Q["M7_v26"]),
}
SPECIAL = {
 10000794: ("CONFIRMED", "D8 with one dependent: the 'three or fewer' text is unchanged in v26 (\"...for BT-S12-1 Branch. Remove it from that customer first.\").", Q["D8_v26"]),
 10000795: ("CONFIRMED", "D8 with two dependents: 'three or fewer' text unchanged. It allows either name order; v26 fixes A to Z only for the more-than-three message (order for three or fewer asked, QUESTIONS.md Q1). Not wrong against v26.", Q["D8_v26"]),
 10000800: ("CONFIRMED", "D8 with one dependent and the confirm text, both unchanged in v26.", Q["D8_v26"] + " " + Q["D8_confirm"]),
 10000805: ("CONFIRMED", "D8 with one dependent, unchanged; S12-N1 unchanged.", Q["D8_v26"]),
 10000806: ("CONFIRMED", "D8 with one dependent, unchanged; S12-N1 unchanged.", Q["D8_v26"]),
 10005185: ("CONFIRMED", "Vladimir's case (format kept, nothing to change): D8 with one dependent, unchanged in v26.", Q["D8_v26"]),
 10001739: ("CONFIRMED", "D8 with exactly three dependents: 'three or fewer' names all three, as the case expects (boundary below the new 'and N more' rule; the four-dependent case is the new NEW-S12-11).", Q["D8_v26"]),
 10005409: ("CONFIRMED", "Design case, D8 with one dependent; text unchanged in v26; picture after-p6-blocked.png still matches.", Q["D8_v26"]),
 10005410: ("CONFIRMED", "D8 confirm-removal text, unchanged in v26.", Q["D8_confirm"]),
 10005411: ("CONFIRMED", "After Remove (S12-R5/S12-R6), no D8 message text asserted; unchanged.", Q["D8_confirm"]),
 10005423: ("CONFIRMED", "Button order of the confirm-removal window, unchanged.", Q["D8_confirm"]),
 10000802: ("CONFIRMED", "S12-R7 refusal 'Company with a work order cannot be deleted.', unchanged; no D8 text.", "PRD v26 S12-R7 (unchanged)."),
 10000803: ("CONFIRMED", "S12-R7 refusal, unchanged; no D8 text.", "PRD v26 S12-R7 (unchanged)."),
 10000804: ("CONFIRMED", "S12-R8 order of refusals, unchanged; no D8 text changed.", "PRD v26 S12-R8 (unchanged)."),
 10005481: ("CONFIRMED", "M6 with deposit and payment: v26 still says 'With a payment applied, it reads M6 (S11-R6)'; its negative check quotes only M7's first sentence, which v26 keeps.", Q["M6"]),
 10005521: ("CONFIRMED", "Deposit from the old payer stays unused after re-invoicing (D21); no M7 window in it; v26 changes nothing it expects.", "PRD v26 S10-R9, S11-R1 (unchanged)."),
 10000789: ("CONFIRMED", "M6/self-billed paid warning with Open Payments, unchanged in v26.", Q["M6"]),
 10000790: ("CONFIRMED", "M6 with Open Payments, unchanged in v26.", Q["M6"]),
 10005406: ("CONFIRMED", "Design: self-billed paid warning, unchanged.", Q["M6"]),
 10005407: ("CONFIRMED", "Design: Open Payments landing, unchanged.", Q["M6"]),
 10005181: ("CONFIRMED", "Vladimir's case (format kept, nothing to change): M6 with Close only, unchanged.", Q["M6"]),
 10005182: ("CONFIRMED", "Vladimir's case (format kept, nothing to change): M6 with Close only, unchanged.", Q["M6"]),
 10000626: ("CONFIRMED", "The Change link stays (Chris: keep both); S1-R2 unchanged.", Q["SL2"]),
 10000628: ("CONFIRMED", "Uses the Change link to open the window; kept by Chris's answer 2; S1-R2 to S1-R5 unchanged.", Q["SL2"]),
 10000629: ("CONFIRMED", "Uses the Change link; kept by Chris's answer 2.", Q["SL2"]),
 10000630: ("CONFIRMED", "Uses the Change link; kept by Chris's answer 2.", Q["SL2"]),
 10001726: ("CONFIRMED", "Uses the Change link window; kept by Chris's answer 2.", Q["SL2"]),
 10005311: ("CONFIRMED", "Uses the Change link window; kept by Chris's answer 2.", Q["SL2"]),
 10000742: ("CONFIRMED", "Puts the payer on Credit Hold in Edit Customer; expects no warning-free claim either way and Chris's answer 3 (no warning) does not contradict it. The explicit no-warning check is NEW-S7-30.", Q["SL3"]),
 10000748: ("CONFIRMED", "Puts the payer on Credit Hold in Edit Customer; nothing it expects contradicts 'no warning'. Explicit check is NEW-S7-30.", Q["SL3"]),
 10001735: ("CONFIRMED", "Puts the payer on Credit Hold in Edit Customer; nothing it expects contradicts 'no warning'.", Q["SL3"]),
 10000881: ("CONFIRMED", "Self-billed Credit Hold (S7-N2), unchanged.", Q["SL3"]),
 10000830: ("CONFIRMED", "S15-R4 offer side, unchanged; the refusal when a payer is made internal is NEW-S15-8/NEW-S15-9.", Q["S15R4"]),
 10005187: ("CONFIRMED", "Vladimir's case (format kept, nothing to change): S15-R4 in Edit Customer, unchanged.", Q["S15R4"]),
}
TOPICS = [
 ("OpenDep", r"Open Deposits", "Its \"Open Deposits\" is the M1 deposit-lock toast (Story 5), unchanged in v26; only M7's button changed.", "M1"),
 ("internal", r"[Ii]nternal", "Story 15 rule unchanged in v26; the new refusal when a payer is made internal is covered by NEW-S15-8/NEW-S15-9.", "S15R4"),
 ("CreditHold", r"Credit Hold", "Credit Hold banner/badge/prompt behaviour unchanged in v26; it does not expect a warning when a payer is put on Credit Hold (Chris answer 3).", "SL3"),
 ("D8", r"Delete Customer|default Bill To for", "Delete Customer behaviour unchanged for its dependents count.", "D8_v26"),
]

verdicts = []
for c in P:
    if c["id"] in CHANGE: v, why, src = CHANGE[c["id"]]
    elif c["id"] in SPECIAL: v, why, src = SPECIAL[c["id"]]
    else:
        v, why, src = "CONFIRMED", "", Q["UNTOUCHED"]
        for name, pat, reason, qk in TOPICS:
            if re.search(pat, txt(c)): why, src = reason, Q[qk]; break
        if not why: why = "Not about D8, M7/S11-R5a, making a payer internal, putting a payer on Credit Hold or the Change link."
        if c["by"] == 2: why = "Vladimir's case (format kept, nothing to change). " + why
    verdicts.append({"tms_id": c["id"], "owner": "ours (user 4)" if c["by"] == 4 else "Vladimir Tomovic (user 2)", "section_id": c["sec"],
                     "title": c["title"], "verdict": v, "reason": why, "source": src})

# ---------- drafts ----------
SIGN_REV = "Sign in as a user whose role has 'Customers → View', 'View and Manage AP/AR Data', 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data' and can reverse invoices."
OLD_M7_PIC = ("The attached picture after-p5-reverse-deposit-only-m7.png is out of date: it shows the earlier message (\"Reverse the deposit before "
              "reversing.\") and an \"OPEN DEPOSITS\" button. Use it only for the window's layout; the words and buttons to expect are in the results below.")
drafts = [
 {"key": "UPD-10000792", "action": "update", "tms_id": 10000792, "section_id": 10000036, "owner_format": "ours (Bill To shape)",
  "title": "Reverse with only a deposit applied warns and opens the payer's Payments",
  "preconditions": [SIGN_REV,
    "Two customers exist that no other test uses, \"BT-S11-5 Branch\" and \"BT-S11-5 Payer\".",
    "A work order for \"BT-S11-5 Branch\", called work order BT-S11-5, has \"BT-S11-5 Payer\" picked as \"Bill To\", was invoiced for $100.00 and has a $30.00 deposit taken under \"BT-S11-5 Payer\" applied to the invoice. No other payment or credit is applied.",
    OLD_M7_PIC],
  "steps": ["Open work order BT-S11-5's Finance tab.", "Click \"Reverse\" on the invoice.", "Click \"CLOSE\".", "Click \"Reverse\" on the invoice again.", "Click \"OPEN PAYMENTS\"."],
  "expected": [
    {"step": 1, "results": ["The invoice shows Balance $70.00 ($100.00 − $30.00)."]},
    {"step": 2, "results": ["A \"Warning\" window opens reading \"This invoice has a deposit from BT-S11-5 Payer applied. Reverse the payment that applied it before reversing.\"",
                            "Its buttons are \"OPEN PAYMENTS\" and \"CLOSE\", side by side, in capitals. There is no \"OPEN DEPOSITS\" button."]},
    {"step": 3, "results": ["The window closes; the invoice is still listed and work order BT-S11-5 is still Invoiced."]},
    {"step": 4, "results": ["The \"Warning\" window opens again with the same message and buttons."]},
    {"step": 5, "results": ["The Payments tab of \"BT-S11-5 Payer\" opens.", "It lists the payment that applied the $30.00 deposit to work order BT-S11-5's invoice."]}],
  "automation": AUTO, "refs": "SV-12313 (S11-R5a S11-R6 S11-N1 M7)", "pictures": [SH1207 + "after-p5-reverse-deposit-only-m7.png"],
  "per_part": {"title": "CHANGED (Payments, not Deposits)", "preconditions": "CHANGED (\"No other payment\"; outdated-picture line added)", "steps": "CHANGED (step 5 button)",
               "results": "CHANGED (steps 2 and 5, v26 M7 and S11-R5a)", "pictures": "CONFIRMED kept, named as outdated", "refs": "CHANGED (S11-R6 added: capitals and Payments tab)",
               "automation": "CHANGED (Last checked 12/8/2026)", "sources": "PRD v26 S11-R5a, M7, S11-R6; Slack answer 5"}},
 {"key": "UPD-10005480", "action": "update", "tms_id": 10005480, "section_id": 10000036, "owner_format": "ours (Bill To shape)",
  "title": "Without AP/AR access the deposit reverse warning offers only Close",
  "preconditions": [
    "Sign in as a user whose role has 'Work orders → Create & Edit', 'Invoicing & payments → View', 'See Financial Data' and 'Customers → View' and can reverse invoices, but not 'View and Manage AP/AR Data' (if no such role exists, create one for this test).",
    "Have two customers created for this test, \"BT-S11-11 Branch\" and \"BT-S11-11 Payer\".",
    "Have a work order for \"BT-S11-11 Branch\" with \"BT-S11-11 Payer\" picked as \"Bill To\", invoiced for $100.00, with a $30.00 deposit taken under \"BT-S11-11 Payer\" applied to the invoice and no other payment or credit, set up by an Admin (work order BT-S11-11).",
    OLD_M7_PIC],
  "steps": ["Open work order BT-S11-11's Finance tab.", "Click \"Reverse\" on the invoice.", "Click \"CLOSE\"."],
  "expected": [
    {"step": 1, "results": ["The invoice shows Balance $70.00 ($100.00 − $30.00)."]},
    {"step": 2, "results": ["A \"Warning\" window opens reading \"This invoice has a deposit from BT-S11-11 Payer applied. Reverse the payment that applied it before reversing.\"",
                            "Its only button is \"CLOSE\": there is no \"OPEN PAYMENTS\" button and no \"OPEN DEPOSITS\" button."]},
    {"step": 3, "results": ["The window closes; the invoice is still listed and work order BT-S11-11 is still Invoiced."]}],
  "automation": AUTO, "refs": "SV-12313 (S11-R5a S11-R7 M7)", "pictures": [SH1207 + "after-p5-reverse-deposit-only-m7.png"],
  "per_part": {"title": "CONFIRMED", "preconditions": "CHANGED (\"no other payment\"; outdated-picture line added)", "steps": "CONFIRMED",
               "results": "CHANGED (step 2, v26 M7; button the user lacks is OPEN PAYMENTS)", "pictures": "CHANGED (design picture attached, named as outdated: Rule 117 16th amendment)",
               "refs": "CONFIRMED", "automation": "CHANGED (Last checked 12/8/2026)", "sources": "PRD v26 S11-R5a, S11-R7, M7; Slack answer 5"}},
 {"key": "NEW-S11-14", "action": "create", "tms_id": None, "section_id": 10000036, "owner_format": "ours (Bill To shape)",
  "title": "Deleting the payment that applied a deposit keeps the deposit on the payer",
  "preconditions": [
    "Sign in as a user whose role has 'Customers → View', 'View and Manage AP/AR Data', 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data' and can delete payments and reverse invoices.",
    "Have two customers created for this test, \"BT-S11-14 Branch\" and \"BT-S11-14 Payer\".",
    "Have work order BT-S11-14 for \"BT-S11-14 Branch\" with \"BT-S11-14 Payer\" picked as \"Bill To\", invoiced for $100.00, with a $30.00 deposit taken under \"BT-S11-14 Payer\" applied to the invoice and no other payment or credit.",
    OLD_M7_PIC],
  "steps": ["Open work order BT-S11-14's Finance tab.", "Click \"Reverse\" on the invoice.", "Click \"OPEN PAYMENTS\".",
            "Delete the payment that applied the $30.00 deposit to work order BT-S11-14's invoice.", "Open the Deposits tab of \"BT-S11-14 Payer\".",
            "Open work order BT-S11-14's Finance tab.", "Click \"Reverse\" on the invoice."],
  "expected": [
    {"step": 1, "results": ["The invoice shows Balance $70.00 ($100.00 − $30.00)."]},
    {"step": 2, "results": ["A \"Warning\" window opens reading \"This invoice has a deposit from BT-S11-14 Payer applied. Reverse the payment that applied it before reversing.\", with \"OPEN PAYMENTS\" and \"CLOSE\"."]},
    {"step": 3, "results": ["The Payments tab of \"BT-S11-14 Payer\" opens and lists the payment that applied the $30.00 deposit."]},
    {"step": 4, "results": ["That payment is no longer listed."]},
    {"step": 5, "results": ["The $30.00 deposit for work order BT-S11-14 is listed on \"BT-S11-14 Payer\"'s Deposits tab: it stayed on the payer's account."]},
    {"step": 6, "results": ["The invoice shows Balance $100.00: nothing is applied to it."]},
    {"step": 7, "results": ["No \"Warning\" window opens. The invoice is removed (answer yes if a confirmation shows) and work order BT-S11-14 is Complete."]}],
  "automation": AUTO, "refs": "SV-12313 (S11-R5a S11-R1 M7)", "pictures": [SH1207 + "after-p5-reverse-deposit-only-m7.png", SH1201 + "after-p5-reverse-open-payments-landing.png"],
  "source": "PRD v26 S11-R5a: \"Reversing that payment leaves the deposit on the Bill To's account.\"; S11-R1; Slack answer 5 (\"The deposit stays on the payer's account.\")"},
 {"key": "NEW-S12-11", "action": "create", "tms_id": None, "section_id": 10000037, "owner_format": "ours (Bill To shape)",
  "title": "Delete Customer names the first three dependents A to Z and how many more",
  "preconditions": [
    "Sign in as a user whose role can delete customers and has 'Customers → Create & Edit' and 'View and Manage AP/AR Data' (an Admin will do).",
    "Have a customer created for this test, \"BT-S12-11 Payer\", with no work orders, part sales, assets or contacts, and not the Bill To on any work order or part sale, so only the default can stop the delete.",
    "Have four customers created for this test, in this order, each with \"Bill Invoices To\" saved as \"BT-S12-11 Payer\": \"BT-S12-11 Delta Branch\", \"BT-S12-11 Bravo Branch\", \"BT-S12-11 Alpha Branch\", \"BT-S12-11 Charlie Branch\" (created out of A to Z order, so the order of names can be checked).",
    "No other customer has \"BT-S12-11 Payer\" as its default.",
    "The attached picture after-p6-blocked.png shows the window with one customer; the message for four customers is in the results below."],
  "steps": ["Open the customer page of \"BT-S12-11 Payer\".", "Click \"Edit Customer\".", "Click \"Delete\".", "Click \"Delete\" in the \"Confirmation\" window.",
            "Click \"BT-S12-11 Delta Branch\" in the \"Delete Customer\" window."],
  "expected": [
    {"step": 1, "results": ["The card shows a \"Pays for\" counter showing 4."]},
    {"step": 2, "results": ["Edit Customer opens and \"Delete\" is offered."]},
    {"step": 3, "results": ["A \"Confirmation\" window asks \"Are you sure you want to delete this company?\" with \"Cancel\" and \"Delete\"."]},
    {"step": 4, "results": ["A window titled \"Delete Customer\" opens reading \"This customer is the default Bill To for BT-S12-11 Alpha Branch, BT-S12-11 Bravo Branch, BT-S12-11 Charlie Branch and 1 more. Remove it from those customers first.\"",
                            "\"BT-S12-11 Delta Branch\" is not named in the message.",
                            "The window lists all four customers as links, in this order: \"BT-S12-11 Alpha Branch\", \"BT-S12-11 Bravo Branch\", \"BT-S12-11 Charlie Branch\", \"BT-S12-11 Delta Branch\".",
                            "The window has \"Cancel\" and \"Remove As Default Bill To\" buttons."]},
    {"step": 5, "results": ["The customer page of \"BT-S12-11 Delta Branch\" opens, showing \"Bill Invoices To\" with \"BT-S12-11 Payer\"."]}],
  "automation": AUTO, "refs": "SV-12314 (S12-R1 S12-R2 S12-R3 D8)", "pictures": [SH + "after-p6-blocked.png"],
  "source": Q["D8_v26"] + " Slack answer 4."},
 {"key": "NEW-S15-8", "action": "create", "tms_id": None, "section_id": 10000049, "owner_format": "ours (Bill To shape)",
  "title": "Making a payer internal is refused while it is another customer's default",
  "preconditions": [
    "Use a build that has Internal Work Orders (internal customers and No Charge work orders).",
    "Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit' and 'View and Manage AP/AR Data'.",
    "Have a customer created for this test, \"BT-S15-8 Payer\", billable (not internal), and not the Bill To on any work order or part sale.",
    "Have a customer created for this test, \"BT-S15-8 Branch\", with \"Bill Invoices To\" saved as \"BT-S15-8 Payer\", so the payer is another customer's default."],
  "steps": ["Open the customer page of \"BT-S15-8 Payer\".", "Click \"Edit Customer\".", "Tick \"Internal customer\".", "Click \"Save\".",
            "Open the customer page of \"BT-S15-8 Payer\" again.", "Click \"Edit Customer\"."],
  "expected": [
    {"step": 1, "results": ["The card shows a \"Pays for\" counter showing 1."]},
    {"step": 2, "results": ["Edit Customer opens with \"Internal customer\" not ticked."]},
    {"step": 3, "results": ["\"Internal customer\" is ticked."]},
    {"step": 4, "results": ["The save is refused with the message \"BT-S15-8 Payer is the Bill To for other customers or open work orders. Remove it as their Bill To before making it internal.\""]},
    {"step": 5, "results": ["The page opens and still shows the \"Pays for\" counter showing 1."]},
    {"step": 6, "results": ["Edit Customer opens with \"Internal customer\" not ticked: the customer was not made internal."]}],
  "automation": HOLD15, "refs": "SV-12317 (S15-R4)", "pictures": [],
  "source": Q["SL1"] + " " + Q["S15R4"]},
 {"key": "NEW-S15-9", "action": "create", "tms_id": None, "section_id": 10000049, "owner_format": "ours (Bill To shape)",
  "title": "Making a payer internal is refused while it bills an open work order",
  "preconditions": [
    "Use a build that has Internal Work Orders (internal customers and No Charge work orders).",
    "Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit', 'View and Manage AP/AR Data' and 'Work orders → Create & Edit'.",
    "Have two customers created for this test: \"BT-S15-9 Fleet\" (billable, bills itself, with an asset \"BT-S15-9 Unit\") and \"BT-S15-9 Payer\" (billable, not internal, and no customer's saved default).",
    "Have an Estimate work order for \"BT-S15-9 Fleet\" on \"BT-S15-9 Unit\" whose \"Bill To\" was picked as \"BT-S15-9 Payer\" (work order BT-S15-9)."],
  "steps": ["Open the customer page of \"BT-S15-9 Payer\".", "Click \"Edit Customer\".", "Tick \"Internal customer\".", "Click \"Save\".",
            "Open work order BT-S15-9.", "Expand the Customer card."],
  "expected": [
    {"step": 1, "results": ["The customer page of \"BT-S15-9 Payer\" opens."]},
    {"step": 2, "results": ["Edit Customer opens with \"Internal customer\" not ticked."]},
    {"step": 3, "results": ["\"Internal customer\" is ticked."]},
    {"step": 4, "results": ["The save is refused with the message \"BT-S15-9 Payer is the Bill To for other customers or open work orders. Remove it as their Bill To before making it internal.\""]},
    {"step": 5, "results": ["Work order BT-S15-9 opens for \"BT-S15-9 Fleet\"."]},
    {"step": 6, "results": ["The \"Bill To\" field still reads \"BT-S15-9 Payer\"."]}],
  "automation": HOLD15, "refs": "SV-12317 (S15-R4)", "pictures": [],
  "source": Q["SL1"] + " " + Q["S15R4"]},
 {"key": "NEW-S7-30", "action": "create", "tms_id": None, "section_id": 10000032, "owner_format": "ours (Bill To shape)",
  "title": "Putting a payer on Credit Hold in Edit Customer shows no warning",
  "preconditions": [
    "Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit', 'View and Manage AP/AR Data' and 'Work orders → Create & Edit'.",
    "Have two customers created for this test, \"BT-S7-30 Branch\" and \"BT-S7-30 Payer\", both on the COD credit term.",
    "Have a work order for \"BT-S7-30 Branch\" in Complete with one completed labor line, whose \"Bill To\" was picked as \"BT-S7-30 Payer\" (work order BT-S7-30), so the payer has a work order billed to it."],
  "steps": ["Open the customer page of \"BT-S7-30 Payer\".", "Click \"Edit Customer\".", "Change Credit Terms to Credit Hold.", "Click \"Save\".", "Open work order BT-S7-30."],
  "expected": [
    {"step": 1, "results": ["The customer page of \"BT-S7-30 Payer\" opens."]},
    {"step": 2, "results": ["The Edit Customer window opens."]},
    {"step": 3, "results": ["Credit Terms shows Credit Hold."]},
    {"step": 4, "results": ["The window closes and the payer is saved on Credit Hold.", "No warning, confirmation or message about work orders billed to \"BT-S7-30 Payer\" shows."]},
    {"step": 5, "results": ["Work order BT-S7-30 shows the banner \"Cannot invoice. The Bill To customer, BT-S7-30 Payer, is on Credit Hold\" with a \"Change Bill To\" button, so the hold took effect."]}],
  "automation": AUTO, "refs": "SV-12309 (S7-R6 M2)", "pictures": [SH + "after-p3-credit-hold-finance.png"],
  "source": Q["SL3"] + " PRD v26 S7-R6, M2 (control)."},
 {"key": "NEW-S7-33", "action": "create", "tms_id": None, "section_id": 10000032, "owner_format": "ours (Bill To shape)",
  "title": "Moving a payer to Credit Hold with Move Customers shows no warning",
  "preconditions": [
    "Sign in as a user whose role has 'Settings → Finance', 'Customers → Create & Edit', 'View and Manage AP/AR Data' and 'Work orders → Create & Edit'.",
    "Have a credit term created for this test on the Credit Terms page, \"BT-S7-33 Term\" (due 30 days after the invoice date).",
    "Have two customers created for this test: \"BT-S7-33 Branch\" on COD, and \"BT-S7-33 Payer\" on \"BT-S7-33 Term\" with a credit limit of $500.00. \"BT-S7-33 Payer\" is the only customer on \"BT-S7-33 Term\".",
    "Have a work order for \"BT-S7-33 Branch\" in Complete with one completed labor line, whose \"Bill To\" was picked as \"BT-S7-33 Payer\" (work order BT-S7-33), so the payer has a work order billed to it.",
    "Start on the Credit Terms page (Settings, then \"Credit Terms\" in the Finance group), Active tab."],
  "steps": ["Click the \"⋯\" at the right of the \"BT-S7-33 Term\" row.", "Click \"Move Customers\".", "Choose \"Credit Hold\" in \"Move To\".", "Click \"Move 1 Customer\".",
            "Click \"Set Limits To $0 And Move\".", "Open work order BT-S7-33."],
  "expected": [
    {"step": 1, "results": ["The menu opens, holding \"Move Customers\"."]},
    {"step": 2, "results": ["A window titled \"Move Customers from BT-S7-33 Term\" opens, listing \"BT-S7-33 Payer\"."]},
    {"step": 3, "results": ["The line \"Their credit limit will be set to $0.\" shows."]},
    {"step": 4, "results": ["A confirmation titled \"Set 1 customer's credit limit to $0?\" opens.", "Nothing in it mentions work orders billed to \"BT-S7-33 Payer\"."]},
    {"step": 5, "results": ["The toast \"1 customer moved to Credit Hold.\" shows.", "No warning, confirmation or message about work orders billed to \"BT-S7-33 Payer\" shows."]},
    {"step": 6, "results": ["Work order BT-S7-33 shows the banner \"Cannot invoice. The Bill To customer, BT-S7-33 Payer, is on Credit Hold\" with a \"Change Bill To\" button, so the move took effect."]}],
  "automation": AUTO, "refs": "SV-12309, SV-11638 (S7-R6 M2)", "pictures": [SH + "after-p3-credit-hold-finance.png"],
  "source": Q["SL3"] + " PRD v26 S7-R6, M2 (control). Move Customers route and its own $0 confirmation: facts from the Credit Terms suite's live cases (route only)."},
]

# ---------- self-checks ----------
def check(c):
    bad = []
    t = " ".join([c["title"]] + c["preconditions"] + c["steps"] + [r for b in c["expected"] for r in b["results"]])
    if len(c["title"]) > 80: bad.append(f"title {len(c['title'])} chars")
    if ";" in c["title"]: bad.append("semicolon in title")
    if sorted(b["step"] for b in c["expected"]) != list(range(1, len(c["steps"]) + 1)): bad.append("steps vs result blocks")
    if re.search(r"[<>]", t): bad.append("angle bracket")
    if re.search(r"\bC?100\d{5}\b|NEW-|UPD-", t): bad.append("case id in tester text")
    if not c["automation"].startswith("AUTOMATION:"): bad.append("AUTOMATION line")
    if re.search(r"mark (the|this) test Blocked|ask your QA lead", t, re.I): bad.append("banned line")
    for s in c["steps"]:   # one UI action per step: flag "and click/then/, then"
        if re.search(r"\b(and|then) (click|press|type|save|tick|open|choose|select|pick)\b|, then ", s, re.I): bad.append(f"bundled step: {s}")
    for p in c["pictures"]:
        if not os.path.exists(f"{REPO}/{p}"): bad.append(f"picture missing {p}")
    return bad

problems = {d["key"]: check(d) for d in drafts}
from collections import Counter
cnt = Counter((v["owner"], v["verdict"]) for v in verdicts)
summary = {"cases_checked": len(verdicts), "by_owner_and_verdict": {f"{o} / {v}": n for (o, v), n in sorted(cnt.items())},
           "new_cases": [d["key"] for d in drafts if d["action"] == "create"], "updates": [d["tms_id"] for d in drafts if d["action"] == "update"],
           "retire": [], "sources": {"prd": "Confluence 1003585538 v26, 2026-12-07T20:35:43Z, Chris Ward (v25 and v26 the same edit, change log row 2026-12-07)",
                                     "slack": "slack-2026-12-08/NIKOLA-CHRIS-THREAD-2026-12-08.md"},
           "draft_self_check": problems,
           "draft_readiness_check": "tester_readiness_check.py on the 8 drafts: 0 hard problems; 4 'does not' results read, each has a visible control (S11-14 steps 5/6, S12-11 step 4 names and links, S7-33 step 6 banner)",
           "reading_coverage": {
             "PRD v26 (sources/CONFLUENCE-1003585538-v26-read-2026-12-08.md, 65,958-char body, 822 lines)": "lines 1-822, 100%",
             "PRD diff v24 to v26 (14 lines)": "100%",
             "Slack thread NIKOLA-CHRIS-THREAD-2026-12-08.md (1,757 bytes)": "100%",
             "PROJECT-STATE.md (10,586 bytes)": "100%",
             "LESSONS-REGISTER.md (20,081 bytes)": "100%",
             "RULES-61-96.md": "Rules 113, 114, 117 amendments 14-17, 134-138, 141-144 read in full (lines 2391-2545, 2947-3035, 3582-3692, 3724-3800)",
             "RULES-41-60.md": "Rules 57 and 58 in full (lines 1295-1727)",
             "Live cases tms-live-2026-12-08.json (366)": "all 366 checked by script for every topic; 39 topic cases read in full (D8 14, M7/M6 9, internal 3, Credit Hold set-in-steps 2, Change link 1, Vladimir's D8/M6 2, plus the 8 drafts)",
             "Format references": "tms-2026-12-01/write_tms.py (152 lines, 100%), NAMED-SET-2026-12-07.json new entries"}}
json.dump({"created": "2026-12-08", "summary": summary, "verdicts": verdicts}, open(f"{OUT}/CASE-VERDICTS.json", "w"), indent=1, ensure_ascii=False)
json.dump({"created": "2026-12-08", "schema": "currency-2026-12-07/NAMED-SET-2026-12-07.json \"new\" entries (+ owner_format, per_part/source)",
           "new": drafts}, open(f"{OUT}/DRAFTS.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(summary["by_owner_and_verdict"], indent=1)); print("self-check:", {k: v for k, v in problems.items() if v} or "0 problems")
print({d["key"]: len(d["title"]) for d in drafts})
