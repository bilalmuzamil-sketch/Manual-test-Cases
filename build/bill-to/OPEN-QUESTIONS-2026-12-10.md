# Bill To — every question waiting on the QA lead (put to him 10 Dec 2026 ~18:20 UTC)

Q1. Tests that use "Change Customer" on a work order that is already invoiced (15 tests)
- What they are for: checking what happens to the payer when staff move a work order to another customer after it was invoiced.
- What happened: the app has no "Change Customer" button once a work order is invoiced. Chris answered on his sheet (question 36): "No, as today. Staff reverse the invoice first." The latest PRD now says the same.
- Why it is a question: these tests were written for a button that does not exist, so they cannot be run as written. Their expected results can only be changed with your word.
- Options: (A) I rewrite their steps and expected results to Chris's answer: reverse the invoice, change the customer, invoice again, then check where the money lands. I run them tonight. (B) Retire them. (C) Leave them Blocked.
- My recommendation: (A).
- If you say nothing: the 15 stay Blocked. Nothing else waits on them.

Q2. The "This payment can only be applied to invoices billed to…" message (2 tests)
- What it is for: making sure a payment cannot be put on an invoice that another customer now owes.
- What happened: Chris answered (question 37) that staff never see this message on screen. It is a safety check inside the system only. He said to test it by sending the payment straight to the system, which I already did, and it refused with exactly those words.
- Why it is a question: both tests expect the message to appear on screen, which can never happen. Changing that line needs your word.
- Options: (A) I change that one step and its expected result to "sent straight to the system, it is refused with these words" and mark both Passed with the proof. (B) Retire that one step and leave the rest. (C) Leave them Blocked.
- My recommendation: (A).
- If you say nothing: both stay Blocked although the rule works.

Q3. The Sales By Customer test with a returned-part credit (1 test)
- What it is for: checking that a credit counts against the customer who had the work, not the payer.
- What happened: the test expects Sales By Customer to drop from $300.00 to $260.00 after a $40.00 credit. Chris answered (question 39): "Sales By Customer stays as today". That report never subtracts credits, for anyone. The same is true on production.
- Why it is a question: the test's expected drop is wrong by Chris's answer, and only you can let me change an expected result.
- Options: (A) I rewrite the expected result to Chris's answer: the report total stays the same, and the credit sits with the work's customer, not the payer. Then I run it. (B) Retire it. (C) Leave it not run.
- My recommendation: (A).
- If you say nothing: it stays not run.

Q4. The QuickBooks "Unexported" report with a very long customer name (1 test)
- What it is for: making sure a long name does not push columns off the screen.
- What happened: at a normal laptop width the long name widens the table, so the last column starts off the screen. A small sideways scroll inside the table brings it into view. Production does the same with any long name, and other reports scroll the same way.
- Why it is a question: the test says "every column visible". The screen needs one small sideways scroll, so it is not a bug, but the test is strict.
- Options: (A) Mark it Passed with a note that the last column is reached by a small sideways scroll. (B) Leave it Failed with no ticket.
- My recommendation: (A).
- If you say nothing: it stays Failed with no ticket.

Q5. "Reopening a paid work order onto a new one" (1 test)
- What it is for: checking that the payer is copied when a paid job is reopened as a new job.
- What happened: the PRD names this action, but the app has no such button. I checked the work order menus and the app's own page files, and production has none either.
- Why it is a question: the test cannot start without that action.
- Options: (A) I add a question for Chris on his sheet: is this action planned, or should the line come out of the PRD? (B) Retire the test. (C) Leave it Blocked.
- My recommendation: (A), because the PRD itself names it.
- If you say nothing: it stays Blocked.

Q6. The Credit Hold banner on an invoiced work order (2 tests)
- What it is for: checking which Credit Hold warning staff see once a job is invoiced.
- What happened: the latest PRD says the banner "reads as today and shows only when the invoice's Bill To is on Credit Hold". On the QA site and on production an invoiced work order shows no Credit Hold banner at all.
- Why it is a question: "as today" means no banner, but "shows only when the payer is on Credit Hold" says a banner should show. The two halves point different ways.
- Options: (A) I add the question to Chris's sheet, with the production pictures. (B) You decide that "as today" wins, and I mark both Passed. (C) You decide the banner must show, and I file a ticket.
- My recommendation: (A).
- If you say nothing: both stay Blocked.

Q7. "Create Invoice for several selected work orders" (1 test)
- What it is for: checking that a payer on Credit Hold blocks invoicing from the work order list.
- What happened: the Work Orders list has no tick boxes and no bulk "Create Invoice". The app's own files confirm there is none. The PRD rule only talks about the single work order's "Create Invoice", which three other tests already cover.
- Why it is a question: the test describes a screen that does not exist.
- Options: (A) Retire it, since the same rule is already covered. (B) Point it at a single work order's "Create Invoice" instead. (C) Leave it Blocked.
- My recommendation: (A).
- If you say nothing: it stays Blocked.

Q8. "Create Invoice" pressed on an old, out-of-date page (1 test)
- What it is for: checking what happens if one tab still shows the old customer while another tab has already moved the job.
- What happened: the test expects the old page to be refused, citing the engineering tech plan. The build creates the invoice for the new customer instead. The only readable copy of that tech plan rule, in a Jira task, says exactly that.
- Why it is a question: the tech plan is behind a Google sign-in I cannot open, so I cannot tell whether the build or the test is right.
- Options: (A) You share the tech plan, or its rule "D20", and I judge against it. (B) You decide the build's behaviour is right, and I ask your word to correct the expected result. (C) You decide the test is right, and I file a ticket.
- My recommendation: (A).
- If you say nothing: it stays Blocked.

Q9. A payer with exactly the same name as the customer (1 test)
- What it is for: checking that the invoice still prints two separate blocks when both names match.
- What happened: the app refuses to save two customers with the same name ("Company with provided name already exists."), so this state cannot be made.
- Why it is a question: the test needs a state the product forbids.
- Options: (A) Retire it. (B) Keep it and I keep looking for another way in. (C) Leave it Blocked.
- My recommendation: (A). Tests that make the product build a forbidden state are barred by our own rules.
- If you say nothing: it stays Blocked.

Q10. The order of names in the "Bill Invoices To" list (1 test)
- What it is for: checking that this customer is listed first and the rest A to Z.
- What happened: on the QA site, with about 2,100 customers, the current payer is listed second. The PRD allows exactly that when the payer is not among the first 50 names. The test expects pure A to Z, which can never hold on a large site. Its earlier ticket was closed as not a bug.
- Why it is a question: the expected result is stricter than the PRD, and only you can let me change it.
- Options: (A) I correct that one expected line to the PRD's own words and mark it Passed. (B) Mark it Passed with a note and leave the wording. (C) Leave it as "Retest".
- My recommendation: (A).
- If you say nothing: it stays "Retest".

---

# New questions, 10 Dec 2026 night (after your "Go with your recommendations for all ten")

Q11. Five old tests that move an already-invoiced job to another customer (5 tests)
- What they are for: checking what happens to money already on a job (deposits from two payers, a payment) when the job is moved to another customer.
- What happened: following Chris's answer to question 36 (an invoiced job has no Change Customer; staff reverse the invoice first), I reworded and ran the other tests in this group. These five cannot be reworded that way. Four of them need a job that holds deposits or payments from two different payers and is then moved while invoiced. One of them is created by Vladimir, so I may not change it.
- Why it is a question: the state these tests start from can no longer be made in the product, so they can neither pass nor fail.
- Options: (A) Retire the four that are ours, and leave Vladimir's for him with a note. (B) I ask Chris whether deposits from two payers on one job must still be handled, and keep them Blocked until he answers. (C) Leave all five Blocked.
- My recommendation: (A). The product no longer allows this situation, and the money rules are already covered by the tests that reverse first.
- If you say nothing: they stay Blocked.

Q12. One test where the PRD says two different things (1 test)
- What it is for: checking who the job bills after it is moved from one customer to another, when the job billed itself.
- What happened: one PRD line says the Bill To "follows to the new customer's saved default". Another line says "a self-billed document stays self-billed, so invoicing again after Reverse bills the new customer". When the new customer normally bills someone else, the two lines give different answers.
- Why it is a question: I cannot pick one PRD line over the other; that is for you or Chris.
- Options: (A) I add it to Chris's sheet as question 44 with both quotes. (B) You decide which line wins, and I reword the test to it. (C) Leave it Blocked.
- My recommendation: (A).
- If you say nothing: it stays Blocked.

Q13. "Create Invoice" from an out-of-date page (follow-up to your Q8 answer)
- What it is for: same test as Q8.
- What happened: the tech plan you shared says, in its rule D20: "No new 'Bill To changed, reload' refusal at invoice creation … A stale page simply invoices the current Bill To". That is exactly what the build does. So the build is right and the test's expected result ("refused") is wrong.
- Why it is a question: I may only change an expected result when you name the test and tell me to.
- Options: (A) You allow me to change this one test's expected result to the tech plan's words, and I mark it Passed. (B) Leave the wording, and I mark it Passed with a note. (C) Leave it Blocked.
- My recommendation: (A).
- If you say nothing: it stays Blocked.

Q14. WITHDRAWN (10 Dec ~19:50 UTC) — no question left
- Chris already answered this with question 39: the answer he picked reads "S10-R8 only means the credit belongs to the work customer, not the payer, wherever credits are counted. Our test then checks that the credit lands on the payer's account and is not counted against the payer". The site does exactly that, so the test is now Passed, judged on the paying customer's Invoices tab as you decided for the other credit tests. It joins the Q16 list, because its written step still says "the Finance tab shows the credit".

Q15. Column headings that move when an asset's work order list gets shorter (1 test)
- What it is for: checking that long customer names on an asset's Work Orders tab do not push anything sideways.
- What happened: when the list is narrowed to one row, the headings move about 30 pixels. I checked production tonight: it does the same (14 pixels between 3 rows and 30 rows), because the table sizes its columns to the rows it shows. The PRD has no rule that headings must stay in place. The other thing I reported this afternoon, "the Bill To column disappears", was my own mistake: the list was empty at that step, and the PRD says the column shows only when a listed job bills someone else. I have replaced my "Failed" with "Retest" and explained it.
- Why it is a question: the test's own words, "every column heading is in the same place as in your screenshot", ask for more than the PRD and production. I may only change that wording with your word.
- Options: (A) You allow me to drop "every column heading is in the same place" from steps 3, 5 and 6 of this one test, keeping "nothing covers the next column", and I mark it Passed. (B) Leave the wording and mark it Passed with a note. (C) Leave it as "Retest".
- My recommendation: (A).
- If you say nothing: it stays "Retest". No ticket either way.

Q16. Eight older tests that passed only because of a decision (Rule 114(d) — your request tonight)
- What it is for: a new tester must be able to pass these from the written steps alone.
- What happened: these eight passed on a decision (yours or Chris's), but their written text still says the old thing, so a new tester would fail them:
  - Four credit tests say "the Finance tab shows the credit". The Finance tab never lists credits, here or on production; you decided to judge them on the paying customer's Invoices tab. I would point the step at that tab.
  - Two Reverse tests expect the window's buttons "in capitals". The PRD says "in capitals, as it does today", but today's production shows them in normal capitalisation ("Open Payments"). I would drop "in capitals". One of them also expects the payment to be "no longer listed"; the app reverses a payment instead of deleting it, so I would say "shows as reversed".
  - One New Customer design test expects the list to open under the field. Chris accepted (question 40) that it may open above when there is no room. I would quote his answer.
  - One QuickBooks test says "the organization has no QuickBooks connection". You allowed using a location with no QuickBooks link. DONE tonight: I reworded that set-up line (set-up lines are not held).
- Why it is a question: seven of the eight need their expected result changed, and I may only do that for tests you name.
- Options: (A) You approve all eight as a group, and I change them tonight, each kept runnable from the screen, before and after copies kept. (B) I show you the new wording one test at a time, as your 12 Oct rule says. (C) Leave them as they are.
- My recommendation: (A), since tonight you asked for exactly this kind of rewrite.
- If you say nothing: the seven expected results stay as they are. The new wording for each is ready to apply the moment you say yes.

---REFERENCE---
Run: 62 "Bill To - Execution" https://tms.shopview.com/runs/62
Q11: test 296805 (case C10005345 https://tms.shopview.com/cases/10005345, run 62 https://tms.shopview.com/runs/62) · test 370913 (case C10005521 https://tms.shopview.com/cases/10005521, run 62 https://tms.shopview.com/runs/62) · test 396664 (case C10005937 https://tms.shopview.com/cases/10005937, run 62 https://tms.shopview.com/runs/62) · test 396665 (case C10005938 https://tms.shopview.com/cases/10005938, run 62 https://tms.shopview.com/runs/62) · test 296727 (case C10005175 https://tms.shopview.com/cases/10005175, run 62 https://tms.shopview.com/runs/62)
Q12: test 296686 (case C10005322 https://tms.shopview.com/cases/10005322, run 62 https://tms.shopview.com/runs/62)
Q13: test 296716 (case C10005330 https://tms.shopview.com/cases/10005330, run 62 https://tms.shopview.com/runs/62)
Q14: test 296757 (case C10000784 https://tms.shopview.com/cases/10000784, run 62 https://tms.shopview.com/runs/62) · test 296752 (case C10000778 https://tms.shopview.com/cases/10000778, run 62 https://tms.shopview.com/runs/62)
Q15: test 296796 (case C10001742 https://tms.shopview.com/cases/10001742, run 62 https://tms.shopview.com/runs/62)
Q16: test 296752 (case C10000778 https://tms.shopview.com/cases/10000778, run 62 https://tms.shopview.com/runs/62) · test 296767 (case C10000793 https://tms.shopview.com/cases/10000793, run 62 https://tms.shopview.com/runs/62) · test 296770 (case C10005340 https://tms.shopview.com/cases/10005340, run 62 https://tms.shopview.com/runs/62) · test 296763 (case C10000789 https://tms.shopview.com/cases/10000789, run 62 https://tms.shopview.com/runs/62) · test 296764 (case C10000790 https://tms.shopview.com/cases/10000790, run 62 https://tms.shopview.com/runs/62) · test 296873 (case C10005356 https://tms.shopview.com/cases/10005356, run 62 https://tms.shopview.com/runs/62) · test 296810 (case C10000845 https://tms.shopview.com/cases/10000845, run 62 https://tms.shopview.com/runs/62) · test 296757 (case C10000784 https://tms.shopview.com/cases/10000784, run 62 https://tms.shopview.com/runs/62)
Q14 related ticket: none filed. Q15: no ticket (production does the same: build/bill-to/prod/pr15_headshift.mjs, result 91463).

---

# Update, 10 Dec 2026 ~19:45 UTC — Chris answered questions 42 and 43

- Q5 (reopening a paid job): Chris says the action exists only on old jobs made before "Create Invoice" marked jobs Invoiced: adding a line to such a Complete job with a paid invoice creates a new job, and the payer is copied. None exist on the QA site and the app will not let me make one. I made a paid job for this test and drafted a request for a developer to turn it into such an old job (see Q17). The test stays Blocked until then.
- Q6 (Credit Hold banner on an invoiced job): Chris answered "No banner, as today" and changed the PRD the same evening (now version 30). I am re-running both tests on today's build; if no banner shows, they pass on the new PRD line, and I will then ask you, per test, to let me reword their expected result to it.

Q17. A message to Dipesh that only you can send (1 test)
- What it is for: getting the one "old job" the test for reopening a paid job needs.
- What happened: Chris asked us to have a developer make one. The app refuses to make it (a paid job cannot go back to Complete), so it needs a direct change by a developer.
- Why it is a question: I do not post in Slack without you seeing the message first. It is saved as a draft in the Bill To developer thread, asking Dipesh to set the paid job I made for this test back to Complete, keeping its invoice and payment.
- Options: (A) You send the draft as it is (or edit it), and I run the test as soon as the job is ready. (B) You tell me to send such requests myself from now on. (C) Leave the test Blocked.
- My recommendation: (A) now, and (B) for the future, since the thread is already ours for this kind of request.
- If you say nothing: the test stays Blocked; nothing else waits on it.

---REFERENCE---
Q17 / Q5: test 296631 (case C10000673 https://tms.shopview.com/cases/10000673, run 62 https://tms.shopview.com/runs/62); job S12289-20317. Slack thread https://shopview.slack.com/archives/C0CMD090CSH/p1796895039171419
Q6: tests 296703 and 296711 (run 62 https://tms.shopview.com/runs/62); PRD v30 S7-N4.

Q18. Two Credit Hold tests: may I reword them to the PRD's new line? (2 tests)
- What it is for: checking the Credit Hold banner on a job that is already invoiced.
- What happened: Chris answered "No banner, as today" and changed the PRD tonight (version 30): "Once invoiced, no Credit Hold banner shows, as today." I re-ran both tests on today's build: no banner shows, so both now pass against the new PRD line. One is already marked Passed; the other is being run now. Their written steps still say a banner should show.
- Why it is a question: I may only change an expected result for tests you name.
- Options: (A) You allow me to change the one expected line in each test to "shows no Credit Hold banner", quoting the new PRD line and Chris's answer (the wording is ready). (B) Leave the wording; the passes stand with their explanation.
- My recommendation: (A), so a new tester is not misled.
- If you say nothing: the passes stand and the old wording stays.

---REFERENCE---
Q18: test 296711 (case C10005325 https://tms.shopview.com/cases/10005325, run 62 https://tms.shopview.com/runs/62, result 91469) · test 296703 (case C10000748 https://tms.shopview.com/cases/10000748, run 62 https://tms.shopview.com/runs/62). PRD v30 S7-N4.
