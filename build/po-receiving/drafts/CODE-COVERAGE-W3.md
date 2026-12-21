# Code coverage — W3 (Stories 6, 7, 8 and 12), 21 Dec 2026

Drafts: `build/po-receiving/drafts/DRAFTS-W3-2026-12-21.json` (111 drafts, 12 held). Source: `build/po-receiving/requirements/RQ-part2.md` lines 14-2702 and 4871-4950, open points 7025-7143 (PRD v146). Keys marked (held) wait on a question in `PO-QUESTIONS-W3.md`.

## 1. Every requirement id → drafts

| Id | Drafts |
|---|---|
| S6-R1 | PR-S6-01, PR-S6-02, PR-S6-03, PR-S6-05, PR-S6-06, PR-S6-28 |
| S6-R25 | PR-S6-01, PR-S6-03, PR-S6-04, PR-S6-05, PR-S6-07, PR-S6-08, PR-S6-11, PR-S6-12 (held), PR-S6-13, PR-S6-14, PR-S6-15, PR-S6-16, PR-S6-17, PR-S6-18, PR-S6-20, PR-S6-21, PR-S6-31 (held), PR-S6-34, PR-S6-38, PR-S12-03 |
| S6-R26 | PR-S6-22, PR-S6-23, PR-S6-24, PR-S6-25, PR-S6-66 |
| S6-R37 | PR-S6-25, PR-S6-26, PR-S6-27, PR-S6-58 |
| S6-R38 | PR-S6-01, PR-S6-04, PR-S6-28, PR-S6-29, PR-S6-30, PR-S6-73 |
| S6-R39 | PR-S6-19 |
| S6-R40 | PR-S6-10, PR-S6-44 |
| S6-R42 | PR-S6-69, PR-S6-70, PR-S6-75, PR-S6-77, PR-S6-81 |
| S6-R50 | PR-S6-77, PR-S6-78 |
| S6-R43 | PR-S6-69 |
| S6-R44 | PR-S6-71 |
| S6-R45 | PR-S6-71, PR-S6-72, PR-S6-80 |
| S6-R46 | PR-S6-73, PR-S6-74 (held), PR-S6-78 |
| S6-R47 | PR-S6-72, PR-S6-75, PR-S6-79, PR-S6-80 |
| S6-R48 | PR-S6-76, PR-S6-79 |
| S6-R41 | PR-S6-63 |
| S6-R27 | PR-S6-07, PR-S6-11, PR-S6-64, PR-S6-69 |
| S6-R28 | PR-S6-52, PR-S6-65 (held) |
| S6-R29 | PR-S6-22, PR-S6-66 |
| S6-R32 | PR-S6-67 |
| S6-R33 | PR-S6-68 |
| S6-R2 | PR-S6-02, PR-S6-05, PR-S6-32, PR-S6-33, PR-S6-34, PR-S6-35, PR-S6-36, PR-S6-37, PR-S6-38, PR-S6-60, PR-S12-03 |
| S6-R3 | PR-S6-20, PR-S6-39, PR-S6-82 (held), PR-S6-83 |
| S6-R4 | PR-S6-22, PR-S6-23, PR-S6-39, PR-S6-40 |
| S6-R5 | PR-S6-41, PR-S6-42 (held) |
| S6-R6 | PR-S6-42 (held) |
| S6-R7 | PR-S6-24, PR-S6-43, PR-S6-64 |
| S6-R9 | PR-S6-10, PR-S6-44, PR-S6-45 |
| S6-R10 | PR-S6-08, PR-S6-09, PR-S6-31 (held), PR-S12-03 |
| S6-R12 | PR-S6-46 |
| S6-R13 | PR-S6-30, PR-S6-47, PR-S6-53, PR-S6-76 |
| S6-R15 | PR-S6-50, PR-S6-51, PR-S6-56 |
| S6-R19 | PR-S6-15, PR-S6-16, PR-S6-19, PR-S6-47, PR-S6-52, PR-S6-54, PR-S6-76 |
| S6-R49 | PR-S6-52 |
| S6-R20 | PR-S6-53, PR-S6-54 |
| S6-R21 | PR-S6-48, PR-S6-55 |
| S6-R22 | PR-S6-47, PR-S6-48, PR-S6-49 (held) |
| S6-R36 | PR-S6-23 |
| S6-N1 | PR-S6-03, PR-S6-04, PR-S6-60, PR-S6-62 (held), PR-S6-79 |
| S6-N2 | Vendor half: PR-S6-32 (other vendors' tick boxes locked). Location half: PR-S6-59 (held on W3-Q8); the location switch itself is not otherwise reachable on one receipt. |
| S6-E1 | PR-S6-39, PR-S6-56 |
| S6-E2 | PR-S6-59 (held) |
| S6-E3 | PR-S6-83 |
| S6-E4 | PR-S6-46 |
| S6-E5 | PR-S6-58 |
| S6-E6 | PR-S6-50, PR-S6-56 |
| S6-E7 | PR-S6-57 |
| S6-E8 | PR-S6-30 |
| S6-E11 | PR-S6-02 |
| S6-R11 | PR-S6-60, PR-S6-61, PR-S6-62 (held), PR-S6-81 |
| S7-R4 | PR-S6-27 (no Add Part on Receive Parts, so an unordered part cannot be added there). The vendor follow-up ('as today') is a process step with nothing on screen. Quick Receive (PR-S6-69 to PR-S6-81) receives parts with no PO; question W3-Q12 asks the PO to confirm this is the deliberate exception (not held). |
| S7-R5 | not testable by hand: a process rule (keeping a misdelivered part needs the vendor's say-so); ShopView has no 'keep' action to check, and any later purchase is an ordinary New PO and receipt, already covered. |
| S7-R8 | PR-S7-01, PR-S7-02, PR-S7-03, PR-S7-12, PR-S7-13 |
| S7-R19 | PR-S7-01, PR-S7-02, PR-S7-04, PR-S7-05 |
| S7-R9 | PR-S7-06, PR-S7-07 (held) |
| S7-R17 | PR-S7-07 (held), PR-S7-08 |
| S7-R10 | PR-S6-82 (held), PR-S7-09 (held) |
| S7-R18 | PR-S7-09 (held) |
| S7-R12 | PR-S7-06, PR-S7-10 |
| S7-R13 | PR-S7-10 |
| S7-R14 | PR-S7-11 |
| S7-R16 | PR-S7-12 |
| S7-N4 | PR-S7-11 |
| S7-N5 | not testable by hand: goods for the wrong shop are never entered in ShopView, so there is nothing to do on screen; the absence of a receipt is the normal state. |
| S7-E1 | PR-S7-06 |
| S7-E3 | PR-S7-06, PR-S7-10 |
| S8-R1 | PR-S8-01, PR-S8-03 |
| S8-R2 | PR-S8-01 |
| S8-R3 | PR-S8-03 |
| S8-R4 | PR-S6-13, PR-S8-01, PR-S8-02, PR-S8-04, PR-S8-06, PR-S8-10 |
| S8-R6 | PR-S8-09 |
| S8-R7 | PR-S6-53, PR-S6-77 |
| S8-R16 | PR-S8-05 |
| S8-R17 | PR-S6-14, PR-S8-06, PR-S8-07, PR-S8-08 |
| S8-N1 | PR-S8-01, PR-S8-02 |
| S8-N2 | PR-S8-04 |
| S8-N3 | PR-S6-77 |
| S8-N4 | PR-S8-08 |
| S8-E1 | PR-S8-01, PR-S8-02 |
| S8-E2 | PR-S8-03 |
| S8-E4 | PR-S8-06 |
| S12-R9 | PR-S12-01, PR-S12-02, PR-S12-04 |
| S12-R10 | PR-S12-02, PR-S12-03, PR-S12-05 (held) |

83 ids; 81 have drafts; 2 (S7-R5, S7-N5) are not testable by hand. Cross-story ids used as supporting basis: S16-R20 (line receiving permission) in PR-S6-09, PR-S6-14, PR-S6-33.

## 2. Section 8 messages owned by Stories 6, 7, 8, 12 → drafts

| # (W7 list) | Id | Message | Trigger | Drafts |
|---|---|---|---|---|
| 35 | S6-R15 | Choose a vendor for this PO first. | Tooltip on the disabled Receive, PO detail and Purchase Orders list, inventory PO with no vendor | PR-S6-51 |
| 49 | S8-R17 | The part sale is Approved. Complete it first, then Create Invoice. | Create Invoice on an Approved part sale; Complete button | PR-S8-06 |
| 50 | S8-R17 | Customer invoice created. Parts still on order can be received on the PO: stock and the vendor invoice update, and the sale’s customer prices do not change. | Invoicing a part sale with parts on order | PR-S8-06 |
| 81 | S6-R10 | Receipt saved | After a receipt from Tasks; link only with vendor invoice access | PR-S6-08 (with link), PR-S6-09 (no link), PR-S6-04, PR-S6-05 |
| 82 | S6-E2 | This receipt no longer matches the vendor or location you started from. | Context no longer matches | PR-S6-59 (held, W3-Q8) |
| 83 | S6-R25 | POs on invoice [number] have different invoice dates. Make them match. | Bulk page, same number, different dates; other invoices still save | PR-S6-17 |
| 84 | S6-R11 | The receipt could not be saved. Your entries are kept. | Failed save; Try Again; Refresh when availability changes | PR-S6-60, PR-S6-61, PR-S6-81 |
| 85 | S6-R19 | Check this against the total on the vendor invoice. | Grey hint under Total | PR-S6-52, PR-S6-76 |
| 86 | S6-R25 | Change vendor? What you entered for [vendor] will be cleared. | Multi-vendor PO, after entering something; Cancel keeps, Change Vendor clears | PR-S6-21 |

Other quoted texts in these stories: "Receive Parts (N)" / "Save to Saved Invoice (N)" PR-S6-28, PR-S6-30; the four S6-R38 tooltips PR-S6-28, PR-S6-29, PR-S6-73; "Receiving needs Vendor and order management › Create & Edit." PR-S6-70; "Moves to [vendor] when received." PR-S6-27; "Receive one vendor at a time. Untick the other vendor to pick this one." PR-S6-32; "Needs Vendor and order management › Create & Edit to set the vendor." PR-S6-33, PR-S6-36, PR-S6-37, PR-S6-38; "More than ordered: …" and "Receive more than is on the order?" PR-S6-45; "Which line is this part for?" PR-S6-72; "OK · returned" PR-S6-67; "N Parts Waiting" / "1 Part Waiting" / "—" PR-S12-01, PR-S12-02; S13-R10 confirmation PR-S6-18; S13-R72 block PR-S6-29; S13-R32 closed period PR-S6-06; "1 remaining" / "1 of 2 received" PR-S6-10.

## 3. "As today" sentences in scope → drafts

| # | Id | Sentence (start) | Drafts |
|---|---|---|---|
| 1 | S6-R25 | It builds on today’s PO receive page. | PR-S6-07 |
| 2 | S6-R25 | Opened from a PO, it is titled “Purchase Order [number]” and shows the Purchase Order Details card, as today’s PO receive page does. | PR-S6-07 |
| 3 | S6-R25 | The vendor invoice’s tax is the sum of their Tax amounts, each worked out as today. | PR-S6-16 |
| 4 | S6-R37 | Staff can change Vendor, as on today’s PO receive page. | PR-S6-27 |
| 5 | S6-R50 | Receiving against a PO keeps the PO’s cost, as today (S9-R1). | PR-S6-53 |
| 6 | S6-R46 | … a destination from the list, as today. | PR-S6-73 |
| 7 | S6-R46 | A work-order or part-sale line also needs a Sell Price, as today. | PR-S6-73 |
| 8 | S6-R28 | Vendor tax fills from the vendor’s tax rate and stays editable, as today … | PR-S6-52 |
| 9 | S6-R29 | Inventory lines show no Sell, as today. | PR-S6-22, PR-S6-66 |
| 10 | S6-R32 | A core row follows its parent part’s line and shows its status read-only … as today. | PR-S6-67 |
| 11 | S6-R32 | Staff choose OK or Not OK on the work order, as today. | PR-S6-67 (status read-only on Receive); choosing on the work order is W8 |
| 12 | S6-R33 | Each vendor invoice has one Due date … as today. | PR-S6-68 |
| 13 | S6-R33 | It shows read-only on the vendor invoice page, not on Receive Parts, as today. | PR-S6-68 |
| 14 | S6-R33 | Changing the invoice date or the vendor recalculates it, as today. | PR-S6-68 |
| 15 | S6-R2 | Who can choose it follows today’s permissions for the page Receive was opened from. | PR-S6-33 to PR-S6-38 |
| 16 | S6-R2 | From a work order, the Complete work order wizard’s receive step, a part sale or the Purchase Orders list, it needs … Create & Edit, as today. | PR-S6-33, PR-S6-38, PR-S6-36, PR-S6-37 |
| 17 | S6-R2 | From PO detail or the Work Orders list, as on today’s PO receive page, and from Tasks … | PR-S6-35, PR-S12-03, PR-S6-34 |
| 18 | S6-R5 | Search ignores spaces, hyphens, dots and asterisks … as today’s search does … | PR-S6-41 |
| 19 | S6-R15 | The PO’s history records Added to PO and Ordered (S15-R11), and Part History records Received, as today. | PR-S6-50 |
| 20 | S6-R36 | A packaged inventory line … works as today. | PR-S6-23 |
| 21 | S7-R4 | Staff sort it out with the vendor, as today. | nothing on screen (process step); see S7-R4 above |
| 22 | S7-R8 | Create Return on the vendor invoice opens today’s Create Return page, with the same layout and fields … | PR-S7-01, PR-S7-03 |
| 23 | S7-R8 | Its work-order and part-sale lines are returned from their work order or part sale, as today … | PR-S7-01, PR-S7-02, PR-S7-08 |
| 24 | S7-R8 | A vendor credit starts the same way on today’s Create Credit page. | PR-S7-02 |
| 25 | S7-R8 | Starting from Returns works as today. | PR-S7-03, PR-S7-07 (last steps); the rest of the Returns page is W8 |
| 26 | S7-R19 | They show to staff who can open today’s Create Return and Create Credit pages. | PR-S7-05 |
| 27 | S7-R17 | Returning a work-order part in full creates its core return automatically … as today. | PR-S7-08 |
| 28 | S7-R16 | A damaged part is received like any other part and returned through the existing Returns flow, as today. | PR-S7-12 |
| 29 | S8-R17 | As today, an outstanding vendor receipt doesn’t stop staff from creating the customer invoice from Finance once the sale is Complete. | PR-S8-06 |
| 30 | S8-R17 | Require Receiving Parts Before Completion applies only to work orders, and part sales otherwise keep today’s flow. | PR-S8-06 (setting on, sale still invoices) |
| 31 | S8-E4 | Once the sale is Complete, Finance enables Create Invoice, as today … | PR-S8-06 |
| 32 | S12-R9 | … today’s Waiting On Parts column keeps its name and shows a blue “N Parts Waiting” link … as today. | PR-S12-01 |
| 33 | S12-R9 | The link shows only to staff who can receive the work order’s lines (S16-R20); others see the same text, not a link, as today. | PR-S12-02 |
| 34 | S12-R9 | The column’s default stays as today in the Work Orders list and in Tech View. | PR-S12-01 |
| 35 | S12-R9 | The phone has no such column, as today. | PR-S12-04 |

## 4. Error handling paragraphs

- S6 (S6-R11): PR-S6-60, PR-S6-61, PR-S6-81; closing during a save PR-S6-62 (held, W3-Q9).
- S7: "A failed return or credit save shows the existing Returns flow's message, as today. A failed receipt save follows S6-R11." → PR-S7-13 (return); a failed credit save uses the same page message and is left to W8's Returns invariants; receipt failure PR-S6-60.
- S8: "Receive Later and Create Invoice keep their existing messages. A failed receipt save follows S6-R11." → PR-S8-10 (Receive Later); Create Invoice's existing failure message is unchanged and left to W8; receipt failure PR-S6-60.

## 5. Rule 147 checks on the changed flows

| Check | Drafts |
|---|---|
| 1 Save with nothing changed / close without saving | PR-S6-01, PR-S6-03, PR-S6-07 (Cancel/X record nothing); PR-S6-21 (vendor change with nothing entered, no confirm) |
| 2 A way back | Cancel/X PR-S6-01, PR-S6-03, PR-S6-07; Cancel on the line PR-S6-10; confirm Cancel PR-S6-18, PR-S6-21, PR-S6-72; closed period corrected PR-S6-06; breadcrumb back PR-S6-15; returns and credits PR-S7-06, PR-S7-10 (undoing a receipt itself is Delete Vendor Invoice, W5) |
| 3 New status on every surface | "Awaiting Vendor Invoice" on the work order and Tasks PR-S8-02, gone after receipt PR-S8-03; "1 remaining" PR-S6-10, PR-S6-44; "Line cost missing" PR-S6-77, PR-S6-78; "Moves to …" PR-S6-27 |
| 4 Unchanged in the new states | Original vendor invoice unchanged PR-S7-06, PR-S7-11; customer prices unchanged PR-S6-52, PR-S8-06; earlier receipt unchanged PR-S6-46; other vendor's lines unchanged PR-S6-20, PR-S6-83 |
| 5 PRD conflicts → PO | W3-Q1, W3-Q2, W3-Q12 |
| 6 Timing on one page | double-click PR-S6-04, PR-S6-79; pick twice PR-S6-80; act during a save PR-S6-62 (held, W3-Q9); confirm during a save: the Receive Parts confirmations (S13-R10, change vendor, over quantity) open before the save starts, so there is no dialog to confirm during a save |
| 7 No silent failure | PR-S6-60, PR-S6-61, PR-S6-81, PR-S7-13, PR-S8-10 |
