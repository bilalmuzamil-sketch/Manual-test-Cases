# PO and Receiving: which test checks each of Ammar's answers (24 and 25 Dec 2026)

Rule 156: every answer has at least one test. "Fourth list" = drafted 25 Dec 2026, not in TMS until the QA lead says yes.

| Question | Subject | Already right in TMS | Fourth list | Note |
|---|---|---|---|---|
| 1 | How a placed part's line stops being approved | C10006584 (PR-S1-16) | new PR-S1-149; new PR-S1-150 |  |
| 2 | Kept sort when the sorted column is not on the next tab | — | released C10006617 (PR-S1-49) |  |
| 3 | Does a work order edit appear on an open Tasks page without a refresh? | — | released C10006652 (PR-S1-84) |  |
| 4 | Five or two decimals for costs on Tasks | — | released C10006653 (PR-S1-85); new PR-S1-147 |  |
| 7 | Does typing back the saved value remove "Unsaved"? | — | released C10006674 (PR-S1-106) |  |
| 8 | Tasks Add Part: is Inventory left out of Destination for staff who cannot order stock? | — | changed C10006690 (PR-S1-122); new PR-S1-148; new PR-S1-151 |  |
| 9 | What a technician's request is, and when a part is Unassigned | C10006699 (PR-S1-131), C10008026 (PR-A2-13) | — |  |
| 10 | Where a new PO or draft is highlighted on Tasks | C10006692 (PR-S1-124) | released C10006706 (PR-S1-138); new PR-S1-146; changed C10006692 (PR-S1-124) |  |
| 12 | A $0.00 cost on Auth To Order | — | released C10006712 (PR-S1-144); released C10007231 (PR-S13-58) |  |
| 14 | When Refresh shows and where | C10006719 (PR-S2-07), C10006720 (PR-S2-08), C10007941 (PR-TP-A-22) | changed C10006724 (PR-S2-12); new PR-S2-61 |  |
| 15 | What shows when staff type more than the line needs | — | released C10006725 (PR-S2-13) |  |
| 25 | Story 4: a way back after Order Details Complete | C10006839 (PR-S4-15), C10006734 (PR-S2-22) | — |  |
| 28 | Story 5: the second sentence of the "can't go back" tooltip | — | changed C10006905 (PR-S5-52) | Staff without the right to receive do not see the second sentence: no test, because undoing a placement needs the same right, so they never reach the tooltip. |
| 30 | Title of Receive opened from a Purchase Orders row (Story 6) | C10006923 (PR-S6-07), C10006928 (PR-S6-12) | — |  |
| 31 | Where saving returns after a PO's final receipt (Story 6) | C10006924 (PR-S6-08) | released C10006947 (PR-S6-31); changed C10006966 (PR-S6-50); changed C10006974 (PR-S6-58); new PR-S6-86 | PR-S6-86 uses a role with Order parts and no Vendor and order management › View: it opens the PO from the work order, as today. |
| 33 | Quick Receive: words of the greyed-out Receive Parts tooltip | C10006989 (PR-S6-73), C10006944 (PR-S6-28) | released C10006990 (PR-S6-74); new PR-S6-84; removed C10007738 (PR-D-67) |  |
| 36 | Where a vendor credit names its vendor invoice and line (Story 7) | — | released C10007006 (PR-S7-07) |  |
| 42 | What Receive Parts shows for an inventory PO with no lines (Story 6) | — | changed C10007412 (PR-S15-56) |  |
| 43 | Who can change Vendor on Receive Parts (Story 6) | C10006949 (PR-S6-33), C10006950 (PR-S6-34), C10006951 (PR-S6-35), C10006952 (PR-S6-36), C10006953 (PR-S6-37), C10006954 (PR-S6-38) | new PR-S6-85 |  |
| 46 | Story 11 — A job whose freight share is $0.00 | — | released C10007136 (PR-S11-09) |  |
| 49 | Story 10 — A carrier invoice saved from Receive Parts when the parts receipt is cancelled | C10007127 (PR-S10-39) | — |  |
| 50 | Story 11 — Jobs that cannot take freight for a reason other than being invoiced | C10007060 (PR-S9-33), C10007062 (PR-S9-35) | released C10007134 (PR-S11-07); new PR-S11-50 |  |
| 51 | Story 10 / 11 — Charge freight to customers when "Don't split" is chosen | — | released C10007097 (PR-S10-09) |  |
| 52 | Story 11 — Tax on a part sale's Freight line | C10007157 (PR-S11-30) | new PR-S11-47; changed C10007158 (PR-S11-31) |  |
| 54 | Story 9 — Avg Cost when a missing cost is entered and older stock is on hand | C10007047 (PR-S9-20), C10007048 (PR-S9-21) | — |  |
| 55 | Story 11 — Recording a vendor credit for freight, and where Needs Freight Review and Mark Reviewed show | C10007166 (PR-S11-39), C10007167 (PR-S11-40) | released C10007135 (PR-S11-08); released C10007168 (PR-S11-41); released C10007169 (PR-S11-42); new PR-S11-48; new PR-S11-49; released C10007983 (PR-TP-C-20); changed C10007296 (PR-S13-123); removed C10007730 (PR-D-78) |  |
| 56 | Story 9 — "The most recent one" among same-number pre-release vendor invoices (not blocking) | C10007080 (PR-S9-53) | new PR-S9-62; changed C10007307 (PR-S13-134) |  |
| 57 | Story 9 / 11 — A no-charge line's freight share on a billable work order | — | changed C10007063 (PR-S9-36); changed C10007970 (PR-TP-C-07) | Can be run once Internal Work Orders is released (SV-11665). |
| 61 | PO numbers on the QuickBooks bill for one vendor invoice across two POs (S17-R1) | C10007484 (PR-S17-16) | ; removed C10007251 (PR-S13-78) |  |
| 63 | How staff confirm a $0.00 line cost (S13-R28) | C10007086 (PR-S9-59), C10006969 (PR-S6-53), C10006970 (PR-S6-54) | released C10007231 (PR-S13-58); new PR-S13-139 | PR-S6-53 and PR-S6-54 show that staff without either right cannot type a cost, so they cannot confirm $0.00. |
| 64 | Deleting or crediting on a closed Internal or No Charge work order (S13-R66) | C10007303 (PR-S13-130) | changed C10007970 (PR-TP-C-07); changed C10007326 (PR-S14-17); changed C10007327 (PR-S14-18); changed C10007625 (PR-INV-066-2); new PR-S13-140 | Waits for Internal Work Orders (SV-11665). |
| 65 | A corrected vendor invoice number that matches another location's invoice (S13-R19) | — | released C10007223 (PR-S13-50) |  |
| 66 | Which header fields can change on a paid vendor invoice (S13-R16) | C10007265 (PR-S13-92), C10007267 (PR-S13-94) | — |  |
| 67 | A part-number change on a paid vendor invoice's inventory line (S13-R16) | — | new PR-S9-63; changed C10007268 (PR-S13-95) |  |
| 70 | Story 14, S14-R6: Save Link failure, an empty Add Number, and removing a saved alternate number | — | changed C10007330 (PR-S14-21); new PR-S14-49 | The words of the failure message are not in the PRD yet, so the test asks for an error message, not exact words. |
| 73 | Story 15, S15-R27: which number is "[number]" in "Vendor Invoices › Delivery: [number]"? | C10007406 (PR-S15-50) | — |  |
| 75 | Story 15, S15-R9: what does an empty history show? | C10007398 (PR-S15-42) | new PR-S15-60 |  |
| 77 | Story 16 "Preserve page permissions and financial visibility" · what "release" means in S16-R9 | — | released C10007452 (PR-S16-21) |  |
| 79 | Story 16 · what a Part Library viewer sees of a PO (S16-E2) | — | released C10007455 (PR-S16-24) |  |
| 80 | Story 16 · where Receive Later sits on Tasks (S16-R14) | C10006592 (PR-S1-24), C10007014 (PR-S8-02) | released C10007467 (PR-S16-36) |  |
| 81 | Story 17 "Keep QuickBooks bills complete and recoverable" · the new reference made on Retry (S17-R1) | C10007472 (PR-S17-04) | changed C10007473 (PR-S17-05) |  |
| 83 | Story 18 · how a vendor invoice held for an Accounting Hub account posts once the account is set (S18-R5, S18-R14) | C10007498 (PR-S18-06), C10007506 (PR-S18-14) | released C10007499 (PR-S18-07); released C10007507 (PR-S18-15); new PR-S18-31; new PR-S18-32 |  |
| 84 | Story 18 · Retry before Other Vendor Charges is mapped in QuickBooks (S18-R15) | — | released C10007509 (PR-S18-17) |  |
