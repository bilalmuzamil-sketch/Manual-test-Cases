"""Story 3 - Invoiced and Completed tabs (SV-13756)."""
from tp_lib import C, fig, PO_HOLD
from common import *

S = "S3"
DAY_BEFORE = "Prepare this case at least one day before you run it: the steps below compare yesterday with today."
LINK_NOTE = "Use a second browser (or a private window) that has never opened Technician Production, to open copied links."

C("S3-01", S, "The Invoiced and Completed tabs sit at the left of the filter row",
  [REP, DESK],
  OPEN2,
  [["The Reports menu opens."],
   ['Two tabs, "Invoiced" then "Completed", sit at the left end of the filter row, under the title and above the table.',
    "The filter chips sit on the same row, to the right of the tabs."]],
  ["S3-R1", "S5-R1"], pics=fig(5))
C("S3-02", S, "The tab labels are not in capitals and the active one is blue, underlined",
  [REP, DESK, "Have Work Orders open in a second browser tab, to compare its tabs."],
  OPEN2 + [INV_TAB],
  OPEN2_R + [['The tabs read "Invoiced" and "Completed" with only the first letter in capitals, the same lettering as the Work Orders tabs.',
              "Invoiced is now active: its label is blue, the same blue as an active Work Orders tab, with a thin blue underline exactly as "
              "wide as the word.", "Completed is no longer blue or underlined."]],
  ["S3-R2"], pics=fig(5, 6))
C("S3-03", S, "Invoiced counts only Invoiced or Paid work orders",
  [REP, DESK, techs("Ana"), cust(),
   wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")), complete(), invoiced("1"),
   wo(num="2", line="Line 2", est="2.00", labor="200.00", parts=""), clocked(("Ana", "2.00"), line="Line 2"), complete("Line 2"),
   "Work order 2 is invoiced and paid in full today (status Paid).",
   wo(num="3", line="Line 3", est="4.00", labor="400.00", parts=""), clocked(("Ana", "4.00"), line="Line 3"), complete("Line 3"),
   "Work order 3 is not invoiced (status Approved or In Progress)."],
  OPEN2 + [INV_TAB, expand("Ana")],
  OPEN2_R + [["The Invoiced tab shows.", "§ Ana's Estimated Hrs reads 3.00 and Labor Invoiced $300.00 (work orders 1 and 2 only)."],
             ["Two lines show under § Ana: § Line 1 and § Line 2, each dated today (the invoice date).", "§ Line 3 is not listed."]],
  ["S3-R3", "S3-N4"], pics=fig(6))
C("S3-04", S, "Completed counts a Complete line on its completion date, invoiced or not",
  [REP, DESK, techs("Ana"), cust(), wo(est="2.00", labor="200.00", parts=""), clocked(("Ana", "2.00")), complete(),
   "Work order 1 is not invoiced."],
  OPEN2 + [expand("Ana"), INV_TAB],
  OPEN2_R + [['"§ Line 1" shows under § Ana, dated today, with Labor Earned $200.00.'],
             ["The Invoiced tab shows no § Ana row: the work order is not invoiced."]],
  ["S3-R4", "S3-N4"], pics=fig(5, 7))
C("S3-05", S, "Completed counts lines never marked Complete on the invoice date",
  [REP, DESK, DAY_BEFORE, MIDDAY, techs("Ana"), cust(),
   'Have work order 1 for "§ Customer" with two approved lines: "§ Line 1" (Estimated time 1.00 hours, labor $100.00) marked Complete '
   'yesterday, and "§ Line 2" (Estimated time 2.00 hours, labor $200.00) never marked Complete.',
   'Yesterday § Ana clocked into each line for exactly the line\'s Estimated time ' + CLOCK_HOW + ".",
   "Work order 1 is invoiced today (status Invoiced)."],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['"§ Line 1" is dated yesterday (its completion date).', '"§ Line 2" is dated today (the invoice date).']],
  ["S3-R5", "S3-E1"], pics=fig(7, 8))
C("S3-06", S, "A Complete line invoiced later counts once, on its completion date",
  [REP, DESK, DAY_BEFORE, MIDDAY, techs("Ana"), cust(), wo(est="1.00", labor="100.00", parts=""),
   '§ Ana clocked into "§ Line 1" for exactly 1.00 hour yesterday ' + CLOCK_HOW + ".",
   '"§ Line 1" was marked Complete yesterday.', "Work order 1 is invoiced today (status Invoiced)."],
  OPEN2 + [DATE_CHIP, 'Click "Yesterday".', expand("Ana"), DATE_CHIP, 'Click "Today".'],
  OPEN2_R + [["The Date panel opens."], ["The report shows yesterday."],
             ['"§ Line 1" is listed once under § Ana, dated yesterday.'],
             ["The Date panel opens."],
             ["The report shows today.", '"§ Line 1" is not counted today: there is no § Ana row from this work order.']],
  ["S3-R6", "S3-E1"], pics=fig(7, 8))
C("S3-07", S, "Money headers read Invoiced or Earned while hours and Subtotal stay",
  [REP, DESK],
  OPEN2 + [INV_TAB],
  [["The Reports menu opens."],
   ['On Completed the money columns read "Labor Earned" and "Parts Earned"; the hours column reads "Estimated Hrs" and the last '
    'column "Subtotal".'],
   ['On Invoiced the money columns read "Labor Invoiced" and "Parts Invoiced".',
    'The hours column still reads "Estimated Hrs" and the last column still reads "Subtotal".']],
  ["S3-R7", "S3-R8", "OOS-HRSNAME"], pics=fig(5, 6))
C("S3-08", S, "A shared link opens on the tab it was copied from",
  [REP, DESK, LINK_NOTE],
  OPEN2 + [INV_TAB, "Copy the page link from the address bar.", "Paste the link into the second browser.", "Press Enter."],
  OPEN2_R + [["The Invoiced tab shows."], ["The link is copied."], ["The link is in the second browser's address bar."],
             ["Technician Production opens on the Invoiced tab."]],
  ["S3-R9"])
C("S3-09", S, "A tab in the link wins over the tab this browser remembers",
  [REP, DESK],
  OPEN2 + [INV_TAB, "Copy the page link from the address bar.", COM_TAB, "Paste the copied link into the address bar.", "Press Enter."],
  OPEN2_R + [["The Invoiced tab shows."], ["The link is copied."], ["The Completed tab shows; this browser now remembers Completed."],
             ["The copied link is in the address bar."], ["The report opens on the Invoiced tab, not the remembered Completed tab."]],
  ["S3-R9", "S3-R9a"])
C("S3-10", S, "A link with filters but no tab opens on Completed and is remembered",
  [REP, DESK],
  OPEN2 + [DATE_CHIP, 'Click "Last month".', "Copy the page link from the address bar.", INV_TAB,
           "Paste the copied link into the address bar.", "Press Enter.", "Open the Reports menu.", OPEN],
  OPEN2_R + [["The Date panel opens."], ['The report shows "Last month" on the Completed tab.'], ["The link is copied."],
             ["The Invoiced tab shows; this browser now remembers Invoiced."], ["The copied link is in the address bar."],
             ['The report opens on the Completed tab with Date "Last month".'], ["The Reports menu opens."],
             ["The report opens on the Completed tab: the tab the link opened on is now the remembered one."]],
  ["S3-R9", "S3-R9a", "KD-TABREMEMBER"])
C("S3-11", S, "Switching tabs is remembered in this browser at once",
  [REP, DESK],
  OPEN2 + [INV_TAB, "Open Work Orders from the top menu.", MENU, OPEN],
  OPEN2_R + [["The Invoiced tab shows."], ["Work Orders opens."], ["The Reports menu opens."],
             ["Technician Production opens on the Invoiced tab."]],
  ["S3-R9a", "S7-R22"])
C("S3-12", S, "A credit memo does not change the report on either tab",
  [REP, DESK, techs("Ana"), cust(), wo(est="2.00", labor="200.00", parts="50.00"), clocked(("Ana", "2.00")), complete(), invoiced("1"),
   'Have a $40.00 credit memo issued today for "§ Customer" against work order 1\'s invoice.'],
  OPEN2 + [INV_TAB],
  OPEN2_R[:1] + [["On Completed, § Ana's row reads Labor Earned $200.00, Parts Earned $50.00 and Subtotal $250.00: the credit is not taken off."],
                 ["On Invoiced, § Ana's row reads Labor Invoiced $200.00, Parts Invoiced $50.00 and Subtotal $250.00.",
                  "No Credits or Net column shows."]],
  ["S3-R10"])
C("S3-13", S, "Only a work order's latest invoice counts",
  [REP, DESK, techs("Ana"), cust(), wo(est="2.00", labor="200.00", parts=""), clocked(("Ana", "2.00")), complete(),
   "Work order 1 was invoiced, then reopened, its line labor changed to $260.00, then invoiced again today, so it has two invoices that "
   "are not void: the first for $200.00 labor and the latest for $260.00."],
  OPEN2 + [INV_TAB, expand("Ana")],
  OPEN2_R[:1] + [["On Completed, § Ana's Labor Earned reads $260.00."],
                 ["On Invoiced, § Ana's Labor Invoiced reads $260.00 (the latest invoice only, not $460.00)."],
                 ['"§ Line 1" is listed once, with the latest invoice\'s number and date.']],
  ["S3-R11"], marker=PO_HOLD(13), held=True)
C("S3-14", S, "A work order whose only invoice is void is not on Invoiced",
  [REP, DESK, techs("Ana"), cust(),
   'Have work order 1 for "§ Customer" with two approved lines: "§ Line 1" (Estimated time 1.00 hours, labor $100.00) marked Complete '
   'today, and "§ Line 2" (Estimated time 2.00 hours, labor $200.00) never marked Complete.',
   '§ Ana clocked into each line today for exactly the line\'s Estimated time ' + CLOCK_HOW + ".",
   "Work order 1 was invoiced today and that invoice was then voided; it has no other invoice."],
  OPEN2 + [expand("Ana"), INV_TAB],
  OPEN2_R + [['On Completed only "§ Line 1" (marked Complete) is listed; "§ Line 2" is not.'],
             ["The Invoiced tab shows no § Ana row from work order 1."]],
  ["S3-R12"])
C("S3-15", S, "A declined line never counts, even when it was clocked",
  [REP, DESK, techs("Ana"), cust(),
   'Have work order 1 for "§ Customer" with two lines: "§ Line 1" approved (Estimated time 1.00 hours, labor $100.00) and '
   '"§ Line 2" declined (Estimated time 3.00 hours, labor $300.00).',
   '§ Ana clocked into "§ Line 1" for exactly 1.00 hour and into "§ Line 2" for exactly 2.00 hours today ' + CLOCK_HOW + ".",
   complete(), invoiced("1")],
  OPEN2 + [expand("Ana"), INV_TAB],
  OPEN2_R + [["On Completed, § Ana reads Estimated Hrs 1.00, Clocked Hrs 1.00 and Labor Earned $100.00.", '"§ Line 2" is not listed.'],
             ["On Invoiced, § Ana reads Estimated Hrs 1.00, Clocked Hrs 1.00 and Labor Invoiced $100.00: the declined line adds no hours, "
              "no clocked time and no dollars."]],
  ["S3-N1"])
C("S3-16", S, "A part sale never counts on either tab",
  [REP, DESK, techs("Ana"), cust(), wo(est="1.00", labor="100.00", parts="20.00"), clocked(("Ana", "1.00")), complete(), invoiced("1"),
   'Have a part sale for "§ Customer" invoiced today for $500.00 of parts.'],
  OPEN2 + [INV_TAB],
  OPEN2_R[:1] + [["On Completed, § Ana's Parts Earned reads $20.00.", "No row carries the $500.00 part sale, not even Unassigned."],
                 ["On Invoiced, § Ana's Parts Invoiced reads $20.00.", "No row carries the $500.00 part sale."]],
  ["S3-N2"])
C("S3-17", S, "An unfinished line on an open work order is not on Completed",
  [REP, DESK, techs("Ana"), cust(),
   wo(est="2.00", labor="200.00", parts="", extra="not marked Complete, on a work order that is not invoiced"),
   clocked(("Ana", "2.00"))],
  OPEN2 + [expand("Ana")],
  OPEN2_R[:1] + [['If a § Ana row shows, "§ Line 1" is not among its lines; with no other work, there is no § Ana row.'],
                 ['"§ Line 1" is not listed.']],
  ["S3-N3"])
C("S3-18", S, "An internal work order never counts on either tab",
  [REP, DESK, techs("Ana"), cust(),
   'Have an internal work order with one approved line, "§ Line 1" (Estimated time 2.00 hours, labor $200.00), that § Ana clocked '
   "into for exactly 2.00 hours today " + CLOCK_HOW + ", marked Complete today, and invoiced today."],
  OPEN2 + [INV_TAB],
  OPEN2_R[:1] + [["On Completed there is no § Ana row: the internal work order's line is not counted."],
                 ["On Invoiced there is no § Ana row either."]],
  ["S3-N6"])
C("S3-19", S, "A no-charge work order never counts on either tab",
  [REP, DESK, techs("Ana"), cust(),
   'Have a no-charge work order for "§ Customer" with one approved line, "§ Line 1" (Estimated time 2.00 hours), that § Ana clocked '
   "into for exactly 2.00 hours today " + CLOCK_HOW + ", marked Complete today, and invoiced today."],
  OPEN2 + [INV_TAB],
  OPEN2_R[:1] + [["On Completed there is no § Ana row: the no-charge work order is not counted."], ["On Invoiced there is no § Ana row either."]],
  ["S3-N6"])
