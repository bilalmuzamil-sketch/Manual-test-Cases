"""Ship To, 8 Dec 2026: verdicts for all 380 live cases against PRD v24 and Chris Ward's answers 26 (a) and changed 4 (b),
the drafts that follow from them, and the differences-sheet row updates. Read-only on every system; writes only files in
answers-2026-12-08/ship-to/. Run from build/founder-mode."""
import json, re, sys, os, html
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(f"{H}/..")
sys.path.insert(0, H)
from stlib import st_library

keyof, lib = st_library()
live = json.load(open('ship-to/tms-live-2026-12-08.json'))
FOLD = {v: k for k, v in json.load(open('ship-to/tms-2026-12-07/write-result-2026-12-07.json'))['folders'].items()}
FP = "Founder Mode (September 2026) > Ship To > "
AUTO = "AUTOMATION: Not available on Build to test Yet - Last checked 12/8/2026"
SHOT = "build/founder-mode/ship-to/design-2026-12-07/shots/"
PRD = "PRD v24 (Confluence 1044676610, 2026-12-08T13:07Z, Chris Ward)"
TAXPERM = ("Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit', 'Work orders → Create & Edit', "
           "'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.")
LOC5 = "Work at a location whose own tax rate is 5%; below it is called the location's tax."
EST = ("Have an Estimate work order for \"{c}\" created for this test with one line carrying one part sold at $100.00, and no labor, "
       "fees or shop supplies, {tail} (work order {w}).")
CHANGED_CODES = ["S3-N6", "S3-EH1", "S9-R4", "S9-R5", "S9-N4", "S9-N5", "S12-R4"]
DIFF_NOTE = ("diff v23→v24 touches only S3-N6 (new), Story 3's server messages, S9-R4, S9-R5, S9-N4 and S9-N5 (new), S12-R4, "
             "section 8's \"Name already used\" row and the change log")


def E(*blocks):
    return [{"step": i + 1, "results": list(b)} for i, b in enumerate(blocks)]


def base(i):
    d = dict(lib[keyof[i]]); d["action"] = "update"; d["tms_id"] = i
    d["folder_path"] = FOLD[next(c["section_id"] for c in live if c["id"] == i)]
    return d


drafts = []

# ---------- 10005760: the credit row of an earlier invoice shows a blank Ship To (answer 4 changed to (b), S12-R4 v24)
d = base(10005760)
d.update(title="An earlier invoice's credit row on the Sales Tax report has a blank Ship To",
         preconditions=[
             "Sign in as a user whose role has 'Customers → View', 'Reports' page access, 'Invoicing & payments → View', "
             "'Invoicing & payments → Create & Edit' and 'See Financial Data'.",
             "Have a customer created for this test, \"ST-S12-11 Shop\", with a saved Ship To address \"ST-S12-11 Yard\" at 1211 Cawston "
             "Avenue, Kelowna, British Columbia V1Y 7E2.",
             "Have a work order for \"ST-S12-11 Shop\" created for this test with Ship To \"ST-S12-11 Yard\", invoiced on an earlier day "
             "than today, so its invoice date is outside a date range of today only (work order ST-S12-11).",
             "Have a credit issued today from work order ST-S12-11's invoice, so the earlier invoice has a credit applied today.",
             "Note the invoice number of work order ST-S12-11 and the day it was invoiced."],
         steps=["Open Reports → Sales Tax with a date range of today only.",
                "Change the date range so it starts on the day work order ST-S12-11 was invoiced and ends today."],
         expected=E(["A row for work order ST-S12-11's invoice number is listed: the row for the credit applied today to that earlier "
                     "invoice.",
                     "That credit row is blank under Ship To."],
                    ["Work order ST-S12-11's invoice row reads \"Kelowna, British Columbia\" under Ship To, so the invoice itself has a "
                     "Ship To.",
                     "The credit row for the same invoice number is still blank under Ship To."]),
         automation=AUTO, refs="SV-13638, SV-13854, SV-11116 (S12-R4)", basis=["S12-R4", "PO-A4b"], held=False, hold_reason="")
d["parts"] = {"title": "CHANGED (credit row with a blank Ship To, was: no credit row)",
              "preconditions": "CHANGED (invoiced on an earlier day; credit issued today; note the invoice number and day)",
              "steps": "CHANGED (Finance-tab step removed; date range today only, then widened)",
              "expected": "CHANGED (credit row listed, blank Ship To; invoice row reads Kelowna, British Columbia)",
              "automation": "CHANGED (Last checked 12/8/2026)", "refs": "CHANGED (SV-11116 added, as named in answer 4 (b))",
              "pictures": "CONFIRMED (the two Sales Tax report pictures: the column, unchanged)", "folder": "CONFIRMED",
              "held": "CONFIRMED (not held)", "run": "version update in run 70"}
d["reason"] = (f"{PRD} S12-R4: \"The list keeps its rows as today: invoice rows, and the row for an earlier invoice with a credit applied "
               "or reversed in the period. That credit row shows a blank Ship To.\" Answer 4 changed to (b) on 8 Dec (replaces (c)). The "
               "case expected no credit row (invoice rows only); it now checks the credit row of an earlier invoice and its blank Ship To.")
drafts.append(d)

# ---------- NEW ST-S12-13: a credit reversed in the period
drafts.append(dict(
    key="ST-S12-13", action="create", tms_id=None, folder_path=FP + "Work Order Log and Sales Tax report",
    title="A credit reversed today on an earlier invoice shows a blank Ship To row",
    preconditions=[
        "Sign in as a user whose role has 'Customers → View', 'Reports' page access, 'Invoicing & payments → View', "
        "'Invoicing & payments → Create & Edit' and 'See Financial Data'.",
        "Have a customer created for this test, \"ST-S12-13 Shop\", with a saved Ship To address \"ST-S12-13 Yard\" at 1213 Cawston "
        "Avenue, Kelowna, British Columbia V1Y 7E4.",
        "Have a work order for \"ST-S12-13 Shop\" created for this test with Ship To \"ST-S12-13 Yard\", invoiced on an earlier day than "
        "today, with a credit issued from its invoice on an earlier day than today (work order ST-S12-13).",
        "Have that credit reversed today, so the earlier invoice has a credit reversed today.",
        "Note the invoice number of work order ST-S12-13 and the day it was invoiced."],
    steps=["Open Reports → Sales Tax with a date range of today only.",
           "Change the date range so it starts on the day work order ST-S12-13 was invoiced and ends today."],
    expected=E(["A row for work order ST-S12-13's invoice number is listed: the row for the credit reversed today on that earlier "
                "invoice.",
                "That credit row is blank under Ship To."],
               ["Work order ST-S12-13's invoice row reads \"Kelowna, British Columbia\" under Ship To, so the invoice itself has a Ship To.",
                "The credit rows for the same invoice number are blank under Ship To."]),
    automation=AUTO, refs="SV-13638, SV-11116 (S12-R4)", pictures=[SHOT + "st-p09-report-sales-tax-2-after.png"], held=False,
    hold_reason="", basis=["S12-R4", "PO-A4b"], no_manual=False,
    reason=f"{PRD} S12-R4: \"...the row for an earlier invoice with a credit applied or reversed in the period. That credit row shows a "
           "blank Ship To.\" No case covered a credit reversed in the period (10005760 covers a credit applied)."))

# ---------- 10005907: released (answer 26 (a), S9-N4)
d = base(10005907)
d.update(automation=AUTO, held=False, hold_reason="", refs="SV-13635 (S9-N4 S9-R5 S9-N3)", basis=["S9-N4", "S9-R5", "S9-N3", "PO-A26"])
d["parts"] = {"title": "CONFIRMED", "preconditions": "CONFIRMED (the customer's PST stays the document's tax, so the tax does not change)",
              "steps": "CONFIRMED", "expected": "CONFIRMED (no tax toast; the tax stays PST $7.00, total $107.00, as the control)",
              "automation": "CHANGED (HOLD on question 26 → Last checked 12/8/2026)", "refs": "CHANGED (S9-N4 replaces S9-R4)",
              "pictures": "CONFIRMED (none)", "folder": "CONFIRMED", "held": "CHANGED (released, question 26 answered)",
              "run": "add to run 70"}
d["reason"] = (f"Answer 26 (a), 8 Dec: \"No toast when the tax stays the same.\" {PRD} S9-N4: \"A Ship To change that leaves the document's "
               "tax the same shows no toast.\" The case already expected exactly that; it is released and refers to S9-N4.")
drafts.append(d)

# ---------- 10005596 (not runnable): the server's messages gain "Name already used"
d = base(10005596)
d["folder_path"] = FP + "Not runnable by a manual tester"
d["steps"] = d["steps"] + ["Send a second address of the same customer with the Name of a saved one and a different street."]
d["expected"] = d["expected"] + [{"step": len(d["steps"]), "results": ["Refused with \"Name already used\"."]}]
d["refs"] = "SV-13629 (S3-EH1 S3-N6)"; d["basis"] = ["S3-EH1", "S3-N6", "Server"]
d["parts"] = {"title": "CONFIRMED", "preconditions": "CONFIRMED", "steps": "CHANGED (step 7 added: a saved address's Name)",
              "expected": "CHANGED (step 7: \"Name already used\")", "automation": "CONFIRMED (HOLD, not runnable by hand)",
              "refs": "CHANGED (S3-N6 added)", "pictures": "CONFIRMED (none)", "folder": "CONFIRMED (Not runnable by a manual tester)",
              "held": "CONFIRMED (held: the screen never sends this)", "run": "stays out of run 70"}
d["reason"] = (f"{PRD} Story 3 Error Handling now ends: \"...\\\"Already saved as [name]\\\" and \\\"Name already used\\\"; the message shows "
               "in the window in red and the window stays open.\" The case lists the server's refusals one per step, so it gains the new one.")
drafts.append(d)

# ---------- pre-existing first-step fix on four tax-toast cases (flagged 7 Dec; only the first step changes)
PRE_FIX = {10005701: "ST-S9-1", 10005704: "ST-S9-4", 10005705: "ST-S9-5", 10005709: "ST-S9-9"}
for i, w in PRE_FIX.items():
    d = base(i)
    d["steps"] = [f"Open work order {w}."] + d["steps"]
    d["expected"] = [{"step": 1, "results": [f"Work order {w} opens."]}] + [
        {"step": b["step"] + 1, "results": b["results"]} for b in d["expected"]]
    d["automation"] = AUTO
    if i == 10005704:  # an exempt customer: the tax stays at none, so no toast (S9-N2 and now S9-N4)
        d["expected"][3]["results"] = ["The field reads \"ST-S9-4 Yard\".", "No \"Tax changed\" toast shows."]
        d["refs"] = "SV-13635 (S9-N2 S9-R3 S9-N4)"; d["basis"] = ["S9-N2", "S9-R3", "S9-N4"]
    d["pre_existing_only"] = True
    d["parts"] = {"title": "CONFIRMED", "preconditions": "CONFIRMED",
                  "steps": "CHANGED (step 1 \"Open work order\" added; the case began on the Finance tab of a work order never opened)",
                  "expected": "CHANGED (step 1 result added, the rest renumbered" + (
                      "; step 4 split into two bullets" if i == 10005704 else "") + "; toast results unchanged)",
                  "automation": "CHANGED (Last checked 12/8/2026)",
                  "refs": "CHANGED (S9-N4 added)" if i == 10005704 else "CONFIRMED",
                  "pictures": "CONFIRMED", "folder": "CONFIRMED", "held": "CONFIRMED (not held)", "run": "version update in run 70"}
    tax_moves = {10005701: "5% → 12%", 10005705: "7% → 12%", 10005709: "5% → 12%", 10005704: "none → none (exempt)"}[i]
    d["reason"] = (f"Against {PRD}: S9-R4 now shows the toast only when the document's tax changes; here the tax goes {tax_moves}, so the "
                   "expected toast result stands" + (" (no toast, now also S9-N4)" if i == 10005704 else "") +
                   ". The only change is the pre-existing first step flagged on 7 Dec (the case opened the Finance tab before opening "
                   "the work order). Apply only if the QA lead includes it in this named set.")
    drafts.append(d)

# ---------- NEW tax-toast cases: S9-N4 (taxed pick, This customer pick) and S9-N5 (Change Customer)
drafts.append(dict(
    key="ST-S9-17", action="create", tms_id=None, folder_path=FP + "Ship To and the document's tax",
    title="Picking a Ship To with the document's own tax shows no tax toast",
    preconditions=[TAXPERM, LOC5,
                   "Have a tax created for this test, \"ST-S9-17 PST\" at 7%.",
                   "Have a customer created for this test, \"ST-S9-17 Shop\", with Taxes \"ST-S9-17 PST\" and a saved Ship To address "
                   "\"ST-S9-17 Yard\" (917 Gordon Drive, Kelowna, British Columbia V1Y 9H7) with Taxes \"ST-S9-17 PST\", the same tax as "
                   "the customer's.",
                   EST.format(c="ST-S9-17 Shop", tail="whose Ship To reads \"This customer\"", w="ST-S9-17")],
    steps=["Open work order ST-S9-17.", "Expand the Customer card.", "Pick \"ST-S9-17 Yard\" in the \"Ship To\" field.",
           "Open the Finance tab."],
    expected=E(["Work order ST-S9-17 opens."],
               ["The Customer card's expanded section shows.", "The \"Ship To\" field reads \"This customer\"."],
               ["The field reads \"ST-S9-17 Yard\".",
                "No tax toast shows: neither \"Tax changed to …\" nor \"Tax changed back to your usual tax.\""],
               ["The tax is still \"ST-S9-17 PST\": $7.00 on $100.00, total $107.00, so the document's tax stayed the same."]),
    automation=AUTO, refs="SV-13635 (S9-N4 S9-R4 S9-R1)", pictures=[], held=False, hold_reason="",
    basis=["S9-N4", "S9-R4", "S9-R1", "PO-A26"], no_manual=False,
    reason=f"{PRD} S9-N4: \"A Ship To change that leaves the document's tax the same shows no toast.\" and S9-R4 \"...and the document's "
           "tax changes\". No case picked a Ship To whose own tax equals the document's tax (10005907 covers a Ship To with no tax)."))

drafts.append(dict(
    key="ST-S9-18", action="create", tms_id=None, folder_path=FP + "Ship To and the document's tax",
    title="Going back to This customer from a Ship To with no tax shows no toast",
    preconditions=[TAXPERM, LOC5,
                   "Have a tax created for this test, \"ST-S9-18 PST\" at 7%.",
                   "Have a customer created for this test, \"ST-S9-18 Shop\", with Taxes \"ST-S9-18 PST\" and a saved Ship To address "
                   "\"ST-S9-18 Plain Yard\" (918 Gordon Drive, Kelowna, British Columbia V1Y 9H8) with Taxes \"Default Tax Settings\".",
                   EST.format(c="ST-S9-18 Shop", tail="whose Ship To is \"ST-S9-18 Plain Yard\" (tax \"ST-S9-18 PST\", $7.00)",
                              w="ST-S9-18")],
    steps=["Open work order ST-S9-18.", "Expand the Customer card.",
           "Pick the \"ST-S9-18 Shop\" row (\"This customer\") in the \"Ship To\" field.", "Open the Finance tab."],
    expected=E(["Work order ST-S9-18 opens."],
               ["The Customer card's expanded section shows.", "The \"Ship To\" field reads \"ST-S9-18 Plain Yard\"."],
               ["The field reads \"This customer\".",
                "No tax toast shows: neither \"Tax changed back to your usual tax.\" nor \"Tax changed to …\""],
               ["The tax is still the customer's \"ST-S9-18 PST\": $7.00 on $100.00, total $107.00, so the document's tax stayed the "
                "same."]),
    automation=AUTO, refs="SV-13635 (S9-N4 S9-R5 S9-R6)", pictures=[], held=False, hold_reason="",
    basis=["S9-N4", "S9-R5", "S9-R6", "PO-A26"], no_manual=False,
    reason=f"{PRD} S9-R5: \"When the tax falls back (picking \\\"This customer\\\" or a Ship To with no tax of its own) and the document's tax "
           "changes, the toast reads...\" and S9-N4. No case picked \"This customer\" where the tax stays the same."))

drafts.append(dict(
    key="ST-S9-19", action="create", tms_id=None, folder_path=FP + "Ship To and the document's tax",
    title="Change Customer shows no tax toast even when the tax changes",
    preconditions=[
        "Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', "
        "'Invoicing & payments → Create & Edit', 'See Financial Data' and 'View History Logs'.",
        LOC5,
        "Have two taxes created for this test: \"ST-S9-19 HST\" at 12% and \"ST-S9-19 PST\" at 7%.",
        "Have two customers created for this test, both with Taxes on \"Default Tax Settings\": \"ST-S9-19 Old\", with a saved Ship To "
        "address \"ST-S9-19 Old Yard\" (819 Harvey Avenue, Kelowna, British Columbia V1Y 7C9) with Taxes \"ST-S9-19 HST\", and "
        "\"ST-S9-19 New\", with a saved Ship To address \"ST-S9-19 New Yard\" (919 Harvey Avenue, Kelowna, British Columbia V1Y 7D9) with "
        "Taxes \"ST-S9-19 PST\", set as its default Ship To.",
        EST.format(c="ST-S9-19 Old", tail="whose Ship To is \"ST-S9-19 Old Yard\" (tax $12.00)", w="ST-S9-19")],
    steps=["Open work order ST-S9-19.", "Expand the Customer card.",
           "Click \"Change Customer\" (the two arrows at the top right of the Customer card).", "Pick \"ST-S9-19 New\".",
           "Confirm the change.", "Open the Finance tab.", "Open the Work Order Log from the work order's menu."],
    expected=E(["Work order ST-S9-19 opens."],
               ["The \"Ship To\" field reads \"ST-S9-19 Old Yard\"."],
               ["The customer picker opens."],
               ["\"ST-S9-19 New\" is picked."],
               ["The customer reads \"ST-S9-19 New\" and the \"Ship To\" field reads \"ST-S9-19 New Yard\".",
                "No tax toast shows: neither \"Tax changed to …\" nor \"Tax changed back to your usual tax.\""],
               ["The tax is now \"ST-S9-19 PST\": $7.00 on $100.00, total $107.00, so the tax did change (it was $12.00)."],
               ["A \"Ship To changed\" entry reads \"ST-S9-19 Old Yard · 819 Harvey Avenue · Kelowna, British Columbia V1Y 7C9 → "
                "ST-S9-19 New Yard · 919 Harvey Avenue · Kelowna, British Columbia V1Y 7D9\".",
                "A tax change entry shows the tax moving from \"ST-S9-19 HST\" (12%) to \"ST-S9-19 PST\" (7%)."]),
    automation=AUTO, refs="SV-13635, SV-13634, SV-13638 (S9-N5 S8-R4 S8-R3 S12-R3)", pictures=[], held=False, hold_reason="",
    basis=["S9-N5", "S8-R4", "S8-R3", "S12-R3", "PO-A26"], no_manual=False,
    reason=f"{PRD} S9-N5: \"Change Customer resetting the Ship To (S8-R4) shows no toast, even when the tax changes; the Work Order Log "
           "records it (S12-R3).\" No live case expects a toast on Change Customer (10005692, 10005693, 10005695, 10005699, 10005752, "
           "10005842 checked), and none checked that no toast shows, so this is new."))

# ---------- NEW S3-N6 cases: "Name already used"
CUST_PERM = "Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'."
drafts.append(dict(
    key="ST-S3-38", action="create", tms_id=None, folder_path=FP + "Add Address and Edit Address window",
    title="A new saved address with a Name the customer already uses is refused",
    preconditions=[CUST_PERM,
                   "Have a customer created for this test, \"ST-S3-38 Shop\", in Canada, with a saved Ship To address \"ST-S3-38 Yard\" "
                   "at 338 Bernard Avenue, Kelowna, British Columbia V1Y 6N8.",
                   "Have an Estimate work order for \"ST-S3-38 Shop\" created for this test (work order ST-S3-38)."],
    steps=["Open work order ST-S3-38.", "Expand the Customer card.", "Click the \"Ship To\" field.", "Click \"Add Address\".",
           "Type \"st-s3-38  YARD\" in Name, with two spaces after \"st-s3-38\".", "Type \"4338 Lakeshore Road\" in Address 1.",
           "Type \"Kelowna\" in City.", "Type \"V1W 1X4\" in ZIP/Postal Code.", "Pick \"British Columbia\" in State/Province.",
           "Click \"Save\".", "Change Name to \"ST-S3-38 Lake Yard\".", "Click \"Save\"."],
    expected=E(["Work order ST-S3-38 opens."], ["The Customer card's expanded section shows."],
               ["The Ship To list opens with \"ST-S3-38 Yard\" listed."],
               ["The Add Address window opens with \"Save to this customer's Ship To addresses\" ticked."],
               ["Name shows \"st-s3-38  YARD\"."], ["Address 1 shows \"4338 Lakeshore Road\"."], ["City shows \"Kelowna\"."],
               ["ZIP/Postal Code shows \"V1W 1X4\"."], ["State/Province shows \"British Columbia\"."],
               ["\"Name already used\" shows under Name: capitals and extra spaces are ignored, so the Name matches \"ST-S3-38 Yard\".",
                "The window stays open."],
               ["Name shows \"ST-S3-38 Lake Yard\"."],
               ["The window closes and the \"Ship To\" field reads \"ST-S3-38 Lake Yard\" with \"4338 Lakeshore Road, Kelowna\" under it."]),
    automation=AUTO, refs="SV-13629, SV-13631 (S3-N6 S3-N4 S5-R5)", pictures=[], held=False, hold_reason="",
    basis=["S3-N6", "S3-N4", "S5-R5", "S5-R9", "Field-name"], no_manual=False,
    reason=f"{PRD} S3-N6 (new): \"A Name that another saved address of this customer already has shows \\\"Name already used\\\" under Name "
           "and is not saved. Matching ignores capitals and extra spaces (S3-N4).\" No case covered it."))

drafts.append(dict(
    key="ST-S3-39", action="create", tms_id=None, folder_path=FP + "Add Address and Edit Address window",
    title="Renaming a saved address to another saved address's Name is refused",
    preconditions=[CUST_PERM,
                   "Have a customer created for this test, \"ST-S3-39 Shop\", in Canada, with two saved Ship To addresses: \"ST-S3-39 North "
                   "Yard\" at 339 Bernard Avenue, Kelowna, British Columbia V1Y 6N9, and \"ST-S3-39 South Yard\" at 4339 Lakeshore Road, "
                   "Kelowna, British Columbia V1W 1X5.",
                   "Have an Estimate work order for \"ST-S3-39 Shop\" created for this test whose Ship To reads \"This customer\", so no "
                   "open work order uses either address and an edit saves without asking (work order ST-S3-39)."],
    steps=["Open work order ST-S3-39.", "Expand the Customer card.", "Click the \"Ship To\" field.",
           "Click the edit icon of \"ST-S3-39 South Yard\".", "Change Name to \"ST-S3-39 North Yard\".", "Click \"Save\".",
           "Change Name to \"ST-S3-39 South Lot\".", "Click \"Save\".", "Click the \"Ship To\" field."],
    expected=E(["Work order ST-S3-39 opens."], ["The Customer card's expanded section shows."],
               ["The Ship To list shows \"ST-S3-39 North Yard\" and \"ST-S3-39 South Yard\", each with an edit icon."],
               ["The Edit Address window opens with Name \"ST-S3-39 South Yard\"."],
               ["Name shows \"ST-S3-39 North Yard\"."],
               ["\"Name already used\" shows under Name.", "The window stays open."],
               ["Name shows \"ST-S3-39 South Lot\"."],
               ["The window closes."],
               ["The Ship To list shows \"ST-S3-39 North Yard\" and \"ST-S3-39 South Lot\", and \"ST-S3-39 North Yard\" is listed once."]),
    automation=AUTO, refs="SV-13629, SV-13631 (S3-N6 S5-R8 S5-R9 S10-N3)", pictures=[], held=False, hold_reason="",
    basis=["S3-N6", "S5-R8", "S5-R9", "S10-N3"], no_manual=False,
    reason=f"{PRD} S3-N6 (new), in Edit Address: another saved address's Name is refused. No case covered a rename."))

drafts.append(dict(
    key="ST-S6-30", action="create", tms_id=None, folder_path=FP + "The Ship To list and copying another customer's address",
    title="A copied address whose Name this customer already uses is refused",
    preconditions=[CUST_PERM,
                   "Have a customer created for this test, \"ST-S6-30 Shop\", in Canada, with a saved Ship To address \"ST-S6-30 Grain "
                   "Yard\" at 630 Ellis Street, Kelowna, British Columbia V1Y 1Z3.",
                   "Have another customer created for this test, \"ST-S6-30 Dravelle Farms\", with a saved Ship To address with the same "
                   "Name, \"ST-S6-30 Grain Yard\", at 730 Pandosy Street, Kelowna, British Columbia V1Y 2K3.",
                   "Have an Estimate work order for \"ST-S6-30 Shop\" created for this test (work order ST-S6-30)."],
    steps=["Open work order ST-S6-30.", "Expand the Customer card.", "Click the \"Ship To\" field.", "Click \"Add Address\".",
           "Type \"ST-S6-30 Drav\" in Name and wait a moment.",
           "Click the suggestion \"ST-S6-30 Dravelle Farms · ST-S6-30 Grain Yard\".", "Click \"Save\".",
           "Change Name to \"ST-S6-30 Pandosy Yard\".", "Click \"Save\"."],
    expected=E(["Work order ST-S6-30 opens."], ["The Customer card's expanded section shows."], ["The Ship To list opens."],
               ["The Add Address window opens with \"Save to this customer's Ship To addresses\" ticked."],
               ["\"ST-S6-30 Dravelle Farms · ST-S6-30 Grain Yard\" is suggested under \"From other customers\"."],
               ["Name reads \"ST-S6-30 Grain Yard\" and Address 1 reads \"730 Pandosy Street\"."],
               ["\"Name already used\" shows under Name: this customer already has \"ST-S6-30 Grain Yard\".",
                "The window stays open."],
               ["Name shows \"ST-S6-30 Pandosy Yard\"."],
               ["The window closes and the \"Ship To\" field reads \"ST-S6-30 Pandosy Yard\" with \"730 Pandosy Street, Kelowna\" under "
                "it."]),
    automation=AUTO, refs="SV-13632, SV-13629 (S6-R9 S6-R10 S3-N6)", pictures=[], held=False, hold_reason="",
    basis=["S6-R9", "S6-R10", "S3-N6"], no_manual=False,
    reason=f"{PRD} S3-N6 (new) with S6-R9 (\"Name becomes ... the saved address's name\") and S6-R10 (\"Save follows the window's own "
           "rules\"): a copy brings the other customer's Name, which this customer may already use."))

# ---------- verdicts for all 380
CONF = {
    10005647: "Copy brings HST 12% where the tax was the location's 5%: the document's tax changes, so S9-R4 (v24) still gives the toast.",
    10005702: "One-off with 12% where the tax was 5%: the tax changes, so the toast stands under v24 S9-R4.",
    10005703: "Manual tax stays 5%: the tax does not change, so no toast, as the case expects and v24 S9-N4 now also says.",
    10005706: "Expects no toast check (moved to 10005907 on 7 Dec); the tax stays the customer's PST, consistent with v24 S9-N4.",
    10005707: "12% → location's 5%: the tax changes, so v24 S9-R5 still gives \"Tax changed back to your usual tax.\"",
    10005708: "12% → no tax: the tax changes, so v24 S9-R5 still gives the usual-tax toast.",
    10005711: "5% → 12%: the tax changes, so the v24 S9-R4 toast stands.",
    10005712: "5% → 12%: the tax changes, so the v24 S9-R4 toast stands.",
    10005713: "12% → location's 5%: the tax changes; v24 S9-R5 toast stands.",
    10005892: "12% → customer's 7%: the tax changes; v24 S9-R5 toast stands.",
    10005906: "12% → organization's default 5%: the tax changes; v24 S9-R5 toast stands.",
    10005751: "12% → location's 5%: the tax changes; v24 S9-R5 toast and the log entries stand.",
    10005840: "HST BC 12% → GST 5% (the Calgary Yard's own tax): the tax changes; v24 S9-R4 toast stands.",
    10005846: "HST BC 12% → the location's GST 5%: the tax changes; v24 S9-R5 toast stands.",
    10005847: "Manual tax stays: no toast, as v24 S9-N1 and S9-N4 say.",
    10005692: "Change Customer case; expects no toast, so v24 S9-N5 does not change it (new ST-S9-19 checks that no toast shows).",
    10005693: "Change Customer case; expects no toast; S9-N5 does not change it.",
    10005695: "Change Customer case; expects no toast; S9-N5 does not change it.",
    10005699: "Invoiced Change Customer; no toast expected; unchanged.",
    10005752: "Change Customer log entries (S12-R3); expects no toast; S9-N5 agrees (\"the Work Order Log records it\").",
    10005842: "Design: Change Customer reset and log; expects no toast; S9-N5 agrees.",
    10005671: "Change Customer moves the asset; no toast expected; unchanged.",
    10005755: "Invoice rows only in its data (no credit); the invoice-row part of S12-R4 is unchanged in v24.",
    10005756: "Invoice row, US state spelled out; unchanged in v24 S12-R4.",
    10005757: "Sort by Ship To on invoice rows; unchanged.",
    10005758: "Export column on an invoice row; unchanged.",
    10005868: "Design: column after Customer on invoice rows; no credit in its data; unchanged.",
    10005875: "Design: long city on an invoice row; unchanged.",
    10005789: "Release day: blank on every invoice (PRD Release day unchanged); held as before.",
    10005582: "Duplicate street/city/ZIP with a different Name (\"ST-S3-18 Copy\"), so S3-N6 does not fire; unchanged.",
    10005883: "Held duplicate with a different Name (\"ST-S3-33 Copy\"); S3-N6 does not fire; unchanged.",
    10005821: "Design: duplicate address with a different Name; S3-N6 does not fire; unchanged.",
    10005618: "One-off matching a saved address, different Name; S5-R10 unchanged.",
}
dmap = {d["tms_id"]: d for d in drafts if d.get("tms_id")}
verdicts = []
for c in live:
    i = c["id"]; k = keyof[i]; L = lib[k]
    v = {"tms_id": i, "key": k, "title": c["title"], "folder": FOLD[c["section_id"]].split(" > ")[-1]}
    if i in dmap:
        x = dmap[i]
        v.update(verdict="CHANGE", reason=x["reason"], parts=x["parts"])
        if x.get("pre_existing_only"): v["pre_existing_only"] = True
        if x["title"] != c["title"]: v["new_title"] = x["title"]
    elif i in CONF:
        v.update(verdict="CONFIRMED", reason=CONF[i] + f" ({PRD}; {DIFF_NOTE}.)")
    else:
        codes = sorted(set(re.findall(r"S\d{1,2}-[A-Z]{1,2}\d+[a-z]?", (c["refs"] or "") + " " + " ".join(L.get("basis") or []))))
        hit = [x for x in codes if x in CHANGED_CODES]
        if hit: sys.exit(f"unreviewed case on a changed code: {i} {hit}")
        v.update(verdict="CONFIRMED", reason=f"Rests on {', '.join(codes) or 'its design board and refs'}; none changed in PRD v24 ({DIFF_NOTE}) "
                                            "and no 8 Dec answer (26, changed 4) touches it.")
    verdicts.append(v)

new = [d for d in drafts if d["action"] == "create"]
for d in new:
    verdicts.append({"tms_id": None, "key": d["key"], "title": d["title"], "folder": d["folder_path"].split(" > ")[-1], "verdict": "NEW",
                     "reason": d["reason"]})
from collections import Counter
summ = Counter(v["verdict"] for v in verdicts)
out = {
    "prd": "Confluence 1044676610 v24 (2026-12-08T13:07:31Z, Chris Ward, 'Dipesh tech plan questions: credit rows, toasts, same name')",
    "answers": "Chris Ward 8 Dec: 26 (a) and 4 changed to (b) (read from po-answers-CHRIS-2026-12-07.md, 8 Dec section)",
    "summary": dict(summ), "live_cases_checked": len(live), "retire": 0,
    "change_pre_existing_only": [i for i in PRE_FIX],
    "cases": verdicts,
    "notes": [
        "Live text equals our latest drafts: 380/380 joined by key, titles equal, every case created and last updated by us (user 4), "
        "last edit 2026-12-07T18:59Z, so nothing foreign to keep (Rule 143 does not apply).",
        "10005701, 10005704, 10005705, 10005709 (marked pre_existing_only): v24 needs no change to their results; the drafts only add the "
        "missing first step \"Open work order …\" flagged on 7 Dec. Drop them if the QA lead keeps the named set to v24 changes.",
        "Run 70 after a write: add 10005907 (released) and new ST-S12-13, ST-S9-17, ST-S9-18, ST-S9-19, ST-S3-38, ST-S3-39, ST-S6-30; "
        "update the version of 10005760 (and of the four pre_existing_only cases if applied). 10005596 stays out (not runnable).",
        "S3-N6 for an address held in New Customer, Edit Customer or the asset window, and for a one-off address, is unclear: QUESTIONS.md "
        "question 1. The three new S3-N6 cases use the work order Customer card, where a ticked address and an edit save at once.",
        "Design not re-driven in this pass: whether the design canvas shows \"Name already used\" or the v24 toast rules was not checked "
        "(Rule 130 check for the coordinator).",
        "Folder currency note (Rule 140): re-stamp 12/08/2026 after the write.",
    ],
}
json.dump(out, open(f"{OUT}/CASE-VERDICTS.json", "w"), indent=1, ensure_ascii=False)
for d in drafts:
    d.pop("reason", None)
json.dump(drafts, open(f"{OUT}/DRAFTS.json", "w"), indent=1, ensure_ascii=False)
print(dict(summ), "drafts", len(drafts))
