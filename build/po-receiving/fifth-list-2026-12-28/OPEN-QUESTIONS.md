# PO and Receiving: questions still open (28 Dec 2026)

For the QA lead. Nothing here was sent, and nothing was written on Ammar Mughamis's pages.
All questions from the six groups were collected, doubles were merged, and each was checked against PRD v146, the PRD comments, both answer pages and the design. Three are closed because the sources settle them (section 3).

**Five questions for Ammar (product owner), four points for Milan (engineering). 14 tests are held: 2 on questions 1 and 2, 12 on the first point for Milan.**

## 1. Questions for Ammar

### Question 1 (was NEW-5-1): US QuickBooks, only the tax of a paid vendor invoice is corrected

- **Where:** Parts › Vendor Invoices › open a paid vendor invoice › "Edit Vendor Invoice". The location's books are in a US QuickBooks company.
- **What happens:** a shop paid a vendor invoice of $105.00, which is $100.00 for the part and $5.00 tax. QuickBooks holds the bill at $100.00, because US bills go without tax. Staff change the tax to $7.00. ShopView then makes an additional vendor invoice of $2.00, and all of it is tax.
- **What is not written:** whether anything goes to QuickBooks for those $2.00.
- **Options:**
  - a. **Recommended:** nothing is sent, and the invoice does not show "QB Unexported". A bill of $0.00 would only confuse the books, and a badge nobody can clear looks like an error.
  - b. A bill of $0.00 is sent.
  - c. It shows as "QB Unexported" and staff use "Mark as Exported".
- **Waits:** PR-F5-5-40, written for option a.

### Question 2 (was NEW-6-1): a part that has no part number arrives

- **Where:** Parts › Purchase Orders › "Receive" on the row of the PO.
- **What happens:** a work order holds "Custom Bracket", quantity 1, with no part number, ordered from Napa. It arrives and staff open Receive Parts.
- **What is written:** on staging today "Missing part number" shows in red and the "Receive Parts (1)" button is off. The PRD's list of reasons that keep the button off (S6-R38) does not name a missing part number. "Part number is required." was given only for Quick Receive (question page, answer 33).
- **Options:**
  - a. **Recommended:** as today, the part cannot be received until a number is typed. It matches Quick Receive. The number also locks at receipt, so a part received without one would stay without one.
  - b. It can be received without a number.
- **If a, ask also:** the words of the button's tooltip, where it comes in the order of S6-R38, and whether it also counts for inventory lines and the bulk receive page.
- **Waits:** PR-INV-090, written for option a.

### Question 3 (was NEW-1-1, small): a teammate deletes the part while I am editing it

- **Where:** Parts › Tasks › "Auth To Order" tab, typing in a row.
- **What happens:** Ana types a new cost for a hose. Before Ana clicks "Save", a teammate deletes the hose from the work order.
- **What is written:** "Couldn't save." with "Try Again" shows when a save fails (S1-R21). "This part changed. Refresh to see the latest details. Your entries will be kept." shows when someone else changed that same part (question page, answer 14). Neither names a deleted part.
- **Options:**
  - a. **Recommended:** "Couldn't save." A deleted part cannot be refreshed and its entries cannot be kept, so the other sentence would be untrue.
  - b. "This part changed …" for a deleted part too.
- **Waits:** nothing. PR-S1-80 and PR-S1-107 follow option a and change if Ammar picks b.

### Question 4 (was NEW-2-2, small): what staff see when the last line cannot be removed

- **Where:** Parts › Purchase Orders › open the PO › "Remove Item" on its only line.
- **What happens:** a PO has one filter. It was received on a vendor invoice, and its received quantity was then corrected to 0. Ammar said the line can't be removed with "Remove Item" (PRD comment item 8). No message or tooltip is given.
- **Options:**
  - a. **Recommended:** "Remove Item" is greyed out and a tooltip gives the reason, as with other blocked actions. Staff see it before they click.
  - b. The confirmation opens and an error message shows afterwards.
- **Ask also:** the exact words.
- **Waits:** nothing. PR-F5-2-09 opens the confirmation and checks that the line stays. With option a, its first two steps change.

### Question 5 (was in group 3's notes, small): carrier invoice details typed, then cancelled

- **Where:** Receive Parts › "+ Record Carrier Invoice".
- **What happens:** staff type $45.00 in the carrier invoice box, click "Cancel" on that box, then click X on Receive Parts. Nothing else was typed.
- **What is written:** "Carrier invoice details typed but not saved count too" for the question "Discard entered details?" (PRD Review page, answer 70). The box's own "Cancel" closes it without making a carrier invoice (S10-R3).
- **Options:**
  - a. **Recommended:** Receive Parts closes at once. The details were already dropped with the box's own "Cancel", so there is nothing left to lose.
  - b. "Discard entered details?" still shows.
- **Waits:** nothing.

## 2. For Milan (engineering)

Ammar asked these in the PRD comment of 27 Dec. They were in the message to Ammar of 28 Dec, so they need a reminder and not a new question.

| Item | In plain words | Tests |
|---|---|---|
| 59 | Which reports and which columns show "Cost Pending" when a part has no known cost? Ammar gave a list and asked Milan to confirm it. | 12 wait: PR-S9-55 and PR-F5-5-23 to PR-F5-5-33. They are complete and only need the yes. |
| 60 | When a vendor invoice number was already used in QuickBooks, does Retry add an ending such as "-2"? | None waits. PR-S17-05 calls it an example. |
| 61 | Is there really no way to move a part to a job that already exists, only today's "Split work order"? | None waits. Ammar's own answer is firm (question page, answer 35), and the tests follow it. |
| 62 | Does an ordered part stay "Awaiting" when its line loses approval (SV-14244)? Do SV-14244, SV-14295 and SV-14135 ship before or with this feature? Does rule P8 have a ticket? | None waits. |

## 3. Closed: the sources already settle them

| Question | Settled by |
|---|---|
| NEW-2-1: does Delete PO take off a last line whose received quantity is 0? | No, line and PO both stay. PRD Review page, answer 20 (27 Dec 00:25): "For Delete PO (S5-R14), it counts as a PO with receipts. Its last line can't be removed while a vendor invoice points to the PO." PR-A2-21 and PR-F5-2-11 now also check that the line stays. |
| NEW-2-3: on Add Part on PO detail, when does "Which line is this part for?" open? | When the part itself is saved, so on "Add". S3-R27: "saving the part opens "Which line is this part for?"". Question page, answer 117 (27 Dec 00:26), reads that same rule as "when staff choose Add for the part". The answer names New PO only, so for PO detail this is our reading of one shared rule. PR-S3-42 and PR-A2-31 follow it. |
| NEW-4-1: on a carrier invoice, does Tax follow a changed Subtotal? | Yes. PRD Review page, answer 37 (27 Dec 19:06): "under the same rules as other vendor invoices (S13-R16)", and that rule updates Tax at the vendor's rate when an amount changes. PR-F5-4-35 types the tax, so it is right either way. |

## 4. A design difference, not a question

Board 9.10 (Add Part on PO detail) shows an empty Destination. The PRD says it reads "Inventory" (S3-R23, S3-R26), and the tests follow the PRD. It belongs in the design difference register.
