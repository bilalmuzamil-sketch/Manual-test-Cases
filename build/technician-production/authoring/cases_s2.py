"""Story 2 - Report at a glance (SV-13755)."""
from tp_lib import C, fig, HOLD
from common import *

S = "S2"


C("S2-01", S, "The report opens on Completed with its default filters the first time",
  [signin(PA, FULL, where="at the test location, which has more than one location in the organization"), DESK, FRESH],
  OPEN2,
  [["The Reports menu opens."],
   ["The Completed tab is selected.",
    'The chips read Date "This month", Hours "Estimated time" and Lines "All lines".',
    "The Technician and Labor Rate chips show every option selected.",
    "The Location chip shows only the location you are signed into."]],
  ["S2-R1", "S3-R1"], pics=fig(2))
C("S2-02", S, "Each credited technician gets one row with a bold name",
  [REP, DESK, techs("Ana", "Ben"), cust(), wo(), clocked(("Ana", "2.00"), ("Ben", "1.00")), complete()],
  OPEN2,
  [["The Reports menu opens."],
   ['The report shows one "§ Ana" row and one "§ Ben" row.', "Both names are bold."]],
  ["S2-R2"], pics=fig(3))
C("S2-03", S, "A technician with no counted line has no row",
  [REP, DESK, techs("Ana", "Cara"), cust(), wo(), clocked(("Ana", "1.00")), complete(),
   'Have work order 2 for "§ Customer" with one approved line, "§ Line 2", that § Cara clocked into for exactly 1.00 hour today; '
   "the line is not marked Complete and the work order is not invoiced."],
  OPEN2,
  [["The Reports menu opens."], ["The § Ana row shows.", "There is no § Cara row."]],
  ["S2-N1"])
C("S2-04", S, "A line nobody clocked or was assigned to goes on the Unassigned row",
  [REP, DESK, cust(), wo(est="2.00", labor="200.00", parts="", extra="with no technician assigned and nobody clocked into it"), complete()],
  OPEN2 + [expand("Unassigned").replace("§ ", "")],
  [["The Reports menu opens."],
   ['An "Unassigned" row is the first row of the table, in bold, and its name is not a link.'],
   ['"§ Line 1" is listed under Unassigned with Estimated Hrs 2.00 and the "Not clocked" tag.']],
  ["S2-R3", "S2-R6", "S4-R3", "KD-UNASSIGNED"], pics=fig(3, 22))
C("S2-05", S, "Unassigned stays first whatever the sort",
  [REP, DESK, techs("Ana"), cust(), wo(labor="900.00", parts=""), clocked(("Ana", "3.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="50.00", parts="", extra="with no technician assigned and nobody clocked into it"),
   complete("Line 2")],
  OPEN2 + ["Click the Subtotal column header.", "Click the Subtotal column header again.", "Click the Technician column header."],
  [["The Reports menu opens."], ["Unassigned is the first row."],
   ["The rows sort by Subtotal, high to low.", "Unassigned is still the first row, although its Subtotal ($50.00) is lower than § Ana's ($900.00)."],
   ["The rows sort by Subtotal, low to high.", "Unassigned is still the first row."],
   ["The technicians sort by name.", "Unassigned is still the first row."]],
  ["S2-R3", "S7-R15"], pics=fig(32, 33))
C("S2-06", S, "Work of every deleted technician merges onto one Deleted technician row",
  [REP, DESK, techs("Ana", "Dan", "Dee"), cust(),
   wo(est="2.00", labor="200.00", parts=""), clocked(("Dan", "2.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), clocked(("Dee", "1.00"), line="Line 2"), complete("Line 2"),
   "After that work, the staff records of § Dan and § Dee were deleted (Settings → Staff, Delete)."],
  OPEN2,
  [["The Reports menu opens."],
   ['One row named "Deleted technician" shows Estimated Hrs 3.00, Clocked Hrs 3.00 and Labor Earned $300.00 (the work of both).',
    "There is no § Dan row and no § Dee row."]],
  ["S2-R4"], pics=fig(46))
C("S2-07", S, "Deleted technician sits right after Unassigned with a bold name",
  [REP, DESK, techs("Aaron", "Dan"), cust(),
   wo(est="1.00", labor="100.00", parts=""), clocked(("Aaron", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), clocked(("Dan", "1.00"), line="Line 2"), complete("Line 2"),
   wo(num="3", line="Line 3", est="1.00", labor="100.00", parts="", extra="with no technician assigned and nobody clocked into it"),
   complete("Line 3"),
   "After that work, the staff record of § Dan was deleted (Settings → Staff, Delete)."],
  OPEN2 + ["Click the Clocked Hrs column header."],
  [["The Reports menu opens."],
   ['The first row is "Unassigned", the second is "Deleted technician", and the § Aaron row comes after them.',
    "Both names are bold, like every technician name."],
   ["The rows sort by Clocked Hrs, high to low.",
    "Unassigned (Clocked Hrs 0.00) is still first and Deleted technician still second, ahead of § Aaron."]],
  ["S2-R5", "S2-R6", "S7-R15"], pics=fig(46))
C("S2-08", S, "A deactivated technician keeps their own name on the report",
  [REP, DESK, techs("Ana"), cust(), wo(), clocked(("Ana", "1.00")), complete(),
   "After that work, § Ana's staff record was deactivated (not deleted)."],
  OPEN2,
  [["The Reports menu opens."], ['The work shows on a "§ Ana" row.', 'It is not on the "Deleted technician" row.']],
  ["S2-R7", "KD-DEACT"])
C("S2-09", S, "A technician row shows hours, delta, ELR, jobs and money correctly",
  [REP, DESK, techs("Ana"), cust(), wo(), clocked(("Ana", "2.50")), complete()],
  OPEN2 + [COLSEL, "Turn on Jobs.", CLOSE],
  OPEN2_R + [["The Column Selection list opens."], ["Jobs is checked."],
   ["The § Ana row reads: Estimated Hrs 3.00, Clocked Hrs 2.50, Labor Delta +0.50 in green, ELR $144.00/hr (360.00 ÷ 2.50), Jobs 1, "
    "Labor Earned $360.00, Parts Earned $200.00, Subtotal $560.00 (360.00 + 200.00)."]],
  ["S2-R8", "COL-HRS", "COL-CLK", "COL-LD", "COL-ELR", "COL-JOBS", "COL-LAB", "COL-PARTS", "COL-SUB"], pics=fig(3))
C("S2-10", S, "Labor Delta is red below zero and plain at zero",
  [REP, DESK, techs("Ana", "Ben"), cust(), wo(est="3.00", labor="300.00", parts=""), clocked(("Ana", "4.00")), complete(),
   wo(num="2", line="Line 2", est="2.00", labor="200.00", parts=""), clocked(("Ben", "2.00"), line="Line 2"), complete("Line 2")],
  OPEN2,
  [["The Reports menu opens."],
   ["§ Ana's Labor Delta reads -1.00 in red (3.00 - 4.00).",
    "§ Ben's Labor Delta reads 0.00 in the normal text color (2.00 - 2.00), neither green nor red."]],
  ["COL-LD"])
C("S2-11", S, "Hours show two decimals with no thousands separator",
  [REP, DESK, techs("Ana"), cust(), wo(est="1234.50", labor="1,234.56", parts="1,000.00"), clocked(("Ana", "8.00")), complete()],
  OPEN2,
  [["The Reports menu opens."],
   ["§ Ana's Estimated Hrs reads 1234.50 (no comma).",
    "Labor Earned reads $1,234.56, Parts Earned $1,000.00 and Subtotal $2,234.56 (money keeps its comma)."]],
  ["COL-HRS", "COL-LAB", "COL-SUB"])
C("S2-12", S, "Negative labor and ELR show in brackets with a minus sign",
  [REP, DESK, techs("Ana"), cust(),
   wo(est="1.00", labor="50.00", parts="", extra='with a $95.00 labor discount put on "§ Line 1", so the line bills -$45.00 labor'),
   clocked(("Ana", "1.00")), complete()],
  OPEN2,
  [["The Reports menu opens."],
   ["§ Ana's Labor Earned reads (-$45.00) and Subtotal (-$45.00).", "ELR reads (-$45.00)/hr."]],
  ["COL-LAB", "COL-ELR", "COL-SUB"])
C("S2-13", S, "The Totals row is bold and adds up the shown technicians",
  [REP, DESK, techs("Ana", "Ben"), cust(), wo(), clocked(("Ana", "2.00"), ("Ben", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.50", labor="150.00", parts="40.00"), clocked(("Ben", "1.00"), line="Line 2"), complete("Line 2")],
  OPEN2 + NARROW("Ana", "Ben"),
  OPEN2_R + only_r("Ana", "Ben")[:2] +
  [["The table shows the § Ana row, the § Ben row and a last row labeled \"Totals\" with every figure in bold.",
    "Totals Estimated Hrs reads 4.50 (§ Ana 2.00 + § Ben 2.50).",
    "Totals Labor Earned reads $510.00, Parts Earned $240.00 and Subtotal $750.00 (each the sum of the two rows)."]],
  ["S2-R9", "S2-R10", "SC-1"], pics=fig(3))
C("S2-14", S, "Totals ELR divides total labor by total clocked hours",
  [REP, DESK, techs("Ana", "Ben"), cust(),
   wo(est="1.00", labor="300.00", parts=""), clocked(("Ana", "1.00")), complete(),
   wo(num="2", line="Line 2", est="3.00", labor="100.00", parts=""), clocked(("Ben", "3.00"), line="Line 2"), complete("Line 2")],
  OPEN2 + NARROW("Ana", "Ben"),
  OPEN2_R + only_r("Ana", "Ben")[:2] +
  [["§ Ana's ELR reads $300.00/hr and § Ben's $33.33/hr.",
    "Totals ELR reads $100.00/hr: total labor $400.00 ÷ total Clocked Hrs 4.00. It is not the average of the two rows ($166.67).",
    "Totals Labor Delta reads 0.00: Totals Estimated Hrs 4.00 minus Totals Clocked Hrs 4.00."]],
  ["S2-R11"])
C("S2-15", S, "Totals ELR shows a dash when nobody clocked any time",
  [REP, DESK, techs("Ana"), cust(), wo(est="2.00", labor="200.00", parts=""), assigned("Ana"), complete()],
  OPEN2 + NARROW("Ana"),
  OPEN2_R + only_r("Ana")[:2] +
  [["Totals Clocked Hrs reads 0.00.", "Totals ELR shows the long dash (—), not $0.00 and not blank.", "Totals Labor Delta reads +2.00."]],
  ["S2-R11", "T-DASH"])
C("S2-16", S, "Totals Jobs counts a work order shared by two technicians once",
  [REP, DESK, techs("Ana", "Ben"), cust(), wo(), clocked(("Ana", "2.00"), ("Ben", "1.00")), complete()],
  OPEN2 + NARROW("Ana", "Ben") + [COLSEL, "Turn on Jobs.", CLOSE],
  OPEN2_R + only_r("Ana", "Ben")[:2] +
  [["The § Ana and § Ben rows and the Totals row show."], ["The Column Selection list opens."], ["Jobs is checked."],
   ["§ Ana's Jobs reads 1 and § Ben's Jobs reads 1.", "Totals Jobs reads 1, not 2: both worked the same work order."]],
  ["S2-R12", "COL-JOBS"])
C("S2-17", S, "A year of work at one location loads within 5 seconds",
  [REP, DESK, "Use a location holding about a year of finished work, about 8,600 counted lines (the size the PRD plans for).",
   "Have a stopwatch or a clock with seconds."],
  OPEN2 + [DATE_CHIP, 'Click "Last year".', "Start the stopwatch as you close the panel with Escape."],
  OPEN2_R + [["The Date panel opens."], ['"Last year" is picked.'],
             ["The table finishes showing the technician rows and the Totals row within 5 seconds."]],
  ["S2-R13"], marker=HOLD("needs a location with about 8,600 counted lines in one year; time it once that data set exists"))
C("S2-18", S, "With nothing counted there are no rows and no Totals row",
  [REP, DESK],
  OPEN2 + [DATE_CHIP, 'Click "Custom".', "Pick the first and last days of next month as the range.", "Click Apply."],
  OPEN2_R + [["The Date panel opens."], ["The Custom range fields show."], ["Next month's first and last days are picked."],
             ["No technician row and no Totals row show.", 'The table reads "No record matches these filters".']],
  ["S2-N2", "S9-R1"], pics=fig(42))
C("S2-19", S, "A technician with only unclocked lines shows a dash in ELR",
  [REP, DESK, techs("Ana"), cust(), wo(est="3.00", labor="300.00", parts=""), assigned("Ana"), complete()],
  OPEN2,
  [["The Reports menu opens."],
   ["§ Ana's row reads Estimated Hrs 3.00, Clocked Hrs 0.00 and Labor Delta +3.00 in green.",
    "ELR shows the long dash (—)."]],
  ["S2-E1", "T-DASH"])
