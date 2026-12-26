"""Sales by Technician: changes for PRD v38 and Chris Ward's answers 28-30 (26 Dec 2026). Uses the wording helpers of source-check-2026-12-27."""
import json,os,re,sys
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H)
src=open(P+'/source-check-2026-12-27/changes.py').read().split("new('S6-39'")[0]
exec(src.replace('os.path.abspath(__file__)',repr(P+'/source-check-2026-12-27/changes.py')))
H=P+'/source-check-2026-12-26b'
WAITB='AUTOMATION: HOLD - waiting for the version that has this change on the QA site (Chris Ward, 26 Dec 2026)'
def hold(k): C[k]['automation']=WAITB; C[k]['held']=True
ESC=('Press Escape to close the panel.','The table shows last year.')
LEAD='No one clocks into it.'
def openline(k,a,b): return f'"{k} Line 1" is assigned to '+(f'{k} {a} first and then {k} {b}' if b else f'{k} {a} only')+', and nobody clocks into it.'
def after(k,x): return [f'While "{k} Line 1" is still not complete, the staff record of {k} {x} is deleted (Settings → Staff, Delete).',f'After that, "{k} Line 1" is marked Complete today.']
A30='Answer 30 (Chris Ward, 26 Dec 2026), PRD v38 S4-E5a: '
new('S4-37','S4-28','A technician deleted before the line is finished leaves it to the others',
 [RPT,DESK,tech('TP-S4-37','Ana','Ben'),cust('TP-S4-37'),wo('TP-S4-37',1,'2.00','$200.00'),openline('TP-S4-37','Ana','Ben')]+after('TP-S4-37','Ben'),
 OPEN[:1]+[('Click Technician Production in the Performance group.','TP-S4-37 Ana reads Estimated Hrs 2.00 and Labor Earned $200.00: the whole line, not half of it.'),
 ('Click the chevron on the TP-S4-37 Ana row.','"TP-S4-37 Line 1" is listed with Estimated Hrs 2.00 and the "Not clocked" tag.'),
 ('If there is a "Deleted technician" row, click its chevron.','"TP-S4-37 Line 1" is not listed under it.')],
 'SV-13757, S4-E5a',['S4-E5a'],A30+'the technicians still on the line share it. The deleted technician is the second one put on the line, which already works on the QA site.')
new('S4-38','S4-28','When the first technician on an unfinished line is deleted, the others get it',
 [RPT,DESK,tech('TP-S4-38','Ana','Ben'),cust('TP-S4-38'),wo('TP-S4-38',1,'2.00','$200.00'),openline('TP-S4-38','Ben','Ana')]+after('TP-S4-38','Ben'),
 OPEN[:1]+[('Click Technician Production in the Performance group.','TP-S4-38 Ana reads Estimated Hrs 2.00 and Labor Earned $200.00: the whole line, not half of it.'),
 ('Click the chevron on the TP-S4-38 Ana row.','"TP-S4-38 Line 1" is listed with Estimated Hrs 2.00 and the "Not clocked" tag.'),
 ('If there is a "Deleted technician" row, click its chevron.','"TP-S4-38 Line 1" is not listed under it.')],
 'SV-13757, S4-E5a',['S4-E5a'],A30+'same rule when the deleted technician was the first one on the line (the line\'s lead technician). Chris: the build change is not on the QA site yet, hold it.'); hold('S4-38')
new('S4-39','S4-28','When the only technician on an unfinished line is deleted, it goes to Unassigned',
 [RPT,DESK,tech('TP-S4-39','Ben'),cust('TP-S4-39'),wo('TP-S4-39',1,'2.00','$200.00'),openline('TP-S4-39','Ben',None)]+after('TP-S4-39','Ben'),
 OPEN[:1]+[('Click Technician Production in the Performance group.','The first row is "Unassigned".'),
 ('Click the chevron on the "Unassigned" row.','"TP-S4-39 Line 1" is listed with Estimated Hrs 2.00, Labor Earned $200.00 and the "Not clocked" tag.'),
 ('If there is a "Deleted technician" row, click its chevron.','"TP-S4-39 Line 1" is not listed under it.')],
 'SV-13757, S4-E5a, S4-R3',['S4-E5a','S4-R3'],A30+'with nobody left the line goes to Unassigned. The only technician is always the line\'s lead technician, so this waits for the same build change.'); hold('S4-39')
YR='Use a location and a range of dates with 8,000 to 10,000 lines in all, of not more than one year (for example South Dallas Service Center, January 1 to August 31 of last year). To check: "Download Expanded View (CSV)" for that range and count the line rows. If there are more than 10,000, pick an earlier end date.'
new('S6-43','S6-17','Expand all shows every line within 10 seconds, up to 10,000 lines',
 [RPT,DESK,YR,'Have a stopwatch or a clock with seconds.'],
 OPEN+[('Click the Date chip.','The Date panel opens.'),('In the calendar, click the first day of your range.','The day is picked.'),('In the calendar, click the last day of your range.','The range is picked.'),
 ('Click "Apply".','The table shows that range.'),
 ('Click the double chevron in the column header row and start the stopwatch.',['Every technician opens, with a loading indicator under each one until its lines show.','Within 10 seconds every technician shows its lines.']),
 ('Scroll down to the last technician.','No loading indicator is left under any technician.')],
 'SV-13759, S6-R18a, S6-R2b, S6-R18',['S6-R18a','S6-R2b','S6-R18'],'Answer 29 (Chris Ward, 26 Dec 2026), PRD v38 S6-R18a: up to 10,000 lines, every line within 10 seconds. A stopwatch is enough for 10 seconds.')
C['S6-43']['folder_path']=D['S6-01']['folder_path']
new('S6-44','S6-17','Expand all above 10,000 lines shows the technicians on screen in 10 seconds',
 [RPT,DESK,'Use a location with more than 10,000 lines last year (for example South Dallas Service Center, 12,326 lines last year).','Have a stopwatch or a clock with seconds.'],
 OPEN+YEAR+[ESC,('Click the double chevron in the column header row and start the stopwatch.',['Every technician opens.','Within 10 seconds, each technician that was on screen right after the click shows its first lines.','No message says that there are too many lines.']),
 ('Scroll down slowly to the last technician.','Each technician loads its lines as it comes on screen, with a loading indicator until they show.'),
 ('Wait until the lines of the last technician show.','The last technician shows its lines too.')],
 'SV-13759, S6-R18b, S6-R2b',['S6-R18b','S6-R2b'],'Answer 29 (Chris Ward, 26 Dec 2026), PRD v38 S6-R18b and S6-R2b. Chris: the build change is not on the QA site yet, hold it.'); hold('S6-44')
C['S6-44']['folder_path']=D['S6-01']['folder_path']
new('S6-45','S6-01','When more lines cannot load while scrolling, the lines already shown stay',
 ["Sign in as a user whose role has 'Page Access → Reports'"+STG,DESK,'Pick a location and a technician with more than 500 lines last year (turn on Jobs in Column Selection and pick a technician whose Jobs is above 500).','Be ready to turn off your computer\'s internet connection (for example the Wi-Fi switch).'],
 OPEN+YEAR+[ESC,('Click the chevron on the row of the technician you picked.','The first lines show.'),('Turn off your internet connection.','The connection is off. The lines still show.'),
 ('Scroll down through the lines until no more come.',['The lines that were already there stay.','After them, "Something went wrong loading these lines." shows with a "Retry" button.']),
 ('Turn the internet connection on again.','The connection is back.'),('Click "Retry" under the technician.','The message goes away and the next lines show below the earlier ones.')],
 'SV-13759, SV-13762, S6-R2a, S9',['S6-R2a'],'PRD v38 Story 6 error handling: "Lines already loaded stay." No test had this. On staging because a lost connection on the QA site leaves the page.')
# exact replacements on the LIVE text of three existing tests (title, preconditions, steps, expected, refs)
EDIT={
 'S6-17':dict(id=10006320,title='Expand all on a year opens every technician within 1 second',refs='SV-13759, S6-R18',
  why='Answer 29, PRD v38 S6-R18: the technicians open within 1 second; the lines have their own limit of 10 seconds (the new tests).',
  rep=[('preconditions','A way to measure the time from the click in step 5 until every line shows.','A way to measure the time from the click in step 5 until every technician is open.'),
       ('expected','Every technician&#039;s lines show within 1 second of the click.','Every technician opens within 1 second of the click.</li><li>A loading indicator shows under each technician until its lines arrive.')]),
 'S6-42':dict(id=10008149,refs='SV-13759, SV-13762, S6-R1, S9',why='Answer 28, PRD v38 Story 6 now has the exact message.',
  rep=[('expected','Under that technician a message says that the lines could not load, with a &#34;Retry&#34; button.','Under that technician, &#34;Something went wrong loading these lines.&#34; shows with a &#34;Retry&#34; button.')]),
 'S9-11':dict(id=10008150,refs='SV-13762, S9',why='Answer 28, PRD v38 Story 9 now has the exact message.',
  rep=[('expected','A message above the table says that the report could not load and asks you to try again, with a &#34;Retry&#34; button.','Above the table, &#34;Something went wrong loading this report. Please try again.&#34; shows with a &#34;Retry&#34; button.')])}
live=json.load(open('/tmp/claude-0/s/009377708766/scratchpad/tp-9live.json')) if os.path.exists('/tmp/claude-0/s/009377708766/scratchpad/tp-9live.json') else {}
for k,e in EDIT.items():
    WHY[k]=e['why']
    for f,a,b in e['rep']:
        n=live[str(e['id'])][f].count(a) if live else 1
        if n!=1: print('NOT FOUND',k,f,n,re.findall(r'<li>[^<]*(?:Retry|second)[^<]*</li>',live[str(e['id'])][f]))
CL=dict(update=[],create=list(C.values()),remove=[],edit=EDIT,staging_folder=['S6-45'],why=WHY)
json.dump(CL,open(H+'/CHANGE-LIST.json','w'),ensure_ascii=False,indent=1); print(len(CL['create']),'new',len(EDIT),'edited')
