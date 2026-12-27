"""Sales by Technician: four new tests for PRD v39 and v40. QA lead, 27 Dec 2026: "add the four new tests". C10008084 was already corrected by the other session (06:14 UTC)."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H)
src=open(P+'/source-check-2026-12-27/changes.py').read().split("new('S6-39'")[0]
exec(src.replace('os.path.abspath(__file__)',repr(P+'/source-check-2026-12-27/changes.py')))
H=P+'/source-check-2026-12-27c'
AUTO='AUTOMATION: Not available on Build to test Yet - Last checked 12/27/2026'
WAITB='AUTOMATION: HOLD - waiting for the version that has this change on the QA site (Chris Ward, 27 Dec 2026)'
ESC='Press Escape to close the panel.'
def trio(k): return [RPT,DESK,tech(k,'Ana','Ben','Cal'),f'{k} Ana and {k} Ben each clocked into a counted work order line finished this month.',f'{k} Cal is assigned to one counted work order line finished this month that nobody clocked, and has no other counted line this month.']
CLK1=[('Click the Lines chip.','The Lines panel opens.'),('Click "Clocked lines only".','The chip reads "Lines: Clocked lines only".'),(ESC,'The panel closes.')]
ALL=[('Click the Lines chip.','The Lines panel opens.'),('Click "All lines".','The chip reads "Lines: All lines".'),(ESC,'The panel closes.')]
def N(k,like,title,pre,S,refs,basis,why): new(k,like,title,pre,S,refs,basis,why); C[k]=json.loads(json.dumps(C[k],ensure_ascii=False).replace(k+' ','TP-'+k+' '))
k='S11-28'
new(k,'S11-18','A clock still running past midnight stays one row until the clock-out',
 [me('TP-S11-28'),DESK,cust('TP-S11-28'),wo('TP-S11-28',1,'2.00','$200.00'),
  "Set your computer's time zone to the location's time zone. Every day named below is the location's own date.",
  'Prepare this case the evening before you run it, on two days of the same month.',
  'TP-S11-28 Ana clocked into "TP-S11-28 Line 1" yesterday evening (for example at 6:00 PM) with Clock In in the top bar and has not clocked out. Run the test less than 24 hours after that.',
  'TP-S11-28 Ana has no other clock record yesterday or today.'],
 MTS(['The clock-in shows as one row: the Date and Clock In are yesterday\'s, and it has no clock-out time.','Its Total Hours are the whole time since the clock-in, for example about 15.00 at 9:00 AM. There is no second row for today.'])+
 [('Click the running time in the top bar (again if it opens the work order first), then Clock Out.','TP-S11-28 Ana is clocked out.'),
  ('Reload the page.',['The clock-in now shows as two rows, one for yesterday and one for today.','The row for today starts at 12:00 AM.','The Total Hours of the two rows add up to the whole time from clock-in to clock-out.'])],
 'SV-14146, S11-R5a',['S11-R5a'],'Answer 32 (Chris Ward, 27 Dec 2026), PRD v39 S11-R5a: "only a finished clock-in is split by day. A clock that is still running past midnight stays one row with its whole time so far, until the clock-out."')
k='S5-48'
N(k,'S5-45','A technician left selected is still selected after leaving the list',
 trio(k),OPEN+[('Click the Technician chip.',[f'{k} Ana, {k} Ben and {k} Cal are in the list.']),
 (f'In the Technician list, leave only {k} Ana and {k} Cal selected (clear every other technician).',f'Only {k} Ana and {k} Cal are selected.'),(ESC,f'Only the {k} Ana row, the {k} Cal row and Totals show.')]+CLK1[:2]+
 [(ESC,f'The {k} Cal row is gone. The {k} Ana row still shows.')]+ALL[:2]+[(ESC,f'The {k} Ana row and the {k} Cal row show. There is no {k} Ben row.'),
 ('Click the Technician chip.',[f'{k} Ana and {k} Cal are selected.',f'{k} Ben is not selected.'])],
 'SV-13758, S5-E1',['S5-E1'],'Answer 33 (Chris Ward, 27 Dec 2026), PRD v39 S5-E1: "A technician the user left selected stays selected when listed again." Holds with the filter change that is not on the QA site yet.'); C[k]['automation']=WAITB; C[k]['held']=True
k='S5-49'
N(k,'S5-27','After opening a filtered link, a technician new to the list comes in unselected',
 trio(k)+['Use a second browser, signed in as this same user, to open the link.'],
 OPEN+CLK1+[('Click the Technician chip.',f'{k} Ana and {k} Ben are in the list. {k} Cal is not.'),(f'In the Technician list, leave only {k} Ana selected (clear every other technician).',f'Only {k} Ana is selected.'),(ESC,'The panel closes.'),
 ('Copy the page link from the address bar.','The link is copied.'),('In the second browser, paste the link.','The link is in the address bar.'),('Press Enter.',f'The report opens with "Lines: Clocked lines only". Only the {k} Ana row and Totals show.')]+ALL+
 [('Click the Technician chip.',[f'{k} Cal is in the list but not selected.',f'{k} Ana is still selected.',f'{k} Ben is not selected.'])],
 'SV-13758, S5-E1a, S5-E1',['S5-E1a','S5-E1'],'PRD v39 S5-E1a: "A link opened with a narrowed Technician filter treats the technicians listed when it opens as that last change, until the user changes the filter."'); C[k]['automation']=WAITB; C[k]['held']=True
k='S6-46'
new(k,'S6-01','Expand all above 10,000 lines shows the technicians on screen in 10 seconds',
 ["Sign in as a user whose role has 'Page Access → Reports'"+STG,DESK,'Pick a range of dates of not more than one year, and one or more locations, with more than 10,000 lines in all. To check: "Download Expanded View (CSV)" and count the line rows.','Have that range and those locations picked in the report, with every technician closed and the list scrolled to the top.','Have a stopwatch or a clock with seconds, and be ready to take a screenshot.'],
 [('Click the double chevron in the column header row and start the stopwatch.','Every technician opens, with a loading indicator under each one until its lines show.'),
  ('Take a screenshot right away, before any lines show.','The screenshot shows which technicians are on screen.'),
  ('When the stopwatch reads 10 seconds, scroll down to the last technician in your screenshot.',['Every technician in the screenshot shows its lines.','None of them still has a loading indicator.'])],
 'SV-13759, S6-R18b, S6-R18c',['S6-R18b','S6-R18c'],'Answer 29 as changed on 27 Dec 2026, PRD v40 S6-R18b and S6-R18c: the 10 seconds is checked on staging.')
CL=dict(update=[],create=list(C.values()),remove=[],edit={},staging_folder=['S6-46'],why=WHY)
json.dump(CL,open(H+'/CHANGE-LIST.json','w'),ensure_ascii=False,indent=1); print(len(C),'new',[(k,len(d['title'])) for k,d in C.items()])
