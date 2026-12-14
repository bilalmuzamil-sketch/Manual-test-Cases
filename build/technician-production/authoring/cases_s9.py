"""Story 9 - Empty state, access and freshness (SV-13762)."""
from tp_lib import C, fig, PO_HOLD
from common import *

S = "S9"
TWO_LOC = signin(PA, FULL, where="at two locations, § Location-A and § Location-B")
ONE = [techs("Ana"), cust(), wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")), complete()]

C("S9-01", S, "The empty state offers Clear all filters when a filter is narrowed",
  [REP, DESK] + ONE,
  OPEN2 + [TECH_CHIP, "Clear every technician.", CLOSE],
  OPEN2_R + [["The Technician panel opens."], ["No technician is selected."],
             ['The table shows "No record matches these filters" and "Try changing filters to widen your results."',
              'A "Clear all filters" button shows.']],
  ["S9-R1", "S9-R2", "MSG-1"], pics=fig(42, 43))
C("S9-02", S, "The empty state has no Clear all filters when only the date differs",
  [REP, DESK, "Make sure nothing was finished or invoiced at this location next month (pick a month with no work)."],
  OPEN2 + [DATE_CHIP, 'Click "Custom".', "Pick the first day of next month as the start date.", "Pick the last day of next month as the end date."],
  OPEN2_R + [["The Date panel opens."], ["The calendar for a custom range shows."], ["The start date is set."],
             ['The table shows "No record matches these filters". There is no "Clear all filters" button.']],
  ["S9-R2"], pics=fig(42))
C("S9-03", S, "Clear all filters resets Lines, Technician, Labor Rate and Location only",
  [TWO_LOC, DESK] + ONE + [labor_rate("Rate-A", "100.00")],
  OPEN2 + [INV_TAB, HOURS_CHIP, 'Click "Tech time".', DATE_CHIP, 'Click "Last month".', LINES_CHIP, 'Click "Clocked lines only".', LR_CHIP,
           only_lr("Rate-A"), CLOSE, LOC_CHIP, 'Click "All locations".', CLOSE, TECH_CHIP, "Clear every technician.", CLOSE,
           'Click "Clear all filters".'],
  OPEN2_R + [["The Invoiced tab shows."], ["The Hours panel opens."], ["Hours reads Tech time."], ["The Date panel opens."],
             ["Date reads Last month."], ["The Lines panel opens."], ["Lines reads Clocked lines only."], ["The Labor Rate panel opens."],
             ["Only § Rate-A is selected."], ["The panel closes."], ["The Location panel opens."], ["Both locations are selected."],
             ["The panel closes."], ["The Technician panel opens."], ["No technician is selected."],
             ['The empty state shows with "Clear all filters".'],
             ['Lines is back on "All lines", every technician and every labor rate is selected, and Location is back on the active '
              "location only.", "The Invoiced tab, Tech time and Last month stay."]],
  ["S9-R3"])
C("S9-04", S, "Work at a location the user cannot access never shows",
  [signin(PA, FULL, where="at § Location-A only"), DESK, techs("Ana"), cust(),
   "§ Ana has a counted work order line finished today at § Location-A (Estimated time 1.00 hours, labor $100.00) and another finished "
   "today at § Location-C (Estimated time 2.00 hours, labor $200.00), a location this user cannot access."],
  OPEN2 + [MORE, 'Click "Download Expanded View (CSV)".', "Open the downloaded file."],
  OPEN2_R[:1] + [["The report opens. § Ana reads Estimated Hrs 1.00 and Labor Earned $100.00: the § Location-C line is not counted."], ["The menu opens."],
             ["A CSV downloads."], ["It holds only the § Location-A line, with the same figures."]],
  ["S9-R4"])
C("S9-05", S, "Switching location in the top bar keeps the tab and every filter",
  [TWO_LOC, DESK] + ONE,
  OPEN2 + [INV_TAB, DATE_CHIP, 'Click "Last month".', LOC_CHIP, 'Click "All locations".', CLOSE, "Switch to § Location-B in the top bar."],
  OPEN2_R + [["The Invoiced tab shows."], ["The Date panel opens."], ["Date reads Last month."], ["The Location panel opens."],
             ["Both locations are selected."], ["The panel closes."],
             ["The report stays on Invoiced, Last month, with both locations selected."]],
  ["S9-R5"])
C("S9-06", S, "A deselected technician stays deselected after a location switch",
  [TWO_LOC, DESK, techs("Ana", "Ben"), cust(),
   "§ Ana and § Ben each have a counted work order line finished today at § Location-A, and § Ben also one at § Location-B."],
  OPEN2 + NARROW("Ana") + ["Switch to § Location-B in the top bar.", "Switch back to § Location-A in the top bar.", TECH_CHIP],
  OPEN2_R + only_r("Ana") + [["The report shows § Location-B."], ["The report shows § Location-A."],
                             ["§ Ben is listed and still not selected; § Ana is selected."]],
  ["S9-R6"])
C("S9-07", S, "While the report loads the previous rows stay on screen",
  [REP, DESK, "Use a location with about a year of work, so the report takes a moment to load."],
  OPEN2 + [DATE_CHIP, 'Click "Last year".'],
  OPEN2_R + [["The Date panel opens."], ["This month's rows stay on screen, never a blank table, until last year's rows replace them."]],
  ["S9-R7"])
C("S9-08", S, "A date range over one year sent in a link is refused",
  [REP, DESK],
  OPEN2 + [DATE_CHIP, 'Click "Custom".', "Pick January 1, 2025 as the start date.", "Pick January 1, 2026 as the end date.",
           "In the address bar, change the end date in the link to 2026-01-02.", "Press Enter."],
  OPEN2_R + [["The Date panel opens."], ["The calendar for a custom range shows."], ["The start date is set."], ["The range is applied."],
             ["The link now asks for 367 days."], ['The report refuses the range with "Date range cannot be over one year."']],
  ["S9-N2", "MSG-8"], marker=PO_HOLD(9), held=True)
C("S9-09", S, "A line reopened and completed again moves to its new date",
  [signin(PA, LINES_EDIT), DESK, "Prepare this case over two days.", MIDDAY, techs("Ana"), cust(),
   wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")),
   '"§ Line 1" was marked Complete yesterday.', "Work order 1 is not invoiced.", "Have work order 1 open in a second browser tab."],
  OPEN2 + [expand("Ana"), "Switch to the second tab.", 'Click the "§ Line 1" row.', 'Set Status to "In Progress".',
           'Click "Save & close".', 'Click the "§ Line 1" row.', 'Set Status to "Complete".', 'Click "Save & close".',
           "Go back to the report tab.", RELOAD, expand("Ana")],
  OPEN2_R + [['"§ Line 1" is dated yesterday.'], ["Work order 1 shows."], ['The Edit Line dialog for "§ Line 1" opens.'],
             ['Status reads "In Progress".'], ['The dialog closes and "§ Line 1" is In Progress.'],
             ['The Edit Line dialog for "§ Line 1" opens.'], ['Status reads "Complete".'],
             ['The dialog closes and "§ Line 1" is Complete again.'], ["The report shows."], ["The report shows."],
             ['"§ Line 1" is now dated today, listed once.']],
  ["S9-E1"])
