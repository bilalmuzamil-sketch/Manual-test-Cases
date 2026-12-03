#!/usr/bin/env python3
"""Builds ANSWER-DRAFTS-2026-12-03.json (Credit Terms: Chris Ward's answers of 3 Dec 2026 and PRD v11). Draft only: nothing is written to TMS."""
import json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ANSWER-DRAFTS-2026-12-03.json")
HB = "AUTOMATION: HOLD - not yet build-verified"
FIN = "Sign in as a user whose role has 'Settings → Finance', at the test location."
MOVE = ("Sign in as a user whose role has 'Settings → Finance', 'Customers → Create & Edit' and 'View and Manage AP/AR Data', "
        "at the test location.")
CUST = "Sign in as a user whose role has 'Customers → Create & Edit' and 'View and Manage AP/AR Data', at the test location."
CTP = "Start on the Credit Terms page (Settings, then \"Credit Terms\" in the Finance group), Active tab."
W1440 = "Use a desktop browser window 1440 pixels wide, at 100% zoom."
W1536 = "Resize the browser window to 1536 px wide (for example, maximise it on a 1536 x 864 screen at 100% zoom)."
R1536 = ["At 1536 px nothing overlaps, nothing is cut off and nothing needs a sideways scroll.",
         "The layout described above is unchanged, only wider."]
QBO = ("Make sure the test organization is connected to a QuickBooks Online sandbox company, and you can sign in to that company "
       "in another tab.")
TZ = ("Make sure the test location has a time zone set and your computer's browser uses the same time zone; every date below is "
      "read on the test location's calendar. Run the case at midday local time, so no date can shift.")
API_NOTE = ("The tester sends Public API requests in this case, using the Public API documentation. The engineering plan (revised "
            "1 Dec 2026) names the requests: POST /api/v1/customers creates a customer and PATCH /api/v1/customers followed by the "
            "customer's id updates one; reading a customer back uses the read request the documentation gives.")
BUILD_DLG = ("the \"Cancel\" button is grey with white text and the close × is blue, as in the build picture {p}")


def admin(why):
    return f"Sign in as an Admin at the test location ({why}; the sources name no narrower set of permissions for that)."


def pics(*p):
    return f"Open the attached design picture{'s' if len(p) > 1 else ''} {', '.join(p)} at 100% zoom beside the screen."


def E(*steps):
    return [{"step": i + 1, "results": r if isinstance(r, list) else [r]} for i, r in enumerate(steps)]


C = []


def case(**k):
    k.setdefault("note", ""); k.setdefault("automation", HB); k.setdefault("pictures", []); k.setdefault("held", False)
    k.setdefault("owner_format", ""); C.append(k)


def delete(tms_id, reason, depends):
    C.append({"tms_id": tms_id, "verdict": "DELETE", "reason": reason, "depends_on": depends, "folder": None, "title": "",
              "preconditions": [], "steps": [], "expected": [], "note": "", "automation": "", "refs": "", "pictures": [],
              "held": False, "owner_format": ""})


# ---------------------------------------------------------------- DELETE (held design-version cases)
delete("724206", "Question 1 answered 3 Dec 2026: \"1. (a) The PRD wording. The canvas will be fixed to match.\" The design's tooltip "
       "wording is not wanted; the PRD-version case 723877 (S1-13) stays.", ["Q1", "S1-R8"])
delete("724207", "Question 2 answered: \"2. (b) No table, only the line \"No inactive terms\".\" The design's version (headings kept) is not "
       "wanted; the PRD-version cases 723887 (S1-23) and 724164 (D-10, updated A-06) stay.", ["Q2", "S1-N2"])
delete("724208", "Question 3 answered: \"3. (a) Yes. The line depends only on the number.\" The design's version (no line while the name "
       "is wrong) is not wanted; NEW A-19 checks the PRD's behaviour.", ["Q3", "S3-R5"])
delete("724209", "Question 4 answered: \"4. (a) No. Name is checked only after typing in it, or on Create.\" The design's version is not "
       "wanted; the PRD-version case 723947 (S3-11) stays.", ["Q4", "S3-R10"])
delete("10005498", "Question 11 answered: \"11. (a) S8-R6 as written. The overview, Out of Scope and the canvas caption will be fixed.\" "
       "PRD v11 aligned the overview and Out of Scope with S8-R6. The held design version is not wanted; 724052 (S8-06) is the "
       "PRD case.", ["Q11", "S8-R6 (v11)"])

# ---------------------------------------------------------------- UPDATE design cases (Q2, Q3, Q5)
case(tms_id="724164", verdict="UPDATE", folder=91468, refs="SV-11670", depends_on=["Q2", "Q5", "S1-N2"],
     reason="Question 2 answered (b): only the line, no table. The note naming question 2 and a held design version is gone; the drawn "
            "picture keeps headings the screen must not show, so the case says to compare the line only; font and tab look follow the "
            "build picture of the Inactive tab (question 5). Rewritten top to bottom (exact permission).",
     title="Design: Empty Inactive tab shows only the line No inactive terms",
     preconditions=[FIN, "Make sure no term is deactivated (every standard term is active and the shop has no inactive term of its own).",
                    W1440, pics("ct-p4-03-a-new-shop-inactive-tab-empty.png", "ct-p3-05-inactive-tab-reactivate.png"), CTP],
     steps=["Click the \"Inactive\" tab.", W1536],
     expected=E(["The tab's count pill reads 0.",
                 "In place of the table, one centred grey line reads \"No inactive terms\" (its words and position as in "
                 "ct-p4-03-a-new-shop-inactive-tab-empty.png).",
                 "No table and no column headings show under the tabs: the drawn picture's headings Name, Due, Customers and Vendors "
                 "are not part of this screen.",
                 "The tabs and the text font look as in the build picture ct-p3-05-inactive-tab-reactivate.png."], R1536),
     pictures=["ct-p4-03-a-new-shop-inactive-tab-empty.png", "ct-p3-05-inactive-tab-reactivate.png"])

case(tms_id="724177", verdict="UPDATE", folder=91468, refs="SV-11672", depends_on=["Q3", "Q5", "S3-R9", "S3-R5"],
     reason="Question 3 answered (a): the blue line depends only on the number. The note naming question 3 and a held case is replaced by "
            "a result (no line, because 400 is not a valid number). Question 5: the Cancel button and × are judged by the build picture "
            "ct-p3-04. Rewritten top to bottom.",
     title="Design: New Credit Term errors show in red under the field",
     preconditions=[FIN, "Make sure Net 30 is active.", W1440,
                    pics("ct-p3-03-validation-errors.png", "ct-p3-04-edit-credit-term.png"), CTP],
     steps=["Click \"New Credit Term\".", "Type \"net 30\" in Name.", "Type 400 in the Days box.", W1536],
     expected=E("The \"New Credit Term\" window opens with no error showing.", "Name reads \"net 30\".",
                ["Both the Name box and the Days box have a red border and a red label (as in ct-p3-03-validation-errors.png).",
                 "Under Name the red message \"Net 30 is already a standard term. Pick another name.\" and under Days the red message "
                 "\"Enter 1 to 365 days.\"",
                 "No blue explanation line shows, because 400 is not a valid number of days.",
                 "\"Create Credit Term\" is pale blue (disabled).",
                 "The text font, " + BUILD_DLG.format(p="ct-p3-04-edit-credit-term.png") + "."], R1536),
     pictures=["ct-p3-03-validation-errors.png", "ct-p3-04-edit-credit-term.png"])

case(tms_id="724157", verdict="UPDATE", folder=91468, refs="SV-11670", depends_on=["Q5", "S1-R1", "S1-R2", "S1-R4", "S1-R8"],
     reason="Question 5 answered (b): the build pictures for the font and the table headings. The hedge 'depends on question 5' is replaced "
            "by the build picture's look (bold dark headings). Rewritten top to bottom (exact permission).",
     title="Design: Credit Terms page and table look as designed",
     preconditions=[FIN, "Make sure all twelve standard terms are active and COD is the default for new customers.", W1440,
                    pics("ct-p1-01-active-tab-one-table.png", "ct-p1-05-row-menu-a-standard-term.png"), "Start on the Settings page."],
     steps=["In the Settings menu, click \"Credit Terms\".", W1536],
     expected=E(["In the side menu the Finance group shows \"Payment Methods\" and, directly below it, \"Credit Terms\" with a clock icon, "
                 "in blue because it is open (as in ct-p1-01-active-tab-one-table.png).",
                 "The title \"Credit Terms\" is at the top left.",
                 "At the top right are a square outlined \"⋯\" button and, right of it, the only blue button on the page, \"+ New Credit Term\".",
                 "Below are the \"Active\" and \"Inactive\" tabs, then one table (no sections, no card around it) with the headings Name, "
                 "Due, Customers and Vendors and a last column with no heading.",
                 "Customers and Vendors counts are right aligned and 0 shows as 0.",
                 "Every row is one line and ends with a grey \"⋯\".",
                 "Only COD, Due on Receipt and Credit Hold show an info (i) icon and a lock icon after the name.",
                 "The headings are bold and dark and the text font is the app's, as in the build picture "
                 "ct-p1-05-row-menu-a-standard-term.png (the drawn picture's small grey headings are not followed)."], R1536),
     pictures=["ct-p1-01-active-tab-one-table.png", "ct-p1-05-row-menu-a-standard-term.png"])

case(tms_id="724173", verdict="UPDATE", folder=91468, refs="SV-11671", depends_on=["Q5", "S2-R5"],
     reason="Question 5 answered (b): the Cancel button and the × are judged by a build picture. The drawn picture ct-p1-09 shows a white "
            "Cancel; the build confirmation picture ct-p1-11 (the same confirmation window) shows a grey Cancel and a blue ×, so it is "
            "attached. Rewritten top to bottom.",
     title="Design: Make Default confirmation looks as designed",
     preconditions=[FIN, "Make sure Net 30 is active and is not the default for new customers.", W1440,
                    pics("ct-p1-09-make-net-30-the-default.png", "ct-p1-11-delete-credit-term-confirmation.png"), CTP],
     steps=["Click \"⋯\" on the Net 30 row.", "Click \"Make Default for New Customers\".", W1536],
     expected=E("The row menu opens.",
                ["A window opens in the middle of the dimmed page (as in ct-p1-09-make-net-30-the-default.png): the title \"Make Net 30 "
                 "the default?\" with a close × at the right, the message \"New customers start on Net 30. Customers you already have "
                 "keep their current term.\", and at the bottom right \"Cancel\" then \"Make Default\" (blue).",
                 "The window is narrower and its corners less rounded than the New Credit Term window.",
                 "The text font, " + BUILD_DLG.format(p="ct-p1-11-delete-credit-term-confirmation.png") + "."], R1536),
     pictures=["ct-p1-09-make-net-30-the-default.png", "ct-p1-11-delete-credit-term-confirmation.png"])

case(tms_id="724174", verdict="UPDATE", folder=91468, refs="SV-11671", depends_on=["Q5", "S2-R9"],
     reason="Question 5 answered (b): the hedge is replaced by the build picture's look (it is a build picture). Rewritten top to bottom "
            "(exact permission, per-case term name).",
     title="Design: Delete Credit Term confirmation looks as designed",
     preconditions=[FIN, "Create a term of the shop's own for this test, \"CT-D-12 Net 9\", due 9 days after the invoice date, held by no "
                    "customer, vendor or invoice.", W1440, pics("ct-p1-11-delete-credit-term-confirmation.png"), CTP],
     steps=["Click \"⋯\" on the CT-D-12 Net 9 row.", "Click \"Delete Credit Term\".", W1536],
     expected=E("The row menu opens.",
                ["A window opens over the dimmed page (as in ct-p1-11-delete-credit-term-confirmation.png): the bold title "
                 "\"Confirmation\" with a close × at the right, the message \"Are you sure you want to delete this credit term?\", and at "
                 "the bottom right \"Cancel\" then a red \"Delete Credit Term\".",
                 "The text font, " + BUILD_DLG.format(p="ct-p1-11-delete-credit-term-confirmation.png") + "."], R1536),
     pictures=["ct-p1-11-delete-credit-term-confirmation.png"])

case(tms_id="724175", verdict="UPDATE", folder=91468, refs="SV-11672", depends_on=["Q5", "S3-R1", "S3-R2", "S3-R5"],
     reason="Question 5 answered (b): Cancel, × and font are judged by the build picture of the same window (Edit Credit Term, ct-p3-04); "
            "the drawn picture still gives the layout. Rewritten top to bottom; the dates are read on the test location's calendar.",
     title="Design: New Credit Term window with Net days looks as designed",
     preconditions=[FIN, "Note today's date on the test location's calendar (date A) and work out date B, 14 days later.", W1440,
                    pics("ct-p3-01-new-credit-term-net-x-days.png", "ct-p3-04-edit-credit-term.png"), CTP],
     steps=["Click \"New Credit Term\".", "Type \"Net 14 Days\" in Name.", "Type 14 in the Days box.", W1536],
     expected=E("A window titled \"New Credit Term\" opens with a close × at the right.", "Name reads \"Net 14 Days\".",
                ["The window's layout is as in ct-p3-01-new-credit-term-net-x-days.png: the Name box with its floating label and the "
                 "grey hint \"Up to 31 characters. Prints on invoices and goes to QuickBooks.\" under it.",
                 "Below, two rows with round option buttons: \"Due Net X days\" (chosen) with the Days box and \"days after the invoice "
                 "date\" after it, and \"Due day of the following month\" with a greyed, empty Day box and pale \"of the following month\".",
                 "Under them a light-blue box with an info icon and blue text \"Net 14 Days means payment is due 14 days after the "
                 "invoice date. An invoice dated date A is due date B.\", both dates as a short month and day.",
                 "At the bottom right \"Cancel\" and \"Create Credit Term\" (blue).",
                 "The text font, " + BUILD_DLG.format(p="ct-p3-04-edit-credit-term.png") + "."], R1536),
     pictures=["ct-p3-01-new-credit-term-net-x-days.png", "ct-p3-04-edit-credit-term.png"])

case(tms_id="724178", verdict="UPDATE", folder=91468, refs="SV-11671,SV-11672", depends_on=["Q5", "S2-R4", "S3-R1"],
     reason="Question 5 answered (b): the hedge is replaced by the build picture's look (it is a build picture). Rewritten top to bottom "
            "(exact permission, per-case term name).",
     title="Design: Edit Credit Term window looks as designed",
     preconditions=[FIN, "Create a term of the shop's own for this test, \"CT-D-16 Net 45\", due 45 days after the invoice date, held by "
                    "no customer, vendor or invoice.", W1440, pics("ct-p3-04-edit-credit-term.png"), CTP],
     steps=["Click \"⋯\" on the CT-D-16 Net 45 row.", "Click \"Edit\".", W1536],
     expected=E("The row menu opens.",
                ["A window titled \"Edit Credit Term\" opens, filled (as in ct-p3-04-edit-credit-term.png): Name CT-D-16 Net 45 "
                 "(selected), \"Due Net X days\" chosen with 45 in the Days box, the Day box empty, the blue explanation line, and at "
                 "the bottom right \"Cancel\" and \"Save Changes\" (blue).",
                 "The text font, " + BUILD_DLG.format(p="ct-p3-04-edit-credit-term.png") + "."], R1536),
     pictures=["ct-p3-04-edit-credit-term.png"])

case(tms_id="724179", verdict="UPDATE", folder=91468, refs="SV-11673", depends_on=["Q5", "S4-R2", "S4-R7"],
     reason="Question 5 answered (b): ticked boxes, the Move To box, Cancel, × and font are judged by the build pictures ct-p2-06 and "
            "ct-p2-08 of the same window; the drawn pictures still give the layout. The build picture ct-p2-08 is added. Rewritten top to "
            "bottom (exact permissions).",
     title="Design: Move Customers window looks as designed",
     preconditions=[MOVE, "Make sure Due on Receipt is the default for new customers, not COD.",
                    "Make sure at least ten customers other than the Counter Sale customer are on COD; pick one of them, which this case "
                    "calls CT-D-17 Customer (the case only unticks it, nothing is moved).", W1440,
                    pics("ct-p2-02-move-customers-from-cod.png", "ct-p2-03-some-customers-unticked.png",
                         "ct-p2-06-move-to-cod-the-0-line.png", "ct-p2-08-cancel-keeps-the-choices.png"), CTP],
     steps=["Click \"⋯\" on the COD row.", "Click \"Move Customers\".", "Untick CT-D-17 Customer.", W1536],
     expected=E("The row menu opens.",
                ["A window titled \"Move Customers from COD\" opens with the layout of ct-p2-02-move-customers-from-cod.png: top to "
                 "bottom a \"Search customers\" box with a magnifier; blue \"Select All\" and \"Select None\" at the left and "
                 "\"N selected\" in grey at the right; a bordered scrolling list, one customer per row with a line between rows, A to Z, "
                 "every box ticked; the \"Move To\" box reading \"Due on Receipt\" with the grey line \"Prefilled with your default for "
                 "new customers.\" under it; and at the bottom right \"Cancel\" and a blue \"Move N Customers\".",
                 "As in the build pictures ct-p2-06-move-to-cod-the-0-line.png and ct-p2-08-cancel-keeps-the-choices.png: each ticked "
                 "box is solid blue with a white tick; the Move To box has a thin border, the small label \"Move To\" above its value "
                 "and a solid triangle arrow at the right; the \"Cancel\" button is grey with white text; the close × is blue; the "
                 "text font is the app's."],
                "The box of CT-D-17 Customer is empty, the count reads one less and the button reads \"Move\" with the lower number "
                "(as in ct-p2-03-some-customers-unticked.png).", R1536),
     note="N is the number of customers on COD (the Counter Sale customer is never listed or counted).",
     pictures=["ct-p2-02-move-customers-from-cod.png", "ct-p2-03-some-customers-unticked.png", "ct-p2-06-move-to-cod-the-0-line.png",
               "ct-p2-08-cancel-keeps-the-choices.png"])

case(tms_id="724182", verdict="UPDATE", folder=91468, refs="SV-11673", depends_on=["Q5", "S4-R14", "S4-R15"],
     reason="Question 5 answered (b): the hedge is replaced by the build picture's look (both pictures are build pictures). Rewritten top "
            "to bottom (exact permissions).",
     title="Design: The $0 confirmation looks as designed",
     preconditions=[MOVE, "Make sure COD is the shop's default for new customers.", "Make sure at least two customers are on Net 7.",
                    W1440, pics("ct-p2-07-confirm-the-0-limits.png", "ct-p2-08-cancel-keeps-the-choices.png"), CTP],
     steps=["Click \"⋯\" on the Net 7 row.", "Click \"Move Customers\".", "Click \"Move N Customers\".", "Click \"Cancel\".", W1536],
     expected=E("The row menu opens.", "The \"Move Customers from Net 7\" window opens with \"Move To\" reading COD.",
                ["A window opens over the Move window (as in ct-p2-07-confirm-the-0-limits.png): the bold title \"Set N customers' "
                 "credit limit to $0?\", the message \"This can't be undone. Their current limits are kept in each customer's note, and "
                 "the Credit Terms Log records the move.\", and \"Cancel\" then a red \"Set Limits To $0 And Move\".",
                 "The \"Cancel\" button is grey with white text, as in that build picture."],
                "The confirmation closes and the Move window keeps its ticks and its Move To choice (as in "
                "ct-p2-08-cancel-keeps-the-choices.png).", R1536),
     note="N is the number of customers on Net 7.",
     pictures=["ct-p2-07-confirm-the-0-limits.png", "ct-p2-08-cancel-keeps-the-choices.png"])

# ---------------------------------------------------------------- UPDATE (Q11, Q15)
case(tms_id="724051", verdict="UPDATE", folder=91462, refs="SV-11677,SV-11674", depends_on=["Q11", "S8-R6 (v11)"],
     reason="Question 11 answered (a) and PRD v11 aligned the overview and Out of Scope with S8-R6, so the note asking him to confirm is "
            "removed. Rest re-checked against v11: unchanged.",
     title="Changing a customer's term in Edit Customer updates QuickBooks at once",
     preconditions=[CUST, QBO, "Make sure Net 30 and Net 45 are active.",
                    "Have a customer created for this test, \"CT-S8-05 Customer\", on Net 30, already in QuickBooks with the terms Net 30."],
     steps=["In QuickBooks, open CT-S8-05 Customer.", "In ShopView, open Edit Customer for CT-S8-05 Customer.",
            "Choose \"Net 45\" in Credit Terms.", "Click Save.", "In QuickBooks, reload CT-S8-05 Customer."],
     expected=E("The QuickBooks customer's terms read Net 30.", "Edit Customer opens with Credit Terms reading Net 30.",
                "The dropdown shows Net 45.", "The window closes and the customer is saved on Net 45.",
                ["The QuickBooks customer's terms now read Net 45.",
                 "No invoice was sent for this: the customer save itself updated QuickBooks."]))

case(tms_id="10005497", verdict="UPDATE", folder=10000167, refs="SV-11677,SV-11679", depends_on=["Q11", "S8-R6 (v11)"],
     reason="Question 11 answered (a); PRD v11 aligned. The sentence asking him to confirm is removed from the note; the request names "
            "stay. Rest re-checked: unchanged.",
     title="Changing a customer's term through the API updates QuickBooks at once",
     preconditions=[CUST, "Have a valid Public API key for the test organization, the Public API documentation from the developers (it "
                    "gives the requests to create, update and read a customer), and a request tool.", QBO,
                    "Make sure Net 30 and Net 45 are active.",
                    "Have a customer created for this test, \"CT-V10-05 Customer\", on Net 30, already in QuickBooks with the terms Net 30."],
     steps=["In QuickBooks, open CT-V10-05 Customer.",
            "Send a Public API request that updates CT-V10-05 Customer's credit term to \"Net 45\".",
            "Open CT-V10-05 Customer's customer page.", "In QuickBooks, reload CT-V10-05 Customer."],
     expected=E("The QuickBooks customer's terms read Net 30.", "The request is accepted.", "The \"Credit term\" reads Net 45.",
                ["The QuickBooks customer's terms now read Net 45.", "No invoice was sent for this: the API update itself updated QuickBooks."]),
     note=API_NOTE)

case(tms_id="724046", verdict="UPDATE", folder=91461, refs="SV-11676", depends_on=["Q15", "S7-R8", "S7-R7"],
     reason="Question 15 answered: \"15. (a) The invoice's own term, in the preview and after saving.\" The live case checked only one "
            "result after the change; the preview shown while the date is being changed is now checked, then the saved invoice. "
            "Rewritten top to bottom.",
     title="Changing an invoice's date uses the invoice's own term, not the customer's",
     preconditions=[admin("the case invoices a work order and changes an invoice's date"), TZ, "Make sure Net 30 and Net 60 are active.",
                    "Have a customer created for this test, \"CT-S7-10 Customer\", on Net 30.",
                    "Have a work order created for this test, \"CT-S7-10 WO\", for CT-S7-10 Customer, invoiced with the invoice date "
                    "Oct 5, 2026, so its invoice shows Terms Net 30 and the due date Nov 4, 2026.",
                    "Then change CT-S7-10 Customer's credit term to Net 60 in Edit Customer."],
     steps=["Open the invoice of CT-S7-10 WO.", "Change its invoice date to Oct 10, 2026.", "Save the invoice date change."],
     expected=E("The invoice shows Terms Net 30 and the due date Nov 4, 2026.",
                ["Before saving, the due date the invoice shows for the new date reads Nov 9, 2026 (Oct 10 + 30 days, by Net 30, the "
                 "term the invoice holds).",
                 "It does not read Dec 9, 2026, which the customer's Net 60 would give."],
                ["The saved invoice shows the due date Nov 9, 2026.", "Terms still read Net 30."]))

case(tms_id="10005495", verdict="UPDATE", folder=10000167, refs="SV-11676", depends_on=["Q15", "S7-R8", "S7-R2"],
     reason="Question 15 answered (a): the invoice's own term in the preview and after saving. The preview step is added. Rewritten top to "
            "bottom.",
     title="Re-dating an invoice on the shop's own term ignores the customer's new term",
     preconditions=[admin("the case invoices a work order and changes an invoice's date"), TZ, "Make sure Net 60 is active.",
                    "Create a term of the shop's own for this test, \"CT-V10-03 10th\", due on day 10 of the following month.",
                    "Have a customer created for this test, \"CT-V10-03 Customer\", on CT-V10-03 10th.",
                    "Have a work order created for this test, \"CT-V10-03 WO\", for CT-V10-03 Customer, invoiced with the invoice date "
                    "Oct 5, 2026, so its invoice shows Terms CT-V10-03 10th and the due date Nov 10, 2026.",
                    "Then change CT-V10-03 Customer's credit term to Net 60 in Edit Customer."],
     steps=["Open the invoice of CT-V10-03 WO.", "Change its invoice date to Nov 12, 2026.", "Save the invoice date change."],
     expected=E("The invoice shows Terms CT-V10-03 10th and the due date Nov 10, 2026.",
                ["Before saving, the due date the invoice shows for the new date reads Dec 10, 2026 (the 10th of the month after Nov 12, "
                 "by the term the invoice holds).",
                 "It does not read Jan 11, 2027, which the customer's Net 60 would give."],
                ["The saved invoice shows the due date Dec 10, 2026.", "Terms still read CT-V10-03 10th."]))

# ---------------------------------------------------------------- NEW (folder Miscellaneous)
NEWF = "Miscellaneous"
case(key="A-19", tms_id=None, verdict="NEW", folder=NEWF, refs="SV-11672", depends_on=["Q3", "S3-R5", "S3-R9"],
     reason="Question 3 answered (a): \"Yes. The line depends only on the number.\" No live case checks the line while the name is refused.",
     title="The blue line still shows while the name is not allowed",
     preconditions=[FIN, "Make sure Net 30 is active.",
                    "Note today's date on the test location's calendar (date A) and work out date B, 14 days later.", CTP],
     steps=["Click \"New Credit Term\".", "Type \"net 30\" in Name.", "Type 14 in the Days box."],
     expected=E("The \"New Credit Term\" window opens.", "Name reads \"net 30\".",
                ["Under Name the message \"Net 30 is already a standard term. Pick another name.\" shows.",
                 "The blue information line shows too, because the number is valid: \"net 30 means payment is due 14 days after the "
                 "invoice date. An invoice dated date A is due date B.\"",
                 "\"Create Credit Term\" is disabled."]))

case(key="A-20", tms_id=None, verdict="NEW", folder=NEWF, refs="SV-11673", depends_on=["Q6", "Story 4 Error Handling (v11)"],
     reason="Question 6 answered (a) and PRD v11 Story 4 Error Handling: 'If another user deleted a ticked customer before the confirm, "
            "nothing is moved … and the list reloads without the deleted customer. The window stays open'. No live case. The route to "
            "delete a customer is to be confirmed in build verification.",
     title="A customer deleted while Move Customers is open cancels the whole move",
     preconditions=[MOVE, "Have a second user created for this test, \"CT-A-20 User B\", whose role can delete customers, signed in in a "
                    "second browser.",
                    "Make sure COD is the shop's default for new customers and Net 45 is active.",
                    "Create a term of the shop's own for this test, \"CT-A-20 Net 20\", due 20 days after the invoice date.",
                    "Have two customers created for this test, \"CT-A-20 Customer 1\" and \"CT-A-20 Customer 2\", on CT-A-20 Net 20, with "
                    "no work orders or invoices, so they can be deleted.",
                    "Start with your browser on the Credit Terms page (Active tab) and CT-A-20 User B's browser on CT-A-20 Customer 2's "
                    "customer page."],
     steps=["Click the \"⋯\" at the right of the CT-A-20 Net 20 row.", "Click \"Move Customers\".", "Choose \"Net 45\" in \"Move To\".",
            "In CT-A-20 User B's browser, click Delete on CT-A-20 Customer 2's customer page.",
            "In CT-A-20 User B's browser, confirm the delete.", "In your browser, click \"Move 2 Customers\".",
            "Click \"Move 1 Customer\".", "Open CT-A-20 Customer 1's customer page."],
     expected=E("The menu opens.", "The window \"Move Customers from CT-A-20 Net 20\" opens with both customers ticked and \"2 selected\".",
                "\"Move To\" reads Net 45.", "A delete confirmation opens for CT-A-20 Customer 2.", "CT-A-20 Customer 2 is deleted.",
                ["The app's error alert shows \"Couldn't move the customers. Nothing was changed. Please try again.\"",
                 "The window stays open and its list reloads with CT-A-20 Customer 1 only; the button reads \"Move 1 Customer\"."],
                "The window closes and the toast \"1 customer moved to Net 45.\" shows.",
                "The \"Credit term\" reads Net 45."))

case(key="A-21", tms_id=None, verdict="NEW", folder=NEWF, refs="SV-11672", depends_on=["Q7", "S3-R9 (v11)"],
     reason="Question 7 answered (a) and PRD v11 S3-R9: duplicate names ignore accents ('\"Café 30\" when the shop has \"Cafe 30\": \"A term "
            "called Cafe 30 already exists.\"'). No live case.",
     title="A name differing only in accents from a shop term is refused",
     preconditions=[FIN, "Create a term of the shop's own for this test, \"CT-A-21 Cafe 30\", due 30 days after the invoice date.", CTP],
     steps=["Click \"New Credit Term\".", "Type \"CT-A-21 Café 30\" in Name.", "Click the Days box."],
     expected=E("The \"New Credit Term\" window opens.", "Name reads \"CT-A-21 Café 30\".",
                ["The message \"A term called CT-A-21 Cafe 30 already exists.\" shows under Name.", "\"Create Credit Term\" is disabled."]))

case(key="A-22", tms_id=None, verdict="NEW", folder=NEWF, refs="SV-11672", depends_on=["Q7", "S3-R9 (v11)"],
     reason="PRD v11 S3-R9: a name matching a standard term 'ignoring capitals, spaces and accents (for example \"net 30\", \"Net30\" or "
            "\"Nét 30\")' gets the standard-term message. The plan's D30 gives accent duplicates the 'A term called …' message: new "
            "question (Rule 144); the case follows the PRD.",
     title="A name differing only in accents from a standard term is refused",
     preconditions=[FIN, "Make sure Net 30 is active.", CTP],
     steps=["Click \"New Credit Term\".", "Type \"Nét 30\" in Name.", "Click the Days box."],
     expected=E("The \"New Credit Term\" window opens.", "Name reads \"Nét 30\".",
                ["The message \"Net 30 is already a standard term. Pick another name.\" shows under Name.",
                 "\"Create Credit Term\" is disabled."]),
     note="The engineering plan says names that differ only in accents are refused with \"A term called … already exists.\"; the PRD gives "
          "this message for a standard term. A question on Chris Ward's sheet asks which; this case follows the PRD.")

case(key="A-23", tms_id=None, verdict="NEW", folder=NEWF, refs="SV-11672,SV-11679", depends_on=["Q8", "S3-E3 (v11)"],
     reason="Question 8 answered (a) and PRD v11 S3-E3: customers and vendors holding matching imported text 'are on the new term at once: "
            "its Customers and Vendors counts include them … it is in use straight away'. No live case.",
     title="Customers and vendors holding matching imported text join a new term at once",
     preconditions=["Sign in as a user whose role has 'Settings → Finance' and the Settings \"Data Import\" toggle, at the test location.",
                    "Make sure no term named \"CT-A-23 Net 12\" exists (active or inactive).",
                    "Import, through Settings, Data Import, Contacts, a new customer \"CT-A-23 Customer\" whose credit term is "
                    "\"CT-A-23 NET12\"; it matches no term yet, so it is saved exactly as sent.",
                    "Import, through Settings, Data Import, Vendors, a new vendor \"CT-A-23 Vendor\" whose credit term is "
                    "\"ct-a-23 net 12\".", CTP],
     steps=["Click \"New Credit Term\".", "Type \"CT-A-23 Net 12\" in Name.", "Type 12 in the Days box.", "Click \"Create Credit Term\".",
            "Click the \"⋯\" at the right of the CT-A-23 Net 12 row.", "Hover \"Edit\"."],
     expected=E("The \"New Credit Term\" window opens.", "Name reads \"CT-A-23 Net 12\" with no error under it.",
                "The blue information line shows below the options.",
                ["The window closes and the toast \"CT-A-23 Net 12 created\" shows.",
                 "The CT-A-23 Net 12 row's Customers reads 1 and Vendors reads 1: the imported customer and vendor are on it at once."],
                "\"Edit\" and \"Delete Credit Term\" are greyed out: the term is in use straight away.",
                "The hover reads \"Used by 1 customer and 1 vendor\" with \"Deactivate it instead to take it out of the pickers.\" below it."))

case(key="A-24", tms_id=None, verdict="NEW", folder=NEWF, refs="SV-11672,SV-11676", depends_on=["Q8", "S3-E3 (v11)", "S7-E2"],
     reason="PRD v11 S3-E3: 'their future invoices … are due by its rule. Their existing invoices … keep their stored due dates (S7-E2).' "
            "No live case.",
     title="A matching new term dates new invoices, older invoices keep their due date",
     preconditions=["Sign in as an Admin at the test location (the case imports contacts, creates a term and invoices work orders; the "
                    "sources name no narrower set of permissions for that).", TZ,
                    "Make sure no term named \"CT-A-24 Net 12\" exists (active or inactive).",
                    "Import, through Settings, Data Import, Contacts, a new customer \"CT-A-24 Customer\" whose credit term is "
                    "\"CT-A-24 NET12\" (saved exactly as sent).",
                    "Have a work order created for this test, \"CT-A-24 WO 1\", for CT-A-24 Customer, invoiced with the invoice date Oct 5, "
                    "2026.",
                    "Have a second work order created for this test, \"CT-A-24 WO 2\", for CT-A-24 Customer, complete and ready to invoice.",
                    CTP],
     steps=["Open the invoice of CT-A-24 WO 1 and write down its due date (date A).",
            "Open the Credit Terms page (Settings, then \"Credit Terms\" in the Finance group).", "Click \"New Credit Term\".",
            "Type \"CT-A-24 Net 12\" in Name.", "Type 12 in the Days box.", "Click \"Create Credit Term\".",
            "Open CT-A-24 WO 2's Finance tab.", "Set Invoice Date to Oct 5, 2026.", "Click Create Invoice.",
            "Open the invoice of CT-A-24 WO 1 again."],
     expected=E("The invoice shows a due date; it is date A.", "The Credit Terms page opens.", "The \"New Credit Term\" window opens.",
                "Name reads \"CT-A-24 Net 12\".", "The blue information line shows below the options.",
                "The toast \"CT-A-24 Net 12 created\" shows and its Customers reads 1.",
                "The invoice preview shows.", "The due date reads Oct 17, 2026 (Oct 5 + 12 days, by the new term).",
                "The invoice is created with the due date Oct 17, 2026.",
                "Its due date still reads date A: the existing invoice kept its stored due date."))

case(key="A-25", tms_id=None, verdict="NEW", folder=NEWF, refs="SV-11674", depends_on=["Q9", "Story 5 Error Handling (v11)"],
     reason="Question 9 answered (a) and PRD v11 Story 5 Error Handling: 'If the term the user picked was deactivated or deleted after the "
            "form opened, Save on New Customer or Edit Customer is refused … \"Pick an active credit term.\" The form stays open.' No live "
            "case for Edit Customer.",
     title="Edit Customer refuses a picked term another user deactivated meanwhile",
     preconditions=[CUST, "Have a second user created for this test, \"CT-A-25 User B\", whose role has 'Settings → Finance', signed in in "
                    "a second browser.",
                    "Create a term of the shop's own for this test, \"CT-A-25 Net 25\", due 25 days after the invoice date.",
                    "Have a customer created for this test, \"CT-A-25 Customer\", on Net 30.",
                    "Start with your browser on CT-A-25 Customer's customer page and CT-A-25 User B's browser on the Credit Terms page."],
     steps=["Open Edit Customer for CT-A-25 Customer.", "Choose \"CT-A-25 Net 25\" in Credit Terms.",
            "In CT-A-25 User B's browser, click the \"⋯\" at the right of the CT-A-25 Net 25 row.",
            "In CT-A-25 User B's browser, click \"Deactivate\".", "In your browser, click Save.", "Click Cancel."],
     expected=E("Edit Customer opens with Credit Terms reading Net 30.", "The dropdown shows CT-A-25 Net 25.", "User B's menu opens.",
                "User B sees the toast \"CT-A-25 Net 25 deactivated\".",
                ["The app's error alert shows \"Pick an active credit term.\"", "The Edit Customer window stays open."],
                "The window closes and the customer card's \"Credit term\" still reads Net 30."))

case(key="A-26", tms_id=None, verdict="NEW", folder=NEWF, refs="SV-11674", depends_on=["Q9", "S5-E4 (v11)", "Story 5 Error Handling (v11)"],
     reason="PRD v11: 'An Edit Customer save that leaves the customer's stored term unchanged is never refused for this (S5-E4).' No live case.",
     title="Edit Customer saves when its unchanged term was deactivated meanwhile",
     preconditions=[CUST, "Have a second user created for this test, \"CT-A-26 User B\", whose role has 'Settings → Finance', signed in in "
                    "a second browser.",
                    "Create a term of the shop's own for this test, \"CT-A-26 Net 25\", due 25 days after the invoice date.",
                    "Have a customer created for this test, \"CT-A-26 Customer\", on CT-A-26 Net 25.",
                    "Start with your browser on CT-A-26 Customer's customer page and CT-A-26 User B's browser on the Credit Terms page."],
     steps=["Open Edit Customer for CT-A-26 Customer.", "Replace the phone number with a new one.",
            "In CT-A-26 User B's browser, click the \"⋯\" at the right of the CT-A-26 Net 25 row.",
            "In CT-A-26 User B's browser, click \"Deactivate\".", "In your browser, click Save."],
     expected=E("Edit Customer opens with Credit Terms reading CT-A-26 Net 25.", "The new phone number is typed.", "User B's menu opens.",
                "User B sees the toast \"CT-A-26 Net 25 deactivated\".",
                ["The window closes with no error and the customer card shows the new phone number.",
                 "The card's \"Credit term\" reads \"CT-A-26 Net 25 (Inactive)\": the customer kept its term."]))

case(key="A-27", tms_id=None, verdict="NEW", folder=NEWF, refs="SV-11676", depends_on=["Q12", "S7-R6", "S7-R6a", "S7-R11"],
     reason="Question 12 answered (a): 'Same for every user. It uses the vendor invoice's own location calendar.' (S7-R6, S7-R6a, S7-R11). "
            "The live case 724039 uses one location only. Rule 141: same user, same settings, same sitting, screenshots of both exports, "
            "midday control.",
     title="Vendor Bill Export shows the same due date from another time-zone location",
     preconditions=[admin("the case runs the Vendor Bill Export from two locations"),
                    "Make sure you are enrolled at the test location and at a second location, \"CT-A-27 Location B\", whose time zone is "
                    "far enough from the test location's that the two calendars show different dates at the time you run the case.",
                    "Make sure the app's time-zone setting is the same for both locations' sessions and your computer's browser time zone "
                    "stays the same for the whole case; run both exports in the same sitting, as the same user, and take a screenshot of the "
                    "CT-A-27 VI row in each export.",
                    "Have a vendor created for this test, \"CT-A-27 Vendor\", on Net 30.",
                    "Have a vendor invoice created for this test at the test location, \"CT-A-27 VI\", for CT-A-27 Vendor, dated Oct 5, "
                    "2026 and saved at midday local time, so its stored due date is Nov 4, 2026 on the test location's calendar.",
                    "Start working in the test location."],
     steps=["Run the Vendor Bill Export for October 2026.", "Open the downloaded file.",
            "Switch location to CT-A-27 Location B with the location switcher.", "Run the Vendor Bill Export for October 2026 again.",
            "Open the second downloaded file."],
     expected=E("The export downloads.", "CT-A-27 VI's due date reads Nov 4, 2026 (in the export's date format).",
                "The app now works in CT-A-27 Location B.", "The export downloads.",
                ["CT-A-27 VI's due date reads Nov 4, 2026 again: the same date as in the first screenshot.",
                 "Both screenshots show the same due date for the same vendor invoice."]))

case(key="A-28", tms_id=None, verdict="NEW", folder=NEWF, refs="SV-11677", depends_on=["Q13", "S8-E2 (v11)"],
     reason="Question 13 answered (a) and PRD v11 S8-E2: a term 'due more than 999 days after the invoice date (for example \"Net 1200\") "
            "is created in QuickBooks under the same name as due in 999 days … so the invoice exports instead of landing on the QB "
            "Unexported report. Each invoice still carries its own due date'. No live case.",
     title="An old Net 1200 term reaches QuickBooks as 999 days and the invoice exports",
     preconditions=[admin("the case imports contacts and invoices a work order"), QBO, TZ,
                    "Make sure QuickBooks has no term named \"Net 1200\" (delete or rename it in the sandbox first if it has).",
                    "Import, through Settings, Data Import, Contacts, a new customer \"CT-A-28 Customer\" whose credit term is \"Net 1200\" "
                    "(it matches no term, so it is saved exactly as sent).",
                    "Have a work order created for this test, \"CT-A-28 WO\", for CT-A-28 Customer, complete and ready to invoice."],
     steps=["On CT-A-28 WO's Finance tab, set Invoice Date to Oct 5, 2026.", "Click Create Invoice.",
            "Close the payment window without paying.",
            "Wait until the invoice has synced to QuickBooks (it is no longer on the QB Unexported report).",
            "In QuickBooks, open the Terms list (Settings, All lists, Terms).", "In QuickBooks, open the invoice."],
     expected=E("The invoice preview shows a due date; write it down (date A).", "The invoice is created with the due date date A.",
                "The window closes and the invoice stays.",
                "The invoice is no longer on the QB Unexported report: it exported.",
                "A term named \"Net 1200\" now exists, due in 999 days.",
                "Its terms read Net 1200 and its due date is date A, the same as in ShopView."))

case(key="A-29", tms_id=None, verdict="NEW", folder=NEWF, refs="SV-11681,SV-11673", depends_on=["Q14", "S12-R3 (v11)"],
     reason="Question 14 answered (a) and PRD v11 S12-R3: '{from} and {to} are plain term names, never with \"(Inactive)\"'. No live case "
            "checks the log row for a deactivated source.",
     title="The Credit Terms Log names a deactivated term plainly after a move",
     preconditions=[MOVE, "Make sure COD is the shop's default for new customers and Net 30 is active.",
                    "Create a term of the shop's own for this test, \"CT-A-29 Net 60\", due 60 days after the invoice date.",
                    "Have a customer created for this test, \"CT-A-29 Customer\", on CT-A-29 Net 60.",
                    "Then deactivate CT-A-29 Net 60.", CTP],
     steps=["Click the \"Inactive\" tab.", "Click the \"⋯\" at the right of the CT-A-29 Net 60 row.", "Click \"Move Customers\".",
            "Choose \"Net 30\" in \"Move To\".", "Click \"Move 1 Customer\".", "Click the \"⋯\" page menu beside \"New Credit Term\".",
            "Click \"Audit Log\"."],
     expected=E("The Inactive tab lists CT-A-29 Net 60.", "The menu shows \"Reactivate\" and \"Move Customers\".",
                "The window \"Move Customers from CT-A-29 Net 60\" opens with CT-A-29 Customer ticked.", "\"Move To\" reads Net 30.",
                "The toast \"1 customer moved to Net 30.\" shows.", "The page menu opens.",
                ["The newest row reads Event \"Customers moved\" and Details \"1 customer from CT-A-29 Net 60 to Net 30\".",
                 "The old term is named plainly: the Details do not say \"CT-A-29 Net 60 (Inactive)\"."]))

case(key="A-30", tms_id=None, verdict="NEW", folder=NEWF, refs="SV-11672,SV-11674", depends_on=["Q18", "S3-R7 (v11)"],
     reason="Question 18 answered (a) and PRD v11 S3-R7: 'listed in every customer and vendor Credit Terms dropdown opened after it is "
            "created. A screen another user already had open lists it once that user reloads the page or opens the screen again.' No live "
            "case. The plan caches the term list for the whole session: new question (Rule 144); the case follows the PRD.",
     title="A screen opened before a term was created lists it once opened again",
     preconditions=[FIN, "Have a second user created for this test, \"CT-A-30 User B\", whose role has 'Customers → Create & Edit' and "
                    "'View and Manage AP/AR Data', signed in in a second browser with the New Customer window open.",
                    "Make sure no term named \"CT-A-30 Net 11\" exists.", CTP],
     steps=["Click \"New Credit Term\".", "Type \"CT-A-30 Net 11\" in Name.", "Type 11 in the Days box.", "Click \"Create Credit Term\".",
            "In CT-A-30 User B's browser, open the Credit Terms dropdown of the New Customer window that was already open.",
            "In CT-A-30 User B's browser, click Cancel.", "In CT-A-30 User B's browser, click \"New Customer\".",
            "In CT-A-30 User B's browser, open the Credit Terms dropdown."],
     expected=E("The \"New Credit Term\" window opens.", "Name reads \"CT-A-30 Net 11\".", "The blue information line shows.",
                "The toast \"CT-A-30 Net 11 created\" shows.",
                "The dropdown lists the terms the window had when it was opened; CT-A-30 Net 11 is not among them yet.",
                "The window closes.", "A new New Customer window opens.",
                "CT-A-30 Net 11 is listed, between Net 7 and Net 15."),
     note="The engineering plan keeps the term list for the whole browser session; the PRD says a screen opened again lists the new term. "
          "A question on Chris Ward's sheet asks which; this case follows the PRD.")

KEEP = [
 ("723877", "Q1: the PRD-version tooltip case (S1-13) already expects the PRD wording; no hold note."),
 ("723887", "Q2: the PRD-version empty Inactive tab case (S1-23) already expects 'in place of the table'; no hold note."),
 ("723947", "Q4: S3-11 already expects no Name error before typing; no hold note."),
 ("10005499", "Q16: expects \"Someone else changed this credit term. Reload the page and try again.\" for Delete after another user changed the term, as answered."),
 ("10000144", "Q17: expects \"Reactivate this term to edit it.\", as answered."),
 ("723944", "PRD v11 S3-R7: it opens Edit Customer and Edit Vendor in new tabs after creating the term ('opened after it is created'); unchanged."),
 ("724039", "Q12: one location only; the same-date-from-another-location check is NEW A-27."),
 ("724097", "PRD v11 S11-R14 (A/R dashboard removed): the case checks the statement and the unpaid transactions list only."),
 ("724052", "Q11: S8-06 already follows S8-R6 (QuickBooks updated at the next invoice sync); no hold note."),
 ("10005197", "Vladimir's case: no answer or v11 change touches it."),
 ("10005198", "Vladimir's case: no answer or v11 change touches it."),
 ("724158", "Q5 reviewed: judges only the tooltip box (not a question-5 attribute)."),
 ("724159", "Q5 reviewed: judges only the toast."),
 ("724160", "Q5 reviewed: judges only the tab pills."),
 ("724162", "Q5 reviewed: judges only the Default pill."),
 ("724163", "Q5 reviewed: judges rows and column positions, not the heading style."),
 ("724169", "Q5 reviewed: judges the row menu and tooltip only."),
 ("724170", "Q5 reviewed: judges the row menu and tooltip only."),
 ("724176", "Q5 reviewed: judges the option boxes and the blue line only."),
 ("724180", "Q5 reviewed: judges the dropdown list only."),
 ("724183", "Q5 reviewed: its picture is a build picture."),
 ("724181", "Q5 reviewed: its picture is a build picture."),
 ("724187", "Q5 reviewed (pages 5-9 cases 724186-724205 likewise): they judge field positions and texts against the drawn pictures and today's production pictures, not a question-5 attribute of the new Credit Terms screens."),
]
NO_MANUAL = [
 {"what": "Q10 / PRD v11 S5-E4: an Edit Customer save keeps a blank stored term blank and it still counts under COD",
  "reason": "A blank stored term cannot be created after the release: imports and the Public API give a blank term the default (S10-R1, "
            "S10-R2), an import update with a blank cell keeps the stored term (S10-E3), and Edit Customer always has a term. Only a "
            "customer left blank from before the release could be used; the coordinator's instruction is to list it here. If the QA lead "
            "wants it, it can be written the way 723975 and 724067 pick a blank-term customer from before the release."},
]

order = ["key", "tms_id", "verdict", "reason", "depends_on", "folder", "title", "preconditions", "steps", "expected", "note",
         "automation", "refs", "pictures", "held", "owner_format"]
n = 0
for c in C:
    if not c.get("key"):
        n += 1; c["key"] = f"A-{n:02d}"
out = {"made": "2026-12-03", "sources": "Chris Ward's answers (sheet, read 3 Dec 2026, numbering 1-19); PRD v11 (Confluence 963346440, "
       "3 Dec 2026 13:06Z); tech plan revised 1 Dec 2026 where it adds",
       "cases": [{k: c.get(k) for k in order} for c in C], "keep": [{"tms_id": t, "reason": r} for t, r in KEEP], "no_manual_case": NO_MANUAL}
json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
from collections import Counter
print(Counter(c["verdict"] for c in C), "keep", len(KEEP), "no_manual", len(NO_MANUAL), [c["key"] for c in C])
