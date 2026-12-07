from lib import *

P_CUST = signin(CV, CCE)


def open_edit_customer(name):
    return [(f"Open the customer page of \"{name}\".", ["The customer page opens."]),
            ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
            ("Click the \"Ship To\" field.", ["The Ship To list opens."])]


def add_addr(name):
    return open_edit_customer(name) + [("Click \"Add Address\".", ["The \"Add Address\" window opens."])]


# ---------------- Story 3: Add Address and Edit Address window ----------------
S = 3
C("ST-S3-01", S, "Add Address shows its title, fields in order and Cancel and Save",
  [P_CUST, "Have a customer created for this test, \"ST-S3-1 Shop\", in Canada."],
  add_addr("ST-S3-1 Shop")[:-1] + [
      ("Click \"Add Address\".", [
          "A window titled \"Add Address\" opens with a close X in its header.",
          "The fields read, in order: \"Name *\", \"Address 1 *\", \"City *\" beside \"ZIP/Postal Code *\", \"State/Province *\" beside \"Country\", \"Contact Phone\", \"Taxes\".",
          "Address 2 is not shown; a + sits beside Address 1.",
          "The footer shows \"Cancel\" and \"Save\", and no \"Delete\"."]),
      ("Hover over the + beside Address 1.", ["A tooltip reads \"Add Address 2\"."])],
  R(S, "S3-R1", "S3-R2", "S3-R3", "S3-R14"), basis=["S3-R1", "S3-R2", "S3-R3", "S3-R14"])

C("ST-S3-02", S, "The x beside Address 2 clears and hides it",
  [P_CUST, "Have a customer created for this test, \"ST-S3-2 Shop\", in Canada."],
  add_addr("ST-S3-2 Shop") + [
      ("Click the + beside Address 1.", ["An \"Address 2\" field shows with an x beside it."]),
      ("Type \"Gate 7\" in Address 2.", ["Address 2 reads \"Gate 7\"."]),
      ("Hover over the x beside Address 2.", ["A tooltip reads \"Remove Address 2\"."]),
      ("Click the x.", ["Address 2 is hidden again and the + is back beside Address 1."]),
      ("Click the + beside Address 1.", ["Address 2 shows empty: \"Gate 7\" was cleared."])],
  R(S, "S3-R3"), basis=["S3-R3"])

C("ST-S3-03", S, "Edit Address opens with Address 2 showing and a red Delete",
  [P_CUST, "Have a customer created for this test, \"ST-S3-3 Shop\", with a saved Ship To address \"ST-S3-3 Yard\" at 303 Bernard Avenue, Address 2 \"Unit 9\", Kelowna, British Columbia V1Y 5A3."],
  open_edit_customer("ST-S3-3 Shop") + [
      ("Click the edit icon of \"ST-S3-3 Yard\".", [
          "A window titled \"Edit Address\" opens with a close X.",
          "Address 2 shows \"Unit 9\" with an x beside it.",
          "A red \"Delete\" sits at the bottom left; \"Cancel\" and \"Save\" are in the footer."])],
  R(S, "S3-R1", "S3-R4", "S3-R14"), basis=["S3-R1", "S3-R4", "S3-R14"])

C("ST-S3-04", S, "Country lists Canada, then United States, then every country A to Z",
  [P_CUST, "Have a customer created for this test, \"ST-S3-4 Shop\", in Canada."],
  add_addr("ST-S3-4 Shop") + [
      ("Click the \"Country\" field.", ["The list starts with \"Canada\", then \"United States\", then a divider, then the other countries A to Z."]),
      ("Type \"germ\".", ["The list narrows to countries matching \"germ\", including \"Germany\"."])],
  R(S, "S3-R5"), basis=["S3-R5"])

C("ST-S3-05", S, "A new address starts on the customer's country",
  [P_CUST, "Work at a location in Canada.", "Have a customer created for this test, \"ST-S3-5 Shop\", whose own address is in the United States (Spokane, Washington 99201)."],
  add_addr("ST-S3-5 Shop")[:-1] + [("Click \"Add Address\".", ["The Add Address window opens with Country reading \"United States\"."])],
  R(S, "S3-R19", "S3-R6"), basis=["S3-R19"])

C("ST-S3-06", S, "A new address starts on the location's country when the customer has none",
  [P_CUST, "Work at a location in Canada.", "Have a customer created for this test, \"ST-S3-6 Shop\", saved with no country in its address."],
  add_addr("ST-S3-6 Shop")[:-1] + [("Click \"Add Address\".", ["The Add Address window opens with Country reading \"Canada\", the location's country."])],
  R(S, "S3-R19"), basis=["S3-R19"])

C("ST-S3-07", S, "In New Customer a new address starts on the Country picked so far",
  [P_CUST, "Work at a location in Canada."],
  [("Open Customers.", ["The customer list opens."]),
   ("Click \"New Customer\".", ["The New Customer window opens."]),
   ("Pick \"United States\" in the customer's Country field.", ["Country reads \"United States\"."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens with Country reading \"United States\"."])],
  R(S, "S3-R19"), basis=["S3-R19"])

C("ST-S3-08", S, "Edit Address keeps an address's own country",
  [P_CUST, "Have a customer created for this test, \"ST-S3-8 Shop\", in Canada, with a saved Ship To address \"ST-S3-8 Spokane Yard\" at 808 Division Street, Spokane, Washington 99202, United States."],
  open_edit_customer("ST-S3-8 Shop") + [
      ("Click the edit icon of \"ST-S3-8 Spokane Yard\".", ["Edit Address opens with Country reading \"United States\" and State/Province \"Washington\", not the customer's Canada."])],
  R(S, "S3-R6"), basis=["S3-R6"])

C("ST-S3-09", S, "State/Province for Canada is a searchable list and is required",
  [P_CUST, "Have a customer created for this test, \"ST-S3-9 Shop\", in Canada."],
  add_addr("ST-S3-9 Shop") + [
      ("Type \"alb\" in State/Province.", ["The list narrows to \"Alberta\"."]),
      ("Pick \"Alberta\".", ["State/Province reads \"Alberta\"."]),
      ("Clear State/Province.", ["State/Province is empty."]),
      ("Fill in Name \"ST-S3-9 Yard\", Address 1 \"309 Bernard Avenue\", City \"Calgary\" and ZIP/Postal Code \"T2C 4M9\".", ["The fields show what was typed."]),
      ("Click \"Save\".", ["\"Required\" shows under State/Province and the window stays open: nothing is saved."])],
  R(S, "S3-R7", "S3-N1"), basis=["S3-R7", "S3-N1"])

C("ST-S3-10", S, "For a country without a list State/Province is optional free text",
  [P_CUST, "Have a customer created for this test, \"ST-S3-10 Shop\", in Canada.",
   "Germany is taken here as a country with no State/Province list; if the app shows a list for Germany, use another country whose State/Province is a plain text box."],
  add_addr("ST-S3-10 Shop") + [
      ("Pick \"Germany\" in Country.", ["State/Province becomes a plain text box with no list."]),
      ("Fill in Name \"ST-S3-10 Berlin\", Address 1 \"Torstrasse 10\", City \"Berlin\" and ZIP/Postal Code \"10119\", leaving State/Province empty.", ["The fields show what was typed; State/Province is empty."]),
      ("Click \"Save\".", ["The window closes with no error: State/Province is optional and \"10119\" is accepted with no format check.", "\"ST-S3-10 Berlin\" is in the Ship To list."])],
  R(S, "S3-R8", "S3-R9"), basis=["S3-R8", "S3-R9"])

C("ST-S3-11", S, "ZIP/Postal Code is required for a country with no format check",
  [P_CUST, "Have a customer created for this test, \"ST-S3-11 Shop\", in Canada."],
  add_addr("ST-S3-11 Shop") + [
      ("Pick \"Germany\" in Country.", ["Country reads \"Germany\"."]),
      ("Fill in Name \"ST-S3-11 Berlin\", Address 1 \"Torstrasse 11\" and City \"Berlin\", leaving ZIP/Postal Code empty.", ["ZIP/Postal Code is empty."]),
      ("Click \"Save\".", ["\"Required\" shows under ZIP/Postal Code and the window stays open."])],
  R(S, "S3-R9", "S3-N1"), basis=["S3-R9", "S3-N1"])

C("ST-S3-12", S, "A Canadian postal code of the wrong shape shows Enter a valid postal code",
  [P_CUST, "Have a customer created for this test, \"ST-S3-12 Shop\", in Canada."],
  add_addr("ST-S3-12 Shop") + [
      ("Fill in Name \"ST-S3-12 Yard\", Address 1 \"312 Bernard Avenue\", City \"Kelowna\", State/Province \"British Columbia\" and ZIP/Postal Code \"V1Y 4R\".", ["The fields show what was typed; Country reads \"Canada\"."]),
      ("Click \"Save\".", ["\"Enter a valid postal code\" shows under ZIP/Postal Code and the window stays open."]),
      ("Change ZIP/Postal Code to \"V1Y 4R2\".", ["The message under ZIP/Postal Code goes away."]),
      ("Click \"Save\".", ["The window closes and \"ST-S3-12 Yard\" is in the Ship To list."])],
  R(S, "S3-R9", "S3-N2"), basis=["S3-R9", "S3-N2"])

C("ST-S3-13", S, "A US ZIP of the wrong shape shows Enter a valid ZIP code",
  [P_CUST, "Have a customer created for this test, \"ST-S3-13 Shop\", in Canada."],
  add_addr("ST-S3-13 Shop") + [
      ("Pick \"United States\" in Country.", ["Country reads \"United States\"."]),
      ("Fill in Name \"ST-S3-13 Spokane\", Address 1 \"313 Division Street\", City \"Spokane\", State/Province \"Washington\" and ZIP/Postal Code \"9920\".", ["The fields show what was typed."]),
      ("Click \"Save\".", ["\"Enter a valid ZIP code\" shows under ZIP/Postal Code and the window stays open."]),
      ("Change ZIP/Postal Code to \"99201-1234\".", ["ZIP/Postal Code reads \"99201-1234\"."]),
      ("Click \"Save\".", ["The window closes: \"99201-1234\" is accepted.", "\"ST-S3-13 Spokane\" is in the Ship To list."])],
  R(S, "S3-R9", "S3-N2"), basis=["S3-R9", "S3-N2"])

C("ST-S3-14", S, "A Canadian postal code is shown in capitals with one space",
  [P_CUST, "Have a customer created for this test, \"ST-S3-14 Shop\", in Canada."],
  add_addr("ST-S3-14 Shop") + [
      ("Type \"t2c4m5\" in ZIP/Postal Code.", ["ZIP/Postal Code reads \"t2c4m5\"."]),
      ("Click in the Name field.", ["ZIP/Postal Code now reads \"T2C 4M5\"."])],
  R(S, "S3-R10"), basis=["S3-R10"])

C("ST-S3-15", S, "A nine-digit US ZIP gets a hyphen on leaving the field",
  [P_CUST, "Have a customer created for this test, \"ST-S3-15 Shop\", in Canada."],
  add_addr("ST-S3-15 Shop") + [
      ("Pick \"United States\" in Country.", ["Country reads \"United States\"."]),
      ("Type \"992011234\" in ZIP/Postal Code.", ["ZIP/Postal Code reads \"992011234\"."]),
      ("Click in the Name field.", ["ZIP/Postal Code now reads \"99201-1234\"."])],
  R(S, "S3-R10"), basis=["S3-R10"])

C("ST-S3-16", S, "Contact Phone is optional and formatted like the customer's phone",
  [P_CUST, "Have a customer created for this test, \"ST-S3-16 Shop\", in Canada."],
  add_addr("ST-S3-16 Shop") + [
      ("Type \"2505550116\" in Contact Phone.", ["The digits are shown in the same format the Edit Customer window gives the same digits for a Canadian customer's phone."]),
      ("Clear Contact Phone.", ["Contact Phone is empty."]),
      ("Fill in Name \"ST-S3-16 Yard\", Address 1 \"316 Bernard Avenue\", City \"Kelowna\", ZIP/Postal Code \"V1Y 5B6\" and State/Province \"British Columbia\".", ["The fields show what was typed."]),
      ("Click \"Save\".", ["The window closes with no error: Contact Phone is optional.", "\"ST-S3-16 Yard\" is in the Ship To list."])],
  R(S, "S3-R11"), basis=["S3-R11"])

C("ST-S3-17", S, "Saving with every field empty shows Required under each required field",
  [P_CUST, "Have a customer created for this test, \"ST-S3-17 Shop\", in Canada."],
  add_addr("ST-S3-17 Shop") + [
      ("Click \"Save\" without typing anything.", ["\"Required\" shows under Name, Address 1, City, ZIP/Postal Code and State/Province.", "The window stays open."]),
      ("Click \"Cancel\".", ["The Add Address window closes.", "The Ship To list has no new address: only the customer row and \"Add Address\"."])],
  R(S, "S3-N1"), basis=["S3-N1"])

C("ST-S3-18", S, "A second address at the same street, city and postal code is refused",
  [P_CUST, "Have a customer created for this test, \"ST-S3-18 Shop\", in Canada, with a saved Ship To address \"ST-S3-18 Yard\" at 318 Bernard Avenue, Kelowna, British Columbia V1Y 5B8."],
  add_addr("ST-S3-18 Shop") + [
      ("Fill in Name \"ST-S3-18 Copy\", Address 1 \"318  BERNARD avenue\" (two spaces), City \"KELOWNA\", State/Province \"British Columbia\" and ZIP/Postal Code \"v1y5b8\".", ["The fields show what was typed."]),
      ("Click \"Save\".", ["\"Already saved as ST-S3-18 Yard\" shows under Address 1 and the window stays open."]),
      ("Change City to \"Vernon\".", ["City reads \"Vernon\"."]),
      ("Click \"Save\".", ["The window closes: with a different city it is a new address.", "The Ship To list shows both \"ST-S3-18 Yard\" and \"ST-S3-18 Copy\"."])],
  R(S, "S3-N3", "S3-N4"), basis=["S3-N3", "S3-N4", "Field-dup"])

C("ST-S3-19", S, "Saving the customer's own address asks to use This customer instead",
  [P_CUST, "Have a customer created for this test, \"ST-S3-19 Shop\", whose own address is 319 Bernard Avenue, Kelowna, British Columbia V1Y 5B9, Canada, with no Address 2."],
  add_addr("ST-S3-19 Shop") + [
      ("Fill in Name \"ST-S3-19 Same\", Address 1 \"319, BERNARD Avenue\", City \"kelowna\", State/Province \"British Columbia\" and ZIP/Postal Code \"V1Y5B9\".", ["The fields show what was typed."]),
      ("Click \"Save\".", ["The window asks \"This is the customer's own address. Use This customer instead?\" with \"Keep This Address\" and \"Use This Customer\"."])],
  R(S, "S3-R17", "S5-N6", extra="SV-13631"), basis=["S3-R17", "S5-N6", "Own"])

C("ST-S3-20", S, "Keep This Address saves the customer's own address as typed",
  [P_CUST, "Have a customer created for this test, \"ST-S3-20 Shop\", whose own address is 320 Bernard Avenue, Kelowna, British Columbia V1Y 6A1, Canada, with no Address 2."],
  add_addr("ST-S3-20 Shop") + [
      ("Fill in Name \"ST-S3-20 Same\", Address 1 \"320 Bernard Avenue\", City \"Kelowna\", State/Province \"British Columbia\" and ZIP/Postal Code \"V1Y 6A1\".", ["The fields show what was typed."]),
      ("Click \"Save\".", ["The question \"This is the customer's own address. Use This customer instead?\" shows."]),
      ("Click \"Keep This Address\".", ["The window closes.", "\"ST-S3-20 Same\" is in the Ship To list."])],
  R(S, "S3-R18"), basis=["S3-R18"])

C("ST-S3-21", S, "Use This Customer sets the work order's Ship To to This customer",
  [signin(CV, CCE, WCE),
   "Have a customer created for this test, \"ST-S3-21 Shop\", whose own address is 321 Bernard Avenue, Kelowna, British Columbia V1Y 6A2, Canada, with no Address 2, and a saved Ship To address \"ST-S3-21 Yard\" at 421 Bernard Avenue, Kelowna, British Columbia V1Y 6B2.",
   "Have an Estimate work order for \"ST-S3-21 Shop\" created for this test whose Ship To is \"ST-S3-21 Yard\" (work order ST-S3-21)."],
  [("Open work order ST-S3-21.", ["Work order ST-S3-21 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field reads \"ST-S3-21 Yard\"."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click \"Add Address\".", ["The Add Address window opens."]),
   ("Fill in Name \"ST-S3-21 Same\", Address 1 \"321 Bernard Avenue\", City \"Kelowna\", State/Province \"British Columbia\" and ZIP/Postal Code \"V1Y 6A2\".", ["The fields show what was typed."]),
   ("Click \"Save\".", ["The question \"This is the customer's own address. Use This customer instead?\" shows."]),
   ("Click \"Use This Customer\".", ["The window closes.", "The \"Ship To\" field reads \"This customer\".", "\"ST-S3-21 Same\" is not added to the Ship To list."])],
  R(S, "S3-R18"), basis=["S3-R18"])

C("ST-S3-22", S, "Add Address closes at once on X, Cancel or Escape when nothing changed",
  [P_CUST, "Have a customer created for this test, \"ST-S3-22 Shop\", in Canada."],
  add_addr("ST-S3-22 Shop") + [
      ("Press Escape.", ["The Add Address window closes at once, with no question. Edit Customer stays open."]),
      ("Click \"Add Address\" in the Ship To list.", ["The Add Address window opens."]),
      ("Click \"Cancel\".", ["The Add Address window closes at once, with no question."]),
      ("Click \"Add Address\" in the Ship To list.", ["The Add Address window opens."]),
      ("Click the close X of the Add Address window.", ["The Add Address window closes at once, with no question."])],
  R(S, "S3-R16"), basis=["S3-R16", "KD-FORM"])

C("ST-S3-23", S, "Add Address asks before closing after a change",
  [P_CUST, "Have a customer created for this test, \"ST-S3-23 Shop\", in Canada."],
  add_addr("ST-S3-23 Shop") + [
      ("Type \"ST-S3-23 Yard\" in Name.", ["Name reads \"ST-S3-23 Yard\"."]),
      ("Press Escape.", ["A confirmation asks \"Are you sure you want to close this dialog?\"."])],
  R(S, "S3-R16"), basis=["S3-R16", "Close"])

C("ST-S3-24", S, "A click outside Add Address never closes it",
  [P_CUST, "Have a customer created for this test, \"ST-S3-24 Shop\", in Canada."],
  add_addr("ST-S3-24 Shop") + [
      ("Type \"ST-S3-24 Yard\" in Name.", ["Name reads \"ST-S3-24 Yard\"."]),
      ("Click on the darkened page outside the Add Address window.", ["The Add Address window stays open and Name still reads \"ST-S3-24 Yard\"."])],
  R(S, "S3-R16"), basis=["S3-R16", "KD-FORM"])

C("ST-S3-25", S, "Picking an Address 1 suggestion fills the address and an empty Name",
  [P_CUST, "Have a customer created for this test, \"ST-S3-25 Shop\", in Canada.", "The address suggestion service works on the build under test."],
  add_addr("ST-S3-25 Shop") + [
      ("Type a real street near the test location into Address 1, for this test \"1960 Spall Road\".", ["Address suggestions open under Address 1."]),
      ("Pick the first suggestion.", ["Address 1, City, State/Province, ZIP/Postal Code and Country are filled from the suggestion.", "Name, which was empty, is filled in too."])],
  R(S, "S3-R13"), basis=["S3-R13"])

C("ST-S3-26", S, "An Address 1 suggestion keeps a Name that was already typed",
  [P_CUST, "Have a customer created for this test, \"ST-S3-26 Shop\", in Canada.", "The address suggestion service works on the build under test."],
  add_addr("ST-S3-26 Shop") + [
      ("Type \"ST-S3-26 Yard\" in Name.", ["Name reads \"ST-S3-26 Yard\"."]),
      ("Type \"1960 Spall Road\" in Address 1.", ["Address suggestions open under Address 1."]),
      ("Pick the first suggestion.", ["Address 1, City, State/Province, ZIP/Postal Code and Country are filled.", "Name still reads \"ST-S3-26 Yard\"."])],
  R(S, "S3-R13"), basis=["S3-R13"])

C("ST-S3-27", S, "In Edit Address Name offers address suggestions, not other customers",
  [P_CUST, "The address suggestion service works on the build under test.",
   "Have a customer created for this test, \"ST-S3-27 Shop\", in Canada, with a saved Ship To address \"ST-S3-27 Yard\" at 327 Bernard Avenue, Kelowna, British Columbia V1Y 6A7.",
   "Have another customer created for this test, \"ST-S3-27 Spall Fleet\", so a name search for \"Spall\" would find a customer."],
  open_edit_customer("ST-S3-27 Shop") + [
      ("Click the edit icon of \"ST-S3-27 Yard\".", ["The Edit Address window opens."]),
      ("Replace Name with \"1960 Spall\".", ["Address suggestions open under Name.", "No \"From other customers\" heading shows, and \"ST-S3-27 Spall Fleet\" is not offered."])],
  R(S, "S3-R13", "S6-R14", extra="SV-13632"), basis=["S3-R13", "S6-R14"])

C("ST-S3-28", S, "Typing in Country after a pick starts a new search",
  [P_CUST, "Have a customer created for this test, \"ST-S3-28 Shop\", in Canada."],
  add_addr("ST-S3-28 Shop") + [
      ("Click the \"Country\" field.", ["The country list opens; Country reads \"Canada\"."]),
      ("Type \"mex\".", ["The list shows countries matching \"mex\" (\"Mexico\"); the typing did not add to \"Canada\"."])],
  R(S, "S3-R12"), basis=["S3-R12"])

C("ST-S3-29", S, "On a phone Add Address shows one column with full-width buttons",
  [signin(CV, CCE, WCE), "Use a phone, or a browser window 390 pixels wide.",
   "Have a customer created for this test, \"ST-S3-29 Shop\", in Canada.",
   "Have an Estimate work order for \"ST-S3-29 Shop\" created for this test (work order ST-S3-29)."],
  [("Open work order ST-S3-29.", ["Work order ST-S3-29 opens."]),
   ("Expand the Customer card.", ["The \"Ship To\" field shows under Bill To."]),
   ("Tap the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Tap \"Add Address\".", ["The Add Address window shows every field in one column (City and ZIP/Postal Code one under the other).", "\"Cancel\" and \"Save\" are stacked, each the full width of the window."])],
  R(S, "S3-FF"), basis=["S3-FF"])

C("ST-S3-30", S, "An address saved before the checks opens with State/Province empty",
  [P_CUST, "This check needs a saved Ship To address stored with a State/Province outside its country's list, which only older data can hold."],
  [("Open that address in Edit Address.", ["State/Province is empty and must be picked again before Save."])],
  R(S, "S3-E1"), auto=H_OLD, basis=["S3-E1"])

C("ST-S3-31", S, "An address saved without a country opens in Canada or United States",
  [P_CUST, "This check needs a saved Ship To address stored with no country but with a Canadian postal code, which only older data can hold."],
  [("Open that address in Edit Address.", ["Country reads \"Canada\", the country its postal code shape shows."])],
  R(S, "S3-E2"), auto=H_OLD, basis=["S3-E2"])

C("ST-S3-32", S, "The server refuses an incomplete address with its own messages",
  [P_CUST, "This check needs save requests that the window never sends, because the window checks the same rules first."],
  [("Send a Ship To address save with no Name.", ["Refused with \"Enter the Ship To name, Address 1, City, State/Province and ZIP/Postal.\", shown in red in the window, which stays open."]),
   ("Send a Ship To address save with no country.", ["Refused with \"Choose a country.\""]),
   ("Send a Canadian Ship To address with a State/Province that is not a Canadian province.", ["Refused with \"Choose a State/Province in the chosen country.\""]),
   ("Send a United States address with ZIP \"9920\".", ["Refused with \"Enter a valid ZIP code\"."]),
   ("Send a Canadian address with postal code \"V1Y 4R\".", ["Refused with \"Enter a valid postal code\"."]),
   ("Send a second address at the street, city and ZIP/Postal of a saved one.", ["Refused with \"Already saved as\" and the saved address's name."])],
  R(S, "S3-EH1"), auto=H_SERVER, basis=["S3-EH1", "Server"])

# ---------------- Story 4: Tax on a Ship To address ----------------
S = 4
P_TAX = signin(CV, CCE, WCE)
C("ST-S4-01", S, "Taxes lists Default Tax Settings first, then the shop's taxes with rates",
  [P_TAX, "Have a customer created for this test, \"ST-S4-1 Shop\", in Canada.",
   "Have two taxes created for this test in Settings → Taxes: \"ST-S4-1 GST\" at 5%, and \"ST-S4-1 HST\" made of two rates, 5% and 7%, so its total is 12%."],
  add_addr("ST-S4-1 Shop") + [
      ("Click the \"Taxes\" field.", ["\"Default Tax Settings\" is the first option.", "\"ST-S4-1 GST (5%)\" and \"ST-S4-1 HST (12%)\" are listed: the HST shows its total rate, 5% + 7% = 12%."])],
  R(S, "S4-R1"), basis=["S4-R1"])

C("ST-S4-02", S, "An address used before with a tax brings that tax pre-selected",
  [P_TAX, "Have two taxes created for this test: \"ST-S4-2 Old\" at 5% and \"ST-S4-2 New\" at 12%.",
   "Have a customer created for this test, \"ST-S4-2 Owner\", with two Estimate work orders whose one-off Ship To is 402 Quarry Lane, Kelowna, British Columbia V1Y 7A2: work order ST-S4-2-1 with Taxes \"ST-S4-2 Old\", set first, and work order ST-S4-2-2 with Taxes \"ST-S4-2 New\", set after it (so it is the most recently updated).",
   "Have another customer created for this test, \"ST-S4-2 Shop\", in Canada."],
  add_addr("ST-S4-2 Shop") + [
      ("Fill in Name \"ST-S4-2 Yard\", Address 1 \"402 QUARRY lane\", City \"kelowna\", State/Province \"British Columbia\" and ZIP/Postal Code \"v1y7a2\".", ["Taxes reads \"ST-S4-2 New (12%)\", the tax of the most recently updated document at that street, city and postal code."])],
  R(S, "S4-R2"), basis=["S4-R2"])

C("ST-S4-03", S, "A tax already picked is not replaced by the earlier tax",
  [P_TAX, "Have two taxes created for this test: \"ST-S4-3 Picked\" at 5% and \"ST-S4-3 Earlier\" at 12%.",
   "Have a customer created for this test, \"ST-S4-3 Owner\", with an Estimate work order whose one-off Ship To is 403 Quarry Lane, Kelowna, British Columbia V1Y 7A3 with Taxes \"ST-S4-3 Earlier\".",
   "Have another customer created for this test, \"ST-S4-3 Shop\", in Canada."],
  add_addr("ST-S4-3 Shop") + [
      ("Pick \"ST-S4-3 Picked (5%)\" in Taxes.", ["Taxes reads \"ST-S4-3 Picked (5%)\"."]),
      ("Fill in Name \"ST-S4-3 Yard\", Address 1 \"403 Quarry Lane\", City \"Kelowna\", State/Province \"British Columbia\" and ZIP/Postal Code \"V1Y 7A3\".", ["Taxes still reads \"ST-S4-3 Picked (5%)\"."])],
  R(S, "S4-R2"), basis=["S4-R2"])

C("ST-S4-04", S, "The same postal code on another street shows a gray Used before hint",
  [P_TAX, "Have a tax created for this test, \"ST-S4-4 HST\" at 12%.",
   "Have a customer created for this test, \"ST-S4-4 Owner\", with an Estimate work order whose one-off Ship To is 404 Quarry Lane, Kelowna, British Columbia V1Y 7A4 with Taxes \"ST-S4-4 HST\".",
   "Have another customer created for this test, \"ST-S4-4 Shop\", in Canada."],
  add_addr("ST-S4-4 Shop") + [
      ("Fill in Name \"ST-S4-4 Yard\", Address 1 \"1500 Water Street\", City \"Kelowna\", State/Province \"British Columbia\" and ZIP/Postal Code \"V1Y 7A4\".", [
          "A gray line under Taxes reads \"Used before in V1Y 7A4: ST-S4-4 HST (12%)\".",
          "Taxes still reads \"Default Tax Settings\": nothing was selected."])],
  R(S, "S4-R3"), basis=["S4-R3", "Hint"])

C("ST-S4-05", S, "No Used before hint shows for the tax that was pre-selected",
  [P_TAX, "Have a tax created for this test, \"ST-S4-5 HST\" at 12%.",
   "Have a customer created for this test, \"ST-S4-5 Owner\", with an Estimate work order whose one-off Ship To is 405 Quarry Lane, Kelowna, British Columbia V1Y 7A5 with Taxes \"ST-S4-5 HST\".",
   "Have another customer created for this test, \"ST-S4-5 Shop\", in Canada."],
  add_addr("ST-S4-5 Shop") + [
      ("Fill in Name \"ST-S4-5 Yard\", Address 1 \"405 Quarry Lane\", City \"Kelowna\", State/Province \"British Columbia\" and ZIP/Postal Code \"V1Y 7A5\".", [
          "Taxes reads \"ST-S4-5 HST (12%)\", pre-selected.",
          "No \"Used before in V1Y 7A5\" line shows under Taxes."])],
  R(S, "S4-R2", "S4-R3"), basis=["S4-R3"])

C("ST-S4-06", S, "Without Work orders Create & Edit the Taxes field is disabled",
  [signin(CV, CCE, extra=" but not 'Work orders → Create & Edit'"), "Have a customer created for this test, \"ST-S4-6 Shop\", in Canada."],
  add_addr("ST-S4-6 Shop") + [
      ("Click the \"Taxes\" field.", ["Taxes is disabled on \"Default Tax Settings\" and does not open."])],
  R(S, "S4-N1"), basis=["S4-N1", "KD-PERM"])

C("ST-S4-07", S, "A deleted tax is not listed and its address shows Default Tax Settings",
  [signin(CV, CCE, WCE, STX), "Have a tax created for this test, \"ST-S4-7 Gone\" at 9%, used by no document.",
   "Have a customer created for this test, \"ST-S4-7 Shop\", with a saved Ship To address \"ST-S4-7 Yard\" at 407 Quarry Lane, Kelowna, British Columbia V1Y 7A7 with Taxes \"ST-S4-7 Gone\", used by no work order or part sale."],
  [("Open Settings → Taxes.", ["\"ST-S4-7 Gone\" is listed."]),
   ("Delete \"ST-S4-7 Gone\".", ["\"ST-S4-7 Gone\" is no longer listed: a tax held only by a saved address can be deleted."]),
   ("Open the customer page of \"ST-S4-7 Shop\".", ["The customer page opens."]),
   ("Click \"Edit Customer\".", ["The Edit Customer window opens."]),
   ("Click the \"Ship To\" field.", ["The Ship To list opens."]),
   ("Click the edit icon of \"ST-S4-7 Yard\".", ["Taxes reads \"Default Tax Settings\"."]),
   ("Click the \"Taxes\" field.", ["\"ST-S4-7 Gone\" is not in the list."])],
  R(S, "S4-N2"), basis=["S4-N2"])

C("ST-S4-08", S, "Saving a tax deleted in another tab is refused",
  [signin(CV, CCE, WCE, STX), "Have a tax created for this test, \"ST-S4-8 Gone\" at 9%, used by no document.",
   "Have a customer created for this test, \"ST-S4-8 Shop\", in Canada."],
  add_addr("ST-S4-8 Shop") + [
      ("Fill in Name \"ST-S4-8 Yard\", Address 1 \"408 Quarry Lane\", City \"Kelowna\", State/Province \"British Columbia\" and ZIP/Postal Code \"V1Y 7A8\".", ["The fields show what was typed."]),
      ("Pick \"ST-S4-8 Gone (9%)\" in Taxes.", ["Taxes reads \"ST-S4-8 Gone (9%)\"."]),
      ("In a second browser tab, open Settings → Taxes.", ["\"ST-S4-8 Gone\" is listed."]),
      ("Delete \"ST-S4-8 Gone\".", ["The tax is deleted."]),
      ("Back in the first tab, click \"Save\" in the Add Address window.", ["The save is refused with \"That tax no longer exists. Choose another tax.\"", "The Add Address window stays open."])],
  R(S, "S4-EH2"), basis=["S4-EH2", "Tax-deleted"])

C("ST-S4-09", S, "Setting a Ship To tax without the permission is refused",
  [signin(CV, CCE, extra=" but not 'Work orders → Create & Edit'"), "This check needs a save request with a tax, which the window never sends for this user (Taxes is disabled)."],
  [("Send a Ship To address save that sets a tax.", ["Refused with \"You need permission to change a work order's tax to set the tax on a Ship To.\""])],
  R(S, "S4-EH1"), auto=H_SERVER, basis=["S4-EH1", "Tax-perm"])

C("ST-S4-10", S, "Without Work orders Create & Edit no tax is pre-selected or hinted",
  [signin(CV, CCE, extra=" but not 'Work orders → Create & Edit'"), "Have a tax created for this test, \"ST-S4-10 HST\" at 12%.",
   "Have a customer created for this test, \"ST-S4-10 Owner\", with an Estimate work order whose one-off Ship To is 410 Quarry Lane, Kelowna, British Columbia V1Y 8A1 with Taxes \"ST-S4-10 HST\".",
   "Have another customer created for this test, \"ST-S4-10 Shop\", in Canada."],
  add_addr("ST-S4-10 Shop") + [
      ("Fill in Name \"ST-S4-10 Yard\", Address 1 \"410 Quarry Lane\", City \"Kelowna\", State/Province \"British Columbia\" and ZIP/Postal Code \"V1Y 8A1\".", ["Taxes stays on \"Default Tax Settings\" and no \"Used before in\" line shows."])],
  R(S, "S4-N1", "S4-R2", "S4-R3", extra="SV-13856"), auto=HQ(7), basis=["S4-N1", "VT-SV-13856"])
