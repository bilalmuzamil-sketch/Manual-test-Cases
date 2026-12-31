"""PRD version 50 (S5-R2a, S11-N3, S11-E1b) = Chris Ward's answers to question 16 and T18 on "Technician Production PRD Review", 31 Dec 2026. Four new tests, none rewritten.
QA lead, 31 Dec 2026: "if anything requires any new test cases ... just do that unattended"."""
from fx import *
WIN='Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.'
TZ="Set your computer's time zone to the location's time zone. Every day named below is the location's own date."
RPT='Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on).'
def mk(key,title,refs,story,pre,rows): return dict(key=key,title=title,refs=refs,folder=story,pics=[],story=story,pre=pre,steps=[a for a,_ in rows],exp=[[b] if isinstance(b,str) else b for _,b in rows],tail=['AUTOMATION: READY'])
YES="In the calendar, click yesterday's date. Use the arrow beside the month first if yesterday is in last month."
E=[]
k='S5-63'
N=[mk(k,'One date picked and applied on the report shows only that day','SV-13758, S5-R2a, S5-R21','S5',["Sign in as a user whose role has 'Page Access → Reports', at the test location.",WIN,TZ,RPT,
 f'Have a technician "TP-{k} Ana": active staff member at this location with Time Clock on.',f'Have a customer named "TP-{k} Customer".',
 f'Have work order 1 for "TP-{k} Customer" at this location with one approved line, "TP-{k} Line 1": Estimated time 1.00 hours, labor $100.00 and no parts. It is assigned to TP-{k} Ana, nobody clocked into it, and it is marked Complete today during the day, for example around midday, not close to midnight.',
 f'TP-{k} Ana has no other completed work.'],
 [('Click Reports in the top menu.','The Reports menu opens.'),('Click Technician Production in the Performance group.',['The "Technician Production" report opens on the Completed tab.',f'The TP-{k} Ana row shows.']),('Click the Date chip.','The Date panel opens.'),
  ("In the calendar, click today's date once.",'Only today is picked.'),('Click "Apply".',["The Date chip shows today's date only, not a range of days.",f'TP-{k} Ana reads Estimated Hrs 1.00 and Labor Earned $100.00.']),
  ('Reload the page.',["The Date chip still shows today's date only.",f'TP-{k} Ana reads Estimated Hrs 1.00 and Labor Earned $100.00.']),('Click the Date chip.','The Date panel opens.'),(YES.replace('click yesterday\'s date.','click yesterday\'s date once.'),'Only yesterday is picked.'),
  ('Click "Apply".',["The Date chip shows yesterday's date only, not a range of days.",f'There is no TP-{k} Ana row: work completed today is not shown.'])])]
k='S11-44'
N.append(mk(k,'One date picked and applied on My Timesheets shows only that day','SV-14146, S11-N3, S11-R5, S11-R11','S11',[f'Sign in as "TP-{k} Ana", a technician at this location whose staff record has Time Clock on, whose role has \'Work orders → View mode → Full View\'.',WIN,TZ,
 f'Have a customer named "TP-{k} Customer".',f'Have work order 1 for "TP-{k} Customer" at this location with one approved line, "TP-{k} Line 1": Estimated time 2.00 hours, labor $200.00 and no parts.',
 f'TP-{k} Ana has three clock records on "TP-{k} Line 1" (Reports → Timesheet Activities → New, with Start and End exactly that long apart, during the day, for example around midday, none passing midnight): 1.00 hour two days ago, 1.50 hours yesterday and 0.75 hours today.',
 f'After that, "TP-{k} Line 1" is marked Complete today.',f'TP-{k} Ana has no other clocked or completed work on these three days.'],
 [('Click your name at the top right.','The profile menu opens.'),('Click My Timesheets.','My Timesheets opens.'),('Click the Date Range chip.','The Date Range panel opens.'),
  ('Click "Today".',['WO Hours on the card and in the Totals row read 0.75.','Estimated Time under Completed Hours on the card reads 2.00.']),('Click the Date Range chip.','The Date Range panel opens.'),
  (YES.replace('click yesterday\'s date.','click yesterday\'s date once.'),['Only yesterday is picked.','Nothing changes behind the panel yet: WO Hours on the card and in the Totals row still read 0.75.']),
  ('Click "Apply".',["The Date Range chip shows yesterday's date only, not a range of days.",'Only the clock-in of 1.50 hours is listed.','WO Hours on the card and in the Totals row read 1.50.','Estimated Time under Completed Hours on the card reads 0.00: the line was completed today, not yesterday.'])]))
def off(k,title,refs,clock,first):
    p=[x.replace('S0-9','S0-%s'%k[3:]) for x in load(10008810)['pre'][:7]]
    p+=['Nobody has turned on the My Timesheets summary card for this organization. A new organization starts with it off.',WIN,TZ,
     f'Have a customer named "TP-{k} Customer" and a work order for it with one approved line, "TP-{k} Line 1".']+clock
    return mk(k,title,refs,'S0',p,[('Click your initials at the top right.','The profile menu opens.'),('Click My Timesheets.',['My Timesheets opens.','There is no card with "Clocked Hours", "Completed Hours" and "Invoiced Hours" above the table.']),
     ('Click the Date Range chip.','The Date Range panel opens.'),('Click "Today".',first),('Click the Date Range chip.','The Date Range panel opens.'),
     ("In the calendar, click tomorrow's date. Use the arrow beside the month first if tomorrow is in the next month.",'The start date is set.'),('Click the date one week after tomorrow. Use the arrow beside the month first if it is in the next month.','The end date is set.'),
     ('Click "Apply".',['The clock-in that is still open is not listed.','Its hours are not counted anywhere: WO Hours and Total Hours in the Totals row read 0 or 0.00 (no negative number), or there is no Totals row because the table is empty.'])])
N+=[off('S0-14','With the summary card off, a future date range leaves out a running clock','SV-14146, S0-R3, S11-E1b',[f'You clocked into "TP-S0-14 Line 1" with Clock In in the top bar about 30 minutes ago and have not clocked out. You have no other clock records.'],'The clock-in on "TP-S0-14 Line 1" that is still running is listed.'),
    off('S0-15','With the summary card off, a future range leaves out a clock open over 24 hours','SV-14146, S0-R3, S11-E1, S11-E1b',['You clocked into "TP-S0-15 Line 1" yesterday, more than 24 hours ago, and have not clocked out. You can add it in Reports → Timesheet Activities → New: Start more than 24 hours ago, End empty. You have no other clock records.'],['The clock-in on "TP-S0-15 Line 1" that is still open is listed.','It has no "Forgotten" tag.'])]
