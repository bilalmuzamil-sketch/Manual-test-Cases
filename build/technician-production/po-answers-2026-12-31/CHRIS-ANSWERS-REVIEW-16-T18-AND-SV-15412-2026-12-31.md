# Chris Ward's answers of 31 Dec 2026 (notes word for word)

## Question 16, "Technician Production PRD Review" (https://claude.ai/artifact/TknEYSoJJ6o5N7LdQKwFVd), 13:43 UTC, choice A
> Keep it as today: Apply with one date shows that one day. No build change. PRD version 50 says so in S11-N3 and S5-R2a.

| Point in the note | Tests |
|---|---|
| Report: one date and Apply shows that one day (S5-R2a) | NEW S5-63 = 10008882; two dates: 10006273, 10008598 (still right) |
| My Timesheets: the last range stays until Apply, one date and Apply shows that one day (S11-N3) | NEW S11-44 = 10008883; no Apply: 10006411 (still right, not touched); over 366 days: 10008649 |

## Question T18, same page, 13:43 UTC, choice A
> Done in PRD version 50: S11-E1b now says this is a change from today, with the card's switch on or off. No further build change.

| Point in the note | Tests |
|---|---|
| Card's switch on | 10008863, 10008864 (Passed 31 Dec, still right) |
| Card's switch off | NEW S0-14 = 10008884 (running clock), S0-15 = 10008885 (open more than 24 hours) |

## SV-15412, Chris's comment of 13:43 UTC
> It's very unlikely that a customer reaches this. The most active labor rates any customer has is 196, and the most technicians clocking time this year is 85. Even if one shop had both and unticked nearly all of them, it would still be under about 330. Nikola's fix is already in the second release, so please keep it there. It doesn't need to go into the first release. Thank you both!

Test 10008599 stays as it is (Failed): it can pass on the main test shop (336 labor rates) only when the second release (pull request 5493, commit d4e912d442b) is on the test site. The same test passed with 247 labor rates on 31 Dec 00:51 UTC, more than any customer has, so the first release is covered. No new test.

Requirements version 50 and technical plan version 17 (wording only). "Sales by Technician questions": nothing new since 29 Dec. In TMS since 31 Dec 2026 (`../tms-2026-12-31b/`).
