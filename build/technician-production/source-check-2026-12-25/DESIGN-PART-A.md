# FM - Sales by Technician: Technician Production, design check part A (25 Dec 2026)

Design read: artifact 34d904d4-02c9-4c87-a805-9adcbd92f8a6, version of 14 Dec 2026 21:37 UTC. Compared with the old design (`sources/design-7XW1BTKe`), PRD v29 (wins over the design), the PO answers of 14 Dec 2026 and the PO's correction to question 4 the same evening.

Saved files: `sources/design-7XW1BTKe-2026-12-14b/project/` (board text) and `.../img/` (pictures). Every file of this part was checked by checksum against the artifact.

## 1. The result in short


- **34 tests need new words** (section 2). Nine of them pick custom dates and are best written after question 1 is answered; S11-16 is a warning rather than a proven change. 2 more need a picture dropped (D-95, S9-01), and S5-02 waits on question 1.
- **76 tests** carry an old picture that has a new version (section 6).
- **4 new tests** are proposed, one of them on hold (section 3).
- **2 questions for the PO** (section 4). No test has to be deleted.
- The two real design changes are the filter panels ("Select all", grey count, "Clear selection") and the Date panel (a calendar with ready ranges and Apply).

## 2. Tests that must change

In the tables, " // " separates two results that go on their own lines.

### 2.1 Filter panel wording: the top row is "Select all", with "Clear selection" at the bottom

Source: PRD v29 S5-R8, "the top row reads "Select all" with a grey count of the selected values on the right (for example "13 selected"), and a "Clear selection" link sits at the bottom of the panel; Labor Rate and Location work the same way"; S5-R12, S5-R18; the PO's correction to question 4; pictures `fl_tech.png`, `fl_rate.png`, `fl_loc.png`. The **chips** still read "All technicians" and "All labor rates"; only the row inside the panel changed.


**D-93 (C10006479)** — Design: Filter panels open on All technicians with a grey count

This test says the opposite of the current PRD and design.

| Where | Old text | New text |
|---|---|---|
| Title | Design: Filter panels open on All technicians with a grey count | Design: Filter panels open on Select all with a grey count |
| Step 3 result | The Technician panel opens. Its top row reads "All technicians", with a grey "9 selected" on the right (nine technicians). | The Technician panel opens. Its top row reads "Select all", ticked, with a grey count of the ticked names on the right ("9 selected" when only these nine technicians have work this month). |
| Step 3 result | There is no "Clear selection" link anywhere in the panel. | A "Clear selection" link sits at the bottom of the panel, under the list. |
| Step 5 result | The Labor Rate panel opens. Its top row reads "All labor rates", with a grey count of the selected labor rates on the right. | The Labor Rate panel opens. Its top row reads "Select all", ticked, with a grey count of the selected labor rates on the right. |
| Step 5 result | There is no "Clear selection" link anywhere in the panel. | A "Clear selection" link sits at the bottom of the panel, under the list. |

Picture: `fl_tech.png`, `fl_rate.png`, `g_deleted_filter.png`. The Location panel is covered by D-10 below.

**D-08 (C10006433)** — Design: The Technician panel has a search box and blue checkboxes

The row is not named, and the count and the link are missing.

| Where | Old text | New text |
|---|---|---|
| Step 3 result | Under the select-all control, the nine technicians are listed A to Z, each with a square checkbox with a blue outline and a blue tick; the list scrolls inside the panel. | Under the search box a "Select all" row, ticked, shows a grey count of the ticked names on the right. // Under it, the nine technicians are listed A to Z, each with a square checkbox with a blue outline and a blue tick; the list scrolls inside the panel. // A "Clear selection" link stays at the bottom of the panel, under a thin line. |

Picture: `fl_tech.png`

**D-10 (C10006435)** — Design: The Location panel ticks the current location only

The Select all row, the count and the link are missing.

| Where | Old text | New text |
|---|---|---|
| Step 3 result (add) | (new) | The top row reads "Select all", unticked, with a grey "1 selected" on the right. // A "Clear selection" link sits at the bottom of the panel. |

Picture: `fl_loc.png`

**S5-11 (C10006282)** — The Technician list puts Unassigned and Deleted technician first

A tester will not find this option in the panel.

| Where | Old text | New text |
|---|---|---|
| Step 5 | Click "All technicians". | Click "Select all". |

**S5-17 (C10006288)** — Clicking All labor rates selects every labor rate

A tester will not find this option in the panel.

| Where | Old text | New text |
|---|---|---|
| Title | Clicking All labor rates selects every labor rate | Clicking Select all selects every labor rate |
| Step 5 | Click "All labor rates". | Click "Select all". |

**S5-23 (C10006294)** — Location lists only accessible locations and starts on the active one

A tester will not find this option in the panel.

| Where | Old text | New text |
|---|---|---|
| Step 4 | Click "All locations". | Click "Select all". |

**S5-24 (C10006295)** — Selecting two locations covers both

A tester will not find this option in the panel.

| Where | Old text | New text |
|---|---|---|
| Step 4 | Click "All locations". | Click "Select all". |

**S6-19 (C10006322)** — A line at another location shows its number as plain text

A tester will not find this option in the panel.

| Where | Old text | New text |
|---|---|---|
| Step 4 | Click "All locations". | Click "Select all". |

**S6-26 (C10006329)** — Changing Labor Rate or Location collapses every technician

A tester will not find this option in the panel.

| Where | Old text | New text |
|---|---|---|
| Step 9 | Click "All locations". | Click "Select all". |

**S7-03 (C10006332)** — The Location column shows only when two or more locations are selected

A tester will not find this option in the panel.

| Where | Old text | New text |
|---|---|---|
| Step 4 | Click "All locations". | Click "Select all". |

**S7-13 (C10006342)** — An optional column or the Location column makes the table scroll

A tester will not find this option in the panel.

| Where | Old text | New text |
|---|---|---|
| Step 8 | Click "All locations". | Click "Select all". |

**S8-06 (C10006362)** — Location is in the export only when it covers two or more locations

A tester will not find this option in the panel.

| Where | Old text | New text |
|---|---|---|
| Step 7 | Click "All locations". | Click "Select all". |

**S8-11 (C10006367)** — The Locations line names the covered locations

A tester will not find this option in the panel. Step 8 stays as it is: the file's header line "Locations: All locations" is still what PRD S8-R12 says.

| Where | Old text | New text |
|---|---|---|
| Step 4 | Click "All locations". | Click "Select all". |

**S9-03 (C10006382)** — Clear all filters resets Lines, Technician, Labor Rate and Location only

A tester will not find this option in the panel.

| Where | Old text | New text |
|---|---|---|
| Step 14 | Click "All locations". | Click "Select all". |

**S9-05 (C10006384)** — Switching location in the top bar keeps the tab and every filter

A tester will not find this option in the panel.

| Where | Old text | New text |
|---|---|---|
| Step 7 | Click "All locations". | Click "Select all". |

### 2.2 The Date panel is now a calendar beside a list of ready ranges

Source: `fl_date.png`. Left: "Select a date range", month and year with arrows, a Sun to Sat calendar with today circled. Right: Today, Yesterday, This week, Last week, This month, Last month, This quarter, Last quarter, This year, Last year as plain text. Bottom: "Range: 0 days", "Today", and a blue "Apply" button. There are no radio circles, and **no "Custom" entry can be seen**. PRD S5-R2 still lists "Custom" (section 4, question 1).

"Click "Custom"" therefore cannot be done on the screen as drawn. The new steps below pick the dates in the calendar and click Apply. They stay true to the PRD, because a picked range is what the PRD calls a Custom range. **Write them after question 1 is answered, or now if the QA lead accepts them.** The tests that click a ready range ("Last month", "Last year" and so on) need no change: our own notes on the other reports, which share this panel, record that a ready range applies at once and that Apply is only for picked dates.


**D-06 (C10006431)** — Design: The Date panel is a white list of radio options

The old picture was a white list of radio options. That panel no longer exists.

| Where | Old text | New text |
|---|---|---|
| Title | Design: The Date panel is a white list of radio options | Design: The Date panel has a calendar beside a list of ready ranges |
| Step 3 result | It lists Today, Yesterday, This week, Last week, This month, Last month, This quarter, Last quarter, This year, Last year and Custom, each with a radio circle: the empty ones light grey outlines, This month filled blue. | On the left, under "Select a date range", are the month and the year, each between two small arrows, and a Sunday to Saturday calendar with a thin circle around today. // On the right are the ready ranges as plain grey text, with no radio circles, top to bottom: Today, Yesterday, This week, Last week, This month, Last month, This quarter, Last quarter, This year, Last year. "This month" is blue on a light blue band. // Under a thin line are a grey "Range:" count of days on the left, and "Today" and a blue "Apply" button with white text on the right. |

Picture: `fl_date.png`. Step 3's first result (white panel, rounded corners, soft shadow, left-aligned under the Date chip) is still right. "Custom" is left out here on purpose until question 1 is answered.

**D-29 (C10006456)** — Design: The empty state shows a magnifier and two lines of text

Its steps click "Custom", and one of its pictures no longer shows an empty report.

| Where | Old text | New text |
|---|---|---|
| Step 4 | Click "Custom". | With the arrow beside the month, show next month in the calendar. |
| Step 4 result | The calendar for a custom range shows. | The calendar shows next month. |
| Step 6 result | The column headers stay; there are no rows and no Totals row. // Under the headers, centred: a magnifier in a grey circle, "No record matches these filters" in dark text and "Try changing filters to widen your results." in grey. // There is no "Clear all filters" button. | The end date is set. (Move the three old results to step 7.) |
| Step 7 | (new) | Click Apply. (Result: the three old step 6 results, unchanged.) |

Picture: keep only `g_empty.png`. Drop the old f_open picture: `f_open.png` now shows four rows and a Totals row.

**S2-18 (C10006223)** — With nothing counted there are no rows and no Totals row



| Where | Old text | New text |
|---|---|---|
| Step 4 | Click "Custom". | With the arrow beside the month, show next month in the calendar. |
| Step 4 result | The Custom range fields show. | The calendar shows next month. |
| Step 5 | Pick the first and last days of next month as the range. | Two steps: "Click the first day of next month." (the start date is set) and "Click the last day of next month." (the end date is set). Apply becomes step 7. |

Picture: `g_empty.png`

**S5-04 (C10006275)** — A Custom range of 366 days is applied



| Where | Old text | New text |
|---|---|---|
| Step 4 | Click "Custom". | With the arrows beside the month and the year, show January 2025 in the calendar. |
| Step 4 result | The calendar for a custom range shows. | The calendar shows January 2025. |
| Step 5 | Pick January 1, 2025 as the start date. | Click January 1, 2025. |
| Step 6 | Pick January 1, 2026 as the end date. | With the arrow beside the year, show January 2026 in the calendar. (Result: the calendar shows January 2026.) |
| Step 7 | (new) | Click January 1, 2026. (Result: the panel counts 366 days and shows no "(max 366)" warning.) |
| Step 8 | (new) | Click Apply. (Result: the old step 6 result, unchanged.) |

Picture: `g_empty.png` (it shows a chip naming picked dates)

**S5-05 (C10006276)** — A Custom range over 366 days is not applied



| Where | Old text | New text |
|---|---|---|
| Step 4 | Click "Custom". | With the arrows beside the month and the year, show January 2025 in the calendar. |
| Step 4 result | The calendar for a custom range shows. | The calendar shows January 2025. |
| Step 5 | Pick January 1, 2025 as the start date. | Click January 1, 2025. |
| Step 6 | Pick January 2, 2026 as the end date. | With the arrow beside the year, show January 2026 in the calendar. (Result: the calendar shows January 2026.) |
| Step 7 | (new) | Click January 2, 2026. (Result: The panel shows "Range: 367 days (max 366)".) |
| Step 8 | (new) | Click Apply. (Result: The range is not applied, whether or not the button reacts: the Date chip still reads "This month".) |

**S8-17 (C10006373)** — File names carry the preset or the custom dates



| Where | Old text | New text |
|---|---|---|
| Step 6 | Click "Custom". | (remove; the calendar already shows this month) |
| Step 7 | Pick the first day of this month as the start date. | In the calendar, click the first day of this month. |
| Step 8 | Pick today as the end date. | Click today's date in the calendar. (Result: the end date is set.) |
| After step 8 | (new) | Click Apply. (Result: The range is applied.) Add to the preconditions: "Run this test on the 2nd of the month or later", so the start and end dates differ. |

**S8-20 (C10006376)** — An export with no rows makes no file and warns



| Where | Old text | New text |
|---|---|---|
| Step 4 | Click "Custom". | With the arrow beside the month, show next month in the calendar. |
| Step 4 result | The calendar for a custom range shows. | The calendar shows next month. |
| Step 6 result | The table shows "No record matches these filters". | The end date is set. |
| After step 6 | (new) | Click Apply. (Result: the old step 6 result, unchanged.) |

Picture: `g_empty.png`

**S9-02 (C10006381)** — The empty state has no Clear all filters when only the date differs



| Where | Old text | New text |
|---|---|---|
| Step 4 | Click "Custom". | With the arrow beside the month, show next month in the calendar. |
| Step 4 result | The calendar for a custom range shows. | The calendar shows next month. |
| Step 6 result | The table shows "No record matches these filters". There is no "Clear all filters" button. | The end date is set. |
| After step 6 | (new) | Click Apply. (Result: the old step 6 result, unchanged.) |

Picture: `g_empty.png`

**S9-08 (C10006387)** — A date range over one year sent in a link is refused



| Where | Old text | New text |
|---|---|---|
| Step 4 | Click "Custom". | With the arrows beside the month and the year, show January 2025 in the calendar. |
| Step 4 result | The calendar for a custom range shows. | The calendar shows January 2025. |
| Step 6 | Pick January 1, 2026 as the end date. | Three steps: "With the arrow beside the year, show January 2026 in the calendar.", "Click January 1, 2026." and "Click Apply." (The range is applied.) |

**S11-16 (C10006411)** — A Custom range without both dates shows no card

This is the My Timesheets Date Range panel. My boards do not draw it open, so this is a warning, not a proven change.

| Where | Old text | New text |
|---|---|---|
| Step 4 | Click "Custom". | (remove if My Timesheets has the same panel) |
| Step 5 | Pick only a start date. | "Click one day in the calendar and no second day." If the page only reacts after Apply, a range with one date may never reach the page, and the test then needs another way to get there. Ask with question 1. |

**S5-02 (C10006273), Date offers eleven ranges: no text change yet.** It follows PRD S5-R2 word for word and must keep doing so. It will fail on a screen built like the picture, because "Custom" is not in the list. Hold its "Custom" entry on question 1, and replace its picture with `fl_date.png`.

### 2.3 Changed by PRD v29 (time zone)


**S5-03 (C10006274)** — The date range follows the time zone of the signed-in location

PRD v29 S5-R3 changed: "Each line is dated in the time zone of its work order’s location, so it counts on the same day whoever runs the report and whatever location they are signed into. The Date range’s start and end are read in each location’s own time zone. Presets such as "Today" and "This month" take their dates from the location the user is signed into, and every location reads those same dates on its own clock." The old step 8 result is now wrong: signed in at Location-B, "Today" is one date, and the line belongs to the next date on Location-A's clock. The design does not show this; only the PRD does.

| Where | Old text | New text |
|---|---|---|
| Title | The date range follows the time zone of the signed-in location | A line counts on its own location's day, wherever you are signed in |
| Step 8 result | "TP-S5-3 Line 1" is listed under TP-S5-3 Ana: at TP-S5-3 Location-B it is still the day the line was finished. | There is no TP-S5-3 Ana row. Today's date at TP-S5-3 Location-B is the day before the line was finished on TP-S5-3 Location-A's clock, so the line is not counted. |
| Step 10 result | The report still shows "Today" for both locations, and "TP-S5-3 Line 1" is not listed: at TP-S5-3 Location-A the date has rolled over. | The report still shows "Today" for both locations, and there is no TP-S5-3 Ana row: at TP-S5-3 Location-A the date has rolled over since the line was finished. |
| Step 12 result | On "Yesterday", "TP-S5-3 Line 1" is listed under TP-S5-3 Ana: the dates follow TP-S5-3 Location-A's time zone, where the line was finished yesterday. | The TP-S5-3 Ana row shows. |
| Step 13 | (new) | Click the chevron on the TP-S5-3 Ana row. (Result: "TP-S5-3 Line 1" is listed. Its Date is the day it was finished on TP-S5-3 Location-A's clock.) |

### 2.4 Window width: the test cannot come out as written

Found by measuring the pictures. With six chips the tab row needs about 1,480 px plus a gap, and a 1,700 px window with the sidebar open has about 1,380 px. The chips therefore wrap at 1,700 px. `k_customer_width.png` (1,920 px window) shows all six on the tab row, at its right end. PRD S5-R1 and S5-E3 are unchanged; only our window sizes are wrong. These widths are worked out from pictures, not seen live.


**S5-01 (C10006272)** — The filter chips sit in a fixed order to the right of the tabs

With two locations, the chips drop under the tabs at 1,700 px and the test would fail on a correct screen.

| Where | Old text | New text |
|---|---|---|
| Precondition | Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode. | Use a desktop browser window about 1,920 px wide with the sidebar open, in light mode. |
| Step 2 result | To the right of the Invoiced and Completed tabs, on the same row, the chips read in this order: Date, Hours, Lines, Technician, Labor Rate, Location. | On the same row as the Invoiced and Completed tabs, at its right end, the chips read in this order: Date, Hours, Lines, Technician, Labor Rate, Location. |

Picture: `k_customer_width.png` in place of the old default picture, which shows the chips under the tabs

**S3-01 (C10006225)** — The Invoiced and Completed tabs sit at the left of the filter row

The same problem when the tester's account has more than one location.

| Where | Old text | New text |
|---|---|---|
| Precondition | Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode. | Use a desktop browser window about 1,920 px wide with the sidebar open, in light mode. |

Picture: `k_customer_width.png`

**S5-31 (C10006302)** — Chips that do not fit move to their own line under the tabs

PRD S10-N1: "Below 1024px wide, the filters show as the mobile chip row under the tabs". At 1,000 px the tester gets the mobile row, not the wrap this test checks.

| Where | Old text | New text |
|---|---|---|
| Precondition | Use a desktop browser window about 1,000 px wide with the sidebar open, in light mode. | Use a desktop browser window about 1,600 px wide with the sidebar open, in light mode. |

Picture: `fl_loc.png`

**D-05 (C10006430)** — Design: At 1,600 px the chips move to their own lines under the tabs

With one location there are five chips. By the same measurement they fit beside the tabs at 1,600 px, so "The tabs sit on their own line" could fail on a correct screen.

| Where | Old text | New text |
|---|---|---|
| Precondition | Sign in as a user whose role has 'Page Access → Reports', at the test location. | Sign in as a user whose role has 'Page Access → Reports' and 'Work Orders → View mode → Full View', at two locations, TP-D-5 Location-A and TP-D-5 Location-B. |
| Step 2 result | The chips sit under the tabs, left-aligned with the title, on two lines: Date, Hours, Lines, Technician and Labor Rate on the first, Location on the second (or every chip on one line, if the test account has one location, so no Location chip). | The chips sit under the tabs, left-aligned with the title, on two lines: Date, Hours, Lines, Technician and Labor Rate on the first, Location on the second. |

Picture: `o_default.png`, `t_completed.png`, `fl_loc.png`

### 2.5 Smaller corrections


**D-12 (C10006437)** — Design: Expanded lines show blue links, colored deltas and a bold Subtotal

In the new pictures every chevron is blue, also on closed rows, so "turns blue" cannot be seen.

| Where | Old text | New text |
|---|---|---|
| Step 3 result | TP-D-12 Ana's chevron turns blue and points down. | TP-D-12 Ana's chevron, blue like every other row's, now points down. |

Picture: `td_completed.png` (the second picture is in part B)

**D-33 (C10006460)** — Design: In dark mode the panels and the export menu are dark cards

Seen enlarged: the Hours card has no visible border, and the checkboxes are dark with a blue outline and a blue tick, not white ticks.

| Where | Old text | New text |
|---|---|---|
| Step 3 result | A dark card with white text and a faint border opens; the selected radio is filled blue, the other a grey outline. | A dark card with white text opens; the selected radio is filled blue, the other a grey outline. |
| Step 5 result | A dark card opens; the search box has a light grey outline and the checkboxes are blue with white ticks. | A dark card opens; the search box has a light grey outline, and each checkbox has a blue outline and a blue tick. The top row reads "Select all" with a grey count on the right, and "Clear selection" sits at the bottom. |

Picture: `d_hours.png`, `d_tech.png` (the export menu picture is in part B)

**S5-19 (C10006290)** — A deleted labor rate still on a counted line is listed as Deleted labor rate

A slip of ours, not a design change: the option is called "Deleted labor rate" with nothing before it.

| Where | Old text | New text |
|---|---|---|
| Step 4 | In the Labor Rate list, leave only TP-S5-19 Deleted labor rate selected. | In the Labor Rate list, leave only "Deleted labor rate" selected. |

**S5-22 (C10006293)** — Each labor rate alone adds back to the all-rates figures

The same slip.

| Where | Old text | New text |
|---|---|---|
| Step 6 | In the Labor Rate list, leave only TP-S5-22 No labor rate selected. | In the Labor Rate list, leave only "No labor rate" selected. |

### 2.6 Picture-only changes that need care

- **D-95 (C10006481)**: drop the old f_open picture (`f_open.png` now shows rows). Keep `g_empty.png` and `g_empty_filtered.png`. The words stay right; in the new pictures the Technician chip is white with dark text when nothing is found, which agrees with the PO's answer 6.
- **S9-01 (C10006380)**: drop `g_empty.png`, which shows no "Clear all filters" button although the test expects one. Keep `g_empty_filtered.png`.
- **D-30 (C10006457)**: words stay right. Optional: step 4 "Untick every technician in the list." can become "Click "Select all" to untick everyone.", as the board's caption says ("Every technician cleared with the Select all row").

## 3. New tests proposed

Every new test signs in as a user with 'Page Access → Reports', in a window about 1,700 px wide with the sidebar open, in light mode. Steps 1 and 2 are always "Click Reports in the top menu." and "Click Technician Production in the Performance group."

**NEW-1. With no location selected, the Location chip reads No locations** (PRD S5-N5, S9-R2, S9-R3; `g_no_locations.png`; no test covers it)
- Preconditions: the role also has 'Work Orders → View mode → Full View', at two locations, "TP-NEW-1 Location-A" (signed in) and "TP-NEW-1 Location-B". Have a technician "TP-NEW-1 Ana" and a customer "TP-NEW-1 Customer". Have a work order at Location-A with one approved line, "TP-NEW-1 Line 1" (Estimated time 1.00 hours, labor $100.00, no parts), that TP-NEW-1 Ana clocked into for exactly 1.00 hour today, marked Complete today.
- Step 3, Click the Location chip: the Location panel opens with only TP-NEW-1 Location-A ticked.
- Step 4, Untick TP-NEW-1 Location-A: no location is ticked.
- Step 5, Press Escape to close the panel: the chip reads "Location: No locations"; the table shows "No record matches these filters", "Try changing filters to widen your results." and a "Clear all filters" button.
- Step 6, Click "Clear all filters": the Location chip names TP-NEW-1 Location-A again and the TP-NEW-1 Ana row is back.

**NEW-2. Deselecting every labor rate shows the empty state** (PRD S5-N5; S5-15 covers technicians only)
- Preconditions: as NEW-1 with names "TP-NEW-2 …", at one location, and with a labor rate "TP-NEW-2 Rate-A" on the line.
- Step 3, Click the Labor Rate chip: the panel opens with every labor rate ticked.
- Step 4, Untick every labor rate: no labor rate is ticked.
- Step 5, Press Escape to close the panel: the table shows "No record matches these filters" and "Try changing filters to widen your results.", with a "Clear all filters" button.

**NEW-3. The grey count in the Technician panel follows the ticks** (PRD S5-R8, "a grey count of the selected values")
- Preconditions: technicians "TP-NEW-3 Ana", "TP-NEW-3 Ben" and "TP-NEW-3 Cal", each with one counted line finished this month at this location.
- Step 3, Click the Technician chip: "Select all" is ticked and the grey count equals the number of names in the list. Write the number down.
- Step 4, Untick TP-NEW-3 Ana: the count goes down by one and "Select all" no longer shows a full tick.
- Step 5, Tick TP-NEW-3 Ana: the count is back to the first number and "Select all" is ticked.

**NEW-4. Clear selection works the same in the Technician, Labor Rate and Location panels** (PRD S5-R8; HOLD on question 2)
- Neither the PRD nor the design says what the link does, so no expected result can be written yet. Steps would be: open each panel, click "Clear selection", and read the ticks, the chip and the table.

## 4. Where the design and the PRD or a PO answer disagree

**Question 1: is "Custom" an entry in the Date list?** (S5-02, D-06 and the nine other tests in 2.2 that click "Custom")
- PRD v29 S5-R2: "Date offers Today, Yesterday, This week, Last week, This month, Last month, This quarter, Last quarter, This year, Last year and Custom. Default: This month."
- Design: the picture (`fl_date.png`) shows ten entries and no "Custom"; the board's own caption says "Date presets from Today to Last year, plus Custom". The picture cannot prove the list does not scroll, but its last entry sits right above the bottom line with no sign of more.
- Options: (a) recommended: there is no "Custom" entry; a custom range is made by picking two dates in the calendar and clicking Apply, as on the other reports that share this panel, and the PRD wording is adjusted; (b) a "Custom" entry must be in the list and the design picture is wrong.
- Ask at the same time: does My Timesheets use the same panel, and what should its card show when only one date is picked (PRD S11-N3)?

**Question 2: what does "Clear selection" do?** (NEW-4)
- PRD v29 S5-R8 only says the link "sits at the bottom of the panel". The PO's earlier note called it "the same thing" as the All row. The design does not show the state after a click.
- Options: (a) recommended: it unticks everything, so the empty state of S5-N5 shows; (b) it puts the panel back to its default (all technicians, all labor rates, the active location).

**Not questions, but worth telling the design owner**
- `find-report-open` and the menu picture's board contradict themselves: the caption says "The sample data ends in 2025, so This month is empty here.", and the picture shows four rows and Totals of 39.00 hours and $5,848.08.
- The PO's written answer to question 4 ("the top row reads "All technicians" … there is no "Clear selection" link") is contradicted by the design and PRD v29. The PO's correction the same evening settles it: the tests follow "Select all".

**Checked, and in agreement**
- Icon: a briefcase with a clock, used by no other report (S1-R2, answer 1). S1-04 and D-01 already say this.
- The number column reads Work Order on Completed and Invoice on Invoiced (answer 3).
- Width: the design says about 30 px of scrolling at 1,600 px and none from about 1,640 px; PRD S7-R12 says about 1,640 px; the PO accepted about 40 px at 1,600. No test depends on 30 or 40.
- The menu pictures leave out Internal Work Orders, which S1-R1 allows.
- The Location list is not A to Z (Staging Heavy Duty, QB Location, Staging Lethbridge). The PRD gives no order, and no test claims one.

## 5. Tests that no longer make sense

None needs deleting. D-06 and D-93 describe panels that no longer exist, but each has a clear replacement above.

## 6. Which new picture replaces which old one

All new names are in `sources/design-7XW1BTKe-2026-12-14b/img/`. "Part B" marks a picture on a board that is not mine.

| Test | TMS number | Old pictures (first 8 characters) | Replace with |
|---|---|---|---|
| S1-01 | C10006197 | 358af27a | `f_menu_after.png` |
| S1-02 | C10006198 | 358af27a | `f_menu_after.png` |
| S1-05 | C10006201 | 142de857 | `f_open.png` |
| S1-07 | C10006203 | 143d4476 | `o_info.png` |
| S2-01 | C10006206 | 142de857 | `f_open.png` |
| S2-02 | C10006207 | a67b8b1f | `o_default.png` |
| S2-04 | C10006209 | a67b8b1f, a0032ece | `o_default.png`, a0032ece → part B |
| S2-06 | C10006211 | 26908bf3 | `g_deleted.png` |
| S2-07 | C10006212 | 26908bf3 | `g_deleted.png` |
| S2-09 | C10006214 | a67b8b1f | `o_default.png` |
| S2-13 | C10006218 | a67b8b1f | `o_default.png` |
| S2-18 | C10006223 | 41318396 | `g_empty.png` |
| S3-01 | C10006225 | 628501ef | `k_customer_width.png` |
| S3-02 | C10006226 | 628501ef, fc51defd | `t_completed.png`, `t_invoiced.png` |
| S3-03 | C10006227 | fc51defd | `t_invoiced.png` |
| S3-04 | C10006228 | 628501ef, a24c4b4e | `t_completed.png`, `td_completed.png` |
| S3-05 | C10006229 | a24c4b4e, 82618d9b | `td_completed.png`, `td_invoiced.png` |
| S3-06 | C10006230 | a24c4b4e, 82618d9b | `td_completed.png`, `td_invoiced.png` |
| S3-07 | C10006231 | 628501ef, fc51defd | `t_completed.png`, `t_invoiced.png` |
| S4-05 | C10006248 | 47f3cb2d, 491a739b | `fl_hours.png`, `fl_hours_tech.png` |
| S4-26 | C10006269 | 26908bf3 | `g_deleted.png` |
| S4-27 | C10006270 | 26908bf3 | `g_deleted.png` |
| S5-01 | C10006272 | a67b8b1f | `k_customer_width.png` |
| S5-02 | C10006273 | 7385e7d8 | `fl_date.png` |
| S5-04 | C10006275 | 41318396 | `g_empty.png` |
| S5-06 | C10006277 | 47f3cb2d | `fl_hours.png` |
| S5-07 | C10006278 | e66d4354 | `g_noperm_hours.png` |
| S5-08 | C10006279 | d537b7dd | `g_noperm_link.png` |
| S5-09 | C10006280 | 7cc663ae | `fl_lines.png` |
| S5-10 | C10006281 | 25cd742a | `fl_lines_clocked.png` |
| S5-11 | C10006282 | 9cc5fd99 | `fl_tech.png` |
| S5-15 | C10006286 | 581b4f90 | `g_empty_filtered.png` |
| S5-16 | C10006287 | 669c2cf1 | `fl_rate.png` |
| S5-23 | C10006294 | dc5ec186 | `fl_loc.png` |
| S5-25 | C10006296 | 9cc5fd99, 669c2cf1 | `fl_tech.png`, `fl_rate.png` |
| S5-26 | C10006297 | dc5ec186 | `fl_loc.png` |
| S5-31 | C10006302 | dc5ec186 | `fl_loc.png` |
| S6-08 | C10006311 | fc51defd | `t_invoiced.png` |
| S7-12 | C10006341 | a67b8b1f | `o_default.png` |
| S7-15 | C10006344 | a67b8b1f | `o_default.png` |
| S8-07 | C10006363 | 673280de, 73489091 | `g_deleted_lines.png`, `g_deleted_filter.png` |
| S8-20 | C10006376 | 41318396 | `g_empty.png` |
| S9-01 | C10006380 | 41318396, 581b4f90 | `g_empty_filtered.png` only |
| S9-02 | C10006381 | 41318396 | `g_empty.png` |
| S10-01 | C10006389 | a67b8b1f | `o_default.png` |
| S10-02 | C10006390 | a67b8b1f | `o_default.png` |
| S10-03 | C10006391 | a67b8b1f | `o_default.png` |
| S10-04 | C10006392 | 00df6445, 1035103b, 033536e4 | `d_overview.png`, 1035103b → part B, 033536e4 → part B |
| S10-05 | C10006393 | 00df6445, 1035103b | `d_overview.png`, 1035103b → part B |
| D-01 | C10006426 | 29a39480, 358af27a, 142de857 | keep (old production picture, unchanged), `f_menu_after.png`, `f_open.png` |
| D-02 | C10006427 | a67b8b1f, 628501ef | `o_default.png`, `t_completed.png` |
| D-03 | C10006428 | 143d4476 | `o_info.png` |
| D-04 | C10006429 | 628501ef, fc51defd | `t_completed.png`, `t_invoiced.png` |
| D-05 | C10006430 | a67b8b1f, 628501ef, dc5ec186 | `o_default.png`, `t_completed.png`, `fl_loc.png` |
| D-06 | C10006431 | 7385e7d8 | `fl_date.png` |
| D-07 | C10006432 | 47f3cb2d, 7cc663ae | `fl_hours.png`, `fl_lines.png` |
| D-08 | C10006433 | 9cc5fd99 | `fl_tech.png` |
| D-09 | C10006434 | 669c2cf1 | `fl_rate.png` |
| D-10 | C10006435 | dc5ec186 | `fl_loc.png` |
| D-11 | C10006436 | e66d4354 | `g_noperm_hours.png` |
| D-12 | C10006437 | a24c4b4e, 4c7381a3 | `td_completed.png`, 4c7381a3 → part B |
| D-49 | C10006455 | 25cd742a, fe90cd54 | `fl_lines_clocked.png`, fe90cd54 → part B |
| D-29 | C10006456 | 142de857, 41318396 | `g_empty.png` only (drop f_open) |
| D-30 | C10006457 | 581b4f90 | `g_empty_filtered.png` |
| D-31 | C10006458 | 26908bf3, 673280de, 73489091 | `g_deleted.png`, `g_deleted_lines.png`, `g_deleted_filter.png` |
| D-32 | C10006459 | 00df6445 | `d_overview.png` |
| D-33 | C10006460 | 898c3702, 8c939e83, 033536e4 | `d_hours.png`, `d_tech.png`, 033536e4 → part B |
| D-40 | C10006467 | a67b8b1f, 92c944f9 | `o_default.png`, 92c944f9 → part B |
| D-42 | C10006469 | 9cc5fd99, 669c2cf1 | `fl_tech.png`, `fl_rate.png` |
| D-44 | C10006471 | a67b8b1f, 4c7381a3 | `o_default.png`, 4c7381a3 → part B |
| D-45 | C10006472 | a67b8b1f, a0032ece | `o_default.png`, a0032ece → part B |
| D-46 | C10006473 | a67b8b1f, 049e1d2c, 6493ec6b | `o_default.png`, 049e1d2c → part B, 6493ec6b → part B |
| D-47 | C10006474 | a67b8b1f, 491a739b, 25cd742a | `o_default.png`, `fl_hours_tech.png`, `fl_lines_clocked.png` |
| D-93 | C10006479 | 9cc5fd99, 669c2cf1, 73489091 | `fl_tech.png`, `fl_rate.png`, `g_deleted_filter.png` |
| D-94 | C10006480 | 669c2cf1 | `fl_rate.png` |
| D-95 | C10006481 | 142de857, 41318396, 581b4f90 | `g_empty.png`, `g_empty_filtered.png` (drop f_open) |

`fl_hours_tech.png`, `g_noperm_link.png` (the same file as `o_default.png`) and every other new picture have a home above except `g_no_locations.png`, which goes to NEW-1.

## 7. Coverage

"Changed" means the board leads to a change in section 2; "Same" means only the pictures are replaced.

| Board | Pictures read | Tests that cover it | Verdict |
|---|---|---|---|
| Main | f_menu_after.png; listed but not re-read: the old "Before" production picture /_blob/29a3948064e80755abf0c579128ee336 | S1-01, S1-02, S1-04, D-01 | Same. Icon caption now matches our words |
| find-report-open | f_open.png | S1-05, S2-01, D-01 | Same words; no longer an empty report, so out of D-29 and D-95 |
| overview-default | o_default.png | S2-02, S2-04, S2-09, S2-13, S5-01, S7-12, S7-15, S10-01 to S10-03, D-02, D-05, D-40, D-44 to D-47 | Changed: S5-01, D-05 (window width) |
| overview-info | o_info.png | S1-07, D-03 | Same |
| tabs-money | t_completed.png, t_invoiced.png | S3-01 to S3-04, S3-07, S6-08, D-02, D-04, D-05 | Changed: S3-01 (window width) |
| tabs-dates | td_completed.png, td_invoiced.png | S3-04 to S3-06, D-12 | Changed: D-12 (chevron) |
| filters-date | fl_date.png | S5-02, S5-04, S5-05, D-06, D-29, and every test that picks a date | Changed: new panel; question 1 |
| filters-hours | fl_hours.png, fl_hours_tech.png | S4-05, S5-06, S5-08, D-07, D-47 | Same |
| filters-lines | fl_lines.png, fl_lines_clocked.png | S5-09, S5-10, D-07, D-47, D-49 | Same |
| filters-technician | fl_tech.png | S5-11, S5-25, D-08, D-42, D-93 | Changed: Select all, Clear selection; NEW-3; question 2 |
| filters-labor-rate | fl_rate.png | S5-16, S5-17, S5-25, D-09, D-42, D-93, D-94 | Changed: S5-17, D-93; NEW-2 |
| filters-location | fl_loc.png | S5-23, S5-24, S5-26, S5-31, D-05, D-10 | Changed: Select all; S5-31 (window width) |
| edge-empty | g_empty.png, g_empty_filtered.png, g_no_locations.png | S2-18, S5-15, S8-20, S9-01, S9-02, D-29, D-30, D-95 | Changed; g_no_locations was not covered: NEW-1 |
| edge-permission | g_noperm_hours.png, g_noperm_link.png | S5-07, S5-08, D-11 | Same |
| edge-deleted | g_deleted.png, g_deleted_lines.png, g_deleted_filter.png | S2-06, S2-07, S4-26, S4-27, S5-11, S8-07, D-31, D-93 | Same, except the panel wording in S5-11 and D-93 |
| dark-overview | d_overview.png | S10-04, S10-05, D-32 | Same |
| dark-filters | d_hours.png, d_tech.png | D-33 | Changed: border, tick colour, Select all |

## 8. What each new picture shows

Shared by every page picture (1600 × 900): left menu with LABOR (Timesheet Activities), PERFORMANCE (Sales, Technician Efficiency, Technician Production in blue with a briefcase-and-clock icon, Technician Utilization, Advisor Analysis, Shop Efficiency, Work In Progress, Sales By Customer, Sales By Representative), PARTS (Sales By Tier "New", Sales By Category "New", Parts Velocity, Inventory Value), FINANCE, ACCOUNTS RECEIVABLE and ACCOUNTS PAYABLE. Title with a grey info icon; three dots and Column Selection at the right. Tabs Invoiced and Completed; the active one is blue with a blue underline. Chips are light blue with blue text and a down arrow: Date, Hours, Lines, Technician, Labor Rate on one line, Location on the next. Headers: blue double chevron, Technician ▲, Date, Work Order or Invoice, Customer, WO Line, Estimated Hrs, Clocked Hrs, Labor Delta, ELR, Labor Earned or Invoiced, Parts Earned or Invoiced (cut by the pinned Subtotal), Subtotal in bold. Blue chevrons and bold names on every technician row. A bold Totals row stays at the bottom.

- `f_menu_after.png`, `f_open.png`: Date "This month"; Unassigned 6.00 hours, $899.70; Automation Tech 3.00, $449.85; Benjamin Kelly 13.50, $2,024.34; Megan Henderson 16.50, $2,474.19; Totals 39.00, ELR a long dash, $5,848.08.
- `o_default.png`, `t_completed.png`, `g_noperm_link.png`: Date "Last year"; Totals 20002.57, 20307.80, -305.23 in red, $146.66/hr, $2,978,245.92, $5,386,019.78.
- `t_invoiced.png`: header Invoice, Labor Invoiced; Totals 19615.78, 19901.90, -286.12, $146.79/hr, $2,921,433.78, $5,278,786.23.
- `o_info.png`: info icon blue; dark grey box, white text, no arrow, over the tabs and first chips, with the full text of PRD S1-R5.
- `td_completed.png`, `td_invoiced.png`: Shannon Schmitt open; line dated Oct 08 2025 on Completed and Oct 09 2025 on Invoiced; S2-10485 and the customer in blue; 0.50, 0.40, +0.10 in green, $187.45/hr, $74.98, $192.52 in bold.
- `fl_date.png`: see 2.2. The range shown is "Last year", with "Range: 0 days".
- `fl_hours.png`: two radios, Estimated time (blue) and Tech time. `fl_hours_tech.png`: header "Tech Hrs", chip "Hours: Tech time", Totals 19115.24 and -1192.56, money unchanged.
- `fl_lines.png`: All lines (blue), Clocked lines only. `fl_lines_clocked.png`: chip "Lines: Clocked lines only", no Unassigned row, Totals 19774.24, -533.56, $5,056,129.67.
- `fl_tech.png`: "Search technicians"; "Select all" ticked with grey "22 selected"; Unassigned, then A to Z; "Clear selection".
- `fl_rate.png`: "Search labor rates"; "Select all" with "127 selected"; No labor rate, then names starting "(2024)", "(2025)", "(L)", then "***DO NOT USE***" and "**DO NOT USE**"; "Clear selection".
- `fl_loc.png`: no search box; "Select all" unticked with "1 selected"; Staging Heavy Duty - 9919 ticked, QB Location and Staging Lethbridge - 4310 unticked; "Clear selection".
- `g_empty.png`: "Date: Jan 1 – 31, 2015"; the Technician chip is white with dark text; magnifier in a grey circle and the two lines of text; no button, no Totals. `g_empty_filtered.png`: "Technician: No technicians" in white and an outlined "Clear all filters" button. `g_no_locations.png`: the same with "Location: No locations" in white.
- `g_noperm_hours.png`: only Estimated time.
- `g_deleted.png`: "Deleted technician" second, bold, no special look. `g_deleted_lines.png`: its lines, newest first. `g_deleted_filter.png`: Unassigned, Deleted technician, then A to Z.
- `d_overview.png`, `d_hours.png`, `d_tech.png`: dark navy page; dark blue chips with white text; dark cards; blue-outlined checkboxes with blue ticks; green and red Labor Delta.

## 9. What I could not read or prove

- All 17 boards and all 27 pictures were read. The design is pictures, not a working page, so nothing could be clicked: what Apply, "Today", "Clear selection" or a part-ticked "Select all" does is not shown.
- The old "Before" production picture was listed, not read again.
- `canvas.json` changed as well (same size, different checksum). It was not on my list and was not read.
- Setup lines of the design tests from D-31 on were read for windows and roles, not line by line. S4, S6, S7, S8, S11 and INV tests were searched for the changed words, not read in full for this check.
- The "a ready range applies at once" point in 2.2 comes from our notes on other reports, not from this design.
- The picture folder also holds 21 boards and 28 pictures of part B (some may have been saved by the part B worker).
