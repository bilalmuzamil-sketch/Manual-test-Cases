"""Story 7 - Columns and sorting (SV-13760)."""
from tp_lib import C, fig
from common import *

S = "S7"
TWO_LOC = signin(PA, FULL, where="at two locations, § Location-A and § Location-B")
WIDE = "Use a desktop browser window about 1,920 px wide with the sidebar open, in light mode."
ALL_COLS = "Make sure every column is turned on in Column Selection."
DEFAULT_COLS = "Make sure Column Selection is on its default (Jobs and Billed Labor Rate off, every other column on)."
ONE = [techs("Ana"), cust(), wo(est="1.00", labor="100.00", parts="50.00"), clocked(("Ana", "1.00")), complete()]
def sort_steps(header, times=1): return [f"Click the {header} column header."] * times
def hdr(h): return f"Click the {h} column header."

C("S7-01", S, "The columns run in a fixed order from Technician to Subtotal",
  [TWO_LOC, WIDE, ALL_COLS, "Make sure both locations are selected on the Location chip."] + ONE,
  OPEN2,
  OPEN2_R[:1] + [["The headers read, left to right: Technician, Date, Work Order, Customer, WO Line, Location, Jobs, Estimated Hrs, "
                  "Clocked Hrs, Labor Delta, ELR, Billed Labor Rate, Labor Earned, Parts Earned, Subtotal.",
                  "There is no efficiency percentage column and no pay or commission column."]],
  ["S7-R1", "OOS-EFF", "OOS-PAY"], pics=fig(26, 27))
C("S7-02", S, "Column Selection names the number column by tab and the hours column by Hours",
  [signin(PA, FULL), DESK],
  OPEN2 + [COLSEL, CLOSE, INV_TAB, COLSEL, CLOSE, HOURS_CHIP, 'Click "Tech time".', COLSEL],
  OPEN2_R + [['The list has "Work Order", "Estimated Hrs" and "Labor Earned".', "It has no Technician and no Location entry."],
             ["The list closes."], ["The Invoiced tab shows."], ['The list now has "Invoice" and "Labor Invoiced".'], ["The list closes."],
             ["The Hours panel opens."], ["The hours column reads Tech Hrs."], ['The list now has "Tech Hrs".']],
  ["S7-R2", "S7-R3", "S7-R4"], pics=fig(26))
C("S7-03", S, "The Location column shows only when two or more locations are selected",
  [TWO_LOC, DESK] + ONE,
  OPEN2 + [LOC_CHIP, 'Click "All locations".', CLOSE],
  OPEN2_R[:1] + [["The report opens with no Location column (one location is selected)."], ["The Location panel opens."], ["Both locations are selected."],
             ["A Location column shows between WO Line and the hours column."]],
  ["S7-R3"], pics=fig(30, 31))
C("S7-04", S, "Jobs and Billed Labor Rate start hidden and every other column shown",
  [REP, DESK, FRESH],
  OPEN2 + [COLSEL],
  OPEN2_R[:1] + [["The report opens with no Jobs and no Billed Labor Rate column."],
                 ["In the list, Jobs and Billed Labor Rate are off and every other entry is on."]],
  ["S7-R5"], pics=fig(26))
C("S7-05", S, "Turning a column off and on keeps the column order",
  [REP, WIDE] + ONE,
  OPEN2 + [COLSEL, "Turn off Customer.", "Turn on Jobs.", "Turn on Customer.", CLOSE],
  OPEN2_R + [["The Column Selection list opens."], ["The Customer column disappears."], ["Jobs shows between WO Line and Estimated Hrs."],
             ["Customer comes back between Work Order and WO Line."], ["The headers keep the order of Story 7's list."]],
  ["S7-R6"])
C("S7-06", S, "Subtotal is pinned at the right and bold",
  [REP, DESK] + ONE,
  OPEN2,
  OPEN2_R[:1] + [["Subtotal is the last column, held at the right edge of the table.",
                  "Its header, every row's Subtotal and the Totals Subtotal are bold."]],
  ["S7-R7"], pics=fig(29))
C("S7-07", S, "The last money column is pinned when Subtotal is hidden",
  [REP, DESK] + ONE,
  OPEN2 + [COLSEL, "Turn off Subtotal.", CLOSE],
  OPEN2_R + [["The Column Selection list opens."], ["The Subtotal column disappears."],
             ["Parts Earned is now the last column, held at the right and bold in its header, every row and Totals."]],
  ["S7-R7"])
C("S7-08", S, "Columns scroll under the pinned Subtotal",
  [REP, "Use a desktop browser window about 1,300 px wide with the sidebar open, in light mode.", ALL_COLS] + ONE,
  OPEN2 + ["Scroll the table to the right."],
  OPEN2_R + [["The other columns pass under Subtotal, which stays in view at the right."]],
  ["S7-R8", "S7-N1"], pics=fig(29))
C("S7-09", S, "With labor, parts and Subtotal hidden no column is pinned",
  [REP, "Use a desktop browser window about 1,300 px wide with the sidebar open, in light mode."] + ONE,
  OPEN2 + [COLSEL, "Turn off Labor Earned.", "Turn off Parts Earned.", "Turn off Subtotal.", "Turn on Billed Labor Rate.", CLOSE],
  OPEN2_R + [["The Column Selection list opens."], ["Labor Earned disappears."], ["Parts Earned disappears."], ["Subtotal disappears."],
             ["Billed Labor Rate shows."], ["No column is held at the right or bold: ELR and Billed Labor Rate scroll like the others."]],
  ["S7-R9"])
C("S7-10", S, "No column header wraps onto a second line",
  [signin(PA, FULL, where="at two locations, § Location-A and § Location-B"), DESK, ALL_COLS,
   "Make sure both locations are selected on the Location chip."] + ONE,
  OPEN2 + [INV_TAB],
  OPEN2_R + [["Every header, including Labor Invoiced, Parts Invoiced and Billed Labor Rate, sits on one line."]],
  ["S7-R10"], pics=fig(26, 27))
C("S7-11", S, "Expanding, sorting and filtering never shift a column",
  [REP, DESK, techs("Ana", "Ben"), cust(name="The Very Long Customer Company Name For Wrapping Incorporated"),
   wo(est="1.00", labor="100.00", parts="", customer="The Very Long Customer Company Name For Wrapping Incorporated"),
   clocked(("Ana", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts="", customer="The Very Long Customer Company Name For Wrapping Incorporated"),
   clocked(("Ben", "1.00"), line="Line 2"), complete("Line 2"),
   "Take a screenshot of the table before the steps, to compare column edges."],
  OPEN2 + [expand("Ana"), hdr("Subtotal"), TECH_CHIP, only("Ben"), CLOSE],
  OPEN2_R + [["§ Ana's lines show; every column edge is where it was in the screenshot, even with the long customer name."],
             ["The table sorts by Subtotal; no column edge moves."], ["The Technician panel opens."], ["Only § Ben is selected."],
             ["Only § Ben shows; every column edge is still where it was in the screenshot."]],
  ["S7-R11"])
C("S7-12", S, "The default columns fit a 1,640 px window without scrolling",
  [REP, "Use a desktop browser window about 1,640 px wide with the sidebar open, in light mode.", DEFAULT_COLS] + ONE,
  OPEN2 + ["Narrow the window to about 1,500 px wide."],
  OPEN2_R[:1] + [["The report opens: every heading and value reads in full and there is no sideways scrollbar."],
             ["The table scrolls sideways, with Subtotal held at the right."]],
  ["S7-R12", "S7-R24", "S7-N1"], pics=fig(3))
C("S7-13", S, "An optional column or the Location column makes the table scroll",
  [signin(PA, FULL, where="at two locations, § Location-A and § Location-B"),
   "Use a desktop browser window about 1,640 px wide with the sidebar open, in light mode.", DEFAULT_COLS] + ONE,
  OPEN2 + [COLSEL, "Turn on Jobs.", "Turn off Jobs.", CLOSE, LOC_CHIP, 'Click "All locations".', CLOSE],
  OPEN2_R + [["The Column Selection list opens."], ["The table now scrolls sideways; Subtotal stays in view."],
             ["The sideways scrollbar goes."], ["The list closes."], ["The Location panel opens."], ["Both locations are selected."],
             ["The Location column shows and the table scrolls sideways; Subtotal stays in view."]],
  ["S7-N1"], pics=fig(30, 31))
C("S7-14", S, "Text and numbers sort ascending first, figures descending first",
  [REP, DESK, techs("Ana", "Ben"), cust(),
   wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="300.00", parts=""), clocked(("Ben", "1.00"), line="Line 2"), complete("Line 2")],
  OPEN2 + [hdr("Subtotal"), hdr("Subtotal"), hdr("Technician")],
  OPEN2_R + [["§ Ben ($300.00) is above § Ana ($100.00): figures start highest first."],
             ["§ Ana is now above § Ben: the second click reverses."],
             ["§ Ana is above § Ben: names start A to Z."]],
  ["S7-R13", "S7-R16"], pics=fig(32, 33))
C("S7-15", S, "The report opens sorted by Technician A to Z",
  [REP, DESK, FRESH, techs("Zoe", "Ana"), cust(),
   wo(est="1.00", labor="100.00", parts=""), clocked(("Zoe", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00"), line="Line 2"), complete("Line 2")],
  OPEN2,
  OPEN2_R[:1] + [["§ Ana is above § Zoe and the Technician header shows the up arrow."]],
  ["S7-R14"], pics=fig(3))
C("S7-16", S, "Unassigned and Deleted technician stay on top whatever the sort",
  [REP, DESK, techs("Ana", "Dan"), cust(),
   wo(est="1.00", labor="500.00", parts=""), clocked(("Ana", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="10.00", parts=""), '"§ Line 2" is assigned to nobody and nobody clocked it.',
   complete("Line 2"),
   wo(num="3", line="Line 3", est="1.00", labor="20.00", parts=""), clocked(("Dan", "1.00"), line="Line 3"), complete("Line 3"),
   "After that work, the staff record of § Dan was deleted (Settings → Staff, Delete)."],
  OPEN2 + [hdr("Subtotal"), hdr("Subtotal"), hdr("Technician"), hdr("Technician")],
  OPEN2_R + [["Unassigned is first and Deleted technician second, then § Ana."], ["Unassigned is still first and Deleted technician second."],
             ["Unassigned first, Deleted technician second."], ["Unassigned first, Deleted technician second, even with names Z to A."]],
  ["S7-R15"], pics=fig(32))
C("S7-17", S, "A line column sorts lines inside each technician only",
  [REP, DESK, techs("Ana", "Ben"), cust(name="Zeta Co"), cust(name="Alpha Co"),
   wo(est="1.00", labor="100.00", parts="", customer="Zeta Co"), clocked(("Ana", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts="", customer="Alpha Co"), clocked(("Ana", "1.00"), line="Line 2"),
   complete("Line 2"),
   wo(num="3", line="Line 3", est="1.00", labor="100.00", parts="", customer="Alpha Co"), clocked(("Ben", "1.00"), line="Line 3"),
   complete("Line 3")],
  OPEN2 + ["Click the chevron in the column header row.", hdr("Customer")],
  OPEN2_R + [["Every technician is expanded."],
             ['Under § Ana, the "§ Alpha Co" line is above the "§ Zeta Co" line.', "The technicians stay A to Z: § Ana, then § Ben."]],
  ["S7-R17"])
C("S7-18", S, "A figure column sorts lines inside each technician too",
  [REP, DESK, techs("Ana"), cust(),
   wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="300.00", parts=""), clocked(("Ana", "1.00"), line="Line 2"), complete("Line 2")],
  OPEN2 + [expand("Ana"), hdr("Subtotal")],
  OPEN2_R + [["§ Ana's lines show."], ['Under § Ana, "§ Line 2" ($300.00) is above "§ Line 1" ($100.00).']],
  ["S7-R18"])
C("S7-19", S, "Names sort ignoring capitals and accents",
  [REP, DESK, techs("eve", "Émile", "Emma"), cust(),
   "Each of the three technicians clocked into a counted line of their own today " + CLOCK_HOW + ", marked Complete today."],
  OPEN2 + [hdr("Technician"), hdr("Technician")],
  OPEN2_R + [["Z to A: § eve, § Emma, § Émile."], ["A to Z: § Émile, § Emma, § eve."]],
  ["S7-R19"])
C("S7-20", S, "Dates sort by the day shown",
  [REP, DESK, "Prepare this case over two days.", MIDDAY, techs("Ana"), cust(),
   'Have two work orders for "§ Customer" with one approved line each that § Ana clocked into ' + CLOCK_HOW + ': "§ Line 1" marked '
   'Complete yesterday and "§ Line 2" marked Complete today.'],
  OPEN2 + [expand("Ana"), hdr("Date")],
  OPEN2_R + [["§ Ana's lines show."], ['"§ Line 1" (yesterday) is above "§ Line 2" (today): oldest day first.']],
  ["S7-R19"])
C("S7-21", S, "Numbers sort by the number after the location prefix",
  [signin(PA, FULL, where="at two locations, § Location-A and § Location-B, whose work order prefixes differ (for example S2 and S3)"),
   DESK, techs("Ana"), cust(),
   "Have a work order at § Location-A whose number has the larger number part (for example S2-10000) and one at § Location-B with the "
   "smaller (for example S3-9999), each with one approved line that § Ana clocked into " + CLOCK_HOW + ", marked Complete today.",
   "Make sure both locations are selected on the Location chip."],
  OPEN2 + [expand("Ana"), hdr("Work Order")],
  OPEN2_R + [["§ Ana's lines show."],
             ["The line with the smaller number part (for example S3-9999) is above the larger (for example S2-10000): the prefix does not "
              "change the order."]],
  ["S7-R20"], pics=fig(33))
C("S7-22", S, "Shorter numbers sort before longer ones",
  [REP, DESK, techs("Ana"), cust(),
   "Have two work orders at this location whose number parts have four and five digits (for example S2-9999 and S2-10000), each with "
   "one approved line that § Ana clocked into " + CLOCK_HOW + ", marked Complete today."],
  OPEN2 + [expand("Ana"), hdr("Work Order")],
  OPEN2_R + [["§ Ana's lines show."], ["The line with the four-digit number (for example S2-9999) is above the five-digit one (for example S2-10000)."]],
  ["S7-R20"])
C("S7-23", S, "Empty values sort last both ways",
  [REP, DESK, techs("Ana", "Ben"), cust(),
   wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), assigned("Ben", line="Line 2"), complete("Line 2")],
  OPEN2 + [hdr("ELR"), hdr("ELR")],
  OPEN2_R + [["§ Ana ($100.00/hr) is above § Ben (dash)."], ["§ Ana is still above § Ben: the dash stays last."]],
  ["S7-R21"])
C("S7-24", S, "Ties fall back to the technician name",
  [REP, DESK, techs("Ana", "Ben"), cust(),
   wo(est="1.00", labor="100.00", parts=""), clocked(("Ben", "1.00")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00"), line="Line 2"), complete("Line 2")],
  OPEN2 + [hdr("Subtotal")],
  OPEN2_R + [["Both read $100.00, and § Ana is above § Ben."]],
  ["S7-R21"])
C("S7-25", S, "Column choice, sort and tab are remembered but other filters are not",
  [REP, DESK] + ONE + [invoiced("1")],
  OPEN2 + [COLSEL, "Turn off Customer.", CLOSE, hdr("Subtotal"), INV_TAB, DATE_CHIP, 'Click "Last month".', "Open Work Orders from the top menu.",
           MENU, OPEN],
  OPEN2_R + [["The Column Selection list opens."], ["Customer is hidden."], ["The list closes."], ["The table sorts by Subtotal."],
             ["The Invoiced tab shows."], ["The Date panel opens."], ["The report shows last month."], ["Work Orders opens."],
             ["The Reports menu opens."],
             ["The report opens on Invoiced, sorted by Subtotal, with Customer hidden.", 'Date is back on "This month".']],
  ["S7-R22"])
C("S7-26", S, "Spare width goes to Customer first, up to about 28 characters",
  [REP, WIDE, DEFAULT_COLS, techs("Ana"),
   'Have a customer "§ Customer Name Of 28 Letters" and work order 1 for it with one approved line, "§ A Very Long Work Order Line '
   'Description For Testing Widths": Estimated time 1.00 hours, labor $100.00, no parts, that § Ana clocked into for exactly 1.00 hour '
   "today " + CLOCK_HOW + ", marked Complete today."],
  OPEN2 + [expand("Ana"), "Narrow the window to about 1,640 px wide."],
  OPEN2_R + [["The customer name reads in full (Customer is about 28 characters wide). WO Line takes the rest of the width."],
             ["Customer narrows back and the name ends in an ellipsis; the table still has no sideways scrollbar."]],
  ["S7-R23", "S7-R24"], pics=fig(34))
C("S7-27", S, "With WO Line hidden Customer does not grow",
  [REP, WIDE, DEFAULT_COLS, techs("Ana"),
   'Have a customer "§ Customer Name Of 28 Letters" and work order 1 for it with one approved line, Estimated time 1.00 hours, labor '
   "$100.00, no parts, that § Ana clocked into for exactly 1.00 hour today " + CLOCK_HOW + ", marked Complete today."],
  OPEN2 + [expand("Ana"), COLSEL, "Turn off WO Line.", CLOSE],
  OPEN2_R + [["The customer name reads in full."], ["The Column Selection list opens."], ["WO Line disappears."],
             ["Customer narrows to its narrowest width and the name ends in an ellipsis; the freed width spreads across the other "
              "columns."]],
  ["S7-R25"])
