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
- **BT-S19-4 (10000857):** kept on hold with its reason: staging is not connected to IBS (QA lead: "Keep it blocked with the reason why"). **Superseded 10 Dec — see the re-check below: the IBS number prints without the connection.**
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

## Round 2 (9 Dec 2026, evening)

Staging build **v26.48.3-12d4bd9**, checked at the start (`p32/`, 19:58 UTC) and at the end (`p35/`, 20:47 UTC): **Bill To still not on staging**
("Bill Invoices To" absent on a customer page, no "Bill To" on a work order card). Shared Admin at **Staging Heavy Duty - 9919** throughout
(another session moved it to "Staging Lethbridge - 4310" once before the start; the lib put it back; it ends on 9919). Records: `records-round2.json`;
run script `p34_round2.mjs` (dumps in `p34/`); survey `p33_survey.mjs`. **No email was sent**: every email window was closed with its cross.
Contact email addresses are example.com test addresses.

| Test (TMS) | Record | Before value (9 Dec 2026, staging) | Evidence |
|---|---|---|---|
| 10005947 BT-REL-13 | Customer "Test-SV-12289 BT-REL-13 Solo", (403) 555 - 0413, bills itself (no "Bill Invoices To" on this build); contacts "Test-SV-12289 BT-REL-13 Contact 1" (test-sv12289-bt-rel-13-c1@example.com), "Test-SV-12289 BT-REL-13 Contact 2" (…-c2@example.com) | Work order **S2-43599** (asset "TEST-SV-12289 BT-REL-13 UNIT"), contact Contact 1, status **Approved** (one line, Line Approved, $50.00), estimate EST-S2-43599; deposit via Finance tab → Add Deposit → Create Deposit: Payment Method Cash, Deposit Amount 10.00, Reference Number Test-SV12289-REL13, Memo "Test-SV-12289 BT-REL-13 deposit" → Record Deposit ("A deposit was created"); Finance tab lists "(Deposit) Dec 9, 2026 - Cash $10.00". Customer card: "Change Customer" (two arrows) **disabled**, tip "Cannot change customer while deposits exist" | `BT-REL-13-customer-card-before.png` + `.txt`, `BT-REL-13-finance-tab-before.png`, `p34/02-rel13-finance-after-deposit.png` |
| 10005180 BT-S9-10 *(Vladimir's — not written)* | Customer "Test-SV-12289 BT-S9-10 Solo", (403) 555 - 0910, bills itself; contacts added in this order: "Zack Young BT-S9-10" (test-sv12289-bt-s9-10-zack@example.com), then "Bella Baker BT-S9-10" (…-bella@example.com) | Work order **S2-43600** (asset contact Zack Young), invoiced: **INV-S2-43600**, Dec 9, 2026, total **$63.00**, unpaid. Invoice email window (Finance tab → envelope "Send Email"), title "Sending invoice": lists Bella Baker BT-S9-10 first (**not ticked**), Zack Young BT-S9-10 second (**ticked**) | `BT-S9-10-invoice-email-window-before.png` + `.txt` |
| 10005354 BT-REG-13 | Vendor "Test-SV-12289 BT-REG-13 Vendor" (Taxes "E2E FM GST 5", Credit term COD), contact "Test-SV-12289 BT-REG-13 Vendor Contact" (test-sv12289-bt-reg-13-vendor@example.com; Title "Test-SV-12289 Parts", Department Preferred) | Purchase order **I2-1652** (Parts → Purchase Orders; one part 1616-12-12, qty 1, $10.00, Ordered). Email window (envelope "Send Email" on the order), title "Sending Purchase Order": the vendor contact listed and ticked; body "Please find your attached purchase order I-1652." | `BT-REG-13-purchase-order-email-window-before.png` + `.txt` |
| 10005354 BT-REG-13 | Customer "Test-SV-12289 BT-REG-13 Customer", (403) 555 - 0513; contact "Test-SV-12289 BT-REG-13 Contact" (test-sv12289-bt-reg-13-customer@example.com) | Work order **S2-43601** invoiced: **INV-S2-43601**, Dec 9, 2026, total **$73.50**, unpaid. Statement window (customer → Invoices tab → envelope "Email statement"), title "Sending statement": the contact listed and ticked | `BT-REG-13-statement-email-window-before.png` + `.txt`, `p34/` invoices-tab dump |
| 10005354 BT-REG-13 | Asset "TEST-SV-12289 BT-REG-13 UNIT" enrolled (asset → Maintenance tab → "Enroll in Schedule") in schedule **"3sta"** (service "300k", At 300,000 mileage · Every 6 months, due Jun 9, 2027, "Calendar · needs mileage reading") | Reminder window (Customers → "Maintenance reminders" → Search "BT-REG-13" → "Clear all filters" (the default tiles hide a Jun 2027 due date) → the row's phone button → "Send reminder"), title "Sending Maintenance reminder": the contact listed and ticked; table Unit / Service / Status = TEST-SV-12289 BT-REG-13 UNIT / 300k / Coming up | `BT-REG-13-reminder-email-window-before.png` + `.txt`, `p34/10-reg13-worklist-contact-card.png` |

Where the windows open was found in the staging code (develop at `12d4bd9`, finding aid only) and confirmed on screen: "reminder" on this build
is the **maintenance reminder** (the only reminder email window in the app; there is no payment-reminder window).

Leftovers on staging (throwaway, all named Test-SV-12289): none extra — the first BT-REG-13 run's work order S2-43601 was reused after its
New Line window picked a canned title; the vendor's first save failed on the required Taxes field and was redone.

**TMS (write log `write-log-round2.jsonl`, writer `round2_tms.py`):**
- **10005947** — preconditions (plus "Attached pictures" kept byte for byte), step 1's click route, AUTOMATION line → HOLD (staging before/after). v3 → **v4**, HTTP 200, read back equal; run 62 moved to v4.
- **10005354** — preconditions and steps rewritten (before = the three saved screenshots, after = staging once Bill To arrives); in Expected only "the production screenshot" → "the before-release screenshot" (steps 3, 7, 11) and the AUTOMATION line. v2 → **v3**, HTTP 200; read back equal after HTML unescaping (TMS stores "@" as `&#64;`); run 62 moved to v3. Title and the earlier "Partly checked … production side" line left as they were.
- **10005180** — created by Vladimir Tomovic (TMS user 2): **not written** (Rule 38); its staging records are above for the QA lead.

## QuickBooks side, received 10 Dec 2026 (ChatGPT capture in the QA lead's package; checked by Claude against its screenshots)

Package files (text + the five Bill To screenshots, which show no personal details): `chatgpt-qb-2026-12-10/`.
- Company check: sandbox.qbo.intuit.com, company **STAGING Canada**; S2-42835 found, $316.05; P2-2515 found, $105.00 (screenshots BT-01, BT-02).
- **C10000846 (BT-REL-11) — QuickBooks copy before the release** (captured 10 Dec 2026 04:16 UTC; staging then had no Bill To code — builds
  v26.48.3-a6f7622 and -12d4bd9 checked in the product code): exactly **one** invoice S2-43583 (search "1 - 1 of 1 Items", BT-03), QuickBooks
  transaction **3635**; customer "Test-SV-12289 BT-REL-11 Customer"; invoice date 09/12/2026 (day/month), due 09/12/2026; terms COD; lines
  $0.00 + $110.00, GST $5.50, total **$115.50**, balance due $115.50 (BT-04); **Location "Staging Lethbridge - 4310"** (BT-04, BT-05 — the
  invoice was made at Staging Heavy Duty - 9919, its number starts S2; QuickBooks' Location field still reads Lethbridge — recorded as a
  before value, not explained); Audit history: **one entry, "Added", Dec 9, 2026 10:58 p.m. PKT = 17:58:31 UTC** (BT-05; search "Last modified
  date" 2026-12-09T17:58:31…Z). That entry is Claude's re-send: `p24_export.mjs` pressed Export and its log was written at 17:58:59 UTC.
- Written into C10000846 (version 9 → 10, read back equal, run 62 moved): the values above, the QuickBooks route (sandbox host, "Choose your
  company" link, company check) and the search/Audit history route; marker back to the standard release-day hold. Log:
  `write-log-qb-2026-12-10.jsonl`.
- Pending: the after-release QuickBooks read (ChatGPT JOB D) once Bill To is on staging; Claude records the ShopView side and the served build.

Coverage re-check 10 Dec 2026 (all 385 Bill To tests read fresh): 12 tests mention QuickBooks; only C10000846 runs on staging. The other 11
(C10000841–845, C10000847, C10001745, C10005346–348, Vladimir's C10005189) run on the Bill To QA site (company QA 1 CA). The 23 other
staging-only Bill To tests (portal, release-day) involve no QuickBooks.

## 10 Dec 2026 — the QA lead's answers written in (`fix_1210_answers.py`, log `write-log-answers-2026-12-10.jsonl`; all read back equal; run 62 moved)
- **1 "a":** the nine QuickBooks tests that named only the Bill To QA site's company (C10000841–C10000844, C10000847, C10001745,
  C10005346–C10005348) now also say how to run on staging after the release: location "Staging Heavy Duty - 9919", QuickBooks sandbox
  company "STAGING Canada", same company check as C10000846 (S2-42835 = $316.05). Nothing else changed in them.
- **2 "Move if that makes the test runnable":** Vladimir's C10005180 (BT-S9-10) — the "Vladimir's — not written" row above is now written. It
  compared production with staging; production is not a test environment and runs no Bill To build, so it could not run as written. It
  now runs on staging after the release against the before-release screenshot taken here on 9 Dec (S2-43600, `BT-S9-10-invoice-email-window-before.png`):
  6 steps; the expected substance kept (same contacts ticked as before); title "…before and after the release"; his attached example
  picture kept and labelled as an example for another customer; marker = the standard release-day hold. Folder unchanged.
- **3 "change it if that makes the test runnable":** C10005354 steps 2, 6 and 10 (close the before-release screenshot) now expect "The
  screenshot closes." instead of "The window closes and nothing is sent."
- `check_tester_runnable.py` on all eleven: PASS.

## 10 Dec 2026 — full re-check of every before value on staging (QA lead: "we have only one shot … We dont have margin of error")

All reads were read-only, signed in as the shared Admin at Staging Heavy Duty - 9919; staging still runs **v26.48.3-12d4bd9** (no Bill
To). Scripts: `p16_readback.mjs`, `p37_recheck.mjs`, `p22_invtab.mjs`, `p17_reports.mjs`, `p23_qb.mjs`, `p38_ibs_list.mjs`,
`p39_customer_fields.mjs`, `p41_qb_unexported.mjs`, `p42_last_reads.mjs`, `p46_tax.mjs` (outputs kept in the session scratchpad, not
committed: they list other customers). **Result: every before value the release-day tests name is still exactly as taken on 9 Dec.**

| What | 10 Dec reading | Same as 9 Dec? |
|---|---|---|
| 14 work orders' Finance tabs (invoice number, date, total) | unchanged; S2-43591 shows today's date only because it is not invoiced | yes |
| Customers' Invoices tabs: REL-2 $210.00 Unpaid · REL-12 Original $100.00 Unpaid · REL-10 credit CM2-4788 -$84.00 Unapplied | same | yes |
| Sales By Customer, REL-10, Custom 12/09/2026: 2 sales, $280.00, margin $277.12 | same | yes |
| A/R Aging, REL-2 $210.00 | as of 12/10 the $210.00 sits in 1-30 Days (one day older); C10000878 pins "As of: 12/09/2026", where it is Current | yes (date pinned) |
| Invoice export 03/03/2022 | identical file (15 columns, 4 rows) | yes |
| QB Unexported, all 4,946 rows read: our 12 rows (11 invoices + DEP-4878) still waiting; S2-43583 gone (re-sent on 9 Dec, recorded above) | same | yes |
| Phones: REL-8 (403) 555 - 0101 · REL-9 (403) 555 - 0309 · REL-2 (403) 555 - 0302; S19-4 IBS 1228904; REL-12 Original Taxes "Exempt" | same | yes |
| REG-13 asset Maintenance tab: "3sta", service "300k", At 300,000 mileage · Every 6 months, due Jun 9, 2027, "Calendar · needs mileage reading" | same | yes |
| Contacts (S9-10 Zack Young / Bella Baker, REL-13, REG-13 and its vendor), PO I2-1652 $10.00, part sale P2-2591 $26.25, S2-43599 deposit $10.00 | same | yes |
| Settings → Invoice: "Legacy invoice layout" off (modern design) | same | yes |
| QuickBooks copy of S2-43583 in STAGING Canada | taken 10 Dec (`chatgpt-qb-2026-12-10/`) | — |

**IBS (QA lead: "IBS is anabled on staging, you need to find the customers having it in their profile"):** Settings → IBS is still not
set up on staging (not connected), and 240 of 5,646 staging customers carry an IBS number on their profile. Our own 9 Dec PDF of
S2-43582 printed "(IBS#: 1228904)" with no connection, so the number prints from the customer's "IBS" field alone. C10000857 corrected
(`fix_1210_ibs_857.py`, log `write-log-ibs-2026-12-10.jsonl`, v9 → v10, read back equal, run 62 moved, results guard 0 problems):
precondition no longer says it is blocked until IBS is connected; the new number is named (1228905, used by no staging customer on
10 Dec); marker = the standard release-day hold. Steps and expected wording unchanged.

**Customer portal (routes seen 10 Dec, read-only):** staff open the portal from the avatar menu → "Customer Portal New"; deposit links
are made on a work order's Finance tab → "Add Deposit" → "Create Deposit" window → "Collect In Portal"; the portal sign-in page asks for
"Email address" and "Password" (or "Continue with Google"); the portal's Contacts page lists every Test-SV-12289 contact as "Inactive"
with no invite or password button, and the app's contact window has "Customer Portal Access" (needs a valid email). How a contact gets
its password (by email, most likely) is not yet seen. These tests make their data after the release, so no before value is at risk.
