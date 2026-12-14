"""Story 5 - Filters (SV-13758)."""
from tp_lib import C, fig
from common import *

S = "S5"
TWO_LOC = signin(PA, FULL, where="at two locations, § Location-A and § Location-B")
NO_FULL = signin(PA, lacks=FULL)
CUSTOM = ['Click "Custom".']
def rate_line(num, line, rate, est, labor, parts="", tech="Ana"):
    p = f" and parts ${parts}" if parts else " and no parts"
    return (f'Have work order {num} for "§ Customer" at this location with one approved line, "§ {line}", on labor rate § {rate}: '
            f"Estimated time {est} hours, labor ${labor}{p}. § {tech} clocked into it for exactly {est} hours today "
            f"{CLOCK_HOW}, and it is marked Complete today.")

C("S5-01", S, "The filter chips sit in a fixed order to the right of the tabs",
  [TWO_LOC, DESK],
  OPEN2,
  [["The Reports menu opens."],
   ["To the right of the Invoiced and Completed tabs, on the same row, the chips read in this order: Date, Hours, Lines, Technician, "
    "Labor Rate, Location."]],
  ["S5-R1"], pics=fig(3))
C("S5-02", S, "Date offers eleven ranges and starts on This month",
  [REP, DESK, FRESH],
  OPEN2 + [DATE_CHIP],
  OPEN2_R[:1] + [['The report opens with the Date chip on "This month".'],
                 ["The Date panel lists, in this order: Today, Yesterday, This week, Last week, This month, Last month, This quarter, "
                  "Last quarter, This year, Last year, Custom."]],
  ["S5-R2"], pics=fig(9))
C("S5-03", S, "The date range follows the time zone of the signed-in location",
  [signin(PA, FULL, where="at two locations, § Location-A with time zone UTC+14 (for example Pacific/Kiritimati) and § Location-B "
          "with time zone UTC-11 (for example Pacific/Pago_Pago)"), DESK, techs("Ana"), cust(),
   'Have work order 1 for "§ Customer" at § Location-A with one approved line, "§ Line 1": Estimated time 1.00 hours, labor '
   "$100.00 and no parts, that § Ana clocked into for exactly 1.00 hour " + CLOCK_HOW + ".",
   '"§ Line 1" was marked Complete between 08:00 and 08:50 UTC (22:00 to 22:50 at § Location-A, 21:00 to 21:50 the day before at '
   "§ Location-B).",
   "Run the steps between 10:05 and 10:55 UTC on that same day, so the date has rolled over at § Location-A but not at § Location-B.",
   '"§ Line 1" is the control record: its Complete time is fixed in UTC above, so between Step 8 and Step 10 only the signed-in '
   "location changes."],
  ["Switch to § Location-B in the top bar."] + OPEN2 + [LOC_CHIP, "Tick § Location-A as well, so both are selected.", CLOSE, DATE_CHIP,
   'Click "Today".', "Switch to § Location-A in the top bar.", RELOAD, DATE_CHIP, 'Click "Yesterday".'],
  [["§ Location-B is the active location."], ["The Reports menu opens."], ["Technician Production opens."],
   ["The Location panel opens."], ["Both locations are selected."], ["The panel closes."], ["The Date panel opens."],
   ['"§ Line 1" is listed under § Ana: at § Location-B it is still the day the line was finished.'],
   ["§ Location-A is the active location."],
   ['The report still shows "Today" for both locations, and "§ Line 1" is not listed: at § Location-A the date has rolled over.'],
   ["The Date panel opens."],
   ['On "Yesterday", "§ Line 1" is listed under § Ana: the dates follow § Location-A\'s time zone, where the line was finished '
    "yesterday."]],
  ["S5-R3"])
C("S5-04", S, "A Custom range of 366 days is applied",
  [REP, DESK],
  OPEN2 + [DATE_CHIP] + CUSTOM + ["Pick January 1, 2025 as the start date.", "Pick January 1, 2026 as the end date."],
  OPEN2_R + [["The Date panel opens."], ["The calendar for a custom range shows."], ["The start date is set."],
             ["The range is applied: the Date chip names the picked dates and the table shows that range."]],
  ["S5-R4"], pics=fig(42))
C("S5-05", S, "A Custom range over 366 days is not applied",
  [REP, DESK],
  OPEN2 + [DATE_CHIP] + CUSTOM + ["Pick January 1, 2025 as the start date.", "Pick January 2, 2026 as the end date."],
  OPEN2_R + [["The Date panel opens."], ["The calendar for a custom range shows."], ["The start date is set."],
             ['The panel shows "Range: 367 days (max 366)".', 'The range is not applied: the Date chip still reads "This month".']],
  ["S5-N4", "S5-R4", "MSG-6"])
C("S5-06", S, "Hours offers Estimated time and Tech time, Estimated time first",
  [signin(PA, FULL), DESK, FRESH],
  OPEN2 + [HOURS_CHIP],
  OPEN2_R[:1] + [['The report opens with the Hours chip on "Estimated time".'],
                 ['The Hours panel offers "Estimated time" (selected) and "Tech time".']],
  ["S5-R5"], pics=fig(10))
C("S5-07", S, "Without Full View, Hours offers only Estimated time",
  [NO_FULL, DESK],
  OPEN2 + [HOURS_CHIP],
  OPEN2_R + [['The Hours panel offers only "Estimated time". There is no "Tech time" option.']],
  ["S5-N1"], pics=fig(44))
C("S5-08", S, "A Tech time link opens on Estimated time for a user without Full View",
  [signin(PA, FULL) + " This is § User-A.",
   "Have a second user, § User-B, with 'Page Access → Reports' but without 'Work Orders → View mode → Full View', signed in in a "
   "second browser.", DESK],
  OPEN2 + [HOURS_CHIP, 'Click "Tech time".', "Copy the page link from the address bar.", "In the second browser, paste the link.",
           "Press Enter."],
  OPEN2_R + [["The Hours panel opens."], ['The hours column reads "Tech Hrs".'], ["The link is copied."],
             ["The link is in the second browser's address bar."],
             ['§ User-B sees the report with the Hours chip on "Estimated time" and the column "Estimated Hrs".']],
  ["S5-N2"], pics=fig(45))
C("S5-09", S, "Lines offers All lines and Clocked lines only, All lines first",
  [REP, DESK, FRESH],
  OPEN2 + [LINES_CHIP],
  OPEN2_R[:1] + [['The report opens with the Lines chip on "All lines".'],
                 ['The Lines panel offers "All lines" (selected) and "Clocked lines only".']],
  ["S5-R6"], pics=fig(12))
C("S5-10", S, "Clocked lines only drops every line nobody clocked",
  [REP, DESK, techs("Ana", "Ben"), cust(),
   wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")), complete(),
   wo(num="2", line="Line 2", est="2.00", labor="200.00", parts=""), assigned("Ben", line="Line 2"), complete("Line 2"),
   wo(num="3", line="Line 3", est="1.00", labor="50.00", parts=""), '"§ Line 3" is assigned to nobody and nobody clocked it.',
   complete("Line 3")],
  OPEN2 + [LINES_CHIP, 'Click "Clocked lines only".'],
  OPEN2_R + [["The Lines panel opens."],
             ["§ Ana's row still shows with Estimated Hrs 1.00.", "There is no § Ben row and no Unassigned row.",
              'No line shows the "Not clocked" tag.']],
  ["S5-R7"], pics=fig(13))
C("S5-11", S, "The Technician list puts Unassigned and Deleted technician first",
  [REP, DESK, techs("Zoe", "Ana"), cust(),
   wo(est="1.00", labor="100.00", parts=""), clocked(("Zoe", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00"), line="Line 2"), complete("Line 2"),
   wo(num="3", line="Line 3", est="1.00", labor="100.00", parts=""), '"§ Line 3" is assigned to nobody and nobody clocked it.',
   complete("Line 3"), techs("Dan"),
   wo(num="4", line="Line 4", est="1.00", labor="100.00", parts=""), clocked(("Dan", "1.00"), line="Line 4"), complete("Line 4"),
   "After that work, the staff record of § Dan was deleted (Settings → Staff, Delete)."],
  OPEN2 + [TECH_CHIP, "Clear every technician.", 'Click "All technicians".'],
  OPEN2_R + [['The list reads, in order: "Unassigned", "Deleted technician", § Ana, § Zoe.', "Every option is selected."],
             ["No option is selected."], ["Every option is selected again."]],
  ["S5-R8"], pics=fig(14))
C("S5-12", S, "Deleted technician is offered only when it has work in the range",
  [REP, DESK, techs("Dan"), cust(), wo(est="1.00", labor="100.00", parts=""), clocked(("Dan", "1.00")), complete(),
   "After that work, the staff record of § Dan was deleted (Settings → Staff, Delete)."],
  OPEN2 + [TECH_CHIP, CLOSE, DATE_CHIP, 'Click "Last year".', TECH_CHIP],
  OPEN2_R + [['"Deleted technician" is in the list.'], ["The panel closes."], ["The Date panel opens."], ["The report shows last year."],
             ['"Deleted technician" is not in the list (it has no work last year).']],
  ["S5-R9"])
C("S5-13", S, "The Technician list holds only technicians with work in the range",
  [REP, DESK, techs("Ana", "Ben"), cust(), labor_rate("Rate-A", "100.00"), labor_rate("Rate-B", "150.00"),
   rate_line("1", "Line 1", "Rate-A", "1.00", "100.00"),
   "§ Ben has no counted work order line finished or invoiced this month."],
  OPEN2 + [TECH_CHIP, CLOSE, LR_CHIP, only_lr("Rate-B"), CLOSE, TECH_CHIP],
  OPEN2_R + [["§ Ana is in the list. § Ben is not."], ["The panel closes."], ["The Labor Rate panel opens."],
             ["Only § Rate-B is selected."], ["The panel closes. There is no § Ana row (her line is on § Rate-A)."],
             ["§ Ana is still in the Technician list."]],
  ["S5-R10"])
C("S5-14", S, "Deselecting a technician removes the row and its share of Totals only",
  [REP, DESK, techs("Ana", "Ben"), cust(), wo(line="Replace brake pads"),
   clocked(("Ana", "2.00"), ("Ben", "1.00"), line="Replace brake pads"), complete("Replace brake pads")],
  OPEN2 + [TECH_CHIP, only("Ana"), CLOSE],
  OPEN2_R + only_r("Ana")[:2] + [["Only the § Ana row and the Totals row show.",
                                  "§ Ana still reads Estimated Hrs 2.00 and Labor Earned $240.00.",
                                  "Totals reads Estimated Hrs 2.00 and Labor Earned $240.00 (without § Ben's 1.00 and $120.00)."]],
  ["S5-R11"])
C("S5-15", S, "Clearing every technician shows the empty state",
  [REP, DESK, techs("Ana"), cust(), wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")), complete()],
  OPEN2 + [TECH_CHIP, "Clear every technician.", CLOSE],
  OPEN2_R + [["The Technician panel opens."], ["No technician is selected."],
             ['The table shows "No record matches these filters" and "Try changing filters to widen your results."']],
  ["S5-N5", "MSG-1"], pics=fig(43))
C("S5-16", S, "The Labor Rate list puts No labor rate first, then rates A to Z",
  [TWO_LOC, DESK, 'Have an organization-wide labor rate "§ Rate-M".', 'Have a labor rate "§ Rate-Z" at § Location-A.',
   'Have a labor rate "§ Rate-B" at § Location-B.', "Have a third location, § Location-C, that this user cannot access, with a labor "
   'rate "§ Rate-C".'],
  OPEN2 + [LR_CHIP],
  OPEN2_R + [['The list starts with "No labor rate", then reads § Rate-B, § Rate-M, § Rate-Z in A to Z order.',
              "§ Rate-C is not listed.", "Every option is selected."]],
  ["S5-R12"], pics=fig(15))
C("S5-17", S, "Clicking All labor rates selects every labor rate",
  [REP, DESK],
  OPEN2 + [LR_CHIP, "Clear every labor rate.", 'Click "All labor rates".'],
  OPEN2_R + [["The Labor Rate panel opens with every option selected."], ["No option is selected."], ["Every option is selected again."]],
  ["S5-R12"])
C("S5-18", S, "Labor rates sharing a name show as one option",
  [TWO_LOC, DESK, 'Have a labor rate "§ Diesel Rate" at § Location-A and one named "§ diesel  rate" (small letters, two spaces) at '
   "§ Location-B."],
  OPEN2 + [LR_CHIP],
  OPEN2_R + [["§ Diesel Rate is listed once. There is no second option for § diesel  rate."]],
  ["S5-R13"])
C("S5-19", S, "A deleted labor rate still on a counted line is listed as Deleted labor rate",
  [REP, DESK, techs("Ana"), cust(), labor_rate("Rate-X", "100.00"), rate_line("1", "Line 1", "Rate-X", "1.00", "100.00"),
   "After that, § Rate-X was deleted."],
  OPEN2 + [LR_CHIP, only_lr("Deleted labor rate"), CLOSE],
  OPEN2_R + [['"Deleted labor rate" is in the list.'], ['Only "Deleted labor rate" is selected.'],
             ["§ Ana's row shows with Estimated Hrs 1.00 and Labor Earned $100.00 from \"§ Line 1\"."]],
  ["S5-R14"])
C("S5-20", S, "The Labor Rate filter keeps or drops whole lines",
  [REP, DESK, techs("Ana"), cust(), labor_rate("Rate-A", "100.00"), labor_rate("Rate-B", "150.00"),
   rate_line("1", "Line 1", "Rate-A", "1.00", "100.00", parts="40.00"), rate_line("2", "Line 2", "Rate-B", "2.00", "300.00", parts="60.00")],
  OPEN2 + [LR_CHIP, only_lr("Rate-A"), CLOSE],
  OPEN2_R + [["The Labor Rate panel opens."], ["Only § Rate-A is selected."],
             ["§ Ana reads Estimated Hrs 1.00, Clocked Hrs 1.00, Labor Earned $100.00 and Parts Earned $40.00: only \"§ Line 1\" "
              "counts, with its hours, labor and parts."]],
  ["S5-R15"])
C("S5-21", S, "A technician with no line left under the Labor Rate filter has no row",
  [REP, DESK, techs("Ana", "Ben"), cust(), labor_rate("Rate-A", "100.00"), labor_rate("Rate-B", "150.00"),
   rate_line("1", "Line 1", "Rate-A", "1.00", "100.00"), rate_line("2", "Line 2", "Rate-B", "1.00", "150.00", tech="Ben")],
  OPEN2 + [LR_CHIP, only_lr("Rate-A"), CLOSE],
  OPEN2_R + [["The Labor Rate panel opens."], ["Only § Rate-A is selected."], ["The § Ana row shows. There is no § Ben row."]],
  ["S5-R16"])
C("S5-22", S, "Each labor rate alone adds back to the all-rates figures",
  [REP, DESK, techs("Ana"), cust(), labor_rate("Rate-A", "100.00"), labor_rate("Rate-B", "150.00"),
   rate_line("1", "Line 1", "Rate-A", "1.00", "100.00", parts="40.00"), rate_line("2", "Line 2", "Rate-B", "2.00", "300.00", parts="60.00"),
   'Have work order 3 for "§ Customer" at this location with one approved line, "§ Line 3", with no labor rate: Estimated time '
   "1.00 hours, labor $80.00 and no parts. § Ana clocked into it for exactly 1.00 hour today " + CLOCK_HOW + ", and it is marked "
   "Complete today."],
  OPEN2 + [LR_CHIP, only_lr("Rate-A"), only_lr("Rate-B"), only_lr("No labor rate"), CLOSE],
  OPEN2_R + [["The Labor Rate panel opens. With every rate selected, § Ana reads Subtotal $580.00."],
             ["§ Ana reads Subtotal $140.00."], ["§ Ana reads Subtotal $360.00."], ["§ Ana reads Subtotal $80.00."],
             ["The three add back to the all-rates Subtotal: $140.00 + $360.00 + $80.00 = $580.00."]],
  ["S5-R17"])
C("S5-23", S, "Location lists only accessible locations and starts on the active one",
  [TWO_LOC, DESK, FRESH, "Have a third location, § Location-C, that this user cannot access.", "§ Location-A is the active location."],
  OPEN2 + [LOC_CHIP, 'Click "All locations".'],
  OPEN2_R + [["The Location panel lists § Location-A and § Location-B, not § Location-C.", "Only § Location-A is selected."],
             ["§ Location-A and § Location-B are both selected."]],
  ["S5-R18"], pics=fig(16))
C("S5-24", S, "Selecting two locations covers both",
  [TWO_LOC, DESK, techs("Ana"), cust(),
   'Have work order 1 for "§ Customer" at § Location-A and work order 2 at § Location-B, each with one approved line (Estimated time '
   "1.00 hours, labor $100.00, no parts) that § Ana clocked into for exactly 1.00 hour today " + CLOCK_HOW + ", marked Complete today."],
  OPEN2 + [LOC_CHIP, 'Click "All locations".', CLOSE],
  OPEN2_R + [["The Location panel opens."], ["Both locations are selected."],
             ["§ Ana reads Estimated Hrs 2.00 and Labor Earned $200.00: the work at both locations."]],
  ["S5-R19"])
C("S5-25", S, "A list with more than 8 options gets a search box",
  [signin(PA, FULL, where="at nine locations"), DESK,
   "Have nine technicians, each with one counted work order line finished this month at the active location.",
   "Have nine labor rates at the active location."],
  OPEN2 + [TECH_CHIP, CLOSE, LR_CHIP, CLOSE, LOC_CHIP],
  OPEN2_R + [['The Technician panel has a search box reading "Search technicians".'], ["The panel closes."],
             ['The Labor Rate panel has a search box reading "Search labor rates".'], ["The panel closes."],
             ['The Location panel has a search box reading "Search locations".']],
  ["S5-R20"], pics=fig(14, 15))
C("S5-26", S, "A list with 8 options or fewer has no search box",
  [TWO_LOC, DESK],
  OPEN2 + [LOC_CHIP],
  OPEN2_R + [["The Location panel lists the two locations with no search box."]],
  ["S5-R20"], pics=fig(16))
C("S5-27", S, "A shared link opens with every filter the same",
  [TWO_LOC, DESK, techs("Ana", "Ben"), labor_rate("Rate-A", "100.00"),
   "§ Ana and § Ben each have a counted work order line finished last month at § Location-A.",
   "Use a second browser, signed in as this same user, to open the link."],
  OPEN2 + [INV_TAB, DATE_CHIP, 'Click "Last month".', HOURS_CHIP, 'Click "Tech time".', LINES_CHIP, 'Click "Clocked lines only".',
           TECH_CHIP, only("Ana"), CLOSE, LOC_CHIP, only_loc("Location-A"), CLOSE, "Copy the page link from the address bar.",
           "In the second browser, paste the link.", "Press Enter."],
  OPEN2_R + [["The Invoiced tab shows."], ["The Date panel opens."], ["Date reads Last month."], ["The Hours panel opens."],
             ["Hours reads Tech time."], ["The Lines panel opens."], ["Lines reads Clocked lines only."],
             ["The Technician panel opens."], ["Only § Ana is selected."], ["The panel closes."], ["The Location panel opens."],
             ["Only § Location-A is selected."], ["The panel closes."], ["The link is copied."], ["The link is in the address bar."],
             ["The report opens on Invoiced with Date Last month, Hours Tech time, Lines Clocked lines only, only § Ana selected and "
              "only § Location-A selected."]],
  ["S5-R21"])
C("S5-28", S, "A user with one location sees no Location chip",
  [signin(PA, where="at one location only"), DESK],
  OPEN2,
  OPEN2_R[:1] + [["The chips read Date, Hours, Lines, Technician, Labor Rate. There is no Location chip."]],
  ["S5-N3"])
C("S5-29", S, "A technician who appears after a date change comes in unselected",
  [REP, DESK, techs("Ana", "Ben", "Cal"), cust(),
   "§ Ana and § Ben each have a counted work order line finished this month.", "§ Cal has a counted line finished last month only."],
  OPEN2 + [TECH_CHIP, only("Ana"), CLOSE, DATE_CHIP, 'Click "Last month".', TECH_CHIP],
  OPEN2_R + [["The Technician panel opens."], ["Only § Ana is selected."], ["The panel closes."], ["The Date panel opens."],
             ["The report shows last month."], ["§ Cal is in the list but not selected."]],
  ["S5-E1"])
C("S5-30", S, "A labor rate made after a link was narrowed comes in selected",
  [signin(PA, SET_SERVICE, LINES_EDIT), DESK, techs("Ana"), cust(), labor_rate("Rate-A", "100.00"), labor_rate("Rate-B", "150.00"),
   rate_line("1", "Line 1", "Rate-A", "1.00", "100.00"), rate_line("2", "Line 2", "Rate-B", "1.00", "150.00"),
   'Have work order 3 for "§ Customer" with one approved line, "§ Line 3" (Estimated time 1.00 hours, labor $90.00, no parts), that '
   "§ Ana clocked into for exactly 1.00 hour today " + CLOCK_HOW + ", marked Complete today.",
   "Have Settings → Labor Rates open in a second browser tab, and work order 3 open in a third browser tab."],
  OPEN2 + [LR_CHIP, "Clear § Rate-B.", CLOSE, "Copy the page link from the address bar.", "Switch to the second tab.",
           'Click "New labor rate".', 'Type "§ Rate-New" in Name.', "Type 120.00 in Rate.", 'Click "Save & Close".',
           "Switch to the third tab.", RELOAD, 'Click the "§ Line 3" row.', 'Choose "§ Rate-New" in Labor rate.',
           'Click "Save & close".', "Go back to the report tab.", "Paste the copied link into the address bar.", "Press Enter.", LR_CHIP],
  OPEN2_R + [["The Labor Rate panel opens."], ["§ Rate-B is not selected."], ["The panel closes."], ["The link is copied."],
             ["The Labor Rates page shows."], ["The New Labor Rate dialog opens."], ['Name reads "§ Rate-New".'], ["Rate reads 120.00."],
             ["The dialog closes and § Rate-New is listed on the Labor Rates page."], ["Work order 3 shows."],
             ["Work order 3 shows again."], ['The Edit Line dialog for "§ Line 3" opens.'], ['Labor rate reads "§ Rate-New".'],
             ['The dialog closes and "§ Line 3" carries § Rate-New.'], ["The report shows."], ["The link is in the address bar."],
             ["The report opens."], ["§ Rate-New is listed and selected. § Rate-B is still not selected."]],
  ["S5-E2"])
C("S5-31", S, "Chips that do not fit move to their own line under the tabs",
  [TWO_LOC, "Use a desktop browser window about 1,000 px wide with the sidebar open, in light mode."],
  OPEN2,
  OPEN2_R[:1] + [["The chips sit on their own line under the tabs, starting at the left edge of the title, and wrap onto a further "
                  "line if needed.", "No chip is hidden and there is no scroll arrow."]],
  ["S5-E3", "KD-WRAP"], pics=fig(16))
C("S5-32", S, "Another location's labor rate is never called Deleted labor rate",
  [signin(PA, where="at § Location-A only"), DESK, techs("Ana"), cust(),
   'Have a labor rate "§ Rate-B" that belongs to § Location-B, a location this user cannot access.',
   'Have work order 1 for "§ Customer" at § Location-A with one approved line, "§ Line 1", carrying § Rate-B: Estimated time 1.00 '
   "hours, labor $100.00, no parts, that § Ana clocked into for exactly 1.00 hour today " + CLOCK_HOW + ", marked Complete today.",
   labor_rate("Rate-A", "80.00")],
  OPEN2 + [LR_CHIP, only_lr("Rate-A"), CLOSE],
  OPEN2_R + [['The list has no "§ Rate-B" option and no "Deleted labor rate" option. With every rate selected, § Ana reads Labor '
              "Earned $100.00 from \"§ Line 1\"."],
             ["Only § Rate-A is selected."], ['"§ Line 1" drops out: there is no § Ana row from it.']],
  ["S5-E4", "S5-E5"])
