# Stefan's list for Ship To on Staging (SV-13430, comment 84906, 26 Dec 2026) — release Tuesday 29 Dec
**26 Dec 11:39 UTC: the writing session made 18 tests for his points (10008127-10008144), run them as written.** Each of his points, the tests of run 70 that cover it, and what an extra check (e2e/tests/100-stefan-list.spec.ts, pictures /tmp/claude-0/shipto/stefan) showed on v26.52.3-96e24f7.

| # | His point | Tests | Extra check |
|---|---|---|---|
| 1a | QuickBooks: an invoice with a Ship To shows the shipping address | 10005761, 10005770, 10007831, 10007836 | |
| 1b | US: a credit with $0 tax and a Ship To adds no tax, same total | none exactly (10007832/33 have tax) | s11/s12 made and sent, to be read in QuickBooks |
| 1c | US: a part sale credit with tax and no Ship To matches ShopView | 10007842 | |
| 2a | Change Customer, default / no default / its tax deleted | 10005692, 10005693, 10006554 | s1 OK: address changes, tax goes to the location's |
| 2b | Save while the Google address is loading | none | s2 OK: waits, whole address saved |
| 2c | A Quebec address keeps its province | none | s3 OK from Google ("Quebec" typed in the list without the accent finds nothing: look at it) |
| 2d | "v2a3c3" + Save straight away keeps the picked tax | none | s4 OK: V2A 3C3, tax kept |
| 2e | Delete a default address; delete one already deleted elsewhere | 10005722, 10007808 | s5 OK: message "'Ship To address' was not found." |
| 2f | Use This Customer on a work order | 10005583-10005585 | |
| 3a | Update All after changing a tax, old tax deleted too | 10005718, 10005719 | s6 OK: work order and part sale get the new tax |
| 3b | Asset window from a Counter Sale: no Ship To field | 10008141 | |
| 3c | VIN split: the asset keeps its Ship To | none | s8 OK: "New Asset File" keeps it |
| 3d | Create Invoice before the Ship To save has finished | 10006550, 10007804, 10007817, 10007818, 10007828 | |
| 3e | Part sales with a Ship To: split, reverse, reissue | 10005697 (split) | s9 OK: second invoice prints the new address |
| 4a | Prints and history | sections 11, 05 | |
| 4b | Sales tax report column, sorting, CSV | 10005755-10005758 | |
| 4c | Invoice in the customer portal | 10005777-10005779 | |
| 5 | A customer without Ship To: create, invoice, print, sync | 10005766, 10007840-10007846, release-day 10005786.. | s10 OK: no Ship To box printed, sent to QuickBooks |
