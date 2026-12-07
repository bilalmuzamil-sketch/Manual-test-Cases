from lib import *

P_WO = signin(CV, WCE)
P_WOC = signin(CV, CCE, WCE)


def wo(n, extra_results=None):
    return [(f"Open work order {n}.", [f"Work order {n} opens."]),
            ("Expand the Customer card.", extra_results or ["The Customer card's expanded section shows."])]


def ps(n, extra_results=None):
    return [(f"Open part sale {n}.", [f"Part sale {n} opens."]),
            ("Expand the Customer card.", extra_results or ["The Customer card's expanded section shows."])]


def addr_txt(name, street, city, zp, tax=None, a2=None):
    s = f"\"{name}\" at {street}" + (f", Address 2 \"{a2}\"" if a2 else "") + f", {city}, British Columbia {zp}"
    if tax:
        s += f" with Taxes \"{tax}\""
    return s


# ---------------- Story 5: Customer card ----------------
S = 5
C("ST-S5-01", S, "The work order Customer card shows Ship To under Bill To reading This customer",
  [P_WO, "Have a customer created for this test, \"ST-S5-1 Shop\", with no saved Ship To addresses.",
   "Have an Estimate work order for \"ST-S5-1 Shop\" created for this test (work order ST-S5-1)."],
  wo("ST-S5-1", ["A \"Ship To\" field sits directly under \"Bill To\".", "It reads \"This customer\"."]),
  R(S, "S5-R1", "S5-R2"), basis=["S5-R1", "S5-R2", "REL-1"])

C("ST-S5-02", S, "The part sale Customer card shows Ship To under Bill To",
  [signin(CV, PCE), "Have a customer created for this test, \"ST-S5-2 Shop\", with no saved Ship To addresses.",
   "Have an open part sale for \"ST-S5-2 Shop\" created for this test (part sale ST-S5-2)."],
  ps("ST-S5-2", ["A \"Ship To\" field sits directly under \"Bill To\".", "It reads \"This customer\"."]),
  R(S, "S5-R1", "S5-R2"), basis=["S5-R1", "S5-R2", "REL-1"])

C("ST-S5-03", S, "A saved Ship To shows its name with street and city under it",
  [P_WO, "Have a customer created for this test, \"ST-S5-3 Shop\", with a saved Ship To address " + addr_txt("ST-S5-3 Yard", "1855 Kirschner Road", "Kelowna", "V1Y 4N7") + ".",
   "Have an Estimate work order for \"ST-S5-3 Shop\" created for this test whose Ship To is \"ST-S5-3 Yard\" (work order ST-S5-3)."],
  wo("ST-S5-3", ["The \"Ship To\" field reads \"ST-S5-3 Yard\".", "The hint line under it reads \"1855 Kirschner Road, Kelowna\"."]),
  R(S, "S5-R2"), basis=["S5-R2"])

C("ST-S5-04", S, "Picking a saved address saves the Ship To at once",
  [P_WO, "Have a customer created for this test, \"ST-S5-4 Shop\", with a saved Ship To address " + addr_txt("ST-S5-4 Yard", "504 Ellis Street", "Kelowna", "V1Y 9A4") + ".",
   "Have an Estimate work order for \"ST-S5-4 Shop\" created for this test whose Ship To reads \"This customer\" (work order ST-S5-4)."],
  wo("ST-S5-4", ["The \"Ship To\" field reads \"This customer\"."]) + [
      ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
      ("Pick \"ST-S5-4 Yard\".", ["The list closes and the field reads \"ST-S5-4 Yard\" with \"504 Ellis Street, Kelowna\" under it, without pressing any Save button."]),
      ("Reload the browser page.", ["Work order ST-S5-4 opens again."]),
      ("Expand the Customer card.", ["The \"Ship To\" field still reads \"ST-S5-4 Yard\"."])],
  R(S, "S5-R3"), basis=["S5-R3"])

C("ST-S5-05", S, "Picking the customer's own row saves This customer at once",
  [P_WO, "Have a customer created for this test, \"ST-S5-5 Shop\", with a saved Ship To address " + addr_txt("ST-S5-5 Yard", "505 Ellis Street", "Kelowna", "V1Y 9A5") + ".",
   "Have an Estimate work order for \"ST-S5-5 Shop\" created for this test whose Ship To is \"ST-S5-5 Yard\" (work order ST-S5-5)."],
  wo("ST-S5-5", ["The \"Ship To\" field reads \"ST-S5-5 Yard\"."]) + [
      ("Click the \"Ship To\" field.", ["The first row reads \"ST-S5-5 Shop\" with \"This customer\" under it."]),
      ("Pick the \"ST-S5-5 Shop\" row.", ["The field reads \"This customer\" and has no hint line."]),
      ("Reload the browser page.", ["Work order ST-S5-5 opens again."]),
      ("Expand the Customer card.", ["The \"Ship To\" field still reads \"This customer\"."])],
  R(S, "S5-R3"), basis=["S5-R3"])

C("ST-S5-06", S, "Add Address on the card offers Save to this customer's Ship To addresses",
  [P_WOC, "Have a customer created for this test, \"ST-S5-6 Shop\", in Canada.",
   "Have an Estimate work order for \"ST-S5-6 Shop\" created for this test (work order ST-S5-6)."],
  wo("ST-S5-6") + [
      ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
      ("Click \"Add Address\".", ["The Add Address window opens.", "It has a \"Save to this customer's Ship To addresses\" box, ticked."])],
  R(S, "S5-R4"), basis=["S5-R4"])

C("ST-S5-07", S, "A ticked new address is saved to the customer and used on the work order",
  [P_WOC, "Have a customer created for this test, \"ST-S5-7 Shop\", in Canada, with no saved Ship To addresses.",
   "Have an Estimate work order for \"ST-S5-7 Shop\" created for this test (work order ST-S5-7)."],
  wo("ST-S5-7") + [
      ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
      ("Click \"Add Address\".", ["The Add Address window opens with the save box ticked."]),
      ("Fill in Name \"ST-S5-7 Yard\", Address 1 \"507 Ellis Street\", City \"Kelowna\", ZIP/Postal Code \"V1Y 9A7\" and State/Province \"British Columbia\".", ["The fields show what was typed."]),
      ("Click \"Save\".", ["The window closes and the \"Ship To\" field reads \"ST-S5-7 Yard\" with \"507 Ellis Street, Kelowna\" under it."]),
      ("Open the customer page of \"ST-S5-7 Shop\".", ["The customer page opens."]),
      ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
      ("Click the \"Ship To\" field.", ["\"ST-S5-7 Yard\" is listed as a saved address: it was saved at once."])],
  R(S, "S5-R5", "S5-R9"), basis=["S5-R5", "S5-R9"])

C("ST-S5-08", S, "An unticked new address is a one-off for this work order only",
  [P_WOC, "Have a customer created for this test, \"ST-S5-8 Shop\", in Canada, with a saved Ship To address " + addr_txt("ST-S5-8 Yard", "508 Ellis Street", "Kelowna", "V1Y 9A8") + ".",
   "Have a tax created for this test, \"ST-S5-8 HST\" at 12%.",
   "Have an Estimate work order for \"ST-S5-8 Shop\" created for this test (work order ST-S5-8)."],
  wo("ST-S5-8") + [
      ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
      ("Click \"Add Address\".", ["The Add Address window opens."]),
      ("Untick \"Save to this customer's Ship To addresses\".", ["The box is unticked."]),
      ("Fill in Name \"ST-S5-8 Boat Launch\", Address 1 \"13211 Lakeshore Drive\", City \"Summerland\", ZIP/Postal Code \"V0H 1Z8\", State/Province \"British Columbia\" and Taxes \"ST-S5-8 HST (12%)\".", ["The fields show what was typed."]),
      ("Click \"Save\".", ["The window closes and the field reads \"ST-S5-8 Boat Launch\" with \"13211 Lakeshore Drive, Summerland\" under it."]),
      ("Click the \"Ship To\" field.", [
          "Right after the \"ST-S5-8 Shop\" row, a row reads \"ST-S5-8 Boat Launch\" with \"Summerland, BC · ST-S5-8 HST (12%)\", a check mark and an edit icon.",
          "\"ST-S5-8 Yard\" follows it as a saved address."]),
      ("Open the customer page of \"ST-S5-8 Shop\".", ["The customer page opens."]),
      ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
      ("Click the \"Ship To\" field.", ["Only \"ST-S5-8 Yard\" is listed as a saved address: \"ST-S5-8 Boat Launch\" was not saved to the customer."])],
  R(S, "S5-R5", "S5-R6", "S6-R1", extra="SV-13632"), basis=["S5-R5", "S5-R6", "S6-R1"])

C("ST-S5-09", S, "The one-off row's edit icon fixes the address on this work order only",
  [P_WOC, "Have a customer created for this test, \"ST-S5-9 Shop\", in Canada.",
   "Have an Estimate work order for \"ST-S5-9 Shop\" created for this test with a one-off Ship To (not saved to the customer) \"ST-S5-9 Site\" at 509 Ellis Street, Kelowna, British Columbia V1Y 9B9 (work order ST-S5-9)."],
  wo("ST-S5-9", ["The \"Ship To\" field reads \"ST-S5-9 Site\"."]) + [
      ("Click the \"Ship To\" field.", ["The one-off row \"ST-S5-9 Site\" shows an edit icon."]),
      ("Click the edit icon of \"ST-S5-9 Site\".", ["The \"Edit Address\" window opens with no \"Delete\" button."]),
      ("Change Address 1 to \"609 Ellis Street\".", ["Address 1 reads \"609 Ellis Street\"."]),
      ("Click \"Save\".", ["The window closes with no question about other documents.", "The hint line under \"ST-S5-9 Site\" reads \"609 Ellis Street, Kelowna\"."]),
      ("Open the customer page of \"ST-S5-9 Shop\".", ["The customer page opens."]),
      ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
      ("Click the \"Ship To\" field.", ["\"ST-S5-9 Site\" is not a saved address of the customer."])],
  R(S, "S5-R7", "S3-N5", extra="SV-13629"), basis=["S5-R7", "S3-N5"])

C("ST-S5-10", S, "Editing a saved address from the card saves it at once",
  [P_WOC, "Have a customer created for this test, \"ST-S5-10 Shop\", with two saved Ship To addresses: " + addr_txt("ST-S5-10 Yard", "510 Ellis Street", "Kelowna", "V1Y 9C1") + ", and " + addr_txt("ST-S5-10 Depot", "610 Ellis Street", "Kelowna", "V1Y 9C2") + ", which no document uses.",
   "Have an Estimate work order for \"ST-S5-10 Shop\" created for this test whose Ship To is \"ST-S5-10 Yard\" (work order ST-S5-10)."],
  wo("ST-S5-10") + [
      ("Click the \"Ship To\" field.", ["Each saved address row has an edit icon."]),
      ("Click the edit icon of \"ST-S5-10 Depot\".", ["The \"Edit Address\" window opens with a red \"Delete\"."]),
      ("Change Name to \"ST-S5-10 North Depot\".", ["Name reads \"ST-S5-10 North Depot\"."]),
      ("Click \"Save\".", ["The window closes and the list shows \"ST-S5-10 North Depot\"."]),
      ("Open the customer page of \"ST-S5-10 Shop\".", ["The customer page opens."]),
      ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
      ("Click the \"Ship To\" field.", ["The saved address reads \"ST-S5-10 North Depot\": the edit was saved at once."])],
  R(S, "S5-R8", "S5-R9"), basis=["S5-R8", "S5-R9"])

C("ST-S5-11", S, "Deleting a saved address from the card removes it from the customer",
  [P_WOC, "Have a customer created for this test, \"ST-S5-11 Shop\", with two saved Ship To addresses: " + addr_txt("ST-S5-11 Yard", "511 Ellis Street", "Kelowna", "V1Y 9C3") + ", and " + addr_txt("ST-S5-11 Depot", "611 Ellis Street", "Kelowna", "V1Y 9C4") + ", which no document uses.",
   "Have an Estimate work order for \"ST-S5-11 Shop\" created for this test whose Ship To is \"ST-S5-11 Yard\" (work order ST-S5-11)."],
  wo("ST-S5-11") + [
      ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
      ("Click the edit icon of \"ST-S5-11 Depot\".", ["The \"Edit Address\" window opens."]),
      ("Click \"Delete\".", ["A confirmation reads \"Are you sure you want to delete the Ship To address \"ST-S5-11 Depot\"? Documents that already use it keep it.\""]),
      ("Confirm the delete.", ["The window closes and \"ST-S5-11 Depot\" is gone from the list. The field still reads \"ST-S5-11 Yard\"."]),
      ("Open the customer page of \"ST-S5-11 Shop\".", ["The customer page opens."]),
      ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
      ("Click the \"Ship To\" field.", ["Only \"ST-S5-11 Yard\" is listed: the delete was saved at once."])],
  R(S, "S5-R8", "S5-R9", "S3-R15", extra="SV-13629"), basis=["S5-R8", "S5-R9", "S3-R15", "Delete"])

C("ST-S5-12", S, "A one-off address matching a saved address is refused",
  [P_WOC, "Have a customer created for this test, \"ST-S5-12 Shop\", in Canada, with a saved Ship To address " + addr_txt("ST-S5-12 Yard", "512 Ellis Street", "Kelowna", "V1Y 9C5") + ".",
   "Have an Estimate work order for \"ST-S5-12 Shop\" created for this test (work order ST-S5-12)."],
  wo("ST-S5-12") + [
      ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
      ("Click \"Add Address\".", ["The Add Address window opens."]),
      ("Untick \"Save to this customer's Ship To addresses\".", ["The box is unticked."]),
      ("Fill in Name \"ST-S5-12 Again\", Address 1 \"512 ellis street\", City \"Kelowna\", ZIP/Postal Code \"V1Y9C5\" and State/Province \"British Columbia\".", ["The fields show what was typed."]),
      ("Click \"Save\".", ["\"Already saved as ST-S5-12 Yard\" shows and the window stays open.", "The \"Ship To\" field behind it is unchanged."])],
  R(S, "S5-R10"), basis=["S5-R10"])

C("ST-S5-13", S, "Typing in Ship To narrows the saved addresses by name, street or city",
  [P_WO, "Have a customer created for this test, \"ST-S5-13 Shop\", with three saved Ship To addresses: " + addr_txt("ST-S5-13 Harbour", "513 Ellis Street", "Kelowna", "V1Y 9C6") + "; " + addr_txt("ST-S5-13 Quarry", "713 Tolmie Avenue", "Penticton", "V2A 9C6") + "; and " + addr_txt("ST-S5-13 Ridge", "813 Ellis Street", "Vernon", "V1T 9C6") + ".",
   "Have an Estimate work order for \"ST-S5-13 Shop\" created for this test whose Ship To is \"ST-S5-13 Harbour\" (work order ST-S5-13)."],
  wo("ST-S5-13") + [
      ("Click the \"Ship To\" field.", ["The list shows all three addresses."]),
      ("Press Backspace.", ["The shown text \"ST-S5-13 Harbour\" is cleared from the field."]),
      ("Type \"Quarry\".", ["Only \"ST-S5-13 Quarry\" is listed among the saved addresses."]),
      ("Replace the text with \"Tolmie\".", ["Only \"ST-S5-13 Quarry\" is listed: the street matched."]),
      ("Replace the text with \"Vernon\".", ["Only \"ST-S5-13 Ridge\" is listed: the city matched."])],
  R(S, "S5-R11"), basis=["S5-R11"])

C("ST-S5-14", S, "Without the permission a This customer Ship To is hidden",
  [signin(CV, WV, extra=" but not 'Work orders → Create & Edit'"), "Have a customer created for this test, \"ST-S5-14 Shop\".",
   "Have an Estimate work order for \"ST-S5-14 Shop\" created for this test whose Ship To reads \"This customer\" (work order ST-S5-14)."],
  wo("ST-S5-14", ["The card shows \"Bill To\" but no \"Ship To\" field."]),
  R(S, "S5-N1"), basis=["S5-N1", "KD-PERM"])

C("ST-S5-15", S, "Without the permission a different Ship To shows read-only with its hint",
  [signin(CV, WV, extra=" but not 'Work orders → Create & Edit'"), "Have a customer created for this test, \"ST-S5-15 Shop\", with a saved Ship To address " + addr_txt("ST-S5-15 Yard", "515 Ellis Street", "Kelowna", "V1Y 9C8") + ".",
   "Have an Estimate work order for \"ST-S5-15 Shop\" created for this test whose Ship To is \"ST-S5-15 Yard\" (work order ST-S5-15)."],
  wo("ST-S5-15", ["The \"Ship To\" field reads \"ST-S5-15 Yard\" with \"515 Ellis Street, Kelowna\" under it."]) + [
      ("Click the \"Ship To\" field.", ["No list opens: the field is read-only."])],
  R(S, "S5-N1"), basis=["S5-N1", "KD-PERM"])

C("ST-S5-16", S, "A Ship To equal to the customer's own address counts as not different",
  [signin(CV, WV, extra=" but not 'Work orders → Create & Edit'"),
   "Have a customer created for this test, \"ST-S5-16 Shop\", whose own address is 516 Ellis Street, Kelowna, British Columbia V1Y 9C9, Canada, with no Address 2.",
   "Have an Estimate work order for \"ST-S5-16 Shop\" created for this test whose one-off Ship To is \"ST-S5-16 Same\" at \"516, ELLIS street\", Kelowna, British Columbia \"V1Y9C9\" (saved with \"Keep This Address\") (work order ST-S5-16).",
   "Have a second Estimate work order for \"ST-S5-16 Shop\" created for this test whose one-off Ship To is \"ST-S5-16 Other\" at 616 Ellis Street, Kelowna, British Columbia V1Y 9C9 (work order ST-S5-16-2), so a different address shows for comparison."],
  wo("ST-S5-16", ["The card shows no \"Ship To\" field: capitals, commas and spaces are ignored, so it matches the customer's own address."]) + [
      ("Open work order ST-S5-16-2.", ["Work order ST-S5-16-2 opens."]),
      ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S5-16 Other\", read-only."])],
  R(S, "S5-N6", "S5-N1"), basis=["S5-N6", "S5-N1"])

C("ST-S5-17", S, "In history mode a different Ship To shows read-only",
  [P_WO, "Have a customer created for this test, \"ST-S5-17 Shop\", with a saved Ship To address " + addr_txt("ST-S5-17 Yard", "517 Ellis Street", "Kelowna", "V1Y 8D1") + ".",
   "Have an Estimate work order for \"ST-S5-17 Shop\" created for this test whose Ship To is \"ST-S5-17 Yard\" and that has an earlier version to open in history mode (for this test, a line was added after the Ship To was set) (work order ST-S5-17)."],
  [("Open work order ST-S5-17 in history mode on its earlier version.", ["The earlier version of work order ST-S5-17 opens in history mode."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S5-17 Yard\"."]),
   ("Click the \"Ship To\" field.", ["No list opens: the field is read-only."])],
  R(S, "S5-N2"), basis=["S5-N2"])

C("ST-S5-18", S, "In history mode a This customer Ship To is not shown",
  [P_WO, "Have a customer created for this test, \"ST-S5-18 Shop\".",
   "Have an Estimate work order for \"ST-S5-18 Shop\" created for this test whose Ship To reads \"This customer\" and that has an earlier version to open in history mode (for this test, a line was added after creation) (work order ST-S5-18)."],
  [("Open work order ST-S5-18 in history mode on its earlier version.", ["The earlier version opens in history mode."]),
   ("Expand the Customer card.", ["The card shows \"Bill To\" but no \"Ship To\" field."])],
  R(S, "S5-N2"), basis=["S5-N2"])

C("ST-S5-19", S, "On an invoiced work order hovering Ship To shows why it cannot change",
  [signin(CV, WCE, FIN), "Have a customer created for this test, \"ST-S5-19 Shop\", with a saved Ship To address " + addr_txt("ST-S5-19 Yard", "519 Ellis Street", "Kelowna", "V1Y 8D2") + ".",
   "Have a work order for \"ST-S5-19 Shop\" created for this test whose Ship To is \"ST-S5-19 Yard\", invoiced and not paid (work order ST-S5-19)."],
  wo("ST-S5-19", ["The \"Ship To\" field reads \"ST-S5-19 Yard\", read-only."]) + [
      ("Hover over the \"Ship To\" field.", ["A tooltip reads \"This document is invoiced, so its Ship To can no longer change.\""])],
  R(S, "S5-N3"), basis=["S5-N3", "M1"])

C("ST-S5-20", S, "On a paid work order clicking Ship To shows the invoiced error toast",
  [signin(CV, WCE, FIN), "Have a customer created for this test, \"ST-S5-20 Shop\", with a saved Ship To address " + addr_txt("ST-S5-20 Yard", "520 Ellis Street", "Kelowna", "V1Y 8D3") + ".",
   "Have a work order for \"ST-S5-20 Shop\" created for this test whose Ship To is \"ST-S5-20 Yard\", invoiced and paid in full (work order ST-S5-20)."],
  wo("ST-S5-20", ["The \"Ship To\" field reads \"ST-S5-20 Yard\", read-only."]) + [
      ("Click the \"Ship To\" field.", ["A red error toast reads \"This document is invoiced, so its Ship To can no longer change.\"", "No list opens and the field still reads \"ST-S5-20 Yard\"."])],
  R(S, "S5-N3"), basis=["S5-N3", "M1", "T-OPEN"])

C("ST-S5-21", S, "Without Customers Create & Edit Add Address makes a one-off only",
  [signin(CV, WCE, extra=" but not 'Customers → Create & Edit'"),
   "Have a customer created for this test, \"ST-S5-21 Shop\", in Canada, with a saved Ship To address " + addr_txt("ST-S5-21 Yard", "521 Ellis Street", "Kelowna", "V1Y 8D4") + ".",
   "Have an Estimate work order for \"ST-S5-21 Shop\" created for this test (work order ST-S5-21)."],
  wo("ST-S5-21") + [
      ("Click the \"Ship To\" field.", ["\"ST-S5-21 Yard\" is listed with no edit icon."]),
      ("Click \"Add Address\".", ["The Add Address window opens with no \"Save to this customer's Ship To addresses\" box."]),
      ("Fill in Name \"ST-S5-21 Site\", Address 1 \"621 Ellis Street\", City \"Kelowna\", ZIP/Postal Code \"V1Y 8D5\" and State/Province \"British Columbia\".", ["The fields show what was typed."]),
      ("Click \"Save\".", ["The field reads \"ST-S5-21 Site\"."]),
      ("Click the \"Ship To\" field.", ["\"ST-S5-21 Site\" shows as the one-off row, with an edit icon.", "\"ST-S5-21 Yard\" still has no edit icon."])],
  R(S, "S5-N4"), basis=["S5-N4", "KD-PERM"])

C("ST-S5-22", S, "A Counter Sale part sale makes Add Address a one-off",
  [signin(CV, CCE, PCE), "Know which customer is the organization's Counter Sale customer.",
   "Have an open part sale for the Counter Sale customer created for this test (part sale ST-S5-22)."],
  ps("ST-S5-22") + [
      ("Click the \"Ship To\" field.", ["The list shows only the Counter Sale customer's row (\"This customer\") and \"Add Address\"."]),
      ("Click \"Add Address\".", ["The Add Address window opens with no \"Save to this customer's Ship To addresses\" box."]),
      ("Fill in Name \"ST-S5-22 Drop\", Address 1 \"522 Ellis Street\", City \"Kelowna\", ZIP/Postal Code \"V1Y 8D6\" and State/Province \"British Columbia\".", ["The fields show what was typed."]),
      ("Click \"Save\".", ["The field reads \"ST-S5-22 Drop\" and the address is a one-off row for this part sale."])],
  R(S, "S5-N5", "S1-N2", extra="SV-13627"), basis=["S5-N5", "S1-N2"])

C("ST-S5-23", S, "Invoicing in another tab makes a Ship To change fail with the invoiced message",
  [signin(CV, WCE, FIN), "Have a customer created for this test, \"ST-S5-23 Shop\", with two saved Ship To addresses: " + addr_txt("ST-S5-23 Yard", "523 Ellis Street", "Kelowna", "V1Y 8D7") + ", and " + addr_txt("ST-S5-23 Depot", "623 Ellis Street", "Kelowna", "V1Y 8D8") + ".",
   "Have a work order for \"ST-S5-23 Shop\" created for this test whose Ship To is \"ST-S5-23 Yard\", Complete and ready to invoice (work order ST-S5-23)."],
  wo("ST-S5-23") + [
      ("In a second browser tab, open work order ST-S5-23's Finance tab.", ["The Finance tab shows \"Create Invoice\"."]),
      ("Click \"Create Invoice\".", ["The invoice is created."]),
      ("Back in the first tab, without reloading, pick \"ST-S5-23 Depot\" in the \"Ship To\" field.", ["The change is refused with \"This document is invoiced, so its Ship To can no longer change.\""]),
      ("Reload the first tab.", ["Work order ST-S5-23 opens again."]),
      ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S5-23 Yard\"."])],
  R(S, "S5-E2"), basis=["S5-E2", "M1"])

C("ST-S5-24", S, "After the invoice is reversed the Ship To can be changed again",
  [signin(CV, WCE, FIN, "'Work orders → Delete'"), "Have a customer created for this test, \"ST-S5-24 Shop\", with two saved Ship To addresses: " + addr_txt("ST-S5-24 Yard", "524 Ellis Street", "Kelowna", "V1Y 8D9") + ", and " + addr_txt("ST-S5-24 Depot", "624 Ellis Street", "Kelowna", "V1Y 8E1") + ".",
   "Have a work order for \"ST-S5-24 Shop\" created for this test whose Ship To is \"ST-S5-24 Yard\", invoiced, with no payment, deposit or credit applied (so Reverse is allowed) (work order ST-S5-24)."],
  [("Open work order ST-S5-24's Finance tab.", ["The invoice shows."]),
   ("Reverse the invoice.", ["The work order is back to Complete."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S5-24 Yard\" and can be opened."]),
   ("Pick \"ST-S5-24 Depot\" in the \"Ship To\" field.", ["The field reads \"ST-S5-24 Depot\"."])],
  R(S, "S5-N3", extra="SV-13430"), basis=["STATE-REVERSE"])

C("ST-S5-25", S, "A Declined work order's Ship To can still be changed",
  [P_WO, "Have a customer created for this test, \"ST-S5-25 Shop\", with a saved Ship To address " + addr_txt("ST-S5-25 Yard", "525 Ellis Street", "Kelowna", "V1Y 8E2") + ".",
   "Have a work order for \"ST-S5-25 Shop\" created for this test in Declined status, whose Ship To reads \"This customer\" (work order ST-S5-25)."],
  wo("ST-S5-25") + [("Pick \"ST-S5-25 Yard\" in the \"Ship To\" field.", ["The field reads \"ST-S5-25 Yard\": a Declined work order is Open."])],
  R(S, "S5-R3"), basis=["T-OPEN", "S5-PRE"])

C("ST-S5-26", S, "Part sales Create & Edit alone is enough to change a part sale's Ship To",
  [signin(CV, PCE, extra=" but not 'Work orders → Create & Edit'"), "Have a customer created for this test, \"ST-S5-26 Shop\", with a saved Ship To address " + addr_txt("ST-S5-26 Yard", "526 Ellis Street", "Kelowna", "V1Y 8E3") + ".",
   "Have an open part sale for \"ST-S5-26 Shop\" created for this test whose Ship To reads \"This customer\" (part sale ST-S5-26)."],
  ps("ST-S5-26") + [("Pick \"ST-S5-26 Yard\" in the \"Ship To\" field.", ["The field reads \"ST-S5-26 Yard\"."])],
  R(S, "S5-PRE"), basis=["S5-PRE", "KD-PERM"])

C("ST-S5-27", S, "Work orders Create & Edit alone is enough to change a part sale's Ship To",
  [signin(CV, PV, WCE, extra=" but not 'Part sales → Create & Edit'"), "Have a customer created for this test, \"ST-S5-27 Shop\", with a saved Ship To address " + addr_txt("ST-S5-27 Yard", "527 Ellis Street", "Kelowna", "V1Y 8E4") + ".",
   "Have an open part sale for \"ST-S5-27 Shop\" created for this test whose Ship To reads \"This customer\" (part sale ST-S5-27)."],
  ps("ST-S5-27") + [("Pick \"ST-S5-27 Yard\" in the \"Ship To\" field.", ["The field reads \"ST-S5-27 Yard\"."])],
  R(S, "S5-PRE"), basis=["S5-PRE", "KD-PERM"])

C("ST-S5-28", S, "On a phone the Customer card's Ship To can be picked by tapping",
  [P_WO, "Use a phone, or a browser window 390 pixels wide.", "Have a customer created for this test, \"ST-S5-28 Shop\", with a saved Ship To address " + addr_txt("ST-S5-28 Yard", "528 Ellis Street", "Kelowna", "V1Y 8E5") + ".",
   "Have an Estimate work order for \"ST-S5-28 Shop\" created for this test (work order ST-S5-28)."],
  [("Open work order ST-S5-28.", ["Work order ST-S5-28 opens."]),
   ("Tap the Customer card to expand it.", ["The \"Ship To\" field shows under \"Bill To\"."]),
   ("Tap the \"Ship To\" field.", ["The Ship To list opens, two lines per row, within the screen."]),
   ("Tap \"ST-S5-28 Yard\".", ["The field reads \"ST-S5-28 Yard\" with \"528 Ellis Street, Kelowna\" under it."])],
  R(S, "S5-FF"), basis=["S5-FF", "S6-FF"])

C("ST-S5-29", S, "If the Ship To save fails the field keeps its previous value",
  [P_WO, "This check needs the save to fail, which a tester cannot cause from the screen."],
  [("On the Customer card, pick another Ship To while the save fails.", ["The app's standard error toast shows.", "The field keeps its previous value."])],
  R(S, "S5-EH1"), auto=H_FAIL, basis=["S5-EH1"])

# ---------------- Story 6: list and copy ----------------
S = 6
C("ST-S6-01", S, "The work order Ship To list shows every address with its tax",
  [P_WO, "Have a tax created for this test, \"ST-S6-1 HST\" at 12%.",
   "Have a customer created for this test, \"ST-S6-1 Shop\", with two saved Ship To addresses with Taxes \"ST-S6-1 HST\": \"ST-S6-1 Lake Yard\" at 601 Pandosy Street, Kelowna, British Columbia V1Y 1C1, and \"ST-S6-1 Spokane Yard\" at 601 Division Street, Spokane, Washington 99202, United States.",
   "Have an Estimate work order for \"ST-S6-1 Shop\" created for this test whose Ship To is \"ST-S6-1 Lake Yard\" (work order ST-S6-1)."],
  wo("ST-S6-1") + [
      ("Click the \"Ship To\" field.", [
          "The first row reads \"ST-S6-1 Shop\" with \"This customer\" under it.",
          "\"ST-S6-1 Lake Yard\" reads \"Kelowna, BC · ST-S6-1 HST (12%)\" under its name and has a check mark.",
          "\"ST-S6-1 Spokane Yard\" reads \"Spokane, WA · ST-S6-1 HST (12%)\" under its name.",
          "A divider, then \"Add Address\" is the last row."])],
  R(S, "S6-R1", "S6-R2", "S6-R3"), basis=["S6-R1", "S6-R2", "S6-R3"])

C("ST-S6-02", S, "A long saved address name ends in dots and its tax still shows",
  [P_WO, "Have a tax created for this test, \"ST-S6-2 HST\" at 12%.",
   "Have a customer created for this test, \"ST-S6-2 Shop\", with two saved Ship To addresses with Taxes \"ST-S6-2 HST\": \"ST-S6-2 Okanagan Lakeshore Heavy Equipment Marshalling Yard North Gate\" at 602 Pandosy Street, Kelowna, British Columbia V1Y 1C2, and \"ST-S6-2_OKANAGANLAKESHOREHEAVYEQUIPMENTMARSHALLINGYARD&<'>\" at 702 Pandosy Street, Kelowna, British Columbia V1Y 1C3 (no spaces, with special characters).",
   "Have an Estimate work order for \"ST-S6-2 Shop\" created for this test (work order ST-S6-2)."],
  wo("ST-S6-2") + [
      ("Click the \"Ship To\" field.", [
          "Each long name stays on one line and ends in \"…\".",
          "The line under each name wraps if needed, so \"ST-S6-2 HST (12%)\" shows in full on both rows.",
          "No row overlaps the next one and the list does not scroll sideways."])],
  R(S, "S6-R2"), basis=["S6-R2", "L-21"])

C("ST-S6-03", S, "Typing three letters in Name lists other customers' addresses",
  [P_WOC, "Have a customer created for this test, \"ST-S6-3 Shop\", in Canada.",
   "Have another customer created for this test, \"ST-S6-3 Zorvane Haulage\", with its own address 603 Pandosy Street, Kelowna, British Columbia V1Y 1C4.",
   "Have an Estimate work order for \"ST-S6-3 Shop\" created for this test (work order ST-S6-3)."],
  wo("ST-S6-3") + [
      ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
      ("Click \"Add Address\".", ["The Add Address window opens."]),
      ("Type \"zor\" in Name and wait a moment.", ["Suggestions open under Name, headed \"From other customers\".", "\"ST-S6-3 Zorvane Haulage\" is suggested.", "No other field of the window changed."])],
  R(S, "S6-R4", "S6-R5"), basis=["S6-R4", "S6-R5", "Picker"])

C("ST-S6-04", S, "Fewer than three letters show no suggestions",
  [P_CUST := signin(CV, CCE), "Have a customer created for this test, \"ST-S6-4 Shop\", in Canada.",
   "Have another customer created for this test, \"ST-S6-4 Zorvix Freight\"."],
  [("Open the customer page of \"ST-S6-4 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"zo\" in Name and wait a moment.", ["No suggestions show."]),
   ("Type \" \" (a space) after it, so Name reads \"zo \", and wait a moment.", ["No suggestions show: spaces do not count."]),
   ("Type \"r\", so Name reads \"zo r\", and wait a moment.", ["No suggestions show: \"zo r\" matches no word start."]),
   ("Replace Name with \"zor\" and wait a moment.", ["\"ST-S6-4 Zorvix Freight\" is suggested under \"From other customers\"."])],
  R(S, "S6-R5"), basis=["S6-R5"])

C("ST-S6-05", S, "Name suggestions match the start of a word in a customer's name",
  [P_CUST, "Have a customer created for this test, \"ST-S6-5 Shop\", in Canada.",
   "Have seven other customers created for this test, each with its own full address: \"ST-S6-5 Qorvex-Lumtra\", \"ST-S6-5 Wendal/Pirok\", \"ST-S6-5 Hask&Trimo\", \"ST-S6-5 Jolba,Venix\", \"ST-S6-5 Mardo.Kestil\", \"ST-S6-5 (Fennor) Yards\" and \"ST-S6-5 Bradsonix\"."],
  [("Open the customer page of \"ST-S6-5 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"LUMT\" in Name and wait a moment.", ["\"ST-S6-5 Qorvex-Lumtra\" is suggested (after a hyphen, capitals ignored)."]),
   ("Replace Name with \"pirok\" and wait a moment.", ["\"ST-S6-5 Wendal/Pirok\" is suggested (after a slash)."]),
   ("Replace Name with \"trimo\" and wait a moment.", ["\"ST-S6-5 Hask&Trimo\" is suggested (after an ampersand)."]),
   ("Replace Name with \"venix\" and wait a moment.", ["\"ST-S6-5 Jolba,Venix\" is suggested (after a comma)."]),
   ("Replace Name with \"kestil\" and wait a moment.", ["\"ST-S6-5 Mardo.Kestil\" is suggested (after a period)."]),
   ("Replace Name with \"fennor\" and wait a moment.", ["\"ST-S6-5 (Fennor) Yards\" is suggested (after an opening parenthesis)."]),
   ("Replace Name with \"sonix\" and wait a moment.", ["Nothing is suggested: \"sonix\" is inside the word \"Bradsonix\", not at its start."]),
   ("Replace Name with \"bradso\" and wait a moment.", ["\"ST-S6-5 Bradsonix\" is suggested."])],
  R(S, "S6-R6"), basis=["S6-R6"])

C("ST-S6-06", S, "Name suggestions never search streets or cities, or this customer",
  [P_CUST, "Have a customer created for this test, \"ST-S6-6 Pelvarno Shop\", in Canada.",
   "Have another customer created for this test, \"ST-S6-6 Pelvarno Fleet\", whose own address is 606 Vextromor Road, Quilmabay, British Columbia V1Y 1C6."],
  [("Open the customer page of \"ST-S6-6 Pelvarno Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"vextro\" in Name and wait a moment.", ["Nothing is suggested: streets are not searched."]),
   ("Replace Name with \"quilma\" and wait a moment.", ["Nothing is suggested: cities are not searched."]),
   ("Replace Name with \"pelvar\" and wait a moment.", ["\"ST-S6-6 Pelvarno Fleet\" is suggested.", "\"ST-S6-6 Pelvarno Shop\", the customer being edited, is not suggested."])],
  R(S, "S6-R6"), basis=["S6-R6"])

C("ST-S6-07", S, "At most five suggestions, customers A to Z, main address first",
  [P_CUST, "Have a customer created for this test, \"ST-S6-7 Shop\", in Canada.",
   "Have three other customers created for this test, each with its own full address: \"ST-S6-7 Plovric Alpha\", \"ST-S6-7 Plovric Beta\" and \"ST-S6-7 Plovric Gamma\".",
   "\"ST-S6-7 Plovric Alpha\" has two saved Ship To addresses, \"B Yard\" (607 Pandosy Street, Kelowna, British Columbia V1Y 1D7) and \"A Yard\" (707 Pandosy Street, Kelowna, British Columbia V1Y 1E7). \"ST-S6-7 Plovric Beta\" has one, \"C Yard\" (807 Pandosy Street, Kelowna, British Columbia V1Y 1F7). That makes 6 matching addresses."],
  [("Open the customer page of \"ST-S6-7 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"plovric\" in Name and wait a moment.", [
       "Exactly 5 suggestions show, in this order: \"ST-S6-7 Plovric Alpha\", \"ST-S6-7 Plovric Alpha · A Yard\", \"ST-S6-7 Plovric Alpha · B Yard\", \"ST-S6-7 Plovric Beta\", \"ST-S6-7 Plovric Beta · C Yard\".",
       "\"ST-S6-7 Plovric Gamma\", the sixth match, is not shown."])],
  R(S, "S6-R7"), basis=["S6-R7"])

C("ST-S6-08", S, "Each suggestion shows the customer in bold and the address in gray",
  [signin(CV, CCE, WCE), "Have a tax created for this test, \"ST-S6-8 HST\" at 12%.", "Have a customer created for this test, \"ST-S6-8 Shop\", in Canada.",
   "Have another customer created for this test, \"ST-S6-8 Trelvigo Marine\", whose own address is 608 Pandosy Street, Kelowna, British Columbia V1Y 1G8, and which has a saved Ship To address \"Drop Ship Location\" at 422 Macaw Avenue, Vancouver, British Columbia V5K 1G8 with Taxes \"ST-S6-8 HST\"."],
  [("Open the customer page of \"ST-S6-8 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"trelv\" in Name and wait a moment.", [
       "The first suggestion's line 1 reads \"ST-S6-8 Trelvigo Marine\" in bold; its line 2, in gray, reads \"608 Pandosy Street, Kelowna, BC\" with no tax.",
       "The second suggestion's line 1 reads \"ST-S6-8 Trelvigo Marine · Drop Ship Location\"; its line 2, in gray, reads \"422 Macaw Avenue, Vancouver, BC · Tax: ST-S6-8 HST (12%)\"."])],
  R(S, "S6-R8"), basis=["S6-R8"])

C("ST-S6-09", S, "A long suggestion cuts line 1 with dots and wraps line 2",
  [P_CUST, "Have a customer created for this test, \"ST-S6-9 Shop\", in Canada.",
   "Have another customer created for this test, \"ST-S6-9 Brovantis Okanagan Valley Commercial Transport and Heavy Haul Limited\", whose own address is 6090 Okanagan Valley Industrial Park Boulevard Northeast, Kelowna, British Columbia V1Y 1H9."],
  [("Open the customer page of \"ST-S6-9 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"brovan\" in Name and wait a moment.", ["Line 1 stays on one line and ends in \"…\".", "Line 2 wraps onto more lines and shows the whole address, ending in \"Kelowna, BC\"."])],
  R(S, "S6-R8"), basis=["S6-R8", "L-21"])


def copy_case(key, title, where, steps_after, refs, basis, pre_extra=None, perms=None):
    pre = [perms or signin(CV, CCE, WCE), "Have a tax created for this test, \"ST-HST-COPY\" at 12%, if it does not exist yet.",
           f"Have a customer created for this test, \"{key.replace('ST-', 'ST-')} Shop\", in Canada."]
    return pre


C("ST-S6-10", S, "Picking a saved-address suggestion fills every field and its tax",
  [signin(CV, CCE, WCE), "Have a tax created for this test, \"ST-S6-10 HST\" at 12%.", "Have a customer created for this test, \"ST-S6-10 Shop\", in Canada.",
   "Have another customer created for this test, \"ST-S6-10 Abvorne Harvesting\", with a saved Ship To address \"Drop Ship Location\" at 422 Macaw Avenue, Address 2 \"Dock 3\", Vancouver, British Columbia V5K 2J1, Contact Phone 604-555-0110, Taxes \"ST-S6-10 HST\"."],
  [("Open the customer page of \"ST-S6-10 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"abvo\" in Name and wait a moment.", ["\"ST-S6-10 Abvorne Harvesting · Drop Ship Location\" is suggested."]),
   ("Click that suggestion.", [
       "Name reads \"Drop Ship Location\".",
       "Address 1 \"422 Macaw Avenue\", Address 2 \"Dock 3\", City \"Vancouver\", State/Province \"British Columbia\", ZIP/Postal Code \"V5K 2J1\", Country \"Canada\" and the Contact Phone are filled in.",
       "Taxes reads \"ST-S6-10 HST (12%)\".",
       "A gray line under Name reads \"Copied from ST-S6-10 Abvorne Harvesting. Edit anything; ST-S6-10 Abvorne Harvesting won't change.\""]),
   ("Change City to \"Burnaby\".", ["City reads \"Burnaby\": the fields stay editable. The \"Copied from\" line still shows."])],
  R(S, "S6-R9", "S6-R12", "S3-R19", extra="SV-13629"), basis=["S6-R9", "S6-R12", "S3-R19", "Picker"])

C("ST-S6-11", S, "Picking a customer's main address uses its name and brings no tax",
  [signin(CV, CCE, WCE), "Have a customer created for this test, \"ST-S6-11 Shop\", in Canada.",
   "Have another customer created for this test, \"ST-S6-11 Calverdo Logistics\", whose own address is 611 Pandosy Street, Kelowna, British Columbia V1Y 2K1, with its Taxes set in Edit Customer to any tax other than \"Default Tax Settings\"."],
  [("Open the customer page of \"ST-S6-11 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"calver\" in Name and wait a moment.", ["\"ST-S6-11 Calverdo Logistics\" is suggested."]),
   ("Click that suggestion.", ["Name reads \"ST-S6-11 Calverdo Logistics\".", "Address 1 \"611 Pandosy Street\", City \"Kelowna\", State/Province \"British Columbia\" and ZIP/Postal Code \"V1Y 2K1\" are filled in.", "Taxes reads \"Default Tax Settings\": a main address brings no tax."]),
   ("Clear Name.", ["The \"Copied from ST-S6-11 Calverdo Logistics\" line goes away."])],
  R(S, "S6-R9", "S6-R12"), basis=["S6-R9", "S6-R12"])

C("ST-S6-12", S, "A copied address on a work order is a one-off and takes its tax",
  [signin(CV, CCE, WCE, FIN), "Work at a location whose own tax rate is 5%.", "Have a tax created for this test, \"ST-S6-12 HST\" at 12%.",
   "Have a customer created for this test, \"ST-S6-12 Shop\", in Canada, with Taxes on \"Default Tax Settings\" and no saved Ship To addresses.",
   "Have another customer created for this test, \"ST-S6-12 Dravelle Farms\", with a saved Ship To address \"Grain Yard\" at 612 Pandosy Street, Kelowna, British Columbia V1Y 2K2 with Taxes \"ST-S6-12 HST\".",
   "Have an Estimate work order for \"ST-S6-12 Shop\" created for this test with one line carrying one part sold at $100.00, and no labor, fees or shop supplies (work order ST-S6-12)."],
  wo("ST-S6-12") + [
      ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
      ("Click \"Add Address\".", ["The Add Address window opens."]),
      ("Untick \"Save to this customer's Ship To addresses\".", ["The box is unticked."]),
      ("Type \"drav\" in Name and wait a moment.", ["\"ST-S6-12 Dravelle Farms · Grain Yard\" is suggested."]),
      ("Click that suggestion.", ["Every field is filled and Taxes reads \"ST-S6-12 HST (12%)\"."]),
      ("Click \"Save\".", ["The field reads \"Grain Yard\" with \"612 Pandosy Street, Kelowna\" under it.", "A toast reads \"Tax changed to ST-S6-12 HST (12%).\""]),
      ("Open the Finance tab.", ["The estimate's tax is $12.00 (12% of $100.00) and the total is $112.00 ($100.00 + $12.00)."]),
      ("Open the customer page of \"ST-S6-12 Dravelle Farms\".", ["The customer page opens."]),
      ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
      ("Click the \"Ship To\" field.", ["\"Grain Yard\" is still listed at 612 Pandosy Street with its tax: the other customer did not change."])],
  R(S, "S6-R10", "S6-R11", "S9-R2", "S9-R4", extra="SV-13635"), basis=["S6-R10", "S6-R11", "S9-R2", "S9-R4"])

C("ST-S6-13", S, "A copied address with the box ticked is saved to this customer",
  [signin(CV, CCE, WCE), "Have a customer created for this test, \"ST-S6-13 Shop\", in Canada, with no saved Ship To addresses.",
   "Have another customer created for this test, \"ST-S6-13 Ostrelli Timber\", with a saved Ship To address \"Mill Gate\" at 613 Pandosy Street, Kelowna, British Columbia V1Y 2K3.",
   "Have an Estimate work order for \"ST-S6-13 Shop\" created for this test (work order ST-S6-13)."],
  wo("ST-S6-13") + [
      ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
      ("Click \"Add Address\".", ["The Add Address window opens with the save box ticked."]),
      ("Type \"ostrel\" in Name and wait a moment.", ["\"ST-S6-13 Ostrelli Timber · Mill Gate\" is suggested."]),
      ("Click that suggestion.", ["Every field is filled from it."]),
      ("Click \"Save\".", ["The field reads \"Mill Gate\"."]),
      ("Open the customer page of \"ST-S6-13 Shop\".", ["The customer page opens."]),
      ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
      ("Click the \"Ship To\" field.", ["\"Mill Gate\" is listed as a saved address of \"ST-S6-13 Shop\"."])],
  R(S, "S6-R10"), basis=["S6-R10"])

C("ST-S6-14", S, "A copy in Edit Customer is held and dropped when the window is cancelled",
  [P_CUST, "Have a customer created for this test, \"ST-S6-14 Shop\", in Canada, with no saved Ship To addresses.",
   "Have another customer created for this test, \"ST-S6-14 Ruvelton Grain\", with a saved Ship To address \"Silo Road\" at 614 Pandosy Street, Kelowna, British Columbia V1Y 2K4."],
  [("Open the customer page of \"ST-S6-14 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"ruvel\" in Name and wait a moment.", ["\"ST-S6-14 Ruvelton Grain · Silo Road\" is suggested."]),
   ("Click that suggestion.", ["Every field is filled from it."]),
   ("Click \"Save\" in the Add Address window.", ["\"Silo Road\" is listed in the Ship To list."]),
   ("Click \"Cancel\" in the Edit Customer window.", ["A confirmation asks \"Are you sure you want to close this dialog?\"."]),
   ("Confirm closing.", ["The window closes."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["\"Silo Road\" is not listed: nothing was saved."])],
  R(S, "S6-R10", "S1-R6", "S1-R7", extra="SV-13627"), basis=["S6-R10", "S1-R6", "S1-R7"])

C("ST-S6-15", S, "Editing a copied address never changes the other customer",
  [P_CUST, "Have a customer created for this test, \"ST-S6-15 Shop\", in Canada.",
   "Have another customer created for this test, \"ST-S6-15 Quenmar Docks\", with a saved Ship To address \"Pier 2\" at 615 Pandosy Street, Kelowna, British Columbia V1Y 2K5."],
  [("Open the customer page of \"ST-S6-15 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"quenm\" in Name and wait a moment.", ["\"ST-S6-15 Quenmar Docks · Pier 2\" is suggested."]),
   ("Click that suggestion.", ["Every field is filled from it."]),
   ("Change Name to \"ST-S6-15 Pier 2 Copy\".", ["Name reads \"ST-S6-15 Pier 2 Copy\"."]),
   ("Change Address 1 to \"715 Pandosy Street\".", ["Address 1 reads \"715 Pandosy Street\"."]),
   ("Click \"Save\" in the Add Address window.", ["\"ST-S6-15 Pier 2 Copy\" is listed."]),
   ("Click \"Save\" in the Edit Customer window.", ["The window closes."]),
   ("Open the customer page of \"ST-S6-15 Quenmar Docks\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["\"Pier 2\" is listed, still at 615 Pandosy Street: the other customer did not change."])],
  R(S, "S6-R11"), basis=["S6-R11"])

C("ST-S6-16", S, "Enter or Tab keeps the typed Name and closes the suggestions",
  [P_CUST, "Have a customer created for this test, \"ST-S6-16 Shop\", in Canada.", "Have another customer created for this test, \"ST-S6-16 Halvorin Haul\"."],
  [("Open the customer page of \"ST-S6-16 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"halvo\" in Name and wait a moment.", ["The suggestions open and none is highlighted."]),
   ("Press Enter.", ["The suggestions close and Name still reads \"halvo\"; no other field is filled."]),
   ("Type \"r\", so Name reads \"halvor\", and wait a moment.", ["The suggestions open again."]),
   ("Press Tab.", ["The suggestions close, Name still reads \"halvor\" and the cursor moves to the next field."])],
  R(S, "S6-R13"), basis=["S6-R13"])

C("ST-S6-17", S, "Arrow keys highlight a suggestion and Enter picks it",
  [P_CUST, "Have a customer created for this test, \"ST-S6-17 Shop\", in Canada.", "Have another customer created for this test, \"ST-S6-17 Kemrado Trucking\", with its own full address 617 Pandosy Street, Kelowna, British Columbia V1Y 2K7."],
  [("Open the customer page of \"ST-S6-17 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"kemra\" in Name and wait a moment.", ["\"ST-S6-17 Kemrado Trucking\" is suggested, not highlighted."]),
   ("Press Arrow Down.", ["\"ST-S6-17 Kemrado Trucking\" is highlighted."]),
   ("Press Enter.", ["The suggestion is picked: Name reads \"ST-S6-17 Kemrado Trucking\" and Address 1 reads \"617 Pandosy Street\"."])],
  R(S, "S6-R13"), basis=["S6-R13"])

C("ST-S6-18", S, "Escape closes the suggestions, not the Add Address window",
  [P_CUST, "Have a customer created for this test, \"ST-S6-18 Shop\", in Canada.", "Have another customer created for this test, \"ST-S6-18 Pimsoro Lines\"."],
  [("Open the customer page of \"ST-S6-18 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"pimso\" in Name and wait a moment.", ["The suggestions open."]),
   ("Press Escape.", ["The suggestions close.", "The Add Address window stays open with Name reading \"pimso\"."])],
  R(S, "S6-R13"), basis=["S6-R13"])

C("ST-S6-19", S, "An address this customer already has is never suggested",
  [P_CUST, "Have a customer created for this test, \"ST-S6-19 Shop\", in Canada, with a saved Ship To address \"ST-S6-19 Yard\" at 619 Pandosy Street, Kelowna, British Columbia V1Y 2K9.",
   "Have another customer created for this test, \"ST-S6-19 Velmora Freight\", with two saved Ship To addresses: \"Same Yard\" at \"619 PANDOSY street\", Kelowna, British Columbia \"V1Y2K9\", and \"Other Yard\" at 719 Pandosy Street, Kelowna, British Columbia V1Y 2L9."],
  [("Open the customer page of \"ST-S6-19 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"velmo\" in Name and wait a moment.", ["\"ST-S6-19 Velmora Freight · Other Yard\" is suggested.", "\"ST-S6-19 Velmora Freight · Same Yard\" is not suggested: it matches an address this customer already has."])],
  R(S, "S6-N1"), basis=["S6-N1"])

C("ST-S6-20", S, "A customer whose main address has no postal code is not suggested",
  [P_CUST, "Have a customer created for this test, \"ST-S6-20 Shop\", in Canada.",
   "Have two other customers created for this test: \"ST-S6-20 Nozarel Fleet\", whose own address has no ZIP/Postal Code, and \"ST-S6-20 Nozarel Yards\", whose own address is complete (620 Pandosy Street, Kelowna, British Columbia V1Y 2M1)."],
  [("Open the customer page of \"ST-S6-20 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"nozar\" in Name and wait a moment.", ["\"ST-S6-20 Nozarel Yards\" is suggested.", "\"ST-S6-20 Nozarel Fleet\" is not suggested: its main address has no postal code."])],
  R(S, "S6-N2"), basis=["S6-N2"])

C("ST-S6-21", S, "A main address with a region outside its country's list is not suggested",
  [P_CUST, "This check needs a customer whose own address holds a State/Province outside its country's list, which only older data can hold."],
  [("In Add Address, type the start of that customer's name in Name.", ["That customer's main address is not suggested."])],
  R(S, "S6-N2"), auto=H_OLD, basis=["S6-N2"])

C("ST-S6-22", S, "Without Work orders Create & Edit a copied address brings no tax",
  [signin(CV, CCE, extra=" but not 'Work orders → Create & Edit'"), "Have a tax created for this test, \"ST-S6-22 HST\" at 12%.",
   "Have a customer created for this test, \"ST-S6-22 Shop\", in Canada.",
   "Have another customer created for this test, \"ST-S6-22 Zelvanto Marine\", with a saved Ship To address \"Boat Yard\" at 622 Pandosy Street, Kelowna, British Columbia V1Y 2M2 with Taxes \"ST-S6-22 HST\"."],
  [("Open the customer page of \"ST-S6-22 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"zelvan\" in Name and wait a moment.", ["\"ST-S6-22 Zelvanto Marine · Boat Yard\" is suggested."]),
   ("Click that suggestion.", ["Name, Address 1, City, State/Province and ZIP/Postal Code are filled in.", "Taxes stays on \"Default Tax Settings\", disabled: the copy brought no tax."])],
  R(S, "S6-N3"), basis=["S6-N3"])

C("ST-S6-23", S, "If the suggestions cannot load Name still works as a plain field",
  [P_CUST, "This check needs the suggestions to fail to load, which a tester cannot cause from the screen."],
  [("In Add Address, type three letters in Name while the suggestions cannot load.", ["Nothing shows under Name.", "Name keeps the typed text and the address can be saved."])],
  R(S, "S6-EH1"), auto=H_LOAD, basis=["S6-EH1"])

C("ST-S6-24", S, "Another organization's customers are never suggested",
  [P_CUST, "Have access to a second organization with a customer named \"ST-S6-24 Wexmoral Other Org\".",
   "In the organization under test, have a customer created for this test, \"ST-S6-24 Shop\", in Canada, and another customer \"ST-S6-24 Wexmoral Fleet\" with a full address."],
  [("In the organization under test, open the customer page of \"ST-S6-24 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"wexmor\" in Name and wait a moment.", ["\"ST-S6-24 Wexmoral Fleet\" is suggested.", "\"ST-S6-24 Wexmoral Other Org\" is not suggested."])],
  R(S, "S6-R6", extra="SV-13851"), auto=HQ(9), basis=["VT-SV-13851"])

C("ST-S6-25", S, "A saved address with no tax shows its city line in the list",
  [P_WO, "Have a customer created for this test, \"ST-S6-25 Shop\", with a saved Ship To address \"ST-S6-25 Yard\" at 625 Pandosy Street, Kelowna, British Columbia V1Y 2M5 with Taxes \"Default Tax Settings\".",
   "Have an Estimate work order for \"ST-S6-25 Shop\" created for this test (work order ST-S6-25)."],
  wo("ST-S6-25") + [("Click the \"Ship To\" field.", ["\"ST-S6-25 Yard\" shows \"Kelowna, BC\" under its name, with the tax part as the PO's answer to question 13 says."])],
  R(S, "S6-R2"), auto=HQ(13), basis=["S6-R2"])

# ---------------- Story 7: asset ----------------
S = 7
P_AS = signin(CV, CCE, extra=" and can open New Asset and Edit Asset")
C("ST-S7-01", S, "Edit Asset shows Ship To reading This customer with its help line",
  [P_AS, "Have a customer created for this test, \"ST-S7-1 Shop\", with an asset \"ST-S7-1 Unit\" and no saved Ship To addresses."],
  [("Open asset \"ST-S7-1 Unit\".", ["The asset page opens. Its details show no \"Ship To:\" line."]),
   ("Open Edit Asset.", ["A \"Ship To\" field reads \"This customer\".", "Under it the help line reads \"New work orders and part sales with this asset ship to this address. Existing ones don't change.\""])],
  R(S, "S7-R1", "S7-R2", "S7-R8"), basis=["S7-R1", "S7-R2", "S7-R8", "REL-3"])

C("ST-S7-02", S, "New Asset shows Ship To reading This customer with its help line",
  [P_AS, "Have a customer created for this test, \"ST-S7-2 Shop\"."],
  [("Open the customer page of \"ST-S7-2 Shop\".", ["The customer page opens."]),
   ("Open New Asset from the customer page.", ["A \"Ship To\" field reads \"This customer\" with the help line \"New work orders and part sales with this asset ship to this address. Existing ones don't change.\""])],
  R(S, "S7-R1", "S7-R2"), basis=["S7-R1", "S7-R2", "REL-3"])

C("ST-S7-03", S, "The asset list names the customer's default beside This customer",
  [P_AS, "Have a customer created for this test, \"ST-S7-3 Shop\", with an asset \"ST-S7-3 Unit\" and two saved Ship To addresses, \"ST-S7-3 Penticton Site\" (703 Main Street, Penticton, British Columbia V2A 3B3), its default Ship To, and \"ST-S7-3 Vernon Yard\" (803 Main Street, Vernon, British Columbia V1T 3B3)."],
  [("Open asset \"ST-S7-3 Unit\".", ["The asset page opens."]),
   ("Open Edit Asset.", ["The \"Ship To\" field reads \"This customer\"."]),
   ("Click the \"Ship To\" field.", [
       "The first row reads \"ST-S7-3 Shop\" with \"This customer · ST-S7-3 Penticton Site\" under it.",
       "\"ST-S7-3 Penticton Site\" and \"ST-S7-3 Vernon Yard\" follow, with no edit icon on either.",
       "\"Add Address\" is the last row."])],
  R(S, "S7-R3", "S7-R6"), basis=["S7-R3", "S7-R6"])

C("ST-S7-04", S, "Saving an asset's Ship To shows it on the asset page after Drivetrain",
  [P_AS, "Have a customer created for this test, \"ST-S7-4 Shop\", with an asset \"ST-S7-4 Unit\" and a saved Ship To address \"ST-S7-4 Vernon Home Yard\" (704 Main Street, Vernon, British Columbia V1T 3B4)."],
  [("Open asset \"ST-S7-4 Unit\".", ["The asset page opens."]),
   ("Open Edit Asset.", ["The \"Ship To\" field reads \"This customer\"."]),
   ("Pick \"ST-S7-4 Vernon Home Yard\" in the \"Ship To\" field.", ["The field reads \"ST-S7-4 Vernon Home Yard\"."]),
   ("Click \"Save\".", ["The window closes.", "The asset details show \"Ship To: ST-S7-4 Vernon Home Yard\" right after Drivetrain."])],
  R(S, "S7-R1", "S7-R8"), basis=["S7-R1", "S7-R8"])

C("ST-S7-05", S, "Add Address in Edit Asset is saved to the customer with the asset's Save",
  [P_AS, "Have a customer created for this test, \"ST-S7-5 Shop\", in Canada, with an asset \"ST-S7-5 Unit\" and no saved Ship To addresses."],
  [("Open asset \"ST-S7-5 Unit\".", ["The asset page opens."]),
   ("Open Edit Asset.", ["The Edit Asset window opens."]),
   ("Click the \"Ship To\" field.", ["The list shows the customer row and \"Add Address\"."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Fill in Name \"ST-S7-5 Fort Smith Job Site\", Address 1 \"88 McDougal Road\", City \"Fort Smith\", ZIP/Postal Code \"X0E 0P0\" and State/Province \"Northwest Territories\".", ["The fields show what was typed."]),
   ("Click \"Save\" in the Add Address window.", ["The field reads \"ST-S7-5 Fort Smith Job Site\"."]),
   ("Click \"Save\" in the Edit Asset window.", ["The asset details show \"Ship To: ST-S7-5 Fort Smith Job Site\"."]),
   ("Open the customer page of \"ST-S7-5 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["\"ST-S7-5 Fort Smith Job Site\" is a saved address of the customer."])],
  R(S, "S7-R5"), basis=["S7-R5"])

C("ST-S7-06", S, "Add Address in Edit Asset is dropped when the asset is not saved",
  [P_AS, "Have a customer created for this test, \"ST-S7-6 Shop\", in Canada, with an asset \"ST-S7-6 Unit\" and no saved Ship To addresses."],
  [("Open asset \"ST-S7-6 Unit\".", ["The asset page opens."]),
   ("Open Edit Asset.", ["The Edit Asset window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Fill in Name \"ST-S7-6 Site\", Address 1 \"706 Main Street\", City \"Vernon\", ZIP/Postal Code \"V1T 3B6\" and State/Province \"British Columbia\".", ["The fields show what was typed."]),
   ("Click \"Save\" in the Add Address window.", ["The field reads \"ST-S7-6 Site\"."]),
   ("Click \"Cancel\" in the Edit Asset window.", ["The window closes (after a confirmation, if one is shown)."]),
   ("Open the customer page of \"ST-S7-6 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["\"ST-S7-6 Site\" is not a saved address: nothing was saved."])],
  R(S, "S7-R5"), basis=["S7-R5"])

C("ST-S7-07", S, "A held address in Edit Asset has an edit icon that opens Edit Address with Delete",
  [P_AS, "Have a customer created for this test, \"ST-S7-7 Shop\", in Canada, with an asset \"ST-S7-7 Unit\"."],
  [("Open asset \"ST-S7-7 Unit\".", ["The asset page opens."]),
   ("Open Edit Asset.", ["The Edit Asset window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Fill in Name \"ST-S7-7 Site\", Address 1 \"707 Main Street\", City \"Vernon\", ZIP/Postal Code \"V1T 3B7\" and State/Province \"British Columbia\".", ["The fields show what was typed."]),
   ("Click \"Save\" in the Add Address window.", ["The field reads \"ST-S7-7 Site\"."]),
   ("Click the \"Ship To\" field.", ["\"ST-S7-7 Site\" is listed with a check mark and an edit icon."]),
   ("Click the edit icon of \"ST-S7-7 Site\".", ["The \"Edit Address\" window opens with a red \"Delete\" at the bottom left."])],
  R(S, "S7-R6", "S3-R14", extra="SV-13629"), basis=["S7-R6", "S3-R14"])

C("ST-S7-08", S, "A copied address in Edit Asset becomes the asset's Ship To",
  [P_AS, "Have a customer created for this test, \"ST-S7-8 Shop\", in Canada, with an asset \"ST-S7-8 Unit\".",
   "Have another customer created for this test, \"ST-S7-8 Brelvoni Yards\", with a saved Ship To address \"Bear Creek Yard\" at 708 Main Street, Kelowna, British Columbia V1Y 3B8."],
  [("Open asset \"ST-S7-8 Unit\".", ["The asset page opens."]),
   ("Open Edit Asset.", ["The Edit Asset window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"brelvo\" in Name and wait a moment.", ["\"ST-S7-8 Brelvoni Yards · Bear Creek Yard\" is suggested under \"From other customers\"."]),
   ("Click that suggestion.", ["Every field is filled from it."]),
   ("Click \"Save\" in the Add Address window.", ["The field reads \"Bear Creek Yard\"."]),
   ("Click \"Save\" in the Edit Asset window.", ["The asset details show \"Ship To: Bear Creek Yard\"."])],
  R(S, "S7-R5", "S6-R10", extra="SV-13632"), basis=["S7-R5", "S6-R10"])

C("ST-S7-09", S, "Without Customers Create & Edit an asset's Ship To can only be picked",
  [signin(CV, WCE, extra=", can open Edit Asset and does not have 'Customers → Create & Edit'"),
   "Have a customer created for this test, \"ST-S7-9 Shop\", with an asset \"ST-S7-9 Unit\" and a saved Ship To address \"ST-S7-9 Yard\" (709 Main Street, Vernon, British Columbia V1T 3B9)."],
  [("Open asset \"ST-S7-9 Unit\".", ["The asset page opens."]),
   ("Open Edit Asset.", ["The \"Ship To\" field shows."]),
   ("Click the \"Ship To\" field.", ["The list shows the customer row and \"ST-S7-9 Yard\", with no edit icon and no \"Add Address\"."]),
   ("Pick \"ST-S7-9 Yard\".", ["The field reads \"ST-S7-9 Yard\"."]),
   ("Click \"Save\".", ["The asset details show \"Ship To: ST-S7-9 Yard\"."])],
  R(S, "S7-R1a", "S7-N2", "S6-N4", extra="SV-13632"), basis=["S7-R1a", "S7-N2", "S6-N4", "KD-PERM"])

C("ST-S7-10", S, "The asset's Ship To field is hidden when there is nothing to pick",
  [signin(CV, WCE, extra=", can open Edit Asset and does not have 'Customers → Create & Edit'"),
   "Have a customer created for this test, \"ST-S7-10 Shop\", with no saved Ship To addresses and an asset \"ST-S7-10 Unit\" with no Ship To."],
  [("Open asset \"ST-S7-10 Unit\".", ["The asset page opens."]),
   ("Open Edit Asset.", ["The Edit Asset window shows no \"Ship To\" field."])],
  R(S, "S7-N1"), basis=["S7-N1"])

C("ST-S7-11", S, "An asset moved to another customer has no Ship To for the new customer",
  [signin(CV, CCE, WCE, extra=" and can open Edit Asset"),
   "Have two customers created for this test, \"ST-S7-11 Old\", with a saved Ship To address \"ST-S7-11 Old Yard\" (711 Main Street, Vernon, British Columbia V1T 4A1), and \"ST-S7-11 New\".",
   "\"ST-S7-11 Old\" has an asset \"ST-S7-11 Unit\" whose Ship To is \"ST-S7-11 Old Yard\".",
   "Have an Estimate work order for \"ST-S7-11 Old\" on \"ST-S7-11 Unit\" created for this test (work order ST-S7-11)."],
  [("Open work order ST-S7-11.", ["Work order ST-S7-11 opens."]),
   ("Click \"Change Customer\" (the two arrows at the top right of the Customer card).", ["The customer picker opens."]),
   ("Pick \"ST-S7-11 New\".", ["\"ST-S7-11 New\" is picked."]),
   ("Confirm the change.", ["The work order's customer is \"ST-S7-11 New\" and asset \"ST-S7-11 Unit\" now belongs to it."]),
   ("Open asset \"ST-S7-11 Unit\".", ["The asset details show no \"Ship To:\" line."]),
   ("Open Edit Asset.", ["The \"Ship To\" field reads \"This customer\"."])],
  R(S, "S7-N3"), basis=["S7-N3"])

C("ST-S7-12", S, "Changing an asset's Ship To never changes an existing work order",
  [signin(CV, CCE, WCE, extra=" and can open Edit Asset"),
   "Have a customer created for this test, \"ST-S7-12 Shop\", with an asset \"ST-S7-12 Unit\" and two saved Ship To addresses, \"ST-S7-12 Yard\" (712 Main Street, Vernon, British Columbia V1T 4A2) and \"ST-S7-12 Depot\" (812 Main Street, Vernon, British Columbia V1T 4B2).",
   "\"ST-S7-12 Unit\" has Ship To \"ST-S7-12 Yard\".",
   "Have an Estimate work order for \"ST-S7-12 Shop\" on \"ST-S7-12 Unit\" created for this test whose Ship To is \"ST-S7-12 Yard\" (work order ST-S7-12)."],
  [("Open asset \"ST-S7-12 Unit\".", ["The asset page opens."]),
   ("Open Edit Asset.", ["The \"Ship To\" field reads \"ST-S7-12 Yard\"."]),
   ("Pick \"ST-S7-12 Depot\" in the \"Ship To\" field.", ["The field reads \"ST-S7-12 Depot\"."]),
   ("Click \"Save\".", ["The asset details show \"Ship To: ST-S7-12 Depot\"."]),
   ("Open work order ST-S7-12.", ["Work order ST-S7-12 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field still reads \"ST-S7-12 Yard\"."])],
  R(S, "S7-N4", "S8-N1", extra="SV-13634"), basis=["S7-N4", "S8-N1"])

C("ST-S7-13", S, "Deleting a saved address puts its assets back on This customer",
  [signin(CV, CCE, extra=" and can open Edit Asset"),
   "Have a customer created for this test, \"ST-S7-13 Shop\", with a saved Ship To address \"ST-S7-13 Yard\" (713 Main Street, Vernon, British Columbia V1T 4A3) used by no work order or part sale, and two assets, \"ST-S7-13 Unit A\" and \"ST-S7-13 Unit B\", each with Ship To \"ST-S7-13 Yard\"."],
  [("Open the customer page of \"ST-S7-13 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click the edit icon of \"ST-S7-13 Yard\".", ["The Edit Address window opens."]),
   ("Click \"Delete\".", ["The delete confirmation shows."]),
   ("Confirm the delete.", ["\"ST-S7-13 Yard\" leaves the list."]),
   ("Click \"Save\" in the Edit Customer window.", ["The window closes."]),
   ("Open asset \"ST-S7-13 Unit A\".", ["The asset details show no \"Ship To:\" line."]),
   ("Open Edit Asset.", ["The \"Ship To\" field reads \"This customer\"."]),
   ("Close Edit Asset.", ["The window closes."]),
   ("Open asset \"ST-S7-13 Unit B\".", ["The asset details show no \"Ship To:\" line."])],
  R(S, "S7-R9", "S10-R7", extra="SV-13636"), basis=["S7-R9"])

C("ST-S7-14", S, "Merging assets keeps the destination's Ship To",
  [signin(CV, CCE, extra=" and can merge assets"),
   "Have a customer created for this test, \"ST-S7-14 Shop\", with two saved Ship To addresses, \"ST-S7-14 Keep Yard\" (714 Main Street, Vernon, British Columbia V1T 4A4) and \"ST-S7-14 Drop Yard\" (814 Main Street, Vernon, British Columbia V1T 4B4).",
   "\"ST-S7-14 Shop\" has two assets: \"ST-S7-14 Destination\" with Ship To \"ST-S7-14 Keep Yard\", and \"ST-S7-14 Merged\" with Ship To \"ST-S7-14 Drop Yard\"."],
  [("Merge asset \"ST-S7-14 Merged\" into \"ST-S7-14 Destination\" with the asset merge.", ["The merge completes and \"ST-S7-14 Destination\" remains."]),
   ("Open asset \"ST-S7-14 Destination\".", ["The asset details show \"Ship To: ST-S7-14 Keep Yard\"."])],
  R(S, "S7-R10"), basis=["S7-R10"])

C("ST-S7-15", S, "Merging into an asset with no Ship To takes the merged asset's",
  [signin(CV, CCE, extra=" and can merge assets"),
   "Have a customer created for this test, \"ST-S7-15 Shop\", with a saved Ship To address \"ST-S7-15 Yard\" (715 Main Street, Vernon, British Columbia V1T 4A5).",
   "\"ST-S7-15 Shop\" has two assets: \"ST-S7-15 Destination\" with no Ship To, and \"ST-S7-15 Merged\" with Ship To \"ST-S7-15 Yard\"."],
  [("Merge asset \"ST-S7-15 Merged\" into \"ST-S7-15 Destination\" with the asset merge.", ["The merge completes and \"ST-S7-15 Destination\" remains."]),
   ("Open asset \"ST-S7-15 Destination\".", ["The asset details show \"Ship To: ST-S7-15 Yard\"."])],
  R(S, "S7-R10"), basis=["S7-R10"])

C("ST-S7-16", S, "If the asset's save fails its new addresses are not kept",
  [P_AS, "This check needs the asset's save to fail, which a tester cannot cause from the screen."],
  [("In Edit Asset, add a Ship To address and click \"Save\" while the asset save fails.", ["The added address is not saved to the customer."])],
  R(S, "S7-R7"), auto=H_FAIL, basis=["S7-R7"])

C("ST-S7-17", S, "Pointing an asset at another customer's address is refused",
  [P_AS, "This check needs a save request naming another customer's address, which the asset window never offers."],
  [("Send an asset save whose Ship To is a saved address of a different customer.", ["Refused with \"Choose one of this customer's saved Ship To addresses, or This customer.\""])],
  R(S, "S7-EH1", "S7-R4"), auto=H_SERVER, basis=["S7-EH1", "S7-R4", "Asset"])

C("ST-S7-18", S, "Without Customers Create & Edit the server refuses adding an address",
  [signin(CV, WCE, extra=", can open Edit Asset and does not have 'Customers → Create & Edit'"), "This check needs a request that adds an address, which the window never offers this user."],
  [("Send an asset save that adds a new Ship To address.", ["The request is refused and no address is added."])],
  R(S, "S7-N2"), auto=H_SERVER, basis=["S7-N2"])

C("ST-S7-19", S, "Changing an asset's VIN keeps its Ship To",
  [signin(CV, CCE, extra=" and can open Edit Asset"),
   "Have a customer created for this test, \"ST-S7-19 Shop\", with a saved Ship To address \"ST-S7-19 Yard\" (719 Main Street, Vernon, British Columbia V1T 4A9) and an asset \"ST-S7-19 Unit\" with Ship To \"ST-S7-19 Yard\"."],
  [("Open asset \"ST-S7-19 Unit\".", ["The asset details show \"Ship To: ST-S7-19 Yard\"."]),
   ("Open Edit Asset.", ["The Edit Asset window opens."]),
   ("Change the VIN to \"1HGBH41JXMN109186\".", ["The VIN reads \"1HGBH41JXMN109186\"."]),
   ("Click \"Save\".", ["The asset details still show \"Ship To: ST-S7-19 Yard\"."])],
  R(S, "S7-R4", extra="SV-13853"), auto=HQ(6), basis=["VT-SV-13853"])
