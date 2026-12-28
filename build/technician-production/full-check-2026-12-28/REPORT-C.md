# Sales by Technician: full check, part C (PRD Story 5, filters), 28 Dec 2026

Read only: nothing was changed in TMS, Jira, Confluence, Slack, the design or git. The app was not opened.

## A. Reading coverage

| File | Read |
|---|---|
| BRIEF.md | all |
| sources/CONFLUENCE-1042710552-v43-read-2026-12-28.md | lines 1 to 710, all |
| sources/TECH-PLAN-1102970919-v11-read-2026-12-28.txt | lines 1 to 2,575, all |
| PRD-VALIDATION-ANSWER-LEDGER.md | all |
| po-answers-2026-12-*/ (7 files) | all |
| authoring/tp_lib.py | lines 1 to 140 (NOT_TESTABLE is in 102 to 127) |
| DESIGN-DIVERGENCE-REGISTER.json | all |
| full-check-2026-12-28/tests-C.txt | lines 1 to 1,779, all 47 tests in full |
| full-check-2026-12-28/live-tests.txt | titles of all 372 tests; every search named in section B ran over the whole file; read in full from other folders: about 60 tests of Stories 2, 3, 4, 6, 7, 8, 9, 10, Design and "What must not change" that touch filters, links, tabs or locations |
| PROJECT-STATE.md | about the first 24,000 characters and the entries of 27 and 28 Dec; not all |
| PATH-MAP.md | the end part; not all |
| Design, 45 boards | board list; the words of the filter, edge, tab, location, overview and dark-filter boards; 12 pictures looked at: Date, Hours, Location, Labor Rate and Technician panels, no locations, empty (plain and filtered), link to a closed location, deleted technician in the filter, long names, column menu. The other boards belong to other parts |

**Figures:** every number in the 47 tests was recalculated; all are right. For example S5-04: 1 Jan 2025 to 1 Jan 2026 is 366 days, and 2 Jan makes 367 (S5-05). S5-14: 3.00 h and $360.00 split 2 : 1 is 2.00 h, $240.00 and 1.00 h, $120.00. S5-22: 140 + 360 + 80 = 580. S5-03 and S5-37: UTC+14 and UTC-11 are exactly one date apart from 11:00 to 10:00 UTC, so the window 12:00 to 09:00 UTC is safe.

**Titles:** the longest is 79 characters; none has a semicolon.

## B. Findings

| id | Kind | Test | Source sentence | What is wrong | Exact fix |
|---|---|---|---|---|---|
| C-01 | UNRUNNABLE | 40 tests: every test of this part except S5-01, 02, 06, 09, 23, 28 and 31 | S3-R1: "The tab last shown in this browser is selected; Completed the first time, or when the remembered tab cannot be read." S7-R22: "The column choice, sort and tab are remembered in the browser." | Step 2 expects "The … report opens on the Completed tab", but nothing in the preconditions makes that true. After any test that ends on Invoiced (S5-27, S5-37, S5-43, S9-03) the next test fails at step 2 although the app is right. The ten tests that read figures (S5-10, 14, 19, 20, 22, 24, 32, 37, 40, 50) also need the default columns. The same gap exists outside this part: 259 step-2 lines in all 372 tests carry this result. | Add this precondition to each: "Make sure the Completed tab was the last one open in this report in this browser." Add to the ten tests that read figures: "Make sure Column Selection is on its default (Jobs and Billed Labor Rate off, every other column on)." |
| C-02 | UNRUNNABLE | 10006298 (S5-27) | S5-R10: "Technician lists only technicians with work in the selected date range and locations (for the current tab, Hours and Lines), whatever the Labor Rate filter keeps." S3-R3: "Invoiced counts the lines of work orders whose status is Invoiced or Paid, dated by the invoice date." | The steps pick Invoiced, Last month and "Clocked lines only" before the Technician filter. The preconditions only give each technician "a counted work order line finished last month": not invoiced, not clocked. Ana is then not in the list and step 11 cannot be done. | Old: "TP-S5-27 Ana and TP-S5-27 Ben each have a counted work order line finished last month at TP-S5-27 Location-A." New: "TP-S5-27 Ana and TP-S5-27 Ben each clocked 1.00 hour into a work order line at TP-S5-27 Location-A on labor rate TP-S5-27 Rate-A. Both lines are marked Complete and their work orders are invoiced, all last month." Also "some lines below must be finished last month" → "the lines below must be clocked, finished and invoiced last month". |
| C-03 | PARTLY | 10006298 (S5-27) | S5-R21: "Every filter value is part of the page link, so a shared link opens the same view, except as S5-N2, S5-N6 and S5-E2 say." | The title says "every filter" and TP-S5-27 Rate-A is made, but Labor Rate is never narrowed and never checked. S5-50 checks a Labor Rate link only in the same browser. The Location step only keeps the default, so a link that loses a changed Location also passes. | After step 12 add: "Click the Labor Rate chip." → "The Labor Rate panel opens."; "Click "Select all" to untick every labor rate." → "No labor rate is selected."; "Tick TP-S5-27 Rate-A." → "Only TP-S5-27 Rate-A is selected."; "Press Escape to close the panel." → "The panel closes." Replace "In the Location list, leave only TP-S5-27 Location-A selected." (Only TP-S5-27 Location-A is selected.) by "Tick TP-S5-27 Location-B." (Both locations are selected.). Precondition: "Sign in at TP-S5-27 Location-A." in both browsers. Last result, old: "… only TP-S5-27 Ana selected and only TP-S5-27 Location-A selected." New: "… only TP-S5-27 Ana selected, only TP-S5-27 Rate-A selected and both locations selected." |
| C-04 | UNRUNNABLE | 10006281 (S5-10) | S5-R7: ""Clocked lines only" drops every line nobody clocked, so no "Not clocked" line and no Unassigned row for unclocked work appear." | Step 4 expects "No line shows the "Not clocked" tag", but no technician is opened, so no line is on screen and the result is always true. | Move that sentence from step 4 to a new step 5: "Click the chevron on the TP-S5-10 Ana row." → "Only "TP-S5-10 Line 1" is listed. It has no "Not clocked" tag." (new data: C-05). |
| C-05 | PARTLY | 10006281 (S5-10) | S5-R7: ""Clocked lines only" drops every line nobody clocked" | No technician has both a clocked and an unclocked line. An app that drops only whole rows, or keeps an unclocked line of a technician who also clocked, passes. S5-48 and S5-45 use the same kind of data. | Precondition to add: "Have work order 4 for "TP-S5-10 Customer" at this location with one approved line, "TP-S5-10 Line 4": Estimated time 3.00 hours, labor $300.00 and no parts, assigned to TP-S5-10 Ana, nobody clocked it, marked Complete today." Step 2, add: "TP-S5-10 Ana reads Estimated Hrs 4.00 and Labor Earned $400.00." Step 4, old: "TP-S5-10 Ana's row still shows with Estimated Hrs 1.00." New: "TP-S5-10 Ana now reads Estimated Hrs 1.00 and Labor Earned $100.00." |
| C-06 | PARTLY | 10006289 (S5-18) | S5-R13: "Labor rates that share a name (capitals and spaces ignored) are one option." | Only the list is checked. An app that shows one option but filters on one of the two rates loses the other location's lines and passes. | Preconditions to add: "TP-S5-18 Location-A is the active location."; "Have a technician "TP-S5-18 Ana": active staff member at both locations with Time Clock on."; "Have one work order at each location with one approved line on that location's rate (Estimated time 1.00 hours, labor $100.00, no parts), assigned to TP-S5-18 Ana and marked Complete today." New steps after 3: "Click "Select all" to untick every labor rate." → "No labor rate is selected."; "Tick the TP-S5-18 Diesel Rate option." → "Only that option is selected."; "Press Escape to close the panel." → "The panel closes."; "Click the Location chip." → "The Location panel opens."; "Tick TP-S5-18 Location-B." → "Both locations are selected."; "Press Escape to close the panel." → "TP-S5-18 Ana reads Estimated Hrs 2.00 and Labor Earned $200.00: the lines of both rates count." |
| C-07 | GAP | near 10006293 (S5-22) | S5-R17: "Each labor rate alone adds back to the all-rates report, to the cent, except lines covered by S5-E5." S4-R11: "Labor-line fees and discounts that cannot be tied to a line are spread across the work order's lines by labor price." | S5-22 uses three separate work orders without fees, so an app that spreads a work order's fee again over only the lines left by the filter (each rate alone would then carry the whole fee: $340.00 + $140.00 = $480.00 instead of $440.00) passes. | New test N1 below. Data like S4-11 (cannot be made on the screens). If S4-11's two lines can carry two different labor rates, its records can be used. |
| C-08 | GAP | near 10008074 (S5-41), 10008075 (S5-46), 10008087 (D-102) | S5-N6: "A link that names a location the user cannot access opens the report on the default location (S5-R18), with the line "A location in this link is not available to you."" S5-N3: "A user with access to one location does not see the Location chip." S5-R21: "a shared link opens the same view, except as S5-N2, S5-N6 and S5-E2 say." | All three tests use a reader with two locations and a link with nothing else changed. The most common reader, a user with one location and no Location chip, is not tried, and nothing checks that the link's other filters are kept when the location is replaced. | New test N2 below. |
| C-09 | PARTLY | 10006297 (S5-26), 10006296 (S5-25) | S5-R20: "Technician, Labor Rate and Location get a search box when they have more than 8 options" | S5-25 has nine locations and S5-26 has two. Exactly 8 options is never shown, so a search box that starts at 3, 5 or 8 options passes. | New test N7 below (Labor Rate list, no work orders needed). Keep S5-26 as it is. |
| C-10 | PARTLY | 10008076 (S5-42) | S5-R8: "Labor Rate and Location work the same way. When a panel with only some values selected is opened again, the selected values list first." | Only the Technician panel is reopened. Labor Rate and Location are not checked in any test. | Preconditions to add: "Have labor rates "TP-S5-42 Rate-A" and "TP-S5-42 Rate-Z" at this location."; the sign-in line gets "at two locations, TP-S5-42 AA Location and TP-S5-42 ZZ Location, with TP-S5-42 ZZ Location active", and "at this location" becomes "at TP-S5-42 ZZ Location". Steps to add: "Press Escape to close the panel." → "The panel closes."; "Click the Labor Rate chip." → "TP-S5-42 Rate-A is above TP-S5-42 Rate-Z."; "Click "Select all" to untick every labor rate." → "No labor rate is selected."; "Tick TP-S5-42 Rate-Z." → "Only TP-S5-42 Rate-Z is selected."; "Press Escape to close the panel." → "The panel closes."; "Click the Labor Rate chip." → "TP-S5-42 Rate-Z is first in the list, ticked, above "No labor rate" and TP-S5-42 Rate-A."; "Press Escape to close the panel." → "The panel closes."; "Click the Location chip." → "TP-S5-42 ZZ Location, the only ticked one, is above TP-S5-42 AA Location." |
| C-11 | PARTLY | 10006283 (S5-12) | S5-R9: ""Deleted technician" is an option only when it has work in the selected range and locations." | Only the date range half is tested. No test changes the location and looks for "Deleted technician" (searched all 372). | New test N8 below. |
| C-12 | PARTLY | 10006290 (S5-19) | S5-R14: "A deleted labor rate is listed under its old name, and only while a counted line uses it." | Rate-Y shows a deleted rate that was never used. A deleted rate that was used, but not in the picked range, is not checked: an app that lists every deleted rate ever used passes. | After step 3 add: "Press Escape to close the panel." → "The panel closes."; "Click the Date chip." → "The Date panel opens."; "Click "Last year"." → "The report shows last year."; "Click the Labor Rate chip." → "TP-S5-19 Rate-X is not in the list: no line of last year uses it."; "Press Escape to close the panel." → "The panel closes."; "Click the Date chip." → "The Date panel opens."; "Click "This month"." → "The report shows this month."; "Click the Labor Rate chip." → "TP-S5-19 Rate-X is in the list again." Then the old steps 4 and 5. |
| C-13 | GAP | near 10006298 (S5-27), 10006387 (S9-08) | S5-R21: "Every filter value is part of the page link, so a shared link opens the same view"; S5-R2a: "Picking two dates on the calendar in the same panel and clicking "Apply" makes a Custom range" | Links are tried only with ready ranges ("Last month"). The only test with a Custom range in a link (S9-08) breaks it to see it refused. Nothing checks that a Custom range survives a reload or a shared link. | New test N3 below. |
| C-14 | GAP | near 10006286 (S5-15), 10008055 (S5-39), 10006457 (D-30), 10008062 (D-100) | S5-R21: "Every filter value is part of the page link, so a shared link opens the same view"; S5-N5: "Deselecting every technician, every labor rate or every location shows the empty state (S9-R1)." | No test reloads or opens a link while nothing is selected. The tech plan (D15) itself warns that an empty list on the wire would mean "all", so this is where the full report could come back. | New test N4 below. |
| C-15 | GAP | near 10006285 (S5-14), 10006291 (S5-20), 10006281 (S5-10) | S5-R7: ""Clocked lines only" drops every line nobody clocked"; S5-R11: "Deselecting a technician hides that row and removes its figures from Totals."; S5-R15: "The Labor Rate filter keeps or drops whole lines by the line's labor rate: hours, labor and parts go with the line." | Each filter's figures are tested alone. No test narrows Labor Rate, Lines and Technician together and reads a figure (searched all 372: S9-03 narrows them all but only resets them; INV-07 compares hours only). Totals under a Labor Rate or Lines filter is never read either. | New test N5 below. |
| C-16 | PARTLY | 10006300 (S5-29), 10008077 (S5-43), 10008078 (S5-44), 10008079 (S5-45) | S5-R8: "All are selected by default." S5-E1: "When the Technician filter is narrowed, a technician who was not listed … comes in deselected" | All four tests narrow the filter first. Nothing checks the other half: with every technician selected, a technician new to the list must come in selected. An app that always adds new names unticked would silently hide people, and pass. | New test N6 below. |
| C-17 | PARTLY | 10006303 (S5-32) | S5-E5: "Such a line counts while every labor rate is selected and drops out when the Labor Rate filter is narrowed" | Narrowing is tried only by leaving one rate. The tech plan (D13) sends the shorter of the kept and the left-out list, so clearing one rate out of several goes another way: a list of left-out rates that does not name the other location's rate would keep the line. | Add after step 5: "Click the Labor Rate chip." → "The Labor Rate panel opens."; "Click "Select all"." → "Every labor rate is selected."; "Untick Test-SV-13755 D Rate 80." → "Every labor rate but Test-SV-13755 D Rate 80 is selected."; "Press Escape to close the panel." → ""Test-SV-13755 Location C Line" is still out: there is no Test-SV-13755 Rate Tech row from it." (If "Select all" on a partly ticked list unticks first, click it again.) |
| C-18 | PARTLY | 10006302 (S5-31) | S5-E3: "At 1,024px wide or more, when the chips do not all fit beside the tabs, they move to their own line under the tabs, left-aligned with the title, and wrap onto more lines. No chip is hidden behind a scroll arrow." | Checked at 1,600 px here and at 1,440 and 1,536 px in D-40. The boundary the PRD names, 1,024 px, is never set. S10-07 checks the other side ("below 1,024 px"). | Add step 3: "Make the window 1,024 px wide." → "The chips are still on their own lines under the tabs, starting at the left edge of the title, wrapped onto as many lines as needed. All six chips show in full and there is no scroll arrow." Precondition, old: "about 1,600 px wide", keep; no other change. |
| C-19 | UNRUNNABLE | 10008054 (S5-38), 10006295 (S5-24) | S5-R18: "Default: the active location." S5-R3 test 10006274 already says "active staff member at both locations". | S5-38 step 4 unticks Location-A and expects "No location is ticked", true only when Location-A is the active one, which is not said. In both tests Ana is staff "at this location" but must clock in at both locations. | S5-38: add ", with TP-S5-38 Location-A active" to the sign-in line. Both: "active staff member at this location" → "active staff member at both locations". |
| C-20 | WORDING | 10006301 (S5-30) | S5-E2: "A link narrowed before a labor rate existed opens with that labor rate selected." | Work order 3 and steps 12 to 17 put a line on the new rate, but no result looks at it. Either the steps are not needed or the check is missing. The check is worth having: a ticked option whose lines are left out would pass. | Add after the last step: "Press Escape to close the panel." → "The panel closes."; "Click the chevron on the TP-S5-30 Ana row." → ""TP-S5-30 Line 1" and "TP-S5-30 Line 3" are listed. "TP-S5-30 Line 2" is not." |
| C-21 | WRONG (hold reason) | 10008404 (S5-51), 10008405 (S5-52) | Tech plan v11: FR-106 (S5-E1, with "Unassigned and Deleted technician follow the same rule") and FR-106a "Built"; its change list: "The Technician filter change (FR-106, FR-106a) is on the branch." | Marked "Not available on Build to test Yet - Last checked 12/28/2026", while the plan calls the same rule built, and S5-48 and S5-49, the same change, were checked on v26.52.3-bf6f0e9 on 12/27/2026. The only open thing is that these two have not been run yet. | Have Build Verification run both on the QA site. If they can be run, replace the marker by "Last checked against build …" and "AUTOMATION: READY". I did not open the app, so I cannot say what it does today. |
| C-22 | WORDING | 10006279 (S5-08) | S5-N6: "A link that names a location the user cannot access opens the report on the default location" / S5-R21: "The link always names the locations" | User-B's location is not stated. At another location the "not available" line shows as well and the report is about another place. | Old: "Have a second user, TP-S5-8 User-B, with 'Page Access → Reports' but …" New: "Have a second user, TP-S5-8 User-B, at the same location, with 'Page Access → Reports' but …" |
| C-23 | WORDING | 10006272 (S5-01), 10006274 (S5-03), 10006287 (S5-16), 10006289 (S5-18), 10006294 (S5-23), 10006295 (S5-24), 10006296 (S5-25), 10006297 (S5-26), 10006302 (S5-31), 10008052 (S5-37), 10008054 (S5-38) | S5-N1 / S5-R5: Full View decides only whether Hours offers "Tech time". | Low. 'Work orders → View mode → Full View' is asked for, but no step or result of these tests uses Tech time. A precondition that is not needed. | Remove "and 'Work orders → View mode → Full View'" from the sign-in line. |
| C-24 | WORDING | 10006289 (S5-18) | S5-R13: "Labor rates that share a name (capitals and spaces ignored) are one option." | The precondition says "(small letters, two spaces)" but on the page the two spaces are shown as one, so the tester cannot see where they go. | Old: "(small letters, two spaces)". New: "(all in small letters, with two spaces between "diesel" and "rate")". See also C-29. |
| C-25 | WORDING | 17 tests: S5-13, S5-14, S5-19, S5-20, S5-21, S5-22, S5-27, S5-29, S5-32, S5-42, S5-43, S5-44, S5-45, S5-48, S5-49, S5-51, S5-52 | BRIEF: "more than one action in a step". | Low. "In the … list, leave only X selected (clear every other technician)" is many clicks; on a location with 141 labor rates a tester could untick them one by one. S5-22 does it three times. S5-50 and S4-30 already write it as separate steps. | Replace by two steps: "Click "Select all" to untick every technician." → "No technician is selected."; "Tick X." → "Only X is selected." (same for labor rates; one more "Tick" step for each further name). |
| C-26 | PARTLY | 10008163 (S5-49) | S5-E1a: "A link opened with a narrowed Technician filter treats the technicians listed when it opens as that last change, until the user changes the filter." | Low. The last half, "until the user changes the filter", is not checked: after a change in the opened link, the user's new choice has to be the one that is kept. | Add after step 15: "Tick TP-S5-49 Cal." → "TP-S5-49 Ana and TP-S5-49 Cal are selected."; "Press Escape to close the panel." → "The TP-S5-49 Cal row shows."; "Click the Lines chip." → "The Lines panel opens."; "Click "Clocked lines only"." → "The TP-S5-49 Cal row is gone."; "Click "All lines"." → "The TP-S5-49 Cal row shows again: the user left Cal selected." |
| C-27 | QUESTION | 10006273 (S5-02) | S5-R2: "Date offers Today, Yesterday, This week, Last week, … This quarter, Last quarter" | No source says on which day a week starts. The names are listed in S5-02 and D-05, but This week, Last week, This quarter and Last quarter are never clicked in any of the 372 tests, because no figure can be expected. Why it matters: flat-rate pay is by the week; a week starting on the wrong day pays the wrong lines. The design's calendar runs Sunday to Saturday, which is a hint, not a rule. | Ask the PO: "Does a week in the Date filter run Sunday to Saturday, as the design's calendar shows, or Monday to Sunday?" Then add a test with a line on each side of the boundary. The quarters need no answer (January, April, July, October) and can go into the same test. |
| C-28 | QUESTION | 10008074 (S5-41), 10008075 (S5-46) | S5-N6: "… with the line "A location in this link is not available to you."" | Low. No source says when the line goes away (after the reader changes a filter or the location, after a reload). If it stays, a reader who has picked another location still sees a message that is no longer true. | Ask the PO: "Does the line disappear as soon as the reader changes a filter, or stay until the page is opened again?" |
| C-29 | QUESTION | 10006289 (S5-18) | S5-R13: "… are one option." | Low. No source says which spelling the single option shows. The test expects "TP-S5-18 Diesel Rate" and would fail an app that shows "TP-S5-18 diesel rate", which the PRD allows. | Until answered, old: "TP-S5-18 Diesel Rate is listed once. There is no second option for TP-S5-18 diesel rate." New: "The two rates show as one option, under either spelling. There is no second one." The new steps of C-06 then say "Tick that one option." |
| C-30 | QUESTION | 10008054 (S5-38) | S5-R21: "The link always names the locations, also when the Location filter is at its default." S5-N5: "With every location deselected, the Location chip reads "No locations"." | Low. With no location selected there is no location to name, so the two sentences do not say what a reload or a shared link then opens on: "No locations" or the active location. N4 leaves Location out for this reason. | Ask the PO: "When every location is cleared, does the link open on "No locations" or on the reader's active location?" |

C-01, the 40 tests: 10006274 (S5-03), 10006275 (S5-04), 10006276 (S5-05), 10006278 (S5-07), 10006279 (S5-08), 10006281 (S5-10), 10006282 (S5-11), 10006283 (S5-12), 10006284 (S5-13), 10006285 (S5-14), 10006286 (S5-15), 10006287 (S5-16), 10006288 (S5-17), 10006289 (S5-18), 10006290 (S5-19), 10006291 (S5-20), 10006292 (S5-21), 10006293 (S5-22), 10006295 (S5-24), 10006296 (S5-25), 10006297 (S5-26), 10006298 (S5-27), 10006300 (S5-29), 10006301 (S5-30), 10006303 (S5-32), 10008052 (S5-37), 10008054 (S5-38), 10008055 (S5-39), 10008073 (S5-40), 10008074 (S5-41), 10008075 (S5-46), 10008076 (S5-42), 10008077 (S5-43), 10008078 (S5-44), 10008079 (S5-45), 10008162 (S5-48), 10008163 (S5-49), 10008169 (S5-50), 10008404 (S5-51), 10008405 (S5-52).

### New tests in full

The names S5-53 to S5-60 are the next free ones today; check again before use. Every new test ends with the usual marker line.

#### N1 · Each labor rate alone keeps its part of a work order's labor fee

Source: S5-R17, S4-R11 (goes beside S5-22 / 10006293). Title length 64.

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure the Completed tab was the last one open in this report in this browser.
- Make sure Column Selection is on its default (Jobs and Billed Labor Rate off, every other column on).
- The records below cannot be made on the screens (a labor fee on the whole work order), so they are put on the test site for this test, as was done for test 10006254 (S4-11).
- Have technician "TP-S5-53 Ana": active staff member at this location with Time Clock on.
- Labor rates "TP-S5-53 Rate-A" and "TP-S5-53 Rate-B".
- One work order for "TP-S5-53 Customer", invoiced this month, with two lines and no parts: "TP-S5-53 Line A" on TP-S5-53 Rate-A (Estimated time 1.00 hours, labor $300.00) and "TP-S5-53 Line B" on TP-S5-53 Rate-B (Estimated time 1.00 hours, labor $100.00). TP-S5-53 Ana clocked 1.00 hour into each and both are marked Complete. A $40.00 labor fee is on the work order's labor as a whole, not on one line.

**Steps and expected results**

1. Click Reports in the top menu.
   - **Step 1:** The Reports menu opens.
2. Click Technician Production in the Performance group.
   - **Step 2:** The "Technician Production" report opens on the Completed tab.
3. Click the Invoiced tab.
   - **Step 3:** The Invoiced tab shows. TP-S5-53 Ana reads Labor Invoiced $440.00 (300 + 100 + the 40 fee).
4. Click the Labor Rate chip.
   - **Step 4:** The Labor Rate panel opens.
5. Click "Select all" to untick every labor rate.
   - **Step 5:** No labor rate is selected.
6. Tick TP-S5-53 Rate-A.
   - **Step 6:** TP-S5-53 Ana reads Labor Invoiced $330.00 (300 + 3/4 of 40), not $340.00.
7. Tick TP-S5-53 Rate-B.
   - **Step 7:** TP-S5-53 Ana reads Labor Invoiced $440.00.
8. Untick TP-S5-53 Rate-A.
   - **Step 8:** TP-S5-53 Ana reads Labor Invoiced $110.00 (100 + 1/4 of 40), not $140.00.
   - The two rates alone add back to all rates: $330.00 + $110.00 = $440.00.

#### N2 · A link to a closed location opens for a user who has only one location

Source: S5-N6, S5-N3, S5-R21 (goes beside S5-41 / 10008074). Title length 70.

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at two locations, TP-S5-54 Location-A and TP-S5-54 Location-B, with TP-S5-54 Location-B active.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure the Completed tab was the last one open in this report in this browser.
- Have a second user, TP-S5-54 User-B, with 'Page Access → Reports' at TP-S5-54 Location-A only, signed in in a second browser.
- Have technician "TP-S5-54 Ana": active staff member at TP-S5-54 Location-A with Time Clock on.
- Have a customer named "TP-S5-54 Customer".
- Have work order 1 for "TP-S5-54 Customer" at TP-S5-54 Location-A with one approved line, "TP-S5-54 Line 1": Estimated time 1.00 hours, labor $100.00 and no parts. TP-S5-54 Ana clocked into it for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart, no two records of one person overlapping), and it is marked Complete today.
- Have work order 2 for "TP-S5-54 Customer" at TP-S5-54 Location-A with one approved line, "TP-S5-54 Line 2": Estimated time 2.00 hours, labor $200.00 and no parts. It is assigned to TP-S5-54 Ana, nobody clocked into it, and it is marked Complete today.

**Steps and expected results**

1. Click Reports in the top menu.
   - **Step 1:** The Reports menu opens.
2. Click Technician Production in the Performance group.
   - **Step 2:** The "Technician Production" report opens on the Completed tab.
3. Click the Lines chip.
   - **Step 3:** The Lines panel opens.
4. Click "Clocked lines only".
   - **Step 4:** The chip reads "Lines: Clocked lines only".
5. Copy the page link from the address bar.
   - **Step 5:** The link is copied.
6. In the second browser, paste the link.
   - **Step 6:** The link is in the second browser's address bar.
7. Press Enter.
   - **Step 7:** The report opens for TP-S5-54 User-B, with no Location chip.
   - The line "A location in this link is not available to you." shows.
   - The rest of the link is kept: the chip reads "Lines: Clocked lines only".
   - TP-S5-54 Ana reads Estimated Hrs 1.00 and Labor Earned $100.00 (Line 1 only).

#### N3 · A link with a Custom range opens on the same two dates

Source: S5-R21, S5-R2a (goes beside S5-27 / 10006298). Title length 54.

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure the Completed tab was the last one open in this report in this browser.
- Run this test on the 3rd of the month or later.
- Use a second browser, signed in as this same user, to open the link.

**Steps and expected results**

1. Click Reports in the top menu.
   - **Step 1:** The Reports menu opens.
2. Click Technician Production in the Performance group.
   - **Step 2:** The "Technician Production" report opens on the Completed tab.
3. Click the Date chip.
   - **Step 3:** The Date panel opens.
4. Click the 1st of this month in the calendar.
   - **Step 4:** The start date is set.
5. Click the 2nd of this month in the calendar.
   - **Step 5:** The end date is set.
6. Click "Apply".
   - **Step 6:** The Date chip shows the 1st to the 2nd of this month.
7. Copy the page link from the address bar.
   - **Step 7:** The link is copied.
8. Reload the page.
   - **Step 8:** The Date chip still shows the 1st to the 2nd of this month.
9. In the second browser, paste the link.
   - **Step 9:** The link is in the second browser's address bar.
10. Press Enter.
   - **Step 10:** The report opens with the Date chip on the 1st to the 2nd of this month, not on "This month" and not one day off.

#### N4 · A link copied with nothing selected still opens on the empty state

Source: S5-R21, S5-N5 (goes beside S5-15 / 10006286). Title length 66.

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure the Completed tab was the last one open in this report in this browser.
- Have technician "TP-S5-56 Ana": active staff member at this location with Time Clock on.
- Have a customer named "TP-S5-56 Customer".
- Have work order 1 for "TP-S5-56 Customer" at this location with one approved line, "TP-S5-56 Line 1": Estimated time 1.00 hours, labor $100.00 and no parts, assigned to TP-S5-56 Ana and marked Complete today.

**Steps and expected results**

1. Click Reports in the top menu.
   - **Step 1:** The Reports menu opens.
2. Click Technician Production in the Performance group.
   - **Step 2:** The "Technician Production" report opens on the Completed tab.
3. Click the Technician chip.
   - **Step 3:** The Technician panel opens.
4. Click "Clear selection".
   - **Step 4:** No technician is selected.
5. Press Escape to close the panel.
   - **Step 5:** The panel closes.
6. Reload the page.
   - **Step 6:** The table shows "No record matches these filters". The Technician chip reads "Technician: No technicians". There is no TP-S5-56 Ana row.
7. Copy the page link from the address bar.
   - **Step 7:** The link is copied.
8. Open a new browser tab.
   - **Step 8:** The new tab is empty.
9. Paste the copied link into its address bar.
   - **Step 9:** The copied link is in the address bar.
10. Press Enter.
   - **Step 10:** The table shows "No record matches these filters", not every technician.
11. Click "Clear all filters".
   - **Step 11:** TP-S5-56 Ana shows again.
12. Click the Labor Rate chip.
   - **Step 12:** The Labor Rate panel opens.
13. Click "Clear selection".
   - **Step 13:** No labor rate is selected.
14. Press Escape to close the panel.
   - **Step 14:** The panel closes.
15. Reload the page.
   - **Step 15:** The table shows "No record matches these filters". There is no TP-S5-56 Ana row.

#### N5 · Labor Rate, Lines and Technician filters together keep the right figures

Source: S5-R7, S5-R11, S5-R15. Title length 72.

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure the Completed tab was the last one open in this report in this browser.
- Make sure Column Selection is on its default (Jobs and Billed Labor Rate off, every other column on).
- Have technicians "TP-S5-57 Ana", "TP-S5-57 Ben": active staff members at this location with Time Clock on.
- Have a customer named "TP-S5-57 Customer".
- Have a labor rate named "TP-S5-57 Rate-A" at $100.00 per hour at this location, used on no other line.
- Have a labor rate named "TP-S5-57 Rate-B" at $150.00 per hour at this location.
- Have work order 1 for "TP-S5-57 Customer" at this location with one approved line, "TP-S5-57 Line 1", on labor rate TP-S5-57 Rate-A: Estimated time 1.00 hours, labor $100.00 and parts $40.00. TP-S5-57 Ana clocked into it for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart, no two records of one person overlapping), and it is marked Complete today.
- Have work order 2 for "TP-S5-57 Customer" at this location with one approved line, "TP-S5-57 Line 2", on labor rate TP-S5-57 Rate-A: Estimated time 2.00 hours, labor $200.00 and no parts. It is assigned to TP-S5-57 Ana, nobody clocked into it, and it is marked Complete today.
- Have work order 3 for "TP-S5-57 Customer" at this location with one approved line, "TP-S5-57 Line 3", on labor rate TP-S5-57 Rate-B: Estimated time 1.00 hours, labor $150.00 and no parts. TP-S5-57 Ana clocked into it for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart, no two records of one person overlapping), and it is marked Complete today.
- Have work order 4 for "TP-S5-57 Customer" at this location with one approved line, "TP-S5-57 Line 4", on labor rate TP-S5-57 Rate-A: Estimated time 1.00 hours, labor $100.00 and no parts. TP-S5-57 Ben clocked into it for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart, no two records of one person overlapping), and it is marked Complete today.

**Steps and expected results**

1. Click Reports in the top menu.
   - **Step 1:** The Reports menu opens.
2. Click Technician Production in the Performance group.
   - **Step 2:** The "Technician Production" report opens on the Completed tab.
   - TP-S5-57 Ana reads Estimated Hrs 4.00, Clocked Hrs 2.00, Labor Earned $450.00, Parts Earned $40.00 and Subtotal $490.00.
3. Click the Labor Rate chip.
   - **Step 3:** The Labor Rate panel opens.
4. Click "Select all" to untick every labor rate.
   - **Step 4:** No labor rate is selected.
5. Tick TP-S5-57 Rate-A.
   - **Step 5:** Only TP-S5-57 Rate-A is selected.
6. Press Escape to close the panel.
   - **Step 6:** TP-S5-57 Ana reads Estimated Hrs 3.00, Clocked Hrs 1.00, Labor Earned $300.00, Parts Earned $40.00 and Subtotal $340.00.
   - TP-S5-57 Ben reads Estimated Hrs 1.00 and Subtotal $100.00.
   - Totals reads Estimated Hrs 4.00, Clocked Hrs 2.00 and Subtotal $440.00.
7. Click the Lines chip.
   - **Step 7:** The Lines panel opens.
8. Click "Clocked lines only".
   - **Step 8:** The chip reads "Lines: Clocked lines only".
   - TP-S5-57 Ana reads Estimated Hrs 1.00, Clocked Hrs 1.00, Labor Earned $100.00, Parts Earned $40.00 and Subtotal $140.00.
   - Totals reads Estimated Hrs 2.00 and Subtotal $240.00.
9. Press Escape to close the panel.
   - **Step 9:** The panel closes.
10. Click the Technician chip.
   - **Step 10:** The Technician panel opens.
11. Untick TP-S5-57 Ben.
   - **Step 11:** TP-S5-57 Ben is not selected.
12. Press Escape to close the panel.
   - **Step 12:** There is no TP-S5-57 Ben row. TP-S5-57 Ana still reads Subtotal $140.00.
   - Totals reads Estimated Hrs 1.00, Clocked Hrs 1.00, Labor Earned $100.00, Parts Earned $40.00 and Subtotal $140.00.

#### N6 · With every technician selected, one new to the list comes in selected

Source: S5-R8, S5-E1 (the other half of S5-45 / 10008079). Title length 69.

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure the Completed tab was the last one open in this report in this browser.
- Have technicians "TP-S5-58 Ana", "TP-S5-58 Cal": active staff members at this location with Time Clock on.
- Have a customer named "TP-S5-58 Customer".
- Have work order 1 for "TP-S5-58 Customer" at this location with one approved line, "TP-S5-58 Line 1": Estimated time 1.00 hours, labor $100.00 and no parts. TP-S5-58 Ana clocked into it for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart, no two records of one person overlapping), and it is marked Complete today.
- Have work order 2 for "TP-S5-58 Customer" at this location with one approved line, "TP-S5-58 Line 2": Estimated time 1.00 hours, labor $100.00 and no parts. It is assigned to TP-S5-58 Cal, nobody clocked into it, and it is marked Complete today. TP-S5-58 Cal has no other counted line this month.

**Steps and expected results**

1. Click Reports in the top menu.
   - **Step 1:** The Reports menu opens.
2. Click Technician Production in the Performance group.
   - **Step 2:** The "Technician Production" report opens on the Completed tab.
3. Click the Lines chip.
   - **Step 3:** The Lines panel opens.
4. Click "Clocked lines only".
   - **Step 4:** The chip reads "Lines: Clocked lines only".
5. Press Escape to close the panel.
   - **Step 5:** The panel closes.
6. Click the Technician chip.
   - **Step 6:** TP-S5-58 Ana is in the list. TP-S5-58 Cal is not. Every technician in the list is selected.
7. Press Escape to close the panel.
   - **Step 7:** The panel closes.
8. Click the Lines chip.
   - **Step 8:** The Lines panel opens.
9. Click "All lines".
   - **Step 9:** The chip reads "Lines: All lines".
10. Press Escape to close the panel.
   - **Step 10:** The TP-S5-58 Cal row shows.
11. Click the Technician chip.
   - **Step 11:** TP-S5-58 Cal is in the list and selected. Every technician is selected.

#### N7 · A labor rate list gets its search box at nine options, not at eight

Source: S5-R20 (goes beside S5-26 / 10006297). Title length 67.

**Preconditions**

- Have a location made for this test, "TP-S5-59 Location-A", with exactly seven labor rates and no work orders.
- Sign in as a user whose role has 'Page Access → Reports' and 'Settings → Service', at TP-S5-59 Location-A only.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure the Completed tab was the last one open in this report in this browser.
- Have Settings → Labor Rates open in a second browser tab.

**Steps and expected results**

1. Click Reports in the top menu.
   - **Step 1:** The Reports menu opens.
2. Click Technician Production in the Performance group.
   - **Step 2:** The "Technician Production" report opens on the Completed tab.
3. Click the Labor Rate chip.
   - **Step 3:** The list has eight options: "No labor rate" and the seven labor rates. There is no search box.
4. Press Escape to close the panel.
   - **Step 4:** The panel closes.
5. Switch to the second tab.
   - **Step 5:** The Labor Rates page shows.
6. Click "New Labor Rate".
   - **Step 6:** The New Labor Rate dialog opens.
7. Type "TP-S5-59 Rate-8" in Name.
   - **Step 7:** Name reads "TP-S5-59 Rate-8".
8. Type 100.00 in Rate.
   - **Step 8:** Rate reads 100.00.
9. Click "Save & Close".
   - **Step 9:** The dialog closes and TP-S5-59 Rate-8 is listed.
10. Go back to the report tab.
   - **Step 10:** The report shows.
11. Reload the page.
   - **Step 11:** The report loads again.
12. Click the Labor Rate chip.
   - **Step 12:** The list now has nine options, and a search box reading "Search labor rates" is above them.

#### N8 · Deleted technician is offered only for a location that has such work

Source: S5-R9 (the location half of S5-12 / 10006283). Title length 68.

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at two locations, TP-S5-60 Location-A and TP-S5-60 Location-B, with TP-S5-60 Location-A active.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure the Completed tab was the last one open in this report in this browser.
- Use a TP-S5-60 Location-A where no deleted technician has a counted line this month (a location made for this test, if yours has one).
- Have technician "TP-S5-60 Dan": active staff member at TP-S5-60 Location-B with Time Clock on.
- Have a customer named "TP-S5-60 Customer".
- Have work order 1 for "TP-S5-60 Customer" at TP-S5-60 Location-B with one approved line, "TP-S5-60 Line 1": Estimated time 1.00 hours, labor $100.00 and no parts. Only TP-S5-60 Dan is assigned to it, nobody clocks into it, and it is marked Complete today.
- After that work, the staff record of TP-S5-60 Dan was deleted (Settings → Staff, Delete).

**Steps and expected results**

1. Click Reports in the top menu.
   - **Step 1:** The Reports menu opens.
2. Click Technician Production in the Performance group.
   - **Step 2:** The "Technician Production" report opens on the Completed tab.
3. Click the Technician chip.
   - **Step 3:** "Deleted technician" is not in the list.
4. Press Escape to close the panel.
   - **Step 4:** The panel closes.
5. Click the Location chip.
   - **Step 5:** The Location panel opens.
6. Tick TP-S5-60 Location-B.
   - **Step 6:** Both locations are selected.
7. Press Escape to close the panel.
   - **Step 7:** The panel closes.
8. Click the Technician chip.
   - **Step 8:** "Deleted technician" is in the list.

## C. Coverage of Story 5, statement by statement

| Code | Statement | Verdict | Test and step, or finding |
|---|---|---|---|
| S5-R1 | Chips on the same row as the tabs, right end | COVERED | S5-01 step 2 |
| S5-R1 | Order Date, Hours, Lines, Technician, Labor Rate, Location | COVERED | S5-01 step 2 |
| S5-R1 | Look and behave as on every other report | COVERED | D-93, D-95, D-02 step 2, D-32 step 2 |
| S5-R2 | The ten ranges, in order | COVERED | S5-02 step 3 |
| S5-R2 | Default This month | COVERED | S5-02 step 2 |
| S5-R2 | Each range covers its own dates | PARTLY | Today and Yesterday: S5-03, S3-06. Last month, Last year: used in several tests. This week, Last week, This quarter, Last quarter never clicked: C-27 |
| S5-R2a | Two dates and Apply make a Custom range | COVERED | S5-02 steps 4 to 6 |
| S5-R2a | No "Custom" entry | COVERED | S5-02 step 3 |
| S5-R3 | A line is dated in its own location's time zone (Completed) | COVERED | S5-03 steps 9 and 12 |
| S5-R3 | The same for Invoiced | COVERED | S5-37 steps 9, 11, 12 |
| S5-R3 | Ranges take their dates from the signed-in location | COVERED | S5-03 step 19 |
| S5-R4 | At most 366 days | COVERED | S5-04 (366 accepted), S5-05 (367 refused) |
| S5-R5 | Two Hours options, Estimated time default | COVERED | S5-06 |
| S5-R6 | Two Lines options, All lines default | COVERED | S5-09 |
| S5-R7 | Drops every line nobody clocked | PARTLY | S5-10 step 4, whole rows only: C-05 |
| S5-R7 | No "Not clocked" line | PARTLY | S5-10 step 4 cannot be seen: C-04 |
| S5-R7 | No Unassigned row for unclocked work | COVERED | S5-10 step 4 |
| S5-R7 | A line clocked only by another organization's staff stays | NOT BY HAND | Needs another organization's staff clocked into our line (S4-E7); reason accepted |
| S5-R8 | Unassigned, Deleted technician, then A to Z | COVERED | S5-11 step 3 |
| S5-R8 | All selected by default | COVERED | S5-11 step 3, S5-14 step 3 |
| S5-R8 | New names stay selected when nothing is narrowed | PARTLY | C-16 |
| S5-R8 | "Select all" with grey count | COVERED | D-93, D-98 steps 3 to 5, D-10 (Location) |
| S5-R8 | "Clear selection" at the bottom, all three panels | COVERED | D-93, D-10, D-100 |
| S5-R8 | Selected values first on reopening, Technician | COVERED | S5-42 step 6 |
| S5-R8 | The same for Labor Rate and Location | PARTLY | C-10 |
| S5-R8a | "Clear selection" gives the empty state | COVERED | D-100 steps 5, 9, 13 |
| S5-R8a | Until one is selected | COVERED | S5-50 steps 4 to 7 |
| S5-R8a | "Clear all filters" restores four, keeps Date, tab, Hours | COVERED | S9-03 last step |
| S5-R9 | Deleted technician only with work in the range | COVERED | S5-12 steps 3 and 7 |
| S5-R9 | Only with work in the locations | PARTLY | C-11 |
| S5-R10 | Only technicians with work in the range | COVERED | S5-13 step 3, S5-29 step 8 |
| S5-R10 | For the current location, tab, Lines | COVERED | S5-44, S5-43, S5-45 |
| S5-R10 | For Hours | NOT BY HAND | Changing Hours does not change who has work, so there is nothing to see |
| S5-R10 | Whatever Labor Rate keeps | COVERED | S5-13 step 8 |
| S5-R11 | Row hidden, figures out of Totals | COVERED | S5-14 step 5 |
| S5-R11 | Other shares do not change | COVERED | S5-14 step 5 (2.00 and $240.00 stay) |
| S5-R11 | Together with other filters | GAP | C-15 |
| S5-R12 | "No labor rate" first, then A to Z | COVERED | S5-16 |
| S5-R12 | Rates of locations the user can access, no others | COVERED | S5-16 |
| S5-R12 | All selected, "Select all" selects all | COVERED | S5-17, D-94 |
| S5-R13 | Same names are one option | COVERED | S5-18 step 3 (wording: C-24, C-29) |
| S5-R13 | That option filters both rates | PARTLY | C-06 |
| S5-R14 | Deleted rate listed under its old name | COVERED | S5-19 step 3 |
| S5-R14 | Only while a counted line uses it | PARTLY | S5-19 step 3 for a rate never used; used but outside the range: C-12 |
| S5-R14 | A rate with no location, the same | NOT BY HAND | No screen can make one (S5-47 retired by the QA lead, 25 Dec 2026) |
| S5-R14a | "Deleted labor rate" | NOT BY HAND | Deleting on the screen keeps the record and name; reason accepted |
| S5-R15 | Hours, labor and parts go with the line | COVERED | S5-20 step 5, S5-50 |
| S5-R15 | Together with other filters, and in Totals | GAP | C-15 |
| S5-R16 | No counted line, no row | COVERED | S5-21 |
| S5-R17 | Each rate alone adds back, separate work orders | COVERED | S5-22 |
| S5-R17 | The same with a shared fee, to the cent | GAP | C-07 |
| S5-R18 | Only accessible locations | COVERED | S5-23 |
| S5-R18 | "Select all" selects all | COVERED | S5-24 step 4, S5-23 |
| S5-R18 | Default the active location | COVERED | S5-23, D-10 step 3 |
| S5-R19 | Several locations, all covered | COVERED | S5-24 step 5 |
| S5-R20 | More than 8 options: search box and its three texts | COVERED | S5-25 steps 3, 5, 7 |
| S5-R20 | 8 or fewer: none | PARTLY | S5-26 with 2 options; exactly 8: C-09 |
| S5-R21 | Tab, Date (ready range), Hours, Lines, Technician in the link | COVERED | S5-27 last step, S3-08 (needs C-02 to run) |
| S5-R21 | Labor Rate in the link | PARTLY | S5-50 step 13, same browser; S5-27: C-03 |
| S5-R21 | Changed Location in the link | PARTLY | S5-46 only for a link that falls back: C-03 |
| S5-R21 | Custom range in the link | GAP | C-13 |
| S5-R21 | Nothing selected in the link | GAP | C-14, and C-30 for Location |
| S5-R21 | The link names the default location | COVERED | S5-40 |
| S5-N1 | Without Full View only Estimated time | COVERED | S5-07, D-11 |
| S5-N2 | Tech time link opens on Estimated time | COVERED | S5-08 (wording: C-22) |
| S5-N3 | One location, no Location chip | COVERED | S5-28 step 2 |
| S5-N4 | Over 366 days not applied, "Range: N days (max 366)" | COVERED | S5-05 |
| S5-N5 | Every technician, labor rate, location cleared: empty state | COVERED | S5-15, S5-39, S5-38 |
| S5-N5 | Chip reads "No locations" | COVERED | S5-38 step 5 |
| S5-N6 | Opens on the default location with the line | COVERED | S5-41, S5-46, D-102 |
| S5-N6 | For a reader with one location; other filters kept | GAP | C-08 |
| S5-E1 | Newly listed comes in deselected: date, Location, tab, Lines | COVERED | S5-29, S5-44, S5-43, S5-45 |
| S5-E1 | After an Hours change | NOT BY HAND | Hours never changes who is listed |
| S5-E1 | Even if listed earlier | COVERED | S5-45 |
| S5-E1 | Left selected stays selected when listed again | COVERED | S5-48 |
| S5-E1 | Unassigned and Deleted technician, the same | COVERED | S5-51, S5-52 (held: C-21) |
| S5-E1a | The link's list counts as the last change | COVERED | S5-49 step 15 |
| S5-E1a | Until the user changes the filter | PARTLY | C-26 |
| S5-E2 | New rate comes in selected in an older link | COVERED | S5-30 last step (its lines are not checked: C-20) |
| S5-E3 | Own line, left-aligned, wraps, no arrow | COVERED | S5-31 step 2, D-40 |
| S5-E3 | From 1,024 px | PARTLY | C-18 |
| S5-E4 | Never "Deleted labor rate", not an option | COVERED | S5-32 step 3 |
| S5-E5 | Counts with every rate selected | COVERED | S5-32 step 3 |
| S5-E5 | Drops out when narrowed | PARTLY | S5-32 step 5 with one rate left; one rate cleared: C-17 |
| S7-R22 (saved state) | Tab, columns, sort remembered; filters not | COVERED | S7-25, S3-01, S3-09, S3-10 |

85 statements, all 36 codes of Story 5: COVERED 60, PARTLY 14, NOT BY HAND 5, GAP 6.

## D. The 47 tests

C-01 (one missing precondition line) is shown apart, because it is the same line in every one of them.

| Test | Key | Title | Verdict | Also C-01 |
|---|---|---|---|---|
| 10006272 | S5-01 | The filter chips sit in a fixed order to the right of the tabs | C-23 | no |
| 10006273 | S5-02 | Date offers ten ready ranges and a calendar, and starts on This month | C-27 | no |
| 10006274 | S5-03 | Each line counts on the day at its own location, whoever runs the report | C-23 | yes |
| 10006275 | S5-04 | A Custom range of 366 days is applied | OK | yes |
| 10006276 | S5-05 | A Custom range over 366 days is not applied | OK | yes |
| 10006277 | S5-06 | Hours offers Estimated time and Tech time, Estimated time first | OK | no |
| 10006278 | S5-07 | Without Full View, Hours offers only Estimated time | OK | yes |
| 10006279 | S5-08 | A Tech time link opens on Estimated time for a user without Full View | C-22 | yes |
| 10006280 | S5-09 | Lines offers All lines and Clocked lines only, All lines first | OK | no |
| 10006281 | S5-10 | Clocked lines only drops every line nobody clocked | C-04, C-05 | yes |
| 10006282 | S5-11 | The Technician list puts Unassigned and Deleted technician first | OK | yes |
| 10006283 | S5-12 | Deleted technician is offered only when it has work in the range | C-11 | yes |
| 10006284 | S5-13 | The Technician list holds only technicians with work in the range | C-25 | yes |
| 10006285 | S5-14 | Deselecting a technician removes the row and its share of Totals only | C-25 | yes |
| 10006286 | S5-15 | Clearing every technician shows the empty state | OK | yes |
| 10006287 | S5-16 | The Labor Rate list puts No labor rate first, then rates A to Z | C-23 | yes |
| 10006288 | S5-17 | Select all in the Labor Rate panel selects every labor rate | OK | yes |
| 10006289 | S5-18 | Labor rates sharing a name show as one option | C-06, C-23, C-24, C-29 | yes |
| 10006290 | S5-19 | A deleted labor rate keeps its old name while a counted line uses it | C-12, C-25 | yes |
| 10006291 | S5-20 | The Labor Rate filter keeps or drops whole lines | C-25 | yes |
| 10006292 | S5-21 | A technician with no line left under the Labor Rate filter has no row | C-25 | yes |
| 10006293 | S5-22 | Each labor rate alone adds back to the all-rates figures | C-25 | yes |
| 10006294 | S5-23 | Location lists only accessible locations and starts on the active one | C-23 | no |
| 10006295 | S5-24 | Selecting two locations covers both | C-19, C-23 | yes |
| 10006296 | S5-25 | A list with more than 8 options gets a search box | C-09, C-23 | yes |
| 10006297 | S5-26 | A list with 8 options or fewer has no search box | C-09, C-23 | yes |
| 10006298 | S5-27 | A shared link opens with every filter the same | C-02, C-03, C-25 | yes |
| 10006299 | S5-28 | A user with one location sees no Location chip | OK | no |
| 10006300 | S5-29 | A technician who appears after a date change comes in unselected | C-16, C-25 | yes |
| 10006301 | S5-30 | A labor rate made after a link was narrowed comes in selected | C-20 | yes |
| 10006302 | S5-31 | Chips that do not fit move to their own line under the tabs | C-18, C-23 | no |
| 10006303 | S5-32 | Another location's labor rate is never called Deleted labor rate | C-17, C-25 | yes |
| 10008052 | S5-37 | An invoice counts on the day at its own location | C-23 | yes |
| 10008054 | S5-38 | Clearing every location shows the empty state and No locations | C-19, C-23, C-30 | yes |
| 10008055 | S5-39 | Clearing every labor rate shows the empty state | OK | yes |
| 10008073 | S5-40 | A shared link opens on the same location without touching Location | OK | yes |
| 10008074 | S5-41 | A link to a location the reader cannot open says so | C-28 | yes |
| 10008075 | S5-46 | A link to two locations, one not available, opens on the reader's own location | C-28 | yes |
| 10008076 | S5-42 | A reopened filter panel lists the ticked values first | C-10, C-25 | yes |
| 10008077 | S5-43 | A technician who appears after a tab change comes in unselected | C-16, C-25 | yes |
| 10008078 | S5-44 | A technician who appears after a location change comes in unselected | C-16, C-25 | yes |
| 10008079 | S5-45 | A technician who appears after a Lines change comes in unselected | C-16, C-25 | yes |
| 10008162 | S5-48 | A technician left selected is still selected after leaving the list | C-25 | yes |
| 10008163 | S5-49 | After opening a filtered link, a technician new to the list comes in unselected | C-25, C-26 | yes |
| 10008169 | S5-50 | The report loads with only one labor rate selected from a long list | OK | yes |
| 10008404 | S5-51 | Unassigned comes in unselected when it appears in a narrowed Technician filter | C-21, C-25 | yes |
| 10008405 | S5-52 | Deleted technician comes in unselected when it appears in a narrowed filter | C-21, C-25 | yes |
