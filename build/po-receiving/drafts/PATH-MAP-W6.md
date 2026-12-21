# W6 path map: Stories 14 and 15 (PO and Receiving)

For each changed flow, every dialog, confirmation, menu and message on it (from PRD v146 and `design-2026-12-21/FLOWS.md` flows 9 and 12),
with the drafts that open, confirm and cancel it. "Owner" marks a dialog that sits on this flow but belongs to another worker's story.

## Flow A: edit a part number (S14-R1) — Tasks Receive tab, Receive Parts, PO detail
| Element | Opens | Confirms / saves | Cancels / leaves |
|---|---|---|---|
| In-place part number field + row "Save" (Tasks, S1-R43) | PR-S14-01, 10, 14, 18, 45 | PR-S14-01, 10, 14, 18, 45 | — (no cancel defined; leaving without Save is S1-R21, W1) |
| Row Save disabled "No changes to save." / failure "Couldn’t save." + Try Again | Owner W1 (S1-R21) | Owner W1 | Owner W1 |
| "Receive Parts" window (part number input, S6-R37) | PR-S14-02, 04, 05, 09, 11, 17, 46 | PR-S14-02, 11, 46 ("Receive Parts (1)") | PR-S14-04, 05, 09, 17 ("Cancel") |
| PO detail part number edit / inventory part picker | PR-S14-03, 12 (held Q2) | PR-S14-03, 12 (held Q2) | — |
| Lock tooltips (6 texts, section 8 order) | PR-S14-04, 05, 06, 08, 09, 13, 16, 17 | — | — |
| Read-only line with no tooltip (S16-R20) | PR-S14-15 | — | — |
| Finance tab reopen of a closed Internal work order | PR-S14-18 | PR-S14-18 | — |

## Flow B: Part Numbers dialog (S14-R2, R3, R6, R8, R9) — Parts → Inventory → blue part number
| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| "Part Numbers" dialog ("Current: …", "Last received", Number/Status, "Set as Current", "Add Number", "Close") | PR-S14-21 to 30, 33, 47 | — | "Close": PR-S14-21, 22, 23, 25, 26, 29, 30, 33 |
| Confirmation "Confirm that these numbers identify the same part before saving the reference." (Cancel / Save Link) | PR-S14-21, 22, 24, 25, 33, 47 | "Save Link": PR-S14-21, 24, 25 (double-click), 33, 47 | "Cancel": PR-S14-22 |
| Message "[number] saved as an alternate number. Both numbers find this part; quantities stay as they are." | PR-S14-21 | — | — |
| Message "[number] is already a number for this part." | PR-S14-23 | — | — |
| Conflict text "This part number already exists." + tooltip "Already used by: [part]." | PR-S14-29, 30 (31 held Q4) | — (nothing saves) | — |
| "Set as Current" (and back) | PR-S14-26, 47 | PR-S14-26 | PR-S14-26 sets the old number back |
| No add/set rights | PR-S14-28 | — | — |
| Save Link failure, empty Add Number, removing an alternate | not defined — Q5 | | |

## Flow C: duplicate part number checks (S14-R11, R12, N3)
| Element | Opens / triggers | Confirms | Cancels |
|---|---|---|---|
| New Inventory Part form, duplicate "[n] already exists at this location." | PR-S14-36, 37, 38 | PR-S14-36, 38 (period variant saves) | PR-S14-37 ("Close the form") |
| Inactive message "… is inactive. Activate it from the Inactive tab." | PR-S14-39 | PR-S14-39 (period variant saves) | — |
| Edit part (rename) | PR-S14-40 | PR-S14-40 | — |
| Settings → Imports → Inventory | PR-S14-41 | PR-S14-41 | — |
| Tasks "Add Part" row, Destination Inventory, "Added [part] to Inventory." | PR-S14-42 | PR-S14-42 | — ("Which line is this part for?" dialog is for work orders: Owner W1, S1-R48) |
| Receive search (both period variants) | PR-S14-43 | — | — |
| Requested tab match | PR-S14-44 (held Q7) | | |

## Flow D: Purchase Orders list (S15-R1, R20, R23, R26, R28, R29)
| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| Row "Receive" → "Purchase Order [number]" window | PR-S15-01, 17, 26, 56; PR-S14-27, 30 | PR-S15-01, 17, 26; PR-S14-27, 30 | PR-S15-56 ("Cancel") |
| Disabled row "Receive" + "Choose a vendor for this PO first." | PR-S15-57 | — | — |
| Row "⋮" (Add Part, History) | PR-S15-33, 56, and every history case | — | — |
| List "⋮" right of "New PO" → "Audit Log" modal | PR-S15-38, 39, 40, 41, 43 | — | closing the modal: not specified beyond "like the work order’s Audit Log" |
| Tick boxes, header checkbox (dash), "Receive Selected" → bulk receive page | PR-S15-44, 45, 46 | PR-S15-44, 46 | PR-S15-45 (untick all); breadcrumb back: PR-S15-44 |
| Disabled "Receive Selected" + "Nothing to receive on the ticked POs." | PR-S15-46 | — | — |
| No tick boxes for view-only | PR-S15-47 | — | — |
| Vendor "+N" tooltip | PR-S15-36 | — | — |

## Flow E: PO and vendor invoice history (S15-R3, R4, R9, R11-R14, R19)
| Element | Opens | Notes |
|---|---|---|
| PO History page ("Purchase Orders › History"; Who, Event, Date, Time; Search) | PR-S15-07 to 18, 33, 35; PR-S14-45 | 50 at a time: PR-S15-35 |
| Vendor invoice History page ("Vendor Invoices › History") | PR-S15-34 | |
| Notice "History before release may be incomplete." | PR-S15-S02 | with a no-notice control |
| "PO history could not be loaded." + Try Again | PR-S15-42, 43 (not testable by hand) | empty-history text undefined: Q13 |
| History of a fully received PO | PR-S15-58 (held Q20) | |

## Flow F: work order / part sale Audit Log (S15-R18)
Work order "⋮" → "Audit Log": PR-S15-10, 21 to 31. Part sale "⋮" → "Audit Log": PR-S15-32. Dialogs reached on the way:
"Undo Placement" dialog with reason and "No order was given to the vendor for these parts." (PR-S15-22; Owner W2, S5-R16), the delete-part
warning (PR-S15-29; Owner W2, S5-R20), "Delete Vendor Invoice" confirmation (PR-S15-27; S13-R57 owner), "Not A Separate Vendor
Invoice" (PR-S15-28; S13-R44 owner), "+ Add Freight", Freight row ⋮ "Edit Freight" (PR-S15-25; S10/S11 owners), "Receive Later" caret
(PR-S15-31).

## Flow G: Delete PO on a PO open on release day (S15-R31; S5-R13 is Owner W2)
| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| PO detail "⋮" (Expand All Rows, Collapse All Rows, Delete PO) | PR-S15-40, S11, S12, S13, S14 | — | — |
| Confirmation "1 unreceived line will be removed. Received lines and their vendor invoices stay." (Cancel / Delete PO) | PR-S15-40, S11, S12, S13, S14 | "Delete PO": PR-S15-40, S11, S12, S13 | "Cancel": PR-S15-S14 |
| Delete failure "The change could not be saved. Your entries are kept." + Try Again; double-click Delete PO | Owner W2 (S5-R10, S5-R13) | | |

## Flow H: breadcrumbs (S15-R27); no page offers a "Back" button
| Crumb | Draft | Crumb clicked back |
|---|---|---|
| Tasks › Purchase Orders › [PO number] | PR-S15-48 | "Tasks" |
| Purchase Orders › [PO number] | PR-S15-49 | "Purchase Orders" |
| Vendor Invoices › Delivery: [number] / Receive Parts › Delivery: [number] | PR-S15-50, 51 (held Q10) | — |
| Vendor Invoices › Vendor Invoice [number] › Create Return / Returns › Create Return | PR-S15-52 | "Vendor Invoices", "Returns" |
| … › Create Credit (both) | PR-S15-53 | — |
| Purchase Orders › Receive vendor parts | PR-S15-44 | "Purchase Orders" |
| Purchase Orders › History / Vendor Invoices › History | PR-S15-33, 34 | "Purchase Orders", "Vendor Invoices" |
| Tasks › Work Order [number] | PR-S15-54 | "Tasks" |
| List pages have none | PR-S15-49, 50, 52 | — |
| Vendor invoice from PO History or global search | undefined: Q19 | |
