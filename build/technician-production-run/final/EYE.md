# Lines a person judges from the picture

195 lines in 77 tests: 10006200 10006222 10006302 10006307 10006319 10006340 10006375 10006378 10006379 10006389 10006390 10006392 10006395 10006396 10006407 10006426 10006427 10006428 10006429 10006430 10006431 10006432 10006433 10006435 10006436 10006437 10006438 10006439 10006441 10006442 10006443 10006444 10006445 10006446 10006447 10006448 10006449 10006450 10006451 10006453 10006455 10006456 10006457 10006458 10006459 10006460 10006461 10006462 10006463 10006464 10006465 10006466 10006467 10006468 10006469 10006470 10006473 10006474 10006479 10006481 10006483 10008059 10008060 10008062 10008063 10008087 10008088 10008089 10008090 10008161 10008586 10008599 10008610 10008612 10008625 10008651 10008848

84 tests have a script that has never run on the site; the poster holds them until their pictures were looked at once and the id is in final/cleared.json: 10006206 10006211 10006212 10006229 10006238 10006254 10006270 10006282 10006283 10006289 10006298 10006309 10006345 10006363 10006378 10006379 10006399 10006412 10006415 10006458 10008057 10008065 10008076 10008096 10008146 10008147 10008148 10008396 10008405 10008579 10008580 10008581 10008582 10008583 10008584 10008585 10008586 10008587 10008588 10008589 10008590 10008591 10008594 10008595 10008596 10008597 10008598 10008599 10008600 10008601 10008602 10008603 10008604 10008605 10008606 10008607 10008608 10008609 10008610 10008611 10008612 10008613 10008614 10008615 10008616 10008617 10008618 10008619 10008620 10008621 10008622 10008623 10008624 10008625 10008626 10008627 10008628 10008629 10008647 10008648 10008649 10008650 10008651 10008848

## 10006200 Technician Production has its own briefcase-with-clock icon (Story 1)
- Step 1: The icon beside Technician Production is a briefcase with a small clock.
- Step 1: No other report in the menu uses that icon.

## 10006222 A year of work at one location loads within 5 seconds (Story 2)
- Step 4: Within 5 seconds the table shows last year's technician rows and Totals row.

## 10006302 Chips that do not fit move to their own line under the tabs (Story 5)
- Step 2: The chips sit on their own line under the tabs, starting at the left edge of the title, and wrap onto a further line if needed.
- Step 2: No chip is hidden and there is no scroll arrow.
- Step 3: The chips are still under the tabs, starting at the left edge of the title, wrapped onto as many lines as needed.
- Step 3: All six chips show in full and there is no scroll arrow.

## 10006307 The next technician's row pushes the pinned row off (Story 6)
- Step 4: When the TP-S6-4fa Ben row reaches the column headers it pushes the pinned TP-S6-4fa Ana row up and off, and takes its place.

## 10006319 Long technician, customer, line and location names end in an ellipsis (Story 6)
- Step 6: The technician name, the customer name, the WO Line and the location each stay on one line and end in an ellipsis. No row grows taller.

## 10006340 Expanding, sorting and filtering never shift a column (Story 7)
- Step 4: TP-S7-11fa Ana's lines show; every column edge is where it was in the screenshot, even with the long customer name.
- Step 5: The table sorts by Subtotal; no column edge moves.
- Step 9: Only TP-S7-11fa Ben shows; every column edge is still where it was in the screenshot.

## 10006375 A running export shows a spinner and cannot be clicked again (Story 8)
- Step 7: Nothing happens: only one file downloads.

## 10006378 A CSV over 50,000 rows is refused (Run at the end - discuss with Bilal first)
- Step 8: The report shows January 13 to December 28, 2026.
- Step 10: Two locations are ticked: this one and Test-SV-13755 Location C.

## 10006379 The Expanded CSV starts with Unassigned, then Deleted technician (Story 8)
- Step 10: The other technicians follow A to Z, with TP-S8-23fak Ana's row and "TP-S8-23fak Line 1" among them.

## 10006389 The page uses the same layout as Sales By Customer (Story 10)
- Step 3: Toolbar, column headers, rows and Totals sit on the same light grey page background as Sales By Customer, with a thin line under the column headers.
- Step 3: No white card frames the table.

## 10006390 Margins and table corners match Sales By Customer (Story 10)
- Step 3: The title sits the same distance from the top, and the table the same distance from the left and right edges, as on Sales By Customer (30 px each side, 20 px above the title).
- Step 3: The table has square corners.

## 10006392 In dark mode every part of the page takes the dark background (Story 10)
- Step 3: The page, toolbar, column headers and rows all take the app's dark background, with no light patch.
- Step 3: The pinned Subtotal column takes the same background as its row.

## 10006395 Below 1,024 px the filters become the mobile chip row (Story 10)
- Step 4: The filter chips sit in one row under the tabs; they do not wrap onto a second line.
- Step 4: The title, the tabs and the table stay as on a desktop.
- Step 5: The chips that did not fit come into view, up to the last one.

## 10006396 A summary card with three sections sits above the table (Story 11)
- Step 2: Each section has a bold heading over rows with the label on the left and the figure on the right.

## 10006407 On a phone the card sections stack with dividers (Story 11)
- Step 2: The three sections stack top to bottom with a divider line between them.

## 10006426 Design: Technician Production sits third in Performance, highlighted when open (Design — how it looks)
- Step 1: Under Performance, Technician Production is third, right after Technician Efficiency, with its own icon (the briefcase with a clock) that no other report in the menu uses.
- Step 2: In the left menu, the Technician Production item and its icon turn blue, as in the attached picture.

## 10006427 Design: The report page looks as in the design on first opening (Design — how it looks)
- Step 2: The title "Technician Production" has a grey info icon beside it; the Invoiced and Completed tabs and the filter chips sit under it, in the same look as the filter chips on every other report (no colour of this report's own).
- Step 2: The chips read "Date: This month", "Hours: Estimated time", "Lines: All lines", "Technician: All technicians" and "Labor Rate: All labor rates" (and the Location chip names the current location, if the account has more than one).
- Step 2: The headers, left to right: the expand-all double chevron, Technician with a small dark ▲, Date, Work Order, Customer, WO Line, Estimated Hrs, Clocked Hrs, Labor Delta, ELR, Labor Earned, Parts Earned, Subtotal. No header wraps onto a second line.
- Step 2: Collapsed rows show a › chevron before the bold name; Subtotal is bold on every row.
- Step 2: TP-D-2fa Ana: Labor Delta +0.50 in green, ELR $133.33/hr, Subtotal $250.00. TP-D-2fa Ben: Labor Delta -0.50 in red, ELR $66.67/hr, Subtotal $100.00.

## 10006428 Design: The info icon turns blue and shows a dark tooltip (Design — how it looks)
- Step 3: The icon turns blue.
- Step 3: A dark grey box with slightly rounded corners and white text shows "Hours and sales per technician. Shared lines split by clocked time. Lines nobody clocked go to the assigned technician. Credits not included."
- Step 3: The box has no arrow and sits over the tabs and the first chips, as in the attached picture.

## 10006429 Design: The active tab is blue with a blue underline (Design — how it looks)
- Step 3: The Invoiced tab is active: its label is blue with a 2 px blue underline as wide as the label; Completed is in the normal text colour with no underline.
- Step 3: Neither label is in capitals.
- Step 3: The money headers read "Labor Invoiced" and "Parts Invoiced"; Subtotal keeps its header.

## 10006430 Design: At 1,600 px the chips move to their own lines under the tabs (Design — how it looks)
- Step 2: The tabs sit on their own line under the title.
- Step 2: The chips sit under the tabs, left-aligned with the title, on two lines: Date, Hours, Lines, Technician and Labor Rate on the first, Location on the second.
- Step 2: No chip is hidden behind a scroll arrow and no chip overlaps another, as in the attached pictures.

## 10006431 Design: The Date panel has a calendar beside a list of ready ranges (Design — how it looks)
- Step 3: A white panel with rounded corners and a soft shadow opens, left-aligned under the Date chip, over the table.
- Step 3: On the left, under "Select a date range", are the month and the year, each between two small arrows, and a Sunday to Saturday calendar with a thin circle around today.
- Step 3: On the right are the ready ranges as plain grey text, with no radio circles, top to bottom: Today, Yesterday, This week, Last week, This month, Last month, This quarter, Last quarter, This year, Last year. "This month" is blue on a light blue band.
- Step 3: Under a thin line are a grey "Range:" count of days on the left, and "Today" and a blue "Apply" button with white text on the right.

## 10006432 Design: The Hours and Lines panels show two radio options each (Design — how it looks)
- Step 3: A small white panel with rounded corners and a shadow opens under the Hours chip: "Estimated time" with its radio filled blue (white centre dot), "Tech time" with an empty radio.
- Step 5: The same small white panel opens under the Lines chip: "All lines" filled blue, "Clocked lines only" empty.

## 10006433 Design: The Technician panel has a search box and blue checkboxes (Design — how it looks)
- Step 3: A white panel with rounded corners and a shadow opens over the table, with a "Search technicians" box at the top.
- Step 3: Under the search box a "Select all" row, ticked, shows a grey count of the ticked names on the right.
- Step 3: A "Clear selection" link stays at the bottom of the panel, under a thin line.

## 10006435 Design: The Location panel ticks the current location only (Design — how it looks)
- Step 3: The Location chip shows TP Location-A, shortened with three dots if it does not fit.
- Step 3: A white panel opens: TP Location-A has a blue-outlined box with a blue tick; TP Location-B has an empty light grey box.
- Step 3: The top row reads "Select all", unticked, with a grey "1 selected" on the right.
- Step 3: A "Clear selection" link sits at the bottom of the panel.

## 10006436 Design: Without Full View the Hours panel shows one option (Design — how it looks)
- Step 3: A small white card opens under the Hours chip with one option, "Estimated time", its radio filled blue.
- Step 3: "Tech time" is not offered.

## 10006437 Design: Expanded lines show blue links, colored deltas and a bold Subtotal (Design — how it looks)
- Step 3: TP-D-12fa Ana's chevron points down; it is blue, like the chevron on every other row.
- Step 3: No line row has a chevron, and each shows its date in the Date column. The Technician cell is blank on "TP-D-12fa Line 1 Replace both hoses at the upper radiator pipe" and "TP-D-12fa Line 2", and reads "Not clocked" on "TP-D-12fa Line 3".
- Step 3: Work order numbers and the customer name are blue; the long customer name and long WO Line are cut with three dots.
- Step 3: Line values are not bold, except Subtotal, which is bold on every row.

## 10006438 Design: The Not clocked tag is small grey text with no pill (Design — how it looks)
- Step 3: On the "TP-D-13fa Line 3" row, the Technician cell reads "Not clocked" in small grey text, with no pill and no fill.

## 10006439 Design: Pointing at a cut-off cell shows its full text in a dark box (Design — how it looks)
- Step 4: The row gets a light grey highlight across its full width.
- Step 4: A dark grey box with white text shows the full WO Line under the cell, over the next row, as in the attached pictures.

## 10006441 Design: The pinned technician row covers the lines scrolled under it (Design — how it looks)
- Step 4: The TP-D-16fa Ana row stays fixed under the column headers on a solid background, with its chevron pointing down; the lines scrolling under it do not show through, as in the attached pictures.

## 10006442 Design: Expand all shows every technician's lines, Unassigned first (Design — how it looks)
- Step 3: The header icon turns into a double chevron pointing up.

## 10006443 Design: Column Selection shows on and off toggles (Design — how it looks)
- Step 3: A white panel with a shadow opens, right-aligned under the Column Selection icon, over the right-hand columns.
- Step 3: Jobs and Billed Labor Rate are off: white knob on the left, light grey track. Every other column is on: blue knob on the right, light blue track.
- Step 3: Technician and Location are not in the list.
- Step 3: The list reads, top to bottom: Date, Work Order, Customer, WO Line, Jobs, Estimated Hrs, Clocked Hrs, Labor Delta, ELR, Billed Labor Rate, Labor Earned, Parts Earned, Subtotal (scroll the list to see the last ones).

## 10006444 Design: Turning on Jobs and Billed Labor Rate keeps Subtotal at the right (Design — how it looks)
- Step 3: The Column Selection panel opens.
- Step 4: The Jobs column shows whole numbers, right-aligned.
- Step 5: The Billed Labor Rate column shows; it is blank on every technician row.
- Step 6: The table is now wider than the window and scrolls sideways.
- Step 6: Subtotal stays at the right edge, bold, with the column before it passing under it.

## 10006445 Design: Scrolled sideways, only Subtotal stays in view (Design — how it looks)
- Step 3: The other columns pass under Subtotal, which stays pinned at the right edge, bold in the header, every row and Totals.
- Step 3: The Technician column and the Totals label scroll away with the other columns, as in the attached picture.

## 10006446 Design: A Location column appears when both locations are selected (Design — how it looks)
- Step 6: Each line shows its location, cut with three dots if long.
- Step 6: The TP Location-A work order number is blue; the TP Location-B number is plain text in the normal colour.
- Step 6: The customer name is blue on both lines.

## 10006447 Design: The sort arrow shows on the header the table is sorted by (Design — how it looks)
- Step 3: A small dark ▼ shows beside Subtotal; Technician has no arrow.
- Step 3: Unassigned stays first; TP-D-22fa Ana ($250.00) comes before TP-D-22fa Ben ($100.00).
- Step 4: A small dark ▲ shows beside Subtotal.
- Step 4: Unassigned stays first; TP-D-22fa Ben comes before TP-D-22fa Ana.

## 10006448 Design: At 1,920 px Customer widens and no line hides behind Totals (Design — how it looks)
- Step 3: The header icon is a double chevron pointing up.
- Step 3: The Customer column is about 190 px wide, so more of the long customer name shows before it is cut; the WO Line column takes the rest.
- Step 3: The last line ends above the Totals row; no row is half hidden behind it.

## 10006449 Design: The three-dot menu lists four downloads with no icons (Design — how it looks)
- Step 3: A menu drops from the three dots, right-aligned under them, over the chips and headers.
- Step 3: It lists, in plain dark text with no icons and no dividers: "Download Summary (PDF)", "Download Expanded View (PDF)", "Download Summary (CSV)", "Download Expanded View (CSV)".

## 10006450 Design: The Summary PDF reads like the screen (Design — how it looks)
- Step 5: The PDF is landscape. "Technician Production Report" is the large bold title, with the shop's logo; the company name and the location name follow, then "Date Range:", "Tab: Completed", "Hours: Estimated time", "Lines: All lines" and "Locations:" with the labels bold and the values regular.
- Step 5: Rows alternate white and a very light blue-grey. Technician names and numbers are bold on technician rows; numbers are right-aligned.

## 10006451 Design: The Expanded PDF shows each line in full under its technician (Design — how it looks)
- Step 5: The number column is headed "Work Order"; the long customer name and the long WO Line show in full, with no three dots.

## 10006453 Design: The PDF-too-large message is a red toast with a warning icon (Design — how it looks)
- Step 6: No file downloads.

## 10006455 Design: Each chip shows its current value and grows with it (Design — how it looks)
- Step 5: The Lines chip is wider and pushes the Technician and Labor Rate chips to the right; no chip overlaps another.

## 10006456 Design: The empty state shows a magnifier and two lines of text (Design — how it looks)
- Step 7: The column headers stay; there are no rows and no Totals row.
- Step 7: Under the headers, centred: a magnifier in a grey circle, "No record matches these filters" in dark text and "Try changing filters to widen your results." in grey.
- Step 7: The double chevron in the column header row is a paler blue than when the table has rows.

## 10006457 Design: With every technician cleared, Clear all filters is an outlined button (Design — how it looks)
- Step 4: Every technician is unticked.
- Step 5: The empty state shows "No record matches these filters" and "Try changing filters to widen your results.", with a white "Clear all filters" button with a thin outline and dark text under it.

## 10006458 Design: The Deleted technician row looks like any technician row (Design — how it looks)
- Step 7: "Deleted technician" sits right after Unassigned, bold like every name, with a › chevron, no special colour and no icon.
- Step 8: In the panel, "Deleted technician" is listed after "Unassigned" and before the first technician by name, ticked like the others.
- Step 10: "TP-S8-23fal Line 3" (December 27) is listed above "TP-S8-23fak Line 3" (December 26): newest first.
- Step 10: No line row has a chevron. The Technician cell reads "Not clocked" on both lines.

## 10006459 Design: In dark mode the report, chips and tabs look as in the design (Design — how it looks)
- Step 2: The page, header, sidebar, toolbar, column headers and rows are dark navy with white text; nothing stays light.
- Step 2: The filter chips follow dark mode like the filter chips on every other report: their text and icons stay readable.
- Step 2: The Completed tab is blue with a blue underline, and Technician Production is blue in the left menu.

## 10006460 Design: In dark mode the panels and the export menu are dark cards (Design — how it looks)
- Step 3: A dark card with white text opens; the selected radio is filled blue, the other a grey outline.
- Step 5: A dark card opens; the search box has a light grey outline, and each checkbox has a blue outline and a blue tick. The top row reads "Select all" with a grey count on the right, and "Clear selection" sits at the bottom.
- Step 7: The export menu is a dark card with white text and a faint border, right-aligned under the three dots.

## 10006461 Design: In dark mode expanded lines keep blue links and a bold Subtotal (Design — how it looks)
- Step 3: Work order numbers and the customer name are blue; "Not clocked" is small grey text.
- Step 3: Subtotal is bold white on every line; positive Labor Delta is green.
- Step 3: The rows take the dark background; the pinned Subtotal column takes the same background as its row.

## 10006462 Design: The My Timesheets card has three bordered sections side by side (Design — how it looks)
- Step 2: Under the title and the Date Range chip, a white card with rounded corners and a thin grey border shows three equal sections side by side, divided by thin vertical lines.
- Step 2: Each section title ("Clocked Hours", "Completed Hours", "Invoiced Hours") is large, bold and black; the row labels are small and regular; the figures are right-aligned in grey with two decimals.
- Step 2: A thin line separates "Tech Time" from "Estimated Time" in the Completed and Invoiced sections.
- Step 2: The card has no dollars, icons or captions.

## 10006463 Design: The My Timesheets Totals row is bold and matches WO Hours (Design — how it looks)
- Step 3: The Totals row is bold; its WO Hours reads 2.25, the same as "WO Hours" on the card.

## 10006464 Design: In dark mode the My Timesheets card is a dark card (Design — how it looks)
- Step 2: The card has a dark background with a light grey border and light grey dividers; the titles and labels are white.
- Step 2: The Date Range chip is dark navy with white text.

## 10006465 Design: At phone width the card's sections stack with dividers (Design — how it looks)
- Step 2: The card spans the full width; Clocked Hours, Completed Hours and Invoiced Hours stack top to bottom with a full-width divider line between them.
- Step 2: The table follows below the card and continues off the right edge.

## 10006466 Design: With Tech view the card shows one row per section (Design — how it looks)
- Step 2: Clocked Hours shows "WO Hours"; Completed Hours and Invoiced Hours each show one row, "Tech Time", with no divider under it and no "Estimated Time".
- Step 2: The card is shorter than with Full View.

## 10006467 Design: At 1,440 and 1,536 px the table scrolls with Subtotal in view (Design — how it looks)
- Step 2: The table scrolls sideways; Subtotal stays pinned at the right, in view.
- Step 2: No header wraps; every heading and value reads in full; the chips wrap under the tabs without overlapping.
- Step 3: The same: the table still scrolls sideways with Subtotal in view, and nothing overlaps.

## 10006468 Design: Long and special names stay on one line on the report (Design — how it looks)
- Step 2: Each long technician name stays on one line, is cut with three dots where it does not fit in the Technician column, and covers no other text.
- Step 3: The long customer name and the long WO Line with no spaces stay on one line, cut with three dots; every column is still visible and keeps its width.
- Step 4: The dark box shows the full customer name, with the ampersand, double quote, apostrophe, less-than and greater-than signs exactly as typed.

## 10006469 Design: Long names stay inside the filter panels (Design — how it looks)
- Step 3: Each long technician name wraps inside its own row or is cut with three dots; no name runs past the panel edge or over the next row, and every checkbox is still visible.
- Step 5: The long labor rate name wraps inside its own row or is cut with three dots, inside the panel.

## 10006470 Design: Long and special names show in full in the exports (Design — how it looks)
- Step 5: Every long name shows in full, wrapped inside its own cell; nothing runs over the next column or row, and every column is on the page.

## 10006473 Design: Sorting keeps every column in place (Design — how it looks)
- Step 4: The rows sort by Subtotal.
- Step 5: The rows sort by Technician.

## 10006474 Design: Changing a filter keeps every column in place (Design — how it looks)
- Step 5: The hours column is headed "Tech Hrs".
- Step 6: The panel is closed.
- Step 6: Only the Hours chip changes width. The other chips may shift with it; they keep their order and their own width, and no chip overlaps another.

## 10006479 Design: Filter panels have Select all, a grey count and Clear selection (Design — how it looks)
- Step 3: A "Clear selection" link sits at the bottom of the panel, as on every other report's filter panels.
- Step 4: The grey count goes down by one.
- Step 6: A "Clear selection" link sits at the bottom of the panel.

## 10006481 Design: With no records the Technician chip looks like other reports' chips (Design — how it looks)
- Step 2: The "Technician Production" report opens on the Completed tab and reads "No record matches these filters".
- Step 2: Note how the Technician chip looks: its fill, text colour and icon colour.

## 10006483 Design: The pinned technician row shows only the name and chevron (Design — how it looks)
- Step 4: The TP-D-97fa Ana row stays pinned under the column headers and shows only the chevron and the name, in bold, with no figures in the other columns.

## 10008059 Design: The grey count in the Technician panel follows the ticks (Design — how it looks)
- Step 3: "Select all" is ticked, and the grey count beside it equals the number of names in the list. Note it.
- Step 4: The count goes down by one, and "Select all" no longer shows a full tick.
- Step 5: The count is back to the first number, and "Select all" is ticked again.

## 10008060 Design: In dark mode the pinned technician name stays readable (Design — how it looks)
- Step 4: TP-D-99fa Ana's row stays under the column headers on the dark background, with a blue chevron and the name in bold white, and no figures.
- Step 4: No line shows through it.

## 10008062 Design: Clear selection works the same in all three filter panels (Design — how it looks)
- Step 4: Every technician is unticked.
- Step 6: Every technician shows again.
- Step 8: Every labor rate is unticked.
- Step 10: Every technician shows again.
- Step 12: Every location is unticked.

## 10008063 Design: Hours of 1,000 or more on the card show a comma (Design — how it looks)
- Step 4: WO Hours on the card has a comma and two decimals, for example 1,668.56.
- Step 5: WO Hours in the Totals row reads the same, comma included.

## 10008087 Design: The unavailable location line sits between the chips and the table (Design — how it looks)
- Step 5: "A location in this link is not available to you." shows on its own line, under the filter chips and above the column headers.
- Step 5: It is small plain dark text, starting at the left edge of the table, with no box, color or icon.
- Step 5: The chips and the table do not overlap it.

## 10008088 Design: The Forgotten tag is an orange box with a warning sign (Design — how it looks)
- Step 3: On the "TP-D-103fa Line 1" row, the Technician cell shows an orange box with rounded corners, holding a small dark warning triangle and the word "Forgotten" in dark text.
- Step 3: On the "TP-D-103fa Line 2" row, "Not clocked" is small grey text with no box.
- Step 3: The tag stays inside the Technician column and does not cover the Date.
- Step 4: A dark grey tooltip with white text opens next to the tag, on one line.

## 10008089 Design: A forgotten clock-in on My Timesheets is marked and struck through (Design — how it looks)
- Step 4: On each row of the forgotten clock-in (one row for each day), an orange box with a small dark warning triangle and the word "Forgotten" sits right after the Clock Out time.
- Step 4: Total Hours, WO Hours and Internal Hours on each of those rows are light grey and struck through, each with "Not counted" in light grey under it.
- Step 4: The Totals row stays bold, in normal text.

## 10008090 Correcting a forgotten clock-out removes its Forgotten tag (Story 4)
- Step 6: End reads the new time.

## 10008161 A clock still running past midnight stays one row until the clock-out (Story 11)
- Step 4: The clock-in shows as one row: the Date and Clock In are yesterday's, and it has no clock-out time.
- Step 4: Its Total Hours are the whole time since the clock-in, for example about 15.00 at 9:00 AM. There is no second row for today.
- Step 5: The Clock Out window opens. If the work order opens instead, click the running time once more.
- Step 10: The clock-in now shows as two rows, one for yesterday and one for today.
- Step 10: The row for today starts at 12:00 AM.
- Step 10: The Total Hours of the two rows add up to the whole time from clock-in to clock-out.

## 10008586 Design: Three blue dots show under a technician while the lines load (Design — how it looks)
- Step 9: The menu closes.

## 10008599 A link copied with nothing selected still opens on the empty state (Story 5)
- Step 8: The new tab is empty.

## 10008610 On Invoiced the Invoice column sorts by the number after the prefix (Story 7)
- Step 12: The lines of S3-19000, S2-19021 and S3-19046 show.
- Step 13: The numbers run up: S3-19000, S2-19021, S3-19046. S2-19021 stands between the two S3 numbers: the prefix does not change the order.
- Step 14: The numbers run down: S3-19046, S2-19021, S3-19000.

## 10008612 The Technicians line starts with Unassigned, then Deleted technician (Story 8)
- Step 13: A "Technicians:" line lists "Unassigned" first, then "Deleted technician", then TP-S5-11fak Ana, TP-S7-17fal Ana and TP-S7-17fal Ben.
- Step 13: TP-S5-11fak Zoe is not named and has no row.

## 10008625 Yesterday leaves out a running clock until the technician clocks out (Story 11)
- Step 2: My Timesheets shows.
- Step 6: Only the finished clock-in of 2.00 hours is listed. The clock-in that is still running is not listed.
- Step 7: The Clock Out window opens. If the work order opens instead, click the running time once more.
- Step 8: TP-S11-34fa Ana is clocked out.
- Step 10: My Timesheets shows.
- Step 12: The clock-in from about 6:00 PM is now listed too, with about 6.00 hours (6:00 PM to midnight).
- Step 14: The clock-in is listed from 12:00 AM to the time you clocked out.
- Step 14: WO Hours on the card and in the Totals row read the hours from midnight to the clock-out.

## 10008651 A fixed-price line shows a long dash in Billed Labor Rate, sorted last (Story 6)
- Step 8: "TP-S6-47fa Line Fixed Labor" and "TP-S6-47fa Line Fixed Total" have an empty cell under Billed Labor Rate.
- Step 8: "TP-S6-47fa Line Free" has 0 (0 or 0.00), not an empty cell.

## 10008848 Timesheet Activities also leaves a running clock out of Yesterday (Prepare the day before - needs a wait past midnight)
- Step 4: The table shows yesterday.
- Step 6: The table lists only TP-S11-40fa Ana's finished clock-in of 2.00 hours. The clock-in that is still running is not listed.
- Step 6: WO Hours in the Totals row reads 2.00. This page may leave out a closing zero: 2 is the same as 2.00.
- Step 8: My Timesheets shows.
- Step 10: WO Hours in the Totals row reads 2.00, the same as on Timesheet Activities.
