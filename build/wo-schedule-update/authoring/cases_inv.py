"""What must not change (Rule 96 invariant set): status colors, line assignment rules and logged time (PRD §1), color never on estimates, invoices,
the customer portal or reports (PRD Out of Scope), and SV-9529's line rule for a lead changed on the Schedule."""
from wsr_lib import C, fig, NOT_TESTABLE, PO_HOLD
from common import *

S = "INV"
OL = [OPEN_WO, CLICK_ALL, LIST, SEARCH]
OL_R = [["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."], ['Only the work order of "§ Customer" is listed.']]
OPEN_WO_PAGE = 'Open the work order of "§ Customer".'

C("INV-01", S, "A work order's color never shows on its estimate or invoice",
  [WO_EDIT, WIDE, cust(), techs("A"), wo("colored Red (set with Change color)", lead="A", status="Invoiced")],
  [OPEN_WO_PAGE, "Open the work order's estimate for printing.", "Open the work order's invoice for printing."],
  [["The work order opens."], ["The estimate shows no red stripe, tint or color name."], ["The invoice shows no red stripe, tint or color name."]],
  ["OOS-DOCS"])
C("INV-02", S, "A work order's color never shows in the customer portal",
  [WO_EDIT, WIDE, cust(), techs("A"), wo("colored Purple (set with Change color), shared with the customer portal", lead="A"),
   'Have the customer portal invitation for "§ Customer" accepted, so you can open the portal as that customer.'],
  ["Open the customer portal as § Customer.", "Open the work order in the portal."],
  [["The portal opens."], ["The work order shows no purple stripe, tint or color name."]],
  ["OOS-DOCS"])
C("INV-03", S, "A work order's color never shows in reports",
  [WO_EDIT, WIDE, cust(), techs("A"), wo("colored Green (set with Change color)", lead="A", status="Invoiced")],
  ['Open the Sales By Customer report for the period that holds the work order\'s invoice.'],
  [['The row for "§ Customer" shows no green stripe, tint or color name.']],
  ["OOS-DOCS"])
C("INV-04", S, "Changing a work order's color leaves its status badge color alone",
  [WO_EDIT, WIDE, cust(), techs("A"), wo(lead="A", status="In Progress")],
  OL + ["Look at the color of the row's status badge.", ROW_MENU, CHANGE_COLOR, "Click Red.", SAVE],
  OL_R + [["The status badge reads In Progress in its usual status color."], ["The row's menu opens."], ['The "Change color" dialog opens.'],
          ["Red carries the check."],
          ["The row shows a red stripe.", "The status badge still reads In Progress in the same color it had in step 5."]],
  ["BC-STAY"])
C("INV-05", S, "A lead changed on the Schedule moves lines like any other lead change",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B", "C"),
   'Have a work order for "§ Customer" in Approved status, led by "§ Tech A", with three approved lines: "§ Line 1" with no technician of its own, '
   '"§ Line 2" assigned to "§ Tech C", and "§ Line 3" assigned to "§ Tech A".',
   "Have a shift for § Tech A on this work order tomorrow at 12:00 noon, booked for the entire work order."],
  [SCHED, "Go to tomorrow with the forward arrow next to Today.", "Drag § Tech A's shift onto § Tech B's row.", "Click Reassign.", OPEN_WO_PAGE,
   "Look at the technician on each line."],
  [["The Schedule opens."], ["Tomorrow shows."], ['The "Reassign shift" card opens.'], ['"§ Tech B is now the lead technician." shows.'],
   ['Lead Technician reads "§ Tech B".'],
   ["§ Line 1 (no technician of its own) and § Line 3 (which followed the old lead) now show § Tech B.", "§ Line 2 still shows § Tech C."]],
  ["S6-R8", "BC-STAY"], ticket="SV-9529")
C("INV-06", S, "Moving shifts to a new lead leaves logged time with the technician who logged it",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A", status="In Progress"),
   'Have 1.5 hours of labor logged by § Tech A on "§ Line 1".', "Have a shift for § Tech A on this work order tomorrow at 12:00 noon, booked for the entire work order."],
  [OPEN_WO_PAGE, "Look at the logged time on § Line 1.", 'Change Lead Technician to "§ Tech B".', "Click Move shifts.", "Look at the logged time on § Line 1."],
  [["The work order opens."], ["§ Line 1 shows 1.5 hours logged by § Tech A."], ['A question "Move upcoming shifts to § Tech B?" opens.'],
   ['A toast reads "Moved 1 upcoming shift to § Tech B."'],
   ["§ Line 1 still shows 1.5 hours logged by § Tech A, as in step 2.", "The work order's status is still In Progress."]],
  ["BC-STAY", "S6-R14"])

NOT_TESTABLE["AH-1"] = ("what ShopView sends to AccountingHub is not shown on any screen of either app; checking that colors, names, order, the Sync "
                        "setting, shifts, lead changes and line technicians are not sent needs the integration's own records. For the developers' or "
                        "the automation owner's check.")
NOT_TESTABLE["KD-NOPHONE"] = "a scope statement (v1 is desktop and tablet web only; no phone layout is built), so there is no behaviour to check."

# ---- Rule 147 (14 Dec 2026): the color on the other places a work order shows --------------------------------------------------
C("INV-07", S, "A work order's color never shows on its Print Work Order page",
  [WO_EDIT, WIDE, cust(), techs("A"), wo("colored Red (set with Change color)", lead="A")],
  [OPEN_WO_PAGE, "Click the ⋮ menu at the top right of the work order.", "Click Print Work Order."],
  [["The work order opens."], ["The menu opens."], ["The printout shows no red stripe, tint or color name."]],
  ["JTBD-1", "OOS-DOCS"], marker=PO_HOLD(10), held=True)
C("INV-08", S, "The work order screen of a colored work order shows no color",
  [WO_EDIT, WIDE, cust(), techs("A"), wo("colored Red (set with Change color)", lead="A")],
  [OPEN_WO_PAGE],
  [["The work order opens.", "The work order screen shows no red stripe, tint or color name."]],
  ["JTBD-1"], marker=PO_HOLD(10), held=True)
