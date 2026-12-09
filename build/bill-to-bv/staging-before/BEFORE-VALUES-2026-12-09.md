# Bill To — "before" values taken on staging (Rule 121), 9 Dec 2026

Staging build **v26.48.3-a6f7622** (develop at `a6f7622f93`), which does **not** contain Bill To: the branch `SV-12289-bill-to-feature`
is not merged into it and "Bill Invoices To" appears nowhere in its code (only the rollback-safety change SV-13498 is in). Earlier the
same day staging was v26.48.3-89a02ec; it moved during the pass, still without Bill To.
Signed in as the shared Admin at **Staging Heavy Duty - 9919** (location checked before every step; it was switched away by someone
else twice during the pass and put back each time; it ends on 9919). App time zone America/Edmonton (exports ran at 07:00 UTC day
edges). All records are throwaway and named "Test-SV-12289 …" (Rule 122). Screenshots: the `.png` next to each `.txt` capture.
Full record list with URLs: `records.json`. Organization invoice design: modern (Settings → Invoice: "Legacy invoice layout" off, `p12/01-settings-invoice.png`).

| Test (TMS) | Record | Before value (9 Dec 2026, staging) | Evidence |
|---|---|---|---|
| 10000767 BT-REL-9 | Customer "Test-SV-12289 BT-REL-9 Payer" · work order S2-43576 | Invoice INV-S2-43576, Dec 9, 2026, total $105.00; Bill To "Test-SV-12289 BT-REL-9 Payer", (403) 555 - 0309; no "Customer" block | `pdf/BT-REL-9-invoice-before.pdf`, `p16/02-rel9WO-finance.png` |
| 10000785 BT-REL-10 | Customer "Test-SV-12289 BT-REL-10 Customer" · work order S2-43577 (10-1) | Invoice INV-S2-43577 total $210.00; payment Dec 9, 2026 Cash $50.00 (ref Test-SV12289-10-1); Balance $160.00 (Partially Paid) | `p16/01-rel10WO1-finance.png`, `p22/03-rel10Customer-invoices-tab.png` |
| 10000785 BT-REL-10 | Work order S2-43585 (10-2), part 1616-16-16 at $80.00 | Invoice INV-S2-43585 total $84.00; store credit CM2-4788 −$84.00 issued from it (Unapplied); invoice still $84.00 Unpaid | `p16/02-rel10WO2-finance.png`, `p20/` (credit window), `p22/03-…` |
| 10000785 BT-REL-10 | Sales By Customer, Date Custom 12/09/2026–12/09/2026, Location Staging Heavy Duty - 9919 | "Test-SV-12289 BT-REL-10 Customer (2)": Parts Invoiced $280.00, Margin $277.12 (98.97%), Subtotal $280.00 | `p17-sbc/07-sales-by-customer-today-rel10.png`, all Test-SV-12289 rows: `p17-sbc/05-…today-all.png` |
| 10000846 BT-REL-11 | Customer "Test-SV-12289 BT-REL-11 Customer" · work order S2-43583 | Invoice INV-S2-43583, Dec 9, 2026, total $115.50 | `pdf/BT-REL-11-invoice-before.pdf`, `p16/03-rel11WO-finance.png` |
| 10000846 BT-REL-11 | QuickBooks | **Not in QuickBooks**: QB Unexported → Customers lists S2-43583 with "An application error has occurred while processing your request : System Failure Error: {0}." (same for every invoice made today). Export not pressed (QA lead to decide). QuickBooks side → ChatGPT script | `p23/02-qb-unexported-search-S2-43583.png`, `HANDOFF-CHATGPT-BILL-TO.md` |
| 10000857 BT-S19-4 | Customer "Test-SV-12289 BT-S19-4 Fleet", IBS field = 1228904 (old number) · work order S2-43582 | Invoice INV-S2-43582 total $126.00; Bill To prints "Test-SV-12289 BT-S19-4 Fleet (IBS#: 1228904)". **Staging is not connected to IBS** (Settings → IBS not set up; `isConfigured: false`) | `pdf/BT-S19-4-invoice-before.pdf`, `p12/04-s19-edit-readback.png`, `p16/08-s19WO-finance.png` |
| 10000860 BT-S19-2 | Customer "Test-SV-12289 BT-S19-2 Export Customer" · S2-43578 ($63.00) and S2-43584 ($94.50), invoice date Mar 3, 2022 | Customer Invoice export, Custom 03/03/2022–03/03/2022 (empty before these two were made): 15 columns, 4 rows, Customer = the export customer, Terms = COD | `csv/BT-S19-2-before-03-03-2022.csv`, `p14/03-export-done.png` |
| 10000877 BT-REL-1 | Customer "Test-SV-12289 BT-REL-1 Fleet" · work order S2-43590 (Estimate EST-S2-43590) | Total $157.50 ($150.00 + GST $7.50) | `p16/06-rel1WO-finance.png` |
| 10000877 BT-REL-1 | Part sale P2-2591 (Estimate), part 1616-12-12 at $25.00 | Total $26.25 ($25.00 + GST $1.25), Balance $26.25 | `p20/12-ps-after.png` |
| 10000878 BT-REL-2 | Customer "Test-SV-12289 BT-REL-2 Fleet", (403) 555 - 0302 · work order S2-43586 | Invoice INV-S2-43586 total $210.00; Invoices tab Total $210.00 Balance $210.00 Unpaid; A/R Aging Summary As of 12/09/2026: Current $210.00, Total $210.00 | `pdf/BT-REL-2-invoice-before.pdf`, `p22/01-rel2Customer-invoices-tab.png`, `p17/02-ar-aging-summary-rel2.png` |
| 10000880 BT-REL-3 | Customer "Test-SV-12289 BT-REL-3 Fleet" · work order S2-43575 | Invoice INV-S2-43575, not paid; parts 1616-16-16 $260.00 ("Part One") + 1616-20-20 $40.00 ("Part Two") = $300.00, GST $15.00, total $315.00 | `pdf/BT-REL-3-invoice-before.pdf`, `p16/01-rel3WO-finance.png` |
| 10005484 BT-REL-12 | Customers "Test-SV-12289 BT-REL-12 Original" (Taxes: Exempt) and "Test-SV-12289 BT-REL-12 New" · work order S2-43587 | Invoice INV-S2-43587 total $100.00, Balance $100.00 Unpaid | `p12/05-rel12-edit-readback.png`, `p16/09-rel12WO-finance.png`, `p22/02-rel12Original-invoices-tab.png` |
| 10005191 BT-REL-5 *(Vladimir's — not written)* | Customers "Test-SV-12289 BT-REL-5 Old Owner" / "… New Owner"; asset VIN TESTSV12289REL05, Unit "Test-SV-12289 BT-REL-5 Unit" on the Old Owner; work order S2-43589 (Old Owner, Approved, $52.50) | **Not finished:** adding the same VIN to the New Owner shows the duplicate-VIN warning; "Add To Customer" was pressed twice but the New Owner still has Assets 0, so no New Owner work order and no "before" screenshot of the asset's Work Orders tab | `p18/04-rel5-new-owner-warning.png`, `p20/02-rel5-new-owner-assets-after-link.png` |
| 10005193 BT-REL-7 *(Vladimir's — not written)* | Customer "Test-SV-12289 BT-REL-7 Solo" · work order S2-43591 | Complete, not invoiced (Create Invoice shown), total $73.50. Before file: the same export as 10000860 (`csv/BT-S19-2-before-03-03-2022.csv`) | `p16/07-rel7WO-finance.png` |
| 10005194 BT-REL-8 *(Vladimir's — not written)* | Customer "Test-SV-12289 BT-REL-8 Solo", phone now (403) 555 - 0101 · work order S2-43588 (8a) | Invoice INV-S2-43588 total $84.00. The invoice was made while the phone read "(555) 010 - 1" (a 7-digit entry), so its PDF prints that; phone corrected afterwards. Design: modern | `pdf/BT-REL-8a-invoice-before.pdf`, `p20/` (phone readback) |

**TMS:** the nine tests of ours were updated (preconditions + AUTOMATION line only, steps and Expected untouched), read back equal, and
their run 62 entries moved to the new version — `write-log.jsonl`, plan with old/new bodies `plan.json` (+ `plan-2026-12-09-first9.json`).
The three tests created by Vladimir Tomovic (TMS user 2: 10005191, 10005193, 10005194) were **not** changed (Rule 38); their
staging records are listed above for the QA lead.

**Other records left on staging:** the BT-REL-3 asset's VIN TESTSV12289VIN01 is also on BT-REL-9 Payer's work order (a duplicate-VIN
window was confirmed by the first, faulty run); every invoice made today sits in QB Unexported with the QuickBooks error above.
Tools: `lib.mjs` (sign-in, location guard), `common.mjs` (customer / work order / invoice / export helpers), `p*.mjs` (each run),
`texts.py` + `tms_write.py` (the TMS write).

## Addendum, 9 Dec 2026 (evening) — QA lead's follow-up orders ("do everything yourself"; no ChatGPT, Rule 124)

- **BT-REL-11 (10000846):** its invoice S2-43583 was sent again from Reports → QB Unexported with that row's "Export" button
  (`p24_export.mjs`, evidence `p24/`); the row left the report (Customers tab 3877 → 3876). Its QuickBooks copy is still to be read
  in staging's QuickBooks company — the QuickBooks sign-in we hold expired, and staging's company is not yet confirmed (see the report).
  Test updated: precondition says it was re-sent; hold reason says the QuickBooks copy is still to be read (`write-log-fix-846-857.jsonl`).
- **BT-S19-4 (10000857):** kept on hold with its reason: staging is not connected to IBS (QA lead: "Keep it blocked with the reason why").
- **Vladimir Tomovic's three (10005191, 10005193, 10005194):** QA lead, asked under Rule 63: "Change these 3 only". Moved to staging with
  their before values (`vlad3.py`, `write-log-vlad3.jsonl`, all read back equal, run 62 moved). Rule 38 stands for his other tests.
- **BT-REL-5 (10005191), different serial (QA lead: "Use a different serial /vin number"):** new asset VIN/Serial # TESTSV12289REL5B
  (unit "TEST-SV-12289 BT-REL-5 UNIT B") on "Test-SV-12289 BT-REL-5 Old Owner" with work order S2-43594 (line $50.00), then the same asset
  added to "Test-SV-12289 BT-REL-5 New Owner" through the duplicate-serial window's "Add To Customer" (it needs two clicks: the button
  turns into "Are You Sure?"), New Owner work order S2-43596 ($57.75). Before screenshot of the asset's Work Orders tab opened from the
  New Owner: `BT-REL-5-asset-work-orders-before.png` (lists only S2-43596), taken 2026-12-09 18:03 UTC (`p25_rel5b.mjs`, `p25/`).
  The first asset TESTSV12289REL05 and its work order S2-43589 stay on the Old Owner, unused by the test.
- **Staging build moved to v26.48.3-12d4bd9 during the evening; Bill To still not on it** (`p26/`). **Credit Terms IS on staging now**
  (Settings → Credit Terms lists 34 active terms; `../../credit-terms-bv/staging-before/b20/`).
