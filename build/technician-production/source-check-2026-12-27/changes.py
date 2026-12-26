import json,os,copy
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H)
B=json.load(open(P+'/authoring/FINAL-DRAFTS.json')); D={d['key']:d for d in B}
AUTO='AUTOMATION: Not available on Build to test Yet - Last checked 12/26/2026'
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

CLK=' (Reports → Timesheet Activities → New, with Start and End exactly that long apart)'
def clocked(k,who='Ana',n=1,h='1.00 hour'): return f'{k} {who} clocked into "{k} Line {n}" for exactly {h} today{CLK}.'
def done(k,n=1): return f'"{k} Line {n}" is marked Complete today.'
MSG='Chris Ward, Slack, 26 Dec 2026 (new version v26.52.3-c7d8395)'
BIG='Use a location and a date range where one technician has more than 500 lines (for example South Dallas Service Center with Date "Last year": in Column Selection turn on Jobs and pick a technician whose Jobs is above 500).'
STG=", on staging, after this feature is deployed to staging and switched on for that shop."
YEAR=[('Click the Date chip.','The Date panel opens.'),('Click "Last year".','"Last year" is picked.')]
def org(k): return ['Make a second organization (shop): signed in as Admin, open the address of the test site with /register at its end. Fill Administrator Email (an address whose inbox you can open and that no ShopView user has yet), Administrator First Name, Administrator Last Name, Company Name "%s Organization" and Work Order Start Number 1, then click Register.'%k,
 'Open the email that says you have been invited to join that organization, click Accept Invitation, type a password in Password and in Repeat Password, and click Login. You are now signed in as the administrator of the new organization, on its Locations page.',
 'Make its first location: click New Location, fill Name "%s Location", Shop Id "T1", Address 1, City, Country, then State/Province, ZIP/Postal Code, Timezone and Telephone, and click Save & Close.'%k,
 'The on/off switch of Technician Production is off for this new organization. It was turned on only for the main test shop.']
new('S6-39','S6-01','A technician with over 500 lines shows every line as you scroll',
 [RPT,DESK,BIG,'Make sure Lines is "All lines" and the table is sorted by Technician A to Z (the default).'],
 OPEN+YEAR+[('Press Escape to close the panel.','The table shows last year.'),('Click the Technician chip.','The Technician panel opens.'),
 ('In the Technician list, leave only the technician with more than 500 lines selected.','Only that technician is selected.'),('Press Escape to close the panel.','Only that technician has a row.'),
 ('Click the three dots at the top right of the report.','The menu opens.'),('Click "Download Expanded View (CSV)".','A CSV downloads.'),
 ('Click the chevron on the technician row.','The lines load and show, newest first.'),
 ('Scroll slowly to the last line of the technician.',['More lines keep loading as you scroll, until the last one.','The last line on screen has the same Date, Work Order and WO Line as the last line in the CSV.']),
 ],'SV-13759, S6-R1, S6-R6, S8-R3',['S6-R1','S6-R6','S8-R3'],MSG+': lines now load when a technician is expanded. In the new version they come 500 at a time, so a technician with more lines could stop short.')
new('S6-40','S6-01','Sorting a technician with over 500 lines sorts all of their lines',
 [RPT,DESK,BIG],
 OPEN+YEAR+[('Press Escape to close the panel.','The table shows last year.'),('Click the Technician chip.','The Technician panel opens.'),
 ('In the Technician list, leave only the technician with more than 500 lines selected.','Only that technician is selected.'),('Press Escape to close the panel.','Only that technician has a row.'),
 ('Click the chevron on the technician row.','The first lines show. Do not scroll down.'),
 ('Click the Subtotal column header.','The lines sort by Subtotal, highest first. The technician stays open.'),
 ('Click the three dots at the top right of the report.','The menu opens.'),('Click "Download Expanded View (CSV)".','A CSV downloads.'),
 ('In the CSV, find the highest Subtotal among the line rows.','The first line on screen shows that same Subtotal: it is the highest of all the lines, not only of the lines loaded before the sort.')],
 'SV-13760, SV-13759, S7-R13, S7-R18, S6-E1',['S7-R13','S7-R18','S6-E1'],MSG+': lines load in parts now, so a sort could order only the part already on screen.')
new('S6-41','S6-01','Changing the date while lines are still loading leaves no old lines behind',
 [RPT,DESK,BIG,'That technician has fewer lines this month than last year.'],
 OPEN+YEAR+[('Press Escape to close the panel.','The table shows last year.'),('Click the double chevron in the column header row.','The technicians open and their lines start to load.'),
 ('Click the Date chip straight away.','The Date panel opens.'),('Click "This month" at once.','"This month" is picked.'),('Press Escape to close the panel.','The table loads this month.'),
 ('Wait 30 seconds without clicking anything.','Every technician is closed, and no line of last year shows.'),
 ('Click the chevron on the technician row.','Every line shown has a Date in this month.')],
 'SV-13759, S6-E1, S6-R8',['S6-E1','S6-R8'],MSG+': lines load on their own now. Timing check: a filter changed before the lines arrive must not bring back the old lines.')
new('S6-42','S6-01',"When a technician's lines cannot load, Retry loads them",
 ["Sign in as a user whose role has 'Page Access → Reports'"+STG,DESK,'Pick a location and a technician with many lines last year, so the lines take a moment to load (for example the technician with the most Jobs; turn on Jobs in Column Selection).','Be ready to turn off your computer\'s internet connection quickly (for example the Wi-Fi switch).'],
 OPEN+YEAR+[('Press Escape to close the panel.','The table shows last year.'),('Click the chevron on the row of the technician you picked.','The lines start to load.'),
 ('Turn off your internet connection before the lines show.',['Under that technician a message says that the lines could not load, with a "Retry" button.','The technician rows and the Totals row still show their figures.']),
 ('Turn the internet connection on again.','The connection is back.'),('Click "Retry" under the technician.','The message goes away and the lines of that technician show.')],
 'SV-13759, SV-13762, S6-R1, S9',['S6-R1'],MSG+': "Loading problems: there is a new error screen with a Retry button". On the QA site a lost connection sends you to the page that wakes the site, so this runs on staging.')
new('S9-11','S9-01','When the report cannot load, it says so and Retry loads it',
 ["Sign in as a user whose role has 'Page Access → Reports'"+STG,DESK,'Use a location with a year of finished work, so the report takes a few seconds to load (for example Staging Heavy Duty - 9919).','Be ready to turn off your computer\'s internet connection quickly (for example the Wi-Fi switch).'],
 OPEN+YEAR+[('Press Escape to close the panel.','The report starts to load last year.'),
 ('Turn off your internet connection before the figures show.',['A message above the table says that the report could not load and asks you to try again, with a "Retry" button.','The table does not say "No record matches these filters".']),
 ('Turn the internet connection on again.','The connection is back.'),('Click "Retry".','The message goes away and the technicians and the Totals row of last year show.')],
 'SV-13762, S9',['S9-R1'],MSG+': "Loading problems: there is a new error screen with a Retry button". On the QA site a lost connection sends you to the page that wakes the site, so this runs on staging.')
new('S9-12','S9-01','With Technician Production switched off, the report cannot be found or opened',
 ["Sign in as the administrator of a second organization, made as below; its role Admin has 'Page Access → Reports'.",DESK]+org('TP-S9-12'),
 [('Click Reports in the top menu.',['The Reports menu opens.','Technician Production is not listed.','The other reports of the Performance group are listed: "Sales", "Technician Efficiency", "Technician Utilization", "Advisor Analysis", "Shop Efficiency", "Work In Progress", "Sales By Customer" and "Sales By Representative".']),
 ('Open the address of the test site with /reports/technician-production at its end.','Technician Production does not open. An error page shows instead.')],
 'SV-12778, SV-13754, S1-R1',['S1-R1'],MSG+': "On/off switch: the feature now has one ... When it is off, the report is hidden".')
new('S11-27','S11-01','With Technician Production switched off, My Timesheets shows no summary card',
 ["Sign in as the administrator of a second organization, made as below; its role Admin has 'Work orders → View mode → Full View'.",DESK]+org('TP-S11-27')+['Make a department in it (Settings → Departments → New Department): a new organization has none.','In Settings → Staff, put your own administrator record in that department and turn Time Clock on, so that My Timesheets is in your profile menu.'],
 MTS(['My Timesheets opens, with its Date Range chip and its table.','No summary card with WO Hours, Completed Hours and Invoiced Hours shows above the table.']),
 'SV-14146, S11-R1',['S11-R1'],MSG+': "On/off switch: ... When it is off, ... My Timesheets looks as it did before".')
new('S4-35','S4-28',"Saving a finished line again keeps a deleted technician's share",
 [RPT.replace("'Page Access → Reports'","'Page Access → Reports', 'Work orders → View mode → Full View' and 'Work order lines → Create & Edit'"),DESK,
  'Use a location where no other deleted technician has a line completed this month (a location made for this test, if yours has one).',
  tech('TP-S4-35','Ana','Dan'),cust('TP-S4-35'),
  'Have work order 1 for "TP-S4-35 Customer" at this location with two approved lines, "TP-S4-35 Line 1" and "TP-S4-35 Line 2". Line 1 has Estimated time 2.00 hours, labor $200.00 and no parts.',
  '"TP-S4-35 Line 1" is assigned to TP-S4-35 Ana and TP-S4-35 Dan and nobody clocked it.','"TP-S4-35 Line 1" is marked Complete today. "TP-S4-35 Line 2" is not complete, so the work order stays open.',
  'After that work, the staff record of TP-S4-35 Dan was deleted (Settings → Staff, Delete).'],
 [('Open work order 1.','The work order opens with its two lines.'),('Click the title of "TP-S4-35 Line 1".','The Edit Line window opens. Under Technicians it lists TP-S4-35 Ana.'),
 ('In Description, type "Checked again".','The text shows.'),('Click "Save & close".','The window closes and the line stays Complete.'),('Wait 30 seconds.','30 seconds have passed.')]+OPEN[:1]+
 [('Click Technician Production in the Performance group.',['TP-S4-35 Ana reads Estimated Hrs 1.00 and Labor Earned $100.00, half of the line and not all of it.','The "Deleted technician" row reads Estimated Hrs 1.00 and Labor Earned $100.00.'])],
 'SV-13757, S4-E6, S2-R4',['S4-E6','S2-R4'],MSG+': "Deleted technicians: they now stay on lines they already finished". Saving the line again must not move their half to the others (check 1 of the zero-leak checks: save with nothing important changed).')
new('S4-36','S4-18','A leftover cent stays with the same technician after a sort or filter',
 [RPT,DESK,tech('TP-S4-36','Ana','Ben','Cal'),cust('TP-S4-36'),wo('TP-S4-36'),'"TP-S4-36 Line 1" is assigned to TP-S4-36 Ana, TP-S4-36 Ben and TP-S4-36 Cal and nobody clocked it.',done('TP-S4-36')],
 OPEN[:1]+[('Click Technician Production in the Performance group.',['One of the three technicians reads Estimated Hrs 0.34, the other two 0.33.','One of the three reads Labor Earned $33.34, the other two $33.33. Write down who has 0.34 and who has $33.34.']),
 ('Click the Technician column header.','The technicians change order. The 0.34 and the $33.34 are still with the technicians you wrote down.'),
 ('Click the Technician chip.','The Technician panel opens.'),('In the Technician list, leave only the technician who has $33.34 selected.','Only that technician is selected.'),
 ('Press Escape to close the panel.','That technician still reads Labor Earned $33.34.'),
 ('Click the three dots at the top right of the report.','The menu opens.'),('Click "Download Summary (CSV)".','A CSV downloads.'),('Open the downloaded file.','That technician reads Labor Earned 33.34.')],
 'SV-13757, SV-13761, S4-R19, S8-R3',['S4-R19','S8-R3'],MSG+': the calculation was rebuilt and a leftover cent or 0.01 hour may go to a different technician than before. It must then be the same technician everywhere.')
CL=dict(update=[],create=list(C.values()),remove=[],staging_folder=['S6-42','S9-11'],why=WHY)
json.dump(CL,open(H+'/CHANGE-LIST.json','w'),ensure_ascii=False,indent=1); print(len(CL['create']),'new')
