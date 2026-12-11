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
