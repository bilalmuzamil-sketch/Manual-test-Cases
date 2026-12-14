"""Story 11 - My Timesheets summary card (SV-14146)."""
from tp_lib import C, fig
from common import *

S = "S11"
def me(*perms, lacks=None):
    p = (" with " + join(list(perms))) if perms else ""
    l = f", without {lacks}" if lacks else ""
    return (f'Sign in as "§ Ana", a technician at this location whose staff record has Time Clock on, whose role has {join(list(perms))}'
            if perms else 'Sign in as "§ Ana", a technician at this location whose staff record has Time Clock on') + l + "."
ME_FULL = me(FULL)
PROFILE = "Click your name at the top right."
MTS = "Click My Timesheets."
OPEN_MTS = [PROFILE, MTS]
OPEN_MTS_R = [["The profile menu opens."], ["My Timesheets opens."]]
CUS = cust()
MY_LINE = [CUS, wo(est="2.00", labor="200.00", parts="", extra="Tech time 1.50 hours"), clocked(("Ana", "2.25")), complete()]

C("S11-01", S, "A summary card with three sections sits above the table",
  [ME_FULL, DESK] + MY_LINE,
  OPEN_MTS,
  OPEN_MTS_R[:1] + [["Under the title and the Date Range chip, above the table, one card shows three sections in this order: "
                     '"Clocked Hours", "Completed Hours", "Invoiced Hours".',
                     "Each section has a bold heading over rows with the label on the left and the figure on the right.",
                     'Completed Hours and Invoiced Hours each have two rows, "Tech Time" then "Estimated Time".']],
  ["S11-R1", "S11-R2", "S11-R9"], pics=fig(55))
C("S11-02", S, "WO Hours counts only time clocked on work orders",
  [ME_FULL, DESK] + MY_LINE + ["§ Ana also clocked 1.00 hour of internal shop time today (Clock In on an internal activity)."],
  OPEN_MTS,
  OPEN_MTS_R[:1] + [['Clocked Hours shows one row, "WO Hours", reading 2.25. The 1.00 hour of internal time is not in it.']],
  ["S11-R3"], pics=fig(55))
C("S11-03", S, "WO Hours equals the WO Hours of the table's Totals row",
  [ME_FULL, DESK] + MY_LINE,
  OPEN_MTS,
  OPEN_MTS_R[:1] + [["The card's WO Hours and the Totals row's WO Hours both read 2.25."]],
  ["S11-R4"], pics=fig(55, 56))
C("S11-04", S, "The Totals row covers the whole range before every row loads",
  [ME_FULL, DESK, "§ Ana has more clock records this month than fit on the first screen of the table (for example 60), some on work "
   "orders and some internal, " + CLOCK_HOW + "."],
  OPEN_MTS + ["Before scrolling, read the Totals row.", "Scroll to the bottom of the table so every row loads."],
  OPEN_MTS_R + [["Totals shows WO Hours, Internal Hours and Total Hours for the whole month. Total Hours equals WO Hours plus Internal "
                 "Hours. The card's WO Hours equals the Totals WO Hours."],
                ["The Totals figures do not change as more rows load."]],
  ["S11-R5", "S11-R4", "KD-MTS-TOTALS"], pics=fig(56))
C("S11-05", S, "Completed Hours matches Technician Production's Completed tab",
  [me(PA, FULL), DESK] + MY_LINE + ["Make sure Technician Production is set to this location only and Lines \"All lines\"."],
  OPEN_MTS + [MENU, OPEN, TECH_CHIP, only("Ana"), CLOSE, HOURS_CHIP, 'Click "Tech time".'],
  OPEN_MTS_R + [["Completed Hours reads Tech Time 1.50 and Estimated Time 2.00."], ["Technician Production opens on Completed."],
                ["The Technician panel opens."], ["Only § Ana is selected."], ["§ Ana's Estimated Hrs reads 2.00, as on the card."],
                ["The Hours panel opens."], ["§ Ana's Tech Hrs reads 1.50, as on the card."]],
  ["S11-R6", "S11-R9"])
C("S11-06", S, "Invoiced Hours matches Technician Production's Invoiced tab",
  [me(PA, FULL), DESK] + MY_LINE + [invoiced("1"), "Make sure Technician Production is set to this location only and Lines \"All lines\"."],
  OPEN_MTS + [MENU, OPEN, INV_TAB],
  OPEN_MTS_R + [["Invoiced Hours reads Tech Time 1.50 and Estimated Time 2.00."], ["Technician Production opens."],
                ["On Invoiced, § Ana's Estimated Hrs reads 2.00, as on the card."]],
  ["S11-R7"])
C("S11-07", S, "A Tech view user sees only Tech Time rows",
  [me(TECHV), DESK] + MY_LINE,
  OPEN_MTS,
  OPEN_MTS_R[:1] + [['Completed Hours and Invoiced Hours each show one row, "Tech Time". There is no "Estimated Time" row.']],
  ["S11-R8"], pics=fig(59))
C("S11-08", S, "Every figure has two decimals and zero reads 0.00",
  [ME_FULL, DESK] + MY_LINE + ["Work order 1 is not invoiced."],
  OPEN_MTS,
  OPEN_MTS_R[:1] + [["Every figure has two decimals.", 'Invoiced Hours reads "0.00" on both rows, never blank.']],
  ["S11-R10"])
C("S11-09", S, "Changing the Date Range updates every figure",
  [ME_FULL, DESK] + MY_LINE + ["§ Ana has no clocked, completed or invoiced work last month."],
  OPEN_MTS + ["Click the Date Range chip.", 'Click "Last month".'],
  OPEN_MTS_R + [["The Date Range panel opens."], ['Every figure on the card now reads "0.00".']],
  ["S11-R11"])
C("S11-10", S, "The card shows hours only and nothing on it can be clicked",
  [ME_FULL, DESK] + MY_LINE,
  OPEN_MTS + ["Hover over each heading and figure on the card.", "Click each heading and figure on the card."],
  OPEN_MTS_R[:1] + [["The card shows hours only: no dollars, icons or captions."], ["No tooltip shows."], ["Nothing opens."]],
  ["S11-R12", "OOS-MTS"], pics=fig(55))
C("S11-11", S, "The card shows a placeholder while loading, never old figures",
  [ME_FULL, DESK] + MY_LINE + ["§ Ana has no clocked, completed or invoiced work last month."],
  OPEN_MTS + ["Click the Date Range chip.", 'Click "Last month".'],
  OPEN_MTS_R + [["The Date Range panel opens."],
                ["While the figures load each shows a loading placeholder; this month's figures never show for last month."]],
  ["S11-R13"])
C("S11-12", S, "On a phone the card sections stack with dividers",
  [ME_FULL, "Use a phone, or a browser window about 390 px wide."] + MY_LINE,
  OPEN_MTS,
  OPEN_MTS_R[:1] + [["The three sections stack top to bottom with a divider line between them."]],
  ["S11-R14"], pics=fig(58))
C("S11-13", S, "The card shows only the user's own hours and share",
  [ME_FULL, DESK, techs("Ben"), CUS, wo(line="Replace brake pads", parts=""),
   clocked(("Ana", "2.00"), ("Ben", "1.00"), line="Replace brake pads"), complete("Replace brake pads"),
   wo(num="2", line="Line 2", est="4.00", labor="400.00", parts=""), clocked(("Ben", "4.00"), line="Line 2"), complete("Line 2")],
  OPEN_MTS,
  OPEN_MTS_R[:1] + [["WO Hours reads 2.00 and Completed Estimated Time reads 2.00: § Ana's share of the shared line only.",
                     "None of § Ben's hours are on the card."]],
  ["S11-R15", "S11-E2"])
C("S11-14", S, "Without a Work Orders view mode only Clocked Hours shows",
  [me(lacks=f"{FULL} and {TECHV}"), DESK] + MY_LINE,
  OPEN_MTS,
  OPEN_MTS_R[:1] + [['The card shows the "Clocked Hours" section only.']],
  ["S11-N1"])
C("S11-15", S, "A user with no staff record here sees every figure as 0.00",
  ["Sign in as a user who can open My Timesheets here but has no staff record at this organization (for example a ShopView "
   "support user in Account Access Mode).", DESK],
  OPEN_MTS,
  OPEN_MTS_R[:1] + [['Every figure on the card reads "0.00".']],
  ["S11-N2"])
C("S11-16", S, "A Custom range without both dates shows no card",
  [ME_FULL, DESK] + MY_LINE,
  OPEN_MTS + ["Click the Date Range chip.", 'Click "Custom".', "Pick only a start date."],
  OPEN_MTS_R + [["The Date Range panel opens."], ["The calendar for a custom range shows."],
                ["The card is not shown, and the table shows no rows."]],
  ["S11-N3"])
C("S11-17", S, "A user without Time Clock cannot open My Timesheets",
  ['Sign in as a user whose staff record has Time Clock off.', DESK],
  [PROFILE],
  [["The profile menu has no My Timesheets."]],
  ["S11-N4", "KD-TIMECLOCK"])
C("S11-18", S, "A clock-in never clocked out is listed but not counted",
  [ME_FULL, DESK] + MY_LINE + ['§ Ana is also clocked into "§ Line 1" now and has not clocked out.'],
  OPEN_MTS,
  OPEN_MTS_R[:1] + [["The running clock-in is listed in the table.",
                     "WO Hours on the card and in the Totals row still read 2.25: the running clock-in is not counted."]],
  ["S11-E1"])
C("S11-19", S, "Switching location from My Timesheets goes to Work Orders",
  [me(FULL) .replace("at this location", "at two locations, § Location-A and § Location-B"), DESK],
  OPEN_MTS + ["Switch to § Location-B in the top bar."],
  OPEN_MTS_R + [["Work Orders opens at § Location-B; My Timesheets is not shown with § Location-B's figures."]],
  ["S11-E3"])
