from lib import *

# ---------------- Story 1: New Customer and Edit Customer ----------------
S = 1
P_CUST = signin(CV, CCE)

C("ST-S1-01", S, "New Customer shows Ship To after Bill Invoices To with no help line",
  [P_CUST],
  [("Open Customers.", ["The customer list opens."]),
   ("Click \"New Customer\".", [
       "The New Customer window opens.",
       "A \"Ship To\" field sits right after \"Bill Invoices To\" and before \"Sales Representative\".",
       "The \"Ship To\" field reads \"This customer\".",
       "No help line shows under the \"Ship To\" field."])],
  R(S, "S1-R1", "S1-N3"), basis=["S1-R1", "S1-N3", "REL-2"])

C("ST-S1-02", S, "Edit Customer shows the Ship To field with its help line",
  [P_CUST, "Have a customer created for this test, \"ST-S1-2 Shop\", with no saved Ship To addresses."],
  [("Open the customer page of \"ST-S1-2 Shop\".", ["The customer page of \"ST-S1-2 Shop\" opens."]),
   ("Click \"Edit Customer\".", [
       "The Edit Customer window opens.",
       "A \"Ship To\" field sits right after \"Bill Invoices To\" and before \"Sales Representative\", reading \"This customer\".",
       "Under the field the help line reads \"New work orders and part sales ship to this address. Existing ones don't change.\""])],
  R(S, "S1-R1", "S1-R2"), basis=["S1-R1", "S1-R2"])

C("ST-S1-03", S, "The Ship To list in Edit Customer shows saved addresses and Add Address",
  [signin(CV, CCE, WCE),
   "Have a customer created for this test, \"ST-S1-3 Shop\", in Canada.",
   "Have a tax created for this test in Settings → Taxes, \"ST-S1-3 HST\" at 12%.",
   "\"ST-S1-3 Shop\" has two saved Ship To addresses: \"ST-S1-3 Lake Yard\" at 103 Orchard Road, Kelowna, British Columbia V1Y 1A3 with Taxes \"ST-S1-3 HST (12%)\", and \"ST-S1-3 River Yard\" at 203 Orchard Road, Vernon, British Columbia V1T 1A3 with Taxes \"ST-S1-3 HST (12%)\".",
   "\"ST-S1-3 River Yard\" is the customer's default Ship To."],
  [("Open the customer page of \"ST-S1-3 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Ship To field reads \"ST-S1-3 River Yard\"."]),
   ("Click the \"Ship To\" field.", [
       "The first row is \"ST-S1-3 Shop\" with \"This customer\" under it.",
       "Then \"ST-S1-3 Lake Yard\" with \"Kelowna, BC · ST-S1-3 HST (12%)\" under it, and \"ST-S1-3 River Yard\" with \"Vernon, BC · ST-S1-3 HST (12%)\" under it.",
       "\"ST-S1-3 River Yard\" has a check mark. No other row has one.",
       "Each saved address row has an edit icon.",
       "A divider, then \"Add Address\" is the last row."])],
  R(S, "S1-R3", "S6-R1", "S6-R2", "S6-R3", "S5-R8", extra="SV-13632"), basis=["S1-R3", "S6-R1", "S6-R2", "S6-R3"])

C("ST-S1-04", S, "Picking a saved address in Edit Customer and saving makes it the default",
  [P_CUST,
   "Have a customer created for this test, \"ST-S1-4 Shop\", with one saved Ship To address, \"ST-S1-4 Yard\" at 104 Orchard Road, Kelowna, British Columbia V1Y 1A4, and no default Ship To."],
  [("Open the customer page of \"ST-S1-4 Shop\".", ["The customer page opens. The left card shows no \"Ship To\" line."]),
   ("Click \"Edit Customer\".", ["The Ship To field reads \"This customer\"."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Pick \"ST-S1-4 Yard\".", ["The field reads \"ST-S1-4 Yard\"."]),
   ("Click \"Save\".", [
       "The window closes.",
       "The customer page's left card shows a \"Ship To\" line with \"ST-S1-4 Yard\" and its address."])],
  R(S, "S1-R4", "S2-R1", extra="SV-13628"), basis=["S1-R4", "S2-R1"])

C("ST-S1-05", S, "Picking This customer in Edit Customer and saving clears the default",
  [P_CUST,
   "Have a customer created for this test, \"ST-S1-5 Shop\", with a saved Ship To address \"ST-S1-5 Yard\" at 105 Orchard Road, Kelowna, British Columbia V1Y 1A5, set as its default Ship To."],
  [("Open the customer page of \"ST-S1-5 Shop\".", ["The left card shows a \"Ship To\" line with \"ST-S1-5 Yard\"."]),
   ("Click \"Edit Customer\".", ["The Ship To field reads \"ST-S1-5 Yard\"."]),
   ("Click the \"Ship To\" field.", ["The list opens with \"ST-S1-5 Shop\" (\"This customer\") first."]),
   ("Pick the \"ST-S1-5 Shop\" row.", ["The field reads \"This customer\"."]),
   ("Click \"Save\".", [
       "The window closes.",
       "The left card shows no \"Ship To\" line."]),
   ("Click \"Edit Customer\".", ["The Ship To field reads \"This customer\".", "\"ST-S1-5 Yard\" is still in the Ship To list, without a check mark."])],
  R(S, "S1-R4", "S2-N1", extra="SV-13628"), basis=["S1-R4", "S2-N1"])

C("ST-S1-06", S, "A new default changes only work orders created afterwards",
  [signin(CV, CCE, WCE),
   "Have a customer created for this test, \"ST-S1-6 Shop\", with a saved Ship To address \"ST-S1-6 Yard\" at 106 Orchard Road, Kelowna, British Columbia V1Y 1A6, and no default Ship To.",
   "Have an Estimate work order for \"ST-S1-6 Shop\" created for this test whose Ship To reads \"This customer\" (work order ST-S1-6-1)."],
  [("Open the customer page of \"ST-S1-6 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("In the \"Ship To\" field, pick \"ST-S1-6 Yard\".", ["The field reads \"ST-S1-6 Yard\"."]),
   ("Click \"Save\".", ["The window closes."]),
   ("Open work order ST-S1-6-1 and expand its Customer card.", ["The \"Ship To\" field still reads \"This customer\"."]),
   ("Create a new work order for \"ST-S1-6 Shop\" (work order ST-S1-6-2).", ["Work order ST-S1-6-2 opens."]),
   ("Expand its Customer card.", ["The \"Ship To\" field reads \"ST-S1-6 Yard\", with \"106 Orchard Road, Kelowna\" under it."])],
  R(S, "S1-R5", "S8-R2", "S8-N1", extra="SV-13634"), basis=["S1-R5", "S8-R2", "S8-N1"])

C("ST-S1-07", S, "An address added in Edit Customer is lost when the window is cancelled",
  [P_CUST, "Have a customer created for this test, \"ST-S1-7 Shop\", in Canada, with no saved Ship To addresses."],
  [("Open the customer page of \"ST-S1-7 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The list shows only \"ST-S1-7 Shop\" (\"This customer\") and \"Add Address\"."]),
   ("Click \"Add Address\".", ["The \"Add Address\" window opens."]),
   ("Fill in Name \"ST-S1-7 Yard\", Address 1 \"107 Orchard Road\", City \"Kelowna\", ZIP/Postal Code \"V1Y 1A7\" and State/Province \"British Columbia\".", ["The fields show what was typed."]),
   ("Click \"Save\" in the Add Address window.", ["The Add Address window closes.", "\"ST-S1-7 Yard\" is listed in the Ship To list."]),
   ("Click \"Cancel\" in the Edit Customer window.", ["A confirmation asks \"Are you sure you want to close this dialog?\"."]),
   ("Confirm closing.", ["The Edit Customer window closes."]),
   ("Click \"Edit Customer\" again.", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The list shows only \"ST-S1-7 Shop\" (\"This customer\") and \"Add Address\": \"ST-S1-7 Yard\" was not saved."])],
  R(S, "S1-R6", "S1-R7", "S1-R11"), basis=["S1-R6", "S1-R7", "S1-R11"])

C("ST-S1-08", S, "An address added in Edit Customer is saved with Save, not as the default",
  [P_CUST, "Have a customer created for this test, \"ST-S1-8 Shop\", in Canada, with no saved Ship To addresses."],
  [("Open the customer page of \"ST-S1-8 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The \"Add Address\" window opens."]),
   ("Fill in Name \"ST-S1-8 Yard\", Address 1 \"108 Orchard Road\", City \"Kelowna\", ZIP/Postal Code \"V1Y 1A8\" and State/Province \"British Columbia\".", ["The fields show what was typed."]),
   ("Click \"Save\" in the Add Address window.", ["The Add Address window closes.", "The Ship To field still reads \"This customer\"."]),
   ("Click \"Save\" in the Edit Customer window.", ["The window closes.", "The left card shows no \"Ship To\" line: the new address is not the default."]),
   ("Click \"Edit Customer\" again and click the \"Ship To\" field.", ["\"ST-S1-8 Yard\" is listed with \"Kelowna, BC\" under it, without a check mark."])],
  R(S, "S1-R6", "S1-R10"), basis=["S1-R6", "S1-R10"])

C("ST-S1-09", S, "An address edited in Edit Customer keeps its old details when cancelled",
  [P_CUST, "Have a customer created for this test, \"ST-S1-9 Shop\", with a saved Ship To address \"ST-S1-9 Yard\" at 109 Orchard Road, Kelowna, British Columbia V1Y 1A9, used by no work order or part sale."],
  [("Open the customer page of \"ST-S1-9 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The list shows \"ST-S1-9 Yard\" with an edit icon."]),
   ("Click the edit icon of \"ST-S1-9 Yard\".", ["The \"Edit Address\" window opens with Name \"ST-S1-9 Yard\"."]),
   ("Change Name to \"ST-S1-9 Yard Renamed\".", ["Name reads \"ST-S1-9 Yard Renamed\"."]),
   ("Click \"Save\" in the Edit Address window.", ["The Edit Address window closes and the list shows \"ST-S1-9 Yard Renamed\"."]),
   ("Click the close X of the Edit Customer window.", ["A confirmation asks \"Are you sure you want to close this dialog?\"."]),
   ("Confirm closing.", ["The Edit Customer window closes."]),
   ("Click \"Edit Customer\" again and click the \"Ship To\" field.", ["The list shows \"ST-S1-9 Yard\"; \"ST-S1-9 Yard Renamed\" is not listed."])],
  R(S, "S1-R6", "S1-R7", "S1-R11"), basis=["S1-R6", "S1-R7"])

C("ST-S1-10", S, "Deleting an address in Edit Customer and cancelling keeps the address",
  [P_CUST, "Have a customer created for this test, \"ST-S1-10 Shop\", with a saved Ship To address \"ST-S1-10 Yard\" at 110 Orchard Road, Kelowna, British Columbia V1Y 2A1, used by no work order or part sale."],
  [("Open the customer page of \"ST-S1-10 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click the edit icon of \"ST-S1-10 Yard\".", ["The \"Edit Address\" window opens with a red \"Delete\" at the bottom left."]),
   ("Click \"Delete\".", ["A confirmation reads \"Are you sure you want to delete the Ship To address \"ST-S1-10 Yard\"? Documents that already use it keep it.\""]),
   ("Confirm the delete.", ["The Edit Address window closes and \"ST-S1-10 Yard\" is no longer in the Ship To list."]),
   ("Click \"Cancel\" in the Edit Customer window.", ["A confirmation asks \"Are you sure you want to close this dialog?\"."]),
   ("Confirm closing.", ["The Edit Customer window closes."]),
   ("Click \"Edit Customer\" again and click the \"Ship To\" field.", ["\"ST-S1-10 Yard\" is listed again: the delete was not saved."])],
  R(S, "S1-R6", "S1-R7", "S3-R15", extra="SV-13629"), basis=["S1-R6", "S1-R7", "S3-R15"])

C("ST-S1-11", S, "Deleting an address in Edit Customer and saving removes it",
  [P_CUST, "Have a customer created for this test, \"ST-S1-11 Shop\", with two saved Ship To addresses used by no work order or part sale: \"ST-S1-11 Yard\" at 111 Orchard Road, Kelowna, British Columbia V1Y 2A2, and \"ST-S1-11 Depot\" at 211 Orchard Road, Kelowna, British Columbia V1Y 2B2."],
  [("Open the customer page of \"ST-S1-11 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The list shows \"ST-S1-11 Depot\" and \"ST-S1-11 Yard\"."]),
   ("Click the edit icon of \"ST-S1-11 Yard\".", ["The \"Edit Address\" window opens."]),
   ("Click \"Delete\".", ["The delete confirmation shows."]),
   ("Confirm the delete.", ["\"ST-S1-11 Yard\" is no longer in the list."]),
   ("Click \"Save\" in the Edit Customer window.", ["The window closes."]),
   ("Click \"Edit Customer\" again and click the \"Ship To\" field.", ["The list shows \"ST-S1-11 Depot\" only; \"ST-S1-11 Yard\" is gone."])],
  R(S, "S1-R6", "S3-R14", "S3-R15", extra="SV-13629"), basis=["S1-R6", "S3-R14"])

C("ST-S1-12", S, "New Customer saves a new address and its default with the customer",
  [P_CUST],
  [("Open Customers.", ["The customer list opens."]),
   ("Click \"New Customer\".", ["The New Customer window opens."]),
   ("Fill in the customer name \"ST-S1-12 Shop\", Country \"Canada\" and every other field the window requires.", ["The fields show what was typed."]),
   ("Click the \"Ship To\" field.", ["The list shows the customer row with \"This customer\" under it, and \"Add Address\"."]),
   ("Click \"Add Address\".", ["The \"Add Address\" window opens."]),
   ("Fill in Name \"ST-S1-12 Yard\", Address 1 \"112 Orchard Road\", City \"Kelowna\", ZIP/Postal Code \"V1Y 2A3\" and State/Province \"British Columbia\".", ["The fields show what was typed."]),
   ("Click \"Save\" in the Add Address window.", ["The Add Address window closes."]),
   ("In the \"Ship To\" field, pick \"ST-S1-12 Yard\".", ["The field reads \"ST-S1-12 Yard\"."]),
   ("Click \"Save\" in the New Customer window.", ["The window closes and customer \"ST-S1-12 Shop\" is created."]),
   ("Open the customer page of \"ST-S1-12 Shop\".", ["The left card shows a \"Ship To\" line with \"ST-S1-12 Yard\" and \"112 Orchard Road\"."])],
  R(S, "S1-R4", "S1-R6"), basis=["S1-R4", "S1-R6"])

for k, act, outcome, rv in (("ST-S1-13", "Update All", "work order ST-S1-13 shows the new street", True),):
    pass

C("ST-S1-13", S, "Update All in Edit Customer reaches open work orders only after Save",
  [signin(CV, CCE, WCE),
   "Have a customer created for this test, \"ST-S1-13 Shop\", with a saved Ship To address \"ST-S1-13 Yard\" at 113 Orchard Road, Kelowna, British Columbia V1Y 2A4.",
   "Have an Estimate work order for \"ST-S1-13 Shop\" created for this test whose Ship To is \"ST-S1-13 Yard\" (work order ST-S1-13)."],
  [("Open the customer page of \"ST-S1-13 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("In the Ship To list, click the edit icon of \"ST-S1-13 Yard\".", ["The \"Edit Address\" window opens."]),
   ("Change Address 1 to \"913 Orchard Road\".", ["Address 1 reads \"913 Orchard Road\"."]),
   ("Click \"Save\" in the Edit Address window.", ["The window asks \"1 open estimate uses ST-S1-13 Yard. Update it too?\", lists \"Estimate\" with work order ST-S1-13's number, and shows \"Just The Saved Address\" and \"Update All\"."]),
   ("Click \"Update All\".", ["The Edit Address window closes."]),
   ("In another browser tab, open work order ST-S1-13 and expand its Customer card.", ["The Ship To hint line still reads \"113 Orchard Road, Kelowna\": nothing is saved before the Edit Customer window's Save."]),
   ("Back in the first tab, click \"Save\" in the Edit Customer window.", ["The window closes."]),
   ("In the second tab, reload work order ST-S1-13 and expand its Customer card.", ["The Ship To reads \"ST-S1-13 Yard\" with \"913 Orchard Road, Kelowna\" under it."])],
  R(S, "S1-R8", "S10-R1", "S10-R4", extra="SV-13636"), basis=["S1-R8", "S10-R1", "S10-R4", "M2"])

C("ST-S1-14", S, "Update All in Edit Customer is dropped when the window is cancelled",
  [signin(CV, CCE, WCE),
   "Have a customer created for this test, \"ST-S1-14 Shop\", with a saved Ship To address \"ST-S1-14 Yard\" at 114 Orchard Road, Kelowna, British Columbia V1Y 2A5.",
   "Have an Estimate work order for \"ST-S1-14 Shop\" created for this test whose Ship To is \"ST-S1-14 Yard\" (work order ST-S1-14)."],
  [("Open the customer page of \"ST-S1-14 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("In the Ship To list, click the edit icon of \"ST-S1-14 Yard\".", ["The \"Edit Address\" window opens."]),
   ("Change Address 1 to \"914 Orchard Road\".", ["Address 1 reads \"914 Orchard Road\"."]),
   ("Click \"Save\" in the Edit Address window.", ["The question \"1 open estimate uses ST-S1-14 Yard. Update it too?\" shows."]),
   ("Click \"Update All\".", ["The Edit Address window closes."]),
   ("Click \"Cancel\" in the Edit Customer window.", ["A confirmation asks \"Are you sure you want to close this dialog?\"."]),
   ("Confirm closing.", ["The window closes."]),
   ("Open work order ST-S1-14 and expand its Customer card.", ["The Ship To reads \"ST-S1-14 Yard\" with \"114 Orchard Road, Kelowna\" under it: nothing changed."]),
   ("Open the customer page of \"ST-S1-14 Shop\", click \"Edit Customer\" and click the edit icon of \"ST-S1-14 Yard\".", ["Address 1 reads \"114 Orchard Road\"."])],
  R(S, "S1-R7", "S1-R8"), basis=["S1-R7", "S1-R8"])

# close prompt, 4 windows x 2
def close_pair(n, win, open_steps, change_step, refs, basis, pre_extra=None):
    base = [P_CUST if "Customer" in win else signin(CV, WCE)] + (pre_extra or [])
    C(f"ST-S1-{n:02d}", S, f"{win} closes at once when nothing changed",
      base,
      open_steps + [
          ("Press Escape.", [f"The {win} window closes at once, with no question."]),
      ] + open_steps[-1:] + [
          ("Click \"Cancel\".", [f"The {win} window closes at once, with no question."]),
      ] + open_steps[-1:] + [
          ("Click the close X in the window's header.", [f"The {win} window closes at once, with no question."])],
      refs, basis=basis)
    C(f"ST-S1-{n+1:02d}", S, f"{win} asks before closing after a change",
      base,
      open_steps + [change_step,
                    ("Click the close X in the window's header.", ["A confirmation asks \"Are you sure you want to close this dialog?\"."])],
      refs, basis=basis)

close_pair(15, "New Customer",
           [("Open Customers.", ["The customer list opens."]), ("Click \"New Customer\".", ["The New Customer window opens."])],
           ("Type \"ST-S1-16 Draft\" in the customer name field.", ["The name field reads \"ST-S1-16 Draft\"."]),
           R(S, "S1-R11"), ["S1-R11", "REL-6"])
close_pair(17, "Edit Customer",
           [("Open the customer page of \"ST-S1-17 Shop\".", ["The customer page opens."]), ("Click \"Edit Customer\".", ["The Edit Customer window opens."])],
           ("Click the \"Ship To\" field, click \"Add Address\", fill in Name \"ST-S1-17 Yard\", Address 1 \"117 Orchard Road\", City \"Kelowna\", ZIP/Postal Code \"V1Y 2A7\", State/Province \"British Columbia\", and click \"Save\" in the Add Address window.",
            ["The Add Address window closes and \"ST-S1-17 Yard\" is in the Ship To list. No other field of Edit Customer was changed."]),
           R(S, "S1-R11"), ["S1-R11", "REL-6"],
           pre_extra=["Have a customer created for this test, \"ST-S1-17 Shop\", in Canada."])
close_pair(19, "New Work Order",
           [("Open Work Orders.", ["The work order list opens."]), ("Click \"New Work Order\".", ["The New Work Order window opens."])],
           ("Pick the customer \"ST-S1-19 Shop\" in the window's customer field.", ["The customer field reads \"ST-S1-19 Shop\"."]),
           R(S, "S1-R11"), ["S1-R11", "REL-6"],
           pre_extra=["Have a customer created for this test, \"ST-S1-19 Shop\"."])
close_pair(21, "Edit Work Order",
           [("Open work order ST-S1-21.", ["Work order ST-S1-21 opens."]), ("Open the Edit Work Order window from the work order's menu.", ["The Edit Work Order window opens."])],
           ("Change one field of the window, for this test the work order's description or notes field, by typing \"ST-S1-22 change\".", ["The field shows the typed text."]),
           R(S, "S1-R11"), ["S1-R11", "REL-6"],
           pre_extra=["Have an Estimate work order created for this test (work order ST-S1-21)."])

# The add-address step in ST-S1-18 bundles actions inside a precondition-like step: rewrite it as separate steps
c18 = [c for c in CASES if c["key"] == "ST-S1-18"][0]
c18["steps"] = ["Open the customer page of \"ST-S1-17 Shop\".", "Click \"Edit Customer\".", "Click the \"Ship To\" field.", "Click \"Add Address\".",
                "Fill in Name \"ST-S1-18 Yard\", Address 1 \"118 Orchard Road\", City \"Kelowna\", ZIP/Postal Code \"V1Y 2A8\" and State/Province \"British Columbia\".",
                "Click \"Save\" in the Add Address window.", "Click the close X of the Edit Customer window."]
c18["expected"] = [{"step": 1, "results": ["The customer page opens."]},
                   {"step": 2, "results": ["The Edit Customer window opens."]},
                   {"step": 3, "results": ["The Ship To list opens."]},
                   {"step": 4, "results": ["The \"Add Address\" window opens."]},
                   {"step": 5, "results": ["The fields show what was typed."]},
                   {"step": 6, "results": ["The Add Address window closes and \"ST-S1-18 Yard\" is in the Ship To list. No other Edit Customer field was changed."]},
                   {"step": 7, "results": ["A confirmation asks \"Are you sure you want to close this dialog?\": the held address counts as a change."]}]
c18["preconditions"] = [P_CUST, "Have a customer created for this test, \"ST-S1-18 Shop\", in Canada."]
c18["steps"][0] = "Open the customer page of \"ST-S1-18 Shop\"."
c17 = [c for c in CASES if c["key"] == "ST-S1-17"][0]

C("ST-S1-23", S, "Without Customers Create & Edit the Edit Customer window cannot be opened",
  [signin(CV, extra=" but not 'Customers → Create & Edit'"), "Have a customer created for this test, \"ST-S1-23 Shop\"."],
  [("Open the customer page of \"ST-S1-23 Shop\".", ["The customer page opens.", "No \"Edit Customer\" action is offered, so the window with the Ship To field cannot be opened, as today."])],
  R(S, "S1-N1"), basis=["S1-N1", "KD-PERM"])

C("ST-S1-24", S, "Counter Sale's Edit Customer shows Ship To disabled on This customer",
  [P_CUST, "Know which customer is the organization's Counter Sale customer."],
  [("Open the customer page of the Counter Sale customer.", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The \"Ship To\" field reads \"This customer\" and is disabled: it cannot be opened."])],
  R(S, "S1-N2"), basis=["S1-N2"])

C("ST-S1-25", S, "Saving a Ship To address on Counter Sale is refused",
  [P_CUST, "Know which customer is the organization's Counter Sale customer.",
   "This check needs a save request that the screens never send (the Counter Sale Ship To field is disabled)."],
  [("Send a request that saves a Ship To address on the Counter Sale customer.", ["The save is refused with \"Counter Sale has no saved Ship To addresses. Type a one-off Ship To on the document instead.\"", "Counter Sale still has no saved Ship To addresses."])],
  R(S, "S1-EH1", "S1-N2"), auto=H_SERVER, basis=["S1-EH1", "Counter"])

C("ST-S1-26", S, "If saving a customer fails its new addresses are not kept",
  [P_CUST, "This check needs the customer's save to fail, which a tester cannot cause from the screen."],
  [("In Edit Customer, add a Ship To address \"ST-S1-26 Yard\" and click \"Save\" while the customer save fails.", [
      "The app's standard error toast shows and the Edit Customer window stays open.",
      "\"ST-S1-26 Yard\" is not saved to the customer: nothing is half saved."])],
  R(S, "S1-R9", "S1-EH2"), auto=H_FAIL, basis=["S1-R9", "S1-EH2"])

# ---------------- Story 2: customer page ----------------
S = 2
C("ST-S2-01", S, "The customer page shows the default Ship To on one line with Change",
  [P_CUST,
   "Have a customer created for this test, \"ST-S2-1 Shop\", with a saved Ship To address \"ST-S2-1 Yard\" at 201 Lakeshore Road, Address 2 \"Gate 4\", Kelowna, British Columbia V1Y 3A1, set as its default Ship To."],
  [("Open the customer page of \"ST-S2-1 Shop\".", [
      "The left card shows \"Ship To\" with the address on one line: \"ST-S2-1 Yard\" · \"201 Lakeshore Road Gate 4\" · \"Kelowna\", the province and \"V1Y 3A1\".",
      "\"Change\" shows beside the address."])],
  R(S, "S2-R1", "S2-R2"), basis=["S2-R1", "S2-R2"])

C("ST-S2-02", S, "The customer page Ship To line leaves out an empty Address 2",
  [signin(CV), "Have a customer created for this test, \"ST-S2-2 Shop\", with a saved Ship To address \"ST-S2-2 Yard\" at 202 Lakeshore Road, no Address 2, Kelowna, British Columbia V1Y 3A2, set as its default Ship To."],
  [("Open the customer page of \"ST-S2-2 Shop\".", ["The left card's \"Ship To\" line reads \"ST-S2-2 Yard\" · \"202 Lakeshore Road\" · \"Kelowna\", the province and \"V1Y 3A2\", with nothing between the street and the city."])],
  R(S, "S2-R1"), basis=["S2-R1"])

C("ST-S2-03", S, "Change opens the Ship To window with its help line and Save",
  [P_CUST, "Have a customer created for this test, \"ST-S2-3 Shop\", with a saved Ship To address \"ST-S2-3 Yard\" at 203 Lakeshore Road, Kelowna, British Columbia V1Y 3A3, set as its default Ship To."],
  [("Open the customer page of \"ST-S2-3 Shop\".", ["The left card shows the \"Ship To\" line with \"Change\"."]),
   ("Click \"Change\".", [
       "A window titled \"Ship To\" opens.",
       "Above the field it reads \"New work orders and part sales for ST-S2-3 Shop will ship to this address. Existing ones don't change.\"",
       "It has a \"Ship To\" field reading \"ST-S2-3 Yard\" and a \"Save\" button."]),
   ("Click the \"Ship To\" field.", ["The list is the same as in Edit Customer: \"ST-S2-3 Shop\" with \"This customer\", \"ST-S2-3 Yard\" with a check mark, then \"Add Address\"."])],
  R(S, "S2-R2", "S2-R3", "S2-R4"), basis=["S2-R2", "S2-R3", "S2-R4"])

C("ST-S2-04", S, "Saving a new pick in the Ship To window changes the default with no toast",
  [P_CUST, "Have a customer created for this test, \"ST-S2-4 Shop\", with two saved Ship To addresses: \"ST-S2-4 Yard\" at 204 Lakeshore Road, Kelowna, British Columbia V1Y 3A4 (its default Ship To) and \"ST-S2-4 Depot\" at 304 Lakeshore Road, Penticton, British Columbia V2A 3A4."],
  [("Open the customer page of \"ST-S2-4 Shop\".", ["The \"Ship To\" line shows \"ST-S2-4 Yard\"."]),
   ("Click \"Change\".", ["The \"Ship To\" window opens."]),
   ("In the \"Ship To\" field, pick \"ST-S2-4 Depot\".", ["The field reads \"ST-S2-4 Depot\"."]),
   ("Click \"Save\".", [
       "The window closes and no toast shows.",
       "The card reloads and the \"Ship To\" line reads \"ST-S2-4 Depot\" · \"304 Lakeshore Road\" · \"Penticton\", the province and \"V2A 3A4\"."])],
  R(S, "S2-R5"), basis=["S2-R5"])

C("ST-S2-05", S, "Saving This customer in the Ship To window removes the line",
  [P_CUST, "Have a customer created for this test, \"ST-S2-5 Shop\", with a saved Ship To address \"ST-S2-5 Yard\" at 205 Lakeshore Road, Kelowna, British Columbia V1Y 3A5, set as its default Ship To."],
  [("Open the customer page of \"ST-S2-5 Shop\".", ["The \"Ship To\" line shows \"ST-S2-5 Yard\"."]),
   ("Click \"Change\".", ["The \"Ship To\" window opens."]),
   ("In the \"Ship To\" field, pick the \"ST-S2-5 Shop\" row (\"This customer\").", ["The field reads \"This customer\"."]),
   ("Click \"Save\".", ["The window closes with no toast.", "The left card shows no \"Ship To\" line and no \"Change\"."])],
  R(S, "S2-R5", "S2-N1"), basis=["S2-R5", "S2-N1"])

C("ST-S2-06", S, "An address added in the Ship To window is dropped when closed without Save",
  [P_CUST, "Have a customer created for this test, \"ST-S2-6 Shop\", in Canada, with a saved Ship To address \"ST-S2-6 Yard\" at 206 Lakeshore Road, Kelowna, British Columbia V1Y 3A6, set as its default Ship To."],
  [("Open the customer page of \"ST-S2-6 Shop\".", ["The \"Ship To\" line shows \"ST-S2-6 Yard\"."]),
   ("Click \"Change\".", ["The \"Ship To\" window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The \"Add Address\" window opens."]),
   ("Fill in Name \"ST-S2-6 Depot\", Address 1 \"306 Lakeshore Road\", City \"Kelowna\", ZIP/Postal Code \"V1Y 3B6\" and State/Province \"British Columbia\".", ["The fields show what was typed."]),
   ("Click \"Save\" in the Add Address window.", ["The Add Address window closes and \"ST-S2-6 Depot\" is in the Ship To list."]),
   ("Click the close X of the \"Ship To\" window.", ["A confirmation asks \"Are you sure you want to close this dialog?\"."]),
   ("Confirm closing.", ["The \"Ship To\" window closes."]),
   ("Click \"Change\" again and click the \"Ship To\" field.", ["The list shows \"ST-S2-6 Yard\" only: \"ST-S2-6 Depot\" was not saved."])],
  R(S, "S2-R6", "S2-R7"), basis=["S2-R6", "S2-R7"])

C("ST-S2-07", S, "An address added in the Ship To window is saved but not made default",
  [P_CUST, "Have a customer created for this test, \"ST-S2-7 Shop\", in Canada, with a saved Ship To address \"ST-S2-7 Yard\" at 207 Lakeshore Road, Kelowna, British Columbia V1Y 3A7, set as its default Ship To."],
  [("Open the customer page of \"ST-S2-7 Shop\".", ["The \"Ship To\" line shows \"ST-S2-7 Yard\"."]),
   ("Click \"Change\".", ["The \"Ship To\" window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The \"Add Address\" window opens."]),
   ("Fill in Name \"ST-S2-7 Depot\", Address 1 \"307 Lakeshore Road\", City \"Kelowna\", ZIP/Postal Code \"V1Y 3B7\" and State/Province \"British Columbia\".", ["The fields show what was typed."]),
   ("Click \"Save\" in the Add Address window.", ["The Add Address window closes.", "The field still reads \"ST-S2-7 Yard\"."]),
   ("Click \"Save\" in the \"Ship To\" window.", ["The window closes.", "The \"Ship To\" line still shows \"ST-S2-7 Yard\"."]),
   ("Click \"Change\" again and click the \"Ship To\" field.", ["\"ST-S2-7 Depot\" is listed without a check mark, and \"ST-S2-7 Yard\" keeps the check mark."])],
  R(S, "S2-R6", "S1-R10", extra="SV-13627"), basis=["S2-R6", "S1-R10"])

C("ST-S2-08", S, "The Ship To window closes at once when nothing changed",
  [P_CUST, "Have a customer created for this test, \"ST-S2-8 Shop\", with a saved Ship To address \"ST-S2-8 Yard\" at 208 Lakeshore Road, Kelowna, British Columbia V1Y 3A8, set as its default Ship To."],
  [("Open the customer page of \"ST-S2-8 Shop\".", ["The \"Ship To\" line shows \"ST-S2-8 Yard\"."]),
   ("Click \"Change\".", ["The \"Ship To\" window opens."]),
   ("Press Escape.", ["The window closes at once, with no question."]),
   ("Click \"Change\".", ["The \"Ship To\" window opens."]),
   ("Click \"Cancel\".", ["The window closes at once, with no question."]),
   ("Click \"Change\".", ["The \"Ship To\" window opens."]),
   ("Click the close X.", ["The window closes at once, with no question."])],
  R(S, "S2-R7"), basis=["S2-R7"])

C("ST-S2-09", S, "The Ship To window asks before closing after a new pick",
  [P_CUST, "Have a customer created for this test, \"ST-S2-9 Shop\", with two saved Ship To addresses: \"ST-S2-9 Yard\" at 209 Lakeshore Road, Kelowna, British Columbia V1Y 3A9 (its default Ship To) and \"ST-S2-9 Depot\" at 309 Lakeshore Road, Kelowna, British Columbia V1Y 3B9."],
  [("Open the customer page of \"ST-S2-9 Shop\".", ["The \"Ship To\" line shows \"ST-S2-9 Yard\"."]),
   ("Click \"Change\".", ["The \"Ship To\" window opens."]),
   ("In the \"Ship To\" field, pick \"ST-S2-9 Depot\".", ["The field reads \"ST-S2-9 Depot\"."]),
   ("Press Escape.", ["A confirmation asks \"Are you sure you want to close this dialog?\"."]),
   ("Confirm closing.", ["The window closes.", "The \"Ship To\" line still shows \"ST-S2-9 Yard\"."])],
  R(S, "S2-R7"), basis=["S2-R7"])

C("ST-S2-10", S, "A customer with saved addresses but no default shows no Ship To line",
  [signin(CV), "Have a customer created for this test, \"ST-S2-10 Shop\", with a saved Ship To address \"ST-S2-10 Yard\" at 210 Lakeshore Road, Kelowna, British Columbia V1Y 4A1, and no default Ship To."],
  [("Open the customer page of \"ST-S2-10 Shop\".", ["The left card shows no \"Ship To\" line and no \"Change\" for it."])],
  R(S, "S2-N1"), basis=["S2-N1"])

C("ST-S2-11", S, "Without Customers Create & Edit the Ship To line shows without Change",
  [signin(CV, extra=" but not 'Customers → Create & Edit'"), "Have a customer created for this test, \"ST-S2-11 Shop\", with a saved Ship To address \"ST-S2-11 Yard\" at 211 Lakeshore Road, Kelowna, British Columbia V1Y 4A2, set as its default Ship To."],
  [("Open the customer page of \"ST-S2-11 Shop\".", ["The left card shows the \"Ship To\" line with \"ST-S2-11 Yard\" and its address.", "No \"Change\" shows beside it."])],
  R(S, "S2-N2"), basis=["S2-N2", "KD-PERM"])

C("ST-S2-12", S, "Counter Sale's customer page shows no Ship To line",
  [P_CUST, "Know which customer is the organization's Counter Sale customer."],
  [("Open the customer page of the Counter Sale customer.", ["The left card shows no \"Ship To\" line and no \"Change\" for it."])],
  R(S, "S2-N3"), basis=["S2-N3"])

C("ST-S2-13", S, "If saving the Ship To window fails an error toast shows",
  [P_CUST, "This check needs the save to fail, which a tester cannot cause from the screen."],
  [("In the customer page's \"Ship To\" window, pick another address and click \"Save\" while the save fails.", ["The app's standard error toast shows and the window stays open."])],
  R(S, "S2-EH1"), auto=H_FAIL, basis=["S2-EH1"])
