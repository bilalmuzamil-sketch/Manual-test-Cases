> STory Defects to be posted here … Keep on creating the story defects I will review them on Jira. … The Artifact needs to be updated every hour … Now continue unattended as I am going to sleep and keep yourself fully unblocked.

**Ship To testing: everything that can run today has been run. 415 of the 501 tests passed, and 14 failed because of 8 faults.** The other tests each wait for something named below.

Status page: https://claude.ai/artifact/GcjUncRbdPxER8fc59qT3V (refreshed every hour through the night)

**A few words used below**
- **Ship To**: the address the goods or the repaired unit go to; the new feature being tested.
- **Bill To**: who pays; the feature already live, which sits just above Ship To on the work order.
- **Staging**: the shared test site with today's app, which does not have Ship To yet.
- **QuickBooks**: the accounting program our invoices are sent to.

**The 8 faults, all in Jira, assigned to Dipesh with you as QA Assignee, and linked in the Slack thread**

| Fault, as a user sees it | Ticket |
|---|---|
| On a work order, opening the Ship To list highlights the first address instead of the chosen one; pressing Enter then changes the Ship To | https://shopview.atlassian.net/browse/SV-14833 |
| In the New and Edit Asset windows, Ship To sits below Notes | https://shopview.atlassian.net/browse/SV-14834 |
| The check mark of the chosen address is on the wrong side of the list | https://shopview.atlassian.net/browse/SV-14835 |
| The help line under Ship To is black instead of grey | https://shopview.atlassian.net/browse/SV-14836 |
| The Ship To message on the older invoice layout has no box around it | https://shopview.atlassian.net/browse/SV-14837 |
| The heading and the customer names in the address suggestions are not styled as designed | https://shopview.atlassian.net/browse/SV-14838 |
| On older-layout credit memos and invoices printed together, Ship To is pushed to the right edge | https://shopview.atlassian.net/browse/SV-14839 |
| In dark mode the second lines are too dim and the pencils are blue | https://shopview.atlassian.net/browse/SV-14840 |

I checked each fault against the requirements and the design before filing it, so none should come back as "not a bug".

**What is left, and what each part waits for**

| Tests | Waiting for |
|---|---|
| QuickBooks tests | Your new QuickBooks sign-in (question 1). I have already made most of the invoices and credits they need. |
| 14 tests on suites, grey tax line and messages | Dipesh's next update of the test site, with the changes Chris asked for on 23 December |
| Customer portal tests | The portal test site, which is on loan to another ticket |
| 16 release tests | Ship To arriving on Staging |
| 3 address suggestion tests | A working Google address key (question 2) |
| 2 tests on a location with no tax | A developer: the app does not let anyone make such a location |
| 13 tests with a small decision | You (questions 3 to 5) |

**Questions for you**

**1. A new QuickBooks sign-in.**
- What it is for: checking inside QuickBooks that the Ship To address arrives on invoices and credits.
- What happened: the last one lands on QuickBooks' own sign-in page. I tried it six ways and typed nothing. It was copied from the sign-in page, not from an open company.
- What I need: sign in at https://sandbox.qbo.intuit.com, open the company "QA 1 CA", wait until its home page shows, copy the cookies from that same tab and send them straight away.
- **I recommend** sending it when you start your day, because it lasts about 5 hours. Until then only the QuickBooks tests wait.

**2. May I ask Dipesh for a working Google address key?**
- What it is for: while you type a street, the app should offer matching addresses.
- What happened: they never open on the test site, because Google refuses the key set there.
- A: I ask Dipesh for a working key and run the 3 tests the same day.
- B: I run them on Staging when Ship To gets there, where the key works.
- **I recommend A.** Until you answer, only these 3 tests wait.

**3. A very long Ship To name on the work order. Raise it or accept it?**
- What happens: the name is cut off at the edge of the card with nothing to show it continues. Bill To, just above it, ends in "…".
- Why it is a question: the test asks for "…", but the requirements ask for it only in the list.
- A: I raise it as a fault. B: I pass it and correct the test.
- **I recommend A**, because the two fields sit together and should behave the same.

**4. A unit disappears when a work order is moved to another customer's unit. Shall I ask Chris?**
- What happens: while completing a work order, you type the VIN of a unit that belongs to someone else and choose "Add To Customer". The customer's own first unit is then deleted.
- Why it is a question: the requirements say the two units must stay separate, but today's app on Staging deletes it too, so Ship To did not cause it.
- A: I ask Chris which one he wants. B: I raise it as a fault now.
- **I recommend A.** One test waits for the answer.

**5. 11 tests describe something the app has never done. May I correct their wording?**
- The delete question is titled "Delete Address"; the picture says "Confirmation".
- Five design pictures show a grey plus and a red "!" that no window of the app has.
- The browser's Back button closes the customer and work order windows, as it does today.
- A double-click in the Ship To list also opens the link underneath, as Bill To does today.
- One test expects a refusal one step too early.
- Invoices printed together always use the older layout; the test describes the newer one.
- A: I correct the tests and pass them. B: you want any of these changed in the app, and I raise those.
- **I recommend A.**

**Still waiting on you:** questions 1 to 5 above.
