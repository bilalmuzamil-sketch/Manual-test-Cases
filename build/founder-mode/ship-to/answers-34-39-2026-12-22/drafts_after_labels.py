# Drafts that needed the QA-site label read of 22 Dec (qa-labels-2026-12-22b/LABELS.md). Labels and clicks from there; expected results from PRD v35.
NR = "Ship To / Not runnable by a manual tester"
E53 = PRD + ' S5-E3: "While a Ship To change is saving, Create Invoice can\'t be used; once it finishes, the invoice takes the newly picked Ship To and its tax. Continue in the "Discount exceeds subtotal" window waits for the save, then creates the invoice."'
MSG = PRD + ' S5-E3 and the message table (Story 5): "Invoice not created. The Ship To change could not be saved." / "Invoice not created. The Ship To change is waiting for a connection."'
DISC = 'has a work order discount of $150.00, larger than its $100.00 subtotal: from the work order\'s menu, "Add Work Order Fee / Discount", Type "Discount", Calculation type "Flat Amount", Amount 150.00, then "Add Discount".'
REVOFF = 'Make sure "Require Review Before Completion" is off in Settings → Work Orders (it applies to the whole organization; turn it back on after the test if it was on).'

change(10006551, title="A discount above the subtotal still invoices the Ship To just picked",
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".", LOC5, hst("ST-T2"), shop("ST-T2", "1802 Water Street", "V1Y 9P2", "ST-T2 HST"),
           'Have a work order for "ST-T2 Shop" created for this test with one line carrying one part sold at $100.00, Complete and ready to invoice, whose Ship To reads "This customer" (work order ST-T2).',
           "Work order ST-T2 " + DISC, QUICK],
    steps_l=["Open work order ST-T2's Finance tab.", "Expand the Customer card.", 'Pick "ST-T2 Yard" in the "Ship To" field.', 'Straight away, click "Create Invoice".',
             'If "Create Invoice" could not be used, click it again once the "Ship To" field can be used.', 'Click "Continue" in the "Discount exceeds subtotal" window.', "Open the invoice's PDF."],
    results=['The Finance tab shows "Create Invoice".', 'The "Ship To" field reads "This customer".', 'The field reads "ST-T2 Yard".',
             'While the Ship To change is saving, "Create Invoice" can\'t be used and no invoice is created. If the change had already saved, the "Discount exceeds subtotal" window opens.',
             'The "Discount exceeds subtotal" window is open.', 'The window closes and one invoice is created with "ST-T2 Yard" and its tax "ST-T2 HST".',
             ['The Ship To box prints "ST-T2 Yard" and "1802 Water Street".', 'The tax line names "ST-T2 HST".']],
    why='Question 35 (a). The old steps picked a Ship To while the discount window was opening. On the Ship To site a person cannot do that: the field is locked from the click on, and the window covers it. The case now does what a user can do, and the "Continue waits" rule moves to a developer check (V35-9).',
    driving_line=E53)

new("V35-9", title="Continue in the discount window waits for a Ship To change still saving", refs="SV-13631 (S5-E3)", section=NR,
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".", hst("ST-V35-9"), shop("ST-V35-9", "3509 Water Street", "V1Y 9S9", "ST-V35-9 HST"),
           'Have a work order for "ST-V35-9 Shop" created for this test with one line carrying one part sold at $100.00, Complete and ready to invoice, whose Ship To reads "This customer" (work order ST-V35-9).',
           "Work order ST-V35-9 " + DISC, 'This check needs a Ship To change that is still saving when "Continue" is clicked, which a tester cannot time by hand.'],
    steps_l=['In work order ST-V35-9\'s "Discount exceeds subtotal" window, click "Continue" while a change of the Ship To to "ST-V35-9 Yard" is still saving.'],
    results=[["No invoice is created until the Ship To change has saved.", 'Then one invoice is created, with "ST-V35-9 Yard" and its tax "ST-V35-9 HST".']],
    auto="AUTOMATION: HOLD - a manual tester cannot click Continue during the save; developer or automated check",
    why="Keeps the PRD rule that C10006551 used to check, now that its steps are the ones a person can do.", driving_line=E53)

new("V35-10", title="Continue shows why no invoice was made when the Ship To change did not save", refs="SV-13631 (S5-E3)", section=NR,
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".", hst("ST-V35-10"), shop("ST-V35-10", "3510 Water Street", "V1Y 9S8", "ST-V35-10 HST"),
           'Have two work orders for "ST-V35-10 Shop" created for this test, each with one line carrying one part sold at $100.00 and a work order discount of $150.00, Complete and ready to invoice, whose Ship To reads "This customer" (work orders ST-V35-10-1 and ST-V35-10-2).',
           'This check needs a Ship To change that is still saving when "Continue" is clicked and then fails, or loses its connection, which a tester cannot cause by hand.'],
    steps_l=['In work order ST-V35-10-1\'s "Discount exceeds subtotal" window, click "Continue" while a Ship To change is saving and then fails.',
             'In work order ST-V35-10-2\'s "Discount exceeds subtotal" window, click "Continue" while a Ship To change waits for a connection.'],
    results=[["No invoice is created.", 'The message reads "Invoice not created. The Ship To change could not be saved."'],
             ["No invoice is created.", 'The message reads "Invoice not created. The Ship To change is waiting for a connection."']],
    auto="AUTOMATION: HOLD - a manual tester cannot make the save fail or pause at that moment; developer or automated check",
    why="Question 36 (a): both exact messages are now in the PRD. This checks them where the developer built them.", driving_line=MSG)

new("V35-11", title="With no internet, Create Invoice after a Ship To change says why", refs="SV-13631 (S5-E3)", section=CARD,
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".", hst("ST-V35-11"), shop("ST-V35-11", "3511 Water Street", "V1Y 9S7", "ST-V35-11 HST"),
           f'Have a work order for "ST-V35-11 Shop" created for this test with {ONE}, Complete and ready to invoice, whose Ship To reads "This customer" (work order ST-V35-11).'],
    steps_l=["Open work order ST-V35-11's Finance tab.", "Expand the Customer card.", "Turn off your computer's internet connection (for example, turn Wi-Fi off).", 'Pick "ST-V35-11 Yard" in the "Ship To" field.',
             'Click "Create Invoice".', "Turn the internet connection back on.", "Reload the page."],
    results=['The Finance tab shows "Create Invoice".', 'The "Ship To" field reads "This customer".', "The computer is offline.", "The Ship To change cannot save yet: it waits for the connection.",
             ["No invoice is created.", 'The message reads "Invoice not created. The Ship To change is waiting for a connection."'], "The computer is online again.",
             'Work order ST-V35-11 is not invoiced: "Create Invoice" still shows.'],
    auto="AUTOMATION: HOLD - waiting for the product owner's answer to Ship To question 40 (when the two messages show)",
    why="Question 36 (a): Chris agreed a test that turns the internet off. Held on question 40: the PRD says both that Create Invoice can't be used and that it shows this message.", driving_line=MSG)

LINE = 'whose one line is Approved and carries one part sold at $100.00, already picked, with its tech story written and nothing else left to finish (the unit has its VIN and mileage), and a contact on the work order, whose Ship To reads "This customer"'
WIZ = "If a window opens to finish the line first, fill in what it asks and finish it."

new("V35-12", title="Create Invoice on the lines bar uses the Ship To just picked", refs="SV-13631 (S5-E3 S5-R3), SV-13635 (S9-R4)", section=CARD,
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".", LOC5, REVOFF, hst("ST-V35-12"), shop("ST-V35-12", "3512 Water Street", "V1Y 9S6", "ST-V35-12 HST"),
           f'Have a work order for "ST-V35-12 Shop" created for this test {LINE} (work order ST-V35-12).', QUICK],
    steps_l=["Open work order ST-V35-12's Lines tab.", "Expand the Customer card.", "Point at the line's row.", "Tick the box that appears at the left of the row.", 'Pick "ST-V35-12 Yard" in the "Ship To" field.',
             'Straight away, click "Create Invoice" on the dark bar above the lines.', 'If "Create Invoice" could not be used, click it again once the "Ship To" field can be used.', WIZ, "Open the invoice's PDF."],
    results=["The line shows, not completed.", 'The "Ship To" field reads "This customer".', "A tick box appears at the left of the row.", 'A dark bar shows above the lines with "1 selected" and "Create Invoice".',
             'The field reads "ST-V35-12 Yard".', 'While the Ship To change is saving, "Create Invoice" on the bar can\'t be used and no invoice is created.', 'The button takes the click and the work order goes on to its invoice.',
             'One invoice is created with "ST-V35-12 Yard" and its tax "ST-V35-12 HST": tax $12.00, total $112.00.', ['The Ship To box prints "ST-V35-12 Yard" and "3512 Water Street".', "The total is $112.00."]],
    why="Approved by the QA lead on 22 Dec: the lines bar is a third way to Create Invoice, and no case covered it. Label read on the Ship To site.", driving_line=E53)

new("V35-13", title="Create invoice in the work order's menu uses the Ship To just picked", refs="SV-13631 (S5-E3 S5-R3), SV-13635 (S9-R4)", section=CARD,
    pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', " + P_INV + ".", LOC5, REVOFF, hst("ST-V35-13"), shop("ST-V35-13", "3513 Water Street", "V1Y 9S5", "ST-V35-13 HST"),
           f'Have a work order for "ST-V35-13 Shop" created for this test {LINE} (work order ST-V35-13).', QUICK],
    steps_l=["Open work order ST-V35-13.", "Expand the Customer card.", 'Pick "ST-V35-13 Yard" in the "Ship To" field.', "Straight away, open the work order's ⋮ menu (top right).", 'Straight away, click "Create invoice".',
             'If "Create invoice" could not be used, click it again from the menu once the "Ship To" field can be used.', WIZ, "Open the invoice's PDF."],
    results=["Work order ST-V35-13 opens.", 'The "Ship To" field reads "This customer".', 'The field reads "ST-V35-13 Yard".', 'The menu lists "Create invoice".',
             'While the Ship To change is saving, "Create invoice" can\'t be used and no invoice is created.', "The menu item takes the click and the work order goes on to its invoice.",
             'One invoice is created with "ST-V35-13 Yard" and its tax "ST-V35-13 HST": tax $12.00, total $112.00.', ['The Ship To box prints "ST-V35-13 Yard" and "3513 Water Street".', "The total is $112.00."]],
    why="The menu on an unfinished work order is a fourth way to Create Invoice, found while reading labels. No case covered it.", driving_line=E53)

t, s = taxcase("ST-V35-14", "V1Y 9T4", "3514 Gordon Drive")
new("V35-14", title="A Ship To tax can be deleted straight after its only part sale is deleted", refs="SV-13635 (S9-E1)", section=TAXS,
    pre_l=[SIGN + "'Customers → View', 'Part sales → Create & Edit', 'Part sales → Delete' and 'App Settings' (to reach Settings → Taxes).", t, s,
           'Have an Estimate part sale for "ST-V35-14 Shop" created for this test whose Ship To is "ST-V35-14 Yard" (part sale ST-V35-14).', 'No other work order or part sale uses "ST-V35-14 HST".'],
    steps_l=["Open Settings → Taxes.", 'Click "ST-V35-14 HST".', "Click the close X of the Edit Tax window.", "Open part sale ST-V35-14.", 'Click "Delete Part Sale" in the part sale\'s ⋮ menu.', "Confirm the delete.",
             "Straight away, open Settings → Taxes.", 'Click "ST-V35-14 HST".', 'Click "Delete".'],
    results=['"ST-V35-14 HST" is listed.', 'The "Edit Tax" window opens and its "Delete" button is greyed out: the open part sale\'s Ship To uses the tax.', "The Edit Tax window closes.", "Part sale ST-V35-14 opens.",
             "The delete confirmation shows.", "The part sale is deleted.", '"ST-V35-14 HST" is listed.',
             'The "Edit Tax" window opens and its "Delete" button can be clicked straight away (it is not greyed out): no open document uses the tax any more.', "The tax is deleted and is no longer listed."],
    why="Question 38 (a) covers every open document. Only the work order side had a case.", driving_line=E1)

new("V35-15", title="In history an older version with no customer address uses the current one", refs="SV-13631 (S5-N2 S5-N6)", section=CARD,
    pre_l=[SIGN + "'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'.",
           'Have a customer created for this test, "ST-V35-15 Shop", saved with only its name, so it has no address yet.',
           'Have an Estimate work order for "ST-V35-15 Shop" created for this test whose Ship To is a one-off address "ST-V35-15 Site" at 3515 Ellis Street, Kelowna, British Columbia V1Y 1Z5, Canada (work order ST-V35-15).',
           "After the Ship To was set, a line was added to work order ST-V35-15, so it has an earlier version made while the customer had no address."],
    steps_l=["Open work order ST-V35-15.", "Click the History tab.", "Click the row for the version made just after the Ship To was set.", "Expand the Customer card.",
             'In the customer\'s Edit Customer window, fill in the customer\'s own address: 3515 Ellis Street, Kelowna, British Columbia V1Y 1Z5, Canada.', 'Click "Save".', "In work order ST-V35-15's History tab, click that row again.", "Expand the Customer card."],
    results=["Work order ST-V35-15 opens.", "The history list shows.", "That version opens in history mode.", 'The card shows a read-only "Ship To" field reading "ST-V35-15 Site": the customer has no address yet, so it differs.',
             "The address fields hold the typed address.", "The customer is saved with that address.", "That version opens in history mode.",
             'The card shows "Bill To" but no "Ship To" field: this version holds no customer address, so the address the customer has now counts, and the Ship To is that same address.'],
    why="Question 39 (a): new sentence in S5-N2 and a build change. The existing case only covers versions that hold the address.",
    driving_line=PRD + ' S5-N2: "A saved version that does not hold the customer\'s address is compared with the customer\'s address as it is now."')
