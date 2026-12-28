# REPORT F: the whole design and our 61 design tests (28 Dec 2026)

Feature: Sales by Technician ("Technician Production" and the My Timesheets card). Read only: nothing was changed anywhere; this file is the only output.
Everything below was judged from the documents, the pictures and the exported tests. Nothing was run on a build.

## A. Reading coverage

| Source | Read |
|---|---|
| full-check-2026-12-28/BRIEF.md | whole file |
| PRD v43 (sources/CONFLUENCE-1042710552-v43-read-2026-12-28.md) | 710 of 710 lines |
| Tech plan v11 (sources/TECH-PLAN-1102970919-v11-read-2026-12-28.txt) | 2,575 of 2,575 lines |
| PRD-VALIDATION-ANSWER-LEDGER.md | 57 of 57 lines |
| po-answers-2026-12-14, -25, -26, -27 (2 files), -28 (2 files) | all 7 files, whole |
| tests-F.txt | 2,098 of 2,098 lines, 61 tests |
| live-tests.txt | all 372 titles; searched for every text below; the related tests named below read in full or in their expected results |
| Design: canvas.json and 45 boards (*.dc.html) | all, whole; 70 pictures on boards |
| Design pictures | 71 of 71 opened: 64 in design-now/img (63 used by boards, c_loc_menu.png used by no board) and 7 older ones that are only in the earlier export (board figures 1, 64 to 69) |
| DESIGN-DIVERGENCE-REGISTER.json, DESIGN-COVERAGE-2026-12-14.md, NOT_TESTABLE in authoring/tp_lib.py | whole |

Script check of the 61 titles: none over 80 characters, none with a semicolon. Arithmetic recalculated in 10006427 (D-02), 10006437 (D-12), 10006440 (D-15), 10006450 (D-25), 10006452 (D-27), 10006454 (D-48), 10006463 (D-36): all right.

## B. Findings

Authority used: the canvas's own rule "The PRD says what it does; the design canvas shows exactly how it looks. If they disagree, the PRD wins."

Count: 21 findings: 3 WRONG, 1 UNRUNNABLE, 2 GAP, 7 PARTLY, 4 WORDING, 4 QUESTION.

| id | kind | test(s) | source, quoted | what is wrong | exact fix |
|---|---|---|---|---|---|
| F-01 | GAP | none; nearest 10008158 (S6-43), 10008164 (S6-46), 10006320 (S6-17, automated only), 10006442 (D-17) | Board "Lines loading": "A loading indicator shows under the technician until their lines arrive. The rest of the report stays usable." S6-R18: "A loading indicator shows under a technician until their lines arrive." | Three tests say "a loading indicator" only; none says what it looks like or where it is (three blue dots in a row, centred, in a row of their own directly under the technician), and none checks that the rest of the report can still be used. 10006442 (D-17) attaches the Expand all picture but not a word on the changed caption. | New test N-1 below. |
| F-02 | PARTLY | 10008149 (S6-42), 10008160 (S6-45) | Board "Lines that cannot load": "If the lines fail to load, the message and Retry show under that technician." Picture e_lines_failed | Words, place "under that technician" and Retry are covered. The look is not: small red text centred in the table, blue "Retry" with a round arrow to its right, no box. | New test N-2 below (or, if you prefer fewer tests, add its step 7 result to 10008149 step 7). |
| F-03 | PARTLY | 10008150 (S9-11) | Board "The report cannot load": "If the report fails to load, the message and Retry show above the table". Story 9: "Above the table, "Something went wrong loading this report. Please try again." shows with a "Retry" button." Picture g_load_failed | Words, Retry and "no empty-state text" are covered. The look is not: red text at the table's left edge between the chips and the column headers, blue Retry with a round arrow right after it, header row stays. | New test N-3 below (or add its step 6 result to 10008150 step 6). |
| F-04 | WRONG | 10006474 (D-47) step 6 | Pictures o_default and fl_hours_tech: the Hours chip gets narrower and Lines, Technician and Labor Rate move left. 10006455 (D-49) step 5 itself says a chip that grows "pushes the Technician and Labor Rate chips to the right" | "The chips keep their places" cannot be true when the Hours chip's width changes; a right build fails the test. Contradicts 10006455 (D-49). | Old: "The chips keep their places; only the Hours chip's width changes with its text." New: "Only the Hours chip changes width. The chips after it move along with it, in the same order, and no chip overlaps another." |
| F-05 | WRONG | 10006437 (D-12) step 3 | S6-R14: "A line nobody clocked shows the "Not clocked" tag in its Technician cell." | "Each line row has … a blank Technician cell" is false for "TP-D-12 Line 3", which the preconditions leave unclocked. A right build fails the test; 10006438 (D-13) expects the tag on the same data. | Old: "Each line row has no chevron and a blank Technician cell; its first text is the date in the Date column, newest first." New: "No line row has a chevron. The Technician cell is blank on "TP-D-12 Line 1 …" and "TP-D-12 Line 2" and reads "Not clocked" on "TP-D-12 Line 3". Each line shows its date in the Date column." |
| F-06 | WORDING | 10006437 (D-12) step 3 | S6-R6: "Lines show newest first by default." | All three lines are finished the same day, so "newest first" cannot be judged and "the first line … the second" is not a fixed line. Order is tested by 10006309 (S6-06). | Old: "Labor Delta reads +0.25 in green on the first line and 0.00 in the normal text colour, with no sign, on the second." New: "Labor Delta reads +0.25 in green on "TP-D-12 Line 1 …" and 0.00 in the normal text colour, with no sign, on "TP-D-12 Line 2"." ("newest first" goes with F-05.) |
| F-07 | UNRUNNABLE | 10006458 (D-31) steps 2 and 3 | S2-R3: "An "Unassigned" row holds counted lines nobody clocked and nobody is assigned to." S5-R10: "Technician lists only technicians with work in the selected date range and locations" | The results need an Unassigned row and list entry, but no precondition makes an unassigned line. At a clean location the first row is Deleted technician and the test cannot be judged. (10006212, S2-07, has the line.) | Add after "TP-D-31 Line 2" is marked Complete: "Have work order 3 for "TP-D-31 Customer" at this location with one approved line, "TP-D-31 Line 3": Estimated time 1.00 hours, labor $100.00 and no parts, with no technician assigned and nobody clocked into it, marked Complete today." |
| F-08 | PARTLY | 10006458 (D-31); also 10006270 (S4-27) and 10008397 (S4-47) open the row | Board "Deleted technician": "Expanded, Deleted technician lists its lines like any technician, newest first." | Opening the row is tested; the order newest first and blank Technician cells on that row are not, although 10006458 (D-31) attaches the picture g_deleted_lines. Low risk. | In 10006458 (D-31) add a precondition: "Dan also clocked into "TP-D-31 Line 4" (same values, own work order) for 1.00 hour yesterday, marked Complete yesterday (yesterday must be in this month)", made before the staff record is deleted. Add steps "Press Escape to close the panel." (The panel closes.) and "Click the chevron on the "Deleted technician" row." (Result: ""TP-D-31 Line 2" (today) shows above "TP-D-31 Line 4" (yesterday). Neither row has a chevron; the Technician cell of Line 4 is blank and that of Line 2 reads "Not clocked".") |
| F-09 | WRONG | 10006468 (D-41) step 2 | S6-R17: "Technician, Customer, WO Line and Location stay on one line with an ellipsis; the full text shows on hover." S7-R12 repeats it | "It may use the empty cells beside it" lets a 50-character name run over the Date and Work Order cells without three dots. The PRD asks for the ellipsis, and 10006319 (S6-16) step 3 expects it. The picture does draw "Dennis Hernandez" running a little past the start of Date (fl_rate, o_default); the PRD wins over the picture. | Old: "Each long technician name stays on one line and covers no other text; it may use the empty cells beside it." New: "Each long technician name stays on one line, is cut with three dots where it does not fit in the Technician column, and covers no other text." The picture difference goes in the register (F-20). |
| F-10 | PARTLY | 10006439 (D-14), 10006468 (D-41), 10006319 (S6-16) | S6-R17: "the full text shows on hover" for "Technician, Customer, WO Line and Location" | Hover is checked for WO Line (10006439 (D-14), 10006319) and Customer (10006468 (D-41)). Nobody hovers a cut technician name or a cut location name. | 10006319: add step 5 "Hover the technician name on the technician row." (Result: "The full technician name shows on hover.") and step 6 "Hover the Location text of the line." (Result: "The full location name shows on hover."). Its precondition must then name a location too long for the column. |
| F-11 | GAP | none | S2 table, ELR: "The row's labor ÷ its Clocked Hrs", "empty-value dash when Clocked Hrs is 0.00". S6-R11: "ELR on a line is its labor ÷ its Clocked Hrs." Pictures e_unclocked and g_deleted_lines draw "$0.00/hr" | Zero case: clocked time but no labor money. No live test expects "$0.00/hr"; a build that shows a dash there passes all 372 tests. 10006440 (D-15), 10006258 and 10008061 have the data but do not look at ELR. | 10006440 (D-15) step 3, add the line: "TP-D-15 Ana's ELR reads $0.00/hr, not a dash: she clocked 1.00 hour and the line has no labor." |
| F-12 | PARTLY | 10006455 (D-49), 10006446 (D-21) | Picture c_loc: the chip reads "Location: 2 locations" when two of three locations are ticked. S5-R1: chips "look and behave like the filter chips on every other report" | 10006455 (D-49) checks "All locations" and 10008054 checks "No locations"; no test checks the text for some but not all. Both tests attach the picture c_loc, which shows a text neither expects. | New test N-4 below; and take c_loc.png off 10006455 (D-49) (its result is "All locations"). |
| F-13 | PARTLY | 10006438 (D-13), 10006370 (S8-14) | S2 table: ELR "$123.45/hr"; money "e.g. $1,234.56". Picture e_unclocked: "$1,056.45/hr" | No test has an ELR of $1,000 or more on screen; 10006370 (S8-14) has 1000.00 in the CSV only. A missing comma would not be noticed. Low risk. | 10006370 (S8-14) already has the data (labor $1500.00, ELR 1000.00): add to its step 2 result "On screen TP-S8-14 Ana's ELR reads $1,000.00/hr." |
| F-14 | PARTLY | 10006456 (D-29) step 7 | Pictures g_empty, g_empty_filtered, g_no_locations, g_load_failed: the double chevron in the header row is paler when there are no rows | Nothing looks at that icon. Low risk. | Add to step 7: "The double chevron in the header row is paler than when there are rows." |
| F-15 | WORDING | 10006437 (D-12), 10006468 (D-41), 10006461 (D-34), 10006481 (D-95) preconditions | S6-R15a: Work Order links "when the user has 'Work Orders → View'". S6-R15 ties 'See Financial Data' to the Invoiced tab only; S5-N1 ties Full View to Tech time only | 'See Financial Data' (all four) and 'Work orders → View mode → Full View' are asked for but no step needs them. 10006481 (D-95) needs none of the extra four. | Remove 'See Financial Data' and 'Work orders → View mode → Full View' from 10006437 (D-12), 10006468 (D-41) and, where listed, 10006461 (D-34). 10006481 (D-95): keep only 'Page Access → Reports'. (10006319 and two-location tests are not touched.) |
| F-16 | WORDING | 10008149, 10008160, 10008150 (not my tests) | Tech plan v11: "Phases 1 to 6 are built … QA environment: sv13755, deployed from that head." S6-R18c moves only "The 10-second limits" to staging | These three wait for staging, "Not available on Build to test Yet". The plan lists the error handling (FR-131c, FR-202) in Phase 4, which is built and on the QA site. The reason for the hold may be out of date. I did not check the site. | Ask Build Verification to look at the QA site; if the messages are there, move the three tests out of "To be Run On Staging" and drop "on staging, after this feature is deployed to staging". |
| F-17 | QUESTION | NOT_TESTABLE MSG-11, S9-N3 | S9-N3: "One user can have 4 requests of this report running at once, and one organization 8. … A request over either limit is refused" ; board "Too many reports running at once" | The reason says one person cannot start that many by hand. With the PRD's limits a person may be able to: five browser tabs, each on "Last year" at the largest location, each with "Download Expanded View (CSV)" clicked one after the other. It depends on each export running long enough; the plan's own QA times are 5 to 17 seconds for one large Expand all. The other half of the reason, "the limits are higher still on the QA site and staging", stands in our note under Chris's answer 28; neither the PRD nor the plan gives other numbers. Why it matters: two toasts with their own colour and time (orange 10 seconds, red 5 seconds) are never looked at. | Ask the developer: "What are the two limits on the QA site and on staging?" If they are 4 and 8 there, write a test (Expanded CSV in five tabs; expected: red toast bottom right, "Too many reports are running at once. Please wait for one to finish and try again.", gone after about 5 seconds, report rows stay). |
| F-18 | QUESTION | 10008150 (S9-11) | S9-R7: "While the report loads, the previous rows stay on screen until the new ones arrive." Picture g_load_failed: message, header row, no rows, no Totals | No text says whether the earlier rows stay or go when the new load fails. The picture shows none. If old rows stayed under a chip that says "Last year", the reader would take them for last year's. | PO question: "When the report cannot load after a filter change, does the table go empty, as in the design picture, or do the earlier rows stay?" Recommended: empty, as drawn. N-3 leaves this out until answered. |
| F-19 | QUESTION | 10008149, 10008160, 10008150, N-2, N-3 | Story 6: "If a technician's lines cannot load for any other reason, "Something went wrong loading these lines." shows" | Switching the internet off is the only way by hand, and it has never been seen to work on a build. An app may also wait for the connection to come back and keep showing the dots; no source says which. If it waits, five tests cannot be run as written. | Build Verification tries it once before N-2 and N-3 go to testers. If the dots just stay, ask the PO whether that is accepted: S9's "any other reason" suggests the message should show. |
| F-20 | QUESTION | 10006447 (D-22), 10006434 (D-09), 10006468 (D-41) | Pictures: g_busy_export shows a small arrow on Parts Earned under the mouse while the table is sorted by Technician; fl_rate shows a circled X instead of the down arrow on the open Labor Rate chip, although all rates are selected; no other open chip has it | Neither is described in the PRD, so no result can be written. 10006447 (D-22) stays right for the sorted column, but its title "only on the sorted header" is not true while pointing at another header. | Compare with Sales By Customer (S5-R1: "look and behave like the filter chips on every other report"); no PO question needed if that report does the same. 10006447 (D-22) title: "Design: The sort arrow shows on the header the table is sorted by". |
| F-21 | WORDING | DESIGN-DIVERGENCE-REGISTER.json | PRD v43 S5-R8, S5-R2a, S5-R8a, S11-R10, S8-R14, S4-R16 | The register is out of date and incomplete; full list under "Design against PRD" in section C. | Update the rows listed there. |

### New tests proposed

**N-1. Design: Three blue dots show under a technician while the lines load** (68 characters)
Preconditions:
- Sign in as a user whose role has 'Page Access → Reports', at a location with about a year of work (on the QA site, South Dallas Service Center has 12,326 lines last year).
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Be ready to take a screenshot.

| Step | Expected |
|---|---|
| 1. Click Reports in the top menu. | The Reports menu opens. |
| 2. Click Technician Production in the Performance group. | The report opens on the Completed tab. |
| 3. Click the Date chip. | The Date panel opens. |
| 4. Click "Last year". | The report shows last year. |
| 5. Press Escape to close the panel. | The panel is closed. |
| 6. Click the double chevron in the column header row. | Every technician opens. |
| 7. Take a screenshot at once, before any lines show. | Under each opened technician, three blue dots show side by side in a row of their own, in the middle of the table. The technician rows, the chips and the Totals row still show. |
| 8. Click the three dots at the top right of the report while blue dots still show. | The download menu opens: the report can still be used. |
| 9. Wait until the lines of the first technician show. | The blue dots under that technician are gone. |

Attach e_lines_loading.jpg and e_all.png. Source: board "Lines loading", board "Expand all", S6-R18.

**N-2. Design: The message for lines that cannot load is red with a blue Retry** (71 characters; after F-19)
Preconditions: as 10008149 (S6-42), with the site as F-16 decides.
Steps 1 to 7 as 10008149. Expected at step 7: "Under that technician, in the middle of the table, "Something went wrong loading these lines." shows in small red text. To its right is a blue "Retry" with a blue round arrow, with no box around it. The technician rows, the chips and the Totals row still show." Last step: turn the internet connection on again (The connection is back.).
Do not expect or forbid the "Ooooops! An error occurred" toast: the PRD ties it to "a server error", which switching the internet off is not. Attach e_lines_failed.jpg.

**N-3. Design: The message for a report that cannot load sits above the table** (70 characters; after F-19)
Preconditions and steps 1 to 6 as 10008150 (S9-11). Expected at step 6: "Between the filter chips and the column headers, starting at the left edge of the table, "Something went wrong loading this report. Please try again." shows in red. Right after it is a blue "Retry" with a blue round arrow. The column headers stay, and the message covers neither the chips nor the headers." Last step: turn the internet connection on again (The connection is back.). Same remark on the toast; empty table left out until F-18 is answered. Attach g_load_failed.jpg.

**N-4. Design: The Location chip shows how many locations are ticked** (61 characters)
Preconditions:
- Sign in as a user whose role has 'Page Access → Reports', at three locations, "TP-D-105 Location-A", "TP-D-105 Location-B" and "TP-D-105 Location-C", with "TP-D-105 Location-A" active.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.

| Step | Expected |
|---|---|
| 1. Click Reports in the top menu. | The Reports menu opens. |
| 2. Click Technician Production in the Performance group. | The report opens on the Completed tab. |
| 3. Click the Location chip. | The Location panel opens with only TP-D-105 Location-A ticked. |
| 4. Tick TP-D-105 Location-B. | Two locations are ticked; TP-D-105 Location-C is not. |
| 5. Press Escape to close the panel. | The chip reads "Location: 2 locations". |

Attach c_loc.png. The internal number is only a suggestion.

### The four new boards in short

| Board | Existing test | Missing | Way to see it by hand | Not by hand |
|---|---|---|---|---|
| Lines loading | 10008158, 10008164 (words only), 10006320 (automated) | the three blue dots, their place, "stays usable" (F-01) | Expand all on "Last year" at the largest location | nothing |
| Lines that cannot load | 10008149, 10008160 (words, Retry) | red text, place, round arrow (F-02) | switch the internet off while lines load (F-19) | the "Ooooops!" toast (needs a server error); "Too many lines to show. Narrow the date range or filters." and its look (needs over 50,000 lines for one technician) |
| The report cannot load | 10008150 (words, Retry) | red text, left edge, round arrow, headers stay (F-03); empty table (F-18) | switch the internet off while the report loads (F-19) | the "Ooooops!" toast (server error) |
| Too many reports running at once | none | orange warning toast with dark text, 10 seconds, with red text and Retry above the table; red error toast, 5 seconds, rows stay | none proven; see F-17 | both toasts, unless the site's limits are 4 and 8 |

Changed captions: "Deleted technician" ("Clocked or finished work …") changes no result; behaviour is in the Story 4 tests, order of its lines F-08. "Expand all" ("A loading indicator shows under each one until its lines arrive"): words in 10008158 and 10008164, look F-01.

## C. Coverage: every board and picture

All shop, customer, technician and money values in the pictures are sample data, not requirements. What all report pictures share (title bold with info icon, three dots, column icon, chips, headers, left menu) are covered by 10006426 (D-01), 10006427 (D-02), 10006430 (D-05) and are not repeated.

| Board, picture | What it shows | Test that would fail | Verdict |
|---|---|---|---|
| Reports menu, fig 1 (production before) | menu without the report | none needed: "before" picture | not a requirement |
| Reports menu, f_menu_after | third in Performance, order, own icon | 10006426 (D-01) step 1; 10006198 (S1-02) step 1 | COVERED |
| Opens on Completed, f_open | Completed tab blue; default chips; menu item blue | 10006427 (D-02) step 2, 10006426 (D-01) step 2, 10006206 (S2-01) | COVERED (caption says the month is empty, the picture has four rows: difference inside the design) |
| Default view, o_default | headers and their order, one-line headers | 10006427 (D-02) step 2 | COVERED |
| | Unassigned first, dash in ELR, blue chevron, bold names, bold Subtotal, bold Totals | 10006427 (D-02) step 2; colour of the chevron 10006437 (D-12) step 3 | COVERED |
| | sort arrow on Technician | 10006427 (D-02) step 2 | COVERED |
| | green and red Labor Delta | 10006427 (D-02) step 2 | COVERED |
| | chips on two lines under the tabs at 1,600 px | 10006430 (D-05) step 2; 10006302 (S5-31) | COVERED |
| | sideways scroll, Parts Earned slides under Subtotal | 10006467 (D-40) step 2, 10006445 (D-20) step 3 | COVERED |
| | Totals stays at the bottom while rows scroll | 10006448 (D-23) step 3 (last line ends above Totals) | COVERED |
| Title info tooltip, o_info | blue icon, dark box, words, no arrow | 10006428 (D-03) step 3 | COVERED |
| Same range on both tabs, t_completed | Labor Earned, Parts Earned | 10006427 (D-02); 10006231 (S3-07) step 2 | COVERED |
| Same range on both tabs, t_invoiced | Labor Invoiced, Parts Invoiced, active tab look | 10006429 (D-04) step 3; 10006231 step 3 | COVERED |
| Date column follows the tab, td_completed | Work Order header, completion date, date form | 10006310 (S6-07) step 3; 10006228 (S3-04) | COVERED |
| Date column follows the tab, td_invoiced | Invoice header, invoice date | 10006311 (S6-08) steps 3, 4; 10006227 (S3-03) step 4 | COVERED |
| Filters: Date, fl_date | calendar, ten ranges, blue band, Range count, Today, Apply, no Custom entry | 10006431 (D-06) step 3 | COVERED |
| Filters: Hours, fl_hours | two radios, blue filled | 10006432 (D-07) step 3 | COVERED |
| Filters: Hours, fl_hours_tech | "Tech Hrs" header | 10006474 (D-47) step 5 | COVERED |
| | chip narrower, later chips move | 10006474 (D-47) step 6 | WRONG, F-04 |
| Filters: Lines, fl_lines | two radios | 10006432 (D-07) step 5 | COVERED |
| Filters: Lines, fl_lines_clocked | chip text, wider chip pushes others | 10006455 (D-49) steps 4, 5 | COVERED |
| | Unassigned drops out | Story 5 behaviour (S5-R7), other letters | see their report |
| Filters: Technician, fl_tech | search box, Select all, grey count, blue ticks, Clear selection | 10006433 (D-08) step 3, 10006479 (D-93) step 3, 10008059 (D-98) | COVERED |
| | Unassigned first, then A to Z | 10006282 (S5-11) step 3 | COVERED |
| Filters: Labor Rate, fl_rate | No labor rate first, A to Z, bracket before asterisk | 10006434 (D-09) step 3, 10006480 (D-94) step 3 | COVERED |
| | grey count, Clear selection | 10006479 (D-93) step 6 | COVERED |
| | circled X on the open chip | none | QUESTION, F-20 |
| Filters: Location, fl_loc | Select all unticked, "1 selected", tick box looks, Clear selection | 10006435 (D-10) step 3 | COVERED |
| Expand one, e_one | blank Technician cell on lines | 10006437 (D-12) step 3 | WRONG, F-05 |
| | blue number and customer, three dots, 0.00 without sign, Subtotal bold | 10006437 (D-12) step 3 | COVERED (names of lines F-06) |
| | newest first | 10006309 (S6-06) step 3 | COVERED |
| Name stays pinned, e_pin_a | chevron and bold name, no figures, solid background | 10006483 (D-97) step 4, 10006441 (D-16) step 4, 10006306 (S6-03) | COVERED |
| Name stays pinned, e_pin_c, e_pin_b | next row pushes it off | 10006307 (S6-04) step 4 | COVERED |
| Line nobody clocked, e_unclocked | small grey "Not clocked", 0.00, +1.00 green, dash | 10006438 (D-13) step 3; 10006394 (S10-06) | COVERED |
| | "$0.00/hr" on a line without labor | none | GAP, F-11 |
| | "$1,056.45/hr" with a comma | CSV only | PARTLY, F-13 |
| Expand all, e_all | double chevron up, Unassigned first | 10006442 (D-17) step 3 | COVERED |
| | loading indicator under each one (new caption) | 10008158 step 7, 10008164 step 1 | words COVERED; look GAP, F-01 |
| Shared line, e_shared_a, e_shared_b | tooltip under the cell, row highlight | 10006439 (D-14) step 4 | COVERED |
| | the split itself | Story 4 tests | see their report |
| Negative parts, e_negative | (-$n) in normal colour, Subtotal bold | 10006440 (D-15) step 3 | COVERED |
| Forgotten clock-out, e_forgotten | orange box, dark triangle, tooltip look | 10008088 (D-103) steps 3, 4 | COVERED |
| | tooltip words | 10006267 (S4-24) step 4 | COVERED |
| Lines loading, e_lines_loading | three blue dots, row under the technician | none | GAP, F-01 |
| | "The rest of the report stays usable" | none | GAP, F-01 |
| Lines that cannot load, e_lines_failed | words, Retry, figures and Totals stay | 10008149 steps 7, 9 | COVERED |
| | red, centred, blue Retry with round arrow | none | PARTLY, F-02 |
| | red "Ooooops!" toast, bottom right | none | NOT BY HAND: needs a server error |
| Lines that cannot load, e_lines_toomany | "Too many lines to show. …", red, Retry | none | NOT BY HAND: over 50,000 lines for one technician |
| | pale blue box behind Retry while pointing | none | sources silent on it; not proposed |
| Column Selection, c_select | panel place, order, two off | 10006443 (D-18) step 3; 10006333 (S7-04) | COVERED |
| Column Selection, c_select_on | Jobs whole numbers right-aligned, Billed Labor Rate blank on technician rows | 10006444 (D-19) steps 4, 5 | COVERED |
| Every column on, c_all_left | wider than the screen, Subtotal pinned | 10006444 (D-19) step 6 | COVERED |
| Every column on, c_all_right | only Subtotal stays; Technician and Totals label scroll away | 10006445 (D-20) step 3 | COVERED |
| Location column, c_loc | column after WO Line | 10006446 (D-21) step 5 | COVERED |
| | chip "Location: 2 locations" | none | PARTLY, F-12 |
| Location column, c_loc_lines | location per line, blue and plain numbers, customers blue | 10006446 (D-21) step 6 | COVERED |
| | dated on its own location's day | 10008053 (S6-30), 10006274 (S5-03) | COVERED |
| (no board) c_loc_menu | Location panel with two ticked | not used by the design | not a requirement |
| Sort a heading, c_sort_1, c_sort_2 | arrow down then up, Unassigned first | 10006447 (D-22) steps 3, 4 | COVERED |
| Customer column, k_customer_width | about 190 px at 1,920 px, WO Line takes the rest | 10006448 (D-23) step 3 | COVERED |
| | chips on the tabs' row | 10006272 (S5-01) step 2 | COVERED |
| Export menu, x_menu | four texts, no icons or dividers, place | 10006449 (D-24) step 3 | COVERED |
| Summary PDF, x_pdf_completed_summary-1 | title, logo, header lines, zebra rows, bold, colours, footer | 10006450 (D-25) step 5 | COVERED |
| Summary PDF, x_pdf_invoiced_summary-1 | Invoiced headers | 10006454 (D-48) step 6 | COVERED |
| Summary CSV, x_csv_summary | filter lines first, plain numbers, empty ELR | 10006452 (D-27) step 5 | COVERED |
| Expanded View, x_pdf_completed_expanded-1 | bold technician row, lines regular, full names, Not clocked as text | 10006451 (D-26) step 5 | COVERED |
| Expanded View, x_csv_expanded | Clock Status second, name repeated, Not clocked, Forgotten | 10006475 (D-50) step 5; 10008080 (S8-24) step 5 | COVERED |
| Expanded View, x_expanded_cap | red toast, triangle, words, Close, 5 seconds | 10006453 (D-28) step 6 | COVERED |
| No results, g_empty | magnifier in grey circle, two texts, no button, no Totals | 10006456 (D-29) step 7 | COVERED |
| | Technician chip without fill | 10006481 (D-95) step 4 | COVERED |
| | paler double chevron | none | PARTLY, F-14 |
| No results, g_empty_filtered | "No technicians", outlined button | 10006457 (D-30) step 5 | COVERED |
| No results, g_no_locations | "No locations", button | 10008054 (S5-38) step 5; 10008062 (D-100) step 13 | COVERED |
| No tech time, g_noperm_hours | one option | 10006436 (D-11) step 3 | COVERED |
| No tech time, g_noperm_link | link opens on Estimated time | Story 5 behaviour (S5-N2); nothing new to look at | see their report |
| Deleted technician, g_deleted | second row, bold, no special look | 10006458 (D-31) step 2; 10006212 (S2-07) | COVERED; precondition F-07 |
| Deleted technician, g_deleted_lines | opens like any technician | 10006270 (S4-27) and six more Story 4 tests | COVERED |
| | newest first, blank Technician cells | none on this row | PARTLY, F-08 |
| Deleted technician, g_deleted_filter | second in the list | 10006458 (D-31) step 3; 10006282 step 3 | COVERED |
| Link to a location, g_link_location | words, place, plain dark text | 10008087 (D-102) step 5; 10008074 (S5-41) | COVERED |
| Report cannot load, g_load_failed | words, Retry above the table, no empty-state text | 10008150 step 6 | COVERED |
| | red, left edge, round arrow, headers stay | none | PARTLY, F-03 |
| | no rows, no Totals | none | QUESTION, F-18 |
| | red "Ooooops!" toast | none | NOT BY HAND: server error |
| Too many reports, g_busy_report | orange toast, dark text, 10 seconds; red text and Retry above the table | none | NOT BY HAND as recorded; QUESTION F-17 |
| Too many reports, g_busy_export | red toast, 5 seconds, rows stay | none | NOT BY HAND as recorded; QUESTION F-17 |
| | small arrow on the header under the mouse | none | QUESTION, F-20 |
| Dark mode, d_overview | dark page, blue tab, green and red kept | 10006459 (D-32) step 2; 10006393 (S10-05) | COVERED |
| Dark mode, d_hours, d_tech | dark panels, radios, boxes | 10006460 (D-33) steps 3, 5 | COVERED |
| Dark mode, d_expand | blue links, white Subtotal, pinned name readable | 10006461 (D-34) step 3, 10008060 (D-99) step 4 | COVERED |
| Dark mode, d_menu | dark export menu | 10006460 (D-33) step 7 | COVERED |
| My Timesheets before, fig 64 | page without the card | none needed: "before" picture | not a requirement |
| Full View light, fig 65 | card with three bordered sections, grey figures, thin line | 10006462 (D-35) step 2; 10006396 (S11-01) | COVERED |
| Full View light, fig 66 | bold Totals equal to the card, comma from 1,000 | 10006463 (D-36) step 3, 10008063 (D-101) steps 4, 5 | COVERED |
| | yellow Account Access Mode bar | caption: "not part of this change" | not a requirement |
| Full View dark, fig 67 | dark card, white titles, light dividers | 10006464 (D-37) step 2 | COVERED |
| Phone, fig 68 | stacked with dividers, table below runs off the right | 10006465 (D-38) step 2; 10006407 (S11-12) | COVERED |
| Tech view, fig 69 | one row per section, shorter card | 10006466 (D-39) step 2 | COVERED |
| Forgotten clock-out, ts_forgotten | orange tag after Clock Out, struck through, "Not counted" | 10008089 (D-104) step 2; 10008085 (S11-22) steps 4, 5 | COVERED |

Not drawn at all, so nothing to compare: any of the new messages or the blue dots in dark mode or below 1,024 px; the My Timesheets loading placeholder (S11-R13) and its two messages; the "Success" and "Empty export" toasts.

### Design against PRD: what DESIGN-DIVERGENCE-REGISTER.json does not hold yet

| # | Difference | What to do |
|---|---|---|
| R1 | Rows "DRAFTED-PO-QUESTION" 15 to 20 are settled (ledger, questions 15 to 20; PRD v43 S5-R2a, S5-R8a, S11-R10, S8-R14, S4-E11, S4-R16) | change to PO-RULED with the date of the answer |
| R2 | Row "S5-R8 / All technicians" still holds the ruling of 14 Dec: "All technicians" on top, no "Clear selection". PRD v43 S5-R8: "the top row reads "Select all" … and a "Clear selection" link sits at the bottom", as drawn | replace the ruling; the tests (10006479 (D-93), 10006433 (D-08), 10006435 (D-10)) already follow v43 |
| R3 | Row "S1-R1 / Internal Work Orders" is DESIGN-SILENT; the six new pictures draw the entry last in Performance, in the PRD's order | change to agrees with the PRD |
| R4 | Technician name runs past its column without three dots (fl_rate, o_default: "Dennis Hernandez"); S6-R17 asks for an ellipsis | new row, PRD wins (F-09) |
| R5 | g_load_failed shows an empty table; S9-R7 speaks only of loading | new row with question F-18 |
| R6 | Chips without fill in g_load_failed (Technician, Labor Rate), g_busy_report (Technician) and g_no_locations (Location) | add to the row of ruled question 6; same ruling ("chips follow every report's shared chip look in each state") |
| R7 | Arrow on a header under the mouse (g_busy_export) and circled X on the open Labor Rate chip (fl_rate) | new row, PRD silent (F-20) |
| R8 | The four new boards: the red colour, the place and the round arrow of the messages, the three blue dots | new rows: design is the source for the look, PRD silent, cases N-1 to N-3 |
| R9 | Inside the design: f_open's caption "This month is empty here" and the picture with four rows; e_shared captions and pictures give different figures | new row, sample data only, no case |
| R10 | S11-N5, the My Timesheets error text and placeholder (S11-R13) have no picture | new rows DESIGN-SILENT |
| R11 | c_loc_menu.png is in the package but on no board | note only |

No other difference between a design picture and PRD v43 was found.

## D. The 61 tests

52 are right as written (5 of them with a remark), 9 have a finding.

| Test | Result |
|---|---|
| 10006426 (D-01) Design: Technician Production sits third in Performance, highlighted when open | OK |
| 10006427 (D-02) Design: The report page looks as in the design on first opening | OK |
| 10006428 (D-03) Design: The info icon turns blue and shows a dark tooltip | OK |
| 10006429 (D-04) Design: The active tab is blue with a blue underline | OK |
| 10006430 (D-05) Design: At 1,600 px the chips move to their own lines under the tabs | OK |
| 10006431 (D-06) Design: The Date panel has a calendar beside a list of ready ranges | OK |
| 10006432 (D-07) Design: The Hours and Lines panels show two radio options each | OK |
| 10006433 (D-08) Design: The Technician panel has a search box and blue checkboxes | OK |
| 10006434 (D-09) Design: The Labor Rate panel lists No labor rate first, then A to Z | OK (circled X: F-20) |
| 10006435 (D-10) Design: The Location panel ticks the current location only | OK |
| 10006436 (D-11) Design: Without Full View the Hours panel shows one option | OK |
| 10006437 (D-12) Design: Expanded lines show blue links, colored deltas and a bold Subtotal | F-05, F-06, F-15 |
| 10006438 (D-13) Design: The Not clocked tag is small grey text with no pill | OK (F-13 is only a possible extra) |
| 10006439 (D-14) Design: Pointing at a cut-off cell shows its full text in a dark box | OK (hover on other columns: F-10) |
| 10006440 (D-15) Design: Negative money shows in brackets in the normal text colour | OK |
| 10006441 (D-16) Design: The pinned technician row covers the lines scrolled under it | OK |
| 10006442 (D-17) Design: Expand all shows every technician's lines, Unassigned first | OK as far as it goes; look of the dots: F-01 |
| 10006443 (D-18) Design: Column Selection shows on and off toggles | OK |
| 10006444 (D-19) Design: Turning on Jobs and Billed Labor Rate keeps Subtotal at the right | OK |
| 10006445 (D-20) Design: Scrolled sideways, only Subtotal stays in view | OK |
| 10006446 (D-21) Design: A Location column appears when both locations are selected | OK (F-12 is a missing chip text) |
| 10006447 (D-22) Design: The sort arrow shows only on the sorted header | F-20 |
| 10006448 (D-23) Design: At 1,920 px Customer widens and no line hides behind Totals | OK |
| 10006449 (D-24) Design: The three-dot menu lists four downloads with no icons | OK |
| 10006450 (D-25) Design: The Summary PDF reads like the screen | OK |
| 10006451 (D-26) Design: The Expanded PDF shows each line in full under its technician | OK |
| 10006452 (D-27) Design: The CSV files are plain grids with the filter lines on top | OK |
| 10006453 (D-28) Design: The PDF-too-large message is a red toast with a warning icon | OK |
| 10006454 (D-48) Design: The Invoiced Summary PDF uses the Invoiced headers | OK |
| 10006455 (D-49) Design: Each chip shows its current value and grows with it | F-12 |
| 10006456 (D-29) Design: The empty state shows a magnifier and two lines of text | F-14 |
| 10006457 (D-30) Design: With every technician cleared, Clear all filters is an outlined button | OK |
| 10006458 (D-31) Design: The Deleted technician row looks like any technician row | F-07, F-08 |
| 10006459 (D-32) Design: In dark mode the report, chips and tabs look as in the design | OK |
| 10006460 (D-33) Design: In dark mode the panels and the export menu are dark cards | OK |
| 10006461 (D-34) Design: In dark mode expanded lines keep blue links and a bold Subtotal | F-15 |
| 10006462 (D-35) Design: The My Timesheets card has three bordered sections side by side | OK |
| 10006463 (D-36) Design: The My Timesheets Totals row is bold and matches WO Hours | OK |
| 10006464 (D-37) Design: In dark mode the My Timesheets card is a dark card | OK |
| 10006465 (D-38) Design: At phone width the card's sections stack with dividers | OK |
| 10006466 (D-39) Design: With Tech view the card shows one row per section | OK |
| 10006467 (D-40) Design: At 1,440 and 1,536 px the table scrolls with Subtotal in view | OK |
| 10006468 (D-41) Design: Long and special names stay on one line on the report | F-09, F-10, F-15, F-20 |
| 10006469 (D-42) Design: Long names stay inside the filter panels | OK |
| 10006470 (D-43) Design: Long and special names show in full in the exports | OK |
| 10006471 (D-44) Design: Opening and closing a technician keeps every column in place | OK |
| 10006472 (D-45) Design: Expand all and collapse all keep every column in place | OK |
| 10006473 (D-46) Design: Sorting keeps every column in place | OK |
| 10006474 (D-47) Design: Changing a filter keeps every column in place | F-04 |
| 10006475 (D-50) Design: The Expanded CSV has a Clock Status column after Technician | OK |
| 10006479 (D-93) Design: Filter panels have Select all, a grey count and Clear selection | OK |
| 10006480 (D-94) Design: Labor rates starting with a bracket come before an asterisk | OK |
| 10006481 (D-95) Design: With no records the Technician chip looks like other reports' chips | F-15 |
| 10006483 (D-97) Design: The pinned technician row shows only the name and chevron | OK |
| 10008059 (D-98) Design: The grey count in the Technician panel follows the ticks | OK |
| 10008060 (D-99) Design: In dark mode the pinned technician name stays readable | OK |
| 10008062 (D-100) Design: Clear selection works the same in all three filter panels | OK |
| 10008063 (D-101) Design: Hours of 1,000 or more on the card show a comma | OK |
| 10008087 (D-102) Design: The unavailable location line sits between the chips and the table | OK |
| 10008088 (D-103) Design: The Forgotten tag is an orange box with a warning sign | OK |
| 10008089 (D-104) Design: A forgotten clock-in on My Timesheets is marked and struck through | OK |
