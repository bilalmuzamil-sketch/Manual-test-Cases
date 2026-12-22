"""Ship To (FM): drafts from PRD v35 and the answers to questions 34-39 and PRD review question 12 (22 Dec 2026).
Writes DRAFTS-V35.json, authoring/proposals.json, drafts-as-cases.json. No TMS write. Format = Rule 117 fourteenth amendment, no quotes block."""
import json, os, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
AUTO = "AUTOMATION: Not available on Build to test Yet - Not yet checked against a build"


def e(s):
    return H.escape(s, quote=False).replace("'", "&#039;").replace('"', "&#34;")


def pre(items):
    return "<ul>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


def steps(items):
    return "<ol>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ol>"


def exp(results, auto=AUTO):
    out = ""
    for n, r in enumerate(results, 1):
        r = [r] if isinstance(r, str) else r
        out += f"<p><strong>Step {n}:</strong></p><ul>" + "".join(f"<li>{e(x)}</li>" for x in r) + "</ul>"
    return out + f"<p></p><p>{e(auto)}</p>"


SIGN = "Sign in as a user whose role has "
P_INV = "'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'"
LOC5 = "Work at a location whose own tax rate is 5%; below it is called the location's tax."
QUICK = 'This test needs quick hands: do the steps marked "straight away" one after the other without pausing, within about a second.'
PRD = "PRD v36 (Confluence 1044676610, 22 Dec 2026)"

D = {}


def add(key, **kw):
    assert len(kw["title"]) <= 80, (key, len(kw["title"]))
    n = len(kw["steps_l"])
    assert n == len(kw["results"]), (key, n, len(kw["results"]))
    rec = {k: v for k, v in kw.items() if k not in ("pre_l", "steps_l", "results", "auto")}
    rec["preconditions"] = pre(kw["pre_l"])
    rec["steps"] = steps(kw["steps_l"])
    rec["expected"] = exp(kw["results"], kw.get("auto", AUTO))
    D[key] = rec


CARD = "Ship To / Ship To on the work order and part sale Customer card (10000175)"
TAXS = "Ship To / Ship To and the document's tax (10000179)"
from show import C


def change(cid, **kw):
    c = C[cid]
    kw.setdefault("title", c["title"]); kw.setdefault("refs", c["refs"])
    add(str(cid), kind="CHANGE", id=cid, link=f"https://tms.shopview.com/cases/{cid}", old_title=c["title"],
        section_now=c["_path"], move_to=None, **kw)


def new(key, **kw):
    add(key, kind="NEW", id=None, **kw)


SAVING = ('While the change is saving, {b} can\'t be used: the click does nothing and no invoice is created. If the change had already finished '
          'saving when you clicked, the invoice is created with "{y}", never with "This customer"; go on to the PDF step.')
ERR = "If the invoice itself cannot be created, the app's standard error message shows."
ONE = "a line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies"

# ------------------------------------------------- windows that close (S1-R11, S1-R7: no "Cancel" button named any more)
def closing(cid, pres, opener, win, page, page_res):
    change(cid, pre_l=pres,
           steps_l=[page, opener, "Press Escape.", opener, "Click the close X in the window's header."],
           results=[page_res, f"The {win} window opens.", f"The {win} window closes at once, with no question.",
                    f"The {win} window opens.", f"The {win} window closes at once, with no question."],
           why='The two "Cancel" steps are removed: these windows have no Cancel button and the PRD no longer names one. Escape and the close X stay.',
           driving_line=PRD + ' S1-R11: "The close X or Escape closes New Customer, Edit Customer and New Work Order at once when nothing changed, held Ship To changes included".')

closing(10005540, [SIGN + "'Customers → View' and 'Customers → Create & Edit'."], 'Click "New Customer".', "New Customer", "Open Customers.", "The customer list opens.")
closing(10005542, [SIGN + "'Customers → View' and 'Customers → Create & Edit'.",
        'Have a customer created for this test, "ST-S1-17 Shop", in Canada, with Phone "(250) 555-0117" and Notes "Gate code 1717", so the window opens with a formatted phone and notes.'],
        'Click "Edit Customer".', "Edit Customer", 'Open the customer page of "ST-S1-17 Shop".', "The customer page opens.")
closing(10005544, [SIGN + "'Customers → View' and 'Work orders → Create & Edit'."], 'Click "New Work Order".', "New Work Order", "Open Work Orders.", "The work order list opens.")

# ------------------------------------------------- while a Ship To change is saving (question 35)
def shop(n, street, zp, tax):
    return (f'Have a customer created for this test, "{n} Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "{n} Yard" '
            f'({street}, Kelowna, British Columbia {zp}) with Taxes "{tax}".')

def hst(n): return f'Have a tax created for this test, "{n} HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.'

E3 = PRD + ' S5-E3: "While a Ship To change is saving, Create Invoice can\'t be used; once it finishes, the invoice takes the newly picked Ship To and its tax."'

change(10006550, title="Create Invoice can't be used until a Ship To change has saved, then uses it",
       pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".", LOC5, hst("ST-T1"),
              shop("ST-T1", "1801 Water Street", "V1Y 9P1", "ST-T1 HST"),
              f'Have a work order for "ST-T1 Shop" created for this test with {ONE}, Complete and ready to invoice, whose Ship To reads "This customer" (work order ST-T1).', QUICK],
       steps_l=["Open work order ST-T1's Finance tab.", "Expand the Customer card.", 'Pick "ST-T1 Yard" in the "Ship To" field.',
                'Straight away, before the Ship To change finishes saving, try to click "Create Invoice".',
                'When "Create Invoice" can be used again, click it.', "Open the invoice's PDF.", "Reload the page.", "Expand the Customer card."],
       results=['The Finance tab shows "Create Invoice", the location\'s tax of $5.00 and a total of $105.00.', 'The "Ship To" field reads "This customer".',
                'The field reads "ST-T1 Yard".', SAVING.format(b='"Create Invoice"', y="ST-T1 Yard"),
                ['The invoice is created with "ST-T1 Yard" and its tax "ST-T1 HST": tax $12.00, total $112.00.', ERR],
                ['The Ship To box prints "ST-T1 Yard" and "1801 Water Street".', 'The tax line is "ST-T1 HST" $12.00 and the total is $112.00.'],
                "Work order ST-T1 opens as Invoiced.", 'The "Ship To" field reads "ST-T1 Yard" and is read-only.'],
       why="Question 35 (a): the click is no longer remembered; Create Invoice can't be used until the save finishes, then the user clicks it.", driving_line=E3)

change(10007804, title="On a part sale Create Invoice can't be used until a Ship To change has saved",
       pre_l=[SIGN + "'Customers → View', 'Part sales → Create & Edit', " + P_INV + ".", LOC5, hst("ST-TP-2"),
              'Have a customer created for this test, "ST-TP-2 Shop", whose own address is 1302 Bernard Avenue, Kelowna, British Columbia V1Y 6N2, with Taxes on "Default Tax Settings" and a saved Ship To address "ST-TP-2 Yard" (2302 Water Street, Kelowna, British Columbia V1Y 9R2) with Taxes "ST-TP-2 HST".',
              'Have a part sale for "ST-TP-2 Shop" created for this test with one part sold at $100.00, no fees or discounts, ready to invoice, whose Ship To reads "This customer" (part sale ST-TP-2).', QUICK],
       steps_l=["Open part sale ST-TP-2.", "Expand the Customer card.", 'Pick "ST-TP-2 Yard" in the "Ship To" field.',
                'Straight away, before the Ship To change finishes saving, try to click "Create Invoice".',
                'When "Create Invoice" can be used again, click it.', "Open the invoice's PDF."],
       results=['The part sale shows "Create Invoice", the location\'s tax of $5.00 and a total of $105.00.', 'The "Ship To" field reads "This customer".',
                'The field reads "ST-TP-2 Yard".', SAVING.format(b='"Create Invoice"', y="ST-TP-2 Yard"),
                ['The invoice is created with "ST-TP-2 Yard" and its tax "ST-TP-2 HST": tax $12.00, total $112.00.', ERR],
                ['The Ship To box prints "ST-TP-2 Yard" and "2302 Water Street".', 'The tax line is "ST-TP-2 HST" $12.00 and the total is $112.00.']],
       why="Question 35 (a), part sale.", driving_line=E3)

change(10007817, title="Create Invoice at the top can't be used until a Ship To change has saved",
       pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".", LOC5, hst("ST-TP-15"),
              shop("ST-TP-15", "2315 Water Street", "V1Y 9S3", "ST-TP-15 HST"),
              f'Have a work order for "ST-TP-15 Shop" created for this test with a service advisor and {ONE}, Complete and ready to invoice, whose Ship To reads "This customer" (work order ST-TP-15).', QUICK],
       steps_l=["Open work order ST-TP-15.", "Expand the Customer card.", 'Pick "ST-TP-15 Yard" in the "Ship To" field.',
                'Straight away, before the Ship To change finishes saving, try to click "Create Invoice" in the bar at the top of the work order.',
                'When that "Create Invoice" can be used again, click it.', "Open the Finance tab.", "Open the invoice's PDF."],
       results=['The bar at the top of the work order shows "Create Invoice".', 'The "Ship To" field reads "This customer".', 'The field reads "ST-TP-15 Yard".',
                SAVING.format(b='"Create Invoice"', y="ST-TP-15 Yard"), ["The invoice is created with the newly picked Ship To.", ERR],
                'The invoice shows tax "ST-TP-15 HST" $12.00 and a total of $112.00, not the location\'s tax of $5.00.',
                'The Ship To box prints "ST-TP-15 Yard" and "2315 Water Street".'],
       why="Question 35 (a), the button at the top of the work order.", driving_line=E3)

change(10006552, title="The Ship To field can't be used while a pick saves, then takes a second pick",
       pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".", LOC5,
              'Have two taxes created for this test: "ST-T3 PST" at 7% and "ST-T3 HST" at 12%, each with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
              'Have a customer created for this test, "ST-T3 Shop", with Taxes on "Default Tax Settings" and two saved Ship To addresses: "ST-T3 Yard" (1803 Water Street, Kelowna, British Columbia V1Y 9P3) with Taxes "ST-T3 PST", and "ST-T3 Depot" (2803 Water Street, Kelowna, British Columbia V1Y 9P4) with Taxes "ST-T3 HST".',
              f'Have an Estimate work order for "ST-T3 Shop" created for this test with {ONE}, whose Ship To reads "This customer" (work order ST-T3).', QUICK],
       steps_l=["Open work order ST-T3.", "Expand the Customer card.", 'Pick "ST-T3 Yard" in the "Ship To" field.',
                'Straight away, before that change finishes saving, try to click the "Ship To" field.',
                'When the "Ship To" field can be used again, pick "ST-T3 Depot" in it.', "Open the Finance tab.", "Reload the page.", "Expand the Customer card."],
       results=["Work order ST-T3 opens.", 'The "Ship To" field reads "This customer".',
                ['The field reads "ST-T3 Yard".', 'A toast reads "Tax changed to ST-T3 PST (7%)."'],
                "While the change is saving, the field can't be used: its list does not open. If the change had already finished saving when you clicked, the list opens; go on to step 5.",
                ['The field reads "ST-T3 Depot".', 'A toast reads "Tax changed to ST-T3 HST (12%)."'],
                'The tax is "ST-T3 HST": $12.00 on $100.00, total $112.00.', "Work order ST-T3 opens again.",
                'The "Ship To" field still reads "ST-T3 Depot": the second pick is the one saved.'],
       why="Question 35 (a): the field is locked while a pick saves; a second pick is made after it.",
       driving_line=PRD + ' S5-E4: "While a Ship To change is saving, the Ship To field can\'t be used. A second Ship To can be picked once the first has saved: the field, the tax and the printouts then show the second address. A tax toast shows for each pick that moves the tax; the last one names the final tax."')

change(10006557, title="Edit Address stays open until the edit has saved, then the new address is used",
       pre_l=[SIGN + "'Customers → View', 'Customers → Create & Edit', 'Work orders → Create & Edit', " + P_INV + ".", LOC5,
              'Have two taxes created for this test: "ST-T8 PST" at 7% and "ST-T8 HST" at 12%, each with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
              'Have a customer created for this test, "ST-T8 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-T8 Yard" (1808 Water Street, Kelowna, British Columbia V1Y 9P9) with Taxes "ST-T8 PST", used by no other work order or part sale, so an edit saves without asking.',
              f'Have an Estimate work order for "ST-T8 Shop" created for this test with {ONE}, whose Ship To reads "This customer" (work order ST-T8).', QUICK],
       steps_l=["Open work order ST-T8.", "Expand the Customer card.", 'Click the "Ship To" field.', 'Click the edit icon of "ST-T8 Yard".',
                'Change Address 1 to "2808 Water Street".', 'Change Taxes to "ST-T8 HST".', 'Click "Save".', 'Straight away, when the window closes, click the "Ship To" field.',
                'Pick "ST-T8 Yard".', "Open the Finance tab.", "Reload the page.", "Expand the Customer card."],
       results=["Work order ST-T8 opens.", 'The "Ship To" field reads "This customer".', 'The Ship To list shows "ST-T8 Yard" with an edit icon.',
                'The "Edit Address" window opens with Address 1 "1808 Water Street" and Taxes "ST-T8 PST".', 'Address 1 reads "2808 Water Street".', 'Taxes reads "ST-T8 HST".',
                "The Edit Address window stays open until the edit has saved, then closes without asking about other documents. The address can't be picked before that.",
                'The Ship To list opens with "ST-T8 Yard" in it.',
                ['The field reads "ST-T8 Yard" and its hint line reads "2808 Water Street, Kelowna".', 'A toast reads "Tax changed to ST-T8 HST (12%)."'],
                'The tax is "ST-T8 HST": $12.00 on $100.00, total $112.00. It is not "ST-T8 PST" ($7.00).', "Work order ST-T8 opens again.",
                ['The "Ship To" field still reads "ST-T8 Yard" with the hint line "2808 Water Street, Kelowna": the edited address is the one saved on the work order.',
                 "If the work order could not take the edited address, a message said why."]],
       why="Question 35 (a): the Edit Address window stays open until the edit has saved.",
       driving_line=PRD + ' S5-E5: "The Edit Address window stays open until the edit has saved, so the address can only be picked after that. When a saved address edited on the Customer card (S5-R9) is picked, the work order takes the edited address and its tax, the tax toast names the new tax, and a reload shows the same. If that cannot happen, a message says why."')

change(10006553, title="Print Work Order can't be used until a Ship To change has saved",
       pre_l=[SIGN + "'Customers → View' and 'Work orders → Create & Edit'.",
              'Have a customer created for this test, "ST-T4 Shop", whose own address is 104 Bernard Avenue, Kelowna, British Columbia V1Y 6N1, with a saved Ship To address "ST-T4 Yard" at 1804 Water Street, Kelowna, British Columbia V1Y 9P5.',
              'Have an Estimate work order for "ST-T4 Shop" created for this test whose Ship To reads "This customer" (work order ST-T4).', QUICK],
       steps_l=["Open work order ST-T4.", "Expand the Customer card.", 'Pick "ST-T4 Yard" in the "Ship To" field.',
                "Straight away, before the Ship To change finishes saving, open the work order's menu.", 'When "Print Work Order" can be used, click it.'],
       results=["Work order ST-T4 opens.", 'The "Ship To" field reads "This customer".', 'The field reads "ST-T4 Yard".',
                'While the change is saving, "Print Work Order" can\'t be used. If the change had already finished saving, it can be used; go on to step 5.',
                'The printout shows a "Ship To" row after Company with the address of "ST-T4 Yard" on one line: 1804 Water Street, Kelowna, British Columbia V1Y 9P5.'],
       why="Question 35 (a): Print Work Order can't be used while the change saves. The invoicing permissions were not needed by any step and are removed.",
       driving_line=PRD + ' S11-R9: "While a Ship To change is saving, Print Work Order can\'t be used; once it finishes, the printout shows the newly picked Ship To."')

# ------------------------------------------------- question 37, 38
change(10007815, title="Edit Address keeps a saved Default Tax Settings and shows only the hint",
       pre_l=[SIGN + "'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'.", 'Have a tax created for this test, "ST-TP-13 HST" at 12%.',
              'Have a customer created for this test, "ST-TP-13 Shop", with a saved Ship To address "ST-TP-13 Yard" at 1313 Water Street, Kelowna, British Columbia V1Y 9S1, with Taxes on "Default Tax Settings".',
              'Have another customer created for this test, "ST-TP-13 Other", with an Estimate work order whose Ship To is a one-off address at 2313 Water Street, Kelowna, British Columbia V1Y 9S2 with Taxes "ST-TP-13 HST".'],
       steps_l=['Open the customer page of "ST-TP-13 Shop".', 'Click "Edit Customer".', 'Click the "Ship To" field.', 'Click the edit icon of "ST-TP-13 Yard".',
                'Change Address 1 to "2313 Water Street".', 'Change ZIP/Postal Code to "V1Y 9S2".', "Click in Contact Phone."],
       results=["The customer page opens.", "The Edit Customer window opens.", "The Ship To list opens.", 'The Edit Address window opens with Taxes on "Default Tax Settings".',
                'Address 1 reads "2313 Water Street".', 'ZIP/Postal Code reads "V1Y 9S2".',
                ['Taxes still reads "Default Tax Settings": the saved choice is kept.', 'Under Taxes a gray hint reads "Used before in V1Y 9S2: ST-TP-13 HST (12%)".']],
       why="Question 37 (a): the case expected the opposite (the tax pre-selected) and was on hold; it now expects the saved choice kept, and the hold is lifted.",
       driving_line=PRD + ' S4-R2: "In Edit Address a saved "Default Tax Settings" counts as a choice: it is kept, and only the hint shows."')

def taxcase(n, zp, street):
    return (hst(n), shop(n, street, zp, f"{n} HST"))

E1 = PRD + ' S9-E1: "Once no Open document uses it, for example right after the only one is deleted, it can be deleted straight away."'
t, s = taxcase("ST-TP-5", "V1Y 9R5", "1305 Gordon Drive")
change(10007807, title="A Ship To tax can be deleted straight after its only work order is deleted",
       pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', 'Work orders → Delete' and 'App Settings' (to reach Settings → Taxes).", t, s,
              'Have an Estimate work order for "ST-TP-5 Shop" created for this test whose Ship To is "ST-TP-5 Yard" (work order ST-TP-5).', 'No other work order or part sale uses "ST-TP-5 HST".'],
       steps_l=["Open Settings → Taxes.", 'Click "ST-TP-5 HST".', "Click the close X of the Edit Tax window.", "Open work order ST-TP-5.", 'Click "Delete Work Order" in the work order\'s menu.',
                "Confirm the delete.", "Straight away, open Settings → Taxes.", 'Click "ST-TP-5 HST".', 'Click "Delete".'],
       results=['"ST-TP-5 HST" is listed.', 'The "Edit Tax" window opens and its "Delete" button is greyed out: the open work order\'s Ship To uses the tax.',
                'The Edit Tax window closes and "ST-TP-5 HST" is still listed.', "Work order ST-TP-5 opens.", "The delete confirmation shows.", "The work order is deleted and the work order list shows.",
                '"ST-TP-5 HST" is listed.', 'The "Edit Tax" window opens and its "Delete" button can be clicked straight away (it is not greyed out): no open document uses the tax any more.',
                "The tax is deleted and is no longer listed."],
       why='Question 38 (a): "straight away" is now the rule and a build change. The case now opens the taxes straight after the delete and really deletes the tax.', driving_line=E1)

# ------------------------------------------------- approved: History tab wording
change(10007813,
       pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".",
              'Have a customer created for this test, "ST-TP-11 Shop", with an email address you can read, whose own address is 1311 Bernard Avenue, Kelowna, British Columbia V1Y 6N3, with a saved Ship To address "ST-TP-11 Yard" at 2311 Water Street, Kelowna, British Columbia V1Y 9R8.',
              'Have a work order for "ST-TP-11 Shop" created for this test whose Ship To is "ST-TP-11 Yard", invoiced, and whose invoice was emailed to the customer from the app (work order ST-TP-11).'],
       steps_l=["Open work order ST-TP-11.", "Click the History tab.", "Click the row whose Event is Invoice emailed.", "Open that version's invoice."],
       results=["Work order ST-TP-11 opens.", "The history list shows, with a row whose Event is Invoice emailed.", "The version of work order ST-TP-11 saved when its invoice was emailed opens in history mode.",
                'The invoice shows a "Ship To" block with "ST-TP-11 Yard" and "2311 Water Street", as the emailed invoice printed it.'],
       why="Approved by the QA lead on 22 Dec: name the History tab and the row to click.", driving_line="Label read on sv13430, 22 Dec 2026 (qa-labels-2026-12-22).")

# ================================================= NEW
t, s = taxcase("ST-V35-1", "V1Y 9T1", "3501 Gordon Drive")
new("V35-1", title="Reversing an invoice whose Ship To tax was deleted falls back quietly", refs="SV-13634 (S8-R5), SV-13635 (S9-E1 S9-R3)", section=TAXS,
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV.replace(" and 'See Financial Data'", ", 'See Financial Data'") + ", 'View History Logs' and 'App Settings' (to reach Settings → Taxes).", LOC5, t, s,
           f'Have a work order for "ST-V35-1 Shop" created for this test with {ONE}, whose Ship To is "ST-V35-1 Yard", invoiced, with no payment, deposit or credit applied (so Reverse is allowed) (work order ST-V35-1).',
           'No other work order or part sale uses "ST-V35-1 HST".'],
    steps_l=["Open work order ST-V35-1's Finance tab.", "Open Settings → Taxes.", 'Click "ST-V35-1 HST".', 'Click "Delete".', "Open work order ST-V35-1's Finance tab.", "Reverse the invoice.",
             "Expand the Customer card.", "Open the Work Order Log from the work order's menu."],
    results=['The invoice shows the tax "ST-V35-1 HST" at $12.00 and a total of $112.00.', '"ST-V35-1 HST" is listed.', 'The "Edit Tax" window opens and its "Delete" button can be clicked.',
             "The tax is deleted and is no longer listed.", 'The invoice still shows the tax "ST-V35-1 HST" at $12.00 and a total of $112.00.',
             ["The work order is open again.", "The tax is the location's tax: $5.00 on $100.00, total $105.00.", 'No message about the tax shows: no "Tax changed" toast and no other message.'],
             'The "Ship To" field still reads "ST-V35-1 Yard".', "The log shows the reversed invoice, with no tax change entry and no other entry about the deleted tax."],
    why="PRD review question 12 (a), 22 Dec: new rule for Reverse. We cover Reopen after a deleted tax, not Reverse.",
    driving_line=PRD + ' S8-R5: "The same applies when an invoice is reversed after its Ship To\'s tax was deleted (S9-E1): the work order keeps its Ship To, and its tax falls back as in S9-R3, with no message and no extra Work Order Log entry."')

t, s = taxcase("ST-V35-2", "V1Y 9T2", "3502 Gordon Drive")
new("V35-2", title="Deleting one of two work orders on a Ship To tax keeps the tax in use", refs="SV-13635 (S9-E1)", section=TAXS,
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', 'Work orders → Delete' and 'App Settings' (to reach Settings → Taxes).", t, s,
           'Have two Estimate work orders for "ST-V35-2 Shop" created for this test, both with Ship To "ST-V35-2 Yard" (work orders ST-V35-2-1 and ST-V35-2-2).', 'No other work order or part sale uses "ST-V35-2 HST".'],
    steps_l=["Open work order ST-V35-2-1.", 'Click "Delete Work Order" in the work order\'s menu.', "Confirm the delete.", "Straight away, open Settings → Taxes.", 'Click "ST-V35-2 HST".'],
    results=["Work order ST-V35-2-1 opens.", "The delete confirmation shows.", "The work order is deleted and the work order list shows.", '"ST-V35-2 HST" is listed.',
             'The "Edit Tax" window opens and its "Delete" button is greyed out: open work order ST-V35-2-2 still uses the tax.'],
    why="Question 38 is a build change to when a tax counts as in use. This guards the other side: one open work order left still blocks the delete.",
    driving_line=PRD + ' S9-E1: "A tax used by an Open document\'s Ship To counts as in use and cannot be deleted in Settings."')

t, s = taxcase("ST-V35-3", "V1Y 9T3", "3503 Gordon Drive")
new("V35-3", title="Picking This customer on the only work order frees its Ship To tax", refs="SV-13635 (S9-E1 S9-R6)", section=TAXS,
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit' and 'App Settings' (to reach Settings → Taxes).", t, s,
           'Have an Estimate work order for "ST-V35-3 Shop" created for this test whose Ship To is "ST-V35-3 Yard" (work order ST-V35-3).', 'No other work order or part sale uses "ST-V35-3 HST".'],
    steps_l=["Open work order ST-V35-3.", "Expand the Customer card.", 'Pick "This customer" in the "Ship To" field.', "Open Settings → Taxes.", 'Click "ST-V35-3 HST".', 'Click "Delete".'],
    results=["Work order ST-V35-3 opens.", 'The "Ship To" field reads "ST-V35-3 Yard".', 'The field reads "This customer".', '"ST-V35-3 HST" is listed.',
             'The "Edit Tax" window opens and its "Delete" button can be clicked (it is not greyed out): no open document uses the tax any more.', "The tax is deleted and is no longer listed."],
    why='S9-E1 now says "Once no Open document uses it"; deleting the work order is only the example. Changing its Ship To is the everyday way, and no case covered it.', driving_line=E1)

new("V35-6", title="A credit whose Ship To equals its Credit To address prints no Ship To", refs="SV-13637 (S11-N2 S11-R7 S11-R8)", section="Ship To / Ship To on printed documents",
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".", "Use a location whose invoices use the modern document design.",
           'Have a customer created for this test, "ST-V35-6 Shop", whose own address is 3506 Ellis Street, Kelowna, British Columbia V1Y 1Z6, Canada.',
           'Have another customer created for this test, "ST-V35-6 Payer", whose own address is 4506 Water Street, Kelowna, British Columbia V1Y 6Z6, Canada.',
           'Have a work order for "ST-V35-6 Shop" created for this test with Bill To "ST-V35-6 Payer" and a one-off Ship To "ST-V35-6 Payer Site" at 4506 Water Street, Kelowna, British Columbia V1Y 6Z6, invoiced, with one part that can be credited (work order ST-V35-6).'],
    steps_l=["Open work order ST-V35-6's Finance tab.", "Issue a credit for the part from the invoice's menu.", "Open the credit memo's PDF."],
    results=["The invoice shows.", "A credit memo is created.", ['The Credit To block prints "ST-V35-6 Payer" and "4506 Water Street".', "No Ship To block prints: the Ship To is the same address as Credit To."]],
    why="PRD review wording fix, now a rule in v34: a credit's Ship To is compared with its Credit To. No credit case checked an equal address.",
    driving_line=PRD + ' S11-N2: "A credit prints neither block, only Credit To, so a credit\'s Ship To is compared with its Credit To."')

new("V35-7", title="A credit billed to another payer still prints the shop's own Ship To address", refs="SV-13637 (S11-N2 S11-R7 S11-R8)", section="Ship To / Ship To on printed documents",
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".", "Use a location whose invoices use the modern document design.",
           'Have a customer created for this test, "ST-V35-7 Shop", whose own address is 3507 Ellis Street, Kelowna, British Columbia V1Y 1Z7, Canada.',
           'Have another customer created for this test, "ST-V35-7 Payer", whose own address is 4507 Water Street, Kelowna, British Columbia V1Y 6Z7, Canada.',
           'Have a work order for "ST-V35-7 Shop" created for this test with Bill To "ST-V35-7 Payer" and a one-off Ship To "ST-V35-7 Own Site" at 3507 Ellis Street, Kelowna, British Columbia V1Y 1Z7 (the shop\'s own address, kept with "Keep This Address" when the app asked), invoiced, with one part that can be credited (work order ST-V35-7).'],
    steps_l=["Open work order ST-V35-7's Finance tab.", "Open the invoice's PDF.", "Issue a credit for the part from the invoice's menu.", "Open the credit memo's PDF."],
    results=["The invoice shows.", "No Ship To box and no Ship To banner prints: the Ship To is the same address as the Customer block.", "A credit memo is created.",
             ['The Credit To block prints "ST-V35-7 Payer" and "4507 Water Street".', 'Beside it a Ship To block prints "ST-V35-7 Own Site" and "3507 Ellis Street": it differs from Credit To, and a credit prints no Customer block.']],
    why="The other half of the same new rule: an address hidden on the invoice prints on the credit when it differs from Credit To.",
    driving_line=PRD + ' S11-N2: "A credit prints neither block, only Credit To, so a credit\'s Ship To is compared with its Credit To." S11-R8: "A credit prints its original invoice\'s Ship To." Bill To PRD v37 S10-R8: "A credit issued from an invoice created after release sits on that invoice\'s Bill To account".')

new("V35-8", title="Changing a work order's customer through the Public API resets its Ship To", refs="SV-13641 (S15-R2), SV-13634 (S8-R4 S8-R3)", section="Ship To / Public API",
    pre_l=["You have a Public API key for the organization, the Public API documentation, and a REST client (for example Postman) to send requests.",
           SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + " (to check the work order in the app).", LOC5,
           'Have two taxes created for this test: "ST-V35-8 PST" at 7% and "ST-V35-8 HST" at 12%, each with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
           'Have a customer created for this test, "ST-V35-8 First Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-V35-8 First Yard" (3508 Quorlan Way, Kelowna, British Columbia V1Y 9K8) with Taxes "ST-V35-8 PST".',
           'Have another customer created for this test, "ST-V35-8 Second Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-V35-8 Second Yard" (4508 Quorlan Way, Kelowna, British Columbia V1Y 9K9) with Taxes "ST-V35-8 HST", set as its default Ship To; note the customer\'s id.',
           f'Have an Estimate work order for "ST-V35-8 First Shop" created for this test with {ONE}, whose Ship To is "ST-V35-8 First Yard" (work order ST-V35-8).'],
    steps_l=['Send the Public API request that updates a work order, changing the customer of work order ST-V35-8 to "ST-V35-8 Second Shop".', "In the app, open work order ST-V35-8.", "Expand the Customer card.", "Open the Finance tab."],
    results=[['The request is accepted and the response names "ST-V35-8 Second Shop".', 'No field in the response is named for a Ship To, and "Quorlan" does not appear in it.'],
             'Work order ST-V35-8 opens with customer "ST-V35-8 Second Shop".', 'The "Ship To" field reads "ST-V35-8 Second Yard", the new customer\'s default. It no longer reads "ST-V35-8 First Yard".',
             'The tax is "ST-V35-8 HST": $12.00 on $100.00, total $112.00.'],
    why="PRD review wording fix, now in the rule: changing the customer through the Public API resets the Ship To like any customer change. No case covered it.",
    driving_line=PRD + ' S15-R2: "Changing an Open document\'s customer through the Public API resets its Ship To, as any customer change does (S8-R4)."')
exec(open(os.path.join(HERE, "drafts_after_labels.py")).read()) if os.path.exists(os.path.join(HERE, "drafts_after_labels.py")) else None

# QuickBooks, Canada and US: needs us-addresses.json, written from the US location set-up
if os.path.exists(os.path.join(HERE, "us-addresses.json")): exec(open(os.path.join(HERE, "drafts_quickbooks.py")).read())

exec(open(os.path.join(HERE, "drafts_staging_qb.py")).read())

exec(open(os.path.join(HERE, "drafts_v36.py")).read())

# proposals for the readiness check. V35-9 and V35-10 cannot be run by hand and FAIL that gate on purpose ("not manual"): they are left out of the
# gate file, are never written by the normal route, and wait for the QA lead's own yes to go into "Not runnable by a manual tester".
NOT_MANUAL = {"V35-9", "V35-10", "V35-16", "V35-17"}
prop = {k: {"fields": {"title": v["title"], "custom_preconds": v["preconditions"], "custom_steps": v["steps"], "custom_expected": v["expected"]}}
        for k, v in D.items() if k not in NOT_MANUAL}
json.dump(D, open(os.path.join(HERE, "DRAFTS-V35.json"), "w"), indent=1, ensure_ascii=False)
json.dump(prop, open(os.path.join(HERE, "authoring", "proposals.json"), "w"), indent=1, ensure_ascii=False)
cases = [{"id": k, "title": v["title"], "preconditions": v["preconditions"], "steps": v["steps"], "expected": v["expected"]} for k, v in D.items()]
json.dump(cases, open(os.path.join(HERE, "drafts-as-cases.json"), "w"), indent=1, ensure_ascii=False)
print(len(D), "drafts:", ", ".join(f"{k} {v['kind']}" for k, v in D.items()))
