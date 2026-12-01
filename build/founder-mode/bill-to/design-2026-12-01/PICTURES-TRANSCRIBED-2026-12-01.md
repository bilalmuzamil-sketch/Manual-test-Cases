# Bill To design (1 Dec 2026): what the 30 pictures show

**Coverage:** I opened all 30 pictures listed in the task with the Read tool and looked at each one in full. I could open every one. Pixel sizes: desktop screens 1440x900, phone screens 390x844, address-row renders 1240 wide (533 to 716 tall), full-page renders 910x1287.
**Board text read in full:** `files/project/ServiceFor.dc.html` (page 4, 14,441 bytes) and `files/project/GettingPaid.dc.html` (page 5, 13,482 bytes), 100% read.
**Superseded renders:** I searched every `.html` in `files/project/`. None of the 7 `after-p4-*` pictures is referenced by any board (ServiceFor, GettingPaid or Main).
**Zoom:** PIL could not be loaded in this container, so no picture was enlarged. Every word below was read at the picture's native size. Where a word could not be read, it says "unreadable".
**Read-only:** nothing was written to any external system and nothing was committed.

PRD rules checked (Bill To PRD, 30 Nov 2026): S8-R1 to R7, S8-N1, S7-R1, S10-R6, S11-R5, S11-R6, as listed in the task.

---

## A. Page 4 "Address blocks on invoices and estimates": current renders (address area of page 1 only)

### 1. v5-modern-invoice-4-paid-by-other-remit.png
- **Page / board caption:** Page 4. Row "Invoice billed to someone else, Remit To set (INV-S2-17581, Buda billed to Valders)", column "This build · Modern". Caption: "Three boxes in one row: CUSTOMER "Buda Truck Repair" with Buda's address, BILL TO "Valders Diesel & Fleet Repair", REMIT PAYMENT TO "Staging Lethbridge - 4310"."
- **Words:**
  - Shop header (left): "Staging Heavy Duty - 9919" / "9919 Shepard Road SE" / "Calgary, Alberta" / "T2C 4M5" / "(403) 523 - 0488"
  - Document header (right): "Invoice: INV-S2-17581" / "Invoice date: **Nov 18, 2026**" "Paid date: **Nov 2, 2026**"
  - Section label: "ADDRESSES"
  - Box 1: "CUSTOMER" / **"Buda Truck Repair"** / "8237 Brittney Divide Apt. 463" / "Apt. 891" / "Walshhaven, British" / "Columbia P5H 7C4"
  - Box 2: "BILL TO" / **"Valders Diesel & Fleet Repair"** / "2335 Thomas Well" / "North Walterberg, Yukon" / "Territory E1P 1X4" / "963-871-9453"
  - Box 3: "REMIT PAYMENT TO" / **"Staging Lethbridge - 4310"** / "4310 9 Avenue North" / "Lethbridge, Alberta T1H 6N4" / "(403) 327 - 3405"
  - Asset strip: "ASSET" "2024 INTERNATIONAL CV515" · "UNIT" "854" · "PLATE" "CWI-6765" · "MILEAGE" "11,222" · "ENG HRS" "3,834" · "VIN / SERIAL" "WLKDY421A**9NJGF3Y9**" (last 8 characters bold)
- **Layout:** from left to right: Customer, Bill To, Remit Payment To. Each block is its own white box with rounded corners and a thin gray border, and the three boxes are the same width. Text is left aligned in all three. Headings are in capitals. The Customer block has **no** phone and the Bill To block has a phone. No unit, year, make or model appears in the Customer block. No Ship To banner.
- **Disagreements:** none with the caption or the PRD. A data oddity only: the paid date (Nov 2, 2026) is earlier than the invoice date (Nov 18, 2026).

### 2. v5-modern-invoice-3-paid-by-other-no-remit.png
- **Page / board caption:** Page 4. Row "Invoice billed to someone else, no Remit To set (INV-S2-17581)", column "This build · Modern". Caption: "Customer and Bill To only. Modern shows no Remit block when none is set, as today."
- **Words:** the shop header and document header are the same as picture 1 ("Invoice: INV-S2-17581", "Invoice date: Nov 18, 2026", "Paid date: Nov 2, 2026"). "ADDRESSES".
  - Box 1: "CUSTOMER" / **"Buda Truck Repair"** / "8237 Brittney Divide Apt. 463" / "Apt. 891" / "Walshhaven, British Columbia P5H 7C4"
  - Box 2: "BILL TO" / **"Valders Diesel & Fleet Repair"** / "2335 Thomas Well" / "North Walterberg, Yukon Territory E1P 1X4" / "963-871-9453"
  - The asset strip is the same as picture 1.
- **Layout:** two separate boxes, Customer on the left and Bill To on the right, each about half the width and each with rounded corners and a thin gray border. Text is left aligned. No Remit block and no phone in the Customer block. No Ship To.
- **Disagreements:** none. The same paid-before-invoice date oddity as picture 1 appears here.

### 3. v5-modern-estimate-4-paid-by-other-remit.png
- **Page / board caption:** Page 4. Row "Estimate and part sale billed to someone else", column "This build · Modern estimate". Caption: "Same row as the invoice. An estimate prints the customer's current address."
- **Words:** shop header as in picture 1. Right side: "Estimate: EST-S2-17582" / "Estimate date: **Nov 18, 2026**". "ADDRESSES".
  - Box 1: "CUSTOMER" / **"A & J Truck & Trailer Repair"** / "17483 Shane Drive" / "Patriciashire, Ontario B4Y6L9"
  - Box 2: "BILL TO" / **"Buda Truck Repair"** / "8237 Brittney Divide Apt. 463" / "Apt. 891" / "Walshhaven, British Columbia" / "P5H 7C4" / "839-680-8298"
  - Box 3: "REMIT PAYMENT TO" / **"Staging Lethbridge - 4310"** / "4310 9 Avenue North" / "Lethbridge, Alberta T1H 6N4" / "(403) 327 - 3405"
  - Asset strip: "ASSET" "2017 Ford Transit" · "PLATE" "KXS-6900" · "VIN / SERIAL" "2ZTM0GN6F**HYZT4KXE**"
- **Layout:** three separate boxes, left aligned, in this order: Customer, Bill To, Remit. The Customer block has no phone and the Bill To block has one. No Ship To.
- **Disagreements:** none. Whether the address is the customer's "current" one cannot be judged from the picture.

### 4. v5-modern-partsale-4-paid-by-other-remit.png
- **Page / board caption:** Page 4. Row "Estimate and part sale billed to someone else", column "This build · Modern part sale". Caption: "Same row. Legacy estimate, legacy part sale and batch follow the same rules; they are covered by render tests, not shown here."
- **Words:** shop header as in picture 1. Right side: "Invoice: INV-P2-256" / "Invoice date: **Nov 18, 2026**" "Due date: **Nov 18, 2026**". "ADDRESSES".
  - Box 1: "CUSTOMER" / **"4 Star Truck Repair"** / "6263 Elizabeth Causeway Apt." / "973" / "Raystad, British" / "Columbia V4M 8Y2"
  - Box 2: "BILL TO" / **"7 Star Truck Repair"** / "305 Harris Cape" / "Priscillabury, Nunavut H8A3X9" / "609-461-6502"
  - Box 3: "REMIT PAYMENT TO" / **"Staging Lethbridge - 4310"** / "4310 9 Avenue North" / "Lethbridge, Alberta T1H 6N4" / "(403) 327 - 3405"
  - Below the row: a pill reading "Terms **COD**", then the section heading "PARTS" (cut off at the bottom)
- **Layout:** three separate boxes, left aligned, in this order: Customer, Bill To, Remit. No phone in the Customer block. No asset strip, because this is a part sale with no vehicle. No Ship To.
- **Disagreements:** none. The page 4 caption for the production column says "P2-256", and the render prints it as "Invoice: INV-P2-256".

### 5. v5-modern-invoice-2-one-party-remit.png
- **Page / board caption:** Page 4. Row "Pays for itself: unchanged (INV-S2-17332, Buda)", column "This build · Modern, Remit To set". Caption: "Bill To and Remit Payment To joined in one box with a divider, exactly as today. Pixel-identical to the render before this change."
- **Words:** shop header as in picture 1. Right side: "Invoice: INV-S2-17332" / "Invoice date: **Nov 18, 2026**" "Due date: **Nov 18, 2026**". "ADDRESSES".
  - Left half of the box: "BILL TO" / **"Buda Truck Repair"** / "8237 Brittney Divide Apt. 463" / "Apt. 891" / "Walshhaven, British Columbia P5H 7C4" / "839-680-8298"
  - Right half of the box: "REMIT PAYMENT TO" / **"Staging Lethbridge - 4310"** / "4310 9 Avenue North" / "Lethbridge, Alberta T1H 6N4" / "(403) 327 - 3405"
  - Asset strip: "ASSET" "2021 Kaufman Trailers Of Ne, Inc. Kaufman Trailers Of Ne, Inc." · "UNIT" "854" · "PLATE" "ACS-1791" · "MILEAGE" "109,290" · "VIN / SERIAL" (the value is cut off at the bottom of the render and cannot be read)
- **Layout:** one box spanning the full width, split by a vertical divider into Bill To (left) and Remit Payment To (right). Text is left aligned. There is no "Customer" block, and the Bill To block prints a phone.
- **Disagreements:** none. This matches S8-N1. "Pixel-identical" cannot be checked from one picture.

### 6. v5-modern-invoice-1-one-party-no-remit.png
- **Page / board caption:** Page 4. Row "Pays for itself: unchanged", column "This build · Modern, no Remit To". Caption: "One Bill To block, as today. Pixel-identical."
- **Words:** the same as picture 5, without the Remit half: "BILL TO" / **"Buda Truck Repair"** / "8237 Brittney Divide Apt. 463" / "Apt. 891" / "Walshhaven, British Columbia P5H 7C4" / "839-680-8298". The header and asset strip are the same as picture 5, and the VIN value is cut off.
- **Layout:** one Bill To box spanning the full width, with rounded corners, a thin gray border and left-aligned text. No Customer block and no Remit block.
- **Disagreements:** none.

### 7. v5-legacy-invoice-2-one-party-remit.png
- **Page / board caption:** Page 4. Row "Pays for itself: unchanged", column "This build · Legacy, Remit To set". Caption: "Unchanged except the heading now reads "Remit Payment To"."
- **Words:**
  - Shop header (left): "Staging Heavy Duty -" / "9919" / "9919 Shepard Road SE" / "Calgary, Alberta, T2C 4M5" / "(403) 523 - 0488"
  - Right side: "Invoice: INV-S2-17332" / "Invoice Date: Nov 18, 2026" / "Due date: Nov 18, 2026"
  - Left block: **"Bill To"** / "Buda Truck Repair" / "8237 Brittney Divide Apt. 463" / "Apt. 891" / "Walshhaven, British Columbia, P5H 7C4"
  - Right block: **"Remit Payment To"** / "Staging Lethbridge - 4310" / "4310 9 Avenue North" / "Lethbridge, Alberta, T1H 6N4" / "(403) 327 - 3405"
  - Column heads: "Unit" "VIN/Serial #" "Asset" "Mileage" "Eng Hrs", with a cut-off value "2021 Kaufman"
- **Layout:** no boxes. Bill To is left aligned on the left and Remit Payment To is right aligned on the right. The Bill To block has **no phone**, which agrees with S7-R1. Headings are title case: "Bill To" and "Remit Payment To".
- **Disagreements:** none. This matches S8-R7 and S7-R1. "Invoice Date" with a capital D next to "Due date" with a lower-case d is an existing inconsistency, not part of Bill To.

### 8. v5-legacy-invoice-1-one-party-no-remit.png
- **Page / board caption:** Page 4. Row "Pays for itself: unchanged", column "This build · Legacy, no Remit To". Caption: "Remit Payment To filled with the shop's own details, as today."
- **Words:** the same as picture 7, except the right block reads **"Remit Payment To"** / "Staging Heavy Duty - 9919" / "9919 Shepard Road SE" / "Calgary, Alberta, T2C 4M5" / "(403) 523 - 0488".
- **Layout:** Bill To on the left, left aligned, with no phone. Remit on the right, right aligned, filled with the shop's own details.
- **Disagreements:** none. This matches S8-R6 and S8-R7.

### 9. v6-legacy-invoice-4-paid-by-other-remit.png
- **Page / board caption:** Page 4. Row "Invoice billed to someone else, Remit To set (INV-S2-17581, Buda billed to Valders)", column "This build · Legacy". Caption: "Customer top left, Bill To added in the middle with its text centered, "Remit Payment To" stays on the right. Reshot 2026-11-25 on INV-S2-19339."
- **Words:**
  - Shop header: "Staging Heavy Duty -" / "9919" / "9919 Shepard Road SE" / "Calgary, Alberta, T2C 4M5" / "(403) 523 - 0488"
  - Centre top: the shop logo, a yellow smiley face with no words
  - Right side: "Invoice: INV-S2-19339" / "Invoice Date: Nov 24, 2026" / "Due date: Nov 24, 2026"
  - Left: **"Customer"** / "Rockland Truck Lines" / "29125 Sean Stream" / "West Theresa," / "Saskatchewan Y1G4E4"
  - Middle: **"Bill To"** / "Prairie Rose Oilfield Services" / "523 Smith Fork Apt. 930" / "New Melissa, Manitoba, A9Y" / "5A4"
  - Right: **"Remit Payment To"** / "Staging Lethbridge - 4310" / "4310 9 Avenue North" / "Lethbridge, Alberta, T1H 6N4" / "(403) 327 - 3405"
  - Table: "Unit" (empty) · "VIN/Serial #" "SGR1CDLPMFZ7T0B00" · "Asset" "2023 Sany STH1056..." · "Mileage" "1,598" · "Eng Hrs" "1,598"
- **Layout:** no boxes. Customer is on the left and left aligned, Bill To is in the middle and centered, Remit Payment To is on the right and right aligned. Headings are title case. There is no phone in the Customer or Bill To block. No Ship To.
- **Disagreements:** (a) The row heading names INV-S2-17581 (Buda billed to Valders), but the render is INV-S2-19339 (Rockland billed to Prairie Rose). The caption says so. (b) The Customer block's last line is "West Theresa, / Saskatchewan Y1G4E4", with no comma between province and postal code. Bill To blocks on legacy put a comma there ("New Melissa, Manitoba, A9Y 5A4"; "Walshhaven, British Columbia, P5H 7C4" in picture 7). So the Customer block's address is line by line, but not punctuated "like the Bill To block" (S8-R3). This is minor and could come from the data. (c) Mileage and Eng Hrs are both 1,598, which is a data oddity.

### 10. v6-legacy-invoice-3-paid-by-other-no-remit.png
- **Page / board caption:** Page 4. Row "Invoice billed to someone else, no Remit To set (INV-S2-17581)", column "This build · Legacy". Caption: "Legacy still fills Remit Payment To with the shop's own details, as today. Bill To in the middle is centered. Reshot 2026-11-25 on INV-S2-19339."
- **Words:** the same as picture 9, except the right block reads **"Remit Payment To"** / "Staging Heavy Duty - 9919" / "9919 Shepard Road SE" / "Calgary, Alberta, T2C 4M5" / "(403) 523 - 0488".
- **Layout:** the same as picture 9: Customer left aligned, Bill To centered, Remit right aligned and filled with the shop's details. No phones in the Customer or Bill To block.
- **Disagreements:** (a) The row heading says "(INV-S2-17581)", but the render is INV-S2-19339. The caption says so. (b) The same Customer-address comma difference as picture 9.

### 11. v5-modern-invoice-5-future-shipto-banner.png
- **Page / board caption:** Page 4. Row "Future: Ship To (not in this release)", column "Future · Modern, all four". Caption: "Customer, Bill To and Remit Payment To in the row; Ship To becomes the full-width banner under it. Remit never moves." Row text: example Ship To "Buda Truck Repair, Yard 2 · 4410 Industrial Way (example)".
- **Words:** shop header, document header ("Invoice: INV-S2-17581", "Invoice date: Nov 18, 2026", "Paid date: Nov 2, 2026") and the three boxes are word for word as in picture 1. Under the row is a box: "SHIP TO" / "Buda Truck Repair, Yard 2 · 4410 Industrial Way (example) · Walshhaven, British Columbia P5H 2K1". The asset strip is the same as picture 1.
- **Layout:** the row holds three separate boxes (Customer, Bill To, Remit). Under it, Ship To is a full-width box with rounded corners and a gray border, its address on one line separated by "·", with no phone.
- **Disagreements:** none with the caption. This is a future feature only.

### 12. v5-modern-invoice-6-future-one-party-shipto-remit.png
- **Page / board caption:** Page 4. Row "Future: Ship To", column "Future · Modern, pays for itself + Ship To". Caption: "The joined Bill To / Remit box stays as today; Ship To gets its own box under it."
- **Words:** header ("Invoice: INV-S2-17332", "Invoice date: Nov 18, 2026", "Due date: Nov 18, 2026") and the joined Bill To / Remit box are word for word as in picture 5. Under it is a box: "SHIP TO" / "Buda Truck Repair, Yard 2 · 4410 Industrial Way (example) · Walshhaven, British Columbia P5H 2K1". The asset strip is as in picture 5, and the VIN value is cut off.
- **Layout:** the joined box (Bill To | divider | Remit), then a separate full-width Ship To box underneath.
- **Disagreements:** **The picture agrees with its caption, but not with S8-R1 or with page 4's own rule bullet.** S8-R1 puts at most three blocks in the row in the order Customer, Bill To, Ship To, Remit. Page 4 says Ship To becomes a banner only "when all four would be needed". Here only three blocks are needed, yet modern puts Ship To in a box under the row. The legacy twin (picture 14) puts Ship To in the middle of the row. **So modern and legacy disagree for the same case** (future feature).

### 13. v6-legacy-invoice-5-future-shipto-banner.png
- **Page / board caption:** Page 4. Row "Future: Ship To", column "Future · Legacy, all four". Caption: "Same rule on legacy: Ship To is the banner. Bill To in the middle is centered. Reshot 2026-11-25 on INV-S2-19339."
- **Words:** header, logo and the three blocks (Customer Rockland, Bill To Prairie Rose, Remit Payment To Staging Lethbridge - 4310) are word for word as in picture 9. Under the row is a box: **"Ship To"** / "Buda Truck Repair, Yard 2 · 4410 Industrial Way · Kelowna, British Columbia V1X 7K5 ·" / "(250) 555-0101". The table is as in picture 9.
- **Layout:** three blocks in the row (Customer left aligned, Bill To centered, Remit right aligned). Ship To is a full-width box with rounded corners and a gray border, left aligned, with a title-case heading.
- **Disagreements:** (a) The Ship To text differs from the page's stated example and from the modern twin (picture 11). Legacy prints "Kelowna, British Columbia V1X 7K5 · (250) 555-0101", with no "(example)" and **with a phone**. Modern prints "(example) · Walshhaven, British Columbia P5H 2K1" with no phone. (b) This is the only boxed element on a legacy document. Future feature only. (c) The same Customer-address comma difference as picture 9.

### 14. v6-legacy-invoice-6-future-one-party-shipto-remit.png
- **Page / board caption:** Page 4. Row "Future: Ship To", column "Future · Legacy, pays for itself + Ship To". Caption: "Bill To, Ship To added in the middle with its text centered, Remit Payment To on the right. Reshot 2026-11-25 on INV-S2-19341."
- **Words:**
  - Shop header as in picture 9, then the smiley logo. Right side: "Invoice: INV-S2-19341" / "Invoice Date: Nov 24, 2026" / "Due date: Nov 24, 2026"
  - Left: **"Bill To"** / "Bear Creek Tree Services" / "57380 Robert Passage" / "East Anthonytown, British" / "Columbia, C9M2R1"
  - Middle: **"Ship To"** / "Buda Truck Repair, Yard 2" / "4410 Industrial Way" / "Kelowna, British Columbia V1X" / "7K5" / "(250) 555-0101"
  - Right: **"Remit Payment To"** / "Staging Lethbridge - 4310" / "4310 9 Avenue North" / "Lethbridge, Alberta, T1H 6N4" / "(403) 327 - 3405"
  - Table heads: "Unit" "VIN/Serial #" "Asset" "Mileage" "Eng Hrs". Values are cut off at the bottom and **unreadable**, except "2020 Freightliner".
- **Layout:** no boxes. Bill To is left aligned, Ship To is in the middle and centered, Remit is right aligned. The Ship To block prints a phone and the Bill To block has none.
- **Disagreements:** none with the caption. The bottom row is cut off. See picture 12 for the modern/legacy difference.

---

## B. Page 5 "Getting paid": reversing a paid invoice

### 15. before-p5-reverse-paid-bill-to.png
- **Page / board caption:** Page 5. Row "Reversing a paid invoice (S2-17581, Buda billed to Valders, Paid)", column "Production (same window) · Reverse, paid". Caption: ""This invoice has been paid, please delete payment before reversing." with "Close" only. Nothing says who paid or where the payment is." and "Shot on the Bill To build with this change taken out; production shows the same window."
- **Words:**
  - Top bar: "ShopHub" (with a dropdown arrow), "Dashboard", "Work Orders" (selected), "Schedule", "Customers", "Parts", "Reports", "Searc..." with "Ctrl" "K", "Clock In", a bell icon, "Staging Heavy Duty - 9919", avatar "AS"
  - Left card: "S2-17581", badge "Paid", "Started: Nov 2, 2026", "Total Hours: 4.0 hrs", "Progress" "0%", "Lead technician" "Unassigned", "Service advisor" "Unassigned", "Sales Representative" "Unassigned"
  - Customer card: "Buda Truck Repair", "Contact" "Wendy Lopez", "Phone" "071-234-2245", "Authorizer" "None", "Bill To" "Valders Diesel & Fleet Repair"
  - Asset card: "2024 INTERNATIONAL CV515 854", "Engine" "International 6.6", "Unit #" "854", "VIN/Serial #" (cut off)
  - Tabs: "Lines (1)", "Parts", "Notes", "Stats", "Finance" (selected). Then a kebab menu, a "Customer PO" field, and icons for download, email, print, settings and a second kebab menu.
  - Invoice behind the dialog: "Staging Heavy Duty - 9919", "9919 Shepard Road SE", "Calgary, Alberta", "T2C 4M5", "(403) 523 - 0488", "Invoice: INV-S2-17581", "Invoice date: **Nov 2, 2026**" "Paid date: **Nov 2, 2026**", part of a box showing "…9919" and "…5", then a full-width gray band "Buda Truck Repair · 8237 Brittney Divide Apt. 463, Apt. 891, Walshhaven, British Columbia P5H 7C4", "ASSET 2024 INTERNATIONAL CV515", "UNIT 854", "PLATE CWI-6765", "MILEAGE 11,222", "ENG HRS 3,834", "VIN / SERIAL WLKDY421A9NJGF3Y9", pills "Work Order S2-17581" and "Terms COD", "WORK PERFORMED", "01 Service - CVIP inspection single or tandem axle" "Annual inspection", "SCOPE OF WORK"
  - Dialog: title "Warning", an "×" icon at the top right, body "This invoice has been paid, please delete payment before reversing.", one button "Close" (filled blue)
- **Layout:** a centered modal. The only button is "Close" (title case, filled blue), plus the "×" icon.
- **Disagreements:** (a) The "Close" button is in **title case, not capitals**. S11-R6 says the buttons are "shown in capitals as today", but "today" as shot shows title case. (b) The invoice behind the dialog shows the **old full-width Customer band** (Buda's name · address on one gray line). Page 4 says this band was replaced and that production has no Customer block. So this background is neither true production nor the current build (the caption says the shot was taken on the Bill To build with this change taken out). (c) The invoice date is Nov 2, 2026 here, but the page 4 renders of the same invoice say Nov 18, 2026.

### 16. after-p5-reverse-paid-bill-to.png
- **Page / board caption:** Page 5. Same row, column "This build · Reverse, billed to someone else". Caption: "M6: "This invoice has been paid by Valders Diesel & Fleet Repair. Delete the payment before reversing."" and ""Open Payments" and "Close". Users without View and Manage AP/AR Data or Customers view get "Close" only."
- **Words:** the page behind the dialog is word for word as in picture 15, including the full-width Buda band, with the right end "…Columbia P5H 7C4" visible below the dialog. Dialog: title "Warning", "×" icon, body "This invoice has been paid by Valders Diesel & Fleet Repair. Delete the payment before reversing." (wrapping after "before"), buttons from left to right: **"Open Payments"** (filled blue) and **"Close"** (white with a blue outline).
- **Layout:** "Open Payments" sits directly left of "Close", on the same line and aligned right.
- **Disagreements:** (a) The message text matches S11-R5 word for word. (b) The buttons are in **title case ("Open Payments", "Close"), not capitals** (S11-R6). (c) The invoice behind the dialog shows the **superseded full-width Customer band**, not the three-block row of S8-R1/R5, so this screen was shot on an older layout.

### 17. after-p5-reverse-open-payments-landing.png
- **Page / board caption:** Page 5. Same row, column "This build · Open Payments". Caption: "Opens the Payments tab of the Bill To, Valders Diesel & Fleet Repair, where the Nov 2, 2026 payment of $464.10 can be deleted."
- **Words:**
  - Top bar as in picture 15, with "Customers" selected
  - Left card: "Valders Diesel & Fleet Repair" (with an edit icon), "Address" "2335 Thomas Well" "North Walterberg, Yukon Territ..." "E1P 1X4", "Phone" "963-871-9453", "Credit term" "COD", "Credit limit" "$0.00", "Sales Representative" "Unassigned", "Website" "N/A", "IBS" "N/A", "Contacts" "1", "Assets" "1"
  - Tabs: "Work Orders", "Part Sales", "Contacts (1)", "Assets (1)", "Notes", "Invoices", "Payments (2)" (selected, blue), "Deposits", "Fees & Discounts (0)"
  - Table heads in this order: (expand column) "Date" (with a sort arrow) · "Type" · "No." · "Memo" · "Amount" · "Status" · "Action"
  - Row 1: "Nov 2, 2026" · "Payment" · "-" · "-" · "$464.10" · "Paid" · red trash icon
  - Row 2: "Nov 13, 2024" · "Payment" · "04624J" · "-" · "$1,080.63" · "Paid" · red trash icon
- **Layout:** the Payments tab is open on the Bill To's customer page. Each row has an expand chevron at the left and a red delete icon. There is no "Customer" column on this tab.
- **Disagreements:** none. This matches the caption.

### 18. after-p5-reverse-paid-self.png
- **Page / board caption:** Page 5. Same row, column "This build · Reverse, pays for itself (S2-17510)". Caption: "Today's message, word for word, plus "Open Payments", which opens the customer's own Payments tab."
- **Words:**
  - Top bar as in picture 15, with "Work Orders" selected
  - Left card: "S2-17510", "Paid", "Started: Aug 27, 2026", "Total Hours: -", "Progress" "0%", "Lead technician" "Melanie Garner", "Service advisor" "Amy Medina", "Sales Representative" "Unassigned"
  - Customer card: "Stebner's Truck Repair", "Pinned Notes:" "Quaerat iusto quam adipisci occaecati. Sunt perferendis dolor quam dolore consectetur.", "Contact" "Aaron Mendoza", "Phone" "317-454-4961", "Authorizer" "None", "Bill To" "This customer", "IBS#" "865260"
  - Tabs: "Lines (1)", "Parts (3)", "Notes (1)", "Stats", "Finance" (selected). The "Customer PO" field holds "Policy".
  - Invoice behind the dialog: "Heavy Duty - 9919", "9919 Shepard Road SE", "Calgary, Alberta", "T2C 4M5", "(403) 523 - 0488", "Invoice: INV-S2-17510", "Invoice date: **Aug 31, 2026**", "Due date: **Sep 30, 2026**", a part-hidden box showing "…Interstate Billing", "…20, STN A", "…39", then "ASSET 2024 Freightliner 114sd", "PLATE VQB-1248", "MILEAGE 109,736", "ENG HRS 3,754", "VIN / SERIAL YBE01LYTS**XDLB407P**", pills "Work Order S2-17510", "Customer PO Policy", "Terms Net 30", "WORK PERFORMED", "01 Replace - Right side lower deck spot light on headache rack **Policy** To match with the other lights on the headache rack", "SCOPE OF WORK", "JP: Removed light bracket. Removed light. Cut wiring. Wired in new light. Tested operation. Installed new bracket. Installed new light and secured. Retested. Secured wiring. Job complete."
  - Dialog: "Warning", "×", body "This invoice has been paid, please delete payment before reversing.", buttons from left to right: **"Open Payments"** (filled blue) and **"Close"** (outlined)
- **Layout:** "Open Payments" is beside "Close" on the right.
- **Disagreements:** (a) The message matches S11-R5's self-billed text word for word. (b) The buttons are in **title case, not capitals** (S11-R6). (c) For checking, not confirmed: the sidebar says Bill To "This customer", but the half-hidden address block on the invoice behind the dialog ends in "…Interstate Billing". That name is not "Stebner's Truck Repair", so the self-billed invoice may print a different name in its address block. It may be the customer's billing-address name. (d) The shop name on this invoice is "Heavy Duty - 9919", while the top bar and every other picture say "Staging Heavy Duty - 9919".

### 19. after-p5-phone-reverse-paid-bill-to.png
- **Page / board caption:** Page 5. Same row, column "This build · Phone". Caption: "Same window; the buttons stack full width."
- **Words:**
  - Top: a menu icon, the logo, "Search customers, ...", "Clock In"
  - Card: "S2-17581" "Paid" (with an edit icon), "Customer" "Buda Truck Repair", "Unit #" "854", "Asset" "2024 INTERNATIONAL CV515", "Vin/Serial #" "WLKDY421A9NJGF3Y9", then a cut-off "Li…"
  - Dialog: "Warning", "×", "This invoice has been paid by Valders Diesel & Fleet Repair. Delete the payment before reversing.", then two full-width buttons stacked: **"Open Payments"** (filled, on top) and **"Close"** (outlined, below)
  - Invoice behind (small print, readable): "ADDRESSES"; one box with "BILL TO" / "Valders Diesel & Fleet Repair" / "2335 Thomas Well" / "North Walterberg, Yukon Territory E1P 1X4" / "963-871-9453" joined by a divider to "REMIT PAYMENT TO" / "Staging Heavy Duty - 9919" / "9919 Shepard Road SE" / "Calgary, Alberta T2C 4M5" / "(403) 523 - 0488"; then a full-width gray band **"SERVICE FOR"** / "Buda Truck Repair · 8237 Brittney Divide Apt. 463, Apt. 891, Walshhaven, British Columbia P5H 7C4"; then "ASSET 2024 INTERNATIONAL CV515", "UNIT 854", "PLATE CWI-6765", "MILEAGE 11,222", "ENG HRS 3,834", "VIN / SERIAL WLKDY421A9NJGF3Y9", "Work Order S2-17581", "Terms COD", "WORK PERFORMED", "01 Service - CVIP inspection single or tandem axle" "Annual inspection", "SCOPE OF WORK", "Dfgdfgdfg", "LABOR"
- **Layout:** the buttons stack full width with "Open Payments" above "Close", matching the caption.
- **Disagreements:** (a) The buttons are in **title case, not capitals** (S11-R6). They are stacked, not "beside" each other, as the caption says for phone. (b) The invoice behind the dialog shows the **superseded layout**: Bill To and Remit joined in one box even though the invoice is billed to someone else, and a full-width band headed **"SERVICE FOR"**. That breaks S8-R1, R2 (the heading must be "Customer") and R5 (each block its own box). This phone shot was taken before the page 4 layout and the "Customer" renaming.

---

## C. Page 5: the payer's Invoices tab (CHANGED pictures)

### 20. after-p5-aj-invoices.png
- **Page / board caption:** Page 5. Row "The payer's Invoices tab", column "This build · A & J, Invoices". Caption: "New column after No.: header "Customer", naming the customer the work was for. Renamed from "Service For" in Fabian's review; reshot 2026-11-16." and "The column is hidden when no row on the tab is billed for someone else."
- **Words:**
  - Top bar as in picture 15, with "Customers" selected
  - Left card: "A & J Truck & Trailer Repair" (with an edit icon), "Address" "17483 Shane Drive" "Patriciashire, Ontario" "B4Y6L9", "Phone" "885-670-3999", "Credit term" "COD", "Credit limit" "$0.00", "Sales Representative" "Unassigned", "Website" "N/A", "IBS" "N/A", "Bill Invoices To" "Mayfield Heights Truck Centre" "Change" (blue link), "Contacts" "1", "Assets" "1"
  - Tabs: "Work Orders (2)", "Part Sales", "Contacts (1)", "Assets (1)", "Notes", "Invoices (2)" (selected), "Payments (1)", "Deposits", "Fees & Discounts (0)"
  - Toolbar from left to right: "Balance: $1,679.02" (amount in green), "Search" (magnifier), an "Open only" toggle (on), icons for download, email and print, then "Issue Credit" (outlined button) and "New Payment" (pale blue, looks disabled)
  - Table heads in this order: (checkbox) · "Date" · "Type" · "No." · **"Customer"** · "Memo" · "Total" · "Balance" · "Status" · "Action"
  - Row 1: "Oct 30, 2026" · "Invoice" · "S2-17513" · "Orchard City Truck & Trailer Repair" · "-" · "$1,083.27" · "$1,083.27" · "Unpaid" (red badge)
  - Row 2: "Oct 30, 2026" · "Invoice" · "S2-17362" · "Phillipsburg Truck & Trailer Repair" · "-" · "$596.75" · "$595.75" · "Partially Paid" (orange badge)
- **Layout:** the "Customer" column sits right after "No." There is no "Service For" column. The balance adds up: 1,083.27 + 595.75 = 1,679.02.
- **Disagreements:** none. This matches S10-R6 and the caption. Whether the column hides when no row is billed for someone else cannot be checked from this picture. A & J is itself billed to another customer ("Bill Invoices To: Mayfield Heights Truck Centre") while also paying for others; this is data, not a rule.

### 21. after-p5-aj-rows-selected.png
- **Page / board caption:** Page 5. Row "Payment limited to the Bill To", column "This build · Rows picked". Caption: "The same, with the Customer column." The production caption says: "Both invoices ticked; New Payment turns on."
- **Words:** the same as picture 20, except both row checkboxes are ticked and a footer row reads "Totals selected" "$1,680.02" (under Total) "$1,679.02" (under Balance). "New Payment" is now strong blue (enabled), and "Issue Credit" is greyed (looks disabled).
- **Layout:** the column order is the same as picture 20, and the Customer column is present. The totals add up: 1,083.27 + 596.75 = 1,680.02 and 1,083.27 + 595.75 = 1,679.02.
- **Disagreements:** none.

### 22. after-p5-phone-aj-invoices.png
- **Page / board caption:** Page 5. Row "Invoice email, the portal, phone", column "This build · Phone". Caption: "Same order as production. Nothing phone-only."
- **Words:**
  - Top: menu icon, logo, "Search customers, ...", "Clock In"
  - Card: "A & J Truck & Trailer Repair" (with an edit icon), "Address" "17483 Shane DrivePatriciashire, OntarioB4Y6L9" (printed run together like this), "Phone" "885-670-3999", "Credit term" "COD", "Credit limit" "$0.00", "Sales Representative" "Unassigned", "Website" "N/A", "IBS" "N/A", "Bill Invoices To" "Mayfield Heights Truck Centre" "Change", "Contacts" "1", "Assets" "1"
  - Tab strip (scrollable, with left and right arrows): "rs (2)" (cut off), "Part Sales", "Contacts (1)", "Assets (1)", "Notes" (cut off)
  - "Balance: $1,679.02", "Search", "Open only" toggle (on), download, email and print icons, a full-width "Issue Credit" (outlined), a full-width "New Payment" (pale, looks disabled)
- **Layout:** the customer card comes first, then the tabs, then the toolbar. **The invoices table is below the fold and not visible**, so the "Customer" column cannot be checked on phone from this picture.
- **Disagreements:** (a) The picture does not show the Invoices table at all, so it cannot confirm S10-R6 on phone. (b) The address prints run together with no spaces or line breaks ("17483 Shane DrivePatriciashire, OntarioB4Y6L9"). This is an existing phone display issue outside Bill To and the caption does not mention it.

### 23. after-p5-valders-invoices-all.png
- **Page / board caption:** Page 5. Row "The payer's Invoices tab", column "This build · Valders, Open only off". Caption: "S2-17581, Customer "Buda Truck Repair", Paid."
- **Words:**
  - Left card: "Valders Diesel & Fleet Repair", "Address" "2335 Thomas Well" "North Walterberg, Yukon Territ..." "E1P 1X4", "Phone" "963-871-9453", "Credit term" "COD", "Credit limit" "$0.00", "Sales Representative" "Unassigned", "Website" "N/A", "IBS" "N/A", "Contacts" "1", "Assets" "1"
  - Tabs: "Work Orders", "Part Sales", "Contacts (1)", "Assets (1)", "Notes", "Invoices (1)" (selected), "Payments (2)", "Deposits", "Fees & Discounts (0)"
  - Toolbar: "Balance: $0.00", "Search", "Open only" toggle (**off**), download, email and print icons, "Issue Credit", "New Payment" (pale)
  - Table heads in this order: (checkbox) · "Date" · "Type" · "No." · **"Customer"** · "Memo" · "Total" · "Balance" · "Status" · "Action"
  - Row: "Nov 2, 2026" · "Invoice" · "S2-17581" · "Buda Truck Repair" · "-" · "$464.10" · "$0.00" · "Paid" (green badge)
- **Layout:** the Customer column comes after No.
- **Disagreements:** none. This matches the caption and S10-R6.

---

## D. Superseded page 4 renders, not shown on any board (full page 1 of each document)

Common fine print on all seven (the same warranty paragraph): "Any warranties on the parts and accessories sold hereby are made by the manufacturer. You understand and agree that we make no warranties of any kind unless expressed in writing. You hereby authorize us to perform the repair work herein set forth and to purchase the necessary material and parts to perform such repair work. You agree that we are not responsible for loss or damage to your vehicle or articles left in your vehicle in case of fire, theft, or any other cause beyond our control or for any delays caused by unavailability of parts or delays in part shipments by the supplier or transporter. In addition, you agree that we are not responsible for damages to your vehicle from freezing due to lack of antifreeze. You hereby grant our employees permission to operate your vehicle on streets, highways, or elsewhere for the purpose of testing and/or inspection. You acknowledge and agree that an express mechanic's lien on your vehicle is granted to secure payment of this invoice for the repair work detailed in this invoice."

### 24. after-p4-batch.png (not shown on any board)
- **Words:** "Staging Heavy Duty -" / "9919" / "9919 Shepard Road SE" / "Calgary, Alberta, T2C 4M5" / "(403) 523 - 0488". Right side: "Invoice: INV-S2-17581" / "Invoice Date: Nov 2, 2026" / "Due date: Nov 2, 2026". **"Bill To"** / "Valders Diesel & Fleet Repair" / "2335 Thomas Well" / "North Walterberg, Yukon Territory, E1P 1X4". **"Remit payment to"** / "Staging Heavy Duty - 9919" / "9919 Shepard Road SE" / "Calgary, Alberta T2C 4M5" / "(403) 523 - 0488". A gray band: "CUSTOMER" / "Buda Truck Repair · 8237 Brittney Divide Apt. 463, Apt. 891, Walshhaven, British" / "Columbia P5H 7C4". Table: "Unit" "854" · "VIN/Serial #" "WLKDY421A9NJGF3Y9" · "Asset" "2024 INTERNATIONAL CV515" · "Mileage" "11,222" · "Eng Hrs" "3,834"; "Service Order" "S2-17581" · "Terms" "COD" · "Due date" "Nov 2, 2026" · "Customer PO" · "Authorizer". "Description" "Quantity" "Rate" "Amount"; "Service - CVIP inspection single or tandem axle" / "Annual inspection" / "Labor" "Dfgdfgdfg" "$400.00"; "Line Total" "$400.00". Totals: "Labor $400.00", "Parts $0.00", "Shop supplies $42.00", "Subtotal $442.00", "GST (5%) $22.10", "Total $464.10", "Payments", "Nov 2, 2026 - Cash $464.10", "Balance $0.00". The warranty paragraph. "Customer signature:", "Printed name:", "Date:". "GST# 812694966 RT0001", "Software Powered by ShopView", and in the footer "Software Powered by ShopView" "Page 1 of 7".
- **Layout:** legacy. Bill To on the left (left aligned, no phone) and Remit on the right (right aligned). The Customer appears only as a full-width gray rounded band below, on one line separated by "·".
- **Disagreements:** this is the superseded layout. The heading reads "Remit payment to" (S8-R7 requires "Remit Payment To"). There is no Customer block in the row (S8-R1, R6) and the Customer address is on one line (S8-R3). "Software Powered by ShopView" prints twice.

### 25. after-p4-legacy-invoice-billed-to-other.png (not shown on any board)
- **Words:** the same header, Bill To (Valders), "Remit payment to" (Staging Heavy Duty - 9919) and "CUSTOMER" band (Buda) as picture 24. The table and totals are the same as picture 24, except the line reads "Labor Annual inspection" / "Dfgdfgdfg". The fine print and signature lines are the same. Footer: "GST# 812694966 RT0001" · "Powered by ShopView" · "INV-S2-17581 - Page 1 / 2".
- **Layout and disagreements:** the same as picture 24: superseded, with "Remit payment to" in lower case and the Customer as a one-line band.

### 26. after-p4-legacy-estimate-billed-to-other.png (not shown on any board)
- **Words:** "Staging Heavy Duty -" / "9919" + address. Right side: "Estimate: EST-" / "S2-17582" / "Invoice Date: Nov 15, 2026" / "Due date: Nov 15, 2026". **"Bill To"** / "Buda Truck Repair" / "8237 Brittney Divide Apt. 463" / "Apt. 891" / "Walshhaven, British Columbia, P5H 7C4". **"Remit payment to"** / the shop's details as in picture 24. A band: "CUSTOMER" / "A & J Truck & Trailer Repair · 17483 Shane Drive, Patriciashire, Ontario B4Y6L9". "Unit" (empty) · "VIN/Serial #" "2ZTM0GN6FHYZT4KXE" · "Asset" "2017 Ford Transit" · "Mileage" "0" · "Eng Hrs" "0"; "Service Order" "S2-17582" · "Terms" "COD" · "Due date" "Nov 15, 2026"; "Description Quantity Rate Amount"; "Labor $0.00", "Parts $0.00", "Subtotal $0.00", "GST (5%) $0.00", "Total $0.00", "Payments", "Balance $0.00". The fine print and signature lines. Footer: "GST# 812694966 RT0001" · "Powered by ShopView" · "EST-S2-17582 - Page 1 / 1".
- **Disagreements:** superseded, as picture 24. It also labels an estimate with "Invoice Date" and shows a "Due date", which are existing labels outside Bill To.

### 27. after-p4-legacy-part-sale-no-vehicle.png (not shown on any board)
- **Words:** header as in picture 24. Right side: "Estimate: EST-P2-254" / "Invoice Date: Nov 15, 2026" / "Due date: Nov 15, 2026". **"Bill To"** / "7 Star Truck Repair" / "305 Harris Cape" / "Priscillabury, Nunavut, H8A3X9". **"Remit payment to"** / the shop's details. A band: "CUSTOMER" / "4 Star Truck Repair · 6263 Elizabeth Causeway Apt. 973, Raystad, British Columbia V4M 8Y2". "Parts Order" "P2-254" · "Terms" "COD" · "Due date" "Nov 15, 2026" · "Customer PO" · "Authorizer"; "Description Quantity Rate Amount"; "Subtotal $0.00", "GST (5%) $0.00", "Total $0.00", "Payments", "Balance $0.00". The fine print and signature lines. Footer: "GST# 812694966 RT0001" · "Powered by ShopView" · "EST-P2-254 - Page 1 / 1".
- **Disagreements:** superseded, as picture 24. The file name says "part sale" but the document prints as an **Estimate** (EST-P2-254), not P2-256 as used on page 4.

### 28. after-p4-modern-invoice-billed-to-other.png (not shown on any board)
- **Words:** "Staging Heavy Duty - 9919" / "9919 Shepard Road SE" / "Calgary, Alberta" / "T2C 4M5" / "(403) 523 - 0488". Right side: "Invoice: INV-S2-17581" / "Invoice date: **Nov 2, 2026**" "Paid date: **Nov 2, 2026**". "ADDRESSES". A joined box: "BILL TO" / **"Valders Diesel & Fleet Repair"** / "2335 Thomas Well" / "North Walterberg, Yukon Territory E1P 1X4" / "963-871-9453" | "REMIT PAYMENT TO" / **"Staging Heavy Duty - 9919"** / "9919 Shepard Road SE" / "Calgary, Alberta T2C 4M5" / "(403) 523 - 0488". A gray band: "CUSTOMER" / "Buda Truck Repair · 8237 Brittney Divide Apt. 463, Apt. 891, Walshhaven, British Columbia P5H 7C4". "ASSET 2024 INTERNATIONAL CV515", "UNIT 854", "PLATE CWI-6765", "MILEAGE 11,222", "ENG HRS 3,834", "VIN / SERIAL WLKDY421A**9NJGF3Y9**". "Work Order **S2-17581**", "Terms **COD**". "WORK PERFORMED", "01 Service - CVIP inspection single or tandem axle" "Annual inspection", "SCOPE OF WORK" "Dfgdfgdfg", "LABOR" "Service - CVIP inspection single or tandem axle" "$400.00", "Line total **$400.00**". "SUMMARY": "Labor $400.00", "Parts $0.00", "Shop supplies $42.00", "**Subtotal** **$442.00**", "GST (5%) $22.10", "**Total** **$464.10**", "Payments", "Nov 2, 2026 - Cash $464.10", "**Balance** **$0.00**". The fine print. "CUSTOMER SIGNATURE", "PRINTED NAME", "DATE". Footer: "GST# 812694966 RT0001" · "Powered by **ShopView**" (ShopView in blue) · "INV-S2-17581 - Page 1 / 1".
- **Disagreements:** superseded. Bill To and Remit are joined in one box although the invoice is billed to someone else (S8-R5 requires each block in its own box). The Customer is a one-line band below, not a block in the row (S8-R1, R3).

### 29. after-p4-modern-estimate-billed-to-other.png (not shown on any board)
- **Words:** header as in picture 28. Right side: "Estimate: EST-S2-17582" / "Estimate date: **Nov 15, 2026**". "ADDRESSES". A single full-width box: "BILL TO" / **"Buda Truck Repair"** / "8237 Brittney Divide Apt. 463" / "Apt. 891" / "Walshhaven, British Columbia P5H 7C4" / "839-680-8298". A band: "CUSTOMER" / "A & J Truck & Trailer Repair · 17483 Shane Drive, Patriciashire, Ontario B4Y6L9". "ASSET 2017 Ford Transit", "PLATE KXS-6900", "VIN / SERIAL 2ZTM0GN6F**HYZT4KXE**". "Work Order **S2-17582**", "Terms **COD**". "WORK SUMMARY". "SUMMARY": "Labor $0.00", "Parts $0.00", "**Subtotal $0.00**", "GST (5%) $0.00", "**Total $0.00**". The fine print. "CUSTOMER SIGNATURE", "PRINTED NAME", "DATE". Footer: "GST# 812694966 RT0001" · "Powered by ShopView" · "EST-S2-17582 - Page 1 / 1".
- **Disagreements:** superseded. There is no Remit block (this render had no Remit To set). The Customer is a one-line band, not a block in the row (S8-R1, R3, R5).

### 30. after-p4-modern-part-sale-no-vehicle.png (not shown on any board)
- **Words:** header as in picture 28. Right side: "Estimate: EST-P2-254" / "Estimate date: **Nov 15, 2026**". "ADDRESSES". "BILL TO" / **"7 Star Truck Repair"** / "305 Harris Cape" / "Priscillabury, Nunavut H8A3X9" / "609-461-6502". A band: "CUSTOMER" / "4 Star Truck Repair · 6263 Elizabeth Causeway Apt. 973, Raystad, British Columbia V4M 8Y2". "Terms **COD**". "PARTS". "SUMMARY": "Parts $0.00", "**Subtotal $0.00**", "GST (5%) $0.00", "**Total $0.00**". The fine print. "CUSTOMER SIGNATURE", "PRINTED NAME", "DATE". Footer: "GST# 812694966 RT0001" · "Powered by ShopView" · "EST-P2-254 - Page 1 / 1".
- **Disagreements:** superseded, as picture 29. The file name says "part sale" but it prints as an Estimate (EST-P2-254).

---

## Disagreements found

**Against the PRD (these matter for cases):**
1. **Buttons are in title case, not capitals (S11-R6):** "Open Payments" and "Close" appear in title case in after-p5-reverse-paid-bill-to.png, after-p5-reverse-paid-self.png and after-p5-phone-reverse-paid-bill-to.png. The "today" shot, before-p5-reverse-paid-bill-to.png, also shows "Close" in title case, so "in capitals as today" does not match what any picture shows.
2. **Reverse screens show the superseded invoice layout behind the dialog (S8-R1, R2, R5):**
   - after-p5-reverse-paid-bill-to.png and before-p5-reverse-paid-bill-to.png show a full-width Buda Customer band.
   - after-p5-phone-reverse-paid-bill-to.png shows Bill To and Remit joined in one box and a band headed **"SERVICE FOR"**, not "Customer", on an invoice billed to someone else.
   - These page 5 screens were shot on an older layout than page 4.
3. **Future Ship To, pays for itself, modern (v5-modern-invoice-6-future-one-party-shipto-remit.png):** with only three blocks needed, Ship To is put in a box under the row. S8-R1's order (Bill To, Ship To, Remit in the row) and page 4's "banner only when all four would be needed" both say otherwise, and the legacy twin (v6-legacy-invoice-6) puts Ship To in the middle of the row. Modern and legacy are inconsistent. The caption matches the picture. Future feature only.
4. **Future Ship To content differs between designs:** v6-legacy-invoice-5-future-shipto-banner.png prints "Kelowna, British Columbia V1X 7K5 · (250) 555-0101", with a phone and no "(example)". v5-modern-invoice-5-future-shipto-banner.png prints "(example) · Walshhaven, British Columbia P5H 2K1" with no phone. The page states the example as "Buda Truck Repair, Yard 2 · 4410 Industrial Way (example)". The legacy Ship To in v6-legacy-invoice-6 also prints a phone. Future feature only.
5. **Legacy Customer block address punctuation (S8-R3 "like the Bill To block"):** v6-legacy-invoice-3, -4 and -5 print "West Theresa, / Saskatchewan Y1G4E4", with no comma before the postal code. Legacy Bill To blocks print "City, Province, Postal" (for example "New Melissa, Manitoba, A9Y 5A4"). This is minor and may come from the data.

**Against the board captions or the board's own text:**
6. The page 4 rows for v6-legacy-invoice-4 and v6-legacy-invoice-3 are headed INV-S2-17581 (Buda billed to Valders), but the renders are INV-S2-19339 (Rockland billed to Prairie Rose). The captions and page intro disclose this reshoot.
7. before-p5-reverse-paid-bill-to.png is captioned as the production window, but the invoice behind it carries a Customer band, which page 4 says production does not have. The caption says it was "shot on the Bill To build with this change taken out", so the background is not a true production render.
8. after-p5-phone-aj-invoices.png ("Same order as production") does not show the Invoices table at all (it is below the fold), so the phone picture cannot confirm the "Customer" column (S10-R6). The address on it prints run together ("17483 Shane DrivePatriciashire, OntarioB4Y6L9").

**To check, not confirmed (the picture is partly hidden):**
9. after-p5-reverse-paid-self.png: the sidebar says Bill To "This customer", but the half-hidden address block on the invoice ends "…Interstate Billing", which is not the customer name "Stebner's Truck Repair". The invoice header also says "Heavy Duty - 9919" while everything else says "Staging Heavy Duty - 9919".

**Data oddities (not rule breaks):**
10. INV-S2-17581 shows "Invoice date: Nov 18, 2026" with "Paid date: Nov 2, 2026" in v5-modern-invoice-3, -4 and -5. The same invoice shows invoice date Nov 2, 2026 in after-p5-reverse-paid-bill-to.png and the after-p4 renders. Mileage and Eng Hrs are both 1,598 in the v6 legacy renders.

**Superseded renders (expected, not shown on any board):** all 7 `after-p4-*` pictures show the old layout. They use "Remit payment to" in lower case on legacy (against S8-R7), print the Customer as a one-line full-width band rather than a block in the row (against S8-R1, R3, R6), and on modern join Bill To and Remit in one box even when the invoice is billed to someone else (against S8-R5). after-p4-*-part-sale-no-vehicle print as "Estimate: EST-P2-254". The legacy estimates use "Invoice Date". after-p4-batch prints "Software Powered by ShopView" twice.

**Pictures that agree with their caption and the PRD:** v5-modern-invoice-1, -2, -3 and -4, v5-modern-estimate-4, v5-modern-partsale-4, v5-legacy-invoice-1 and -2, v6-legacy-invoice-3 and -4 (apart from items 5 and 6), after-p5-reverse-open-payments-landing, after-p5-aj-invoices, after-p5-aj-rows-selected and after-p5-valders-invoices-all. In all of these:
- the Customer block has no phone;
- the legacy Bill To block has no phone;
- legacy blocks are left aligned, centered and right aligned as required;
- each modern block is its own box, and a modern invoice that pays for itself keeps one joined box with a divider;
- the M6 message texts match S11-R5 word for word;
- the "Customer" column sits after "No.".
