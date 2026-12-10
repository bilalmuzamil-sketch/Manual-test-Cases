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
