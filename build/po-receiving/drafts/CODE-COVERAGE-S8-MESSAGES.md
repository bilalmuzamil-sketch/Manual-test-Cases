# Section 8 (User Feedback) rows — owning story for each row (W7, 21 Dec 2026)

Source: `build/po-receiving/requirements/RQ-part3.md` lines 4248-4390 (PRD v146 §8, copied verbatim there). Read 100%: all 122 rows (20 for Stories 14-19, 102 for Stories 1-13).
The owning story is the story of the row's requirement id. After merging, the coordinator checks each row against that story's drafts.
Rows owned by Stories 16-19 show W7's draft keys. Rows owned by Story 13 that Stories 17-18 trigger show W7's extra keys as “also”; their owner still covers them.

| # | Section | Requirement | Owning story | Message (verbatim, cut at 160 chars) | W7 keys |
|---|---|---|---|---|---|
| 1 | 3a (Stories 14-19) | S18-R15 | S18 Keep Accounting Hub bills and credits aligned | Vendor Charges Account Needed | PR-S18-16; PR-S18-17 (held, W7-Q8) |
| 2 | 3a (Stories 14-19) | S14-R1 | S14 Keep confirmed alternate part numbers searchable | The part number can’t be edited once any of it is received. |  |
| 3 | 3a (Stories 14-19) | S14-R1 | S14 Keep confirmed alternate part numbers searchable | The part number can’t be edited on a cancelled line. |  |
| 4 | 3a (Stories 14-19) | S14-R1 | S14 Keep confirmed alternate part numbers searchable | Change an inventory line’s part on PO detail. |  |
| 5 | 3a (Stories 14-19) | S14-R1 | S14 Keep confirmed alternate part numbers searchable | The part number can’t be edited once the work order is invoiced or paid. |  |
| 6 | 3a (Stories 14-19) | S14-R1 | S14 Keep confirmed alternate part numbers searchable | The part number can’t be edited once the work order is closed. |  |
| 7 | 3a (Stories 14-19) | S14-R1 | S14 Keep confirmed alternate part numbers searchable | The description can’t be edited once the work order is invoiced or paid. |  |
| 8 | 3a (Stories 14-19) | S14-R6 | S14 Keep confirmed alternate part numbers searchable | Confirm that these numbers identify the same part before saving the reference. |  |
| 9 | 3a (Stories 14-19) | S14-R6 | S14 Keep confirmed alternate part numbers searchable | \[number\] is already a number for this part. |  |
| 10 | 3a (Stories 14-19) | S14-R6 | S14 Keep confirmed alternate part numbers searchable | \[number\] saved as an alternate number. Both numbers find this part; quantities stay as they are. |  |
| 11 | 3a (Stories 14-19) | S14-R9 | S14 Keep confirmed alternate part numbers searchable | This part number already exists. |  |
| 12 | 3a (Stories 14-19) | S15-R4 | S15 Find POs and trace purchasing history | History before release may be incomplete. |  |
| 13 | 3a (Stories 14-19) | S15-R9 | S15 Find POs and trace purchasing history | PO history could not be loaded. |  |
| 14 | 3a (Stories 14-19) | S15-R26 | S15 Find POs and trace purchasing history | Nothing to receive on the ticked POs. |  |
| 15 | 3a (Stories 14-19) | S16-R10 | S16 Preserve page permissions and financial visibility | You do not have permission to perform this action. | PR-S16-29, PR-S16-30 |
| 16 | 3a (Stories 14-19) | S17-R7 | S17 Keep QuickBooks bills complete and recoverable | Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported. | PR-S17-06 |
| 17 | 3a (Stories 14-19) | S17-R4 | S17 Keep QuickBooks bills complete and recoverable | Vendor invoice \[number\] was sent to QuickBooks. | PR-S17-08, PR-S17-09, PR-S18-10, PR-S18-16 |
| 18 | 3a (Stories 14-19) | S18-R7 | S18 Keep Accounting Hub bills and credits aligned | Receipt saved. Accounting completion still needs attention. | PR-S18-03 (held, W7-Q6) |
| 19 | 3a (Stories 14-19) | S18-R12 | S18 Keep Accounting Hub bills and credits aligned | Freight Account Needed. Set the freight account in Administration › Integrations › QuickBooks, then Retry. | PR-S18-09 |
| 20 | 3a (Stories 14-19) | S19-R7 | S19 Expose truthful vendor invoice line destinations | Vendor invoice information could not be loaded. | PR-S19-11 (held, W7-Q9) |
| 21 | 3b (Stories 1-13) | S1-R8 | S1 Gather and follow parts needs | Parts could not be loaded. |  |
| 22 | 3b (Stories 1-13) | S1-N2 | S1 Gather and follow parts needs | No parts match your search. |  |
| 23 | 3b (Stories 1-13) | S1-R21 | S1 Gather and follow parts needs | Couldn’t save. |  |
| 24 | 3b (Stories 1-13) | S1-R21 | S1 Gather and follow parts needs | Still needed: \[fields\]. |  |
| 25 | 3b (Stories 1-13) | S1-R21 | S1 Gather and follow parts needs | Still needed on \[N\] parts: \[fields\]. |  |
| 26 | 3b (Stories 1-13) | S1-R21 | S1 Gather and follow parts needs | No changes to save. |  |
| 27 | 3b (Stories 1-13) | S2-R31 | S2 Order work-order parts and inventory | Use the bar above for the ticked parts. |  |
| 28 | 3b (Stories 1-13) | S1-R25 | S1 Gather and follow parts needs | Choose a vendor for every ticked part first. |  |
| 29 | 3b (Stories 1-13) | S1-R48 | S1 Gather and follow parts needs | \[part number\] already exists at this location. |  |
| 30 | 3b (Stories 1-13) | S1-R48 | S1 Gather and follow parts needs | Enter a part number for the Inventory part. |  |
| 31 | 3b (Stories 1-13) | S1-R48 | S1 Gather and follow parts needs | Added \[part\] to Inventory. |  |
| 32 | 3b (Stories 1-13) | S1-R48 | S1 Gather and follow parts needs | Which line is this part for? |  |
| 33 | 3b (Stories 1-13) | S2-R20 | S2 Order work-order parts and inventory | Choose a vendor for every ticked part first. |  |
| 34 | 3b (Stories 1-13) | S2-R20 | S2 Order work-order parts and inventory | No inventory parts need ordering. Parts show here when on hand plus on order is at or below Min and an order quantity of at least 1 is suggested. |  |
| 35 | 3b (Stories 1-13) | S6-R15 | S6 Receive actual quantities in one flow | Choose a vendor for this PO first. |  |
| 36 | 3b (Stories 1-13) | S13-R16 | S13 Keep one vendor invoice across POs | This vendor invoice is paid or in a closed period. A change to its total is saved as a linked credit or additional vendor invoice; the original vendor invoice s |  |
| 37 | 3b (Stories 1-13) | S13-R16 | S13 Keep one vendor invoice across POs | The correction could not be saved. Your entries are kept. |  |
| 38 | 3b (Stories 1-13) | S13-R16 | S13 Keep one vendor invoice across POs | Correction \[number\] saved. |  |
| 39 | 3b (Stories 1-13) | S13-R16 | S13 Keep one vendor invoice across POs | Vendor Invoice \[invoice number\] saved. |  |
| 40 | 3b (Stories 1-13) | S13-R16 | S13 Keep one vendor invoice across POs | Enter the tax. |  |
| 41 | 3b (Stories 1-13) | S13-R57 | S13 Keep one vendor invoice across POs | Delete vendor invoice \[number\]? Its parts go back to Receive, and the stock they added comes off. Job costs come off too, except on an invoiced, paid or close |  |
| 42 | 3b (Stories 1-13) | S13-R57 | S13 Keep one vendor invoice across POs | Vendor Invoice \[number\] deleted. |  |
| 43 | 3b (Stories 1-13) | S13-R57 | S13 Keep one vendor invoice across POs | The vendor invoice could not be deleted. |  |
| 44 | 3b (Stories 1-13) | S13-R57 | S13 Keep one vendor invoice across POs | This vendor invoice is posted. It is deleted in QuickBooks or reversed in Accounting Hub. |  |
| 45 | 3b (Stories 1-13) | S13-R57 | S13 Keep one vendor invoice across POs | Vendor Invoice \[number\] deleted. Needs Freight Review: Work order \[number\] keeps its customer Freight of \[amount\]; the vendor freight left on it is \[amou |  |
| 46 | 3b (Stories 1-13) | S13-R64 | S13 Keep one vendor invoice across POs | This vendor invoice is paid in QuickBooks. Remove the payment in QuickBooks first, then try again. | also PR-S17-24 |
| 47 | 3b (Stories 1-13) | S13-R64 | S13 Keep one vendor invoice across POs | This vendor invoice is in a period closed in QuickBooks. Ask your accountant to reopen it, then try again. |  |
| 48 | 3b (Stories 1-13) | S13-R64 | S13 Keep one vendor invoice across POs | QuickBooks couldn’t be reached. Nothing was changed. |  |
| 49 | 3b (Stories 1-13) | S8-R17 | S8 Receive when a packing slip comes before the vendor invoice | The part sale is Approved. Complete it first, then Create Invoice. |  |
| 50 | 3b (Stories 1-13) | S8-R17 | S8 Receive when a packing slip comes before the vendor invoice | Customer invoice created. Parts still on order can be received on the PO: stock and the vendor invoice update, and the sale’s customer prices do not change. |  |
| 51 | 3b (Stories 1-13) | S9-R13 | S9 Price parts at receipt and complete missing costs | The correction could not be confirmed. |  |
| 52 | 3b (Stories 1-13) | S9-R13 | S9 Price parts at receipt and complete missing costs | The correction could not be discarded. |  |
| 53 | 3b (Stories 1-13) | S9-R13 | S9 Price parts at receipt and complete missing costs | Discard this correction? The vendor invoice goes back to how it was before the correction. |  |
| 54 | 3b (Stories 1-13) | S13-R16 | S13 Keep one vendor invoice across POs | Change a quantity, a unit cost, the tax, the invoice number, the invoice date, a part number or a description first. |  |
| 55 | 3b (Stories 1-13) | S13-R16 | S13 Keep one vendor invoice across POs | Enter the tax as a number. |  |
| 56 | 3b (Stories 1-13) | S13-R16 | S13 Keep one vendor invoice across POs | Enter the quantity and cost as numbers. |  |
| 57 | 3b (Stories 1-13) | S13-R16 | S13 Keep one vendor invoice across POs | Tax can’t be below $0.00. |  |
| 58 | 3b (Stories 1-13) | S13-R53 | S13 Keep one vendor invoice across POs | Closed period correction waiting for confirmation |  |
| 59 | 3b (Stories 1-13) | S2-R10 | S2 Order work-order parts and inventory | The purchase order could not be saved. Your entries are kept. |  |
| 60 | 3b (Stories 1-13) | S2-R15 | S2 Order work-order parts and inventory | \[Part\] was ordered by \[name\] at \[time\]. Untick it to continue. |  |
| 61 | 3b (Stories 1-13) | S2-N4 | S2 Order work-order parts and inventory | Enter an order quantity for \[part\]. |  |
| 62 | 3b (Stories 1-13) | S2-R29 | S2 Order work-order parts and inventory | Parts can’t be added to an invoiced or paid work order or part sale. |  |
| 63 | 3b (Stories 1-13) | S3-R8 | S3 Obtain and share the PO reference | The PO number could not be reserved. |  |
| 64 | 3b (Stories 1-13) | S3-R9 | S3 Obtain and share the PO reference | The PO could not be emailed. |  |
| 65 | 3b (Stories 1-13) | S3-R14 | S3 Obtain and share the PO reference | Save now and add the details later? PO \[PO number\] is saved as a Draft. It shows in Drafts on Tasks until it has a vendor, parts and a destination for each pa |  |
| 66 | 3b (Stories 1-13) | S3-R14 | S3 Obtain and share the PO reference | Saved PO \[PO number\] as a Draft. |  |
| 67 | 3b (Stories 1-13) | S3-R14 | S3 Obtain and share the PO reference | Saved PO \[PO number\] as ordered with \[vendor\]. |  |
| 68 | 3b (Stories 1-13) | S3-R15 | S3 Obtain and share the PO reference | Drafts (\[N\]) |  |
| 69 | 3b (Stories 1-13) | S4-R10 | S4 Hold estimates and confirm actual placement | Placement could not be confirmed. Check the PO and try again. |  |
| 70 | 3b (Stories 1-13) | S4-R12 | S4 Hold estimates and confirm actual placement | Choose a vendor before ordering this PO. |  |
| 71 | 3b (Stories 1-13) | S4-R13 | S4 Hold estimates and confirm actual placement | Parts Missing |  |
| 72 | 3b (Stories 1-13) | S5-R20 | S5 Correct preparation and resolve actual commitments | This part is on PO \[number\], ordered from \[vendor\]. Deleting it removes its PO line, and the PO too if nothing else is left on it. Are you sure you want to  |  |
| 73 | 3b (Stories 1-13) | S5-R20 | S5 Correct preparation and resolve actual commitments | This line has parts on a placed vendor order. Deleting it removes their PO lines, and any PO left with nothing on it. Are you sure you want to delete this line? |  |
| 74 | 3b (Stories 1-13) | S5-R10 | S5 Correct preparation and resolve actual commitments | The change could not be saved. Your entries are kept. |  |
| 75 | 3b (Stories 1-13) | S5-R13 | S5 Correct preparation and resolve actual commitments | \[N\] unreceived lines will be removed. Received lines and their vendor invoices stay. For example, “2 unreceived lines will be removed. Received lines and thei |  |
| 76 | 3b (Stories 1-13) | S5-R25 | S5 Correct preparation and resolve actual commitments | Removed \[part\] from this PO. It is back in Auth To Order. |  |
| 77 | 3b (Stories 1-13) | S5-N5 | S5 Correct preparation and resolve actual commitments | Some ticked parts can’t go back: their vendor order has received parts. Cancel them on the PO instead. |  |
| 78 | 3b (Stories 1-13) | S5-R19 | S5 Correct preparation and resolve actual commitments | You don’t have permission to undo some ticked parts. |  |
| 79 | 3b (Stories 1-13) | S5-N6 | S5 Correct preparation and resolve actual commitments | Parts that reached the Receive tab on approval can’t be undone. |  |
| 80 | 3b (Stories 1-13) | S5-R6 | S5 Correct preparation and resolve actual commitments | The job still needs these \[N\] |  |
| 81 | 3b (Stories 1-13) | S6-R10 | S6 Receive actual quantities in one flow | Receipt saved |  |
| 82 | 3b (Stories 1-13) | S6-E2 | S6 Receive actual quantities in one flow | This receipt no longer matches the vendor or location you started from. |  |
| 83 | 3b (Stories 1-13) | S6-R25 | S6 Receive actual quantities in one flow | POs on invoice \[number\] have different invoice dates. Make them match. |  |
| 84 | 3b (Stories 1-13) | S6-R11 | S6 Receive actual quantities in one flow | The receipt could not be saved. Your entries are kept. |  |
| 85 | 3b (Stories 1-13) | S6-R19 | S6 Receive actual quantities in one flow | Check this against the total on the vendor invoice. |  |
| 86 | 3b (Stories 1-13) | S6-R25 | S6 Receive actual quantities in one flow | Change vendor? What you entered for \[vendor\] will be cleared. |  |
| 87 | 3b (Stories 1-13) | S10-R3 | S10 Enter vendor and carrier freight on Receive | The carrier invoice could not be saved. Your entries are kept. |  |
| 88 | 3b (Stories 1-13) | S10-R3 | S10 Enter vendor and carrier freight on Receive | Vendor invoice \[number\] from \[carrier\] is already saved. Correct the number. |  |
| 89 | 3b (Stories 1-13) | S11-R20 | S11 Show work-order freight and vendor extras | Freight not added to \[job\]: it’s invoiced. |  |
| 90 | 3b (Stories 1-13) | S10-R1 | S10 Enter vendor and carrier freight on Receive | Enter the freight as a number. |  |
| 91 | 3b (Stories 1-13) | S11-R25 | S11 Show work-order freight and vendor extras | Enter the freight as an amount greater than $0.00. To remove it, use Delete line. |  |
| 92 | 3b (Stories 1-13) | S11-R25 | S11 Show work-order freight and vendor extras | Freight changed to \[amount\]. |  |
| 93 | 3b (Stories 1-13) | S11-R25 | S11 Show work-order freight and vendor extras | Freight is now taxable. · Freight is now not taxable. |  |
| 94 | 3b (Stories 1-13) | S11-R25 | S11 Show work-order freight and vendor extras | Freight line removed. |  |
| 95 | 3b (Stories 1-13) | S11-R22 | S11 Show work-order freight and vendor extras | Map a Freight or Fee item in QuickBooks settings to charge freight to customers. |  |
| 96 | 3b (Stories 1-13) | S13-R10 | S13 Keep one vendor invoice across POs | “Add to vendor invoice \[number\]?” · “Vendor invoice \[number\] from \[vendor\] already exists. These parts will be added to it.” |  |
| 97 | 3b (Stories 1-13) | S13-R10 | S13 Keep one vendor invoice across POs | “Vendor invoice already exists” · “Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number.” |  |
| 98 | 3b (Stories 1-13) | S13-R10 | S13 Keep one vendor invoice across POs | Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number. |  |
| 99 | 3b (Stories 1-13) | S13-R10 | S13 Keep one vendor invoice across POs | Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number. |  |
| 100 | 3b (Stories 1-13) | S13-R11 | S13 Keep one vendor invoice across POs | This invoice changed. Refresh to see the latest details. Your entries will be kept. |  |
| 101 | 3b (Stories 1-13) | S13-R19 | S13 Keep one vendor invoice across POs | This vendor invoice number is already used at another location. |  |
| 102 | 3b (Stories 1-13) | S13-R19 | S13 Keep one vendor invoice across POs | Invoice number \[number\] is already recorded for \[vendor\]. Enter a different number. |  |
| 103 | 3b (Stories 1-13) | S13-R41 | S13 Keep one vendor invoice across POs | Confirmed separate documents for invoice \[number\]. The hold from the other location is cleared. |  |
| 104 | 3b (Stories 1-13) | S13-R63 | S13 Keep one vendor invoice across POs | Confirm Separate Documents · Correct Number |  |
| 105 | 3b (Stories 1-13) | S13-N4 | S13 Keep one vendor invoice across POs | Some parts on this receipt are invoiced or used. Correct the invoice number, or delete the duplicate vendor invoice. |  |
| 106 | 3b (Stories 1-13) | S13-R39 | S13 Keep one vendor invoice across POs | $\[recorded\] of $\[printed total\] already recorded, for example “$340 of $500 already recorded” |  |
| 107 | 3b (Stories 1-13) | S13-R53 | S13 Keep one vendor invoice across POs | Over the printed total |  |
| 108 | 3b (Stories 1-13) | S13-R53 | S13 Keep one vendor invoice across POs | Duplicate invoice number waiting for confirmation |  |
| 109 | 3b (Stories 1-13) | S13-R53 | S13 Keep one vendor invoice across POs | Line cost missing |  |
| 110 | 3b (Stories 1-13) | S13-R70 | S13 Keep one vendor invoice across POs | Cost missing |  |
| 111 | 3b (Stories 1-13) | S13-R53 | S13 Keep one vendor invoice across POs | Freight account needed | also PR-S18-05, PR-S18-06, PR-S18-08 |
| 112 | 3b (Stories 1-13) | S13-R53 | S13 Keep one vendor invoice across POs | Vendor charges account needed | also PR-S18-14 |
| 113 | 3b (Stories 1-13) | S9-R1 | S9 Price parts at receipt and complete missing costs | Updating the cost also updates the sell price to keep the margin. |  |
| 114 | 3b (Stories 1-13) | S9-R2 | S9 Price parts at receipt and complete missing costs | Updating the cost also updates the sell price. |  |
| 115 | 3b (Stories 1-13) | S9-R32 | S9 Price parts at receipt and complete missing costs | Updating the cost updates the part’s Avg Cost and its sell price from the pricing matrix. |  |
| 116 | 3b (Stories 1-13) | S9-R32 | S9 Price parts at receipt and complete missing costs | Updating the cost updates the part’s Avg Cost. |  |
| 117 | 3b (Stories 1-13) | S9-R30 | S9 Price parts at receipt and complete missing costs | The cost of part \[part number\] can't be changed because its work order is invoiced or paid. Reload the page and try again. |  |
| 118 | 3b (Stories 1-13) | S13-R32 | S13 Keep one vendor invoice across POs | This can't be saved because \[month year\] is closed in Accounting. Choose a date in an open period, or ask your accounting administrator to reopen \[month year |  |
| 119 | 3b (Stories 1-13) | S13-R3 | S13 Keep one vendor invoice across POs | Vendor invoice number can be at most 100 characters. |  |
| 120 | 3b (Stories 1-13) | S13-R67 | S13 Keep one vendor invoice across POs | Saving sends the updated vendor invoice to QuickBooks. |  |
| 121 | 3b (Stories 1-13) | S13-R67 | S13 Keep one vendor invoice across POs | Saving creates vendor credit \[number\] and sends it to QuickBooks. |  |
| 122 | 3b (Stories 1-13) | S13-R67 | S13 Keep one vendor invoice across POs | Saving creates additional vendor invoice \[number\] and sends it to QuickBooks. |  |

## Rows per owning story

| Story | Rows |
|---|---|
| S1 Gather and follow parts needs | 11 |
| S2 Order work-order parts and inventory | 7 |
| S3 Obtain and share the PO reference | 6 |
| S4 Hold estimates and confirm actual placement | 3 |
| S5 Correct preparation and resolve actual commitments | 9 |
| S6 Receive actual quantities in one flow | 7 |
| S8 Receive when a packing slip comes before the vendor invoice | 2 |
| S9 Price parts at receipt and complete missing costs | 8 |
| S10 Enter vendor and carrier freight on Receive | 3 |
| S11 Show work-order freight and vendor extras | 6 |
| S13 Keep one vendor invoice across POs | 40 |
| S14 Keep confirmed alternate part numbers searchable | 10 |
| S15 Find POs and trace purchasing history | 3 |
| S16 Preserve page permissions and financial visibility | 1 |
| S17 Keep QuickBooks bills complete and recoverable | 2 |
| S18 Keep Accounting Hub bills and credits aligned | 3 |
| S19 Expose truthful vendor invoice line destinations | 1 |
| Total | 122 |
