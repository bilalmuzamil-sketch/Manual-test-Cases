# Design image transcription — Technician Production design package, part A (entries 0-29) (2026-12-14)

Source list: `build/technician-production/sources/design-figures-2026-12-14.json` (60 entries; this file covers entries 0 to 29 inclusive, 0-based list order).
Images: `build/technician-production/sources/design-7XW1BTKe/blobs/<blob>.png` (entry 0 is 1279x720; entries 1-29 are 1600x900).
Transcribed 2026-12-14 by opening every image of the range with the Read tool, then reading enlarged crops (Python PIL, 1.3x to 2x) of the filter area, the left half and the right half of the table of every image, plus extra crops wherever text was small (popovers, menus, line rows).
What is recorded: on-screen words verbatim, look, and differences from the JSON caption. No interpretation against any specification.

Blob reuse and byte-identical files: md5 checked for all 30 blobs in the range. All 30 blobs are distinct files with distinct md5 hashes; no blob is reused within entries 0-29 and no two files are byte-identical. Every entry is transcribed in full.

Common header on app screenshots (light mode in every image of this range): blue logo, "ShopHub" with chevron, top nav "Dashboard", "Work Orders", "Schedule", "Customers", "Parts", "Reports" (selected, gray pill), search box "Search customers, work orders,..." with "Ctrl" "K" keys, stopwatch icon "Clock In", bell icon, location button "Staging Heavy Duty - 9919" with dark round avatar "AS". Recorded once here; per image only differences are noted.

Common left Reports menu (entries 1-29 unless stated): sections and items in order:
- "LABOR": "Timesheet Activities" (clock icon).
- "PERFORMANCE": "Sales" (document icon), "Technician Efficiency" (% icon), then the Technician Production item whose position and icon differ per image (see each entry; Order 1 shows a blue briefcase icon with a small round badge at its lower right, Order 2 shows a blue crossed wrench-and-screwdriver icon), "Technician Utilization" (group-of-people icon), "Advisor Analysis" (chart-with-pen icon), "Shop Efficiency" (person-with-gear icon), "Work In Progress" (circular arrows icon), "Sales By Customer" (group-of-people icon), "Sales By Representative" (briefcase/badge icon).
- "PARTS": "Parts Velocity" (box/archive icon), "Inventory Value" (tag icon).
- "FINANCE": "Sales Tax Collected" (money/bill icon); sub-heading "ACCOUNTS RECEIVABLE": "A/R Aging Summary", "A/R Aging Detail", "A/R Aging Collection"; sub-heading "ACCOUNTS PAYABLE": "A/P Aging Summary", "A/P Aging Detail", "A/P Unpaid Invoices" (document/list icons).
- When "Technician Production" is the open page it shows in blue text with a blue icon.
Two sidebar orders occur in this range:
- Order 1 ("third"): Sales, Technician Efficiency, Technician Production, Technician Utilization, Advisor Analysis, Shop Efficiency, Work In Progress, Sales By Customer, Sales By Representative.
- Order 2 ("last"): Sales, Technician Efficiency, Advisor Analysis, Shop Efficiency, Work In Progress, Technician Utilization, Sales By Customer, Sales By Representative, Technician Production.

Common report page frame (entries 1-29 unless stated): page title "Technician Production" (bold) with a circled "i" info icon right of it; top right a "⋯" (three dots) icon button and a column-picker icon (three vertical panes in a box). Tabs below the title: "Invoiced", "Completed" (the selected tab is blue text with a blue underline, the other is dark gray). Filter chips (rounded, light-blue fill, blue text, icon on the left, bold value, down chevron on the right) on line 1: "Date: …" (calendar icon), "Hours: …" (clock icon), "Lines: …" (lines-with-x icon), "Technician: …" (person icon), "Labor Rate: …" (tag icon); line 2: "Location: Staging Heavy D..." (map-pin icon; value cut with "..."). Table heading row starts with a blue double-chevron (expand all) icon, then column headings; the "Technician" heading has a small black up-triangle sort arrow (ascending). Number columns are right-aligned. Technician rows have a blue ">" chevron at the left and the name in bold. A "Totals" row sits fixed at the bottom of the table, bold. Positive Labor Delta values are green with a "+" sign; negative Labor Delta values are red with "-". Subtotal column values are bold. Rows are separated by thin gray lines on a very light gray page background.

---

### 0. Main.dc.html — Before: production — blob 29a3948064e80755abf0c579128ee336
Caption: Production today (app.shopview.com): Performance lists Sales, Technician Efficiency, Advisor Analysis, Shop Efficiency, Work In Progress, Technician Utilization, Sales By Customer and Sales By Representative. There is no Technician Production.
**Words on screen (verbatim):**
- Header (differs from common header): logo, "ShopHub" with chevron, "Dashboard", "Work Orders", "Schedule", "Customers", "Parts", "Reports" (selected), search "Search customers, work orders, ..." "Ctrl" "K", bell icon with a dark badge "1", location button "Lab 1" with avatar "CW". No "Clock In".
- Left menu: "LABOR": "Timesheet Activities"; "PERFORMANCE": "Sales", "Technician Efficiency", "Advisor Analysis", "Shop Efficiency", "Work In Progress", "Technician Utilization", "Sales By Customer", "Sales By Representative" (selected, blue); "PARTS": "Parts Velocity", "Inventory Value"; "FINANCE": "Sales Tax Collected"; "ACCOUNTS RECEIVABLE": "A/R Aging Summary", "A/R Aging Detail", "A/R Aging Collection"; "ACCOUNTS PAYABLE": "A/P Aging Summary", "A/P Aging Detail", "A/P Unpaid Invoices"; "ACCOUNTING" (heading, its first item cut off at the bottom edge).
- Page title: "Sales By Representative" (no info icon). Top right: "⋯" and column-picker icon.
- Filter chips (one line, no tabs): "Date: This month" (chip), "Show Unassigned" (plain text with a crossed-person icon, no chip fill), "Sales Type: All" (chip), "Invoice Status: All statuses" (chip).
- Column headings left to right: (double-chevron icon), "Date", "Invoice", "Customer", "Status", "Labor Delta", "Labor Invoiced", "Labor Margin", "Parts Invoiced", "Parts Margin", "Shop Supplies", "Adjustments", "Margin", "Subtotal".
- Empty state: magnifier icon in a gray circle, "No record matches these filters", "Try changing filters to widen your results."
- No "Technician Production" anywhere on screen.
**Look:** Light mode. Smaller screenshot (1279x720). Sidebar has a gray vertical scrollbar at its right edge. "Sales By Representative" menu item blue with blue icon. Chips light-blue with blue text except "Show Unassigned" (plain dark text). No table rows.
**Differences from the caption:** The caption describes the Reports menu; the screen shows the Sales By Representative report open with that menu at the left. Menu order matches the caption. Location is "Lab 1" (user "CW"), not the staging location used in the other images.

### 1. Main.dc.html — After: this build — blob 358af27a5476969fb4b8f4454d0ffa72
Caption: Technician Production sits third under Performance, right after Technician Efficiency, with its own handyman icon (a wrench and screwdriver). Performance now lists Sales, Technician Efficiency, Technician Production, Technician Utilization, Advisor Analysis, Shop Efficiency, Work In Progress, Sales By Customer and Sales By Representative.
**Words on screen (verbatim):**
- Common header. Left menu in Order 1 (Technician Production third, selected, blue).
- Title "Technician Production" + info icon; tabs "Invoiced", "Completed" (selected).
- Chips line 1: "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates"; line 2: "Location: Staging Heavy D...".
- Column headings left to right: (double chevron), "Technician" (▲), "Date", "Work Order", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earne" (cut off), "Subtotal".
- Rows (Technician — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Earned — Parts Earned — Subtotal); Date, Work Order, Customer, WO Line are blank on technician rows:
  1. Unassigned — 87.54 — 0.00 — +87.54 — — (em-dash) — $14,243.56 — $150,631.3 — $164,874.92
  2. Brian Bonilla — 326.35 — 320.65 — +5.70 — $141.49/hr — $45,368.22 — $48,338.1 — $93,706.35
  3. Caleb Chavez — 1745.54 — 1666.71 — +78.83 — $153.27/hr — $255,448.85 — $129,697.5 — $385,146.43
  4. Cody Thomas — 1461.89 — 1505.85 — -43.96 — $147.28/hr — $221,786.68 — $169,967.9 — $391,754.60
  5. David Hayes — 1105.56 — 1063.74 — +41.82 — $157.92/hr — $167,989.15 — $51,784.6 — $219,773.81
  6. Debra Solis — 1238.22 — 1157.11 — +81.11 — $160.96/hr — $186,245.43 — $177,135.8 — $363,381.25
  7. Dennis Hernandez — 2217.08 — 2127.60 — +89.48 — $153.51/hr — $326,615.06 — $483,458.9 — $810,073.99
  8. Jonathan Hardy — 172.22 — 199.73 — -27.51 — $130.65/hr — $26,094.56 — $30,800.6 — $56,895.23
  9. Joshua Preston — 560.36 — 582.97 — -22.61 — $142.71/hr — $83,194.28 — $63,264.3 — $146,458.67
  10. Kiara Stevens — 568.82 — 576.84 — -8.02 — $146.21/hr — $84,341.94 — $60,639.0 — $144,980.97
  11. Kim Mclean — 697.85 — 694.26 — +3.59 — $155.71/hr — $108,105.46 — $84,220.8 — $192,326.30
  12. A 12th row (name starting "Kimberly Th…") is half hidden behind the Totals row; its numbers are cut through and not reliably readable.
- Totals — 20002.57 — 20307.80 — -305.23 — $146.66/hr — $2,978,245.92 — $2,407,980.2 — $5,386,226.20
**Look:** Sidebar item "Technician Production" (blue, selected) has a blue briefcase icon with a small round badge/clock at its lower right — not a wrench and screwdriver. Parts column heading truncated to "Parts Earne" and every Parts value shows only one decimal digit (for example "$150,631.3"), i.e. the column is clipped on its right. Unassigned ELR is an em-dash "—". Totals row overlaps the 12th row (row cut in half). Totals Labor Delta red. Sort arrow ▲ on Technician.
**Differences from the caption:** The menu order matches the caption (Order 1, Technician Production third), but the icon is a briefcase with a small badge, not a handyman icon (wrench and screwdriver); the wrench-and-screwdriver icon appears only in the Order 2 images (entry 2 onward). Not mentioned by the caption: the report itself is open with data (Date: Last year); the fourth column is headed "Work Order" here (other images show "Invoice"); the Parts column is clipped.

### 2. find-report-open.dc.html — New, no before exists — blob 142de857142c4481c9e3bdaeb93ead52
Caption: It opens on Completed with Date: This month, Hours: Estimated time, Lines: All lines and your current location. The sample data ends in 2025, so This month is empty here.
**Words on screen (verbatim):**
- Common header. Left menu in Order 2 (Technician Production last under Performance, after "Sales By Representative", selected, blue).
- Title "Technician Production" + info icon; tabs "Invoiced", "Completed" (selected).
- Chips line 1: "Date: This month", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates"; line 2: "Location: Staging Heavy D...".
- Column headings: (double chevron), "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal".
- Empty state: magnifier icon in a gray circle, "No record matches these filters", "Try changing filters to widen your results."
- No Totals row.
**Look:** The "Technician: All technicians" chip has no fill (white/transparent background, black text, dark icon and chevron) unlike the other chips (light-blue fill, blue text). Empty state centered in the table area.
**Differences from the caption:** Caption does not mention Technician or Labor Rate chips (both shown). The sidebar here shows Technician Production last under Performance, not third as in entry 1.

### 3. overview-default.dc.html — New, no before exists — blob a67b8b1f73f7b568f0bef3fe3dfbcd96
Caption: Unassigned is pinned on top and Totals at the bottom. Subtotal is bold and pinned right. All default columns fit at 1600 px with no sideways scroll, and no heading wraps. At this width the filter chips move under the tabs and wrap onto two lines, so none is hidden.
**Words on screen (verbatim):**
- Common header. Left menu in Order 2 (Technician Production last, selected).
- Title + info icon; tabs "Invoiced", "Completed" (selected).
- Chips line 1: "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates"; line 2: "Location: Staging Heavy D...".
- Column headings: (double chevron), "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal".
- Rows (Technician — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Earned — Parts Earned — Subtotal); Date, Invoice, Customer, WO Line blank:
  1. Unassigned — 87.54 — 0.00 — +87.54 — — (em-dash) — $14,243.56 — $150,631.36 — $164,874.92
  2. Brian Bonilla — 326.35 — 320.68 — +5.67 — $141.48/hr — $45,368.21 — $48,338.11 — $93,706.32
  3. Caleb Chavez — 1745.54 — 1666.66 — +78.88 — $153.27/hr — $255,448.85 — $129,697.57 — $385,146.42
  4. Cody Thomas — 1461.89 — 1505.87 — -43.98 — $147.28/hr — $221,786.71 — $169,967.97 — $391,754.68
  5. David Hayes — 1105.55 — 1063.76 — +41.79 — $157.92/hr — $167,989.15 — $51,784.69 — $219,773.84
  6. Debra Solis — 1238.22 — 1157.11 — +81.11 — $160.96/hr — $186,245.44 — $177,135.87 — $363,381.31
  7. Dennis Hernandez — 2217.07 — 2127.68 — +89.39 — $153.51/hr — $326,615.07 — $483,458.96 — $810,074.03
  8. Jonathan Hardy — 172.21 — 199.74 — -27.53 — $130.64/hr — $26,094.56 — $30,800.67 — $56,895.23
  9. Joshua Preston — 560.37 — 583.03 — -22.66 — $142.69/hr — $83,194.29 — $63,264.39 — $146,458.68
  10. Kiara Stevens — 568.82 — 576.80 — -7.98 — $146.22/hr — $84,341.94 — $60,639.02 — $144,980.96
  11. Kim Mclean — 697.85 — 694.21 — +3.64 — $155.72/hr — $108,105.46 — $84,220.79 — $192,326.25
  12. A 12th row ("Kimberly Th…") half hidden behind the Totals row; numbers cut through, not reliably readable.
- Totals — 20002.57 — 20308.02 — -305.45 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20
**Look:** All 13 headings on one line, none wrapped, no horizontal scrollbar visible. Parts Earned shows two decimals (not clipped, unlike entry 1). Unassigned ELR em-dash. Totals row fixed at bottom, overlapping the 12th row. Totals Labor Delta red. Subtotal values bold. Chips wrap to two lines under the tabs.
**Differences from the caption:** "Pinned" (Unassigned on top, Subtotal right) cannot be seen in a still image; Unassigned is simply the first row and Subtotal the last column. Otherwise none.

### 4. overview-info.dc.html — New, no before exists — blob 143d44760d0a0ab24f2db564f326b27e
Caption: The info icon reads: Hours and sales per technician. Shared lines split by clocked time. Lines nobody clocked go to the assigned technician. Credits not included.
**Words on screen (verbatim):**
- Same screen as entry 3 (Completed tab, Date: Last year, all chips, headings and all row values identical to entry 3; a pixel comparison with entry 3 differs only in the tooltip area and the info icon). Left menu Order 2.
- Tooltip (dark gray box, white text, four lines, below and to the right of the info icon): "Hours and sales per technician. Shared lines split by clocked time. Lines nobody clocked go to the assigned technician. Credits not included."
- Line breaks in the tooltip as shown: "Hours and sales per technician. Shared lines" / "split by clocked time. Lines nobody clocked" / "go to the assigned technician. Credits not" / "included."
**Look:** The info icon next to the title turns blue (gray in entry 3) while hovered. The tooltip is a dark-gray rectangle with slightly rounded corners and white text; it covers the "Completed" tab and the left part of the "Date: Last year" and "Hours: Estimated time" chips (only "Da" and "me" visible at its edges). No arrow/pointer on the tooltip.
**Differences from the caption:** none.

### 5. tabs-money.dc.html — New, no before exists — blob 628501ef7f67f638a720d746e30ef374
Caption: Completed (the default tab): money columns read Labor Earned and Parts Earned. The tabs sit at the left of the filter row, as on Work Orders. At 1600 px the chips do not all fit beside them, so they move under the tabs and wrap onto two lines.
**Words on screen (verbatim):**
- Identical on screen to entry 3: tabs "Invoiced", "Completed" (selected); chips "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates", "Location: Staging Heavy D..."; headings "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal"; all 11 readable rows, the half-hidden 12th row and the Totals row carry exactly the values listed under entry 3 (Totals — 20002.57 — 20308.02 — -305.45 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20). A raw pixel comparison with entry 3 differs only by anti-aliasing in a small area around the tabs and the Date/Location chips; a thresholded comparison finds no difference at all, so the screen is visually identical to entry 3.
**Look:** As entry 3. The tabs sit on their own line above the chips (not at the left of the chip row); chips wrap onto two lines.
**Differences from the caption:** The caption says the tabs sit "at the left of the filter row"; on screen the tabs are on their own line above the filter chips (the chips are under the tabs, as the caption's second sentence says).

### 6. tabs-money.dc.html — New, no before exists — blob fc51defd6d7f077309835ae869655545
Caption: Invoiced: the same columns read Labor Invoiced and Parts Invoiced. Lines count by invoice date, so the totals differ.
**Words on screen (verbatim):**
- Tabs: "Invoiced" (selected, blue, underlined), "Completed". Left menu Order 2.
- Chips line 1: "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates"; line 2: "Location: Staging Heavy D...".
- Column headings: (double chevron), "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Invoiced", "Parts Invoiced", "Subtotal".
- Rows (Technician — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Invoiced — Parts Invoiced — Subtotal):
  1. Unassigned — 86.04 — 0.00 — +86.04 — — (em-dash) — $14,018.63 — $135,785.63 — $149,804.26
  2. Brian Bonilla — 300.19 — 293.01 — +7.18 — $142.30/hr — $41,695.14 — $47,706.87 — $89,402.01
  3. Caleb Chavez — 1743.44 — 1664.87 — +78.57 — $153.34/hr — $255,298.89 — $129,697.57 — $384,996.46
  4. Cody Thomas — 1433.07 — 1477.53 — -44.46 — $147.18/hr — $217,463.33 — $168,706.34 — $386,169.67
  5. David Hayes — 1105.55 — 1063.76 — +41.79 — $157.92/hr — $167,989.15 — $51,784.69 — $219,773.84
  6. Debra Solis — 1208.12 — 1132.10 — +76.02 — $160.53/hr — $181,731.89 — $175,999.74 — $357,731.63
  7. Dennis Hernandez — 2178.04 — 2092.40 — +85.64 — $153.38/hr — $320,941.57 — $469,193.35 — $790,134.92
  8. Jonathan Hardy — 172.21 — 199.74 — -27.53 — $130.64/hr — $26,094.56 — $30,800.67 — $56,895.23
  9. Joshua Preston — 531.51 — 557.93 — -26.42 — $141.63/hr — $79,016.98 — $61,511.09 — $140,528.07
  10. Kiara Stevens — 568.82 — 576.80 — -7.98 — $146.22/hr — $84,341.94 — $60,639.02 — $144,980.96
  11. Kim Mclean — 700.15 — 694.21 — +5.94 — $156.24/hr — $108,461.85 — $84,228.07 — $192,689.92
  12. A 12th row ("Kimberly Th…") half hidden behind the Totals row; not reliably readable.
- Totals — 19615.78 — 19902.15 — -286.37 — $146.79/hr — $2,921,433.78 — $2,357,352.45 — $5,278,786.23
**Look:** As entry 3 (green positive / red negative Labor Delta, bold Subtotal, em-dash ELR for Unassigned, Totals fixed at bottom overlapping the 12th row).
**Differences from the caption:** none (the "Date" column heading stays "Date" on both tabs; rows are collapsed so no line dates are visible).

### 7. tabs-dates.dc.html — New, no before exists — blob a24c4b4e22559fb181144416bc2359f4
Caption: Completed: Shannon Schmitt's line on S2-10485 is dated Oct 08 2025, the day the work was finished.
**Words on screen (verbatim):**
- Tabs: "Invoiced", "Completed" (selected). Left menu Order 2.
- Chips line 1: "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates"; line 2: "Location: Staging Heavy D...".
- Column headings: (double chevron), "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal".
- Table scrolled down; visible rows (Technician — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Earned — Parts Earned — Subtotal):
  1. Kimberly Thornton — 689.27 — 708.64 — -19.37 — $150.59/hr — $106,710.64 — $73,605.88 — $180,316.52
  2. Marc Riggs — 396.78 — 408.18 — -11.40 — $149.02/hr — $60,825.58 — $80,228.24 — $141,053.82
  3. Marcus Edwards — 1611.23 — 1809.75 — -198.52 — $131.30/hr — $237,621.99 — $150,315.77 — $387,937.76
  4. Russell Lowery — 1212.70 — 1286.12 — -73.42 — $138.72/hr — $178,414.74 — $112,805.54 — $291,220.28
  5. Samantha Gibson — 751.62 — 754.21 — -2.59 — $152.66/hr — $115,136.98 — $55,965.62 — $171,102.60
  6. Shannon Schmitt (expanded, chevron points down) — 0.50 — 0.40 — +0.10 — $187.45/hr — $74.98 — $117.54 — $192.52
     - Line row: Date "Oct 08 2025" — Invoice "S2-10485" (blue link) — Customer "RRN Truck ..." (blue link, truncated) — WO Line "Service - Re..." (truncated) — 0.50 — 0.40 — +0.10 — $187.45/hr — $74.98 — $117.54 — $192.52
  7. Shelly Medina — 1766.19 — 1879.13 — -112.94 — $137.53/hr — $258,437.09 — $166,750.01 — $425,187.10
  8. Vanessa Fletcher — 600.65 — 775.83 — -175.18 — $99.54/hr — $77,224.26 — $40,159.52 — $117,383.78
  9. Victoria Chapman — 1406.30 — 1294.18 — +112.12 — $165.57/hr — $214,280.95 — $127,366.09 — $341,647.04
  10. William Carey — 1385.92 — 1496.04 — -110.12 — $140.43/hr — $210,085.44 — $150,726.67 — $360,812.11
- Totals — 20002.57 — 20308.02 — -305.45 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20
**Look:** The expanded technician's chevron points down (blue "v"); the line row has no chevron, its Technician cell is blank, and its first text starts in the Date column. Invoice and Customer values on the line row are blue (links); Customer and WO Line text cut with "...". Line row values are not bold except Subtotal. A thin extra divider line shows just under the heading row (top row partly scrolled away). Totals row fixed at the bottom. Vanessa Fletcher ELR "$99.54/hr" is narrower (right-aligned).
**Differences from the caption:** The caption's "the day the work was finished" is an explanation, not on screen. Otherwise none.

### 8. tabs-dates.dc.html — New, no before exists — blob 82618d9b433fcf1a9bb142c530438986
Caption: Invoiced: the same line is dated Oct 09 2025, the invoice date.
**Words on screen (verbatim):**
- Tabs: "Invoiced" (selected), "Completed". Left menu Order 2. Chips as entry 7.
- Column headings: (double chevron), "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Invoiced", "Parts Invoiced", "Subtotal".
- Table scrolled down; visible rows (Technician — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Invoiced — Parts Invoiced — Subtotal):
  1. Kimberly Thornton — 642.13 — 645.82 — -3.69 — $154.39/hr — $99,708.88 — $70,626.87 — $170,335.75
  2. Marc Riggs — 396.78 — 408.18 — -11.40 — $149.02/hr — $60,825.58 — $80,228.24 — $141,053.82
  3. Marcus Edwards — 1568.07 — 1763.04 — -194.97 — $131.11/hr — $231,150.82 — $145,316.13 — $376,466.95
  4. Russell Lowery — 1174.27 — 1252.41 — -78.14 — $137.97/hr — $172,800.90 — $109,101.11 — $281,902.01
  5. Samantha Gibson — 730.54 — 732.48 — -1.94 — $152.87/hr — $111,976.69 — $54,975.07 — $166,951.76
  6. Shannon Schmitt (expanded) — 0.50 — 0.40 — +0.10 — $187.45/hr — $74.98 — $117.54 — $192.52
     - Line row: Date "Oct 09 2025" — Invoice "S2-10485" (blue link) — Customer "RRN Truck ..." (blue link, truncated) — WO Line "Service - Re..." (truncated) — 0.50 — 0.40 — +0.10 — $187.45/hr — $74.98 — $117.54 — $192.52
  7. Shelly Medina — 1719.19 — 1820.19 — -101.00 — $138.28/hr — $251,689.07 — $165,753.24 — $417,442.31
  8. Vanessa Fletcher — 600.65 — 770.31 — -169.66 — $100.25/hr — $77,224.26 — $40,159.52 — $117,383.78
  9. Victoria Chapman — 1406.30 — 1294.18 — +112.12 — $165.57/hr — $214,280.95 — $127,366.09 — $341,647.04
  10. William Carey — 1350.21 — 1462.79 — -112.58 — $139.90/hr — $204,647.69 — $147,655.60 — $352,303.29
- Totals — 19615.78 — 19902.15 — -286.37 — $146.79/hr — $2,921,433.78 — $2,357,352.45 — $5,278,786.23
**Look:** As entry 7.
**Differences from the caption:** none.

### 9. filters-date.dc.html — New, no before exists — blob 7385e7d8ab824bb37a483c71439da807
Caption: Date presets from Today to Last year, plus Custom. Last year is selected here.
**Words on screen (verbatim):**
- Page as entry 3 (Completed tab; chips "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates"; Location chip mostly covered, only its chevron visible). Left menu Order 2. A thresholded pixel comparison with entry 3 differs only inside the open dropdown, so every visible table value is as listed under entry 3.
- Open dropdown under the Date chip, a list of radio options top to bottom: "Today", "Yesterday", "This week", "Last week", "This month", "Last month", "This quarter", "Last quarter", "This year", then a 10th option cut off at the bottom edge of the dropdown (only the top of its blue filled radio and the tops of letters "Last …" visible).
- Visible table headings (the dropdown hides Technician/Date and the Technician names of rows 1-6): "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal". Rows from "Dennis Hernandez" down and all number cells match entry 3; Totals — 20002.57 — 20308.02 — -305.45 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20.
**Look:** White dropdown panel with rounded corners and soft shadow, left-aligned under the Date chip, overlapping the table. Empty radio circles are light-gray outlines; the selected radio is filled blue. The list is cut at the bottom (scrollable, no scrollbar drawn).
**Differences from the caption:** "Last year" is only partly visible (cut off, selected radio filled blue) and "Custom" is not visible at all in this screenshot.

### 10. filters-hours.dc.html — New, no before exists — blob 47f3cb2d5b918bc51b33a55a6e8aa44c
Caption: Hours: Estimated time (the default) or Tech time.
**Words on screen (verbatim):**
- Page as entry 3 (thresholded pixel comparison with entry 3 differs only inside the open dropdown). Left menu Order 2. Chips "Date: Last year", "Hours: Estimated time" (open), "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates", "Location: Staging Heav" (cut by the dropdown).
- Open dropdown under the Hours chip with two radio options: "Estimated time" (selected, filled blue radio), "Tech time" (empty radio).
- The dropdown hides the "Invoice" and "Customer" headings; all other headings and all rows/Totals as entry 3 (Estimated Hrs heading).
**Look:** Small white dropdown panel with rounded corners and shadow, overlapping the Location chip and the heading row. Selected radio filled blue with white center dot.
**Differences from the caption:** none.

### 11. filters-hours.dc.html — New, no before exists — blob 491a739b7b358ec6f1314ee3d6ef8241
Caption: Tech time renames the hours column to Tech Hrs. Labor Delta and Totals follow it.
**Words on screen (verbatim):**
- Tabs "Invoiced", "Completed" (selected). Left menu Order 2.
- Chips line 1: "Date: Last year", "Hours: Tech time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates"; line 2: "Location: Staging Heavy D...".
- Column headings: (double chevron), "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Tech Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal".
- Rows (Technician — Tech Hrs — Clocked Hrs — Labor Delta — ELR — Labor Earned — Parts Earned — Subtotal):
  1. Unassigned — 90.19 — 0.00 — +90.19 — — (em-dash) — $14,243.56 — $150,631.36 — $164,874.92
  2. Brian Bonilla — 322.17 — 320.68 — +1.49 — $141.48/hr — $45,368.21 — $48,338.11 — $93,706.32
  3. Caleb Chavez — 1713.97 — 1666.66 — +47.31 — $153.27/hr — $255,448.85 — $129,697.57 — $385,146.42
  4. Cody Thomas — 1372.75 — 1505.87 — -133.12 — $147.28/hr — $221,786.71 — $169,967.97 — $391,754.68
  5. David Hayes — 1057.23 — 1063.76 — -6.53 — $157.92/hr — $167,989.15 — $51,784.69 — $219,773.84
  6. Debra Solis — 1095.48 — 1157.11 — -61.63 — $160.96/hr — $186,245.44 — $177,135.87 — $363,381.31
  7. Dennis Hernandez — 2175.28 — 2127.68 — +47.60 — $153.51/hr — $326,615.07 — $483,458.96 — $810,074.03
  8. Jonathan Hardy — 157.01 — 199.74 — -42.73 — $130.64/hr — $26,094.56 — $30,800.67 — $56,895.23
  9. Joshua Preston — 548.21 — 583.03 — -34.82 — $142.69/hr — $83,194.29 — $63,264.39 — $146,458.68
  10. Kiara Stevens — 549.92 — 576.80 — -26.88 — $146.22/hr — $84,341.94 — $60,639.02 — $144,980.96
  11. Kim Mclean — 634.02 — 694.21 — -60.19 — $155.72/hr — $108,105.46 — $84,220.79 — $192,326.25
  12. A 12th row ("Kimberly Th…") half hidden behind the Totals row; not reliably readable.
- Totals — 19115.24 — 20308.02 — -1192.78 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20
**Look:** As entry 3. Hours totals and the Labor Delta total have no thousands separator ("19115.24", "-1192.78") while money values do. ELR, money and Subtotal values identical to entry 3; only the hours column and Labor Delta changed. Chips line 1 is narrower (the Hours chip is shorter), still with Location on line 2.
**Differences from the caption:** none.

### 12. filters-lines.dc.html — New, no before exists — blob 7cc663ae6dfde58d99ccad18efa78ebb
Caption: Lines: All lines (the default) or Clocked lines only.
**Words on screen (verbatim):**
- Page as entry 3 (thresholded pixel comparison with entry 3 differs only inside the open dropdown). Left menu Order 2. Chips "Date: Last year", "Hours: Estimated time", "Lines: All lines" (open), "Technician: All technicians", "Labor Rate: All labor rates", "Location: Staging Heavy D...".
- Open dropdown under the Lines chip with two radio options: "All lines" (selected, filled blue radio), "Clocked lines only" (empty radio).
- The dropdown hides the "WO Line" and "Estimated Hrs" headings; all other headings, all rows and Totals as entry 3.
**Look:** Small white dropdown panel, rounded corners, shadow, overlapping the heading row.
**Differences from the caption:** none.

### 13. filters-lines.dc.html — New, no before exists — blob 25cd742a69257f9584bf5f802d069dd6
Caption: Clocked lines only drops lines nobody clocked into. Unassigned has no clocked lines, so it drops out.
**Words on screen (verbatim):**
- Tabs "Invoiced", "Completed" (selected). Left menu Order 2.
- Chips line 1: "Date: Last year", "Hours: Estimated time", "Lines: Clocked lines only", "Technician: All technicians", "Labor Rate: All labor rates"; line 2: "Location: Staging Heavy D...".
- Column headings: (double chevron), "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal".
- Rows (Technician — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Earned — Parts Earned — Subtotal):
  1. Brian Bonilla — 326.35 — 320.68 — +5.67 — $141.48/hr — $45,368.21 — $48,132.92 — $93,501.13
  2. Caleb Chavez — 1723.89 — 1666.66 — +57.23 — $151.08/hr — $251,805.70 — $113,331.89 — $365,137.59
  3. Cody Thomas — 1457.39 — 1505.87 — -48.48 — $146.82/hr — $221,086.91 — $164,383.96 — $385,470.87
  4. David Hayes — 1096.70 — 1063.76 — +32.94 — $156.62/hr — $166,600.83 — $49,738.20 — $216,339.03
  5. Debra Solis — 1234.38 — 1157.11 — +77.27 — $160.45/hr — $185,654.87 — $171,181.77 — $356,836.64
  6. Dennis Hernandez — 2209.52 — 2127.68 — +81.84 — $152.96/hr — $325,453.09 — $447,778.14 — $773,231.23
  7. Jonathan Hardy — 172.21 — 199.74 — -27.53 — $130.64/hr — $26,094.56 — $30,800.67 — $56,895.23
  8. Joshua Preston — 543.37 — 583.03 — -39.66 — $138.41/hr — $80,696.07 — $58,972.76 — $139,668.83
  9. Kiara Stevens — 562.07 — 576.80 — -14.73 — $144.41/hr — $83,296.02 — $56,874.94 — $140,170.96
  10. Kim Mclean — 685.60 — 694.21 — -8.61 — $152.95/hr — $106,179.31 — $81,141.45 — $187,320.76
  11. Kimberly Thornton — 687.77 — 708.64 — -20.87 — $150.26/hr — $106,480.71 — $70,570.31 — $177,051.02
  12. A 12th row ("Marc Riggs", partly readable) half hidden behind the Totals row; numbers not reliably readable.
- Totals — 19774.24 — 20308.02 — -533.78 — $144.88/hr — $2,942,277.72 — $2,121,444.89 — $5,063,722.61
- No "Unassigned" row on screen.
**Look:** As entry 3. The Lines chip is wider ("Clocked lines only"), pushing Technician and Labor Rate chips to the right; Location still on line 2.
**Differences from the caption:** none.

### 14. filters-technician.dc.html — New, no before exists — blob 9cc5fd99bac130c6ae4dd2e7e061f73f
Caption: Search and Select all on top, then Unassigned first and technicians A to Z. Everyone is selected by default.
**Words on screen (verbatim):**
- Page as entry 3 (thresholded pixel comparison with entry 3 differs only inside the open dropdown). Left menu Order 2. Chips "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians" (open), "Labor Rate: All labor rates", "Location: Staging Heavy D...".
- Open dropdown under the Technician chip, top to bottom:
  - Search box with magnifier icon, placeholder "Search technicians".
  - "Select all" (checked) with "22 selected" in gray at the right; divider line.
  - Checked items: "Unassigned", "Brian Bonilla", "Caleb Chavez", "Cody Thomas", "David Hayes", "Debra Solis", "Dennis Hernandez", "Jonathan Hardy", "Joshua Preston", then a 10th item cut off at the bottom (top of letters only, "Kiara St…").
  - Divider, then "Clear selection" (gray text) fixed at the bottom of the panel.
- The dropdown hides the Estimated Hrs (partly; values cut to "87.", "326.", "1745." etc.), Clocked Hrs and Labor Delta columns for rows 1-9; everything visible matches entry 3 (Totals — 20002.57 — 20308.02 — -305.45 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20).
**Look:** White panel with rounded corners and shadow overlapping the table. Checkboxes are square with a blue outline and a blue check mark (white inside). The list scrolls (10th item cut); "Clear selection" stays at the bottom.
**Differences from the caption:** none (only the first nine names are visible; they are in A to Z order after Unassigned).

### 15. filters-labor-rate.dc.html — New, no before exists — blob 669c2cf1da664c9e114bf2f57bf7591c
Caption: No labor rate first, then rates A to Z, with search. All rates are selected by default.
**Words on screen (verbatim):**
- Page as entry 3 (thresholded pixel comparison with entry 3 differs only inside the open dropdown). Left menu Order 2. Chips as entry 3, "Labor Rate: All labor rates" open.
- Open dropdown under the Labor Rate chip, top to bottom:
  - Search box with magnifier icon, placeholder "Search labor rates".
  - "Select all" (checked) with "128 selected" in gray at the right; divider.
  - Checked items: "No labor rate", "(2024) Auto door/diagnosis/engine rate", "(2024) Calgary Fleet Rate", "(2024) CHC Contract Rate", "(2024) Renfrew Rate", "(2025) Auto door/diagnosis/engine rate", "(2025) Calgary fleet rate", "(L) F&F", "***DO NOT USE***", then a 10th item cut off at the bottom (partly readable as "**DO NOT USE** C.O.C/SED…" — not reliably readable).
  - Divider, then "Clear selection" (gray) at the bottom.
- The dropdown hides the ELR, Labor Earned and Parts Earned columns (and the Subtotal's "$" for rows 1-8); everything visible matches entry 3.
**Look:** As entry 14 (white panel, blue-outline checkboxes with blue checks, list cut at the bottom, scrollable). Items keep their own capitalization ("Calgary Fleet Rate" vs "Calgary fleet rate").
**Differences from the caption:** "A to Z" — the visible order is "(2024)…", "(2025)…", "(L) F&F", "***DO NOT USE***", i.e. a character-code order (parentheses before asterisks), not an alphabetical-by-word order; recorded as seen.

### 16. filters-location.dc.html — New, no before exists — blob dc5ec1861f735560f7a528a3c280ead1
Caption: Location is the last chip. At 1600 px it wraps onto the second chip line, so no chip is hidden behind a scroll arrow. Your current location is selected by default.
**Words on screen (verbatim):**
- Page as entry 3 (thresholded pixel comparison with entry 3 differs only inside the open dropdown). Left menu Order 2. Chips line 1: "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates"; line 2: "Location: Staging Heavy D..." (open).
- Open dropdown under the Location chip, top to bottom:
  - "Select all" (unchecked) with "1 selected" in gray at the right; divider.
  - "Staging Heavy Duty - 9919" (checked), "Staging Lethbridge - 4310" (unchecked).
  - Divider, "Clear selection" (gray).
  - No search box.
- The dropdown hides the Technician, Date and Invoice headings and the names of the first two rows; visible rows from "Caleb Chavez" down and all numbers match entry 3.
**Look:** White panel, rounded corners, shadow. Unchecked boxes are light-gray outlines; checked box blue outline with blue check. Location chip value truncated with "...". No scroll arrow on the chip row.
**Differences from the caption:** none.

### 17. expand-one.dc.html — New, no before exists — blob 4c7381a3382ef2c52f94412cfefdd0d2
Caption: The arrow opens a technician's lines, newest first. Invoice numbers carry the location prefix (S2-12275) and open the work order.
**Words on screen (verbatim):**
- Tabs "Invoiced", "Completed" (selected). Left menu Order 2. Chips as entry 3 ("Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates", "Location: Staging Heavy D...").
- Column headings: (double chevron), "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal".
- Rows:
  1. Unassigned (collapsed) — 87.54 — 0.00 — +87.54 — — (em-dash) — $14,243.56 — $150,631.36 — $164,874.92
  2. Brian Bonilla (expanded, chevron down) — 326.35 — 320.68 — +5.67 — $141.48/hr — $45,368.21 — $48,338.11 — $93,706.32
  - Line rows (Date — Invoice — Customer — WO Line — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Earned — Parts Earned — Subtotal):
    1. Dec 31 2025 — S2-12275 — Tega Cay Tr... — Repair - Co... — 0.82 — 0.68 — +0.14 — $180.82/hr — $122.96 — $1.69 — $124.65
    2. Dec 31 2025 — S2-12275 — Tega Cay Tr... — Replace - B... — 1.20 — 1.10 — +0.10 — $163.58/hr — $179.94 — $246.42 — $426.36
    3. Dec 31 2025 — S2-12275 — Tega Cay Tr... — Diagnose - ... — 1.72 — 1.63 — +0.09 — $158.23/hr — $257.91 — $11.61 — $269.52
    4. Dec 31 2025 — S2-11876 — Linda's Truc... — Diagnose - ... — 1.15 — 1.15 — 0.00 — $149.95/hr — $172.44 — $0.00 — $172.44
    5. Dec 31 2025 — S2-11876 — Linda's Truc... — Diagnose - ... — 1.52 — 1.43 — +0.09 — $159.38/hr — $227.92 — $0.00 — $227.92
    6. Dec 31 2025 — S2-11876 — Linda's Truc... — Diagnose - ... — 0.50 — 0.38 — +0.12 — $197.32/hr — $74.98 — $0.00 — $74.98
    7. Dec 31 2025 — S2-11876 — Linda's Truc... — Diagnose - ... — 0.65 — 0.65 — 0.00 — $149.95/hr — $97.47 — $0.00 — $97.47
    8. Dec 30 2025 — S2-12214 — El Centro Tr... — Diagnose - ... — 1.52 — 1.52 — 0.00 — $149.95/hr — $227.92 — $0.00 — $227.92
    9. Dec 30 2025 — S2-12036 — Konchan's T... — Service - C... — 4.00 — 4.17 — -0.17 — $95.92/hr — $400.00 — $0.00 — $400.00
    10. A 10th line row (Dec 30 2025, S2-1221…, El Centro Tr…, Service - W…, about 1.50 / 1.43) half hidden behind the Totals row; not reliably readable.
- Totals — 20002.57 — 20308.02 — -305.45 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20
**Look:** Line rows have no chevron and a blank Technician cell; Invoice numbers and Customer names are blue (links); Customer and WO Line text cut with "..." (also "Diagnose - ..." with a space before the ellipsis). A Labor Delta of zero shows "0.00" in black with no sign; positive values green with "+", negative red with "-". Line-row Parts Earned of zero shows "$0.00". Subtotal bold on every row. Unassigned keeps its right chevron (collapsed).
**Differences from the caption:** "open the work order" (link behaviour) cannot be seen in a still image; the numbers are blue like links. Otherwise none.

### 18. expand-pinned.dc.html — New, no before exists — blob 28c7a5e0853ba0870edda3e9c085acb1
Caption: Scrolling down Brian Bonilla's lines, his name stays held under the headings. Its arrow collapses him.
**Words on screen (verbatim):**
- Tabs, chips, left menu (Order 2) and column headings as entry 17.
- Held row directly under the headings: down chevron, "Brian Bonilla" — no numbers in this held row.
- Under it, a line row half scrolled under the held row (Dec 1… 2025, S2-121…, Tega Cay Tr…, Diagnose - …, numbers cut through); not reliably readable.
- Line rows (Date — Invoice — Customer — WO Line — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Earned — Parts Earned — Subtotal):
  1. Dec 19 2025 — S2-12079 — Boynton Tru... — Replace - Li... — 1.50 — 0.67 — +0.83 — $369.30/hr — $247.43 — $135.90 — $383.33
  2. Dec 19 2025 — S2-12079 — Boynton Tru... — Diagnose - ... — 2.48 — 2.47 — +0.01 — $165.62/hr — $409.08 — $0.00 — $409.08
  3. Dec 19 2025 — S2-11148 — Vina Truck ... — Remove an... — 0.57 — 0.62 — -0.05 — $150.50/hr — $93.31 — $0.00 — $93.31
  4. Dec 18 2025 — S2-12089 — Fortress Mo... — Service - Po... — 3.00 — 2.06 — +0.94 — $240.22/hr — $494.85 — $0.00 — $494.85
  5. Dec 18 2025 — S2-11985 — Kholb Heav... — Diagnose - ... — 3.88 — 3.18 — +0.70 — $183.14/hr — $582.40 — $20.87 — $603.27
  6. Dec 18 2025 — S2-11794 — Northdale T... — Diagnose - ... — 3.62 — 3.43 — +0.19 — $158.26/hr — $542.82 — $0.00 — $542.82
  7. Dec 17 2025 — S2-11882 — De Witt He... — Service - El... — 3.50 — 3.50 — 0.00 — $100.00/hr — $350.00 — $0.00 — $350.00
  8. Dec 17 2025 — S2-11882 — De Witt He... — Service - Lo... — 0.00 — 0.20 — -0.20 — $0.00/hr — $0.00 — $0.00 — $0.00
  9. Dec 17 2025 — S2-11882 — De Witt He... — Diagnose - ... — 0.62 — 0.61 — +0.01 — $152.41/hr — $92.97 — $0.00 — $92.97
  10. Dec 17 2025 — S2-7510 — El Centro Tr... — Service - C... — 4.00 — 5.06 — -1.06 — $79.05/hr — $400.00 — $0.00 — $400.00
- Totals — 20002.57 — 20308.02 — -305.45 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20
**Look:** The held "Brian Bonilla" row sits fixed under the heading row on an opaque background, covering the line row scrolled beneath it; its chevron points down and sits slightly further left than the row chevrons in other images; the name text looks slightly lighter/semi-bold than the bold technician names elsewhere. A line with 0.00 estimated hours shows ELR "$0.00/hr" (not an em-dash). Invoice "S2-7510" is shorter (4 digits).
**Differences from the caption:** "Its arrow collapses him" is behaviour, not visible in a still. Otherwise none.

### 19. expand-pinned.dc.html — New, no before exists — blob 532da8fb1f751d81489ac60a79934c15
Caption: At the end of his lines, the next technician, Caleb Chavez, comes up under the held name.
**Words on screen (verbatim):**
- Tabs, chips, left menu (Order 2) and column headings as entry 17.
- Held row under the headings: down chevron, "Brian Bonilla" (no numbers).
- A line row half scrolled under the held row (Nov 0… 2025, S2-1187…, El Centro Tr…, Service - W…, values cut through); not reliably readable.
- Last line row of Brian Bonilla: Technician cell "Not clocked" — Date "Sep 05 2025" — Invoice "S2-9800" — Customer "Fairmont Tr..." — WO Line "Diagnose - ..." — Estimated Hrs 0.00 — Clocked Hrs 0.00 — Labor Delta 0.00 — ELR — (em-dash) — Labor Earned $0.00 — Parts Earned $0.00 — Subtotal $0.00
- Technician rows (collapsed) (Technician — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Earned — Parts Earned — Subtotal):
  1. Caleb Chavez — 1745.54 — 1666.66 — +78.88 — $153.27/hr — $255,448.85 — $129,697.57 — $385,146.42
  2. Cody Thomas — 1461.89 — 1505.87 — -43.98 — $147.28/hr — $221,786.71 — $169,967.97 — $391,754.68
  3. David Hayes — 1105.55 — 1063.76 — +41.79 — $157.92/hr — $167,989.15 — $51,784.69 — $219,773.84
  4. Debra Solis — 1238.22 — 1157.11 — +81.11 — $160.96/hr — $186,245.44 — $177,135.87 — $363,381.31
  5. Dennis Hernandez — 2217.07 — 2127.68 — +89.39 — $153.51/hr — $326,615.07 — $483,458.96 — $810,074.03
  6. Jonathan Hardy — 172.21 — 199.74 — -27.53 — $130.64/hr — $26,094.56 — $30,800.67 — $56,895.23
  7. Joshua Preston — 560.37 — 583.03 — -22.66 — $142.69/hr — $83,194.29 — $63,264.39 — $146,458.68
  8. Kiara Stevens — 568.82 — 576.80 — -7.98 — $146.22/hr — $84,341.94 — $60,639.02 — $144,980.96
  9. Kim Mclean — 697.85 — 694.21 — +3.64 — $155.72/hr — $108,105.46 — $84,220.79 — $192,326.25
- Totals — 20002.57 — 20308.02 — -305.45 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20
**Look:** "Not clocked" is small gray text in the Technician column of the line row (no pill, no color fill). On that line, Labor Delta "0.00" is black with no sign, ELR is an em-dash "—", money cells "$0.00", Subtotal "$0.00" bold. The held "Brian Bonilla" row is dark gray semi-bold (lighter than the bold names below) with a blue down chevron.
**Differences from the caption:** Caleb Chavez's row appears below Brian Bonilla's last line (the line tagged "Not clocked"), not directly "under the held name"; the held name is still at the top. Otherwise none.

### 20. expand-pinned.dc.html — New, no before exists — blob bcd53b0d3064234090e0e37a9de3ac83
Caption: Caleb Chavez's row pushes Brian Bonilla's held name up and off the top.
**Words on screen (verbatim):**
- Tabs, chips, left menu (Order 2) and column headings as entry 17.
- Directly under the headings: down chevron, "Brian Bonilla" (no numbers) in a short row whose top edge is pushed up against the heading line.
- Technician rows (collapsed) (Technician — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Earned — Parts Earned — Subtotal):
  1. Caleb Chavez — 1745.54 — 1666.66 — +78.88 — $153.27/hr — $255,448.85 — $129,697.57 — $385,146.42
  2. Cody Thomas — 1461.89 — 1505.87 — -43.98 — $147.28/hr — $221,786.71 — $169,967.97 — $391,754.68
  3. David Hayes — 1105.55 — 1063.76 — +41.79 — $157.92/hr — $167,989.15 — $51,784.69 — $219,773.84
  4. Debra Solis — 1238.22 — 1157.11 — +81.11 — $160.96/hr — $186,245.44 — $177,135.87 — $363,381.31
  5. Dennis Hernandez — 2217.07 — 2127.68 — +89.39 — $153.51/hr — $326,615.07 — $483,458.96 — $810,074.03
  6. Jonathan Hardy — 172.21 — 199.74 — -27.53 — $130.64/hr — $26,094.56 — $30,800.67 — $56,895.23
  7. Joshua Preston — 560.37 — 583.03 — -22.66 — $142.69/hr — $83,194.29 — $63,264.39 — $146,458.68
  8. Kiara Stevens — 568.82 — 576.80 — -7.98 — $146.22/hr — $84,341.94 — $60,639.02 — $144,980.96
  9. Kim Mclean — 697.85 — 694.21 — +3.64 — $155.72/hr — $108,105.46 — $84,220.79 — $192,326.25
  10. Kimberly Thornton — 689.27 — 708.64 — -19.37 — $150.59/hr — $106,710.64 — $73,605.88 — $180,316.52
  11. Marc Riggs — 396.78 — 408.18 — -11.40 — $149.02/hr — $60,825.58 — $80,228.24 — $141,053.82 (row bottom touches the Totals row)
- Totals — 20002.57 — 20308.02 — -305.45 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20
**Look:** The "Brian Bonilla" held row is partly pushed up (its text sits higher than in entries 18-19, close to the heading divider) with Caleb Chavez's row directly below it; no line rows visible. Name dark gray semi-bold.
**Differences from the caption:** The held name is pushed up but is still visible on screen, not yet off the top.

### 21. expand-unclocked.dc.html — New, no before exists — blob 4d564df364680a0dc2547e72fd55cc5c
Caption: Marc Riggs, S2-4443, Replace - Batteries (Jan 17 2025): nobody clocked it, so it is tagged Not clocked. Estimated 1.00, clocked 0.00, Labor Delta +1.00 in green, and ELR shows a dash.
**Words on screen (verbatim):**
- Tabs, chips, left menu (Order 2) and column headings as entry 17.
- Held row under the headings: down chevron, "Marc Riggs" (no numbers), then a thin empty strip/divider.
- Line rows (Technician cell — Date — Invoice — Customer — WO Line — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Earned — Parts Earned — Subtotal):
  1. (blank) — Jan 29 2025 — S2-4353 — Tega Cay Tr... — Service — 1.94 — 1.92 — +0.02 — $156.38/hr — $300.25 — $238.23 — $538.48
  2. (blank) — Jan 24 2025 — S2-4353 — Tega Cay Tr... — Diagnose - ... — 0.13 — 0.13 — 0.00 — $161.15/hr — $20.95 — $0.87 — $21.82
  3. Not clocked — Jan 20 2025 — S2-4443 — Franklin Par... — Sublet — 0.00 — 0.00 — 0.00 — — (em-dash) — $0.00 — $144.10 — $144.10
  4. (blank) — Jan 20 2025 — S2-4353 — Tega Cay Tr... — Diagnose — 0.00 — 0.31 — -0.31 — $0.00/hr — $0.00 — $0.00 — $0.00
  5. Not clocked — Jan 17 2025 — S2-4443 — Franklin Par... — Replace - B... — 1.00 — 0.00 — +1.00 — — (em-dash) — $154.95 — $310.14 — $465.09
  6. (blank) — Jan 17 2025 — S2-4353 — Tega Cay Tr... — Replace - L... — 0.75 — 0.36 — +0.39 — $322.81/hr — $116.21 — $4.09 — $120.30
  7. (blank) — Jan 17 2025 — S2-4353 — Tega Cay Tr... — Repair — 1.40 — 1.33 — +0.07 — $163.11/hr — $216.93 — $9.39 — $226.32
  8. (blank) — Jan 17 2025 — S2-4353 — Tega Cay Tr... — Service — 0.75 — 0.11 — +0.64 — $1,056.45/hr — $116.21 — $0.00 — $116.21
  9. (blank) — Jan 17 2025 — S2-4353 — Tega Cay Tr... — Diagnose a... — 0.40 — 0.40 — 0.00 — $154.95/hr — $61.98 — $0.00 — $61.98
  10. (blank) — Jan 16 2025 — S2-4353 — Tega Cay Tr... — Service — 1.00 — 1.00 — 0.00 — $154.44/hr — $154.44 — $0.00 — $154.44
- Totals — 20002.57 — 20308.02 — -305.45 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20
**Look:** "Not clocked" small gray text in the Technician column on two lines. Labor Delta "+1.00" green; "-0.31" red; "0.00" black. ELR em-dash on both "Not clocked" lines; "$0.00/hr" on the Jan 20 Diagnose line (0.00 estimated, 0.31 clocked). ELR "$1,056.45/hr" is the widest ELR value and still fits. Held "Marc Riggs" row dark gray semi-bold with blue down chevron.
**Differences from the caption:** The WO Line is shown truncated as "Replace - B..." (the full words "Replace - Batteries" are not on screen). Otherwise none.

### 22. expand-all.dc.html — New, no before exists — blob a0032ece7fa381415b1fc5468974729b
Caption: The double arrow in the heading row opens every technician, Unassigned first.
**Words on screen (verbatim):**
- Tabs, chips, left menu (Order 2) and column headings as entry 17, but the first heading icon is a blue double up-chevron (instead of the double down-chevron seen in other images).
- Rows:
  - Unassigned (expanded, down chevron) — 87.54 — 0.00 — +87.54 — — (em-dash) — $14,243.56 — $150,631.36 — $164,874.92
  - Line rows, every one tagged "Not clocked" in the Technician column (Date — Invoice — Customer — WO Line — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Earned — Parts Earned — Subtotal):
    1. Dec 31 2025 — S2-12307 — Dayton Truc... — Parts sale — 0.00 — 0.00 — 0.00 — — — $0.00 — $26.04 — $26.04
    2. Dec 31 2025 — S2-12305 — Oakmont Tr... — Quality cont... — 0.00 — 0.00 — 0.00 — — — $0.00 — $0.00 — $0.00
    3. Dec 31 2025 — S2-12301 — Tega Cay Tr... — Quality cont... — 0.00 — 0.00 — 0.00 — — — $0.00 — $0.00 — $0.00
    4. Dec 31 2025 — S2-12295 — Tega Cay Tr... — Quality cont... — 0.00 — 0.00 — 0.00 — — — $0.00 — $0.00 — $0.00
    5. Dec 31 2025 — S2-12275 — Tega Cay Tr... — Replace - R... — 0.00 — 0.00 — 0.00 — — — $0.00 — $7.10 — $7.10
    6. Dec 31 2025 — S2-12297 — Tega Cay Tr... — Quality cont... — 0.00 — 0.00 — 0.00 — — — $0.00 — $0.00 — $0.00
    7. Dec 31 2025 — S2-12294 — Tega Cay Tr... — Quality cont... — 0.00 — 0.00 — 0.00 — — — $0.00 — $0.00 — $0.00
    8. Dec 31 2025 — S2-12293 — Judsonia He... — Parts Sale — 0.00 — 0.00 — 0.00 — — — $0.00 — $27.99 — $27.99
    9. Dec 30 2025 — S2-12285 — Dover Diese... — Parts Sale — 0.00 — 0.00 — 0.00 — — — $0.00 — $1,379.55 — $1,379.55
    10. Dec 30 2025 — S2-11876 — Linda's Truc... — Service - A... — 0.00 — 0.00 — 0.00 — — — $0.00 — $0.00 — $0.00
    11. An 11th line (Not clocked, Dec 30 2025, S2-12214?, El Centro Tr…, Sublet - Ad…, …, about $720.0…) half hidden behind the Totals row; not reliably readable.
- Totals — 20002.57 — 20308.02 — -305.45 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20
**Look:** Heading icon changed to double up-chevron (collapse all). Every ELR on these lines is an em-dash "—". WO Line casing differs between rows ("Parts sale" vs "Parts Sale"). Only Unassigned's lines fit on screen; no other technician row is visible.
**Differences from the caption:** Only Unassigned is visible expanded; that every other technician is also open cannot be seen in this screenshot.

### 23. expand-shared.dc.html — New, no before exists — blob 145e032e2d2010eed40aeb2e01313e7e
Caption: S2-9800, Replace - Air tank drains, under Brian Bonilla: he clocked 0.80 of the 0.92 hours, so he gets 0.87 estimated hours, $130.98 labor and $27.53 parts.
**Words on screen (verbatim):**
- Tabs, chips, left menu (Order 2) and column headings as entry 17.
- Held row under the headings: down chevron, "Brian Bonilla" (no numbers), then a thin empty strip/divider.
- Line rows (Date — Invoice — Customer — WO Line — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Earned — Parts Earned — Subtotal):
  1. Dec 29 2025 — S2-12182 — Northdale T... — Diagnose - ... — 1.12 — 1.07 — +0.05 — $156.95/hr — $167.94 — $0.00 — $167.94
  2. Dec 29 2025 — S2-9800 — Fairmont Tr... — Replace - U... — 1.12 — 1.04 — +0.08 — $161.48/hr — $167.94 — $88.71 — $256.65
  3. Dec 29 2025 — S2-9800 — Fairmont Tr... — Repair - Sec... — 0.50 — 0.43 — +0.07 — $174.37/hr — $74.98 — $6.91 — $81.89
  4. Dec 29 2025 — S2-9800 — Fairmont Tr... — Diagnose - ... — 0.60 — 0.51 — +0.09 — $176.41/hr — $89.97 — $0.00 — $89.97
  5. (hovered) Dec 29 2025 — S2-9800 — Fairmont Tr... — Replace - Ai... — 0.87 — 0.80 — +0.07 — $163.72/hr — $130.98 — $27.53 — $158.51
  6. Dec 29 2025 — S2-9800 — Fairmont (rest covered by tooltip) — (WO Line covered by tooltip) — 0.50 — 0.27 — +0.23 — $277.70/hr — $74.98 — $23.83 — $98.81
  7. Dec 29 2025 — S2-9800 — Fairmont Tr... — Diagnose - ... — 0.85 — 0.85 — 0.00 — $149.95/hr — $127.46 — $0.00 — $127.46
  8. Dec 29 2025 — S2-9800 — Fairmont Tr... — Diagnose - ... — 0.50 — 0.38 — +0.12 — $197.32/hr — $74.98 — $0.00 — $74.98
  9. Dec 29 2025 — S2-9800 — Fairmont Tr... — Diagnose - ... — 0.20 — 0.20 — 0.00 — $149.40/hr — $29.88 — $0.00 — $29.88
  10. Dec 29 2025 — S2-9800 — Fairmont Tr... — Diagnose a... — 0.50 — 0.43 — +0.07 — $174.37/hr — $74.98 — $0.00 — $74.98
- Tooltip (dark gray box, white text) below the hovered WO Line cell: "Replace - Air tank drains".
- Totals — 20002.57 — 20308.02 — -305.45 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20
**Look:** The hovered row has a light-gray highlight across the full width. The tooltip shows the full WO Line text of the truncated cell; it sits below the cell and covers the next row's Customer and WO Line cells. No tag or marker on the row shows that it is shared.
**Differences from the caption:** The line's total of 0.92 clocked hours (all technicians) is not on screen; only Brian Bonilla's share (0.87 estimated, 0.80 clocked, $130.98, $27.53) is shown.

### 24. expand-shared.dc.html — New, no before exists — blob 8e08bfc1fa6eb265738d7b15ea52e335
Caption: The same line under Marcus Edwards: 0.12 clocked, so 0.13 hours, $18.97 labor and $3.99 parts. The two shares add back to the line exactly (1.00 hours, $149.95, $31.52).
**Words on screen (verbatim):**
- Tabs, chips, left menu (Order 2) and column headings as entry 17.
- Held row under the headings: down chevron, "Marcus Edwards" (no numbers), then a thin empty strip/divider.
- Line rows (Date — Invoice — Customer — WO Line — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Earned — Parts Earned — Subtotal):
  1. Dec 30 2025 — S2-11876 — Linda's Truc... — Service - Pe... — 1.50 — 1.45 — +0.05 — $155.12/hr — $224.93 — $303.30 — $528.23
  2. Dec 30 2025 — S2-11876 — Linda's Truc... — Service - Re... — 0.80 — 0.73 — +0.07 — $164.33/hr — $119.96 — $151.29 — $271.25
  3. Dec 29 2025 — S2-12147 — Schertz Mo... — Replace - Li... — 1.00 — 1.01 — -0.01 — $148.47/hr — $149.95 — $40.23 — $190.18
  4. Dec 29 2025 — S2-9800 — Fairmont Tr... — Replace - B... — 2.00 — 1.28 — +0.72 — $234.30/hr — $299.90 — $133.05 — $432.95
  5. (hovered) Dec 29 2025 — S2-9800 — Fairmont Tr... — Replace - Ai... — 0.13 — 0.12 — +0.01 — $158.08/hr — $18.97 — $3.99 — $22.96
  6. Dec 29 2025 — S2-9800 — Fairmont (rest covered by tooltip) — (covered) — 0.50 — 0.36 — +0.14 — $208.28/hr — $74.98 — $0.00 — $74.98
  7. Dec 29 2025 — S2-12182 — Northdale T... — Diagnose - ... — 0.76 — 0.76 — 0.00 — $150.24/hr — $114.18 — $0.00 — $114.18
  8. Dec 29 2025 — S2-12182 — Northdale T... — Service - W... — 0.04 — 0.04 — 0.00 — $141.50/hr — $5.66 — $2.76 — $8.42
  9. Dec 29 2025 — S2-12182 — Northdale T... — Diagnose - ... — 1.00 — 1.00 — 0.00 — $150.32/hr — $150.32 — $0.00 — $150.32
  10. Dec 29 2025 — S2-12176 — Wilmington... — Replace - C... — 1.38 — 1.36 — +0.02 — $152.15/hr — $206.93 — $40.02 — $246.95
- Tooltip below the hovered WO Line cell: "Replace - Air tank drains".
- Totals — 20002.57 — 20308.02 — -305.45 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20
**Look:** As entry 23 (hover highlight, dark tooltip covering the next row's Customer/WO Line).
**Differences from the caption:** The whole-line figures (1.00 hours, $149.95, $31.52) are not on screen anywhere; only Marcus Edwards's share is shown.

### 25. expand-negative.dc.html — New, no before exists — blob 7ff0576096362d0701635105324caf62
Caption: Lethbridge, Custom Nov 13 to Nov 14 2025: S3-11305 has a credited wiper blade with no technician. It shows under Unassigned as (-$19.09) parts and is taken off the totals.
**Words on screen (verbatim):**
- Tabs "Invoiced", "Completed" (selected). Left menu Order 2.
- Chips line 1: "Date: Custom", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates"; line 2: "Location: Staging Lethbri...".
- Column headings as entry 17.
- Held row under the headings: down chevron, "Unassigned" (no numbers), then a thin empty strip/divider.
- Line rows, every one tagged "Not clocked" in the Technician column (Date — Invoice — Customer — WO Line — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Labor Earned — Parts Earned — Subtotal):
  1. Nov 14 2025 — S3-11338 — Chapriatti's ... — Parts Sale — 0.00 — 0.00 — 0.00 — — — $0.00 — $375.00 — $375.00
  2. Nov 14 2025 — S3-11292 — Marshfield ... — Day in: Nov... — 0.00 — 0.00 — 0.00 — — — $0.00 — $0.00 — $0.00
  3. Nov 14 2025 — S3-11330 — Merritt Islan... — Quality cont... — 0.00 — 0.00 — 0.00 — — — $0.00 — $0.00 — $0.00
  4. Nov 14 2025 — S3-11321 — Elk City Hea... — Tire Sale — 0.00 — 0.00 — 0.00 — — — $0.00 — $816.61 — $816.61
  5. (hovered) Nov 13 2025 — S3-11305 — Hillview Tru... — CREDIT WI... — 0.00 — 0.00 — 0.00 — — — $0.00 — (-$19.09) — (-$19.09)
  6. Nov 13 2025 — S3-11301 — Fastway (rest covered by tooltip) — (covered) — 0.00 — 0.00 — 0.00 — — — $0.00 — $0.00 — $0.00
  7. Nov 13 2025 — S3-11303 — Gentry's Tru... — Computer s... — 0.00 — 0.00 — 0.00 — — — $0.00 — $0.00 — $0.00
  8. Nov 13 2025 — S3-11157 — Ogallala M... — Quality cont... — 0.00 — 0.00 — 0.00 — — — $0.00 — $0.00 — $0.00
  9. Nov 13 2025 — S3-11145 — Flagstaff M... — Recharge A... — 0.00 — 0.00 — 0.00 — — — $0.00 — $0.00 — $0.00
  10. Nov 13 2025 — S3-11294 — Marshfield ... — Wash Unit — 0.00 — 0.00 — 0.00 — — — $0.00 — $0.00 — $0.00
- Tooltip below the hovered WO Line cell: "CREDIT WIPER BLADE 22"".
- Totals — 113.21 — 103.90 — +9.31 — $120.43/hr — $12,512.94 — $11,464.67 — $23,977.61
**Look:** Negative amounts are written with parentheses and a minus sign, "(-$19.09)", in dark (not red) text; the Subtotal one is bold. Invoice numbers on this screen (S3-…) are dark/black text, not blue as in entries 17-24; Customer names are blue. Hovered row light-gray highlight; tooltip dark gray with white text covering the next row's Customer/WO Line. Totals Labor Delta "+9.31" green. Every ELR on the visible lines is an em-dash.
**Differences from the caption:** The Custom date range (Nov 13 to Nov 14 2025) is not shown on the chip — it reads only "Date: Custom"; "Lethbridge" shows as "Staging Lethbri..." (truncated). "Taken off the totals" cannot be confirmed from the screen (only the Totals row values are visible).

### 26. columns-select.dc.html — New, no before exists — blob e6d99d1f696c21ec2c6c6069b83b097e
Caption: Jobs and Billed Labor Rate start off. Labor Delta is on by default.
**Words on screen (verbatim):**
- Page as entry 3 (Completed, Date: Last year; chips line 1 "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates" (its chevron touches the panel edge); line 2 "Location: Staging Heavy D..."). Left menu Order 2.
- Column panel open under the column-picker icon (top right), a list of names each with a toggle switch at the right, top to bottom:
  - "Date" (on), "Invoice" (on), "Customer" (on), "WO Line" (on), "Jobs" (off), "Estimated Hrs" (on), "Clocked Hrs" (on), "Labor Delta" (on), "ELR" (on), "Billed Labor Rate" (off), then an 11th item cut off at the bottom of the panel (only the tops of letters, reads as "Labor Earned…"; its toggle is on).
  - "Technician" and "Subtotal" are not in the visible part of the list.
- Table headings visible left of the panel: (double chevron), "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned"; the Parts Earned and Subtotal headings are hidden under the panel. No Jobs or Billed Labor Rate column in the table.
- Rows visible: as entry 3 for Technician through Labor Earned; for rows from "Joshua Preston" down (below the panel) Parts Earned and Subtotal also show and match entry 3. Totals — 20002.57 — 20308.02 — -305.45 — $146.65/hr — $2,978,245.92 — $2,407,980.28 — $5,386,226.20.
**Look:** White panel with shadow, right-aligned under the column-picker icon, overlapping the Parts Earned/Subtotal columns of the first ten rows. "On" toggles: blue knob on the right with a light-blue track; "off" toggles: white knob on the left with a light-gray track. The list is cut at the bottom (scrollable, no scrollbar drawn). Small character fragments show at the panel's left edge on several rows (the edge of the "$" of the Parts Earned cells peeking out from under the panel).
**Differences from the caption:** none.

### 27. columns-select.dc.html — New, no before exists — blob 71c581324c17407216f5eb49ebf9cf6b
Caption: Jobs and Billed Labor Rate turned on.
**Words on screen (verbatim):**
- Column panel open: "Date" (on), "Invoice" (on), "Customer" (on), "WO Line" (on), "Jobs" (on), "Estimated Hrs" (on), "Clocked Hrs" (on), "Labor Delta" (on), "ELR" (on), "Billed Labor Rate" (on), then the cut-off 11th item (on).
- Table headings visible: (double chevron), "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Jobs", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Billed Labo" (cut by the panel); the rest hidden under the panel.
- Rows (Technician — Jobs — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — [Billed Labor Rate cells blank where visible]):
  1. Unassigned — 628 — 87.54 — 0.00 — +87.54 — — (em-dash)
  2. Brian Bonilla — 55 — 326.35 — 320.68 — +5.67 — $141.48/hr
  3. Caleb Chavez — 687 — 1745.54 — 1666.66 — +78.88 — $153.27/hr
  4. Cody Thomas — 309 — 1461.89 — 1505.87 — -43.98 — $147.28/hr
  5. David Hayes — 158 — 1105.55 — 1063.76 — +41.79 — $157.92/hr
  6. Debra Solis — 171 — 1238.22 — 1157.11 — +81.11 — $160.96/hr
  7. Dennis Hernandez — 408 — 2217.07 — 2127.68 — +89.39 — $153.51/hr
  8. Jonathan Hardy — 28 — 172.21 — 199.74 — -27.53 — $130.64/hr
  9. Joshua Preston — 174 — 560.37 — 583.03 — -22.66 — $142.69/hr — (blank) — "$:" (clipped) — $146,458.68
  10. Kiara Stevens — 117 — 568.82 — 576.80 — -7.98 — $146.22/hr — (blank) — "$:" (clipped) — $144,980.96
  11. Kim Mclean — 121 — 697.85 — 694.21 — +3.64 — $155.72/hr — (blank) — "$1(" (clipped) — $192,326.25
  12. A 12th row ("Kimberly Th…", Jobs about 153) half hidden behind the Totals row; not reliably readable.
- Totals — 1810 — 20002.57 — 20308.02 — -305.45 — $146.65/hr — (blank) — "$2,9" (clipped) — $5,386,226.20
**Look:** The table is now wider than the area: below the panel, a narrow clipped money column (only "$" and one or two digits visible) sits just left of Subtotal, which stays at the right edge in bold. Billed Labor Rate cells show nothing (blank) on every visible row and on Totals. Jobs values are whole numbers, right-aligned.
**Differences from the caption:** none.

### 28. columns-pinned.dc.html — New, no before exists — blob 92c944f975462e160f95c0f1fc33bfbc
Caption: With Jobs and Billed Labor Rate on, the table is wider than the screen and scrolls sideways.
**Words on screen (verbatim):**
- Page as entry 3 (Completed, Date: Last year, chips unchanged), no panel open. Left menu Order 2.
- Column headings: (double chevron), "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Jobs", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Billed Labor Rate", "Lab" (cut off, under Subtotal), "Subtotal".
- Rows (Technician — Jobs — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Billed Labor Rate — clipped Lab… column — Subtotal):
  1. Unassigned — 628 — 87.54 — 0.00 — +87.54 — — (em-dash) — (blank) — "$" — $164,874.92
  2. Brian Bonilla — 55 — 326.35 — 320.68 — +5.67 — $141.48/hr — (blank) — "$4" — $93,706.32
  3. Caleb Chavez — 687 — 1745.54 — 1666.66 — +78.88 — $153.27/hr — (blank) — "$2!" — $385,146.42
  4. Cody Thomas — 309 — 1461.89 — 1505.87 — -43.98 — $147.28/hr — (blank) — "$2" — $391,754.68
  5. David Hayes — 158 — 1105.55 — 1063.76 — +41.79 — $157.92/hr — (blank) — "$1(" — $219,773.84
  6. Debra Solis — 171 — 1238.22 — 1157.11 — +81.11 — $160.96/hr — (blank) — "$1!" — $363,381.31
  7. Dennis Hernandez — 408 — 2217.07 — 2127.68 — +89.39 — $153.51/hr — (blank) — "$3" — $810,074.03
  8. Jonathan Hardy — 28 — 172.21 — 199.74 — -27.53 — $130.64/hr — (blank) — "$" — $56,895.23
  9. Joshua Preston — 174 — 560.37 — 583.03 — -22.66 — $142.69/hr — (blank) — "$" — $146,458.68
  10. Kiara Stevens — 117 — 568.82 — 576.80 — -7.98 — $146.22/hr — (blank) — "$" — $144,980.96
  11. Kim Mclean — 121 — 697.85 — 694.21 — +3.64 — $155.72/hr — (blank) — "$1" — $192,326.25
  12. A 12th row ("Kimberly Th…") half hidden behind the Totals row; not reliably readable.
- Totals — 1810 — 20002.57 — 20308.02 — -305.45 — $146.65/hr — (blank) — "$2,9" — $5,386,226.20
**Look:** Subtotal stays at the right edge, bold, with the "Lab…" (Labor Earned) column clipped under it. The Billed Labor Rate column is empty (no value, no dash) on every row and on Totals. No horizontal scrollbar is drawn at the bottom of the table.
**Differences from the caption:** "Scrolls sideways" is not visible as a scrollbar; it is implied only by the clipped column under Subtotal.

### 29. columns-pinned.dc.html — New, no before exists — blob 02e94e27f375181e1466fd5b9bef4544
Caption: Scrolled right: the columns pass under Subtotal, which stays pinned and bold.
**Words on screen (verbatim):**
- Title, tabs, chips and left menu (Order 2) as entry 28.
- Column headings (scrolled right): "Invoice", "Customer", "WO Line", "Jobs", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Billed Labor Rate", "Labor Earned", "Parts Earned", "Subtotal". The double chevron, "Technician" and "Date" headings are scrolled out of view to the left.
- Rows (no technician names visible; Jobs — Estimated Hrs — Clocked Hrs — Labor Delta — ELR — Billed Labor Rate — Labor Earned — Parts Earned — Subtotal):
  1. 628 — 87.54 — 0.00 — +87.54 — — (em-dash) — (blank) — $14,243.56 — $150,631.36 — $164,874.92
  2. 55 — 326.35 — 320.68 — +5.67 — $141.48/hr — (blank) — $45,368.21 — $48,338.11 — $93,706.32
  3. 687 — 1745.54 — 1666.66 — +78.88 — $153.27/hr — (blank) — $255,448.85 — $129,697.57 — $385,146.42
  4. 309 — 1461.89 — 1505.87 — -43.98 — $147.28/hr — (blank) — $221,786.71 — $169,967.97 — $391,754.68
  5. 158 — 1105.55 — 1063.76 — +41.79 — $157.92/hr — (blank) — $167,989.15 — $51,784.69 — $219,773.84
  6. 171 — 1238.22 — 1157.11 — +81.11 — $160.96/hr — (blank) — $186,245.44 — $177,135.87 — $363,381.31
  7. 408 — 2217.07 — 2127.68 — +89.39 — $153.51/hr — (blank) — $326,615.07 — $483,458.96 — $810,074.03
  8. 28 — 172.21 — 199.74 — -27.53 — $130.64/hr — (blank) — $26,094.56 — $30,800.67 — $56,895.23
  9. 174 — 560.37 — 583.03 — -22.66 — $142.69/hr — (blank) — $83,194.29 — $63,264.39 — $146,458.68
  10. 117 — 568.82 — 576.80 — -7.98 — $146.22/hr — (blank) — $84,341.94 — $60,639.02 — $144,980.96
  11. 121 — 697.85 — 694.21 — +3.64 — $155.72/hr — (blank) — $108,105.46 — $84,220.79 — $192,326.25
  12. A 12th row (Jobs about 153) half hidden behind the Totals row; not reliably readable.
- Totals row (the word "Totals" is scrolled out of view): 1810 — 20002.57 — 20308.02 — -305.45 — $146.65/hr — (blank) — $2,978,245.92 — $2,407,980.28 — $5,386,226.20
**Look:** The Technician column (names, chevrons) and the "Totals" label scroll away with the other columns — only Subtotal stays fixed at the right. Billed Labor Rate column empty on every row and on Totals. Subtotal bold. No horizontal scrollbar drawn.
**Differences from the caption:** Not mentioned by the caption: the technician names and the "Totals" label are not pinned and are scrolled off screen, so no row on screen says which technician it belongs to. "Columns pass under Subtotal" is not visible in this end-scrolled state (all columns up to Parts Earned are fully shown).
