# Credit Terms — "before" values taken on staging (Rule 121), 3 Dec 2026

Staging build **v26.48.2-9194140**, which does **not** contain Credit Terms yet (checked: no `credit-terms` code at that commit).
Signed in as the shared Admin at **Staging Heavy Duty - 9919** (location unchanged at the end). All records are throwaway, named ZZAUTOTEST SV-11638.
Screenshots: the `.png` next to each capture in `b01/`–`b11/`. Record list: `records.json`.

| Test | Record | Before value (3 Dec 2026, staging) | Evidence |
|---|---|---|---|
| C724041 | Customer "Test-SV-11638 Prepaid Customer" (made by contacts import with credit term text "Prepaid") | Edit Customer shows Credit Terms "Prepaid" | `b07/` |
| C724041 | Invoice INV-S2-43182 (work order S2-43182) | Invoice Date Oct 5, 2026 · Terms Prepaid · **Due date Oct 5, 2026 = date A** | `b10/01-oct5-invoice.png` |
| C724041 | Work order 1 = S2-43180 | Complete, not invoiced | `b08/` |
| C724087 | Customer A "Test-SV-11638 Customer A" | Net 30 · Credit Limit $750.00 (read in Edit Customer; staging's customer card does not show them yet) | `b12/01-customerA-edit-customer.png` |
| C724087 | Vendor A "Test-SV-11638 Vendor A" | Net 45 · Credit Limit $1,500.00 (Edit Vendor) | `b03/04-vendorA-edit-readback.png`, log `logs/b03.log` |
| C724087 | Invoice A INV-S2-43178 (work order S2-43178, customer A) | Invoice Date Dec 3, 2026 · Terms Net 30 · Due date Jan 2, 2027 | `b04/01-wo-x.png` |
| C724087 | Vendor invoice A "Test-SV11638-A" (purchase order I2-1648, vendor A) | Invoice date Dec 3, 2026 · Due date Jan 17, 2027 | `b04/02-billA-page.png` |
| C724092 | Customer "Test-SV-11638 COD Customer" | COD · Credit Limit $1,000.00 (Edit Customer) | `b12/02-codCustomer-edit-customer.png` |
| C724099 | QB Unexported report (Reports → QB Unexported) | Customers (3867) · Vendors (959) · Journal Entries (104); first page of each captured | `b11/` |
| C724099 | QuickBooks Online invoice list | **Not taken here** — handed to ChatGPT: `HANDOFF-CHATGPT-QUICKBOOKS.md` | — |

Other records left on the Prepaid customer: work order S2-43181 (complete, not invoiced: its Oct 5 invoice was reversed by mistake
while checking a misread capture) and an empty open work order (no lines; a stalled run; deleting it did not go through).
Staging is shared and busy: the QB Unexported counts move all day with other people's work, so the after-check compares the
records that were there, not only the totals.

**Renamed the same day (QA lead: name everything after the QA branch code):** every record above was renamed from "CT-R121" to
"SV-11638" (vendor invoice "ZZAUTO-CT121-A" → "Test-SV11638-A"); terms, limits, dates and invoice numbers unchanged — read back in
`b13/` and `b14/`. The Prepaid customer's Credit Limit reads 0.00 after the rename save (not used by its test).

**Renamed again the same day (QA lead: names are "Test-{{Branchcode}}", replacing ZZAUTOTEST):** "ZZAUTOTEST SV-11638 …" → "Test-SV-11638 …",
vendor invoice → "Test-SV11638-A"; terms, limits, dates and invoice numbers unchanged — read back in `b15/` and `b16/`.

## QuickBooks side, received 10 Dec 2026 (ChatGPT, in the QA lead's package) — C724099

- Before capture: 4 Dec 2026, STAGING Canada (sandbox), staging build **v26.48.2-6dd4047 — no Credit Terms code** (checked in the product code;
  v26.48.2-6004479 of 7 Dec has it), so it is a genuine "before": 1,119 invoices, newest 20 by invoice date with Audit Log times, plus the QB
  Unexported first 20 rows per tab: `chatgpt-qb-2026-12-10/QB-BEFORE-CAPTURE-2026-12-04.txt`.
- After capture (7 Dec): `chatgpt-qb-2026-12-10/QB-POST-RELEASE-EVIDENCE-2026-12-07.txt` — ChatGPT's verdict **Blocked** only because S2-43180
  was created, deleted and re-created in QuickBooks on 7 Dec. **ShopView explains it (Claude, 10 Dec):** S2-43180's Work Order Log shows the
  shared Admin user — Invoice created Dec 7 02:22 AM, Invoice reversed 02:23 AM, Invoice created 02:51 AM (Mountain time = 09:22, 09:23, 09:51
  UTC = 2:22, 2:23, 2:51 p.m. PKT) — a person's actions, not the release: `chatgpt-qb-2026-12-10/S2-43180-work-order-log-2026-12-10.txt`.
  The test result itself is the QA lead's to record (this lane does not record results).
- C724099 updated (version 8 → 9, read back equal, runs 59 and 8 moved): QuickBooks company and route, the capture file, and the S2-43180 fact.
