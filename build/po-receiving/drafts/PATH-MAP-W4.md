# Path map — W4 (Stories 9, 10, 11)

Feature squad: PO and Receiving. Every dialog, confirmation and menu on each changed flow (from PRD v146 and design FLOWS.md boards 3, 4, 5,
17, 18) and the drafts that open, confirm and cancel it. "—" = no draft in W4 (owner named).

## Receive Parts — cost (Story 9)
| Dialog / menu / message | Opens | Confirms | Cancels / way back |
|---|---|---|---|
| Cost box with notice (work-order line, §8 S9-R1) | PR-S9-02 (held W4-Q1) | PR-S9-01 (held) | — |
| Cost box with notice (inventory line, §8 S9-R32 and Fixed Sell Price variant) | PR-S9-14, PR-S9-15, PR-S9-18 | PR-S9-14, PR-S9-15, PR-S9-18 | PR-S9-39/40 (fix later) |
| Amber "Cost missing" (S13-R70) | PR-S9-19, PR-S9-59 | PR-S9-19 (save allowed) | PR-S9-20 (cost entered later) |
| Read-only cost on an invoiced or paid work order | PR-S9-27 | PR-S9-27 (receipt at existing cost) | — |
| Today's refusal message (S9-R30) | PR-S9-28 | — | PR-S9-28 ("Cancel", nothing saved) |
| "Add to vendor invoice [number]?" (S13-R10) | PR-S9-53, PR-S10-38 | PR-S9-53, PR-S10-38 ("Add to Vendor Invoice") | Story 13 owner (Cancel) |
| "Vendor invoice already exists" block + disabled "Receive Parts" tooltip (S13-R72) | PR-S9-54 | — | PR-S9-54 ("Cancel") |
| "Change vendor?" (S6-R25) with freight entered | PR-S10-37 | PR-S10-37 ("Change Vendor", freight cleared) | PR-S10-37 ("Cancel", freight kept) |
| Save fails toast with "Try Again" (S6-R11) | PR-S10-36 (not by hand) | PR-S10-36 | — |
| "Receive more than is on the order?" (S6-R9) | Story 6 owner | — | — |
| Closed-period date message (S13-R32) | Story 13 owner | — | — |
| Double-click "Receive Parts (N)" | PR-S9-25, PR-S10-35 | — | — |
| Bulk receive page cost edit and notice | PR-S9-22 | PR-S9-22 | — |

## Edit Vendor Invoice and corrections (Story 9)
| Dialog / menu / message | Opens | Confirms | Cancels / way back |
|---|---|---|---|
| "Edit Vendor Invoice" → "Save Vendor Invoice" (unpaid, open period) | PR-S9-20, PR-S9-39, PR-S9-40, PR-S9-51 | same | — |
| "Edit Vendor Invoice" → "Save Correction" (paid, partly paid, closed period) | PR-S9-37, PR-S9-38, PR-S9-41, PR-S9-42, PR-S9-45 | same | PR-S9-44 (Discard Correction) |
| Vendor Invoices row ⋮ → "Confirm Correction" | PR-S9-43 | PR-S9-43, PR-S9-48 (double-click) | — |
| Vendor Invoices row ⋮ → "Discard Correction" → "Discard this correction? …" | PR-S9-44 | PR-S9-44, PR-S9-49 (double-click) | PR-S9-44 ("Cancel") |
| "The correction could not be confirmed." / "…discarded." with "Try Again" | PR-S9-46, PR-S9-47 (not by hand) | same | — |
| Vendor Invoices row ⋮ → "Continue Receiving" | PR-S9-52, PR-S10-16, PR-S10-07 (held) | same | — |
| Vendor Invoices row ⋮ → "Delete Vendor Invoice" → "Delete vendor invoice [number]? …" | PR-S11-39, PR-S11-40 | PR-S11-39, PR-S11-40 (Needs Freight Review message) | Story 13 owner (Cancel) |

## Add freight box (Story 10)
| Dialog / menu / message | Opens | Confirms | Cancels / way back |
|---|---|---|---|
| "+ Add Freight" → "Add freight" box (amount, Split evenly / Don't split, Charge freight to customers) | PR-S10-01 and every freight draft | PR-S10-01 ("Add Freight"), PR-S10-34 (double-click) | PR-S10-05 (held W4-Q5), PR-S10-06 ("Cancel") |
| Reopened box with the amount | PR-S10-04 | PR-S10-04 | PR-S10-05 (held) |
| "Enter the freight as a number." | PR-S10-06 | — | PR-S10-06 |
| "Don't split" | PR-S10-08, PR-S10-22 | same | — |
| "Charge freight to customers" under Don't split | PR-S10-09 (held W4-Q8) | — | — |
| Disabled "Charge freight to customers" with tooltip (QuickBooks, no items) | PR-S11-35 | — | — |
| Hidden links without See Financial Data | PR-S10-10 | — | — |

## Record Carrier Invoice (Story 10)
| Dialog / menu / message | Opens | Confirms | Cancels / way back |
|---|---|---|---|
| "+ Record Carrier Invoice" box on Receive Parts | PR-S10-24, PR-S10-25, PR-S10-26 | PR-S10-25 ("Save Carrier Invoice") | PR-S10-26 ("Cancel"), PR-S10-39 (held W4-Q6) |
| Vendor Invoices → "Record Carrier Invoice" | PR-S10-27, PR-S10-28, PR-S10-29 | PR-S10-27, PR-S10-32 (double-click), PR-S10-33 | PR-S10-28 ("Cancel") |
| "Vendor invoice [number] from [carrier] is already saved. Correct the number." | PR-S10-30 | — | PR-S10-30 ("Cancel") |
| "The carrier invoice could not be saved. Your entries are kept." with "Try Again" | PR-S10-31 (not by hand) | PR-S10-31 | — |
| Hidden "Record Carrier Invoice" without permission | PR-S10-11 | — | — |
| Parts → Vendors → "New Vendor" (carrier) | PR-S10-29 | PR-S10-29 ("Save & Close") | W8 (Vendors page unchanged) |

## Customer Freight line (Story 11)
| Dialog / menu / message | Opens | Confirms | Cancels / way back |
|---|---|---|---|
| "Freight not added to [job]: it’s invoiced." | PR-S11-06 | — | — |
| Freight row ⋮ → "Edit Freight" (amount, Taxable, Cancel, Save) | PR-S11-10 to PR-S11-13, PR-S11-31, PR-S11-38, PR-S11-44 | PR-S11-10 ("Freight changed to [amount]."), PR-S11-11 ("Freight is now taxable." / "…not taxable."), PR-S11-44 (double-click) | PR-S11-13 ("Cancel", Save with nothing changed) |
| "Enter the freight as an amount greater than $0.00. To remove it, use Delete line." | PR-S11-12 | — | PR-S11-12 ("Cancel") |
| Freight row ⋮ → "Delete line" → "Are you sure you want to delete this line? …" | PR-S11-14 | PR-S11-14 ("Freight line removed."), PR-S11-45 (double) | PR-S11-14 (cancel) |
| No ⋮ (no edit right / invoiced job) | PR-S11-15, PR-S11-16 | — | — |
| Needs Freight Review (deletion message, Audit Log) | PR-S11-39, PR-S11-40 | — | PR-S11-41 (Mark Reviewed, held W4-Q12) |
| Needs Freight Review on Returns › Credits and vendor invoice page | PR-S11-42 (held W4-Q12) | — | — |
| "+ Add Vendor Charge" on Receive Parts | PR-S11-43 | PR-S11-43 | Story 6 owner (delete icon) |
| Customer approval page Price Summary | PR-S11-20 | — | — |
