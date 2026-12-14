"""What must not change - invariants and related reports (epic SV-12778)."""
from tp_lib import C, fig, PRE_REL
from common import *

S = "INV"
SAME = ("Open both pages in one sitting, as this same user at this same location, with the same browser time zone and the same "
        "dates, and screenshot both.")
SHOT = "Take a screenshot of the report and keep both screenshots together."
SHOT_R = ["Both screenshots are saved for the record."]
CREDIT_WO = [techs("Ana"), cust(), wo(est="2.00", labor="300.00", parts="100.00"), clocked(("Ana", "2.00")), complete(), invoiced("1")]

C("INV-01", S, "Opening and exporting the report changes no work order or timesheet",
  [REP_ALL, DESK] + CREDIT_WO + ["Screenshot work order 1's Finance page and § Ana's record in Reports → Timesheet Activities."],
  OPEN2 + [MORE, 'Click "Download Expanded View (CSV)".', "Open work order 1's Finance page.", "Open Reports → Timesheet Activities."],
  OPEN2_R + [["The menu opens."], ["A CSV downloads."], ["Work order 1's status, totals and invoice match the screenshot."],
             ["§ Ana's clock record matches the screenshot."]],
  ["RO"])
# INV-02..06 (QA lead 14 Dec 2026, Rule 151 amendment): the "before" pictures were taken on staging by us on 14 Dec 2026 (build v26.50.1-d05a5e0),
# before this feature reached staging, and are attached; the tester compares the report after the deploy with them (same user, location,
# time zones and dates, Rule 141). Record: staging-before-2026-12-14/BEFORE-STATE.md. TMS folder "To be Run On Staging".
STG = "build/technician-production/staging-before-2026-12-14/"
def parts(key, name, n): return [f"{STG}{key}-before-{name.replace(' ', '-')}-part{i:02d}.png" for i in range(1, n + 1)]
STG_PRE = [signin(PA, FULL, FIN, WOV, CUSV, where="at Staging Heavy Duty - 9919, on staging, after this feature is deployed to staging"),
           DESK,
           "Set your computer's time zone to Mountain Time (America/Edmonton), the time zone of Staging Heavy Duty - 9919."]
STG_PIC = ("The attached pictures show {r} on staging on 14 Dec 2026, before this feature was deployed there: location Staging Heavy "
           "Duty - 9919, dates November 1, 2026 to November 30, 2026, every other filter as the report opens. Read them top to bottom; "
           "together they show every row and the totals.")
SHOT1 = "Take a screenshot of the report."
SHOT1_R = ["The screenshot is saved for the record."]
NOV = "Set its date to November 1, 2026 to November 30, 2026."
for n, (rep, extra, k) in enumerate([("Technician Efficiency", "Its rows, figures and totals", 2),
                                     ("Sales By Customer", "Its rows, figures and totals", 3),
                                     ("Technician Utilization", "Its rows, figures and totals", 2),
                                     ("Sales By Representative", "Its rows, figures and totals", 2)], start=2):
    C(f"INV-0{n}", S, f"{rep} shows the same figures once the feature is on staging",
      STG_PRE + [STG_PIC.format(r=rep)],
      [MENU, f"Click {rep}.", NOV, "Open the attached pictures side by side with the report.", SHOT1],
      [["The Reports menu opens."], [f"{rep} opens."], [f"{rep} shows November 1, 2026 to November 30, 2026."],
       [f"{extra} match the attached pictures, row for row."], SHOT1_R],
      ["NO-OTHER", "RO"], pics=parts(f"INV-0{n}", rep, k))
C("INV-06", S, "Timesheet Activities shows the same records once the feature is on staging",
  STG_PRE + [STG_PIC.format(r="Reports → Timesheet Activities")],
  [MENU, "Click Timesheet Activities.", "Set its Date Range to November 1, 2026 to November 30, 2026.",
   "Open the attached pictures side by side with the report.", SHOT1],
  [["The Reports menu opens."], ["Timesheet Activities opens."], ["Timesheet Activities shows November 1, 2026 to November 30, 2026."],
   ["Its rows and totals match the attached pictures, row for row."], SHOT1_R],
  ["NO-OTHER", "RO"], pics=parts("INV-06", "Timesheet Activities", 3))
C("INV-07", S, "Tech time with clocked lines only matches Technician Efficiency's hours",
  [REP_ALL, DESK, SAME, techs("Ana"), cust(),
   wo(est="2.00", labor="200.00", parts="", extra="Tech time 1.80 hours"), clocked(("Ana", "1.60")), complete()],
  OPEN2 + [HOURS_CHIP, 'Click "Tech time".', LINES_CHIP, 'Click "Clocked lines only".', MENU, "Click Technician Efficiency."],
  OPEN2_R + [["The Hours panel opens."], ["§ Ana's Tech Hrs reads 1.80."], ["The Lines panel opens."],
             ["§ Ana reads Tech Hrs 1.80 and Clocked Hrs 1.60."], ["The Reports menu opens."],
             ["On Technician Efficiency, with the same dates and its Completed choice, § Ana's hours match: 1.80 and 1.60, within 0.01 "
              "per line."]],
  ["REL-TE"])
C("INV-08", S, "ELR matches Service Advisor Analysis for the same work",
  [REP_ALL, DESK, SAME, techs("Ana"), cust(),
   wo(est="2.00", labor="300.00", parts="", extra="with a service advisor set"), clocked(("Ana", "1.50")), complete(), invoiced("1")],
  OPEN2 + [INV_TAB, MENU, "Click Service Advisor Analysis."],
  OPEN2_R + [["The Invoiced tab shows § Ana's ELR $200.00/hr (300.00 ÷ 1.50)."], ["The Reports menu opens."],
             ["Service Advisor Analysis shows the same ELR, $200.00/hr, for this work: labor per clocked hour."]],
  ["REL-SAA"])
C("INV-09", S, "Sales takes off credits and supplies that this report leaves out",
  [REP_ALL, DESK, SAME] + CREDIT_WO + ["Work order 1 also carries $15.00 of shop supplies.",
   'Have a $40.00 credit memo issued today for "§ Customer" against work order 1\'s invoice.'],
  OPEN2 + [INV_TAB, MENU, "Click Sales."],
  OPEN2_R + [["The Invoiced tab shows § Ana's Subtotal $400.00 (labor $300.00 plus parts $100.00)."], ["The Reports menu opens."],
             ["Sales for today shows this work with the $40.00 credit taken off and the $15.00 of shop supplies in its Subtotal; "
              "Technician Production's $400.00 does not change."]],
  ["REL-SALES"])
C("INV-10", S, "Technician Utilization dates clock time by the day it was clocked",
  [REP_ALL, DESK, SAME, "Prepare this case over two days.", MIDDAY, techs("Ana"), cust(), wo(est="2.00", labor="200.00", parts=""),
   '§ Ana clocked into "§ Line 1" for exactly 2.00 hours yesterday ' + CLOCK_HOW + ", and 1.00 hour of internal shop time yesterday.",
   complete()],
  OPEN2 + [MENU, "Click Technician Utilization.", 'Set its date to "Yesterday".'],
  OPEN2_R[:1] + [["Technician Production opens and shows \"§ Line 1\" under § Ana today (its completion date) with Clocked Hrs 2.00."],
             ["The Reports menu opens."], ["Technician Utilization opens."],
             ["Technician Utilization counts § Ana's 3.00 clocked hours (line plus shop time) on yesterday."]],
  ["REL-SBE"])
C("INV-11", S, "Estimated Hrs read the same line estimate as Technician Efficiency",
  [REP_ALL, DESK, SAME, techs("Ana"), cust(), wo(est="2.50", labor="250.00", parts=""), clocked(("Ana", "2.00")), complete()],
  OPEN2 + [MENU, "Click Technician Efficiency."],
  OPEN2_R[:1] + [["Technician Production opens. § Ana's Estimated Hrs reads 2.50."], ["The Reports menu opens."],
             ["On Technician Efficiency, with the same dates and its Completed choice, § Ana's estimated hours also read 2.50."]],
  ["REL-EST"])
