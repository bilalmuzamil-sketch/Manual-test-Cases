"""Story 4 - How a line is credited (SV-13757)."""
from tp_lib import C, fig, PO_HOLD
from common import *

S = "S4"
TWO_LINES = ('Have work order 1 for "§ Customer" at this location with two approved lines: "§ Line A" (Estimated time 1.00 hours, '
             'labor ${a}) and "§ Line B" (Estimated time 1.00 hours, labor ${b}), both with no parts.')
def two_lines(a, b): return TWO_LINES.format(a=a, b=b)
BOTH_CLOCKED = '§ Ana clocked into each line for exactly 1.00 hour today ' + CLOCK_HOW + "."
BOTH_DONE = '"§ Line A" and "§ Line B" are marked Complete today.'
DEL = "After that work, the staff record of {n} was deleted (Settings → Staff, Delete)."

C("S4-01", S, "A shared line splits hours, labor and parts by clocked time",
  [REP, DESK, techs("Ana", "Ben"), cust(), wo(line="Replace brake pads"),
   clocked(("Ana", "2.00"), ("Ben", "1.00"), line="Replace brake pads"), complete("Replace brake pads")],
  OPEN2 + [expand("Ana"), expand("Ben")],
  OPEN2_R + [['§ Ana reads Estimated Hrs 2.00, Clocked Hrs 2.00, Labor Earned $240.00 and Parts Earned $133.33.',
              '"§ Replace brake pads" is listed under § Ana with those figures.'],
             ['§ Ben reads Estimated Hrs 1.00, Clocked Hrs 1.00, Labor Earned $120.00 and Parts Earned $66.67.',
              "The two shares add back to the line: 3.00 hours, $360.00 labor and $200.00 parts."]],
  ["S4-R1", "S4-R7", "SC-1"], pics=fig(23, 24))
C("S4-02", S, "A line nobody clocked splits evenly between its assigned technicians",
  [REP, DESK, techs("Ana", "Ben"), cust(), wo(line="Oil service", est="1.00", labor="120.00", parts=""),
   assigned("Ana", "Ben", line="Oil service"), complete("Oil service")],
  OPEN2 + [expand("Ana"), expand("Ben")],
  OPEN2_R + [['"§ Oil service" is listed under § Ana with Estimated Hrs 0.50, Clocked Hrs 0.00, Labor Delta +0.50, Labor Earned $60.00, '
              'a dash in ELR and the "Not clocked" tag.'],
             ['"§ Oil service" is listed under § Ben with the same figures: 0.50, 0.00, +0.50, $60.00, a dash in ELR and the '
              '"Not clocked" tag.']],
  ["S4-R2", "SC-2", "T-DASH"], pics=fig(21))
C("S4-03", S, "A line nobody clocked or was assigned to goes to Unassigned",
  [REP, DESK, cust(), wo(est="2.00", labor="200.00", parts=""), '"§ Line 1" is assigned to nobody and nobody clocked it.', complete()],
  OPEN2 + [expand("Unassigned")],
  OPEN2_R + [['"§ Line 1" is listed under Unassigned with Estimated Hrs 2.00, Labor Earned $200.00 and the "Not clocked" tag.']],
  ["S4-R3"], pics=fig(22))
C("S4-04", S, "A line clocked for under 36 seconds in all splits evenly, untagged",
  [REP, DESK, techs("Ana", "Ben"), cust(), wo(est="2.00", labor="200.00", parts=""),
   '§ Ana and § Ben each clocked into "§ Line 1" today for under 15 seconds (Clock In in the top bar, then Clock Out straight away), '
   "so the line's clocked time adds up to less than 36 seconds.", complete()],
  OPEN2 + [expand("Ana"), expand("Ben")],
  OPEN2_R + [['"§ Line 1" is listed under § Ana with Estimated Hrs 1.00 and Labor Earned $100.00.',
              'It has no "Not clocked" tag.'],
             ['"§ Line 1" is listed under § Ben with Estimated Hrs 1.00 and Labor Earned $100.00, also with no "Not clocked" tag.']],
  ["S4-R4", "T-FLOOR"])
C("S4-05", S, "The Hours chip switches between Estimated time and Tech time",
  [signin(PA, FULL), DESK, techs("Ana"), cust(),
   wo(est="2.00", labor="200.00", parts="", extra="Tech time 1.50 hours"), clocked(("Ana", "2.00")), complete(), invoiced("1")],
  OPEN2 + [HOURS_CHIP, 'Click "Tech time".', INV_TAB],
  OPEN2_R + [["The Hours panel opens."],
             ['The hours column header reads "Tech Hrs" and § Ana reads 1.50.', "Labor Delta reads -0.50."],
             ['On Invoiced the header still reads "Tech Hrs" and § Ana still reads 1.50.']],
  ["S4-R5", "S4-R6"], pics=fig(10, 11))
C("S4-06", S, "Estimated time is read from the line on both tabs",
  [REP, DESK, techs("Ana"), cust(), wo(est="2.00", labor="200.00", parts="", extra="Tech time 1.50 hours"),
   clocked(("Ana", "2.00")), complete(), invoiced("1")],
  OPEN2 + [INV_TAB],
  OPEN2_R[:1] + [['The Hours chip reads "Estimated time"; on Completed § Ana\'s Estimated Hrs reads 2.00.'],
                 ["On Invoiced § Ana's Estimated Hrs also reads 2.00."]],
  ["S4-R5"])
C("S4-07", S, "Tech Hrs shows the line's current Tech time after it is changed",
  [signin(PA, FULL, LINES_EDIT), DESK, techs("Ana"), cust(), wo(est="2.00", labor="200.00", parts="", extra="Tech time 1.50 hours"),
   clocked(("Ana", "2.00")), complete(), "Have work order 1 open in a second browser tab."],
  OPEN2 + [HOURS_CHIP, 'Click "Tech time".', "Switch to the second tab.", 'Click the "§ Line 1" row.', "Change Tech time to 1.75.",
           'Click "Save & close".', "Go back to the report tab.", RELOAD],
  OPEN2_R + [["The Hours panel opens."], ["§ Ana's Tech Hrs reads 1.50."], ["Work order 1 shows."],
             ['The Edit Line dialog for "§ Line 1" opens.'], ["Tech time reads 1.75."], ["The dialog closes and the line saves."],
             ["The report shows."], ["§ Ana's Tech Hrs now reads 1.75."]],
  ["S4-R6"])
C("S4-08", S, "A line counts at its work order's location, wherever its clocks came from",
  [signin(PA, FULL, where="at two locations, § Location-A and § Location-B"), DESK,
   'Have a technician "§ Ana": an active staff member at both locations with Time Clock on.', cust(),
   'Have work order 1 for "§ Customer" at § Location-A with one approved line, "§ Line 1": Estimated time 2.00 hours, labor $200.00 '
   "and no parts.",
   '§ Ana clocked into "§ Line 1" for exactly 2.00 hours today while switched to § Location-B ' + CLOCK_HOW + ".", complete()],
  OPEN2 + [LOC_CHIP, only_loc("Location-A"), CLOSE, LOC_CHIP, only_loc("Location-B"), CLOSE],
  OPEN2_R + [["The Location panel opens."], ["Only § Location-A is ticked."],
             ["§ Ana reads Estimated Hrs 2.00, Clocked Hrs 2.00 and Labor Earned $200.00 under § Location-A."],
             ["The Location panel opens."], ["Only § Location-B is ticked."],
             ["There is no § Ana row from work order 1 under § Location-B."]],
  ["S4-R8"])
C("S4-09", S, "A labor discount on one line comes off that line only",
  [REP, DESK, techs("Ana"), cust(), two_lines("300.00", "100.00"), BOTH_CLOCKED, BOTH_DONE,
   'A $50.00 labor discount is put on "§ Line A".', invoiced("1")],
  OPEN2 + [INV_TAB, expand("Ana")],
  OPEN2_R + [["The Invoiced tab shows."],
                 ['"§ Line A" reads Labor Invoiced $250.00 and "§ Line B" reads $100.00.', "§ Ana's Labor Invoiced reads $350.00."]],
  ["S4-R10", "SC-3"])
C("S4-10", S, "A labor fee on one line is added to that line",
  [REP, DESK, techs("Ana"), cust(), two_lines("300.00", "100.00"), BOTH_CLOCKED, BOTH_DONE,
   'A $20.00 labor fee is put on "§ Line B".', invoiced("1")],
  OPEN2 + [INV_TAB, expand("Ana")],
  OPEN2_R + [["The Invoiced tab shows."], ['"§ Line A" reads Labor Invoiced $300.00 and "§ Line B" reads $120.00.']],
  ["S4-R10"])
C("S4-11", S, "A labor fee not tied to a line spreads by labor price",
  [REP, DESK, techs("Ana"), cust(), two_lines("300.00", "100.00"), BOTH_CLOCKED, BOTH_DONE,
   "A $40.00 labor fee is put on work order 1's labor as a whole, not on one line.", invoiced("1")],
  OPEN2 + [INV_TAB, expand("Ana")],
  OPEN2_R + [["The Invoiced tab shows."],
                 ['"§ Line A" reads Labor Invoiced $330.00 (300 + 3/4 of 40) and "§ Line B" reads $110.00 (100 + 1/4 of 40).']],
  ["S4-R11"])
C("S4-12", S, "A labor fee spreads evenly when every line has $0.00 labor",
  [REP, DESK, techs("Ana"), cust(), two_lines("0.00", "0.00"), BOTH_CLOCKED, BOTH_DONE,
   "A $40.00 labor fee is put on work order 1's labor as a whole, not on one line.", invoiced("1")],
  OPEN2 + [INV_TAB, expand("Ana")],
  OPEN2_R + [["The Invoiced tab shows."], ['"§ Line A" and "§ Line B" each read Labor Invoiced $20.00.']],
  ["S4-R12"])
C("S4-13", S, "A line not yet invoiced earns the labor it would bill now",
  [REP, DESK, techs("Ana"), cust(), two_lines("300.00", "100.00"), BOTH_CLOCKED, BOTH_DONE,
   'A $50.00 labor discount is put on "§ Line A".', "Work order 1 is not invoiced."],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['"§ Line A" reads Labor Earned $250.00 and "§ Line B" reads $100.00.']],
  ["S4-R13"])
C("S4-14", S, "Invoice fees, shop supplies and adjustments stay out of the report",
  [REP, DESK, techs("Ana"), cust(), wo(est="2.00", labor="300.00", parts="100.00"), clocked(("Ana", "2.00")), complete(),
   "Work order 1 carries $15.00 of shop supplies, a $25.00 fee on the whole invoice and a $10.00 adjustment.", invoiced("1")],
  OPEN2 + [INV_TAB],
  OPEN2_R[:1] + [["On Completed § Ana reads Labor Earned $300.00, Parts Earned $100.00 and Subtotal $400.00."],
                 ["On Invoiced § Ana reads Labor Invoiced $300.00, Parts Invoiced $100.00 and Subtotal $400.00.",
                  "The shop supplies, the invoice fee and the adjustment are in none of the figures."]],
  ["S4-R14", "OOS-SUPPLIES"])
C("S4-15", S, "A part discount on one line spreads across lines by parts price",
  [REP, DESK, techs("Ana"), cust(),
   'Have work order 1 for "§ Customer" at this location with two approved lines: "§ Line A" (Estimated time 1.00 hours, no labor, '
   'parts $300.00) and "§ Line B" (Estimated time 1.00 hours, no labor, parts $100.00).',
   BOTH_CLOCKED, BOTH_DONE, 'A $40.00 part discount is put on "§ Line A"\'s part.', invoiced("1")],
  OPEN2 + [INV_TAB, expand("Ana")],
  OPEN2_R + [["The Invoiced tab shows."],
                 ['"§ Line A" reads Parts Invoiced $270.00 and "§ Line B" reads $90.00: the invoice\'s $360.00 of parts split 3 to 1 '
                  "by each line's parts price."]],
  ["S4-R15"], marker=PO_HOLD(11), held=True)
C("S4-16", S, "Parts Earned does not change when the work order is invoiced",
  [signin(PA, FIN, INVOICE), DESK, techs("Ana"), cust(),
   'Have work order 1 for "§ Customer" at this location with one approved line, "§ Line 1": Estimated time 1.00 hours, no labor, '
   "and 2 of one part at a sell price of $50.00 each.",
   'A $10.00 part discount is put on that part.', clocked(("Ana", "1.00")), complete(), "Work order 1 is not invoiced yet.",
   "Have work order 1 open in a second browser tab."],
  OPEN2 + [expand("Ana"), "Switch to the second tab.", "Open the Finance tab.", 'Click "Create invoice".', "Go back to the report tab.",
           RELOAD, INV_TAB],
  OPEN2_R + [['"§ Line 1" reads Parts Earned $90.00 (2 × $50.00 less $10.00).'], ["Work order 1 shows."], ["The Finance tab opens."],
             ["Work order 1 is invoiced."], ["The report shows."],
             ['"§ Line 1" still reads Parts Earned $90.00 on Completed.'], ["On Invoiced, § Ana's Parts Invoiced reads $90.00."]],
  ["S4-R16", "S4-R17"])
C("S4-17", S, "Negative parts keep their minus amount",
  [REP, DESK, techs("Ana"), cust(),
   'Have work order 1 for "§ Customer" at this location with one approved line, "§ Line 1": Estimated time 1.00 hours, no labor, '
   "and one part credited back (quantity -1 at $17.61), so the work order's parts net -$17.61.",
   clocked(("Ana", "1.00")), complete(), invoiced("1")],
  OPEN2 + [INV_TAB],
  OPEN2_R[:1] + [["The report opens on the Completed tab."], ["The Invoiced tab shows.", "§ Ana's Parts Invoiced reads (-$17.61)."]],
  ["S4-R18", "SC-4"], pics=fig(25))
C("S4-18", S, "A three-way split rounds so the shares add back exactly",
  [REP, DESK, techs("Ana", "Ben", "Cal"), cust(), wo(est="1.00", labor="100.00", parts=""),
   assigned("Ana", "Ben", "Cal"), complete()],
  OPEN2 + [expand("Ana"), expand("Ben"), expand("Cal")],
  OPEN2_R + [['"§ Line 1" is listed under § Ana.'], ['"§ Line 1" is listed under § Ben.'],
             ['"§ Line 1" is listed under § Cal.',
              "One of the three reads Estimated Hrs 0.34 and Labor Earned $33.34; the other two read 0.33 and $33.33.",
              "The three add back to 1.00 hour and $100.00."]],
  ["S4-R19"])
C("S4-19", S, "Invoiced totals match Sales By Customer for the same day",
  [REP_ALL, DESK, techs("Ana"), cust(), wo(est="2.00", labor="300.00", parts="100.00"), clocked(("Ana", "2.00")), complete(),
   invoiced("1")],
  [MENU, "Click Sales By Customer.", 'Set its date to "Today".', MENU, OPEN, INV_TAB],
  [["The Reports menu opens."], ["Sales By Customer opens."],
   ["Note its Labor and Parts totals for today. If it lists any part sales, take their parts off its Parts total."],
   ["The Reports menu opens."], ["Technician Production opens."],
   ["Totals Labor Invoiced equals the Sales By Customer Labor total, to the cent.",
    "Totals Parts Invoiced equals its Parts total less any part sales, to the cent."]],
  ["S4-R20", "REL-SBC"])
C("S4-20", S, "A reopened work order leaves Invoiced until it is invoiced again",
  [REP, DESK, techs("Ana"), cust(), wo(est="2.00", labor="200.00", parts=""), clocked(("Ana", "2.00")), complete(), invoiced("1"),
   "Have work order 1 open in a second browser tab."],
  OPEN2 + [INV_TAB, "In the second tab, reopen work order 1.", "Go back to the report tab.", RELOAD,
           "In the second tab, invoice work order 1 again.", "Go back to the report tab.", RELOAD],
  OPEN2_R + [["§ Ana reads Labor Invoiced $200.00."], ["Work order 1 is reopened."], ["The report shows."],
             ["§ Ana has no row from work order 1 on Invoiced."], ["Work order 1 is invoiced again."], ["The report shows."],
             ["§ Ana reads Labor Invoiced $200.00 again."]],
  ["S4-R20"], marker=PO_HOLD(13), held=True)
C("S4-21", S, "A no-charge line counts no hours but keeps its clocked time",
  [signin(PA, FULL), DESK, techs("Ana"), cust(),
   wo(est="2.00", labor="200.00", parts="", extra="Tech time 2.00 hours, marked no-charge"), clocked(("Ana", "1.50")), complete()],
  OPEN2 + [expand("Ana"), HOURS_CHIP, 'Click "Tech time".'],
  OPEN2_R + [['"§ Line 1" reads Estimated Hrs 0.00, Clocked Hrs 1.50 and Labor Delta -1.50.'], ["The Hours panel opens."],
             ['"§ Line 1" reads Tech Hrs 0.00, Clocked Hrs 1.50 and Labor Delta -1.50.']],
  ["S4-R21"])
C("S4-22", S, "Internal shop time is not counted",
  [REP, DESK, techs("Ana"), cust(), wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")), complete(),
   "§ Ana also clocked 2.00 hours of internal shop time today (Clock In in the top bar on an internal activity, not on a work order "
   "line)."],
  OPEN2,
  OPEN2_R[:1] + [["§ Ana reads Clocked Hrs 1.00: the 2.00 hours of internal shop time are not counted."]],
  ["S4-N1", "OOS-INTERNAL"])
C("S4-23", S, "A clock still running counts 0.00 hours until clock-out",
  [REP, DESK, techs("Ana"), cust(), wo(est="1.00", labor="100.00", parts=""), complete(),
   '§ Ana is clocked into "§ Line 1" now and has not clocked out.', "§ Ana is signed in in a second browser."],
  OPEN2 + [expand("Ana"), 'In the second browser, click Clock Out.', "Go back to the report browser.", RELOAD],
  OPEN2_R + [['"§ Line 1" reads Clocked Hrs 0.00 under § Ana.'], ["§ Ana is clocked out."], ["The report shows."],
             ["§ Ana's Clocked Hrs now shows the time from clock-in to clock-out."]],
  ["S4-E1", "T-RUNNING"])
C("S4-24", S, "A forgotten clock-out counts in full",
  [REP, DESK, techs("Ana"), cust(), wo(est="3.00", labor="300.00", parts=""), complete(),
   '§ Ana has a clock record on "§ Line 1" today flagged as a forgotten clock-out, with a recorded clock-out exactly 3.00 hours after '
   "its clock-in (Reports → Timesheet Activities shows the flag and both times)."],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['"§ Line 1" reads Clocked Hrs 3.00 under § Ana.']],
  ["S4-E2"])
C("S4-25", S, "A line clocked by one technician but assigned to another goes by the clock",
  [REP, DESK, techs("Ana", "Ben"), cust(), wo(est="2.00", labor="200.00", parts=""),
   '"§ Line 1" is assigned to § Ben.', clocked(("Ana", "2.00")), complete()],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['"§ Line 1" is listed under § Ana with Estimated Hrs 2.00 and Labor Earned $200.00.',
              "There is no § Ben row from this line."]],
  ["S4-E3"])
C("S4-26", S, "A deleted technician's share of a clocked line goes to Deleted technician",
  [REP, DESK, techs("Ana", "Ben"), cust(), wo(est="3.00", labor="300.00", parts=""),
   clocked(("Ana", "2.00"), ("Ben", "1.00")), complete(), DEL.format(n="§ Ben")],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['§ Ana reads Estimated Hrs 2.00 and Labor Earned $200.00.',
              'The "Deleted technician" row reads Estimated Hrs 1.00, Clocked Hrs 1.00 and Labor Earned $100.00.']],
  ["S4-E4"], pics=fig(46))
C("S4-27", S, "An unclocked line assigned to a deleted technician goes to Deleted technician",
  [REP, DESK, techs("Ben"), cust(), wo(est="2.00", labor="200.00", parts=""), assigned("Ben"), complete(), DEL.format(n="§ Ben")],
  OPEN2 + [expand("Deleted technician")],
  OPEN2_R + [['"§ Line 1" is listed under "Deleted technician" with Estimated Hrs 2.00 and the "Not clocked" tag.',
              "It is not under Unassigned."]],
  ["S4-E5"], pics=fig(46))
C("S4-28", S, "In an even split each deleted technician counts as one",
  [REP, DESK, techs("Ana", "Dan", "Dee"), cust(), wo(est="3.00", labor="300.00", parts=""), assigned("Ana", "Dan", "Dee"), complete(),
   DEL.format(n="§ Dan and § Dee")],
  OPEN2,
  OPEN2_R[:1] + [['§ Ana reads Estimated Hrs 1.00 and Labor Earned $100.00.',
                  'The "Deleted technician" row reads Estimated Hrs 2.00 and Labor Earned $200.00.']],
  ["S4-E6"])
