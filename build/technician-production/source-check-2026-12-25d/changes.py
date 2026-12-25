#!/usr/bin/env python3
"""FM - Sales by Technician: tests for the two PRD v35 rules that need old records or a location without a Shop Id (S4-E2, S11-E1, S6-R9a), after the staging search of 25 Dec 2026.
Base: authoring/FINAL-DRAFTS.json (327). Writes CHANGE-LIST.json; changes nothing else."""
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

STG="at Staging Heavy Duty - 9919, on staging, after this feature is deployed to staging."
TZ="Set your computer's time zone to Mountain Time (America/Edmonton), the time zone of Staging Heavy Duty - 9919."
new('S4-34','S4-24','A long entry from before ShopView kept the Forgotten mark shows no tag',
 ["Sign in as a user whose role has 'Page Access → Reports' and 'Work Orders → Create & Edit', "+STG,DESK,TZ,
  'Use work order S2-15119 (Villa Park Diesel & Fleet Repair) and its line "Diagnose - Engine". Admin Shopview clocked into that line on Sep 18, 2026 at 12:40 PM and out on Sep 20, 2026 at 7:06 PM, 54.43 hours, before ShopView started to keep the "Forgotten" mark.',
  'Do not edit that clock entry: it cannot be made again.','Mark the line "Diagnose - Engine" Complete today, if it is not Complete yet.',
  'Note the day the line was completed; the report must show that day (by default it shows this month).'],
 OPEN+[('Click the chevron on the Admin Shopview row.','The lines of Admin Shopview show.'),
 ('Find the line with Work Order "S2-15119".',['It reads Clocked Hrs 54.43.','Its Technician cell shows no tag.'])],
 'SV-13757, SV-13759, S4-E2, S6-R14a',['S4-E2','S6-R14a'],'Answer 21, PRD v35 S4-E2: entries closed before ShopView kept the flag are never flagged. Needs a record that already exists, so it runs on staging (Rule 151).')
new('S11-26','S11-22','My Timesheets counts a long entry from before the Forgotten mark existed',
 ["Sign in as Admin Shopview, whose role has 'Work Orders → View mode → Full View', "+STG,DESK,TZ,
  'Admin Shopview clocked into line "1" of work order S2-33016 (4 Star Truck Repair) on Sep 10, 2026 at 5:17 AM and out on Sep 14, 2026 at 4:04 AM, 94.79 hours, before ShopView started to keep the "Forgotten" mark. It is the only entry of Admin Shopview from Sep 8 to Sep 15, 2026.',
  'Do not edit that clock entry: it cannot be made again.'],
 MTS('My Timesheets opens.')+[('Click the Date Range chip.','The date panel opens.'),('On the calendar, click September 8, 2026.','September 8 is marked.'),('Click September 15, 2026.','September 8 to September 15 is marked.'),
 ('Click Apply.',['The entry on work order S2-33016 is listed with no "Forgotten" tag. Its hours are not struck through and there is no "Not counted".','WO Hours on the card and in the Totals row read 94.79.'])],
 'SV-13757, SV-14146, S4-E2, S11-E1, S11-R5',['S4-E2','S11-E1','S11-R5'],'Answer 21, PRD v35 S4-E2 and S11-E1: an old entry without the mark is counted. Needs a record that already exists, so it runs on staging (Rule 151).')
def loc(k): return ["Have a location \"%s Location\" whose \"Shop Id\" field is empty (Settings → Locations → New location)."%k]
def base(k,extra='',inv=False):
    A="Sign in as a user whose role has 'Page Access → Reports', 'Work Orders → View' and 'Work Orders → View mode → Full View'%s, at \"%s Location\"."%(extra,k)
    L=[A]+loc(k)+[DESK,tech(k,'Ana'),cust(k),wo(k),'Note the number work order 1 shows on its own page: it has no location number after the first letter (for example "S-48008", not "S2-48008").',f'{k} Ana clocked into "{k} Line 1" for exactly 1.00 hours today'+CLK+'.',f'"{k} Line 1" is marked Complete today.']
    return L+(['Work order 1 is invoiced today (status Invoiced).'] if inv else [])
k='TP-S6-37'
new('S6-37','S6-07','Work Order shows the number as saved at a location with no Shop Id',base(k),
 OPEN+[(f'Click the chevron on the {k} Ana row.',f'The Work Order cell of "{k} Line 1" shows the number you noted, with nothing added to it (for example "S-48008").')],
 'SV-13759, S6-R9a',['S6-R9a'],'Answer 25, PRD v35 S6-R9a: a number saved without a prefix shows as saved. A location with an empty Shop Id gives such numbers (seen on staging 25 Dec 2026: S-48008, S-44466).')
k='TP-S6-38'
new('S6-38','S6-08','Invoice shows the number as saved at a location with no Shop Id',base(k,", 'See Financial Data' and 'Invoicing & Payments → View'",True),
 OPEN+[('Click the Invoiced tab.','The Invoiced tab shows.'),(f'Click the chevron on the {k} Ana row.',f'The Invoice cell of "{k} Line 1" shows the number the invoice shows on its own page, with nothing added to it (for example "S-48008").')],
 'SV-13759, S6-R9, S6-R9a',['S6-R9','S6-R9a'],'Answer 25, PRD v35 S6-R9a: the rule holds on either tab.')
for key,fmt,F,cell in(('S8-29','CSV','file','A CSV downloads.'),('S8-30','PDF','file','A PDF downloads.')):
    k='TP-'+key
    new(key,'S8-04',f'The Expanded {fmt} shows a number as saved when there is no Shop Id',base(k,'',True),
     OPEN+[('Click the three dots at the top right of the report.','The menu opens.'),(f'Click "Download Expanded View ({fmt})".',cell),
     ('Open the downloaded file.',f'Under Work Order, "{k} Line 1" shows the number you noted, with nothing added to it (for example "S-48008").'),
     ('Go back to the report.','The report shows.'),('Click the Invoiced tab.','The Invoiced tab shows.'),('Click the three dots at the top right of the report.','The menu opens.'),
     (f'Click "Download Expanded View ({fmt})".',cell),('Open the second file.',f'Under Invoice, "{k} Line 1" shows the number the invoice shows on its own page, with nothing added to it (for example "S-48008").')],
     'SV-13759, SV-13761, S6-R9a, S8-R4',['S6-R9a','S8-R4'],'Answer 25, PRD v35 S6-R9a: the rule holds in the exports too.')
json.dump(dict(update=list(U.values()),create=list(C.values()),remove=[],why=WHY,staging_folder=['S4-34','S11-26']),open(H+'/CHANGE-LIST.json','w'),ensure_ascii=False,indent=1)
print(len(U),'changed',len(C),'new',[ (c['title'],len(c['title'])) for c in C.values()])
