#!/usr/bin/env python3
"""FM - Sales by Technician: change list for PRD v33, the technical plan v1, the design of 25 Dec 2026, and Chris Ward's answers 15-20 and PRD review
answers (25 Dec 2026). Base: authoring/FINAL-DRAFTS.json (298). Writes CHANGE-LIST.json; changes nothing else."""
import json, os, copy
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H)
B=json.load(open(P+'/authoring/FINAL-DRAFTS.json')); D={d['key']:d for d in B}
AUTO='AUTOMATION: Not available on Build to test Yet - Last checked 12/25/2026'
AUTOTESTS='AUTOMATION: HOLD - covered by automated tests, no hand test (Chris Ward, answer 19, 25 Dec 2026)'
DESK='Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.'
CLK=' (clock in and out on the line with Clock In in the top bar, then in Reports → Timesheet Activities edit that record so it runs exactly the time given)'
IMG='build/technician-production/sources/design-7XW1BTKe-2026-12-25/project/img/'
U,C,WHY={},{},{}; REMOVE={'S11-15':'PRD v33 removed the rule it tests (S11-N2; PRD review item T1).'}
def exp(steps): return [s for s,_ in steps],[{'step':i+1,'results':(r if isinstance(r,list) else [r])} for i,(_,r) in enumerate(steps)]
def upd(k,why,steps=None,**kw):
    d=copy.deepcopy(U.get(k) or D[k])
    if steps: kw['steps'],kw['expected']=exp(steps)
    d.update(kw); d['action']='update'
    if 'automation' not in kw: d['automation']=AUTO
    U[k]=d; WHY[k]=why
def new(k,like,title,pre,steps,refs,basis,why,pictures=()):
    s,e=exp(steps); C[k]=dict(key=k,action='create',folder_path=D[like]['folder_path'],title=title,preconditions=pre,steps=s,expected=e,automation=AUTO,refs=refs,pictures=[IMG+p for p in pictures],basis=basis,held=False); WHY[k]=why
def pre(k): return list(D[k]['preconditions'])
def swap(L,a,b):
    assert any(a in x for x in L),a; return [x.replace(a,b) for x in L]
OPEN=[('Click Reports in the top menu.','The Reports menu opens.'),('Click Technician Production in the Performance group.','The "Technician Production" report opens on the Completed tab.')]
MTS=[('Click your name at the top right.','The profile menu opens.'),('Click My Timesheets.','My Timesheets opens.')]
MENU=('Click the three dots at the top right of the report.','The menu opens.')
RPT="Sign in as a user whose role has 'Page Access → Reports', at the test location."
def me(k): return f"Sign in as \"{k} Ana\", a technician at this location whose staff record has Time Clock on, whose role has 'Work Orders → View mode → Full View'."
def tech(k,*n): return ('Have a technician ' if len(n)==1 else 'Have technicians ')+', '.join(f'"{k} {x}"' for x in n)+(': active staff member' if len(n)==1 else ': active staff members')+' at this location with Time Clock on.'
def cust(k): return f'Have a customer named "{k} Customer".'
def wo(k,n=1,t='1.00',m='$100.00'): return f'Have work order {n} for "{k} Customer" at this location with one approved line, "{k} Line {n}": Estimated time {t} hours, labor {m} and no parts.'
def clk(k,who,n,h): return f'{k} {who} clocked into "{k} Line {n}" for exactly {h} hours today'+CLK+'.'
def done(k,n=1): return f'"{k} Line {n}" is marked Complete today.'
TWO='Prepare this case over two days of the same month.'
def forgot(k,n=1): return [TWO,f'{k} Ana clocked into "{k} Line {n}" yesterday with Clock In in the top bar, and clocked out herself today with Clock Out in the top bar, at least 24 hours after clocking in.',
  f'Nobody edited that record: in Reports → Timesheet Activities it carries the "Forgotten" tag. Note its hours there (for example 25.50).']
def early(k,n,h): return f'{k} Ana clocked into "{k} Line {n}" yesterday, before that, for exactly {h} hours'+CLK+'.'
def forgot2(k,n=1): return [x.replace(' herself','') for x in forgot(k,n)]

# --- changed ----------------------------------------------------------------------------------------------------------------------
upd('S1-06','PRD v33 S1-R4: the browser tab title now ends with "| ShopView".',title='The browser tab reads Technician Production - Report | ShopView',
 steps=[OPEN[0],(OPEN[1][0],'The browser tab reads "Technician Production - Report | ShopView".')])
k='TP-S4-24'
upd('S4-24','PRD v33 S4-E2 and S6-R14a, review question 2: the clock-in must run 24 hours or more, and the line now shows a "Forgotten" tag with a tooltip. The old test used a 3-hour record.',
 title='A forgotten clock-out counts in full and shows the Forgotten tag',preconditions=[RPT,DESK,tech(k,'Ana'),cust(k),wo(k,1,'3.00','$300.00')]+forgot2(k)+[done(k)],
 steps=OPEN+[('Click the chevron on the TP-S4-24 Ana row.',['"TP-S4-24 Line 1" reads the hours you noted, in full, under Clocked Hrs.','Its Technician cell shows the "Forgotten" tag.']),
 ('Point at the "Forgotten" tag.','A tooltip reads "Forgotten clock-out: open more than 24 hours, counted in full. Edit the timesheet to fix it."')],
 refs='SV-13757, SV-13759, S4-E2, S6-R14a',basis=['S4-E2','S6-R14a'],pictures=[IMG+'e_forgotten.png'])
upd('S5-02','PRD v33 S5-R2a, answer 15: there is no "Custom" entry; two dates and "Apply" make a custom range.',
 steps=[OPEN[0],(OPEN[1][0],'The report opens with the Date chip on "This month".'),('Click the Date chip.',['The Date panel lists these ready ranges, in this order: Today, Yesterday, This week, Last week, This month, Last month, This quarter, Last quarter, This year, Last year.','The list has no "Custom" entry.','A calendar sits beside the list.']),
 ('Click the 1st of this month in the calendar.','The start date is set.'),('Click the 2nd of this month in the calendar.','The end date is set.'),('Click "Apply".','The Date chip shows the 1st to the 2nd of this month.')],
 refs='SV-13758, S5-R2, S5-R2a',basis=['S5-R2','S5-R2a'],preconditions=pre('S5-02')+['Run this test on the 3rd of the month or later.'])
k='TP-S5-16'
upd('S5-16','PRD v33 S5-R14: a labor rate with no location (an organization-wide rate) is listed only while a counted line uses it, so the test now has such a line. The old test would have failed wrongly.',
 preconditions=pre('S5-16')+[tech(k,'Ana'),cust(k),f'Have work order 1 for "{k} Customer" at {k} Location-A with one approved line, "{k} Line 1", on labor rate {k} Rate-M: Estimated time 1.00 hours, labor $100.00 and no parts, assigned to {k} Ana and marked Complete today.',f'{k} Location-A is the active location.'],
 refs='SV-13758, S5-R12, S5-R14',basis=['S5-R12','S5-R14'],pictures=[IMG+'fl_rate.png'])
k='TP-S5-19'; P19=pre('S5-19'); P19=[x for x in P19 if 'was deleted' not in x]
upd('S5-19','PRD v33 S5-R14, review question 10: a deleted labor rate keeps its old name and is listed only while a counted line uses it. The old test expected "Deleted labor rate".',
 title='A deleted labor rate keeps its old name while a counted line uses it',
 preconditions=P19+[f'Have a second labor rate named "{k} Rate-Y" at $90.00 per hour at this location, used on no line.',f'After that, {k} Rate-X and {k} Rate-Y were both deleted.'],
 steps=OPEN+[('Click the Labor Rate chip.',[f'{k} Rate-X is in the list under its old name.',f'{k} Rate-Y is not in the list: no line uses it.']),
 (f'In the Labor Rate list, leave only {k} Rate-X selected.',f'Only {k} Rate-X is selected.'),('Press Escape to close the panel.',f'{k} Ana\'s row shows with Estimated Hrs 1.00 and Labor Earned $100.00 from "{k} Line 1".')],
 pictures=[IMG+'fl_rate.png'])
upd('S6-13','PRD v33 S6-R15, review question 6: the link also needs \'Invoicing & Payments → View\' and \'Work Orders → View\'.',
 preconditions=swap(pre('S6-13'),"'Work Orders → View mode → Full View' and 'See Financial Data'","'Work Orders → View', 'Work Orders → View mode → Full View', 'See Financial Data' and 'Invoicing & Payments → View'"))
upd('S6-18','PRD v33 S6-N2: the role now holds the other two permissions, so only the missing \'See Financial Data\' can be the reason.',
 preconditions=swap(pre('S6-18'),"'Page Access → Reports' and 'Work Orders → View mode → Full View' but not","'Page Access → Reports', 'Work Orders → View', 'Work Orders → View mode → Full View' and 'Invoicing & Payments → View' but not"))
upd('S6-19','PRD v33 S6-R15: the role now holds all three permissions, so only the other location can be the reason for plain text.',
 preconditions=swap(pre('S6-19'),"'See Financial Data', 'Work Orders → View' and","'See Financial Data', 'Invoicing & Payments → View', 'Work Orders → View' and"))
upd('S8-06','PRD v33 S8-R6: only the Expanded export carries Location.',title='Location is in the Expanded export only when it covers several locations')
k='TP-S8-11'
upd('S8-11','PRD v33 S8-R12: "All locations" means every location the user can access, so the test adds one the user cannot open.',
 title='All locations in an export means every location the user can open',preconditions=pre('S8-11')+[f'The organization also has {k} Location-C, which this user cannot open.'])
k='TP-D-50'; S50=list(zip(D['D-50']['steps'],[r['results'] for r in D['D-50']['expected']]))
upd('D-50','PRD v33 S8-R4a and the design of 25 Dec, review question 11: every line repeats the technician\'s name, and "Not clocked" moved to the new Clock Status column.',
 title='Design: The Expanded CSV has a Clock Status column after Technician',
 steps=S50[:-1]+[(S50[-1][0],['"Clock Status" is the second column, right after "Technician".',f'All three lines under {k} Ana repeat {k} Ana in the Technician column.',f'The "{k} Line 3" line reads "Not clocked" in Clock Status, with an empty ELR cell.','Clock Status is empty on the other two lines and on the technician\'s own row.'])],
 refs='SV-13759, SV-13761, S8-R4, S8-R4a, S8-R16, S6-R14',basis=['S8-R4','S8-R4a','S8-R16','S6-R14'],pictures=[IMG+'x_csv_expanded.png'])
k='TP-S11-11'; S=list(zip(D['S11-11']['steps'],[r['results'] for r in D['S11-11']['expected']]))
upd('S11-11','PRD v33 S11-R13: when the page first opens, the card appears once Clocked Hours have loaded.',steps=[S[0],(S[1][0],['My Timesheets opens.','The card appears once the Clocked Hours have loaded.'])]+S[2:])
k='TP-S11-16'
upd('S11-16','PRD v33 S11-N3, answer 15: with one date picked nothing is applied and the last range stays. The old test expected the card to disappear.',
 title='With only one date picked the card and table keep the last range',
 preconditions=pre('S11-16')+[f'{k} Ana has no other clocked work this month.'],
 steps=[MTS[0],(MTS[1][0],'WO Hours on the card and in the Totals row read 2.25.'),('Click the Date Range chip.','The Date Range panel opens.'),
 ('Click one day of last month in the calendar.','Nothing is applied: the card and the table still show this month.'),
 ('Press Escape to close the panel.',['The Date Range chip still reads "This month".','WO Hours on the card and in the Totals row still read 2.25.'])])
k='TP-S11-18'
upd('S11-18','PRD v33 S11-E1b, review question 5: a clock running for less than 24 hours now counts up to now. The old test expected it not to count.',
 title='A clock running for less than 24 hours counts up to now',
 preconditions=[x for x in pre('S11-18') if 'has not clocked out' not in x]+[f'{k} Ana has no other clocked work this month.',f'{k} Ana clocked into "{k} Line 1" again 30 minutes ago and has not clocked out.'],
 steps=[MTS[0],(MTS[1][0],['The running clock-in is listed in the table.','WO Hours on the card reads 2.25 plus the time since the clock-in: about 2.75 after 30 minutes.','The Totals row shows the same WO Hours. Note the figure.']),
 ('Wait 12 minutes without clicking anything.','12 minutes have passed.'),('Reload the page.','WO Hours on the card and in the Totals row is about 0.20 higher than the figure you noted.')],
 refs='SV-14146, S11-E1b',basis=['S11-E1b'])
k='TP-D-100'
upd('D-100','PRD v33 S5-R8a, answer 16: "Clear selection" unticks everything. Comes off hold.',held=False,
 steps=OPEN+[('Click the Technician chip.','The Technician panel opens.'),('Click "Clear selection".','Every technician is unticked.'),('Press Escape to close the panel.','The table shows "No record matches these filters".'),
 ('Click "Clear all filters".','Every technician shows again.'),
 ('Click the Labor Rate chip.','The Labor Rate panel opens.'),('Click "Clear selection".','Every labor rate is unticked.'),('Press Escape to close the panel.','The table shows "No record matches these filters".'),
 ('Click "Clear all filters".','Every technician shows again.'),
 ('Click the Location chip.','The Location panel opens.'),('Click "Clear selection".','Every location is unticked.'),('Press Escape to close the panel.',['The table shows "No record matches these filters".','The Location chip reads "No locations".'])],
 preconditions=pre('D-100')+[f'Have a technician "{k} Ana" with a counted work order line finished this month at the active location.'],
 refs='SV-13758, S5-R8, S5-R8a, S5-N5, S9-R3',basis=['S5-R8','S5-R8a','S5-N5','S9-R3'])
upd('D-101','PRD v33 S11-R10, answer 17: hours of 1,000 or more show a comma on the card and in the table. Comes off hold.',held=False)
upd('S4-32','Answer 19: covered by automated tests; the test stays written and is skipped on QA and staging. The hold on question 19 ends.',automation=AUTOTESTS,held=True)

# --- new --------------------------------------------------------------------------------------------------------------------------
k='TP-S4-16'
upd('S4-16','PRD v33 S4-R16, answer 20: part fees also count before the work order is invoiced. The test now puts a $5.00 fee on the part as well, so the figure is $95.00.',
 preconditions=swap(pre('S4-16'),'A $10.00 part discount is put on that part.','A $10.00 part discount and a $5.00 part fee are put on that part.'),
 expected=json.loads(json.dumps(D['S4-16']['expected']).replace('$50.00 less $10.00','$50.00 plus $5.00 less $10.00').replace('$90.00','$95.00')))
upd('S4-19','PRD v33 S4-R20, review question 1: the two reports can differ when locations are in different time zones, so the test rules that out.',
 preconditions=pre('S4-19')+['Technician Production is set to this location only, and Sales By Customer shows this same location in the same sitting.'])
upd('S4-30','PRD v33 S4-E10: the difference can be a few cents.',title='Daily reports can add up to a few cents away from the report for both days')
upd('S8-02','PRD v33 S8-R14: landscape or portrait now depends on the number of columns, so the test sets the default columns first.',
 preconditions=pre('S8-02')+['Make sure Column Selection is on its default (Jobs and Billed Labor Rate off, every other column on).'])
k='TP-S8-23'
upd('S8-23','PRD v33 S8-R4a: each line row now repeats the name of the row it belongs to.',
 expected=json.loads(json.dumps(D['S8-23']['expected'][:-1]))+[{'step':len(D['S8-23']['steps']),'results':D['S8-23']['expected'][-1]['results']+[f'Each line row carries the name of its own group in the Technician column: "Unassigned" on "{k} Line 2", "Deleted technician" on "{k} Line 3" and {k} Ana on "{k} Line 1".']}],
 refs=D['S8-23']['refs']+', S8-R4a',basis=D['S8-23']['basis']+['S8-R4a'])
k='TP-S6-31'
new('S6-31','S6-12','On a shared line only the technician who forgot gets the Forgotten tag',
 [RPT,DESK,tech(k,'Ana','Ben'),cust(k),wo(k,1,'3.00','$300.00')]+forgot2(k)+[clk(k,'Ben',1,'1.00'),done(k)],
 OPEN+[(f'Click the chevron on the {k} Ana row.',f'"{k} Line 1" shows the "Forgotten" tag in its Technician cell.'),(f'Click the chevron on the {k} Ben row.',f'"{k} Line 1" reads Clocked Hrs 1.00 and shows no tag in its Technician cell.')],
 'SV-13759, S6-R14a',['S6-R14a'],'New: PRD v33 S6-R14a, the tag belongs to the technician who clocked out late.')
k='TP-S6-32'
new('S6-32','S6-12','A clock-in just under 24 hours shows no Forgotten tag',
 [RPT,DESK,tech(k,'Ana'),cust(k),wo(k,1,'3.00','$300.00'),f'{k} Ana has one clock record on "{k} Line 1" that starts yesterday at 10:00 AM and ends today at 9:30 AM, 23.50 hours in all (clock in and out on the line with Clock In in the top bar, then in Reports → Timesheet Activities edit that record to these times).',done(k)],
 OPEN+[(f'Click the chevron on the {k} Ana row.',[f'"{k} Line 1" reads Clocked Hrs 23.50.','Its Technician cell shows no tag.'])],
 'SV-13759, S6-R14a',['S6-R14a'],'New: PRD v33 S6-R14a, the edge of the 24-hour rule.')
def inv(k): return [DESK,tech(k,'Ana'),cust(k),wo(k),clk(k,'Ana',1,'1.00'),done(k),'Work order 1 is invoiced today (status Invoiced).']
def invsteps(k): return OPEN+[('Click the Invoiced tab.','The Invoiced tab shows.'),(f'Click the chevron on the {k} Ana row.',f'"{k} Line 1"\'s invoice number is plain text, not a link.')]
k='TP-S6-33'
new('S6-33','S6-18','Without Invoicing & Payments → View the invoice number is plain text',
 ["Sign in as a user whose role has 'Page Access → Reports', 'Work Orders → View', 'Work Orders → View mode → Full View' and 'See Financial Data' but not 'Invoicing & Payments → View', at the test location."]+inv(k),invsteps(k),
 'SV-13759, S6-N2',['S6-N2'],'New: PRD v33 S6-N2, review question 6.')
k='TP-S6-34'
new('S6-34','S6-18','Without Work Orders → View the invoice number is plain text',
 ["Sign in as a user whose role has 'Page Access → Reports', 'See Financial Data' and 'Invoicing & Payments → View' but not 'Work Orders → View', at the test location."]+inv(k),invsteps(k),
 'SV-13759, S6-N2',['S6-N2'],'New: PRD v33 S6-N2, review question 6.')
k='TP-S5-40'
new('S5-40','S5-27','A shared link opens on the same location without touching Location',
 [f"Sign in as a user whose role has 'Page Access → Reports', at two locations, {k} Location-A and {k} Location-B, with {k} Location-A active.",DESK,
  f"Have a second user, {k} User-B, with 'Page Access → Reports' at the same two locations, signed in in a second browser with {k} Location-B active.",
  tech(k,'Ana'),cust(k),f'Have work order 1 for "{k} Customer" at {k} Location-A with one approved line, "{k} Line 1": Estimated time 1.00 hours, labor $100.00 and no parts, assigned to {k} Ana and marked Complete today.','Nobody has changed the Location filter: it is on its default.'],
 OPEN+[('Copy the page link from the address bar.','The link is copied.'),('In the second browser, paste the link.','The link is in the second browser\'s address bar.'),
 ('Press Enter.',[f'The report opens for {k} User-B with the Location chip on {k} Location-A, not {k} Location-B.',f'{k} Ana reads the same Labor Earned as in the first browser.'])],
 'SV-13758, S5-R21',['S5-R21'],'New: PRD v33 S5-R21, review question 7: the link names the location also when the filter is on its default.')
def badloc(k): return [f"Sign in as a user whose role has 'Page Access → Reports', at two locations, {k} Location-A and {k} Location-B, with {k} Location-B active.",DESK,
  f"Have a second user, {k} User-B, with 'Page Access → Reports' at {k} Location-A and {k} Location-C but not at {k} Location-B, signed in in a second browser with {k} Location-A active.",
  tech(k,'Ana').replace('this location',f'{k} Location-A'),cust(k),f'Have work order 1 for "{k} Customer" at {k} Location-A with one approved line, "{k} Line 1": Estimated time 1.00 hours, labor $100.00 and no parts, assigned to {k} Ana and marked Complete today.']
LK=[('Copy the page link from the address bar.','The link is copied.'),('In the second browser, paste the link.','The link is in the second browser\'s address bar.')]
k='TP-S5-41'
new('S5-41','S5-27','A link to a location the reader cannot open says so',badloc(k),
 OPEN+LK+[('Press Enter.',[f'The report opens for {k} User-B with the Location chip on {k} Location-A.','The line "A location in this link is not available to you." shows.',f'{k} Ana\'s row shows, from {k} Location-A. Nothing from {k} Location-B shows.'])],
 'SV-13758, S5-N6',['S5-N6','MSG-9'],'New: PRD v33 S5-N6, review question 8.',['g_link_location.png'])
k='TP-S5-46'
new('S5-46','S5-27','A link to two locations, one not available, opens on the reader\'s own location',badloc(k),
 OPEN+[('Click the Location chip.','The Location panel opens.'),('Click "Select all".','Both locations are selected.'),('Press Escape to close the panel.','The panel closes.')]+LK+[('Press Enter.',[f'The report opens for {k} User-B with the Location chip on {k} Location-A.','The line "A location in this link is not available to you." shows.'])],
 'SV-13758, S5-N6',['S5-N6','MSG-9'],'New: PRD v33 S5-N6, a link that names an available and an unavailable location together.',['g_link_location.png'])
k='TP-S5-42'
new('S5-42','S5-11','A reopened filter panel lists the ticked values first',
 [RPT,DESK,tech(k,'Ana','Ben','Zoe'),'Each of the three has a counted work order line finished this month.'],
 OPEN+[('Click the Technician chip.',f'{k} Zoe is listed after {k} Ana and {k} Ben.'),(f'In the Technician list, leave only {k} Zoe selected (clear every other technician).',f'Only {k} Zoe is selected.'),
 ('Press Escape to close the panel.','The panel closes.'),('Click the Technician chip.',f'{k} Zoe is now first in the list, ticked, above {k} Ana and {k} Ben.')],
 'SV-13758, S5-R8',['S5-R8'],'New: PRD v33 S5-R8, the last sentence.')
def three(k,a,b): return [RPT,DESK,tech(k,'Ana','Ben','Cal'),a,b]
def uns(k,act): return OPEN+[('Click the Technician chip.',f'{k} Ana and {k} Ben are in the list. {k} Cal is not.'),(f'In the Technician list, leave only {k} Ana selected (clear every other technician).',f'Only {k} Ana is selected.'),('Press Escape to close the panel.',f'Only the {k} Ana row and Totals show.')]+act+[('Click the Technician chip.',[f'{k} Cal is in the list but not selected.',f'{k} Ana is still selected.'])]
W='New: PRD v33 S5-E1, review question 9: the same rule for every change.'
k='TP-S5-43'
new('S5-43','S5-29','A technician who appears after a tab change comes in unselected',three(k,f'{k} Ana and {k} Ben each have one line that was marked Complete this month and invoiced this month.',f'{k} Cal has one line that was marked Complete last month and invoiced this month, and no line marked Complete this month.'),
 uns(k,[('Click the Invoiced tab.','The Invoiced tab shows.')]),'SV-13758, S5-E1',['S5-E1'],W)
k='TP-S5-44'
new('S5-44','S5-29','A technician who appears after a location change comes in unselected',
 [f"Sign in as a user whose role has 'Page Access → Reports', at two locations, {k} Location-A and {k} Location-B, with {k} Location-A active.",DESK,tech(k,'Ana','Ben','Cal').replace('at this location','at both locations'),f'{k} Ana and {k} Ben each have a counted work order line finished this month at {k} Location-A.',f'{k} Cal has a counted work order line finished this month at {k} Location-B only.'],
 uns(k,[('Click the Location chip.','The Location panel opens.'),('Click "Select all".','Both locations are selected.'),('Press Escape to close the panel.','The panel closes.')]),'SV-13758, S5-E1',['S5-E1'],W)
k='TP-S5-45'
P45=three(k,f'{k} Ana and {k} Ben each clocked into a counted work order line finished this month.',f'{k} Cal is assigned to one counted work order line finished this month that nobody clocked, and has no other counted line this month.')
S45=OPEN+[('Click the Lines chip.','The Lines panel opens.'),('Click "Clocked lines only".','The chip reads "Lines: Clocked lines only".'),('Press Escape to close the panel.','The panel closes.')]+uns(k,[('Click the Lines chip.','The Lines panel opens.'),('Click "All lines".','The chip reads "Lines: All lines".'),('Press Escape to close the panel.','The panel closes.')])[2:]
new('S5-45','S5-29','A technician who appears after a Lines change comes in unselected',P45,S45,'SV-13758, S5-E1',['S5-E1'],W)
DL=lambda n:(f'Click "{n}".','A PDF downloads.' if 'PDF' in n else 'A CSV downloads.')
def three_lines(k): return [RPT,DESK,tech(k,'Ana'),cust(k),wo(k,1,'3.00','$300.00'),wo(k,2),wo(k,3)]+forgot2(k)+[early(k,2,'1.00'),f'"{k} Line 3" is assigned to {k} Ana and nobody clocked it.','All three lines are marked Complete today.']
k='TP-S8-24'
new('S8-24','S8-15','The Expanded CSV repeats the technician and gives each line a Clock Status',three_lines(k),
 OPEN+[MENU,DL('Download Expanded View (CSV)'),('Open the downloaded file.',[f'All three lines under {k} Ana carry {k} Ana in the Technician column.',f'In Clock Status, "{k} Line 1" reads "Forgotten", "{k} Line 2" is empty and "{k} Line 3" reads "Not clocked".'])],
 'SV-13761, S8-R4a',['S8-R4a'],'New: PRD v33 S8-R4a, review question 11.',['x_csv_expanded.png'])
k='TP-S8-25'
new('S8-25','S8-03','The Expanded PDF prints Forgotten and Not clocked as plain text',three_lines(k),
 OPEN+[MENU,DL('Download Expanded View (PDF)'),('Open the downloaded file.',[f'In the Technician column, "{k} Line 1" reads "Forgotten" and "{k} Line 3" reads "Not clocked", as plain text with no colored box.',f'{k} Ana\'s name is on her own row only, not on each line.','There is no Clock Status column.'])],
 'SV-13761, S8-R14',['S8-R14'],'New: PRD v33 S8-R14; the PDF keeps its shape (review question 11).')
k='TP-S8-26'
new('S8-26','S8-15','The Summary CSV has no Clock Status column',three_lines(k),
 OPEN+[MENU,DL('Download Summary (CSV)'),('Open the downloaded file.',['There is no Clock Status column.',f'{k} Ana has one row, and none of her lines is listed.'])],
 'SV-13761, S8-R4a, S8-R2',['S8-R4a','S8-R2'],'New: review question 11, "the Summary CSV stays as it is".')
k='TP-S8-27'
new('S8-27','S8-02','A PDF with seven columns or fewer is portrait',
 [RPT,DESK,'Make sure Column Selection is on its default (Jobs and Billed Labor Rate off, every other column on).',tech(k,'Ana'),cust(k),wo(k),clk(k,'Ana',1,'1.00'),done(k)],
 OPEN+[MENU,DL('Download Summary (PDF)'),('Open the downloaded file.','It has eight columns, Technician to Subtotal, and is landscape.'),
 ('Go back to the report.','The report shows.'),('Click Column Selection.','The Column Selection list opens.'),('Turn off Labor Delta.','Labor Delta disappears.'),('Press Escape to close the panel.','The list closes.'),
 MENU,('Click "Download Summary (PDF)".','A second PDF downloads.'),('Open the second file.','It has seven columns and is portrait.')],
 'SV-13761, S8-R14',['S8-R14'],'New: PRD v33 S8-R14, portrait with seven columns or fewer.')
k='TP-S11-21'
new('S11-21','S11-04','Totals count only the hours inside the range of a clock-in over midnight',
 [me(k),DESK,cust(k),wo(k),f'{k} Ana has one clock record on "{k} Line 1" that starts yesterday at 11:00 PM and ends today at 1:00 AM, 2.00 hours in all (clock in and out on the line with Clock In in the top bar, then in Reports → Timesheet Activities edit that record to these times).',f'{k} Ana has no other clock record yesterday or today.'],
 MTS+[('Click the Date Range chip.','The Date Range panel opens.'),('Click "Today".',['The clock-in is listed with its whole time, Total Hours 2.00 and WO Hours 2.00.','The Totals row reads WO Hours 1.00 and Total Hours 1.00: only the hour after midnight.','WO Hours on the card reads 1.00.'])],
 'SV-14146, S11-R5, S11-R4',['S11-R5','S11-R4'],'New: PRD v33 S11-R5, review question 4 (it changes today\'s totals).')
FT='"Forgotten clock-out: open more than 24 hours, not counted."'
k='TP-S11-22'
new('S11-22','S11-18','A forgotten clock-out is listed as Not counted and left out of the totals',
 [me(k),DESK,cust(k),wo(k),wo(k,2)]+forgot(k)+[early(k,2,'2.25'),f'{k} Ana has no other clocked work this month.'],
 [MTS[0],(MTS[1][0],[f'The "{k} Line 1" clock-in is listed with the "Forgotten" tag. Its hours are struck through, with "Not counted" under them.','WO Hours on the card and in the Totals row read 2.25: the forgotten hours are left out.']),
 ('Point at the "Forgotten" tag.',f'A tooltip reads {FT}')],
 'SV-14146, S11-E1, S11-E1a',['S11-E1','S11-E1a'],'New: PRD v33 S11-E1 and S11-E1a, review question 3 (it changes today\'s totals).',['ts_forgotten.png'])
k='TP-S11-23'
new('S11-23','S11-18','A clock still open after 24 hours is listed as Not counted',
 [me(k),DESK,cust(k),wo(k),wo(k,2),TWO,clk(k,'Ana',2,'2.25').replace('today','yesterday'),f'After that, {k} Ana clocked into "{k} Line 1" yesterday, more than 24 hours ago, and has not clocked out.',f'{k} Ana has no other clocked work this month.'],
 [MTS[0],(MTS[1][0],[f'The "{k} Line 1" clock-in is listed with the "Forgotten" tag. Its hours are struck through, with "Not counted" under them.','WO Hours on the card and in the Totals row read 2.25.'])],
 'SV-14146, S11-E1, S11-E1a',['S11-E1','S11-E1a'],'New: PRD v33 S11-E1, the clock-in nobody closed.')
k='TP-D-102'
new('D-102','D-10','Design: The unavailable location line sits between the chips and the table',badloc(k),
 OPEN+LK+[('Press Enter.',['"A location in this link is not available to you." shows on its own line, under the filter chips and above the column headers.','It is small plain dark text, starting at the left edge of the table, with no box, color or icon.','The chips and the table do not overlap it.'])],
 'SV-13758, S5-N6',['S5-N6'],'New: design board of 25 Dec.',['g_link_location.png'])
k='TP-D-103'
new('D-103','D-13','Design: The Forgotten tag is an orange box with a warning sign',[RPT,DESK,tech(k,'Ana'),cust(k),wo(k,1,'3.00','$300.00'),wo(k,2)]+forgot2(k)+[f'"{k} Line 2" is assigned to {k} Ana and nobody clocked it.','Both lines are marked Complete today.'],
 OPEN+[(f'Click the chevron on the {k} Ana row.',[f'On the "{k} Line 1" row, the Technician cell shows an orange box with rounded corners, holding a small dark warning triangle and the word "Forgotten" in dark text.',f'On the "{k} Line 2" row, "Not clocked" is small grey text with no box.','The tag stays inside the Technician column and does not cover the Date.']),
 ('Point at the "Forgotten" tag.','A dark grey tooltip with white text opens next to the tag, on one line.')],
 'SV-13759, S6-R14a',['S6-R14a'],'New: design board of 25 Dec.',['e_forgotten.png'])
k='TP-D-104'
new('D-104','D-36','Design: A forgotten clock-in on My Timesheets is marked and struck through',[me(k),DESK,cust(k),wo(k)]+forgot(k),
 [MTS[0],(MTS[1][0],['On the forgotten row, an orange box with a small dark warning triangle and the word "Forgotten" sits right after the Clock Out time.','Total Hours, WO Hours and Internal Hours on that row are light grey and struck through, each with "Not counted" in light grey under it.','The Totals row stays bold, in normal text.'])],
 'SV-14146, S11-E1a',['S11-E1a'],'New: design board of 25 Dec.',['ts_forgotten.png'])

for x in list(U.values())+list(C.values()):
    for p in x['pictures']: assert os.path.exists(P+'/../../'+p),(x['key'],p)
    assert len(x['title'])<=80 and len(x['steps'])==len(x['expected']),(x['key'],len(x['title']))
json.dump({'update':list(U.values()),'create':list(C.values()),'remove':REMOVE,'why':WHY},open(H+'/CHANGE-LIST.json','w'),ensure_ascii=False,indent=1)
print('changed',len(U),'new',len(C),'removed',len(REMOVE)); 
