# W9 runnable "Design: " look cases. Expected behaviour comes from the PRD (v146); where the PRD is silent on the look,
# the design (v1797792174-b3a8) is the source and the attached picture is named in the result.
from cases_lib import *

V = "visual/"

# ---------------- Tasks: navigation, tabs, toolbar ----------------
k = "PR-D-01"
C(k, "Design: Tasks is listed under Supply Chain in the Parts menu", ["S1-R1", "S1-R36"],
  ["flow1-1-11-tasks-as-it-opens-the-requested-tab-opens-first-every-work-o.png", V + "main-tasks-requested-1440.png"],
  [ROLE, LOC, SCREEN],
  ['Click "Parts" in the top menu.', 'Click "Tasks" in the left menu.'],
  [["The left menu shows the headings \"SALES & SERVICE\", \"PARTS\" and \"SUPPLY CHAIN\".",
    "\"Tasks\" is listed under \"SUPPLY CHAIN\", above \"Returns\", \"Purchase Orders\", \"Vendor Invoices\" and \"Vendors\".",
    "The parts catalog is still labelled \"Part Library\", under \"PARTS\"."],
   ["The page title \"Tasks\" is at the top of the page and the tabs sit directly under it.",
    "\"Tasks\" is highlighted in the left menu, as in the attached design picture \"main-tasks-requested-1440.png\"."]])

k = "PR-D-02"
C(k, "Design: Tasks shows four tabs in order and opens on Requested", ["S1-R2", "S1-R36"],
  ["flow1-1-11-tasks-as-it-opens-the-requested-tab-opens-first-every-work-o.png"],
  [ROLE, LOC, SCREEN, ORDER_ON],
  ['Open "Parts" → "Tasks" from the left menu.'],
  [["Four tabs show, left to right: \"Requested\", \"Auth To Order\", \"Inventory\", \"Receive\", each followed by its count.",
    "The \"Requested\" tab is the selected tab."]])

k = "PR-D-03"
C(k, "Design: Auth To Order tab is hidden when ordering is not required", ["S1-R2", "S1-R15"],
  ["flow1-1-22-require-ordering-parts-is-off-no-auth-to-order-tab.png",
   "flow19-19-4-tasks-with-ordering-off-requested-inventory-and-receive-no-a.png"],
  [ROLE, LOC, SCREEN, ORDER_OFF],
  ['Open "Parts" → "Tasks" from the left menu.'],
  [["Three tabs show, left to right: \"Requested\", \"Inventory\", \"Receive\".",
    "There is no \"Auth To Order\" tab between \"Requested\" and \"Inventory\".",
    "The tab row has no gap where \"Auth To Order\" would be, as in the attached design picture \"flow1-1-22-require-ordering-parts-is-off-no-auth-to-order-tab.png\"."]])

k = "PR-D-04"
C(k, "Design: Tasks toolbar shows its controls in the right order", ["S1-R36", "S1-R42", "S3-R15", "S1-R33", "S1-R45"],
  [V + "main-tasks-requested-1440.png", "flow2-2-7-tasks-drafts-n-is-on-tasks-only.png"],
  [ROLE, LOC, SCREEN,
   vendor(k),
   f'Have a purchase order created for this test with "New PO" and saved with "Save & Close" with no part on it, so it is a draft, using the vendor "{k} Vendor".'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "⋮" button at the right end of the toolbar.'],
  [["The toolbar sits under the tabs and above the table.",
    "\"Search\" is at the left end of the toolbar.",
    "At the right, left to right: \"Group By\", \"Assignee\", \"Drafts\" with a count in brackets, \"Quick Receive\", \"Add Part\", \"⋮\".",
    "\"Add Part\" is a blue filled button with white text.",
    "\"Drafts\" and \"Quick Receive\" are white buttons with a grey border and dark text, as in the attached design picture \"main-tasks-requested-1440.png\"."],
   ["A menu opens with one item, \"Audit Log\"."]])

# ---------------- Tasks: columns per tab ----------------
k = "PR-D-05"
C(k, "Design: Requested tab shows its columns in order", ["S1-R30", "S1-R46", "S1-R47", "S1-R22"],
  [V + "main-tasks-requested-1440.png", "flow1-1-5-requested-grouped-by-work-order-edit-a-part-in-place-cost-th.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   wo_part(k, "Hose", state="on a job line that still needs approval, with no sell price entered")],
  ['Open "Parts" → "Tasks" from the left menu.', f'Click the arrow on the group row "{k} WO".'],
  [["The \"Requested\" tab is selected."],
   ["The column headers read, left to right: \"Work Order\", \"Part Number\", \"Description\", \"Qty\", \"Vendor\", \"PO\", \"Cost\", \"Sell Price\", \"Margin\".",
    "There is no \"Assignee\" column.",
    f"The part \"{k} Hose\" shows a dash in the \"PO\" column.",
    "The order of the columns matches the attached design picture \"main-tasks-requested-1440.png\"."]])

k = "PR-D-06"
C(k, "Design: Auth To Order tab shows its columns in order", ["S1-R46", "S1-R47", "S1-R29"],
  [V + "main-tasks-auth-to-order-1440.png", "flow1-1-1-tasks-tick-auth-to-order-parts-across-work-orders-part-sale.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k)],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', f'Click the arrow on the group row "{k} WO".'],
  [["The \"Requested\" tab is selected."],
   ["The \"Auth To Order\" tab is selected."],
   ["The column headers read, left to right: \"Work Order\", \"Part Number\", \"Description\", \"Qty\", \"Vendor\", \"PO\", \"Cost\".",
    "There is no \"Sell Price\", \"Margin\" or \"Assignee\" column.",
    f"\"{k} Hose\" shows a dash in the \"PO\" column, as in the attached design picture \"main-tasks-auth-to-order-1440.png\"."]])

k = "PR-D-07"
C(k, "Design: Inventory tab shows its columns in order", ["S2-R27", "S1-R18", "S1-R46", "S1-R47"],
  [V + "main-tasks-inventory-1440.png", "flow1-1-12-inventory-tab-parts-at-or-below-min-grouped-by-vendor-two-ti.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have an inventory part created for this test, "{k} Filter" (part number {k}-FIL), with vendor "{k} Vendor", Min 5, Max 10 and 2 in stock.'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Inventory" tab.', f'Click the arrow on the group row "{k} Vendor".'],
  [["The \"Requested\" tab is selected."],
   ["The parts are grouped by vendor and there is no \"Group By\" chip in the toolbar."],
   ["The column headers read, left to right: \"Part Number\", \"Description\", \"Vendor\", \"PO\", \"Bin Location\", \"Total Qty\", \"Min\", \"Max\", \"Cost\", \"Order Qty\".",
    f"\"{k} Filter\" shows 2 under \"Total Qty\", 5 under \"Min\" and 10 under \"Max\".",
    "The order of the columns matches the attached design picture \"main-tasks-inventory-1440.png\"."]])

k = "PR-D-08"
C(k, "Design: Receive tab adds Status and PO Created and has no Margin", ["S1-R39", "S1-R54", "S1-R47", "S1-R46"],
  [V + "main-tasks-receive-1440.png", "flow1-1-32-receive-tab-a-po-created-column-after-po.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, state="ordered with \"Order\" on Tasks today and not yet received")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.', f'Click the arrow on the group row "{k} WO".'],
  [["The \"Requested\" tab is selected."],
   ["The \"Receive\" tab is selected."],
   ["The headers include \"Work Order\", \"Part Number\", \"Description\", \"Qty\", \"Vendor\", \"Status\", \"PO\", \"PO Created\", \"Cost\" and \"Sell Price\".",
    "\"Description\" is directly after \"Part Number\".",
    "\"PO Created\" is directly after \"PO\" and shows today's date for the part's purchase order.",
    "There is no \"Margin\" column.",
    "\"Status\" shows on this tab only: the \"Requested\" tab had no \"Status\" column."]])

k = "PR-D-09"
C(k, "Design: Tasks column headers are grey, bold and not in capitals", ["S1-R37"],
  [V + "main-tasks-receive-1440.png", V + "main-tasks-requested-1440.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, state="ordered with \"Order\" on Tasks today and not yet received")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.'],
  [["The header texts are grey, semi-bold and smaller than the row texts, on a white background.",
    "The headers are written as \"Work Order\", \"Part Number\": first letters capital, the rest small, never all capitals."],
   ["Headers that need more room wrap onto two lines and show in full.",
    "\"Work Order\" and \"Part Number\" each stay on one line.",
    "No header text is cut off or overlaps the next header, as in the attached design picture \"main-tasks-receive-1440.png\"."]])

# ---------------- Tasks: groups ----------------
k = "PR-D-10"
C(k, "Design: A work order group row shows its number, vehicle and count", ["S1-R18"],
  ["flow1-1-11-tasks-as-it-opens-the-requested-tab-opens-first-every-work-o.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k),
   f'Have a customer vehicle created for this test, "{k} Truck" (2019 Freightliner Cascadia).',
   f'Have a work order created for this test, "{k} WO", for the vehicle "{k} Truck", with one approved job line holding two parts from "{k} Vendor", not yet ordered: "{k} Hose" (quantity 1, cost $10.00, sell price $25.00) and "{k} Belt" (quantity 2, cost $5.00, sell price $12.00).'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', f'Click the work order number on the group row "{k} WO".'],
  [["The \"Requested\" tab is selected."],
   [f"The group row reads the work order number, a dot, the vehicle, a dot and \"2 parts\", in that order.",
    "The work order number is a blue link and the group starts collapsed (its parts are not shown).",
    "The group row matches the group rows in the attached design picture \"flow1-1-11-tasks-as-it-opens-the-requested-tab-opens-first-every-work-o.png\"."],
   [f"The work order \"{k} WO\" opens."]])

k = "PR-D-11"
C(k, "Design: An open group has a light background and a line between groups", ["S1-R37", "S1-R18"],
  ["flow1-1-5-requested-grouped-by-work-order-edit-a-part-in-place-cost-th.png", "flow1-1-1-tasks-tick-auth-to-order-parts-across-work-orders-part-sale.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, wo="WO 1"), wo_part(k, part="Belt", wo="WO 2")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', f'Click the arrow on the group row "{k} WO 1".'],
  [["The \"Requested\" tab is selected."],
   [f"Both groups, \"{k} WO 1\" and \"{k} WO 2\", are collapsed and a thin line separates them."],
   [f"\"{k} WO 1\" opens and shows \"{k} Hose\".",
    f"The open group has a light grey background; the collapsed group \"{k} WO 2\" stays white.",
    "The thin line between the two groups is still there, as in the attached design picture \"flow1-1-1-tasks-tick-auth-to-order-parts-across-work-orders-part-sale.png\"."]])

k = "PR-D-12"
C(k, "Design: Opening and closing a group does not move any column", ["S1-R37"],
  ["flow1-1-11-tasks-as-it-opens-the-requested-tab-opens-first-every-work-o.png", "flow1-1-5-requested-grouped-by-work-order-edit-a-part-in-place-cost-th.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k)],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', 'Take a screenshot of the page.',
   f'Click the arrow on the group row "{k} WO".', 'Take a second screenshot of the page.', f'Click the arrow on the group row "{k} WO" again.'],
  [["The \"Requested\" tab is selected."],
   ["The \"Auth To Order\" tab is selected and every group is collapsed."],
   ["The screenshot is saved."],
   [f"The group opens and shows \"{k} Hose\"."],
   ["Laid over the first screenshot, every column header (\"Work Order\" to \"Cost\") is at the same left edge and the same width as before.",
    "The page title, tabs and toolbar have not moved."],
   ["The group closes and the headers are still in the same place as in the first screenshot."]])

k = "PR-D-13"
C(k, "Design: Changing Group By does not move any column", ["S1-R45", "S1-R37"],
  ["flow1-1-11-tasks-as-it-opens-the-requested-tab-opens-first-every-work-o.png", "flow1-1-31-a-line-moves-on-tasks-its-group-opens-scrolls-into-view-and-.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k)],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', 'Take a screenshot of the page.',
   'Click the "Group By" chip.', 'Click "Vendor" in the menu.', 'Take a second screenshot of the page.'],
  [["The \"Requested\" tab is selected."],
   [f"Parts are grouped by work order and the group \"{k} WO\" shows."],
   ["The screenshot is saved."],
   ["A menu opens with \"Work Order\" and \"Vendor\", in that order."],
   [f"The menu closes and parts are now grouped by vendor: a group row \"{k} Vendor\" shows."],
   ["Laid over the first screenshot, every column header is at the same left edge and the same width as before.",
    "No column was added or removed; the toolbar and tabs have not moved."]])

k = "PR-D-14"
C(k, "Design: Sorting by PO Created does not move any column", ["S1-R54", "S1-R10", "S1-R37"],
  ["flow1-1-37-receive-tab-po-created-sorted-newest-first.png", "flow1-1-32-receive-tab-a-po-created-column-after-po.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k),
   wo_part(k, wo="WO 1", state="ordered with \"Order\" on Tasks today and not yet received"),
   wo_part(k, part="Belt", wo="WO 2", state="ordered with \"Order\" on Tasks today, after the hose, and not yet received")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.', 'Take a screenshot of the page.',
   'Click the "PO Created" column header.', 'Take a second screenshot of the page.', 'Click the "PO Created" column header again.'],
  [["The \"Requested\" tab is selected."],
   [f"The groups \"{k} WO 1\" and \"{k} WO 2\" show."],
   ["The screenshot is saved."],
   [f"The groups sort newest purchase order first: \"{k} WO 2\" is above \"{k} WO 1\"."],
   ["Laid over the first screenshot, every column header is at the same left edge and the same width as before."],
   [f"The order reverses: \"{k} WO 1\" is above \"{k} WO 2\", and the headers have still not moved."]])

k = "PR-D-15"
C(k, "Design: Searching Tasks does not move any column", ["S1-R38", "S1-R37"],
  [V + "main-tasks-auth-to-order-1440.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, wo="WO 1"), wo_part(k, part="Belt", wo="WO 2")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', 'Take a screenshot of the page.',
   f'Type "{k} Belt" in "Search".', 'Take a second screenshot of the page.'],
  [["The \"Requested\" tab is selected."],
   [f"The groups \"{k} WO 1\" and \"{k} WO 2\" show."],
   ["The screenshot is saved."],
   [f"Only the group \"{k} WO 2\" shows; \"{k} WO 1\" is gone from the list."],
   ["Laid over the first screenshot, every column header is at the same left edge and the same width as before.",
    "The table did not shrink to the width of the remaining rows."]])

k = "PR-D-16"
C(k, "Design: The group row stays pinned at the top while scrolling", ["S1-R18", "S1-R38"],
  ["flow1-1-11b-group-row-stays-pinned-while-scrolling.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k),
   f'Have a work order created for this test, "{k} WO", with one approved job line holding 15 parts from "{k} Vendor", not yet ordered, named "{k} Part 1" to "{k} Part 15" (each quantity 1, cost $10.00, sell price $25.00).'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', f'Click the arrow on the group row "{k} WO".',
   'Scroll down inside the table until "' + k + ' Part 15" shows.'],
  [["The \"Requested\" tab is selected."],
   ["The \"Auth To Order\" tab is selected."],
   [f"The group opens and shows \"{k} Part 1\" first."],
   [f"The group row \"{k} WO\" stays at the top of the table while its parts scroll under it.",
    "The page title, tabs and toolbar stay in view.",
    "This matches the attached design picture \"flow1-1-11b-group-row-stays-pinned-while-scrolling.png\"."]])

k = "PR-D-17"
C(k, "Design: Every Tasks tab fits 1440 and 1536 px with no sideways scroll", ["S1-R38"],
  [V + "main-tasks-requested-1440.png", V + "main-tasks-auth-to-order-1440.png", V + "main-tasks-inventory-1440.png",
   V + "main-tasks-receive-1440.png", V + "main-tasks-receive-1536.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k),
   wo_part(k, wo="WO 1", state="on a job line that still needs approval, with no sell price entered"),
   wo_part(k, part="Belt", wo="WO 2"),
   wo_part(k, part="Pump", wo="WO 3", state="ordered with \"Order\" on Tasks today and not yet received"),
   f'Have an inventory part created for this test, "{k} Filter", with vendor "{k} Vendor", Min 5, Max 10 and 2 in stock.'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', 'Click the "Inventory" tab.', 'Click the "Receive" tab.',
   'Widen the browser window to 1536 pixels.'],
  [["On \"Requested\" every column shows in full, from \"Work Order\" to \"Margin\", with the row buttons, and there is no sideways scroll bar on the page or the table."],
   ["On \"Auth To Order\" every column shows in full and there is no sideways scroll bar."],
   ["On \"Inventory\" every column shows in full, from \"Part Number\" to \"Order Qty\", and there is no sideways scroll bar."],
   ["On \"Receive\" every column shows in full, from \"Work Order\" to \"Sell Price\", and no text box overlaps the column next to it.",
    "There is no sideways scroll bar."],
   ["The \"Receive\" table still shows every column with no sideways scroll bar and nothing overlapping, as in the attached design picture \"main-tasks-receive-1536.png\"."]])

k = "PR-D-18"
C(k, "Design: Long texts on Tasks wrap or end with ... and show in full on hover", ["S1-R37", "S1-R39"],
  ["flow1-1-5-requested-grouped-by-work-order-edit-a-part-in-place-cost-th.png", V + "main-tasks-auth-to-order-1440.png"],
  [ROLE, LOC, SCREEN, ORDER_ON,
   f'Have a vendor created for this test whose name has no spaces, "{k}VendorWithAVeryLongNameAndNoSpacesAtAll_0123456789".',
   f'Have a vendor created for this test whose name has special characters, "{k} Ünïçødé & Søns <Parts> \'O\'Brien\' #2 / Ltd.".',
   f'Have a work order created for this test, "{k} WO", with one approved job line holding two parts, not yet ordered: '
   f'"{k} Heavy duty radiator hose assembly with clamps, brackets and the long reinforced upper section for the cab" (quantity 1, cost $10.00, sell price $25.00) from the vendor with no spaces, '
   f'and "{k} Ünïçødé & <Belt> \'Spécial\' #7 / 50%" (quantity 1, cost $5.00, sell price $12.00) from the vendor with special characters.'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', f'Click the arrow on the group row "{k} WO".',
   'Point at the vendor name of the hose row.'],
  [["The \"Requested\" tab is selected."],
   ["The \"Auth To Order\" tab is selected."],
   ["The long hose description wraps onto more lines and is shown in full.",
    "The vendor name with no spaces is cut off at the column edge and ends with \"...\"; it does not push the next column to the right.",
    f"The belt description and its vendor show every special character exactly as typed: \"Ü\", \"&\", \"<\", \">\", the apostrophes, \"#\", \"/\" and \"%\".",
    "Every column keeps the width it has in the attached design picture \"main-tasks-auth-to-order-1440.png\" and nothing overlaps."],
   [f"A tooltip shows the full vendor name \"{k}VendorWithAVeryLongNameAndNoSpacesAtAll_0123456789\"."]])

k = "PR-D-19"
C(k, "Design: Long names keep the Drafts window readable", ["S3-R15"],
  [V + "main-tasks-drafts-1440.png", "flow1-1-11a-the-drafts-window-over-tasks-the-draft-pos-missing-a-vendor-.png"],
  [ROLE, LOC, SCREEN,
   f'Have a vendor created for this test whose name has no spaces, "{k}VendorWithAVeryLongNameAndNoSpacesAtAll_0123456789".',
   f'Have a purchase order created for this test with "New PO" for that vendor and saved with "Save & Close" with no part on it, so it is a draft.',
   f'Have a second purchase order created for this test with "New PO", saved with "Save & Close" with no vendor and one part "{k} Ünïçødé & <Hose> \'#2\'" (quantity 1, cost $10.00), so it is a draft.'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Drafts" button in the toolbar.'],
  [["The \"Drafts\" button shows a count of at least 2 in brackets."],
   ["The Drafts window opens over Tasks, newest purchase order first.",
    "The long vendor name ends with \"...\" inside its column and does not push \"Open PO\" out of the window.",
    "Every row still shows its \"Open PO\" button and the window has a \"Close\" button.",
    "There is no sideways scroll bar, as in the attached design picture \"main-tasks-drafts-1440.png\"."]])

k = "PR-D-20"
C(k, "Design: Long vendor names keep the Purchase Orders list readable", ["S15-R20"],
  [V + "main-purchase-orders-1440.png", "flow9-9-1-purchase-orders-open-pos-only-a-fully-received-po-leaves-the.png"],
  [ROLE, LOC, SCREEN,
   f'Have a vendor created for this test whose name has no spaces, "{k}VendorWithAVeryLongNameAndNoSpacesAtAll_0123456789".',
   f'Have a vendor created for this test whose name has special characters, "{k} Ünïçødé & Søns <Parts> #2 / Ltd.".',
   f'Have a purchase order created for this test with "New PO" for the vendor with no spaces, with one part "{k} Hose" (quantity 1, cost $10.00), ordered and not yet received.',
   f'Have a second purchase order created for this test for the vendor with special characters, with one part "{k} Belt" (quantity 1, cost $5.00), ordered and not yet received.'],
  ['Open "Parts" → "Purchase Orders" from the left menu.', 'Point at the long vendor name.'],
  [["The columns read \"Work Order\", \"Purchase Order Number\", \"Vendor\", \"Order Status\", \"Created On\", \"Ordered By\", \"Total Cost\", \"Note\", \"Actions\".",
    "The long vendor name ends with \"...\" inside the \"Vendor\" column and does not push \"Actions\" off the page.",
    "The special-character vendor name shows exactly as typed.",
    "There is no sideways scroll bar, as in the attached design picture \"main-purchase-orders-1440.png\"."],
   [f"A tooltip shows the full name \"{k}VendorWithAVeryLongNameAndNoSpacesAtAll_0123456789\"."]])

# ---------------- Tasks: chips, selection, editing ----------------
k = "PR-D-21"
C(k, "Design: Assignee chip lists Unassigned first and shows the first choice", ["S1-R33", "S1-R57"],
  ["flow1-1-38-tasks-the-assignee-filter-is-a-multi-select-chip.png", "flow1-1-39-tasks-the-x-on-an-active-chip-clears-it.png"],
  [ROLE, LOC, SCREEN, f'Have a staff member created for this test at the location, "{k} Buyer", whose role has "Vendor and order management › Create & Edit".'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Assignee" chip.', 'Tick "Unassigned".', f'Tick "{k} Buyer".',
   'Click anywhere outside the menu.', 'Point at the "Assignee" chip.', 'Click the "x" on the chip.'],
  [["The \"Assignee\" chip is white with grey text, to the right of \"Group By\"."],
   ["A menu opens with \"Unassigned\" first, then the staff names."],
   ["\"Unassigned\" is ticked and the menu stays open."],
   [f"\"{k} Buyer\" is ticked and the menu stays open."],
   ["The menu closes and the chip reads \"Assignee: Unassigned, +1\"."],
   ["An \"x\" shows in place of the chip's arrow, as in the attached design picture \"flow1-1-39-tasks-the-x-on-an-active-chip-clears-it.png\"."],
   ["The chip reads \"Assignee\" again and every part shows."]])

k = "PR-D-22"
C(k, "Design: Group By chip turns blue for Vendor and shows an x on hover", ["S1-R45"],
  ["flow1-1-31-a-line-moves-on-tasks-its-group-opens-scrolls-into-view-and-.png", V + "main-tasks-requested-1440.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k)],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Group By" chip.', 'Click "Vendor".', 'Click the "Auth To Order" tab.',
   'Point at the "Group By: Vendor" chip.', 'Click the "x" on the chip.'],
  [["The \"Group By\" chip is white with grey text, left of \"Assignee\"."],
   ["A menu opens with \"Work Order\" then \"Vendor\"."],
   ["The menu closes. The chip reads \"Group By: Vendor\" in blue text on a light blue background."],
   ["The chip still reads \"Group By: Vendor\" on the \"Auth To Order\" tab."],
   ["An \"x\" shows in place of the chip's arrow."],
   [f"Parts are grouped by work order again and the group \"{k} WO\" shows; the chip is white with grey text."]])

k = "PR-D-23"
C(k, "Design: The black selection bar counts parts in collapsed groups", ["S2-R25", "S2-R19"],
  ["flow1-1-1-tasks-tick-auth-to-order-parts-across-work-orders-part-sale.png", "flow1-1-9a-requested-save-several-ticked-parts-together-from-the-black-.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k),
   f'Have a work order created for this test, "{k} WO 1", with one approved job line holding 2 parts from "{k} Vendor", not yet ordered: "{k} Hose" and "{k} Belt" (each quantity 1, cost $10.00, sell price $25.00).',
   f'Have a second work order created for this test, "{k} WO 2", with one approved job line holding 3 parts from "{k} Vendor", not yet ordered: "{k} Pump", "{k} Seal" and "{k} Gasket" (each quantity 1, cost $10.00, sell price $25.00).'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', f'Click the arrow on the group row "{k} WO 1".',
   f'Tick the checkbox on the group row "{k} WO 1".', f'Tick the checkbox on the group row "{k} WO 2" without opening it.', 'Click the "x" at the right of the bar.'],
  [["The \"Requested\" tab is selected."],
   ["Both groups are collapsed."],
   [f"\"{k} WO 1\" opens and shows its 2 parts; \"{k} WO 2\" stays collapsed."],
   ["A black bar replaces the toolbar across the full width, showing the count 2, a blue \"Order\" button and an \"x\".",
    f"Both parts of \"{k} WO 1\" are ticked."],
   [f"\"{k} WO 2\" stays collapsed and its checkbox is ticked.",
    "The bar's count says 5 parts are selected, 3 of them in collapsed groups (2 + 3 = 5)."],
   ["The bar closes, the toolbar comes back and no checkbox is ticked."]])

k = "PR-D-24"
C(k, "Design: Checkboxes are indented by level and show a minus when partly ticked", ["S2-R19"],
  ["flow1-1-1-tasks-tick-auth-to-order-parts-across-work-orders-part-sale.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k),
   f'Have a work order created for this test, "{k} WO", with one approved job line holding 2 parts from "{k} Vendor", not yet ordered: "{k} Hose" and "{k} Belt" (each quantity 1, cost $10.00, sell price $25.00).'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', f'Click the arrow on the group row "{k} WO".', f'Tick the checkbox on the row "{k} Hose".'],
  [["The \"Requested\" tab is selected."],
   ["A \"Select all\" checkbox sits in the table header, in its own cell left of \"Work Order\"."],
   ["The group row's checkbox is one step to the right of the header checkbox, and each part's checkbox is one step to the right of the group row's."],
   [f"\"{k} Hose\" is ticked and \"{k} Belt\" is not.",
    "The group row's checkbox and the header checkbox both show a minus sign, as in the attached design picture \"flow1-1-1-tasks-tick-auth-to-order-parts-across-work-orders-part-sale.png\"."]])

k = "PR-D-25"
C(k, "Design: An edited row shows an amber Unsaved label beside Save", ["S1-R51", "S1-R21"],
  ["flow1-1-35-a-line-with-unsaved-edits-shows-unsaved-beside-its-save-butt.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k)],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', f'Click the arrow on the group row "{k} WO".',
   f'Change the "Cost" of "{k} Hose" from 10.00 to 12.00.', 'Click "Save" on that row.'],
  [["The \"Requested\" tab is selected."],
   ["The \"Auth To Order\" tab is selected."],
   [f"\"{k} Hose\" shows cost $10.00 and no \"Unsaved\" label."],
   ["An amber \"Unsaved\" label shows beside the row's \"Save\" button, as in the attached design picture \"flow1-1-35-a-line-with-unsaved-edits-shows-unsaved-beside-its-save-butt.png\"."],
   ["The \"Unsaved\" label goes away and the cost shows $12.00."]])

k = "PR-D-26"
C(k, "Design: A row's Save is greyed out with a tooltip saying what is missing", ["S1-R21"],
  ["flow1-1-9-requested-a-part-stays-here-until-it-has-a-description-a-qua.png", "flow1-1-5-requested-grouped-by-work-order-edit-a-part-in-place-cost-th.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   wo_part(k, state="on a job line that still needs approval, with no sell price entered")],
  ['Open "Parts" → "Tasks" from the left menu.', f'Click the arrow on the group row "{k} WO".', f'Point at "Save" on the row "{k} Hose".',
   f'Change "Qty" on that row from 1 to 9.', f'Change "Qty" on that row back to 1.', 'Point at "Save" on that row.'],
  [["The \"Requested\" tab is selected."],
   [f"\"{k} Hose\" shows with an empty \"Sell Price\" and a greyed-out \"Save\" button."],
   ["A tooltip reads \"Still needed: Sell Price.\""],
   ["The quantity shows 9 and an amber \"Unsaved\" label shows; \"Save\" is still greyed out because the sell price is missing."],
   ["The quantity shows 1."],
   ["The \"Save\" button is still greyed out and its tooltip reads \"Still needed: Sell Price.\""]])

k = "PR-D-27"
C(k, "Design: Sell Price amounts are centred in their column on Tasks", ["S1-R37"],
  [V + "main-tasks-requested-1440.png", "flow1-1-33-receive-tab-vendor-cost-and-sell-price-edit-in-place.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   wo_part(k, sell="125.00", state="on a job line that still needs approval, with no description entered")],
  ['Open "Parts" → "Tasks" from the left menu.', f'Click the arrow on the group row "{k} WO".'],
  [["The \"Requested\" tab is selected."],
   ["The amount $125.00 sits in the middle of the \"Sell Price\" column, with equal space on its left and right.",
    "\"Cost\" and \"Margin\" keep their own alignment, as in the attached design picture \"main-tasks-requested-1440.png\"."]])

k = "PR-D-28"
C(k, "Design: A partly received part shows remaining count with Cancel under it", ["S1-R39", "S1-R6", "S5-R5"],
  [V + "main-tasks-receive-1440.png", "flow1-1-32-receive-tab-a-po-created-column-after-po.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k),
   wo_part(k, qty=2, state="ordered with \"Order\" on Tasks today, with 1 of the 2 received on vendor invoice " + k + "-INV")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.', f'Click the arrow on the group row "{k} WO".', 'Point at "1 remaining" in the "Status" column.'],
  [["The \"Requested\" tab is selected."],
   ["The \"Receive\" tab is selected."],
   [f"The \"Status\" cell of \"{k} Hose\" reads \"1 remaining\" on one line, with \"Cancel\" centred under it.",
    "Every other cell on the row stays on one line."],
   ["A tooltip reads \"1 of 2 received\"."]])

k = "PR-D-29"
C(k, "Design: Messages after an action on Tasks show at the bottom right", ["S1-R36", "S2-R14"],
  ["flow1-1-2-after-order-the-ordered-lines-leave-auth-to-order-they-show-.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k)],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', f'Click the arrow on the group row "{k} WO".',
   f'Tick "{k} Hose".', 'Click "Order" in the black bar.'],
  [["The \"Requested\" tab is selected."],
   ["The \"Auth To Order\" tab is selected."],
   [f"\"{k} Hose\" shows."],
   ["The black bar shows with the count 1."],
   ["A message box shows at the bottom right corner of the page, not at the top and not in the middle.",
    f"\"{k} Hose\" leaves the \"Auth To Order\" tab, as in the attached design picture \"flow1-1-2-after-order-the-ordered-lines-leave-auth-to-order-they-show-.png\"."]])

k = "PR-D-30"
C(k, "Design: + Add Part link sits under work order groups but not vendor groups", ["S1-R44", "S1-R48"],
  ["flow1-1-21-requested-add-part-on-a-work-order-group-expands-the-group.png", "flow1-1-23-inventory-tab-add-part-under-a-vendor-group.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k),
   f'Have an inventory part created for this test, "{k} Filter", with vendor "{k} Vendor", Min 5, Max 10 and 2 in stock.'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Auth To Order" tab.', f'Click the arrow on the group row "{k} WO".',
   'Click the "Group By" chip.', 'Click "Vendor".', f'Click the arrow on the group row "{k} Vendor".', 'Click the "Inventory" tab.', f'Click the arrow on the group row "{k} Vendor".'],
  [["The \"Requested\" tab is selected."],
   ["The \"Auth To Order\" tab is selected."],
   [f"A blue \"+ Add Part\" link shows under the last part of \"{k} WO\", on a light grey strip."],
   ["A menu opens with \"Work Order\" and \"Vendor\"."],
   ["Parts are grouped by vendor."],
   [f"\"{k} Hose\" shows under \"{k} Vendor\" and there is no \"+ Add Part\" link under the vendor group."],
   ["The \"Inventory\" tab is selected."],
   [f"\"{k} Filter\" shows and a blue \"+ Add Part\" link shows under the vendor group, as in the attached design picture \"flow1-1-23-inventory-tab-add-part-under-a-vendor-group.png\"."]])

k = "PR-D-31"
C(k, "Design: The Tasks Add Part row asks for the destination first", ["S1-R48"],
  ["flow1-1-16-add-part-one-row-destination-first-inventory-pinned-at-the-t.png", "flow1-1-17-add-part-typing-a-part-number-suggests-part-library-matches.png"],
  [ROLE, LOC, SCREEN, f'Have a Part Library part created for this test, "{k} Wiper blade" (part number {k}-WIP).'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click "Add Part" in the toolbar.', 'Click the destination box.', f'Type "{k}-WIP" in "Part number".'],
  [["The \"Requested\" tab is selected."],
   ["One new row opens at the top of the table with the destination box first, then the part fields."],
   ["A list opens with \"Inventory\" pinned at the top, then the open work orders and part sales, as in the attached design picture \"flow1-1-16-add-part-one-row-destination-first-inventory-pinned-at-the-t.png\"."],
   [f"A list of Part Library matches opens under the box and includes \"{k} Wiper blade\"."]])

k = "PR-D-32"
C(k, "Design: Drafts button opens a window with Open PO on each row", ["S3-R15", "S1-R36"],
  ["flow2-2-8-drafts-each-po-that-is-still-missing-something.png", "flow1-1-11a-the-drafts-window-over-tasks-the-draft-pos-missing-a-vendor-.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test with "New PO" for "{k} Vendor" and saved with "Save & Close" with no part on it, so it is a draft.'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click "Drafts" in the toolbar.', 'Click "Close".'],
  [["A white \"Drafts\" button with the count in brackets shows between \"Assignee\" and \"Quick Receive\"."],
   [f"A window opens over Tasks listing the draft purchase orders, newest first; the row for \"{k} Vendor\" says what is missing and has an \"Open PO\" button.",
    "The window has a \"Close\" button."],
   ["The window closes and Tasks shows the same tab as before."]])

k = "PR-D-33"
C(k, "Design: Drafts button is hidden when no purchase order is a draft", ["S3-R15"],
  ["flow1-1-11-tasks-as-it-opens-the-requested-tab-opens-first-every-work-o.png"],
  [ROLE, LOC, SCREEN, "Make sure no purchase order at the location is a draft: open each one listed in the Drafts window on Tasks and add what it is missing, or discard it."],
  ['Open "Parts" → "Tasks" from the left menu.'],
  [["The toolbar shows \"Group By\", \"Assignee\", \"Quick Receive\", \"Add Part\" and \"⋮\".",
    "There is no \"Drafts\" button between \"Assignee\" and \"Quick Receive\", and no empty gap where it would be."]])

# ---------------- Receive Parts ----------------
k = "PR-D-34"
C(k, "Design: Receive Parts from Tasks has no Purchase Order Details card", ["S6-R25", "S6-R7", "S6-R19", "S6-R27"],
  ["flow3-3-1-receive-from-tasks-no-purchase-order-details-card-each-line-.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, state="ordered with \"Order\" on Tasks today and not yet received")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.', f'Click the arrow on the group row "{k} WO".', f'Click "Receive" on the row "{k} Hose".'],
  [["The \"Requested\" tab is selected."],
   ["The \"Receive\" tab is selected."],
   [f"\"{k} Hose\" shows with a \"Receive\" button."],
   ["A window titled \"Receive Parts\" opens over Tasks, with an \"x\" at the top right.",
    "There is no \"Purchase Order Details\" card on the left.",
    "\"Vendor\", \"Vendor Invoice #\" and \"Invoice Date\" sit in one row at the top, and the cursor is in \"Vendor Invoice #\".",
    "\"+ Add Freight\" and \"+ Record Carrier Invoice\" sit side by side directly under the parts list.",
    "Subtotal, Tax and Total line up in one column at the right, with a grey line under Total: \"Check this against the total on the vendor invoice.\"",
    "\"Cancel\" and \"Receive Parts (1)\" are at the bottom right, as in the attached design picture \"flow3-3-1-receive-from-tasks-no-purchase-order-details-card-each-line-.png\"."]])

k = "PR-D-35"
C(k, "Design: Receive Parts from a PO keeps the Purchase Order Details card", ["S6-R25"],
  ["flow3-3-6-receive-from-a-po-the-purchase-order-details-card-stays.png", V + "main-receive-modal-from-po-1440.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test with "New PO" for "{k} Vendor", with one part "{k} Hose" (quantity 1, cost $10.00) for inventory, ordered and not yet received.'],
  ['Open "Parts" → "Purchase Orders" from the left menu.', 'Click "Receive" on the row of the purchase order for "' + k + ' Vendor".'],
  [["The purchase order for \"" + k + " Vendor\" is listed."],
   ["A window titled \"Purchase Order\" followed by the purchase order number opens.",
    "A \"Purchase Order Details\" card sits on the left with \"Work Order Number\", \"Date Ordered\", \"Vendor(s)\", \"Ordered By\" and \"Note\".",
    "The receiving fields and parts sit to the right of the card, as in the attached design picture \"flow3-3-6-receive-from-a-po-the-purchase-order-details-card-stays.png\"."]])

k = "PR-D-36"
C(k, "Design: Receive Parts button stays pale until the invoice number is typed", ["S6-R38"],
  ["flow3-3-1-receive-from-tasks-no-purchase-order-details-card-each-line-.png", V + "main-receive-modal-from-po-1440.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, state="ordered with \"Order\" on Tasks today and not yet received")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.', f'Click the arrow on the group row "{k} WO".', f'Click "Receive" on the row "{k} Hose".',
   'Point at "Receive Parts (1)".', f'Type "{k}-INV" in "Vendor Invoice #".'],
  [["The \"Requested\" tab is selected."],
   ["The \"Receive\" tab is selected."],
   [f"\"{k} Hose\" shows in the group."],
   ["The \"Receive Parts\" window opens and \"Receive Parts (1)\" is pale blue with white text."],
   ["A tooltip reads \"Enter the vendor invoice number.\""],
   ["\"Receive Parts (1)\" turns strong blue with white text, like the \"Order\" button on Tasks."]])

k = "PR-D-37"
C(k, "Design: Tax opens a box on hover and totals line up at the right", ["S6-R19", "S6-R49"],
  ["flow5-5-6-receive-parts-totals-right-aligned-the-delete-icon-left-of-e.png", "flow3-3-3-vendor-charge-and-discount-vendor-charge-a-negative-amount-i.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, cost="100.00", sell="150.00", state="ordered with \"Order\" on Tasks today and not yet received")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.', f'Click the arrow on the group row "{k} WO".', f'Click "Receive" on the row "{k} Hose".',
   'Point at the Tax amount.', 'Click "+ Add Vendor Charge".', 'Type "Fuel surcharge" as the vendor charge name and 5.00 as its amount.'],
  [["The \"Requested\" tab is selected."],
   ["The \"Receive\" tab is selected."],
   [f"\"{k} Hose\" shows in the group."],
   ["Subtotal reads $100.00 (1 × $100.00) and Subtotal, Tax and Total line up in one right-aligned column."],
   ["A box appears around the Tax amount, showing it can be typed in."],
   ["A vendor charge row opens under the parts list with a name box and an amount box."],
   ["The vendor charge shows in the totals column between Tax and Total, its amount right-aligned with the others.",
    "Its delete icon sits to the left of its amount, as in the attached design picture \"flow5-5-6-receive-parts-totals-right-aligned-the-delete-icon-left-of-e.png\".",
    "Total grows by $5.00."]])

k = "PR-D-38"
C(k, "Design: An empty cost box on Receive Parts is outlined in amber", ["S13-R28", "S6-R46"],
  ["flow3-3-13-receive-the-empty-cost-box-is-outlined-in-amber-with-cost-mi.png", "flow3-3-14-receive-the-highlight-goes-away-once-a-cost-is-typed.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, cost="", state="with no cost entered, ordered with \"Order\" on Tasks today and not yet received").replace("cost $, ", "")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.', f'Click the arrow on the group row "{k} WO".', f'Click "Receive" on the row "{k} Hose".', 'Type 10.00 in the empty "Cost" box.'],
  [["The \"Requested\" tab is selected."],
   ["The \"Receive\" tab is selected."],
   [f"\"{k} Hose\" shows in the group."],
   ["The empty \"Cost\" box has an amber outline and a light amber fill.",
    "Under it, an amber warning sign and the words \"Cost missing\" show, as in the attached design picture \"flow3-3-13-receive-the-empty-cost-box-is-outlined-in-amber-with-cost-mi.png\"."],
   ["The amber outline and \"Cost missing\" go away, as in the attached design picture \"flow3-3-14-receive-the-highlight-goes-away-once-a-cost-is-typed.png\"."]])

k = "PR-D-39"
C(k, "Design: Record Carrier Invoice box has four fields and no tax field", ["S10-R3", "S10-R26", "S6-R7", "S6-R27"],
  ["flow5-5-1-receive-parts-the-separate-record-carrier-invoice-link-opens.png", "flow18-18-6-vendor-invoices-record-carrier-invoice-the-carrier-box-start.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, state="ordered with \"Order\" on Tasks today and not yet received")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.', f'Click the arrow on the group row "{k} WO".', f'Click "Receive" on the row "{k} Hose".',
   'Click "+ Record Carrier Invoice".'],
  [["The \"Requested\" tab is selected."],
   ["The \"Receive\" tab is selected."],
   [f"\"{k} Hose\" shows in the group."],
   ["\"+ Add Freight\" and \"+ Record Carrier Invoice\" sit side by side under the parts list."],
   ["A box opens with \"Carrier\", invoice number, invoice date and subtotal, and an \"x\" and \"Cancel\".",
    "The cursor is in \"Carrier\", which starts empty.",
    "There is no tax field in the box, and \"Save Carrier Invoice\" is greyed out."]])

# ---------------- Quick Receive, New PO, PO detail ----------------
k = "PR-D-40"
C(k, "Design: Quick Receive sits left of Add Part and beside Inventory Search", ["S1-R36", "S6-R42"],
  ["flow20-20-1-tasks-a-secondary-quick-receive-button-left-of-add-part.png", "flow20-20-10-inventory-a-quick-receive-button-next-to-search.png"],
  [ROLE, LOC, SCREEN],
  ['Open "Parts" → "Tasks" from the left menu.', 'Open "Parts" → "Inventory" from the left menu.'],
  [["A white \"Quick Receive\" button with a grey border sits directly left of the blue \"Add Part\" button."],
   ["A \"Quick Receive\" button sits next to \"Search\", as in the attached design picture \"flow20-20-10-inventory-a-quick-receive-button-next-to-search.png\"."]])

k = "PR-D-41"
C(k, "Design: Quick Receive opens empty with its buttons in one row", ["S6-R42", "S6-R46", "S6-R44"],
  ["flow20-20-2-quick-receive-opens-empty-vendor-invoice-number-and-date-the.png", V + "main-quick-receive-1440.png"],
  [ROLE, LOC, SCREEN],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click "Quick Receive".', 'Click "+ Add Part".'],
  [["The \"Requested\" tab is selected."],
   ["The Quick Receive window opens with an empty vendor, vendor invoice number and invoice date.",
    "\"+ Add Part\", \"+ Add Freight\" and \"+ Record Carrier Invoice\" sit in one row.",
    "\"Receive Parts\" is pale blue and no red message banner shows."],
   ["A part row opens with \"Part Number\", \"Description\", \"Destination\", \"Cost\", \"Sell Price\", \"Qty\" and \"Total\", and a remove icon at the right.",
    "The cursor is in the new row's part number and \"Destination\" shows \"Inventory\", as in the attached design picture \"main-quick-receive-1440.png\"."]])

k = "PR-D-42"
C(k, "Design: New PO shows Please add parts to order before a part is added", ["S3-R14"],
  ["flow2-2-1-new-po-number-assigned-at-once-vendor-chosen-later.png", V + "main-new-po-1440.png"],
  [ROLE, LOC, SCREEN],
  ['Open "Parts" → "Purchase Orders" from the left menu.', 'Click "New PO".'],
  [["The Purchase Orders list shows a blue \"New PO\" button."],
   ["The New PO window opens with its purchase order number already shown.",
    "The parts area shows \"Please add parts to order\".",
    "\"Save & Close\" is at the bottom right, as in the attached design picture \"flow2-2-1-new-po-number-assigned-at-once-vendor-chosen-later.png\"."]])

k = "PR-D-43"
C(k, "Design: PO detail shows its parts columns in order", ["S2-R32", "S1-R7"],
  ["flow9-9-2-po-detail-part-lines-history-is-a-panel-under-the-lines-9-3-.png", "flow8-8-8-delete-po-delete-po-a-plain-confirmation.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test with "New PO" for "{k} Vendor", with one part "{k} Hose" (quantity 2, cost $10.00) for inventory, ordered and not yet received.'],
  ['Open "Parts" → "Purchase Orders" from the left menu.', f'Click the purchase order number of the order for "{k} Vendor".'],
  [["The purchase order is listed."],
   ["The PO page shows the vendor name with its state pill, then the parts table.",
    "The parts columns read, left to right: \"Part Number\", \"Description\", \"Destination\", \"Ordered\", \"Received\", \"Cancelled\", \"Outstanding\", \"State\", then the line's actions.",
    f"\"{k} Hose\" shows 2 under \"Ordered\", 0 under \"Received\", 0 under \"Cancelled\" and 2 under \"Outstanding\".",
    "There is no \"Cost\" column.",
    "A \"History\" panel sits under the parts lines, as in the attached design picture \"flow9-9-2-po-detail-part-lines-history-is-a-panel-under-the-lines-9-3-.png\"."]])

k = "PR-D-44"
C(k, "Design: A PO with no lines says No part lines on this PO yet.", ["S3-R15", "S2-R4"],
  ["flow2-2-3-saved-as-a-draft-details-added-later.png", "flow8-8-2-discard-a-draft.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test with "New PO" for "{k} Vendor" and saved with "Save & Close" with no part on it, so it is a draft.'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click "Drafts".', f'Click "Open PO" on the row for "{k} Vendor".'],
  [["The \"Drafts\" button shows."],
   [f"The Drafts window lists the purchase order for \"{k} Vendor\"."],
   ["The PO page opens and its parts area reads \"No part lines on this PO yet.\"",
    "An \"Add Part\" button shows, as in the attached design picture \"flow2-2-3-saved-as-a-draft-details-added-later.png\"."]])

k = "PR-D-45"
C(k, "Design: Purchase Orders ⋮ sits right of New PO with Audit Log first", ["S15-R23", "S3-R15"],
  ["flow9-9-6-purchase-orders-the-after-new-po-opens-audit-log.png", V + "main-purchase-orders-1440.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test with "New PO" for "{k} Vendor" and saved with "Save & Close" with no part on it, so it is a draft.'],
  ['Open "Parts" → "Purchase Orders" from the left menu.', 'Click the "⋮" right of "New PO".'],
  [["A \"⋮\" button sits directly right of the blue \"New PO\" button.",
    "There is no \"Drafts\" button on this page, even though a draft exists (the \"Drafts\" button shows on Tasks)."],
   ["A menu opens with \"Audit Log\" as its first item."]])

k = "PR-D-46"
C(k, "Design: Purchase Order Log keeps its columns as more events load", ["S15-R23"],
  ["flow9-9-7-purchase-order-log-search-event-user-po-details-date-time-ne.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have 60 purchase order events at the location: create 30 purchase orders with "New PO" for "{k} Vendor", each with one part "{k} Hose" (quantity 1, cost $10.00), and order each one.'],
  ['Open "Parts" → "Purchase Orders" from the left menu.', 'Click "⋮" right of "New PO".', 'Click "Audit Log".', 'Take a screenshot of the window.',
   'Scroll to the bottom of the event list.', 'Take a second screenshot of the window.'],
  [["The Purchase Orders list shows."],
   ["The menu shows \"Audit Log\" first."],
   ["A window titled \"Purchase Order Log\" opens with \"Search\" and the columns \"Event\", \"User\", \"PO\", \"Details\", \"Date\" and \"Time\", newest first.",
    "It shows 50 events."],
   ["The screenshot is saved."],
   ["More events load under the first 50."],
   ["Laid over the first screenshot, every column header is at the same left edge and the same width; the window did not change size or jump."]])

# ---------------- Vendor Invoices ----------------
k = "PR-D-47"
C(k, "Design: Vendor Invoices shows Status pills and its two filters", ["S13-R53", "S13-R23"],
  ["flow16-16-11-vendor-invoices-with-the-seeded-vendor-invoices-each-invoice.png", "flow16-16-12-vendor-invoices-export-filter-qb-unexported-vendor-invoice-8.png", V + "main-vendor-invoices-1440.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test for "{k} Vendor" with one part "{k} Hose" (quantity 1, cost $10.00), ordered and received today on vendor invoice "{k}-INV", not paid.'],
  ['Open "Parts" → "Vendor Invoices" from the left menu.', 'Click the Status filter.', 'Click the Export filter.'],
  [[f"The row for \"{k}-INV\" shows a grey \"Unpaid\" pill in the \"Status\" column.",
    "The column headers are in Title Case, as in the attached design picture \"main-vendor-invoices-1440.png\"."],
   ["The Status filter lists \"All\", \"Pending/Held\", \"Unpaid\", \"Partial\" and \"Paid\"."],
   ["The Export filter lists \"All\" and \"Needs Export Review\" (and \"QB Unexported\" for a QuickBooks account)."]])

k = "PR-D-48"
C(k, "Design: Vendor Invoices shows Note on hover and ⋮ right after the last column", ["S13-R55", "S13-R56"],
  ["flow17-17-1-vendor-invoices-row-only-the-actions-that-apply-s13-r56.png", V + "main-vendor-invoices-1440.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test for "{k} Vendor" with one part "{k} Hose" (quantity 1, cost $10.00), ordered and received today on vendor invoice "{k}-INV" with the note "{k} Box arrived damaged on one corner, driver signed".'],
  ['Open "Parts" → "Vendor Invoices" from the left menu.', 'Point at "Note" on the row "' + k + '-INV".'],
  [[f"The \"Note\" column of \"{k}-INV\" shows only the word \"Note\" and the column stays narrow.",
    "The row's \"⋮\" sits directly after the last column, not pushed to the far right edge of the page."],
   [f"A tooltip shows the full note \"{k} Box arrived damaged on one corner, driver signed\"."]])

k = "PR-D-49"
C(k, "Design: A vendor invoice with no line cost shows Needs Export Review", ["S13-R23", "S13-R28", "S13-R53"],
  ["flow17-17-19-vendor-invoice-that-needs-export-review-the-edit-vendor-invo.png", "flow5-5-4-vendor-invoice-88433-held-for-freight-account-needed-account.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test for "{k} Vendor" with one part "{k} Hose" (quantity 1) for inventory with no cost, ordered and received today on vendor invoice "{k}-INV" with the cost left empty.'],
  ['Open "Parts" → "Vendor Invoices" from the left menu.', 'Point at the status of the row "' + k + '-INV".', f'Click the invoice number "{k}-INV".'],
  [[f"The row \"{k}-INV\" shows one \"Needs Export Review\" warning badge."],
   ["The tooltip lists \"Line cost missing\"."],
   ["The vendor invoice page shows the \"Needs Export Review\" badge and, under it, the reason in plain words.",
    "It matches the attached design picture \"flow17-17-19-vendor-invoice-that-needs-export-review-the-edit-vendor-invo.png\"."]])

k = "PR-D-50"
C(k, "Design: Vendor invoice page shows Create Return, Create Credit and history", ["S15-R19", "S13-R16"],
  ["flow14-14-4-vendor-invoice-88310-create-return-and-create-credit-buttons.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test for "{k} Vendor" with one part "{k} Hose" (quantity 1, cost $10.00), ordered and received today on vendor invoice "{k}-INV".'],
  ['Open "Parts" → "Vendor Invoices" from the left menu.', f'Click the invoice number "{k}-INV".'],
  [[f"\"{k}-INV\" is listed."],
   ["The page shows the white buttons \"Create Return\" and \"Create Credit\" and one \"Edit Vendor Invoice\" button.",
    "A \"Vendor Invoice History\" section lists events in the columns \"Who\", \"Event\", \"Date\", \"Time\", in that order.",
    "It matches the attached design picture \"flow14-14-4-vendor-invoice-88310-create-return-and-create-credit-buttons.png\"."]])

# ---------------- Part numbers, settings, dialogs ----------------
k = "PR-D-51"
C(k, "Design: Part Numbers window shows Number and Status with Current in green", ["S14-R1", "S14-R9"],
  ["flow12-12-2-part-numbers-dialog-current-and-last-received-alternates-add.png", "flow1-1-8-part-numbers-for-a-part-library-and-inventory-create-edit-on.png"],
  ['Sign in as a user whose role has "Inventory › Create & Edit" at the location.', LOC, SCREEN,
   f'Have an inventory part created for this test, "{k} Oil filter", with part number {k}-OF1.'],
  ['Open "Parts" → "Inventory" from the left menu.', f'Open the part "{k} Oil filter".', 'Click "Part Numbers".'],
  [[f"\"{k} Oil filter\" is listed."],
   ["The part opens."],
   ["A window titled \"Part Numbers\" opens with the columns \"Number\" and \"Status\".",
    f"{k}-OF1 shows a green \"Current\" pill.",
    "An \"Add Number\" button shows, as in the attached design picture \"flow12-12-2-part-numbers-dialog-current-and-last-received-alternates-add.png\"."]])

k = "PR-D-52"
C(k, "Design: Look up a part at another location shows four columns", ["S14-R1"],
  ["flow12-12-6-look-up-at-another-location-found-by-either-number-stock-sta.png"],
  ['Sign in as a user who works at two locations and whose role has "Inventory › Create & Edit" at both.', 'Work at the first location.', SCREEN,
   f'Have an inventory part created for this test at the second location, "{k} Oil filter" (part number {k}-OF1), with 4 in stock.'],
  ['Open "Parts" → "Inventory" from the left menu.', 'Open "Look up a part at another location".', f'Type "{k}-OF1" in its search box.'],
  [["The Inventory list shows."],
   ["A window titled \"Look up a part at another location\" opens."],
   [f"A row shows \"{k} Oil filter\" in the columns \"Part\", \"Numbers\", \"Looked Up At\", \"Total Qty\", with 4 under \"Total Qty\".",
    "It matches the attached design picture \"flow12-12-6-look-up-at-another-location-found-by-either-number-stock-sta.png\"."]])

k = "PR-D-53"
C(k, "Design: The numbering switch sits below the three parts switches", ["S3-R12"],
  ["flow19-19-11-settings-alternate-purchase-order-numbering.png", "flow19-19-1-settings-work-orders-require-ordering-parts-is-on.png"],
  ['Sign in as a user whose role has "Settings › App Settings".', LOC, SCREEN],
  ['Open "Settings" → "Work Orders".'],
  [["The Parts switches show \"Require Ordering Parts\", \"Require Receiving Parts Before Completion\" and \"Require Picking Inventory Parts\".",
    "The purchase order numbering switch sits directly below those three, as in the attached design picture \"flow19-19-11-settings-alternate-purchase-order-numbering.png\"."]])

k = "PR-D-54"
C(k, "Design: Undo Placement stays pale until a reason is typed", ["S5-R19", "S5-N5"],
  ["flow8-8-1-undo-placement-reason-required-only-before-receipt.png", "flow1-1-4-receive-the-undo-placement-dialog-reason-required-ticked-par.png"],
  [ROLE + ' The role also has "Vendor and order management › Delete".', LOC, SCREEN, ORDER_ON, vendor(k), wo_part(k, state="ordered with \"Order\" on Tasks today and not yet received")],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click the "Receive" tab.', f'Click the arrow on the group row "{k} WO".', f'Tick "{k} Hose".', 'Click "Undo Placement" in the black bar.',
   'Type "Ordered by mistake" as the reason.'],
  [["The \"Requested\" tab is selected."],
   ["The \"Receive\" tab is selected."],
   [f"\"{k} Hose\" shows."],
   ["The black bar shows with the count 1."],
   ["A confirmation window opens with a reason box; its \"Undo Placement\" button is pale blue."],
   ["The \"Undo Placement\" button turns strong blue."]])

k = "PR-D-55"
C(k, "Design: Delete PO asks with a plain box and a red Delete PO button", ["S5-R13"],
  ["flow8-8-8-delete-po-delete-po-a-plain-confirmation.png", "flow17-17-11-po-detail-expand-all-rows-collapse-all-rows-delete-po-s5-r13.png"],
  [ROLE + ' The role also has "Vendor and order management › Delete".', LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test for "{k} Vendor" with two parts, "{k} Hose" and "{k} Belt" (each quantity 1, cost $10.00), ordered and not yet received.'],
  ['Open "Parts" → "Purchase Orders" from the left menu.', f'Click the purchase order number of the order for "{k} Vendor".', 'Click "⋮" at the top right of the page.', 'Click "Delete PO".'],
  [["The purchase order is listed."],
   ["The PO page opens."],
   ["A menu shows \"Audit Log\", \"Expand All Rows\", \"Collapse All Rows\" and \"Delete PO\", in that order."],
   ["A small confirmation box opens in the middle of the page, titled \"Delete PO\" followed by the number and a question mark.",
    "It says 2 unreceived lines will be removed.",
    "At its bottom right are a white \"Cancel\" button and a red \"Delete PO\" button, as in the attached design picture \"flow8-8-8-delete-po-delete-po-a-plain-confirmation.png\"."]])

k = "PR-D-56"
C(k, "Design: Esc on a filled Add Part row asks to discard it", ["S1-R48"],
  ["flow1-1-19-add-part-esc-with-details-asks-to-discard.png"],
  [ROLE, LOC, SCREEN],
  ['Open "Parts" → "Tasks" from the left menu.', 'Click "Add Part".', 'Type "' + k + ' Hose" in "Description".', 'Press the Esc key.', 'Click "Discard Part".'],
  [["The \"Requested\" tab is selected."],
   ["A new Add Part row opens."],
   [f"\"{k} Hose\" shows in the description box."],
   ["A confirmation opens titled \"Discard Part\" with the words \"The details you entered will be lost.\""],
   ["The Add Part row closes and nothing was added to Tasks."]])

k = "PR-D-57"
C(k, "Design: Waiting On Parts shows a blue N parts waiting link", ["S12-R9"],
  ["flow10-10-1-work-orders-list-the-waiting-on-parts-column-when-staff-turn.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k),
   f'Have a work order created for this test, "{k} WO", with one approved job line holding two parts from "{k} Vendor", "{k} Hose" and "{k} Belt" (each quantity 1, cost $10.00, sell price $25.00), both ordered with "Order" on Tasks today and not yet received.',
   'Make sure the "Waiting On Parts" column is turned on in the Work Orders list\'s column settings.'],
  ['Open "Work Orders" from the top menu.'],
  [[f"The row for \"{k} WO\" shows a blue \"2 parts waiting\" link in the \"Waiting On Parts\" column.",
    "It matches the attached design picture \"flow10-10-1-work-orders-list-the-waiting-on-parts-column-when-staff-turn.png\"."]])

k = "PR-D-58"
C(k, "Design: Parts lists and Quick Receive fit 1440 and 1536 px wide", ["S1-R38", "S6-R25"],
  [V + "main-purchase-orders-1440.png", V + "main-vendor-invoices-1536.png", V + "main-quick-receive-1440.png", V + "main-inventory-1536.png"],
  [ROLE, LOC, SCREEN],
  ['Open "Parts" → "Purchase Orders" from the left menu.', 'Open "Parts" → "Vendor Invoices" from the left menu.', 'Open "Parts" → "Inventory" from the left menu.',
   'Click "Quick Receive".', 'Widen the browser window to 1536 pixels.'],
  [["Every column shows in full, from \"Work Order\" to \"Actions\", with no sideways scroll bar."],
   ["Every column shows in full, from \"Work Order\" to the row \"⋮\", with no sideways scroll bar."],
   ["Every column shows in full with no sideways scroll bar."],
   ["The Quick Receive window shows every column of its part table with no sideways scroll bar."],
   ["The Quick Receive window still shows every column with nothing cut off or overlapping, as in the attached design picture \"main-quick-receive-1440.png\"."]])

k = "PR-D-59"
C(k, "Design: Page and window titles use the design's sizes and weights", ["S1-R36", "S6-R25"],
  [V + "main-tasks-requested-1440.png", V + "main-receive-modal-from-po-1440.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test for "{k} Vendor" with one part "{k} Hose" (quantity 1, cost $10.00), ordered and not yet received.'],
  ['Open "Parts" → "Tasks" from the left menu.', 'Open "Parts" → "Purchase Orders" from the left menu.', 'Click "Receive" on the row of the order for "' + k + ' Vendor".'],
  [["The title \"Tasks\" is the largest text on the page, semi-bold and dark grey, the same size as in the attached design picture \"main-tasks-requested-1440.png\" at 100% zoom."],
   ["The title \"Purchase Orders\" has the same size and weight as \"Tasks\"."],
   ["The window title \"Purchase Order\" with its number is smaller than a page title and medium weight (between regular and semi-bold), as in the attached design picture \"main-receive-modal-from-po-1440.png\"."]])

k = "PR-D-78"
C(k, "Design: Mark Reviewed clears Needs Freight Review on the work order", ["S11-R17", "S13-R57", "S10-R6"],
  ["flow4-4-6-needs-freight-review-on-work-order-s2-1051-after-a-freight-c.png", "flow17-17-18-work-order-audit-log-after-mark-reviewed-freight-reviewed-wi.png"],
  [ROLE, LOC, SCREEN, ORDER_ON, vendor(k),
   f'Have a work order created for this test, "{k} WO", with one approved job line holding "{k} Hose" (quantity 1, cost $10.00, sell price $25.00) from "{k} Vendor", ordered, received on vendor invoice "{k}-INV" with freight $20.00 charged to the customer, and then invoiced.',
   f'Have the freight on vendor invoice "{k}-INV" changed from $20.00 to $30.00 with "Edit Vendor Invoice" after the work order was invoiced.'],
  [f'Open the work order "{k} WO".', 'Click "Mark Reviewed".'],
  [["A \"Needs Freight Review\" warning badge shows on the work order with a \"Mark Reviewed\" button, as in the attached design picture \"flow4-4-6-needs-freight-review-on-work-order-s2-1051-after-a-freight-c.png\"."],
   ["The badge and the \"Mark Reviewed\" button go away.",
    "A message reads \"Freight reviewed.\" at the bottom right."]])

k = "PR-D-79"
C(k, "Design: A core row on Receive Parts follows its part and cannot be ticked", ["S6-R26", "S6-R25"],
  [V + "main-receive-modal-from-po-1440.png", "flow3-3-6-receive-from-a-po-the-purchase-order-details-card-stays.png"],
  [ROLE, LOC, SCREEN, vendor(k),
   f'Have a purchase order created for this test for "{k} Vendor" with one part "{k} Alternator" (quantity 1, cost $185.00) with a core charge of $35.00, for a work order "{k} WO", ordered and not yet received.'],
  ['Open "Parts" → "Purchase Orders" from the left menu.', 'Click "Receive" on the row of the order for "' + k + ' Vendor".', f'Change "Qty Received" of "{k} Alternator" from 1 to 0.'],
  [["The purchase order is listed."],
   ["A \"Purchase Order Details\" card shows on the left with \"Work Order Number\", \"Date Ordered\", \"Vendor(s)\", \"Ordered By\" and \"Note\".",
    f"Under \"{k} Alternator\" a core row reads \"Core charge for\" and the part name, with the grey line \"Follows the part's quantity\" and \"$35.00\".",
    "The core row's checkbox is greyed out and cannot be ticked, as in the attached design picture \"main-receive-modal-from-po-1440.png\"."],
   ["The core row's quantity follows to 0 and its total shows $0.00 (0 × $35.00)."]])
