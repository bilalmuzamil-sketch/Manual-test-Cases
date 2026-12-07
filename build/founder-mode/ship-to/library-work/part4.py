from lib import *

LOC5 = "Work at a location whose own tax rate is 5%; below it is called the location's tax."
LINE100 = "one line carrying one part sold at $100.00, and no labor, fees or shop supplies"


def wo(n, res=None):
    return [(f"Open work order {n}.", [f"Work order {n} opens."]),
            ("Expand the Customer card.", res or ["The Customer card's expanded section shows."])]


def fin(res):
    return ("Open the Finance tab.", res)


def tax12(n):
    return f"Have a tax created for this test, \"{n} HST\" at 12%."


# ---------------- Story 8: starting Ship To ----------------
S = 8
P8 = signin(CV, WCE, FIN)
C("ST-S8-01", S, "A new work order takes the asset's Ship To over the customer's default",
  [P8, "Have a customer created for this test, \"ST-S8-1 Shop\", with two saved Ship To addresses: \"ST-S8-1 Default Yard\" (801 Harvey Avenue, Kelowna, British Columbia V1Y 6C1), its default Ship To, and \"ST-S8-1 Asset Yard\" (901 Harvey Avenue, Kelowna, British Columbia V1Y 6D1).",
   "\"ST-S8-1 Shop\" has an asset \"ST-S8-1 Unit\" whose Ship To is \"ST-S8-1 Asset Yard\"."],
  [("Create a new work order for \"ST-S8-1 Shop\" on asset \"ST-S8-1 Unit\" (work order ST-S8-1).", ["Work order ST-S8-1 opens in Estimate."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S8-1 Asset Yard\" with \"901 Harvey Avenue, Kelowna\" under it."])],
  R(S, "S8-R1", "S8-R8"), basis=["S8-R1", "S8-R8"])

C("ST-S8-02", S, "A new work order on an asset with no Ship To takes the customer's default",
  [P8, "Have a customer created for this test, \"ST-S8-2 Shop\", with a saved Ship To address \"ST-S8-2 Default Yard\" (802 Harvey Avenue, Kelowna, British Columbia V1Y 6C2), its default Ship To, and an asset \"ST-S8-2 Unit\" with no Ship To."],
  [("Create a new work order for \"ST-S8-2 Shop\" on asset \"ST-S8-2 Unit\" (work order ST-S8-2).", ["Work order ST-S8-2 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S8-2 Default Yard\"."])],
  R(S, "S8-R1"), basis=["S8-R1"])

C("ST-S8-03", S, "A new work order without an asset takes the customer's default",
  [P8, "Have a customer created for this test, \"ST-S8-3 Shop\", with a saved Ship To address \"ST-S8-3 Default Yard\" (803 Harvey Avenue, Kelowna, British Columbia V1Y 6C3), its default Ship To."],
  [("Create a new work order for \"ST-S8-3 Shop\" with no asset (work order ST-S8-3).", ["Work order ST-S8-3 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S8-3 Default Yard\"."])],
  R(S, "S8-R2"), basis=["S8-R2"])

C("ST-S8-04", S, "With no asset Ship To and no default a new work order is This customer",
  [P8, "Have a customer created for this test, \"ST-S8-4 Shop\", with a saved Ship To address \"ST-S8-4 Yard\" (804 Harvey Avenue, Kelowna, British Columbia V1Y 6C4), no default Ship To, and an asset \"ST-S8-4 Unit\" with no Ship To."],
  [("Create a new work order for \"ST-S8-4 Shop\" on asset \"ST-S8-4 Unit\" (work order ST-S8-4).", ["Work order ST-S8-4 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"This customer\"."])],
  R(S, "S8-R1", "S8-R2"), basis=["S8-R1", "S8-R2"])

C("ST-S8-05", S, "A default Ship To filled in on a new work order brings its tax",
  [P8, LOC5, tax12("ST-S8-5"),
   "Have a customer created for this test, \"ST-S8-5 Shop\", with Taxes on \"Default Tax Settings\" and a saved Ship To address \"ST-S8-5 Penticton Site\" (805 Harvey Avenue, Penticton, British Columbia V2A 6C5) with Taxes \"ST-S8-5 HST\", set as its default Ship To."],
  [("Create a new work order for \"ST-S8-5 Shop\" (work order ST-S8-5).", ["Work order ST-S8-5 opens with Ship To \"ST-S8-5 Penticton Site\"."]),
   ("Add a line with one part sold at $100.00 and no labor.", ["The line shows the part at $100.00."]),
   fin(["The estimate's tax is \"ST-S8-5 HST\" at 12%: $12.00 on $100.00, not the location's 5% ($5.00).", "The total is $112.00 ($100.00 + $12.00)."])],
  R(S, "S8-R3"), basis=["S8-R3", "KD-TAX-ALWAYS"])

C("ST-S8-06", S, "An asset's Ship To filled in on a new work order brings its tax",
  [P8, LOC5, tax12("ST-S8-6"),
   "Have a customer created for this test, \"ST-S8-6 Shop\", with Taxes on \"Default Tax Settings\", no default Ship To, a saved Ship To address \"ST-S8-6 Yard\" (806 Harvey Avenue, Kelowna, British Columbia V1Y 6C6) with Taxes \"ST-S8-6 HST\", and an asset \"ST-S8-6 Unit\" whose Ship To is \"ST-S8-6 Yard\"."],
  [("Create a new work order for \"ST-S8-6 Shop\" on asset \"ST-S8-6 Unit\" (work order ST-S8-6).", ["Work order ST-S8-6 opens with Ship To \"ST-S8-6 Yard\"."]),
   ("Add a line with one part sold at $100.00 and no labor.", ["The line shows the part at $100.00."]),
   fin(["The estimate's tax is $12.00 (12% of $100.00) and the total is $112.00."])],
  R(S, "S8-R3"), basis=["S8-R3"])

C("ST-S8-07", S, "A new part sale takes the customer's default and its tax",
  [signin(CV, PCE, FIN), LOC5, tax12("ST-S8-7"),
   "Have a customer created for this test, \"ST-S8-7 Shop\", with Taxes on \"Default Tax Settings\" and a saved Ship To address \"ST-S8-7 Drop Ship Location\" (422 Macaw Avenue, Vancouver, British Columbia V5K 6C7) with Taxes \"ST-S8-7 HST\", set as its default Ship To."],
  [("Create a new part sale for \"ST-S8-7 Shop\" (part sale ST-S8-7).", ["Part sale ST-S8-7 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S8-7 Drop Ship Location\" with \"422 Macaw Avenue, Vancouver\" under it."]),
   ("Add one part sold at $100.00.", ["The part shows at $100.00."]),
   fin(["The tax is $12.00 (12% of $100.00) and the total is $112.00."])],
  R(S, "S8-R2", "S8-R3", "S8-R7"), basis=["S8-R2", "S8-R3", "S8-R7"])

C("ST-S8-08", S, "New Work Order shows no Ship To field",
  [P8, "Have a customer created for this test, \"ST-S8-8 Shop\", with a saved Ship To address \"ST-S8-8 Yard\" (808 Harvey Avenue, Kelowna, British Columbia V1Y 6C8), its default Ship To."],
  [("Open Work Orders.", ["The work order list opens."]),
   ("Click \"New Work Order\".", ["The New Work Order window opens."]),
   ("Pick customer \"ST-S8-8 Shop\".", ["The window shows no \"Ship To\" field."])],
  R(S, "S8-R6"), basis=["S8-R6"])

C("ST-S8-09", S, "New Part Sale shows no Ship To field",
  [signin(CV, PCE), "Have a customer created for this test, \"ST-S8-9 Shop\", with a saved Ship To address \"ST-S8-9 Yard\" (809 Harvey Avenue, Kelowna, British Columbia V1Y 6C9), its default Ship To."],
  [("Open Parts → Part Sales.", ["The part sale list opens."]),
   ("Start a new part sale.", ["The new part sale window or page opens."]),
   ("Pick customer \"ST-S8-9 Shop\".", ["No \"Ship To\" field shows before the part sale is created."])],
  R(S, "S8-R6"), basis=["S8-R6"])

C("ST-S8-10", S, "A work order made from an appointment starts on the default",
  [signin(CV, WCE, "'Schedule → View'", extra=" and can create appointments"),
   "Have a customer created for this test, \"ST-S8-10 Shop\", with a saved Ship To address \"ST-S8-10 Yard\" (810 Harvey Avenue, Kelowna, British Columbia V1Y 7C1), its default Ship To, and an asset \"ST-S8-10 Unit\" with no Ship To.",
   "Have an appointment on the Schedule for \"ST-S8-10 Shop\" and \"ST-S8-10 Unit\" created for this test, with no work order yet."],
  [("Create a work order from that appointment (work order ST-S8-10).", ["Work order ST-S8-10 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S8-10 Yard\"."])],
  R(S, "S8-R7"), basis=["S8-R7"])

C("ST-S8-11", S, "A work order made from a due maintenance service starts on the asset's Ship To",
  [signin(CV, WCE, extra=" and can create work orders from Maintenance"),
   "Have a customer created for this test, \"ST-S8-11 Shop\", with two saved Ship To addresses, \"ST-S8-11 Default Yard\" (811 Harvey Avenue, Kelowna, British Columbia V1Y 7C2), its default Ship To, and \"ST-S8-11 Asset Yard\" (911 Harvey Avenue, Kelowna, British Columbia V1Y 7D2).",
   "\"ST-S8-11 Shop\" has an asset \"ST-S8-11 Unit\" whose Ship To is \"ST-S8-11 Asset Yard\", with a maintenance service that is due."],
  [("Create a work order from the due maintenance service of \"ST-S8-11 Unit\" (work order ST-S8-11).", ["Work order ST-S8-11 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S8-11 Asset Yard\"."])],
  R(S, "S8-R7", "S8-R1"), basis=["S8-R7"])

C("ST-S8-12", S, "A work order made from an inspection starts on the default",
  [signin(CV, WCE, extra=" and can create work orders from Inspections"),
   "Have a customer created for this test, \"ST-S8-12 Shop\", with a saved Ship To address \"ST-S8-12 Yard\" (812 Harvey Avenue, Kelowna, British Columbia V1Y 7C3), its default Ship To, and an asset \"ST-S8-12 Unit\" with no Ship To and a completed inspection that can create a work order."],
  [("Create a work order from that inspection of \"ST-S8-12 Unit\" (work order ST-S8-12).", ["Work order ST-S8-12 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S8-12 Yard\"."])],
  R(S, "S8-R7"), basis=["S8-R7"])

C("ST-S8-13", S, "Change Customer resets the Ship To to the new customer's default and tax",
  [P8, LOC5, "Have two taxes created for this test: \"ST-S8-13 HST\" at 12% and \"ST-S8-13 PST\" at 7%.",
   "Have two customers created for this test, both with Taxes on \"Default Tax Settings\": \"ST-S8-13 Old\", with a saved Ship To address \"ST-S8-13 Old Yard\" (813 Harvey Avenue, Kelowna, British Columbia V1Y 7C4) with Taxes \"ST-S8-13 HST\", and \"ST-S8-13 New\", with a saved Ship To address \"ST-S8-13 New Yard\" (913 Harvey Avenue, Kelowna, British Columbia V1Y 7D4) with Taxes \"ST-S8-13 PST\", set as its default Ship To.",
   f"Have an Estimate work order for \"ST-S8-13 Old\" created for this test with {LINE100}, whose Ship To is \"ST-S8-13 Old Yard\" (tax $12.00) (work order ST-S8-13)."],
  wo("ST-S8-13", ["The \"Ship To\" field reads \"ST-S8-13 Old Yard\"."]) + [
      ("Click \"Change Customer\" (the two arrows at the top right of the Customer card).", ["The customer picker opens."]),
      ("Pick \"ST-S8-13 New\".", ["\"ST-S8-13 New\" is picked."]),
      ("Confirm the change.", ["The customer reads \"ST-S8-13 New\" and the \"Ship To\" field reads \"ST-S8-13 New Yard\"."]),
      fin(["The tax is \"ST-S8-13 PST\" at 7%: $7.00 on $100.00, and the total is $107.00."])],
  R(S, "S8-R4", "S8-R3"), basis=["S8-R4"])

C("ST-S8-14", S, "Change Customer to a customer with no default resets to This customer",
  [P8, "Have two customers created for this test: \"ST-S8-14 Old\", with a saved Ship To address \"ST-S8-14 Old Yard\" (814 Harvey Avenue, Kelowna, British Columbia V1Y 7C5), and \"ST-S8-14 New\", with no default Ship To.",
   "Have an asset \"ST-S8-14 Unit\" of \"ST-S8-14 Old\" whose Ship To is \"ST-S8-14 Old Yard\".",
   "Have an Estimate work order for \"ST-S8-14 Old\" on \"ST-S8-14 Unit\" created for this test whose Ship To is \"ST-S8-14 Old Yard\" (work order ST-S8-14)."],
  wo("ST-S8-14") + [
      ("Click \"Change Customer\" (the two arrows at the top right of the Customer card).", ["The customer picker opens."]),
      ("Pick \"ST-S8-14 New\".", ["\"ST-S8-14 New\" is picked."]),
      ("Confirm the change.", ["The \"Ship To\" field reads \"This customer\": it re-defaults from the new customer, never from the asset."])],
  R(S, "S8-R4", "S8-R10"), basis=["S8-R4", "S8-R10"])

C("ST-S8-15", S, "Changing only the contact keeps the Ship To and its tax",
  [P8, LOC5, tax12("ST-S8-15"),
   "Have a customer created for this test, \"ST-S8-15 Shop\", with Taxes on \"Default Tax Settings\", two contacts \"ST-S8-15 Contact A\" and \"ST-S8-15 Contact B\", and a saved Ship To address \"ST-S8-15 Yard\" (815 Harvey Avenue, Kelowna, British Columbia V1Y 7C6) with Taxes \"ST-S8-15 HST\".",
   f"Have an Estimate work order for \"ST-S8-15 Shop\" created for this test with {LINE100}, contact \"ST-S8-15 Contact A\", whose Ship To is \"ST-S8-15 Yard\" (work order ST-S8-15)."],
  wo("ST-S8-15") + [
      ("Change the Contact to \"ST-S8-15 Contact B\".", ["The Contact reads \"ST-S8-15 Contact B\".", "The \"Ship To\" field still reads \"ST-S8-15 Yard\"."]),
      fin(["The tax is still $12.00 (12% of $100.00) and the total $112.00."])],
  R(S, "S8-R4"), basis=["S8-R4"])

C("ST-S8-16", S, "Change Customer on a part sale moved to Counter Sale resets to This customer",
  [signin(CV, PCE), "Know which customer is the organization's Counter Sale customer.",
   "Have a customer created for this test, \"ST-S8-16 Shop\", with a saved Ship To address \"ST-S8-16 Yard\" (816 Harvey Avenue, Kelowna, British Columbia V1Y 7C7).",
   "Have an open part sale for \"ST-S8-16 Shop\" created for this test whose Ship To is \"ST-S8-16 Yard\" (part sale ST-S8-16)."],
  [("Open part sale ST-S8-16.", ["Part sale ST-S8-16 opens."]),
   ("Click \"Change Customer\" on the Customer card.", ["The customer picker opens."]),
   ("Pick the Counter Sale customer.", ["The Counter Sale customer is picked."]),
   ("Confirm the change.", ["The customer is the Counter Sale customer."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"This customer\"."])],
  R(S, "S8-R4", extra="SV-13852"), basis=["S8-R4"])

C("ST-S8-17", S, "Splitting a work order copies its Ship To and tax to the new one",
  [P8, LOC5, tax12("ST-S8-17"),
   "Have a customer created for this test, \"ST-S8-17 Shop\", with Taxes on \"Default Tax Settings\" and two saved Ship To addresses: \"ST-S8-17 Default Yard\" (817 Harvey Avenue, Kelowna, British Columbia V1Y 7C8), its default Ship To, and \"ST-S8-17 Job Site\" (917 Harvey Avenue, Kelowna, British Columbia V1Y 7D8) with Taxes \"ST-S8-17 HST\".",
   "Have an Estimate work order for \"ST-S8-17 Shop\" created for this test with two lines, \"ST-S8-17 Line One\" and \"ST-S8-17 Line Two\" (each one part at $100.00, no labor, fees or shop supplies), whose Ship To is \"ST-S8-17 Job Site\" (work order ST-S8-17)."],
  [("Open work order ST-S8-17.", ["Work order ST-S8-17 opens."]),
   ("Split work order ST-S8-17, moving only \"ST-S8-17 Line Two\" to the new work order.", ["A new work order is created with \"ST-S8-17 Line Two\" (work order ST-S8-17-2)."]),
   ("Open work order ST-S8-17-2.", ["Work order ST-S8-17-2 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S8-17 Job Site\", not the default \"ST-S8-17 Default Yard\"."]),
   fin(["The tax is $12.00 (12% of $100.00) and the total is $112.00."])],
  R(S, "S8-R5"), basis=["S8-R5", "STATE-SPLIT"])

C("ST-S8-18", S, "Splitting a part sale copies its Ship To to the new part sale",
  [signin(CV, PCE), "Have a customer created for this test, \"ST-S8-18 Shop\", with two saved Ship To addresses: \"ST-S8-18 Default Yard\" (818 Harvey Avenue, Kelowna, British Columbia V1Y 7C9), its default Ship To, and \"ST-S8-18 Drop Site\" (918 Harvey Avenue, Kelowna, British Columbia V1Y 7D9).",
   "Have an open part sale for \"ST-S8-18 Shop\" created for this test with two parts, \"ST-S8-18 Part One\" and \"ST-S8-18 Part Two\", whose Ship To is \"ST-S8-18 Drop Site\" (part sale ST-S8-18)."],
  [("Open part sale ST-S8-18.", ["Part sale ST-S8-18 opens."]),
   ("Split part sale ST-S8-18, moving only \"ST-S8-18 Part Two\" to the new part sale.", ["A new part sale is created (part sale ST-S8-18-2)."]),
   ("Open part sale ST-S8-18-2.", ["Part sale ST-S8-18-2 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S8-18 Drop Site\"."])],
  R(S, "S8-R5"), basis=["S8-R5"])

C("ST-S8-19", S, "Reopening a paid work order copies its Ship To to the new work order",
  [P8, "Have a customer created for this test, \"ST-S8-19 Shop\", with two saved Ship To addresses: \"ST-S8-19 Default Yard\" (819 Harvey Avenue, Kelowna, British Columbia V1Y 8C1), its default Ship To, and \"ST-S8-19 Job Site\" (919 Harvey Avenue, Kelowna, British Columbia V1Y 8D1).",
   "Have a work order for \"ST-S8-19 Shop\" created for this test whose Ship To is \"ST-S8-19 Job Site\", invoiced and paid in full (work order ST-S8-19)."],
  [("Open work order ST-S8-19.", ["Work order ST-S8-19 opens as Paid."]),
   ("Reopen work order ST-S8-19 onto a new work order with the work order's reopen action.", ["A new work order opens (work order ST-S8-19-2)."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S8-19 Job Site\", not the default."])],
  R(S, "S8-R5"), basis=["S8-R5", "STATE-REOPEN"])

C("ST-S8-20", S, "Change Customer on an invoiced work order keeps its Ship To",
  [P8, "Have two customers created for this test: \"ST-S8-20 Old\", with a saved Ship To address \"ST-S8-20 Old Yard\" (820 Harvey Avenue, Kelowna, British Columbia V1Y 8C2), and \"ST-S8-20 New\", with a saved Ship To address \"ST-S8-20 New Yard\" (920 Harvey Avenue, Kelowna, British Columbia V1Y 8D2), its default Ship To.",
   "Have a work order for \"ST-S8-20 Old\" created for this test whose Ship To is \"ST-S8-20 Old Yard\", invoiced and not paid (work order ST-S8-20)."],
  wo("ST-S8-20") + [
      ("Click \"Change Customer\" (the two arrows at the top right of the Customer card).", ["The customer picker opens."]),
      ("Pick \"ST-S8-20 New\".", ["\"ST-S8-20 New\" is picked."]),
      ("Confirm the change.", ["The customer reads \"ST-S8-20 New\".", "The \"Ship To\" field still reads \"ST-S8-20 Old Yard\"."])],
  R(S, "S8-N2"), basis=["S8-N2", "STATE-CHANGE"])

C("ST-S8-21", S, "A default whose tax was deleted brings no tax",
  [signin(CV, WCE, FIN, STX), LOC5, "Have a tax created for this test, \"ST-S8-21 Gone\" at 9%, used by no document.",
   "Have a customer created for this test, \"ST-S8-21 Shop\", with Taxes on \"Default Tax Settings\" and a saved Ship To address \"ST-S8-21 Yard\" (821 Harvey Avenue, Kelowna, British Columbia V1Y 8C3) with Taxes \"ST-S8-21 Gone\", set as its default Ship To."],
  [("Open Settings → Taxes.", ["\"ST-S8-21 Gone\" is listed."]),
   ("Delete \"ST-S8-21 Gone\".", ["The tax is deleted."]),
   ("Create a new work order for \"ST-S8-21 Shop\" (work order ST-S8-21).", ["Work order ST-S8-21 opens with Ship To \"ST-S8-21 Yard\"."]),
   ("Add a line with one part sold at $100.00 and no labor.", ["The line shows the part at $100.00."]),
   fin(["The tax is the location's tax at 5%: $5.00 on $100.00, total $105.00, not 9%."])],
  R(S, "S8-N3", "S4-N2", extra="SV-13630"), basis=["S8-N3"])

# ---------------- Story 9: document's tax ----------------
S = 9
P9 = signin(CV, CCE, WCE, FIN)


def base9(n, extra=None, cust_tax="\"Default Tax Settings\""):
    return [P9, LOC5, tax12(n),
            f"Have a customer created for this test, \"{n} Shop\", with Taxes on {cust_tax}, and a saved Ship To address \"{n} Yard\" ({n[-2:].replace('-', '9')}10 Gordon Drive, Kelowna, British Columbia V1Y 9F1) with Taxes \"{n} HST\"."] + (extra or [])


C("ST-S9-01", S, "Picking a saved address by hand applies its tax with a toast",
  base9("ST-S9-1", [f"Have an Estimate work order for \"ST-S9-1 Shop\" created for this test with {LINE100}, whose Ship To reads \"This customer\" (work order ST-S9-1)."]),
  [fin(["The tax is the location's tax at 5%: $5.00, total $105.00."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"This customer\"."]),
   ("Pick \"ST-S9-1 Yard\" in the \"Ship To\" field.", ["A success toast reads \"Tax changed to ST-S9-1 HST (12%).\" and fades on its own."]),
   fin(["The tax is now $12.00 (12% of $100.00) and the total $112.00 ($100.00 + $12.00)."])],
  R(S, "S9-R1", "S9-R4"), basis=["S9-R1", "S9-R4", "Toast"])

C("ST-S9-02", S, "A one-off address applies the tax chosen with it",
  [P9, LOC5, tax12("ST-S9-2"), "Have a customer created for this test, \"ST-S9-2 Shop\", in Canada, with Taxes on \"Default Tax Settings\".",
   f"Have an Estimate work order for \"ST-S9-2 Shop\" created for this test with {LINE100} (work order ST-S9-2)."],
  wo("ST-S9-2") + [
      ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
      ("Click \"Add Address\".", ["The Add Address window opens."]),
      ("Untick \"Save to this customer's Ship To addresses\".", ["The box is unticked."]),
      ("Fill in Name \"ST-S9-2 Site\", Address 1 \"920 Gordon Drive\", City \"Kelowna\", ZIP/Postal Code \"V1Y 9F2\", State/Province \"British Columbia\" and Taxes \"ST-S9-2 HST (12%)\".", ["The fields show what was typed."]),
      ("Click \"Save\".", ["A toast reads \"Tax changed to ST-S9-2 HST (12%).\""]),
      fin(["The tax is $12.00 (12% of $100.00) and the total $112.00."])],
  R(S, "S9-R2", "S9-R4"), basis=["S9-R2"])

C("ST-S9-03", S, "A tax changed by hand on the work order stays when the Ship To changes",
  base9("ST-S9-3", ["Have a second tax created for this test, \"ST-S9-3 GST\" at 5%.",
                    f"Have an Estimate work order for \"ST-S9-3 Shop\" created for this test with {LINE100}, whose tax was changed by hand to \"ST-S9-3 GST\" and whose Ship To reads \"This customer\" (work order ST-S9-3)."]),
  wo("ST-S9-3") + [
      ("Pick \"ST-S9-3 Yard\" in the \"Ship To\" field.", ["The field reads \"ST-S9-3 Yard\".", "No \"Tax changed\" toast shows."]),
      fin(["The tax is still \"ST-S9-3 GST\": $5.00 (5% of $100.00), total $105.00, not 12%."])],
  R(S, "S9-R3", "S9-N1"), basis=["S9-R3", "S9-N1", "KD-PREC"])

C("ST-S9-04", S, "An exempt customer stays exempt whatever the Ship To",
  base9("ST-S9-4", [f"Have an Estimate work order for \"ST-S9-4 Shop\" created for this test with {LINE100}, whose Ship To reads \"This customer\" (work order ST-S9-4)."], cust_tax="\"Exempt\""),
  [fin(["No tax is charged: the total is $100.00."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"This customer\"."]),
   ("Pick \"ST-S9-4 Yard\" in the \"Ship To\" field.", ["The field reads \"ST-S9-4 Yard\". No \"Tax changed\" toast shows."]),
   fin(["Still no tax is charged: the total is $100.00, not $112.00."])],
  R(S, "S9-N2", "S9-R3"), basis=["S9-N2", "S9-R3"])

C("ST-S9-05", S, "The Ship To's tax wins over the customer's own tax",
  [P9, LOC5, "Have two taxes created for this test: \"ST-S9-5 HST\" at 12% and \"ST-S9-5 PST\" at 7%.",
   "Have a customer created for this test, \"ST-S9-5 Shop\", with Taxes \"ST-S9-5 PST\" and a saved Ship To address \"ST-S9-5 Yard\" (950 Gordon Drive, Kelowna, British Columbia V1Y 9F5) with Taxes \"ST-S9-5 HST\".",
   f"Have an Estimate work order for \"ST-S9-5 Shop\" created for this test with {LINE100}, whose Ship To reads \"This customer\" (work order ST-S9-5)."],
  [fin(["The tax is \"ST-S9-5 PST\": $7.00 on $100.00, total $107.00."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"This customer\"."]),
   ("Pick \"ST-S9-5 Yard\" in the \"Ship To\" field.", ["A toast reads \"Tax changed to ST-S9-5 HST (12%).\""]),
   fin(["The tax is $12.00 (12% of $100.00), total $112.00."])],
  R(S, "S9-R3"), basis=["S9-R3"])

C("ST-S9-06", S, "A Ship To with Default Tax Settings never changes the tax",
  [P9, LOC5, "Have a tax created for this test, \"ST-S9-6 PST\" at 7%.",
   "Have a customer created for this test, \"ST-S9-6 Shop\", with Taxes \"ST-S9-6 PST\" and a saved Ship To address \"ST-S9-6 Yard\" (960 Gordon Drive, Kelowna, British Columbia V1Y 9F6) with Taxes \"Default Tax Settings\".",
   f"Have an Estimate work order for \"ST-S9-6 Shop\" created for this test with {LINE100}, whose Ship To reads \"This customer\" (work order ST-S9-6)."],
  wo("ST-S9-6") + [
      ("Pick \"ST-S9-6 Yard\" in the \"Ship To\" field.", ["The field reads \"ST-S9-6 Yard\". No \"Tax changed\" toast shows."]),
      fin(["The tax is still the customer's \"ST-S9-6 PST\": $7.00 on $100.00, total $107.00."])],
  R(S, "S9-N3", "S9-R3"), basis=["S9-N3"])

C("ST-S9-07", S, "This customer removes the Ship To's tax and the tax falls back",
  base9("ST-S9-7", [f"Have an Estimate work order for \"ST-S9-7 Shop\" created for this test with {LINE100}, whose Ship To is \"ST-S9-7 Yard\" (tax $12.00) (work order ST-S9-7)."]),
  wo("ST-S9-7") + [
      ("Pick the \"ST-S9-7 Shop\" row (\"This customer\") in the \"Ship To\" field.", ["The field reads \"This customer\".", "A toast reads \"Tax changed to\" followed by the location's tax name and \"(5%).\""]),
      fin(["The tax is the location's tax: $5.00 (5% of $100.00), total $105.00."])],
  R(S, "S9-R6", "S9-R4"), basis=["S9-R6", "S9-R4"])

C("ST-S9-08", S, "With no tax left the toast says the tax changed back",
  [P9, "Work at a location that has no tax of its own.", tax12("ST-S9-8"),
   "Have a customer created for this test, \"ST-S9-8 Shop\", with Taxes on \"Default Tax Settings\" and a saved Ship To address \"ST-S9-8 Yard\" (980 Gordon Drive, Kelowna, British Columbia V1Y 9F8) with Taxes \"ST-S9-8 HST\".",
   f"Have an Estimate work order for \"ST-S9-8 Shop\" created for this test with {LINE100}, whose Ship To is \"ST-S9-8 Yard\" (tax $12.00) (work order ST-S9-8)."],
  wo("ST-S9-8") + [
      ("Pick the \"ST-S9-8 Shop\" row (\"This customer\") in the \"Ship To\" field.", ["A toast reads \"Tax changed back to your usual tax.\""]),
      fin(["No tax is charged: the total is $100.00."])],
  R(S, "S9-R5"), basis=["S9-R5", "Toast"])

C("ST-S9-09", S, "A Ship To tax change moves only the balance, not the deposit",
  base9("ST-S9-9", [f"Have an Estimate work order for \"ST-S9-9 Shop\" created for this test with {LINE100}, whose Ship To reads \"This customer\" (tax $5.00, total $105.00), with a $50.00 deposit taken (work order ST-S9-9)."]),
  [fin(["The total is $105.00, the deposit $50.00 and the balance $55.00 ($105.00 − $50.00)."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"This customer\"."]),
   ("Pick \"ST-S9-9 Yard\" in the \"Ship To\" field.", ["A toast reads \"Tax changed to ST-S9-9 HST (12%).\""]),
   fin(["The total is $112.00 ($100.00 + $12.00).", "The deposit is still $50.00.", "The balance is $62.00 ($112.00 − $50.00)."])],
  R(S, "S9-R7"), basis=["S9-R7"])

C("ST-S9-10", S, "A tax used by an open document's Ship To cannot be deleted",
  [signin(CV, WCE, STX), "Have two taxes created for this test: \"ST-S9-10 Used\" at 12% and \"ST-S9-10 Saved Only\" at 9%.",
   "Have a customer created for this test, \"ST-S9-10 Shop\", with two saved Ship To addresses: \"ST-S9-10 Yard\" (9100 Gordon Drive, Kelowna, British Columbia V1Y 9G1) with Taxes \"ST-S9-10 Used\", and \"ST-S9-10 Depot\" (9200 Gordon Drive, Kelowna, British Columbia V1Y 9G2) with Taxes \"ST-S9-10 Saved Only\", used by no document.",
   "Have an Estimate work order for \"ST-S9-10 Shop\" created for this test whose Ship To is \"ST-S9-10 Yard\" (work order ST-S9-10)."],
  [("Open Settings → Taxes.", ["Both taxes are listed."]),
   ("Try to delete \"ST-S9-10 Used\".", ["It cannot be deleted: the app treats it as in use, as for any tax in use. It stays listed."]),
   ("Delete \"ST-S9-10 Saved Only\".", ["It is deleted: a tax held only by a saved address is not in use."])],
  R(S, "S9-E1"), basis=["S9-E1"])

C("ST-S9-11", S, "A part sale takes the tax of a Ship To picked by hand",
  [signin(CV, PCE, FIN), LOC5, tax12("ST-S9-11"),
   "Have a customer created for this test, \"ST-S9-11 Shop\", with Taxes on \"Default Tax Settings\" and a saved Ship To address \"ST-S9-11 Drop Site\" (9110 Gordon Drive, Kelowna, British Columbia V1Y 9G3) with Taxes \"ST-S9-11 HST\".",
   "Have an open part sale for \"ST-S9-11 Shop\" created for this test with one part sold at $100.00, whose Ship To reads \"This customer\" (part sale ST-S9-11)."],
  [("Open part sale ST-S9-11.", ["Part sale ST-S9-11 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"This customer\"."]),
   ("Pick \"ST-S9-11 Drop Site\" in the \"Ship To\" field.", ["A toast reads \"Tax changed to ST-S9-11 HST (12%).\""]),
   fin(["The tax is $12.00 (12% of $100.00), total $112.00."])],
  R(S, "S9-R1", "S9-R4"), basis=["S9-R1"])

C("ST-S9-12", S, "A Ship To tax rounds to the cent the same way as a hand-set tax",
  [P9, LOC5, tax12("ST-S9-12"),
   "Have a customer created for this test, \"ST-S9-12 Shop\", with Taxes on \"Default Tax Settings\" and a saved Ship To address \"ST-S9-12 Yard\" (9120 Gordon Drive, Kelowna, British Columbia V1Y 9G4) with Taxes \"ST-S9-12 HST\".",
   "Have two Estimate work orders for \"ST-S9-12 Shop\" created for this test, each with one line carrying one part sold at $33.33 and no labor, fees or shop supplies: work order ST-S9-12-1, whose Ship To reads \"This customer\", and work order ST-S9-12-2, whose tax was changed by hand to \"ST-S9-12 HST\"."],
  wo("ST-S9-12-1") + [
      ("Pick \"ST-S9-12 Yard\" in the \"Ship To\" field.", ["A toast reads \"Tax changed to ST-S9-12 HST (12%).\""]),
      fin(["The tax is $4.00 (12% of $33.33 is $3.9996, shown to the cent) and the total $37.33."]),
      ("Open work order ST-S9-12-2's Finance tab.", ["The tax and total are the same as on work order ST-S9-12-1: $4.00 and $37.33."])],
  R(S, "S9-R1", extra="SV-13640"), basis=["S9-R1", "S14-R2", "R116"])

C("ST-S9-13", S, "Switching to a Ship To with no tax after one with a tax",
  [P9, LOC5, tax12("ST-S9-13"),
   "Have a customer created for this test, \"ST-S9-13 Shop\", with Taxes on \"Default Tax Settings\" and two saved Ship To addresses: \"ST-S9-13 Taxed Yard\" (9130 Gordon Drive, Kelowna, British Columbia V1Y 9G5) with Taxes \"ST-S9-13 HST\", and \"ST-S9-13 Plain Yard\" (9230 Gordon Drive, Kelowna, British Columbia V1Y 9G6) with Taxes \"Default Tax Settings\".",
   f"Have an Estimate work order for \"ST-S9-13 Shop\" created for this test with {LINE100}, whose Ship To is \"ST-S9-13 Taxed Yard\" (tax $12.00) (work order ST-S9-13)."],
  wo("ST-S9-13") + [
      ("Pick \"ST-S9-13 Plain Yard\" in the \"Ship To\" field.", ["The field reads \"ST-S9-13 Plain Yard\"; the toast, if any, is the one the PO's answer to question 2 names."]),
      fin(["The tax is as the PO's answer to question 2 says: kept at $12.00 (total $112.00) or back to the location's $5.00 (total $105.00)."])],
  R(S, "S9-N3", "S9-R3", "S9-R6"), auto=HQ(2), basis=["S9-N3", "S9-R3"])

# ---------------- Story 10: editing or deleting a used address ----------------
S = 10
P10 = signin(CV, CCE, WCE, PCE)


def edit_used(cust, addr, new_street):
    return [(f"Open the customer page of \"{cust}\".", ["The customer page opens."]),
            ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
            ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
            (f"Click the edit icon of \"{addr}\".", ["The Edit Address window opens."]),
            (f"Change Address 1 to \"{new_street}\".", [f"Address 1 reads \"{new_street}\"."])]


C("ST-S10-01", S, "Editing an address one open work order uses asks to update it",
  [P10, "Have a customer created for this test, \"ST-S10-1 Shop\", with a saved Ship To address \"ST-S10-1 Yard\" at 101 Richter Street, Kelowna, British Columbia V1Y 2T1.",
   "Have a work order for \"ST-S10-1 Shop\" created for this test in Approved status whose Ship To is \"ST-S10-1 Yard\" (work order ST-S10-1)."],
  edit_used("ST-S10-1 Shop", "ST-S10-1 Yard", "111 Richter Street") + [
      ("Click \"Save\" in the Edit Address window.", [
          "The window reads \"1 open work order uses ST-S10-1 Yard. Update it too?\"",
          "It lists \"Work order\" followed by work order ST-S10-1's number.",
          "Under the list it reads \"Invoiced documents never change.\"",
          "It offers \"Just The Saved Address\" and \"Update All\"."])],
  R(S, "S10-R1", "S10-R2"), basis=["S10-R1", "S10-R2", "M2"])

C("ST-S10-02", S, "The update question counts work orders, estimates and part sales in order",
  [P10, "Have a customer created for this test, \"ST-S10-2 Shop\", with a saved Ship To address \"ST-S10-2 Yard\" at 102 Richter Street, Kelowna, British Columbia V1Y 2T2.",
   "Have four open documents for \"ST-S10-2 Shop\" created for this test, each with Ship To \"ST-S10-2 Yard\": work orders ST-S10-2-1 and ST-S10-2-2 in Approved status, work order ST-S10-2-3 in Estimate status, and part sale ST-S10-2-4."],
  edit_used("ST-S10-2 Shop", "ST-S10-2 Yard", "112 Richter Street") + [
      ("Click \"Save\" in the Edit Address window.", [
          "The window reads \"2 open work orders, 1 estimate and 1 part sale use ST-S10-2 Yard. Update them too?\"",
          "The list shows \"Work order\" with the numbers of ST-S10-2-1 and ST-S10-2-2, \"Estimate\" with the number of ST-S10-2-3, and \"Part sale\" with the number of ST-S10-2-4."])],
  R(S, "S10-R1"), basis=["S10-R1", "M2"])

C("ST-S10-03", S, "The update question names only the kinds present",
  [P10, "Have a customer created for this test, \"ST-S10-3 Shop\", with a saved Ship To address \"ST-S10-3 Yard\" at 103 Richter Street, Kelowna, British Columbia V1Y 2T3.",
   "Have two Estimate work orders for \"ST-S10-3 Shop\" created for this test, each with Ship To \"ST-S10-3 Yard\" (work orders ST-S10-3-1 and ST-S10-3-2), and no other open document using it."],
  edit_used("ST-S10-3 Shop", "ST-S10-3 Yard", "113 Richter Street") + [
      ("Click \"Save\" in the Edit Address window.", ["The window reads \"2 open estimates use ST-S10-3 Yard. Update them too?\"", "Both are listed as \"Estimate\" with their numbers."])],
  R(S, "S10-R1"), basis=["S10-R1", "M2"])

C("ST-S10-04", S, "Just The Saved Address leaves open documents on their old copy",
  [P10, "Have a customer created for this test, \"ST-S10-4 Shop\", with a saved Ship To address \"ST-S10-4 Yard\" at 104 Richter Street, Kelowna, British Columbia V1Y 2T4.",
   "Have an Estimate work order for \"ST-S10-4 Shop\" created for this test whose Ship To is \"ST-S10-4 Yard\" (work order ST-S10-4)."],
  edit_used("ST-S10-4 Shop", "ST-S10-4 Yard", "114 Richter Street") + [
      ("Click \"Save\" in the Edit Address window.", ["The update question shows."]),
      ("Click \"Just The Saved Address\".", ["The Edit Address window closes."]),
      ("Click \"Save\" in the Edit Customer window.", ["The window closes."]),
      ("Open work order ST-S10-4.", ["Work order ST-S10-4 opens."]),
      ("Expand the Customer card.", ["The Ship To hint line still reads \"104 Richter Street, Kelowna\"."])],
  R(S, "S10-R3"), basis=["S10-R3"])

C("ST-S10-05", S, "Update All changes every open document but never an invoiced one",
  [signin(CV, CCE, WCE, PCE, FIN), "Have a customer created for this test, \"ST-S10-5 Shop\", with a saved Ship To address \"ST-S10-5 Yard\" at 105 Richter Street, Kelowna, British Columbia V1Y 2T5.",
   "Have three documents for \"ST-S10-5 Shop\" created for this test, each with Ship To \"ST-S10-5 Yard\": Estimate work order ST-S10-5-1, open part sale ST-S10-5-2, and work order ST-S10-5-3, which is invoiced."],
  edit_used("ST-S10-5 Shop", "ST-S10-5 Yard", "115 Richter Street") + [
      ("Click \"Save\" in the Edit Address window.", ["The question reads \"1 open estimate and 1 part sale use ST-S10-5 Yard. Update them too?\"; work order ST-S10-5-3 is not listed."]),
      ("Click \"Update All\".", ["The Edit Address window closes."]),
      ("Click \"Save\" in the Edit Customer window.", ["The window closes."]),
      ("Open work order ST-S10-5-1.", ["Work order ST-S10-5-1 opens."]),
      ("Expand the Customer card.", ["The Ship To hint line reads \"115 Richter Street, Kelowna\"."]),
      ("Open part sale ST-S10-5-2.", ["Part sale ST-S10-5-2 opens."]),
      ("Expand the Customer card.", ["The Ship To hint line reads \"115 Richter Street, Kelowna\"."]),
      ("Open work order ST-S10-5-3.", ["Work order ST-S10-5-3 opens."]),
      ("Expand the Customer card.", ["The Ship To hint line still reads \"105 Richter Street, Kelowna\": the invoiced work order did not change."])],
  R(S, "S10-R4", "S10-R2"), basis=["S10-R4", "S10-R2", "STATE-EDIT"])

C("ST-S10-06", S, "Update All moves the tax only where it was the address's old tax",
  [signin(CV, CCE, WCE, FIN), LOC5, "Have three taxes created for this test: \"ST-S10-6 T0\" at 7%, \"ST-S10-6 T1\" at 12% and \"ST-S10-6 T2\" at 15%.",
   "Have a customer created for this test, \"ST-S10-6 Shop\", with Taxes on \"Default Tax Settings\" and a saved Ship To address \"ST-S10-6 Yard\" at 106 Richter Street, Kelowna, British Columbia V1Y 2T6.",
   f"Have two Estimate work orders for \"ST-S10-6 Shop\" created for this test, each with {LINE100}, set up in this order: (1) with the address's Taxes on \"ST-S10-6 T0\", work order ST-S10-6-1 picks \"ST-S10-6 Yard\" (tax $7.00); (2) the address's Taxes is changed to \"ST-S10-6 T1\" with \"Just The Saved Address\"; (3) work order ST-S10-6-2 picks \"ST-S10-6 Yard\" (tax $12.00)."],
  [("Open the customer page of \"ST-S10-6 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click the edit icon of \"ST-S10-6 Yard\".", ["Taxes reads \"ST-S10-6 T1 (12%)\"."]),
   ("Change Taxes to \"ST-S10-6 T2 (15%)\".", ["Taxes reads \"ST-S10-6 T2 (15%)\"."]),
   ("Click \"Save\" in the Edit Address window.", ["The question \"2 open estimates use ST-S10-6 Yard. Update them too?\" shows."]),
   ("Click \"Update All\".", ["The Edit Address window closes."]),
   ("Click \"Save\" in the Edit Customer window.", ["The window closes."]),
   ("Open work order ST-S10-6-2's Finance tab.", ["The tax is now \"ST-S10-6 T2\": $15.00 on $100.00, total $115.00 (its tax was the address's old tax, T1)."]),
   ("Open work order ST-S10-6-1's Finance tab.", ["The tax is still \"ST-S10-6 T0\": $7.00, total $107.00 (its tax was not the address's old tax)."])],
  R(S, "S10-R5"), basis=["S10-R5"])

C("ST-S10-07", S, "Update All writes a Work Order Log entry on each updated work order",
  [signin(CV, CCE, WCE, HIST), "Have a customer created for this test, \"ST-S10-7 Shop\", with a saved Ship To address \"ST-S10-7 Yard\" at 107 Richter Street, Kelowna, British Columbia V1Y 2T7.",
   "Have two Estimate work orders for \"ST-S10-7 Shop\" created for this test, each with Ship To \"ST-S10-7 Yard\" (work orders ST-S10-7-1 and ST-S10-7-2)."],
  edit_used("ST-S10-7 Shop", "ST-S10-7 Yard", "117 Richter Street") + [
      ("Click \"Save\" in the Edit Address window.", ["The update question shows."]),
      ("Click \"Update All\".", ["The Edit Address window closes."]),
      ("Click \"Save\" in the Edit Customer window.", ["The window closes."]),
      ("Open work order ST-S10-7-1's Work Order Log.", ["The newest entry is \"Ship To changed\", from \"ST-S10-7 Yard · 107 Richter Street · Kelowna, British Columbia V1Y 2T7\" to \"ST-S10-7 Yard · 117 Richter Street · Kelowna, British Columbia V1Y 2T7\"."]),
      ("Open work order ST-S10-7-2's Work Order Log.", ["It has the same \"Ship To changed\" entry."])],
  R(S, "S10-R6", "S12-R1", extra="SV-13638"), basis=["S10-R6", "S12-R1"])

C("ST-S10-08", S, "Deleting a saved address leaves each document its copy as a one-off",
  [P10, "Have a customer created for this test, \"ST-S10-8 Shop\", with a saved Ship To address \"ST-S10-8 Yard\" at 108 Richter Street, Kelowna, British Columbia V1Y 2T8.",
   "Have an Estimate work order for \"ST-S10-8 Shop\" created for this test whose Ship To is \"ST-S10-8 Yard\" (work order ST-S10-8)."],
  [("Open the customer page of \"ST-S10-8 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click the edit icon of \"ST-S10-8 Yard\".", ["The Edit Address window opens."]),
   ("Click \"Delete\".", ["The confirmation reads \"Are you sure you want to delete the Ship To address \"ST-S10-8 Yard\"? Documents that already use it keep it.\""]),
   ("Confirm the delete.", ["\"ST-S10-8 Yard\" leaves the list."]),
   ("Click \"Save\" in the Edit Customer window.", ["The window closes."]),
   ("Open work order ST-S10-8.", ["Work order ST-S10-8 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field still reads \"ST-S10-8 Yard\" with \"108 Richter Street, Kelowna\" under it."]),
   ("Click the \"Ship To\" field.", ["\"ST-S10-8 Yard\" is listed right after the customer's row as the work order's one-off address, with a check mark and an edit icon."])],
  R(S, "S10-R7", "S5-E1", "S5-R6", extra="SV-13631"), basis=["S10-R7", "S5-E1", "STATE-DELETE"])

C("ST-S10-09", S, "Deleting the customer's default leaves the customer with no default",
  [signin(CV, CCE, WCE), "Have a customer created for this test, \"ST-S10-9 Shop\", with a saved Ship To address \"ST-S10-9 Yard\" at 109 Richter Street, Kelowna, British Columbia V1Y 2T9, set as its default Ship To, used by no document."],
  [("Open the customer page of \"ST-S10-9 Shop\".", ["The left card shows a \"Ship To\" line with \"ST-S10-9 Yard\"."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click the edit icon of \"ST-S10-9 Yard\".", ["The Edit Address window opens."]),
   ("Click \"Delete\".", ["The delete confirmation shows."]),
   ("Confirm the delete.", ["The Ship To field reads \"This customer\"."]),
   ("Click \"Save\" in the Edit Customer window.", ["The left card shows no \"Ship To\" line."]),
   ("Create a new work order for \"ST-S10-9 Shop\" (work order ST-S10-9).", ["Work order ST-S10-9 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"This customer\"."])],
  R(S, "S10-R8"), basis=["S10-R8"])

C("ST-S10-10", S, "A document at a location the user cannot reach keeps the old address",
  [signin(CV, CCE, WCE, extra=", with access to the test location only"),
   "Have a second location in the organization that this user cannot access; below it is called the other location.",
   "Have a customer created for this test, \"ST-S10-10 Shop\", with a saved Ship To address \"ST-S10-10 Yard\" at 1010 Richter Street, Kelowna, British Columbia V1Y 3T1.",
   "Have two Estimate work orders for \"ST-S10-10 Shop\" created for this test with Ship To \"ST-S10-10 Yard\": work order ST-S10-10-1 at the test location, and work order ST-S10-10-2 at the other location (created by a user who can reach it)."],
  edit_used("ST-S10-10 Shop", "ST-S10-10 Yard", "1110 Richter Street") + [
      ("Click \"Save\" in the Edit Address window.", ["The question reads \"2 open estimates use ST-S10-10 Yard. Update them too?\"", "Work order ST-S10-10-2's line ends in gray text \"(you can't edit it, so it keeps the old address)\". Work order ST-S10-10-1's does not."]),
      ("Click \"Update All\".", ["The Edit Address window closes."]),
      ("Click \"Save\" in the Edit Customer window.", ["The window closes."]),
      ("Open work order ST-S10-10-1.", ["Work order ST-S10-10-1 opens."]),
      ("Expand the Customer card.", ["The Ship To hint line reads \"1110 Richter Street, Kelowna\"."]),
      ("Sign in as a user who can reach the other location, and open work order ST-S10-10-2's Customer card.", ["The Ship To hint line still reads \"1010 Richter Street, Kelowna\"."])],
  R(S, "S10-N1", "S10-PRE"), basis=["S10-N1", "M3", "S10-PRE"])

C("ST-S10-11", S, "When no listed document can be edited Update All is hidden",
  [signin(CV, CCE, extra=" but not 'Work orders → Create & Edit' or 'Part sales → Create & Edit'"),
   "Have a customer created for this test, \"ST-S10-11 Shop\", with a saved Ship To address \"ST-S10-11 Yard\" at 1011 Richter Street, Kelowna, British Columbia V1Y 3T2.",
   "Have an Estimate work order for \"ST-S10-11 Shop\" created for this test with Ship To \"ST-S10-11 Yard\" (work order ST-S10-11)."],
  edit_used("ST-S10-11 Shop", "ST-S10-11 Yard", "1111 Richter Street") + [
      ("Click \"Save\" in the Edit Address window.", ["The question lists work order ST-S10-11 with \"(you can't edit it, so it keeps the old address)\".", "\"Just The Saved Address\" shows; \"Update All\" does not."])],
  R(S, "S10-N2", "S10-N1"), basis=["S10-N2"])

C("ST-S10-12", S, "Editing an address no open document uses saves without asking",
  [signin(CV, CCE), "Have a customer created for this test, \"ST-S10-12 Shop\", with a saved Ship To address \"ST-S10-12 Yard\" at 1012 Richter Street, Kelowna, British Columbia V1Y 3T3, used by no open work order or part sale."],
  edit_used("ST-S10-12 Shop", "ST-S10-12 Yard", "1112 Richter Street") + [
      ("Click \"Save\" in the Edit Address window.", ["The Edit Address window closes at once: no update question shows."]),
      ("Click \"Save\" in the Edit Customer window.", ["The window closes."]),
      ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
      ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
      ("Click the edit icon of \"ST-S10-12 Yard\".", ["Address 1 reads \"1112 Richter Street\": the edit was saved."])],
  R(S, "S10-N3"), basis=["S10-N3"])

C("ST-S10-13", S, "Editing a used address from a work order card asks to update",
  [P10, "Have a customer created for this test, \"ST-S10-13 Shop\", with a saved Ship To address \"ST-S10-13 Yard\" at 1013 Richter Street, Kelowna, British Columbia V1Y 3T4.",
   "Have an Estimate work order for \"ST-S10-13 Shop\" created for this test whose Ship To is \"ST-S10-13 Yard\" (work order ST-S10-13)."],
  wo("ST-S10-13") + [
      ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
      ("Click the edit icon of \"ST-S10-13 Yard\".", ["The Edit Address window opens."]),
      ("Change Address 1 to \"1113 Richter Street\".", ["Address 1 reads \"1113 Richter Street\"."]),
      ("Click \"Save\".", ["The question reads \"1 open estimate uses ST-S10-13 Yard. Update it too?\""]),
      ("Click \"Update All\".", ["The window closes and the card's hint line reads \"1113 Richter Street, Kelowna\"."])],
  R(S, "S10-R1", "S10-R4", "S5-R9", extra="SV-13631"), basis=["S10-R1", "S10-R4", "S5-R9"])
