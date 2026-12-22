"""Ship To (FM) tech plan revisions 8-10 check, 22 Dec 2026: build DRAFTS-TECHPLAN-2026-12-22.json and authoring/proposals.json.
Read only: no TMS write. Case format = the existing Ship To cases (Rule 117 fourteenth amendment; no quotes block for this suite)."""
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
PLAN = "Ship To tech plan revision 10 (file of 22 Dec 2026, readiness 21 Dec, PRD v33)"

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


# ---------------------------------------------------------------- CHANGE 1
add("10005613", kind="CHANGE", id=10005613, link="https://tms.shopview.com/cases/10005613",
    old_title="A ticked new address is saved to the customer and used on the work order",
    title="A ticked new address is saved to the customer and used on the work order",
    refs="SV-13631 (S5-R5 S5-R9), SV-13629 (S3-N3 S3-N6)",
    section_now="Ship To / Ship To on the work order and part sale Customer card", move_to=None,
    pre_l=[SIGN + "'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'.",
           'Have a customer created for this test, "ST-S5-7 Shop", in Canada, with no saved Ship To addresses.',
           'Have an Estimate work order for "ST-S5-7 Shop" created for this test (work order ST-S5-7).'],
    steps_l=["Open work order ST-S5-7.", "Expand the Customer card.", 'Click the "Ship To" field.', 'Click "Add Address".',
             'Type "ST-S5-7 Yard" in Name.', 'Type "507 Ellis Street" in Address 1.', 'Type "Kelowna" in City.',
             'Type "V1Y 9A7" in ZIP/Postal Code.', 'Pick "British Columbia" in State/Province.', 'Click "Save".',
             'Click the "Ship To" field.', 'Open the customer page of "ST-S5-7 Shop".', 'Click "Edit Customer".',
             'Click the "Ship To" field.'],
    results=["Work order ST-S5-7 opens.", "The Customer card's expanded section shows.", "The Ship To list opens.",
             "The Add Address window opens with the save box ticked.", 'Name shows "ST-S5-7 Yard".',
             'Address 1 shows "507 Ellis Street".', 'City shows "Kelowna".', 'ZIP/Postal Code shows "V1Y 9A7".',
             'State/Province shows "British Columbia".',
             ['The window closes and the "Ship To" field reads "ST-S5-7 Yard" with "507 Ellis Street, Kelowna" under it.',
              'Neither "Name already used" nor "Already saved as ST-S5-7 Yard" shows under Name or Address 1 at any moment before the window closes: the new address is never compared with itself.'],
             ['The list shows "ST-S5-7 Yard" once, with a check mark.'],
             "The customer page opens.", "The Edit Customer window opens.",
             '"ST-S5-7 Yard" is listed once as a saved address: it was saved at once.'],
    why=("Plan follow-up fix b6a895811f (Section 0, pushed 22 Dec, browser-checked by the developer): 'the Add Address window's duplicate checks keep "
         "the saved-address list as it was at Save, so a new address saved to the customer no longer flags itself (\"Name already used\" / \"Already "
         "saved as\") while the Customer card re-reads the lists and the work order.' The case ended at 'the window closes', which a build that flashes "
         "the self-flag before closing would still pass. Rule 134 rewrite top to bottom: title, preconditions and steps re-checked (unchanged); new step "
         "(open the list: listed once, checked); results of Save and of the last step extended; refs gain S3-N3/S3-N6 (the two checks that must not fire). "
         "Rule 147 check 7 (a 'refetch' race line becomes a case)."),
    driving_line=(PLAN + " Section 0 (Phase commits, 22 Dec): \"Follow-up fix @ b6a895811f ... the Add Address window's duplicate checks keep the "
                  "saved-address list as it was at Save, so a new address saved to the customer no longer flags itself\". PRD v33 S3-N6: \"A Name that "
                  "another saved address of this customer already has shows \"Name already used\"\"; S3-N3 \"another saved address\"."))

# ---------------------------------------------------------------- CHANGE 2
add("10005936", kind="CHANGE", id=10005936, link="https://tms.shopview.com/cases/10005936",
    old_title="A Ship To banner prints a city of several words whole and as typed",
    title="A Ship To banner prints a long city and the phone whole, as typed",
    refs="SV-13637 (S11-R5 S11-R2)",
    section_now="Ship To / Ship To on printed documents", move_to=None,
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".",
           "Use a location whose invoices use the modern document design.",
           'Have a customer created for this test, "ST-S11-27 Shop", whose own address is 1100 Ellis Street, Kelowna, British Columbia V1Y 1Z1, Canada.',
           '"ST-S11-27 Shop" has a saved Ship To address "ST-S11-27 Okanagan Lakeshore Heavy Equipment Marshalling Yard" at 11027 Okanagan Valley Industrial Park Boulevard Northeast, City "Lake Country & Oyama Okanagan Centre", British Columbia V4V 2A7, Contact Phone 250-555-0127 (shown in the app as (250) 555-0127).',
           'Have another customer created for this test, "ST-S11-27 Payer", with a full address.',
           'Have a work order for "ST-S11-27 Shop" created for this test billed to "ST-S11-27 Payer", whose Ship To is that address, invoiced (work order ST-S11-27).'],
    steps_l=["Open work order ST-S11-27's Finance tab.", "Open the invoice's PDF."],
    results=["The invoice shows.",
             ["The address row prints Customer, Bill To and Remit Payment To, and the Ship To banner prints under it.",
              'The banner wraps onto a second line, and "Lake Country & Oyama Okanagan Centre" is never split across the two lines.',
              'The phone number "(250) 555-0127" prints whole on one line; it is never split across the two lines.',
              'The city prints exactly as typed, with "&" (not "&amp;").']],
    why=("Plan revision 8-10 file, Phase 4 address-macro row (Phase 4 review, user decision 10 Dec 2026, new to us since rev 7): 'in the four-block banner "
         "the phone is kept on one line too (its spaces become &nbsp; after escaping), so \"(250) 555-0100\" never splits.' The PRD is silent on how the "
         "phone breaks (S11-R5: name · street · city line · phone, wrapping onto a second line), so this is a tech-plan addition (Rule 115). Rule 134 "
         "rewrite: title (now names the phone), preconditions (phone as the app shows it), steps confirmed, result for the PDF extended."),
    driving_line=(PLAN + " Phase 4, address.html.twig row: \"in the four-block banner the phone is kept on one line too ... so \"(250) 555-0100\" never "
                  "splits.\" PRD v33 S11-R5: \"name · street · city line · phone, on both designs, on one line unless it is too long, then wrapping onto a second.\""))

# ---------------------------------------------------------------- NEW
add("TP22-N1", kind="NEW", id=None, title="In history mode a Ship To equal to the customer's own address is not shown",
    refs="SV-13631 (S5-N2 S5-N6)", section="Ship To / Ship To on the work order and part sale Customer card (10000175)",
    pre_l=[SIGN + "'Customers → View' and 'Work orders → Create & Edit'.",
           'Have a customer created for this test, "ST-TP-1 Shop", whose own address is 1301 Ellis Street, Kelowna, British Columbia V1Y 1Z3, Canada.',
           'Have an Estimate work order for "ST-TP-1 Shop" created for this test whose Ship To is a one-off address "ST-TP-1 Same Place" typed as "1301 ELLIS STREET," Kelowna, British Columbia "V1Y1Z3" (the same address as the customer\'s, apart from capitals, a comma and the ZIP space; kept with "Keep This Address" when the app asked) (work order ST-TP-1).',
           "Work order ST-TP-1 has an earlier version to open in history mode (for this test, a line was added after the Ship To was set)."],
    steps_l=["Open work order ST-TP-1 in history mode on its earlier version.", "Expand the Customer card."],
    results=["The earlier version of work order ST-TP-1 opens in history mode.",
             ['The card shows "Bill To" but no "Ship To" field: this Ship To counts as the customer\'s own address (capitals, commas, extra spaces and the ZIP space are ignored).']],
    why=("Plan Phase 9 (new): history mode: 'narrowCompany() keeps only id, name and the credit fields, so sameAddress() never matches there and the card "
         "shows every Ship To as different'; the fix keeps the address fields only 'when the history payload's company carries them', and the plan's "
         "own walk says 'a Ship To equal to the customer's address isn't shown on the card (S5-N2)'. Our two history cases cover a different Ship To "
         "(shown) and This customer (not shown), never an equal one. NEW case on the PRD (S5-N2 with the S5-N6 rule); the plan's fallback when the saved "
         "version has no customer address is PO question 39."),
    driving_line=("PRD v33 S5-N2: \"In history mode the field is read-only and shown only when it differs from the customer's own address.\" S5-N6: "
                  "\"(ignoring capitals, commas and extra spaces, and every space in ZIP/Postal) counts as not different\". " + PLAN +
                  " Phase 9, WorkOrder.vue row and browser walk."))

add("TP22-N2", kind="NEW", id=None, title="Create Invoice right after a Ship To change on a part sale uses the new Ship To",
    refs="SV-13631 (S5-E3 S5-R3), SV-13635 (S9-R4), SV-13637 (S11-R10)",
    section="Ship To / Ship To on the work order and part sale Customer card (10000175)",
    pre_l=[SIGN + "'Customers → View', 'Part sales → Create & Edit', " + P_INV + ".", LOC5,
           'Have a tax created for this test, "ST-TP-2 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
           'Have a customer created for this test, "ST-TP-2 Shop", whose own address is 1302 Bernard Avenue, Kelowna, British Columbia V1Y 6N2, with Taxes on "Default Tax Settings" and a saved Ship To address "ST-TP-2 Yard" (2302 Water Street, Kelowna, British Columbia V1Y 9R2) with Taxes "ST-TP-2 HST".',
           'Have a part sale for "ST-TP-2 Shop" created for this test with one part sold at $100.00, no fees or discounts, ready to invoice, whose Ship To reads "This customer" (part sale ST-TP-2).',
           QUICK],
    steps_l=["Open part sale ST-TP-2.", "Expand the Customer card.", 'Pick "ST-TP-2 Yard" in the "Ship To" field.',
             'Straight away, before the Ship To change finishes saving, click "Create Invoice".', "Open the invoice's PDF."],
    results=['The part sale shows "Create Invoice", the location\'s tax of $5.00 and a total of $105.00.',
             'The "Ship To" field reads "This customer".', 'The field reads "ST-TP-2 Yard".',
             ['The invoice is created with "ST-TP-2 Yard" and its tax "ST-TP-2 HST": tax $12.00, total $112.00.',
              "If the Ship To change cannot be saved or the invoice cannot be created, a message says why. The page never stays as it was with no invoice and no message."],
             ['The Ship To box prints "ST-TP-2 Yard" and "2302 Water Street".', 'The tax line is "ST-TP-2 HST" $12.00 and the total is $112.00.']],
    why=("PRD S5-E3 covers Create Invoice on every Story 5 document, and the plan's Phase 10 tests and manual checklist step 9 name the part sale "
         "('Create Invoice is held until the Ship To save settles (work order and part sale)'; part sales 'use Invoice.vue's Create Invoice'). Our timing "
         "case covers the work order only (Create Invoice right after a Ship To change invoices the new Ship To and tax). NEW case following the PRD's "
         "words (the click is taken and waits); the plan's busy button is PO question 35 (Rule 144) and the case is not held."),
    driving_line=("PRD v33 S5-E3: \"If Create Invoice (or Continue in the \"Discount exceeds subtotal\" window) is clicked while a Ship To change is still "
                  "saving, the invoice waits for the save and takes the newly picked Ship To and its tax. If the change cannot be saved or the invoice "
                  "cannot be created, a message says why.\" " + PLAN + " Phase 10 (part sales; Invoice.spec.ts 'work order and part sale')."))

add("TP22-N3", kind="NEW", id=None, title="A new work order that starts on a default Ship To puts that tax in use",
    refs="SV-13635 (S9-E1), SV-13634 (S8-R2 S8-R3)", section="Ship To / Ship To and the document's tax (10000179)",
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit' and 'App Settings' (to reach Settings → Taxes).",
           'Have a tax created for this test, "ST-TP-3 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
           'Have a customer created for this test, "ST-TP-3 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-TP-3 Yard" (1303 Gordon Drive, Kelowna, British Columbia V1Y 9R3) with Taxes "ST-TP-3 HST", set as its default Ship To.',
           'No work order or part sale uses "ST-TP-3 HST" (only the saved address holds it).'],
    steps_l=["Open Settings → Taxes.", 'Click "ST-TP-3 HST".', "Click the close X of the Edit Tax window.",
             'Create a new work order for "ST-TP-3 Shop" with no asset (work order ST-TP-3).', "Expand the Customer card.",
             "Open Settings → Taxes.", 'Click "ST-TP-3 HST".'],
    results=['"ST-TP-3 HST" is listed.',
             'The "Edit Tax" window opens and its "Delete" button can be clicked (it is not greyed out): a tax held only by a saved address is not in use.',
             'The Edit Tax window closes and "ST-TP-3 HST" is still listed.', "Work order ST-TP-3 opens.",
             'The "Ship To" field reads "ST-TP-3 Yard": the work order started on the customer\'s default.',
             '"ST-TP-3 HST" is listed.',
             'The "Edit Tax" window opens and its "Delete" button is greyed out: the open work order\'s Ship To now uses the tax, so it cannot be deleted.'],
    why=("Plan review SR-16 (user-accepted 9 Dec, new to us since rev 7): the stored 'can this tax be deleted' flag is recomputed 'when a document "
         "carrying a Ship To tax changes lifecycle: at creation (opener and part-sale create), and from the two invoice subscribers'. Our two S9-E1 cases "
         "set the Ship To by a pick (a different refresh point) and never a work order that STARTS on a default with a tax. NEW case on the PRD (S9-E1)."),
    driving_line=("PRD v33 S9-E1: \"A tax used by an Open document's Ship To counts as in use and cannot be deleted in Settings.\" S8-R3 \"A default filled "
                  "in this way brings its tax.\" " + PLAN + " Phase 2 rows ShipToTaxDeletabilityRefresher / RefreshShipToTaxDeletabilityOnInvoiceCreated (SR-16)."))

add("TP22-N4", kind="NEW", id=None, title="Reversing an invoice puts the work order's Ship To tax back in use",
    refs="SV-13635 (S9-E1), SV-13631 (S5-N3)", section="Ship To / Ship To and the document's tax (10000179)",
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit', 'See Financial Data', 'Work orders → Delete' and 'App Settings' (to reach Settings → Taxes).",
           'Have a tax created for this test, "ST-TP-4 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
           'Have a customer created for this test, "ST-TP-4 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-TP-4 Yard" (1304 Gordon Drive, Kelowna, British Columbia V1Y 9R4) with Taxes "ST-TP-4 HST".',
           'Have a work order for "ST-TP-4 Shop" created for this test with one line carrying one part sold at $100.00, whose Ship To is "ST-TP-4 Yard", invoiced, with no payment, deposit or credit applied (so Reverse is allowed) (work order ST-TP-4).',
           'No other work order or part sale uses "ST-TP-4 HST".'],
    steps_l=["Open Settings → Taxes.", 'Click "ST-TP-4 HST".', "Click the close X of the Edit Tax window.",
             "Open work order ST-TP-4's Finance tab.", "Reverse the invoice.", "Open Settings → Taxes.", 'Click "ST-TP-4 HST".'],
    results=['"ST-TP-4 HST" is listed.',
             'The "Edit Tax" window opens and its "Delete" button can be clicked (it is not greyed out): an invoiced work order\'s Ship To no longer blocks the tax.',
             'The Edit Tax window closes and "ST-TP-4 HST" is still listed.', "The invoice shows.",
             "The work order is back to Complete: it is open again.", '"ST-TP-4 HST" is listed.',
             'The "Edit Tax" window opens and its "Delete" button is greyed out: the work order is open again and its Ship To "ST-TP-4 Yard" uses the tax.'],
    why=("Plan review SR-16 (new to us): the flag is also recomputed on 'InvoiceReversedEvent (reversal and Close reopen)'. Our S9-E1 cases check "
         "Open (blocks) and Invoiced (frees), never the way back after a reversal (Rule 147 check 2: every one-way change has a way back). NEW case on "
         "the PRD (S9-E1 with the State by action row 'Reverse the invoice: The work order is Open again')."),
    driving_line=("PRD v33 S9-E1: \"A tax used by an Open document's Ship To counts as in use and cannot be deleted in Settings. Once the document is "
                  "Invoiced, its Ship To no longer blocks deleting the tax\". State by action: \"Reverse the invoice | ... | The work order is Open again; "
                  "the Ship To is changeable again\". " + PLAN + " Phase 2 RefreshShipToTaxDeletabilityOnInvoiceReversed (SR-16)."))

add("TP22-N5", kind="NEW", id=None, title="Deleting the only work order that uses a Ship To tax frees the tax",
    refs="SV-13635 (S9-E1)", section="Ship To / Ship To and the document's tax (10000179)",
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', 'Work orders → Delete' and 'App Settings' (to reach Settings → Taxes).",
           'Have a tax created for this test, "ST-TP-5 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
           'Have a customer created for this test, "ST-TP-5 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-TP-5 Yard" (1305 Gordon Drive, Kelowna, British Columbia V1Y 9R5) with Taxes "ST-TP-5 HST".',
           'Have an Estimate work order for "ST-TP-5 Shop" created for this test whose Ship To is "ST-TP-5 Yard" (work order ST-TP-5).',
           'No other work order or part sale uses "ST-TP-5 HST".'],
    steps_l=["Open Settings → Taxes.", 'Click "ST-TP-5 HST".', "Click the close X of the Edit Tax window.", "Open work order ST-TP-5.",
             'Click "Delete Work Order" in the work order\'s menu.', "Confirm the delete.", "Open Settings → Taxes.", 'Click "ST-TP-5 HST".'],
    results=['"ST-TP-5 HST" is listed.',
             'The "Edit Tax" window opens and its "Delete" button is greyed out: the open work order\'s Ship To uses the tax.',
             'The Edit Tax window closes and "ST-TP-5 HST" is still listed.', "Work order ST-TP-5 opens.",
             "The delete confirmation shows.", "The work order is deleted and the work order list shows.", '"ST-TP-5 HST" is listed.',
             'The "Edit Tax" window opens and its "Delete" button can be clicked (it is not greyed out): no open document uses the tax any more.'],
    why=("Plan §9 D20 refresh points (new, SR-5 accepted): the flag is '**Not** [recomputed] on document deletion ... a stale flag only ever blocks a "
         "delete ... The flag corrects itself at the next recompute in the organization.' Rule 147 check 7 ('stale' line). The PRD counts only an Open "
         "document's Ship To as in use, so the case follows the PRD; the plan's accepted gap is PO question 38 (Rule 144); the case is not held. "
         "'Delete Work Order' is the work order menu's own label (ShopView WorkOrderNavBarMenu.vue, open statuses with Work orders delete)."),
    driving_line=("PRD v33 S9-E1: \"A tax used by an Open document's Ship To counts as in use and cannot be deleted in Settings.\" " + PLAN +
                  " §9 Performance, D20 refresh points: \"**Not** on document deletion (SR-5, accepted) ... a stale flag only ever blocks a delete\"."))

add("TP22-N6", kind="NEW", id=None, title="Picking a Ship To deleted in another tab is refused and keeps the old one",
    refs="SV-13631 (S5-R3 S5-R9, Error Handling)", section="Ship To / Ship To on the work order and part sale Customer card (10000175)",
    pre_l=[SIGN + "'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'.",
           'Have a customer created for this test, "ST-TP-6 Shop", with two saved Ship To addresses: "ST-TP-6 Yard" (1306 Water Street, Kelowna, British Columbia V1Y 9R6) and "ST-TP-6 Depot" (2306 Water Street, Kelowna, British Columbia V1Y 9R7), both on "Default Tax Settings".',
           'Have an Estimate work order for "ST-TP-6 Shop" created for this test whose Ship To is "ST-TP-6 Yard" (work order ST-TP-6).'],
    steps_l=["Open work order ST-TP-6.", "Expand the Customer card.",
             "In a second browser tab, open work order ST-TP-6.", "Expand the Customer card.", 'Click the "Ship To" field.',
             'Click the edit icon of "ST-TP-6 Depot".', 'Click "Delete" in the Edit Address window.', "Confirm the delete.",
             'Back in the first tab, without reloading, pick "ST-TP-6 Depot" in the "Ship To" field.', 'Click the "Ship To" field.'],
    results=["Work order ST-TP-6 opens.", 'The "Ship To" field reads "ST-TP-6 Yard".', "Work order ST-TP-6 opens in the second tab.",
             'The "Ship To" field reads "ST-TP-6 Yard".', 'The list shows "ST-TP-6 Yard" and "ST-TP-6 Depot".',
             "The Edit Address window opens with a red \"Delete\".", "The delete confirmation shows.",
             '"ST-TP-6 Depot" is deleted at once and the window closes.',
             ['The app\'s standard red error toast shows the server\'s refusal (for example "\'Ship To address\' was not found.").',
              'The field goes back to "ST-TP-6 Yard" straight away, without a reload; no "Tax changed" toast shows.'],
             ['The list shows "ST-TP-6 Yard" and no longer shows "ST-TP-6 Depot": the list was read again.']],
    why=("Plan Phase 7 CustomerCard row (review SR-14, new to us): 'A refused pick shows the app's standard error toast with the server's text (e.g. "
         "\"'Ship To address' was not found.\"), and only that Ship To address 404 re-reads the address book'; ShipToSelect fix SR-13: 'a refused card pick "
         "puts the previous value back in the field'. Rule 147 check 7 (no silent failure): our only refused-pick case is the invoiced one (M1). NEW case "
         "on the PRD's Story 5 Error Handling; the toast text is the plan's example, the toast itself is the PRD's."),
    driving_line=("PRD v33 Story 5 Error Handling: \"If a save fails, the app's standard error toast shows and the field keeps its previous value.\" "
                  "S5-R9 \"On the Customer card, adding, editing or deleting a saved address saves at once.\" " + PLAN + " Phase 7 (SR-14, SR-13)."))

add("TP22-N7", kind="NEW", id=None, title="The browser's Back button does not close Edit Customer",
    refs="SV-13627 (S1-R11)", section="Ship To / Ship To in New Customer and Edit Customer (10000171)",
    pre_l=[SIGN + "'Customers → View' and 'Customers → Create & Edit'.", 'Have a customer created for this test, "ST-TP-7 Shop".'],
    steps_l=['Open the customer page of "ST-TP-7 Shop".', 'Click "Edit Customer".', "Click the browser's Back button."],
    results=["The customer page opens.", "The Edit Customer window opens.",
             ["The Edit Customer window stays open: going back a page never closes it."]],
    why=("Plan D11 note (Phase 5 user decision 10 Dec, new to us): making the window close at once on X, Cancel or Escape (':persistent=\"false\"') 'also "
         "makes QDialog close on a route change; the two windows add no-route-dismiss ... to keep today's \"never closes on a route change\"'. The PRD is "
         "silent, so today's behaviour must not change (Rule 96); NEW case cited to the plan."),
    driving_line=(PLAN + " D11: \"Phase 5 (user decision 2026-12-10): :persistent=\"false\" also makes QDialog close on a route change; the two windows add "
                  "no-route-dismiss ... to keep today's \"never closes on a route change\".\" PRD v33 S1-R11 (closing rules)."))

add("TP22-N8", kind="NEW", id=None, title="The browser's Back button does not close New Work Order",
    refs="SV-13627 (S1-R11)", section="Ship To / Ship To in New Customer and Edit Customer (10000171)",
    pre_l=[SIGN + "'Customers → View' and 'Work orders → Create & Edit'."],
    steps_l=["Open Work Orders.", 'Click "New Work Order".', "Click the browser's Back button."],
    results=["The work order list opens.", "The New Work Order window opens.",
             ["The New Work Order window stays open: going back a page never closes it."]],
    why="Same plan line as the Edit Customer case (D11, the work order window is the second of 'the two windows'). PRD silent; Rule 96 invariant.",
    driving_line=PLAN + " D11 (no-route-dismiss on CustomerDialog and WorkOrderDialog).")

add("TP22-N9", kind="NEW", id=None, title="Edit Asset is refused when Edit Customer saved the same new Name first",
    refs="SV-13629 (S3-N6), SV-13633 (S7-R5 S7-R7)", section="Ship To / Ship To on the asset (10000177)",
    pre_l=[SIGN + "'Customers → View' and 'Customers → Create & Edit', and can open Edit Asset.",
           'Have a customer created for this test, "ST-TP-9 Shop", in Canada, with an asset "ST-TP-9 Unit" and no saved Ship To addresses.'],
    steps_l=['Open the customer page of "ST-TP-9 Shop".', 'Click "Edit Customer".', 'Click the "Ship To" field.', 'Click "Add Address".',
             'Type "ST-TP-9 Yard" in Name.', 'Type "1309 Main Street" in Address 1.', 'Type "Vernon" in City.',
             'Pick "British Columbia" in State/Province.', 'Type "V1T 3D9" in ZIP/Postal Code.', 'Click "Save" in the Add Address window.',
             'In a second browser tab, open asset "ST-TP-9 Unit".', "Open Edit Asset.", 'Click the "Ship To" field.', 'Click "Add Address".',
             'Type "ST-TP-9 Yard" in Name.', 'Type "2309 Main Street" in Address 1.', 'Type "Vernon" in City.',
             'Pick "British Columbia" in State/Province.', 'Type "V1T 3E9" in ZIP/Postal Code.', 'Click "Save" in the Add Address window.',
             'Back in the first tab, click "Save" in the Edit Customer window.', 'In the second tab, click "Save" in the Edit Asset window.',
             "Reload the asset page."],
    results=["The customer page opens.", "The Edit Customer window opens.", "The Ship To list opens.", "The Add Address window opens.",
             'Name shows "ST-TP-9 Yard".', 'Address 1 shows "1309 Main Street".', 'City shows "Vernon".', 'State/Province shows "British Columbia".',
             'ZIP/Postal Code shows "V1T 3D9".', 'The Add Address window closes; "ST-TP-9 Yard" is held in Edit Customer, not saved yet.',
             "The asset page opens in the second tab.", "The Edit Asset window opens.", 'The list shows the customer row and "Add Address" only.',
             "The Add Address window opens.", 'Name shows "ST-TP-9 Yard".', 'Address 1 shows "2309 Main Street".', 'City shows "Vernon".',
             'State/Province shows "British Columbia".', 'ZIP/Postal Code shows "V1T 3E9".',
             'The Add Address window closes and the "Ship To" field reads "ST-TP-9 Yard"; it is held until the asset is saved.',
             'The Edit Customer window closes: "ST-TP-9 Yard" at 1309 Main Street is now a saved address.',
             ['"Name already used" shows in the Edit Asset window in red, and the window stays open: the customer already has a saved address named "ST-TP-9 Yard".',
              "Nothing from this save is kept."],
             ['The asset\'s details show no "Ship To:" line: the asset was not pointed at a second "ST-TP-9 Yard".']],
    why=("Plan D31 amendment and Phase 3 ShipToAddressBookLock row (review SR-11, new to us): 'VehicleService's asset save also calls Customer's "
         "ShipToAddressBookLock directly, the customer row lock every address-book write takes, so the asset save locks the customer before any read it "
         "decides on'. Rule 147 check 7 ('lock' line): two windows of one customer saving the same Name. NEW case on the PRD (S3-N6 server refusal, "
         "S7-R7 nothing half saved)."),
    driving_line=("PRD v33 S3-N6: \"A Name that another saved address of this customer already has shows \"Name already used\" ... and is not saved.\" "
                  "Story 3 Error Handling: \"The server refuses the same rules with ... \"Name already used\"; the message shows in the window in red and the "
                  "window stays open.\" S7-R7. " + PLAN + " D31 (SR-11), Phase 3 ShipToAddressBookLock."))

add("TP22-N10", kind="NEW", id=None, title="Edit Customer asks before closing after a change made right as it opens",
    refs="SV-13627 (S1-R11)", section="Ship To / Ship To in New Customer and Edit Customer (10000171)",
    pre_l=[SIGN + "'Customers → View' and 'Customers → Create & Edit'.", 'Have a customer created for this test, "ST-TP-10 Shop".', QUICK],
    steps_l=['Open the customer page of "ST-TP-10 Shop".', 'Click "Edit Customer".',
             'Straight away, as soon as the window shows, type " Test" at the end of the customer\'s name.', "Click the close X of the Edit Customer window."],
    results=["The customer page opens.", "The Edit Customer window opens.", 'The name reads "ST-TP-10 Shop Test".',
             ['The "Confirmation" window asks "Are you sure you want to close this dialog?": the change made as the window opened counts as a change.',
              "Edit Customer does not close at once."]],
    why=("Plan Section 0, PR CI fix c1859e7e4a (21 Dec, new to us): 'CustomerDialog's close guard waits for beforeShow (race with the lazy dialog "
         "shell)'; D11: the dirty baseline is 'taken after the window settles'. A change typed before the baseline is taken would be absorbed and the "
         "window would close without asking. Rule 147 check 6 (act before something finishes) and check 7 ('race' line). NEW case on the PRD (S1-R11)."),
    driving_line=("PRD v33 S1-R11: \"... closes New Customer, Edit Customer, New Work Order and Edit Work Order at once when nothing changed ...; with a "
                  "change, it asks \"Are you sure you want to close this dialog?\" first.\" " + PLAN + " Section 0 (c1859e7e4a) and D11."))

add("TP22-N11", kind="NEW", id=None, title="The History version of an emailed invoice shows the Ship To it printed",
    refs="SV-13637 (S11-R10 S11-R7)", section="Ship To / Ship To on printed documents (10000181)",
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".",
           'Have a customer created for this test, "ST-TP-11 Shop", with an email address you can read, whose own address is 1311 Bernard Avenue, Kelowna, British Columbia V1Y 6N3, with a saved Ship To address "ST-TP-11 Yard" at 2311 Water Street, Kelowna, British Columbia V1Y 9R8.',
           'Have a work order for "ST-TP-11 Shop" created for this test whose Ship To is "ST-TP-11 Yard", invoiced, and whose invoice was emailed to the customer from the app (work order ST-TP-11).'],
    steps_l=["Open work order ST-TP-11 in history mode on the version saved when its invoice was emailed.", "Open that version's invoice."],
    results=["That version of work order ST-TP-11 opens in history mode.",
             ['The invoice shows a "Ship To" block with "ST-TP-11 Yard" and "2311 Water Street", as the emailed invoice printed it.']],
    why=("Plan Section 0, develop merge 6d4121cafb (21 Dec, new to us): 'the invoice email capture in InvoicePreviewDataProvider now records ship_to / "
         "ship_to_prints, so a sent version replays the Ship To it printed'. ShopView develop 77e9b552 (InvoiceEmailSnapshotCapture, SV-14338) names it "
         "'the History version of an invoice email'. A render path no case covered (L1097: every printed document carries the Ship To, whichever render "
         "path produces it). Step wording follows our other history-mode cases; the exact entry label for the emailed version is to be confirmed by Build "
         "Verification (not on the 14 Dec repository copy)."),
    driving_line=("PRD v33 S11-R10: \"An invoice prints the Ship To it was created with\"; S11-R7. " + PLAN +
                  " Section 0 (develop merge 6d4121cafb: sent version replays the Ship To it printed) and Phase 4 snapshot row."))

add("TP22-N12", kind="NEW", id=None, title="Deleting a saved address does not move an invoiced work order's API update time",
    refs="SV-13636 (S10-R7), SV-13641 (S15-R2)", section="Ship To / Public API (10000186)",
    pre_l=["You have a Public API key for the organization, the Public API documentation, and a REST client (for example Postman) to send requests.",
           SIGN + "'Customers → View' and 'Customers → Create & Edit' (to delete the address in the app).",
           'Have a customer created for this test, "ST-API-6 Shop", with a saved Ship To address "ST-API-6 Yard" at 4460 Quorlan Way, Kelowna, British Columbia V1Y 9K6.',
           'Have a work order for "ST-API-6 Shop" created for this test with Ship To "ST-API-6 Yard", invoiced, and not changed since (work order ST-API-6).'],
    steps_l=["Send the Public API request for a single work order, for work order ST-API-6.", 'In the app, open the customer page of "ST-API-6 Shop".',
             'Click "Edit Customer".', 'Click the "Ship To" field.', 'Click the edit icon of "ST-API-6 Yard".', 'Click "Delete" in the Edit Address window.',
             "Confirm the delete.", 'Click "Save" in the Edit Customer window.',
             "Send the Public API request for a single work order, for work order ST-API-6, again."],
    results=['The response is 200; write down the work order\'s last-updated time (the "updated_at" value).', "The customer page opens.",
             "The Edit Customer window opens.", "The Ship To list opens.", 'The Edit Address window opens with a red "Delete".',
             "The delete confirmation shows.", '"ST-API-6 Yard" is no longer listed (held until Save).',
             "The window closes: the address is deleted.",
             ['The response is 200 and the last-updated time is exactly the one written down in step 1: deleting the address did not touch the invoiced work order.']],
    why=("Plan bug fix B2 (Section 0 and Phase 9, new to us; found by QA reading the branch on 17 Dec): deleting a saved address 'also stamps wo.updatedAt "
         "and wo.updatedBy on every work order that used the deleted address, Invoiced and Paid ones included ... integrations would re-pull old documents "
         "for nothing; S10-R7 says deleting a saved address never changes a document.' Manual checklist step 8. Visible only through the Public API, "
         "where our Public API cases already run with a REST client. NEW case on the PRD (S10-R7, S15-R2)."),
    driving_line=("PRD v33 S10-R7: \"Deleting a saved address never changes a document; each keeps its copy.\" S15-R2 \"The Public API is unchanged\". " +
                  PLAN + " Section 0 bug fix B2; Phase 9 WorkOrderRepository row; §7 manual checklist step 8."))

add("TP22-N13", kind="NEW", id=None, title="Edit Address on a no-tax saved address pre-selects the tax used before there",
    refs="SV-13630 (S4-R2 S4-R1)", section="Ship To / Tax on a Ship To address (10000174)", held_on="Ship To PO question 37",
    pre_l=[SIGN + "'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'.",
           'Have a tax created for this test, "ST-TP-13 HST" at 12%.',
           'Have a customer created for this test, "ST-TP-13 Shop", with a saved Ship To address "ST-TP-13 Yard" at 1313 Water Street, Kelowna, British Columbia V1Y 9S1, with Taxes on "Default Tax Settings".',
           'Have another customer created for this test, "ST-TP-13 Other", with an Estimate work order whose Ship To is a one-off address at 2313 Water Street, Kelowna, British Columbia V1Y 9S2 with Taxes "ST-TP-13 HST".'],
    steps_l=['Open the customer page of "ST-TP-13 Shop".', 'Click "Edit Customer".', 'Click the "Ship To" field.', 'Click the edit icon of "ST-TP-13 Yard".',
             'Change Address 1 to "2313 Water Street".', 'Change ZIP/Postal Code to "V1Y 9S2".', "Click in Contact Phone."],
    results=["The customer page opens.", "The Edit Customer window opens.", "The Ship To list opens.",
             'The Edit Address window opens with Taxes on "Default Tax Settings".', 'Address 1 reads "2313 Water Street".',
             'ZIP/Postal Code reads "V1Y 9S2".',
             ['Taxes now shows "ST-TP-13 HST (12%)", pre-selected from the document at the same street, city and ZIP/Postal.',
              'No "Used before in V1Y 9S2" hint shows for that tax.']],
    auto="AUTOMATION: HOLD - waiting on the PO's answer to Ship To question 37 (is a saved address on Default Tax Settings pre-filled in Edit Address)",
    why=("Plan Phase 6 ShipToTaxSelect row (review SR-10/SR-1, new to us): the pre-select happens 'in Add Address only; on Edit Address a saved \"Default "
         "Tax Settings\" is a choice and gets the hint alone'. The PRD does not limit S4-R2 to Add Address and says 'Default Tax Settings' means no Ship To "
         "tax, but 'only if no tax is picked yet' can be read either way for a saved address. All four S4-R2 cases use Add Address. Rule 144: question 37; "
         "held under Rule 58 because the PRD can be read both ways here."),
    driving_line=("PRD v33 S4-R2: \"... the most recently updated one's tax is pre-selected, only if no tax is picked yet.\" S4-R1: \"\"Default Tax Settings\" "
                  "means no Ship To tax.\" " + PLAN + " Phase 6 ShipToTaxSelect.vue: \"pre-select only when empty — in Add Address only; on Edit Address a "
                  "saved \"Default Tax Settings\" is a choice and gets the hint alone\"."))

add("TP22-N14", kind="NEW", id=None, title="A work order keeps its Ship To name after Just The Saved Address renames it",
    refs="SV-13636 (S10-R3 S10-R1), SV-13631 (S5-R2)", section="Ship To / Editing or deleting a saved address that documents use (10000180)",
    pre_l=[SIGN + "'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'.",
           'Have a customer created for this test, "ST-TP-14 Shop", with a saved Ship To address "ST-TP-14 Yard" at 1314 Richter Street, Kelowna, British Columbia V1Y 2T6.',
           'Have an Estimate work order for "ST-TP-14 Shop" created for this test whose Ship To is "ST-TP-14 Yard" (work order ST-TP-14).'],
    steps_l=['Open the customer page of "ST-TP-14 Shop".', 'Click "Edit Customer".', 'Click the "Ship To" field.', 'Click the edit icon of "ST-TP-14 Yard".',
             'Change Name to "ST-TP-14 North Yard".', 'Click "Save" in the Edit Address window.', 'Click "Just The Saved Address".',
             'Click "Save" in the Edit Customer window.', "Open work order ST-TP-14.", "Expand the Customer card.", 'Click the "Ship To" field.'],
    results=["The customer page opens.", "The Edit Customer window opens.", "The Ship To list opens.", "The Edit Address window opens.",
             'Name reads "ST-TP-14 North Yard".', 'The update question shows.',
             "The Edit Address window closes.", "The window closes.", "Work order ST-TP-14 opens.",
             'The "Ship To" field still reads "ST-TP-14 Yard" with "1314 Richter Street, Kelowna" under it: the work order keeps its own copy.',
             'The list shows the saved address as "ST-TP-14 North Yard".'],
    why=("Plan Phase 7 ShipToSelect row, fix SR-2 (new to us): 'the field names the document's own (frozen) Ship To while list rows show the live names'. "
         "Our Just The Saved Address case checks the street only, never a rename, so a field that shows the saved address's new name would pass. NEW case "
         "on the PRD (S10-R3, S5-R2)."),
    driving_line=("PRD v33 S10-R3: \"\"Just The Saved Address\" saves only the address; documents keep their copy.\" S5-R2 (the field names the Ship To). " + PLAN + " Phase 7 (SR-2)."))

add("TP22-N15", kind="NEW", id=None, title="Create Invoice at the top of the work order right after a Ship To change",
    refs="SV-13631 (S5-E3 S5-R3), SV-13635 (S9-R4), SV-13637 (S11-R10)",
    section="Ship To / Ship To on the work order and part sale Customer card (10000175)",
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".", LOC5,
           'Have a tax created for this test, "ST-TP-15 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
           'Have a customer created for this test, "ST-TP-15 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-TP-15 Yard" (2315 Water Street, Kelowna, British Columbia V1Y 9S3) with Taxes "ST-TP-15 HST".',
           'Have a work order for "ST-TP-15 Shop" created for this test with a service advisor and one line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, Complete and ready to invoice, whose Ship To reads "This customer" (work order ST-TP-15).',
           QUICK],
    steps_l=["Open work order ST-TP-15.", "Expand the Customer card.", 'Pick "ST-TP-15 Yard" in the "Ship To" field.',
             'Straight away, before the Ship To change finishes saving, click "Create Invoice" in the bar at the top of the work order.',
             "Open the Finance tab.", "Open the invoice's PDF."],
    results=['The bar at the top of the work order shows "Create Invoice".', 'The "Ship To" field reads "This customer".',
             'The field reads "ST-TP-15 Yard".',
             ["The invoice is created with the newly picked Ship To.",
              "If the Ship To change cannot be saved or the invoice cannot be created, a message says why. The page never stays as it was with no invoice and no message."],
             ['The invoice shows tax "ST-TP-15 HST" $12.00 and a total of $112.00, not the location\'s tax of $5.00.'],
             ['The Ship To box prints "ST-TP-15 Yard" and "2315 Water Street".']],
    why=("Plan Phase 10 (new): 'Every place that holds Create Invoice for a Bill To save (Invoice.vue's busy flag and both backstops, WorkOrder.vue's "
         "runCreateInvoice guard and busy flag) checks this key as well'; WorkOrder.spec.ts: 'the header button and the lines bulk bar are held until the "
         "Ship To save settles'. Our timing case uses the Finance tab's Create Invoice only; the header button is a second way in with its own guard. "
         "'Create Invoice' is the header label (ShopView useWorkOrderFinishAction.ts). NEW case following the PRD (the click is taken and waits); the plan's "
         "busy button is PO question 35; not held. The lines' bulk bar is a third way in whose label was not traced: named in the report for Build Verification."),
    driving_line=("PRD v33 S5-E3: \"If Create Invoice (or Continue in the \"Discount exceeds subtotal\" window) is clicked while a Ship To change is still "
                  "saving, the invoice waits for the save and takes the newly picked Ship To and its tax. If the change cannot be saved or the invoice "
                  "cannot be created, a message says why.\" " + PLAN + " Phase 10 (D39/D40 rows; WorkOrder.spec.ts)."))

# proposals for the readiness check
prop = {k: {"fields": {"title": v["title"], "custom_preconds": v["preconditions"], "custom_steps": v["steps"], "custom_expected": v["expected"]}}
        for k, v in D.items()}
json.dump(D, open(os.path.join(HERE, "DRAFTS-TECHPLAN-2026-12-22.json"), "w"), indent=1, ensure_ascii=False)
json.dump(prop, open(os.path.join(HERE, "authoring", "proposals.json"), "w"), indent=1, ensure_ascii=False)
cases = [{"id": k, "title": v["title"], "preconditions": v["preconditions"], "steps": v["steps"], "expected": v["expected"]} for k, v in D.items()]
json.dump(cases, open(os.path.join(HERE, "drafts-as-cases.json"), "w"), indent=1, ensure_ascii=False)
print(len(D), "drafts:", ", ".join(f"{k} {v['kind']}" for k, v in D.items()))
