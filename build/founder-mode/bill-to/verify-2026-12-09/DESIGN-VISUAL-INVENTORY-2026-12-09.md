# Design visual inventory - Bill To design 1796737277-68ef (9 Dec 2026, worker C)

Rule 126 / skill 21 §4b. The design is 8 boards of captions around **150 real screenshots and PDF renders** (131 placed on boards, 19
files in `shots/` that no board shows). The look is read from the pictures: every one of the 150 was viewed (139 at half size in 2x2
contact sheets with the file name under each (rebuild them with `python3 _c_tools/make_montages.py`; not kept, 30 MB); the ones a verdict turns on were viewed or cropped at
full size: `after-p2-long-bill-to-hover.png`, `after-p4-legacy-estimate-billed-to-other.png`, the Invoices tab headings
(`_c_montage/crop-headers.png`, current vs 1 Dec copy) and the reverse window buttons (`_c_montage/c3.png`).
`design_visual_inventory.py` was not run: it renders component boards (and caches under /tmp, which this worker may not touch); these
boards hold only picture frames, so this hand-made inventory is the one it would produce (same choice as the 9 Nov pass).
Light theme only (no board draws dark); widths 1440 (and 1440 x 1300), 1600 (asset search), 390 (phone); documents 910 / 1240 / 816 wide.
Classes: COVERED (live case ids), OUT-OF-SCOPE (with the written source), SPEC-CONFLICT (question), CASE-NEEDED (draft). **Unclassified: 0.**

## A. Screens and states (picture -> what the design shows -> class)

| # | Screen / state (picture) | Look and Bill To words shown | Class |
|---|---|---|---|
| V01 | New Customer, field empty (after-p1-new-customer-field-empty; orphan duplicate after-p1-new-customer) | Full-width select "Bill Invoices To" / "This customer" below Credit Terms / Credit Limit, above Sales Representative; no help line; Address 1 with "+", no Address 2 | COVERED 10005355 (1440 + 1536), 10000642 |
| V02 | New Customer, list open (field-open) | List below the field over Sales Rep and Notes; row 1 "Lone Star Fleet Services (this customer)" blue on light blue; then A to Z black on white; field text selected, arrow up | COVERED 10005356 |
| V03 | New Customer, searching / picked (field-search, field-picked) | 2 rows: (this customer), the match; picked name in full, label blue | COVERED 10005357 |
| V04 | Edit Customer, saved default (edit-customer-buda) | Field with payer; small grey help line "New work orders and part sales bill to this customer. Existing ones don't change."; Address 2 with x | COVERED 10005358 (1440 + 1536) |
| V05 | Edit Customer list open / searching (edit-customer-buda-open, -search) | (this customer) first; current pick blue on light blue in its A to Z place | COVERED 10005359 |
| V06 | Counter Sale Edit Customer (edit-customer-counter-sale) | No field, no help line, no gap: Credit Terms / Credit Limit then Sales Representative | COVERED 10005360, 10005312 |
| V07 | Customer card line (buda-page) | Under IBS: bold "Bill Invoices To", name, blue "Change" on its own line; divider; counters | COVERED 10005361 |
| V08 | Customer that bills itself (before-p1-buda-page, after-p5-orchard-invoices card) | Card ends IBS -> divider -> Contacts / Assets; no line, no Pays for | COVERED 10005362 |
| V09 | Bill Invoices To window (buda-change-dialog) | Small centred window, title, blue x, grey help line on 2 lines, one field, "Cancel" grey then "Save" blue | COVERED 10005363, 10005422 |
| V10 | Bill Invoices To window, list open (buda-change-dialog-open) | List opens upward over the app's top bar; 9 rows; current pick highlighted | COVERED 10005427, 10005483 (sheet answer 12) |
| V11 | Payer card (aj-page) | Third counter "Pays for", number 1 blue, Contacts / Assets black; payer also shows its own "Bill Invoices To" + Change | COVERED 10005364, 10005370 |
| V12 | Pays for tooltip (aj-pays-for-tooltip) | Dark grey, white text "Customers billed to this customer by default", under the counters row from the card's left | COVERED 10005365 |
| V13 | Pays for window (aj-pays-for-dialog) | Large title "A & J Truck & Trailer Repair pays for", grey line, bulleted underlined blue link, grey "Close", x | COVERED 10005366 |
| V14 | No AP/AR: New Customer (mary-new-customer) | No field; window closes up; Address 1 "+" | COVERED 10005367 |
| V15 | No AP/AR: card and Edit Customer (mary-buda-page, mary-edit-customer-buda) | Line without Change; Edit Customer without field / help line | COVERED 10005368 |
| V16 | Customer page on a phone (phone-buda-page) | Label under IBS; name and blue Change on one line | COVERED 10005369 |
| V17 | Work order card, This customer (wo-self-card) | "Bill To" small grey label / "This customer" under Authorizer; no border, arrow or button at rest | COVERED 10005371 |
| V18 | Bill To list open (wo-billto-open) | Field bordered, text selected, arrow up; list opens upward, wider than the card, over the lines table edge; (this customer) highlighted | COVERED 10005426 (sheet answer 12), 10005372 step 1 |
| V19 | Searching / no match (wo-billto-search, wo-billto-no-match) | List below the field; "Vald" -> (this customer), Uvalde..., Valders...; "zzqx" -> only (this customer), no "no results" text | COVERED 10005372 |
| V20 | Picked (wo-billto-picked) | No toast; name cut at the card edge "Valders Diesel & Fleet Re" with no "..." (shot before PRD v22) | COVERED 10005373 (save look); the cut name is superseded by V21 (S3-R10, design's own note) |
| V21 | Long name, hover (long-bill-to-hover) | Field "Helena-West Helena H..."; dark tooltip with the full name on 2 lines, directly under the field, **from the window's left edge, no arrow** | COVERED 10005473, 10005522 (words); place: SPEC-CONFLICT with the design library -> QUESTIONS-C question A (10005419) |
| V22 | Phone long name / tap (phone-long-bill-to, -tap) | Field "Helena-West Helena Heavy Duty Truck & Eq..."; tap shows the full name in a dark box under the field | COVERED 10005474, 10000685 |
| V23 | Current Bill To in its A to Z place (current-bill-to-a-z) | List upward; "Aberdeen Truck Repair" highlighted between "Aberdeen Diesel Services LLC" and "Abilene Mechanical Services" | COVERED 10005523, 10005313 |
| V24 | Billed to someone else (wo79-card) | "Bill To" / payer name; nothing added to card or work order header | COVERED 10005373, 10000659 |
| V25 | Authorizer list (authorizer-open, -scrolled; before-p2-authorizer-open) | Opens upward; "No authorizer" one line; each contact two lines (name black, customer smaller grey); payer's contact last | COVERED 10005374; self-billed one-line list 10005375 |
| V26 | Change Customer while a deposit is held (wo77-change-customer) | Two-arrow icon blue (enabled) at the card's top right | OUT-OF-SCOPE as a look (production control, ruling V26 9 Nov 2026); presence COVERED 10005382 step 1; behaviour 10000725, 10005321 |
| V27 | Work Order Log (wo-log) | Event "Bill To changed"; Details bold "Bill To:" then two underlined blue names with an arrow | COVERED 10005379, 10000807 |
| V28 | Part sale card (part-sale-card) | Bill To row after Authorizer, same style | COVERED 10005376 |
| V29 | New Work Order (new-work-order) | Identical to production: Customer + Add, Asset + Add, Asset Here?, View open work orders, Save | COVERED 10005377 |
| V30 | Work order on a phone (phone-wo79-card) | Details open ("Hide Details"); Bill To under Authorizer | COVERED 10005378 |
| V31 | Invoiced card / tooltip (invoiced-card, invoiced-tooltip) | Read-only row like the others; tooltip M4 one line under the card **from the window's left edge** | COVERED 10005380; place -> question A, 10005419 |
| V32 | Invoiced toast (invoiced-toast) | Red toast bottom right, white triangle, M4, white "Go To Invoice" then "Close" | COVERED 10005381, 10005421 |
| V33 | Deposit card / tooltip (deposits-card, deposits-tooltip) | Read-only; M1 tooltip one long line at the window's bottom left | COVERED 10005382; place -> question A |
| V34 | Deposit toast, admin (deposits-toast) | Red toast, M1 over 3 lines, "Open Deposits" then "Close" | COVERED 10005383 |
| V35 | Deposit, no AP/AR (mary-deposits-card, -toast) | Bill To shown; toast M1 with "Close" only, beside the text | COVERED 10005384, 10000711 |
| V36 | Deposit toast on a phone (mary-phone-deposits-toast) | Full-width red toast, 5 lines, "Close" only | COVERED 10005385, 10000718 |
| V37 | Credit Hold banner + pill (credit-hold-banner) | Red-outlined "Credit Hold" pill beside "Approved"; full-width pink banner under the tab bar, red M2 text (no full stop), red "Change Bill To" bottom right | COVERED 10005386 (1440 + 1536), 10005428 |
| V38 | Banner on Finance (credit-hold-finance) | Same banner under the Finance toolbar; toolbar unchanged; **the on-screen estimate still shows the old "SERVICE FOR" strip** | COVERED 10005429 (CHANGE: note to ignore the out-of-date document) |
| V39 | Change Bill To (credit-hold-change-bill-to) | Page scrolls; list opens upward; (this customer), then the current Bill To highlighted second (outside the first 50), then A to Z | COVERED 10005387, 10005472 |
| V40 | Counter Sale not offered (counter-sale-not-offered) | "Gennadiy" typed -> only (this customer) | COVERED 10005372 (CHANGE: full name) |
| V41 | Phone Credit Hold + Change Bill To (phone-credit-hold, -change-bill-to) | Pill in the phone summary card; banner wraps 2 lines above line 1; list opens with the current Bill To highlighted | COVERED 10005430, 10000740 |
| V42 | Modern invoice billed to someone else, Remit set (v5-modern-invoice-4) | "ADDRESSES"; three equal white rounded boxes CUSTOMER / BILL TO / REMIT PAYMENT TO, bold names, left aligned; Customer box no phone; asset strip below. Province split "British / Columbia P5H 7C4" (made before S8-R3a) | COVERED 10005388, 10005400, 10000753; line breaks by 10005525, 10005478 |
| V43 | Legacy invoice billed to someone else (v6-legacy-invoice-4) | Customer left / Bill To centred / Remit Payment To right, bold title-case headings, no boxes; Customer block no comma before postal code and Bill To postal code split "A9Y / 5A4" (made 25 Nov, before the 2 Dec fix) | COVERED 10005389 (CHANGE: picture note, 2 Dec picture added), 10005394, 10005395, 10005333 |
| V44 | Legacy postal together (after-p4-legacy-postal-together) | "Walshhaven," then "British Columbia, P5H 7C4"; "North Walterberg," then "Yukon Territory, E1P 1X4" | COVERED 10005524, 10005479 |
| V45 | Modern postal together (after-p4-modern-postal-together) | "Walshhaven," then "British Columbia P5H 7C4" (no comma). **Shop header "Calgary, Alberta" / "T2C 4M5" on two lines** while the caption says the rule covers the shop address | COVERED 10005525, 10005478; shop address -> QUESTIONS-C question B |
| V46 | Modern, no Remit To (v5-modern-invoice-3) | Two half-width boxes, no Remit box | COVERED 10005390, 10000926 |
| V47 | Legacy, no Remit To (v6-legacy-invoice-3) | Remit Payment To filled with the shop's details; middle centred | COVERED 10005391, 10005339 |
| V48 | Modern estimate (v5-modern-estimate-4) | "Estimate: EST-..."; same three boxes | COVERED 10005392, 10000755 |
| V49 | Modern part sale invoice (v5-modern-partsale-4) | Three boxes; no asset strip; "Terms COD" pill; "PARTS" | COVERED 10005393, 10000763 |
| V50 | Pays for itself, modern, Remit set (v5-modern-invoice-2) | One joined box BILL TO / REMIT PAYMENT TO with a divider | COVERED 10005396, 10000766 |
| V51 | Pays for itself, modern, no Remit (v5-modern-invoice-1) | One BILL TO box | COVERED 10005397 |
| V52 | Pays for itself, legacy, Remit set (v5-legacy-invoice-2) | "Bill To" left, "Remit Payment To" right (capital P and T) | COVERED 10005398 |
| V53 | Pays for itself, legacy, no Remit (v5-legacy-invoice-1) | Remit Payment To = shop's details | COVERED 10005399 |
| V54 | Ship To future (v5-modern-invoice-5/-6, v6-legacy-invoice-5/-6) | Ship To banner / box | OUT-OF-SCOPE: PRD v27 S8-R9 "In this release no document prints a Ship To." |
| V55 | Legacy estimate, legacy part sale, batch (not pictured; caption: render tests) | - | COVERED 10005394, 10005395, 10000764, 10005334, 10005336, 10005337; province/postal on these documents: CASE-NEEDED -> NEW-D-88, NEW-D-89, NEW-D-90 |
| V56 | Payer's Invoices tab (aj-invoices) | New column after No., plain black text, earlier columns shift. **Heading reads "Service For" in the current pictures** (the 1 Dec copy read "Customer") | COVERED 10005401 (CHANGE: note), 10000781; heading settled by PRD v27 S10-R6 + board caption (no question) |
| V57 | Payer, Open only off (valders-invoices-all) | Same, heading "Service For" | COVERED 10005431 (CHANGE: note) |
| V58 | Rows picked (aj-rows-selected) | "Totals selected" row; New Payment solid; heading "Service For" | COVERED 10005403 (heading not checked there), 10000779 |
| V59 | New Customer Payment (aj-new-payment) | Identical to production: No., Date, Due, Balance, Payment | COVERED 10005403 |
| V60 | Customer's own Invoices tab (orchard-invoices) | Empty list, no new column | COVERED 10005402, 10000782 |
| V61 | Sending invoice (invoice-email) | Payer's Billing contact ticked ("George Thomas"), attachments box unticked | COVERED 10005404, 10000768 |
| V62 | Portal placeholder | Dashed "Not shown" box | OUT-OF-SCOPE: not a product screen (cover "What is not shown") |
| V63 | Payer page on a phone (phone-aj-invoices) | Bill Invoices To + Change on one line; Pays for blue; table below | COVERED 10005370 |
| V64 | Reverse, billed to someone else (reverse-paid-bill-to) | "Warning", M6 text, filled blue "Open Payments" + outlined "Close" **in title case** | COVERED 10005405 (CHANGE: letter-case note), 10000790 |
| V65 | Open Payments landing (reverse-open-payments-landing) | Payer's Payments tab selected; Date, Type, No., Memo, Amount, Status, Action; red delete icon | COVERED 10005407 |
| V66 | Reverse, pays for itself (reverse-paid-self) | Today's text + "Open Payments" / "Close" (title case) | COVERED 10005406 (CHANGE: note), 10000789 |
| V67 | Reverse on a phone (phone-reverse-paid-bill-to) | Buttons stack full width (title case) | COVERED 10005408 (CHANGE: note) |
| V68 | Reverse, deposit only M7 (reverse-deposit-only-m7) | Old M7 words "Reverse the deposit before reversing." and "Open Deposits" | COVERED 10000792, 10005480 (cases follow PRD v26/v27 M7 and name the picture as out of date; PO-RULED, Slack answer 5, 8 Dec 2026) |
| V69 | Edit Customer with Delete (after-p6-edit-bottom) | Bill Invoices To "This customer" + help line; card "Pays for 1"; Delete dark red | COVERED 10005409 step 1 |
| V70 | Delete confirmation (after-p6-delete-first) | Production "Confirmation", Cancel / Delete | COVERED 10005409 step 2 |
| V71 | Delete Customer window (after-p6-blocked) | Stacked on the Confirmation; yellow title row "Delete Customer", blue x; D8 text; bulleted link; "Cancel" grey then "Remove As Default Bill To" blue | COVERED 10005409, 10000794 |
| V72 | Remove as default Bill To (after-p6-remove-confirm) | Third stacked window; large title; D8 confirm text; "Cancel" then "Remove" | COVERED 10005410, 10005423 |
| V73 | After Remove (after-p6-remove-result) | Back on Confirmation | COVERED 10005411 |
| V74 | Result (after-p6-del-after-remove) | Card without Pays for | COVERED 10005411 |
| V75 | Phone delete confirmation (after-p6-phone-delete-first) | Production confirmation; stacked buttons; phone Edit Customer help line wraps | OUT-OF-SCOPE: unchanged production window, Story 12 desktop only by rule (ruling BT-S04 / V52, 9 Nov 2026) |
| V76 | Asset tab whole history (after-p7-asset-work-orders) | Search, Status, chip (building icon) "Customer: All customers" with arrow, New at the right; one line | COVERED 10005412 (1440 + 1536), 10005417, 10000813 |
| V77 | Chip panel open (asset-customer-open) | Under the chip; "All customers" ticked blue; divider; grey "All customers are included. Pick one or more to narrow."; customers A to Z with empty boxes; no search | COVERED 10005413, 10000816 |
| V78 | One picked / applied (asset-customer-picked-open, -applied) | "1 selected" grey; chip light blue "Customer: Quartzsite Truc..." | COVERED 10005414 |
| V79 | 1600 with search (asset-work-orders-1600-search) | Search filled with clear x; one line | COVERED 10005415 |
| V80 | Asset page on a phone (after-p7-phone-asset-work-orders) | Byte-identical to production (md5 da2bcd09...) | OUT-OF-SCOPE: nothing Bill To visible (ruling V58, 9 Nov 2026) |
| V81 | Bill To column (asset854-work-orders) | "Bill To" right after Customer; blank on self-billed rows; at 1440 the last columns run off (Total Price header cut) | COVERED 10005416, 10005425, 10005482, 10005418, 10005432, 10000825 |
| V82 | Bill To column, scrolled (asset854-work-orders-bottom) | Last two rows read "Valders Diesel & Fleet Repair" | COVERED 10005416 |
| V83 | Cover (Main board) | Text only | OUT-OF-SCOPE: cover; every page classified above |
| V84 | Before pictures (45 files, production v26.45.2.1) | Today's screens | Used as before-comparisons in the cases listed per screen; production look OUT-OF-SCOPE |

## B. Every dialog, menu, tooltip, toast and message, row by row against PRD v27 (skill 21 §6c step 2, §6d line 2)

| Element | Title | Rows / text | Buttons (order) | PRD v27 | Result |
|---|---|---|---|---|---|
| Bill Invoices To window | "Bill Invoices To" | help line; one field | x · Cancel · Save | S1-R3, S1-R4 ("Cancel" and "Save") | match (was BT-D03, closed by answer 6 / PRD v22) |
| Pays for window | "[customer] pays for" | line; links | x · Close | S1-R9, S1-R10 | match |
| Pays for tooltip | - | "Customers billed to this customer by default" | - | S1-R8 | match |
| Bill Invoices To list | - | (this customer) first; A to Z; current pick in place | - | S1-R5, S2-R4 | match |
| Bill To list | - | (this customer) first; A to Z; current in its A to Z place, or second when outside the first 50 | - | S3-R3 (v22) | match (BT-D01 closed by answer 4 / PRD v22) |
| Authorizer list | - | No authorizer; customer's contacts; Bill To's; second line | - | S4-R1, S4-R2 | match |
| Long-name tooltip | - | full name | - | S3-R10 | words match; place -> question A |
| Invoiced tooltip / toast | - | M4 | Go To Invoice · Close | S5-R1, S5-R2, section 8 (v23) | match (BT-D02 closed by answer 5 / PRD v23) |
| Deposit tooltip / toast | - | M1 (one deposit) | Open Deposits · Close; without permission Close | S5-R4, S5-R5, S5-N2, section 8 | match |
| Credit Hold banner | - | M2 | Change Bill To | S7-R6 (v22 place), section 8 M2 | match (BT-D10 closed by answer 13) |
| Create Invoice tooltip / M2 toast | - | - | - | S7-R8, S7-R9 | NOT DRAWN (DESIGN-SILENT, register BT-N09); behaviour 10000737, 10000742 |
| Delete Customer window | "Delete Customer" | D8, one dependent | Cancel · Remove As Default Bill To | S12-R1..R3, D8 | match; ">3" and "3 A to Z" variants NOT DRAWN (10005910, 10005922) |
| Remove confirmation | "Remove as default Bill To" | D8 confirm | Cancel · Remove | S12-R4 (v22) | match (BT-D04 closed by answer 7) |
| Reverse Warning (M6 / self) | "Warning" | M6; today's text | Open Payments · Close | S11-R5, S11-R6 (capitals) | words match; letter case differs, settled (question 18 withdrawn 1 Dec, PRD) |
| Reverse Warning (M7) | "Warning" | old M7 | Open Deposits · Close | M7 v26/v27: "Reverse the payment that applied it before reversing." · Open Payments | differs; PO-RULED (Slack 8 Dec; PRD v26), picture out of date |
| Customer chip panel | - | All customers; help line; customers A to Z | none | S14-R2..R5 | match (BT-S07) |
| Sending invoice | "Sending invoice" | Bill To contacts | Send Email | S9-R1..R4 | match |
| Invoices tab column | - | heading | - | S10-R6 "Customer" | pictures read "Service For"; caption reads "Customer" -> settled by PRD + caption (FYI: pictures need retaking) |
| Counter Sale toasts, save-fail toasts, M3, M5, I1, Q1-Q3, N1, N2, G3, portal | - | - | - | section 8 | NOT DRAWN (DESIGN-SILENT, register BT-N02, N13, N19, N20; I1 and N1/N2 new since 9 Nov, also not drawn) |

## C. Letter case (L-04), every Bill To label in the pictures against PRD v27

Match letter for letter: "Bill Invoices To", "This customer", "(this customer)", "Change", "Pays for", "Bill To", "Go To Invoice",
"Open Deposits", "Close", "Change Bill To", "Credit Hold", "Delete Customer", "Remove As Default Bill To", "Remove as default Bill To",
"Cancel", "Save", "Remove", "Bill To changed", "All customers", "No authorizer", "Warning", "Customer" / "Bill To" / "Remit Payment To"
(legacy), "CUSTOMER" / "BILL TO" / "REMIT PAYMENT TO" (modern, the existing capitals style of modern headings).
Differ: "Open Payments" / "Close" title case vs S11-R6 capitals (settled, B); "Over Limit" pill (production) vs S7-R5's "Over limit" -
the PRD's own S7-R11 writes "Over Limit", so the label is unchanged production text; "Service For" vs "Customer" (settled, B).
`spec_to_design_check.py` reports 2 CASE-DIFFERS ("Over limit", "Warning"): "Warning" is in the pictures (V64), "Over limit" as above.

## D. Sizes, widths, overlap (1440 / 1536 / 1600 / 390)

- 1440: no overlap on any Bill To element except the drawn and accepted cases: asset tab column overflow (V81, sheet answer 10:
  table may scroll, page never), upward lists over the top bar and wider than the card (V10, V18, sheet answer 12), tooltips at the
  window's edge (V21, V31, V33: question A).
- 1536 is not pictured: steps at 1536 in 10005355, 10005358, 10005361, 10005386, 10005401, 10005412. 1600: 10005415. 390: 10005369,
  10005370, 10005378, 10005385, 10005408, 10005430.
- Truncation: Bill To field ends in "..." (V21, V22); chip label "..." (V78); the older cut-without-ellipsis picture (V20) is superseded.
- Layout stays put (§6d line 10): asset tab sort / filter (10005418, 10005432), Invoices tab Open only (10005431), New Customer when
  Address 2 or the list opens (10001729). Stress data (line 9): 10005400, 10001726, 10000686, 10001733, 10001735, 10001762, 10001738,
  10001737, 10001739, 10001741, 10001742, 10001745, 10001756.

## E. Design library "always / never / must" sentences (Rule 126.4)

Library: "Shopview Design System" (canvas.json, copied 2026-11-06T18:55Z, unchanged). The current package copy has no `ds/` folder; the
9 Nov copy `design-2026-11-09/files/project/ds/shopview/` (same copy date) was re-scanned by script: 19 always/never/must/should lines in
components.css, colors_and_type.css, tokens.css, tokens.json - the same 16 sentences classified on 9 Nov (OUT-OF-SCOPE code rules,
components no Bill To screen uses; "printed document always on light paper" COVERED by the page 4 cases) plus the TOOLTIP rule (placement
classes; "a tooltip above the trigger carries an arrow on its bottom edge"; bubble max-width 326 px): COVERED 10005419, open against the
newest picture (question A).

## F. Picture accuracy and files no board shows

- Out of date against PRD v27 or the design's own later rows (each case that attaches one now names it, or does not check that detail):
  after-p2-wo-billto-picked (cut name), v5-modern-invoice-4 (province split), v6-legacy-invoice-3/-4/-5/-6 (postal split, Customer
  comma), after-p3-credit-hold-finance (old SERVICE FOR strip), after-p5-aj-invoices / -valders-invoices-all / -aj-rows-selected
  ("Service For" heading, changed after 1 Dec), after-p5-reverse-* (title case), after-p5-reverse-deposit-only-m7 (old M7).
  Behaviour cases outside scope C that attach these pictures are listed in DESIGN-GATES.md for workers A and B.
- 19 files in `shots/` that no board shows: after-p4-* (10, the superseded full-width "SERVICE FOR" band renders - OUT-OF-SCOPE: page
  4 says "The layout replaces the earlier full-width Customer band"; no live case mentions "Service For"), before-p4-* (7, production
  renders - OUT-OF-SCOPE as look; 3 are attached to behaviour cases as before-pictures), after-p1-new-customer (duplicate of V01,
  COVERED 10005355), and the 4 Ship To renders are on the board (V54).

## G. Counts

84 screen/state rows (A): COVERED 77 (8 of them carry a CHANGE, 1 a CASE-NEEDED gap now drafted), OUT-OF-SCOPE 6, plus the 45 before
pictures (V84). 20 element rows (B): 13 match, 3 differ and are closed (Warning capitals, M7, Invoices heading), 1 differs and is open
(tooltip place, question A), 3 not drawn. 17 library sentences (E) classified. Unclassified 0. Open questions: 2 (QUESTIONS-C.md A, B).
