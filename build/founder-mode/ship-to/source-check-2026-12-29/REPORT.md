# Ship To: are all tests current? Check of 29 Dec 2026 (read only, nothing written to TMS)

| Source | Now | Since our last check | Effect on the tests |
|---|---|---|---|
| PRD 1044676610 | v43, 28 Dec 13:34 UTC; no inline comments; newest footer reply 21 Dec | nothing | none |
| "Ship To Questions" page | 59 questions, last answer 24 Dec | nothing | none |
| "Ship To PRD Review" page | 21, 22, 23 answered 28 Dec | nothing | none |
| Design HC9U71xpYkPs6MA1NbPunL | version 1798464331-b3c8 (28 Dec) | 4 of 66 files changed: address-own, wo-invoiced, about-tokens, canvas.json (all read in full) | they only take over PRD v43: own-address question on documents only, message on closed jobs, save box hidden. Covered, or in list B that waits for SV-15114 |
| Technical plan | held: revision 11, 23 Dec (made against PRD v36) | no newer revision named in any ticket; the PowerTools page cannot be opened from here | none known |
| Tickets | epic, stories, tasks, linked, text search | new for us: SV-15020, SV-15043, SV-14735, SV-14854 (rows added) | SV-15020: four new tests proposed |
| TMS | 549 tests in the folder's run 70, all on their newest wording; 545 Passed, 4 Skipped (three retired on purpose: 10005574, 10005708, 10005890; and 10005682, which cannot be done: New Work Order always asks for an asset); all last edited by our account | - | - |

## Gap found
SV-15020 (phone number in the Ship To banner cut in two; expected: "the phone number stays in one piece. When it does not fit, the whole number moves to the next line"). C10005936 checks it on the newer work order invoice. No test checks it on:
1. the older-layout work order invoice; 2. a part sale invoice, newer layout; 3. a part sale invoice, older layout; 4. invoices printed together.
S11-R5 (banner "on both designs") also has no part sale test at all, so 2 and 3 close that too. NEW tests, no edit of existing ones (all passed within 5 days).

## Known and agreed
SV-15114 (Board Backlog): 14 new tests and 4 replacements (10005583, 10005584, 10005884, 10005822) wait for it. The four match today's build, not PRD v43.
Staging 28 Dec (SV-15020 comment): the very long address puts the phone on a third line; the PRD says "wrapping onto a second". Accepted by the QA lead on the ticket; no action.

## 10005682 (new work order without an asset takes the customer's default)
The New Work Order window makes Asset required (checked by the build verification session 23 Dec; the 14 Dec code says the same), so nobody can do its step. Proposed to the QA lead: retire it like the other three.

## Done 29 Dec with the QA lead's yes
10008661 to 10008664 created and in run 70 (553 tests); 10005682 marked retired.
