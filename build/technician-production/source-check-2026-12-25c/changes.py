#!/usr/bin/env python3
"""FM - Sales by Technician: change list for PRD v35, technical plan v2 and Chris Ward's answers 21-26 and PRD review answer 12 (25 Dec 2026).
Base: authoring/FINAL-DRAFTS.json (318). Writes CHANGE-LIST.json; changes nothing else."""
import json,os,copy
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H)
B=json.load(open(P+'/authoring/FINAL-DRAFTS.json')); D={d['key']:d for d in B}
AUTO='AUTOMATION: Not available on Build to test Yet - Last checked 12/25/2026'
CLK=' (clock in and out on the line with Clock In in the top bar, then in Reports → Timesheet Activities edit that record so it runs exactly the time given)'
DESK='Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.'
RPT="Sign in as a user whose role has 'Page Access → Reports', at the test location."
U,C,WHY={},{},{}
def exp(S): return [s for s,_ in S],[{'step':i+1,'results':r if isinstance(r,list) else [r]} for i,(_,r) in enumerate(S)]
OPEN=[('Click Reports in the top menu.','The Reports menu opens.'),('Click Technician Production in the Performance group.','The "Technician Production" report opens on the Completed tab.')]
MTS=lambda r:[('Click your name at the top right.','The profile menu opens.'),('Click My Timesheets.',r)]
def me(k): return f"Sign in as \"{k} Ana\", a technician at this location whose staff record has Time Clock on, whose role has 'Work Orders → View mode → Full View'."
def tech(k,*n): return ('Have a technician ' if len(n)==1 else 'Have technicians ')+', '.join(f'"{k} {x}"' for x in n)+(': active staff member' if len(n)==1 else ': active staff members')+' at this location with Time Clock on.'
def cust(k): return f'Have a customer named "{k} Customer".'
def wo(k,n=1,t='1.00',m='$100.00',c=None): return f'Have work order {n} for "{c or k+" Customer"}" at this location with one approved line, "{k} Line {n}": Estimated time {t} hours, labor {m} and no parts.'
def forgot(k,n=1): return [f'{k} Ana clocked into "{k} Line {n}" yesterday with Clock In in the top bar, and clocked out today with Clock Out in the top bar, at least 24 hours after clocking in.']
MONTH='Prepare this case on the 4th of the month or later, so every time below falls in the same month.'
def typed(k,n=1): return f'In Reports → Timesheet Activities, a manager clicked New and typed in one entry for {k} Ana on "{k} Line {n}" that starts at 8:00 AM two days ago and ends at 10:00 AM yesterday, 26.00 hours in all.'
def longer(k,n=1): return [f'After that, in Reports → Timesheet Activities, a manager opened that entry with Edit timesheet and moved its Start one hour earlier, so it is now longer than before. Note its new hours there (for example 26.50).']
TWO='Prepare this case over two days of the same month.'
def new(k,like,title,pre,S,refs,basis,why):
    s,e=exp(S); C[k]=dict(key=k,action='create',folder_path=D[like]['folder_path'],title=title,preconditions=pre,steps=s,expected=e,automation=AUTO,refs=refs,pictures=[],basis=basis,held=False); WHY[k]=why
def upd(k,why,**kw):
    d=copy.deepcopy(D[k]); d.update(kw); d['action']='update'
    if 'covered by automated tests' not in d['automation']: d['automation']=AUTO
    U[k]=d; WHY[k]=why
WAIT=('Wait 30 seconds.','30 seconds have passed.')
def wait(k,before):
    """put the wait before each step that starts the return to the report"""
    S=[(s,e['results']) for s,e in zip(D[k]['steps'],D[k]['expected'])]; out=[]; n=0
    for s,r in S:
        if s==before: out.append(WAIT); n+=1
        out.append((s,r))
    assert n,(k,before); s,e=exp(out)
    upd(k,'Answer 24, PRD v35 S9-E1: figures can be up to 30 seconds old, so the test now waits 30 seconds after the change before it looks at the report again.',steps=s,expected=e)
for k in ('S4-07','S4-16','S4-20','S4-29','S5-30','S9-09'): wait(k,'Go back to the report tab.')
wait('S4-23','Go back to the report browser.')
k='TP-S6-32'
p=[x for x in D['S6-32']['preconditions'] if 'one clock record' not in x]; i=next(i for i,x in enumerate(p) if 'marked Complete' in x)
p[i:i]=[TWO,f'{k} Ana clocked into "{k} Line 1" yesterday with Clock In in the top bar, and clocked out today with Clock Out in the top bar, more than 23 hours but less than 24 hours after clocking in (for example in at 10:00 AM, out at 9:30 AM).',
  'Nobody edited that record. Note its hours in Reports → Timesheet Activities (for example 23.50).']
s,e=exp(OPEN+[(f'Click the chevron on the {k} Ana row.',[f'"{k} Line 1" reads the hours you noted under Clocked Hrs.','Its Technician cell shows no tag.'])])
upd('S6-32','Answer 22 and PRD review question 12, PRD v35 S4-E2 and S6-R14a: a corrected entry never carries the tag, so the old test, whose times were set by editing, could no longer fail. It now uses a real clock-in and clock-out that nobody edited.',
 preconditions=p,steps=s,expected=e,refs='SV-13757, SV-13759, S4-E2, S6-R14a',basis=['S4-E2','S6-R14a'])

k='TP-S4-33'
new('S4-33','S4-24','Correcting a forgotten clock-out removes its Forgotten tag',
 ["Sign in as a user whose role has 'Page Access → Reports' and 'Timesheets → Create & Edit', at the test location.",DESK,tech(k,'Ana'),cust(k),wo(k,1,'3.00','$300.00'),TWO]+forgot(k)+
 ['Nobody edited that record: in Reports → Timesheet Activities it carries the "Forgotten" tag.',f'"{k} Line 1" is marked Complete today.','Have Reports → Timesheet Activities open in a second browser tab, on the dates yesterday to today.'],
 OPEN+[(f'Click the chevron on the {k} Ana row.',f'"{k} Line 1" shows the "Forgotten" tag, and its Clocked Hrs are 24 or more.'),
 ('Switch to the second tab.','Timesheet Activities shows.'),(f'Click the Edit timesheet icon on the {k} Ana entry.','The Edit Timesheet dialog opens.'),
 ('Change End to exactly 2 hours after Start.','End reads the new time.'),('Click Save.','The dialog closes and the entry reads 2.00 hours, with no "Forgotten" tag.'),
 WAIT,('Go back to the report tab.','The report shows.'),('Reload the page.','The report shows on Completed.'),
 (f'Click the chevron on the {k} Ana row.',[f'"{k} Line 1" reads Clocked Hrs 2.00.','Its Technician cell shows no tag.'])],
 'SV-13757, SV-13759, S4-E2, S6-R14a',['S4-E2','S6-R14a'],'Answer 22, PRD v35 S4-E2 and S6-R14a: correcting the times clears the tag. No test covered it.')
k='TP-S6-35'
new('S6-35','S6-32','A corrected entry still over 24 hours long shows no Forgotten tag',
 [RPT,DESK,tech(k,'Ana'),cust(k),wo(k,1,'3.00','$300.00'),MONTH]+forgot(k)+longer(k)+[f'"{k} Line 1" is marked Complete today.'],
 OPEN+[(f'Click the chevron on the {k} Ana row.',[f'"{k} Line 1" reads the new hours you noted, in full, under Clocked Hrs.','Its Technician cell shows no tag.'])],
 'SV-13757, SV-13759, S4-E2, S6-R14a',['S4-E2','S6-R14a'],'Answer 22: "No tag once a manager has corrected the times, however long the corrected entry is."')
k='TP-S6-36'
new('S6-36','S6-32','A 26-hour entry typed in by hand counts in full with no Forgotten tag',
 [RPT,DESK,tech(k,'Ana'),cust(k),wo(k,1,'3.00','$300.00'),MONTH,typed(k),f'"{k} Line 1" is marked Complete today.'],
 OPEN+[(f'Click the chevron on the {k} Ana row.',[f'"{k} Line 1" reads Clocked Hrs 26.00.','Its Technician cell shows no tag.'])],
 'SV-13757, SV-13759, S4-E2, S6-R14a',['S4-E2','S6-R14a'],'PRD review answer 12, PRD v35 S4-E2: times typed in by hand are never flagged.')
k='TP-S8-28'
new('S8-28','S8-24','Exports show no Forgotten for a typed entry or a corrected one',
 [RPT,DESK,tech(k,'Ana'),cust(k),wo(k,1),wo(k,2),MONTH,typed(k,1)]+forgot(k,2)+longer(k,2)+['Both lines are marked Complete today.'],
 OPEN+[('Click the three dots at the top right of the report.','The menu opens.'),('Click "Download Expanded View (CSV)".','A CSV downloads.'),
 ('Open the downloaded file.',f'Clock Status is empty for both "{k} Line 1" and "{k} Line 2".'),('Go back to the report.','The report shows.'),
 ('Click the three dots at the top right of the report.','The menu opens.'),('Click "Download Expanded View (PDF)".','A PDF downloads.'),
 ('Open the second file.',f'Neither "{k} Line 1" nor "{k} Line 2" reads "Forgotten" in the Technician column.')],
 'SV-13757, SV-13761, S4-E2, S8-R4a, S8-R14',['S4-E2','S8-R4a','S8-R14'],'PRD v35 S4-E2 with S8-R4a and S8-R14: the exports must follow the same saved mark as the screen.')
k='TP-S11-24'
new('S11-24','S11-22','My Timesheets counts a 26-hour entry typed in by hand, with no tag',
 [me(k),DESK,cust(k),wo(k,1),MONTH,typed(k),f'{k} Ana has no other clocked work this month.'],
 MTS([f'The "{k} Line 1" entry is listed with no "Forgotten" tag. Its hours read 26.00, not struck through, with no "Not counted".','WO Hours on the card and in the Totals row read 26.00.']),
 'SV-13757, SV-14146, S4-E2, S11-E1',['S4-E2','S11-E1'],'PRD review answer 12, PRD v35 S11-E1: only an entry with the saved mark is left out, so a typed one counts.')
k='TP-S11-25'
new('S11-25','S11-22','My Timesheets counts a forgotten clock-out again once it is corrected',
 [me(k),DESK,cust(k),wo(k,1),MONTH]+forgot(k)+longer(k)+[f'{k} Ana has no other clocked work this month.'],
 MTS([f'The "{k} Line 1" entry is listed with no "Forgotten" tag. Its hours are not struck through and there is no "Not counted".','WO Hours on the card and in the Totals row read the new hours you noted.']),
 'SV-13757, SV-14146, S4-E2, S11-E1',['S4-E2','S11-E1'],'Answer 22, PRD v35 S4-E2 and S11-E1: correcting the times clears the mark, so the hours count.')
k='TP-S7-28'; J,A=f'{k} Jose Trucking',f'{k} José Trucking'
def cl(n,c): return [wo(k,n,c=c),f'{k} Ana clocked into "{k} Line {n}" for exactly 1.00 hours today'+CLK+'.']
new('S7-28','S7-19','Customers that differ only in an accent are not mixed when sorted',
 [RPT,DESK,tech(k,'Ana'),f'Have two customers whose names differ only in the accent: "{J}" and "{A}".','Create the four work orders below in this order, so their numbers go up from 1 to 4.']+cl(1,A)+cl(2,J)+cl(3,A)+cl(4,J)+['All four lines are marked Complete today.'],
 OPEN+[(f'Click the chevron on the {k} Ana row.','Four lines show under that name.'),
 ('Click the Customer column header.',f'A to Z: both {J} lines come first, then both {A} lines.'),
 ('Click the Customer column header.',f'Z to A: both {A} lines come first, then both {J} lines.')],
 'SV-13760, S7-R19',['S7-R19'],'Answer 26, PRD v35 S7-R19: the spelling decides, so one customer\'s lines stay together. No test covered two names that differ only in an accent.')
k='TP-S7-29'
new('S7-29','S7-19','Of two technicians that differ only in an accent, the plain name is first',
 [RPT,DESK,tech(k,'José','Jose'),cust(k),wo(k,1),wo(k,2),f'{k} José clocked into "{k} Line 1" for exactly 1.00 hours today'+CLK+'.',f'{k} Jose clocked into "{k} Line 2" for exactly 1.00 hours today'+CLK+'.','Both lines are marked Complete today.'],
 OPEN[:1]+[(OPEN[1][0],['The "Technician Production" report opens on the Completed tab, sorted by Technician A to Z.',f'{k} Jose is above {k} José.']),
 ('Click the Technician column header.',f'Z to A: {k} José is above {k} Jose.')],
 'SV-13760, S7-R19',['S7-R19'],'Answer 26, PRD v35 S7-R19: from A to Z the plain letter comes first.')
k='TP-S5-47'
new('S5-47','S5-16','An organization-wide labor rate that no counted line uses is not listed',
 [RPT,DESK,f'Have two organization-wide labor rates, "{k} Rate-Used" and "{k} Rate-Unused".',tech(k,'Ana'),cust(k),
  f'Have work order 1 for "{k} Customer" at this location with one approved line, "{k} Line 1", on labor rate {k} Rate-Used: Estimated time 1.00 hours, labor $100.00 and no parts, assigned to {k} Ana and marked Complete today.',f'No line is on {k} Rate-Unused.'],
 OPEN+[('Click the Labor Rate chip.',[f'{k} Rate-Used is listed.',f'{k} Rate-Unused is not listed.'])],
 'SV-13758, S5-R12, S5-R14',['S5-R12','S5-R14'],'PRD v35 S5-R12 now matches S5-R14 (PRD review item T10): a labor rate with no location is listed only while a counted line uses it. No test covered the unused one.')
json.dump(dict(update=list(U.values()),create=list(C.values()),remove=[],why=WHY),open(H+'/CHANGE-LIST.json','w'),ensure_ascii=False,indent=1)
print(len(U),'changed',len(C),'new')
