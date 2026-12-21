# Generates W9 drafts, the design divergence register and the PO question sheet. Read and draft only.
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import cases_lib
import cases_runnable, cases_held  # noqa: F401  (they fill cases_lib.CASES)

ROOT = "/home/user/Manual-test-Cases/build/po-receiving"
SP = cases_lib.SP
DESIGN = "claude.ai artifact EGZySpWd8PyEb7DSxmiHsV, version 1797792174-b3a8 (driven 21 Dec 2026)"
PRD = "Confluence 943128585 v146, Draft v1.3, 20 Dec 2026 (PO Ammar Mughamis)"

# ---------------- PO questions ----------------
Q = {}
def q(n, about, design, prd, options, rec, why, held):
    Q[n] = dict(n=n, about=about, design=design, prd=prd, options=options, rec=rec, why=why, held=held)

q("W9-Q1", "Failure messages: words \"Try again.\" or a Try Again button",
  "About 13 failure messages in the design end with the words \"Try again.\" inside the message text, for example \"The receipt could not be saved. Your entries are kept. Try again.\", \"Couldn't save. Try again or keep editing.\", \"The PO number could not be reserved. Try again.\" and \"The PO could not be emailed. Try again.\" (the PO email message on board 9.2 also shows a \"Try Again\" button).",
  "Since v0.81 the PRD's messages stop before those words and offer a Try Again button instead, for example \"The receipt could not be saved. Your entries are kept.\" (receipt), \"Couldn't save.\" (Tasks row), \"The purchase order could not be saved. Your entries are kept.\", \"The PO number could not be reserved.\", \"The PO could not be emailed.\", \"The change could not be saved. Your entries are kept.\", \"The carrier invoice could not be saved. Your entries are kept.\", \"The correction could not be saved. Your entries are kept.\", \"The correction could not be confirmed.\", \"The correction could not be discarded.\", \"The vendor invoice could not be deleted.\" and \"QuickBooks couldn't be reached. Nothing was changed.\"",
  ["A. Follow the PRD: the message text stops before \"Try again.\" and a Try Again button retries.",
   "B. Follow the design: keep \"Try again.\" at the end of the text.",
   "C. Both: keep the words and add the button."],
  "A", "The PRD changed this on purpose in v0.81 and is newer than the design text; a button is also easier to act on than a sentence.", ["PR-D-60"])
q("W9-Q2", "Part number already used: the short message under the part number box",
  "On Tasks › Add Part with destination Inventory, and on the Inventory Add Part, the design shows \"This part number already exists.\" (no number, no location).",
  "The PRD's message for that case is \"[part number] already exists at this location.\" (Tasks Add Part, and the alternate-number check). On the Part Numbers window (board 12.5) the design and PRD already agree on \"This part number already exists.\" with the tooltip \"Already used by: [part].\"",
  ["A. Follow the PRD: \"[part number] already exists at this location.\" on Tasks and Inventory Add Part; the Part Numbers window keeps \"This part number already exists.\"",
   "B. Follow the design: \"This part number already exists.\" everywhere."],
  "A", "Naming the number and the location tells the user which part clashes and where, and the PRD keeps the two places deliberately different.", ["PR-D-61"])
q("W9-Q3", "Held vendor invoice: wording of the \"over the printed total\" reason in the Status tooltip",
  "Board 17.5 and the Vendor Invoices Status tooltip say \"Location shares above the printed total\".",
  "The PRD lists the tooltip reasons word for word, and this one is \"Over the printed total\".",
  ["A. Follow the PRD: \"Over the printed total\".", "B. Follow the design: \"Location shares above the printed total\"."],
  "A", "The PRD gives the tooltip words as an exact list, and the shorter wording matches the other reasons in that list.", ["PR-D-62"])
q("W9-Q4", "Tasks Group By chip text while Work Order is chosen",
  "The chip reads only \"Group By\" while Work Order is chosen; it reads \"Group By: Vendor\" when Vendor is chosen.",
  "The chip reads \"Group By: Work Order\" or \"Group By: Vendor\".",
  ["A. Follow the PRD: \"Group By: Work Order\" when Work Order is chosen.", "B. Follow the design: only \"Group By\" while Work Order is chosen."],
  "A", "Showing the current choice in both states tells the user how Tasks is grouped without opening the menu.", ["PR-D-63"])
q("W9-Q5", "Tasks \"unsaved changes\" window: subtitle, missing state, when it shows, title punctuation",
  "Board 1.36 shows the title \"You have unsaved changes on 2 lines\" (no full stop) with the subtitle \"Save them to update the work orders, or keep editing.\" The caption says it shows when the user leaves Tasks or switches tabs. No board draws the case where some lines are not finished.",
  "The PRD also covers choosing Receive with unsaved lines, and has a second state: \"[N] lines need finishing before they can be saved. Finish them or keep editing.\" It does not have the subtitle.",
  ["A. Follow the PRD: add the \"lines need finishing\" state, show the window also on Receive, and drop the subtitle.",
   "B. Follow the design as drawn.",
   "C. PRD states and triggers, plus the design's subtitle."],
  "C", "The PRD's extra state and trigger stop users losing edits; the subtitle is harmless help text if you want it. Please also confirm the title's full stop.", ["PR-D-64"])
q("W9-Q6", "PRD messages and labels that no board shows",
  "No board or code in the design shows these PRD texts: \"Vendor invoice information could not be loaded.\"; the tooltip \"Parts can't be added to an invoiced or paid work order or part sale.\"; the button \"Save to Saved Invoice (N)\" (continuing a saved vendor invoice); the line \"$340 of $500 already recorded\" (location shares of a printed total); and, in the order details window opened from Tasks, the line \"Phoned in at 09:00, recorded 12:14 by Dana Wells\" (the PO history shows \"Ordered with Napa: phoned in at 12:30, recorded 12:40 (Dana Wells)\" instead).",
  "The PRD has each of these texts.",
  ["A. Keep them as the PRD says; the design adds where they show.", "B. Drop some from the PRD; please say which."],
  "A", "Each covers a real state (a load failure, a blocked action, a continued receipt, a split invoice, a phoned-in order); the cases follow the PRD and only the drawing is missing.", [])
q("W9-Q7", "Bulk receive page: a vendor invoice number that was already saved",
  "Board 9.4 and caption 9.5 show the bulk receive page blocking a vendor invoice number that is already saved (\"blocked\").",
  "The PRD says the bulk receive page, like Receive Parts and Quick Receive, asks \"Add to vendor invoice [number]?\" and lets the user add the parts to the saved vendor invoice (when it can still take parts).",
  ["A. Follow the PRD: ask \"Add to vendor invoice [number]?\" on the bulk receive page too.", "B. Follow the design: block the number on the bulk receive page."],
  "A", "It keeps all receive screens consistent, so the same supplier document is handled the same way everywhere.", ["PR-D-65"])
q("W9-Q8", "Receive Parts: choosing another vendor after typing",
  "Board 5.8 shows the Vendor being changed while the typed entries stay, with no confirmation (the master prototype does show a confirmation).",
  "The PRD asks first: \"Change vendor? What you entered for [vendor] will be cleared.\" with Cancel.",
  ["A. Follow the PRD: confirm, then clear the entries.", "B. Follow board 5.8: switch with no confirmation and keep the entries."],
  "A", "Entries typed for one vendor's invoice do not belong to another vendor; the master prototype already agrees with the PRD.", ["PR-D-66"])
q("W9-Q9", "Quick Receive: the greyed-out Receive Parts tooltip wording",
  "The tooltip reads \"Still needed: Vendor from the list, Vendor Invoice #, at least one part.\" or \"Still needed: Vendor Invoice #, at least one part.\"; other design texts are \"Choose a vendor from the list.\", \"Description is required.\", \"Part number is required\", \"Quantity must be above 0.\", \"Sell price is required\", \"Cost and sell price must be numbers of 0 or more.\", \"Add at least one part.\"",
  "The PRD says the tooltip says what is still needed \"as in\" Receive Parts, which names the first thing missing in fixed words, for example \"Enter the vendor invoice number.\"",
  ["A. Follow the PRD: one message for the first thing missing, in the Receive Parts wording.", "B. Follow the design: list everything still needed in one tooltip."],
  "B", "Listing everything at once saves the user guessing in a long form; if you choose B, please give the exact words so the PRD and the cases can quote them.", ["PR-D-67"])
q("W9-Q10", "Settings › Work Orders: name of the numbering switch",
  "The master and boards 19.1 to 19.10 and 19.12 label it \"Use alternate PO numbering\"; boards 2.4 and 19.11 say \"Alternate purchase order numbering\".",
  "The PRD names it \"Alternate purchase order numbering\".",
  ["A. \"Alternate purchase order numbering\" (PRD and boards 2.4, 19.11).", "B. \"Use alternate PO numbering\" (master)."],
  "A", "It matches the PRD and the board drawn for this setting, and today's switches above it are noun phrases too.", ["PR-D-68"])
q("W9-Q11", "Tasks Drafts window: columns",
  "Columns: PO, Missing, Vendor, Created, Created By. Caption 1.1a still mentions a status column.",
  "Each row shows the PO number, what is missing, the vendor, Created By and the Created On date (in that order).",
  ["A. Follow the PRD order and words: PO, Missing, Vendor, Created By, Created On.", "B. Follow the design: PO, Missing, Vendor, Created, Created By."],
  "A", "\"Created On\" matches the Purchase Orders list; please also confirm there is no Status column (the caption is out of date).", ["PR-D-69"])
q("W9-Q12", "Letter case: section heading \"Receive parts\" and the label \"Total cost\"",
  "Receive Parts, Quick Receive and the work-order receive window head the parts table with \"Receive parts\" (small p); the master's code also has a label \"Total cost\" (small c).",
  "The PRD does not mention a section heading; every other label in this feature is in Title Case (\"Receive Parts\").",
  ["A. Keep a heading, written \"Receive Parts\".", "B. Keep it as drawn, \"Receive parts\".", "C. No heading."],
  "A", "Title Case matches the window title and the rest of ShopView's labels.", ["PR-D-70"])
q("W9-Q13", "Receive Parts: Destination and PO columns",
  "The parts table has its own Destination and PO columns (caption z25: \"Part Number, Description, Destination and PO in their own columns\").",
  "The PRD lists the columns Part Number, Description, Cost, Sell, Qty Ordered, Qty Received and Total, and says \"under each part's description, a line shows its destination and po\" and \"there is no destination column\".",
  ["A. Follow the PRD: a line under the description, no Destination or PO column.", "B. Follow the design: Destination and PO columns."],
  "B", "The design change is newer and gives the description more room; if you choose B, please update the PRD so the cases can follow it.", ["PR-D-71"])
q("W9-Q14", "Tasks Receive tab: where Status sits, and the narrow Qty column",
  "The Receive tab shows Vendor, Status, PO, PO Created. The Qty column is about 40 pixels wide at 1440 and 1536.",
  "The PRD says every Tasks tab has a PO column right after Vendor, and that every Tasks table shows all its columns.",
  ["A. Follow the PRD: PO right after Vendor; Status after PO Created.", "B. Follow the design: Status between Vendor and PO."],
  "A", "It keeps PO in the same place on every tab; please also confirm the Qty width is acceptable for 3-digit quantities.", ["PR-D-72"])
q("W9-Q15", "Receive Parts: long descriptions and the freight column",
  "From a PO, the Description box cuts \"Cab mount bushing\" to \"Cab mount bush\". With the Freight column, the boxes show only \"Hc\", \"Alt\", \"Ca\" and the headers run together.",
  "The PRD says nothing about long text on Receive Parts (on Tasks it says a long read-only description wraps and other text ends with \"...\").",
  ["A. Wrap or widen so the full description shows, also with Freight.", "B. Accept cut-off text, with the full text on hover.", "C. Keep as drawn."],
  "A", "Receiving needs the user to recognise each part; three letters are not enough.", ["PR-D-73"])
q("W9-Q16", "New PO window: parts table wider than the window",
  "The parts table (about 791 pixels) is wider than its area (about 670 pixels): Total Cost and Action are cut off, the Add button is half hidden and the table scrolls sideways, at 1440 and 1536.",
  "The PRD does not describe this window's width.",
  ["A. Fit the table in the window with no sideways scroll.", "B. Keep the sideways scroll."],
  "A", "A half-hidden Add button is easy to miss, and Tasks already promises no sideways scrolling.", ["PR-D-74"])
q("W9-Q17", "Settings › Work Orders: saving the parts switches",
  "Each parts switch saves at once and shows a line such as \"Require Ordering Parts is now off.\" / \"Require Ordering Parts is now on.\"",
  "The PRD does not describe how these switches save or confirm.",
  ["A. Keep today's way of saving the Settings page.", "B. Follow the design: save at once with the confirmation line."],
  "A", "Settings pages are kept as today in this feature; if you choose B, please give the exact words for each switch.", ["PR-D-75"])
q("W9-Q18", "The blue \"New\" pill beside new window titles",
  "A blue \"New\" pill shows beside new things, for example \"Receive Parts\". The design's notes say it marks changes, although the design system says no release badges.",
  "The PRD does not mention a \"New\" pill.",
  ["A. It is a design marker only: not built.", "B. Build it in ShopView."],
  "A", "The design's own note says it marks changes for reviewers, and the design system forbids release badges.", ["PR-D-76"])
q("W9-Q19", "Field messages the PRD does not have",
  "The design's code holds the messages \"Choose a destination.\", \"Enter a description.\", \"Enter a quantity of 1 or more.\", \"Enter the sell price as a number.\", \"Enter the cost as a number.\" (the Tasks Add Part row's fields) and \"Choose a vendor first.\"",
  "On Tasks the PRD keeps Save greyed out with the tooltip \"Still needed: [fields].\"; it has none of these messages.",
  ["A. Follow the PRD: greyed-out Save with the \"Still needed\" tooltip only.", "B. Also show these messages; please say where."],
  "A", "One way of telling the user what is missing is easier to learn, and the PRD's tooltip already does it.", ["PR-D-77"])
q("W9-Q20", "Texts in the design's code that no board shows",
  "The master prototype's code still holds texts of retired or undescribed parts: the vendor invoice total (\"Vendor invoice total typed:\", \"Enter the vendor invoice total as a number.\", \"Vendor total not entered.\", \"Totals match\", \"Vendor discount\", \"Enter the total and freight as numbers.\"), follow-ups (\"Vendor collected\", \"Vendor has not yet confirmed.\", \"No active follow-ups.\"), sort and group options (\"No grouping\", \"Most parts\", \"Fewest parts\", \"Recently modified\"), \"Receive into bin\", \"Status changed by hand\", \"Tick parts first.\"",
  "The PRD says there is no vendor invoice total to type, has no follow-up field, groups Tasks only by Work Order or Vendor and sorts by clicking a column header.",
  ["A. They are leftovers: not built.", "B. Some are wanted; please list which."],
  "A", "None of them is on a board and the PRD and the design's own notes retire the vendor invoice total.", [])
q("W9-Q21", "Stock pills: what decides green, amber or red",
  "Stock pills such as \"11 Available\" show green in some places and amber in others; \"0 Available\" is red.",
  "The PRD does not describe these pills.",
  ["A. Green above Min, amber at or below Min, red at 0.", "B. Another rule; please give it."],
  "A", "It matches how the Inventory tab decides a part is under-supplied; with a rule we can write a look check.", [])


q("W9-Q22", "Receive Parts cost notice: \"Average Cost\" or \"Avg Cost\"",
  "The note under an inventory line reads \"Updating the cost updates the part's Average Cost and its sell price from the pricing matrix.\" and, for a fixed sell price, \"Updating the cost updates the part's Average Cost.\"",
  "The PRD's notices read \"Updating the cost updates the part's Avg Cost and its sell price from the pricing matrix.\" and \"Updating the cost updates the part's Avg Cost.\"",
  ["A. Follow the PRD: \"Avg Cost\" (today's Inventory column name).", "B. Follow the design: \"Average Cost\"."],
  "A", "\"Avg Cost\" is the name the user sees on the Inventory list today, so the notice points at a column they can find.", ["PR-D-80"])
q("W9-Q23", "Tasks PO column: header tooltip says \"Blank\", the PRD says a dash",
  "The PO column header's tooltip reads \"The purchase order the part is on. Blank until the part is ordered.\" while the cells show a dash.",
  "The PRD says the PO column shows the part's PO number once it has one, and a dash before that. It has no header tooltip.",
  ["A. Keep the tooltip, worded to match the dash (\"A dash until the part is ordered.\").", "B. Keep the tooltip as drawn.", "C. No header tooltip."],
  "A", "The help text should describe what the user actually sees in the cell.", ["PR-D-81"])
q("W9-Q24", "Empty and guard messages the PRD does not word",
  "The design has its own words for empty or not-yet-possible states: \"No work orders match.\" (Tasks search), \"No parts to receive.\", \"No parts to order.\", \"Tick Auth To Order parts.\", \"Nothing left to receive on the selected purchase orders.\", \"Tick the purchase orders to receive, then choose Receive.\", \"No vendor invoices yet. Save a receipt to create one.\", \"This invoice has no delivery items yet.\", \"No vendors match.\", \"No part found for [number]\", \"The parts below were not refreshed.\", and the toast \"Added [part] to [work order], line [n]. It is in Auth To Order.\"",
  "The PRD does not give words for these states (it does for others, for example \"Added [part] to inventory.\").",
  ["A. Accept the design's words and add them to the PRD's message list.", "B. Give other words.", "C. Some of these states should not show a message; please say which."],
  "A", "The wording is clear and consistent with the PRD's style; putting it in the PRD lets the cases quote it.", ["PR-D-82"])
q("W9-Q25", "\"Which line is this part for?\" window: second sentence",
  "Boards 2.6 and 20.6 read \"S2-1057 has 3 lines. Choose the line for Hose.\"",
  "The PRD reads \"[work order] has [N] lines. Choose the line this part goes on.\"",
  ["A. Follow the PRD: \"Choose the line this part goes on.\"", "B. Follow the design: \"Choose the line for [part].\""],
  "B", "Naming the part helps when several parts are added in a row; if you choose B, please update the PRD sentence.", ["PR-D-83"])
q("W9-Q26", "Button label \"Add to This Vendor Invoice\"",
  "The master prototype's code has a button \"Add to This Vendor Invoice\" beside the part-name box (\"e.g. Oil filter\") and \"Cancel add part\"; the confirmation on boards 3.4 and 20.15 uses \"Add to Vendor Invoice\".",
  "The PRD's button is \"Add to Vendor Invoice\".",
  ["A. \"Add to Vendor Invoice\" everywhere.", "B. Keep \"Add to This Vendor Invoice\" where the design's code uses it; please say where that is."],
  "A", "One label for one action is easier to learn.", [])

# ---------------- Differences ----------------
D = []
def d(id_, kind, board, picture, design_words, prd_words, prd_code, question, held_case, note=""):
    D.append(dict(id=id_, kind=kind, board=board, picture=(SP + picture) if picture else "", design_words=design_words,
                  prd_words=prd_words, prd_code=prd_code, outcome="QUESTION", question=question, held_case=held_case,
                  prd_case="story worker for " + prd_code, note=note))

TRY = [("S1-R21", "Couldn't save.", "Couldn't save. Try again.  /  Couldn't save. Try again or keep editing."),
       ("S2-R10", "The purchase order could not be saved. Your entries are kept.", "The purchase order could not be saved. Your entries are kept. Try again."),
       ("S3-R8", "The PO number could not be reserved.", "The PO number could not be reserved. Try again."),
       ("S3-R9", "The PO could not be emailed.", "The PO could not be emailed. Try again.  (board 9.2 also: Try Again)"),
       ("S5-R10", "The change could not be saved. Your entries are kept.", "The change could not be saved. Your entries are kept. Try again."),
       ("S6-R11", "The receipt could not be saved. Your entries are kept.", "The receipt could not be saved. Your entries are kept. Try again."),
       ("S9-R13", "The correction could not be confirmed.", "The correction could not be confirmed. Try again."),
       ("S9-R13", "The correction could not be discarded.", "The correction could not be discarded. Try again."),
       ("S10-R3", "The carrier invoice could not be saved. Your entries are kept.", "The carrier invoice could not be saved. Your entries are kept. Try again."),
       ("S13-R16", "The correction could not be saved. Your entries are kept.", "The correction could not be saved. Your entries are kept. Try again."),
       ("S13-R57", "The vendor invoice could not be deleted.", "The vendor invoice could not be deleted. Try again."),
       ("S13-R64", "QuickBooks couldn't be reached. Nothing was changed.", "QuickBooks couldn't be reached. Nothing was changed. Try again.")]
for i, (code, p, w) in enumerate(TRY, 1):
    d(f"D-01.{i:02d}", "DIFFERS (message words)", "master code; 3.11; 9.2", "flow3-3-11-receive-parts-the-save-fails-toast-with-try-again-s6-r11-the.png",
      w, p + " (with a Try Again button, PRD v0.81)", code, "W9-Q1", "PR-D-60")
d("D-02", "DIFFERS (message words)", "master Tasks Add Part (Inventory); Inventory Add Part", "flow1-1-16-add-part-one-row-destination-first-inventory-pinned-at-the-t.png",
  "This part number already exists.", "[part number] already exists at this location.", "S1-R48", "W9-Q2", "PR-D-61",
  "Board 12.5 (Part Numbers) matches S14-R9's \"this part number already exists.\"; only Add Part differs.")
d("D-03", "DIFFERS (message words)", "master Add Part; 12.5 context", "flow12-12-5-conflict-the-number-already-identifies-another-part-nothing-.png",
  "This part number already exists.", "33234 already exists at this location.", "S14-N3", "W9-Q2", "PR-D-61")
d("D-04", "DIFFERS (tooltip words)", "17.5; master Status tooltip", "flow17-17-5-closed-period-correction-waits-for-confirmation-s9-r13.png",
  "Location shares above the printed total", "Over the printed total", "S13-R53", "W9-Q3", "PR-D-62")
d("D-05", "DIFFERS (chip text)", "master grpChipText; 1.1", "flow1-1-11-tasks-as-it-opens-the-requested-tab-opens-first-every-work-o.png",
  "Group By", "Group By: Work Order", "S1-R45", "W9-Q4", "PR-D-63")
d("D-06", "DESIGN-ONLY (subtitle)", "1.36", "flow1-1-36-leaving-tasks-with-unsaved-lines-you-have-unsaved-changes-on.png",
  "Save them to update the work orders, or keep editing.", "(none)", "S1-R52", "W9-Q5", "PR-D-64")
d("D-07", "PRD-ONLY (state not drawn)", "1.36 (not drawn)", "flow1-1-36-leaving-tasks-with-unsaved-lines-you-have-unsaved-changes-on.png",
  "(not drawn)", "[N] lines need finishing before they can be saved. Finish them or keep editing.", "S1-R52", "W9-Q5", "PR-D-64")
d("D-08", "DIFFERS (when it shows)", "caption 1.36", "flow1-1-36-leaving-tasks-with-unsaved-lines-you-have-unsaved-changes-on.png",
  "leaves Tasks or switches tabs", "leaving, switching tabs and choosing Receive", "S1-R52", "W9-Q5", "PR-D-64")
d("D-09", "DIFFERS (punctuation)", "1.36", "flow1-1-36-leaving-tasks-with-unsaved-lines-you-have-unsaved-changes-on.png",
  "You have unsaved changes on 2 lines", "You have unsaved changes on [N] lines. (per PRD §8 row)", "S1-R52", "W9-Q5", "PR-D-64")
d("D-10", "PRD-ONLY (message not drawn)", "(none)", "",
  "(not in any board or the master code)", "Vendor invoice information could not be loaded.", "S19-R7", "W9-Q6", None,
  "No design version can be written: the design draws nothing. The PRD case is the story worker's.")
d("D-11", "DIFFERS (behaviour)", "9.4; caption 9.5", "flow9-9-4-purchase-orders-tick-pos-2-selected-and-receive-selected-ope.png",
  "bulk receive blocks a reused vendor invoice number", "Add to vendor invoice [number]? (asks, then adds)", "S13-R4, S13-R10", "W9-Q7", "PR-D-65")
d("D-12", "DIFFERS (behaviour)", "5.8", "flow5-5-8-receive-parts-vendor-is-editable.png",
  "changing Vendor keeps entries, no confirmation", "Change vendor? What you entered for [vendor] will be cleared.", "S6-R25", "W9-Q8", "PR-D-66",
  "The master prototype does show the confirmation; only board 5.8 differs.")
d("D-13", "DIFFERS (tooltip words)", "20.2, 20.11; master code", "flow20-20-11-quick-receive-invoice-number-still-empty-so-receive-parts-st.png",
  "Still needed: Vendor from the list, Vendor Invoice #, at least one part. / Still needed: Vendor Invoice #, at least one part. / Choose a vendor from the list. / Description is required. (+ Part number is required, Quantity must be above 0., Sell price is required, Cost and sell price must be numbers of 0 or more., Add at least one part., Choose a destination from the list.)",
  "its tooltip says what is still needed, as in S6-R38 (first missing item, fixed words)", "S6-R46, S6-R38", "W9-Q9", "PR-D-67")
d("D-14", "DIFFERS (label)", "master, 19.1-19.10, 19.12 (2.4 and 19.11 match the PRD)", "flow19-19-12-alternate-numbering-turned-on-the-confirmation-line.png",
  "Use alternate PO numbering", "Alternate purchase order numbering", "S3-R12", "W9-Q10", "PR-D-68")
d("D-15", "DIFFERS (columns)", "1.1a, 2.8, master", "flow2-2-8-drafts-each-po-that-is-still-missing-something.png",
  "PO · Missing · Vendor · Created · Created By (caption 1.1a also mentions a status column)", "po number, what is missing, vendor, created by, created on", "S3-R15", "W9-Q11", "PR-D-69")
d("D-16", "DESIGN-ONLY (heading, letter case)", "3.1, 20.11-20.15, master", "flow3-3-1-receive-from-tasks-no-purchase-order-details-card-each-line-.png",
  "Receive parts", "(no heading; window title \"Receive Parts\")", "S6-R25", "W9-Q12", "PR-D-70")
d("D-17", "DIFFERS (columns)", "3.1, 3.6, master (caption z25)", "flow3-3-1-receive-from-tasks-no-purchase-order-details-card-each-line-.png",
  "Part Number · Description · Destination · PO · Cost · Sell · Qty Ordered · Qty Received · Total", "part number, description, cost, sell, qty ordered, qty received and total; destination and po on a line under the description; there is no destination column", "S6-R26", "W9-Q13", "PR-D-71",
  "Found by W9 in the visual inventory column sets; not in DESIGN-VS-PRD.md.")
d("D-18", "DIFFERS (column order)", "master Tasks Receive tab; 1.32", "visual/main-tasks-receive-1440.png",
  "Vendor · Status · PO · PO Created", "every tasks tab has a po column right after vendor", "S1-R47", "W9-Q14", "PR-D-72",
  "Found by W9 in the visual inventory column sets; not in DESIGN-VS-PRD.md.")
d("D-19", "LOOK (narrow column)", "master Tasks Receive tab", "visual/main-tasks-receive-1440.png",
  "Qty column 40 px wide at 1440 and 1536 (measured; no overlap seen in the picture)", "every tasks table ... shows all its columns", "S1-R38", "W9-Q14", "PR-D-72")
d("D-20", "LOOK (cut-off text)", "master Receive Parts from a PO; 4.2", "visual/main-receive-modal-from-po-1440.png",
  "\"Cab mount bushing\" shows as \"Cab mount bush\"; with Freight the boxes show \"Hc\", \"Alt\", \"Ca\" and headers run together", "(silent for Receive Parts)", "S6-R26, S10-R6", "W9-Q15", "PR-D-73")
d("D-21", "LOOK (table wider than window)", "master New PO; 2.1", "visual/main-new-po-1440.png",
  "parts table 791 px in a 670 px area; Total Cost and Action cut off; Add half hidden; sideways scroll", "(silent)", "S3-R14", "W9-Q16", "PR-D-74")
d("D-22", "DESIGN-ONLY (behaviour)", "19.2, 19.6, 19.12", "flow19-19-2-require-ordering-parts-turned-off-the-confirmation-line.png",
  "Require Ordering Parts is now off. / Require Ordering Parts is now on. (switch saves at once)", "(silent)", "S3-R12", "W9-Q17", "PR-D-75")
d("D-23", "DESIGN-ONLY (pill; design-library sentence)", "every new screen; canvas note 12", "flow3-3-1-receive-from-tasks-no-purchase-order-details-card-each-line-.png",
  "blue New pill beside titles; note: \"the DS skill says no release badges\"", "(silent)", "S6-R25", "W9-Q18", "PR-D-76")
d("D-24", "DESIGN-ONLY (field messages)", "master code (Add Part row)", "flow1-1-16-add-part-one-row-destination-first-inventory-pinned-at-the-t.png",
  "Choose a destination. / Enter a description. / Enter a quantity of 1 or more. / Enter the sell price as a number. / Enter the cost as a number. / Choose a vendor first.",
  "Save disabled with the tooltip \"Still needed: [fields].\"", "S1-R21, S1-R48", "W9-Q19", "PR-D-77")
d("D-25", "DESIGN-ONLY (leftover code texts)", "master code only, no board picture", "",
  "vendor invoice total texts, follow-up texts, sort/group options No grouping / Most parts / Fewest parts / Recently modified, Receive into bin, Status changed by hand, Tick parts first.",
  "no vendor invoice total field; no follow-up field; Group By Work Order / Vendor; sort by column header", "S6-R19, S1-R45, S1-R10", "W9-Q20", None,
  "Not drawn on any board picture, so no design version can be written; cases follow the PRD.")
d("D-26", "LOOK (pill colours with no rule)", "1.17 suggestions, Quick Receive part search", "flow1-1-17-add-part-typing-a-part-number-suggests-part-library-matches.png",
  "\"N Available\" pills green or amber; \"0 Available\" red", "(silent)", "S1-R48", "W9-Q21", None,
  "The design shows the same count in green and amber, so no design version can be written until the rule is given.")

d("D-27", "DIFFERS (notice words)", "17.10; master Receive Parts", "flow17-17-10-receive-cost-notices-and-the-po-line-takes-the-received-cost.png",
  "Updating the cost updates the part's Average Cost and its sell price from the pricing matrix. / Updating the cost updates the part's Average Cost.",
  "Updating the cost updates the part's Avg Cost and its sell price from the pricing matrix. / Updating the cost updates the part's Avg Cost.", "S9-R32", "W9-Q22", "PR-D-80",
  "Found by W9 in the row-by-row review; not in DESIGN-VS-PRD.md.")
d("D-28", "DIFFERS (tooltip words)", "1.1 (PO header tooltip)", "visual/main-tasks-requested-1440.png",
  "The purchase order the part is on. Blank until the part is ordered.", "shows the part's po number once it has one, and a dash before that", "S1-R47", "W9-Q23", "PR-D-81",
  "Found by W9 in the row-by-row review.")
d("D-29", "DESIGN-ONLY (empty and guard messages)", "master code; 1.10", "visual/main-tasks-auth-to-order-1440.png",
  "No work orders match. / No parts to receive. / No parts to order. / Tick Auth To Order parts. / Nothing left to receive on the selected purchase orders. / Tick the purchase orders to receive, then choose Receive. / No vendor invoices yet. Save a receipt to create one. / This invoice has no delivery items yet. / No vendors match. / No part found for / The parts below were not refreshed. / Added [part] to [work order], line [n]. It is in Auth To Order.",
  "(no words given)", "S1-R38, S1-R48, S6-R25", "W9-Q24", "PR-D-82")
d("D-30", "DIFFERS (dialog words)", "2.6, 20.6; master", "flow2-2-6-save-close-with-a-work-order-destination-which-line-is-this-.png",
  "[work order] has [N] lines. Choose the line for [part].", "[work order] has [N] lines. Choose the line this part goes on.", "S1-R48, S3-R27", "W9-Q25", "PR-D-83",
  "Found by W9 in the row-by-row review; not in DESIGN-VS-PRD.md.")
d("D-31", "DIFFERS (button label)", "master code only", "",
  "Add to This Vendor Invoice", "Add to Vendor Invoice", "S13-R10, S13-R4", "W9-Q26", None,
  "Not drawn on a board picture W9 could tie it to, so no design version can be written.")
d("D-16b", "DESIGN-ONLY (letter case)", "master code (line 3106)", "",
  "Total cost", "(Title Case labels: \"Total Cost\")", "S6-R25", "W9-Q12", "PR-D-70")

d("D-32", "PRD-ONLY (tooltip not drawn)", "(none)", "", "(not drawn)", "Parts can't be added to an invoiced or paid work order or part sale.", "S2-R29", "W9-Q6", None, "No design version can be written: nothing drawn.")
d("D-33", "PRD-ONLY (button state not drawn)", "(none)", "", "(not drawn)", "Save to Saved Invoice (N)", "S6-R38", "W9-Q6", None, "No design version can be written: nothing drawn.")
d("D-34", "PRD-ONLY (line not drawn)", "(none)", "", "(not drawn)", "$340 of $500 already recorded", "S13-R39", "W9-Q6", None, "No design version can be written: nothing drawn.")
d("D-35", "PRD-ONLY (line not drawn)", "9.10 history shows a different line", "flow9-9-10-add-part-on-an-empty-placed-po-destination-is-chosen-first-n.png", "Ordered with Napa: phoned in at 12:30, recorded 12:40 (Dana Wells) (PO history, not the modal)", "Phoned in at 09:00, recorded 12:14 by Dana Wells (order details modal)", "S4-R17", "W9-Q6", None, "The modal line is not drawn; the history line is a different place.")

def main():
    cases = cases_lib.CASES
    keys = [c["key"] for c in cases]
    assert len(keys) == len(set(keys))
    os.makedirs(f"{ROOT}/drafts", exist_ok=True)
    json.dump({"worker": "W9", "project": "PO and Receiving", "made": "2026-12-21", "design": DESIGN, "prd": PRD,
               "note": "Design — how it looks. Runnable look cases PR-D-01..PR-D-59, PR-D-78, PR-D-79; held design versions PR-D-60..PR-D-77, PR-D-80..PR-D-83 (one per register difference, Rule 130).",
               "cases": cases}, open(f"{ROOT}/drafts/DRAFTS-W9-2026-12-21.json", "w"), indent=1, ensure_ascii=False)
    reg = {"project": "PO and Receiving (Fast, Flexible Purchase Orders and Receiving), epic SV-13714",
           "design": DESIGN, "prd": PRD, "made": "2026-12-21 by W9 (design worker)",
           "how": "Both directions (Rule 130): design → PRD from TEXT-INVENTORY-CLASSIFIED.json and the visual inventory; PRD → design from work/spec-to-design-check.json and work/design-vs-prd-final.json (24 DIFFERS, 3 PRD-ONLY rows), plus each dialog, menu and column set checked by hand. Every difference is closed by a PO question on this feature's claude.ai question page and has a held design-version case where the design draws something to hold.",
           "unsent_questions": len(Q), "unsent_note": "Drafted in build/po-receiving/drafts/PO-QUESTIONS-W9.md; not yet on the claude.ai question page (W9 drafts only). They count as UNSENT until the coordinator publishes them.",
           "differences": D,
           "settled": [
               {"what": "219 PRD messages and labels match the design word for word (work/design-vs-prd-final.json, v = MATCH)", "outcome": "MATCH"},
               {"what": "Part Numbers window (12.5): \"This part number already exists.\" with tooltip \"Already used by: [part].\"", "prd_code": "S14-R9", "outcome": "MATCH"},
               {"what": "PO detail columns Part Number, Description, Destination, Ordered, Received, Cancelled, Outstanding, State", "prd_code": "S2-R32", "outcome": "MATCH"},
               {"what": "Requested and Inventory tab columns", "prd_code": "S1-R30, S2-R27", "outcome": "MATCH"},
               {"what": "Run-time messages drawn when driven, every literal part in the design's code (spec-to-design-check SHOWN-WHEN-DRIVEN): Still needed: [fields]. / Still needed on [N] parts: [fields]. / Assignee: [first choice] / [N] remaining / [Part] was ordered by [name] at [time]. Untick it to continue. / Enter an order quantity for [part]. / Cancel the [N] [part] not yet received? / The job still needs these [N] / Purchase Order [number] / POs on invoice [number] have different invoice dates. Make them match. / Moves to [vendor] when received. / Vendor invoice [number] from [vendor] can't take more parts. Correct the number. / More than ordered: ... / Freight not added to [job]: it's invoiced. / Correction [number] saved. / Vendor Invoice [invoice number] saved. / Delete vendor invoice [number]? / Add to vendor invoice [number]? / Vendor invoice [number] from [vendor] already exists. These parts will be added to it. / Already used by: [part].", "outcome": "MATCH (run-time)", "note": "Except the which-line sentence (register D-30) and the unsaved-changes title's full stop (D-09)."},
               {"what": "Example values the design draws with other numbers: Overdue 20 days (drawn as Overdue 10 days), , +[N] (drawn as Assignee: Unassigned, +1), Ordered 4 parts on PO S2-1042 (Napa). (drawn with three POs), Drafts (6) (drawn as Drafts (10)), Receive Parts (N) (drawn as Receive Parts (3)), The job still needs this 1 / these 4 (drawn as these 3)", "outcome": "MATCH (same pattern; example value differs)"},
               {"what": "12 parts selected, 8 in collapsed groups", "prd_code": "S2-R25", "outcome": "DESIGN-SILENT", "note": "The bar is drawn as \"4 selected\" with no collapsed group; the code holds \"in collapsed groups\". Case PR-D-23 checks the PRD's count."},
               {"what": "Purchase Order Log columns Event, User, PO, Details, Date, Time; Vendor Invoice History Who, Event, Date, Time", "prd_code": "S15-R23, S15-R19", "outcome": "MATCH"}],
           "not_shown": [
               {"what": "Dark theme", "outcome": "DESIGN-SILENT: no dark board drawn; ShopView has no dark theme in this feature's screens."},
               {"what": "Phone and tablet widths", "outcome": "DESIGN-SILENT: only desktop boards; the PRD does not ask for phone layouts in this release."},
               {"what": "Load failures such as \"Parts could not be loaded.\"", "prd_code": "S1-R8", "outcome": "In the master code only (not rendered at first load); PRD words match; story cases cover it."},
               {"what": "Vendor invoice information could not be loaded.", "prd_code": "S19-R7", "outcome": "PRD-ONLY: register D-10, question W9-Q6."},
               {"what": "[N] lines need finishing before they can be saved.", "prd_code": "S1-R52", "outcome": "PRD-ONLY: register D-07, question W9-Q5."}],
           "question_sheet": "claude.ai question page for PO and Receiving (build/po-question-page/), chosen at intake; W9 questions drafted in build/po-receiving/drafts/PO-QUESTIONS-W9.md, NOT SENT.",
           "questions": {k: {"about": v["about"], "recommendation": v["rec"], "held_cases": v["held"]} for k, v in Q.items()},
           "design_versions_checked": ["1797792174-b3a8"],
           "updated": "2026-12-21"}
    json.dump(reg, open(f"{ROOT}/DESIGN-DIVERGENCE-REGISTER.json", "w"), indent=1, ensure_ascii=False)
    # question sheet
    L = ["# PO and Receiving — design questions for Ammar Mughamis (W9 draft, 21 Dec 2026)", "",
         "Feature squad: **PO and Receiving** (Fast, Flexible Purchase Orders and Receiving, epic SV-13714).",
         f"Compared: the design ({DESIGN}) with the PRD ({PRD}).", "",
         "Each question says what the design shows, what the PRD says, the choices, and our recommendation (first). Nothing here says either side is wrong; we only need one answer so the test cases can follow it. Until you answer, a \"design version\" test case for each question is held.", "",
         "**Status: DRAFT — not sent.** To be added to this feature's claude.ai question page by the coordinator.", ""]
    for k, v in Q.items():
        L += [f"## {k} — {v['about']}", "", f"**The design shows:** {v['design']}", "", f"**The PRD says:** {v['prd']}", "", "**Choices:**", ""]
        L += [f"- {o}" + (" ← recommended" if o.startswith(v['rec'] + ".") else "") for o in sorted(v["options"], key=lambda o: not o.startswith(v["rec"] + "."))]
        L += ["", f"**Our recommendation: {v['rec']}.** {v['why']}", "",
              f"**Test cases waiting on this answer:** {', '.join(v['held']) if v['held'] else 'none held (cases follow the PRD; the answer only adds or removes checks)'}", ""]
    open(f"{ROOT}/drafts/PO-QUESTIONS-W9.md", "w").write("\n".join(L))
    print("cases", len(cases), "held", sum(c["held"] for c in cases), "questions", len(Q), "differences", len(D))

if __name__ == "__main__":
    main()
