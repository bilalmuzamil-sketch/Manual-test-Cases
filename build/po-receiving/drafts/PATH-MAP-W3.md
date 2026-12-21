# Path map — W3 (Stories 6, 7, 8, 12), 21 Dec 2026

Every dialog, confirmation, menu and message on each changed flow (from PRD v146 and FLOWS.md), with the drafts that open, confirm and cancel it.

## Receive Parts (modal; S6-R25) — from work order, part sale, PO detail, Purchase Orders row, Work Orders list, Tasks, Complete wizard
| Dialog / element | Opens | Confirms | Cancels / way back |
|---|---|---|---|
| Receive Parts window | PR-S6-01, -03, -07, -13, -14, PR-S12-03 (and most S6 drafts) | "Receive Parts (N)" PR-S6-04, -28 | Cancel PR-S6-01, PR-S6-38; X PR-S6-03, -07, -11 |
| Purchase Orders row entry | PR-S6-12 (held W3-Q1), PR-S6-37 | PR-S6-37 | PR-S6-12 |
| Assign Vendor choice (Vendor Missing) | PR-S6-02, -34, -35 | PR-S6-02, -34, -35 | not offered without rights PR-S6-33, -36, -37, -38 |
| Vendor choice on a two-vendor PO | PR-S6-20 | PR-S6-20 | — |
| "Change vendor? What you entered for [vendor] will be cleared." | PR-S6-21 | Change Vendor PR-S6-21 | Cancel PR-S6-21; no confirm when nothing entered PR-S6-20, PR-S6-21 |
| "Add to vendor invoice [number]?" (S13-R10) | PR-S6-18 | Add to Vendor Invoice PR-S6-18 | Cancel PR-S6-18 |
| "Vendor invoice already exists" block (S13-R72) | PR-S6-29 | — | correct the number PR-S6-29 |
| "Receive more than is on the order?" | PR-S6-45 | PR-S6-45 | — (no cancel case: the PRD names no cancel button) |
| Cancel on a short line → "Cancel the [N] [part] not yet received?" (S5-R5, Keep on Order / Cancel) | offered PR-S6-10 | W5 (Story 5) | W5 |
| + Add Freight box (Cancel, X, Add Freight) | PR-S6-24, -47, -64, -67 | Add Freight PR-S6-24, -47, -67 | Cancel PR-S6-64 |
| + Record Carrier Invoice box | PR-S6-64 | W6 (Story 10) | X PR-S6-64 |
| + Vendor charge row | PR-S6-47, -52 | PR-S6-47 | delete icon PR-S6-52 |
| Tax box (hover, click to type) | PR-S6-52 | PR-S6-52 | locked PR-S6-54 |
| Closed period message (S13-R32) | PR-S6-06 | — | change date and save PR-S6-06 |
| Toast "The receipt could not be saved. Your entries are kept." + Try Again | PR-S6-60 | Try Again PR-S6-60 | — |
| Refresh (availability changed) | PR-S6-61 | Refresh then save PR-S6-61 | — |
| Mismatch alert (S6-E2) | PR-S6-59 (held W3-Q8) | — | PR-S6-59 |
| "Receipt saved" (+ link) on Tasks | PR-S6-08 | link PR-S6-08 | no link PR-S6-09 |
| Disabled save button tooltips | PR-S6-28, -29 | — | — |
| Way back for a saved receipt | Delete Vendor Invoice (W5, Story 13) | | |

## Bulk receive page (Purchase Orders › Receive vendor parts)
| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| Receive Selected | PR-S6-15, -16, -17, -18, -19, -40 | Receive this PO PR-S6-16, -17, -18, -19 | breadcrumb "Purchase Orders" PR-S6-15 |
| "POs on invoice [number] have different invoice dates. Make them match." | PR-S6-17 | fix the date and save PR-S6-17 | — |
| S13-R10 confirmation | PR-S6-18 | PR-S6-18 | PR-S6-18 |

## Quick Receive (Tasks and Inventory)
| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| Quick Receive window | PR-S6-69 (Tasks and Inventory) | Receive Parts PR-S6-75, -76 | X PR-S6-69 |
| Disabled button + tooltip | PR-S6-70 | — | — |
| + Add Part row (delete icon) | PR-S6-71 | — | delete icon in Tab order PR-S6-71 |
| Destination list | PR-S6-72, -80 | PR-S6-72 | changed back PR-S6-80 |
| "Which line is this part for?" (Cancel / Add Part) | PR-S6-72 | Add Part PR-S6-72 | Cancel PR-S6-72 |
| Failure toast | PR-S6-81 | Try Again PR-S6-81 | — |
| Line cost missing hold → Edit Vendor Invoice | PR-S6-77, -78 | Save Vendor Invoice PR-S6-77, -78 | — |

## Create Return / Create Credit from a vendor invoice (S7)
| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| Create Return button | PR-S7-01, -03, -06, -10, -12, -13 | save PR-S7-06, -10, -12 | leave without saving PR-S7-03 |
| Create Credit button | PR-S7-02, -07, -10, -11 | save PR-S7-07, -10, -11 | — |
| Buttons absent (carrier invoice / no rights) | PR-S7-04, -05 | | |
| Returns › Create Return / Create Credit (as today) | PR-S7-03, -07 | PR-S7-07 | PR-S7-03 |
| Failed return save message (as today) | PR-S7-13 | — | — |

## Receive Later and part-sale invoicing (S8)
| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| Arrow beside Receive → Receive Later | PR-S8-02, -10 | Receive Later PR-S8-02 | not offered PR-S8-04, PR-S8-08 |
| Complete work order stopped while a part waits | PR-S8-01 | — | Receive Later PR-S8-02; setting off PR-S8-05 |
| "The part sale is Approved. Complete it first, then Create Invoice." + Complete | PR-S8-06 | Complete PR-S8-06 | — |
| "Customer invoice created. Parts still on order …" | PR-S8-06 | — | — |
| Failed Receive Later message (as today) | PR-S8-10 | — | — |

## Waiting On Parts (S12)
| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| "N Parts Waiting" link | PR-S12-01, -03 | save returns to Work Orders PR-S12-03 | plain text PR-S12-02 |
| Several POs | PR-S12-05 (held W3-Q11) | | |
