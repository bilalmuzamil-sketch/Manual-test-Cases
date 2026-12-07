from lib import *

P11 = signin(CV, WCE, FIN)
MODERN = "Use a location whose invoices use the modern document design."
LEGACY = "Use a location whose invoices use the legacy document design."
LOC5 = "Work at a location whose own tax rate is 5%; below it is called the location's tax."
LINE100 = "one line carrying one part sold at $100.00, and no labor, fees or shop supplies"


def cust11(n, own="1100 Ellis Street, Kelowna, British Columbia V1Y 1Z1"):
    return f"Have a customer created for this test, \"{n} Shop\", whose own address is {own}, Canada."


def yard11(n, street, zp, a2=True, phone=True, name=None):
    nm = name or f"{n} Yard"
    s = f"\"{n} Shop\" has a saved Ship To address \"{nm}\" at {street}"
    if a2:
        s += ", Address 2 \"Gate 4\""
    s += f", Kelowna, British Columbia {zp}"
    if phone:
        s += ", Contact Phone 250-555-0111"
    return s + "."


def pdf(res):
    return ("Open the invoice's PDF.", res)


SHIPBLOCK = ["The Ship To box prints, one per line: \"{nm}\", \"{st}\", \"Gate 4\", the line with \"Kelowna\", the province and \"{zp}\", then the phone."]

# ---------------- Story 11: printed documents ----------------
S = 11
C("ST-S11-01", S, "A modern invoice prints Bill To, Ship To and Remit Payment To boxes",
  [P11, MODERN, cust11("ST-S11-1"), yard11("ST-S11-1", "1101 Water Street", "V1Y 1Z2"),
   "Have a work order for \"ST-S11-1 Shop\" created for this test that bills itself, whose Ship To is \"ST-S11-1 Yard\", invoiced (work order ST-S11-1)."],
  [("Open work order ST-S11-1's Finance tab.", ["The invoice shows."]),
   pdf(["The address row holds three separate boxes, left to right: Bill To, Ship To, Remit Payment To; Bill To and Remit Payment To are no longer one joined box.",
        "The Ship To box is headed \"Ship To\" and is a white box with rounded corners and a thin gray border, like the Bill To box.",
        "The Ship To box prints, one per line: \"ST-S11-1 Yard\", \"1101 Water Street\", \"Gate 4\", a line with \"Kelowna\", the province and \"V1Y 1Z2\", then \"250-555-0111\" in the app's phone format."])],
  R(S, "S11-R1", "S11-R2", "S11-R3", "S11-R4", "S11-R7"), basis=["S11-R1", "S11-R2", "S11-R3", "S11-R4", "S11-R7"])

C("ST-S11-02", S, "The Ship To box leaves out an empty Address 2 and phone",
  [P11, MODERN, cust11("ST-S11-2"), yard11("ST-S11-2", "1102 Water Street", "V1Y 1Z3", a2=False, phone=False),
   "Have a work order for \"ST-S11-2 Shop\" created for this test that bills itself, whose Ship To is \"ST-S11-2 Yard\", invoiced (work order ST-S11-2)."],
  [("Open work order ST-S11-2's Finance tab.", ["The invoice shows."]),
   pdf(["The Ship To box prints three lines only: \"ST-S11-2 Yard\", \"1102 Water Street\", and the line with \"Kelowna\", the province and \"V1Y 1Z3\"."])],
  R(S, "S11-R2"), basis=["S11-R2"])

C("ST-S11-03", S, "With a Bill To and a Ship To the modern invoice prints a Ship To banner",
  [P11, MODERN, cust11("ST-S11-3"), yard11("ST-S11-3", "1103 Water Street", "V1Y 1Z4", a2=False),
   "Have another customer created for this test, \"ST-S11-3 Payer\", with a full address.",
   "Have a work order for \"ST-S11-3 Shop\" created for this test billed to \"ST-S11-3 Payer\", whose Ship To is \"ST-S11-3 Yard\", invoiced (work order ST-S11-3)."],
  [("Open work order ST-S11-3's Finance tab.", ["The invoice shows."]),
   pdf(["The address row prints Customer, Bill To and Remit Payment To only.",
        "Under the row, a full-width Ship To banner prints on one line: \"ST-S11-3 Yard\" · \"1103 Water Street\" · the city line with \"Kelowna\" and \"V1Y 1Z4\" · \"250-555-0111\"."])],
  R(S, "S11-R1", "S11-R5"), basis=["S11-R1", "S11-R5"])

C("ST-S11-04", S, "A long Ship To banner wraps onto a second line",
  [P11, MODERN, cust11("ST-S11-4"),
   "\"ST-S11-4 Shop\" has a saved Ship To address \"ST-S11-4 Okanagan Lakeshore Heavy Equipment Marshalling Yard\" at 11040 Okanagan Valley Industrial Park Boulevard Northeast, Address 2 \"Building 14, Loading Dock South Entrance\", Kelowna, British Columbia V1Y 1Z5, Contact Phone 250-555-0114.",
   "Have another customer created for this test, \"ST-S11-4 Payer\", with a full address.",
   "Have a work order for \"ST-S11-4 Shop\" created for this test billed to \"ST-S11-4 Payer\", whose Ship To is that long address, invoiced (work order ST-S11-4)."],
  [("Open work order ST-S11-4's Finance tab.", ["The invoice shows."]),
   pdf(["The Ship To banner under the address row wraps onto a second line and shows the whole name, street, city line and phone, with nothing cut off and no overlap with the table below."])],
  R(S, "S11-R5"), basis=["S11-R5", "L-21"])

C("ST-S11-05", S, "A legacy invoice adds Ship To in the middle without moving other blocks",
  [P11, LEGACY, cust11("ST-S11-5"), yard11("ST-S11-5", "1105 Water Street", "V1Y 1Z6", a2=False, phone=False),
   "Have a work order for \"ST-S11-5 Shop\" created for this test that bills itself, whose Ship To is \"ST-S11-5 Yard\", invoiced (work order ST-S11-5).",
   "Have a second work order for \"ST-S11-5 Shop\" created for this test with Ship To \"This customer\", invoiced (work order ST-S11-5-2), to compare the blocks."],
  [("Open work order ST-S11-5-2's Finance tab.", ["The invoice shows."]),
   pdf(["The address row has the customer's block on the left and Remit Payment To on the right, with no Ship To."]),
   ("Open work order ST-S11-5's Finance tab.", ["The invoice shows."]),
   pdf(["A Ship To block with \"ST-S11-5 Yard\" sits in the middle of the row, its text centered.",
        "The left and right blocks print in the same places, with the same headings and text as on work order ST-S11-5-2's invoice."])],
  R(S, "S11-R6", "S11-N3", "S11-R7"), basis=["S11-R6", "S11-N3"])

C("ST-S11-06", S, "With a Bill To and a Ship To the legacy invoice prints a banner",
  [P11, LEGACY, cust11("ST-S11-6"), yard11("ST-S11-6", "1106 Water Street", "V1Y 1Z7", a2=False),
   "Have another customer created for this test, \"ST-S11-6 Payer\", with a full address.",
   "Have a work order for \"ST-S11-6 Shop\" created for this test billed to \"ST-S11-6 Payer\", whose Ship To is \"ST-S11-6 Yard\", invoiced (work order ST-S11-6)."],
  [("Open work order ST-S11-6's Finance tab.", ["The invoice shows."]),
   pdf(["A full-width Ship To banner under the address row reads \"ST-S11-6 Yard\" · \"1106 Water Street\" · the city line with \"Kelowna\" and \"V1Y 1Z7\" · \"250-555-0111\"."])],
  R(S, "S11-R5"), basis=["S11-R5"])

C("ST-S11-07", S, "A modern estimate prints the current Ship To",
  [P11, MODERN, cust11("ST-S11-7"),
   "\"ST-S11-7 Shop\" has two saved Ship To addresses: \"ST-S11-7 Yard\" at 1107 Water Street, Kelowna, British Columbia V1Y 1Z8, and \"ST-S11-7 Depot\" at 1207 Water Street, Kelowna, British Columbia V1Y 2Z8.",
   "Have an Estimate work order for \"ST-S11-7 Shop\" created for this test that bills itself, whose Ship To is \"ST-S11-7 Yard\" (work order ST-S11-7)."],
  [("Open work order ST-S11-7's Finance tab.", ["The estimate shows."]),
   ("Open the estimate's PDF.", ["The address row prints Bill To, Ship To with \"ST-S11-7 Yard\", and Remit Payment To."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S11-7 Yard\"."]),
   ("Pick \"ST-S11-7 Depot\" in the \"Ship To\" field.", ["The field reads \"ST-S11-7 Depot\"."]),
   ("Open the estimate's PDF again.", ["The Ship To box now prints \"ST-S11-7 Depot\" and \"1207 Water Street\"."])],
  R(S, "S11-R10", "S11-R7"), basis=["S11-R10", "S11-R7"])

C("ST-S11-08", S, "A legacy estimate prints the Ship To in the middle",
  [P11, LEGACY, cust11("ST-S11-8"), yard11("ST-S11-8", "1108 Water Street", "V1Y 1Z9", a2=False, phone=False),
   "Have an Estimate work order for \"ST-S11-8 Shop\" created for this test that bills itself, whose Ship To is \"ST-S11-8 Yard\" (work order ST-S11-8)."],
  [("Open work order ST-S11-8's Finance tab.", ["The estimate shows."]),
   ("Open the estimate's PDF.", ["A Ship To block with \"ST-S11-8 Yard\" sits in the middle of the address row, its text centered."])],
  R(S, "S11-R6", "S11-R7"), basis=["S11-R7"])

for k, design, n, zp in (("ST-S11-09", "modern", 9, "V1Y 3Z1"), ("ST-S11-10", "legacy", 10, "V1Y 3Z2")):
    C(k, S, f"A {design} part sale invoice prints the Ship To",
      [signin(CV, PCE, FIN), MODERN if design == "modern" else LEGACY, cust11(f"ST-S11-{n}"),
       f"\"ST-S11-{n} Shop\" has a saved Ship To address \"ST-S11-{n} Drop Ship Location\" at 422 Macaw Avenue, Vancouver, British Columbia {zp}.",
       f"Have a part sale for \"ST-S11-{n} Shop\" created for this test that bills itself, whose Ship To is \"ST-S11-{n} Drop Ship Location\", invoiced (part sale ST-S11-{n})."],
      [(f"Open part sale ST-S11-{n}'s Finance tab.", ["The invoice shows."]),
       pdf(["A Ship To block prints \"ST-S11-" + str(n) + " Drop Ship Location\", \"422 Macaw Avenue\" and the line with \"Vancouver\" and \"" + zp + "\"" +
            (", as its own box between Bill To and Remit Payment To." if design == "modern" else ", in the middle of the row with its text centered.")])],
      R(S, "S11-R7", "S11-R3" if design == "modern" else "S11-R6"), basis=["S11-R7"])

C("ST-S11-11", S, "A batch invoice prints Ship To only on the invoice that has one",
  [signin(CV, WCE, FIN), cust11("ST-S11-11"), yard11("ST-S11-11", "1111 Water Street", "V1Y 3Z3", a2=False, phone=False),
   "Have two work orders for \"ST-S11-11 Shop\" created for this test, both invoiced and unpaid: work order ST-S11-11-1 with Ship To \"ST-S11-11 Yard\", and work order ST-S11-11-2 with Ship To \"This customer\"."],
  [("Open the customer's Invoices tab.", ["Both invoices are listed."]),
   ("Tick both invoices.", ["Both rows are ticked."]),
   ("Print the ticked invoices as one batch invoice.", [
       "Work order ST-S11-11-1's page adds a Ship To block with \"ST-S11-11 Yard\" to the address row, its text centered when it is the middle of three blocks.",
       "Work order ST-S11-11-2's page prints no Ship To block."])],
  R(S, "S11-R6", "S11-R7", "S11-N1"), basis=["S11-R6", "S11-R7"])

for k, design, n in (("ST-S11-12", "modern", 12), ("ST-S11-13", "legacy", 13)):
    C(k, S, f"A {design} credit memo prints its original invoice's Ship To",
      [signin(CV, WCE, FIN), MODERN if design == "modern" else LEGACY, cust11(f"ST-S11-{n}"),
       yard11(f"ST-S11-{n}", f"11{n} Water Street", f"V1Y 4Z{n - 10}", a2=False, phone=False),
       f"Have a work order for \"ST-S11-{n} Shop\" created for this test whose Ship To is \"ST-S11-{n} Yard\", invoiced, with one part that can be credited (work order ST-S11-{n})."],
      [(f"Open work order ST-S11-{n}'s Finance tab.", ["The invoice shows."]),
       ("Issue a credit for the part from the invoice's menu.", ["A credit memo is created."]),
       ("Open the credit memo's PDF.", [f"Beside the Credit To block, a Ship To block prints \"ST-S11-{n} Yard\" and \"11{n} Water Street\". Credit To does not move."])],
      R(S, "S11-R7", "S11-R8"), basis=["S11-R7", "S11-R8"])

C("ST-S11-14", S, "A part sale credit prints its original invoice's Ship To",
  [signin(CV, PCE, FIN), cust11("ST-S11-14"),
   "\"ST-S11-14 Shop\" has a saved Ship To address \"ST-S11-14 Drop Ship Location\" at 422 Macaw Avenue, Vancouver, British Columbia V5K 4Z4.",
   "Have a part sale for \"ST-S11-14 Shop\" created for this test whose Ship To is \"ST-S11-14 Drop Ship Location\", invoiced, with one part that can be credited (part sale ST-S11-14)."],
  [("Open part sale ST-S11-14's Finance tab.", ["The invoice shows."]),
   ("Issue a credit for the part from the invoice's menu.", ["A part sale credit is created."]),
   ("Open the credit's PDF.", ["Beside the Credit To block, a Ship To block prints \"ST-S11-14 Drop Ship Location\" and \"422 Macaw Avenue\"."])],
  R(S, "S11-R7", "S11-R8"), basis=["S11-R7", "S11-R8"])

C("ST-S11-15", S, "A re-invoiced work order prints the Ship To it had when invoiced again",
  [signin(CV, WCE, FIN, "'Work orders → Delete'"), MODERN, cust11("ST-S11-15"),
   "\"ST-S11-15 Shop\" has two saved Ship To addresses: \"ST-S11-15 Yard\" at 1115 Water Street, Kelowna, British Columbia V1Y 5Z1, and \"ST-S11-15 Depot\" at 1215 Water Street, Kelowna, British Columbia V1Y 5Z2.",
   "Have a work order for \"ST-S11-15 Shop\" created for this test whose Ship To is \"ST-S11-15 Yard\", invoiced, with no payment, deposit or credit applied (work order ST-S11-15)."],
  [("Open work order ST-S11-15's Finance tab.", ["The invoice shows."]),
   pdf(["The Ship To box prints \"ST-S11-15 Yard\"."]),
   ("Reverse the invoice.", ["The work order is back to Complete."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S11-15 Yard\"."]),
   ("Pick \"ST-S11-15 Depot\" in the \"Ship To\" field.", ["The field reads \"ST-S11-15 Depot\"."]),
   ("Click \"Create Invoice\" on the Finance tab.", ["A new invoice is created."]),
   pdf(["The Ship To box prints \"ST-S11-15 Depot\" and \"1215 Water Street\"."])],
  R(S, "S11-R10", extra="SV-13854"), basis=["S11-R10", "STATE-INVOICE", "STATE-REVERSE"])

C("ST-S11-16", S, "Print Work Order shows a Ship To row after Company",
  [signin(CV, WCE), cust11("ST-S11-16"),
   "\"ST-S11-16 Shop\" has a saved Ship To address \"ST-S11-16 Okanagan Lakeshore Heavy Equipment Marshalling Yard\" at 11160 Okanagan Valley Industrial Park Boulevard Northeast, Kelowna, British Columbia V1Y 6Z1.",
   "Have an Estimate work order for \"ST-S11-16 Shop\" created for this test whose Ship To is that address (work order ST-S11-16)."],
  [("Open work order ST-S11-16.", ["Work order ST-S11-16 opens."]),
   ("Print the work order with Print Work Order.", [
       "A \"Ship To\" row prints right after Company.",
       "It shows the address as one line that wraps beside the \"Ship To\" label, with the whole name, street and city line readable and nothing cut off."])],
  R(S, "S11-R9"), basis=["S11-R9"])

C("ST-S11-17", S, "Print Work Order has no Ship To row for This customer",
  [signin(CV, WCE), cust11("ST-S11-17"), "Have an Estimate work order for \"ST-S11-17 Shop\" created for this test whose Ship To reads \"This customer\" (work order ST-S11-17)."],
  [("Open work order ST-S11-17.", ["Work order ST-S11-17 opens."]),
   ("Print the work order with Print Work Order.", ["Customer and Company print; no \"Ship To\" row prints after Company."])],
  R(S, "S11-R9", "S11-N1"), basis=["S11-R9", "S11-N1"])

C("ST-S11-18", S, "A Ship To equal to the customer's address prints no block",
  [P11, MODERN, cust11("ST-S11-18", "1118 Water Street, Address 2 \"Unit 5\", Kelowna, British Columbia V1Y 6Z2"),
   "Have a work order for \"ST-S11-18 Shop\" created for this test that bills itself, whose one-off Ship To is \"ST-S11-18 Same\" at \"1118, WATER street\", Address 2 \"unit 5\", Kelowna, British Columbia \"V1Y6Z2\" (saved with \"Keep This Address\"), invoiced (work order ST-S11-18)."],
  [("Open work order ST-S11-18's Finance tab.", ["The invoice shows."]),
   pdf(["No Ship To block prints: capitals, commas and spaces are ignored, so it matches the customer's address."])],
  R(S, "S11-N2"), basis=["S11-N2"])

C("ST-S11-19", S, "A Ship To differing only in Address 2 still prints",
  [P11, MODERN, cust11("ST-S11-19", "1119 Water Street, Address 2 \"Unit 5\", Kelowna, British Columbia V1Y 6Z3"),
   "Have a work order for \"ST-S11-19 Shop\" created for this test that bills itself, whose one-off Ship To is \"ST-S11-19 Unit 6\" at 1119 Water Street, Address 2 \"Unit 6\", Kelowna, British Columbia V1Y 6Z3, invoiced (work order ST-S11-19)."],
  [("Open work order ST-S11-19's Finance tab.", ["The invoice shows."]),
   pdf(["A Ship To box prints \"ST-S11-19 Unit 6\" with \"Unit 6\": every field is compared, so a different Address 2 counts as different."])],
  R(S, "S11-N2", "S5-N6", extra="SV-13631"), basis=["S11-N2", "S5-N6"])

C("ST-S11-20", S, "A Ship To equal to the Bill To's address prints no block",
  [P11, MODERN, cust11("ST-S11-20"),
   "Have another customer created for this test, \"ST-S11-20 Payer\", whose own address is 1220 Water Street, Kelowna, British Columbia V1Y 6Z4.",
   "Have a work order for \"ST-S11-20 Shop\" created for this test billed to \"ST-S11-20 Payer\", whose one-off Ship To is \"ST-S11-20 Payer Site\" at 1220 Water Street, Kelowna, British Columbia V1Y 6Z4, invoiced (work order ST-S11-20)."],
  [("Open work order ST-S11-20's Finance tab.", ["The invoice shows."]),
   pdf(["The address row prints Customer, Bill To and Remit Payment To.", "No Ship To box and no Ship To banner prints."])],
  R(S, "S11-N2"), basis=["S11-N2"])

C("ST-S11-21", S, "A customer statement never prints a Ship To",
  [signin(CV, WCE, FIN, APAR), cust11("ST-S11-21"), yard11("ST-S11-21", "1121 Water Street", "V1Y 6Z5", a2=False, phone=False),
   "Have a work order for \"ST-S11-21 Shop\" created for this test whose Ship To is \"ST-S11-21 Yard\", invoiced and unpaid (work order ST-S11-21)."],
  [("Open the statement of \"ST-S11-21 Shop\" with today as its end date.", ["The statement lists work order ST-S11-21's invoice.", "No Ship To and no \"ST-S11-21 Yard\" prints on the statement."])],
  R(S, "S11-N4"), basis=["S11-N4", "OOS-STATEMENTS"])

C("ST-S11-22", S, "A purchase order never prints a Ship To",
  [signin(CV, WCE, extra=" and can create purchase orders"), cust11("ST-S11-22"), yard11("ST-S11-22", "1122 Water Street", "V1Y 6Z6", a2=False, phone=False),
   "Have a work order for \"ST-S11-22 Shop\" created for this test whose Ship To is \"ST-S11-22 Yard\", with a part ordered on a purchase order to a vendor (purchase order ST-S11-22)."],
  [("Open purchase order ST-S11-22.", ["The purchase order opens."]),
   ("Print the purchase order.", ["The printout shows no Ship To from the work order: \"ST-S11-22 Yard\" and \"1122 Water Street\" do not print.", "The vendor's name and address print on it."])],
  R(S, "S11-N4"), basis=["S11-N4", "OOS-DROPSHIP"])

C("ST-S11-23", S, "A no-charge document prints the Ship To",
  [P11, MODERN, cust11("ST-S11-23"), yard11("ST-S11-23", "1123 Water Street", "V1Y 6Z7", a2=False, phone=False),
   "Have a No Charge work order for \"ST-S11-23 Shop\" created for this test whose Ship To is \"ST-S11-23 Yard\", completed (work order ST-S11-23)."],
  [("Open work order ST-S11-23's Finance tab.", ["The no-charge document shows."]),
   ("Open its PDF.", ["A Ship To block prints \"ST-S11-23 Yard\", as the PO's answer to question 3 decides."])],
  R(S, "S11-R7", extra="SV-13854"), auto=HQ(3), basis=["VT-SV-13854"])

# ---------------- Story 12: Work Order Log and Sales Tax report ----------------
S = 12
P12 = signin(CV, WCE, HIST)
C("ST-S12-01", S, "Picking a Ship To writes a Ship To changed entry with both sides",
  [P12, "Have a customer created for this test, \"ST-S12-1 Shop\", with a saved Ship To address \"ST-S12-1 Yard\" at 1201 Cawston Avenue, Address 2 \"Gate 2\", Kelowna, British Columbia V1Y 6E1, with no tax.",
   "Have an Estimate work order for \"ST-S12-1 Shop\" created for this test whose Ship To reads \"This customer\" (work order ST-S12-1)."],
  [("Open work order ST-S12-1.", ["Work order ST-S12-1 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"This customer\"."]),
   ("Pick \"ST-S12-1 Yard\" in the \"Ship To\" field.", ["The field reads \"ST-S12-1 Yard\"."]),
   ("Open the Work Order Log from the work order's menu.", [
       "The newest entry is \"Ship To changed\".",
       "Its details read \"This customer → ST-S12-1 Yard · 1201 Cawston Avenue Gate 2 · Kelowna, British Columbia V1Y 6E1\".",
       "There is one \"Ship To changed\" entry for this change, and no tax change entry (the tax did not move)."])],
  R(S, "S12-R1", "S12-R2"), basis=["S12-R1"])

C("ST-S12-02", S, "A Ship To change that moves the tax also writes the tax entry",
  [signin(CV, WCE, FIN, HIST), LOC5, "Have a tax created for this test, \"ST-S12-2 HST\" at 12%.",
   "Have a customer created for this test, \"ST-S12-2 Shop\", with Taxes on \"Default Tax Settings\" and two saved Ship To addresses: \"ST-S12-2 Penticton Site\" at 1202 Cawston Avenue, Penticton, British Columbia V2A 6E2 with Taxes \"ST-S12-2 HST\", and \"ST-S12-2 Calgary Yard\" at 7220 Fisher Street SE, Calgary, Alberta T2H 2H8, with no tax.",
   f"Have an Estimate work order for \"ST-S12-2 Shop\" created for this test with {LINE100}, whose Ship To is \"ST-S12-2 Penticton Site\" (work order ST-S12-2)."],
  [("Open work order ST-S12-2.", ["Work order ST-S12-2 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S12-2 Penticton Site\"."]),
   ("Pick \"ST-S12-2 Calgary Yard\" in the \"Ship To\" field.", ["A toast says the tax changed to the location's tax (5%)."]),
   ("Open the Work Order Log from the work order's menu.", [
       "A \"Ship To changed\" entry reads \"ST-S12-2 Penticton Site · 1202 Cawston Avenue · Penticton, British Columbia V2A 6E2 → ST-S12-2 Calgary Yard · 7220 Fisher Street SE · Calgary, Alberta T2H 2H8\".",
       "The same tax change entry a manual tax change writes is there too, from \"ST-S12-2 HST\" (12%) to the location's tax (5%)."])],
  R(S, "S12-R1", "S12-R2"), basis=["S12-R1", "S12-R2"])

C("ST-S12-03", S, "Change Customer resetting the Ship To writes the same log entries",
  [signin(CV, WCE, FIN, HIST), LOC5, "Have a tax created for this test, \"ST-S12-3 HST\" at 12%.",
   "Have two customers created for this test, both with Taxes on \"Default Tax Settings\": \"ST-S12-3 Old\", with a saved Ship To address \"ST-S12-3 Parts Receiving\" at 5300 Anderson Way, Vernon, British Columbia V1T 9V6 with Taxes \"ST-S12-3 HST\", and \"ST-S12-3 New\", with no default Ship To.",
   f"Have an Estimate work order for \"ST-S12-3 Old\" created for this test with {LINE100}, whose Ship To is \"ST-S12-3 Parts Receiving\" (work order ST-S12-3)."],
  [("Open work order ST-S12-3.", ["Work order ST-S12-3 opens."]),
   ("Click \"Change Customer\" (the two arrows at the top right of the Customer card).", ["The customer picker opens."]),
   ("Pick \"ST-S12-3 New\".", ["\"ST-S12-3 New\" is picked."]),
   ("Confirm the change.", ["The \"Ship To\" field reads \"This customer\"."]),
   ("Open the Work Order Log from the work order's menu.", [
       "A \"Ship To changed\" entry reads \"ST-S12-3 Parts Receiving · 5300 Anderson Way · Vernon, British Columbia V1T 9V6 → This customer\".",
       "A tax change entry shows the tax moving from \"ST-S12-3 HST\" (12%) to the location's tax (5%).",
       "The usual customer change entry is there as well."])],
  R(S, "S12-R3", "S12-R2"), basis=["S12-R3"])

C("ST-S12-04", S, "Picking the same Ship To again writes nothing",
  [P12, "Have a customer created for this test, \"ST-S12-4 Shop\", with a saved Ship To address \"ST-S12-4 Yard\" at 1204 Cawston Avenue, Kelowna, British Columbia V1Y 6E4.",
   "Have an Estimate work order for \"ST-S12-4 Shop\" created for this test whose Ship To reads \"This customer\" (work order ST-S12-4)."],
  [("Open work order ST-S12-4.", ["Work order ST-S12-4 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"This customer\"."]),
   ("Pick \"ST-S12-4 Yard\" in the \"Ship To\" field.", ["The field reads \"ST-S12-4 Yard\"."]),
   ("Open the Work Order Log from the work order's menu.", ["There is exactly one \"Ship To changed\" entry. Note the number of entries."]),
   ("Close the Work Order Log.", ["The work order shows again."]),
   ("Pick \"ST-S12-4 Yard\" in the \"Ship To\" field again.", ["The field still reads \"ST-S12-4 Yard\"."]),
   ("Open the Work Order Log again.", ["The number of entries is the same as noted in step 4: still one \"Ship To changed\" entry."])],
  R(S, "S12-N1"), basis=["S12-N1"])

C("ST-S12-05", S, "A one-off Ship To change is logged like a saved one",
  [signin(CV, CCE, WCE, HIST), "Have a customer created for this test, \"ST-S12-5 Shop\", in Canada.",
   "Have an Estimate work order for \"ST-S12-5 Shop\" created for this test whose Ship To reads \"This customer\" (work order ST-S12-5)."],
  [("Open work order ST-S12-5.", ["Work order ST-S12-5 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"This customer\"."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Untick \"Save to this customer's Ship To addresses\".", ["The box is unticked."]),
   ("Fill in Name \"ST-S12-5 Boat Launch\", Address 1 \"13211 Lakeshore Drive\", City \"Summerland\", ZIP/Postal Code \"V0H 1Z8\" and State/Province \"British Columbia\".", ["The fields show what was typed."]),
   ("Click \"Save\".", ["The field reads \"ST-S12-5 Boat Launch\"."]),
   ("Open the Work Order Log from the work order's menu.", ["A \"Ship To changed\" entry reads \"This customer → ST-S12-5 Boat Launch · 13211 Lakeshore Drive · Summerland, British Columbia V0H 1Z8\"."])],
  R(S, "S12-R1"), basis=["S12-R1"])

P12R = signin(CV, "'Reports' page access", FIN)
C("ST-S12-06", S, "The Sales Tax report shows a Ship To column right after Customer",
  [P12R, "Have a customer created for this test, \"ST-S12-6 Shop\", with a saved Ship To address \"ST-S12-6 Yard\" at 1206 Cawston Avenue, Kelowna, British Columbia V1Y 6E6.",
   "Have two work orders for \"ST-S12-6 Shop\" created for this test, invoiced today: work order ST-S12-6-1 with Ship To \"ST-S12-6 Yard\", and work order ST-S12-6-2 with Ship To \"This customer\"."],
  [("Open Reports → Sales Tax with a date range that includes today.", [
      "The invoice list shows both invoices, with a \"Ship To\" column right after \"Customer\".",
      "The report's filters offer no Ship To filter; the Ship To is a column only.",
      "Work order ST-S12-6-1's invoice row reads \"Kelowna, British Columbia\" under Ship To: the city and the province's full name.",
      "Work order ST-S12-6-2's invoice row is blank under Ship To."])],
  R(S, "S12-R4", "S12-N2"), basis=["S12-R4", "S12-N2", "REL-4"])

C("ST-S12-07", S, "The Sales Tax report spells out a US state in Ship To",
  [P12R, "Have a customer created for this test, \"ST-S12-7 Shop\", with a saved Ship To address \"ST-S12-7 Spokane Yard\" at 1207 Division Street, Spokane, Washington 99202, United States.",
   "Have a work order for \"ST-S12-7 Shop\" created for this test with Ship To \"ST-S12-7 Spokane Yard\", invoiced today (work order ST-S12-7)."],
  [("Open Reports → Sales Tax with a date range that includes today.", ["Work order ST-S12-7's invoice row reads \"Spokane, Washington\" under Ship To, not \"Spokane, WA\"."])],
  R(S, "S12-R4"), basis=["S12-R4"])

C("ST-S12-08", S, "The Sales Tax report sorts by Ship To both ways",
  [P12R, "Have a customer created for this test, \"ST-S12-8 Shop\", with three saved Ship To addresses in Abbotsford, Kelowna and Vernon, British Columbia (\"ST-S12-8 A\" 1208 Cawston Avenue, Abbotsford V2S 6E8; \"ST-S12-8 K\" 1308 Cawston Avenue, Kelowna V1Y 6E8; \"ST-S12-8 V\" 1408 Cawston Avenue, Vernon V1T 6E8).",
   "Have three work orders for \"ST-S12-8 Shop\" created for this test, one on each address, all invoiced today."],
  [("Open Reports → Sales Tax with a date range of today only.", ["The three invoices are listed."]),
   ("Click the \"Ship To\" column heading.", ["The rows sort by Ship To: \"Abbotsford, British Columbia\", \"Kelowna, British Columbia\", \"Vernon, British Columbia\"."]),
   ("Click the \"Ship To\" column heading again.", ["The order reverses: Vernon, Kelowna, Abbotsford."])],
  R(S, "S12-R4"), basis=["S12-R4"])

C("ST-S12-09", S, "The Sales Tax report export has a Ship To column after Customer",
  [P12R, "Have a customer created for this test, \"ST-S12-9 Shop\", with a saved Ship To address \"ST-S12-9 Yard\" at 1209 Cawston Avenue, Kelowna, British Columbia V1Y 6E9.",
   "Have a work order for \"ST-S12-9 Shop\" created for this test with Ship To \"ST-S12-9 Yard\", invoiced today (work order ST-S12-9)."],
  [("Open Reports → Sales Tax with a date range that includes today.", ["Work order ST-S12-9's invoice is listed."]),
   ("Export the report.", ["A file downloads."]),
   ("Open the exported file.", ["A \"Ship To\" column sits right after the Customer column.", "Work order ST-S12-9's row reads \"Kelowna, British Columbia\" in it."])],
  R(S, "S12-R4"), basis=["S12-R4"])

C("ST-S12-10", S, "The Work Order Log search finds a Ship To changed entry",
  [P12, "Have a customer created for this test, \"ST-S12-10 Shop\", with a saved Ship To address \"ST-S12-10 Yard\" at 1210 Cawston Avenue, Kelowna, British Columbia V1Y 7E1.",
   "Have an Estimate work order for \"ST-S12-10 Shop\" created for this test whose Ship To was changed from \"This customer\" to \"ST-S12-10 Yard\" (work order ST-S12-10)."],
  [("Open work order ST-S12-10's Work Order Log.", ["The log opens with a \"Ship To changed\" entry."]),
   ("Search the log for \"Ship To\".", ["The \"Ship To changed\" entry is found."])],
  R(S, "S12-R1", extra="SV-13852"), auto=HQ(5), basis=["VT-SV-13852"])

C("ST-S12-11", S, "A credit row in the Sales Tax report shows its invoice's Ship To",
  [P12R, "Have a customer created for this test, \"ST-S12-11 Shop\", with a saved Ship To address \"ST-S12-11 Yard\" at 1211 Cawston Avenue, Kelowna, British Columbia V1Y 7E2.",
   "Have a work order for \"ST-S12-11 Shop\" created for this test with Ship To \"ST-S12-11 Yard\", invoiced today, with a credit issued from it today (work order ST-S12-11)."],
  [("Open Reports → Sales Tax with a date range that includes today.", ["The invoice and its credit are listed."]),
   ("Find the credit's row.", ["Its Ship To is as the PO's answer to question 4 says (\"Kelowna, British Columbia\" or blank)."])],
  R(S, "S12-R4", extra="SV-13854"), auto=HQ(4), basis=["VT-SV-13854"])

# ---------------- Story 13: QuickBooks ----------------
S = 13
P13 = signin(CV, WCE, FIN)
QB = "The organization is connected to a QuickBooks Online sandbox company that you can sign in to in a second tab."
C("ST-S13-01", S, "An invoice reaches QuickBooks with the Ship To as its shipping address",
  [P13, QB, "Have a customer created for this test, \"ST-S13-1 Shop\", with a saved Ship To address \"ST-S13-1 Yard\" at 1301 Ellis Street, Address 2 \"Gate 3\", Kelowna, British Columbia V1Y 8F1, Canada.",
   "Have a work order for \"ST-S13-1 Shop\" created for this test with Ship To \"ST-S13-1 Yard\", Complete and ready to invoice (work order ST-S13-1)."],
  [("Open work order ST-S13-1's Finance tab.", ["The Finance tab shows \"Create Invoice\"."]),
   ("Click \"Create Invoice\".", ["The invoice is created; note its number, tax and total."]),
   ("In QuickBooks, open the invoice with that number.", [
       "Its shipping address reads \"1301 Ellis Street\", \"Gate 3\", \"Kelowna\", \"British Columbia\" (the full name), \"V1Y 8F1\" and \"Canada\"."])],
  R(S, "S13-R1"), basis=["S13-R1", "INT-QB"])

C("ST-S13-02", S, "QuickBooks gets ShopView's own tax whatever the Ship To",
  [P13, QB, LOC5, "Have a tax created for this test, \"ST-S13-2 HST\" at 12%, mapped to a QuickBooks tax code.",
   "Have a customer created for this test, \"ST-S13-2 Shop\", with Taxes on \"Default Tax Settings\" and a saved Ship To address \"ST-S13-2 Spokane Yard\" at 1302 Division Street, Spokane, Washington 99202, United States, with Taxes \"ST-S13-2 HST\".",
   f"Have a work order for \"ST-S13-2 Shop\" created for this test with {LINE100}, Ship To \"ST-S13-2 Spokane Yard\" (tax $12.00, total $112.00), Complete and ready to invoice (work order ST-S13-2)."],
  [("Open work order ST-S13-2's Finance tab.", ["The estimate shows tax $12.00 and total $112.00."]),
   ("Click \"Create Invoice\".", ["The invoice is created with tax $12.00 and total $112.00."]),
   ("In QuickBooks, open the invoice with that number.", [
       "Its tax amount is $12.00 and its total $112.00, the same as ShopView's.",
       "Its tax code is the one \"ST-S13-2 HST\" maps to; the Spokane shipping address did not change it."])],
  R(S, "S13-R3"), basis=["S13-R3", "KD-QB"])

C("ST-S13-03", S, "A credit memo reaches QuickBooks with its invoice's Ship To",
  [P13, QB, "Have a customer created for this test, \"ST-S13-3 Shop\", with a saved Ship To address \"ST-S13-3 Yard\" at 1303 Ellis Street, Kelowna, British Columbia V1Y 8F3.",
   "Have a work order for \"ST-S13-3 Shop\" created for this test with Ship To \"ST-S13-3 Yard\", invoiced and synced to QuickBooks, with one part that can be credited (work order ST-S13-3)."],
  [("Open work order ST-S13-3's Finance tab.", ["The invoice shows."]),
   ("Issue a credit for the part from the invoice's menu, as a credit memo.", ["The credit memo is created; note its number."]),
   ("In QuickBooks, open the credit memo with that number.", ["Its shipping address reads \"1303 Ellis Street\", \"Kelowna\", \"British Columbia\", \"V1Y 8F3\", \"Canada\"."])],
  R(S, "S13-R2"), basis=["S13-R2"])

C("ST-S13-04", S, "A part sale credit reaches QuickBooks with its invoice's Ship To",
  [signin(CV, PCE, FIN), QB, "Have a customer created for this test, \"ST-S13-4 Shop\", with a saved Ship To address \"ST-S13-4 Drop Ship Location\" at 422 Macaw Avenue, Vancouver, British Columbia V5K 8F4.",
   "Have a part sale for \"ST-S13-4 Shop\" created for this test with Ship To \"ST-S13-4 Drop Ship Location\", invoiced and synced to QuickBooks, with one part that can be credited (part sale ST-S13-4)."],
  [("Open part sale ST-S13-4's Finance tab.", ["The invoice shows."]),
   ("Issue a credit for the part, as a credit memo.", ["The credit is created; note its number."]),
   ("In QuickBooks, open the credit memo with that number.", ["Its shipping address reads \"422 Macaw Avenue\", \"Vancouver\", \"British Columbia\", \"V5K 8F4\", \"Canada\"."])],
  R(S, "S13-R2"), basis=["S13-R2"])

C("ST-S13-05", S, "A credit refunded as a refund receipt has no shipping address",
  [P13, QB, "Have a customer created for this test, \"ST-S13-5 Shop\", with a saved Ship To address \"ST-S13-5 Yard\" at 1305 Ellis Street, Kelowna, British Columbia V1Y 8F5.",
   "Have a work order for \"ST-S13-5 Shop\" created for this test with Ship To \"ST-S13-5 Yard\", invoiced, paid and synced to QuickBooks, with one part that can be credited (work order ST-S13-5)."],
  [("Open work order ST-S13-5's Finance tab.", ["The invoice shows as paid."]),
   ("Issue a credit for the part from the invoice's menu.", ["The credit is created; note its number."]),
   ("Refund the credit to the customer, so it goes to QuickBooks as a refund receipt.", ["The refund is recorded."]),
   ("In QuickBooks, open the refund receipt with that number.", ["It has no shipping address."])],
  R(S, "S13-R2"), basis=["S13-R2"])

C("ST-S13-06", S, "An invoice with This customer sends no shipping address",
  [P13, QB, "Have a customer created for this test, \"ST-S13-6 Shop\", linked to a QuickBooks customer that has no shipping address of its own.",
   "Have a work order for \"ST-S13-6 Shop\" created for this test with Ship To \"This customer\", Complete and ready to invoice (work order ST-S13-6)."],
  [("Open work order ST-S13-6's Finance tab.", ["The Finance tab shows \"Create Invoice\"."]),
   ("Click \"Create Invoice\".", ["The invoice is created; note its number and total."]),
   ("In QuickBooks, open the invoice with that number.", ["Its shipping address is empty.", "Its total equals the ShopView total noted in step 2, so the invoice did sync."])],
  R(S, "S13-N1"), basis=["S13-N1"])

C("ST-S13-07", S, "With Automated Sales Tax QuickBooks keeps ShopView's tax total",
  [P13, "The organization is connected to a QuickBooks Online test company with Automated Sales Tax turned on, that you can sign in to in a second tab.",
   LOC5, "Have a tax created for this test, \"ST-S13-7 HST\" at 12%, mapped to a QuickBooks tax code.",
   "Have a customer created for this test, \"ST-S13-7 Shop\", with a saved Ship To address \"ST-S13-7 Yard\" in a state or province where that QuickBooks company collects tax, with Taxes \"ST-S13-7 HST\".",
   f"Have a work order for \"ST-S13-7 Shop\" created for this test with {LINE100}, Ship To \"ST-S13-7 Yard\", Complete and ready to invoice (work order ST-S13-7)."],
  [("Open work order ST-S13-7's Finance tab.", ["The estimate shows tax $12.00 and total $112.00."]),
   ("Click \"Create Invoice\".", ["The invoice is created; note its number."]),
   ("In QuickBooks, open the invoice with that number.", ["Its tax total is $12.00, ShopView's tax; QuickBooks only splits it across the tax agencies of the shipping address."])],
  R(S, "S13-R4"), basis=["S13-R4"])

C("ST-S13-08", S, "A Ship To where QuickBooks collects no tax keeps the total as Out of scope",
  [P13, "The organization is connected to a QuickBooks Online test company with Automated Sales Tax turned on, that you can sign in to in a second tab.",
   LOC5, "Have a tax created for this test, \"ST-S13-8 HST\" at 12%, mapped to a QuickBooks tax code.",
   "Have a customer created for this test, \"ST-S13-8 Shop\", with a saved Ship To address \"ST-S13-8 Yard\" in a state where that QuickBooks company does not collect tax, with Taxes \"ST-S13-8 HST\".",
   f"Have a work order for \"ST-S13-8 Shop\" created for this test with {LINE100}, Ship To \"ST-S13-8 Yard\", Complete and ready to invoice (work order ST-S13-8)."],
  [("Open work order ST-S13-8's Finance tab.", ["The estimate shows tax $12.00."]),
   ("Click \"Create Invoice\".", ["The invoice is created; note its number."]),
   ("In QuickBooks, open the invoice with that number.", ["Its tax total is still $12.00, filed under QuickBooks' \"Out of scope\" tax agency."])],
  R(S, "S13-R5"), basis=["S13-R5"])

C("ST-S13-09", S, "Without QuickBooks connected an invoice with a Ship To is created as usual",
  [P13, "Use an organization that is not connected to QuickBooks.",
   "Have a customer created for this test, \"ST-S13-9 Shop\", with a saved Ship To address \"ST-S13-9 Yard\" at 1309 Ellis Street, Kelowna, British Columbia V1Y 8F9.",
   "Have a work order for \"ST-S13-9 Shop\" created for this test with Ship To \"ST-S13-9 Yard\", Complete and ready to invoice (work order ST-S13-9)."],
  [("Open work order ST-S13-9's Finance tab.", ["The Finance tab shows \"Create Invoice\"."]),
   ("Click \"Create Invoice\".", ["The invoice is created and the work order reads Invoiced, with no QuickBooks error."])],
  R(S, "S13-N2"), basis=["S13-N2"])

C("ST-S13-10", S, "A part sale invoice reaches QuickBooks with its Ship To",
  [signin(CV, PCE, FIN), QB, "Have a customer created for this test, \"ST-S13-10 Shop\", with a saved Ship To address \"ST-S13-10 Drop Ship Location\" at 422 Macaw Avenue, Vancouver, British Columbia V5K 9F1.",
   "Have a part sale for \"ST-S13-10 Shop\" created for this test with Ship To \"ST-S13-10 Drop Ship Location\", ready to invoice (part sale ST-S13-10)."],
  [("Open part sale ST-S13-10's Finance tab.", ["The part sale is ready to invoice."]),
   ("Invoice part sale ST-S13-10.", ["The invoice is created; note its number."]),
   ("In QuickBooks, open the invoice with that number.", ["Its shipping address reads \"422 Macaw Avenue\", \"Vancouver\", \"British Columbia\", \"V5K 9F1\", \"Canada\"."])],
  R(S, "S13-R1"), basis=["S13-R1"])

C("ST-S13-11", S, "A failed QuickBooks sync of a Ship To invoice goes to the Unexported report",
  [P13, QB, "This check needs the QuickBooks sync to fail, which a tester cannot cause on purpose."],
  [("Create an invoice with a Ship To while the sync fails.", ["The invoice appears in the Unexported report."])],
  R(S, "S13-EH1"), auto=H_FAIL, basis=["S13-EH1"])

C("ST-S13-12", S, "Invoices made before the release are not sent to QuickBooks again",
  [signin(CV, FIN), "Use the production test account connected to its QuickBooks company, right after the Ship To release.",
   "Have an invoice made and synced before the release (invoice ST-S13-12), whose QuickBooks copy was screenshotted before the release.",
   SAME, SITTING],
  [("In QuickBooks, open invoice ST-S13-12.", ["It is the same single invoice as in the screenshot from before the release, with no shipping address added and no second copy."])],
  R(S, "S13-N3"), auto=H_PROD, basis=["S13-N3"])

# ---------------- Story 14: AccountingHub ----------------
S = 14
AH = "The organization sends its invoices to AccountingHub, and you can sign in to its AccountingHub company in a second tab."
C("ST-S14-01", S, "An invoice whose tax came from the Ship To reaches AccountingHub with it",
  [signin(CV, WCE, FIN), AH, LOC5, "Have a tax created for this test, \"ST-S14-1 HST\" at 12%.",
   "Have a customer created for this test, \"ST-S14-1 Shop\", with Taxes on \"Default Tax Settings\" and a saved Ship To address \"ST-S14-1 Yard\" at 1401 Ellis Street, Kelowna, British Columbia V1Y 9H1 with Taxes \"ST-S14-1 HST\".",
   f"Have a work order for \"ST-S14-1 Shop\" created for this test with {LINE100}, Ship To \"ST-S14-1 Yard\" (tax $12.00), Complete and ready to invoice (work order ST-S14-1)."],
  [("Open work order ST-S14-1's Finance tab.", ["The estimate shows tax $12.00 and total $112.00."]),
   ("Click \"Create Invoice\".", ["The invoice is created; note its number."]),
   ("In AccountingHub, open the invoice with that number.", ["It has tax $12.00 and total $112.00, as an invoice whose tax was changed by hand arrives."])],
  R(S, "S14-R2"), basis=["S14-R2", "INT-AH"])

C("ST-S14-02", S, "AccountingHub receives no Ship To address",
  [signin(CV, WCE, FIN), AH, "Have a customer created for this test, \"ST-S14-2 Shop\", with a saved Ship To address \"ST-S14-2 Yard\" at 1402 Quellmar Street, Kelowna, British Columbia V1Y 9H2.",
   "Have a work order for \"ST-S14-2 Shop\" created for this test with Ship To \"ST-S14-2 Yard\", Complete and ready to invoice (work order ST-S14-2)."],
  [("Open work order ST-S14-2's Finance tab.", ["The Finance tab shows \"Create Invoice\"."]),
   ("Click \"Create Invoice\".", ["The invoice is created; note its number and total."]),
   ("In AccountingHub, open the invoice with that number.", ["It is on \"ST-S14-2 Shop\" with the total noted in step 2, so it arrived.", "Neither \"ST-S14-2 Yard\" nor \"1402 Quellmar Street\" shows anywhere on it."])],
  R(S, "S14-R1"), basis=["S14-R1", "KD-AH"])

C("ST-S14-03", S, "AccountingHub manual invoices have no Ship To",
  [AH],
  [("In AccountingHub, start a new manual invoice.", ["The manual invoice form opens and has no Ship To field."])],
  R(S, "S14-N2"), basis=["S14-N2", "OOS-AHMANUAL"])

C("ST-S14-04", S, "A This customer invoice reaches AccountingHub exactly as today",
  [signin(CV, WCE, FIN), "Use the build under test and production, each sending invoices to an AccountingHub company you can open.",
   "On each side, have a customer created for this test, \"ST-S14-4 Shop\", and a work order for it with Ship To \"This customer\" (on production there is no Ship To), with the same single line at $100.00, Complete and ready to invoice.",
   SAME, SITTING],
  [("On both sides, invoice the work order.", ["Both invoices are created."]),
   ("On both sides, open the invoice in AccountingHub.", ["The two AccountingHub invoices show the same fields, in the same places, with the same customer, lines, tax and total."])],
  R(S, "S14-N1", "S14-R1"), auto=H_PROD, basis=["S14-N1"])

# ---------------- Story 15: portal and Public API ----------------
S = 15
PORTAL = "The customer portal is in use, and the customer below has a contact who can sign in to it."
C("ST-S15-01", S, "The portal invoice page adds no Ship To and its PDF shows the Ship To",
  [signin(CV, WCE, FIN), PORTAL, "Have a customer created for this test, \"ST-S15-1 Shop\", with a portal contact \"ST-S15-1 Contact\" and a saved Ship To address \"ST-S15-1 Yard\" at 1501 Ellis Street, Kelowna, British Columbia V1Y 9J1.",
   "Have a work order for \"ST-S15-1 Shop\" created for this test with Ship To \"ST-S15-1 Yard\", invoiced (work order ST-S15-1)."],
  [("Sign in to the customer portal as \"ST-S15-1 Contact\".", ["The portal opens."]),
   ("Open work order ST-S15-1's invoice.", ["The invoice page shows no Ship To field and no \"ST-S15-1 Yard\" line."]),
   ("Open the invoice's PDF.", ["The PDF shows a Ship To block with \"ST-S15-1 Yard\" and \"1501 Ellis Street\"."])],
  R(S, "S15-R1", "S11-R7", extra="SV-13637"), basis=["S15-R1", "INT-PORTAL", "OOS-PORTAL"])

C("ST-S15-02", S, "Portal users cannot set or change a Ship To",
  [PORTAL, "Have a customer created for this test, \"ST-S15-2 Shop\", with a portal contact \"ST-S15-2 Contact\", and an Estimate work order for it created for this test, sent to the portal for approval (work order ST-S15-2)."],
  [("Sign in to the customer portal as \"ST-S15-2 Contact\".", ["The portal opens."]),
   ("Open work order ST-S15-2's estimate.", ["The estimate shows with no Ship To field, list or button to set or change one."])],
  R(S, "S15-N1"), basis=["S15-N1", "OOS-PORTALSET"])

C("ST-S15-03", S, "The invoice data the portal reads includes the Ship To",
  [PORTAL, "This check reads the invoice data behind the portal page, which no screen shows."],
  [("Read the invoice data the portal loads for an invoice with a Ship To.", ["It includes the invoice's Ship To, read-only."])],
  R(S, "S15-R1"), auto=H_DATA, basis=["S15-R1"])

S = 16
API = "You have a Public API key for the organization, the Public API documentation, and a REST client (for example Postman) to send requests."
C("ST-API-01", S, "Public API work order and invoice responses carry no Ship To",
  [API, "Have a customer created for this test, \"ST-API-1 Shop\", with a saved Ship To address \"ST-API-1 Yard\" at 4410 Quorlan Way, Kelowna, British Columbia V1Y 9K1.",
   "Have a work order for \"ST-API-1 Shop\" created for this test with Ship To \"ST-API-1 Yard\", invoiced (work order ST-API-1)."],
  [("Send the Public API request for a single work order, for work order ST-API-1.", ["The response is 200 and names \"ST-API-1 Shop\".", "Neither \"Quorlan\" nor \"ST-API-1 Yard\" appears anywhere in the response, and no field is named for a Ship To."]),
   ("Send the Public API request for a single invoice, for work order ST-API-1's invoice.", ["The response is 200 and names \"ST-API-1 Shop\".", "Neither \"Quorlan\" nor \"ST-API-1 Yard\" appears in the response."])],
  R(15, "S15-R2", "S8-R9"), basis=["S15-R2", "INT-API"])

C("ST-API-02", S, "The Public API documentation has no Ship To field",
  [API],
  [("Open the Public API documentation for work orders, invoices, customers and assets.", ["No request or response field for a Ship To is listed, so no request can set one."])],
  R(15, "S15-R2"), basis=["S15-R2"])

C("ST-API-03", S, "Updating an asset through the Public API keeps its Ship To",
  [API, signin(CV, CCE, extra=" (to check the asset in the app)"),
   "Have a customer created for this test, \"ST-API-3 Shop\", with a saved Ship To address \"ST-API-3 Yard\" (4430 Quorlan Way, Kelowna, British Columbia V1Y 9K3) and an asset \"ST-API-3 Unit\" whose Ship To is \"ST-API-3 Yard\"; note the asset's id."],
  [("Send the Public API request that updates an asset, for \"ST-API-3 Unit\", changing its Notes to \"ST-API-3 updated\".", ["The response is 200."]),
   ("In the app, open asset \"ST-API-3 Unit\".", ["The notes read \"ST-API-3 updated\", so the update went through.", "The details still show \"Ship To: ST-API-3 Yard\"."])],
  R(15, "S15-R3"), basis=["S15-R3"])

C("ST-API-04", S, "A work order created through the Public API takes the default and its tax",
  [API, signin(CV, WCE, FIN, extra=" (to check the work order in the app)"), LOC5, "Have a tax created for this test, \"ST-API-4 HST\" at 12%.",
   "Have a customer created for this test, \"ST-API-4 Shop\", with Taxes on \"Default Tax Settings\" and a saved Ship To address \"ST-API-4 Yard\" (4440 Quorlan Way, Kelowna, British Columbia V1Y 9K4) with Taxes \"ST-API-4 HST\", set as its default Ship To; note the customer's id."],
  [("Send the Public API request that creates a work order for \"ST-API-4 Shop\", with no asset.", ["The response is 200; note the new work order's number (work order ST-API-4)."]),
   ("In the app, open work order ST-API-4.", ["Work order ST-API-4 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-API-4 Yard\"."]),
   ("Add a line with one part sold at $100.00 and no labor.", ["The line shows the part at $100.00."]),
   ("Open the Finance tab.", ["The tax is $12.00 (12% of $100.00) and the total $112.00."])],
  R(8, "S8-R9", "S8-R3"), basis=["S8-R9"])

C("ST-API-05", S, "A Public API work order on an asset takes the asset's Ship To",
  [API, signin(CV, WCE, extra=" (to check the work order in the app)"),
   "Have a customer created for this test, \"ST-API-5 Shop\", with two saved Ship To addresses, \"ST-API-5 Default Yard\" (4450 Quorlan Way, Kelowna, British Columbia V1Y 9K5), its default Ship To, and \"ST-API-5 Asset Yard\" (4550 Quorlan Way, Kelowna, British Columbia V1Y 9L5), and an asset \"ST-API-5 Unit\" whose Ship To is \"ST-API-5 Asset Yard\"; note both ids."],
  [("Send the Public API request that creates a work order for \"ST-API-5 Shop\" on asset \"ST-API-5 Unit\".", ["The response is 200; note the new work order's number (work order ST-API-5)."]),
   ("In the app, open work order ST-API-5.", ["Work order ST-API-5 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-API-5 Asset Yard\"."])],
  R(8, "S8-R9", "S8-R1"), basis=["S8-R9"])

# ---------------- Release day and what must not change ----------------
S = 17
C("ST-REL-01", S, "Without a Ship To an invoice prints exactly as on production",
  [signin(CV, WCE, FIN), "Use the build under test and production, with the same document design on both (check it once with the modern design and once with the legacy design).",
   "On each side, have a customer created for this test, \"ST-REL-1 Shop\", with the same address, and an invoiced work order for it with the same single line at $100.00 and no Ship To (\"This customer\" on the build).",
   SAME, SITTING],
  [("On both sides, open the work order's invoice PDF.", ["The two PDFs show the same blocks in the same places with the same headings and text; no Ship To block or banner prints on the build."])],
  R(11, "S11-N1", extra="SV-13430"), basis=["S11-N1", "BC-UNCHANGED", "GOAL-4"])

C("ST-REL-02", S, "Without a Ship To the work order's tax and total match production",
  [signin(CV, WCE, FIN), "Use the build under test and production, at locations with the same tax setup.",
   "On each side, have a customer created for this test, \"ST-REL-2 Shop\", with Taxes on \"Default Tax Settings\", and an Estimate work order for it with one part sold at $100.00 and no labor, fees or shop supplies (Ship To \"This customer\" on the build).",
   SAME, SITTING],
  [("On both sides, open the work order's Finance tab.", ["Both show the same tax name, the same tax amount and the same total."])],
  R(9, "S9-R3", extra="SV-13430"), basis=["BC-UNCHANGED", "GOAL-4"])

C("ST-REL-03", S, "On release day existing work orders read This customer",
  [signin(CV, WCE), "Use the production test account at the test location, right after the Ship To release.",
   "Have a work order made before the release (work order ST-REL-3), with a screenshot of its Customer card from before the release.", SAME, SITTING],
  [("Open work order ST-REL-3.", ["Work order ST-REL-3 opens."]),
   ("Expand the Customer card.", ["A \"Ship To\" field under Bill To reads \"This customer\".", "Every other field matches the screenshot from before the release."])],
  R(5, "S5-R1", extra="SV-13430"), auto=H_PROD, basis=["REL-1", "REL-NOMIGRATE"])

C("ST-REL-04", S, "On release day no customer has saved Ship To addresses",
  [signin(CV, CCE), "Use the production test account right after the Ship To release.", "Have a customer made before the release, \"ST-REL-4 Shop\"."],
  [("Open the customer page of \"ST-REL-4 Shop\".", ["The left card shows no \"Ship To\" line."]),
   ("Click \"Edit Customer\".", ["The \"Ship To\" field reads \"This customer\"."]),
   ("Click the \"Ship To\" field.", ["The list shows only \"ST-REL-4 Shop\" (\"This customer\") and \"Add Address\"."])],
  R(1, "S1-R1", extra="SV-13430"), auto=H_PROD, basis=["REL-2", "REL-NOMIGRATE"])

C("ST-REL-05", S, "On release day the Sales Tax report's Ship To column is blank",
  [signin(CV, "'Reports' page access", FIN), "Use the production test account right after the Ship To release.",
   "Have invoices made before the release in last month's Sales Tax report, with a screenshot of the report from before the release.", SAME, SITTING],
  [("Open Reports → Sales Tax for last month.", ["A \"Ship To\" column sits after Customer and is blank on every invoice.", "Every other column and total matches the screenshot from before the release."])],
  R(12, "S12-R4", "S12-N2", extra="SV-13430"), auto=H_PROD, basis=["REL-4"])

C("ST-REL-06", S, "Invoices made before the release never print a Ship To",
  [signin(CV, FIN), "Use the production test account right after the Ship To release.",
   "Have an invoice made before the release (invoice ST-REL-6), with its PDF saved before the release.", SAME, SITTING],
  [("Open invoice ST-REL-6's PDF.", ["No Ship To block or banner prints; it matches the PDF saved before the release."])],
  R(11, "S11-N4", extra="SV-13430"), auto=H_PROD, basis=["S11-N4"])

PICK = [("Customer", "Edit Customer", "Open the customer page of a customer created for this test, \"ST-REL-7 Shop\".", "Click \"Edit Customer\"."),
        ("Vendor", "Edit Vendor", "Open Parts → Vendors.", "Open a vendor created for this test, \"ST-REL-8 Vendor\", for editing."),
        ("Location", "the location window", "Open Settings → Locations.", "Open a location for editing."),
        ("Remit To address", "the Remit To address window", "Open the location's Remit To settings.", "Open the Remit To address for editing."),
        ("Organization", "the organization window", "Open Settings → Settings.", "Open the organization's details for editing."),
        ("IBS Remit To", "the IBS Remit To window", "Open Settings → Integrations → IBS.", "Open the IBS Remit To address for editing.")]
for i, (nm, win, open1, open2) in enumerate(PICK):
    C(f"ST-REL-{7 + i:02d}", S, f"In the {nm} window typing after a country pick starts a new search",
      [signin(CV, CCE, WCE, "'App Settings'") if nm in ("Customer", "Vendor") else signin("'App Settings'", extra=" and can edit locations, the organization and IBS settings")] +
      ([f"Have a customer created for this test, \"ST-REL-7 Shop\", in Canada."] if nm == "Customer" else []) +
      ([f"Have a vendor created for this test, \"ST-REL-8 Vendor\", in Canada."] if nm == "Vendor" else []) +
      (["The organization uses IBS, so the IBS Remit To window can be opened."] if nm == "IBS Remit To" else []),
      [(open1, ["The page opens."]), (open2, [f"{win[0].upper() + win[1:]} opens."]),
       ("Click the Country field, which reads \"Canada\".", ["The country list opens."]),
       ("Type \"mex\".", ["The list shows countries matching \"mex\" (\"Mexico\"): the typing started a new search instead of adding to \"Canada\"."]),
       ("Close the window without saving.", ["The window closes; nothing was changed."])],
      R(3, "S3-R12", extra="SV-13430"), basis=["S3-R12", "REL-5"])

C("ST-REL-13", S, "Windows outside Ship To keep today's closing behavior",
  [signin(CV, CCE, extra=" and can open Edit Asset"), "Use the build under test and production.",
   "On each side, have a customer created for this test, \"ST-REL-13 Shop\", with an asset \"ST-REL-13 Unit\".", SAME, SITTING],
  [("On both sides, open asset \"ST-REL-13 Unit\".", ["The asset page opens."]),
   ("On both sides, open Edit Asset.", ["The Edit Asset window opens."]),
   ("On both sides, type \"ST-REL-13 change\" in Notes.", ["Notes shows the text."]),
   ("On both sides, click the close X.", ["The build behaves exactly as production does for this window (asks or closes in the same way)."])],
  R(1, "S1-R11", extra="SV-13523"), basis=["OOS-CLOSE"])

C("ST-REL-14", S, "The Work Orders list shows no Ship To",
  [signin(CV, WCE), "Have a customer created for this test, \"ST-REL-14 Shop\", with a saved Ship To address \"ST-REL-14 Yard\" at 1714 Ellis Street, Kelowna, British Columbia V1Y 9M4.",
   "Have an Estimate work order for \"ST-REL-14 Shop\" created for this test with Ship To \"ST-REL-14 Yard\" (work order ST-REL-14)."],
  [("Open Work Orders.", ["Work order ST-REL-14 is listed with \"ST-REL-14 Shop\".", "No column or line shows \"ST-REL-14 Yard\" or a Ship To."])],
  R(5, "S5-R1", extra="SV-13430"), basis=["OOS-LISTS"])

C("ST-REL-15", S, "Board View and Tech View show no Ship To",
  [signin(CV, WCE, extra=" and can open Board View and Tech View"), "Have a customer created for this test, \"ST-REL-15 Shop\", with a saved Ship To address \"ST-REL-15 Yard\" at 1715 Ellis Street, Kelowna, British Columbia V1Y 9M5.",
   "Have an In Progress work order for \"ST-REL-15 Shop\" created for this test with Ship To \"ST-REL-15 Yard\", assigned to a technician (work order ST-REL-15)."],
  [("Open Board View.", ["Work order ST-REL-15's card shows \"ST-REL-15 Shop\" and no Ship To or \"ST-REL-15 Yard\"."]),
   ("Open Tech View for the assigned technician.", ["Work order ST-REL-15 shows with no Ship To or \"ST-REL-15 Yard\"."])],
  R(5, "S5-R1", extra="SV-13430"), basis=["OOS-LISTS"])

S = 6
C("ST-S6-26", S, "A deleted customer's saved addresses are never suggested",
  [signin(CV, CCE, "'Customers → Delete'"), "Have three customers created for this test: \"ST-S6-26 Shop\", in Canada; \"ST-S6-26 Gravillon Fleet\", with a saved Ship To address \"Old Yard\" at 1716 Ellis Street, Kelowna, British Columbia V1Y 9M6 and no documents; and \"ST-S6-26 Gravillon Yards\", with a full address of its own, so a match still shows."],
  [("Delete customer \"ST-S6-26 Gravillon Fleet\".", ["The customer is deleted."]),
   ("Open the customer page of \"ST-S6-26 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Type \"gravil\" in Name and wait a moment.", ["\"ST-S6-26 Gravillon Yards\" is suggested.", "\"ST-S6-26 Gravillon Fleet · Old Yard\" of the deleted customer is not suggested."])],
  R(6, "S6-R4", extra="SV-13636"), auto=HQ(11), basis=["ENG-SV-13636"])
