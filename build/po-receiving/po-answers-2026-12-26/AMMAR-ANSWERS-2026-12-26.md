# PO and Receiving: Ammar Mughamis's answers saved after 25 Dec 2026 15:30 UTC

Read 28 Dec 2026. Page: https://claude.ai/artifact/VKwNWJD1Hv52TvJ2nmcQE7

## Question 26 — Stories 3 and 4: failure messages for two saving actions

- Asked: Which message shows when Order Details Complete fails, and when Save & Close fails while placing a PO?
- Options: [{"k": "a", "rec": true, "t": "Order Details Complete shows \"Placement could not be confirmed. Check the PO and try again.\" Save & Close shows \"The purchase order could not be saved. Your entries are kept.\" with Try Again.", "why": "Each is the PRD's existing message for the closest action (S4-R10 and S2-R10)."}, {"k": "b", "rec": false, "t": "Both show \"Placement could not be confirmed. Check the PO and try again.\"", "why": ""}, {"k": "c", "rec": false, "t": "Other words (please give them).", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. Order Details Complete shows "Placement could not be confirmed. Check the PO and try again." (S4-R10). This message has no Try Again button: staff check the PO first, then choose Order Details Complete again.

Save & Close on a New PO shows "The purchase order could not be saved. Your entries are kept." with a Try Again button (S2-R10). If the save fails because no PO number could be assigned, "The PO number could not be reserved." shows instead (S3-R8, question 21 on this page).
- Tests held: ["PR-S4-27", "PR-S4-28"]

## Question 32 — Where staff search for a PO line by part number, and the unpicked-match message (Story 6)

- Asked: Where staff search for a PO line by part number, and the unpicked-match message (Story 6)
- Options: [{"k": "a", "rec": true, "t": "the Purchase Orders list search (listed in the changes from today) holds the S6-R5 search, and the S6-R6 suggestions and pick are on Receive Parts — please give the screen and the disabled-button tooltip words", "why": "with a tooltip in the S6-R38 style such as \"Choose which order this part is for.\""}, {"k": "b", "rec": false, "t": "both are on the Purchase Orders list only", "why": ""}, {"k": "c", "rec": false, "t": "another screen.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. Staff search by part number on the Purchase Orders list (S6-R5) and choose Receive on a PO. Receive Parts has no search or suggestion list, so the first sentence of S6-R6 doesn't apply. A part that is only requested isn't listed; staff order it first, then receive it (S6-E7). If the same part from the same vendor is also waiting for another job, or on more than one stock PO, Receive Parts shows a row for each match, with its Destination and PO (S6-R6). These rows start unticked. Staff tick what arrived, one or more.

If staff leave them all unticked, the part counts as not arrived: it stays waiting, and staff can still save the other ticked parts. If nothing at all is ticked, the save button is off with the tooltip "Choose which order this part is for." in place of "Tick the parts you received." (S6-R38). The chosen vendor's other parts still start ticked. Parts with no vendor start unticked (question 24 on the PRD Review page).

No pick is needed when:
- the part was ticked on Tasks, because that is already the pick;
- the part is waiting for one job's order and one stock order. Both show as rows, each with its quantity filled in.
- Tests held: ["PR-S6-42"]

## Question 35 — Moving a part to a job that already exists, and splitting one supplier line between a job and stock

- Asked: Which action moves a part to a job that already exists, and how is one supplier line made for both a job and stock?
- Options: [{"k": "a", "rec": true, "t": "A part moves to another job only with today's \"Split work order\", into a new work order; there is no move to a job that already exists. One supplier line for both a job and stock stays as S7-R10 says (please say how staff make such a line).", "why": "Staff already know \"Split work order\", and it is the move your PRD Validation answer 24 was about."}, {"k": "b", "rec": false, "t": "A part can also move to a job that already exists (please name the action, and how the line shared by a job and stock is made).", "why": ""}, {"k": "c", "rec": false, "t": "A part moves only with \"Split work order\", and one line shared by a job and stock is not in this release, so its two tests are removed.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. A part moves to another job only with today's "Split work order", which makes a new work order. There is no move to a job that already exists. For S19-E2, use it on a work order that isn't invoiced or paid: S2-1057 is the new work order. The received part moves with its line and keeps its original PO and vendor invoice (S7-R18, S19-R5).

One supplier line covers both a job and stock when the same part from the same vendor is on a job's order and a stock order. Receive Parts shows two rows, each with its quantity filled in, for example 6 and 4. Staff change Qty Received on each row, for example to 5 and 5 (S6-R3, S7-R10). These rows are the destination step; no other window opens. The "more than ordered" question shows only if the total is above what is still to come on both rows.
- Tests held: ["PR-S15-10", "PR-S5-65", "PR-S5-66", "PR-S6-82", "PR-S7-09", "PR-TP-B-18"]

## Question 47 — Splitting freight: which line is first when parts of several POs are received together?

- Asked: When Receive opens from Tasks with parts of several POs, which line is "the first line in the receiving table" for the leftover freight cent?
- Options: [{"k": "a", "rec": true, "t": "The top line as shown in Receive Parts.", "why": "The tester can see it on the screen they are checking."}, {"k": "b", "rec": false, "t": "The part added first to its PO; across several POs, the lowest PO number comes first.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice b: b. The part added first to its PO takes the leftover cents (S10-R6). When Receive Parts has lines from several POs, the lowest PO comes first. The lowest PO is worked out by the number after the dash (S19-R2), so S2-1050 comes before I2-3001. Only lines being received count; the others get no share and are skipped. The order on screen doesn't matter, even when lines ticked in Tasks show first (S6-R1).
- Tests held: []

## Question 48 — Story 10 — Cancel or X on a reopened Add freight box

- Asked: Story 10 — Cancel or X on a reopened Add freight box
- Options: [{"k": "a", "rec": false, "t": "Cancel or X removes the freight from the receipt.", "why": ""}, {"k": "b", "rec": true, "t": "Cancel or X closes the box and keeps the freight added before. And for the second part:", "why": "and (c). Cancel normally means \"don't change anything\"; Delete line already exists for removal elsewhere."}, {"k": "c", "rec": false, "t": "Continue Receiving shows the saved freight", "why": ""}, {"k": "d", "rec": false, "t": "only Edit Vendor Invoice shows it.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice b: b, and c for the second part. Cancel or X closes the box and keeps the freight added before. This differs from S10-R1, which says Cancel or X removes it. A trash icon on the Freight row removes freight that isn't saved yet.

Continue Receiving shows the saved freight, but staff can't change or remove it there (S13-R5). Its shares and the jobs' Freight lines don't change. Freight typed during Continue Receiving is added to the saved freight (S13-R4) and is split only over the lines received now. This changes S10-R6, which says lines added later by Continue Receiving carry no freight share. That stays true only when no new freight is typed. Staff correct saved freight with Edit Vendor Invoice.
- Tests held: ["PR-S10-05", "PR-S10-07"]

## Question 53 — Story 9 — Which reports and screens show Cost Pending and leave freight out

- Asked: Story 9 — Which reports and screens show Cost Pending and leave freight out
- Options: [{"k": "a", "rec": true, "t": "Here is the list of reports and screens in scope, with their column names (please write them in the note).", "why": "list of report names; we write one case per named report with the $200.00 revenue / $120.00 cost example."}, {"k": "b", "rec": false, "t": "Something else (please describe).", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. Cost Pending shows in these columns. Engineering still has to confirm this list.
- Sales: Parts Cost, Parts Margin, Profit, Margin
- Service Advisor Analysis: Parts Cost, Parts Profit, Parts Margin, Total Profit, Total Margin
- Sales By Customer and Sales By Representative: Parts Margin, Margin, Margin %
- Sales By Tier and Sales By Category: Parts Cost, Parts Margin, Parts Margin %
- Parts Velocity: Avg Cost, Margin, Margin %
- Inventory Value: Unit Cost, Margin, Margin %, Total Cost
- Internal Work Orders: Parts cost, Redo parts cost

Revenue and labor columns keep their numbers. Totals keep their number with Cost Pending beside it (S9-R14). Cost, profit and margin totals count only items with a known cost. Revenue totals count everything. Example: a $300 sale with $200 cost plus a $200 sale with no cost shows revenue $500 and profit "$100, Cost Pending".

Job cost, part cost and margin reports include no vendor freight (S9-R3), so adding vendor freight doesn't change the cost columns above.

The customer Freight line counts where whole-job fees count today (S11-R21): in the Adjustments column, and in the totals that include it, on Sales, Service Advisor Analysis, Sales By Customer, Sales By Representative and Work In Progress. Reports that show whole invoice totals include it there too, for example Invoice Subtotal and Invoice Total on Sales Tax Collected.
- Tests held: ["PR-S9-55", "PR-S9-56"]

## Question 58 — Where the old Accept Delivery address is found (S13-R51)

- Asked: Where the old Accept Delivery address is found (S13-R51)
- Options: [{"k": "a", "rec": true, "t": "The address is the old Accept Delivery link from a purchase order (please give its form, e.g. the path), and it opens Receive Parts for that PO.", "why": "with the address form written into the PRD: it is the only answer that lets a tester confirm old links still land on Receive Parts."}, {"k": "b", "rec": false, "t": "Only saved bookmarks are affected; a tester needs a bookmark made before release (a staging-only check).", "why": ""}, {"k": "c", "rec": false, "t": "The address is not reachable by staff, so no manual check is needed.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. The address is /accept-delivery/ followed by the PO's internal ID, and it opens Receive Parts for that PO (S13-R51). We found no link to it in the app, so type it in the browser. To find the ID, open the PO and copy it from the address, after /order/. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: ["PR-S13-06"]

## Question 85 — Story 19 "Expose truthful vendor invoice line destinations" · where "Vendor invoice information could not be loaded." shows (S19-R7)

- Asked: Story 19 "Expose truthful vendor invoice line destinations" · where "Vendor invoice information could not be loaded." shows (S19-R7)
- Options: [{"k": "a", "rec": true, "t": "The vendor invoice page in ShopView when its lines cannot load.", "why": "it is the only screen that shows line destinations to staff."}, {"k": "b", "rec": false, "t": "The Vendor Invoices list.", "why": ""}, {"k": "c", "rec": false, "t": "Another place (please name it).", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. It shows on the vendor invoice page in ShopView when its information can't load, with a Try Again button (S19-R7). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: ["PR-S19-11"]

## Question 90 — Failure messages: words "Try again." or a Try Again button

- Asked: Failure messages: words "Try again." or a Try Again button
- Options: [{"k": "a", "rec": true, "t": "Follow the PRD: the message text stops before \"Try again.\" and a Try Again button retries.", "why": "The PRD changed this on purpose in v0.81 and is newer than the design text; a button is also easier to act on than a sentence."}, {"k": "b", "rec": false, "t": "Follow the design: keep \"Try again.\" at the end of the text.", "why": ""}, {"k": "c", "rec": false, "t": "Both: keep the words and add the button.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. The message stops before "Try again.", and a Try Again button retries.

Exception: "Placement could not be confirmed. Check the PO and try again." (S4-R10) keeps its full words and has no Try Again button. It shows for Order on PO detail and for Order Details Complete. Staff check the PO first, then choose the same button again. A failed Order on Tasks shows "The purchase order could not be saved. Your entries are kept." with Try Again (S2-R10).
- Tests held: ["PR-D-60"]

## Question 91 — Part number already used: the short message under the part number box

- Asked: Part number already used: the short message under the part number box
- Options: [{"k": "a", "rec": true, "t": "Follow the PRD: \"[part number] already exists at this location.\" on Tasks and Inventory Add Part; the Part Numbers window keeps \"This part number already exists.\"", "why": "Naming the number and the location tells the user which part clashes and where, and the PRD keeps the two places deliberately different."}, {"k": "b", "rec": false, "t": "Follow the design: \"This part number already exists.\" everywhere.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. Add Part on Tasks and on Inventory shows "[part number] already exists at this location." (S1-R48, S14-N3). The Part Numbers window keeps "This part number already exists." (S14-R9). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: ["PR-D-61"]

## Question 92 — Held vendor invoice: wording of the "over the printed total" reason in the Status tooltip

- Asked: Held vendor invoice: wording of the "over the printed total" reason in the Status tooltip
- Options: [{"k": "a", "rec": true, "t": "Follow the PRD: \"Over the printed total\".", "why": "The PRD gives the tooltip words as an exact list, and the shorter wording matches the other reasons in that list."}, {"k": "b", "rec": false, "t": "Follow the design: \"Location shares above the printed total\".", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. "Over the printed total" (S13-R53). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: ["PR-D-62"]

## Question 93 — Tasks Group By chip text while Work Order is chosen

- Asked: Tasks Group By chip text while Work Order is chosen
- Options: [{"k": "a", "rec": true, "t": "Follow the PRD: \"Group By: Work Order\" when Work Order is chosen.", "why": "Showing the current choice in both states tells the user how Tasks is grouped without opening the menu."}, {"k": "b", "rec": false, "t": "Follow the design: only \"Group By\" while Work Order is chosen.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. The chip reads "Group By: Work Order" when Work Order is chosen (S1-R45). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: ["PR-D-63"]

## Question 95 — PRD messages and labels that no board shows

- Asked: PRD messages and labels that no board shows
- Options: [{"k": "a", "rec": true, "t": "Keep them as the PRD says; the design adds where they show.", "why": "Each covers a real state (a blocked action, a continued receipt, a split invoice, a phoned-in order); the cases follow the PRD and only the drawing is missing."}, {"k": "b", "rec": false, "t": "Drop some from the PRD; please say which.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. All of these texts stay as the PRD has them. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: []

## Question 97 — Tasks Drafts window: columns

- Asked: Tasks Drafts window: columns
- Options: [{"k": "a", "rec": true, "t": "Follow the PRD order and words: PO, Missing, Vendor, Created By, Created On.", "why": "\"Created On\" matches the Purchase Orders list; please also confirm there is no Status column (the caption mentions one)."}, {"k": "b", "rec": false, "t": "Follow the design: PO, Missing, Vendor, Created, Created By.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. The columns are PO, Missing, Vendor, Created By and Created On (S3-R15). There is no Status column. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: ["PR-D-69"]

## Question 98 — Letter case: section heading "Receive parts" and the label "Total cost"

- Asked: Letter case: section heading "Receive parts" and the label "Total cost"
- Options: [{"k": "a", "rec": true, "t": "Keep a heading, written \"Receive Parts\".", "why": "Title Case matches the window title and the rest of ShopView's labels."}, {"k": "b", "rec": false, "t": "Keep it as drawn, \"Receive parts\".", "why": ""}, {"k": "c", "rec": false, "t": "No heading.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. The heading reads "Receive Parts", and the label reads "Total Cost". The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: ["PR-D-70"]

## Question 99 — Receive Parts: Destination and PO columns

- Asked: Receive Parts: Destination and PO columns
- Options: [{"k": "b", "rec": true, "t": "Follow the design: Destination and PO columns.", "why": "The design change is newer and gives the description more room; if you choose B, please update the PRD so the cases can follow it."}, {"k": "a", "rec": false, "t": "Follow the PRD: a line under the description, no Destination or PO column.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice b: b. Receive Parts has its own Destination and PO columns, as in the design. This differs from S6-R26, which puts both on a line under the description. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: ["PR-D-71"]

## Question 100 — Tasks Receive tab: where Status sits, and the narrow Qty column

- Asked: Tasks Receive tab: where Status sits, and the narrow Qty column
- Options: [{"k": "a", "rec": true, "t": "Follow the PRD: PO right after Vendor; Status after PO Created.", "why": "It keeps PO in the same place on every tab; please also confirm the Qty width is acceptable for 3-digit quantities."}, {"k": "b", "rec": false, "t": "Follow the design: Status between Vendor and PO.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. PO comes right after Vendor (S1-R47), then PO Created (S1-R54), then Status. The Qty column must show 3-digit quantities in full; the design widens it if needed. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: ["PR-D-72"]

## Question 101 — Receive Parts: long descriptions and the freight column

- Asked: Receive Parts: long descriptions and the freight column
- Options: [{"k": "a", "rec": true, "t": "Wrap or widen so the full description shows, also with Freight.", "why": "Receiving needs the user to recognise each part; three letters are not enough."}, {"k": "b", "rec": false, "t": "Accept cut-off text, with the full text on hover.", "why": ""}, {"k": "c", "rec": false, "t": "Keep as drawn.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. The full description shows, with or without the Freight column. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: ["PR-D-73"]

## Question 102 — New PO window: parts table wider than the window

- Asked: New PO window: parts table wider than the window
- Options: [{"k": "a", "rec": true, "t": "Fit the table in the window with no sideways scroll.", "why": "A half-hidden Add button is easy to miss, and Tasks already promises no sideways scrolling."}, {"k": "b", "rec": false, "t": "Keep the sideways scroll.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. The parts table fits the New PO window, with no sideways scrolling. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: ["PR-D-74"]

## Question 104 — Field messages the PRD does not have

- Asked: Field messages the PRD does not have
- Options: [{"k": "a", "rec": true, "t": "Follow the PRD: greyed-out Save with the \"Still needed\" tooltip only.", "why": "One way of telling the user what is missing is easier to learn, and the PRD's tooltip already does it."}, {"k": "b", "rec": false, "t": "Also show these messages; please say where.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. The design's extra field messages aren't used. Save is disabled, with the tooltip "Still needed: [fields]."

Add Part needs a Destination, a Description and a Qty above 0. For example: "Still needed: Destination, Qty." Inventory also needs a part number, with these messages: "Enter a part number for the Inventory part." and "[part number] already exists at this location." (S1-R48).

Cost and Sell Price are optional. Sell Price starts empty (SV-14295). A job part saved without one, on a line awaiting approval, goes to Requested. To save a row already on the Requested tab, staff with See Financial Data still need a sell price (S1-R21). Staff without it aren't asked for one.

Letters typed in Cost or Sell Price aren't kept, so they don't stop Save. A negative cost isn't accepted and shows today's own message. A negative sell price is accepted (SV-14295). Quick Receive is different on purpose: its Sell Price must be 0 or more (S6-R46).
- Tests held: ["PR-D-77"]

## Question 105 — Stock pills: what decides green, amber or red

- Asked: Stock pills: what decides green, amber or red
- Options: [{"k": "a", "rec": true, "t": "Green above Min, amber at or below Min, red at 0.", "why": "It matches how the Inventory tab decides a part is under-supplied; with a rule we can write a look check."}, {"k": "b", "rec": false, "t": "Another rule; please give it.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice b: b. The same rule as today's Inventory list: red below Min, amber above Max, green in between. A blank Min or Max counts as 0, as today. So:
- 0 Available with Min 0 or blank is green, not red.
- A part with stock and a blank Max is amber, unless it is below its Min, which is red.
- A negative count is red.
- Tests held: []

## Question 106 — Tasks PO column: header tooltip says "Blank", the PRD says a dash

- Asked: Tasks PO column: header tooltip says "Blank", the PRD says a dash
- Options: [{"k": "a", "rec": true, "t": "Keep the tooltip, worded to match the dash (\"A dash until the part is ordered.\").", "why": "The help text should describe what the user actually sees in the cell."}, {"k": "b", "rec": false, "t": "Keep the tooltip as drawn.", "why": ""}, {"k": "c", "rec": false, "t": "No header tooltip.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a, with different words. The full tooltip is: "The purchase order the part is on. A dash until the part is on a PO." A part on a Draft PO has a PO number before it is ordered (S1-R47).
- Tests held: ["PR-D-81"]

## Question 107 — Button label "Add to This Vendor Invoice"

- Asked: Button label "Add to This Vendor Invoice"
- Options: [{"k": "a", "rec": true, "t": "\"Add to Vendor Invoice\" everywhere.", "why": "One label for one action is easier to learn."}, {"k": "b", "rec": false, "t": "Keep \"Add to This Vendor Invoice\" where the design's code uses it; please say where that is.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. The button reads "Add to Vendor Invoice" everywhere. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: []

## Question 109 — Receive Parts: link name "+ Vendor charge" or "+ Add Vendor Charge", and where the discount hint shows

- Asked: Receive Parts: link name "+ Vendor charge" or "+ Add Vendor Charge", and where the discount hint shows
- Options: [{"k": "a", "rec": true, "t": "Follow the PRD: the link reads \"+ Vendor charge\" and its own tooltip reads \"To enter a discount, type a negative amount.\"", "why": "S13-R6 gives the exact label and tooltip words. A design that does not match it needs a PRD change, and the PRD is newer (v1.3, 20 Dec). Note: \"+ Add Freight\" and \"+ Add Part\" use \"Add\", so if you prefer the same pattern for all three links, choose (c) and change S13-R6's label."}, {"k": "b", "rec": false, "t": "Follow the design: \"+ Add Vendor Charge\" with an info icon beside it. Please give the icon's exact words, and update S13-R6.", "why": ""}, {"k": "c", "rec": false, "t": "The design's label with the PRD's tooltip on the link (no info icon).", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. The link reads "+ Vendor charge". Its own tooltip reads "To enter a discount, type a negative amount." There is no info icon (S13-R6). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: ["PR-D-85"]

## Question 110 — Vendor invoice page: colour of Create Return and Create Credit, and whether they also show on the history page

- Asked: Vendor invoice page: colour of Create Return and Create Credit, and whether they also show on the history page
- Options: [{"k": "a", "rec": true, "t": "\"Grey\" means the standard secondary button as drawn: white, with a grey border and dark grey text. The buttons show on the vendor invoice page only, not on the history page.", "why": "It matches the design's standard secondary button and S7-R19's placement. Keeping the buttons off the history page also matches S15-R19, which lists only the columns and Search. If you choose (a), please change \"grey\" in S7-R19 to \"secondary (white)\" so testers read it one way."}, {"k": "b", "rec": false, "t": "Solid grey buttons (grey fill), on the vendor invoice page only.", "why": ""}, {"k": "c", "rec": false, "t": "As the design draws: white secondary buttons on the vendor invoice page and on the history page.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. They are standard white secondary buttons, on the vendor invoice page only (S7-R19). They don't show on the history page. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: ["PR-D-86"]

## Question 111 — Quick Receive: does it open with one blank part row, or with no part row until "+ Add Part"?

- Asked: Quick Receive: does it open with one blank part row, or with no part row until "+ Add Part"?
- Options: [{"k": "a", "rec": false, "t": "No part row until \"+ Add Part\" is clicked (\"empty\" means no lines).", "why": ""}, {"k": "b", "rec": true, "t": "One blank part row is ready when the window opens, as the design draws (Destination \"Inventory\", Qty 1).", "why": "A blank row saves a click on every Quick Receive, and the cursor still starts in Vendor as S6-R43 asks. Please add one sentence to S6-R43 either way, so the story case and the design case can follow the same words."}]
- Answer (2026-12-26T01:49:53.000Z), choice b: b. Quick Receive opens with one blank part row, with Destination Inventory and Qty 1. Cost and Sell Price start blank; the $0.00 in the design is only a placeholder. The cursor starts in Vendor (S6-R43).

The untouched blank row doesn't count as a part. With only that row, and the vendor, invoice number and date filled in, the Receive Parts tooltip says "Add at least one part." Once staff type or choose something in the row, the messages for that row apply, starting with "Part number is required."

Cost can be left blank, but a blank cost holds the vendor invoice (S13-R28). A 0.00 typed by staff with See Financial Data counts as a cost and doesn't hold it.
- Tests held: ["PR-D-87"]

## Question 114 — When Tasks fails to refresh, how are the parts already on screen shown as not refreshed?

- Asked: When a Tasks refresh fails, is the sentence "The parts below were not refreshed." in the error box enough, or must the parts themselves also be marked?
- Options: [{"k": "a", "rec": true, "t": "The sentence in the box is enough: the red box \"Parts could not be loaded.\" says \"The parts below were not refreshed.\" with Try Again, and the rows look as before.", "why": "The design already says it in one clear line right above the list, and S1-R8 asks only that the data is \"identified as not refreshed\". Marking every row adds work for no extra meaning."}, {"k": "b", "rec": false, "t": "The parts themselves are marked too (for example greyed out or with a label). Please say how, so the test can check it.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. The red box is enough: "Parts could not be loaded.", "The parts below were not refreshed." and Try Again. The rows look as before (S1-R8). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
- Tests held: ["PR-D-96"]

## Question 115 — What does a Tasks tab with no parts at all say?

- Asked: When a Tasks tab has no parts at all (not because of a search), what does it show?
- Options: [{"k": "a", "rec": true, "t": "A short line in the table. Please give the words for each tab (for example \"No parts to order.\" on Auth To Order and \"No parts to receive.\" on Receive).", "why": "S1-R12 asks that a genuinely empty list is told apart from one still loading; an empty table with no words can look like a page that hasn't finished loading."}, {"k": "b", "rec": false, "t": "Nothing: the table shows its headings and no rows, as the design draws it.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. A tab with no parts at all shows:
- Requested: "No parts to quote."
- Auth To Order: "No parts to order."
- Receive: "No parts to receive."
- Inventory: "No inventory parts need ordering. Parts show here when on hand plus on order is at or below Min and an order quantity of at least 1 is suggested." (S2-R20)

If the Assignee filter leaves the tab empty, it shows "No parts match these filters" with "Try removing a filter to widen your results." and Clear all filters. This also shows when a filter and a search are both on. Clear all filters clears Assignee, not the search or Group By.

With only a search, it shows "No parts match your search." with Clear Search (S1-N2).
- Tests held: []

## Question 117 — On New PO, does "Which line is this part for?" open on "Add" or on "Save & Close"?

- Asked: On New PO, when the chosen work order has more than one approved line, does "Which line is this part for?" open when staff click "Add" for the part, or when they click "Save & Close"?
- Options: [{"k": "a", "rec": true, "t": "On \"Add\": the line is chosen as the part goes into the parts table, so the table shows the line before the PO is saved.", "why": "Staff then see the line on each part before saving, can change it, and Save & Close doesn't open one window per part. Tasks Add Part (S1-R48) also asks when the part is added."}, {"k": "b", "rec": false, "t": "On \"Save & Close\", once for each part whose work order has more than one approved line.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. On New PO, the question opens when staff choose Add for the part, so the table shows the line before the PO is saved (S3-R27).

Only Approved lines count. With one Approved line, the part goes on it and no question opens. With two or more, "Which line is this part for?" opens and lists only those lines. The number in "[work order] has [N] lines. Choose the line this part goes on." counts only those too (S1-R48).
- Tests held: ["PR-S3-07", "PR-S3-08"]

## Question 122 — Stock added with "Add Part" on a work order's PO: same PO or an inventory PO?

- Asked: On a work order's PO, staff click Add Part and leave Destination on Inventory. Where does the new line go?
- Options: [{"k": "a", "rec": true, "t": "On a separate inventory PO, and its number is shown.", "why": "S2-R11 keeps stock and job parts on different POs, and it matches your answer for a part that belongs to a different job."}, {"k": "b", "rec": false, "t": "On the work order's PO that is open.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. When staff use Add Part on a job's PO, a stock line goes on a separate inventory PO (S2-R11). Each save creates a new inventory PO with the vendor of the order staff added the part to. It never joins an existing one.
- If the job's PO was placed by a phone order and Order Details Complete isn't done yet, the stock line is part of that order. It shows as Ordered and keeps that order's phoned-in time. Message: "Saved PO [PO number] as ordered with [vendor]." The new PO has no Parts Missing or Order Details Complete. The job's PO keeps Parts Missing, and Order Details Complete still needs a part on it (S3-R25). If the order was only for stock, staff use Delete PO on the empty job PO.
- Otherwise it is a Draft until staff order it, even if the job's PO shows Parts Missing because it has no lines. Message: "Saved PO [PO number] as a Draft." With no vendor, it shows in Drafts as Vendor Missing (S3-R15).

For stock lines, this replaces the part of S2-R29 that puts the new line on the open PO. On an inventory PO, Add Part puts the stock line on that same PO (S2-R4).
- Tests held: ["PR-TP-A-18"]

## Question 124 — A deleted vendor invoice that QuickBooks refused to delete: where do staff retry?

- Asked: The vendor invoice is gone from ShopView's list, so its row and its Retry button are gone too. Where do staff see the refused delete and retry it?
- Options: [{"k": "a", "rec": true, "t": "On Reports › QB Unexported, with the reason and a Retry button (please give the words of the reason).", "why": "That page exists today and does not need the vendor invoice's row."}, {"k": "b", "rec": false, "t": "The row stays on Vendor Invoices, with the badge and Retry, until QuickBooks accepts the delete.", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. Staff see it on Reports › QB Unexported, with the reason "QuickBooks couldn't delete this bill." and a Retry button. This reason shows instead of QuickBooks' own message. It is only for a delete QuickBooks refuses after the check in S13-R64 has passed.

When Retry works, the row leaves the report with no message. If QuickBooks refuses again, the row, reason and Retry stay, and the report's usual error message shows, as today.

The row has Retry in place of Export. Mark as Exported stays, for when someone deletes the bill in QuickBooks by hand. Both need See Financial Data and Vendor and order management › Create & Edit at that location (S17-R4). Retry doesn't need Vendor and order management › Delete.
- Tests held: []

## Question 126 — Deleting a vendor invoice that someone else has just paid: which message shows?

- Asked: The vendor invoice must not be deleted. Which message do staff see?
- Options: [{"k": "a", "rec": true, "t": "The yellow alert \"This invoice changed. Refresh to see the latest details. Your entries will be kept.\"", "why": "It says what happened. After the refresh, Delete Vendor Invoice is no longer offered."}, {"k": "b", "rec": false, "t": "\"The vendor invoice could not be deleted.\" with Try Again.", "why": ""}, {"k": "c", "rec": false, "t": "Another message (please give the words).", "why": ""}]
- Answer (2026-12-26T01:49:53.000Z), choice a: a. The confirmation closes, and staff see the yellow alert "This invoice changed. Refresh to see the latest details. Your entries will be kept." with Refresh, under the Vendor Invoices page title (S13-R11). Nothing is deleted. After the refresh, Delete Vendor Invoice is no longer offered (S13-R57).

A return or credit made in the meantime gives the same result.
- Tests held: []
