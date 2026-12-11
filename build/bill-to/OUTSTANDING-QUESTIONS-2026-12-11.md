# Bill To — questions waiting on the QA lead (11 Dec 2026)

Seven questions. Each says what the test is for, what happened, why I cannot decide it myself, the choices, my recommendation, and what happens if you say nothing. Answer with the question number and a letter, for example "Q11 A".

Words used below:
- "Bill To" (also called "the payer") is the customer who gets the invoice and pays it. It can be a different customer from the one the work was done for.
- "Expected result" is the line in a written test that says what the tester should see. I may only change that line when you name the test and tell me to.
- "Reverse" is the button that cancels an invoice so the job can be changed and invoiced again.

---

## Q11. Five old tests that move a job to another customer after it was already invoiced

- **What these tests check:** what happens to money already paid on a job (deposits from two different payers, or a payment) when the job is moved to a different customer.
- **What happened:** Chris has since decided (his answer to question 36) that an invoiced job cannot be moved to another customer at all; staff must cancel the invoice first (Reverse). I rewrote and ran the other tests in this group that way, and they passed. These five cannot be rewritten that way: four of them need a job that holds deposits from two different payers and is then moved while still invoiced, which the product no longer allows. The fifth was written by Vladimir, and we never change his tests.
- **Why I am asking you:** the starting situation of these tests can no longer be created in the product, so they can never pass or fail. Retiring tests is your call.
- **Choices:**
  - **(A)** Retire the four tests that are ours. Leave Vladimir's test alone, with a note on its result explaining why it cannot run.
  - **(B)** I first ask Chris (on his question sheet) whether a job with deposits from two payers still needs to be handled, and keep the tests Blocked until he answers.
  - **(C)** Leave all five Blocked.
- **My recommendation: (A).** The product no longer allows this situation, and what happens to the money is already checked by the tests that cancel the invoice first.
- **If you say nothing:** all five stay Blocked. Nothing else waits on them.
- Tests (run 62 https://tms.shopview.com/runs/62): 296805 https://tms.shopview.com/cases/10005345 · 370913 https://tms.shopview.com/cases/10005521 · 396664 https://tms.shopview.com/cases/10005937 · 396665 https://tms.shopview.com/cases/10005938 · Vladimir's 296727 https://tms.shopview.com/cases/10005175. No ticket.

---

## Q12. One test where two lines of the requirement document disagree

- **What the test checks:** who gets the invoice after a job that billed its own customer is moved to a new customer, and that new customer normally sends its bills to someone else.
- **What happened:** the requirement document (version 30) says two different things for this case. One line says the payer "follows to the new customer's saved default", which would be that someone else. Another line says "a self-billed document stays self-billed, so invoicing again after Reverse bills the new customer", which would be the new customer itself.
- **Why I am asking you:** I cannot pick one line of the document over another. That decision belongs to you or Chris.
- **Choices:**
  - **(A)** I add it to Chris's question sheet as question 44, quoting both lines, and run the test once he answers.
  - **(B)** You decide now which line wins, and I rewrite the test to match it.
  - **(C)** Leave it Blocked.
- **My recommendation: (A).** It is Chris's document, and he has been answering on the sheet the same day.
- **If you say nothing:** it stays Blocked.
- Test 296686 https://tms.shopview.com/cases/10005322 (run 62 https://tms.shopview.com/runs/62). No ticket.

---

## Q13. "Create Invoice" pressed on a page that is out of date

- **What the test checks:** someone has a job open in one browser tab while another person moves the job to a different customer; the first person then presses "Create Invoice" on the old page.
- **What happened:** the test says the invoice should be refused. The app instead creates it, for the current (new) customer. You sent me the developers' technical plan; its rule D20 says exactly what the app does: "No new 'Bill To changed, reload' refusal at invoice creation … A stale page simply invoices the current Bill To". So the app is right and the test's expected result is wrong.
- **Why I am asking you:** I may only change a test's expected result when you name the test and tell me to.
- **Choices:**
  - **(A)** You allow me to change this one test's expected result to the technical plan's words, and I mark it Passed.
  - **(B)** Keep the old wording, and I mark it Passed with a note explaining why.
  - **(C)** Leave it Blocked.
- **My recommendation: (A).** Otherwise the next tester will fail a test that the app passes correctly.
- **If you say nothing:** it stays Blocked.
- Test 296716 https://tms.shopview.com/cases/10005330 (run 62 https://tms.shopview.com/runs/62). No ticket.

---

## Q15. Column headings that shift when a list gets shorter

- **What the test checks:** on an asset's Work Orders tab, very long customer names must not push anything sideways.
- **What happened:** when the list is filtered down to one row, the column headings move about 30 pixels to the left. I checked the live production site last night: it does the same (the headings moved 14 pixels between 3 rows and 30 rows), because the table sizes its columns to whatever rows it is showing. The requirement document has no rule that headings must stay still. I had also reported "the Bill To column disappears" on this test; that was my own mistake. At that step the list was empty, and the document says the column only shows when a listed job bills someone else. I have replaced my "Failed" with "Retest" and explained it on the result. No ticket was raised.
- **Why I am asking you:** the test's own words, "every column heading is in the same place as in your screenshot", ask for more than the document and the live site do. Changing that wording needs your word.
- **Choices:**
  - **(A)** You allow me to remove "every column heading is in the same place" from steps 3, 5 and 6 of this one test, keeping "nothing covers the next column", and I mark it Passed.
  - **(B)** Keep the wording, and I mark it Passed with a note.
  - **(C)** Leave it as "Retest".
- **My recommendation: (A).**
- **If you say nothing:** it stays "Retest". No ticket either way.
- Test 296796 https://tms.shopview.com/cases/10001742 (run 62 https://tms.shopview.com/runs/62).

---

## Q16. Eight older tests that passed only because of a decision

- **What this is for:** you asked that a new tester must be able to pass every test from its written steps alone, without needing to know about a decision made by you or Chris.
- **What happened:** these eight passed because of such a decision, but their written text still says the old thing, so a new tester following them would mark them Failed:
  - **Four credit tests** (296752, 296757, 296767, 296770) say "the Finance tab shows the credit". The Finance tab never lists credits, on the QA site or on the live site. You decided they are judged on the paying customer's Invoices tab. New wording: the credit is listed on the paying customer's Invoices tab.
  - **Two "Reverse" warning tests** (296763, 296764) expect the window's buttons written "in capitals". The live site shows them in normal letters ("Open Payments", "Close"). New wording: the two buttons as written on the live site. One of them (296764) also expects a payment to be "no longer listed"; the app keeps the payment row and marks it "Reversed". New wording: the row is marked "Reversed".
  - **One New Customer test** (296873) expects a list to open below the field. Chris accepted (question 40) that it may open above the field when there is no room below. New wording: Chris's answer quoted.
  - **One QuickBooks test** (296810): only its set-up line needed changing, and set-up lines are not held, so this one is already done.
- **Why I am asking you:** the other seven need their expected result changed, which needs your word.
- **Choices:**
  - **(A)** You approve all seven at once. I change them, keep each runnable from the screen, and keep a before-and-after copy of each.
  - **(B)** I show you the new wording one test at a time and you approve each (your 12 October rule).
  - **(C)** Leave them as they are.
- **My recommendation: (A).** This is exactly the kind of rewrite you asked for on 10 Dec, and the wording is ready.
- **If you say nothing:** the seven keep their old wording; their passes stand with their explanations.
- Tests (run 62 https://tms.shopview.com/runs/62): 296752 https://tms.shopview.com/cases/10000778 · 296757 https://tms.shopview.com/cases/10000784 · 296767 https://tms.shopview.com/cases/10000793 · 296770 https://tms.shopview.com/cases/10005340 · 296763 https://tms.shopview.com/cases/10000789 · 296764 https://tms.shopview.com/cases/10000790 · 296873 https://tms.shopview.com/cases/10005356 · done: 296810 https://tms.shopview.com/cases/10000845. No tickets.

---

## Q17. A message to Dipesh that only you can send

- **What it is for:** the test "reopening a paid job copies its Bill To to the new job".
- **What happened:** Chris answered (question 42) that this only works on old jobs from before a recent change: a job whose status is "Complete" while its invoice is already paid. Adding a line to such a job creates a new job, and the payer should be copied onto it. The QA site has no such old job, and the app (correctly) will not let me make one, because a paid job cannot be set back to Complete. Chris said to ask a developer to make one.
- **Why I am asking you:** I do not send Slack messages under your name without you seeing them first. The request is saved as a draft in the Bill To developer thread. It asks Dipesh to set job S12289-20317 (made for this test, billed to "BT-S3-10 Payer", paid in full) back to Complete while keeping its invoice and payment.
- **Choices:**
  - **(A)** You send the draft as it is, or edit it first. I run the test as soon as the job is ready (I check every hour).
  - **(B)** As (A), and you also allow me to send this kind of request to developers myself from now on.
  - **(C)** Leave the test Blocked.
- **My recommendation: (A) now, and (B) for the future.**
- **If you say nothing:** the test stays Blocked. Nothing else waits on it.
- Test 296631 https://tms.shopview.com/cases/10000673 (run 62 https://tms.shopview.com/runs/62, latest result: Blocked). Developer thread https://shopview.slack.com/archives/C0CMD090CSH/p1796895039171419. No ticket.

---

## Q18. Two Credit Hold tests: reword them to the new requirement line?

- **What the tests check:** whether a "Credit Hold" warning banner shows on a job that is already invoiced.
- **What happened:** Chris answered (question 43) "No banner, as today", and changed the requirement document the same evening (version 30): "Once invoiced, no Credit Hold banner shows, as today." I ran both tests again on today's build: no banner shows, so both are now marked Passed. Their written steps still say a banner should show.
- **Why I am asking you:** changing the expected result needs your word.
- **Choices:**
  - **(A)** You allow me to change the one expected line in each test to "shows no Credit Hold banner", quoting the new requirement line and Chris's answer. The wording is ready.
  - **(B)** Keep the old wording; the passes stand with their explanation.
- **My recommendation: (A),** so the next tester is not misled.
- **If you say nothing:** the passes stand and the old wording stays.
- Tests (run 62 https://tms.shopview.com/runs/62): 296703 https://tms.shopview.com/cases/10000748 (result: Passed) · 296711 https://tms.shopview.com/cases/10005325 (result: Passed). No tickets.

---

## Answers (QA lead, 11 Dec 2026) and what was done
- Q11 A — four tests retired (Skipped); Vladimir's 296727 left unchanged with a Blocked note.
- Q12 A — question 44 added to Chris's sheet; 296686 stays Blocked until he answers.
- Q13 A — 296716 follows tech plan D20; re-run and Passed.
- Q15 A — 296796's column-position line dropped; Passed.
- Q16 A — seven expected-result rewrites applied.
- Q17 — request had not been sent; sent to Dipesh with the reason, Chris tagged FYI.
- Q18 A — the two Credit Hold tests reworded to "no banner once invoiced".

---

## New for the morning of 12 Dec 2026

**A few words used below**
- **Expected result:** the line in a test that says what the tester should see. I never change it without your word naming the test.
- **Old data:** a finished job whose invoice was already paid before invoices started marking jobs as "Invoiced".
- **Requirement document:** Chris's written Bill To rules; version 31 came out 11 Dec after his answer to question 44.

### Q22. May I bring four tests' expected results in line with Chris's latest answers?
- **What they are for:** so a new tester passes them from the test alone, without knowing about Chris's answers (your 11 Dec instruction).
- **What happened:**
  - **296631** (adding a line on an old paid job copies the payer): passed today on the old-data job Dipesh made. Its set-up and steps are already reworded. Its expected results for steps 1 and 6 still say the job shows "Paid"; an old-data job shows "Complete" (Chris, question 42), and after the line is added it shows "Invoiced" while its invoice stays paid.
  - **296686** (a self-billed job reversed and moved to a customer who has a usual payer): passed today against Chris's new rule (question 44, version 31): the job and the new invoice now go to that usual payer. The test still expects the opposite, and its steps still change the customer before reversing, which the app no longer allows.
  - **296672** and **296760**: passed; their outcome is unchanged, but they quote the sentence Chris removed in version 31.
- **Why I am asking:** expected results change only on your word, naming the tests.
- **Choices:**
  - **(A)** Yes for all four: I rewrite them to Chris's latest wording (quotes word for word, with the version), read them back, and tell you.
  - **(B)** Only 296631 and 296686 (the two whose outcome changed); leave the old quote in 296672 and 296760.
  - **(C)** Leave all four as they are; they stay marked as passed against Chris's answers.
- **My recommendation: (A).** All four would otherwise mislead a new tester or carry a sentence that is no longer in the document.
- **If you say nothing:** they stay passed with notes; nothing else waits on them.
- Tests in Bill To run 62 https://tms.shopview.com/runs/62: 296631 https://tms.shopview.com/cases/10000673 · 296686 https://tms.shopview.com/cases/10005322 · 296672 and 296760 (reverse-first group). No tickets.
