"""Sales by Technician, ten new tests from PRD v43 and Chris's answers T12, T14, T16 and 13. QA lead, 28 Dec 2026: "Yes, do all of it for Sales by Technician"."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); F='Sales By Technician (12/14/2026) > Story '
WAIT='AUTOMATION: HOLD - waiting for the version that has this change on the QA site (Chris Ward, 28 Dec 2026)'
NOW='AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026'; NC=' and the "Not clocked" tag'
WIN='Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.'
E=lambda S:dict(steps=[a for a,_ in S],expected=[{'step':i+1,'results':r} for i,(_,r) in enumerate(S)])
REP=('Click Reports in the top menu.',['The Reports menu opens.']); OPEN='Click Technician Production in the Performance group.'; OPENS=(OPEN,['The "Technician Production" report opens on the Completed tab.'])
WAIT30=('Wait 30 seconds.',['30 seconds have passed.'])
ROLE="Sign in as a user whose role has 'Page Access → Reports', 'Work Orders → View mode → Full View', 'Work Orders → Create & Edit' and 'Work order lines → Create & Edit', at the test location."
tech=lambda k,*n:(f'Have technicians '+', '.join(f'"{k} {x}"' for x in n) if len(n)>1 else f'Have a technician "{k} {n[0]}"')+(': active staff members' if len(n)>1 else ': active staff member')+' at this location with Time Clock on.'
C=[]
def add(key,title,pre,S,auto,refs,basis,story,pics=()): C.append(dict(key=key,action='create',folder_path=F+story,title=title,preconditions=pre,**E(S),automation=auto,refs=refs,pictures=list(pics),basis=basis,held=False))
S4='4: How a line is credited'
def base(k,names,assigned,clock=None):
    p=[ROLE,WIN,tech(k,*names),f'Have a customer named "{k} Customer".',
     f'Have work order 1 for "{k} Customer" at this location with two approved lines, "{k} Line 1" and "{k} Line 2". Line 1 has Estimated time 2.00 hours, labor $200.00 and no parts. The vehicle on the work order has a VIN.',
     f'"{k} Line 1" is assigned to '+' and '.join(f'{k} {a}' for a in assigned)+(f', and nobody clocks into it.' if not clock else '.')]
    if clock: p.append(clock)
    return p+[f'"{k} Line 1" is marked Complete today. "{k} Line 2" is not complete, so the work order stays open.',
     f'After that, the staff record of {k} Dan is deleted (Settings → Staff, Delete).']
def openwo(k): return ('Open work order 1.',['The work order opens with its two lines.'])
def el(k,exp): return (f'Click the title of "{k} Line 1".',exp)
def reopen(k): return [openwo(k),el(k,['The Edit Line window opens.']),('Set Status to "In Progress".',['Status reads "In Progress".']),('Click "Save & close".',[f'The window closes and "{k} Line 1" is In Progress.'])]
def done(k): return [(f'Click Complete on "{k} Line 1".',['The "Tech stories" window opens.']),('Type a short text in Tech Story.',['The text shows.']),('Click Complete Line.',['The window closes and the line reads Complete.']),WAIT30,REP]
def under(k,row,h,m,extra=NC): return (f'Click the chevron on the {row} row.',[f'"{k} Line 1" is listed with Estimated Hrs {h}, Labor Earned ${m}{extra}.'])
def notunder(k,row): return (f'If there is {"an" if row[1]=="U" else "a"} {row} row, click its chevron.',[f'"{k} Line 1" is not listed under it.'])
DEL='"Deleted technician"'; UN='"Unassigned"'; X=f'It shows {DEL} with an X.'
R='SV-13757, S4-E5c'
k='TP-S4-47'
add('S4-47',"Reopening a finished line does not take a deleted technician's share",base(k,['Ana','Dan'],['Ana','Dan']),
 reopen(k)+done(k)+[(OPEN,[f'{k} Ana reads Estimated Hrs 1.00 and Labor Earned $100.00: half of the line, not all of it.']),under(k,DEL,'1.00','100.00')],WAIT,R+', S4-E6',['S4-E5c','S4-E6'],S4)
k='TP-S4-48'
add('S4-48','Taking a deleted technician off a reopened line gives the others all of it',base(k,['Ana','Dan'],['Ana','Dan']),
 reopen(k)+[el(k,[f'The Edit Line window opens. Under Technicians it shows {k} Ana.',X]),(f'Click the X on {DEL}.',[f'{DEL} is no longer listed. {k} Ana still is.']),('Click "Save & close".',['The window closes.'])]+done(k)+
 [(OPEN,[f'{k} Ana reads Estimated Hrs 2.00 and Labor Earned $200.00: the whole line.']),under(k,f'{k} Ana','2.00','200.00'),notunder(k,DEL)],WAIT,R,['S4-E5c'],S4)
k='TP-S4-49'
add('S4-49','Taking the only, deleted technician off a reopened line makes it Unassigned',base(k,['Dan'],['Dan']),
 reopen(k)+[el(k,['The Edit Line window opens.','Under Technicians '+X[0].lower()+X[1:]]),(f'Click the X on {DEL}.',['Nobody is listed under Technicians.']),('Click "Save & close".',['The window closes.'])]+done(k)+
 [(OPEN,[f'There is an {UN} row.']),under(k,UN,'2.00','200.00'),notunder(k,DEL)],WAIT,R+', S4-R3',['S4-E5c','S4-R3'],S4)
k='TP-S4-50'
add('S4-50','A technician added to a reopened line shares it with the deleted one',base(k,['Carl','Dan'],['Dan']),
 reopen(k)+[el(k,['The Edit Line window opens.','Under Technicians '+X[0].lower()+X[1:]]),(f'In "Add technician", pick {k} Carl.',[f'{k} Carl and {DEL} are both listed.']),('Click "Save & close".',['The window closes.'])]+done(k)+
 [(OPEN,[f'{k} Carl reads Estimated Hrs 1.00 and Labor Earned $100.00: half of the line.']),under(k,DEL,'1.00','100.00')],WAIT,R+', S4-E6',['S4-E5c','S4-E6'],S4)
k='TP-S4-51'
add('S4-51','A deleted technician stays on a reopened line when the X is not saved',base(k,['Ana','Dan'],['Ana','Dan']),
 reopen(k)+[el(k,['The Edit Line window opens. '+X]),(f'Click the X on {DEL}.',[f'{DEL} is no longer listed.']),('Close the window with the X in its top right corner. Do not save.',['The window closes.']),
  el(k,['The Edit Line window opens. It shows '+DEL+' again.']),('In Description, type "Checked again".',['The text shows.']),('Click "Save & close".',['The window closes.']),
  el(k,['The Edit Line window opens. It still shows '+DEL+'.']),('Close the window with the X in its top right corner.',['The window closes.'])]+done(k)+
 [(OPEN,[f'{k} Ana reads Estimated Hrs 1.00 and Labor Earned $100.00: half of the line.']),under(k,DEL,'1.00','100.00')],WAIT,R+', S4-E6',['S4-E5c','S4-E6'],S4)
k='TP-S4-52'
add('S4-52','Clocked hours of a deleted technician stay theirs after the line is reopened',base(k,['Ana','Dan'],['Ana','Dan'],f'{k} Dan clocked into "{k} Line 1" for exactly 1.00 hour today (clock in and out on the line with Clock In in the top bar, then in Reports → Timesheet Activities edit that record so it runs exactly the time given). {k} Ana did not clock into it.'),
 reopen(k)+[el(k,[f'The Edit Line window opens. Under Technicians it shows {k} Ana and {DEL}.']),(f'If {DEL} has an X, click it. If it has none, go on.',['The window stays open.']),('Click "Save & close".',['The window closes.'])]+done(k)+
 [(OPEN,[f'There is a {DEL} row.']),(f'Click the chevron on the {DEL} row.',[f'"{k} Line 1" is listed with Clocked Hrs 1.00, Estimated Hrs 2.00 and Labor Earned $200.00: the whole line.']),(f'If there is a {k} Ana row, click its chevron.',[f'"{k} Line 1" is not listed under it.'])],WAIT,R+', S4-R1, S4-E4',['S4-E5c','S4-R1','S4-E4'],S4)
k='TP-S4-46'
REC='build/technician-production/staging-records-2026-12-28/'
add('S4-46','A line only a deleted technician had from the Schedule goes to Unassigned',[
 "Sign in as a user whose role has 'Page Access → Reports', on staging, after this feature is deployed to staging.",'Switch to the location "Staging Heavy Duty - 9919".',WIN,
 f'Work order S2-69830 is already on staging. Do not make it again: it had to be made while staging did not have this feature. It has one approved line, "{k} Line 1": Estimated time 2.00 hours, labor $200.00 and no parts.',
 f'{k} Dan was put on "{k} Line 1" only by a shift on the Schedule, never in Edit Line. Nobody clocked into it. It was marked Complete on 12/28/2026 (the date at this location, time zone America/Edmonton, Mountain Time).',
 f'Later on 12/28/2026, when staging did not have this feature yet, the staff record of {k} Dan was deleted. The two attached pictures show the work order with him and without him.'.replace('with him and without him','before and after that'),
 'Do not edit, reopen or invoice work order S2-69830, and do not clock into its line.'],
 [REP,OPENS,('Click the Date chip.',['The Date panel opens.']),('With the arrows beside the month and the year, show December 2026 in the calendar.',['The calendar shows December 2026.']),
  ('In the calendar, click December 27.',['The start date is set.']),('In the calendar, click December 28.',['The end date is set.']),('Click "Apply".',[f'There is an {UN} row.']),
  under(k,UN,'2.00','200.00'),notunder(k,DEL)],NOW,'SV-13757, S4-E5b, S4-R3',['S4-E5b','S4-R3'],S4,[REC+'before-S2-69830-work-order.png',REC+'after-S2-69830-work-order.png'])
def filt(key,title,who,line,extra=()):
    k='TP-'+key
    add(key,title,["Sign in as a user whose role has 'Page Access → Reports', at the test location.",WIN,*extra,tech(k,'Ana','Ben',*(['Dan'] if who==DEL else [])),f'{k} Ana and {k} Ben each clocked into a counted work order line finished this month.',*line],
     [REP,OPENS,('Click the Lines chip.',['The Lines panel opens.']),('Click "Clocked lines only".',['The chip reads "Lines: Clocked lines only".']),('Press Escape to close the panel.',['The panel closes.']),
      ('Click the Technician chip.',[f'{k} Ana and {k} Ben are in the list. {who} is not.']),(f'In the Technician list, leave only {k} Ana selected (clear every other technician).',[f'Only {k} Ana is selected.']),
      ('Press Escape to close the panel.',[f'Only the {k} Ana row and Totals show.']),('Click the Lines chip.',['The Lines panel opens.']),('Click "All lines".',['The chip reads "Lines: All lines".']),('Press Escape to close the panel.',[f'The {k} Ana row shows. There is no {who} row.']),
      ('Click the Technician chip.',[f'{who} is in the list but not selected.',f'{k} Ana is still selected.'])],NOW,'SV-13758, S5-E1',['S5-E1'],'5: Filters')
filt('S5-51','Unassigned comes in unselected when it appears in a narrowed Technician filter',UN,['Have one counted work order line, "TP-S5-51 Line 1", finished this month, that is assigned to nobody and that nobody clocked.'])
filt('S5-52','Deleted technician comes in unselected when it appears in a narrowed filter',DEL,['Have one counted work order line, "TP-S5-52 Line 1", finished this month, that is assigned to TP-S5-52 Dan only and that nobody clocked.','After that line was finished, the staff record of TP-S5-52 Dan is deleted (Settings → Staff, Delete).'],
 ['Use a location where no deleted technician clocked into a line finished this month (a location made for this test, if yours has one).'])
k='TP-S8-31'
add('S8-31','A download made after a change has the newer figures',[ROLE,WIN,tech(k,'Ana'),f'Have a customer named "{k} Customer".',
 f'Have work order 1 for "{k} Customer" at this location with one approved line, "{k} Line 1": Estimated time 1.00 hours, labor $100.00 and no parts. It is assigned to {k} Ana, nobody clocked it, and it is marked Complete today.',
 f'Have work order 2 for "{k} Customer" at this location with one approved line, "{k} Line 2": Estimated time 2.00 hours, labor $200.00 and no parts. It is assigned to {k} Ana, nobody clocked it, and it is not complete. The vehicle on it has a VIN.',
 'Have work order 2 open in a second browser tab.'],
 [REP,(OPEN,[f'{k} Ana reads Estimated Hrs 1.00 and Labor Earned $100.00.']),('Switch to the second tab.',['Work order 2 shows.']),(f'Click Complete on "{k} Line 2".',['The "Tech stories" window opens.']),('Type a short text in Tech Story.',['The text shows.']),
  ('Click Complete Line.',['The window closes and the line reads Complete.']),WAIT30,('Go back to the report tab. Do not reload it.',['The report shows. The table may still show 1.00 and $100.00 for '+k+' Ana: that is right.']),
  ('Click the three dots at the top right of the report.',['The menu opens.']),('Click "Download Summary (CSV)".',['A CSV downloads.']),('Open the downloaded file.',[f'{k} Ana reads Estimated Hrs 3.00 and Labor Earned $300.00: both lines.']),
  ('Reload the report page.',[f'{k} Ana now reads Estimated Hrs 3.00 and Labor Earned $300.00 on screen, the same as in the file.'])],NOW,'SV-13761, S8-R3, S9-E1',['S8-R3','S9-E1'],'8: Exports')
json.dump(dict(update=[],create=C,remove=[],edit={},staging_folder=['S4-46']),open(H+'/CHANGE-LIST.json','w'),ensure_ascii=False,indent=1); print([(c['key'],len(c['title']),len(c['steps'])) for c in C])
