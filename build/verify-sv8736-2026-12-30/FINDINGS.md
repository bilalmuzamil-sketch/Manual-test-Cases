# SV-8736: purchase order total off by 1 cent (daily ticket, 30 Dec 2026)

Recall: "receive purchase order", "vendor part request order", "accept delivery invoice" → used playbook §T.8 (two receive screens), §AF, §BM, §X, §K and the SV-8721 notes.
Mode: API set-up and scripted reads; the screens under test were opened and read on screen. No recording, no technical section.
**Nothing was posted to Jira.**

## Recommended verdict: PARTIALLY PASSED
The ticket's own example and every other normal case pass in all three places. One kind of line still leaves the places 1 cent apart:
a line landing on exactly half a cent, for some values (3 x $4.925). If the QA lead rules that out of scope, `comment.txt` can become a full pass.

## Builds
| | Start | End |
|---|---|---|
| QA site | v26.52.3-805b7af, last-modified Sat 26 Dec 2026 11:42:11 GMT, etag 71be0488… | the same (11:04 UTC) |
| Production | v26.52.5-725af6b (last-modified 29 Dec 17:29) | **v26.53.0-ca1966b (deployed 30 Dec 10:43:27 UTC, during the test)** |

- The version text on the QA site names another merge, so the fix was checked in the files the site serves: the receive block there rounds each line before adding (`Block…w=d=>re(d.costInput*d.quantityReceivedInput)`); Production's adds unrounded lines.
- After Production moved, the six costs, SV-8721 example, half cent, 20 lines, part sale, core, two vendors, order PDF and both pictures were read again on v26.53.0: all values unchanged. The edit steps, saving and the stock order were read on Production around or before the deploy and not repeated.

Sources: ticket read at start (10:35 UTC) and end (11:04 UTC): TESTING QA, newest comment 84846, QA assignee Bilal Muzamil, no labels. SV-8721 and SV-8041 read. PR 5340 (commit 7fb87897, open, targets main; "back-merge into develop is owed").

## Matrix (written before testing; Q = QA site, P = Production; "list" = Purchase Orders list, Total Cost; "window" = Receive parts window on the work order)
| # | Case | Q: receive / list / window | P: receive / list / window | Q result |
|---|---|---|---|---|
| 1 | Six costs, 1 each (S8736-19851 / S2-2326) | 2,288.65 / 2,288.65 / 2,288.65 | **2,288.64** / 2,288.65 / 2,288.65 | PASS |
| 1t | Same, vendor with 5% tax (S8736-19853 / S2-2328) | 2,288.65 + 114.43 = 2,403.08, all | receive 2,403.07, window 2,403.08 | PASS |
| 2 | SV-8721: 0.240x40, 0.027x80, 0.089x40 (S8736-19852 / S2-2327) | 15.32 all; tax 0.77; total 16.09 | the same | PASS |
| 3a | 12.34567x3, 7.77777x7, 0.33333x11 | 95.15 all | 95.15 all | PASS |
| 3b | 12.34567x1.5, 3.33335x2.25, 8.88889x0.75 | 32.69 all | 32.69 all | PASS |
| 3c | 19.99x3, 5.25x4, 100.10x2, 5% tax | 281.17 all; total 295.23 | the same | PASS |
| 3d | Rounds up: 10.00555, 10.00666, 10.00777 | 30.03 all | receive **30.02** | PASS |
| 3d | Rounds down: 10.00444, 10.00333, 10.00222 | 30.00 all | receive **30.01** | PASS |
| 3e | $0 x2 + 45.67894 + 10.00333 x2 | 65.68 all | receive **65.69** | PASS |
| 3f | Half a cent 1.005x3 + 2.00 | 5.01 all (true value 5.02) | receive 5.02, others 5.01 | agrees, 1 cent low everywhere |
| 3f | Half a cent, 4 lines: 1.005x3 three times, 2.675x7 | receive 27.75, list 27.75 | receive 27.77, list 27.75 | agrees |
| **3f** | **Half a cent 4.925x3, part added on screen (S8736-19870 / S2-2345)** | **14.78 / 14.77 / 14.78** | 14.77 / 14.77 / **14.78** | **FAIL** |
| **3f** | 4.925x3, 17.715x3, 0.027x15 (S8736-19868 / S2-2343) | **68.34 / 68.31 / 68.34** | 68.32 / 68.31 / 68.34 | **FAIL** |
| **3f** | 0.59 x 2.5, a normal 2-decimal cost (S8736-19871 / S2-2346) | **1.48 / 1.47 / 1.48** | 1.47 / 1.47 / 1.48 | **FAIL** |
| 3g | One line 124.96545 | 124.97 all | 124.97 all | PASS |
| 3h | 20 lines at 10.00444, 5% tax | 200.00 all; total 210.00 | receive **200.09** / 210.09 | PASS |
| 4 | Subtotal + tax = Total, all cases; SV-8041 example 72.30 + 5% | 72.30 + 3.62 = 75.92 | the same | PASS |
| 4 | Freight, shipping, discount on the receive screen | there is no such field, only Tax; core charge row checked in 7 | | n/a |
| 5 | qty 1→3, qty→0.5, cost→10.00555, cost→0, untick, typed tax 7.77, tick again, untick all | 9 states: total follows at once, Subtotal = sum of lines, Subtotal + Tax = Total | Subtotal 1 cent below the lines in 8 of 9 | PASS |
| 5 | Partial: 8 of 20, then 12 | 80.00 then 120.00; vendor invoices 84.00 and 126.00 with tax | receive 80.04, saved 80.00 | PASS |
| 5 | Receive with changed costs and quantity (S8736-19867) | screen 4,182.38 + 209.12 = 4,391.50 = vendor invoice | screen 4,391.49, saved 4,391.50 | PASS |
| 6 | Vendor invoice page, vendor invoices list, vendor's unpaid list and balance | each equals the receive screen; items add up to Items cost; + tax = Total; balances add up (A 2,395.38, B 7,375.73, C 2,506.34) | saved value differs from the screen by 1 cent (2,403.07 shown, 2,403.08 saved) | PASS |
| 6 | Order details page | lines $124.97 … as on receive; 4.925x3 line shows **$14.77** (like the list) | | see 3f |
| 6 | **Order PDF (Download; Print asks for the same document)** | lines add up to 2,288.65, **Order Total 2,288.64** | the same; 10.00+10.00+10.00 prints 30.01 | **outside the three places, see below** |
| 6 | Work order Stats, Parts cost | 2,288.65 | | PASS |
| 7 | Opened from the list, from the order page, from the work order (Parts tab and Lines tab) | same values | receive 2,288.64 | PASS |
| 7 | Part sale P8736-434 | 2,288.65, saved 2,288.65 | receive 2,288.64 | PASS |
| 7 | Stock order I8736-1559, 5% tax | 2,288.65 + 114.43 = 2,403.08, saved the same | 2,403.07 shown, 2,403.08 saved | PASS |
| 7 | Core charge 5.55555 (saved as 5.56) | 20.01+11.12+10.01+5.56 = 46.70 | the same | PASS |
| 7 | One order, two vendors | 30.03 + 30.00 = 60.03 = list | 30.02 + 30.01 | PASS |
| 7 | Two orders of two vendors received together | Cost total 311.20 = 30.03 + 281.17; invoices 30.03 and 295.23 | Cost total with 3 orders 326.52, correct | PASS |
| 7 | Older flat receive page (/accept-delivery) | 2,288.65 | 2,288.65 | PASS |
| 7 | Complete → "Receive parts" step | says "6 parts waiting to receive", shows no money; its button opens the same window (not opened from there) | | n/a |
| 8 | QuickBooks / AccountingHub | not connected on the QA site ("QuickBooks needs to be reconnected"), so nothing exported was seen. Checked instead: saved vendor invoices match the receive screen | | not visible |
| 9 | Earlier fixes in the area: SV-8721, SV-8041, SV-8714, SV-8910, SV-8726, SV-4612, SV-5965 | variants above; missed by them: exact half cents, the order PDF | | |

## Finding 1 (in scope): exact half cent
- 3 x 4.925 = 14.775. The browser gives 14.78, the server gives 14.77. List and order details come from the server; receive screen, window and the saved vendor invoice use 14.78.
- The PR note says the list and the window "already do the same maths". For 1.005 x 3 yes, for 4.925 x 3 no.
- On Production the receive screen agreed with the list (both 14.77) and disagreed with the window and the saved invoice (14.78). With the fix it agrees with the window and the saved invoice, and disagrees with the list. So the receive screen improved; the list is the one that is low.
- How often: calculated, not observed. Of all 3-decimal costs under $200 with quantity 2 to 20 that land on half a cent, about 2 in 100 differ between browser and server (7,338 of 340,000).
- Code (commit 7fb87897, not changed by PR 5340): `api/src/Inventory/Orders/Domain/Order.php` L188 and L202 multiply as floating point, then round: https://github.com/ShopView/shopview/blob/7fb87897552901b5b86c72af854c9f47737380a3/api/src/Inventory/Orders/Domain/Order.php#L188-L202
- From reading the code only: the QuickBooks bill line uses the same server maths, so such a line would be sent as 14.77 while the vendor invoice says 14.78. Not seen, QuickBooks is not connected.
- Built with screens only: Add Part → More options → quantity 3, cost 4.925, vendor → Save → Order (script ui.mjs).

## Finding 2 (ask first): the order PDF
- Order Total adds unrounded lines, so the document sent to the vendor does not add up: 2,288.64 under lines of 2,288.65. Same on Production, so it is old behaviour, not caused by this change. No ticket found (searched "Order Total", purchase order pdf, PO print).
- Milos named three places in comment 84846, not the PDF; the ticket's Expected says "across all surfaces".
- Code: `api/src/Inventory/Orders/Application/Pdf/PurchaseOrderPdfQueryHandler.php` L48-L55, not changed by PR 5340: https://github.com/ShopView/shopview/blob/7fb87897552901b5b86c72af854c9f47737380a3/api/src/Inventory/Orders/Application/Pdf/PurchaseOrderPdfQueryHandler.php#L48-L55
- Text ready in `item-order-pdf-ASK-FIRST.txt`.

## Seen on both sites, outside the ticket (not raised)
- The cost box on the receive screen is narrow: 124.96545 shows as 124.9654 until you click in it. The full value is there and is what gets saved.
- Work order Stats uses the cost rounded to 2 decimals (three half-cent lines: $68.40 against $68.34 on the invoice). Same as SV-8742, closed Obsolete.
- After a partial receive with changed costs, the list keeps the original ordered amount ($4,577.28). Same on Production.

## Pictures (annotation check: 23 marks, 20 different crops, all viewed full size, all clean)
01 before/after · 02 three places on the QA site · 03 half a cent, QA site · 04 half a cent, Production · 05 order PDF, both sites.

## Left in place
QA site and Production: customer "ZZAUTOTEST SV-8736", vendors "ZZ 8736 Vendor A/B/C", work orders and orders above. Orders S8736-19851, 19852, 19870, 19871 are not received so they can be opened. Steps in the comments were clicked through on both sites. No settings or roles changed.
Scripts are in scripts/ (sign-ins read from /tmp, none stored); raw readings in readings/.

## Posted (30 Dec 2026, 11:13 UTC)
- Checked again by me before posting, on screen: QA site 19851 (2,288.65 in all three places), 19852 (15.32, total 16.09), 19870 (list 14.77, receive 14.78, window 14.78), 19871 (1.47 / 1.48 / 1.48); Production 2326 (list 2,288.65, receive 2,288.64), 2345 (list 14.77, receive 14.77, window 14.78). All as in the matrix.
- Comments 85303 (what passed) and 85304 (still to be fixed, tags Sinisa Nogic). Ticket moved to Rejected from Testing; no label.
- Pre-post gate: QA build unchanged, ticket TESTING QA with 84846 as newest comment, all five pictures viewed, both comments read back.
- Open question for the QA lead: raise the order PDF total (item-order-pdf-ASK-FIRST.txt) or not.

## Follow-up filed: SV-15359 (30 Dec 2026, 11:30 UTC, on the QA lead's yes)
"Purchase order PDF: Order Total is a few cents off the parts listed above it". Bug, Medium, Parts, no parent (SV-8736 has none), Relates SV-8736, QA assignee Mudassir Qamar (QA lead's word), no developer assigned.
- Searched first (order total + PDF, purchase order PDF, PO rounding, all statuses): no ticket.
- Steps walked on Production v26.53.0-ca1966b. PDFs read: S2-2326 2,288.64 against 2,288.65; S2-2332 30.02 / 30.03; S2-2333 30.01 / 30.00; S2-2337 120.05 / 120.00 (12 parts left). QA site: picture 05.
- Pictures: 3 marks, 3 crops viewed, clean. Read back: headings, 6 steps, 2 pictures, table, link, QA assignee. Not checked: the emailed PDF.
- Learning check: path to the order PDF added to the playbook (§CJ).

## Sinisa's comment 85316 and follow-up SV-15362 (30 Dec 2026, 12:31 to 12:33 UTC)
- He is right: read again on Production (v26.53.0-ca1966b): S2-2345 list 14.77, order page 14.77, window 14.78; S2-2346 list 1.47, window 1.48. PR 5340 changes only the receive screen. In main (3227785b), Order.php multiplies as floating point before making the exact amount, in add (L188, L202), remove (L217, L379), change and receive (L505, L782), so his "how it is calculated and saved" is right too.
- No ticket covered the list (searched half cent, Purchase Orders + total, PO + total, 4.925). SV-15359 is only the PDF. SV-8747 (Done) fixed the same kind of mistake elsewhere.
- **Filed SV-15362**: Bug, Medium, Parts, Relates SV-8736 and SV-8747, QA assignee Mudassir Qamar (same as SV-8736), no developer. Pictures: 3 marks, 3 crops viewed, clean. Read back OK.
- **Comment 85317 on SV-8736**: names both follow-ups and asks Milos about releasing as is. Status left at Rejected from Testing.
- Learning check: Standing Rule 135 added.

## Final: PASSED (30 Dec 2026, 12:39 UTC, on the QA lead's yes)
- Milos agreed (comment 85318) to release SV-8736 as it is; the half-cent list case is SV-15362. Re-read before posting: 2,288.65 in all three places, build and PR unchanged.
- Comment 85321 (PASSED), label QAcomplete, status QA Complete (it had to pass through In Progress, Code Review and Testing QA). QA assignee left as Mudassir.
- SV-15362 and SV-15359 assigned to Ammar Mughamis, each with a comment linking Milos's comment (85319, 85320).
