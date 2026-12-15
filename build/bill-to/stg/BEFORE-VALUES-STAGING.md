# Bill To — values taken on Staging BEFORE the Bill To release (this session's record)

**Standing order (QA lead, 9 Dec 2026):** *"For those test cases related to QUICKBOOKS or shopview where you need to do the after release tests and you need a snapshot of data/values or anything before the deployment of that feature to staging, you must take all that from quick books and shopview so that we can run the post release tests on staging once this feature is deployed to staging."*

**Staging checked 9 Dec 2026 22:41 UTC: build v26.48.3-12d4bd9, Bill To NOT on it** (a work order view has no `bill_to_*` field; Edit Customer has no "Bill Invoices To") — `s00/out.json`, `s01/2-Lines-edit.png`.

## 1. Already captured earlier the same day (facts reused — another session's record, Rule 119: facts only)
Branch `origin/claude/build-verification-setup-aieu36`, file `build/bill-to-bv/staging-before/BEFORE-VALUES-2026-12-09.md` (+ pictures/PDFs beside it): before values for cases 10000767 (BT-REL-9), 10000785 (BT-REL-10), 10000846 (BT-REL-11, ShopView side), 10000857 (BT-S19-4), 10000860 (BT-S19-2), 10000877 (BT-REL-1), 10000878 (BT-REL-2), 10000880 (BT-REL-3), 10005484 (BT-REL-12), 10005191/3/4 (BT-REL-5/7/8), 10005947 (BT-REL-13), 10005180 (BT-S9-10), 10005354 (BT-REG-13). Records named "Test-SV-12289 …" at Staging Heavy Duty - 9919.

## 2. Added now (this session)
| Test (run 62 item · case) | Record on Staging | Before value | Evidence |
|---|---|---|---|
| 296846 · 10005192 (BT-REL-6) | "Test-SV-12289 BT-REL-6 Two Lines" — https://app.staging.shopview.com/customers/2214b5ac-c559-4e2b-b70e-7e498395088b | Address 1 "BT-REL-6 Main Road", **Address 2 "BT-REL-6 Suite 200"**; old Edit Customer shows Address 2 as a plain field, no "Bill Invoices To" | `s01/1-Lines-page.png`, `s01/2-Lines-edit.png` |
| 296846 · 10005192 (BT-REL-6) | "Test-SV-12289 BT-REL-6 One Line" — https://app.staging.shopview.com/customers/9d048fa6-d751-4e46-84c5-1295dd0d5b65 | Address 1 only; old Edit Customer shows an EMPTY Address 2 field (no + button), no "Bill Invoices To" | `s01/3-Line-page.png`, `s01/4-Line-edit.png` |

## 3. Still to take — QuickBooks side (needs a fresh QuickBooks sign-in from the QA lead)
- **296813 · 10000846 (BT-REL-11):** in Staging's QuickBooks company — sandbox **"STAGING Canada"** (company id 9341456794918254, https://sandbox.qbo.intuit.com) — count the invoices numbered **S2-43583**, and note their customer, amount and last-changed time, with a picture. The ShopView side is already noted: invoice INV-S2-43583, 9 Dec 2026, $115.50, re-sent from QB Unexported the same day.
- At the same time, note in QuickBooks every other before-release Bill To invoice on Staging (S2-43575 … S2-43601, P2-2591), so any re-send after the release would show.
- Tool ready: `build/bill-to/b20_qb_before.mjs` (`NUMS=S2-43583,… node b20_qb_before.mjs`, read-only; QuickBooks pictures stay in the scratchpad, never committed). 9 Dec 22:50 UTC: the saved Intuit session asked for the password / a text code → stopped, nothing typed.

## 4. Not a Staging snapshot
- 296705 (section 7, "invoice from before the Bill To release"): runs on the QA site qb1 — an invoice made there before the Bill To build reached qb1 serves; no Staging capture needed.
- 296828 · 10000857 (IBS): Staging is not connected to IBS — kept on hold by the QA lead's ruling (earlier record).

## 5. QuickBooks side TAKEN — 11 Dec 2026 ~14:10–14:50 UTC (QA lead's fresh QuickBooks sign-in; Staging still v26.50.1-8b2eb72, no Bill To)
Company "STAGING Canada" (sandbox, id 9341456794918254). Searched each number with QuickBooks' top search (Reference number filter); positive control: S2-43583 found. Scripts `build/bill-to/b23_qb_find.mjs` (facts `b23/out-part1.json`, `b23/out.json`); QuickBooks pictures kept in the session scratchpad only (never committed).
| Invoice number | In QuickBooks before the release | Customer · amount · created (QuickBooks) |
|---|---|---|
| **S2-43583** (296813) | **exactly 1** | Test-SV-12289 BT-REL-11 Customer · $115.50 (balance $115.50, terms COD, location Staging Lethbridge - 4310) · 2026-12-09T17:58:31Z |
| S2-43585 | 1 (+ credit memo CM-4788(S2-43585)) | Test-SV-12289 BT-REL-10 Customer · $84.00 · 2026-12-09T16:43:10Z |
| S2-43575 … S2-43582, S2-43584, S2-43586 … S2-43601, P2-2591 | 0 (not in QuickBooks) | — |
After the release: 296813 passes only if S2-43583 is still exactly one row with the same created time (not re-sent), and no other number above appears newly.

## 6. QuickBooks baseline of every "Test-SV-12289" record in STAGING Canada — 11 Dec 2026 ~15:00 UTC (QA lead: capture STAGING Canada data for every test relying on pre-release data, QuickBooks first)
Staging still v26.50.1-8b2eb72 without Bill To. Script `build/bill-to/b24_qb_baseline.mjs` (facts `b24/out-tx.json`, `b24/out.json`); pictures in the session scratchpad only. Coverage: of the 15 Staging after-release tests, only 296813 (C10000846) involves QuickBooks (the other session's coverage check of 10 Dec, re-confirmed by reading the 15 cases today); this baseline is kept so any QuickBooks change the release makes to these records can be seen.

**Transactions found by searching "Test-SV-12289" (5):**

| Date | Type | No. | Customer | Balance | Total | Last modified (UTC) | Status |
|---|---|---|---|---|---|---|---|
| 10/12/2026 | Invoice | S2-43604 | Test-SV-12289 Portal Payer | $80.00 | $80.00 | 2026-12-10T13:19:41.640093Z | Overdue |
| 09/12/2026 | Journal | SV-63350 |  | $0.00 | $0.00 | 2026-12-09T16:43:12.232017Z |  |
| 09/12/2026 | Invoice | S2-43583 | Test-SV-12289 BT-REL-11 Customer | $115.50 | $115.50 | 2026-12-09T17:58:31.161361Z | Overdue |
| 09/12/2026 | Invoice | S2-43585 | Test-SV-12289 BT-REL-10 Customer | $84.00 | $84.00 | 2026-12-09T16:43:10.859689Z | Overdue |
| 09/12/2026 | Payment | Test-SV12289-10-1 | Test-SV-12289 BT-REL-10 Customer | $50.00 | $50.00 | 2026-12-09T16:54:24.953915Z |  |

S2-43585 also has credit memo CM-4788(S2-43585) (seen in the S2-43585 search result, §5).

**Customers named "Test-SV-12289" (13), open balance:**

| Customer | Phone | Open balance |
|---|---|---|
| Test-SV-12289 BT-REG-13 Customer | (403) 555 - 0513 | $0.00 |
| Test-SV-12289 BT-REL-10 Customer | (403) 555 - 0310 | -$50.00 |
| Test-SV-12289 BT-REL-11 Customer | (403) 555 - 0311 | $115.50 |
| Test-SV-12289 BT-REL-12 Original | (403) 555 - 0312 | $0.00 |
| Test-SV-12289 BT-REL-13 Solo | (403) 555 - 0413 | $0.00 |
| Test-SV-12289 BT-REL-2 Fleet | (403) 555 - 0302 | $0.00 |
| Test-SV-12289 BT-REL-3 Fleet | (403) 555 - 0303 | $0.00 |
| Test-SV-12289 BT-REL-8 Solo | (403) 555 - 0101 | $0.00 |
| Test-SV-12289 BT-REL-9 Payer | (403) 555 - 0309 | $0.00 |
| Test-SV-12289 BT-S19-2 Export Customer | (403) 555 - 0192 | $0.00 |
| Test-SV-12289 BT-S19-4 Fleet | (403) 555 - 0194 | $0.00 |
| Test-SV-12289 BT-S9-10 Solo | (403) 555 - 0910 | $0.00 |
| Test-SV-12289 Portal Payer |  | $80.00 |

Company totals then (Customers & leads page): $3,319 1 estimate $23,275 Unbilled income $506,214 955 overdue invoices $464,257 1096 open invoices and credits $15,320 27 recently paid.

## 7. ShopView side re-read on Staging — 11 Dec 2026 15:44 UTC (still v26.50.1-8b2eb72, no Bill To)
Script `stg/s03_recheck.mjs` (facts `stg/s03/out.json`). Every record the 15 after-release tests use is unchanged since the 9 Dec before values (customer, status, balance), and no work order carries a Bill To field yet.

| Work order | Customer | Status | Balance / total |
|---|---|---|---|
| S2-43575 | Test-SV-12289 BT-REL-3 Fleet | invoiced | $315 |
| S2-43576 | Test-SV-12289 BT-REL-9 Payer | invoiced | $105 |
| S2-43577 | Test-SV-12289 BT-REL-10 Customer | invoiced | $160 |
| S2-43583 | Test-SV-12289 BT-REL-11 Customer | invoiced | $115.5 |
| S2-43585 | Test-SV-12289 BT-REL-10 Customer | invoiced | $84 |
| S2-43586 | Test-SV-12289 BT-REL-2 Fleet | invoiced | $210 |
| S2-43587 | Test-SV-12289 BT-REL-12 Original | invoiced | $100 |
| S2-43588 | Test-SV-12289 BT-REL-8 Solo | invoiced | $84 |
| S2-43590 | Test-SV-12289 BT-REL-1 Fleet | estimate | $157.5 |
| S2-43594 | Test-SV-12289 BT-REL-5 Old Owner | approved | $52.5 |
| S2-43596 | Test-SV-12289 BT-REL-5 New Owner | approved | $57.75 |
| S2-43599 | Test-SV-12289 BT-REL-13 Solo | approved | $42.5 |
| S2-43600 | Test-SV-12289 BT-S9-10 Solo | invoiced | $63 |

## 8. AccountingHub on Staging BEFORE Bill To — 11 Dec 2026 ~16:30 UTC (QA lead: capture every calculation the after-release tests touch)
Read with the same calls the AccountingHub screens make (`/api/accounting/invoices`, 37 pages, shopview source), script `stg/s05_ah_dump.mjs`, facts `stg/s05/out.json`. Shared Admin (dev quick-login), Staging Heavy Duty - 9919. Every figure matches the ShopView before values.

| Invoice | Customer | Date | Subtotal | Tax | Total | Paid | Balance | Status |
|---|---|---|---|---|---|---|---|---|
| S-43604 | Test-SV-12289 Portal Payer | 2026-12-10 | $100.00 | $5.00 | $105.00 | $25.00 | $80.00 | partially_paid |
| S-43601 | Test-SV-12289 BT-REG-13 Customer | 2026-12-09 | $70.00 | $3.50 | $73.50 | $0.00 | $73.50 | posted |
| S-43600 | Test-SV-12289 BT-S9-10 Solo | 2026-12-09 | $60.00 | $3.00 | $63.00 | $0.00 | $63.00 | posted |
| S-43592 | QA STG Internal Co | 2026-12-09 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | closed |
| S-43588 | Test-SV-12289 BT-REL-8 Solo | 2026-12-09 | $80.00 | $4.00 | $84.00 | $0.00 | $84.00 | posted |
| S-43587 | Test-SV-12289 BT-REL-12 Original | 2026-12-09 | $100.00 | $0.00 | $100.00 | $0.00 | $100.00 | posted |
| S-43586 | Test-SV-12289 BT-REL-2 Fleet | 2026-12-09 | $200.00 | $10.00 | $210.00 | $0.00 | $210.00 | posted |
| S-43585 | Test-SV-12289 BT-REL-10 Customer | 2026-12-09 | $80.00 | $4.00 | $84.00 | $0.00 | $84.00 | posted |
| S-43583 | Test-SV-12289 BT-REL-11 Customer | 2026-12-09 | $110.00 | $5.50 | $115.50 | $0.00 | $115.50 | posted |
| S-43582 | Test-SV-12289 BT-S19-4 Fleet | 2026-12-09 | $120.00 | $6.00 | $126.00 | $0.00 | $126.00 | posted |
| S-43577 | Test-SV-12289 BT-REL-10 Customer | 2026-12-09 | $200.00 | $10.00 | $210.00 | $50.00 | $160.00 | partially_paid |
| S-43576 | Test-SV-12289 BT-REL-9 Payer | 2026-12-09 | $100.00 | $5.00 | $105.00 | $0.00 | $105.00 | posted |
| S-43575 | Test-SV-12289 BT-REL-3 Fleet | 2026-12-09 | $300.00 | $15.00 | $315.00 | $0.00 | $315.00 | posted |
| S-43584 | Test-SV-12289 BT-S19-2 Export Customer | 2022-03-03 | $90.00 | $4.50 | $94.50 | $0.00 | $94.50 | posted |
| S-43578 | Test-SV-12289 BT-S19-2 Export Customer | 2022-03-03 | $60.00 | $3.00 | $63.00 | $0.00 | $63.00 | posted |

AccountingHub customers named "Test-SV-12289": 20 (list in `stg/s05/out.json`; the customer list carries no balance field).

## 9. Our own copy of the 9 Dec before files (QA lead: "keep that with you")
Copied 11 Dec 2026 from the other session's record (facts only, Rule 119) into `stg/before-2026-12-09/`: BEFORE-VALUES-2026-12-09.md, the six invoice PDFs (BT-REL-2/3/8a/9/11, BT-S19-4), the export CSV (BT-S19-2, 03/03/2022), the send-window pictures (BT-S9-10, BT-REG-13 ×3), BT-REL-5 asset tab, BT-REL-13 card + Finance tab, BT-REL-10 Finance tabs / Invoices tab / Sales By Customer, BT-REL-11 QB Unexported. QuickBooks pictures are not copied (never committed).

## 10. Readiness — every after-release Staging test and the before data it needs (11 Dec 2026)
| Test | Before data needed | Held | QuickBooks / AccountingHub |
|---|---|---|---|
| 296731 | BT-REL-9 invoice PDF; S2-43576 $105 | PDF §9, values §7 | AH §8 |
| 296748 | BT-S9-10 send window (contacts order) | picture + text §9 | — |
| 296758 | BT-REL-10 WO1/WO2 Finance, credit CM2-4788, Sales By Customer 12/09 (2 sales, $280.00) | pictures §9, values §7 | QB §5–6 (payment $50, S2-43585 + CM-4788), AH §8 |
| 296813 | S2-43583 exactly once in QuickBooks | §5 | QB §5–6, AH §8 |
| 296828 | BT-S19-4 invoice PDF (IBS# 1228904) | PDF §9 | AH §8 (S-43582) |
| 296829, 296847 | BT-S19-2 export CSV 03/03/2022 | CSV §9 | AH §8 (S-43578, S-43584) |
| 296845 | BT-REL-5 asset Work Orders tab | picture §9; S2-43594/43596 §7 | — |
| 296848 | BT-REL-8a invoice PDF, phone (403) 555-0101 | PDF §9; S2-43588 §7 | AH §8 |
| 296849 | S2-43590 $157.50, P2-2591 $25.00 | values in the case + §7 | — |
| 296850 | BT-REL-2 invoice PDF, Invoices tab $210, A/R Aging 12/09 $210 | PDF §9; §7 | AH §8 |
| 296851 | BT-REL-3 invoice PDF ($300 + $15) | PDF §9; S2-43575 §7 | AH §8 |
| 296864 | BT-REG-13 PO / statement / reminder windows | pictures + text §9 | — |
| 309188 | S2-43587 $100.00 unpaid (tax exempt) | §7 | AH §8 |
| 396671 | BT-REL-13 card + Finance tab ($10 deposit) | pictures §9; S2-43599 §7 | — |
No Customer Portal test runs on Staging after the release (the portal tests run on sv12289).

## 11. 15 Dec 2026 — Rule 160 check (QA lead: every test needing before/after data has it from Staging before Bill To lands)
Staging v26.50.1-cfa5025, **still no Bill To** (`billto_on_staging.sh`: bill-to-options 0 / pays-for 0; qb1 control 1 / 1). Sign-in: QA lead's fresh export 15 Dec (the 14 Dec one answered 401 sso_required — read as a dead sign-in, not as missing records).

**A. The 15 release-day tests — files listed on disk and records re-read today (`s03_recheck.mjs`, `s03/out.json`, 05:42 UTC):** all 13 work orders found with the same customer, status and balance as §7 (S2-43575 $315 · 43576 $105 · 43577 $160 · 43583 $115.50 · 43585 $84 · 43586 $210 · 43587 $100 · 43588 $84 · 43590 $157.50 estimate · 43594 $52.50 · 43596 $57.75 · 43599 $42.50 · 43600 $63), none with a Bill To field. Files of §9 present: 6 invoice PDFs, the export CSV, send-window pictures (BT-S9-10, BT-REG-13 ×3), BT-REL-5 asset tab, BT-REL-13 card + Finance tab, BT-REL-10 Finance / Invoices tab / Sales By Customer. **All 15 ready.**

**B. Other run-62 tests that need a Staging "before" (live scan of all 392 tests for "as today / unchanged / before the release / existing …", 44 hits, read one by one):**
| Tests | "As today" behaviour | Before data taken on Staging today | Evidence |
|---|---|---|---|
| 296672 296675 296678 296679 296686 296717 296726 296727 296760 396670 296789 (S6-N1, S11-R1) | an invoiced work order has no Change Customer; Reverse takes the work order back to Complete | S3-43760 ("Test-SV-12289 BT-AT-1 Old", Lethbridge): invoiced → Change Customer arrows **absent** (0), Finance ⋮ menu "Reverse · Issue Credit"; after Reverse → Complete, Change Customer **offered** (1) | `s06/B1-1-invoiced-card.png`, `B1-2-finance-menu.png`, `B1-3-after-reverse-card.png`, `s06/out.json` |
| 296703 296711 (S7-N4) | no Credit Hold banner once invoiced | customer "Test-SV-12289 BT-AT-2 Hold" on Credit Hold: S3-43761 invoiced → **no banner**; S3-43762 Complete → "This customer is on Credit Hold!" (control) | `s06/B2-invoiced.png`, `B2-complete.png` |
| 296729 296907 296914 (S8) | Remit Payment To prints only when the location has a Remit To | every Staging location has a Remit To; Heavy Duty remits to Lethbridge → its invoices print "BILL TO · REMIT PAYMENT TO Staging Lethbridge…" (§s02, 10 Dec); Lethbridge remits to itself → S3-43760 prints **BILL TO only, no Remit Payment To** | `s06/B3-fw-invoice.pdf/.png/.txt`, `s02/` |
| 296757 | Sales By Customer does not take credits off sales | already held: BT-REL-10 credit CM2-4788 + Sales By Customer 9 Dec (2 sales, $280.00) | `before-2026-12-09/p17-sbc/`, `p16/`, §7 |
| 296857 (Out of scope: historical imports unchanged) | an imported historical invoice has no Bill To and keeps its values | Staging had none at Heavy Duty/Lethbridge → imported on screen today: **ZZBT-AT5-0001**, 1 Dec 2026, $210.00, "Test-SV-12289 BT-AT-5 Import", status imported | `s09/BT-AT-5-import.csv`, `s09/1-page.png`…`3-done.png`, `s09/out-readback.json` |
| 296846 (release day Edit Customer) | — | already held (§2, BT-REL-6 Two Lines / One Line) | `s01/` |

Not needing a Staging before: 296689 / 296825-296827 ("existing" = a record made inside the test or the existing export feature); 296799 / 296804 (portal deposit links — they need only Bill To present; verdicts came from sv12289 on 10 Dec, **not** from Staging); Skipped 396664 396665 370913 296805.

**Open check (not a finding yet):** Lethbridge on Staging (remits to itself) prints no Remit Payment To today, while 296729 passed on qb1 with "To this address" printing the location's own details. On qb1, South Dallas (also remits to itself) prints the block on S-20243 but not on S-20304 / S-20244. To be compared on the same location and setting before anything is said.
Tried and not needed: `s07_credit.mjs` (new credit on Staging) stopped at the Pick parts window; 296757 is covered by the BT-REL-10 credit above.
