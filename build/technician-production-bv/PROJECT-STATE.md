# Technician Production (old name "Sales By Technician") - build verification state

- **NEWEST, 1 Jan 2027, v26.53.1-e1be285:** the 4 new tests C10008882 to C10008885 are verified. Set-ups of C10008884, C10008806, C10008803, C10008809 corrected with the QA lead's yes (`tms_orgsetup.py`); the tester session retests these four: `MESSAGE-TO-TESTER-2027-01-01.md`. In use 494: 448 with the check line, 40 wait for staging, 6 need a developer's switch. Details: last part of `findings-2026-12-29.md`.

- Asked for by the QA lead on 25 Dec 2026. QA site: sv13755. Build when started: **v26.50.1-9c5014a**.
- **RESULT 25 Dec 2026 (17:50 UTC): 295 of 333 tests READY on v26.50.1-9c5014a (build read again at the end, same).** 25 cannot be made as written (`NEEDS-DECISION-2026-12-25.md`), 7 wait for staging, 6 stay on hold. Run 90: 326 tests, all at the latest version, no result existed and none was lost.
- Tests: test tool folder 10000216 (price tests in 10000230 and 10000231 are another feature). The test-writing session added 15 tests during this pass (C10008090-C10008104); they are included.
- Written by `tms/plan.py` + `tms/apply.py` (rules in `tms/rules.py`, log `tms/write-log.jsonl`): labels in preconditions and steps only, the 'Last checked' line and the marker. Expected results untouched. C10006388 was written in the pilot and put back.
- State check: `state-check/` (2 flags read by hand, both internal shop time, fine).
- 7 not in run 90: C10006222, C10008058, C10008064, C10006320, C10006378, C10006237, C10006263 (all on hold).
- Requirements copy read: `build/technician-production-bv/PRD-v35.md` (version 35). Tests were written from v21/v23 on 14 Dec and partly updated on 25 Dec against v33.
- Tests were being edited by the test-writing session on 25 Dec up to 14:38 UTC: read live again before any change (Rule 129).
- Lane limits: confirm labels, routes, settings, set-up; never run a test or judge a result.
- Walk scripts: `build/technician-production-bv/probe/`.

## Set-ups proven on the site (25 Dec 2026, own records only)
| What the tests need | Proven? | How, in the site's own labels |
|---|---|---|
| A technician | Yes | Settings → Staff → New Staff Member; first name, last name, email, Role Technician, a department, Location, Time Clock on (Technician turns on by itself) |
| Sign in as that technician | Yes | the invitation mail → Accept Invitation → "Set credentials to start using ShopView" → Login; after that email + password on the sign-in page |
| A clock record of an exact length, for anybody | Yes | Reports → Timesheet Activities → New: Select Staff, Work Order, Line, Start, End typed like "Dec 24, 2026 11:00 PM". No sign-in as the technician needed. A record over midnight is one record that the list shows as two rows, one per day |
| A line marked Complete | Yes | needs a Tech story; the last line also needs the Mileage |
| Technician deactivated | Yes | staff window → Deactivate Account, no question asked |
| Technician deleted after CLOCKED work | **No, the site refuses** | Delete is grey: "This staff can't be deleted, they have tasks records history."; from a window opened before the clocking: "Staff is being used elsewhere. Please try to resolve this." |
| Technician deleted after being only ASSIGNED | Yes | Delete → "Are you sure you want to delete this staff member?" → Delete; the report shows "Deleted technician" (after up to 30 seconds) |
| A labor rate of a chosen price | Yes | Settings → Labor Rates → New Labor Rate: Name, Rate; belongs to the active location |

Tests that delete a clocked technician (state the site does not allow, Rule 126): C10006211, C10006212, C10006269, C10006282, C10006283, C10006345, C10006363, C10006379, C10006458. C10006270 and C10006271 use an assigned, never-clocked technician and are fine.

### More set-ups proven (25 Dec 2026, second stretch)
| What the tests need | Proven? | How, in the site's own labels |
|---|---|---|
| A running clock (not clocked out) for anybody | Yes | Timesheet Activities → New with End left empty; the row shows "Active" in Clock Out |
| Internal shop time | Yes | Timesheet Activities → New: Select Department instead of a work order (only the departments of that technician are listed); counts under Internal Hours |
| A part on a line | Yes | Add Part on the line: Description, Qty, Cost, Sell price, Save. Before the work order can be completed the part must be received: Mark Reviewed → Receive Parts → vendor, vendor invoice number, part number → Receive Parts (1) |
| Part with quantity -1, or a negative sell price | **No, the site refuses** | "Qty must be greater than 0." / "Quantity must be greater than 0" / "Sell price cannot be negative.". Work-around: a part discount larger than the part's price ($117.61 off a $100.00 part): the work order then shows Parts $100.00 and Fees & Discounts -$117.61 |
| Part / labor / work order fee or discount | Yes | part menu → Add Part Fee / Discount; labor menu → Add Labor Fee / Discount; work order menu → Add Work Order Fee / Discount |
| A line with no labor rate | Yes | New Line → Labor Rate → Fixed Labor Total, then type the Fixed Labor amount (the rate itself cannot be cleared) |
| Invoiced today | Yes | Finance → Mark Reviewed → Create Invoice (the payment window opens; Invoice Date can be changed before) |
| Voided invoice | Yes, called Reverse | Finance → menu of the invoice → Reverse (the menu has Reverse and Issue Credit) |
| No-charge work order | Yes | work order menu → Convert to No Charge → Category; it ends with Close Work Order, status Closed, never "Invoiced" |
| Internal work order | Yes | customer Edit window → Internal customer (only in Edit, not in New) + Default Internal Category; its New Line window has no Labor Rate, so labor dollars cannot be typed; the customer needs an asset first |
| Declined line | Yes | line menu → Decline |
| Work order without a customer | **No** | "Customer is a required field" |
| Two labor rates with one name at one location | **No** | "Labor rate already exists" |
| Labor rate with brackets and asterisks | Yes | saved as typed |
| Deleting a labor rate that is on a line | Yes | pencil → Delete; it goes at once, no question |
| Organization-wide labor rate | **No** | the New Labor Rate window has no such choice; a rate belongs to the active location |
| A line carrying another location's labor rate | **No** | the Labor Rate list has only the active location's rates |
| Third location, time zones UTC+14 / UTC-11 | Yes | Settings → Locations → New Location (Pacific/Kiritimati and Pacific/Pago_Pago are in the list) |
| Work order numbers | - | "S" + Shop Id + "-" + one running number for the whole organization, now above 19,860, so a new four-digit number cannot be made |
| Location with nothing completed this month | Yes | our own new location |
| Credit memo of a chosen amount | Yes | the invoice's menu → Issue Credit → untick "Parts are being returned" → Amount → Issue Credit |
| Part sale | Yes | Parts → Part Sales → New Part Sale → customer → Save → Add Part → Authorize → Finance → Create Invoice |
| A clock-in of more than 24 hours with the Forgotten tag, without waiting a day | Yes | Timesheet Activities → New, Start more than 24 hours ago, End empty; then the technician presses the running time in the top bar (it opens the work order), presses it again and presses Clock Out. The list shows it as two rows (one per day), each with the tag and "Not counted" |
| Role names on the site | - | Settings → Roles & Permissions → Create Custom Role: "Work orders", "Work order lines", "Invoicing & payments", "View mode → Full View / Tech view", "Page Access → Reports", "See Financial Data" |

### Third stretch (25 Dec 2026)
| What the tests need | Proven? | How, in the site's own labels |
|---|---|---|
| Location without a Shop Id | Yes | Settings → Locations → New Location, Shop Id left empty; its first work order got number S-19869 |
| Second location for a technician | Yes | Settings → Staff → "1 Department" → "Manage staff enrollments": Select Workplace, Select Department, Enroll |
| Change the location | Yes | name at the top right → the button under "Change Location:" → the location |
| Labor fee on the whole work order | Percent only | three-dot menu → Add Work Order Fee / Discount → "% of Labor Total"; 12.505 is kept. Nothing possible with $0.00 labor |
| Shop supplies amount | Yes | pencil on Financial Info (shows while pointing at the card) |
| Part sale invoice | Yes | Order → Receive → vendor + invoice number → Receive Parts (1) → Finance → Create Invoice |
| Own role | Yes | Settings → roles; names on screen: "Work orders", "Invoicing & payments", "Work order lines" |
| Clock record on a finished line | Only while its work order has another open line | New Timesheet does not offer a work order whose lines are all Complete; editing an existing record works |
| Overlapping records of one person | Get split | "Confirm Overwrite" |
| Reports menu without Internal Work Orders | **No** | switched the setting off (and on again at once): the entry stays after the first closed internal work order |
| Clock in at A, stop at B | Yes, one way | top bar at B: "WorkOrder not found."; profile menu → Clock Out & Logout → Clock Out works |
| A year of work | Yes | South Dallas: 12,326 lines last year |

By accident (25 Dec): "Save Details" was pressed on Settings → Settings, Organization; the values sent were the ones already there, nothing changed.

## 25 Dec 2026, 17:50–18:00 UTC: staging looked at (read only), build v26.52.3-1bd91f7

- Technician Production is **not on staging yet** (Reports → Performance does not list it). No staging test can be run.
- Run 90: 326 tests, all "Not run", all at the latest version.

| Test | What it relies on | Today on staging |
|---|---|---|
| C10006416, C10006418, C10006419 | November figures in the 14 Dec pictures | identical, value by value |
| C10006417 | November figures in the 14 Dec pictures | identical, all 390 customers (against that day's CSV) |
| C10006420 | November rows in the 14 Dec pictures | **out of date**: 4 rows added since (Nov 26, 28, 28, 29; S2-48259, S2-48591, S2-48754, S2-48899; "Manual entry by Mudassir Qamar", E2E test labor line), WO hours 47.56 → 57.56; "2 Trucking" is now "2 Trucking Updated". New pictures taken 25 Dec (private folder, 8 parts, all 99 rows). Proposal: replace the pictures and the date in the test, and say that rows added later do not count |
| C10008099 | S2-15119, line "Diagnose - Engine", 54.43 h, Sep 18 12:40 PM to Sep 20 7:06 PM | exact; the line is Approved and still has its Complete button |
| C10008100 | S2-33016, line "1", 94.79 h, Sep 10 5:17 AM to Sep 14 4:04 AM, the only entry Sep 8 to 15 | exact; My Timesheets, Date Range and Apply exist; the calendar opens on December, so the tester must go back to September with the arrow |

QuickBooks sign-in received the same day: saved, **not used** (his order: ask before signing in).

## Second round, 25 Dec 2026 (approved: "Yes, and also make staging tests ready too")

Suite read back: 333 tests = 321 READY + 12 HOLD, none "Not available". Run 90: 327 tests (C10006222 added), all on their latest version, no result lost (guard: 0 problems). Writes: `tms/plan2.py`, `tms/apply2.py`, `tms/write-log-2.jsonl`.

| What | Tests |
|---|---|
| Set-up corrected, READY | C10006211, C10006212, C10006242, C10006243, C10006251, C10006260, C10006282, C10006283, C10006287, C10006345, C10006363, C10006379, C10006388, C10006440, C10006458, C10008061 |
| Made runnable with a second organization (better than the proposal: not moved to staging, not on hold) | C10006198, C10006205, C10006351 |
| Staging tests, READY (run them once the feature is on staging) | C10006416 to C10006420, C10008099, C10008100; C10006420 has the pictures of 25 Dec |
| New holds, each names its release | C10006217, C10006255, C10006269, C10006303, C10006326, C10008098 |
| Holds from before | C10006237, C10006263, C10008058, C10008064 (automated only, Chris Ward), C10006320 (one-second timing), C10006378 (needs over 50,000 rows) |

**A second organization on the QA site:** signed in as Admin, the site's address + `/register`; Administrator Email, First Name, Last Name, Company Name, Work Order Start Number; an invitation email arrives within a minute; Accept Invitation, password twice, Login. Then a location (Country before State/Province). Work orders start at the start number + 1 (9998 gives 9999 and 10000). A new organization has no department (staff cannot be saved without one), its Reports menu has no Internal Work Orders, and clock times are typed like "Dec 25, 2026 07:00 AM". Ours: "Test-SV-13755 Org B" (start 9999, two work orders) and "Test-SV-13755 Org C" (start 9998, STC-9999 and STC-10000 with a finished, clocked line each).

**C10006378, tried for real:** the report takes at most one year ("Date range cannot be over one year."); every location together has 21,050 rows last year and 20,377 this year, so 50,000 cannot be reached with the data there is.

State check on all 333: 9 flags, all read by hand, none real ("nobody clocks into it" is not a clocking; internal shop time in C10006265 and C10006397).

## 25 Dec 2026, third round: the six tests on hold, checked again before asking Chris (same build, read again: v26.50.1-9c5014a)
Nothing changed in TMS, on staging, in Slack or on Chris's page.

| Test | Found on the site | Next |
|---|---|---|
| C10006217 | **My hold was wrong.** The discount stops at $0.00 for the whole job, not for the line. With a second line on the job ($100.00 labor, another technician) and 1.00 hour clocked, the report reads (-$45.00) and (-$45.00)/hr (S13755-19879). With one line only it reads (-$10.50) (S13755-19874, 19875) | add the second line to the set-up, then READY (his yes) |
| C10006260, C10006440, C10008061 | Same stop: one line with a $100.00 part and $117.61 off shows $0.00 (S13755-19877); with a second line of $100.00 labor (-$17.61), on Completed and on Invoiced (S13755-19878) | add the second line to the set-up (his yes) |
| C10006269, C10006303, C10006326, C10006255 | Cannot be made by any way tried | question 27 for Chris, `questions/q27-page.json`, proof `questions/q27-evidence.txt` |
| C10008098 | No screen makes a company-wide rate, but a deleted rate is stored as one; C10006290 checks the same | retire (his yes) |

Walks: `probe/p116_scan.mjs` to `probe/p130_delline.mjs`. The site was put back to South Dallas Service Center.

**Done after the QA lead's "Yes to all three, go with your recommendations" (25 Dec 2026, 23:00 UTC):**
- Question 27 is on Chris's page (exactly the sealed text of `questions/q27-page.json`); no answer yet.
- C10006217, C10006260, C10006440, C10008061: second line for another technician added to the set-up, expected unchanged; C10006217 READY.
  Proved with the exact figures first: S13755-19881 ($50.00 less $95.00, second line $100.00): (-$45.00) and (-$45.00)/hr; S13755-19880
  ($100.00 part less $117.61, second line $100.00): (-$17.61) on Completed and on Invoiced (`probe/p131_negexact.mjs`, `probe/p132_partexact.mjs`).
- C10008098 retired: folder "Skipped - retired, covered by another test" (10000263), marked Skipped in run 90.
- Suite read back: 333 tests = 322 READY + 10 HOLD + 1 retired. Run 90: 327 tests, all on their latest version, no result lost. Writes:
  `tms/apply3.py`, `tms/write-log-3.jsonl`.

## 26 Dec 2026: message to Chris sent, two more tests in the run (QA lead's order)
- **Chris:** Slack message about question 27 sent in the QA lead's name with his own key, not the connector (`questions/q27-slack.txt`,
  sent with `build/testing-tools/slack_send.py`, logged in `build/slack-sent.jsonl`). His answer may come on the page or in that chat.
- **C10006378 and C10006320** are now in run 90, in the folder 10000264 (run at the end), each with a heading above the preconditions:
  run at the end, discuss with the QA lead first what is needed. C10006378 says exactly which data (over 50,000 rows within one year;
  21,050 and 20,377 there, Completed tab, all locations); C10006320 needs a way to measure one second, which the running session decides.
- Not in the run any more: only the four Chris gave to automated tests (C10006237, C10006263, C10008058, C10008064).
- Run 90: 329 tests, all on their latest version, no result lost. Writes: `tms/apply4.py`, `tms/write-log-4.jsonl`.

## 26 Dec 2026: C10006378, the QA lead wants it run (existing data, or data added in at most 30 minutes)
- With the existing data it cannot be run: about 20,400 rows this year, over 50,000 needed.
- **Smaller than first said:** one finished line gives one row per technician assigned to it (read in the report's code, still to be seen on
  screen in the pilot). 10 technicians on about 3,050 lines are enough, not 29,000 lines. 0 hours each, at a location other than South Dallas.
- Ready to start: `probe/p142_bulk.mjs` (look, setup, pilot, fill) and `probe/p143_export.mjs` (the test itself with `press`).
- **Blocked on:** the saved sign-in for the QA site has expired (tried twice; the site goes to the company Google sign-in with and without it).
  Do it before 31 Dec 2026: lines count on the day they are completed, so from 1 Jan 2027 they would land in a new, empty year.

## 26 Dec 2026, later: question 27 withdrawn, the four tests are ours to unblock (Rule 131)
- Page document `questions/q27` deleted (its text stays in `questions/q27-page.json`); Slack message edited, not deleted (Slack refused the delete with his key). Chris had not read-reacted, replied or answered.
- Routes found in the code of the build (`techprod`), **read only, not seen on the site yet** (Rule 128). Run order once signed in, each read twice with `p148_read.mjs`:

| Test | Route behind the screens | Walk |
|---|---|---|
| C10006303 | A saved line resolves its rate at the location we are signed in at, but the job is only checked against the organization: signed in at Location C, add C's saved line to our South Dallas job | `p147_otherrate.mjs job`, then `add` with LOC set to Location C, then `finish`, `finish done` |
| C10006255 | A labor fee on a third $0.00 line X; invoice ($40.00 labor); then delete X with the many-lines delete, which does not look at the job's state. The fee is then on no line. A fee sent with an unknown line is worth $0.00, so that shorter way does not work | `p144_fee.mjs make`, `x` |
| C10006269 | The delete looks for clocked time first and deletes after; the clock record looks for the technician first and saves after. Both sent at the same moment, own throw-away technician | `p145_gone.mjs make`, `race <name>`, `finish` |
| C10006326 | The same between "create work order" and "delete customer", own customer without contact and asset | `p146_nocust.mjs race`, `finish` |

- If the site refuses one of them: write down what came back, try the next route, and only then a hold with `build/hold-proofs/<id>.json`.

## 26 Dec 2026, last: the four tests are ready, C10006378 was run and passed (build v26.50.1-9c5014a, read again at the end)
All records are ours and stay on the QA site; do not change them. Four at "Test-SV-13755 Location D", dated Dec 26, 2026, all invoiced:

| Test | Record | Read twice on the report |
|---|---|---|
| C10006255 | S-19910, Fee Line A and B, Fee Tech | Invoiced tab: $20.00 and $20.00 |
| C10006269 | S-19911, Shared Line, Shared Tech and a deleted technician | 2.00 / $200.00; Deleted technician 1.00, 1.00, $100.00 |
| C10006303 | S-19912, Location C Line with Location C's rate, Rate Tech | as a user of Location D only: neither "Location C rate" nor "Deleted labor rate" in the list; $100.00; the line drops out with only D Rate 80 |
| C10006326 | S-19920, No Company Line, No Company Tech | "(No company)", not a link |

- **C10006378:** signed in at Location C, This year, All locations, 50,613 rows: no file, the refusal message in red after about 4 seconds. Recorded as passed in run 90 on the QA lead's order.
  Signed in at South Dallas on the same day it gave a file with 20,412 rows: Location C is a day ahead, so its rows were not in South Dallas' "This year" yet (not a difference).
- **Seen, not a ticket:** a finished, NOT invoiced job without a customer makes the whole Completed tab of its location show an error (twice; fine again when the line left the report). It cannot be made on a screen.
  Both leftovers of that kind were deleted.
- Made by `probe/p160_locD.mjs` (Location D), `p142_bulk.mjs` + `p158_dep.mjs` (large data), read by `p161_readD.mjs`, `p163_nc.mjs`, `p168_donly.mjs`, `p143_export.mjs press`; tests written by `tms_ready_five.py`.
- Run 90 read back live: 329 tests, 327 ready, 1 retired (C10008098), 1 to be timed by the running session (C10006320); no result lost.

## 26 Dec 2026, afternoon: requirements page version 37 compared, nothing to change
- Page moved 35 to 37 (Chris Ward, 25 Dec 15:50 UTC). Copy: `build/technician-production-bv/PRD-v37.md`. Compared line by line with version 35: 43 lines made more exact, no new rule.
- Read against it, all still right: C10008062, C10006382, C10008054, C10006380, C10006381, C10006457, C10006362, C10006363, C10006379, C10008080, C10008082, C10008093, C10006475, C10006427,
  C10006445, C10006387, C10006298, C10008073, C10006275, C10006276, C10008085, C10008094, C10008095, C10008100, C10006341.
- Site still on build v26.50.1-9c5014a. Run 90: 329 tests, no test changed by anybody else since this morning, no test on an old version. In the folder but not in the run, on purpose
  (Chris Ward, answers 14 and 19, covered by automated tests): C10006237, C10006263, C10008058, C10008064.

## 26 Dec 2026, 16:45 UTC: readiness check before the QA lead hands run 90 to the running session
- Read live: 329 tests in run 90, all at their newest version; 327 READY (320 for the QA site, 7 for staging after the feature arrives), 1 on hold (C10006320, one second), 1 retired (C10008098, skipped).
  C10006378 already passed. Nobody changed a test since 12:46 UTC. Wording check passes on all 329, 82 pictures open, steps and expected results match in number, no two tests with one title.
- Requirements page still version 37. QA site still v26.50.1-9c5014a. It was ASLEEP; woken (L0100), all prepared data still there: Location D (both tabs), large data (every location, This year, settles in about 9 s).
- **A new version is coming:** branch SV-13755-technician-production-hardening (draft change 5336, comment on SV-13755, 25 Dec), last changed 26 Dec 16:29 UTC. It replaces how the report, its files and the
  My Timesheets card load and calculate, turns the automatic retry into a Retry button, and puts the feature behind the organization switch "TechnicianProduction" (off = no report in the menu).
  Not on the QA site. When it gets there: switch on, check labels again, run everything again. The expected results read against it: no clash found (C10006261 says "one of the three", fine).
- The staging sign-in ended about 15:00 UTC; the seven staging tests need a fresh "before" comparison right before the feature arrives (L0084).
- QA lead, 26 Dec: "Start now, repeat the run when the new version arrives". Chris Ward asked in his chat (`questions/newversion-slack.txt`, proof `questions/newversion-evidence.txt`, log `build/slack-sent.jsonl`).

## 26 Dec 2026: "is it fully build verified?" evidence compared with the tests (v26.50.1-9c5014a, read again at the end)
- `build/testing-tools/seen_on_site.py`: 122 quoted screen texts in the READY tests; 30 (37 tests) were in no recording. Looked at on the site the same day (`probe/p172_texts.mjs` to `p176_lines.mjs`): all as written,
  among them the empty-export message, the location-link line, Tech Hrs, the header and footer of the files, Clock Status, and the Forgotten tooltip on the report (C10006267, our S13755-19865 finished for it).
- **Not seen:** C10006296 "Search locations" (needs more than 8 locations, the site has 4; the search box of technicians and labor rates was seen) and C10006372 (customer name with spaces around it).
- Proven per KIND of set-up, not per test: each test's own names and figures are first built when the test is run.

## 26 Dec 2026, evening: the last two gaps closed; Chris Ward's answer about the versions
- **C10006296 seen:** our second organization "Org C" now has nine locations (`probe/p177_nineloc.mjs`): with 8 the Location panel has no search box, with 9 it reads "Search locations". South Dallas organization not touched.
- **C10006372 seen:** customer saved as "  Test-SV-13755 Spaced Customer  " in the New Customer window (kept with its spaces), work order S13755-19921; screen and CSV show the name without them (`probe/p178_spaced.mjs`).
  Every quoted screen text of the READY tests has now been seen. Both tests unchanged. Build v26.50.1-9c5014a at the end.
- **Chris Ward, Slack, 26 Dec 17:17 UTC:** go on with the version on the QA site now; focus on the answers of his question page, figures, filters, exports, links, permissions; skip for now speed, very large date ranges,
  leftover cents, the error and Retry screens and the on/off switch; write the version in every bug; he will say when the combined version (his and Nikola's) is on the QA site.
- **Leave until the combined version** (his list matched with the tests): C10006205 (no setting to turn on), C10006222 (a year within 5 seconds), C10006261 (leftover cent), C10006275 (366 days), C10006377 and C10006453 (last year's PDF),
  C10006320 (already on hold). No test exists for the error and Retry screens or the switch: new tests, for the test-writing session.
- **CORRECTION, a clash was missed earlier today:** requirements version 37 say "with no feature flag" and C10006205 checks it; the hardening branch adds the switch "TechnicianProduction". When the combined version arrives: ask
  Chris whether the switch stays (then requirement and C10006205 change) or was only for the roll-out. Nothing changed in the tests.

## 26 Dec 2026, night: whole suite checked again on the combined version v26.52.3-c7d8395 (Chris Ward, Slack, 26 Dec 20:03 UTC)
- Requirements page still version 37. Build read at the start and at the end. Every kind of screen, label, route and set-up of the 329 tests walked again (`probe/p180` to `p202`, plus the older probes); test texts not changed by anybody.
- **317 tests:** only the "Last checked" line now names v26.52.3-c7d8395 (`tms_restamp.py`, read back); run 90 brought to those versions, both results in it unchanged (`tms_results_guard.py`). C10006378 (already passed) left on the version it was run with.
- **New on/off switch (clash):** our two extra shops lost the report. Requirements version 37, line 66: "with no feature flag". C10006205 will fail; C10006198 cannot be run until the switch is on for a shop without Internal Work Orders
  (Org B). No way round in the QA shop: Internal Work Orders stays listed there even with the setting off. Question drafted, NOT sent: `questions/switch-slack.txt`, proof `questions/switch-evidence.txt`.
- **C10006351:** its set-up (second organization) no longer works; other set-up seen working in the QA shop: South Dallas, custom range Sep 15 to Sep 19, 2025, Expand all, press Work Order (S2-99xx above S2-100xx). Test not changed, needs the QA lead's yes.
- **C10006320** (on hold): lines are now fetched when asked for; Expand all on last year at South Dallas took about 2 seconds, the test says 1. Not a verdict.
- **QA shop now has nine locations** (five added by hand, "Test-SV-13755 Location E" to "I", empty; `probe/p199_nineqa.mjs`) so C10006296 can be run there. Tests that need a user with two locations: our user "D Only" has Location D and Fort Worth
  (`p201_enrol2.mjs`) and the panel lists two, no search box (C10006297).
- C10006378: run it signed in at Test-SV-13755 Location C (a day ahead); from South Dallas "This year" holds fewer rows and the file downloads.
- **No test exists for:** the error screen and its Retry button, "Too many lines to show", "Too many reports are running at once", the switch being off (report hidden, My Timesheets as before). For the test-writing session.

## 26 Dec 2026, 21:35 UTC: his yes to all three, done
- **Question page** (https://claude.ai/artifact/CYi119LPg4ya4TnqHRkfci, section Technician Production): the test-writing session had already added 27 (does the switch stay, release day), 28 (the new messages in the requirements), 29 (speed of Expand all),
  30 (technician deleted while the line is open) at 21:25 UTC and told Chris. Our drafted switch question was the same as 27, so it was NOT sent again (`questions/switch-slack.txt` is withdrawn). Added: **31**, switch on for shop "Test-SV-13755 Org B"
  on the QA site (`questions/q31-page.json`, proof `questions/switch-evidence.txt`). Slack message sent with the QA lead's own key, not the connector (`questions/q31-slack.txt`, `build/slack-sent.jsonl`).
- **Chris Ward, Slack, 21:30 UTC:** 27 will likely have to wait for Nikola; the others he should be able to answer.
- C10006205 on hold (question 27), C10006198 on hold (question 31), proofs `build/hold-proofs/`. C10006351: set-up in the main QA shop, South Dallas, Sep 15 to 19, 2025, walked by hand (`probe/p203_fourfive_hand.mjs`), READY (`tms_switch_three.py`).
  Run 90 on their newest versions, no result lost.
- **Nine new tests by the test-writing session** (C10008146 to C10008154, "Not available on Build to test Yet"), run 90 now 338: not build-verified yet. Shop Org C stays switched off for C10008151 and C10008152.

## 26 Dec 2026, 22:30 UTC: the nine new tests, and C10006198 released (v26.52.3-c7d8395, read at start and end)
- The test-writing session's message was used as a reference only (Rule 132); every point was checked here.
- **READY, walked with our own set-up (`probe/p204` to `p209`, written with `tms_seven_new.py`):** C10008146, C10008147, C10008148 (South Dallas, Last year: one technician has more than 500 Jobs, 687, with 1,322 lines; last line on screen = last line of the
  file; highest Subtotal first), C10008151 and C10008152 (shop Org C, switch off; source: Chris Ward, Slack, 26 Dec 20:03 UTC "When it is off, the report is hidden and My Timesheets looks as it did before"), C10008153 and C10008154 (Test-SV-13755 Location E,
  technicians "S435 ..." and "S436 ...").
- **Corrected:** C10008153 button label "Save & Close"; C10008152 set-up: "0 Department" -> Enroll, Location is required in the staff window, and saving your own record signs you out.
- **C10008149 and C10008150 stay for staging, checked on screen (`p208`):** losing the connection on the QA site shows "QA env is sleeping" and leaves the report after about 3 seconds.
- **C10006198 READY:** Chris switched the report on for shop Org B (Slack, 21:34 UTC); the Performance group lists the nine reports in the test's order, no Internal Work Orders (`p187`). A tester's own new shop still needs the switch: ask a developer. Question 31 is done.
- Seen once, not looked into: the lines sorted before they had loaded, then "Download Expanded View (CSV)" gave no file within 30 seconds; with the lines loaded first the file came.
- **Suite:** 338 tests: 333 READY; on hold C10006205 (question 27), C10006320 (how to measure one second, question 29), C10008098 (retired); for staging C10008149, C10008150. Run 90 on the newest versions of the changed tests, both results kept.

## 27 Dec 2026, 07:10 UTC: Chris Ward's answers 28 to 33, the ten new tests, and the whole suite on v26.52.3-5a5b6fa (read at start and end)
- **Answers read in his own answer log:** 28 a (keep), 29 d (every technician opens within 1 second; the lines get 10 seconds, checked on staging only), 30 b (unfinished line goes to those still on it, else Unassigned), 31 a (done), 32 a (one row per day once clocked out,
  one row while running), 33 a (a technician not listed when the filter was last changed comes in unticked; build change not on the QA site). Question 27 waits for Nikola. All in the requirements v40 (`PRD-v40.md`).
- **READY, walked with our own records in shop Org B or on existing data (`p212`, `p214`; written with `tms_deleted_and_expand.py`, run 90 guarded, 327 results intact):** C10008155, C10008156, C10008157, C10008159 (22 technicians, 7 seconds to the first lines, last technician loaded).
- **C10008161:** own clock started 26 Dec 11:03 PM in Org B, whose time zone was changed to America/Los_Angeles for this; read after its midnight (08:00 UTC), `p213_run.mjs`.
- **C10008079 cannot pass now (seen, `p220`):** Cal comes back ticked. Its mark still says READY; proposal to the QA lead: hold it like C10008162 and C10008163 until Chris says the change is there.
- **C10006320 measured (`p218`):** all 22 technicians open 73 to 90 ms after the click, five times. Its step 5 says "chevron", the icon is a double chevron (12 other tests say so).
- **26 tests reworded by others after our check of 26 Dec:** compared line by line; new steps and records seen on the new version (`p215`, `p216`, `p217`): C10006199, C10006229, C10006254, C10006259, C10006351, C10006391, C10006395, C10008056, C10008096.
- **What the new version changes in this report (code, finding aid):** Expand all above 10,000 lines, sorting while technicians are open (seen, `p217`), a deleted first technician. No label changed. The other READY tests stand on v26.52.3-c7d8395, 26 Dec.
- **Staging (v26.52.3-752692a) does not have the report yet:** C10008149, C10008150, C10008158, C10008160, C10008164, and the after-release half of C10006416 to C10006420, C10008099, C10008100.

## 27 Dec 2026, 08:00 UTC: "Yes to all three" (QA lead) done, and the test-writing session's second message checked
- **C10008079 on hold** until Chris Ward's filter change is on the QA site (proof `build/hold-proofs/10008079.json`, `questions/filter-evidence.txt`). **C10006320** marked as checked by our tool with the result, "double chevron" in step 5; its start texts no longer ask the tester
  to find a way to measure (`tms_hold_and_second.py`). Run 90: 350 tests, 327 results intact. The running session already passed C10006320 at 06:49 UTC.
- **C10008162 and C10008163 already behave as written on v26.52.3-5a5b6fa** (`probe/p221_link.mjs` d twice, c twice, with the running session's technicians "TP-S5-45l"). Kept on hold: Chris's change touches exactly this, so they are run after it.
- **C10008165, C10008166 (new):** work orders S2-54998, S2-54999, S2-55000, S2-55001 are on staging, Approved, 2.0 hours, right customers (`probe/p222_stgorders.mjs`, control number not found). Not to be edited or clocked. Not build-verified: the report is not on staging and question 34 is not answered
  (his page: the requirements say a technician deleted before the release keeps an even share, S4-E5b; the code read by the test-writing session gives Ana everything; read only, not seen).
- **C10008161 READY (08:06 UTC):** own clock in Org B, 11:03 PM to 12:02 AM over a real midnight. Running: one row, yesterday's date, whole time. After Clock Out: 11:03 PM to 11:59 PM (0.94) and 12:00 AM to 12:02 AM (0.04). My Timesheets opens on "Today", which shows only today's row,
  so two steps were added (Date Range, "This month"), the result text unchanged (`tms_midnight.py`, `probe/p223_month.mjs`). This also confirms the corrected words of C10008084. Org B is back on America/Edmonton.
- **Suite now, read live:** 350 tests: 337 READY, C10006320 checked by tool, C10008098 retired, 11 left (C10006205, C10008079, C10008162, C10008163, C10008149, C10008150, C10008158, C10008160, C10008164, C10008165, C10008166).

## 27 Dec 2026, 16:05 UTC: the test-writing session's third message, checked point by point (QA site now v26.52.3-bf6f0e9, staging v26.52.3-1bf66b8)
- **Sources read:** Chris Ward, question 34, option a (14:58 UTC): a technician deleted before the release leaves the line to those still on it, finished or not; alone on it, "Deleted technician" gets it. Requirements compared line by line with v40 (`PRD-v41.md`): S4-E5b changed; design links and one sentence
  about the standard error message after a server error added. SV-15044 is Ready for QA. Only C10008165 to C10008168 rest on S4-E5b, and they follow the new words.
- **Code (finding aid), 5a5b6fa58c to bf6f0e9150:** the technician choice covers who was listed at the last change (question 33); long technician and labor rate choices travel shortened in the page address (SV-15044). No label changed.
- **Staging, seen (`probe/p222_stgorders.mjs`):** S2-54998, S2-54999 (Approved, Ana and "Deleted user"), S2-55000, S2-55001 (Approved, Unassigned), S2-55003 (Complete, closed Dec 27, Ana and "Deleted user"), S2-55004 (Complete, closed Dec 27, Unassigned); each 2.00 hours, $200. The report is not in the Reports menu.
- **The QA site's sign-in ended** (`sso_required` with the right value, 64 characters). Not walked on bf6f0e9 yet, nothing written: C10008169 (new); C10008079, C10008162, C10008163 (their HOLD line is out of date: passed in run 90 at 15:45 UTC by the running session);
  the reworded C10006388, C10006424, C10008057, C10008161; the tests on the page link and the labor rate filter, because the address changed: C10006232, C10006233, C10006234, C10006279, C10006293, C10006298, C10006301, C10006387, C10008073, C10008074, C10008075, C10008087.
- **Run 90, read live:** 353 tests, 333 passed, 19 without a result, 1 retired. C10006378 is on version 3 in the run, the test is on version 4.

## 27 Dec 2026, 22:40 to 23:05 UTC: walked on v26.52.3-bf6f0e9 with the new sign-in (same version at the start and the end)
- **Set to READY, only the last lines changed (`tms_filter_ready.py`, run 90 on the new versions, 335 results checked, 0 problems):** C10008079 (seen three times), C10008162, C10008163 (link in a separate browser), C10008169.
- **C10008169, whole test with our own records (`probe/p224_rate.mjs`, twice):** 170 labor rates listed, one ticked, $250.00 becomes $100.00; same after a reload and in a new tab; the CSV's "Labor Rates:" line names only that rate. The problem of SV-15044 is not there any more on this version. The ticket was not touched.
- **Looked at again and still as written:** C10006232, C10006233, C10006234 (`p226_links.mjs`), C10006298, C10006387 (`p227_rest.mjs`), C10006301, C10006293 (each rate alone; "No labor rate" alone not repeated), C10008073 (a link opens on its own location; same user), C10008074, C10008075, C10008087 (the line under the chips; with a location that does not exist, not a second user).
- **New words confirmed:** C10006388 (Authorized reads Approved in the list, then Complete), C10006424 (Date calendar, same day twice, Apply), C10008057 ($112.51, $112.51, $225.01). C10008161 repeats its own first two steps, seen on 27 Dec morning; not walked again.
- **Not repeated:** C10006279 (needs a second user without Full View). The new version changes only how technician and labor rate choices are written in the address.
- **Left:** nine tests for staging (C10008149, C10008150, C10008158, C10008160, C10008164 to C10008168) and C10006205 (question 27).

## 29 Dec 2026, 07:30 UTC: full build verification of Technician Production started (QA lead: "And then you must automatically start Build verification for Technician Production.")
Run 90 read live: 443 tests (QA site sv13755, v26.52.3-6efa9de). Work list: `to-verify-2026-12-29.json` (made with `../ship-to-bv/checked_since_change.py 90` and `reworded_since.py`).
- 23 checked and not changed since · 139 where only one start sentence came in after our check ("Make sure Technician Production was last left on the Completed tab, ...") · 111 with more new words · 116 marked READY without a check line (47 of them Sales by Technician) · 49 not available yet or on hold · 5 others (4 retired).
- Order of work: the start sentence once on screen, then the 111, then the 116, then the ones on hold. Records for Sales by Technician stand at Locations C, F, G, H. Clocks still running on purpose: see `probe/sbt_spec.mjs` (C10008625 after 10:00 UTC 29 Dec; C10008627 and C10008629 after 07:05 UTC 30 Dec).
- Ship To is finished and handed over: `../ship-to-bv/HANDOVER-TO-TEST-RUNNING-2026-12-29.md`.

## 29 Dec 2026, 15:00 UTC: full build verification of Technician Production finished on v26.52.3-6efa9de (read at the start and the end)
- 444 tests in run 90. 382 READY tests carry today's check line; 14 READY tests do not and need the QA lead's yes to be corrected (`findings-2026-12-29.md`, last section).
- Writes: only the last-checked line (`tms_stamp_1229.py`), 382 tests, read back; run 90 on the newest versions; results guard 341 results, 0 problems.
- To run now by the running session: 119 (48 never run, 65 changed after their pass, 6 two-day tests); lists in `findings-2026-12-29.md` and the test-writing session's message.
- Open: C10008616 and C10008625 (site differs from the requirement), the 50-value limit on "Select all" locations (possible product-owner question, nothing sent).

**29 Dec 2026, 15:10 UTC.** QA site on v26.52.5-1bc8dfc. The approved corrections are in TMS (10 tests) and seven tests that waited for a change are READY (C10008397 to C10008401, C10008592, C10008593). Open with the QA lead: C10008651 (two corrections to the test), the ticket texts in `build/technician-production-bv/ticket-texts-2026-12-29.md`, and the two deleted tests that still sit in run 90 (C10008151, C10008152). Details: `build/technician-production-bv/findings-2026-12-29.md`, last section.

**29 Dec 2026, 16:45 UTC.** Handed over: 128 tests to run (`build/technician-production-bv/HANDOVER-2026-12-29.md`). Next for this session: when a version with requirements page 45 is on the QA site, verify the 11 rewritten tests and the new ones, and look again at the 13 tests whose set-up deletes a technician and at C10006378. Tickets belong to the test-running session.

**29 Dec 2026, later.** The handover is ON HOLD (QA lead): wait for him to pass on the test-writing session's message with more tests, build verify those, then write one new message for the test-running session. No rule may be learnt from that message without his yes (Rule 134).

**29 Dec 2026, 17:10 UTC.** The hold is over: the 16 extra tests are verified, 137 tests are ready to run (`build/technician-production-bv/HANDOVER-2026-12-29.md`). Next here: when Nikola posts that a change is on sv13755 (switches and delete rule expected 30 Dec, the 4,000 limit after that), verify the 47 tests in "On hold - waiting for the developer" and look again at C10008155, C10008156, C10008157, C10008394, C10008395. Then the 40 staging tests after the release.

**29 Dec 2026, 17:25 UTC.** The QA lead wants the tester session to run ALL 390 ready tests, the 137 priority tests first. The handover message says so and lists the other 253.

**29 Dec 2026, 17:25 UTC.** C10006320 is ready (see `findings-2026-12-29.md`): 391 of 478 verified, 138 priority tests + 253 others. A check every 2 hours in this session reads Nikola's thread (`build/testing-tools/slack_thread.py`) and starts the 47 tests when a change is there.

**29 Dec 2026, 17:35 UTC.** Asking Nikola to change a switch is the tester session's job (QA lead). This session looks at the screens in both states (main QA shop on, our own shop off) and says what was not seen: the change itself in C10008802, C10008803, C10008808, C10008809, C10008810, and one switch only in C10008804, C10008805.

**29 Dec 2026, 20:00 UTC.** The 47 tests are done on v26.52.5-472a6b0: 438 of 478 ready, 40 wait for staging. 16 will fail (texts 5 to 10), 6 need a switch change that the tester session asks for. The 2-hour check of Nikola's thread is off. Next here: the 40 staging tests after the release; a second look when a new version brings fixes for texts 5 to 10. Details: `build/technician-production-bv/findings-2026-12-29.md`, message: `build/technician-production-bv/HANDOVER-2026-12-29.md`.

**31 Dec 2026, 06:45 UTC.** Order of the QA lead: build verify the tests the test-writing session changed or added on 30 Dec, then write its message. Read live: C10008832, C10008833 (changed), C10008855 to C10008862 (new), C10008863, C10008864 (new, said to wait for the developer). All 12 are READY without our check line; the tester session has marked them passed (30 Dec, 21:48 to 23:41 UTC). Requirement read: version 49 (`PRD-v49.md`), it matches the 12 tests. Site v26.52.5-42a1b5e. NOT walked by us yet: the saved sign-in for sv13755 has ended (two tries). Walk script ready: `probe/p356_declined.mjs` (make, after, approve), rest with `probe/p352_del.mjs` see, del, inv, pay. Then look again at the 14 tests whose fixes arrived (C10008815 to C10008823, C10008825 to C10008828, C10008840) and give them a check line.

**31 Dec 2026, 07:45 UTC.** Done on v26.52.5-42a1b5e: the 12 new or changed tests and the 14 fixed ones, plus C10008616 (`findings-2026-12-29.md`, last section). Without a check line: C10008862 (seen as written with overlapping times; the exact set-up, our Eli at Location I, line O65, is read at 08:26 UTC: `PLACE="Test-SV-13755 Location I" WHOU=eli node p358_mine.mjs Yesterday Today`, then `tms_ready_1231.py`, stop Eli's clock with `p325_eliout.mjs`, remove Eli from Location I), C10008860 (set-up line to be corrected, needs the QA lead's yes), the 6 switch tests (C10008802, C10008803, C10008805, C10008808, C10008809, C10008810). 40 tests wait for staging. Message for the test-writing session: `MESSAGE-TO-TEST-WRITING-2026-12-31.md`.

**31 Dec 2026, 08:35 UTC.** C10008862 seen with its exact set-up (finished 12:05 to 2:20 AM, open since 2:25 AM; read at 2:26 AM the next day) and its check line written; results guard 454 results, 0 problems. Our clocks are stopped and the extra location access of Ivy and Eli is removed. Open: C10008860 (set-up line, QA lead's yes), 40 tests for staging.

**31 Dec 2026, later.** C10008860 corrected with the QA lead's yes (make the person a technician, add the hour, set the role back) and its check line written; results guard 454 results, 0 problems. 448 of 488 tests completed, 40 wait for staging.

**31 Dec 2026, 12:20 UTC.** Read live: 448 ready tests, all Passed; 40 for staging. The site has v26.52.5-2880c9f since 11:02 UTC (fixes for C10006385, C10006387; the tester session repeated them and 40 tests around them). Our check lines name v26.52.5-42a1b5e. Message for the tester session: `build/technician-production-bv/MESSAGE-TO-TESTER-2026-12-31.md` (C10008860 to run once more, its set-up changed after its result).
