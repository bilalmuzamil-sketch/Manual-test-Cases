# Code coverage — W7 (Stories 16-19), 21 Dec 2026

Feature squad: PO and Receiving (“Fast, Flexible Purchase Orders and Receiving”), epic SV-13714, PRD Confluence 943128585 v146 (Draft v1.3, 20 Dec 2026).
Drafts: `build/po-receiving/drafts/DRAFTS-W7-2026-12-21.json` (102 drafts; 10 held on PO questions; 12 kept as HOLD because they cannot be done by hand).

## Reading coverage (Rule 119)

| Source | Lines | Read |
|---|---|---|
| `requirements/RQ-part3.md` | 1-126, 2091-4248 (Stories 16-19, every id block), 4248-4390 (§8, 122 rows), 4390-4543 (change log v0.1-v1.3, retired ids), 4544-end (id list, open points 1-75) | 100% |
| `sources/split/PRD-part3-story14-to-end.md` | Stories 16-19 non-requirement lines (preambles, error handling, key decisions); requirement sentences script-checked against RQ | 100% of S16-S19 |
| `requirements/RQ-part1.md`, `RQ-part2.md` | targeted: every cross-referenced id (S1-R1/R2/R15/R32/R36/R39/R43/R44, S2-R14/R16, S3-R7/R15, S5-R1/R5/R13/R14/R16/R20, S6-R1/R4/R7/R10/R11/R13/R15/R19/R25/R26/R29/R37/R42, S8-R4, S9-R13, S10-R1/R3/R16/R17/R18, S13-R1/R4/R6/R10/R16/R23/R28/R33/R35/R41/R44/R53/R57/R59/R63/R64/R65/R66/R70, S14-R1/R6/R7, S15-R11/R12/R13/R19/R27) | each block in full |
| `review/REVIEW-DECISIONS-digest.md` | header + every S16-S19 / QuickBooks / Accounting Hub / permission item | 100% of hits; no conflict with v146 (IT-49 older Delete wording superseded by S16-R19) |
| `v1-baseline/V1-BASELINE.md`; `v1-baseline/INVARIANTS.md` | full; rows INV-10, 14, 40, 51, 73, 76-90 | 100% |
| Design `FLOWS.md`, `work/captions.md`, `DESIGN-VS-PRD.md`, `work/screens.json` | grep of every S16-S19 id and label; boards 4.4, 5.4, 5.5, 13.1, 13.2, 16.11, 16.12, 17.1, 17.11, 17.15, 17.21 viewed | labels and pictures only |
| `APP-ACTIONS-PLAYBOOK.md` | §G roles, §T QuickBooks sandboxes, routes table | targeted |

## Requirement ids (63 in scope; retired ids S16-R3, S16-R15-R18, S16-R21, S16-E1, S17-R8, S17-R9, S18-R8 are not tested)

| Id | Requirement (cut at 140 chars) | Draft keys | Note |
|---|---|---|---|
| S16-R1 | Purchase Orders viewing uses Vendor and order management › View; normal purchase-order actions use Vendor and order management › Create & Ed | PR-S16-01, PR-S16-02, PR-S16-11, PR-S16-12 |  |
| S16-R2 | Removal (except an unplaced part on a work-order PO, under S16-R4), draft discard and Delete PO use the right that removes a PO line today,  | PR-S16-03, PR-S16-04, PR-S16-07, PR-S16-08, PR-S16-09, PR-S16-10 |  |
| S16-R19 | Delete PO (S5-R13) uses the right that removes a PO line today, Vendor and order management › Delete. No role gains or loses this right at r | PR-S16-01, PR-S16-03, PR-S16-04, PR-S16-05, PR-S16-06, PR-S16-30 |  |
| S16-R20 | In Receive Parts, each line needs its destination’s receiving permission, whichever page Receive was opened from: Vendor and order managemen | PR-S16-02, PR-S16-10, PR-S16-11, PR-S16-12, PR-S16-13 |  |
| S16-R4 | Use the existing work-order ordering and undo permissions for the affected lines. Applying the same action in the Tasks workspace requires t | PR-S16-14, PR-S16-15, PR-S16-16 (held) | Order/Undo covered; adding to a placed work-order PO held on W7-Q2. |
| S16-R5 | Staff with receiving permission can record quantities. Only staff with See Financial Data can see costs, selling prices, margins, taxes and  | PR-S16-17, PR-S16-18, PR-S16-20 |  |
| S16-R6 | A user who cannot see/edit money cannot supply financial overrides through the receiving action. | PR-S16-18, PR-S16-19 |  |
| S16-R7 | Without action permission, the action is unavailable and direct navigation/submission cannot perform it. Preserve permitted read-only work i | PR-S16-01, PR-S16-13, PR-S16-22, PR-S16-29 | "Direct submission" (a request sent without the page) is not testable by hand: a manual tester has no tool to send it; direct navigation is PR-S16-22. |
| S16-R8 | Aggregating needs in the Tasks workspace does not silently grant new financial, destructive, location or job access. | PR-S16-15, PR-S16-17, PR-S16-26 |  |
| S16-R9 | Apply existing financial and document permissions to freight allocation, a separate carrier payable and customer sell-price changes. Use the | PR-S16-18, PR-S16-19, PR-S16-21 (held), PR-S17-10, PR-S17-11 | Save and retry parts covered (PR-S16-18/19, PR-S17-10/11). "Release" part held on W7-Q1. |
| S16-R11 | Allow staff to open the Tasks workspace when they have Part Library and Inventory › View or Vendor and order management › View. Supply Chain | PR-S16-01, PR-S16-23, PR-S16-24 (held), PR-S16-25, PR-S16-26 |  |
| S16-R12 | Linking confirmed alternate/superseded part numbers or changing the designated Current part number requires Part Library and Inventory › Cre | PR-S16-27, PR-S16-28 |  |
| S16-R13 | Anyone who can open a PO sees its activity history, as work-order history follows access to the work order. Anyone who can open Vendor Invoi | PR-S16-31, PR-S16-32, PR-S16-33 |  |
| S16-R14 | Use the existing Work orders › Receive later permission for the service work-order exception. A user without it cannot use the exception thr | PR-S16-34, PR-S16-35, PR-S16-36 (held) | Work-order entry covered; Tasks entry held on W7-Q4. |
| S16-N1 | Receive Later does not grant financial access or cost-edit rights. | PR-S16-34 |  |
| S16-N2 | Receiving permission does not grant return, default-setting or customer-invoicing permission. Of the cancelling actions, it grants only Canc | PR-S16-09, PR-S16-10, PR-S16-37 |  |
| S16-E2 | A staff member with Part Library and Inventory › View but no purchasing view can open the workspace for permitted inventory context without  | PR-S16-23, PR-S16-24 (held) | Supply Chain, no money, no receiving covered; which PO details show held on W7-Q3. |
| S16-R10 | “You do not have permission to perform this action.” Keep permitted read-only context, with breadcrumbs back to the page staff came from (S1 | PR-S16-29, PR-S16-30 |  |
| S17-R1 | For an eligible vendor invoice, create one QuickBooks bill. Use the full vendor invoice number if it fits. When the vendor’s invoice number  | PR-S17-01, PR-S17-03, PR-S17-04, PR-S17-05 (held), PR-S17-14, PR-S17-15, PR-S17-17 | Retry-generated reference held on W7-Q5. Credit and additional vendor invoice memo covered. |
| S17-R2 | The QuickBooks bill has the same total, part lines, tax, freight and vendor charge amounts as the ShopView vendor invoice, each on its mappe | PR-S17-01, PR-S17-02, PR-S17-16 |  |
| S17-R3 | Different vendors may use the same vendor invoice number. If authorized staff confirm under S13-R41 that the same vendor issued separate ven | PR-S17-12 |  |
| S17-R4 | If an intended export fails or required setup is missing, retain the saved receipt and show the vendor invoice in QB Unexported. On Vendor I | PR-S17-04, PR-S17-05 (held), PR-S17-06, PR-S17-07, PR-S17-08, PR-S17-10, PR-S17-11, PR-S17-24, PR-S18-10, PR-S18-16 | Includes §8 "Vendor invoice [number] was sent to QuickBooks." and the S13-R64 refusal path (PR-S17-24). "Doesn’t block payment": Status stays Unpaid with no hold and the bill can be paid in QuickBooks (PR-S18-10). |
| S17-R5 | If QuickBooks already created the vendor invoice, retrying its export reuses that ShopView vendor invoice’s own QuickBooks bill ID, includin | PR-S17-08, PR-S17-09, PR-S17-13 (not by hand), PR-S17-23 (not by hand) | Double-click and fix-then-Retry covered by hand; lost reply not by hand (PR-S17-23). |
| S17-R6 | Existing exported legacy vendor invoices remain unchanged on release. Authorized later financial corrections follow S13-R16 and the confirme | PR-S17-18, PR-S17-19 |  |
| S17-R10 | Authorized later actual-cost adjustments follow the confirmed inventory/job-cost outcome. For a client using Accounting Hub with Fiscal Peri | PR-S17-15, PR-S17-20, PR-S18-27, PR-S18-28 |  |
| S17-R11 | Include every PO number linked to the vendor invoice in the note on its single QuickBooks bill, including any work-order, part-sale or inven | PR-S17-16, PR-S17-17 |  |
| S17-N1 | A client intentionally not connected to QuickBooks is not presented as a sync failure. | PR-S17-21 |  |
| S17-N2 | A vendor invoice not sent to QuickBooks, because the client isn’t connected or the vendor invoice is held, does not count as a successful ex | PR-S17-07, PR-S17-22 |  |
| S17-E1 | Napa issues invoice 123 for $300 to Calgary and a separate invoice 123 for $200 to Edmonton. After confirmation under S13-R41 and export of  | PR-S17-12, PR-S17-13 (not by hand) | Two bills covered by hand (PR-S17-12); the lost-reply retry is not by hand (PR-S17-13). |
| S17-R7 | “Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported.” Keep the receipt and unresolved export visible; show | PR-S17-06 |  |
| S18-R1 | Create one Accounting Hub bill per eligible vendor invoice at each location, for the received total (S13-R7), with the original PO reference | PR-S18-01 |  |
| S18-R2 | Mixed stock and job/part-sale lines post to the accounts mapped for stock and for job or part-sale cost, on one vendor invoice. Every freigh | PR-S18-02, PR-S18-13, PR-S18-24, PR-S18-25 |  |
| S18-R3 | Repeating or replaying a previously recorded action does not create another payable, stock movement or vendor invoice. | PR-S17-09, PR-S18-04, PR-S18-30 (not by hand) | Replay part not by hand; double-click Save (PR-S18-04) and double-click Retry (PR-S17-09) cover what a tester can do. |
| S18-R4 | Keep the original vendor invoice and each separately recorded correction distinct and traceably related. Record the correction as S13-R16 de | PR-S17-19, PR-S18-22, PR-S18-24 |  |
| S18-R5 | Receipt and financial follow-up remain recoverable when accounting processing is incomplete. Do not present a missing vendor invoice as succ | PR-S18-05, PR-S18-06, PR-S18-07 (held), PR-S18-08 | Hold, button and return covered; posting once after the account is set held on W7-Q7. |
| S18-R12 | For a QuickBooks client with no freight account mapped, save the receipt and vendor invoice and show the vendor invoice in QB Unexported wit | PR-S17-06, PR-S17-08, PR-S18-09, PR-S18-10 |  |
| S18-R13 | Other Vendor Charges has an account setting beside Freight: in Accounting settings for Accounting Hub clients, and as a row in the Accounts  | PR-S18-11, PR-S18-12, PR-S18-13 |  |
| S18-R14 | For an Accounting Hub client, when a vendor invoice with a vendor charge needs the Other Vendor Charges account and it isn’t set, the receip | PR-S18-14, PR-S18-15 (held) | Hold and button covered; what the button opens and posting held on W7-Q7. |
| S18-R15 | For a QuickBooks client, when a vendor invoice with a vendor charge needs the Other Vendor Charges account and it isn’t mapped, the vendor i | PR-S18-16, PR-S18-17 (held) | Post-mapping Retry covered; pre-mapping Retry held on W7-Q8. |
| S18-R6 | Existing Accounting Hub bills remain unchanged at release, including historical supplier numbers. | PR-S18-26 |  |
| S18-R9 | A supplier credit follows the originating charge’s confirmed stock/job/freight/tax treatment and remains distinct from the original vendor i | PR-S18-22, PR-S18-23 |  |
| S18-R11 | Send each vendor invoice’s hold status to Accounting Hub when a hold is applied or cleared, including on an unposted vendor invoice, so Acco | PR-S18-18, PR-S18-19, PR-S18-20, PR-S18-21 |  |
| S18-R10 | Actual-cost changes update the relevant inventory/job cost/cost of sales and profitability while preserving the issued customer invoice and  | PR-S18-24, PR-S18-27, PR-S18-28 |  |
| S18-N1 | Do not split a vendor invoice merely to route stock and job costs differently. | PR-S18-02 |  |
| S18-N2 | Do not assume QB Unexported is Accounting Hub’s recovery screen or silently convert an accounting-processing problem into another receipt. | PR-S18-29 |  |
| S18-E1 | Onboarding or replay of older accounting records must preserve the same original invoice identity and total without duplicating it. | PR-S18-30 (not by hand) | Not testable by hand: onboarding or replay has no screen (PR-S18-30 kept as HOLD). |
| S18-R7 | “Receipt saved. Accounting completion still needs attention.” Keep the saved receipt and outstanding financial state visible; do not show th | PR-S18-03 (held) | Held on W7-Q6 (which states show the message). |
| S19-R1 | Each readable vendor invoice line identifies its current permitted destination: work order, part sale or Inventory, with the relevant job re | PR-S19-01 (not by hand) | Not testable by hand: Open API only (no screen shows line destinations), and SV-14670 has not defined the fields. Kept as AUTOMATION HOLD drafts for the automation owner. |
| S19-R2 | Retain existing PO references on vendor invoices. This feature does not add a purchase-order endpoint. The Open API’s Purchase Orders endpoi | PR-S19-02 (not by hand), PR-S19-03 (not by hand), PR-S19-04 (not by hand) | Not testable by hand: Open API only (no screen shows line destinations), and SV-14670 has not defined the fields. Kept as AUTOMATION HOLD drafts for the automation owner. |
| S19-R3 | Do not infer all destinations from a vendor invoice-wide type or an order-number letter when one invoice contains mixed destinations. | PR-S19-01 (not by hand) | Not testable by hand: Open API only (no screen shows line destinations), and SV-14670 has not defined the fields. Kept as AUTOMATION HOLD drafts for the automation owner. |
| S19-R4 | When an original source reference is unavailable, deleted or not reliably recorded in historical data, identify it as unavailable rather tha | PR-S19-05 (not by hand) | Not testable by hand: Open API only (no screen shows line destinations), and SV-14670 has not defined the fields. Kept as AUTOMATION HOLD drafts for the automation owner. |
| S19-R5 | After an authorized reassignment or correction, connected systems can read the current permitted destination while the original purchasing a | PR-S19-06 (not by hand) | Not testable by hand: Open API only (no screen shows line destinations), and SV-14670 has not defined the fields. Kept as AUTOMATION HOLD drafts for the automation owner. |
| S19-R6 | Integrators can continue to identify the permitted source of each vendor invoice line with either supported PO-numbering choice. | PR-S19-02 (not by hand) | Not testable by hand: Open API only (no screen shows line destinations), and SV-14670 has not defined the fields. Kept as AUTOMATION HOLD drafts for the automation owner. |
| S19-R8 | If one vendor invoice line is split between permitted destinations, connected systems can read each current destination and its assigned qua | PR-S19-07 (not by hand) | Not testable by hand: Open API only (no screen shows line destinations), and SV-14670 has not defined the fields. Kept as AUTOMATION HOLD drafts for the automation owner. |
| S19-R9 | Return every vendor invoice under review through the vendor invoice API list, detail and updates, with its hold status. A deleted vendor inv | PR-S19-08 (not by hand), PR-S19-10 | API list/detail/updates not by hand (PR-S19-08); ShopView half (held vendor invoice visible, same number and PO after the hold clears) by hand in PR-S19-10. |
| S19-R10 | A vendor invoice covering several POs lists every PO number, and each line keeps its destination under S19-R1. | PR-S19-02 (not by hand) | Not testable by hand: Open API only (no screen shows line destinations), and SV-14670 has not defined the fields. Kept as AUTOMATION HOLD drafts for the automation owner. |
| S19-N1 | An invoice with work-order and Inventory lines returns each line’s own destination, even when the invoice-level type says Work order. | PR-S19-01 (not by hand) | Not testable by hand: Open API only (no screen shows line destinations), and SV-14670 has not defined the fields. Kept as AUTOMATION HOLD drafts for the automation owner. |
| S19-N2 | Apply the connected app’s existing record, financial and location access to vendor invoice list, detail and updates. | PR-S19-09 (not by hand) | Not testable by hand: Open API only (no screen shows line destinations), and SV-14670 has not defined the fields. Kept as AUTOMATION HOLD drafts for the automation owner. |
| S19-E1 | An invoice mixing two work orders and stock cannot be presented as three separate copies merely to supply a single type. | PR-S19-01 (not by hand) | Not testable by hand: Open API only (no screen shows line destinations), and SV-14670 has not defined the fields. Kept as AUTOMATION HOLD drafts for the automation owner. |
| S19-E2 | A part received against work order S2-1042 is reassigned to S2-1057 by an authorized user. Connected systems read S2-1057 as the current per | PR-S19-06 (not by hand) | Not testable by hand: Open API only (no screen shows line destinations), and SV-14670 has not defined the fields. Kept as AUTOMATION HOLD drafts for the automation owner. |
| S19-E3 | One original vendor invoice line contains 10 filters: six assigned to work order S2-1042 and four to Inventory. Connected systems can read s | PR-S19-07 (not by hand) | Not testable by hand: Open API only (no screen shows line destinations), and SV-14670 has not defined the fields. Kept as AUTOMATION HOLD drafts for the automation owner. |
| S19-E4 | Staff save one vendor invoice with a blank line cost, so it holds (S13-R28). The vendor invoice remains visible to permitted staff in ShopVi | PR-S17-22, PR-S19-08 (not by hand), PR-S19-10 | ShopView half by hand (PR-S19-10, PR-S17-22); API half not by hand (PR-S19-08). |
| S19-R7 | “Vendor invoice information could not be loaded.” shows with a Try Again button. Return the existing readable record where available without | PR-S19-11 (held) | Held on W7-Q9 (no screen named). |

## Section 8 rows in scope

| §8 row | Message | Draft keys |
|---|---|---|
| S16-R10 | You do not have permission to perform this action. | PR-S16-29, PR-S16-30 |
| S17-R7 | Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported. | PR-S17-06 |
| S17-R4 | Vendor invoice [number] was sent to QuickBooks. | PR-S17-08, PR-S17-09, PR-S18-10, PR-S18-16 |
| S18-R7 | Receipt saved. Accounting completion still needs attention. | PR-S18-03 (held, W7-Q6) |
| S18-R12 | Freight Account Needed. Set the freight account in Administration › Integrations › QuickBooks, then Retry. | PR-S18-09 |
| S18-R15 | Vendor Charges Account Needed | PR-S18-16; Retry before mapping PR-S18-17 (held, W7-Q8) |
| S19-R7 | Vendor invoice information could not be loaded. | PR-S19-11 (held, W7-Q9) |
| S13-R53 (owned by S13) | Freight account needed | also PR-S18-05, PR-S18-06, PR-S18-08 |
| S13-R53 (owned by S13) | Vendor charges account needed | also PR-S18-14 |
| S13-R64 (owned by S13) | This vendor invoice is paid in QuickBooks. Remove the payment in QuickBooks first, then try again. | also PR-S17-24 |

All 122 §8 rows with their owning story: `CODE-COVERAGE-S8-MESSAGES.md`.

## Other on-screen words in scope (word for word, with trigger)

| Words | Trigger | Draft keys |
|---|---|---|
| QuickBooks reference already used by another vendor invoice | shortened reference collides (S17-R1) | PR-S17-04 |
| QuickBooks reference | vendor invoice number over 21 characters (S17-R1) | PR-S17-03 |
| QB Unexported badge + reason + Retry in the Status cell; Export filter All / Needs Export Review / QB Unexported | S17-R4, S13-R23 | PR-S17-04, PR-S17-07, PR-S17-21, PR-S18-29 |
| Freight Account Needed / Vendor Charges Account Needed (QuickBooks reason) | S18-R12, S18-R15 | PR-S17-06, PR-S18-09, PR-S18-16 |
| Open Accounting Hub settings; Choose Vendor Charges Account | S18-R5, S18-R14, S13-R63 | PR-S18-06, PR-S18-14 |
| “An accountant clears this hold.” (PRD example) | user without the next-step right (S13-R63) | PR-S18-08 |
| Receiving needs Vendor and order management › Create & Edit. | Quick Receive disabled (S6-R42) | PR-S16-13, PR-S16-23 |
| Delete vendor invoice [number]? / Its parts go back to Receive … | S13-R57 | PR-S16-06 |
| Cancel the [N] [part] not yet received? / Keep on Order | S5-R5 | PR-S16-09 |
| Expand All Rows, Collapse All Rows, Delete PO | S5-R13 | PR-S16-01, PR-S16-03, PR-S16-04 |
| History page: Who, Event, Date, Time; breadcrumbs Purchase Orders › History / Vendor Invoices › History | S15-R19, S15-R27 | PR-S16-31, PR-S16-32 |
| Freight Hold (Drafts window) | S3-R15 | PR-S18-05, PR-S18-09 |

## “As today” sentences in scope

| Sentence | Covered by |
|---|---|
| S16-R1 receiving with Work orders › Order parts (Part sales › Create & Edit), as today | PR-S16-11, PR-S16-12; W8 (INV-14) |
| S16-R2 removal / Delete PO use Vendor and order management › Delete, as today | PR-S16-03, PR-S16-04, PR-S16-07, PR-S16-08; W8 (INV-77, PO question) |
| S16-R19 no role gains or loses the right at release | PR-S16-04, PR-S16-05 (role without Delete still has no Delete); W8 (INV-77) |
| S16-R20 destination receiving permissions, as today | PR-S16-11, PR-S16-12; W8 (INV-73) |
| S16-R5 vendor copy shows costs and total, as today | PR-S16-20; W8 (INV-10) |
| S16-E2 receiving inventory needs Create & Edit, money hidden without See Financial Data, as today | PR-S16-23, PR-S16-17, PR-S16-18; W8 (INV-76, INV-51) |
| S16-R14 existing Work orders › Receive later | PR-S16-34, PR-S16-35; W8 (INV-40) |
| S16-R4 existing ordering and undo permissions | PR-S16-14, PR-S16-15; W8 (INV-14) |
| S18-R1 a vendor invoice with no hold posts automatically, as today | PR-S18-01, PR-S17-01; W8 (INV-78) |
| S17-R4 failed export keeps the receipt (today QB Unexported under Reports) | PR-S17-06, PR-S17-07 (INV-79 covered here) |
| S17-R1 duplicate QuickBooks number shows as a failure, receipt kept | PR-S17-04 (INV-82 covered here) |
| S19-R2 Open API keeps creating placed POs; PO fields kept, as today | PR-S19-02, PR-S19-03 (not by hand); W8 (INV-84) |
| Silences with no PRD line: Accounting Hub send failure; bookkeeping off; vendor-missing POs from before release | W8 (INV-80, INV-81, INV-83) |

## Zero-leak checks (Rule 147) for the Story 16-19 flows

| Check | Draft keys |
|---|---|
| 1 save with nothing changed | Covered for these flows where a save exists: Retry with nothing fixed sends nothing (PR-S18-09); role edits are setup. The Receive Parts no-change save belongs to Story 6 (W-owner of S6). |
| 2 a way back | Cancel on Delete PO / Delete Vendor Invoice / line Cancel (PR-S16-03, -06, -09); Undo Placement (PR-S16-14); credit and additional vendor invoice (PR-S17-14, -15, PR-S18-22, -23, -24) |
| 3 new status on every surface | QB Unexported: Vendor Invoices row, Export filter, Status filter, Tasks Drafts “Freight Hold” (PR-S17-07, PR-S18-09); Freight account needed: row, tooltip, page, Drafts (PR-S18-05) |
| 4 unchanged in new states | Status stays Unpaid, not a hold (PR-S17-07, PR-S18-10); customer invoice unchanged (PR-S17-20, PR-S18-27); Avg Cost unchanged (PR-S18-13) |
| 5 PRD decision vs requirement | W7-Q2, W7-Q10 |
| 6 timing | double-click Retry (PR-S17-09); double-click Save (PR-S18-04); permission removed while a screen is open (PR-S16-29, -30) |
| 7 no silent failure | S17-R7 (PR-S17-06), S18-R12 (PR-S18-09), S16-R10 (PR-S16-29/30), S13-R64 (PR-S17-24); S18-R7 held (W7-Q6); S19-R7 held (W7-Q9); INV-80 W8 |
