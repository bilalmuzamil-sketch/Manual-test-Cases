# Ship To: Stefan Mitrovic's test list (SV-13430 comment 84906, 26 Dec 2026) against our tests

The 18 new tests are in the TMS folder "Stefan's check list" (10000265).

Compared with the 506 live tests of run 70 and PRD v42. 18 tests created 26 Dec 2026, no existing test changed. Counter Sale asset window: the PRD does not mention it; the expected result follows S1-N2 and the comment.

| What the comment asks for | Tests that already covered it | New tests |
|---|---|---|
| 1 QuickBooks: an invoice with a Ship To shows the shipping address | C10005761, C10007831, C10005770, C10007836 |  |
| 1 QuickBooks: US credit with $0 tax and a Ship To, no tax added |  | [C10008127](https://tms.shopview.com/cases/10008127), [C10008128](https://tms.shopview.com/cases/10008128), [C10008129](https://tms.shopview.com/cases/10008129) (Canada) |
| 1 QuickBooks: US part sale credit with tax and no Ship To | C10007842 (staging, 5% rate) | [C10008130](https://tms.shopview.com/cases/10008130) (12%, so a tax QuickBooks worked out itself would show) |
| 2 Change Customer with and without a default Ship To | C10005692, C10005693, C10005918, C10006544 |  |
| 2 Change Customer when the default address's tax was deleted |  | [C10008131](https://tms.shopview.com/cases/10008131) |
| 2 Save while the Google address is loading |  | [C10008132](https://tms.shopview.com/cases/10008132), [C10008133](https://tms.shopview.com/cases/10008133) |
| 2 A Quebec address keeps its province |  | [C10008134](https://tms.shopview.com/cases/10008134), [C10008135](https://tms.shopview.com/cases/10008135) |
| 2 Postal code v2a3c3 then Save: the tax stays |  | [C10008136](https://tms.shopview.com/cases/10008136), [C10008137](https://tms.shopview.com/cases/10008137) |
| 2 Delete a default address | C10005722, C10005536, C10005617 |  |
| 2 Delete an address already deleted by somebody else |  | [C10008138](https://tms.shopview.com/cases/10008138), [C10008139](https://tms.shopview.com/cases/10008139) |
| 2 "Use This Customer" on a work order | C10005585, C10005583, C10005584 |  |
| 3 Update All after changing an address's tax | C10005718, C10005719, C10005714 |  |
| 3 Update All when the old tax was deleted |  | [C10008140](https://tms.shopview.com/cases/10008140) |
| 3 Asset window on Counter Sale shows no Ship To |  | [C10008141](https://tms.shopview.com/cases/10008141) |
| 3 VIN split keeps the asset's Ship To |  | [C10008142](https://tms.shopview.com/cases/10008142) |
| 3 Create Invoice before the Ship To save has finished | C10006550, C10007804, C10007817 |  |
| 3 Part sale split | C10005697 | [C10008144](https://tms.shopview.com/cases/10008144) (its tax too) |
| 3 Part sale reverse and invoice again |  | [C10008143](https://tms.shopview.com/cases/10008143) |
| 4 Prints and history of work orders, estimates, invoices | C10005727 to C10005749, C10005623, C10005624, C10007803, C10007813, C10007830, C10007885, C10005720, C10005752, C10005754 |  |
| 4 Sales tax report: column, sorting, CSV | C10005755, C10005756, C10005757, C10005758, C10005760, C10006561 |  |
| 4 Invoice in the customer portal | C10005777, C10005778, C10005779 |  |
| 5 Customers who don't use Ship To | C10005785, C10005786, C10005790, C10005743, C10007840 to C10007846, C10005766, C10007835 |  |
