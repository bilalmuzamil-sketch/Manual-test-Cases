# Ship To - change list from Chris's answers 40-49, PRD Review 13/15/16 and PRD v37 (23 Dec 2026)

Status: WRITTEN to TMS 23 Dec 2026 14:14 UTC (QA lead: "Yes, do all three for Ship To"). New ids: V37-1 = C10007889, V37-2 = C10007890, V37-3 = C10007891, V37-4 = C10007892, V37-5 = C10007893, V37-6 = C10007894, V37-7 = C10007895, V37-8 = C10007896, V37-9 = C10007897, V37-10 = C10007898, V37-11 = C10007899, V37-12 = C10007900, V37-13 = C10007901, V37-14 = C10007902, V37-15 = C10007903, V37-16 = C10007904, V37-17 = C10007905, V37-18 = C10007906. Drafts: DRAFTS-V37.json. Live tests read fresh at 14:00 UTC (477; tms-live-2026-12-23b.json).

## Changed (7)
- [C10007827](https://tms.shopview.com/cases/10007827) With no internet, Create Invoice after a Ship To change says why -> With no internet, Create Invoice after a Ship To change says why. It was waiting for question 40. Chris answered: the message shows from Create Invoice too. The hold comes off and the first steps now match the page. Next build needed: yes.
- [C10005674](https://tms.shopview.com/cases/10005674) Merge on the asset page keeps the kept asset's Ship To -> The asset page offers no Merge. The test pressed a Merge button on the asset page. Chris confirmed there is none (question 45), so the test now checks exactly that. Next build needed: no. Moves back from 'Not available on build'.
- [C10005675](https://tms.shopview.com/cases/10005675) Merge into an asset with no Ship To takes the merged asset's -> A VIN merge gives the kept asset the edited asset's Ship To when it has none. The rule stays, but the only way to merge is a VIN change (question 45). No other test covers the kept asset having no Ship To, so I rewrote it instead of deleting it. Next build needed: no. Moves back from 'Not available on build'.
- [C10005699](https://tms.shopview.com/cases/10005699) Change Customer on an invoiced work order keeps its Ship To -> An invoiced work order has no Change Customer until its invoice is reversed. The test pressed Change Customer on an invoiced work order. Chris confirmed the button is not there and staff reverse the invoice first (question 44). Next build needed: no. Moves back from 'Not available on build'.
- [C10005767](https://tms.shopview.com/cases/10005767) In the US QuickBooks keeps ShopView's tax total and only splits it -> In the US QuickBooks keeps ShopView's tax total and only splits it. Chris rewrote this rule (questions 43 and PRD review 15): what QuickBooks does depends on which QuickBooks tax the ShopView tax is matched to. The test did not say which one to match, and its reason was the old rule. Next build needed: no.
- [C10005768](https://tms.shopview.com/cases/10005768) In a US state with no tax collected ShopView's tax total stays -> In a US state with no tax collected ShopView's tax total stays. Chris rewrote this rule (questions 43 and PRD review 15): what QuickBooks does depends on which QuickBooks tax the ShopView tax is matched to. With the tax matched to the "California" rate, this test would fail although the app is right. Next build needed: no.
- [C10007835](https://tms.shopview.com/cases/10007835) In the US an invoice with This customer keeps ShopView's tax total -> In the US an invoice with This customer keeps ShopView's tax total. Chris rewrote this rule (questions 43 and PRD review 15): what QuickBooks does depends on which QuickBooks tax the ShopView tax is matched to. With no Ship To, QuickBooks picks the address itself; it does not always use the customer's. Next build needed: no.

## New (18)
- V37-1: Two suites in the same building can both be saved (SV-13629 (S3-N3 S3-N4)). New rule: Address 2 now counts, so two suites in one building are two addresses. Next build needed: yes.
- V37-2: The same suite in the same building is refused, however it is typed (SV-13629 (S3-N3 S3-N4)). The other half of the new rule: the same suite is still refused, and an empty Address 2 counts as different. Next build needed: yes.
- V37-3: A one-off address in another suite is accepted on a work order (SV-13631 (S5-R10)). Same new rule for an address used on one work order only. Next build needed: yes.
- V37-4: Another customer's address in a different suite is still suggested (SV-13632 (S6-N1)). Suggestions use the same rule, so a different suite must not disappear from the list. Next build needed: yes.
- V37-5: An address can't be edited onto another saved one, but another suite is fine (SV-13629 (S3-N3)). No test checked this rule in Edit Address at all, so I closed that gap together with the new suite rule. Next build needed: yes.
- V37-6: Edit Address shows the Used before hint for the same street too (SV-13630 (S4-R3 S4-R2)). Question 46: the gray line also shows when the earlier work order was at the same street. Next build needed: yes.
- V37-7: The Used before hint appears once the user picks another tax (SV-13630 (S4-R3 S4-R2)). Question 49: the line is hidden only while the tax the app chose is still selected. Next build needed: yes.
- V37-8: A tax picked before typing the address stays, and the hint shows (SV-13630 (S4-R2 S4-R3)). Same rule from the other side: the user picks first, so nothing is pre-selected and the line must show. Next build needed: yes.
- V37-9: Create Invoice shows why no invoice was made when the Ship To did not save (SV-13631 (S5-E3)). Question 40: this message now also shows from Create Invoice, not only from Continue. Next build needed: yes.
- V37-10: With no internet, Create Invoice on a part sale says why (SV-13631 (S5-E3)). Question 40 on a part sale; the existing test covers a work order only. Next build needed: yes.
- V37-11: The 500 limit shows at once from Edit Customer too (SV-13636 (S10-N5 S10-R3)). Question 42: the message must not wait for the Edit Customer window's Save. Today's test opens the address from a work order. Next build needed: yes.
- V37-12: Documents you can't edit do not count toward the 500 limit (SV-13636 (S10-N5 S10-N1)). Question 47: only documents Update All would change count. Next build needed: no.
- V37-13: Two addresses saved together each have their own limit of 500 (SV-13636 (S10-N5 S10-R4)). Question 48: the limit is for each address, not for the whole save. Next build needed: no.
- V37-14: In the US a tax matched to a QuickBooks rate stays on that rate (SV-13639 (S13-R4)). PRD review question 15: with one of the company's own rates there is no split. US only: Canadian QuickBooks has no Automated Sales Tax. Next build needed: no.
- V37-15: A VIN merge from a work order gives the kept asset a Ship To when it has none (SV-13633 (S7-R10)). The rule names two ways to merge. Today's work order test only covers a kept asset that already has a Ship To. Next build needed: no.
- V37-16: An invoiced part sale has no Change Customer (SV-13634 (S8-N2)). Question 44 says any invoiced document. No test covered a part sale. Next build needed: no.
- V37-17: In Canada a refunded credit's credit memo keeps the invoice's Ship To (SV-13639 (S13-R2)). Question 41: a refund is a credit memo plus a cheque, and only the credit memo carries the Ship To. Today's test covers a store credit only. Both countries, because tax and records are sent differently. Next build needed: no.
- V37-18: In the US a refunded credit's credit memo keeps the invoice's Ship To (SV-13639 (S13-R2)). Question 41: a refund is a credit memo plus a check, and only the credit memo carries the Ship To. Today's test covers a store credit only. Both countries, because tax and records are sent differently. Next build needed: no.

## Per answer
| Answer | Tests |
|---|---|
| 40 (S5-E3) | C10007827, V37-9, V37-10; C10007825 and C10007826 unchanged |
| 41 (S13-R2) | V37-17 (Canada), V37-18 (US); C10005765, C10007834 (check with no Ship To), C10007838, C10007839 unchanged |
| 42 (S10-N5) | V37-11; C10007850 unchanged |
| 43 (S13-R5) | C10005768 |
| 44 (S8-N2) | C10005699, V37-16 |
| 45 (S7-R10) | C10005674, C10005675, V37-15; C10005889, C10005890, C10005891 unchanged |
| 46 (S4-R3) | V37-6; C10007815 unchanged |
| 47 (S10-N5) | V37-12 |
| 48 (S10-N5) | V37-13; C10007851 unchanged |
| 49 (S4-R3) | V37-7, V37-8; C10005601, C10007881 unchanged |
| Review 13 (S3-N3, S5-R10, S6-N1) | V37-1 to V37-5; C10005582, C10005618, C10005821, C10005883, C10005654 use no Address 2 on either side, so they still hold |
| Review 15 (S13-R4) | C10005767, C10007835, V37-14 (US only: Canada has no Automated Sales Tax) |
| Review 16 (Release day wording) | no test names a Cancel button in New Customer, Edit Customer or New Work Order; nothing to change |

All 477 live tests were searched by script for each changed rule (affected.py and the wording search); C293-C299 are not touched by any v37 change.

## Existing tests to repeat once the v37 build is on sv13430
- Create Invoice messages: C10006550, C10006551, C10007804, C10007817, C10007818, C10007825, C10007826, C10007827, C10007828
- Used before line: C10005598, C10005600, C10005601, C10005817, C10005880, C10007815, C10007881, C10007882
- Same address rule: C10005582, C10005596, C10005613, C10005618, C10005821, C10005883, C10005654
- 500 limit: C10007850, C10007851

Checked in the code (facts only, branch head 4188232, the version on the site): none of the v37 changes is in the branch yet.
