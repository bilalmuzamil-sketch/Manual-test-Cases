#!/usr/bin/env python3
"""Builds V10-DRAFTS-2026-12-03.json (Credit Terms, PRD v10 named set, 3 Dec 2026). Draft only: nothing is written to TMS."""
import json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "V10-DRAFTS-2026-12-03.json")
HB = "AUTOMATION: HOLD - not yet build-verified"
FIN = "Sign in as a user whose role has 'Settings → Finance' at the test location."
MOVE = ("Sign in as a user whose role has 'Settings → Finance', 'Customers → Create & Edit' and 'View and Manage AP/AR Data', "
        "at the test location.")
CUST = "Sign in as a user whose role has 'Customers → Create & Edit' and 'View and Manage AP/AR Data', at the test location."
CTP = "Start on the Credit Terms page (Settings, then \"Credit Terms\" in the Finance group), Active tab."
QBO = ("Make sure the test organization is connected to a QuickBooks Online sandbox company, and you can sign in to that company "
       "in another tab.")
API = ("Have a valid Public API key for the test organization, the Public API documentation from the developers (it gives the "
       "requests to create, update and read a customer), and a request tool.")
TZ = ("Make sure the test location has a time zone set and your computer's browser uses the same time zone; every date below is "
      "read on the test location's calendar. Run the case at midday local time, so no date can shift.")
API_NOTE = ("The tester sends Public API requests in this case, using the Public API documentation. The engineering plan (revised "
            "1 Dec 2026) names the requests: POST /api/v1/customers creates a customer and PATCH /api/v1/customers followed by the "
            "customer's id updates one; reading a customer back uses the read request the documentation gives.")


def admin(why):
    return f"Sign in as an Admin at the test location ({why}; the sources name no narrower set of permissions for that)."


def E(*steps):
    return [{"step": i + 1, "results": r if isinstance(r, list) else [r]} for i, r in enumerate(steps)]


C = []


def case(**k):
    k.setdefault("note", ""); k.setdefault("automation", HB); k.setdefault("pictures", []); k.setdefault("held", False)
    C.append(k)


# ---------------------------------------------------------------- UPDATE
case(tms_id="723999", verdict="UPDATE", folder=91458, refs="SV-11673", depends_on=["S4-R11 (v10)", "question 5"],
     reason="Held on question 5. PRD v10 S4-R11 now answers it for the note: '{old term} is the term's plain name in the shop's spelling, "
            "never with \"(Inactive)\"'. Rewritten top to bottom: per-case names (Rule 117, 17th), exact permissions, the note's exact "
            "words, the hold note removed.",
     title="Moving off a deactivated term: the note names it without (Inactive)",
     preconditions=[MOVE, "Make sure COD is the shop's default for new customers and Net 30 is active.",
                    "Create a term of the shop's own for this test, \"CT-S4-35 Net 60\", due 60 days after the invoice date.",
                    "Have a customer created for this test, \"CT-S4-35 Customer\", on CT-S4-35 Net 60.",
                    "Then deactivate CT-S4-35 Net 60, so the customer keeps it as an inactive term.",
                    "Note your user name as the app shows it.", CTP],
     steps=["Click the \"Inactive\" tab.", "Click the \"⋯\" at the right of the CT-S4-35 Net 60 row.", "Click \"Move Customers\".",
            "Choose \"Net 30\" in \"Move To\".", "Click \"Move 1 Customer\".", "Open CT-S4-35 Customer's customer page.",
            "Click the \"Notes\" tab."],
     expected=E("The Inactive tab lists CT-S4-35 Net 60.",
                "The menu shows \"Reactivate\" and \"Move Customers\".",
                "The window \"Move Customers from CT-S4-35 Net 60\" opens with CT-S4-35 Customer ticked.",
                "\"Move To\" reads Net 30.",
                "The window closes and the toast \"1 customer moved to Net 30.\" shows.",
                "The customer card's \"Credit term\" reads Net 30.",
                ["A new note, written by your user name, reads \"Credit term changed from CT-S4-35 Net 60 to Net 30 by\" your user name "
                 "\"(Move Customers).\"",
                 "The old term is named plainly: the note does not say \"CT-S4-35 Net 60 (Inactive)\"."]))

case(tms_id="724000", verdict="UPDATE", folder=91458, refs="SV-11673,SV-11680", depends_on=["S4-R11 (v10)", "S11-E2", "question 6"],
     reason="Held on question 6. PRD v10 S4-R11: 'a customer stored as \"NET 30\" reads \"from Net 30\"'. Rewritten top to bottom. "
            "The customer is a record from before the release because every save since the release stores the term's own spelling "
            "(S10-R3, plan section 5), so it cannot be created fresh (Rule 137 exception, stated in the precondition).",
     title="Moving a customer stored as NET 30: the note reads from Net 30",
     preconditions=[MOVE, "Make sure COD is the shop's default for new customers and Net 30 and Net 45 are active.",
                    "Pick a customer whose customer card shows the credit term \"NET 30\" in capitals, a spelling left from an old import; "
                    "this case calls it CT-S4-36 Customer. Only a customer stored before the feature shipped can hold that spelling, "
                    "because every save since then stores the term's own spelling.",
                    "Note your user name as the app shows it.", CTP],
     steps=["Click the \"⋯\" at the right of the \"Net 30\" row.", "Click \"Move Customers\".", "Click \"Select None\".",
            "Type CT-S4-36 Customer's name in \"Search customers\".", "Tick CT-S4-36 Customer.", "Choose \"Net 45\" in \"Move To\".",
            "Click \"Move 1 Customer\".", "Open CT-S4-36 Customer's customer page.", "Click the \"Notes\" tab."],
     expected=E("The menu opens.", "A window titled \"Move Customers from Net 30\" opens.",
                "The count reads \"0 selected\".",
                "CT-S4-36 Customer is listed (it counts under Net 30 although it is stored as \"NET 30\").",
                "The count reads \"1 selected\".", "\"Move To\" reads Net 45.",
                "The toast \"1 customer moved to Net 45.\" shows.",
                "The customer card's \"Credit term\" reads Net 45.",
                ["A new note, written by your user name, reads \"Credit term changed from Net 30 to Net 45 by\" your user name "
                 "\"(Move Customers).\"",
                 "The old term reads \"Net 30\", the term's own spelling, not \"NET 30\"."]))

case(tms_id="724046", verdict="UPDATE", folder=91461, refs="SV-11676", depends_on=["S7-R8 (v10)", "S7-R7", "question 7"],
     reason="Held on question 7. PRD v10 S7-R8 answers it with this exact example: 'an invoice dated Oct 5 on Net 30 whose customer was "
            "later moved to Net 60, re-dated Oct 10, is due Nov 9.' Rewritten top to bottom; Rule 141 time zone and midday control added.",
     title="Changing an invoice's date uses the invoice's own term, not the customer's",
     preconditions=[admin("the case invoices a work order and changes an invoice's date"), TZ,
                    "Make sure Net 30 and Net 60 are active.",
                    "Have a customer created for this test, \"CT-S7-10 Customer\", on Net 30.",
                    "Have a work order created for this test, \"CT-S7-10 WO\", for CT-S7-10 Customer, invoiced with the invoice date "
                    "Oct 5, 2026, so its invoice shows Terms Net 30 and the due date Nov 4, 2026.",
                    "Then change CT-S7-10 Customer's credit term to Net 60 in Edit Customer."],
     steps=["Open the invoice of CT-S7-10 WO.", "Change its invoice date to Oct 10, 2026."],
     expected=E("The invoice shows Terms Net 30 and the due date Nov 4, 2026.",
                ["The due date becomes Nov 9, 2026 (Oct 10 + 30 days, by Net 30, the term the invoice holds).",
                 "Terms still read Net 30; the due date is not Dec 9, 2026, which the customer's Net 60 would give."]))

case(tms_id="724105", verdict="UPDATE", folder=91465, refs="SV-11674", depends_on=["S5-R8 (v10)", "question 4"],
     reason="Held on question 4. PRD v10 S5-R8: 'Every other screen that shows a customer's term, including A/R Aging Collection and the "
            "work order, shows the plain name.' Split (Rule 136): this case keeps A/R Aging Collection; the work order becomes NEW "
            "case V10-N02. Rewritten top to bottom with a control (the card's \"(Inactive)\").",
     title="A/R Aging Collection shows a deactivated term without (Inactive)",
     preconditions=[admin("the case creates and deactivates a term, invoices a customer and opens A/R Aging Collection"),
                    "Create a term of the shop's own for this test, \"CT-S11-20 Net 60\", due 60 days after the invoice date.",
                    "Have a customer created for this test, \"CT-S11-20 Customer\", on CT-S11-20 Net 60, with one open (unpaid) invoice, "
                    "so it is listed on A/R Aging Collection.",
                    "Then deactivate CT-S11-20 Net 60."],
     steps=["Open CT-S11-20 Customer's customer page.", "Open Reports, A/R Aging Collection.",
            "Search for CT-S11-20 Customer on the report."],
     expected=E("The customer card's \"Credit term\" reads \"CT-S11-20 Net 60 (Inactive)\".", "The report opens.",
                ["CT-S11-20 Customer's \"Credit term:\" reads \"CT-S11-20 Net 60\", the plain name.",
                 "It does not read \"CT-S11-20 Net 60 (Inactive)\"."]))

case(tms_id="724156", verdict="UPDATE", folder=91467, refs="SV-11671,SV-11670", depends_on=["In use (v10)"],
     reason="PRD v10 'In use': 'Every invoice that exists counts, paid or open; a reversed invoice is deleted, so it does not count.' "
            "The live case expected 'Used by 3 invoices' (reversed counted, v5 rule); it now expects 2. Rewritten top to bottom.",
     title="Paid and open invoices hold a term, a reversed invoice and an estimate do not",
     preconditions=[admin("the case invoices, takes a payment, reverses an invoice and opens the Credit Terms page"),
                    "Create a term of the shop's own for this test, \"CT-DATA-27 Net 14\", due 14 days after the invoice date.",
                    "Have a customer created for this test, \"CT-DATA-27 Customer\", on CT-DATA-27 Net 14.",
                    "Have three invoices for CT-DATA-27 Customer on CT-DATA-27 Net 14: pay one in full, reverse one, and leave one open.",
                    "Have one estimate for CT-DATA-27 Customer that is never invoiced.",
                    "Then change CT-DATA-27 Customer's credit term to Net 30 in Edit Customer, so no customer or vendor holds "
                    "CT-DATA-27 Net 14.", CTP],
     steps=["Click the \"⋯\" at the right of the CT-DATA-27 Net 14 row.", "Hover \"Edit\"."],
     expected=E(["The row's Customers and Vendors read 0 and 0.", "\"Edit\" and \"Delete Credit Term\" are greyed out."],
                ["The hover reads \"Used by 2 invoices\" with \"Deactivate it instead to take it out of the pickers.\" below it.",
                 "The paid and the open invoice count; the reversed invoice and the estimate are not counted."]))

case(tms_id="724051", verdict="UPDATE", folder=91462, refs="SV-11677,SV-11674", depends_on=["S8-R6 (v10)"],
     reason="PRD v10 S8-R6: 'Changing a customer's term in Edit Customer or through the Public API updates the QuickBooks customer's term "
            "at once, as today.' The live case expected the opposite (v5 S8-R6). Rewritten top to bottom; QuickBooks is checked before "
            "the change as a control. The PRD's own overview and Out of Scope, the design caption and the plan still say otherwise: "
            "new question 19 (draft).",
     title="Changing a customer's term in Edit Customer updates QuickBooks at once",
     preconditions=[CUST, QBO, "Make sure Net 30 and Net 45 are active.",
                    "Have a customer created for this test, \"CT-S8-05 Customer\", on Net 30, already in QuickBooks with the terms Net 30."],
     steps=["In QuickBooks, open CT-S8-05 Customer.", "In ShopView, open Edit Customer for CT-S8-05 Customer.",
            "Choose \"Net 45\" in Credit Terms.", "Click Save.", "In QuickBooks, reload CT-S8-05 Customer."],
     expected=E("The QuickBooks customer's terms read Net 30.", "Edit Customer opens with Credit Terms reading Net 30.",
                "The dropdown shows Net 45.", "The window closes and the customer is saved on Net 45.",
                ["The QuickBooks customer's terms now read Net 45.",
                 "No invoice was sent for this: the customer save itself updated QuickBooks."]),
     note="This case follows S8-R6 as changed on 1 Dec 2026. The PRD's feature overview and Out of Scope list, the design's Move "
          "Customers caption and the engineering plan still say a term change does not update the QuickBooks customer; question 19 "
          "on Chris Ward's sheet (to be sent) asks him to confirm.")

case(tms_id="724052", verdict="UPDATE", folder=91462, refs="SV-11677,SV-11673", depends_on=["S8-R6 (v10)", "S4-R12"],
     reason="PRD v10 S8-R6: 'Move Customers ... and imports send nothing to QuickBooks by themselves; the next invoice sync for that "
            "customer updates the QuickBooks customer's term.' The live case expected the QuickBooks customer to keep the old term after "
            "the invoice sync. Rewritten top to bottom; the before-sync check stays as the control.",
     title="Move Customers updates QuickBooks only at the customer's next invoice sync",
     preconditions=[MOVE, QBO, "Make sure Net 45 is active.",
                    "Create a term of the shop's own for this test, \"CT-S8-06 Net 20\", due 20 days after the invoice date.",
                    "Have a customer created for this test, \"CT-S8-06 Customer\", on CT-S8-06 Net 20, already in QuickBooks with the "
                    "terms CT-S8-06 Net 20.",
                    "Have a work order created for this test, \"CT-S8-06 WO\", for CT-S8-06 Customer, complete and ready to invoice.",
                    CTP],
     steps=["Click the \"⋯\" at the right of the CT-S8-06 Net 20 row.", "Click \"Move Customers\".", "Choose \"Net 45\" in \"Move To\".",
            "Click \"Move 1 Customer\".", "In QuickBooks, open CT-S8-06 Customer.", "On CT-S8-06 WO's Finance tab, click Create Invoice.",
            "Close the payment window without paying.",
            "Wait until the invoice has synced to QuickBooks (it is no longer on the QB Unexported report).",
            "In QuickBooks, reload CT-S8-06 Customer."],
     expected=E("The menu opens.", "The \"Move Customers from CT-S8-06 Net 20\" window opens with CT-S8-06 Customer ticked.",
                "\"Move To\" reads Net 45.", "The toast \"1 customer moved to Net 45.\" shows.",
                "The QuickBooks customer's terms still read CT-S8-06 Net 20: the move sent nothing to QuickBooks.",
                "The invoice is created on Net 45 and the payment window opens.", "The window closes and the invoice stays.",
                "The invoice is no longer on the QB Unexported report.",
                "The QuickBooks customer's terms now read Net 45: the invoice sync updated them."))

case(tms_id="724066", verdict="UPDATE", folder=91463, refs="SV-11678,SV-11680", depends_on=["S9-E2", "S9-N2", "plan Phase 2", "design p8 fig 2"],
     reason="Task 1 / Task 4: the live case expects 'The New Work Order goes straight on as for any customer' for a Credit Hold customer, "
            "but the design's Over Credit board (page 8, figure 2) says 'Credit Hold keeps its own, separate warning (\"This customer is "
            "on credit hold and the work order will not be able to be invoiced.\"), unchanged.' and the plan keeps 'the Credit Hold branch "
            "and the wording' (PRD S9-E2: only the Over Credit warning is removed). Rewritten top to bottom. The pre-release customer "
            "is needed because a Credit Hold customer saved after the release always has a $0 limit (S5-R4).",
     title="A Credit Hold customer gets its own notice, not the over-credit warning",
     preconditions=[admin("the case opens a new work order and a work order's Finance tab"),
                    "Pick a customer that is on Credit Hold and still holds a credit limit of $1,000.00 stored before the feature "
                    "shipped, with unpaid invoices totalling $1,500.00 and a complete work order; this case calls "
                    "them CT-S9-07 Customer and CT-S9-07 WO. Only a customer stored before the feature shipped can be on Credit Hold with a limit above $0.",
                    "Start on the Work Orders page."],
     steps=["Click \"New Work Order\".", "Pick CT-S9-07 Customer as the customer.",
            "Confirm the New Work Order window with its create button.", "Open CT-S9-07 WO.", "Open the Finance tab."],
     expected=E("The New Work Order window opens.", "The window shows CT-S9-07 Customer as the customer.",
                ["The Credit Hold message \"This customer is on credit hold and the work order will not be able to be invoiced.\" shows.",
                 "The over-credit confirmation \"Are you sure you want to open a new work order? This customer is over their credit "
                 "limit.\" does not open."],
                "No \"Over limit\" badge shows beside the status.",
                "Invoicing is blocked: the Credit Hold notice shows and Create Invoice is disabled."),
     pictures=["ct-p8-02-cod-customer-0-limit-owes-1-200-no-warning.png"],
     note="The Credit Hold message is the app's existing one; its words are quoted on the design's Over Credit board, and the "
          "engineering plan keeps it with its wording.")

case(tms_id="724080", verdict="UPDATE", folder=91464, refs="SV-11679", depends_on=["S10-R2", "plan section 5 (requests named)"],
     reason="Task 1: the live note holds the case 'until the API documentation or tech plan is shared'; the plan revised 1 Dec 2026 names "
            "the requests (section 5), so the hold is lifted. Rewritten top to bottom (per-case names, exact permissions).",
     title="A customer created through the API without a term gets the default",
     preconditions=["Sign in as a user whose role has 'Settings → Finance' and 'View and Manage AP/AR Data', at the test location.", API,
                    "Create a term of the shop's own for this test, \"CT-S10-11 Net 14\", due 14 days after the invoice date, and make it "
                    "the default for new customers.",
                    "Choose the names \"CT-S10-11 Customer A\" and \"CT-S10-11 Customer B\" for two new customers."],
     steps=["Send a Public API request that creates CT-S10-11 Customer A with no credit term at all.",
            "Send a Public API request that creates CT-S10-11 Customer B with an empty credit term (\"\").",
            "Open CT-S10-11 Customer A's customer page.", "Open CT-S10-11 Customer B's customer page."],
     expected=E("The request is accepted and CT-S10-11 Customer A is created.",
                "The request is accepted and CT-S10-11 Customer B is created.",
                "The \"Credit term\" reads CT-S10-11 Net 14.", "The \"Credit term\" reads CT-S10-11 Net 14."),
     note=API_NOTE)

case(tms_id="724082", verdict="UPDATE", folder=91464, refs="SV-11679", depends_on=["S10-R3", "S10-R4", "S10-R5", "plan section 5"],
     reason="Task 1: hold note lifted, the plan names the update request (PATCH /api/v1/customers/{id}). Rewritten top to bottom.",
     title="Updating a term through the API matches spelling, or saves unknown text",
     preconditions=[CUST, API,
                    "Create a term of the shop's own for this test, \"CT-S10-13 Net 10\", due 10 days after the invoice date.",
                    "Have a customer created for this test, \"CT-S10-13 Customer\", on Net 30."],
     steps=["Send a Public API request that updates CT-S10-13 Customer's credit term to \"ct-s10-13 net10\".",
            "Open CT-S10-13 Customer's customer page.",
            "Send a Public API request that updates CT-S10-13 Customer's credit term to \"Prepaid\".",
            "Reload CT-S10-13 Customer's customer page."],
     expected=E("The request is accepted.", "The \"Credit term\" reads \"CT-S10-13 Net 10\", the term's own spelling.",
                "The request is accepted (it is not refused).", "The \"Credit term\" reads \"Prepaid\" exactly as sent."),
     note=API_NOTE)

case(tms_id="724083", verdict="UPDATE", folder=91464, refs="SV-11679", depends_on=["S10-R8", "S10-N1", "plan section 5"],
     reason="Task 1: hold note lifted, the plan names the create and update requests. Rewritten top to bottom.",
     title="A customer created or updated through the API on COD or Credit Hold gets $0",
     preconditions=[CUST, API, "Choose the name \"CT-S10-14 Customer A\" for a new customer.",
                    "Have a customer created for this test, \"CT-S10-14 Customer B\", on Net 30 with a credit limit of $600.00."],
     steps=["Send a Public API request that creates CT-S10-14 Customer A with the credit term \"COD\" and the credit limit 500.",
            "Open Edit Customer for CT-S10-14 Customer A.", "Close it without saving.",
            "Send a Public API request that updates CT-S10-14 Customer B with the credit term \"Credit Hold\" and the credit limit 600.",
            "Open Edit Customer for CT-S10-14 Customer B."],
     expected=E("The request is accepted and the customer is created.",
                "Credit Terms reads COD and Credit Limit shows $0.00, disabled.", "The window closes.",
                "The request is accepted.", "Credit Terms reads Credit Hold and Credit Limit shows $0.00, disabled."),
     note=API_NOTE)

case(tms_id="724084", verdict="UPDATE", folder=91464, refs="SV-11679,SV-11680", depends_on=["S10-R8", "S10-E2", "plan section 5"],
     reason="Task 1: hold note lifted, the plan names the update request. Rewritten top to bottom. The customer is from before the release "
            "because only such a customer can be on COD with a limit above $0 (S11-R11).",
     title="An API update with neither term nor limit keeps an old COD customer's limit",
     preconditions=[CUST, API,
                    "Pick a customer that is on COD and still holds a credit limit of $1,000.00 stored before the feature shipped; "
                    "this case calls it CT-S10-15 Customer. Only a customer stored before the feature shipped can be on COD with a "
                    "limit above $0."],
     steps=["Send a Public API request that updates only CT-S10-15 Customer's phone number.",
            "Send a Public API request that reads CT-S10-15 Customer.",
            "Send a Public API request that updates CT-S10-15 Customer with the credit term \"COD\".",
            "Send a Public API request that reads CT-S10-15 Customer."],
     expected=E("The request is accepted.",
                "The phone number is the new one and the credit limit still reads 1,000.00 (neither a term nor a limit was sent).",
                "The request is accepted.", "The credit limit now reads 0."),
     note=API_NOTE)

# ---------------------------------------------------------------- NEW (folder Miscellaneous)
case(key="V10-N01", tms_id=None, verdict="NEW", folder="Miscellaneous", refs="SV-11671,SV-11670", depends_on=["In use (v10)", "S1-E2"],
     reason="PRD v10 'In use': 'a reversed invoice is deleted, so it does not count.' No live case checks that reversing a term's only "
            "invoice frees the term.",
     title="Reversing a term's only invoice frees it to be edited and deleted",
     preconditions=[admin("the case invoices and reverses a work order and opens the Credit Terms page"),
                    "Create a term of the shop's own for this test, \"CT-V10-01 Net 14\", due 14 days after the invoice date.",
                    "Have a customer created for this test, \"CT-V10-01 Customer\", on CT-V10-01 Net 14.",
                    "Have a work order created for this test, \"CT-V10-01 WO\", for CT-V10-01 Customer, invoiced once, so its invoice "
                    "holds CT-V10-01 Net 14.",
                    "Then change CT-V10-01 Customer's credit term to Net 30 in Edit Customer, so the invoice is the only thing holding "
                    "CT-V10-01 Net 14.", CTP],
     steps=["Click the \"⋯\" at the right of the CT-V10-01 Net 14 row.", "Hover \"Edit\".", "Press Escape.",
            "Open CT-V10-01 WO's Finance tab.", "Open the invoice's menu.", "Click Reverse.", "Confirm Reverse.",
            "Open the Credit Terms page (Settings, then \"Credit Terms\" in the Finance group).",
            "Click the \"⋯\" at the right of the CT-V10-01 Net 14 row."],
     expected=E(["The row's Customers and Vendors read 0 and 0.", "\"Edit\" and \"Delete Credit Term\" are greyed out."],
                "The hover reads \"Used by 1 invoice\" with \"Deactivate it instead to take it out of the pickers.\" below it.",
                "The menu closes.", "The Finance tab shows the invoice.", "The menu shows Reverse.", "The warning opens.",
                "The invoice is reversed and Create Invoice shows again.", "The Credit Terms page opens on the Active tab.",
                "\"Edit\" and \"Delete Credit Term\" are now available (not greyed): the reversed invoice no longer holds the term."))

case(key="V10-N02", tms_id=None, verdict="NEW", folder="Miscellaneous", refs="SV-11674", depends_on=["S5-R8 (v10)", "question 4"],
     reason="Split from 724105 (Rule 136): PRD v10 S5-R8 names the work order as a screen that shows the plain name.",
     title="A work order shows the customer's deactivated term without (Inactive)",
     preconditions=[admin("the case creates and deactivates a term and opens a work order"),
                    "Create a term of the shop's own for this test, \"CT-V10-02 Net 60\", due 60 days after the invoice date.",
                    "Have a customer created for this test, \"CT-V10-02 Customer\", on CT-V10-02 Net 60.",
                    "Have a work order created for this test, \"CT-V10-02 WO\", for CT-V10-02 Customer, open and not invoiced.",
                    "Then deactivate CT-V10-02 Net 60."],
     steps=["Open CT-V10-02 Customer's customer page.", "Open CT-V10-02 WO."],
     expected=E("The customer card's \"Credit term\" reads \"CT-V10-02 Net 60 (Inactive)\".",
                ["Where the work order shows the customer's credit term, it reads \"CT-V10-02 Net 60\", the plain name.",
                 "It does not read \"CT-V10-02 Net 60 (Inactive)\"."]),
     note="The PRD names the work order among the screens that show a customer's term but does not say where on the work order it "
          "shows. If the work order shows no credit term at all, write that in the result.")

case(key="V10-N03", tms_id=None, verdict="NEW", folder="Miscellaneous", refs="SV-11676", depends_on=["S7-R8 (v10)", "S7-R2"],
     reason="PRD v10 S7-R8: recalculated 'from the term the invoice holds ... never the customer's current term ... including the shop's "
            "own terms'. The updated 724046 uses Net 30; no case re-dates an invoice on one of the shop's own terms.",
     title="Re-dating an invoice on the shop's own term ignores the customer's new term",
     preconditions=[admin("the case invoices a work order and changes an invoice's date"), TZ,
                    "Make sure Net 60 is active.",
                    "Create a term of the shop's own for this test, \"CT-V10-03 10th\", due on day 10 of the following month.",
                    "Have a customer created for this test, \"CT-V10-03 Customer\", on CT-V10-03 10th.",
                    "Have a work order created for this test, \"CT-V10-03 WO\", for CT-V10-03 Customer, invoiced with the invoice date "
                    "Oct 5, 2026, so its invoice shows Terms CT-V10-03 10th and the due date Nov 10, 2026.",
                    "Then change CT-V10-03 Customer's credit term to Net 60 in Edit Customer."],
     steps=["Open the invoice of CT-V10-03 WO.", "Change its invoice date to Nov 12, 2026."],
     expected=E("The invoice shows Terms CT-V10-03 10th and the due date Nov 10, 2026.",
                ["The due date becomes Dec 10, 2026 (the 10th of the month after Nov 12, by the term the invoice holds).",
                 "Terms still read CT-V10-03 10th; the due date is not Jan 11, 2027, which the customer's Net 60 would give."]))

case(key="V10-N04", tms_id=None, verdict="NEW", folder="Miscellaneous", refs="SV-11677,SV-11679", depends_on=["S8-R6 (v10)"],
     reason="PRD v10 S8-R6: 'Move Customers ... and imports send nothing to QuickBooks by themselves; the next invoice sync for that "
            "customer updates the QuickBooks customer's term.' No live case covers the import half.",
     title="A contacts import term change reaches QuickBooks at the next invoice sync",
     preconditions=[admin("the case imports contacts and invoices a work order"), QBO, "Make sure Net 30 and Net 45 are active.",
                    "Have a customer created for this test, \"CT-V10-04 Customer\", on Net 30, already in QuickBooks with the terms Net 30.",
                    "Have a work order created for this test, \"CT-V10-04 WO\", for CT-V10-04 Customer, complete and ready to invoice.",
                    "Have a contacts import file that updates CT-V10-04 Customer with the credit term \"Net 45\"."],
     steps=["In QuickBooks, open CT-V10-04 Customer.", "Import the file through Settings, Data Import, Contacts.",
            "Open CT-V10-04 Customer's customer page.", "In QuickBooks, reload CT-V10-04 Customer.",
            "On CT-V10-04 WO's Finance tab, click Create Invoice.", "Close the payment window without paying.",
            "Wait until the invoice has synced to QuickBooks (it is no longer on the QB Unexported report).",
            "In QuickBooks, reload CT-V10-04 Customer."],
     expected=E("The QuickBooks customer's terms read Net 30.", "The import finishes.", "The \"Credit term\" reads Net 45.",
                "The QuickBooks customer's terms still read Net 30: the import sent nothing to QuickBooks.",
                "The invoice is created on Net 45 and the payment window opens.", "The window closes and the invoice stays.",
                "The invoice is no longer on the QB Unexported report.",
                "The QuickBooks customer's terms now read Net 45: the invoice sync updated them."))

case(key="V10-N05", tms_id=None, verdict="NEW", folder="Miscellaneous", refs="SV-11677,SV-11679", depends_on=["S8-R6 (v10)"],
     reason="PRD v10 S8-R6: a term change 'through the Public API updates the QuickBooks customer's term at once'. No live case.",
     title="Changing a customer's term through the API updates QuickBooks at once",
     preconditions=[CUST, API, QBO, "Make sure Net 30 and Net 45 are active.",
                    "Have a customer created for this test, \"CT-V10-05 Customer\", on Net 30, already in QuickBooks with the terms Net 30."],
     steps=["In QuickBooks, open CT-V10-05 Customer.",
            "Send a Public API request that updates CT-V10-05 Customer's credit term to \"Net 45\".",
            "Open CT-V10-05 Customer's customer page.", "In QuickBooks, reload CT-V10-05 Customer."],
     expected=E("The QuickBooks customer's terms read Net 30.", "The request is accepted.", "The \"Credit term\" reads Net 45.",
                ["The QuickBooks customer's terms now read Net 45.", "No invoice was sent for this: the API update itself updated QuickBooks."]),
     note=API_NOTE + " The PRD's feature overview and Out of Scope list still say a term change does not update the QuickBooks "
          "customer; question 19 on Chris Ward's sheet (to be sent) asks him to confirm S8-R6.")

case(key="V10-N06", tms_id=None, verdict="NEW", folder="Miscellaneous", refs="SV-11677,SV-11673", depends_on=["design p2 fig 5 caption", "question 19 (draft)"],
     held=True, automation="AUTOMATION: HOLD - waiting on the PO (question 19)", pictures=["ct-p2-05-moved.png"],
     reason="Rule 130 held design version (Task 4a): the design's 'Moved' caption says 'ShopView only: QuickBooks customer records are not "
            "changed, as after any customer edit today.', which differs from PRD v10 S8-R6. Released or deleted the day the PO answers.",
     title="Move Customers leaves the QuickBooks customer's term as it was (design version)",
     preconditions=[MOVE, QBO, "Make sure Net 45 is active.",
                    "Create a term of the shop's own for this test, \"CT-V10-06 Net 20\", due 20 days after the invoice date.",
                    "Have a customer created for this test, \"CT-V10-06 Customer\", on CT-V10-06 Net 20, already in QuickBooks with the "
                    "terms CT-V10-06 Net 20.",
                    "Have a work order created for this test, \"CT-V10-06 WO\", for CT-V10-06 Customer, complete and ready to invoice.",
                    CTP],
     steps=["Click the \"⋯\" at the right of the CT-V10-06 Net 20 row.", "Click \"Move Customers\".", "Choose \"Net 45\" in \"Move To\".",
            "Click \"Move 1 Customer\".", "On CT-V10-06 WO's Finance tab, click Create Invoice.",
            "Close the payment window without paying.",
            "Wait until the invoice has synced to QuickBooks (it is no longer on the QB Unexported report).",
            "In QuickBooks, open CT-V10-06 Customer."],
     expected=E("The menu opens.", "The \"Move Customers from CT-V10-06 Net 20\" window opens.", "\"Move To\" reads Net 45.",
                "The toast \"1 customer moved to Net 45.\" shows.", "The invoice is created on Net 45 and the payment window opens.",
                "The window closes and the invoice stays.", "The invoice is no longer on the QB Unexported report.",
                "The QuickBooks customer's terms still read CT-V10-06 Net 20, although an invoice on Net 45 has synced."),
     note="Held: this is the design's version (the caption on the \"Moved\" picture). PRD v10 S8-R6 says the next invoice sync updates "
          "the QuickBooks customer's term. Released or deleted the day Chris Ward answers question 19.")

case(key="V10-N07", tms_id=None, verdict="NEW", folder="Miscellaneous", refs="SV-11671", depends_on=["S2-E2", "S2 Error Handling", "question 18"],
     reason="Question 18 is settled by PRD v10 S2-E2 and its Error Handling text; the live cases cover Make Default after a rename (723936) "
            "but not Delete. The plan lists no such refusal for Delete (Task 1 DIVERGE, reported, the case follows the PRD).",
     title="Deleting a term another user just renamed is refused",
     preconditions=[FIN, "Have a second user created for this test, \"CT-V10-07 User B\", whose role has 'Settings → Finance', signed in "
                    "in a second browser.",
                    "Make sure COD is the shop's default for new customers.",
                    "Create a term of the shop's own for this test, \"CT-V10-07 Net 14\", due 14 days after the invoice date, held by no "
                    "customer, vendor or invoice.",
                    "Start with the Credit Terms page open on the Active tab in both browsers."],
     steps=["In your browser, click the \"⋯\" at the right of the CT-V10-07 Net 14 row.", "Click \"Delete Credit Term\".",
            "In CT-V10-07 User B's browser, click the \"⋯\" at the right of the CT-V10-07 Net 14 row.",
            "In CT-V10-07 User B's browser, click \"Edit\".",
            "In CT-V10-07 User B's browser, replace the Name with \"CT-V10-07 Renamed\".",
            "In CT-V10-07 User B's browser, click \"Save Changes\".",
            "In your browser, click the red \"Delete Credit Term\" button.", "Click \"Cancel\".", "Reload the page."],
     expected=E("Your menu opens.", "The delete confirmation opens.", "User B's menu opens.",
                "User B's \"Edit Credit Term\" window opens.", "The Name reads CT-V10-07 Renamed.",
                "User B sees the toast \"CT-V10-07 Renamed saved\".",
                "The app's error alert shows \"Someone else changed this credit term. Reload the page and try again.\" and the "
                "confirmation stays open.",
                "The confirmation closes.", "The row reads CT-V10-07 Renamed: the term was not deleted."))

case(key="V10-N08", tms_id=None, verdict="NEW", folder="Miscellaneous", refs="SV-11675,SV-11679", depends_on=["S10-R3", "S10-R7 (v10)"],
     reason="PRD v10 S10-R7: 'For vendors, the Public API saves a known term in its standard spelling (S10-R3)'; S10-R3 covers vendors "
            "'created or updated ... through the Public API'. The live vendor API cases cover creating only.",
     title="Updating a vendor's term through the API saves the term's own spelling",
     preconditions=["Sign in as a user whose role has 'View and Manage AP/AR Data', at the test location.",
                    "Have a valid Public API key for the test organization, the Public API documentation from the developers (it gives "
                    "the request to update a vendor), and a request tool.",
                    "Create a term of the shop's own for this test, \"CT-V10-08 Net 10\", due 10 days after the invoice date.",
                    "Have a vendor created for this test, \"CT-V10-08 Vendor\", on Net 30."],
     steps=["Send a Public API request that updates CT-V10-08 Vendor's credit term to \"ct-v10-08 net10\".",
            "Open CT-V10-08 Vendor's vendor page."],
     expected=E("The request is accepted.", "The \"Credit term\" reads \"CT-V10-08 Net 10\", the term's own spelling."),
     note="The tester sends a Public API request in this case, using the Public API documentation: the engineering plan (revised 1 Dec "
          "2026) names the request that updates a vendor PATCH /api/v1/vendors followed by the vendor's id.")

case(key="V10-N09", tms_id=None, verdict="NEW", folder="Miscellaneous", refs="SV-11675,SV-11679", depends_on=["plan D37 (2)", "plan section 5"],
     reason="Task 1 ADD: the plan (D37, section 5 'PATCH /api/v1/vendors/{id}') says 'a blank or omitted term on update keeps the stored "
            "term'. PRD v10 is silent for vendor API updates; the technical design alone sources it (QA lead ruling of 12 Aug 2026).",
     title="A vendor API update with an empty credit term keeps the stored term",
     preconditions=["Sign in as a user whose role has 'View and Manage AP/AR Data', at the test location.",
                    "Have a valid Public API key for the test organization, the Public API documentation from the developers (it gives "
                    "the request to update a vendor), and a request tool.",
                    "Have a vendor created for this test, \"CT-V10-09 Vendor\", on Net 60."],
     steps=["Send a Public API request that updates CT-V10-09 Vendor with a new phone number and the credit term set to an empty text (\"\").",
            "Open CT-V10-09 Vendor's vendor page."],
     expected=E("The request is accepted.",
                ["The phone number is the new one, so the update ran.", "The \"Credit term\" still reads Net 60: the empty term kept the stored term."]),
     note="The PRD does not say what a vendor update with an empty credit term does; this case follows the engineering plan (revised "
          "1 Dec 2026), which keeps the stored term. The plan names the request PATCH /api/v1/vendors followed by the vendor's id.")

case(key="V10-N10", tms_id=None, verdict="NEW", folder="Miscellaneous", refs="SV-11674,SV-11680", depends_on=["plan section 5 (/customers/change)", "S11-E2"],
     reason="Task 1 ADD: plan section 5 (customer change) 'the stored spelling is kept when the name key is unchanged (S5-R7, S5-E2)'; PRD "
            "S11-E2 keeps odd spellings at release but says nothing about a later Edit Customer save. The record is from before the "
            "release because nothing saved since can hold \"NET 30\".",
     title="Saving Edit Customer keeps a stored NET 30 spelling when the term is not changed",
     preconditions=[CUST, "Pick a customer whose customer card shows the credit term \"NET 30\" in capitals, a spelling left from an old "
                    "import; this case calls it CT-V10-10 Customer. Only a customer stored before the feature shipped can hold that "
                    "spelling."],
     steps=["Open Edit Customer for CT-V10-10 Customer.", "Replace the phone number with a new one.", "Click Save."],
     expected=E("The Edit Customer window opens.", "The new phone number is typed.",
                ["The window closes and the customer card shows the new phone number.",
                 "The card's \"Credit term\" still reads \"NET 30\", the stored text."]),
     note="The PRD does not say what an Edit Customer save does to an odd stored spelling; this case follows the engineering plan "
          "(revised 1 Dec 2026), which keeps the stored spelling while the term is not changed.")

case(key="V10-N11", tms_id=None, verdict="NEW", folder="Miscellaneous", refs="SV-11674", depends_on=["S5-R11", "plan D24"],
     reason="PRD S5-R11 'prints in full, without clipping, on modern and legacy invoices'; the plan (D24) names the legacy part sale invoice "
            "template among those fixed. The live print cases (724013, 724014) use work order invoices only.",
     title="A 31-character term prints in full on a legacy part sale invoice",
     preconditions=[admin("the case invoices a part sale and opens its print"),
                    "Make sure the organization uses the legacy invoice design.",
                    "Create a term of the shop's own for this test, \"CT-V10-11 Fleet Accounts Net 45\" (31 characters), due 45 days "
                    "after the invoice date.",
                    "Have a customer created for this test, \"CT-V10-11 Customer\", on CT-V10-11 Fleet Accounts Net 45.",
                    "Have a part sale created for this test, \"CT-V10-11 Part Sale\", for CT-V10-11 Customer, invoiced."],
     steps=["Open the printed invoice of CT-V10-11 Part Sale."],
     expected=E(["The terms read \"CT-V10-11 Fleet Accounts Net 45\", every character, wrapping onto a second line if needed.",
                 "Nothing is cut off and the name does not end in \"...\"."]))

case(key="V10-N12", tms_id=None, verdict="NEW", folder="Miscellaneous", refs="SV-11674", depends_on=["S5-R11", "plan D24"],
     reason="Plan D24 names the batch invoice template among those that clipped the term (PRD S5-R11: invoices print a 31-character term "
            "in full). No live case prints a batch invoice. The batch print route is to be confirmed in build verification.",
     title="A 31-character term prints in full on a batch invoice",
     preconditions=[admin("the case invoices two work orders and prints them together"),
                    "Create a term of the shop's own for this test, \"CT-V10-12 Fleet Accounts Net 30\" (31 characters), due 30 days "
                    "after the invoice date.",
                    "Have a customer created for this test, \"CT-V10-12 Customer\", on CT-V10-12 Fleet Accounts Net 30, with two invoiced "
                    "work orders."],
     steps=["Print the two invoices of CT-V10-12 Customer together as one batch invoice."],
     expected=E(["On each invoice of the batch print the terms read \"CT-V10-12 Fleet Accounts Net 30\", every character.",
                 "Nothing is cut off and the name does not end in \"...\"."]))

# key the UPDATE cases
for i, c in enumerate([x for x in C if x["verdict"] == "UPDATE"], 1): c["key"] = f"V10-U{i:02d}"

KEEP = [
 ("723890", "In use: a term held only by an invoice that exists is still in use; v10 counts every invoice that exists, paid or open (no reversal in this case)."),
 ("723912", "In use: five open invoices; v10 still counts them."),
 ("723913", "In use: '40 invoices' are open invoices made for the term; v10 does not change the count."),
 ("723914", "In use: one open invoice; unchanged."),
 ("724043", "Reversal then a new invoice (S7-E3, unchanged); v10's 'a reversed invoice is deleted' agrees with it."),
 ("723974", "S4-R11: move from an active own term; v10's spelling and '(Inactive)' sentences do not change the expected note."),
 ("723975", "S4-R11: blank term reads 'from COD', unchanged in v10."),
 ("723977", "S4-R11/S4-R20: limit part of the note; unchanged."),
 ("723982", "S4-R11: counts one note; unchanged."),
 ("723983", "S4-R11: counts one note; unchanged."),
 ("724094", "S4-R11/S11-R17: from COD to Credit Hold with the old limit; unchanged."),
 ("724009", "S5-R8: card, Edit and printed invoice; v10 only adds other screens (new cases 724105 update and V10-N02)."),
 ("723923", "S5-R8/S2-E3: card and Edit show '(Inactive)'; unchanged."),
 ("724042", "S5-R8: printed invoice shows the plain name; unchanged."),
 ("724191", "Design D-26: customer card '(Inactive)'; unchanged in v10 and in the design."),
 ("724192", "Design D-27: Edit Customer '(Inactive)' selected; unchanged."),
 ("724194", "Design D-28: dropdown lists the inactive term last; unchanged."),
 ("724142", "S7 due date on the Finance tab before invoicing (invoice preview), not a changed invoice date on an invoice (S7-R8); unchanged."),
 ("724038", "S7-R9 vendor invoice recalculation from the vendor's term; v10 changes S7-R8 (invoices) only."),
 ("10000146", "S7-R9 A/P aging after a date change; unchanged."),
 ("10000147", "S7-R9 A/P aging after a vendor change; unchanged."),
 ("724049", "S8-R4/S8-E1: 'only the QuickBooks customer's term may differ' still true under v10 S8-R6."),
 ("724053", "S8-R7: deactivate/reactivate sends nothing; unchanged."),
 ("724054", "S8-R7: edit/delete sends nothing; unchanged."),
 ("724055", "S8-N2; unchanged."),
 ("724059", "S4-R12: AccountingHub update on a move; unchanged."),
 ("724103", "S12-N3 / Out of Scope: no note or log row for one customer's change; unchanged."),
 ("723936", "Question 18 (settled by the PRD's S2-E2): this case already expects the PRD's refusal on Make Default after a rename."),
 ("724039", "S7-R11 Vendor Bill Export stored date; the plan's 'session calendar' is new question 20 (draft), which the case does not depend on (one location, no time-zone difference)."),
 ("10005197", "Vladimir's case: vendor API 'net 10'/'net 30' saved as 'Net 10'/'Net 30' matches PRD v10 S10-R3/S10-R7 and plan section 5 (POST /api/v1/vendors). Right as written."),
 ("10005198", "Vladimir's case: vendor API blank term starts on COD matches PRD v10 S10-R7 ('with no credit term, or a blank one, starts on COD') and plan D37 (2). Right as written."),
 ("724085", "Last edited by Vladimir, aligned to v10 S10-R7 (documentation says blank -> COD and shop spelling); plan section 5 agrees. Right as written."),
 ("10000151", "Vendor API with no term starts on COD; matches v10 S10-R7."),
 ("724081", "Customer API spelling read-back; names POST /api/v1/customers already; unchanged."),
]
NO_MANUAL = [
 {"what": "Design D-38: the Credit Terms Log 'could not load' state (design p1 fig 16)", "reason": "Deleted on the QA lead's order, 26 Oct 2026 (L-14): a manual tester cannot make the log fail to load; covered by the developers' AuditLogDialog tests (plan Phase 4)."},
 {"what": "A ticked customer hard-deleted while Move Customers is open (plan D32 / ADD-4)", "reason": "Held on question 13 (still open); written the day it is answered."},
 {"what": "Two invoices with the same new term exported at the same instant create one QuickBooks term (plan NFR-4, OQ-2)", "reason": "Needs two exports at the same moment, which a manual tester cannot time; QA's QuickBooks sandbox ticket SV-11847 covers it."},
 {"what": "Edit Customer waits while a large move holds its row locks (plan R4)", "reason": "Needs about 11,000 customers and timing; plan's manual checklist item 5 (staging performance)."},
 {"what": "An organization registered during a rolling deploy is treated as pre-release (plan D28)", "reason": "Needs a deploy in progress; not reachable by a manual tester."},
 {"what": "Move notes are not visible to the customer and send no notifications (plan Phase 5 step 6)", "reason": "No source we hold says how a note's customer visibility or a note notification shows on screen; listed for the QA lead before any case is written."},
 {"what": "A move stamps the customers' last-changed date for the Public API 'updated since' feed (plan Phase 5 step 4)", "reason": "The 'updated since' request is not described in any source we hold."},
 {"what": "Legacy terms over 999 days reach QuickBooks clamped to 999 days (plan ADD-2)", "reason": "Plan-only, user-visible; the plan itself says it needs Product's OK, which is not recorded. Question 21 (draft); written when answered."},
]

for c in C:  # field order for readers
    c["held"] = bool(c.get("held"))
order = ["key", "tms_id", "verdict", "reason", "depends_on", "folder", "title", "preconditions", "steps", "expected", "note",
         "automation", "refs", "pictures", "held"]
out = {"made": "2026-12-03", "source": "PRD v10 (Confluence 963346440, read 3 Dec 2026); tech plan revised 1 Dec 2026 (where it adds, flagged)",
       "cases": [{k: c.get(k) for k in order} for c in C],
       "keep": [{"tms_id": t, "reason": r} for t, r in KEEP], "no_manual_case": NO_MANUAL}
json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
print("cases", len(C), {v: sum(1 for c in C if c["verdict"] == v) for v in ("UPDATE", "NEW", "DELETE")}, "keep", len(KEEP),
      "no_manual", len(NO_MANUAL))
