# Ship To (FM): what the TMS write would change (22 Dec 2026)

**Status: dry run only. Nothing has been written to TMS.** The write needs the QA lead's go-ahead. Script: `write_all.py` (run it with `--apply` only after he says yes). Dry-run output: `dryrun-2026-12-22.txt`.

**Why:** the source check against PRD v33 (22 Dec), plus the staging "before" records and pictures made today (`../staging-before-2026-12-22/MANIFEST.md`).

**Checks that ran first and passed:** tester-readiness check, 0 hard problems; timing coverage check, PASS. None of the 423 Ship To cases has a result in any of its 24 test runs.

## Ready to write now: 10 updated cases, 2 new cases

| What the test checks | Case | What changes |
|---|---|---|
| A customer whose own tax is 0% keeps that tax whatever the Ship To | C10006533 | Title, steps and results follow PRD v33's new wording ("keeps their own tax"). |
| A customer with all three tax settings off keeps their own tax at any Ship To | C10006534 | Same PRD v33 rewording. |
| **New:** a taxable fee is still taxed at the customer's own tax when all of the customer's tax settings are off | N1 (new, in "Ship To and the document's tax") | Built from PRD v33's own worked example ($100 fee, 5% customer tax, 0% Ship To tax: tax $5.00). |
| **New:** at a taxed Ship To, a fee keeps its Taxable setting for a customer with all tax settings off | N2 (new, same folder) | PRD v33: "A fee or discount is taxed or not as set on that fee or discount". |
| Edit Customer, closed without saving, drops: an added address, a deleted address, Update All, a copy | C10005532, C10005535, C10005539, C10005649 | "Click Cancel" becomes closing the window with the X and confirming. The Edit Customer window has no Cancel button. |
| Edit Asset, closed without saving, drops Add Address | C10005666 | Same fix. The Edit Asset window has no Cancel button either. |
| Without a Ship To, an invoice prints as it did before Ship To (modern and legacy design) | C10005785 | Both sides now run on staging. The case names its staging records: customer "ST-S-10005785 Customer" and work order S2-48471. It gets 4 "before" pictures (the work order, and the invoice PDF in both designs). The sign-in line adds 'Settings → App', which the design setting needs. |
| On release day, no customer has saved Ship To addresses | C10005788 | Runs on staging against customer "ST-S-10005788 Customer", made there today. Record only, no picture. |
| Invoices made before the release never print a Ship To | C10005790 | Runs on staging against invoice INV-S2-48475 ("ST-S-10005790 Customer"), with a "before" picture of its PDF. The tester has no work-order rights, so the case reaches the invoice from the customer page's Invoices tab. |

**Also in the same write:**
- A new folder "To be Run On Staging" under Ship To. C10005785, C10005788 and C10005790 move into it.
- Run 70 "Ship To - Execution": the 2 new cases are added; nothing is removed. The 10 updated cases move to their new version. All of them have no result and are Untested.
- Every other run keeps its pinned case versions and is not touched: run 102 "Demo Day Regression", the nightly runs, and the rest.
- The Ship To folder's note changes to: "Test cases are current as of 12/22/2026. …"
- Rule 142: everything is photographed before and after (every run holding a Ship To case, including run 102 and the nightly runs) and compared. Any difference the write did not intend stops it.

## Held back by the script: 6 staging cases (written once their staging pictures exist)

| What the test checks | Case | Still missing |
|---|---|---|
| Without a Ship To, a work order's tax and total stay as before | C10005786 | Picture of the Finance tab of work order S2-48477. The work order is made. |
| On release day, existing work orders read "This customer" | C10005787 | Picture of work order S2-48472's Customer card. The work order is made. |
| On release day, the Sales Tax report's Ship To column is blank | C10005789 | Picture of the report and its export file, for 12/01/2026 to 12/22/2026, searched for "ST-S-10005789". Invoices INV-S2-48473 and INV-S2-48474 are made. |
| Windows outside Ship To keep today's closing behavior (Edit Asset) | C10005797 | Picture of closing Edit Asset for asset "ST-S-10005797 Unit". The asset is made. |
| A "This customer" invoice reaches AccountingHub as before | C10005776 | Picture of invoice INV-S2-48476 in AccountingHub. The invoice is made. The sign-in line adds 'Accounting → Page Access' and 'Accounting Sales → View'. |
| Invoices made before the release are not sent to QuickBooks again | C10005772 | The QA lead's go-ahead to make an invoice at Staging Heavy Duty - 9919, which is linked to the QuickBooks sandbox "STAGING Canada". Then a picture of it in QuickBooks. |

**Not in this write:** the two cases waiting on PO question 34 (Edit Work Order removal) are not touched: C10005546 and C10005547.
