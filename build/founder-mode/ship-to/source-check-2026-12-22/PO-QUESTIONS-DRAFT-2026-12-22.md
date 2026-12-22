# Ship To — new PO questions, DRAFT ONLY (22 Dec 2026)

Feature squad: **Ship To (FM)**. PO: Chris Ward. Not sent. They go at the bottom of the Ship To question page
(https://claude.ai/artifact/6pyrhr97CW7oxBjhifnAiR, questions 1-33 all answered) as 34-36, in a colour not used there before
(Rule 131), once the QA lead says yes. Not duplicated: the PRD Review session's sheet (D96vmL5PwxUjYoHpeFc8CP rev 14) already asks
Chris Q10-Q12 and text fix row 7 ("Cancel" on the customer and work order windows); those are listed as waiting, not asked again.

---

## 34. Edit Work Order: where does a user open it?
- **About:** S1-R11 and the release-day list say New Customer, Edit Customer, New Work Order **and Edit Work Order** close at once when nothing changed.
- **The problem:** the developer's check on SV-13855 (21 Dec) says: "no screen opens the Edit Work Order window, so only New Work Order was checked." The work order's menu has no such item. On 2 Dec you told us the same for Bill To ("ShopView has no Edit Work Order screen ... Please drop this test.").
- **Question:** Should Edit Work Order come out of S1-R11 and the release-day list?
  - **(a) Yes, remove it** (Recommended): it matches your Bill To answer and what the developer found. We then retire our two Edit Work Order tests once we show New Work Order still covers the behaviour.
  - (b) No: tell us which screen opens it, and we write the steps from there.
- **Tests waiting on it:** "Edit Work Order closes at once when nothing changed", "Edit Work Order asks before closing after a change".

## 35. A click or a second pick while the Ship To is still saving (tech plan vs PRD)
- **About:** S5-E3, S5-E4 and S5-E5 (added in v32 from questions 30-33).
- **The problem:** the PRD says a click on Create Invoice (or a second pick, or picking an address right after editing it) made *while the change is still saving* waits for the save and then uses the newest pick. The developer's plan (revision 9, as written in SV-13857) does it differently: "The button is busy and takes no click until the pick has saved", "The Ship To field is locked while a Create Invoice run holds the page", "the field stays locked until the first has saved", and the Edit Address window "stays up until the edit has saved". So the user cannot click or pick during the save at all; the end result (newest pick, its tax) is the same.
- **Question:** Which should the PRD say?
  - **(a) The plan's way: the button and the field wait (greyed out) until the save has finished** (Recommended): it is how the Bill To fix you pointed us to (SV-14445) works on staging, and the result for the user is the same. We change our four timing tests to check the wait and then the result.
  - (b) The PRD's way: the click or pick is taken during the save and acted on after it. The build then needs a change.
- **Tests:** our four timing tests follow the PRD as it is now and are not held (Rule 144).

## 36. The message when there is no connection
- **About:** S5-E3: "If the change cannot be saved or the invoice cannot be created, a message says why."
- **The problem:** the plan (SV-13857) names the message for a lost connection: "Invoice not created. The Ship To change is waiting for a connection." No invoice is created. The PRD gives no wording.
- **Question:** Is that the message users should see?
  - **(a) Yes, add it to S5-E3** (Recommended): a tester can check it by turning off the computer's network before clicking Create Invoice, and we add a test for it.
  - (b) Different words: please give them.
- **Tests:** none yet; one is added when this is answered.
