# Ship To (FM): what the TMS write would change (22 Dec 2026)

**Status: dry run only. Nothing has been written to TMS.** The QA lead must say yes before the write runs. Script: `write_all.py`; run it with `--apply` only after he says yes. Dry-run output: `dryrun-2026-12-22.txt` (12:18 UTC).

**Why the write is needed:** the source check against PRD v33 (22 Dec), plus the staging "before" records and pictures made today. Every staging case now has its pictures (see `../staging-before-2026-12-22/MANIFEST.md`).

**Checks that ran first and passed:**
- Tester-readiness check: 18 cases, 0 hard problems.
- Timing coverage check: PASS against tech plan revision 10 (22 Dec), the newest plan.
- None of the 423 Ship To cases has a result in any of its 24 test runs.

**About this dry run:** this container had no TMS key at 12:17 UTC, so the run used `--offline`. It answers its TMS reads from today's morning reads of the 423 cases and the run items. `--apply` always reads TMS live and takes a fresh before-and-after snapshot.

## The write: 16 updated cases, 2 new cases, 11 pictures, 9 moves

| What the test checks | Case | What changes |
|---|---|---|
| A customer whose own tax is 0% keeps that tax whatever the Ship To | C10006533 | Title, steps and results follow PRD v33's new wording ("keeps their own tax"). |
| A customer with all three tax settings off keeps their own tax at any Ship To | C10006534 | Same PRD v33 rewording. |
| **New:** a taxable fee is still taxed at the customer's own tax when all of the customer's tax settings are off | N1 (in "Ship To and the document's tax") | Built from PRD v33's worked example: a $100 fee with a 5% customer tax gives $5.00 tax. |
| **New:** at a taxed Ship To, a fee keeps its Taxable setting for a customer with all tax settings off | N2 (same folder) | PRD v33: "A fee or discount is taxed or not as set on that fee or discount". |
| Closing Edit Customer without saving drops the change (an added address, a deleted address, Update All, a copy) | C10005532, C10005535, C10005539, C10005649 | "Click Cancel" becomes closing the window with the X and confirming. Edit Customer has no Cancel button. |
| Closing Edit Asset without saving drops Add Address | C10005666 | Same fix. |
| Without a Ship To, an invoice prints as before (modern and legacy design) | C10005785 | Runs on staging: customer "ST-S-10005785 Customer", work order S2-48471, 4 pictures. The sign-in line adds 'Settings → App'. |
| Without a Ship To, a work order's tax and total stay as before | C10005786 | Runs on staging. Work order S2-48477 (Estimate) has one $100.00 part. Picture of its Finance tab: Subtotal $100.00, GST (5%) $5.00, Total $105.00. |
| On release day, existing work orders read "This customer" | C10005787 | Runs on staging: work order S2-48472, with a picture of its Customer card. |
| On release day, no customer has saved Ship To addresses | C10005788 | Runs on staging: customer "ST-S-10005788 Customer" (record only, no picture). |
| On release day, the Sales Tax report's Ship To column is blank | C10005789 | Runs on staging. Two paid invoices, S2-48473 and S2-48474, at $116.03 each. Picture of Reports → Sales Tax Collected for 12/01/2026 to 12/22/2026, searched for "ST-S-10005789". The invoices now say "paid", because the report lists only paid or partly paid invoices. The export file is kept beside the picture. |
| Invoices made before the release never print a Ship To | C10005790 | Runs on staging: invoice of work order S2-48475, with a picture of its PDF. The tester reaches it from the customer page's Invoices tab. |
| Windows outside Ship To keep today's closing behavior (Edit Asset) | C10005797 | Runs on staging: asset "ST-S-10005797 Unit". The picture shows that today the close X shuts Edit Asset at once, with no question. |
| A "This customer" invoice reaches AccountingHub as before | C10005776 | Runs on staging: AccountingHub invoice S-48476, from work order S2-48476, total $116.03. The sign-in line adds the two Accounting rights. |
| Invoices made before the release are not sent to QuickBooks again | C10005772 | Runs on staging: invoice S2-48482 ($116.03, 22 Dec). Picture of it in the QuickBooks company "STAGING Canada": one copy, billing address only. |

**Also in the same write:**
- A new folder "To be Run On Staging" under Ship To. The 9 staging cases move into it: C10005785, C10005786, C10005787, C10005788, C10005789, C10005790, C10005797, C10005776 and C10005772.
- Run 70 "Ship To - Execution": the 2 new cases are added and nothing is removed. The 16 updated cases move to their new version; all of them have no result.
- Every other run keeps its pinned versions and is not touched. That includes run 102 "Demo Day Regression" and the nightly runs.
- The Ship To folder's note changes to "Test cases are current as of 12/22/2026. …"
- Rule 142: every run holding a Ship To case is photographed before and after the write, and the two are compared. Any unintended difference stops the write.

**Not in this write:**
- The two cases waiting on PO question 34 (Edit Work Order removal): C10005546 and C10005547.
- The tech-plan revision 8-10 check's own drafts: 2 changes (C10005613, C10005936) and 15 new cases, in `../techplan-2026-12-22/`. They need their own go-ahead, or they can be merged into this write.
- The look-only result for C10005595 (an address with no country). A customer can still be saved with no Country today: "ST-S-10005595 Shop" was made and kept on staging. That case would move to staging in a later write.

## Applied 22 Dec 2026 12:23-13:03 UTC (with the tech plan rev 8-10 drafts merged)
- 18 cases updated, 17 created (C10007801-C10007817), new folder 10000258 "To be Run On Staging" with 9 cases moved in, 11 pictures,
  run 70 423 -> 440, currency note 12/22/2026. Rule 142: nothing of anyone else's changed. Details: result-2026-12-22.json, readback-2026-12-22.json.
