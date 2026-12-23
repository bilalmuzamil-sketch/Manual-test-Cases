# Ship To: every on-hold test, what releases it, and what was done (23 Dec 2026)

**UPDATE 10:50 UTC: the QA lead said yes to everything asked below. 14 of the 16 were run and passed, C10007838 and C10007839 wait for a QuickBooks sign-in, C10005783/C10005784/C10005595 are Ready, C10005574 is retired, the message to Dipesh is sent. Now 34 on hold: see the last section of `FINDINGS-2026-12-23.md`. The table is the state of the morning.**

QA lead, 23 Dec 2026: "No on hold test case should be on hold without something that can release them and we must have done something to get them released."

| Tests | How many | What releases them | What we did |
|---|---|---|---|
| C10007827 | 1 | Chris Ward's answer to question 40 | Asked on his page "Ship To Questions" |
| C10005785-C10005790, C10005797, C10005776, C10005772, C10007840-C10007846 | 16 | Ship To reaching staging | "Before" records and pictures made on staging; staging looked at again 23 Dec: v26.50.4-7958ca9, no Ship To |
| C10005783, C10005784 | 2 | QA lead's OK to write "201 Created" in place of "200" in step 1 | Hand route written; sent by hand on the site: a created work order answers "201 Created"; the PRD gives no number |
| C10005550, C10005596, C10005605, C10005677, C10005678 | 5 | One direct run by us | Asked the QA lead. The developers' own automatic tests already cover these refusals (ShipToAddressEndpointsTest, AssetShipToEndpointsTest) |
| C10005551, C10005564, C10005635, C10005676, C10005658, C10007825, C10007826 | 7 | One run by us with the save or the list blocked in the test browser | Asked the QA lead |
| C10005771 | 1 | One run by us with a QuickBooks sync made to fail | Asked the QA lead |
| C10005779 | 1 | One run by us reading what the customer portal loads | Asked the QA lead. Developers' automatic test: InvoicesQueryBuilderShipToTest |
| C10007838, C10007839 | 2 | One run by us reading what QuickBooks stores | Asked the QA lead |
| C10005594 | 1 | Dipesh adding one old address | Message drafted: `build/ship-to-bv/MESSAGE-DIPESH-2026-12-23.md` |
| C10005595 | 1 | QA lead's OK to a hand route: copy the address of a customer saved with no country | A customer can be saved with no country (seen on staging 22 Dec); asked |
| C10005574 | 1 | QA lead's decision to retire it | Every country in the app has a State/Province list (question 22), so it can never show; asked |

Total 38. Released today: C10005780, C10005782, C10007814, C10007824 (the page Settings → Open API → "API Documentation" has a "Send API Request" button, so no other program is needed).
Not available on the build: 11 tests, folder "Not Available on Build - 12/23/2026" (10000259), Retest in run 70; where each came from: `build/ship-to-bv/not-available-folder-2026-12-23.json`. Retired: C10005682, folder 10000260, Skipped in run 70.
