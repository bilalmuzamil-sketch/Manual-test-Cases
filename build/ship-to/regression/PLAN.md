# Ship To: regression check before the release of Tue 29 Dec 2026

**Order (QA lead, 26 Dec 2026):** "Also test this once you are done with everything" (regression watch list page) and "don't fully trust that document it loght be wrong too but i jeed to.make sure that we catch the regression before the release".
**Sites:** Production https://app.shopview.com v26.52.3-937bb3e (no Ship To) against Staging v26.52.3-6122ad8 (Ship To). Same steps, same hour, both on screen (Rules 121/143).
**Own risk list:** the 130 existing files changed by the merge of Ship To (`git diff 7c7f48406 96e24f753` in ShopView/shopview). The page is only a lead.

| # | Area (files changed) | Page card | Already proved on Staging today | To do on both sites |
|---|---|---|---|---|
| A | Create + REVERSE invoice (InvoiceReversalService, rewritten end part) for work order, part sale, with payment, deposit, credit | c1, c3 | invoice text same (10005785) | full cycle, totals, status, log |
| B | Tax: default, by hand, tax-free customer, change customer (WorkOrderTaxCalculator, TaxService, WorkOrderCustomerChanger) | c1 | old estimate unchanged (10005786) | all, with no Ship To |
| C | Bill To change, then invoice (ChangeBillToCommandHandler, Invoice.vue lock) + no-charge/internal job | c2 | - | change + invoice at once |
| D | Part sale list / page / invoice totals (DoctrinePartSaleListPricingPreloader) with returned part, Counter Sale | c4 | 10007842 | all |
| E | Prints: invoice, estimate, credit, no charge, older layout, several at once, Print Work Order | c5 | 10005785, 5747, 5748 | rest |
| F | Address suggestions picked (autocomplete.ts, rewritten): New/Edit Customer, New Vendor, Edit Location | c6 | - | all |
| G | Asset window: new, edit, VIN change, move, merge, Add To Customer (Vehicles Change/Merge handlers, VehicleDialog) | c7 | 10005675, 10007903, 10007907 | all without Ship To |
| H | Customer window: new, edit, every field kept, close question, delete (CustomerDialog, ChangeCommandHandler, Delete) | c7 | - | all |
| I | Open API: customer change, job read/write | c8 | 10005780/781, 10007824 | answers side by side |
| J | Delete work order (with inspection), part sale, tax; split part sale and work order | c10 | 10005696.., 10007807.. | on screen |
| K | Phone view: work order, part sale | c9 | - | both |
| L | Shared fields: Country, tax list, Select in other windows (vendor, location, staff) | - | 10005791-796 | look + type |
| M | Reports: Sales Tax Collected + export; statement; work order log; asset tab lists | - | 10005789, 10005747 | totals same shape |
| N | QuickBooks with no Ship To, US + Canada: invoice, payment, credit, reverse | c3 | 10005774/775, 10007841-846 | reverse |
| O | E-mail with the invoice attached; portal invoice without Ship To | list | 10005777 | both |
| P | Speed: Edit Customer save, work order open, part sale list | list | - | time both |

Results: `RESULTS.md` in this folder + the page's own answers (A bug found, B works fine, C couldn't check).
