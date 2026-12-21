# W9 held "design version" cases: one per design-vs-PRD difference (Rule 130). Each follows the DESIGN where it differs
# from the PRD and stays held until the PO answers its W9 question; then it is released or removed.
from cases_lib import *
V = "visual/"
NET_OFF = "Turn off the computer's network connection (unplug the cable or switch off Wi-Fi)."

k = "PR-D-60"
C(k, "Design: A failed receipt save ends its message with Try again.", ["S6-R11", "S1-R21", "S2-R10", "S3-R8", "S3-R9", "S5-R10", "S9-R13", "S10-R3", "S13-R16", "S13-R57", "S13-R64"],
  ["flow3-3-11-receive-parts-the-save-fails-toast-with-try-again-s6-r11-the.png", "flow9-9-2-po-detail-part-lines-history-is-a-panel-under-the-lines-9-3-.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, state="ordered with \"Order\" on Tasks today and not yet received")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.', f'Click the arrow on the group row "{k} WO".', f'Click "Receive" on the row "{k} Hose".',
   f'Type "{k}-INV" in "Vendor Invoice #".', NET_OFF, 'Click "Receive Parts (1)".'],
  [["The \"Requested\" tab is selected."], ["The \"Receive\" tab is selected."], [f"\"{k} Hose\" shows."], ["The \"Receive Parts\" window opens."],
   ["\"Receive Parts (1)\" turns strong blue."], ["The network is off."],
   ["A message reads \"The receipt could not be saved. Your entries are kept. Try again.\", with the words \"Try again.\" at the end of the text.",
    "The window stays open with the invoice number still typed, as in the attached design picture \"flow3-3-11-receive-parts-the-save-fails-toast-with-try-again-s6-r11-the.png\"."]],
  held="W9-Q1")

k = "PR-D-61"
C(k, "Design: A used part number shows This part number already exists.", ["S1-R48", "S14-N3"],
  ["flow1-1-16-add-part-one-row-destination-first-inventory-pinned-at-the-t.png", "flow12-12-5-conflict-the-number-already-identifies-another-part-nothing-.png"],
  [ROLE, LOC, SCREEN, f'Have an inventory part created for this test, "{k} Oil filter", with part number {k}-OF1.'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click "Add Part".', 'Choose "Inventory" in the destination box.', f'Type "{k}-OF1" in "Part number".', 'Click outside the part number box.'],
  [["The \"Requested\" tab is selected."], ["A new Add Part row opens."], ["The destination shows \"Inventory\"."], [f"\"{k}-OF1\" shows in the box."],
   ["Under the part number box, the short text \"This part number already exists.\" shows, without the part number and without the words \"at this location\"."]],
  held="W9-Q2")

k = "PR-D-62"
C(k, "Design: Status tooltip names Location shares above the printed total", ["S13-R53", "S13-R39"],
  ["flow17-17-5-closed-period-correction-waits-for-confirmation-s9-r13.png"],
  ['Sign in as a user who works at two locations and whose role has "Vendor and order management › Create & Edit" and "See Financial Data" at both.', SCREEN, vendor(k),
   f'Have a vendor invoice "{k}-INV" for "{k} Vendor" with a printed total of $100.00, received at the first location for $70.00 and at the second location for $40.00 (shares $70.00 + $40.00 = $110.00, above $100.00), so it is held.'],
  ['Open "Parts" → "Vendor Invoices" from the left menu.', f'Point at the Status of the row "{k}-INV".'],
  [[f"\"{k}-INV\" shows its status pill and the \"Needs Export Review\" badge."],
   ["The tooltip lists the reason as \"Location shares above the printed total\"."]],
  held="W9-Q3")

k = "PR-D-63"
C(k, "Design: The Group By chip reads only Group By while Work Order is chosen", ["S1-R45"],
  [V + "main-tasks-requested-1440.png", "flow1-1-11-tasks-as-it-opens-the-requested-tab-opens-first-every-work-o.png"],
  [ROLE, LOC, SCREEN],
  ['Open "Parts" → "Tasks" from the left menu.'],
  [["Parts are grouped by work order and the chip reads \"Group By\", in grey text on white, without the words \": Work Order\"."]],
  held="W9-Q4")

k = "PR-D-64"
C(k, "Design: Leaving Tasks with unsaved lines shows the designed warning", ["S1-R52"],
  ["flow1-1-36-leaving-tasks-with-unsaved-lines-you-have-unsaved-changes-on.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k),
   f'Have a work order created for this test, "{k} WO", with one approved job line holding two parts from "{k} Vendor", "{k} Hose" and "{k} Belt" (each quantity 1, cost $10.00, sell price $25.00), not yet ordered.'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', f'Click the arrow on the group row "{k} WO".',
   f'Change the "Cost" of "{k} Hose" to 12.00.', f'Change the "Cost" of "{k} Belt" to 6.00.', 'Click the "Receive" tab.'],
  [["The \"Requested\" tab is selected."], ["The \"Auth To Order\" tab is selected."], [f"\"{k} Hose\" and \"{k} Belt\" show."],
   ["An amber \"Unsaved\" label shows on the hose row."], ["An amber \"Unsaved\" label shows on the belt row."],
   ["A window opens titled \"You have unsaved changes on 2 lines\", with no full stop at the end.",
    "Under the title it reads \"Save them to update the work orders, or keep editing.\"",
    "It has the buttons \"Keep Editing\" and \"Save Changes\", as in the attached design picture \"flow1-1-36-leaving-tasks-with-unsaved-lines-you-have-unsaved-changes-on.png\"."]],
  held="W9-Q5")

k = "PR-D-65"
C(k, "Design: The bulk receive page blocks a vendor invoice number used before", ["S13-R4", "S13-R10"],
  ["flow9-9-4-purchase-orders-tick-pos-2-selected-and-receive-selected-ope.png", "flow9-9-5-bulk-receive-page-as-updated-this-year-sv-14242-vendor-cards.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test for "{k} Vendor" with one part "{k} Hose" (quantity 1, cost $10.00), ordered and received today on vendor invoice "{k}-INV", not paid.',
   f'Have a second purchase order created for this test for "{k} Vendor" with one part "{k} Belt" (quantity 1, cost $5.00), ordered and not yet received.'],
  ['Open "Parts" → "Purchase Orders" from the left menu.', 'Tick the second purchase order.', 'Click "Receive Selected".', f'Type "{k}-INV" as the vendor invoice number on the "{k} Vendor" card.', 'Click "Receive Selected" at the bottom of the page.'],
  [["The second purchase order is listed."], ["The bar shows 1 selected."], ["The bulk receive page opens with a card for \"" + k + " Vendor\"."], [f"\"{k}-INV\" shows on the card."],
   ["Nothing is saved for that card and the page says the vendor invoice number is already used; no question \"Add to vendor invoice\" appears."]],
  held="W9-Q7")

k = "PR-D-66"
C(k, "Design: Choosing another vendor on Receive Parts keeps what was typed", ["S6-R25"],
  ["flow5-5-8-receive-parts-vendor-is-editable.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k, "Vendor A"), vendor(k, "Vendor B"),
   f'Have a work order created for this test, "{k} WO", with one approved job line holding "{k} Hose" from "{k} Vendor A" and "{k} Belt" from "{k} Vendor B" (each quantity 1, cost $10.00, sell price $25.00), both ordered with "Order" on Tasks today and not yet received.'],
  ['Open "Parts" → "Purchase Orders" from the left menu.', f'Click "Receive" on the row of "{k} WO".', f'Type "{k}-INV" in "Vendor Invoice #".', f'Choose "{k} Vendor B" in "Vendor".'],
  [["The purchase order of \"" + k + " WO\" is listed."], ["The receive window opens for \"" + k + " Vendor A\"."], [f"\"{k}-INV\" shows."],
   [f"The window switches to the parts of \"{k} Vendor B\" with no confirmation box, and \"{k}-INV\" is still in \"Vendor Invoice #\"."]],
  held="W9-Q8")

k = "PR-D-67"
C(k, "Design: Quick Receive's greyed-out button names what is missing", ["S6-R46", "S6-R38"],
  ["flow20-20-11-quick-receive-invoice-number-still-empty-so-receive-parts-st.png", "flow20-20-2-quick-receive-opens-empty-vendor-invoice-number-and-date-the.png"],
  [ROLE, LOC, SCREEN, vendor(k)],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click "Quick Receive".', 'Point at "Receive Parts".', f'Choose "{k} Vendor" in "Vendor".', 'Point at "Receive Parts".'],
  [["The \"Requested\" tab is selected."], ["The Quick Receive window opens empty."],
   ["The tooltip reads \"Still needed: Vendor from the list, Vendor Invoice #, at least one part.\""], [f"\"{k} Vendor\" shows."],
   ["The tooltip reads \"Still needed: Vendor Invoice #, at least one part.\""]],
  held="W9-Q9")

k = "PR-D-68"
C(k, "Design: The numbering switch is labelled Use alternate PO numbering", ["S3-R12"],
  ["flow19-19-12-alternate-numbering-turned-on-the-confirmation-line.png", "flow19-19-1-settings-work-orders-require-ordering-parts-is-on.png"],
  ['Sign in as a user whose role has "Settings › App Settings".', LOC, SCREEN],
  ['Open "Settings" → "Work Orders".'],
  [["The fourth parts switch is labelled \"Use alternate PO numbering\"."]],
  held="W9-Q10")

k = "PR-D-69"
C(k, "Design: The Drafts window shows PO, Missing, Vendor, Created, Created By", ["S3-R15"],
  [V + "main-tasks-drafts-1440.png", "flow2-2-8-drafts-each-po-that-is-still-missing-something.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test with "New PO" for "{k} Vendor" and saved with "Save & Close" with no part on it, so it is a draft.'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click "Drafts".'],
  [["The \"Drafts\" button shows."],
   ["The columns read, left to right: \"PO\", \"Missing\", \"Vendor\", \"Created\", \"Created By\".",
    "There is no column labelled \"Created On\" and no \"Status\" column."]],
  held="W9-Q11")

k = "PR-D-70"
C(k, "Design: The receive windows head their part list Receive parts", ["S6-R25", "S6-R42"],
  ["flow3-3-1-receive-from-tasks-no-purchase-order-details-card-each-line-.png", "flow20-20-11-quick-receive-invoice-number-still-empty-so-receive-parts-st.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, state="ordered with \"Order\" on Tasks today and not yet received")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.', f'Click the arrow on the group row "{k} WO".', f'Click "Receive" on the row "{k} Hose".'],
  [["The \"Requested\" tab is selected."], ["The \"Receive\" tab is selected."], [f"\"{k} Hose\" shows."],
   ["Above the parts table, a section heading reads \"Receive parts\", with a small \"p\"."]],
  held="W9-Q12")

k = "PR-D-71"
C(k, "Design: Receive Parts has Destination and PO columns", ["S6-R26"],
  ["flow3-3-1-receive-from-tasks-no-purchase-order-details-card-each-line-.png", V + "main-receive-modal-from-po-1440.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, state="ordered with \"Order\" on Tasks today and not yet received")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.', f'Click the arrow on the group row "{k} WO".', f'Click "Receive" on the row "{k} Hose".'],
  [["The \"Requested\" tab is selected."], ["The \"Receive\" tab is selected."], [f"\"{k} Hose\" shows."],
   ["The columns read \"Part Number\", \"Description\", \"Destination\", \"PO\", \"Cost\", \"Sell\", \"Qty Ordered\", \"Qty Received\", \"Total\".",
    "The work order number shows in its own \"Destination\" column and again in the \"PO\" column, not as a line under the description."]],
  held="W9-Q13")

k = "PR-D-72"
C(k, "Design: The Receive tab puts Status between Vendor and PO", ["S1-R47", "S1-R39", "S1-R38"],
  [V + "main-tasks-receive-1440.png", V + "main-tasks-receive-1536.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, state="ordered with \"Order\" on Tasks today and not yet received")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.', f'Click the arrow on the group row "{k} WO".'],
  [["The \"Requested\" tab is selected."], ["The \"Receive\" tab is selected."],
   ["The headers read \"Work Order\", \"Part Number\", \"Description\", \"Qty\", \"Vendor\", \"Status\", \"PO\", \"PO Created\", \"Cost\", \"Sell Price\".",
    "\"Status\" sits between \"Vendor\" and \"PO\".",
    "The \"Qty\" column is the narrowest column, about the width of two digits, as in the attached design picture \"main-tasks-receive-1440.png\"."]],
  held="W9-Q14")

k = "PR-D-73"
C(k, "Design: Receive Parts cuts off long descriptions inside their box", ["S6-R26", "S10-R6"],
  [V + "main-receive-modal-from-po-1440.png", "flow4-4-2-freight-added-with-split-evenly-the-freight-column-and-freig.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test for "{k} Vendor" with one part "{k} Cab mount bushing" (part number {k}-CMB, quantity 2, cost $18.00), ordered and not yet received.'],
  ['Open "Parts" → "Purchase Orders" from the left menu.', 'Click "Receive" on the row of the order for "' + k + ' Vendor".', 'Click "+ Add Freight".', 'Type 20.00 as the freight amount with "Split evenly".'],
  [["The purchase order is listed."],
   ["The description box shows the start of the description and cuts the rest off at the box edge, as \"Cab mount bush\" is cut in the attached design picture \"main-receive-modal-from-po-1440.png\"."],
   ["The freight box opens."],
   ["A \"Freight\" column is added and the part number and description boxes narrow so that only their first letters show."]],
  held="W9-Q15")

k = "PR-D-74"
C(k, "Design: The New PO parts table is wider than its window", ["S3-R14", "S2-R4"],
  [V + "main-new-po-1440.png", V + "main-new-po-1536.png", V + "Flow2-1-1440.png"],
  [ROLE, LOC, SCREEN],
  ['Open "Parts" → "Purchase Orders" from the left menu.', 'Click "New PO".', 'Widen the browser window to 1536 pixels.'],
  [["The Purchase Orders list shows."],
   ["The parts table is wider than its area: \"Total Cost\" and \"Action\" are cut off at the right, the \"Add\" button is half hidden and the table scrolls sideways."],
   ["The same columns are still cut off and the table still scrolls sideways, as in the attached design picture \"main-new-po-1536.png\"."]],
  held="W9-Q16")

k = "PR-D-75"
C(k, "Design: Turning a parts switch shows a confirmation line", ["S3-R12", "S1-R15"],
  ["flow19-19-2-require-ordering-parts-turned-off-the-confirmation-line.png", "flow19-19-12-alternate-numbering-turned-on-the-confirmation-line.png"],
  ['Sign in as a user whose role has "Settings › App Settings".', LOC, SCREEN, ORDER_ON],
  ['Open "Settings" → "Work Orders".', 'Turn off "Require Ordering Parts".', 'Turn on "Require Ordering Parts".'],
  [["\"Require Ordering Parts\" is on."],
   ["The switch saves at once, with no Save button, and a line reads \"Require Ordering Parts is now off.\""],
   ["A line reads \"Require Ordering Parts is now on.\""]],
  held="W9-Q17")

k = "PR-D-76"
C(k, "Design: A blue New pill shows beside the new window titles", ["S6-R25", "S6-R42"],
  ["flow3-3-1-receive-from-tasks-no-purchase-order-details-card-each-line-.png", V + "main-receive-modal-from-po-1440.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, state="ordered with \"Order\" on Tasks today and not yet received")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.', f'Click the arrow on the group row "{k} WO".', f'Click "Receive" on the row "{k} Hose".'],
  [["The \"Requested\" tab is selected."], ["The \"Receive\" tab is selected."], [f"\"{k} Hose\" shows."],
   ["A small blue pill with white text \"New\" sits right of the title \"Receive Parts\"."]],
  held="W9-Q18")

k = "PR-D-77"
C(k, "Design: The Tasks Add Part row shows a message for an empty field", ["S1-R48", "S1-R21"],
  ["flow1-1-16-add-part-one-row-destination-first-inventory-pinned-at-the-t.png", "flow1-1-29-destination-starts-as-inventory-save-adds-a-stock-part-with-.png"],
  [ROLE, LOC, SCREEN],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click "Add Part".', 'Type "' + k + '-HOS" in "Part number".', 'Click "Save" on the new row.'],
  [["The \"Requested\" tab is selected."], ["A new Add Part row opens with \"Inventory\" as the destination."], [f"\"{k}-HOS\" shows."],
   ["The row is not saved and the message \"Enter a description.\" shows for the empty description."]],
  held="W9-Q19")

k = "PR-D-80"
C(k, "Design: The cost notice on an inventory line names the Average Cost", ["S9-R32"],
  ["flow17-17-10-receive-cost-notices-and-the-po-line-takes-the-received-cost.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have an inventory part created for this test, "{k} Oil filter", with vendor "{k} Vendor".',
   f'Have a purchase order created for this test for "{k} Vendor" with "{k} Oil filter" (quantity 10, cost $8.50) for inventory, ordered and not yet received.'],
  ['Open "Parts" → "Purchase Orders" from the left menu.', 'Click "Receive" on the row of the order for "' + k + ' Vendor".', f'Change the "Cost" of "{k} Oil filter" from 8.50 to 9.00.'],
  [["The purchase order is listed."], ["The receive window opens."],
   ["A note row under the line reads \"Updating the cost updates the part's Average Cost and its sell price from the pricing matrix.\", with the words \"Average Cost\" spelled out."]],
  held="W9-Q22")

k = "PR-D-81"
C(k, "Design: The PO column header tooltip says the cell is blank until ordered", ["S1-R47"],
  [V + "main-tasks-requested-1440.png"],
  [ROLE, LOC, SCREEN],
  ['Open "Parts" → "Tasks" from the left menu.', 'Point at the "PO" column header.'],
  [["The \"Requested\" tab is selected."],
   ["A tooltip reads \"The purchase order the part is on. Blank until the part is ordered.\""]],
  held="W9-Q23")

k = "PR-D-82"
C(k, "Design: A Tasks search with no match says No work orders match.", ["S1-R38"],
  [V + "main-tasks-auth-to-order-1440.png"],
  [ROLE, LOC, SCREEN],
  ['Open "Parts" → "Tasks" from the left menu.', f'Type "{k} nothing matches this" in "Search".'],
  [["The \"Requested\" tab is selected."],
   ["The table shows the line \"No work orders match.\" in place of the groups."]],
  held="W9-Q24")

k = "PR-D-83"
C(k, "Design: The which-line window says Choose the line for and the part name", ["S1-R48", "S3-R27"],
  ["flow2-2-6-save-close-with-a-work-order-destination-which-line-is-this-.png", "flow20-20-6-receive-parts-on-a-work-order-part-which-line-is-this-part-f.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a work order created for this test, "{k} WO", with three approved job lines: "{k} Line 1", "{k} Line 2" and "{k} Line 3".'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click "Add Part".', f'Choose "{k} WO" in the destination box.', 'Type "' + k + ' Hose" in "Description".', 'Type 1 in "Qty".', 'Type 25.00 in "Sell price".', 'Click "Save" on the new row.'],
  [["The \"Requested\" tab is selected."], ["A new Add Part row opens."], [f"The destination shows \"{k} WO\"."], [f"\"{k} Hose\" shows in the description box."], ["The quantity shows 1."], ["The sell price shows $25.00."],
   ["A window titled \"Which line is this part for?\" opens.",
    f"It reads the work order number, then \"has 3 lines. Choose the line for {k} Hose.\", and lists the three lines."]],
  held="W9-Q25")
