"""Story 6 - Technician lines (SV-13759)."""
from tp_lib import C, fig, HOLD
from common import *

S = "S6"
TWO_LOC = signin(PA, FULL, where="at two locations, § Location-A and § Location-B")
def many_lines(name="Ana", n=30):
    return (f"§ {name} has {n} counted work order lines finished this month (each clocked " + CLOCK_HOW + " and marked Complete), "
            "enough that the expanded lines fill more than one screen.")
ONE = [techs("Ana"), cust(), wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")), complete()]

C("S6-01", S, "A technician's chevron shows and hides that technician's lines",
  [REP, DESK] + ONE,
  OPEN2 + [expand("Ana"), expand("Ana")],
  OPEN2_R + [['"§ Line 1" shows under § Ana.'], ["§ Ana's lines are hidden again."]],
  ["S6-R1"], pics=fig(17))
C("S6-02", S, "The header chevron expands and collapses every technician",
  [REP, DESK, techs("Ana", "Ben"), cust(), wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), clocked(("Ben", "1.00"), line="Line 2"), complete("Line 2")],
  OPEN2 + ["Click the chevron in the column header row.", "Click the chevron in the column header row again."],
  OPEN2_R + [['Every technician is expanded: "§ Line 1" shows under § Ana and "§ Line 2" under § Ben.'],
             ["Every technician is collapsed."]],
  ["S6-R2"], pics=fig(22))
C("S6-03", S, "An expanded technician's row stays pinned while their lines scroll",
  [REP, DESK, techs("Ana", "Ben"), many_lines("Ana"), "§ Ben has one counted line finished this month."],
  OPEN2 + [expand("Ana"), "Scroll down through § Ana's lines."],
  OPEN2_R + [["§ Ana's lines show."], ["The § Ana row stays pinned just under the column headers while the lines scroll under it."]],
  ["S6-R3"], pics=fig(18, 19))
C("S6-04", S, "The next technician's row pushes the pinned row off",
  [REP, DESK, techs("Ana", "Ben"), many_lines("Ana"), "§ Ben has one counted line finished this month."],
  OPEN2 + [expand("Ana"), "Scroll down past the last of § Ana's lines."],
  OPEN2_R + [["§ Ana's lines show."],
             ["When the § Ben row reaches the column headers it pushes the pinned § Ana row up and off, and takes its place."]],
  ["S6-R4"], pics=fig(20))
C("S6-05", S, "The pinned row's chevron collapses that technician",
  [REP, DESK, techs("Ana"), many_lines("Ana")],
  OPEN2 + [expand("Ana"), "Scroll down until the § Ana row is pinned under the column headers.", "Click the chevron on the pinned § Ana row."],
  OPEN2_R + [["§ Ana's lines show."], ["The § Ana row is pinned under the column headers."], ["§ Ana's lines are hidden."]],
  ["S6-R5"], pics=fig(18))
C("S6-06", S, "Lines show newest first",
  [REP, DESK, "Prepare this case over three days: the lines below must be finished on three different days.", techs("Ana"), cust(),
   'Have three work orders for "§ Customer", each with one approved line that § Ana clocked into ' + CLOCK_HOW + ': "§ Line 1" '
   'marked Complete two days ago, "§ Line 2" yesterday and "§ Line 3" today.'],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['§ Ana\'s lines read, top to bottom: "§ Line 3", "§ Line 2", "§ Line 1" (newest date first).']],
  ["S6-R6"])
C("S6-07", S, "A line on Completed shows Date, Work Order and every shown column",
  [REP_ALL, DESK, techs("Ana"), cust(), labor_rate("Rate-A", "100.00"),
   'Have work order 1 (for example S2-12305) for "§ Customer" at this location with one approved line, "§ Line 1", on labor rate '
   "§ Rate-A: Estimated time 2.00 hours, labor $200.00 and parts $50.00.", clocked(("Ana", "1.60")), complete(),
   "Make sure Billed Labor Rate is shown (Column Selection)."],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['"§ Line 1" shows: Date (today, for example "Oct 27 2025"), Work Order (work order 1\'s number with its location prefix, '
              'for example "S2-12305"), Customer "§ Customer", WO Line "§ Line 1", Estimated Hrs 2.00, Clocked Hrs 1.60, Labor Delta '
              "+0.40, ELR $125.00/hr (200.00 ÷ 1.60), Billed Labor Rate $100.00/hr, Labor Earned $200.00, Parts Earned $50.00 and "
              "Subtotal $250.00."]],
  ["S6-R7", "S6-R8", "S6-R9a", "S6-R10", "S6-R11", "S6-R12"], pics=fig(17, 28))
C("S6-08", S, "A line on Invoiced shows the invoice number in the Invoice column",
  [REP_ALL, DESK] + ONE + [invoiced("1")],
  OPEN2 + [INV_TAB, expand("Ana")],
  OPEN2_R + [['The column next to Date is headed "Invoice".'],
             ['"§ Line 1" shows the invoice number with its location prefix (for example "S2-12305").']],
  ["S6-R7", "S6-R9"], pics=fig(6))
C("S6-09", S, "Completed shows the work order number on invoiced and open lines alike",
  [REP_ALL, DESK, techs("Ana"), cust(), wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")), complete(), invoiced("1"),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00"), line="Line 2"), complete("Line 2"),
   "Work order 2 is not invoiced."],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['The column next to Date is headed "Work Order".',
              '"§ Line 1" and "§ Line 2" each show their work order\'s number with its location prefix, as each work order shows it.']],
  ["S6-R9a"])
C("S6-10", S, "Labor Delta on a line nobody clocked equals its hours",
  [REP, DESK, techs("Ana"), cust(), wo(est="1.00", labor="100.00", parts=""), assigned("Ana"), complete()],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['"§ Line 1" reads Estimated Hrs 1.00, Clocked Hrs 0.00 and Labor Delta +1.00.']],
  ["S6-R10"], pics=fig(21))
C("S6-11", S, "Jobs is blank on lines and Billed Labor Rate is blank on technician rows",
  [REP, DESK] + ONE + ["Make sure Jobs and Billed Labor Rate are shown (Column Selection)."],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [["The § Ana row reads Jobs 1 and its Billed Labor Rate cell is blank.", '"§ Line 1" has a blank Jobs cell.']],
  ["S6-R13"], pics=fig(28, 29))
C("S6-12", S, "A line nobody clocked shows the Not clocked tag in its Technician cell",
  [REP, DESK, techs("Ana"), cust(), wo(est="1.00", labor="100.00", parts=""), assigned("Ana"), complete()],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['"§ Line 1" shows the "Not clocked" tag in its Technician cell.']],
  ["S6-R14"], pics=fig(21))
C("S6-13", S, "On Invoiced the invoice number opens the work order's Finance page",
  [signin(PA, FULL, FIN), DESK] + ONE + [invoiced("1")],
  OPEN2 + [INV_TAB, expand("Ana"), 'Click the invoice number on "§ Line 1".'],
  OPEN2_R + [["The Invoiced tab shows."], ["The invoice number shows as a link."], ["Work order 1 opens on its Finance page."]],
  ["S6-R15"], pics=fig(17))
C("S6-14", S, "On Completed the work order number opens the work order's Lines page",
  [signin(PA, FULL, WOV), DESK] + ONE,
  OPEN2 + [expand("Ana"), 'Click the work order number on "§ Line 1".'],
  OPEN2_R + [["The work order number shows as a link."], ["Work order 1 opens on its Lines page."]],
  ["S6-R15a"], pics=fig(17))
C("S6-15", S, "The customer name opens the customer",
  [signin(PA, CUSV), DESK] + ONE,
  OPEN2 + [expand("Ana"), 'Click "§ Customer" on "§ Line 1".'],
  OPEN2_R + [['"§ Customer" shows as a link.'], ["The § Customer customer page opens."]],
  ["S6-R16"])
C("S6-16", S, "Long technician, customer, line and location names end in an ellipsis",
  [TWO_LOC, DESK,
   'Have a technician "§ Bartholomew-Alexandria Montgomery-Wellington" (a long name) with Time Clock on.',
   'Have a customer "§ The Very Long Customer Company Name For Wrapping Incorporated".',
   'Have work order 1 for that customer at § Location-A with one approved line, "§ Replace front and rear brake pads, rotors and '
   'calipers on both axles": Estimated time 1.00 hours, labor $100.00, no parts, that the technician clocked into for exactly 1.00 '
   "hour today " + CLOCK_HOW + ", marked Complete today.",
   "Make sure both locations are selected on the Location chip, so the Location column shows."],
  OPEN2 + [expand("Bartholomew-Alexandria Montgomery-Wellington"), "Hover the WO Line text of the line."],
  OPEN2_R + [["The technician name, the customer name, the WO Line and the location each stay on one line and end in an ellipsis "
              "where cut. No row grows taller."],
             ["The full line name shows on hover."]],
  ["S6-R17"], pics=fig(17))
C("S6-17", S, "Expand all on a year at one location shows within a second",
  [REP, DESK, "Use a location with about a year of work (about 8,600 lines)."],
  OPEN2 + [DATE_CHIP, 'Click "Last year".', "Click the chevron in the column header row."],
  OPEN2_R + [["The Date panel opens."], ["The report shows last year."],
             ["Every technician's lines show within 1 second of the click."]],
  ["S6-R18"], marker=HOLD("needs a stopwatch-accurate timing of a 1-second display; a person cannot judge it reliably by eye"))
C("S6-18", S, "Without See Financial Data the invoice number is plain text",
  [signin(PA, FULL, lacks=FIN), DESK] + ONE + [invoiced("1")],
  OPEN2 + [INV_TAB, expand("Ana")],
  OPEN2_R + [["The Invoiced tab shows."], ['"§ Line 1"\'s invoice number is plain text, not a link.']],
  ["S6-N2"])
C("S6-19", S, "A line at another location shows its number as plain text",
  [signin(PA, FULL, FIN, WOV, CUSV, where="at two locations, § Location-A and § Location-B"), DESK, techs("Ana"), cust(),
   'Have work order 1 for "§ Customer" at § Location-B with one approved line, "§ Line 1": Estimated time 1.00 hours, labor '
   "$100.00, no parts, that § Ana clocked into for exactly 1.00 hour today " + CLOCK_HOW + ", marked Complete today and invoiced "
   "today.", "§ Location-A is the active location."],
  OPEN2 + [LOC_CHIP, 'Click "All locations".', CLOSE, expand("Ana"), INV_TAB],
  OPEN2_R + [["The Location panel opens."], ["Both locations are selected."], ["The panel closes."],
             ['On Completed, "§ Line 1"\'s work order number is plain text. "§ Customer" is still a link.'],
             ['On Invoiced, "§ Line 1"\'s invoice number is plain text. "§ Customer" is still a link.']],
  ["S6-N3"])
C("S6-20", S, "Without Work Orders → View the work order number is plain text",
  [signin(PA, lacks=WOV), DESK] + ONE,
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['"§ Line 1"\'s work order number is plain text, not a link.']],
  ["S6-N3a"])
C("S6-21", S, "Without Customers → View the customer name is plain text",
  [signin(PA, lacks=CUSV), DESK] + ONE,
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['"§ Customer" on "§ Line 1" is plain text, not a link.']],
  ["S6-N4"])
C("S6-22", S, "A line clocked for under 36 seconds shows a dash in ELR",
  [REP, DESK, techs("Ana"), cust(), wo(est="1.00", labor="100.00", parts=""),
   '§ Ana clocked into "§ Line 1" today for under 15 seconds (Clock In in the top bar, then Clock Out straight away).', complete()],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['"§ Line 1" shows a dash in ELR.']],
  ["S6-N5"])
C("S6-23", S, "A work order with no customer shows (No company) as plain text",
  [signin(PA, CUSV), DESK, techs("Ana"),
   'Have work order 1 at this location with no customer, and one approved line, "§ Line 1": Estimated time 1.00 hours, labor '
   "$100.00, no parts, that § Ana clocked into for exactly 1.00 hour today " + CLOCK_HOW + ", marked Complete today."],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['"§ Line 1" shows "(No company)" in Customer, as plain text.']],
  ["S6-N6"])
C("S6-24", S, "Changing a filter collapses every technician but sorting does not",
  [REP, DESK] + ONE,
  OPEN2 + [expand("Ana"), "Click the Subtotal column header.", DATE_CHIP, 'Click "This year".'],
  OPEN2_R + [["§ Ana's lines show."], ["The table sorts by Subtotal and § Ana's lines still show."], ["The Date panel opens."],
             ["The report shows this year and § Ana is collapsed."]],
  ["S6-E1"])
C("S6-25", S, "Switching tab, Hours or Lines collapses every technician",
  [signin(PA, FULL), DESK] + ONE + [invoiced("1")],
  OPEN2 + [expand("Ana"), INV_TAB, expand("Ana"), HOURS_CHIP, 'Click "Tech time".', expand("Ana"), LINES_CHIP,
           'Click "Clocked lines only".'],
  OPEN2_R + [["§ Ana's lines show."], ["The Invoiced tab shows with § Ana collapsed."], ["§ Ana's lines show."],
             ["The Hours panel opens."], ["§ Ana is collapsed."], ["§ Ana's lines show."], ["The Lines panel opens."],
             ["§ Ana is collapsed."]],
  ["S6-E1"])
C("S6-26", S, "Changing Labor Rate or Location collapses every technician",
  [TWO_LOC, DESK] + ONE + [labor_rate("Rate-A", "100.00")],
  OPEN2 + [expand("Ana"), LR_CHIP, "Clear § Rate-A.", CLOSE, expand("Ana"), LOC_CHIP, 'Click "All locations".', CLOSE],
  OPEN2_R + [["§ Ana's lines show."], ["The Labor Rate panel opens."], ["§ Rate-A is not selected."], ["§ Ana is collapsed."],
             ["§ Ana's lines show."], ["The Location panel opens."], ["Both locations are selected."], ["§ Ana is collapsed."]],
  ["S6-E1"])
