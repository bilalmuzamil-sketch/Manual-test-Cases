# Ship To: tests to verify after Chris's answers 40-49 and PRD version 37 (23 Dec 2026)

Written to TMS on 23 Dec 2026 (QA lead: "Yes, do all three for Ship To"): 7 tests edited, 18 created, all in run 70 (495 tests).

## 1. Can be verified on the site today (sv13430 / qb1, v26.52.0-4188232)
Edited:
- C10005674 The asset page offers no Merge
- C10005675 A VIN merge gives the kept asset the edited asset's Ship To when it has none
- C10005699 An invoiced work order has no Change Customer until its invoice is reversed
- C10005767, C10005768, C10007835 (US QuickBooks; the precondition now says which QuickBooks tax is matched)
New:
- C10007900 Documents you can't edit do not count toward the 500 limit
- C10007901 Two addresses saved together each have their own limit of 500
- C10007902 In the US a tax matched to a QuickBooks rate stays on that rate
- C10007903 A VIN merge from a work order gives the kept asset a Ship To when it has none
- C10007904 An invoiced part sale has no Change Customer
Need a QuickBooks sign-in: C10005767, C10005768, C10007835, C10007902. Need estimates made in bulk (method: `seeding/BULK-SHIP-TO.md`): C10007900, C10007901.

## 2. Wait for the developer's next build (PRD v37 changes, not in v26.52.0-4188232)
Edited:
- C10007827 With no internet, Create Invoice says the Ship To change waits for a connection (hold for question 40 is off)
New:
- C10007889 Two suites in the same building can both be saved
- C10007890 The same suite in the same building is refused, however it is typed
- C10007891 A one-off address in another suite is accepted on a work order
- C10007892 Another customer's address in a different suite is still suggested
- C10007893 An address can't be edited onto another saved one, but another suite is fine
- C10007894 Edit Address shows the Used before hint for the same street too
- C10007895 The Used before hint appears once the user picks another tax
- C10007896 A tax picked before typing the address stays, and the hint shows
- C10007898 With no internet, Create Invoice on a part sale says why
- C10007899 The 500 limit shows at once from Edit Customer too
C10007899 also needs more than 500 estimates; the set ST-V36-4 (501) can be reused if it is still untouched.

## 3. Not for a person ("Not runnable by a manual tester")
- C10007897 Create Invoice shows why no invoice was made when the Ship To did not save
- C10007905 In Canada a refunded credit's credit memo keeps the invoice's Ship To
- C10007906 In the US a refunded credit's credit memo keeps the invoice's Ship To
- The two credit tests need QuickBooks data read the way C10007839 was read; C10007897 waits for the developer's build.

## 4. Existing tests to repeat on that next build (same screens, wording unchanged)
- Create Invoice: C10006550, C10006551, C10007804, C10007817, C10007818, C10007825, C10007826, C10007828
- "Used before" line: C10005598, C10005600, C10005601, C10005817, C10005880, C10007815, C10007881, C10007882
- Same address: C10005582, C10005596, C10005613, C10005618, C10005654, C10005821, C10005883
- 500 limit: C10007850, C10007851

## Run 70
All entries of the tests above show the newest wording. C10005674, C10005675 and C10005699 were moved to it on 23 Dec 2026 with the QA lead's yes; their "Retest" results are still there.

## Country on a Canadian credit (QA lead's yes, 23 Dec 2026)
C10007838 and C10007905 now say "QuickBooks does not show the country of a Canadian address." C10007838's marker line still says it waits for that decision: the build verification session can close it.
