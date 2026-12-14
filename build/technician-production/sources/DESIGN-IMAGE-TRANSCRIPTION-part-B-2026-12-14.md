# Design image transcription — Technician Production design package, part B (entries 30–59) (2026-12-14)

Source list: `build/technician-production/sources/design-figures-2026-12-14.json` (60 entries; this file covers 0-based indexes 30 to 59 inclusive, 30 entries).
Images: `build/technician-production/sources/design-7XW1BTKe/blobs/<blob>.png`.
Transcribed 2026-12-14 by opening every image of the range with the Read tool; crops/zooms (Python PIL, 1.0x–2.5x) were read wherever text was small, partly hidden or colour/shape had to be confirmed (entries 30, 31, 32, 33, 34, 39, 49, 52, 54, 55, 58, 59). Nothing sampled or skipped; every image read in full.
What is recorded: on-screen words verbatim, look, and differences from the JSON caption. No interpretation against any specification.

Image sizes: all 1600x900 except entry 34 (1920x900), entries 36–37 (1521x1075, PDF page), entry 39 (2150x1521, PDF page), entry 54 (1439x810), entry 58 (390x844, phone).

Blob reuse and byte-identical files (md5 checked on all 60 blobs of the package):
- blob `d537b7dd29842527418d437280bf37fd` (entry 45, this half) is byte-identical to blob `a67b8b1f73f7b568f0bef3fe3dfbcd96` (entry 3, the other half): same md5 `7fc3a15a08d06a76c618732dd83e3770`. Transcribed here in full anyway.
- No other duplicate blobs anywhere in the 60-entry list; no blob is used twice in entries 30–59.

Common header on Technician Production screenshots (light mode, unless stated): blue square logo (white piston/wrench mark), "ShopHub" with chevron, top nav "Dashboard", "Work Orders", "Schedule", "Customers", "Parts", "Reports" (Reports selected, gray pill), search box "Search customers, work orders..." with "Ctrl" "K" key hints, stopwatch icon "Clock In", bell icon, location pill "Staging Heavy Duty - 9919" with dark round avatar "AS".

Common left sidebar (Technician Production screenshots, unless stated): section "LABOR": "Timesheet Activities" (clock icon); "PERFORMANCE": "Sales", "Technician Efficiency", "Advisor Analysis", "Shop Efficiency", "Work In Progress", "Technician Utilization", "Sales By Customer", "Sales By Representative", "Technician Production" (selected: blue text, blue crossed-tools icon); "PARTS": "Parts Velocity", "Inventory Value"; "FINANCE": "Sales Tax Collected"; "ACCOUNTS RECEIVABLE": "A/R Aging Summary", "A/R Aging Detail", "A/R Aging Collection"; "ACCOUNTS PAYABLE": "A/P Aging Summary", "A/P Aging Detail", "A/P Unpaid Invoices". Section titles are small gray capitals.

Common page frame (Technician Production): title "Technician Production" with a circled "i" info icon; top right a horizontal three-dot "⋯" button and a column-picker icon (rectangle split into three vertical bars). Tabs "Invoiced" and "Completed" ("Completed" selected: blue text with blue underline). Filter chips are light-blue rounded pills with blue text, a leading icon and a trailing chevron: calendar icon "Date: …", clock icon "Hours: …", list-with-x icon "Lines: …", person icon "Technician: …", tag icon "Labor Rate: …", location-pin icon "Location: …" (Location wraps to a second row at 1600 px). In the chip text the value (after the colon) looks heavier than the label. Table: first header cell is a small blue double-chevron (expand/collapse all) icon; technician rows start with a small blue "›" chevron (collapsed) or "⌄" (expanded); technician names bold; number columns right-aligned; Labor Delta positive values green with "+", negative values red with "-", zero values plain "0.00" black; Subtotal column bold; ELR shows a long dash "—" (em-dash) when there is no rate; a "Totals" row is pinned at the bottom of the viewport and the next table row is partly hidden behind it (unreadable, noted per image). Light gray page background, thin gray row dividers. Recorded once here; per image only differences are noted.

---

### 30. columns-location.dc.html — New, no before exists — blob fe90cd5418feb47e903544e2b64b4ba8
Caption: Both locations selected: a Location column appears after WO Line, the table scrolls sideways and Subtotal stays pinned.
**Words on screen (verbatim):**
- Common header, sidebar, page frame. Tabs "Invoiced", "Completed" (selected).
- Chips: "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates", second row "Location: All locations".
- Column headers left to right: [expand-all icon], "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Location", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Subtotal".
- Rows (Technician | Estimated Hrs | Clocked Hrs | Labor Delta | ELR | Labor Earned | Subtotal); Date, Invoice, Customer, WO Line, Location cells are blank on technician rows:
  1. Unassigned | 168.60 | 0.00 | +168.60 | — | $23,748.73 | $249,806.61
  2. Adrian Franco | 1584.31 | 1221.16 | +363.15 | $168.18/hr | $205,374.03 | $351,636.16
  3. Alexis Thomas | 1186.22 | 1108.15 | +78.07 | $149.16/hr | $165,291.85 | $300,265.05
  4. Austin Brown | 650.88 | 631.66 | +19.22 | $126.12/hr | $79,661.99 | $132,047.00
  5. Brian Bonilla | 326.35 | 320.68 | +5.67 | $141.48/hr | $45,368.21 | $93,706.32
  6. Caleb Chavez | 1745.54 | 1666.66 | +78.88 | $153.27/hr | $255,448.85 | $385,146.42
  7. Cameron Ray | 321.94 | 290.52 | +31.42 | $150.88/hr | $43,832.56 | $86,118.57
  8. Cody Thomas | 1461.89 | 1505.87 | -43.98 | $147.28/hr | $221,786.71 | $391,754.68
  9. Daniel Williams | 1604.32 | 1508.97 | +95.35 | $129.38/hr | $195,228.77 | $351,676.30
  10. David Hayes | 1105.55 | 1063.76 | +41.79 | $157.92/hr | $167,989.15 | $219,773.84
  11. Deborah Miller | 11.08 | 8.90 | +2.18 | $101.41/hr | $902.58 | $1,359.16
  12. a 12th row (name looks like "Debra Solis") is cut off behind the Totals row; its numbers are not reliably readable.
- Totals | 30660.42 | 30011.95 | +648.47 | $145.95/hr | $4,380,241.45 | $7,873,507.59
**Look:**
- Light mode. Sort arrow ▲ (up, small dark triangle) beside "Technician"; no arrow on other headers. Expand-all icon is a double chevron pointing down. All technician rows collapsed (› chevrons).
- "Location" column sits between "WO Line" and "Estimated Hrs". No "Parts Earned" column is visible.
- Totals row bold; +648.47 green. Negative -43.98 red; all other deltas green.
- No horizontal scrollbar visible at the bottom of the table in this capture; Subtotal is the right-most visible column.
**Differences from the caption:**
- The caption says the table scrolls sideways and Subtotal stays pinned; the image shows no horizontal scrollbar and no visible sign of sideways scrolling or pinning (Subtotal is simply the last column on screen). No "Parts Earned" column is visible (it appears in other boards, e.g. entries 32–35).

### 31. columns-location.dc.html — New, no before exists — blob 2b62a8f173a4e4ee06b8b453e0600c0e
Caption: Each line shows its location. Invoice numbers from the other location (S3-) are plain text; they open from that location only.
**Words on screen (verbatim):**
- Same chips and headers as entry 30 (Location: All locations; Location column present).
- Unassigned expanded (⌄): Unassigned | 168.60 | 0.00 | +168.60 | — | $23,748.73 | $249,806.61
- Line rows (Technician | Date | Invoice | Customer | WO Line | Location | Estimated Hrs | Clocked Hrs | Labor Delta | ELR | Labor Earned | Subtotal):
  1. Not clocked | Dec 31 2025 | S2-12307 | Dayton Truc… | Parts sale | Staging Heavy … | 0.00 | 0.00 | 0.00 | — | $0.00 | $26.04
  2. Not clocked | Dec 31 2025 | S2-12305 | Oakmont Tr… | Quality con… | Staging Heavy … | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00
  3. Not clocked | Dec 31 2025 | S3-12289 | Interlochen … | Quality con… | Staging Lethbri… | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00
  4. Not clocked | Dec 31 2025 | S3-12302 | Crown Poin… | Quality con… | Staging Lethbri… | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00
  5. Not clocked | Dec 31 2025 | S2-12301 | Tega Cay Tr… | Quality con… | Staging Heavy … | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00
  6. Not clocked | Dec 31 2025 | S2-12295 | Tega Cay Tr… | Quality con… | Staging Heavy … | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00
  7. Not clocked | Dec 31 2025 | S2-12275 | Tega Cay Tr… | Replace - … | Staging Heavy … | 0.00 | 0.00 | 0.00 | — | $0.00 | $7.10
  8. Not clocked | Dec 31 2025 | S2-12297 | Tega Cay Tr… | Quality con… | Staging Heavy … | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00
  9. Not clocked | Dec 31 2025 | S3-12289 | Interlochen … | Perform tir… | Staging Lethbri… | 1.00 | 0.00 | +1.00 | — | $120.00 | $120.00
  10. Not clocked | Dec 31 2025 | S3-12289 | Interlochen … | Replace - f… | Staging Lethbri… | 1.00 | 0.00 | +1.00 | — | $149.95 | $289.30
  11. an 11th line is cut off behind Totals (appears to be "Not clocked", "Dec 31 2025", an S2- number, "Tega Cay Tr…", "Quality con…", "Staging Heavy…", zeros; not reliably readable).
- Totals | 30660.42 | 30011.95 | +648.47 | $145.95/hr | $4,380,241.45 | $7,873,507.59
**Look:**
- "Not clocked" is small gray text in the Technician column of each line (smaller than other cell text), indented under the technician name.
- Invoice numbers starting "S2-" are blue (link colour); "S3-" numbers are plain black text. Customer names are blue on every line, including the S3- lines.
- Customer, WO Line and Location cells are cut with "…".
- Line-level Labor Delta zeros are plain black; "+1.00" green. Subtotal bold on lines.
**Differences from the caption:**
- The caption says S3- invoice numbers open from that location only; the image only shows them as plain (non-blue) text and gives no evidence of what opens where. Otherwise none.

### 32. columns-sort.dc.html — New, no before exists — blob 049e1d2c109715d469bdd625bb49bda4
Caption: First click on Subtotal: high to low. Unassigned stays on top.
**Words on screen (verbatim):**
- Chips: "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates", "Location: Staging Heavy D…".
- Column headers: [expand-all icon], "Technician", "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal" (▼).
- Rows (Technician | Estimated Hrs | Clocked Hrs | Labor Delta | ELR | Labor Earned | Parts Earned | Subtotal):
  1. Unassigned | 87.54 | 0.00 | +87.54 | — | $14,243.56 | $150,631.36 | $164,874.92
  2. Dennis Hernandez | 2217.07 | 2127.68 | +89.39 | $153.51/hr | $326,615.07 | $483,458.96 | $810,074.03
  3. Shelly Medina | 1766.19 | 1879.13 | -112.94 | $137.53/hr | $258,437.09 | $166,750.01 | $425,187.10
  4. Cody Thomas | 1461.89 | 1505.87 | -43.98 | $147.28/hr | $221,786.71 | $169,967.97 | $391,754.68
  5. Marcus Edwards | 1611.23 | 1809.75 | -198.52 | $131.30/hr | $237,621.99 | $150,315.77 | $387,937.76
  6. Caleb Chavez | 1745.54 | 1666.66 | +78.88 | $153.27/hr | $255,448.85 | $129,697.57 | $385,146.42
  7. Debra Solis | 1238.22 | 1157.11 | +81.11 | $160.96/hr | $186,245.44 | $177,135.87 | $363,381.31
  8. William Carey | 1385.92 | 1496.04 | -110.12 | $140.43/hr | $210,085.44 | $150,726.67 | $360,812.11
  9. Victoria Chapman | 1406.30 | 1294.18 | +112.12 | $165.57/hr | $214,280.95 | $127,366.09 | $341,647.04
  10. Russell Lowery | 1212.70 | 1286.12 | -73.42 | $138.72/hr | $178,414.74 | $112,805.54 | $291,220.28
  11. David Hayes | 1105.55 | 1063.76 | +41.79 | $157.92/hr | $167,989.15 | $51,784.69 | $219,773.84
  12. a 12th row (looks like "Kim Mclean", 697.85 / 694.21 / +3.64 …) is cut off behind Totals.
- Totals | 20002.57 | 20308.02 | -305.45 | $146.65/hr | $2,978,245.92 | $2,407,980.28 | $5,386,226.20
**Look:**
- Sort arrow ▼ (down, small dark triangle) beside "Subtotal"; no arrow beside "Technician". No Location column (single location selected).
- Totals Labor Delta -305.45 red. Negative deltas red, positive green.
**Differences from the caption:** none.

### 33. columns-sort.dc.html — New, no before exists — blob 6493ec6b7011e8a41f8272d2afaf6e17
Caption: Second click: low to high. Unassigned still stays on top.
**Words on screen (verbatim):**
- Chips and headers as entry 32, but "Subtotal" carries ▲.
- Rows (Technician | Estimated Hrs | Clocked Hrs | Labor Delta | ELR | Labor Earned | Parts Earned | Subtotal):
  1. Unassigned | 87.54 | 0.00 | +87.54 | — | $14,243.56 | $150,631.36 | $164,874.92
  2. Zachary Webster | 0.00 | 0.00 | 0.00 | — | $0.03 | $0.00 | $0.03
  3. Shannon Schmitt | 0.50 | 0.40 | +0.10 | $187.45/hr | $74.98 | $117.54 | $192.52
  4. Jonathan Hardy | 172.21 | 199.74 | -27.53 | $130.64/hr | $26,094.56 | $30,800.67 | $56,895.23
  5. Brian Bonilla | 326.35 | 320.68 | +5.67 | $141.48/hr | $45,368.21 | $48,338.11 | $93,706.32
  6. Vanessa Fletcher | 600.65 | 775.83 | -175.18 | $99.54/hr | $77,224.26 | $40,159.52 | $117,383.78
  7. Marc Riggs | 396.78 | 408.18 | -11.40 | $149.02/hr | $60,825.58 | $80,228.24 | $141,053.82
  8. Kiara Stevens | 568.82 | 576.80 | -7.98 | $146.22/hr | $84,341.94 | $60,639.02 | $144,980.96
  9. Joshua Preston | 560.37 | 583.03 | -22.66 | $142.69/hr | $83,194.29 | $63,264.39 | $146,458.68
  10. Samantha Gibson | 751.62 | 754.21 | -2.59 | $152.66/hr | $115,136.98 | $55,965.62 | $171,102.60
  11. Kimberly Thornton | 689.27 | 708.64 | -19.37 | $150.59/hr | $106,710.64 | $73,605.88 | $180,316.52
  12. a 12th row is cut off behind Totals; the visible fragments look the same as in entry 32 ("Kim Mclean…", 697.85, 694.21, +3.64, $155.72/hr …).
- Totals | 20002.57 | 20308.02 | -305.45 | $146.65/hr | $2,978,245.92 | $2,407,980.28 | $5,386,226.20
**Look:**
- Sort arrow ▲ (up) beside "Subtotal". Zachary Webster delta "0.00" plain black, ELR "—".
**Differences from the caption:** none. (The half-hidden last row shows the same fragments as in entry 32; if it is Kim Mclean, $192,326.25 follows $180,316.52, which fits low-to-high order.)

### 34. columns-customer-width.dc.html — After — blob 4041aaf26b038cd888cf6152267198f9
Caption: At a 1920 pixel wide window, with Date: Last year and every technician expanded, the Customer column is 190 pixels wide, so long names such as Tega Cay Truck & Trailer Repair show more before they cut off. When WO Line is shown, Customer starts at 98 pixels and takes spare width first, up to 190 pixels, before WO Line grows. The window width at which the table starts to scroll sideways is unchanged. Before this change, Customer stayed at 98 pixels and WO Line took all the spare width.
**Words on screen (verbatim):**
- Header (1920 wide): same words; search box is further right and reads "Search customers, work orders, …".
- Sidebar order differs: "PERFORMANCE": "Sales", "Technician Efficiency", "Technician Production" (selected, blue, with a blue briefcase/clipboard-style icon), "Technician Utilization", "Advisor Analysis", "Shop Efficiency", "Work In Progress", "Sales By Customer", "Sales By Representative". Rest of sidebar as common.
- Tabs "Invoiced", "Completed" sit on the same row as all six chips: "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates", "Location: Staging Heavy D…".
- Column headers: [collapse-all icon], "Technician" (▲), "Date", "Work Order", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal".
- Unassigned (expanded ⌄) | 87.54 | 0.00 | +87.54 | — | $14,243.56 | $150,631.36 | $164,874.92
- Lines (Technician | Date | Work Order | Customer | WO Line | Est | Clocked | Delta | ELR | Labor Earned | Parts Earned | Subtotal):
  1. Not clocked | Dec 31 2025 | S2-12307 | Dayton Truck & Trailer Rep… | Parts sale | 0.00 | 0.00 | 0.00 | — | $0.00 | $26.04 | $26.04
  2. Not clocked | Dec 31 2025 | S2-12305 | Oakmont Trailer & Suspens… | Quality control check over | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  3. Not clocked | Dec 31 2025 | S2-12301 | Tega Cay Truck & Trailer R… | Quality control check over | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  4. Not clocked | Dec 31 2025 | S2-12295 | Tega Cay Truck & Trailer R… | Quality control check over | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  5. Not clocked | Dec 31 2025 | S2-12275 | Tega Cay Truck & Trailer R… | Replace - Rad Cap | 0.00 | 0.00 | 0.00 | — | $0.00 | $7.10 | $7.10
  6. Not clocked | Dec 31 2025 | S2-12297 | Tega Cay Truck & Trailer R… | Quality control check over | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  7. Not clocked | Dec 31 2025 | S2-12294 | Tega Cay Truck & Trailer R… | Quality control check over | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  8. Not clocked | Dec 31 2025 | S2-12293 | Judsonia Heavy Duty Truck… | Parts Sale | 0.00 | 0.00 | 0.00 | — | $0.00 | $27.99 | $27.99
  9. Not clocked | Dec 30 2025 | S2-12285 | Dover Diesel Services LLC | Parts Sale | 0.00 | 0.00 | 0.00 | — | $0.00 | $1,379.55 | $1,379.55
  10. Not clocked | Dec 30 2025 | S2-11876 | Linda's Truck & Trailer Rep… | Service - Adjust tire pressures | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  11. Not clocked | Dec 30 2025 | S2-12214 | El Centro Truck Repair | Sublet - Axle 2 right inner tire | 0.00 | 0.00 | 0.00 | — | $0.00 | $720.02 | $720.02
  12. Not clocked | Dec 30 2025 | S2-12274 | West Odessa Diesel & Flee… | Parts sale | 0.00 | 0.00 | 0.00 | — | $0.00 | $590.83 | $590.83
- Totals | 20002.57 | 20307.80 | -305.23 | $146.66/hr | $2,978,245.92 | $2,407,980.28 | $5,386,226.20
**Look:**
- Light mode, 1920 px wide; no row is half-hidden behind Totals (the last line ends right above it).
- Customer column measures about 190 px (header "Customer" at x≈643 to "WO Line" at x≈833); WO Line texts are shown in full.
- Expand/collapse-all icon is a double chevron pointing UP inside a light highlighted box (all expanded). Sort ▲ on Technician.
- Work order numbers and customer names blue.
- Totals Labor Delta -305.23 red.
**Differences from the caption:**
- The caption does not mention it, but the third header reads "Work Order" here, while the other 1600-px boards of the same Completed tab read "Invoice".
- Totals differ slightly from the other "Last year / Staging Heavy D…" boards (Clocked 20307.80 vs 20308.02, Delta -305.23 vs -305.45, ELR $146.66/hr vs $146.65/hr).
- The sidebar order and the Technician Production icon differ from all other boards.
- The caption's "Before this change" (Customer 98 px) and "scroll width unchanged" claims cannot be seen in a single After image.

### 35. exports-menu.dc.html — New, no before exists — blob 26bda3cf38b9d50b2b37e5964e42702e
Caption: The three-dot menu: Download Summary or Expanded View, as PDF or CSV.
**Words on screen (verbatim):**
- Open menu under "⋯" (white card with shadow), four items top to bottom: "Download Summary (PDF)", "Download Expanded View (PDF)", "Download Summary (CSV)", "Download Expanded View (CSV)".
- Chips: "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All la…" (covered by the menu), "Location: Staging Heavy D…".
- Headers: [expand-all], "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor…" (covered), [Parts Earned covered], "Subtotal".
- Rows (Technician | Est | Clocked | Delta | ELR | Labor Earned | Parts Earned | Subtotal):
  1. Unassigned | 87.54 | 0.00 | +87.54 | — | $14,243.56 | $150,631.36 | $164,874.92
  2. Brian Bonilla | 326.35 | 320.68 | +5.67 | $141.48/hr | $45,368.21 | $48,338.11 | $93,706.32
  3. Caleb Chavez | 1745.54 | 1666.66 | +78.88 | $153.27/hr | $255,448.85 | $129,697.57 | $385,146.42
  4. Cody Thomas | 1461.89 | 1505.87 | -43.98 | $147.28/hr | $221,786.71 | $169,967.97 | $391,754.68
  5. David Hayes | 1105.55 | 1063.76 | +41.79 | $157.92/hr | $167,989.15 | $51,784.69 | $219,773.84
  6. Debra Solis | 1238.22 | 1157.11 | +81.11 | $160.96/hr | $186,245.44 | $177,135.87 | $363,381.31
  7. Dennis Hernandez | 2217.07 | 2127.68 | +89.39 | $153.51/hr | $326,615.07 | $483,458.96 | $810,074.03
  8. Jonathan Hardy | 172.21 | 199.74 | -27.53 | $130.64/hr | $26,094.56 | $30,800.67 | $56,895.23
  9. Joshua Preston | 560.37 | 583.03 | -22.66 | $142.69/hr | $83,194.29 | $63,264.39 | $146,458.68
  10. Kiara Stevens | 568.82 | 576.80 | -7.98 | $146.22/hr | $84,341.94 | $60,639.02 | $144,980.96
  11. Kim Mclean | 697.85 | 694.21 | +3.64 | $155.72/hr | $108,105.46 | $84,220.79 | $192,326.25
  12. "Kimberly Thornton" row cut off behind Totals.
- Totals | 20002.57 | 20308.02 | -305.45 | $146.65/hr | $2,978,245.92 | $2,407,980.28 | $5,386,226.20
**Look:**
- Menu drops from the "⋯" button, right-aligned, overlapping the Labor Rate chip and the Labor Earned / Parts Earned headers. Items plain dark text, no icons, no dividers.
**Differences from the caption:** none.

### 36. exports-pdf.dc.html — New, no before exists — blob b4b69131db1f422116eb84e6b28a51b4
Caption: Completed tab, Last year: filters in the header, the same columns and colors as the screen.
**Words on screen (verbatim):** (PDF page, white)
- "Technician Production Report"
- "Staging Foothills Group Inc"
- "Staging Heavy Duty - 9919"
- "Date Range: Jan 1, 2025 - Dec 31, 2025"
- "Tab: Completed"
- "Hours: Estimated time"
- "Lines: All lines"
- "Locations: Staging Heavy Duty - 9919"
- Logo top right: "ShopView" wordmark.
- Column headers: "Technician", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal".
- Rows:
  1. Unassigned | 87.54 | 0.00 | +87.54 | — | $14,243.56 | $150,631.36 | $164,874.92
  2. Brian Bonilla | 326.35 | 320.68 | +5.67 | $141.48/hr | $45,368.21 | $48,338.11 | $93,706.32
  3. Caleb Chavez | 1745.54 | 1666.66 | +78.88 | $153.27/hr | $255,448.85 | $129,697.57 | $385,146.42
  4. Cody Thomas | 1461.89 | 1505.87 | -43.98 | $147.28/hr | $221,786.71 | $169,967.97 | $391,754.68
  5. David Hayes | 1105.55 | 1063.76 | +41.79 | $157.92/hr | $167,989.15 | $51,784.69 | $219,773.84
  6. Debra Solis | 1238.22 | 1157.11 | +81.11 | $160.96/hr | $186,245.44 | $177,135.87 | $363,381.31
  7. Dennis Hernandez | 2217.07 | 2127.68 | +89.39 | $153.51/hr | $326,615.07 | $483,458.96 | $810,074.03
  8. Jonathan Hardy | 172.21 | 199.74 | -27.53 | $130.64/hr | $26,094.56 | $30,800.67 | $56,895.23
  9. Joshua Preston | 560.37 | 583.03 | -22.66 | $142.69/hr | $83,194.29 | $63,264.39 | $146,458.68
  10. Kiara Stevens | 568.82 | 576.80 | -7.98 | $146.22/hr | $84,341.94 | $60,639.02 | $144,980.96
  11. Kim Mclean | 697.85 | 694.21 | +3.64 | $155.72/hr | $108,105.46 | $84,220.79 | $192,326.25
  12. Kimberly Thornton | 689.27 | 708.64 | -19.37 | $150.59/hr | $106,710.64 | $73,605.88 | $180,316.52
  13. Marc Riggs | 396.78 | 408.18 | -11.40 | $149.02/hr | $60,825.58 | $80,228.24 | $141,053.82
  14. Marcus Edwards | 1611.23 | 1809.75 | -198.52 | $131.30/hr | $237,621.99 | $150,315.77 | $387,937.76
  15. Russell Lowery | 1212.70 | 1286.12 | -73.42 | $138.72/hr | $178,414.74 | $112,805.54 | $291,220.28
  16. Samantha Gibson | 751.62 | 754.21 | -2.59 | $152.66/hr | $115,136.98 | $55,965.62 | $171,102.60
- Footer: "Software Powered by ShopView" (centre), "Page 1 of 2" (right).
**Look:**
- Title large bold dark gray; company name larger regular; filter labels ("Date Range:", "Tab:", "Hours:", "Lines:", "Locations:") bold, values regular.
- Logo: "ShopView" in blue/gray italic wordmark with a piston mark in the "o".
- Zebra striping (every other row very light blue-gray). Technician names semi-bold; numbers right-aligned; Labor Delta green for +, red for -; Subtotal NOT bold (plain) in the PDF. ELR "—" for Unassigned. No expand chevrons, no Totals row on this page.
**Differences from the caption:**
- The header lists Date Range, Tab, Hours, Lines and Locations only; there is no Technician line and no Labor Rate line. Columns Date / Invoice / Customer / WO Line from the screen are not in the Summary PDF. Subtotal is not bold as it is on screen.

### 37. exports-pdf.dc.html — New, no before exists — blob 35a02fdb54af61f4877c2e035ee060ab
Caption: Invoiced tab: Labor Invoiced and Parts Invoiced.
**Words on screen (verbatim):** (PDF page, same layout as entry 36)
- "Technician Production Report", "Staging Foothills Group Inc", "Staging Heavy Duty - 9919", "Date Range: Jan 1, 2025 - Dec 31, 2025", "Tab: Invoiced", "Hours: Estimated time", "Lines: All lines", "Locations: Staging Heavy Duty - 9919", "ShopView" logo.
- Column headers: "Technician", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Invoiced", "Parts Invoiced", "Subtotal".
- Rows:
  1. Unassigned | 86.04 | 0.00 | +86.04 | — | $14,018.63 | $135,785.63 | $149,804.26
  2. Brian Bonilla | 300.19 | 293.01 | +7.18 | $142.30/hr | $41,695.14 | $47,706.87 | $89,402.01
  3. Caleb Chavez | 1743.44 | 1664.87 | +78.57 | $153.34/hr | $255,298.89 | $129,697.57 | $384,996.46
  4. Cody Thomas | 1433.07 | 1477.53 | -44.46 | $147.18/hr | $217,463.33 | $168,706.34 | $386,169.67
  5. David Hayes | 1105.55 | 1063.76 | +41.79 | $157.92/hr | $167,989.15 | $51,784.69 | $219,773.84
  6. Debra Solis | 1208.12 | 1132.10 | +76.02 | $160.53/hr | $181,731.89 | $175,999.74 | $357,731.63
  7. Dennis Hernandez | 2178.04 | 2092.40 | +85.64 | $153.38/hr | $320,941.57 | $469,193.35 | $790,134.92
  8. Jonathan Hardy | 172.21 | 199.74 | -27.53 | $130.64/hr | $26,094.56 | $30,800.67 | $56,895.23
  9. Joshua Preston | 531.51 | 557.93 | -26.42 | $141.63/hr | $79,016.98 | $61,511.09 | $140,528.07
  10. Kiara Stevens | 568.82 | 576.80 | -7.98 | $146.22/hr | $84,341.94 | $60,639.02 | $144,980.96
  11. Kim Mclean | 700.15 | 694.21 | +5.94 | $156.24/hr | $108,461.85 | $84,228.07 | $192,689.92
  12. Kimberly Thornton | 642.13 | 645.82 | -3.69 | $154.39/hr | $99,708.88 | $70,626.87 | $170,335.75
  13. Marc Riggs | 396.78 | 408.18 | -11.40 | $149.02/hr | $60,825.58 | $80,228.24 | $141,053.82
  14. Marcus Edwards | 1568.07 | 1763.04 | -194.97 | $131.11/hr | $231,150.82 | $145,316.13 | $376,466.95
  15. Russell Lowery | 1174.27 | 1252.41 | -78.14 | $137.97/hr | $172,800.90 | $109,101.11 | $281,902.01
  16. Samantha Gibson | 730.54 | 732.48 | -1.94 | $152.87/hr | $111,976.69 | $54,975.07 | $166,951.76
- Footer: "Software Powered by ShopView", "Page 1 of 2".
**Look:** same as entry 36 (zebra rows, green/red deltas, no Totals row on page 1, Subtotal not bold).
**Differences from the caption:** none.

### 38. exports-csv.dc.html — New, no before exists — blob 323432e732c4676b77110529c0d94892
Caption: Summary CSV shown as a grid: filter lines on top, then plain numbers with no $ or /hr. ELR is blank where there are no clocked hours.
**Words on screen (verbatim):** (spreadsheet grid, columns A–H, rows 1–29)
- 1: "Date Range: Jan 1, 2025 - Dec :" (cut by column width)
- 2: "Tab: Completed"
- 3: "Hours: Estimated time"
- 4: "Lines: All lines"
- 5: "Locations: Staging Heavy Duty" (cut by column width)
- 6: "Technician" | "Estimated Hrs" | "Clocked Hrs" | "Labor Delta" | "ELR" | "Labor Earned" | "Parts Earned" | "Subtotal"
- 7: Unassigned | 87.54 | 0.00 | +87.54 | (blank) | 14243.56 | 150631.36 | 164874.92
- 8: Brian Bonilla | 326.35 | 320.68 | +5.67 | 141.48 | 45368.21 | 48338.11 | 93706.32
- 9: Caleb Chavez | 1745.54 | 1666.66 | +78.88 | 153.27 | 255448.85 | 129697.57 | 385146.42
- 10: Cody Thomas | 1461.89 | 1505.87 | -43.98 | 147.28 | 221786.71 | 169967.97 | 391754.68
- 11: David Hayes | 1105.55 | 1063.76 | +41.79 | 157.92 | 167989.15 | 51784.69 | 219773.84
- 12: Debra Solis | 1238.22 | 1157.11 | +81.11 | 160.96 | 186245.44 | 177135.87 | 363381.31
- 13: Dennis Hernandez | 2217.07 | 2127.68 | +89.39 | 153.51 | 326615.07 | 483458.96 | 810074.03
- 14: Jonathan Hardy | 172.21 | 199.74 | -27.53 | 130.64 | 26094.56 | 30800.67 | 56895.23
- 15: Joshua Preston | 560.37 | 583.03 | -22.66 | 142.69 | 83194.29 | 63264.39 | 146458.68
- 16: Kiara Stevens | 568.82 | 576.80 | -7.98 | 146.22 | 84341.94 | 60639.02 | 144980.96
- 17: Kim Mclean | 697.85 | 694.21 | +3.64 | 155.72 | 108105.46 | 84220.79 | 192326.25
- 18: Kimberly Thornton | 689.27 | 708.64 | -19.37 | 150.59 | 106710.64 | 73605.88 | 180316.52
- 19: Marc Riggs | 396.78 | 408.18 | -11.40 | 149.02 | 60825.58 | 80228.24 | 141053.82
- 20: Marcus Edwards | 1611.23 | 1809.75 | -198.52 | 131.30 | 237621.99 | 150315.77 | 387937.76
- 21: Russell Lowery | 1212.70 | 1286.12 | -73.42 | 138.72 | 178414.74 | 112805.54 | 291220.28
- 22: Samantha Gibson | 751.62 | 754.21 | -2.59 | 152.66 | 115136.98 | 55965.62 | 171102.60
- 23: Shannon Schmitt | 0.50 | 0.40 | +0.10 | 187.45 | 74.98 | 117.54 | 192.52
- 24: Shelly Medina | 1766.19 | 1879.13 | -112.94 | 137.53 | 258437.09 | 166750.01 | 425187.10
- 25: Vanessa Fletcher | 600.65 | 775.83 | -175.18 | 99.54 | 77224.26 | 40159.52 | 117383.78
- 26: Victoria Chapman | 1406.30 | 1294.18 | +112.12 | 165.57 | 214280.95 | 127366.09 | 341647.04
- 27: William Carey | 1385.92 | 1496.04 | -110.12 | 140.43 | 210085.44 | 150726.67 | 360812.11
- 28: Zachary Webster | 0.00 | 0.00 | 0.00 | (blank) | 0.03 | 0.00 | 0.03
- 29: Totals | 20002.57 | 20308.02 | -305.45 | 146.65 | 2978245.92 | 2407980.28 | 5386226.20
**Look:**
- Plain spreadsheet grid (gray column letters A–H and row numbers 1–29), no colours, no bold. Text left-aligned, numbers right-aligned. Labor Delta keeps "+" sign on positives. No "$", no thousands separators, no "/hr". Report title, company and location lines are not in the file; the "Lines:" filter lines start at row 1.
**Differences from the caption:** none. (Note: Zachary Webster's ELR is blank although his Clocked Hrs is 0.00 — consistent with the caption.)

### 39. exports-expanded.dc.html — New, no before exists — blob 473ff51fbe024737370497f62f3dd442
Caption: Expanded PDF (Custom Dec 29 to Dec 31 2025): each technician row, then its lines. Not clocked shows in the Technician column.
**Words on screen (verbatim):** (PDF page, landscape-wide)
- "Technician Production Report", "Staging Foothills Group Inc", "Staging Heavy Duty - 9919", "Date Range: Dec 29, 2025 - Dec 31, 2025", "Tab: Completed", "Hours: Estimated time", "Lines: All lines", "Locations: Staging Heavy Duty - 9919", "ShopView" logo.
- Column headers: "Technician", "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal".
- Unassigned | | | | | 0.00 | 0.00 | 0.00 | — | $0.00 | $3,256.59 | $3,256.59
- Unassigned lines (Technician | Date | Invoice | Customer | WO Line | Est | Clocked | Delta | ELR | Labor Earned | Parts Earned | Subtotal):
  1. Not clocked | Dec 31 2025 | S2-12307 | Dayton Truck & Trailer Repair | Parts sale | 0.00 | 0.00 | 0.00 | — | $0.00 | $26.04 | $26.04
  2. Not clocked | Dec 31 2025 | S2-12305 | Oakmont Trailer & Suspension | Quality control check over | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  3. Not clocked | Dec 31 2025 | S2-12301 | Tega Cay Truck & Trailer Repair | Quality control check over | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  4. Not clocked | Dec 31 2025 | S2-12295 | Tega Cay Truck & Trailer Repair | Quality control check over | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  5. Not clocked | Dec 31 2025 | S2-12275 | Tega Cay Truck & Trailer Repair | Replace - Rad Cap | 0.00 | 0.00 | 0.00 | — | $0.00 | $7.10 | $7.10
  6. Not clocked | Dec 31 2025 | S2-12297 | Tega Cay Truck & Trailer Repair | Quality control check over | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  7. Not clocked | Dec 31 2025 | S2-12294 | Tega Cay Truck & Trailer Repair | Quality control check over | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  8. Not clocked | Dec 31 2025 | S2-12293 | Judsonia Heavy Duty Truck & Equipment Repair | Parts Sale | 0.00 | 0.00 | 0.00 | — | $0.00 | $27.99 | $27.99
  9. Not clocked | Dec 30 2025 | S2-12285 | Dover Diesel Services LLC | Parts Sale | 0.00 | 0.00 | 0.00 | — | $0.00 | $1,379.55 | $1,379.55
  10. Not clocked | Dec 30 2025 | S2-11876 | Linda's Truck & Trailer Repair | Service - Adjust tire pressures | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  11. Not clocked | Dec 30 2025 | S2-12214 | El Centro Truck Repair | Sublet - Axle 2 right inner tire | 0.00 | 0.00 | 0.00 | — | $0.00 | $720.02 | $720.02
  12. Not clocked | Dec 30 2025 | S2-12274 | West Odessa Diesel & Fleet Repair | Parts sale | 0.00 | 0.00 | 0.00 | — | $0.00 | $590.83 | $590.83
  13. Not clocked | Dec 29 2025 | S2-12269 | Judsonia Heavy Duty Truck & Equipment Repair | Parts Sale | 0.00 | 0.00 | 0.00 | — | $0.00 | $11.74 | $11.74
  14. Not clocked | Dec 29 2025 | S2-12267 | Linda's Truck & Trailer Repair | Sublet - Windshield | 0.00 | 0.00 | 0.00 | — | $0.00 | $393.32 | $393.32
  15. Not clocked | Dec 29 2025 | S2-11696 | Modic's Fleet Service | Stock Order Fix | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  16. Not clocked | Dec 29 2025 | S2-12184 | Fortress Mobile Truck & Trailer Repair | Sublet - Repair rock chip in windshield | 0.00 | 0.00 | 0.00 | — | $0.00 | $100.00 | $100.00
- Brian Bonilla | | | | | 22.87 | 21.65 | +1.22 | $145.70/hr | $3,154.46 | $406.70 | $3,561.16
- Brian Bonilla lines (Technician cell blank):
  1. Dec 31 2025 | S2-12275 | Tega Cay Truck & Trailer Repair | Repair - Coolant Leak at webasto outlet | 0.82 | 0.68 | +0.14 | $180.82/hr | $122.96 | $1.69 | $124.65
  2. Dec 31 2025 | S2-12275 | Tega Cay Truck & Trailer Repair | Replace - Both hoses at upper radiator pipe | 1.20 | 1.10 | +0.10 | $163.58/hr | $179.94 | $246.42 | $426.36
  3. Dec 31 2025 | S2-12275 | Tega Cay Truck & Trailer Repair | Diagnose - Multiple coolant leaks | 1.72 | 1.63 | +0.09 | $158.23/hr | $257.91 | $11.61 | $269.52
  4. Dec 31 2025 | S2-11876 | Linda's Truck & Trailer Repair | Diagnose - Exhaust leak under cab | 1.15 | 1.15 | 0.00 | $149.95/hr | $172.44 | $0.00 | $172.44
  5. Dec 31 2025 | S2-11876 | Linda's Truck & Trailer Repair | Diagnose - Wiper speed | 1.52 | 1.43 | +0.09 | $159.38/hr | $227.92 | $0.00 | $227.92
  6. Dec 31 2025 | S2-11876 | Linda's Truck & Trailer Repair | Diagnose - Transmission | 0.50 | 0.38 | +0.12 | $197.32/hr | $74.98 | $0.00 | $74.98
  7. Dec 31 2025 | S2-11876 | Linda's Truck & Trailer Repair | Diagnose - HVAC | 0.65 | 0.65 | 0.00 | $149.95/hr | $97.47 | $0.00 | $97.47
  8. Dec 30 2025 | S2-12214 | El Centro Truck Repair | Diagnose - MIL light | 1.52 | 1.52 | 0.00 | $149.95/hr | $227.92 | $0.00 | $227.92
  9. Dec 30 2025 | S2-12036 | Konchan's Truck Repair | Service - CVIP inspection single or tandem axle | 4.00 | 4.17 | -0.17 | $95.92/hr | $400.00 | $0.00 | $400.00
  10. Dec 30 2025 | S2-12214 | El Centro Truck Repair | Service - Wheels off single or tandem axle | 1.50 | 1.43 | +0.07 | $104.90/hr | $150.00 | $0.00 | $150.00
  11. Dec 29 2025 | S2-12182 | Northdale Truck and Trailer Repair | Diagnose - Level 2 leak at PTO | 1.12 | 1.07 | +0.05 | $156.95/hr | $167.94 | $0.00 | $167.94
  12. Dec 29 2025 | S2-9800 | Fairmont Truck & Trailer Repair 24/7 | Replace - Upper steering shaft u joint | 1.12 | 1.04 | +0.08 | $161.48/hr | $167.94 | $88.71 | $256.65
  13. Dec 29 2025 | S2-9800 | Fairmont Truck & Trailer Repair 24/7 | Repair - Secure fuel lines at right side tank | 0.50 | 0.43 | +0.07 | $174.37/hr | $74.98 | $6.91 | $81.89
  14. Dec 29 2025 | S2-9800 | Fairmont Truck & Trailer Repair 24/7 | Diagnose - Excessive purge from air dryer | 0.60 | 0.51 | +0.09 | $176.41/hr | $89.97 | $0.00 | $89.97
  15. Dec 29 2025 | S2-9800 | Fairmont Truck & Trailer Repair 24/7 | Replace - Air tank drains | 0.87 | 0.80 | +0.07 | $163.72/hr | $130.98 | $27.53 | $158.51
  16. Dec 29 2025 | S2-9800 | Fairmont Truck & Trailer Repair 24/7 | Repair - Air leaks | 0.50 | 0.27 | +0.23 | $277.70/hr | $74.98 | $23.83 | $98.81
  17. Dec 29 2025 | S2-9800 | Fairmont Truck & Trailer Repair 24/7 | Diagnose - Audible air leak below cab | 0.85 | 0.85 | 0.00 | $149.95/hr | $127.46 | $0.00 | $127.46
  18. Dec 29 2025 | S2-9800 | Fairmont Truck & Trailer Repair 24/7 | Diagnose - Axle #2 and #3 uneven brake strokes | 0.50 | 0.38 | +0.12 | $197.32/hr | $74.98 | $0.00 | $74.98
- Footer: "Software Powered by ShopView", "Page 1 of 5".
**Look:**
- Technician summary rows ("Unassigned", "Brian Bonilla") are bold across all number cells; line rows are regular weight with only Subtotal bold. Zebra striping. Full customer and WO Line texts (no "…"). Labor Delta + green, - red ("-0.17"), 0.00 plain. "Not clocked" in regular gray text in the Technician column. ELR "—" on Unassigned lines.
**Differences from the caption:**
- The caption says "Custom"; the PDF header shows only "Date Range: Dec 29, 2025 - Dec 31, 2025" (the word "Custom" does not appear). Otherwise none.

### 40. exports-expanded.dc.html — New, no before exists — blob 58284177ac4d2aa136141a17baccaa2a
Caption: Expanded CSV for the same range, shown as a grid: the same rows as plain numbers.
**Words on screen (verbatim):** (spreadsheet grid, columns A–L, rows 1–30)
- 1: "Date Range: Dec 29, 2025 - De" (cut by column width)
- 2: "Tab: Completed"
- 3: "Hours: Estimated time"
- 4: "Lines: All lines"
- 5: "Locations: Staging Heavy Duty" (cut)
- 6: "Technician" | "Date" | "Invoice" | "Customer" | "WO Line" | "Estimated Hrs" | "Clocked Hrs" | "Labor Delta" | "ELR" | "Labor Earned" | "Parts Earned" | "Subtotal"
- 7: Unassigned | | | | | 0.00 | 0.00 | 0.00 | (blank) | 0.00 | 3256.59 | 3256.59
- 8: Not clocked | Dec 31 2025 | S2-12307 | Dayton Truck & Trailer Repair | Parts sale | 0.00 | 0.00 | 0.00 | | 0.00 | 26.04 | 26.04
- 9: Not clocked | Dec 31 2025 | S2-12305 | Oakmont Trailer & Suspension | Quality control check over | 0.00 | 0.00 | 0.00 | | 0.00 | 0.00 | 0.00
- 10: Not clocked | Dec 31 2025 | S2-12301 | Tega Cay Truck & Trailer Repair | Quality control check over | 0.00 | 0.00 | 0.00 | | 0.00 | 0.00 | 0.00
- 11: Not clocked | Dec 31 2025 | S2-12295 | Tega Cay Truck & Trailer Repair | Quality control check over | 0.00 | 0.00 | 0.00 | | 0.00 | 0.00 | 0.00
- 12: Not clocked | Dec 31 2025 | S2-12275 | Tega Cay Truck & Trailer Repair | Replace - Rad Cap | 0.00 | 0.00 | 0.00 | | 0.00 | 7.10 | 7.10
- 13: Not clocked | Dec 31 2025 | S2-12297 | Tega Cay Truck & Trailer Repair | Quality control check over | 0.00 | 0.00 | 0.00 | | 0.00 | 0.00 | 0.00
- 14: Not clocked | Dec 31 2025 | S2-12294 | Tega Cay Truck & Trailer Repair | Quality control check over | 0.00 | 0.00 | 0.00 | | 0.00 | 0.00 | 0.00
- 15: Not clocked | Dec 31 2025 | S2-12293 | Judsonia Heavy Duty Truck & E (cut) | Parts Sale | 0.00 | 0.00 | 0.00 | | 0.00 | 27.99 | 27.99
- 16: Not clocked | Dec 30 2025 | S2-12285 | Dover Diesel Services LLC | Parts Sale | 0.00 | 0.00 | 0.00 | | 0.00 | 1379.55 | 1379.55
- 17: Not clocked | Dec 30 2025 | S2-11876 | Linda's Truck & Trailer Repair | Service - Adjust tire pressures | 0.00 | 0.00 | 0.00 | | 0.00 | 0.00 | 0.00
- 18: Not clocked | Dec 30 2025 | S2-12214 | El Centro Truck Repair | Sublet - Axle 2 right inner tire | 0.00 | 0.00 | 0.00 | | 0.00 | 720.02 | 720.02
- 19: Not clocked | Dec 30 2025 | S2-12274 | West Odessa Diesel & Fleet Re (cut) | Parts sale | 0.00 | 0.00 | 0.00 | | 0.00 | 590.83 | 590.83
- 20: Not clocked | Dec 29 2025 | S2-12269 | Judsonia Heavy Duty Truck & E (cut) | Parts Sale | 0.00 | 0.00 | 0.00 | | 0.00 | 11.74 | 11.74
- 21: Not clocked | Dec 29 2025 | S2-12267 | Linda's Truck & Trailer Repair | Sublet - Windshield | 0.00 | 0.00 | 0.00 | | 0.00 | 393.32 | 393.32
- 22: Not clocked | Dec 29 2025 | S2-11696 | Modic's Fleet Service | Stock Order Fix | 0.00 | 0.00 | 0.00 | | 0.00 | 0.00 | 0.00
- 23: Not clocked | Dec 29 2025 | S2-12184 | Fortress Mobile Truck & Trailer (cut) | Sublet - Repair rock chip in win (cut) | 0.00 | 0.00 | 0.00 | | 0.00 | 100.00 | 100.00
- 24: Brian Bonilla | | | | | 22.87 | 21.65 | +1.22 | 145.70 | 3154.46 | 406.70 | 3561.16
- 25: | Dec 31 2025 | S2-12275 | Tega Cay Truck & Trailer Repair | Repair - Coolant Leak at webas (cut) | 0.82 | 0.68 | +0.14 | 180.82 | 122.96 | 1.69 | 124.65
- 26: | Dec 31 2025 | S2-12275 | Tega Cay Truck & Trailer Repair | Replace - Both hoses at upper (cut) | 1.20 | 1.10 | +0.10 | 163.58 | 179.94 | 246.42 | 426.36
- 27: | Dec 31 2025 | S2-12275 | Tega Cay Truck & Trailer Repair | Diagnose - Multiple coolant lea (cut) | 1.72 | 1.63 | +0.09 | 158.23 | 257.91 | 11.61 | 269.52
- 28: | Dec 31 2025 | S2-11876 | Linda's Truck & Trailer Repair | Diagnose - Exhaust leak under (cut) | 1.15 | 1.15 | 0.00 | 149.95 | 172.44 | 0.00 | 172.44
- 29: | Dec 31 2025 | S2-11876 | Linda's Truck & Trailer Repair | Diagnose - Wiper speed | 1.52 | 1.43 | +0.09 | 159.38 | 227.92 | 0.00 | 227.92
- 30: | Dec 31 2025 | S2-11876 | Linda's Truck & Trailer Repair | Diagnose - Transmission | 0.50 | 0.38 | +0.12 | 197.32 | 74.98 | 0.00 | 74.98
**Look:**
- Plain grid, no colour, no bold; text left-aligned, numbers right-aligned; "+" kept on positive deltas; ELR blank (empty cell) for Unassigned and its lines, not "—". Long texts cut by the cell width (not by "…"). Only rows 1–30 visible.
**Differences from the caption:** none.

### 41. exports-expanded.dc.html — New, no before exists — blob 897653acfab2cd9d7f624b27f46ce086
Caption: Over 1,000 rows (Last year), Expanded PDF stops with: This report is too large for PDF. Export it as CSV, or narrow the filters, then try again.
**Words on screen (verbatim):**
- Chips: "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates", "Location: Staging Heavy D…".
- Headers: [expand-all], "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal".
- Rows 1–11 identical to entry 35 (Unassigned, Brian Bonilla, Caleb Chavez, Cody Thomas, David Hayes, Debra Solis, Dennis Hernandez, Jonathan Hardy, Joshua Preston, Kiara Stevens, Kim Mclean with the same values); "Kimberly Thornton" row cut off behind Totals.
- Totals | 20002.57 | 20308.02 | -305.45 | $146.65/hr | $2,978,245.92 | $2,407,980.28 | $5,…6,226.20 (left part of the Subtotal total hidden by the toast; visible "6,226.20").
- Toast (bottom right): "This report is too large for PDF. Export it as CSV, or narrow the filters, then try again." and button text "Close".
**Look:**
- Toast is a solid red rectangle with white text, a white warning-triangle icon with "!" on the left and "Close" on the right; it overlaps the Kim Mclean row values and the Totals Subtotal value. Text wraps onto three lines ("This report is too large for PDF. Export / it as CSV, or narrow the filters, then try / again.").
**Differences from the caption:** The image does not show a row count (nothing on screen says "over 1,000 rows"); the message text matches the caption.

### 42. edge-empty.dc.html — New, no before exists — blob 41318396401e0e7e619e09feaef05eb8
Caption: A range with no work (Custom Jan 2015) shows No record matches these filters.
**Words on screen (verbatim):**
- Chips: "Date: Custom", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates", "Location: Staging Heavy D…".
- Headers: [expand-all], "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal".
- Empty state: magnifier icon in a gray circle, "No record matches these filters", "Try changing filters to widen your results."
**Look:**
- The "Technician: All technicians" chip has no blue pill background: dark text, dark person icon and dark chevron (looks unselected/plain), unlike the other blue chips.
- No table rows and no Totals row. Expand-all icon is pale. Empty-state title dark, subline gray, centred under the table.
**Differences from the caption:** The chip reads only "Date: Custom"; "Jan 2015" is not shown anywhere on screen.

### 43. edge-empty.dc.html — New, no before exists — blob 581b4f90577afbfb81b69cebf7ef4496
Caption: Every technician cleared: the chip reads Technician: No technicians, and a Clear all filters button appears under the empty state.
**Words on screen (verbatim):**
- Chips: "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: No technicians", "Labor Rate: All labor rates", "Location: Staging Heavy D…".
- Headers as entry 42.
- Empty state: magnifier icon, "No record matches these filters", "Try changing filters to widen your results.", button "Clear all filters".
**Look:**
- "Technician: No technicians" chip is plain (no blue background, dark text/icons), as in entry 42.
- "Clear all filters" is a white outlined rectangular button with dark text. No rows, no Totals row.
**Differences from the caption:** none.

### 44. edge-permission.dc.html — No such user in the sample data: tech time permission removed in the browser for this shot — blob e66d4354a8cc0bdca98fc3a15764c3e5
Caption: Without permission to see tech time, Hours offers Estimated time only.
**Words on screen (verbatim):**
- Chips: "Date: Last year", "Hours: Estimated time" (open), "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates", "Location: Staging Hea…" (covered by the panel).
- Hours panel (white card under the Hours chip) with one option: radio (selected, blue) "Estimated time".
- Headers and rows 1–11 identical to entry 35; "Kimberly Thornton" row cut off behind Totals.
- Totals | 20002.57 | 20308.02 | -305.45 | $146.65/hr | $2,978,245.92 | $2,407,980.28 | $5,386,226.20
**Look:**
- Panel is a small white card with shadow, one filled blue radio button; it overlaps the Location chip.
**Differences from the caption:** none.

### 45. edge-permission.dc.html — No such user in the sample data: tech time permission removed in the browser for this shot — blob d537b7dd29842527418d437280bf37fd
(Byte-identical to blob a67b8b1f73f7b568f0bef3fe3dfbcd96, entry 3 in part A; transcribed here in full anyway.)
Caption: A shared link that asks for Tech time opens on Estimated time.
**Words on screen (verbatim):**
- Chips: "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates", "Location: Staging Heavy D…".
- Headers: [expand-all], "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal".
- Rows (Technician | Est | Clocked | Delta | ELR | Labor Earned | Parts Earned | Subtotal):
  1. Unassigned | 87.54 | 0.00 | +87.54 | — | $14,243.56 | $150,631.36 | $164,874.92
  2. Brian Bonilla | 326.35 | 320.68 | +5.67 | $141.48/hr | $45,368.21 | $48,338.11 | $93,706.32
  3. Caleb Chavez | 1745.54 | 1666.66 | +78.88 | $153.27/hr | $255,448.85 | $129,697.57 | $385,146.42
  4. Cody Thomas | 1461.89 | 1505.87 | -43.98 | $147.28/hr | $221,786.71 | $169,967.97 | $391,754.68
  5. David Hayes | 1105.55 | 1063.76 | +41.79 | $157.92/hr | $167,989.15 | $51,784.69 | $219,773.84
  6. Debra Solis | 1238.22 | 1157.11 | +81.11 | $160.96/hr | $186,245.44 | $177,135.87 | $363,381.31
  7. Dennis Hernandez | 2217.07 | 2127.68 | +89.39 | $153.51/hr | $326,615.07 | $483,458.96 | $810,074.03
  8. Jonathan Hardy | 172.21 | 199.74 | -27.53 | $130.64/hr | $26,094.56 | $30,800.67 | $56,895.23
  9. Joshua Preston | 560.37 | 583.03 | -22.66 | $142.69/hr | $83,194.29 | $63,264.39 | $146,458.68
  10. Kiara Stevens | 568.82 | 576.80 | -7.98 | $146.22/hr | $84,341.94 | $60,639.02 | $144,980.96
  11. Kim Mclean | 697.85 | 694.21 | +3.64 | $155.72/hr | $108,105.46 | $84,220.79 | $192,326.25
  12. "Kimberly Thornton" row cut off behind Totals.
- Totals | 20002.57 | 20308.02 | -305.45 | $146.65/hr | $2,978,245.92 | $2,407,980.28 | $5,386,226.20
**Look:** Light mode, default page with no panel open; nothing on screen differs from a normal default view.
**Differences from the caption:** Nothing on screen shows a shared link, a requested "Tech time" or a permission state; the image is the ordinary default view with "Hours: Estimated time". The same picture is used in part A (entry 3).

### 46. edge-deleted.dc.html — No deleted staff in the sample data: one technician's staff record deleted for this shot, then restored — blob 26908bf3387cdebbb4df1aea9f72c4a4
Caption: Work credited to a technician whose staff record was deleted stays on one Deleted technician row, pinned right after Unassigned. Totals do not change.
**Words on screen (verbatim):**
- Chips and headers as entry 45.
- Rows:
  1. Unassigned | 87.54 | 0.00 | +87.54 | — | $14,243.56 | $150,631.36 | $164,874.92
  2. Deleted technician | 172.21 | 199.74 | -27.53 | $130.64/hr | $26,094.56 | $30,800.67 | $56,895.23
  3. Brian Bonilla | 326.35 | 320.68 | +5.67 | $141.48/hr | $45,368.21 | $48,338.11 | $93,706.32
  4. Caleb Chavez | 1745.54 | 1666.66 | +78.88 | $153.27/hr | $255,448.85 | $129,697.57 | $385,146.42
  5. Cody Thomas | 1461.89 | 1505.87 | -43.98 | $147.28/hr | $221,786.71 | $169,967.97 | $391,754.68
  6. David Hayes | 1105.55 | 1063.76 | +41.79 | $157.92/hr | $167,989.15 | $51,784.69 | $219,773.84
  7. Debra Solis | 1238.22 | 1157.11 | +81.11 | $160.96/hr | $186,245.44 | $177,135.87 | $363,381.31
  8. Dennis Hernandez | 2217.07 | 2127.68 | +89.39 | $153.51/hr | $326,615.07 | $483,458.96 | $810,074.03
  9. Joshua Preston | 560.37 | 583.03 | -22.66 | $142.69/hr | $83,194.29 | $63,264.39 | $146,458.68
  10. Kiara Stevens | 568.82 | 576.80 | -7.98 | $146.22/hr | $84,341.94 | $60,639.02 | $144,980.96
  11. Kim Mclean | 697.85 | 694.21 | +3.64 | $155.72/hr | $108,105.46 | $84,220.79 | $192,326.25
  12. "Kimberly Thornton" row cut off behind Totals.
- Totals | 20002.57 | 20308.02 | -305.45 | $146.65/hr | $2,978,245.92 | $2,407,980.28 | $5,386,226.20
**Look:**
- "Deleted technician" is bold like other names, no special colour or icon, with a › chevron. "Jonathan Hardy" (whose numbers equal the Deleted technician row in other boards) is absent from the list.
**Differences from the caption:** none (the word "pinned" is not visually marked; the row simply sits second).

### 47. edge-deleted.dc.html — No deleted staff in the sample data: one technician's staff record deleted for this shot, then restored — blob 673280de4b651e9c82939640d88cafcb
Caption: Expanded, Deleted technician lists its lines like any technician, newest first.
**Words on screen (verbatim):**
- Chips and headers as entry 45.
- Unassigned (expanded ⌄) | 87.54 | 0.00 | +87.54 | — | $14,243.56 | $150,631.36 | $164,874.92
- Lines (Technician | Date | Invoice | Customer | WO Line | Est | Clocked | Delta | ELR | Labor Earned | Parts Earned | Subtotal):
  1. Not clocked | Dec 31 2025 | S2-12307 | Dayton Truc… | Parts sale | 0.00 | 0.00 | 0.00 | — | $0.00 | $26.04 | $26.04
  2. Not clocked | Dec 31 2025 | S2-12305 | Oakmont Tr… | Quality cont… | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  3. Not clocked | Dec 31 2025 | S2-12301 | Tega Cay Tr… | Quality cont… | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  4. Not clocked | Dec 31 2025 | S2-12295 | Tega Cay Tr… | Quality cont… | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  5. Not clocked | Dec 31 2025 | S2-12275 | Tega Cay Tr… | Replace - R… | 0.00 | 0.00 | 0.00 | — | $0.00 | $7.10 | $7.10
  6. Not clocked | Dec 31 2025 | S2-12297 | Tega Cay Tr… | Quality cont… | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  7. Not clocked | Dec 31 2025 | S2-12294 | Tega Cay Tr… | Quality cont… | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  8. Not clocked | Dec 31 2025 | S2-12293 | Judsonia He… | Parts Sale | 0.00 | 0.00 | 0.00 | — | $0.00 | $27.99 | $27.99
  9. Not clocked | Dec 30 2025 | S2-12285 | Dover Diese… | Parts Sale | 0.00 | 0.00 | 0.00 | — | $0.00 | $1,379.55 | $1,379.55
  10. Not clocked | Dec 30 2025 | S2-11876 | Linda's Truc… | Service - A… | 0.00 | 0.00 | 0.00 | — | $0.00 | $0.00 | $0.00
  11. an 11th line cut off behind Totals (fragments: "Dec 30 2025", "S2-12214", "El Centro T…", "Sublet - Axl…", "$720.02").
- Totals | 20002.57 | 20308.02 | -305.45 | $146.65/hr | $2,978,245.92 | $2,407,980.28 | $5,386,226.20
**Look:** "Not clocked" small gray; S2- numbers and customers blue; lines newest first (Dec 31 → Dec 30).
**Differences from the caption:** The image shows Unassigned expanded, not Deleted technician; no "Deleted technician" row or its lines are visible at all.

### 48. edge-deleted.dc.html — No deleted staff in the sample data: one technician's staff record deleted for this shot, then restored — blob 73489091bb41fb3f0ff857b26499da38
Caption: The Technician filter lists Unassigned, then Deleted technician, then the technicians A to Z.
**Words on screen (verbatim):**
- Chips as entry 45 ("Technician: All technicians" open).
- Technician panel (white card under the chip): search box with magnifier "Search technicians"; row "Select all" (checked) with gray "22 selected"; checked list: "Unassigned", "Deleted technician", "Brian Bonilla", "Caleb Chavez", "Cody Thomas", "David Hayes", "Debra Solis", "Dennis Hernandez", "Joshua Preston", then a cut-off item (looks like "Kiara St…"); footer link "Clear selection".
- Table behind (partly covered): rows Unassigned, Deleted technician, Brian Bonilla, Caleb Chavez, Cody Thomas, David Hayes, Debra Solis, Dennis Hernandez, Joshua Preston, Kiara Stevens, Kim Mclean with the same values as entry 46 (visible right-side values: Unassigned — | $14,243.56 | $150,631.36 | $164,874.92; Deleted technician $130.64/hr | $26,094.56 | $30,800.67 | $56,895.23; etc.); Totals 20002.57 | 20308.02 | -305.45 | $146.65/hr | $2,978,245.92 | $2,407,980.28 | $5,386,226.20.
**Look:**
- Checkboxes blue-outlined with blue ticks. The list is cut at the bottom (scrolling list) above a divider and "Clear selection". Panel covers Estimated/Clocked/Delta columns (visible fragments "87.", "172.", "326." …).
**Differences from the caption:** none. (Only nine names are visible; the full A-to-Z order beyond Joshua Preston is not visible.)

### 49. dark-overview.dc.html — New, no before exists — blob 00df6445fb823ceeed36469cd200d3d5
Caption: Dark mode, with Date set to Last year for data.
**Words on screen (verbatim):**
- Header, sidebar and page frame words as common; chips: "Date: Last year", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians", "Labor Rate: All labor rates", "Location: Staging Heavy D…".
- Headers: [expand-all], "Technician" (▲), "Date", "Invoice", "Customer", "WO Line", "Estimated Hrs", "Clocked Hrs", "Labor Delta", "ELR", "Labor Earned", "Parts Earned", "Subtotal".
- Rows (Technician | Est | Clocked | Delta | ELR | Labor Earned | Parts Earned | Subtotal):
  1. Unassigned | 87.54 | 0.00 | +87.54 | — | $14,243.56 | $150,631.36 | $164,874.92
  2. Brian Bonilla | 326.35 | 320.68 | +5.67 | $141.48/hr | $45,368.21 | $48,338.11 | $93,706.32
  3. Caleb Chavez | 1745.54 | 1666.66 | +78.88 | $153.27/hr | $255,448.85 | $129,697.57 | $385,146.42
  4. Cody Thomas | 1461.89 | 1505.87 | -43.98 | $147.28/hr | $221,786.71 | $169,967.97 | $391,754.68
  5. David Hayes | 1105.55 | 1063.76 | +41.79 | $157.92/hr | $167,989.15 | $51,784.69 | $219,773.84
  6. Debra Solis | 1238.22 | 1157.11 | +81.11 | $160.96/hr | $186,245.44 | $177,135.87 | $363,381.31
  7. Dennis Hernandez | 2217.07 | 2127.68 | +89.39 | $153.51/hr | $326,615.07 | $483,458.96 | $810,074.03
  8. Jonathan Hardy | 172.21 | 199.74 | -27.53 | $130.64/hr | $26,094.56 | $30,800.67 | $56,895.23
  9. Joshua Preston | 560.37 | 583.03 | -22.66 | $142.69/hr | $83,194.29 | $63,264.39 | $146,458.68
  10. Kiara Stevens | 568.82 | 576.80 | -7.98 | $146.22/hr | $84,341.94 | $60,639.02 | $144,980.96
  11. Kim Mclean | 697.85 | 694.21 | +3.64 | $155.72/hr | $108,105.46 | $84,220.79 | $192,326.25
  12. "Kimberly Thornton" row cut off behind Totals.
- Totals | 20002.57 | 20308.02 | -305.45 | $146.65/hr | $2,978,245.92 | $2,407,980.28 | $5,386,226.20
**Look:**
- Dark mode: near-black navy page, header and sidebar; white text; "Reports" nav pill and the location pill are medium gray with white text; "Clock In" bold white.
- Filter chips are dark navy pills with white text and white icons (not light blue).
- "Completed" tab blue with blue underline; "Technician Production" sidebar item blue.
- Negative Labor Delta values are dark red on the dark background (low contrast, confirmed in a zoomed crop); positive values green. Totals -305.45 dark red.
- The "⋯" and column-picker icons at top right are dim gray.
**Differences from the caption:** none.

### 50. dark-filters.dc.html — New, no before exists — blob 898c3702e6de4b1fbfaa0d10d170ce78
Caption: Hours panel open.
**Words on screen (verbatim):**
- Same as entry 49, plus the open Hours panel: radio (selected, blue) "Estimated time", radio (empty) "Tech time".
- Panel covers the "Invoice" and "Customer" headers and part of the Location chip ("Location: Staging Hea…").
- Rows and Totals as entry 49.
**Look:** Dark mode. Panel is a dark card (same dark as the page) with white text and a faint border; selected radio filled blue, unselected radio gray outline.
**Differences from the caption:** none.

### 51. dark-filters.dc.html — New, no before exists — blob 8c939e837b493f09884a3f87fd2dc281
Caption: Technician panel open.
**Words on screen (verbatim):**
- Same as entry 49, plus the open Technician panel: search box "Search technicians"; "Select all" (checked) with "22 selected"; checked list "Unassigned", "Brian Bonilla", "Caleb Chavez", "Cody Thomas", "David Hayes", "Debra Solis", "Dennis Hernandez", "Jonathan Hardy", "Joshua Preston", then a cut-off item (looks like "Kiara St…"); footer "Clear selection".
- Table behind partly covered; rows and Totals as entry 49.
**Look:** Dark mode. Panel is a dark card; search box has a light gray outline; checkboxes blue with white ticks; "22 selected" gray; "Clear selection" white text above a divider.
**Differences from the caption:** none.

### 52. dark-expand.dc.html — New, no before exists — blob 1035103bd9e114d408a09b60590163ef
Caption: Brian Bonilla expanded and scrolled: his name stays pinned under the headings.
**Words on screen (verbatim):**
- Chips and headers as entry 49.
- Pinned row under the headings: "Brian Bonilla" with ⌄ chevron, no numbers on this row.
- Lines (Technician | Date | Invoice | Customer | WO Line | Est | Clocked | Delta | ELR | Labor Earned | Parts Earned | Subtotal):
  1. (blank) | Dec 24 2025 | S2-12043 | Framingha… | Diagnose - … | 1.02 | 1.02 | 0.00 | $149.95/hr | $152.95 | $17.11 | $170.06
  2. Not clocked | Dec 24 2025 | S2-12207 | Chesterfield… | Sublet - EC… | 0.00 | 0.00 | 0.00 | — | $0.00 | $205.19 | $205.19
  3. (blank) | Dec 24 2025 | S2-12043 | Framingha… | Diagnose - … | 1.05 | 1.05 | 0.00 | $150.30/hr | $157.82 | $0.68 | $158.50
  4. (blank) | Dec 23 2025 | S2-12036 | Konchan's T… | Repair - Lic… | 0.80 | 0.56 | +0.24 | $214.21/hr | $119.96 | $30.39 | $150.35
  5. (blank) | Dec 23 2025 | S2-12036 | Konchan's T… | Replace- W… | 0.20 | 0.18 | +0.02 | $166.61/hr | $29.99 | $10.43 | $40.42
  6. (blank) | Dec 23 2025 | S2-12036 | Konchan's T… | Repair - Pas… | 0.30 | 0.27 | +0.03 | $166.63/hr | $44.99 | $2.49 | $47.48
  7. (blank) | Dec 23 2025 | S2-12150 | Schertz Mo… | Diagnose - … | 0.82 | 0.76 | +0.06 | $161.79/hr | $122.96 | $0.00 | $122.96
  8. (blank) | Dec 23 2025 | S2-12129 | Tega Cay Tr… | Repair - Per… | 1.10 | 1.03 | +0.07 | $160.15/hr | $164.95 | $0.00 | $164.95
  9. (blank) | Dec 22 2025 | S2-12129 | Tega Cay Tr… | Replace - O… | 6.77 | 6.76 | +0.01 | $150.13/hr | $1,014.85 | $10,993.94 | $12,008.79
  10. (blank) | Dec 22 2025 | S2-12129 | Tega Cay Tr… | Diagnose - … | 4.12 | 4.12 | 0.00 | $149.95/hr | $617.79 | $87.43 | $705.22
  11. an 11th line cut off behind Totals (fragments look like "Dec 22 2025", "S2-11573", "Cartersville…", "Replace - P…"; numbers not reliably readable).
- Totals | 20002.57 | 20308.02 | -305.45 | $146.65/hr | $2,978,245.92 | $2,407,980.28 | $5,386,226.20
**Look:** Dark mode. Invoice numbers and customer names blue; "Not clocked" small gray; Subtotal bold white; positive deltas green. The pinned Brian Bonilla row shows only the name and chevron (its totals are not shown in the pinned row).
**Differences from the caption:** none (that the name row is "pinned" is inferred from it sitting directly under the headings above Dec 24 lines; scrolling itself cannot be seen in a still).

### 53. dark-expand.dc.html — New, no before exists — blob 033536e482c8261c6f91ea5e2598ab01
Caption: Export menu open.
**Words on screen (verbatim):**
- Same as entry 49, plus the open menu: "Download Summary (PDF)", "Download Expanded View (PDF)", "Download Summary (CSV)", "Download Expanded View (CSV)".
- Menu covers "Labor Rate: All la…" chip end and the "Labor…" / Parts Earned headers.
- Rows and Totals as entry 49.
**Look:** Dark mode. Menu is a dark card with white text and a faint border, right-aligned under "⋯".
**Differences from the caption:** none.

### 54. ts-before.dc.html — Before: staging — blob af16605bad3ed3ee7595810f574c8920
Caption: Staging today (app.staging.shopview.com, Admin Shopview, Date Range: This month): My Timesheets shows the title, the Date Range filter and the table. There is no summary card. Production is not shown because the production admin account does not have the time clock turned on, so it cannot open My Timesheets.
**Words on screen (verbatim):**
- Header (differs from common): logo, "ShopHub" with chevron, "Dashboard", "Work Orders", "Schedule", "Customers", "Parts", "Reports" (no pill, none selected), search "Search customers, work ord…" with "Ctrl" "K"; green stop-button icon with green timer "02:47:33" and "S2-43659" below; bell; location pill "Staging Heavy Duty - 9919" with second line "2.79 Hrs Today" and a photo avatar.
- No left sidebar.
- Title "Timesheets for Admin Shopview"; chip top right "Date Range: This month" (calendar icon, chevron).
- Column headers: "Date", "Employee", "Work Order", "Clock In Activity", "Clock In", "Clock Out", "Total Hours", "WO Hours", "Internal Hours", "Modified By", "Modified Date/Time", "Comment".
- Rows (Date | Employee | Work Order | Clock In Activity | Clock In | Clock Out | Total Hours | WO Hours | Internal Hours | Modified By | Modified Date/Time | Comment):
  1. Dec 13 2026 | Admin Shopview | S2-43659 | Claude Second Line | 06:42 AM | Active | 2.79 | 2.79 | 0.00 | (blank) | N/A | N/A
  2. Dec 11 2026 | Admin Shopview | S2-43659 | Claude Clock Test | 05:54 PM | 05:54 PM | 0.02 | 0.02 | 0.00 | (blank) | N/A | Clock Highlight Test.
  3. Dec 11 2026 | Admin Shopview | S2-43398 | Test New - S | 01:00 PM | 01:01 PM | 0.02 | 0.02 | 0.00 | (blank) | N/A | Manual Entry By Admin Shopvi…
  4. Dec 09 2026 | Admin Shopview | S2-43574 | Replace Right Tie Rod Ends | 08:00 AM | 08:02 AM | 0.03 | 0.03 | 0.00 | (blank) | N/A | CW: Replaced Right Side Tie R…
  5. Dec 09 2026 | Admin Shopview | S2-43542 | Diagnose - Air Leak | 12:00 AM | 08:00 AM | 8.02 | 8.02 | 0.00 | (blank) | N/A | Tech Story Missing.
  6. Dec 08 2026 | Admin Shopview | S2-43542 | Diagnose - Air Leak | 09:45 AM | 11:59 PM | 14.24 | 14.24 | 0.00 | (blank) | N/A | Tech Story Missing.
  7. Dec 08 2026 | Admin Shopview | S2-43441 | Replace - Brake Pot | 12:00 AM | 05:36 AM | 5.61 | 5.61 | 0.00 | (blank) | N/A | Testing Something
  8. Dec 07 2026 | Admin Shopview | S2-43441 | Replace - Brake Pot | 07:50 AM | 11:59 PM | 16.15 | 16.15 | 0.00 | (blank) | N/A | Testing Something
  9. Dec 07 2026 | Admin Shopview | N/A | Administration | 07:41 AM | 07:50 AM | 0.16 | 0.00 | 0.16 | (blank) | N/A | Kk
  10. Dec 07 2026 | Admin Shopview | S2-43414 | Testtesttest | 07:21 AM | 07:41 AM | 0.33 | 0.33 | 0.00 | (blank) | N/A | Check
  11. Dec 07 2026 | Admin Shopview | S2-43414 | Testtesttest | 07:10 AM | 07:10 AM | 0.00 | 0.00 | 0.00 | (blank) | N/A | N/A
  12. Dec 07 2026 | Admin Shopview | S2-43414 | Testtesttest | 06:35 AM | 07:09 AM | 0.57 | 0.57 | 0.00 | (blank) | N/A | N/A
  13. Dec 07 2026 | Admin Shopview | S2-43383 | QA STG S Door Internal Line | 04:46 AM | 05:07 AM | 0.35 | 0.35 | 0.00 | (blank) | N/A | 43434
  14. a 14th row is cut off behind Totals (fragments: "Dec 07 2026", "Admin Shopview", an S2- number, "Replace - Cab Air B…", times, "1.03", "N/A", "Th…"; not reliably readable).
- Totals | Total Hours 110.98 | WO Hours 50.11 | Internal Hours 60.87
- Round blue chat/help button bottom right.
**Look:**
- Light mode; no summary card between title and table. Work order numbers blue. Row 1 Clock In "06:42 AM" in green; Clock Out is a small green "Active" badge with white text. Vertical gray scrollbar at the right of the table. Totals row bold, pinned at the bottom. Modified By column empty on every row.
**Differences from the caption:** The URL "app.staging.shopview.com" is not visible in the image (no browser bar). Otherwise none.

### 55. ts-full-light.dc.html — After — blob 32b90845b593ab3781f1bb74fb2b3e76
Caption: Full View, Date Range: Last year. A summary card sits above the table with three sections: Clocked Hours shows WO Hours; Completed Hours and Invoiced Hours each show Tech Time and Estimated Time. The yellow bar is Account Access Mode, used to see a technician's timesheet, and is not part of this change.
**Words on screen (verbatim):**
- Top bar (pale yellow/peach): "Account Access Mode: Ethan Greene in Staging Foothills Group Inc." and blue button "Exit".
- Header (differs): logo, "ShopHub" with chevron, "Work Orders", "Schedule", "Customers", "Parts" (no Dashboard, no Reports), search "Search customers, work orders, …" with "Ctrl" "K", stopwatch "Clock In", bell with dark badge "3", location pill "Staging Heavy Duty - 9919" with avatar "EG". No left sidebar.
- Title "Timesheets for Ethan Greene"; chip "Date Range: Last year".
- Summary card, three sections side by side:
  - "Clocked Hours": "WO Hours" 1,668.56
  - "Completed Hours": "Tech Time" 1,713.97; "Estimated Time" 1,745.54
  - "Invoiced Hours": "Tech Time" 1,711.87; "Estimated Time" 1,743.44
- Column headers: "Date", "Employee", "Work Order", "Clock In Activity", "Clock In", "Clock Out", "Total Hours", "WO Hours", "Internal Hours", "Modified By", "Modified Date/Time", "Comment".
- Rows (Date | Employee | Work Order | Clock In Activity | Clock In | Clock Out | Total | WO | Internal | Modified By | Modified Date/Time | Comment):
  1. Dec 31 2025 | Caleb Chavez | N/A | Foreman Duties (Calgary HD) | 04:40 PM | 05:11 PM | 0.53 | 0.00 | 0.53 | (blank) | N/A | Foreman Happy New Year
  2. Dec 31 2025 | Caleb Chavez | S2-12305 | Repair - Airline | 04:34 PM | 04:40 PM | 0.10 | 0.10 | 0.00 | (blank) | N/A | TK: Remove Wrap And Remove O…
  3. Dec 31 2025 | Caleb Chavez | N/A | Foreman Duties (Calgary HD) | 12:58 PM | 04:34 PM | 3.60 | 0.00 | 3.60 | (blank) | N/A | Foreman
  4. Dec 31 2025 | Caleb Chavez | N/A | Foreman Duties (Calgary HD) | 12:27 PM | 12:44 PM | 0.28 | 0.00 | 0.28 | (blank) | N/A | Foreman
  5. Dec 31 2025 | Caleb Chavez | S2-12275 | Quality Control Check Over | 12:03 PM | 12:27 PM | 0.40 | 0.40 | 0.00 | (blank) | N/A | TK:Perform Checkover Of Service
  6. Dec 31 2025 | Caleb Chavez | N/A | Foreman Duties (Calgary HD) | 10:08 AM | 12:03 PM | 1.93 | 0.00 | 1.93 | (blank) | N/A | Foreman
  7. Dec 31 2025 | Caleb Chavez | S2-12150 | Quality Control Check Over | 09:34 AM | 10:08 AM | 0.55 | 0.55 | 0.00 | (blank) | N/A | TK: Perform Qc And Check All Lig…
  8. Dec 31 2025 | Caleb Chavez | N/A | Foreman Duties (Calgary HD) | 05:56 AM | 09:34 AM | 3.64 | 0.00 | 3.64 | (blank) | N/A | Foreman
  9. Dec 30 2025 | Caleb Chavez | N/A | Foreman Duties (Calgary HD) | 04:53 PM | 05:28 PM | 0.57 | 0.00 | 0.57 | (blank) | N/A | Foreman
  10. Dec 30 2025 | Caleb Chavez | S2-12290 | **POLICY** Service - Inspect Unit … | 03:51 PM | 04:53 PM | 1.04 | 1.04 | 0.00 | (blank) | N/A | TK: Travel To Freightliner And Tak…
  11. Dec 30 2025 | Caleb Chavez | N/A | Foreman Duties (Calgary HD) | 01:17 PM | 03:51 PM | 2.57 | 0.00 | 2.57 | (blank) | N/A | Foreman
**Look:**
- Light mode. Card: white, rounded, thin gray border, three equal columns separated by vertical lines; section titles large bold black; row labels small regular black; values right-aligned in gray; a thin horizontal line separates Tech Time and Estimated Time.
- "Account Access Mode:" in orange-brown regular, "Ethan Greene" and "Staging Foothills Group Inc." bold orange-brown; "Exit" blue filled button with white text.
- Work order numbers blue. No Totals row visible in this frame. Comments cut with "…".
**Differences from the caption:**
- The page title says "Timesheets for Ethan Greene" while every row's Employee reads "Caleb Chavez" (not mentioned in the caption). Otherwise none.

### 56. ts-full-light.dc.html — After — blob e6a948a3c9389a91fedd6be378dee015
Caption: Scrolled to the bottom: the Totals row adds up the whole date range, so its WO Hours (1,668.56) matches WO Hours on the card.
**Words on screen (verbatim):**
- Account Access Mode bar and header as entry 55.
- Page scrolled so the title and Date Range chip are off screen; card at top: "Clocked Hours" / "WO Hours" 1,668.56; "Completed Hours" / "Tech Time" 1,713.97 / "Estimated Time" 1,745.54; "Invoiced Hours" / "Tech Time" 1,711.87 / "Estimated Time" 1,743.44.
- Column headers as entry 55.
- Rows 1–11 identical to entry 55 (Dec 31 2025 … Dec 30 2025, Caleb Chavez, same values).
- Totals row: "Totals" | Total Hours 2,611.36 | WO Hours 1,668.56 | Internal Hours 942.80.
**Look:** Light mode; Totals row bold, sits directly under the 11th row; totals use thousands separators ("2,611.36", "1,668.56").
**Differences from the caption:** The visible rows are the same 11 rows as at the top of the page (entry 55); the image only scrolled by the title's height, so it does not visibly show "the bottom" of a long list. The Totals WO Hours 1,668.56 does match the card.

### 57. ts-full-dark.dc.html — After — blob 17f6e7fd12197b87ea58586c67f0af1e
Caption: The same Full View in dark mode, Date Range: Last year.
**Words on screen (verbatim):**
- Same words as entry 55: Account Access Mode bar "Account Access Mode: Ethan Greene in Staging Foothills Group Inc." "Exit"; header "ShopHub", "Work Orders", "Schedule", "Customers", "Parts", search, "Clock In", bell "3", "Staging Heavy Duty - 9919", "EG"; title "Timesheets for Ethan Greene"; chip "Date Range: Last year"; card values 1,668.56 / 1,713.97 / 1,745.54 / 1,711.87 / 1,743.44; same headers and the same 11 rows as entry 55.
**Look:**
- Dark mode: near-black navy page and header; white text; the Account Access Mode bar stays pale yellow; location pill gray with white text; Date Range chip dark navy with white text.
- Card has a dark background with a light gray border and dividers; the values are dim gray on dark (lower contrast than labels). Work order numbers blue.
**Differences from the caption:** none.

### 58. ts-phone.dc.html — After — blob 8b63ba2f9b98c21d7cbe2af147d08840
Caption: At 390 wide the three sections stack, with a divider between each, and the table follows below the card.
**Words on screen (verbatim):**
- Top bar (two lines): "Account Access Mode: Ethan Greene in Staging Foothills / Group Inc." with blue button "Exit".
- Header: hamburger menu icon with dark badge "3", logo, search "Search customers, …", stopwatch "Clock In".
- "Timesheets for Ethan Greene"; chip "Date Range: Last year".
- Card stacked: "Clocked Hours" / "WO Hours" 1,668.56; divider; "Completed Hours" / "Tech Time" 1,713.97 / "Estimated Time" 1,745.54; divider; "Invoiced Hours" / "Tech Time" 1,711.87 / "Estimated Time" 1,743.44.
- Table headers visible: "Date", "Employee", "Work Order", "Clock In Activi…" (cut at the right edge).
- Rows visible: "Dec 31 2025" | "Caleb Chavez" | "N/A" | "Foreman Dutie…" (cut); "Dec 31 2025" | "Caleb Chavez" | "S2-12305" | "Repair - Airline" (cut); "Dec 31 2025" | "Caleb Chavez" | "N/A" | "Foreman Dutie…" (cut).
**Look:**
- Phone width 390 px, light mode. Card full width with rounded border; sections stacked vertically with full-width horizontal dividers; titles bold; values right-aligned gray. Table cut at the right edge (columns continue off screen, no visible scrollbar). Location pill and bell not visible in the phone header. S2-12305 blue.
**Differences from the caption:** none.

### 59. ts-tech-view.dc.html — After — blob f43b15eb6684ec6d2996a5b275aa13b5
Caption: A technician whose role uses Tech view sees one row, Tech Time, under Completed Hours and under Invoiced Hours. Estimated Time is not shown. Clocked Hours still shows WO Hours.
**Words on screen (verbatim):**
- Top bar: "Account Access Mode: Kevin Booker in Staging Foothills Group Inc." and "Exit".
- Header (differs): logo, "ShopHub" with chevron, "Work Orders", "Schedule", "Customers" (no Parts, no Dashboard, no Reports), search "Search customers, work orders, …" "Ctrl" "K", "Clock In", bell (no badge), "Staging Heavy Duty - 9919", avatar "KB".
- Title "Timesheets for Kevin Booker"; chip "Date Range: Last year".
- Card: "Clocked Hours" / "WO Hours" 1,296.07; "Completed Hours" / "Tech Time" 1,128.03; "Invoiced Hours" / "Tech Time" 1,090.72.
- Column headers: "Date", "Employee", "Work Order", "Clock In Activity", "Clock In", "Clock Out", "Total Hours", "WO Hours", "Internal Hours", "Modified By", "Modified Date/Time", "Comment".
- Rows (Date | Employee | Work Order | Clock In Activity | Clock In | Clock Out | Total | WO | Internal | Modified By | Modified Date/Time | Comment):
  1. Dec 31 2025 | Russell Lowery | S2-12182 | Replace - Left Side #1 Axle Shac… | 02:04 PM | 03:26 PM | 1.38 | 1.38 | 0.00 | (blank) | N/A | Tech Story Missing.
  2. Dec 31 2025 | Russell Lowery | S2-12181 | Replace - Batteries | 01:34 PM | 02:04 PM | 0.50 | 0.50 | 0.00 | (blank) | N/A | MW: Removed And Replaced Bat…
  3. Dec 31 2025 | Russell Lowery | S2-12181 | Service - Test Batteries | 01:11 PM | 01:34 PM | 0.38 | 0.38 | 0.00 | (blank) | N/A | MW: Due To Difficulties Starting T…
  4. Dec 31 2025 | Russell Lowery | S2-12181 | Service - Test Batteries | 11:55 AM | 11:56 AM | 0.00 | 0.00 | 0.00 | (blank) | N/A | Tech Story Missing.
  5. Dec 31 2025 | Russell Lowery | S2-12181 | Replace - Coolant Filter | 10:12 AM | 11:55 AM | 1.72 | 1.72 | 0.00 | (blank) | N/A | MW: Once Coolant Filter Housing …
  6. Dec 31 2025 | Russell Lowery | S2-12181 | Replace - Coolant Filter Valves | 09:35 AM | 10:12 AM | 0.62 | 0.62 | 0.00 | (blank) | N/A | N/A
  7. Dec 31 2025 | Russell Lowery | S2-12149 | Repair - Perform Brake Fluid Flush | 07:39 AM | 09:35 AM | 1.94 | 1.94 | 0.00 | (blank) | N/A | MW: Raised Trailer Onto Stands T…
  8. Dec 31 2025 | Russell Lowery | S2-12149 | Replace - Axle #2 Brake Shoes A… | 06:41 AM | 07:39 AM | 0.96 | 0.96 | 0.00 | (blank) | N/A | MW: Broke Hydraulic Brake Lines…
  9. Dec 31 2025 | Russell Lowery | S2-12149 | Replace - Axle #3 Left Side Brak… | 06:18 AM | 06:41 AM | 0.38 | 0.38 | 0.00 | (blank) | N/A | MW: Broke Hydraulic Brake Lines…
  10. Dec 30 2025 | Russell Lowery | S2-12149 | Replace - Axle #3 Left Side Brak… | 04:08 PM | 05:05 PM | 0.95 | 0.95 | 0.00 | (blank) | N/A | MW: Broke Hydraulic Brake Lines…
  11. Dec 30 2025 | Russell Lowery | S2-12152 | Service - Bleed Brakes | 02:06 PM | 04:08 PM | 2.03 | 2.03 | 0.00 | (blank) | N/A | MW: Hooked Truck To Trailer To …
  12. a 12th row is cut off at the bottom edge (fragments: "Dec 30 2025", "Russell Lowery", "S2-12152", "Service - Wheels Off Single Or Ta…", "01:17 PM", "02:06 PM", "0.83", "0.83", "0.00", "N/A", "MH: Backed Unit Into Shop, Raise…"; top half of the text cut).
**Look:** Light mode; card shows one row per section (no divider line under Tech Time); card is shorter than in entry 55. Work order numbers blue. No Totals row visible.
**Differences from the caption:**
- The title says "Timesheets for Kevin Booker" while every row's Employee reads "Russell Lowery" (not mentioned in the caption). Otherwise none.
