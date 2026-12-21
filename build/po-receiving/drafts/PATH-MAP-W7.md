# Path map — W7 (Stories 16-19), 21 Dec 2026

Feature squad: PO and Receiving. Every dialog, confirmation and menu on the flows Stories 16-19 change, from PRD v146 and the design's FLOWS.md, with the W7 drafts that open, confirm and cancel each one. "Owner" names the story that defines the dialog when it is not a W7 story.

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| PO detail ⋮ | Menu: Expand All Rows, Collapse All Rows, Delete PO (Delete PO only with Vendor and order management › Delete) | PR-S16-01, PR-S16-03, PR-S16-04 | — | — | S5-R13 / S16-R19 |
| Delete PO | Confirmation: unreceived lines removed, received lines and vendor invoices stay; Cancel / Delete PO | PR-S16-03 | PR-S16-03 | PR-S16-03 | S5-R13 |
| Vendor Invoices row ⋮ | Menu: History, Delete Vendor Invoice (only with Delete, open period, not carrier) | PR-S16-05, PR-S16-06, PR-S16-30, PR-S17-24, PR-S18-21 | — | — | S13-R57 / S15-R19 |
| Delete Vendor Invoice | "Delete vendor invoice [number]?" … Cancel / Delete Vendor Invoice | PR-S16-06, PR-S16-30, PR-S17-24, PR-S18-18, PR-S18-20 | PR-S16-30 (refused), PR-S17-24 (refused by QuickBooks), PR-S18-18, PR-S18-20 | PR-S16-06 | S13-R57 |
| QuickBooks check before delete | "This vendor invoice is paid in QuickBooks. Remove the payment in QuickBooks first, then try again." | PR-S17-24 | — | — | S13-R64 |
| Line Cancel (Tasks Receive tab / PO detail) | "Cancel the [N] [part] not yet received?" Keep on Order / Cancel | PR-S16-09 | PR-S16-09 | PR-S16-09 | S5-R5 |
| PO line removal | Remove Item (with Vendor and order management › Delete) | PR-S16-08 | PR-S16-08 | — | S16-R2 |
| Undo Placement | Undo Placement dialog: lists parts by PO and vendor order, reason, "No order was given to the vendor for these parts." | PR-S16-14 | PR-S16-14 | (not covered by W7; S5 owner) | S5-R16 |
| Tasks Group By | Group By choices (Work Order / Vendor) | PR-S16-11, PR-S16-12, PR-S16-17, PR-S17-16, PR-S18-02 | — | — | S1-R45 |
| Tasks Drafts | Drafts window: PO, missing (… Freight Hold …), Open PO, Close | PR-S18-05, PR-S18-09 | — | — | S3-R15 |
| Quick Receive | Disabled with tooltip "Receiving needs Vendor and order management › Create & Edit." | PR-S16-13, PR-S16-23 | — | — | S6-R42 |
| Receive Parts | Receive screen (modal; "Purchase Order [number]" from a PO, "Receive Parts" elsewhere), Save, Cancel/X | PR-S16-02, -11, -12, -18, -19, -29, PR-S17-01..-06, -12, -16, -17, -21, -22, PR-S18-01, -02, -04, -05, -13, -14, -16, PR-S19-10 | same drafts (Save) | (Cancel/X: Story 6 owner) | S6-R25 |
| Receive Parts: + Add Freight | Freight box: Vendor Freight Amount, Split evenly / Don't split, Charge freight to customers; Cancel / Add Freight | PR-S17-06, PR-S18-02, PR-S18-05 | same | (Story 10 owner) | S10-R1 |
| Receive Parts: + Vendor charge | Vendor charge row with name and amount, trash icon | PR-S18-02, -13, -14, -16 | — | (trash: Story 13 owner) | S13-R6 |
| Receive Parts: + Record Carrier Invoice | Carrier box (hidden without See Financial Data + Create & Edit) | PR-S16-18, PR-S16-19 (not shown) | — | — | S10-R3/R17 |
| Permission denied | "You do not have permission to perform this action." with breadcrumbs back | PR-S16-29, PR-S16-30 | — | — | S16-R10 |
| Vendor Invoices Export filter | All / Needs Export Review / QB Unexported (QuickBooks clients only) | PR-S17-04, -07, -10, -11, -21, -24, PR-S18-29 | — | — | S13-R23 |
| Vendor Invoices Status filter | All / Pending/Held / Unpaid / Partial / Paid | PR-S17-07 | — | — | S13-R23 |
| QB Unexported Retry | Status cell badge, reason, Retry → "Vendor invoice [number] was sent to QuickBooks." or "Freight Account Needed. Set the freight account in Administration › Integrations › QuickBooks, then Retry." | PR-S17-08, -09, PR-S18-09, -10, -16; held PR-S17-05, PR-S18-17 | same | — | S17-R4 / S18-R12 / S18-R15 |
| Held vendor invoice next steps | Open Accounting Hub settings (→ Accounting settings, breadcrumbs back), Choose Vendor Charges Account, "An accountant clears this hold." | PR-S18-06, PR-S18-08, PR-S18-14; held PR-S18-07, PR-S18-15 | PR-S18-06 (returns) | — | S13-R63 / S18-R5 / S18-R14 |
| Duplicate number hold | Confirm Separate Documents; Not A Separate Vendor Invoice | PR-S17-12, PR-S18-19 | PR-S17-12, PR-S18-19 | (Correct Number: Story 13 owner) | S13-R41 / S13-R44 |
| Edit Vendor Invoice | Blue alert ("Saving sends the updated vendor invoice to QuickBooks." / "Saving creates additional vendor invoice [number] …"), Save | PR-S16-22, PR-S17-15, -20, -22, PR-S18-24, -27, -28, PR-S19-10 | same | (Story 13 owner) | S13-R16 / S13-R67 |
| Closed-period correction | Confirm Correction / Discard Correction | PR-S18-24, PR-S18-28 | PR-S18-24, PR-S18-28 | (Discard Correction: Story 9/13 owner) | S9-R13 |
| Create Credit | Create Credit page (breadcrumbs Vendor Invoices › Vendor Invoice [number] › Create Credit) | PR-S17-14, PR-S17-19, PR-S18-22, PR-S18-23 | same | — | S13-R16 / S15-R27 |
| History | History page: Who, Event, Date, Time, Search; breadcrumbs Purchase Orders › History / Vendor Invoices › History | PR-S16-31, -32, -33 | — | — | S15-R19 |
| Work order Receive | Receive button with arrow → Receive Later (Work orders › Receive later only) | PR-S16-34, PR-S16-35; Tasks held PR-S16-36 | PR-S16-34 | — | S16-R14 / S8-R4 |
| Vendor copy | Download / Send Email / Print | PR-S16-20 | — | — | S3-R7 |
| Settings → Roles & Permissions | Edit Role (pencil), Save | PR-S16-29, PR-S16-30 | same | — | today's screen |
| Administration › Integrations › QuickBooks | Accounts section: Freight account, Other Vendor Charges (after Freight) | PR-S18-10, PR-S18-12, PR-S18-16 | same (save mapping) | — | S18-R13 |
| Accounting settings (Accounting Hub) | Freight account and Other Vendor Charges settings | PR-S18-06, PR-S18-11 | — | — | S18-R13 |
