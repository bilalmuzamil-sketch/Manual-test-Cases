# W4: Stories 8 and 11 (REPORT-E.md; G-07, 08, 09, 14, 15, 16, 17 and 24 for 10008396). Run: python3 drafts-W4.py -> drafts-W4.json
import json,os,re
from fx import load, dump, KEY, LIVE
HERE=os.path.dirname(os.path.abspath(__file__))
E={}; N=[]
REJECTED=[]
NOTES=[]
NOTYET='AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026'
EDITOR='Open the downloaded file in a plain text editor (for example Notepad or TextEdit).'

def rep(L,old,new):
    """replace one whole item, or a part of exactly one item"""
    hit=[i for i,x in enumerate(L) if old in x]
    assert len(hit)==1,(len(hit),old)
    L[hit[0]]=L[hit[0]].replace(old,new)
def drop(L,item): assert L.count(item)==1,item; L.remove(item)
def after(L,item,new): assert L.count(item)==1,item; L.insert(L.index(item)+1,new)
def split(d,n,parts):
    """step n (from 1) becomes several (step, [results])"""
    d['steps'][n-1:n]=[p[0] for p in parts]; d['exp'][n-1:n]=[p[1] for p in parts]
def at(d,n,old):  assert d['steps'][n-1]==old,(d['id'],n,d['steps'][n-1])
def save(d,finding,kind,why):
    if kind=='content':
        last=d['tail'][-1]; assert last.startswith('AUTOMATION')
        d['tail']=['',NOTYET if ('Not available' in last or 'HOLD' in last) else 'AUTOMATION: READY']
    assert d['id'] not in E
    E[d['id']]=dict(d,finding=finding,kind=kind,why=why)

# ---------------------------------------------------------------- Story 8, edits
d=load(10008406)
at(d,11,'Open the downloaded file.'); d['steps'][10]=EDITOR
rep(d['exp'][10],'TP-S8-31 Ana reads Estimated Hrs 3.00 and Labor Earned $300.00: both lines.','TP-S8-31 Ana reads Estimated Hrs 3.00 and Labor Earned 300.00 (plain numbers, no "$"): both lines.')
save(d,'E-01, E-03','content','A CSV holds plain numbers, so the old "$300.00" would have failed a correct file. Opened in a text editor, 3.00 and 300.00 show exactly as saved.')

d=load(10006361)
rep(d['pre'],'TP-S8-5 Ana clocked into "TP-S8-5 Line 1"','TP-S8-5 Ben clocked into "TP-S8-5 Line 1"')
rep(d['pre'],'TP-S8-5 Ben clocked into "TP-S8-5 Line 2"','TP-S8-5 Ana clocked into "TP-S8-5 Line 2"')
rep(d['exp'][7],'The table sorts by Subtotal, TP-S8-5 Ana first.','The table sorts by Subtotal, highest first: TP-S8-5 Ben ($250.00) comes before TP-S8-5 Ana ($100.00).')
rep(d['exp'][10],"TP-S8-5 Ana's row comes before TP-S8-5 Ben's, as on screen.","TP-S8-5 Ben's row comes before TP-S8-5 Ana's, as on screen.")
save(d,'E-02','content','Ana came first both by Subtotal and by name, so a file that ignored the sort still passed. Now Ben has the higher Subtotal, and only a sorted file lists Ben first.')

d=load(10006370)
at(d,5,'Open the downloaded file.'); d['steps'][4]=EDITOR
save(d,'E-03','content','A spreadsheet app shows +0.50 as 0.5 and 1500.00 as 1500, so a correct file looked wrong. A text editor shows the file as it was saved.')

d=load(10006452)
at(d,5,'Open the downloaded file in a spreadsheet app.'); d['steps'][4]=EDITOR
rep(d['exp'][4],'Row 1 starts with "Date Range:"','The first line starts with "Date Range:"')
rep(d['exp'][4],"Unassigned's ELR is an empty cell.","Unassigned's ELR is empty (nothing between its two commas).")
save(d,'E-03','content','A spreadsheet app shows +0.50 as 0.5, so a correct file looked wrong. A text editor shows the file as it was saved.')

d=load(10006372)
at(d,5,'Open the downloaded file.'); d['steps'][4]=EDITOR
rep(d['exp'][4],'The Customer cell reads the name with no spaces before or after it, as the screen shows it.','On the "TP-S8-16 Line 1" row the customer reads TP-S8-16 Spaced Customer, with no space between the name and the comma or quote mark on either side.')
save(d,'E-03','content','Spaces before or after a name cannot be seen in a spreadsheet cell, so a wrong file passed. In a text editor they can be seen.')

d=load(10006364)
rep(d['pre'],"Sign in as a user whose role has 'Page Access → Reports', at the test location.","Sign in as a user whose role has 'Page Access → Reports', at the test location. This user can also open at least one other location.")
save(d,'E-05','wording','For a user with only one location that location is also "All locations", so the setup now says the user can open a second one.')

d=load(10006363)
rep(d['exp'][4],'The rows read "Unassigned", then "Deleted technician", then TP-S8-7 Ana, labelled as on screen.','The first row is "Unassigned" and the second is "Deleted technician", labelled as on screen.')
d['exp'][4].append('The other technicians follow A to Z, with TP-S8-7 Ana among them.')
save(d,'E-12','wording','On a shared test site other technicians stand between "Deleted technician" and TP-S8-7 Ana. That is right and no longer looks like a fault.')

d=load(10006365)
at(d,4,'In the Technician list, leave only TP-S8-9 Ben selected (clear every other technician).')
split(d,4,[('Click "Select all" to untick every technician.',['No technician is selected.']),('Tick TP-S8-9 Ben.',['Only TP-S8-9 Ben is selected.'])])
at(d,9,'Open the downloaded file.')
d['exp'][8]+=['The file has a TP-S8-9 Ben row and a Totals row with the same figures. There is no TP-S8-9 Ana row.']
save(d,'E-15','content',"Only the header line was read, so a file that still held Ana's row passed. The rows are now read too.")

d=load(10006366)
after(d['pre'],'"TP-S8-10 Line 1" is marked Complete today.','Have work order 2 for "TP-S8-10 Customer" at this location with one approved line, "TP-S8-10 Line 2": Estimated time 1.00 hours, labor $90.00 and no parts, on labor rate TP-S8-10 Rate-C. It is assigned to TP-S8-10 Ana, nobody clocked it, and it is marked Complete today.')
at(d,4,'Clear TP-S8-10 Rate-C.'); d['steps'][3]='Untick TP-S8-10 Rate-C.'
assert d['exp'][7]==['A "Labor Rates:" line lists "No labor rate" first, then TP-S8-10 Rate-A and TP-S8-10 Rate-B, and does not name TP-S8-10 Rate-C.']
d['exp'][7]=['A "Labor Rates:" line lists "No labor rate" first and then the other rates A to Z. It names TP-S8-10 Rate-A before TP-S8-10 Rate-B and does not name TP-S8-10 Rate-C.',
 'TP-S8-10 Ana reads Estimated Hrs 1.00 and Labor Earned $100.00, not 2.00 and $190.00: the Rate-C line is left out.']
save(d,'E-12, E-16','content','No work used the unticked labor rate, so nothing showed that the file leaves its work out. Now a line on that rate must be missing from the figures.')

d=load(10006359)
at(d,5,'Open the downloaded file.')
d['exp'][4].append('The last row is Totals, with the same figures as the Totals row on screen.')
save(d,'E-17','content','The Totals row of the Expanded file was never checked.')

d=load(10006377)
d['steps']+=['Click the three dots at the top right of the report.','Click "Download Summary (PDF)".']
d['exp']+=[['The menu opens.'],['A PDF downloads: the Summary of the same year has fewer than 1,000 rows.']]
save(d,'E-22','content','The limit counts the rows of the file you ask for, so the short Summary of the same year must still download. That was not checked.')

d=load(10006378)
live=LIVE[10006378]['preconditions']
m=re.match(r'<p><strong>(RUN THIS TEST AT THE END\. Before you run it, discuss with Bilal what is needed to run it\.)</strong></p><ul>(.*?)</ul>(<p><strong>What the data is.*)$',live,re.S); assert m
import html
pre=[html.unescape(x) for x in re.findall(r'<li>(.*?)</li>',m[2],re.S)]; assert len(pre)==5 and pre[4].startswith('After step 2, click the Date chip')
d['pre']=[m[1]]+pre[:4]; d['pics']=m[3]
at(d,2,'Click Technician Production in the Performance group.')
new=[('Click the Date chip.',['The Date panel opens.']),
 ('Click "This year" (if you run this in 2027, click "Last year").',['The report shows the year 2026.']),
 ('Click the Location chip.',['The Location panel opens.']),
 ('Click "Select all".',['Every location is selected.']),
 ('Press Escape to close the panel.',['The panel closes and the Location chip reads "All locations".'])]
d['steps'][2:2]=[a for a,_ in new]; d['exp'][2:2]=[b for _,b in new]
at(d,9,'Click "Download Expanded View (CSV)".')
assert d['exp'][8]==['No file downloads. The message "This report is too large to export. Narrow the date range or filters, then try again." shows.']
d['exp'][8]=['No file downloads. An error toast shows "This report is too large to export. Narrow the date range or filters, then try again." and fades after about 5 seconds.']
save(d,'E-08, G-15','content','The clicks that make the file too large stood in the preconditions, so the numbered steps alone downloaded a small file. They are now steps, and the message is checked to fade.')

# ---------------------------------------------------------------- Story 11, edits
d=load(10006411)
at(d,6,'Click one day of last month in the calendar.')
split(d,6,[('With the arrow beside the month, show last month in the calendar.',['The calendar shows last month.']),('Click one day of last month.',d['exp'][5])])
save(d,'E-06','wording','The calendar opens on this month, so the tester first has to go back one month.')

TZ="Set your computer's time zone to the location's time zone. Every day named below is the location's own date."
WIN='Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.'
d=load(10008084); after(d['pre'],WIN,TZ)
save(d,'E-07','wording','The day changes at the midnight of the location. On a computer set to another time zone the typed times would fall on other days.')

d=load(10008094); after(d['pre'],WIN,TZ)
rep(d['exp'][3],'The hours of the two rows add up to 26.00.','The two rows read 16.00 and 10.00 Total Hours (8:00 AM to midnight, and midnight to 10:00 AM), 26.00 together.')
save(d,'E-07','content',"The split of the entry over the two days depends on the location's midnight, so the computer needs the same time zone. The hours of each row are now stated.")

d=load(10008161)
assert len(d['exp'][1])==2 and d['exp'][1][0].startswith('The clock-in shows as one row')
row=d['exp'][1]
at(d,3,'Click the running time in the top bar (again if it opens the work order first), then Clock Out.')
done=d['exp'][2]
d['steps'][1:3]=['Click My Timesheets.','Click the Date Range chip.','Click "This month".','Click the running time in the top bar.','Click Clock Out.']
d['exp'][1:3]=[['My Timesheets opens.'],['The Date Range panel opens.'],row,['The Clock Out window opens. If the work order opens instead, click the running time once more.'],done]
save(d,'E-09','wording','The clock-in started yesterday, so the page is first set to dates that show it. The clock-out is now one click per step.')

d=load(10006413); drop(d['pre'],'"TP-S11-18 Line 1" is marked Complete today.')
save(d,'E-10','wording','The line does not need to be finished for this test, and clocking into a finished line is an odd thing to set up.')

d=load(10008085)
i=[k for k,x in enumerate(d['pre']) if x.startswith('Nobody edited that record')]; assert len(i)==1
d['pre'].insert(i[0]+1,'"TP-S11-22 Line 1" is marked Complete today, after that clock-out. "TP-S11-22 Line 2" is not complete.')
rep(d['exp'][3],'The "TP-S11-22 Line 1" clock-in is listed with the "Forgotten" tag. Its hours are struck through, with "Not counted" under them.','The "TP-S11-22 Line 1" clock-in is listed on two rows, one for each day, both with the "Forgotten" tag. The hours of both rows are struck through, with "Not counted" under them.')
d['exp'][3].append('Completed Hours reads Estimated Time 1.00: the finished line still counts there.')
at(d,5,'Point at the "Forgotten" tag.'); d['steps'][4]='Point at one of the "Forgotten" tags.'
save(d,'E-13, E-23','content','A clock-in of 24 hours or more covers two days, so it has two rows. The test now also shows that the forgotten hours are left out of WO Hours while the finished line still counts in Completed Hours.')

d=load(10008095)
rep(d['exp'][3],'The "TP-S11-25 Line 1" entry is listed with no "Forgotten" tag. Its hours are not struck through and there is no "Not counted".','The "TP-S11-25 Line 1" entry is listed on two rows, one for each day, with no "Forgotten" tag. The hours of the two rows add up to the new hours you noted. They are not struck through and there is no "Not counted".')
save(d,'E-13','wording','An entry this long covers two days, so it has two rows. A tester could have taken the second row for a fault.')

d=load(10008396)
rep(d['pre'],'The Date Range of My Timesheets is "Today": open My Timesheets, pick "Today" and leave the page. ShopView remembers it.','Open My Timesheets once, click the Date Range chip, click "Today" and leave the page. If the page opens on other dates in step 10, that is fine as long as they include today.')
at(d,4,'Click "Last year".'); assert d['exp'][3]==['"Last year" is picked.'] and d['exp'][4]==['The table shows last year.']
d['exp'][3]=['"Last year" is picked and the report starts to load last year.']; d['exp'][4]=['The panel closes. The table shows last year.']
save(d,'E-14, G-24','wording','No source says ShopView remembers the dates of My Timesheets, so the test no longer says it. The report starts to load on the click on "Last year", not when the panel closes.')

d=load(10006402)
rep(d['pre'],'"TP-S11-7 Line 1" is marked Complete today.','"TP-S11-7 Line 1" is marked Complete today. Work order 1 is not invoiced.')
d['exp'][1].append('Completed Hours reads Tech Time 1.50 and Invoiced Hours reads Tech Time 0.00.')
save(d,'E-18','content','Only the label "Tech Time" was checked. The card could have shown the 2.00 estimated hours under it.')

d=load(10006404)
after(d['pre'],'"TP-S11-9 Line 1" is marked Complete today.','Work order 1 is invoiced today (status Invoiced).')
assert d['exp'][1]==['My Timesheets opens.']
d['exp'][1].append('WO Hours reads 2.25. Completed Hours and Invoiced Hours each read Tech Time 1.50 and Estimated Time 2.00.')
save(d,'E-19','content','Invoiced Hours was 0.00 before and after the change and the first figures were not named. Now every figure changes in view.')

d=load(10006408)
after(d['pre'],'"TP-S11-13 Replace brake pads" is marked Complete today.','Work order 1 is invoiced today (status Invoiced).')
rep(d['exp'][1],"WO Hours reads 2.00 and Completed Estimated Time reads 2.00: TP-S11-13 Ana's share of the shared line only.","WO Hours reads 2.00. Estimated Time reads 2.00 under Completed Hours and under Invoiced Hours: TP-S11-13 Ana's share of the shared line only (3.00 × 2.00 ÷ 3.00).")
save(d,'E-20','content',"The technician's share was checked under Completed Hours only. Invoiced Hours is now checked too.")

d=load(10006412)
d['pre'].append('Have the link of My Timesheets ready, copied from the address bar by a user whose staff record has Time Clock on.')
d['steps']+=['Paste the My Timesheets link into the address bar.','Press Enter.']
d['exp']+=[['The link is in the address bar.'],['My Timesheets does not open.']]
save(d,'E-21, G-14','content','Only the missing menu entry was checked. A saved link must not open the page either.')

d=load(10006397)
rep(d['pre'],'TP-S11-2 Ana also clocked 1.00 hour of internal shop time today (Clock In on an internal activity).','TP-S11-2 Ana also has exactly 1.00 hour of internal time today, not overlapping (Reports → Timesheet Activities → New, with a department and no work order).')
d['exp'][1].append("The table's Totals row reads WO Hours 2.25, Internal Hours 1.00 and Total Hours 3.25 (2.25 + 1.00).")
save(d,'E-24, G-16','content','No test read Internal Hours and Total Hours against known figures. The internal time is now typed in, so it is exactly 1.00 hour.')

# ---------------------------------------------------------------- new tests, common parts
LEFT='Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on).'
SIGN="Sign in as a user whose role has 'Page Access → Reports', at the test location."
NEWREC='(Reports → Timesheet Activities → New, with Start and End exactly that long apart)'
OPEN=[('Click Reports in the top menu.',['The Reports menu opens.']),('Click Technician Production in the Performance group.',['The "Technician Production" report opens on the Completed tab.'])]
DOTS=('Click the three dots at the top right of the report.',['The menu opens.'])
ESC=('Press Escape to close the panel.',['The panel closes.'])
MTS=[('Click your name at the top right.',['The profile menu opens.']),('Click My Timesheets.',['My Timesheets opens.'])]
RANGE=('Click the Date Range chip.',['The Date Range panel opens.'])
def dl(kind): return (f'Click "Download {kind}".',['A CSV downloads.' if 'CSV' in kind else 'A PDF downloads.'])
def tech(k,*names):
    q=[f'"TP-{k} {n}"' for n in names]
    return f'Have a technician {q[0]}: active staff member at this location with Time Clock on.' if len(q)==1 else f'Have technicians {", ".join(q)}: active staff members at this location with Time Clock on.'
def cust(k): return f'Have a customer named "TP-{k} Customer".'
def wo(k,n,est,labor,parts='no parts',extra=''): return f'Have work order {n} for "TP-{k} Customer" at this location with one approved line, "TP-{k} Line {n}": Estimated time {est} hours, labor ${labor} and {parts}{extra}.'
def ana(k,view='Full View',more=''): return f'Sign in as "TP-{k} Ana", a technician at this location whose staff record has Time Clock on, whose role has {more}\'Work orders → View mode → {view}\'.'
def new(key,title,refs,pre,rows,finding,why,tail='AUTOMATION: READY'):
    N.append(dict(key=key,folder=key.split('-')[0],title=title,refs=refs,pre=pre,steps=[a for a,_ in rows],exp=[b for _,b in rows],tail=['',tail],pics=[],finding=finding,why=why))

k='S8-32'
new(k,'An export of clocked lines only says so and leaves the other lines out','SV-13761, S8-R3, S8-R9',
 [SIGN,WIN,LEFT,tech(k,'Ana','Ben'),cust(k),wo(k,1,'1.00','100.00'),
  f'TP-{k} Ana clocked into "TP-{k} Line 1" for exactly 1.00 hour today {NEWREC}.',f'"TP-{k} Line 1" is marked Complete today.',
  wo(k,2,'2.00','200.00'),f'"TP-{k} Line 2" is assigned to TP-{k} Ben, nobody clocked it, and it is marked Complete today.'],
 OPEN+[('Click the Lines chip.',['The Lines panel opens.']),('Click "Clocked lines only".',[f"TP-{k} Ana's row shows. There is no TP-{k} Ben row."]),DOTS,dl('Expanded View (CSV)'),
  (EDITOR,['The header has the line "Lines: Clocked lines only".',f'"TP-{k} Line 1" is in the file. "TP-{k} Line 2" and TP-{k} Ben are not.'])],
 'E-25','No test downloads a file with Lines set to "Clocked lines only".')

k='S8-33'
new(k,'The Technicians line starts with Unassigned, then Deleted technician','SV-13761, S8-R10',
 [SIGN,WIN,LEFT,tech(k,'Ana','Ben','Cal','Dan'),cust(k)]+
 [x for n,who in ((1,'Ben'),(2,'Ana'),(3,'Cal')) for x in (wo(k,n,'1.00','100.00'),f'"TP-{k} Line {n}" is assigned to TP-{k} {who}, nobody clocked it, and it is marked Complete today.')]+
 [wo(k,4,'1.00','100.00'),f'"TP-{k} Line 4" is assigned to nobody, nobody clocked it, and it is marked Complete today.',
  wo(k,5,'1.00','100.00'),f'Only TP-{k} Dan is assigned to "TP-{k} Line 5", nobody clocked it, and it is marked Complete today.',
  f'After that work, the staff record of TP-{k} Dan was deleted (Settings → Staff, Delete).'],
 OPEN+[('Click the Technician chip.',['The Technician panel opens with every technician selected.']),(f'Untick TP-{k} Cal.',[f'TP-{k} Cal is not selected.']),
  ('Press Escape to close the panel.',[f'The panel closes. There is no TP-{k} Cal row.']),DOTS,dl('Summary (CSV)'),
  ('Open the downloaded file.',['A "Technicians:" line lists "Unassigned" first, then "Deleted technician", then the other technicians A to Z.',f'TP-{k} Ana comes before TP-{k} Ben. TP-{k} Cal is not named and has no row.'])],
 'E-26','The order of the names on the "Technicians:" line, with Unassigned and Deleted technician first, was never checked.')

k='S8-34'
new(k,'The Summary leaves out Location and Billed Labor Rate shown on screen','SV-13761, S8-R5',
 [f"Sign in as a user whose role has 'Page Access → Reports', at two locations, TP-{k} Location-A and TP-{k} Location-B, with TP-{k} Location-A active.",WIN,LEFT,tech(k,'Ana'),cust(k),
  wo(k,1,'1.00','100.00').replace('at this location',f'at TP-{k} Location-A'),f'TP-{k} Ana clocked into "TP-{k} Line 1" for exactly 1.00 hour today {NEWREC}.',f'"TP-{k} Line 1" is marked Complete today.'],
 OPEN+[('Click Column Selection.',['The Column Selection list opens.']),('Turn on Jobs.',['The Jobs column shows.']),('Turn on Billed Labor Rate.',['The Billed Labor Rate column shows.']),
  ('Press Escape to close the panel.',['The list closes.']),('Click the Location chip.',['The Location panel opens.']),('Click "Select all".',['Both locations are selected.']),
  ('Press Escape to close the panel.',['The panel closes. The Location column shows.']),DOTS,dl('Summary (CSV)'),
  ('Open the downloaded file.',['The column headers read, in this order: Technician, Jobs, Estimated Hrs, Clocked Hrs, Labor Delta, ELR, Labor Earned, Parts Earned, Subtotal.','There is no Location and no Billed Labor Rate column.'])],
 'E-27','The Summary must leave out Location and Billed Labor Rate, but no test has them on screen when it downloads.')
N[-1]['pre'][3]=f'Have a technician "TP-{k} Ana": active staff member at TP-{k} Location-A with Time Clock on.'

k='S8-35'
new(k,'In the Expanded CSV lines have no Jobs and technicians no labor rate','SV-13761, S8-R4, S8-R15, S8-R16, S6-R13',
 [SIGN,WIN,LEFT,tech(k,'Ana'),cust(k),f'Have a labor rate named "TP-{k} Rate" at $100.00 per hour at this location.',
  wo(k,1,'2.00','200.00',extra=f', on labor rate TP-{k} Rate'),f'TP-{k} Ana clocked into "TP-{k} Line 1" for exactly 1.00 hour today {NEWREC}.',f'"TP-{k} Line 1" is marked Complete today.'],
 OPEN+[('Click Column Selection.',['The Column Selection list opens.']),('Turn on Jobs.',['The Jobs column shows.']),('Turn on Billed Labor Rate.',['The Billed Labor Rate column shows.']),
  ('Press Escape to close the panel.',['The list closes.']),DOTS,dl('Expanded View (CSV)'),
  ('Open the downloaded file in a spreadsheet app (for example Excel or Google Sheets).',[f'The TP-{k} Ana technician row has 1 under Jobs and an empty cell under Billed Labor Rate.',
   f'The "TP-{k} Line 1" row has an empty cell under Jobs. Under Billed Labor Rate it has 100, with no "$" and no "/hr" (the app may show 100 or 100.00).'])],
 'E-28','No test downloads the report with Jobs and Billed Labor Rate turned on.')

k='S8-36'; L=[f'TP-{k} Location-{x}' for x in 'ABC']
new(k,'The Locations line names the two locations picked out of three','SV-13761, S8-R12, S8-R3',
 [f"Sign in as a user whose role has 'Page Access → Reports', at three locations, {L[0]}, {L[1]} and {L[2]}, with {L[0]} active.",WIN,LEFT,
  f'Have a technician "TP-{k} Ana": active staff member at the three locations with Time Clock on.',cust(k)]+
 [x for n in (1,2,3) for x in (wo(k,n,'1.00','100.00').replace('at this location','at '+L[n-1]),f'"TP-{k} Line {n}" is assigned to TP-{k} Ana, nobody clocked it, and it is marked Complete today.')],
 OPEN+[('Click the Location chip.',[f'The Location panel opens. Only {L[0]} is selected.']),(f'Tick {L[1]}.',[f'{L[0]} and {L[1]} are selected.']),ESC,DOTS,dl('Expanded View (CSV)'),
  ('Open the downloaded file.',[f'The last header line starts with "Locations:" and names {L[0]} and {L[1]} only. It does not read "All locations".',f'"TP-{k} Line 1" and "TP-{k} Line 2" are in the file. "TP-{k} Line 3" is not.'])],
 'E-29','The files are tested with one location and with all of them, never with some of them.')

k='S8-37'
EMPTY='No file downloads. A warning toast shows "Empty export" with "Export didn\'t yield any results" and fades after about 5 seconds.'
new(k,'With every technician unticked a download makes no file','SV-13761, S8-N1, S5-N5',
 [SIGN,WIN,LEFT,tech(k,'Ana'),cust(k),wo(k,1,'1.00','100.00'),f'"TP-{k} Line 1" is assigned to TP-{k} Ana, nobody clocked it, and it is marked Complete today.'],
 [OPEN[0],(OPEN[1][0],OPEN[1][1]+[f'TP-{k} Ana has a row.']),('Click the Technician chip.',['The Technician panel opens with every technician selected.']),
  ('Click "Select all" to untick every technician.',['No technician is selected.']),('Press Escape to close the panel.',['The table shows "No record matches these filters".']),
  DOTS,('Click "Download Summary (CSV)".',[EMPTY]),DOTS,('Click "Download Expanded View (PDF)".',[EMPTY])],
 'E-30','With no technician selected the report is empty. A mistake here could download a file with everybody in it, and no test looks.')

k='S8-38'
new(k,'Negative parts keep their minus amount in the PDF and the CSV','SV-13761, S8-R14, S8-R15, S4-R18',
 [SIGN,WIN,LEFT,tech(k,'Ana','Ben'),cust(k),
  f'Have work order 1 for "TP-{k} Customer" at this location with a first approved line, "TP-{k} Line 1": Estimated time 1.00 hours, no labor, and one $100.00 part with a $117.61 discount on it (the part\'s three-dot menu → Add Part Fee / Discount), so its parts net -$17.61 (100.00 - 117.61).',
  f'Work order 1 also has a second approved line, "TP-{k} Line 2", assigned to TP-{k} Ben: Estimated time 1.00 hours, labor $100.00 and no parts. Nobody clocks into it. It keeps the whole work order above $0.00.',
  f'TP-{k} Ana clocked into "TP-{k} Line 1" for exactly 1.00 hour today {NEWREC}.','Both lines are marked Complete today.','Work order 1 is invoiced today (status Invoiced).'],
 OPEN+[('Click the Invoiced tab.',['The Invoiced tab shows.',f'On the TP-{k} Ana row Parts Invoiced and Subtotal both read (-$17.61).']),DOTS,dl('Summary (CSV)'),
  (EDITOR,[f'On the TP-{k} Ana row Parts Invoiced and Subtotal both read -17.61, with no "$" and no brackets.']),('Go back to the report.',['The report shows.']),DOTS,dl('Summary (PDF)'),
  ('Open the downloaded PDF.',[f'On the TP-{k} Ana row Parts Invoiced and Subtotal both read (-$17.61), as on screen.'])],
 'E-31','Negative money is checked on screen only, never in a downloaded file.')

k='S8-39'
new(k,'With Subtotal hidden the PDF shows Parts Earned in bold','SV-13761, S8-R14, S7-R7',
 [SIGN,WIN,LEFT,tech(k,'Ana'),cust(k),wo(k,1,'1.00','100.00','parts $50.00'),f'TP-{k} Ana clocked into "TP-{k} Line 1" for exactly 1.00 hour today {NEWREC}.',f'"TP-{k} Line 1" is marked Complete today.'],
 OPEN+[('Click Column Selection.',['The Column Selection list opens.']),('Turn off Subtotal.',['Subtotal disappears. Parts Earned is the last column, in bold.']),('Press Escape to close the panel.',['The list closes.']),
  DOTS,dl('Expanded View (PDF)'),('Open the downloaded file.',['There is no Subtotal column.',f'On the "TP-{k} Line 1" row Parts Earned $50.00 is bold and Labor Earned $100.00 is not.','The Parts Earned header and its figure in the Totals row are bold.'])],
 'E-32','Every PDF test has Subtotal as the bold column. With Subtotal off, Parts Earned takes its place.')

k='S8-40'
new(k,'A download that fails says so and works again afterwards','SV-13761, EH-S8',
 [SIGN,WIN,LEFT,tech(k,'Ana'),cust(k),wo(k,1,'1.00','100.00'),f'"TP-{k} Line 1" is assigned to TP-{k} Ana, nobody clocked it, and it is marked Complete today.',
  "Be ready to turn off your computer's internet connection (for example the Wi-Fi switch)."],
 [OPEN[0],(OPEN[1][0],OPEN[1][1]+[f'TP-{k} Ana has a row.']),DOTS,('Turn off your internet connection.',['The connection is off.']),
  ('Click "Download Summary (CSV)".',['No file downloads. An error toast shows "This report is too large to export. Narrow the date range or filters, then try again." and fades after about 5 seconds.']),
  ('Turn the internet connection on again.',['The connection is back.']),(DOTS[0],['The menu opens. "Download Summary (CSV)" shows no spinner.']),
  ('Click "Download Summary (CSV)".',['A CSV downloads. A toast shows "Success" with "Data exported successfully."'])],
 'E-33, G-07','No test makes a download fail, so a failure without any message would go unseen.')

k='S8-41'
new(k,'A customer name that looks like a formula shows as text in the CSV','SV-13761, Tech plan v11 section 9',
 [SIGN,WIN,LEFT,tech(k,'Ana'),'Have a customer named "=2+3".',f'Have a customer named "=1+1 TP-{k}".',
  wo(k,1,'1.00','100.00').replace(f'"TP-{k} Customer"','"=2+3"'),wo(k,2,'1.00','100.00').replace(f'"TP-{k} Customer"',f'"=1+1 TP-{k}"'),
  f'Both lines are assigned to TP-{k} Ana, nobody clocked them, and both are marked Complete today.'],
 OPEN+[DOTS,dl('Expanded View (CSV)'),('Open the downloaded file in a spreadsheet app (for example Excel or Google Sheets).',
  [f'The Customer cell of "TP-{k} Line 1" shows the text =2+3, not 5. An added \' in front of the text is fine.',f'The Customer cell of "TP-{k} Line 2" shows the text =1+1 TP-{k}, not an error. An added \' in front of the text is fine.'])],
 'E-34','A name that starts with "=" can run as a formula when the file is opened. The technical plan promises protection; the PRD does not mention it.',
 'AUTOMATION: HOLD - waiting on the PO (question 46)')

k='S8-42'
new(k,"A download right after a tab change has the new tab's figures",'SV-13761, S8-R3, S9-R7',
 [SIGN,WIN,LEFT,"Use a location with about a year of finished and invoiced work, so a tab change takes a moment to load, and where last year's Subtotal is not the same on Completed and on Invoiced.",
  'Do steps 6 to 8 quickly, one right after the other.'],
 OPEN+[('Click the Date chip.',['The Date panel opens.']),('Click "Last year".',['The report shows last year.']),('Press Escape to close the panel.',['The panel closes. Note the Subtotal in the Totals row: this is the Completed figure.']),
  ('Click the Invoiced tab.',['The Invoiced tab is selected. The old rows may still show.']),(DOTS[0],['The menu opens. If it cannot be opened yet, keep clicking until it opens.']),
  ('Click "Download Summary (CSV)".',['One CSV downloads, at once or after the Invoiced figures have loaded.']),
  ('Wait until the Invoiced figures show.',['The money columns read "Labor Invoiced" and "Parts Invoiced". Note the Subtotal in the Totals row: this is the Invoiced figure.']),
  (EDITOR,['The header reads "Tab: Invoiced" and the money columns read "Labor Invoiced" and "Parts Invoiced".','Subtotal in the Totals row is the Invoiced figure you noted, not the Completed one.'])],
 'E-35, G-09',"The old rows stay on screen while the new tab loads. A download in that moment could carry one tab's name and the other tab's figures.")

k='S11-31'; A,B=f'TP-{k} Location-A',f'TP-{k} Location-B'
new(k,'The My Timesheets card counts only the location you are signed in to','SV-14146, S11-R3, S11-R6, S11-R7, S11-R13',
 [f'Sign in as "TP-{k} Ana", a technician at two locations, {A} and {B}, whose staff record has Time Clock on, whose role has \'Work orders → View mode → Full View\'.',WIN,cust(k),
  wo(k,1,'2.00','200.00',extra=', Tech time 1.50 hours').replace('at this location','at '+A),wo(k,2,'5.00','500.00',extra=', Tech time 4.00 hours').replace('at this location','at '+B),
  f'TP-{k} Ana clocked into "TP-{k} Line 1" for exactly 1.00 hour and into "TP-{k} Line 2" for exactly 3.00 hours today (Reports → Timesheet Activities → New, at each line\'s own location, with Start and End exactly that long apart, the two records not overlapping).',
  'Both lines are marked Complete today and both work orders are invoiced today (status Invoiced).',f'TP-{k} Ana has no other clocked work this month.',f'Make sure {A} is the active location.'],
 MTS+[RANGE,('Click "This month".',['WO Hours on the card and in the Totals row read 1.00.','Completed Hours and Invoiced Hours each read Tech Time 1.50 and Estimated Time 2.00.']),MTS[0],
  ('Click the button under "Change Location:".',['The list of locations opens.']),(f'Click {B}.',[f'Work Orders opens at {B}.']),MTS[0],
  ('Click My Timesheets.',[f'My Timesheets opens. The figures of {A} do not show.']),RANGE,
  ('Click "This month".',['WO Hours on the card and in the Totals row read 3.00.','Completed Hours and Invoiced Hours each read Tech Time 4.00 and Estimated Time 5.00.'])],
 'E-36, G-08','No test has work at a second location, so a card that adds up both locations would pass everything.')

k='S11-32'
new(k,'The card counts clocked, completed and invoiced work each on its own day','SV-14146, S11-R3, S11-R6, S11-R7',
 [ana(k),WIN,TZ,'Prepare this case over two days and run it on the second day.',cust(k),wo(k,1,'2.00','200.00'),f'TP-{k} Ana clocked into "TP-{k} Line 1" for exactly 2.25 hours yesterday {NEWREC}.',
  f'"TP-{k} Line 1" is marked Complete today. Work order 1 is not invoiced.',wo(k,2,'1.00','100.00'),f'"TP-{k} Line 2" is assigned to TP-{k} Ana, nobody clocked it, and it was marked Complete yesterday.',
  'Work order 2 is invoiced today (status Invoiced).',f'TP-{k} Ana has no other work yesterday or today.'],
 MTS+[RANGE,('Click "Today".',['WO Hours reads 0.00.',f'Estimated Time reads 2.00 under Completed Hours ("TP-{k} Line 1") and 1.00 under Invoiced Hours ("TP-{k} Line 2").']),RANGE,
  ('Click "Yesterday".',['WO Hours reads 2.25.',f'Estimated Time reads 1.00 under Completed Hours ("TP-{k} Line 2") and 0.00 under Invoiced Hours.'])],
 'E-37','In every other test the clocking, the Complete mark and the invoice fall on the same day, so a card that uses the wrong date would pass.')

k='S11-33'
new(k,'The card counts lines assigned to the technician that nobody clocked','SV-14146, S11-R6, S11-E2, S4-R2',
 [ana(k),WIN,tech(k,'Ben'),cust(k),wo(k,1,'2.00','200.00'),f'"TP-{k} Line 1" is assigned to TP-{k} Ana, nobody clocked it, and it is marked Complete today. Work order 1 is not invoiced.',
  wo(k,2,'3.00','300.00'),f'"TP-{k} Line 2" is assigned to TP-{k} Ana and TP-{k} Ben, nobody clocked it, and it is marked Complete today.','Work order 2 is invoiced today (status Invoiced).',f'TP-{k} Ana has no other work today.'],
 MTS+[RANGE,('Click "Today".',['WO Hours reads 0.00.','Estimated Time reads 3.50 under Completed Hours (2.00 + half of 3.00) and 1.50 under Invoiced Hours (half of 3.00).'])],
 'E-38','A finished line nobody clocked goes to the technicians assigned to it, shared evenly. No test checks that on the card.')

k='S11-34'
new(k,"A clock running since yesterday counts only today's hours for Today",'SV-14146, S11-R5, S11-R4, S11-E1b',
 [ana(k),WIN,TZ,'Prepare this case the evening before you run it.',cust(k),wo(k,1,'2.00','200.00'),
  f'TP-{k} Ana clocked into "TP-{k} Line 1" yesterday at about 6:00 PM with Clock In in the top bar and has not clocked out. Run the test the next morning, less than 24 hours after that.',f'TP-{k} Ana has no other clock record yesterday or today.'],
 MTS+[RANGE,('Click "Today".',['WO Hours on the card reads the time since midnight (for example about 9.00 at 9:00 AM), not the whole time since the clock-in (about 15.00).','WO Hours and Total Hours in the Totals row read the same as the card.']),RANGE,
  ('Click "Yesterday".',['WO Hours on the card and in the Totals row read about 6.00 (6:00 PM to midnight).'])],
 'E-39','A clock left running over midnight is checked for its row only. The card and the Totals row must count just the hours inside the dates picked.')

k='S11-35'
new(k,"The day changes at the location's midnight, not the computer's",'SV-14146, S11-R5a, S11-R5',
 [ana(k),WIN,cust(k),wo(k,1,'1.00','100.00'),
  f"With the computer's time zone set to the location's, TP-{k} Ana was given one clock record on \"TP-{k} Line 1\" from yesterday 11:00 PM to today 1:00 AM, 2.00 hours in all (Reports → Timesheet Activities → New, with this Start and End).",f'TP-{k} Ana has no other clock record yesterday or today.',
  "After that, the computer's time zone was set about 5 hours ahead of the location's, and the browser was closed and opened again. Set the time zone back when the test is done.",'Run the test at a time when the computer and the location have the same date.'],
 MTS+[RANGE,('Click "Today".',['WO Hours on the card and in the Totals row read 1.00, not 2.00: only the hour after midnight at the location.']),RANGE,
  ('Click "Yesterday".',['WO Hours on the card and in the Totals row read 1.00: only the hour before midnight at the location.'])],
 'E-40','Technicians and testers often use a computer in another time zone. No test does, so a page that uses the midnight of the computer would pass.')

k='S11-36'
TOT='The Totals row reads WO Hours 2.25, Internal Hours 1.00 and Total Hours 3.25 (2.25 + 1.00). The forgotten hours are left out.'
new(k,'My Timesheets and Timesheet Activities give the same totals','SV-14146, S11-R5, S11-E1, KD-MTS-TOTALS',
 [ana(k,more="'Page Access → Reports', 'Timesheets → View' and "),WIN,TZ,'Prepare this case over two days of the same month.',cust(k),wo(k,1,'1.00','100.00'),wo(k,2,'1.00','100.00'),
  f'TP-{k} Ana clocked into "TP-{k} Line 1" for exactly 2.25 hours yesterday {NEWREC}.',
  f'After that, TP-{k} Ana clocked into "TP-{k} Line 2" yesterday with Clock In in the top bar, and clocked out today with Clock Out in the top bar, at least 24 hours after clocking in. Nobody edited that record.',
  f'TP-{k} Ana also has exactly 1.00 hour of internal time today, after that clock-out (Reports → Timesheet Activities → New, with a department and no work order).',f'TP-{k} Ana has no other clock record this month.'],
 MTS+[RANGE,('Click "This month".',[TOT,'WO Hours on the card reads 2.25.']),OPEN[0],('Click Timesheet Activities.',['Timesheet Activities opens.']),RANGE,('Click "This month".',['The table shows this month.']),
  ('Click the "Filter by Staff" chip.',['The staff list opens.']),(f'Click TP-{k} Ana.',[f"The table lists only TP-{k} Ana's records.",TOT.replace('The Totals row reads','The Totals row reads the same as on My Timesheets:')])],
 'E-41','The Product Owner changed the My Timesheets totals so that both pages give the same hours. No test puts the two side by side.')

k='S11-37'
new(k,'The next user on the same computer sees only their own figures','SV-14146, S11-R13, S11-R15',
 [ana(k),WIN,f'Have a second technician "TP-{k} Ben" at this location, whose staff record has Time Clock on, whose role has \'Work orders → View mode → Tech view\'. Have that sign-in ready.',cust(k),
  wo(k,1,'2.00','200.00',extra=', Tech time 1.50 hours'),f'TP-{k} Ana clocked into "TP-{k} Line 1" for exactly 2.25 hours today {NEWREC}.',wo(k,2,'1.00','100.00',extra=', Tech time 0.75 hours'),
  f'TP-{k} Ben clocked into "TP-{k} Line 2" for exactly 1.00 hour today {NEWREC}.','Both lines are marked Complete today.'],
 [MTS[0],('Click My Timesheets.',['WO Hours reads 2.25. Completed Hours reads Tech Time 1.50 and Estimated Time 2.00.']),MTS[0],('Click Logout.',['The sign-in page shows.']),
  (f'Sign in as TP-{k} Ben in the same browser, within 30 seconds.',[f'ShopView opens for TP-{k} Ben.']),MTS[0],
  ('Click My Timesheets.',[f'My Timesheets opens for TP-{k} Ben. WO Hours reads 1.00. Completed Hours has one row, Tech Time, reading 0.75.',f'The figures of TP-{k} Ana (2.25, 1.50 and 2.00) and an "Estimated Time" row never show, not even for a moment.'])],
 'E-42','Shop computers are shared. No test signs in a second person in the same browser right after the first.')

k='S11-38'
new(k,'A forgotten internal clock-in is left out of the Totals row','SV-14146, S11-E1, S11-E1a, S11-R5',
 [ana(k),WIN,TZ,'Prepare this case over two days of the same month.',f'TP-{k} Ana has exactly 1.00 hour of internal time yesterday (Reports → Timesheet Activities → New, with a department and no work order).',
  f'After that, TP-{k} Ana clocked in on a department yesterday with Clock In in the top bar and has not clocked out. Run the test more than 24 hours after that clock-in.',f'TP-{k} Ana has no other clock record this month.'],
 MTS+[RANGE,('Click "This month".',['The clock-in that is still open is listed with the "Forgotten" tag. Its hours are struck through, with "Not counted" under them.','The Totals row reads WO Hours 0.00, Internal Hours 1.00 and Total Hours 1.00: the forgotten hours are left out.'])],
 'G-17','Every forgotten clock-in in our tests is on a work order. A forgotten internal one could have been added to the Totals row unseen.')

REJECTED+=[
 dict(finding='G-16, part about 10006399 (S11-04)',reason='No change: 10006397 now reads Internal Hours and Total Hours against known figures. 10006399 is about rows that load later, and 60 typed records with a known sum would only make it harder to set up.'),
 dict(finding='E-26, setup line "Use a location where no other line was marked Complete this month"',reason='Left out of S8-33: a shared test site has no such location. The result now asks for the order of the names, which holds with other technicians in the list.'),
 dict(finding='E-33, setup with a year of data and the internet cut during the spinner',reason='Replaced by the way in G-07 (internet off before the click): same message, no race against the clock.'),
]
NOTES+=[
 dict(id=10008169,finding='E-01',kind='content',for_='W3 owns the other parts of this test',step='16. Open the downloaded file. (last step)',
  old='The TP-S5-50 Ana row has Labor Earned $100.00.',new='The TP-S5-50 Ana row has Labor Earned 100.00, or 100 in a spreadsheet app (a plain number, no "$").',
  why='A CSV holds plain numbers, so the old "$100.00" would have failed a correct file.'),
 dict(ids=[10008089],about='D-104 speaks of one "Forgotten" clock-in and one row, the same point as E-13: a clock-in of 24 hours or more, clocked out, has two rows. Not in my list, not drafted.'),
 dict(ids=[10006378],about='The line "RUN THIS TEST AT THE END ..." was a bold paragraph above the list. fx.dump puts the list first, so it is now the first item of the list (not bold). The paragraph "What the data is" and its list stay below, unchanged.'),
]

# ---------------------------------------------------------------- checks
UI=re.compile(r'\b(then|and) (click|press|type|tick|untick|open|paste|turn)\b',re.I)
for x in list(E.values())+N:
    n=x.get('id') or x['key']
    assert len(x['steps'])==len(x['exp']),n
    assert len(x['title'])<=80 and ';' not in x['title'],n
    assert all(x['exp']) and x['tail'][-1].startswith('AUTOMATION'),n
    t=json.dumps([x['pre'],x['steps'],x['exp']],ensure_ascii=False)
    assert 'Blocked' not in t,n
    assert not re.search(r'\bC?100\d{5}\b|\b(S\d+|D)-\d+\b(?<!TP-)',re.sub(r'TP-(S\d+|D)-\d+|SV-13755|S2-\d+','',t)),(n,'test number in tester text')
    for s in x['steps']: assert not UI.search(s),(n,s)
for i,x in E.items():
    a,b=dump(load(i)),dump(x); assert a!=b,i
    c=LIVE[i]; assert x['title']==load(i)['title']
    assert not re.search(r'leave only',json.dumps(x['steps'])),i
assert len({x['key'] for x in N})==len(N)
if __name__=='__main__':
    json.dump(dict(edits={str(k):v for k,v in E.items()},new=N,REJECTED=REJECTED,NOTES=NOTES),open(os.path.join(HERE,'drafts-W4.json'),'w'),ensure_ascii=False,indent=1)
    K=[x['kind'] for x in E.values()]
    print('content',K.count('content'),'wording',K.count('wording'),'new',len(N),'rejected',len(REJECTED),'notes',len(NOTES))
