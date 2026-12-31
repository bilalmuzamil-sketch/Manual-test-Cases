# PO and Receiving — PRD Validation answer ledger (Rule 156)

Page: [PRD Validation, PRD v146 review for Ammar Mughamis](https://claude.ai/artifact/C8sYzCrSx6ttkPBh9YvCDn), made by the PRD Review session (facts only, Rule 118).
Read again 24 Dec 2026: **43 answered** (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 23, 24, 29, 30, 35, 37, 38, 47, 48, 51, 52, 54, 55, 56, 60, 64, 68, 69, 70, 72, 73, 74, 78). Questions 1 to 12 were answered on 21 Dec, the others on 23 and 24 Dec.
Every answered question has at least one case. "covered" = an existing case already tests the answer; "rewritten" = a case contradicted the answer and was rewritten top to bottom (Rule 134); "new-case" = drafted 22 Dec 2026. Drafts only: no TMS write yet (`tms-2026-12-22/NEXT-WRITE-LIST.json`).

## Question 1 — Tasks depends on status rules that aren't live yet

- **Choice:** A · **answered:** 2026-12-21 08:00 UTC · **keeps today or changes:** PRD as written
- **Ammar's note (verbatim):** "A. Tasks reads the work order's own part status (S1-R17), so the PRD stays as is. The Status Flow fixes the PRD relies on (SV-14244, SV-14295, SV-14135, and P8, which needs a ticket) must ship before or with this feature. P19 is already part of it. Engineering confirms the order at kickoff."
- **Decision in plain words:** no behaviour change; Tasks follows the work order's own part status
- **Status:** covered
- **Note:** The prerequisite tickets shipping first is an engineering order, not testable behaviour; recorded here only.

| Case | C-id | Status | Held | Title |
|---|---|---|---|---|
| PR-S1-10 | [C10006578](https://shopview.testrail.io/index.php?/cases/view/10006578) | covered |  | A part with no sell price on an unapproved line shows on Requested |
| PR-S1-11 | [C10006579](https://shopview.testrail.io/index.php?/cases/view/10006579) | covered |  | A Quoted part on an unapproved line is not on Tasks |
| PR-S1-70 | [C10006638](https://shopview.testrail.io/index.php?/cases/view/10006638) | covered |  | Rotor cost fills the sell price from the matrix and Save quotes it |
| PR-S1-76 | [C10006644](https://shopview.testrail.io/index.php?/cases/view/10006644) | covered |  | A $0.00 sell price is enough to quote a Requested part |
| PR-S1-140 | [C10006708](https://shopview.testrail.io/index.php?/cases/view/10006708) | covered |  | Clearing a Quoted part's sell price returns it to Requested |
| PR-INV-095 | [C10007669](https://shopview.testrail.io/index.php?/cases/view/10007669) | covered |  | A received vendor part and a picked stock part show the same status as before |

## Question 2 — A part that is only partly ordered or partly cancelled

- **Choice:** A · **answered:** 2026-12-21 16:59 UTC · **keeps today or changes:** changes (clarifies S2-R18, S5-R5, S5-R6)
- **Ammar's note (verbatim):** "A. If the vendor ships an order in parts, it stays one row on Receive with '[N] remaining' (S1-R39, S5-R5). Only a smaller order (S2-R18) or a Cancel the job still needs (S5-R6) puts the rest on Auth To Order as its own row with its own Order. That row counts as not received for completion. 'Received and Cancelled' (S5-R5) is only for units the job no longer needs. Engineering chooses how it's stored. The PRD stays locked at v146: this clarification is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Decision in plain words:** the rest of a smaller order or of a still-needed Cancel is its own part on Auth To Order and counts as not received
- **Status:** new-case+rewritten

| Case | C-id | Status | Held | Title |
|---|---|---|---|---|
| PR-S1-25 | [C10006593](https://shopview.testrail.io/index.php?/cases/view/10006593) | covered |  | A partly received part shows how many remain with Cancel |
| PR-S1-89 | [C10006657](https://shopview.testrail.io/index.php?/cases/view/10006657) | covered |  | Ordering fewer than needed leaves the rest on Auth To Order |
| PR-S5-11 | [C10006864](https://shopview.testrail.io/index.php?/cases/view/10006864) | rewritten |  | Cancel with the job still needing them makes the rest its own Auth To Order part |
| PR-S1-145 | new (no id yet) | new-case |  | The rest left on Auth To Order after a smaller order still blocks completion |
| PR-S5-12 | [C10006865](https://shopview.testrail.io/index.php?/cases/view/10006865) | covered |  | Cancel with the tick box cleared lowers the job's quantity |
| PR-S5-13 | [C10006866](https://shopview.testrail.io/index.php?/cases/view/10006866) | covered |  | Cancelling the only unit with the box cleared takes the part off the job |

## Question 3 — Deleting a PO that was already open on release day

- **Choice:** A · **answered:** 2026-12-21 16:59 UTC · **keeps today or changes:** changes (S15-R31 replaced)
- **Ammar's note (verbatim):** "A. S15-R31 predates the Dec 18 decision that release-day POs show on the Receive tab (S15-R5). Deleting one follows S5-R14 like any PO: job parts go to the tab S1-R29 gives them, and inventory lines leave the PO. The PRD stays locked at v146: this clarification is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Decision in plain words:** a release-day PO is deleted like any PO: job parts go to the S1-R29 tab, inventory lines leave the PO
- **Status:** rewritten

| Case | C-id | Status | Held | Title |
|---|---|---|---|---|
| PR-S15-S11 | [C10007425](https://shopview.testrail.io/index.php?/cases/view/10007425) | rewritten |  | Deleting a release-day PO sends its work-order part back to Auth To Order |
| PR-S15-S12 | [C10007426](https://shopview.testrail.io/index.php?/cases/view/10007426) | rewritten |  | Deleting a release-day PO sends its part-sale part back to Auth To Order |
| PR-S15-S13 | [C10007427](https://shopview.testrail.io/index.php?/cases/view/10007427) | rewritten |  | Deleting a release-day PO with an inventory line puts nothing on Tasks |
| PR-S5-42 | [C10006895](https://shopview.testrail.io/index.php?/cases/view/10006895) | rewritten |  | Release-day PO: Delete PO keeps the received part, rest goes to Auth To Order |
| PR-S5-36 | [C10006889](https://shopview.testrail.io/index.php?/cases/view/10006889) | covered |  | Delete PO keeps received lines and returns unreceived job parts |
| PR-S15-S14 | [C10007428](https://shopview.testrail.io/index.php?/cases/view/10007428) | covered |  | Cancel on the Delete PO confirmation keeps a release-day PO |

## Question 4 — Deleting a work order after a part was moved to another job

- **Choice:** A · **answered:** 2026-12-21 16:59 UTC · **keeps today or changes:** changes (clarifies S5-R7 with S7-R18; deleting a work order keeps no block)
- **Ammar's note (verbatim):** "A. Only the deleted job's own parts come off. A PO that still holds another job's moved parts (S7-R18) stays, and its History records it. Delete Work Order keeps no block (v0.94). The PRD stays locked at v146: this clarification is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Decision in plain words:** only the deleted job's parts come off; the PO stays while it holds another job's moved part; History records it
- **Status:** new-case
- **Note:** Both new cases are held on question 35 (how a line is moved), like PR-S7-09.

| Case | C-id | Status | Held | Title |
|---|---|---|---|---|
| PR-S5-65 | new (no id yet) | new-case | yes | Deleting the original job leaves the PO with the moved part |
| PR-S5-66 | new (no id yet) | new-case | yes | Deleting the job a part moved to takes only that part off the old PO |
| PR-S5-28 | [C10006881](https://shopview.testrail.io/index.php?/cases/view/10006881) | covered |  | Deleting a work order with parts on order deletes its PO |
| PR-INV-017 | [C10007560](https://shopview.testrail.io/index.php?/cases/view/10007560) | covered |  | Deleting a work order with parts on order also deletes its PO |

## Question 5 — Changing a core charge after receipt

- **Choice:** A · **answered:** 2026-12-21 16:59 UTC · **keeps today or changes:** keeps today
- **Ammar's note (verbatim):** "A. Matches today: a line that already has a core keeps its Core charge field on Edit Vendor Invoice, with the same correction rules as cost. Adding a core to a line without one stays out of scope (SV-13423). The PRD stays locked at v146: this correction to S13-R16 is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Decision in plain words:** a line that has a core keeps its Core charge field on Edit Vendor Invoice, with the cost rules; adding a core stays out of scope
- **Status:** new-case+rewritten
- **Note:** Rule 156 worked example.

| Case | C-id | Status | Held | Title |
|---|---|---|---|---|
| PR-INV-058 | [C10007612](https://shopview.testrail.io/index.php?/cases/view/10007612) | rewritten |  | A line's core charge can still be corrected on Edit Vendor Invoice |
| PR-INV-058-2 | new (no id yet) | new-case |  | A line with no core gets no Core Charge box on Edit Vendor Invoice |
| PR-S13-136 | [C10007309](https://shopview.testrail.io/index.php?/cases/view/10007309) | rewritten |  | Without See Financial Data, Edit Vendor Invoice shows no core charge to change |

## Question 6 — Old POs that were closed short as "Fulfilled"

- **Choice:** A · **answered:** 2026-12-21 16:59 UTC · **keeps today or changes:** keeps today
- **Ammar's note (verbatim):** "A. Matches today: a PO closed as Fulfilled stays closed. It stays off the Receive tab and never turns Overdue. A job part that still shows Awaiting shows on the Receive tab under S1-R29, as any Awaiting part does. Open means not Fulfilled. The PRD stays locked at v146: this clarification is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Decision in plain words:** a PO closed as Fulfilled stays closed, off the Receive tab and never Overdue; an Awaiting job part on one shows on Receive
- **Status:** new-case
- **Note:** Both new cases need records made on staging before deployment (PR-S15-S20 also a screenshot of the part as "Awaiting").

| Case | C-id | Status | Held | Title |
|---|---|---|---|---|
| PR-S15-S19 | new (no id yet) | new-case |  | A PO closed short as fulfilled stays off Tasks and never turns Overdue |
| PR-S15-S20 | new (no id yet) | new-case |  | A job part still Awaiting on a PO closed as fulfilled shows on the Receive tab |
| PR-INV-004-3 | [C10007540](https://shopview.testrail.io/index.php?/cases/view/10007540) | covered |  | A PO shows Fulfilled once every line is received |
| PR-INV-070 | [C10007633](https://shopview.testrail.io/index.php?/cases/view/10007633) | covered |  | A PO stays on the list until fully received |

## Question 7 — QuickBooks check before adding to a vendor invoice already in QuickBooks

- **Choice:** A · **answered:** 2026-12-21 16:59 UTC · **keeps today or changes:** changes (S13-R64 extended)
- **Ammar's note (verbatim):** "A. Same check, same message. Add to Vendor Invoice and Continue Receiving change the total of a bill that may already be in QuickBooks, which is what the Dec 9 decision covers. The PRD stays locked at v146: this clarification to S13-R64 is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Decision in plain words:** the same QuickBooks check and message run before Add to Vendor Invoice and Continue Receiving
- **Status:** new-case

| Case | C-id | Status | Held | Title |
|---|---|---|---|---|
| PR-S13-137 | new (no id yet) | new-case |  | Add to Vendor Invoice is refused when QuickBooks shows the bill paid |
| PR-S13-138 | new (no id yet) | new-case |  | Continue Receiving is refused when QuickBooks has closed the invoice date |
| PR-S13-113 | [C10007286](https://shopview.testrail.io/index.php?/cases/view/10007286) | covered |  | QuickBooks payment blocks delete of an exported invoice |
| PR-S13-114 | [C10007287](https://shopview.testrail.io/index.php?/cases/view/10007287) | covered |  | QuickBooks closing date blocks an in-place total change |
| PR-S13-115 | [C10007288](https://shopview.testrail.io/index.php?/cases/view/10007288) | covered |  | QuickBooks cannot be reached so nothing changes |

## Question 8 — Who can delete POs and vendor invoices

- **Choice:** A · **answered:** 2026-12-21 14:46 UTC · **keeps today or changes:** PRD as written
- **Ammar's note (verbatim):** "A, as S16-R7 and S16-R19 already say. The PRD stays as is. I've flagged to Engineering that today's server check for removing PO lines accepts Create & Edit, so the new deletes must check the Delete right on the server too."
- **Decision in plain words:** Delete PO, Delete Vendor Invoice and removing PO lines need Vendor and order management › Delete, checked on the server too
- **Status:** new-case

| Case | C-id | Status | Held | Title |
|---|---|---|---|---|
| PR-S16-03 | [C10007434](https://shopview.testrail.io/index.php?/cases/view/10007434) | covered |  | Delete PO shows in the PO menu for a user with Delete permission |
| PR-S16-04 | [C10007435](https://shopview.testrail.io/index.php?/cases/view/10007435) | covered |  | Delete PO is not offered without Delete permission, placed or draft |
| PR-S16-05 | [C10007436](https://shopview.testrail.io/index.php?/cases/view/10007436) | covered |  | Delete Vendor Invoice is not offered without Delete permission |
| PR-S16-06 | [C10007437](https://shopview.testrail.io/index.php?/cases/view/10007437) | covered |  | Delete Vendor Invoice is offered to a user with Delete permission |
| PR-S16-07 | [C10007438](https://shopview.testrail.io/index.php?/cases/view/10007438) | covered |  | No Remove Item on a placed PO line without Delete permission |
| PR-S16-08 | [C10007439](https://shopview.testrail.io/index.php?/cases/view/10007439) | covered |  | Remove Item on a placed PO line is offered with Delete permission |
| PR-S16-30 | [C10007461](https://shopview.testrail.io/index.php?/cases/view/10007461) | covered |  | Delete permission removed before confirming: the vendor invoice stays |
| PR-INV-077 | [C10007661](https://shopview.testrail.io/index.php?/cases/view/10007661) | covered |  | Without purchasing Delete there is no Remove Item or Delete PO |
| PR-S16-38 | new (no id yet) | new-case |  | Delete permission removed before confirming: the PO stays |
| PR-S16-39 | new (no id yet) | new-case |  | Delete permission removed before Remove Item: the PO line stays |

## Question 9 — Tax on QuickBooks bills

- **Choice:** A · **answered:** 2026-12-21 16:59 UTC · **keeps today or changes:** keeps today for US QuickBooks companies; changes elsewhere (S17-R2)
- **Ammar's note (verbatim):** "A outside the US: ShopView sends its own tax on new and updated bills, as S17-R2 says (updates already do today). For US QuickBooks companies we keep today's behaviour: no tax is sent, since US bills have no tax. The PRD stays locked at v146: this US exception to S17-R2 is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Decision in plain words:** outside the US ShopView sends its own tax on bills; US bills get no tax
- **Status:** new-case+rewritten
- **Note:** PR-INV-097 needs a US QuickBooks test company.

| Case | C-id | Status | Held | Title |
|---|---|---|---|---|
| PR-S17-01 | [C10007469](https://shopview.testrail.io/index.php?/cases/view/10007469) | rewritten |  | A received vendor invoice makes one QuickBooks bill with the same total |
| PR-INV-097 | new (no id yet) | new-case |  | A US QuickBooks company gets its bill with no tax from ShopView |

## Question 10 — Vendor invoice total in the Open API

- **Choice:** A · **answered:** 2026-12-21 16:59 UTC · **keeps today or changes:** keeps today (total = amount owed), plus new fields
- **Ammar's note (verbatim):** "A. Total stays the amount owed, as it is today. Freight and each vendor charge are returned too, matching S13-R7 and the QuickBooks bill. The PRD stays locked at v146: this clarification to Story 19 (SV-14670) is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Decision in plain words:** the Open API total is the amount owed; freight and each vendor charge are returned too
- **Status:** new-case
- **Note:** API case, AUTOMATION HOLD like the other Story 19 cases.

| Case | C-id | Status | Held | Title |
|---|---|---|---|---|
| PR-S19-12 | new (no id yet) | new-case |  | API: vendor invoice total is the amount owed, with freight and each charge |

## Question 11 — Other ways parts get ordered from the work order

- **Choice:** A · **answered:** 2026-12-21 17:01 UTC · **keeps today or changes:** keeps today
- **Ammar's note (verbatim):** "A. All three stay as today, which matches the v0.82 decision to keep the work order as it is. S4-R3 is about the part's Order button. Each path counts as an order: the clock starts (S1-R7) and the person acting becomes the assignee (S1-R22). The PRD stays locked at v146: this clarification is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Decision in plain words:** the bar's Order (n), the Complete wizard's receive step and completion with Require Receiving off still order parts; each counts as an order (clock, assignee)
- **Status:** new-case

| Case | C-id | Status | Held | Title |
|---|---|---|---|---|
| PR-INV-098 | new (no id yet) | new-case |  | Order (n) on the work order still orders a Requested part |
| PR-INV-099 | new (no id yet) | new-case |  | The Complete wizard's receive step still orders an unordered part |
| PR-INV-100 | new (no id yet) | new-case |  | Completing with receiving not required still orders every unordered vendor part |
| PR-INV-101 | new (no id yet) | new-case |  | Parts ordered by Order (n) or by completion turn Overdue after 10 days |
| PR-S1-125 | [C10006693](https://shopview.testrail.io/index.php?/cases/view/10006693) | covered |  | Ordering a part makes the user its assignee, with no Assignee column |

## Question 12 — Parts left at Auth To Order when Require Ordering Parts is off

- **Choice:** B · **answered:** 2026-12-21 17:44 UTC · **keeps today or changes:** PRD as written (choice B)
- **Ammar's note (verbatim):** "B. The PRD already puts them on the Receive tab: with Require Ordering Parts off, approved parts are on Receive instead of Auth To Order (S1-R29, S1-R15), as for part sales at release (S15-R32). Their Overdue clock starts on release day (S15-R10). The PRD stays locked at v146: this clarification is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Decision in plain words:** with Require Ordering Parts off, parts left at Auth To Order are on the Receive tab, with the clock from release day
- **Status:** new-case
- **Note:** Both new cases need records made on staging before deployment.

| Case | C-id | Status | Held | Title |
|---|---|---|---|---|
| PR-S15-S21 | new (no id yet) | new-case |  | With ordering off, a part left at Auth To Order before release is on Receive |
| PR-S15-S22 | new (no id yet) | new-case |  | With ordering off, a part left at Auth To Order turns Overdue after release |
| PR-S1-06 | [C10006574](https://shopview.testrail.io/index.php?/cases/view/10006574) | covered |  | With ordering not required, approved parts go straight to Receive |
| PR-S15-S06 | [C10007420](https://shopview.testrail.io/index.php?/cases/view/10007420) | covered |  | Unordered part-sale parts move to Receive at release with Ordering off |

## Answers read 24 Dec 2026 (questions 13 to 17, 37 and 56)

19 of 71 questions on the page are answered. Cases for these seven: see second-list-2026-12-24/ (waiting for the QA lead's yes); 13 and 56 are already covered.

### Question 13 — Two meanings of "Under-supplied"

- **Choice:** A · **answered:** 2026-12-23 13:44 UTC · **keeps today or changes:** clarifies S2-R20
- **Ammar's note (verbatim):** "A, without a rename. The Inventory filter stays as today (section 2). The Tasks Inventory tab follows S2-R20 and counts on order and on draft on purpose, so the two lists can differ. "Under-supplied" isn't shown anywhere on Tasks; the tab is called Inventory, so no new name is needed. Total Qty is the figure the Inventory page shows today, with a negative count as zero. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."

### Question 14 — The Assignee filter can't find some parts

- **Choice:** A · **answered:** 2026-12-23 13:47 UTC · **keeps today or changes:** changes S1-R33
- **Ammar's note (verbatim):** "A. The Assignee filter lists Unassigned, the staff S1-R33 names, and anyone else who is currently the assignee of a part on Tasks at that location. So every part can be found with the filter. S1-R22 stays as written: whoever last acted on the part is its assignee, and being listed gives no extra access. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."

### Question 15 — Saving a Requested row without a sell price

- **Choice:** A · **answered:** 2026-12-23 17:21 UTC · **keeps today or changes:** changes S1-R21
- **Ammar's note (verbatim):** "A, for staff without See Financial Data. They can't see the sell price, so Save doesn't ask them for it, on the row or in the bar's Save. The row still needs a description and a quantity. The part stays Requested, and stays on the Requested tab, until someone with See Financial Data enters a sell price (S1-R17). Staff who can see prices still need a sell price to save, as S1-R21 says. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."

### Question 16 — With Require Ordering Parts off, a part taken off its PO

- **Choice:** B · **answered:** 2026-12-23 17:34 UTC · **keeps today or changes:** same as question 22 on the question page
- **Ammar's note (verbatim):** "B, with one difference: the part shows on the Receive tab, not Auth To Order. With Require Ordering Parts off there is no Auth To Order tab (S1-R15). It stays off the PO and isn't placed again by itself (S5-R14, S5-R25). S4-R1 puts parts on the job's PO at approval, not after a removal. If the part arrives, staff receive it from the Receive tab and it goes on the job's PO. If the job no longer needs it, staff delete it from the job. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."

### Question 17 — Cancelled units would show as still to come in the Open API

- **Choice:** B · **answered:** 2026-12-23 18:21 UTC · **keeps today or changes:** keeps today
- **Ammar's note (verbatim):** "B. After a Cancel, the Open API shows 0 still to come for the cancelled units, the same as PO detail. Ordered keeps the original quantity (S2-R32). How the API returns this is decided with the API owner when that work starts, after the feature is built and signed off (SV-14670), so test it in that phase. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."

### Question 37 — Fixing a carrier invoice entered wrongly

- **Choice:** A · **answered:** 2026-12-24 16:34 UTC · **keeps today or changes:** clarifies S13-R16, S13-R57
- **Ammar's note (verbatim):** "A only. Staff fix it with Edit Vendor Invoice, under the same rules as other vendor invoices (S13-R16). Delete Vendor Invoice isn't offered on a carrier invoice, as S13-R57 says. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."

### Question 56 — Telling a phoned order apart from an empty Draft in the Drafts window

- **Choice:** B · **answered:** 2026-12-24 16:34 UTC · **keeps today or changes:** PRD as written
- **Ammar's note (verbatim):** "B. A PO with no lines shows Parts Missing, whether it is a Draft or placed (S3-R25). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."

## Needs staging set-up before the feature reaches staging (Rules 149, 151)

- New: PR-S15-S19 and PR-S15-S20 (PO closed short with "Receive as order fulfilled"; PR-S15-S20 also a screenshot of the part as "Awaiting"), PR-S15-S21 and PR-S15-S22 (part left at Auth To Order, then Require Ordering Parts turned off).
- Rewritten: PR-S15-S11, PR-S15-S12, PR-S15-S13, PR-S5-42 (POs open on the deployment day; records as before).
- None of these is a screenshot comparison, so no "before" pictures are needed beyond PR-S15-S20's screenshot.

## Question 13 — Two meanings of "Under-supplied"

- **Choice:** A · **answered:** 2026-12-23 13:44 UTC · **keeps today or changes:** clarifies S2-R20
- **Ammar's note (verbatim):** "A, without a rename. The Inventory filter stays as today (section 2). The Tasks Inventory tab follows S2-R20 and counts on order and on draft on purpose, so the two lists can differ. "Under-supplied" isn't shown anywhere on Tasks; the tab is called Inventory, so no new name is needed. Total Qty is the figure the Inventory page shows today, with a negative count as zero. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** covered, no change

## Question 14 — The Assignee filter can't find some parts

- **Choice:** A · **answered:** 2026-12-23 13:47 UTC · **keeps today or changes:** changes S1-R33
- **Ammar's note (verbatim):** "A. The Assignee filter lists Unassigned, the staff S1-R33 names, and anyone else who is currently the assignee of a part on Tasks at that location. So every part can be found with the filter. S1-R22 stays as written: whoever last acted on the part is its assignee, and being listed gives no extra access. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: change PR-S1-127 (C10006695)

## Question 15 — Saving a Requested row without a sell price

- **Choice:** A · **answered:** 2026-12-23 17:21 UTC · **keeps today or changes:** changes S1-R21
- **Ammar's note (verbatim):** "A, for staff without See Financial Data. They can't see the sell price, so Save doesn't ask them for it, on the row or in the bar's Save. The row still needs a description and a quantity. The part stays Requested, and stays on the Requested tab, until someone with See Financial Data enters a sell price (S1-R17). Staff who can see prices still need a sell price to save, as S1-R21 says. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-05, new PR-A2-06

## Question 16 — With Require Ordering Parts off, a part taken off its PO

- **Choice:** B · **answered:** 2026-12-23 17:34 UTC · **keeps today or changes:** same as question 22 on the question page
- **Ammar's note (verbatim):** "B, with one difference: the part shows on the Receive tab, not Auth To Order. With Require Ordering Parts off there is no Auth To Order tab (S1-R15). It stays off the PO and isn't placed again by itself (S5-R14, S5-R25). S4-R1 puts parts on the job's PO at approval, not after a removal. If the part arrives, staff receive it from the Receive tab and it goes on the job's PO. If the job no longer needs it, staff delete it from the job. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: change PR-S5-63 (C10006916)

## Question 17 — Cancelled units would show as still to come in the Open API

- **Choice:** B · **answered:** 2026-12-23 18:21 UTC · **keeps today or changes:** keeps today
- **Ammar's note (verbatim):** "B. After a Cancel, the Open API shows 0 still to come for the cancelled units, the same as PO detail. Ordered keeps the original quantity (S2-R32). How the API returns this is decided with the API owner when that work starts, after the feature is built and signed off (SV-14670), so test it in that phase. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-07

## Question 18 — Deleting a partly received part from the job

- **Choice:** A · **answered:** 2026-12-24 18:17 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. Deleting the part from the job works like Cancel with "The job still needs these" unticked (S5-R6). The received units stay, and the PO's History keeps the ordered, received and cancelled quantities (S5-R11). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-20

## Question 19 — Quick Receive onto a work-order line

- **Choice:** A · **answered:** 2026-12-24 18:17 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. Quick Receive offers only Approved and Complete lines on an open work order (S13-R9). A Complete line stays Complete. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: change PR-S6-72 (C10006988), new PR-A2-19

## Question 20 — Delete PO could remove a PO that has a vendor invoice

- **Choice:** B · **answered:** 2026-12-24 18:17 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "B. As today, a PO with any vendor invoice is never removed, even if every line on that invoice is 0. For Delete PO (S5-R14), it counts as a PO with receipts. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-21

## Question 23 — Where Freight sits in the customer's totals

- **Choice:** A · **answered:** 2026-12-24 18:17 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. Freight is counted in Subtotal everywhere except the Price Summary on the customer approval page, which leaves it out (S11-R21). Percentage discounts don't reduce it. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-22

## Question 24 — The "N Parts Waiting" link after a part is moved to another job

- **Choice:** B · **answered:** 2026-12-24 18:48 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "B. As today, the link opens Receive Parts with every part this work order is waiting for, whichever PO each one is on. That includes a part that stayed on its original PO after a move (S7-R18). S12-R10 mentions only the work order's own PO. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: change PR-S12-05 (C10007027)

## Question 29 — Adding parts to a work order from New PO

- **Choice:** A · **answered:** 2026-12-24 17:26 UTC · **keeps today or changes:** changes today
- **Ammar's note (verbatim):** "A. New PO follows the same rule as Quick Receive. To choose a job, staff need that job's ordering permission as well as Vendor and order management › Create & Edit (S16-R4). For a work order, that is Work orders › Order parts. So a Parts Technician with both can add parts to a work order, which they can't do today. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-12

## Question 30 — Export and Mark as Exported on Reports › QB Unexported

- **Choice:** A · **answered:** 2026-12-24 18:17 UTC · **keeps today or changes:** changes today
- **Ammar's note (verbatim):** "A. Only staff with See Financial Data and Vendor and order management › Create & Edit at that location (S17-R4) can use Export or Mark as Exported on a vendor invoice. This is a change from today. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-23, new PR-A2-24

## Question 35 — The Vendor column on the Purchase Orders list

- **Choice:** B · **answered:** 2026-12-24 18:48 UTC · **keeps today or changes:** keeps today
- **Ammar's note (verbatim):** "B. As today, the Vendor column lists only vendors with parts still to receive, and "+N" counts only those. A vendor whose parts have all arrived no longer shows there. This is what "as today" means in S15-R20. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-25

## Question 37 — Fixing a carrier invoice entered wrongly

- **Choice:** A · **answered:** 2026-12-24 16:34 UTC · **keeps today or changes:** clarifies S13-R16, S13-R57
- **Ammar's note (verbatim):** "A only. Staff fix it with Edit Vendor Invoice, under the same rules as other vendor invoices (S13-R16). Delete Vendor Invoice isn't offered on a carrier invoice, as S13-R57 says. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-08

## Question 38 — Old returns and Delete Vendor Invoice

- **Choice:** A · **answered:** 2026-12-24 18:17 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. Any return or credit linked to the vendor invoice blocks Delete Vendor Invoice (S13-R57). That includes a part returned from the work order, and returns made before release. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-26, new PR-A2-27

## Question 47 — Remove Item on a job's PO line

- **Choice:** A · **answered:** 2026-12-24 17:26 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. The line leaves the PO, and only the PO's History records it (S5-R25). It doesn't show as Cancelled. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** covered, no change

## Question 48 — Editing a vendor invoice while a correction waits

- **Choice:** A · **answered:** 2026-12-24 18:17 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. Edit Vendor Invoice isn't offered while a correction waits. Staff use Confirm Correction or Discard Correction first (S9-R13). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: change PR-S13-108 (C10007281)

## Question 51 — A vendor invoice cancelled as Not A Separate Vendor Invoice

- **Choice:** A · **answered:** 2026-12-24 18:17 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. It stays on Vendor Invoices with the status "Cancelled: Not A Separate Vendor Invoice", and the Status filter gets that status. The Open API still leaves it out (S19-R9). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: change PR-S13-51 (C10007224), change PR-S13-62 (C10007235), change PR-D-47 (C10007717), new PR-A2-17

## Question 52 — A core charge would no longer be taxed on Receive

- **Choice:** B · **answered:** 2026-12-24 18:48 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "B. As today, the default Tax includes the core charge: the vendor's rate applies to parts and cores (S6-R19, S6-R28). In your example, the tax is $12.00 and the total is $132.00. The bulk receive page works the same way. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-28

## Question 54 — Completed jobs in the Tasks Add Part list

- **Choice:** A · **answered:** 2026-12-24 18:17 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. Open jobs only, as S13-R9 says: a work order before Complete, and a part sale before it is invoiced. Inventory is still offered. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-29

## Question 55 — A new part number would go into the Part Library before anything is received

- **Choice:** B · **answered:** 2026-12-24 18:48 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "B. As today, a new part number goes into the Part Library and Inventory when the part is received, not when it is typed in Add Part or ordered (S1-R48). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-30

## Question 56 — Telling a phoned order apart from an empty Draft in the Drafts window

- **Choice:** B · **answered:** 2026-12-24 16:34 UTC · **keeps today or changes:** PRD as written
- **Ammar's note (verbatim):** "B. A PO with no lines shows Parts Missing, whether it is a Draft or placed (S3-R25). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** covered, no change

## Question 60 — Ordering onto a line the customer hasn't approved

- **Choice:** A · **answered:** 2026-12-24 18:17 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. On a work order, New PO and Add Part offer only approved lines, so nobody orders parts for work the customer hasn't approved (S4-R3). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-31

## Question 64 — Alternate PO numbering and part sales

- **Choice:** A · **answered:** 2026-12-24 18:48 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. A part sale's PO keeps the part sale's number, for example P2-1062, with alternate numbering on or off (S3-R2, S3-R5). Alternate numbering applies only to work-order POs (S3-R12). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-32

## Question 68 — Changing the quantity on a stock PO

- **Choice:** A · **answered:** 2026-12-24 18:48 UTC · **keeps today or changes:** changes today
- **Ammar's note (verbatim):** "A. Staff can change the quantity of a placed stock PO line on PO detail (S6-R29) until any of it is received, the same limit as for the part number (S14-R1). That limit is a change from today, when a partly received line can still be edited. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-33

## Question 69 — Changing an ordered part's quantity on the work order

- **Choice:** A · **answered:** 2026-12-24 18:48 UTC · **keeps today or changes:** keeps today
- **Ammar's note (verbatim):** "A. Still allowed, as today. The PO's quantity changes too, and its History records the old and the new quantity (S15-R3). Cancel is still there for units the vendor won't send (S5-R5). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-34

## Question 70 — Closing Receive Parts after typing details

- **Choice:** A · **answered:** 2026-12-24 18:17 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. If anything was typed, Cancel and X ask "Discard entered details?", with today's wording, wherever Receive Parts was opened. If nothing was typed, it closes at once. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: change PR-S9-28 (C10007055), change PR-S9-54 (C10007081), change PR-S10-26 (C10007114), change PR-S10-39 (C10007127), change PR-TP-B-03 (C10007950), change PR-TP-B-08 (C10007955), new PR-A2-35, new PR-A2-36

## Question 72 — The sell price of a part on a Fixed Line Total line

- **Choice:** A · **answered:** 2026-12-24 17:26 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. The part's share of the fixed amount counts as its sell price. The box is read-only on the Requested tab, as on the work order. The part is Quoted once it has a description and a quantity (S1-R17). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-10

## Question 73 — Who sees Margin on the Requested tab

- **Choice:** A · **answered:** 2026-12-24 18:48 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. As on the work order today (S1-R30), Margin on the Requested tab needs See Labor Details as well as See Financial Data. Without both, it stays blank. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: change PR-S1-86 (C10006654), new PR-A2-18

## Question 74 — Cancelled parts on a line the customer hasn't approved

- **Choice:** A · **answered:** 2026-12-24 18:17 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. They go where S1-R29 puts them, as after Undo Placement. They aren't on Auth To Order until the line is approved, and they are on no tab if the line is declined. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: new PR-A2-37, new PR-A2-38

## Question 78 — The date of a correction to a closed month

- **Choice:** A · **answered:** 2026-12-24 17:26 UTC · **keeps today or changes:** PRD made clearer
- **Ammar's note (verbatim):** "A. A held correction to a vendor invoice in a closed period is dated in the first open period (S9-R13). The day of the edit in S13-R52 stays for other holds. For example, with October closed and November open, a correction made on December 3 to an October invoice is dated in November. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both."
- **Status:** second list: change PR-S13-109 (C10007282), new PR-A2-11

# Sixth list (28 Dec 2026): which tests came from which answer

Q = question on "PO and Receiving questions", Rq and q = question on "Fast POs PRD Review" (its stored key), R and C = points of earlier answer ledgers. Answers word for word: `po-answers-2026-12-28/`. In TMS since 28 Dec 2026 (`tms-2026-12-28c/`).

- **No single answer named:** [A held unposted vendor invoice stays out of balances and A/P reports](https://tms.shopview.com/cases/10007232), [Vendor Bill Export lists lines, freight and vendor charges](https://tms.shopview.com/cases/10007244), [Without Reports access, the Vendor Bill Export cannot be opened](https://tms.shopview.com/cases/10007245), [Older vendor invoices with -1 and -2 numbers keep their numbers and export rows](https://tms.shopview.com/cases/10007601), [Vendor Bill Export has one row per vendor invoice line with its PO](https://tms.shopview.com/cases/10007610), [Inventory Value and Vendor Bill Export keep their layouts](https://tms.shopview.com/cases/10007618), [A vendor invoice held for export review still shows in Vendor Bill Export](https://tms.shopview.com/cases/10007619), [A payment run skips a vendor invoice held after the run was scheduled](https://tms.shopview.com/cases/10008001), [Margin stays blank until there is a cost and sell price, as on the work order](https://tms.shopview.com/cases/10006654), [Headers show in full and Sell Price amounts are centred](https://tms.shopview.com/cases/10006704), [Margin on Requested is blank without See Labor Details](https://tms.shopview.com/cases/10008031), [Design: Sell Price amounts are centred in their column on Tasks](https://tms.shopview.com/cases/10007697)
- **C27:** [On a Fixed Line Total line a new cost moves the parts' shares](https://tms.shopview.com/cases/10008189)
- **C48:** [A cancelled duplicate vendor invoice is not in the Vendor Bill Export](https://tms.shopview.com/cases/10008310)
- **C49:** [A deleted vendor invoice drops out of the Vendor Bill Export](https://tms.shopview.com/cases/10007246)
- **Q127:** [US QuickBooks: a correction of the tax only sends nothing to QuickBooks](https://tms.shopview.com/cases/10008363), [US QuickBooks: a lowered tax alone saves a credit and sends nothing](https://tms.shopview.com/cases/10008477), [US QuickBooks: paying a tax-only additional invoice sends nothing, no error](https://tms.shopview.com/cases/10008478), [Canada QuickBooks: a correction of the tax only is sent with its tax](https://tms.shopview.com/cases/10008479)
- **Q128:** [Receive Parts waits for a part number on every ticked stock part](https://tms.shopview.com/cases/10008448), [A part-sale part with no part number is received only once one is typed](https://tms.shopview.com/cases/10008447), [The bulk receive page waits for a part number on every ticked part](https://tms.shopview.com/cases/10008449), [A part with no part number cannot be received and adds nothing to Inventory](https://tms.shopview.com/cases/10007655)
- **Q129:** [Saving a part that a teammate deleted shows Couldn’t save and Try Again](https://tms.shopview.com/cases/10008412)
- **Q130:** [Remove Item is greyed out on the last line of a PO with a vendor invoice](https://tms.shopview.com/cases/10008234)
- **Q131:** [Receive Parts closes with no question after the carrier box is cancelled](https://tms.shopview.com/cases/10008452)
- **Q132:** [Profit and margin show Cost Pending while a part sale has no cost](https://tms.shopview.com/cases/10007082), [Report totals count known costs and show Cost Pending beside them](https://tms.shopview.com/cases/10008346), [Service Advisor Analysis shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008347), [Sales By Customer shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008348), [Sales By Representative shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008349), [Sales By Tier shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008350), [Sales By Category shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008351), [Parts Velocity shows Cost Pending for stock received without a cost](https://tms.shopview.com/cases/10008352), [Inventory Value shows Cost Pending for stock received without a cost](https://tms.shopview.com/cases/10008353), [Internal Work Orders report shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008354), [A job part taken from stock with no cost shows Cost Pending in Sales](https://tms.shopview.com/cases/10008355), [A pre-release receipt left at $0.00 shows Cost Pending in Sales](https://tms.shopview.com/cases/10008356), [Internal Work Orders shows Cost Pending in a technician's Redo parts cost](https://tms.shopview.com/cases/10008480)
- **Q133:** [A vendor invoice number of exactly 21 characters keeps its full number](https://tms.shopview.com/cases/10008481)
- **Q134:** [An invoiced, paid or closed work order cannot be split](https://tms.shopview.com/cases/10008408), [Split work order makes a new job and offers no move to an existing one](https://tms.shopview.com/cases/10008411)
- **Q135:** [A part with no sell price on an unapproved line shows on Requested](https://tms.shopview.com/cases/10006578), [Rotor cost fills the sell price from the matrix and Save quotes it](https://tms.shopview.com/cases/10006638), [A typed sell price replaces the matrix price before Save](https://tms.shopview.com/cases/10006639), [Requested row edits save to the work order part and its line quantity](https://tms.shopview.com/cases/10006640), [Requested row Save says Still needed: Sell Price when the price is missing](https://tms.shopview.com/cases/10006641), [Requested row Save says Still needed: Description when it is missing](https://tms.shopview.com/cases/10006642), [Tooltip on an unchanged Requested row that lacks a sell price](https://tms.shopview.com/cases/10006643), [A $0.00 sell price is enough to quote a Requested part](https://tms.shopview.com/cases/10006644), [The bar's Save saves every ticked Requested row](https://tms.shopview.com/cases/10006645), [The bar's Save names the fields still needed on ticked rows](https://tms.shopview.com/cases/10006646), [A failed row save shows Couldn’t save and keeps the typed price](https://tms.shopview.com/cases/10006647), [When one of three ticked rows cannot be saved, the bar Save saves none](https://tms.shopview.com/cases/10006648), [Without See Financial Data, Tasks hides cost, sell price and margin](https://tms.shopview.com/cases/10006649), [Without line edit rights, Requested Cost and Sell Price cannot be typed](https://tms.shopview.com/cases/10006650), [Clearing a Quoted part's sell price returns it to Requested](https://tms.shopview.com/cases/10006708), [Without See Financial Data, a Requested row saves with no sell price](https://tms.shopview.com/cases/10008019), [Without See Financial Data, the bar's Save works with no sell price](https://tms.shopview.com/cases/10008020), [On a Fixed Line Total line, a Requested part needs no typed sell price](https://tms.shopview.com/cases/10008024), [A part added with a typed $0.00 price on an unapproved line is Quoted](https://tms.shopview.com/cases/10008187), [A part added to an unapproved line on an internal work order is Quoted](https://tms.shopview.com/cases/10008188), [The bar's Save locks the whole table until it finishes](https://tms.shopview.com/cases/10008212), [A job part added on Tasks with no sell price goes to Requested](https://tms.shopview.com/cases/10008368), [A number typed on the Requested tab is received on the part with that number](https://tms.shopview.com/cases/10007353), [Design: A row's Save is greyed out with a tooltip saying what is missing](https://tms.shopview.com/cases/10007696), [On staging, open parts at release take the last quoter, orderer or receiver](https://tms.shopview.com/cases/10006701), [With ordering off, requested and quoted parts do not move at release](https://tms.shopview.com/cases/10007997), [A Quoted part on an unapproved line is not on Tasks](https://tms.shopview.com/cases/10006579), [An estimate's part shows its estimate number with no marker](https://tms.shopview.com/cases/10006585), [An edit saved on the work order shows on Tasks](https://tms.shopview.com/cases/10006651), [A work order edit shows on an open Tasks page after a refresh](https://tms.shopview.com/cases/10006652), [Each tab's bar offers its own actions and no Create Draft PO](https://tms.shopview.com/cases/10006759), [A 60-line job orders its 10 ready parts and leaves the others as they are](https://tms.shopview.com/cases/10006772), [The switch-off confirmation counts only the parts that will move](https://tms.shopview.com/cases/10007921), [Switching ordering off leaves Requested and Quoted parts where they are](https://tms.shopview.com/cases/10007924), [Receive Parts has no search and leaves out a part that is only requested](https://tms.shopview.com/cases/10008259), [Order (2) on the work order's bar orders ticked parts on an approved line](https://tms.shopview.com/cases/10007780), [Design: Requested tab shows its columns in order](https://tms.shopview.com/cases/10007675), [Design: Every Tasks tab fits 1440 and 1536 px with no sideways scroll](https://tms.shopview.com/cases/10007687), [Design: A failed Tasks refresh says the parts below were not refreshed](https://tms.shopview.com/cases/10007777), [Removing a part whose line awaits approval sends it to Requested](https://tms.shopview.com/cases/10006875), [An undone part on a line awaiting approval without a price is Requested](https://tms.shopview.com/cases/10006899), [Removing a Quoted part whose line awaits approval shows one sentence](https://tms.shopview.com/cases/10006876), [An undone part on a line awaiting approval with a sell price leaves Tasks](https://tms.shopview.com/cases/10006898), [An ordered part on a declined line stays on its PO and can be received](https://tms.shopview.com/cases/10008414), [A Receive Later part stays that way when its line needs approval again](https://tms.shopview.com/cases/10008415), [Delete PO on a line awaiting approval sends parts back by their status](https://tms.shopview.com/cases/10008416), [Delete PO keeps units off Auth To Order when the line lost its approval](https://tms.shopview.com/cases/10008420)
- **Q136:** [A Cancel confirmed in Receive Parts stays when the window is closed](https://tms.shopview.com/cases/10008453), [Cancel in Receive Parts with the box cleared lowers the job's quantity to 6](https://tms.shopview.com/cases/10008454), [A failed receipt save does not undo a Cancel made in Receive Parts](https://tms.shopview.com/cases/10008455), [A Cancel that cannot be saved in Receive Parts cancels nothing](https://tms.shopview.com/cases/10008456)
- **Q137:** [Changing the vendor on a part receipt moves the whole line to the new vendor](https://tms.shopview.com/cases/10008457), [Unticked parts and earlier receipts stay with the old vendor](https://tms.shopview.com/cases/10008458), [The rest of a part moved at receipt can be given back to its first vendor](https://tms.shopview.com/cases/10008459)
- **Q138:** [Receiving 5 of a job's 4 ordered parts charges the customer for all 5](https://tms.shopview.com/cases/10008460), [Returning the extra part from the job charges the customer for 4 again](https://tms.shopview.com/cases/10008461), [Receiving more than ordered leaves a Fixed Line Total as it was](https://tms.shopview.com/cases/10008462), [Receiving more than ordered on a paid job leaves its invoice alone](https://tms.shopview.com/cases/10008463), [Receiving at a new cost puts no price on a No Charge work order](https://tms.shopview.com/cases/10007969)
- **Q139:** [Delete PO on a part-received line cancels only the units still to come](https://tms.shopview.com/cases/10008417), [After Delete PO, a PO with nothing left to come is Fulfilled and off the list](https://tms.shopview.com/cases/10008418), [With ordering off, Delete PO sends the units still to come to Receive](https://tms.shopview.com/cases/10008419), [Delete PO keeps units off Auth To Order when the line lost its approval](https://tms.shopview.com/cases/10008420), [Delete PO on a part-received stock line cancels the rest and lists it nowhere](https://tms.shopview.com/cases/10008421), [Units that Delete PO sent back can be deleted from the job](https://tms.shopview.com/cases/10008422)
- **Q140:** [Once a work order is invoiced or paid, Receive locks its cost and sell price](https://tms.shopview.com/cases/10008423), [On an invoiced work order, the Receive tab takes a missing or $0.00 cost](https://tms.shopview.com/cases/10008424), [On an invoiced part sale, the Receive tab takes a new cost but no sell price](https://tms.shopview.com/cases/10008425), [After invoicing, a filled vendor is locked on the Receive tab](https://tms.shopview.com/cases/10008426), [After invoicing, a filled vendor is locked in Receive Parts](https://tms.shopview.com/cases/10008427), [After invoicing, a part with no vendor can still get one with Assign Vendor](https://tms.shopview.com/cases/10008428), [After invoicing, two kinds of part keep an editable cost on the Receive tab](https://tms.shopview.com/cases/10008429), [On an invoiced job, a full credit still lets staff choose the right vendor](https://tms.shopview.com/cases/10008430)
- **Q141:** [A freight credit is divided over two jobs in proportion to their shares](https://tms.shopview.com/cases/10008482), [Rounding a freight credit leaves the odd cent on the first line](https://tms.shopview.com/cases/10008483), [A stock line's part of a freight credit changes no job](https://tms.shopview.com/cases/10008484), [Internal and No Charge parts of a freight credit change no job](https://tms.shopview.com/cases/10008485), [A credit on freight that was not charged leaves the job's Freight line](https://tms.shopview.com/cases/10008486), [A freight credit comes off a Freight line that staff changed by hand](https://tms.shopview.com/cases/10008487), [A freight credit does not bring back a deleted Freight line](https://tms.shopview.com/cases/10008489), [A freight credit over an invoiced and an open job flags only the invoiced one](https://tms.shopview.com/cases/10008488), [No Needs Freight Review while the vendor's freight still covers the charge](https://tms.shopview.com/cases/10008490), [A credit on freight saved with Don't split changes no job](https://tms.shopview.com/cases/10008491)
- **Q142:** [Lowering freight in Edit Vendor Invoice lowers the shares and the job](https://tms.shopview.com/cases/10008492), [Raising freight in Edit Vendor Invoice raises each job by its own share](https://tms.shopview.com/cases/10008493), [Rounding a freight change leaves the odd cent on the first line](https://tms.shopview.com/cases/10008494), [Changing a cost or setting a line to 0 leaves the freight shares](https://tms.shopview.com/cases/10008495), [Lowering freight on a paid invoice saves a credit and lowers the job](https://tms.shopview.com/cases/10008496), [Raising freight on a paid invoice saves an additional one and raises the job](https://tms.shopview.com/cases/10008497), [In a closed period the job's freight changes only at Confirm Correction](https://tms.shopview.com/cases/10008498), [A freight change is added to or taken off a Freight line changed by hand](https://tms.shopview.com/cases/10008499), [A freight change does not bring back a deleted Freight line](https://tms.shopview.com/cases/10008500), [A change to freight that was not charged leaves the job alone](https://tms.shopview.com/cases/10008501), [Lowering freight below an invoiced job's charge flags the vendor invoice](https://tms.shopview.com/cases/10008502), [Lowering freight on a paid invoice of an invoiced job flags its credit too](https://tms.shopview.com/cases/10008503), [Freight added in Edit Vendor Invoice is not split and not charged](https://tms.shopview.com/cases/10008504), [Changing freight saved with Don't split does not split or charge it](https://tms.shopview.com/cases/10008505)
- **Q143:** [Quick Receive's Sell Price opens for a job and empties for Inventory](https://tms.shopview.com/cases/10008464), [Stock saved with Quick Receive takes the matrix price or keeps a fixed one](https://tms.shopview.com/cases/10008465), [Quick Receive Add Part adds a row, moves the cursor and prices a job's part](https://tms.shopview.com/cases/10006987)
- **Q144:** [A ticked part with quantity 0 or empty keeps Receive Parts disabled](https://tms.shopview.com/cases/10008451), [Quantity 0 keeps Save to Saved Invoice disabled](https://tms.shopview.com/cases/10008450)
- **Q145:** [Quick Receive puts a two-bin part into its default bin with no bin choice](https://tms.shopview.com/cases/10008466), [A new part saved with Quick Receive goes to the default storage bin](https://tms.shopview.com/cases/10008467), [Stock received by Quick Receive can be moved to another bin on Inventory](https://tms.shopview.com/cases/10008468)
- **Q146:** [Order on a reserved Draft records the phone order with Parts Missing](https://tms.shopview.com/cases/10006836), [A reserved Draft gets its vendor later and keeps its number](https://tms.shopview.com/cases/10006822), [A phone order from an earlier day shows both dates](https://tms.shopview.com/cases/10008431), [Phoned in at cannot be saved with a date or time in the future](https://tms.shopview.com/cases/10008432), [Phoned in at starts on the current time of the location, not of the computer](https://tms.shopview.com/cases/10008433), [The Overdue clock of a phone order starts when it is recorded, not at the call](https://tms.shopview.com/cases/10008434)
- **Q147:** [Create Credit has a row for a vendor charge under its own name](https://tms.shopview.com/cases/10008506), [The rest of a vendor discount is credited on its own row](https://tms.shopview.com/cases/10008507), [US QuickBooks: a credit for a vendor charge goes to Other Vendor Charges](https://tms.shopview.com/cases/10008509), [Canada QuickBooks: a credit for a vendor charge goes to Other Vendor Charges](https://tms.shopview.com/cases/10008508), [Accounting Hub: a charge credit posts to Other Vendor Charges, not the job](https://tms.shopview.com/cases/10008510), [Accounting Hub: the rest of a discount posts to Other Vendor Charges](https://tms.shopview.com/cases/10008511), [A mistyped vendor charge is corrected in Edit Vendor Invoice](https://tms.shopview.com/cases/10008513), [A mistyped vendor charge on a paid invoice is corrected with a credit](https://tms.shopview.com/cases/10008512)
- **Q148:** [A vendor credit that cannot be sent shows QB Unexported on Credits](https://tms.shopview.com/cases/10008514), [Retry on a vendor credit sends it and clears QB Unexported](https://tms.shopview.com/cases/10008515), [Retry on a vendor credit that fails again keeps QB Unexported](https://tms.shopview.com/cases/10008516), [QB Unexported report lists vendor credits with Export and Mark as Exported](https://tms.shopview.com/cases/10008517), [Without See Financial Data a failed credit has no Retry or Export](https://tms.shopview.com/cases/10008518), [Without purchasing Create & Edit a failed credit has no Retry or Export](https://tms.shopview.com/cases/10008519), [A credit from a return that cannot be sent also shows QB Unexported](https://tms.shopview.com/cases/10008520), [An additional vendor invoice that cannot be sent has its own badge](https://tms.shopview.com/cases/10008522), [A vendor credit that was not sent can still be applied in ShopView](https://tms.shopview.com/cases/10008521)
- **Q149:** [After Mark as Exported a vendor invoice shows no QB Unexported or Posted](https://tms.shopview.com/cases/10008523), [Editing a vendor invoice marked as exported changes only ShopView](https://tms.shopview.com/cases/10008524), [Continue Receiving on an invoice marked as exported makes no second bill](https://tms.shopview.com/cases/10008525), [Deleting a vendor invoice marked as exported leaves the QuickBooks bill](https://tms.shopview.com/cases/10008526), [A correction of a paid invoice marked as exported is sent on its own](https://tms.shopview.com/cases/10008527), [A payment for an invoice marked as exported waits in QB Unexported](https://tms.shopview.com/cases/10008528), [An invoice sent before Mark as Exported stays Posted and keeps sending](https://tms.shopview.com/cases/10008529)
- **Q150:** [Sell Price is read-only on Receive for a part on a Fixed Line Total line](https://tms.shopview.com/cases/10008469), [Sell Price can be changed on Receive for a part on a Fixed Labor line](https://tms.shopview.com/cases/10008470), [A part added by Quick Receive takes its share of a Fixed Line Total](https://tms.shopview.com/cases/10008471), [Quick Receive with no cost still asks a Sell Price on a Fixed Line Total job](https://tms.shopview.com/cases/10008472)
- **Q151:** [Not A Separate is blocked by a return until Cancel Return](https://tms.shopview.com/cases/10008530), [Not A Separate is blocked by a work order return until Delete Return](https://tms.shopview.com/cases/10008531), [Not A Separate and Delete stay blocked once a credit is recorded](https://tms.shopview.com/cases/10008532), [Not A Separate is blocked by a credit made without a return](https://tms.shopview.com/cases/10008533), [Correct Number clears the hold on an invoice with a return](https://tms.shopview.com/cases/10008534), [With a return and an invoiced job, the return or credit message shows](https://tms.shopview.com/cases/10008535)
- **Q152:** [Waiting On Parts shows a blue parts waiting link or a dash](https://tms.shopview.com/cases/10007023), [Waiting On Parts keeps its name and shows N Parts Waiting or a dash](https://tms.shopview.com/cases/10007605), [With ordering off, a part on no PO counts as 1 Part Waiting](https://tms.shopview.com/cases/10008435), [Parts Waiting lists a part on no PO and with no vendor unticked](https://tms.shopview.com/cases/10008436), [Parts Waiting counts parts on a PO and parts on no PO together](https://tms.shopview.com/cases/10008437), [Tech View counts a part on no PO, as plain text for staff who cannot receive](https://tms.shopview.com/cases/10008438)
- **R51:** [A cancelled duplicate vendor invoice is not in the Vendor Bill Export](https://tms.shopview.com/cases/10008310)
- **R q102:** [Quick Receive without See Financial Data saves the cost missing](https://tms.shopview.com/cases/10006993), [Duplicate invoice buttons are hidden with rights at one location only](https://tms.shopview.com/cases/10007219), [A part added to an emptied phoned PO with complete details is a Draft](https://tms.shopview.com/cases/10008536), [Tax in Quick Receive can be changed to match the vendor invoice](https://tms.shopview.com/cases/10008537), [A paid vendor invoice held for its charges account still reads Paid](https://tms.shopview.com/cases/10008538)
- **Rq44:** [New PO saved as a Draft for a job with a PO goes on that PO](https://tms.shopview.com/cases/10008439), [A phone-ordered PO used for a job that has a PO gives the job two POs](https://tms.shopview.com/cases/10008440), New PO for a job with several POs adds the part to its newest PO (not in TMS: its staging record can't be made)
- **Rq78:** [Switching ordering off later moves approved parts to the Receive tab](https://tms.shopview.com/cases/10007923)
- **Rq94:** [Without the job's ordering right, Add Part on a job's PO offers only Inventory](https://tms.shopview.com/cases/10008441)
- **Rq100:** [Reversing the payment and invoice lets staff delete a part the job doesn't need](https://tms.shopview.com/cases/10008443), [Reopening a closed job lets staff delete a part it doesn't need](https://tms.shopview.com/cases/10008442)
- **Rq101:** [Not A Separate empties a stock Quick Receive PO and it leaves the lists](https://tms.shopview.com/cases/10008309), [Not A Separate empties a job's Quick Receive PO and it leaves the lists](https://tms.shopview.com/cases/10008308), [A PO emptied by Not A Separate is listed again once a part is added](https://tms.shopview.com/cases/10008444), [An emptied phone-order PO stays listed until its details are complete](https://tms.shopview.com/cases/10008445)
- **Rq103:** [Order works on a Complete work order and does not reopen it](https://tms.shopview.com/cases/10008446)
- **gap i:** [Vendor Credit Memo export lists a linked credit](https://tms.shopview.com/cases/10008539), [Vendor Bill Export lists a linked additional vendor invoice](https://tms.shopview.com/cases/10008540)
- **gap ii:** [The first cost typed in Edit Vendor Invoice replaces a typed price](https://tms.shopview.com/cases/10008541)
- **q27:** [A job and part sale receipt is held when another location used the number](https://tms.shopview.com/cases/10008473), [Two locations on one Accounting Hub workspace share vendor invoice numbers](https://tms.shopview.com/cases/10008474), [The same number in another organization is not a duplicate](https://tms.shopview.com/cases/10008475)
- **q36:** [Receiving more than ordered leaves a Fixed Line Total as it was](https://tms.shopview.com/cases/10008462), [Sell Price is read-only on Receive for a part on a Fixed Line Total line](https://tms.shopview.com/cases/10008469), [A part added by Quick Receive takes its share of a Fixed Line Total](https://tms.shopview.com/cases/10008471)
- **q45:** [More of a job's part on a paid vendor invoice adds its cost to the job once](https://tms.shopview.com/cases/10008476)
- **q104:** [On a closed Internal work order only a filled part number is locked](https://tms.shopview.com/cases/10007326), [On a closed Internal work order a filled part number is read-only](https://tms.shopview.com/cases/10007625), [On a closed No Charge job an empty part number can be typed on Tasks](https://tms.shopview.com/cases/10008542), [On a closed No Charge job a number typed in Receive Parts lets it be received](https://tms.shopview.com/cases/10008543), [On a closed No Charge job an empty part number can be typed on PO detail](https://tms.shopview.com/cases/10008544), [On a closed No Charge job an empty number can be typed on Auth To Order](https://tms.shopview.com/cases/10008545)
- **q105:** [On a placed stock PO only the part number and quantity can be edited](https://tms.shopview.com/cases/10008546), [A wrong core charge on a stock PO is fixed by removing and adding the part](https://tms.shopview.com/cases/10008548), [Without See Financial Data, Add Part on a stock PO has no Core field](https://tms.shopview.com/cases/10008547)
- **q106:** [A missing cost entered while stock is below zero becomes the Avg Cost](https://tms.shopview.com/cases/10008549), [A wrong cost corrected while stock is below zero becomes the Avg Cost](https://tms.shopview.com/cases/10008550), [A missing cost entered while stock is exactly 0 becomes the Avg Cost](https://tms.shopview.com/cases/10008551), [A later delivery's cost stays the Avg Cost when an older cost comes in](https://tms.shopview.com/cases/10008552), [A Fixed Sell Price stays when a cost comes in while stock is below zero](https://tms.shopview.com/cases/10008553)
- **q107:** [From PO detail, staff with Create & Edit can set a missing vendor](https://tms.shopview.com/cases/10006951), [From the Purchase Orders list, staff with Create & Edit set a missing vendor](https://tms.shopview.com/cases/10006953), [From Tasks or Work Orders any receiver can change the vendor](https://tms.shopview.com/cases/10008256), [Without Create & Edit, Vendor is read-only when receiving from a work order](https://tms.shopview.com/cases/10008252), [Without Create & Edit, staff can still switch between a PO's vendors](https://tms.shopview.com/cases/10008255), [With Order parts only, Receive is not on Purchase Orders or PO detail](https://tms.shopview.com/cases/10007663), [Staff who only order for jobs can receive but not add a part on the job's PO](https://tms.shopview.com/cases/10007940), [Staff who can't open Vendor Invoices return to the work order after receiving](https://tms.shopview.com/cases/10008112), [Receive Later lets the work order complete with the receipt still due](https://tms.shopview.com/cases/10007590), [The Open API still creates a placed PO](https://tms.shopview.com/cases/10007647), [Part sale staff receive from the part sale, not from Purchase Orders](https://tms.shopview.com/cases/10008554), [Without Create & Edit a stock PO with no lines has no Receive button](https://tms.shopview.com/cases/10008557)
- **q108:** [In Receive Parts a partly received part's description can be changed](https://tms.shopview.com/cases/10008556), [A fully received part's description can still be changed on the work order](https://tms.shopview.com/cases/10008558), [On an invoiced job an empty description cannot be filled in](https://tms.shopview.com/cases/10008559), [The description of a core row cannot be changed in Receive Parts](https://tms.shopview.com/cases/10008560)
- **q109:** [Staff on a phone can receive a part with the Receive Parts window](https://tms.shopview.com/cases/10008561)
- **q110:** [Without Part sales Delete an ordered part has no delete icon on a part sale](https://tms.shopview.com/cases/10008562), [With Part sales Delete, an ordered part can be deleted from a part sale](https://tms.shopview.com/cases/10008563), [Deleting a partly received part of a part sale keeps what was received](https://tms.shopview.com/cases/10008564), [Part sale staff without Delete can still cancel what has not arrived](https://tms.shopview.com/cases/10008565)
- **q111:** [Deleting the last part keeps an invoiced PO but takes it off the list](https://tms.shopview.com/cases/10008235), [Delete PO keeps a PO whose vendor invoice lines are all 0](https://tms.shopview.com/cases/10008034), [A stock PO emptied by a vendor change leaves the lists but can be found](https://tms.shopview.com/cases/10008196), [After a full credit, a stock PO emptied by the right vendor leaves the lists](https://tms.shopview.com/cases/10008566), [A stock PO emptied after a full credit is listed again once a part is added](https://tms.shopview.com/cases/10008567), [A phone-ordered PO emptied after a full credit stays listed](https://tms.shopview.com/cases/10008568), [Deleting a fully credited part from its job takes the empty PO off the lists](https://tms.shopview.com/cases/10008569)
- **q112:** [An extra unpaid carrier invoice is cleared by setting it to $0.00](https://tms.shopview.com/cases/10008570), [Canada QuickBooks: clearing an extra carrier invoice sets its bill to $0.00](https://tms.shopview.com/cases/10008571), [US QuickBooks: clearing an extra carrier invoice sets its bill to $0.00](https://tms.shopview.com/cases/10008572), [Accounting Hub: clearing an extra carrier invoice reverses its entry](https://tms.shopview.com/cases/10008574)
- **q113:** [The vendor invoice page shows QB Unexported with its reason and Retry](https://tms.shopview.com/cases/10008573), [Retry on the vendor invoice page sends the bill and shows Posted](https://tms.shopview.com/cases/10008575), [Without See Financial Data the vendor invoice page has no Retry](https://tms.shopview.com/cases/10008576), [Without purchasing Create & Edit the vendor invoice page has no Retry](https://tms.shopview.com/cases/10008577), [A sent vendor invoice whose update fails shows Posted and QB Unexported](https://tms.shopview.com/cases/10008578)
- **q137 (page question 119):** A, 30 Dec 2026. [The second job's part of a phone order goes on that job's own PO](https://tms.shopview.com/cases/10008869), [The second job's part of a phone order goes on that job's newest PO](https://tms.shopview.com/cases/10008870), [Parts for two jobs saved at once: the top one decides whose PO it is](https://tms.shopview.com/cases/10008871), [With stock added first, a job's part goes on the job's own PO](https://tms.shopview.com/cases/10008872), [A phone order's PO keeps taking parts for the first job](https://tms.shopview.com/cases/10008873), [After Order Details Complete a second job's part is a Draft on its own PO](https://tms.shopview.com/cases/10008874); already covered by 10006819, 10008440, 10008174, 10008674, 10008675, 10008676
- **q138 (page question 120):** A, 30 Dec 2026. [Add Part stays on a phone order after its first part has arrived](https://tms.shopview.com/cases/10008875), [Add Part stays on a phone order after its last open part is cancelled](https://tms.shopview.com/cases/10008876), [Order Details Complete makes a fully received phone order Fulfilled](https://tms.shopview.com/cases/10008877), [On an invoiced job's phone order, Add Part is greyed out](https://tms.shopview.com/cases/10008878); other POs: 10006731, 10008681 to 10008684
