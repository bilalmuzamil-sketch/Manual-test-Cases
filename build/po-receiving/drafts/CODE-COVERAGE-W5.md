# Code coverage — W5, Story 13 "Keep one vendor invoice across POs" (SV-13726)

Drafts: `DRAFTS-W5-2026-12-21.json` (136 drafts, keys PR-S13-01 … PR-S13-136). PRD v146 (Confluence 943128585, 20 Dec 2026).

## 1. Every requirement id → draft keys

| Id | Draft keys | Note |
|---|---|---|
| S13-R1 | PR-S13-01, PR-S13-07, PR-S13-77, PR-S13-78 |  |
| S13-R2 | PR-S13-01, PR-S13-135 |  |
| S13-R3 | PR-S13-03, PR-S13-04, PR-S13-05 | Open API limit (100 characters through the API) is not testable by hand: no UI. The Receive, bulk and Edit fields are drafted on Receive Parts; the same limit on the bulk page and Edit Vendor Invoice uses the same message and is checked by the Receive case. |
| S13-R51 | PR-S13-06 | Held on W5-Q1 (address not given). |
| S13-R4 | PR-S13-04, PR-S13-07, PR-S13-08, PR-S13-09, PR-S13-10, PR-S13-11, PR-S13-13, PR-S13-14, PR-S13-48, PR-S13-134 |  |
| S13-R72 | PR-S13-15, PR-S13-16, PR-S13-17, PR-S13-18 | Open API rejection is not testable by hand: no UI. Carrier-invoice duplicate stays blocked: owned by W4 (S10-R3). |
| S13-R5 | PR-S13-07, PR-S13-19, PR-S13-25 |  |
| S13-R6 | PR-S13-26, PR-S13-27, PR-S13-28, PR-S13-29, PR-S13-30 |  |
| S13-R37 | PR-S13-32, PR-S13-33, PR-S13-34 |  |
| S13-R39 | PR-S13-35, PR-S13-38, PR-S13-40, PR-S13-41 |  |
| S13-R45 | PR-S13-36, PR-S13-38, PR-S13-39 |  |
| S13-R40 | PR-S13-32, PR-S13-35, PR-S13-36, PR-S13-37 |  |
| S13-R7 | PR-S13-01, PR-S13-02 |  |
| S13-R8 | PR-S13-01, PR-S13-135 |  |
| S13-R9 | PR-S13-80 |  |
| S13-R12 | PR-S13-79 |  |
| S13-R14 | PR-S13-04, PR-S13-75, PR-S13-76 |  |
| S13-R15 | PR-S13-01, PR-S13-02, PR-S13-69, PR-S13-70, PR-S13-71, PR-S13-72, PR-S13-73, PR-S13-135 |  |
| S13-R16 | PR-S13-39, PR-S13-81, PR-S13-82, PR-S13-83, PR-S13-84, PR-S13-85, PR-S13-86, PR-S13-87, PR-S13-88, PR-S13-89, PR-S13-90, PR-S13-91, PR-S13-92, PR-S13-93, PR-S13-94, PR-S13-95, PR-S13-96, PR-S13-97, PR-S13-98, PR-S13-99, PR-S13-102, PR-S13-103, PR-S13-104, PR-S13-110, PR-S13-136 |  |
| S13-R61 | PR-S13-18, PR-S13-36, PR-S13-81, PR-S13-88, PR-S13-89, PR-S13-101 | Accounting Hub reversing and reposting entries are checked only through what Accounting Hub shows; the internal journal is not testable by hand. |
| S13-R64 | PR-S13-113, PR-S13-114, PR-S13-115, PR-S13-122 | "QuickBooks couldn't be reached" is kept as a no-manual case: a tester cannot make QuickBooks unreachable for ShopView alone. |
| S13-R60 | PR-S13-100 |  |
| S13-R17 | PR-S13-01, PR-S13-02, PR-S13-77 |  |
| S13-R18 | PR-S13-32, PR-S13-44, PR-S13-45 |  |
| S13-R41 | PR-S13-45, PR-S13-46 |  |
| S13-R42 | PR-S13-32, PR-S13-40, PR-S13-46 |  |
| S13-R47 | PR-S13-32, PR-S13-40 |  |
| S13-R48 | PR-S13-41, PR-S13-42, PR-S13-43 |  |
| S13-R23 | PR-S13-35, PR-S13-44, PR-S13-54, PR-S13-62 |  |
| S13-R53 | PR-S13-35, PR-S13-44, PR-S13-54, PR-S13-57, PR-S13-62, PR-S13-63, PR-S13-108, PR-S13-110 |  |
| S13-R55 | PR-S13-64 |  |
| S13-R58 | PR-S13-65 | N/A with no receiver recorded: not testable by hand, every receipt made in the UI records its receiver (unchanged behaviour). |
| S13-R56 | PR-S13-19, PR-S13-20, PR-S13-21, PR-S13-66, PR-S13-67, PR-S13-108, PR-S13-109 |  |
| S13-R62 | PR-S13-63, PR-S13-68, PR-S13-84 |  |
| S13-R67 | PR-S13-101, PR-S13-105, PR-S13-106, PR-S13-107 |  |
| S13-R63 | PR-S13-41, PR-S13-43, PR-S13-44, PR-S13-46, PR-S13-47, PR-S13-57 |  |
| S13-R68 | PR-S13-09, PR-S13-27, PR-S13-31 |  |
| S13-R57 | PR-S13-22, PR-S13-53, PR-S13-73, PR-S13-116, PR-S13-117, PR-S13-118, PR-S13-119, PR-S13-120, PR-S13-121, PR-S13-122, PR-S13-123, PR-S13-126, PR-S13-131, PR-S13-132, PR-S13-133 | "The vendor invoice API stops returning it" is not testable by hand (API, S19-R9 owned by W7). |
| S13-R71 | PR-S13-125 |  |
| S13-R69 | PR-S13-126, PR-S13-127 |  |
| S13-R59 | PR-S13-123, PR-S13-124 |  |
| S13-R65 | PR-S13-128, PR-S13-129 |  |
| S13-R66 | PR-S13-130 | Held on W5-Q7 (needs Internal Work Orders, SV-11665). |
| S13-R28 | PR-S13-54, PR-S13-56, PR-S13-57, PR-S13-58 | Open API saving with a blank cost is not testable by hand: no UI. Unconfirmed $0.00 held on W5-Q6. |
| S13-R70 | PR-S13-54, PR-S13-55, PR-S13-56 |  |
| S13-R31 | PR-S13-59, PR-S13-60, PR-S13-63 |  |
| S13-R54 | PR-S13-62, PR-S13-74 |  |
| S13-R52 | PR-S13-108, PR-S13-109 |  |
| S13-R32 | PR-S13-111 |  |
| S13-R33 | PR-S13-112 |  |
| S13-R34 | PR-S13-93 |  |
| S13-R35 | PR-S13-60, PR-S13-61 | Done in the Accounting Hub screens, which a tester with access can open. |
| S13-N1 | PR-S13-24, PR-S13-25 |  |
| S13-N2 | PR-S13-20 |  |
| S13-N3 | PR-S13-19, PR-S13-20, PR-S13-21, PR-S13-22 |  |
| S13-N5 | PR-S13-19 |  |
| S13-N4 | PR-S13-53, PR-S13-131 |  |
| S13-E2 | PR-S13-20 |  |
| S13-E4 | PR-S13-32 |  |
| S13-R10 | PR-S13-07, PR-S13-08, PR-S13-09, PR-S13-11, PR-S13-12, PR-S13-13, PR-S13-14, PR-S13-15, PR-S13-16, PR-S13-17, PR-S13-24, PR-S13-134 | "Open existing invoice" hidden for a user who cannot open the invoice: every user who can receive at the location can open its vendor invoices, so only the shown link is drafted. |
| S13-R11 | PR-S13-23, PR-S13-24 |  |
| S13-R19 | PR-S13-32, PR-S13-44, PR-S13-45, PR-S13-47, PR-S13-48, PR-S13-49, PR-S13-50, PR-S13-53 |  |
| S13-R44 | PR-S13-51, PR-S13-52 |  |
| S13-R49 | PR-S13-51, PR-S13-52 |  |
| S13-R50 | PR-S13-51, PR-S13-52, PR-S13-117 |  |

All 65 ids have at least one draft. Parts not testable by hand are named in the Note column; no id is wholly untestable by hand.

## 2. §8 User Feedback rows owned by Story 13 → draft keys

Row numbers are those of `CODE-COVERAGE-S8-MESSAGES.md` (RQ-part3.md lines 4248-4390).

| Row | Requirement | Message (short) | Draft keys |
|---|---|---|---|
| 36 | S13-R16 | This vendor invoice is paid or in a closed period. … | PR-S13-84, PR-S13-93 |
| 37 | S13-R16 | The correction could not be saved. Your entries are kept. | PR-S13-103 |
| 38 | S13-R16 | Correction [number] saved. | PR-S13-39, PR-S13-84, PR-S13-85, PR-S13-86, PR-S13-99, PR-S13-102, PR-S13-103 |
| 39 | S13-R16 | Vendor Invoice [invoice number] saved. | PR-S13-23, PR-S13-36, PR-S13-57, PR-S13-81, PR-S13-87, PR-S13-90, PR-S13-101 |
| 40 | S13-R16 | Enter the tax. | PR-S13-96 |
| 41 | S13-R57 | Delete vendor invoice [number]? … | PR-S13-116 |
| 42 | S13-R57 | Vendor Invoice [number] deleted. | PR-S13-73, PR-S13-117, PR-S13-122, PR-S13-132 |
| 43 | S13-R57 | The vendor invoice could not be deleted. | PR-S13-132 |
| 44 | S13-R57 | This vendor invoice is posted. It is deleted in QuickBooks or reversed in Accounting Hub. | PR-S13-122 |
| 45 | S13-R57 | Vendor Invoice [number] deleted. Needs Freight Review: … | PR-S13-123 |
| 46 | S13-R64 | This vendor invoice is paid in QuickBooks. … | PR-S13-113 |
| 47 | S13-R64 | This vendor invoice is in a period closed in QuickBooks. … | PR-S13-114 |
| 48 | S13-R64 | QuickBooks couldn't be reached. Nothing was changed. | PR-S13-115 |
| 54 | S13-R16 | Change a quantity, a unit cost, … first. | PR-S13-83 |
| 55 | S13-R16 | Enter the tax as a number. | PR-S13-96 |
| 56 | S13-R16 | Enter the quantity and cost as numbers. | PR-S13-97 |
| 57 | S13-R16 | Tax can't be below $0.00. | PR-S13-96 |
| 58 | S13-R53 | Closed period correction waiting for confirmation | PR-S13-108 |
| 96 | S13-R10 | Add to vendor invoice [number]? … | PR-S13-07 |
| 97 | S13-R10 | Vendor invoice already exists · … can't take more parts. Correct the number. | PR-S13-15, PR-S13-16 |
| 98 | S13-R10 | Disabled Receive Parts tooltip | PR-S13-15 |
| 99 | S13-R10 | Bulk page: … can't take more parts. Correct the number. | PR-S13-17 |
| 100 | S13-R11 | This invoice changed. Refresh to see the latest details. … | PR-S13-23 |
| 101 | S13-R19 | This vendor invoice number is already used at another location. | PR-S13-32, PR-S13-44 |
| 102 | S13-R19 | Invoice number [number] is already recorded for [vendor]. … | PR-S13-48 |
| 103 | S13-R41 | Confirmed separate documents for invoice [number]. … | PR-S13-45 |
| 104 | S13-R63 | Confirm Separate Documents · Correct Number | PR-S13-44, PR-S13-45, PR-S13-47 |
| 105 | S13-N4 | Some parts on this receipt are invoiced or used. … | PR-S13-53 |
| 106 | S13-R39 | $[recorded] of $[printed total] already recorded | PR-S13-35 |
| 107 | S13-R53 | Over the printed total | PR-S13-35, PR-S13-36, PR-S13-38, PR-S13-39, PR-S13-40, PR-S13-41 |
| 108 | S13-R53 | Duplicate invoice number waiting for confirmation | PR-S13-32, PR-S13-44, PR-S13-45, PR-S13-47 |
| 109 | S13-R53 | Line cost missing | PR-S13-54 |
| 110 | S13-R70 | Cost missing | PR-S13-54, PR-S13-56 |
| 111 | S13-R53 | Freight account needed | W7 PR-S18-05, PR-S18-06 (trigger is S18-R5, owned by W7) |
| 112 | S13-R53 | Vendor charges account needed | W7 PR-S18-10, PR-S18-11 (trigger is S18-R14, owned by W7) |
| 118 | S13-R32 | This can't be saved because [month year] is closed in Accounting. … | PR-S13-111 |
| 119 | S13-R3 | Vendor invoice number can be at most 100 characters. | PR-S13-03 |
| 120 | S13-R67 | Saving sends the updated vendor invoice to QuickBooks. | PR-S13-101 |
| 121 | S13-R67 | Saving creates vendor credit [number] and sends it to QuickBooks. | PR-S13-105 |
| 122 | S13-R67 | Saving creates additional vendor invoice [number] and sends it to QuickBooks. | PR-S13-105 |

Related rows owned by other workers, used on Story 13 screens: S9-R13 Discard Correction dialog and its failure messages (W4; the row ⋮ entries are in PR-S13-108), S6-R25 different invoice dates on the bulk page (W3), S10-R3 carrier duplicate (W4), S6-R19 total hint and S6-R11 receipt save failure (W3).

## 3. "As today" sentences in Story 13 → draft key or W8

| Sentence (PRD id) | Draft / owner |
|---|---|
| Receive, New PO and Quick Receive offer only open jobs, as today (S13-R9) | PR-S13-80; W8 INV-55 |
| A line's core can't be changed after receipt, as today (S13-R16) | PR-S13-136 |
| Non-money changes save in place with the due date following the invoice date, as today (S13-R16) | PR-S13-90; W8 INV-59 |
| A same-total correction updates in place as an unpaid edit does today (S13-R16) | PR-S13-87 |
| Header fields stay disabled with today's reasons as tooltips (S13-R16) | PR-S13-92, PR-S13-93, PR-S13-91 |
| Unpaid invoice and its credit settled with a $0.00 vendor payment, as today (S13-R16) | PR-S13-110 |
| A linked credit stays open until applied to a vendor payment, as today (S13-R16) | PR-S13-85, PR-S13-99 |
| Unpaid vendor invoice edited in place as an unpaid edit works today (S13-R61) | PR-S13-81, PR-S13-101 |
| Each share works out tax on its own parts, as a vendor invoice does today (S13-R37) | PR-S13-33 |
| Received By shows N/A with no receiver, as today (S13-R58) | not testable by hand (see §1); unchanged behaviour |
| Delete Vendor Invoice not shown without the right, as with Delete PO (S13-R57) | PR-S13-119 |
| Total Qty can go below zero, as today (S13-R57, S13-N4) | PR-S13-131 (held W5-Q5) |
| The Vendor Bill Export lists held vendor invoices, as today (S13-R31) | PR-S13-59 |
| Vendor Bill Export needs Reports access (S13-R15, today ROLE_REPORT_VIEW) | PR-S13-72 |
| Alert uses the shop's connected accounting system, as today (S13-R67) | PR-S13-105, PR-S13-107 |
| Two separate vendor invoices keep their own receipts (S13-N1) | PR-S13-24 |
| Pre-release vendor invoices are never merged (S9-R25 used by S13-R4) | PR-S13-134 (staging); W8 INV-49 |
| Avg Cost after an edit, correction or delete (silent in PRD) | W8 INV-48 (PO question owned by W8); drafted values follow S13-R50 in PR-S13-117 |

## 4. Review decisions OQ-9 (three cases asked for SV-13714)

- One vendor invoice across two POs → one QuickBooks bill with the original number and full total: PR-S13-77; both PO numbers on the bill: PR-S13-78 (held W5-Q4).
- Two vendor invoices on one PO: PR-S13-76.
- The same invoice number from two different vendors: PR-S13-04.

## 5. Rule 147 checks

1. Save with nothing changed: PR-S13-83.
2. A way back: Cancel on Add PR-S13-08; Cancel on Edit PR-S13-82; Correct Number Cancel PR-S13-49; Correct Printed Total Cancel PR-S13-42; delete Cancel PR-S13-116; trash icon on a charge PR-S13-29; delete and full credit as reversals PR-S13-117, PR-S13-99.
3. Every surface: Posted on list and PO PR-S13-68; held status in list, page, tooltip, filters, reports, payment runs (PR-S13-62, PR-S13-59, PR-S13-61).
4. Unchanged in new states: first location keeps status PR-S13-35; original Paid stays Paid PR-S13-84; invoiced job keeps cost and price PR-S13-102, PR-S13-123.
5. PRD decisions that conflict: W5-Q2, W5-Q3, W5-Q9.
6. Timing: double-click Add PR-S13-25, Save Correction PR-S13-104, Delete PR-S13-133; two sessions PR-S13-24, PR-S13-23.
7. No silent failure: correction failure PR-S13-103, delete failure PR-S13-132, QuickBooks blocks PR-S13-113, PR-S13-114, PR-S13-115.
