"""W2 drafts (28 Dec 2026): REPORT-B findings and G-11, G-19, G-20. Run: python3 drafts-W2.py -> drafts-W2.json"""
import json,re,os
from fx import load,dump,KEY
E={}; N=[]; NOTES=[]; REJECTED=[]
READY=['','AUTOMATION: READY']; NOTYET='AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026'
HOLD=['','AUTOMATION: HOLD - waiting for the version that has this change on the QA site (Chris Ward, 28 Dec 2026)']
STD='Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on).'
WIN='Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.'

def sub(L,old,new):
    """replace old by new in exactly one item of L"""
    h=[i for i,x in enumerate(L) if old in x]; assert len(h)==1,(old,h); L[h[0]]=L[h[0]].replace(old,new)
def ins(d,after,*pairs):
    """insert (step, [results]) pairs after step number `after` (1-based)"""
    for k,(s,r) in enumerate(pairs): d['steps'].insert(after+k,s); d['exp'].insert(after+k,r if isinstance(r,list) else [r])
def step(d,n,s_old,s_new=None,r=None):
    assert d['steps'][n-1]==s_old,(d['id'],n,d['steps'][n-1])
    if s_new: d['steps'][n-1]=s_new
    if r is not None: d['exp'][n-1]=r
def out(d,finding,kind,why):
    if kind=='content' and any('Last checked against' in t for t in d['tail']):
        last=d['tail'][-1]; assert last=='AUTOMATION: READY' or last==NOTYET,last
        d['tail']=['',last]
    E[d['id']]=dict(d,finding=finding,kind=kind,why=why)

# ---------- date first (B-05, B-04, B-32, B-07) ----------
def one_day(label,month):
    return [('Click the Date chip.','The Date panel opens.'),
      (f'With the arrows beside the month and the year, show {month} in the calendar.',f'The calendar shows {month}.'),
      (f'In the calendar, click {label}.','The start date is set.'),
      (f'In the calendar, click {label} again.','The end date is set.'),
      ('Click "Apply".',f'The report shows {label}.')]
OLDDATE='All of them are dated Dec 26, 2026. The report opens on This month. If you run this test after December 2026, first click the Date chip and pick the choice that covers that day (Last month in January 2027, Last year later in 2027).'
def dated(d):
    assert d['steps'][1]=='Click Technician Production in the Performance group.'
    sub(d['pre'],OLDDATE,'All of them are dated Dec 26, 2026.')
    ins(d,2,*one_day('December 26, 2026','December 2026'))
for i in (10006254,10006255):
    d=load(i); dated(d)
    out(d,'B-05','wording','The report opens on This month, so from January 2027 the technician does not show: the day is now picked in the steps. The records and the result are the same.')
d=load(10006269); dated(d)
step(d,8,'Click the chevron on the Test-SV-13755 Shared Tech row.',r=['"Test-SV-13755 Shared Line" is listed with Estimated Hrs 2.00, Clocked Hrs 2.00 and Labor Earned $200.00.'])
ins(d,8,('Click the chevron on the "Deleted technician" row.','"Test-SV-13755 Shared Line" is listed with Estimated Hrs 1.00, Clocked Hrs 1.00 and Labor Earned $100.00.'))
out(d,'B-05, B-06','content','The day is now picked in the steps, and the deleted technician is checked on the line itself: the "Deleted technician" row also adds up the work of other deleted technicians.')

d=load(10006271)
assert d['exp'][1][1]=='The "Deleted technician" row reads Estimated Hrs 2.00 and Labor Earned $200.00.'
d['exp'][1][1]='There is a "Deleted technician" row.'
ins(d,2,('Click the chevron on the "Deleted technician" row.','"TP-S4-28 Line 1" is listed once, with Estimated Hrs 2.00 and Labor Earned $200.00: 1.00 hour and $100.00 for each of the two deleted technicians.'))
out(d,'B-06','content','The "Deleted technician" row adds up every deleted technician at the location, so its total can be higher than this one line. The figures are now read on the line.')

d=load(10008057)
exp_all=['TP-S4-30a Ana reads Labor Earned $225.01, exactly the two lines plus the whole fee ($200.00 + $25.01).']
assert d['steps'][2]=='Click the Technician chip.' and d['steps'][5]=='Press Escape to close the panel.' and exp_all[0][:-1] in d['exp'][17][0]
tech=list(zip(d['steps'][2:6],d['exp'][2:6])); tech[3]=(tech[3][0],['Only the TP-S4-30a Ana row and Totals show.']+exp_all)
def day(n): return [('Click the Date chip.','The Date panel opens.'),(f'In the calendar, click December {n}, 2026.','The start date is set.'),(f'In the calendar, click December {n}, 2026 again.','The end date is set.')]
AMT='TP-S4-30a Ana reads Labor Earned $112.50 or $112.51. Note it.'
P=list(zip(d['steps'][:2],d['exp'][:2]))+[('Click the Date chip.',['The Date panel opens.']),
  ('With the arrows beside the month and the year, show December 2026 in the calendar.',['The calendar shows December 2026.']),
  ('In the calendar, click December 26, 2026.',['The start date is set.']),('In the calendar, click December 27, 2026.',['The end date is set.']),
  ('Click "Apply".',['The report shows December 26 to 27, 2026.'])]+tech+day(26)+[('Click "Apply".',AMT)]+day(27)+[('Click "Apply".',[AMT,'The two amounts you noted add up to $225.00, $225.01 or $225.02: at most one cent away from $225.01.'])]
d['steps']=[s for s,_ in P]; d['exp']=[r if isinstance(r,list) else [r] for _,r in P]
out(d,'B-04','content','The work is from December 2026. From January 2027 the technician is not in the Technician list until the date is set, so the date now comes first. Both days together are read first, then each day alone.')

d=load(10008099)
sub(d['pre'],'Note the day the line was completed; the report must show that day (by default it shows this month).','Note the day the line was completed.')
ins(d,2,('Click the Date chip.','The Date panel opens.'),('With the arrows beside the month and the year, show the month in which the line was completed.','The calendar shows that month.'),
 ('In the calendar, click the day the line was completed.','The start date is set.'),('In the calendar, click the same day again.','The end date is set.'),('Click "Apply".','The report shows that day.'))
d['tail'][-1]=NOTYET
out(d,'B-32, B-29','content','The steps now set the report to the day the line was completed, and the test is marked as waiting: staging does not have the report yet.')

d=load(10008100)
step(d,4,'On the calendar, go back to September 2026 with the arrow beside the month and click September 8, 2026.','With the arrows beside the month and the year, show September 2026 in the calendar.',['The calendar shows September 2026.'])
ins(d,4,('In the calendar, click September 8, 2026.','September 8 is marked.'))
step(d,6,'Click September 15, 2026.','In the calendar, click September 15, 2026.')
step(d,7,'Click Apply.','Click "Apply".')
assert d['exp'][6][0].startswith('The entry on work order S2-33016 is listed with no "Forgotten" tag.')
d['exp'][6]=['Work order S2-33016 is listed five times, once for each day: Sep 10 (18.70 to 18.72 hours), Sep 11, Sep 12 and Sep 13 (24.00 hours each) and Sep 14 (4.07 or 4.08 hours).',
 'None of the five has a "Forgotten" tag, hours that are struck through or the words "Not counted".','WO Hours on the card and in the Totals row read 94.79.']
d['refs']=d['refs'].replace('S11-R5','S11-R5, S11-R5a'); d['tail'][-1]=NOTYET
out(d,'B-07, B-29','content','A clock-in that runs over midnight shows one row for each day, so this entry shows as five rows, not one. The test is marked as waiting: staging does not have the report yet.')

# ---------- wrong or too weak ----------
d=load(10006262)
sub(d['pre'],'labor $300.00 and parts $100.00.','labor $300.00 and one $100.00 part.')
k=[i for i,x in enumerate(d['pre']) if x.startswith('Work order 1 is invoiced today')][0]
d['pre'].insert(k,'Before it is invoiced, work order 1 gets a $50.00 labor discount on "TP-S4-19 Line 1" (the three-dot menu on the line\'s Labor row → Add Labor Fee / Discount, Flat Amount), a $25.00 part fee on its part (the part\'s three-dot menu → Add Part Fee / Discount, Flat Amount) and $15.00 of shop supplies (the pencil on Financial Info).')
tot=d['exp'][5]; assert len(tot)==2
step(d,6,'Click the Invoiced tab.',r=['The Invoiced tab shows.'])
ins(d,6,('Click the Date chip.','The Date panel opens.'),('Click "Today".',['The report shows today.']+tot+['Work order 1 is in both: $250.00 labor ($300.00 less $50.00) and $125.00 parts ($100.00 plus $25.00). The $15.00 of shop supplies is in neither.']),
 ('Click the chevron on the TP-S4-19 Ana row.','"TP-S4-19 Line 1" reads Labor Invoiced $250.00 and Parts Invoiced $125.00.'))
out(d,'B-01','content','One report was set to Today and the other stayed on This month, so the totals could not agree. Both are now on Today, and the work order carries a discount, a fee and shop supplies.')

d=load(10006261)
sub(d['pre'],'labor $100.00 and no parts','labor $100.00 and one $50.00 part')
assert len(d['exp'][4])==3 and '0.34 and Labor Earned $33.34' in d['exp'][4][1]
d['exp'][4][1:]=['One of the three reads Estimated Hrs 0.34, the other two read 0.33.','One of the three reads Labor Earned $33.34, the other two read $33.33. It may be another technician than the one with 0.34.',
 'Two of the three read Parts Earned $16.67, the third reads $16.66.','The three add back to 1.00 hour, $100.00 labor and $50.00 parts.']
out(d,'B-02','content','The PRD does not say that the technician with 0.34 hours also gets the extra cent, so a right app could fail. The line now also has a part, so the split of parts is checked too.')

d=load(10008402); p=d['pre']
i=[k for k,x in enumerate(p) if x.startswith('Have technicians "TP-S4-52 Ana", "TP-S4-52 Dan"')][0]; j=len(p); assert j-i==7 and 'deleted (Settings → Staff, Delete)' in p[-1]
p[i:]=['The records below are put on the test site ready-made, new ones for each run. They cannot be made on the screens: ShopView does not delete a technician who has clock entries.',
 'Technician "TP-S4-52 Ana": active staff member at this location with Time Clock on. A second technician, deleted after the work below.',
 'Work order 1 for "TP-S4-52 Customer" at this location with two approved lines, "TP-S4-52 Line 1" and "TP-S4-52 Line 2". Line 1 has Estimated time 2.00 hours, labor $200.00 and no parts. The vehicle on the work order has a VIN.',
 '"TP-S4-52 Line 1" is assigned to TP-S4-52 Ana and the deleted technician. The deleted technician clocked into it for exactly 1.00 hour today. TP-S4-52 Ana did not clock into it.',
 '"TP-S4-52 Line 1" was marked Complete today, before the technician was deleted. "TP-S4-52 Line 2" is not complete, so the work order stays open.']
step(d,5,'Click the title of "TP-S4-52 Line 1".',r=['The Edit Line window opens. Under Technicians it shows TP-S4-52 Ana.','It shows "Deleted technician" with an X.'])
step(d,6,'If "Deleted technician" has an X, click it. If it has none, go on.','Click the X on "Deleted technician".',['"Deleted technician" is no longer listed. TP-S4-52 Ana still is.'])
out(d,'B-03','content','The old setup deleted a technician who had clocked time, which ShopView refuses, so the record must be ready-made. A missing X no longer passes: the PRD says every deleted technician on a reopened line has one.')

d=load(10006247)
i=[k for k,x in enumerate(d['pre']) if 'for under 15 seconds' in x]; assert len(i)==1
d['pre'][i[0]]='Two clock-ins into "TP-S4-4 Line 1" today, one after the other (Clock In in the top bar, then Clock Out): TP-S4-4 Ana for about 5 seconds and TP-S4-4 Ben for about 20 seconds, less than 36 seconds together.'
out(d,'B-12','content','With two almost equal clock times a split by the clock looks the same as an even split. Now Ben clocks four times as long as Ana, so 1.00 for each proves the even split.')

d=load(10006266)
sub(d['pre'],"'Page Access → Reports'","'Page Access → Reports' and 'Timesheets → View'")
sub(d['pre'],'Have a technician "TP-S4-23 Ana": active staff member','Have technicians "TP-S4-23 Ana", "TP-S4-23 Ben": active staff members')
i=[k for k,x in enumerate(d['pre']) if x=='"TP-S4-23 Line 1" is marked Complete today.'][0]
d['pre'].insert(i,'"TP-S4-23 Line 1" is assigned to TP-S4-23 Ben, who does not clock into it.')
sub(d['pre'],'TP-S4-23 Ana is clocked into "TP-S4-23 Line 1" now and has not clocked out.','TP-S4-23 Ana has been clocked into "TP-S4-23 Line 1" for at least 10 minutes and has not clocked out.')
step(d,3,'Click the chevron on the TP-S4-23 Ana row.',r=['"TP-S4-23 Line 1" reads Clocked Hrs 0.00, Estimated Hrs 1.00 and Labor Earned $100.00 under TP-S4-23 Ana.','It has no "Not clocked" tag.','There is no TP-S4-23 Ben row: the line goes to the technician who clocked it.'])
assert d['steps'][3].startswith('In the second browser, click the running time') and len(d['steps'])==7
d['steps'][3:]=[]; d['exp'][3:]=[]
ins(d,3,('In the second browser, click the running time in the top bar.','Clock Out shows. If the work order opens instead, click the running time once more.'),
 ('Click Clock Out.','TP-S4-23 Ana is clocked out.'),('Wait 30 seconds.','30 seconds have passed.'),
 ('In the first browser, click Reports in the top menu.','The Reports menu opens.'),
 ('Click Timesheet Activities.','The record of TP-S4-23 Ana on "TP-S4-23 Line 1" is listed. Note its Total Hours.'),
 ('Click Reports in the top menu.','The Reports menu opens.'),
 ('Click Technician Production in the Performance group.','The report opens on the Completed tab.'),
 ('Click the chevron on the TP-S4-23 Ana row.','"TP-S4-23 Line 1" now reads the hours you noted in Clocked Hrs.'))
out(d,'B-13','content','While the clock runs the test now also checks that the line belongs to the technician who is clocked in, with no "Not clocked" tag. After clock-out the hours are compared with Timesheet Activities.')

d=load(10008155)
sub(d['pre'],'Have technicians "TP-S4-37 Ana", "TP-S4-37 Ben"','Have technicians "TP-S4-37 Ana", "TP-S4-37 Ben", "TP-S4-37 Cal"')
sub(d['pre'],'assigned to TP-S4-37 Ana first and then TP-S4-37 Ben','assigned to TP-S4-37 Ana first, then TP-S4-37 Cal, then TP-S4-37 Ben')
step(d,2,'Click Technician Production in the Performance group.',r=['TP-S4-37 Ana and TP-S4-37 Cal each read Estimated Hrs 1.00 and Labor Earned $100.00: half of the line each, not a third.'])
step(d,3,'Click the chevron on the TP-S4-37 Ana row.',r=['"TP-S4-37 Line 1" is listed with Estimated Hrs 1.00 and the "Not clocked" tag.'])
out(d,'B-16','content','Two technicians now stay on the line after the delete, so the test checks that they share it evenly.')

d=load(10006264)
for n in (3,6):
    x=d['exp'][n-1]; assert len(x)==1 and x[0].endswith('Clocked Hrs 1.50 and Labor Delta -1.50.'); x.append('It reads Labor Earned $0.00: a no-charge line bills nothing.')
d['refs']=d['refs'].replace('S4-R21','S4-R21, S4-R13')
out(d,'B-18','content','The line has a labor price of $200.00 but bills nothing. The test now also checks that no labor is paid for it.')

d=load(10008158)
step(d,7,'Click the double chevron in the column header row and start the stopwatch.'); assert d['exp'][6][1]=='Within 10 seconds every technician shows its lines.'; d['exp'][6].pop()
step(d,8,'Scroll down to the last technician.','When the stopwatch reads 10 seconds, scroll down to the last technician.',['Every technician you pass already shows its lines.','No loading indicator is left under any technician.'])
d['tail'][-1]=NOTYET
out(d,'B-31','content','Most technicians are below the screen, so nobody can see whether all of them loaded in time. Now the tester scrolls at 10 seconds and looks.')

# ---------- wording ----------
d=load(10006251); d['title']="A line counts at its work order's location, not where its clock was ended"
step(d,4,'In the Location list, leave only TP-S4-8 Location-A selected.','Make sure only TP-S4-8 Location-A is ticked.')
step(d,7,'In the Location list, leave only TP-S4-8 Location-B selected.','Tick TP-S4-8 Location-B.',['Both locations are ticked.'])
ins(d,7,('Clear TP-S4-8 Location-A.','Only TP-S4-8 Location-B is ticked.'))
out(d,'B-14','wording','The technician clocks out at the other location, but does not clock in there, so the title now says what is tested. One step with two clicks became two steps.')

OLD,NEW='"Save & Close"','"Save & close"'
def label(d): 
    h=[i for i,s in enumerate(d['steps']) if OLD in s]; assert len(h)==1; d['steps'][h[0]]=d['steps'][h[0]].replace(OLD,NEW)
d=load(10006250); label(d); out(d,'B-22','wording','The button in the Edit Line window reads "Save & close".')
d=load(10008153); label(d); step(d,2,'Click the title of "TP-S4-35 Line 1".',r=['The Edit Line window opens.'])
out(d,'B-22, G-19','wording','The button reads "Save & close". The PRD does not say which names this window lists for a finished line, so that sentence is gone.')
d=load(10008394); label(d); d['title']='SV-15130 - Editing an unfinished line does not bring back a deleted technician'
out(d,'B-22, B-23','wording','The title was longer than 80 characters, and the button reads "Save & close".')
d=load(10008395); label(d); d['title']='SV-15130 - A new lead technician keeps an edited line of a deleted technician'; sub(d['tail'],OLD,NEW)
out(d,'B-22, B-23','wording','The title was longer than 80 characters, and the button reads "Save & close".')

LAB=" (the three-dot menu on the line's Labor row → Add Labor Fee / Discount, Flat Amount)"; PART=" (the part's three-dot menu → Add Part Fee / Discount, Flat Amount)"
WHERE='The setup did not say where to add the fee or discount. ShopView has three places for it, and another place gives other figures.'
for i,t in ((10006252,'A $50.00 labor discount is put on "TP-S4-9 Line A"'),(10006253,'A $20.00 labor fee is put on "TP-S4-10 Line B"'),(10006256,'A $50.00 labor discount is put on "TP-S4-13 Line A"')):
    d=load(i); sub(d['pre'],t+'.',t+LAB+'.'); out(d,'B-24','wording',WHERE)
FV="'Page Access → Reports', 'Work Orders → View mode → Full View', 'See Financial Data'"
d=load(10006258); sub(d['pre'],'no labor, parts $300.00','no labor, one $300.00 part'); sub(d['pre'],'no labor, parts $100.00','no labor, one $100.00 part')
sub(d['pre'],'A $40.00 part discount is put on "TP-S4-15 Line A"\'s part.','A $40.00 part discount is put on "TP-S4-15 Line A"\'s part'+PART+'.'); out(d,'B-24','wording',WHERE+' It also says now that each line has one part: a flat discount counts for each piece.')
d=load(10008056); sub(d['pre'],'no labor, parts $300.00','no labor, one $300.00 part'); sub(d['pre'],'no labor, parts $100.00','no labor, one $100.00 part')
sub(d['pre'],'A $25.00 part fee is put on "TP-S4-29 Line A"\'s part.','A $25.00 part fee is put on "TP-S4-29 Line A"\'s part'+PART+'.'); sub(d['pre'],"'Page Access → Reports', 'See Financial Data'",FV)
out(d,'B-24, B-25','wording',WHERE+' The role can now also open the work order, which the test needs.')
d=load(10006259); sub(d['pre'],'A $10.00 part discount and a $5.00 part fee are put on that part.','A $10.00 part discount and a $5.00 part fee are put on that part'+PART+'. Each counts for both pieces, so the parts come to $90.00 ($100.00, plus 2 × $5.00, less 2 × $10.00).')
sub(d['pre'],"'Page Access → Reports', 'See Financial Data'",FV)
out(d,'B-24, G-20, B-25','wording','The setup now says where to add the fee and discount and that they count for each of the 2 pieces. The role can now also open the work order, which the test needs.')

for i,(rep) in {10006416:'Technician Efficiency',10006417:'Sales By Customer',10006418:'Technician Utilization',10006419:'Sales By Representative'}.items():
    d=load(i); assert rep in d['title']
    d['pre'].append('Other people also work on staging. If a figure differs, look in that row for a work order, invoice or clock record that was changed after 25 Dec 2026. A difference that comes from exactly that record does not count. If you find no such record, mark the test Failed.')
    d['tail'][-1]=NOTYET
    out(d,'B-28, B-29','wording','It now says how to tell a defect from a change that somebody made on staging, and it is marked as waiting: staging does not have the feature yet.')
d=load(10006420); d['tail'][-1]=NOTYET
out(d,'B-29','wording','It is marked as waiting: staging does not have the feature yet.')

# ---------- new tests ----------
REP="Sign in as a user whose role has 'Page Access → Reports', at the test location."
EDIT="Sign in as a user whose role has 'Page Access → Reports', 'Work Orders → View mode → Full View', 'Work Orders → Create & Edit' and 'Work order lines → Create & Edit', at the test location."
OPEN=[('Click Reports in the top menu.','The Reports menu opens.'),('Click Technician Production in the Performance group.','The "Technician Production" report opens on the Completed tab.')]
def techs(k,*n): 
    q=[f'"TP-{k} {x}"' for x in n]
    return f'Have a technician {q[0]}: active staff member at this location with Time Clock on.' if len(q)==1 else f'Have technicians {", ".join(q)}: active staff members at this location with Time Clock on.'
def cust(k): return f'Have a customer named "TP-{k} Customer".'
HOW='(Reports → Timesheet Activities → New, with Start and End exactly that long apart)'
def new(key,title,refs,pre,rows,tail,finding,why,folder='S4',pics=()):
    N.append(dict(key=key,folder=folder,title=title,refs=refs,pre=pre,steps=[s for s,_ in rows],exp=[r if isinstance(r,list) else [r] for _,r in rows],tail=tail,pics=list(pics),finding=finding,why=why))

new('S4-53','A part credited back on its own keeps its minus amount','SV-13757, S4-R18, SC-4',[
 "Sign in as a user whose role has 'Page Access → Reports', on staging, after this feature is deployed to staging.",
 'Switch to the location "Staging Lethbridge - 4310" (your name at the top right → the button under "Change Location:").',WIN,STD,
 'Work order S3-11305 of Nov 13, 2025 is already on staging. Its only line, "CREDIT WIPER BLADE 22"", has no technician, no labor and a credited part of -$19.09, so the work order as a whole is below $0.00. Do not change it.'],
 OPEN+[('Click the Date chip.','The Date panel opens.'),('With the arrows beside the month and the year, show November 2025 in the calendar.','The calendar shows November 2025.'),
 ('In the calendar, click November 13, 2025.','The start date is set.'),('In the calendar, click November 14, 2025.','The end date is set.'),('Click "Apply".','The report shows November 13 to 14, 2025.'),
 ('Click the chevron on the "Unassigned" row.','The line of S3-11305 is listed with Labor Earned $0.00, Parts Earned (-$19.09) and Subtotal (-$19.09).')],
 ['','AUTOMATION: HOLD - waiting on the PO (question 35)'],'B-08','All tests with negative parts have a second line that keeps the work order above $0.00. This one uses a work order that is below $0.00 as a whole, as in the design.','STAGING',
 ['build/technician-production/sources/design-7XW1BTKe-2026-12-14b/img/e_negative.png'])

k='S4-54'
new(k,'Negative parts split between technicians keep their minus amounts','SV-13757, S4-R18, S4-R1, S4-R19',[REP,WIN,STD,techs(k,'Ana','Ben','Cal'),cust(k),
 f'Have work order 1 for "TP-{k} Customer" at this location with two approved lines. "TP-{k} Line 1": Estimated time 3.00 hours, no labor, and one $100.00 part with a $117.61 discount on it{PART}, so its parts come to -$17.61. "TP-{k} Line 2": Estimated time 1.00 hours, labor $100.00 and no parts, so the work order as a whole stays above $0.00.',
 f'"TP-{k} Line 2" is assigned to TP-{k} Cal and nobody clocks into it.',
 f'TP-{k} Ana clocked into "TP-{k} Line 1" for exactly 2.00 hours and TP-{k} Ben for exactly 1.00 hour today {HOW}.',
 f'"TP-{k} Line 1" and "TP-{k} Line 2" are marked Complete today. Work order 1 is not invoiced.'],
 OPEN+[(f'Click the chevron on the TP-{k} Ana row.',f'"TP-{k} Line 1" reads Parts Earned (-$11.74): 2/3 of -$17.61.'),
 (f'Click the chevron on the TP-{k} Ben row.',[f'"TP-{k} Line 1" reads Parts Earned (-$5.87): 1/3 of -$17.61.','The two add back to -$17.61.'])],
 READY,'B-09','Every test with negative parts has one technician on the line. This one checks that a minus amount is split between two and adds back to the cent.')

k='S4-55'
new(k,'A technician deleted after invoicing keeps the line on both tabs','SV-13757, S4-E5, S2-R4',[REP,WIN,STD,techs(k,'Ben'),cust(k),
 f'Have work order 1 for "TP-{k} Customer" at this location with one approved line, "TP-{k} Line 1": Estimated time 2.00 hours, labor $200.00 and no parts.',
 f'"TP-{k} Line 1" is assigned to TP-{k} Ben and nobody clocks into it.',f'"TP-{k} Line 1" is marked Complete today, and work order 1 is invoiced today (status Invoiced).',
 f'After that, the staff record of TP-{k} Ben is deleted (Settings → Staff, Delete).'],
 OPEN+[('Click the chevron on the "Deleted technician" row.',f'"TP-{k} Line 1" is listed with Estimated Hrs 2.00, Labor Earned $200.00 and the "Not clocked" tag.'),
 ('Click the Invoiced tab.','The Invoiced tab shows, with a "Deleted technician" row.'),
 ('If the "Deleted technician" row is closed, click its chevron.',f'"TP-{k} Line 1" is listed with Estimated Hrs 2.00, Labor Invoiced $200.00 and the "Not clocked" tag.'),
 ('If there is a closed "Unassigned" row, click its chevron.',f'"TP-{k} Line 1" is not listed under it.')],
 READY,'B-10','No test looks at a deleted technician on the Invoiced tab, and none deletes a technician after the work order was invoiced.')

k='S4-56'
new(k,'A technician who clocks a line twice gets both times, on both tabs','SV-13757, S4-R1, S4-R7, S4-R15',[REP,WIN,STD,techs(k,'Ana','Ben'),cust(k),
 f'Have work order 1 for "TP-{k} Customer" at this location with one approved line, "TP-{k} Line 1": Estimated time 3.00 hours, labor $360.00 and one $200.00 part.',
 f'TP-{k} Ana clocked into "TP-{k} Line 1" twice today, once for exactly 1.25 hours and later for exactly 0.75 hours. TP-{k} Ben clocked into it once today, for exactly 1.00 hour. Make them in Reports → Timesheet Activities → New, with Start and End exactly that long apart. None of them overlap.',
 f'"TP-{k} Line 1" is marked Complete today, and work order 1 is invoiced today (status Invoiced).'],
 OPEN+[(f'Click the chevron on the TP-{k} Ana row.',f'"TP-{k} Line 1" is listed once, with Estimated Hrs 2.00, Clocked Hrs 2.00 (1.25 + 0.75), Labor Earned $240.00 and Parts Earned $133.33.'),
 ('Click the Invoiced tab.',[f'TP-{k} Ana reads Estimated Hrs 2.00, Clocked Hrs 2.00, Labor Invoiced $240.00 and Parts Invoiced $133.33.',
  f'TP-{k} Ben reads Estimated Hrs 1.00, Clocked Hrs 1.00, Labor Invoiced $120.00 and Parts Invoiced $66.67.','The two add back to the line: 3.00 hours, $360.00 labor and $200.00 parts.'])],
 READY,'B-11','No test has a technician who clocks the same line twice (a lunch break), and none checks the split of a clocked line on the Invoiced tab.')

k='S4-57'
new(k,'A line clocked for a few minutes splits by the clock, not evenly','SV-13757, S4-R1, S4-R4, T-FLOOR',[REP,WIN,STD,techs(k,'Ana','Ben'),cust(k),
 f'Have work order 1 for "TP-{k} Customer" at this location with one approved line, "TP-{k} Line 1": Estimated time 2.00 hours, labor $200.00 and no parts.',
 f'TP-{k} Ana clocked into "TP-{k} Line 1" for exactly 1 minute and TP-{k} Ben for exactly 3 minutes today {HOW}.',f'"TP-{k} Line 1" is marked Complete today.'],
 OPEN+[(f'Click the chevron on the TP-{k} Ana row.',f'"TP-{k} Line 1" reads Estimated Hrs 0.50 and Labor Earned $50.00: 1 of the 4 minutes.'),
 (f'Click the chevron on the TP-{k} Ben row.',f'"TP-{k} Line 1" reads Estimated Hrs 1.50 and Labor Earned $150.00: 3 of the 4 minutes.')],
 READY,'B-12','The even split is only for lines clocked for less than 36 seconds in all. No test checked that a line just above that goes by the clock again.')

def reopen(k): return [('Open work order 1.','The work order opens with its two lines.'),(f'Click the title of "TP-{k} Line 1".','The Edit Line window opens.'),('Set Status to "In Progress".','Status reads "In Progress".')]
def saved(k): return [('Click "Save & close".',f'The window closes and "TP-{k} Line 1" is In Progress.')]
def complete(k): return [(f'Click Complete on "TP-{k} Line 1".','The "Tech stories" window opens.'),('Type a short text in Tech Story.','The text shows.'),('Click Complete Line.','The window closes and the line reads Complete.'),('Wait 30 seconds.','30 seconds have passed.')]
def wo2(k,h,l): return f'Have work order 1 for "TP-{k} Customer" at this location with two approved lines, "TP-{k} Line 1" and "TP-{k} Line 2". Line 1 has Estimated time {h} hours, labor ${l} and no parts. The vehicle on the work order has a VIN.'
def done(k): return f'"TP-{k} Line 1" is marked Complete today. "TP-{k} Line 2" is not complete, so the work order stays open.'
DEL='If there is a "Deleted technician" row, click its chevron.'

k='S4-58'
new(k,'Taking one of two deleted technicians off a line leaves the other on it','SV-13757, S4-E5c, S4-E6',[EDIT,WIN,STD,techs(k,'Ana','Dan','Dee'),cust(k),wo2(k,'3.00','300.00'),
 f'"TP-{k} Line 1" is assigned to TP-{k} Ana, TP-{k} Dan and TP-{k} Dee, and nobody clocks into it.',done(k),f'After that, the staff records of TP-{k} Dan and TP-{k} Dee are deleted (Settings → Staff, Delete).'],
 reopen(k)+saved(k)+[(f'Click the title of "TP-{k} Line 1".',[f'The Edit Line window opens. Under Technicians it shows TP-{k} Ana.','It shows "Deleted technician" twice, each with an X.']),
 ('Click the X on one "Deleted technician".',f'TP-{k} Ana and one "Deleted technician" are left.'),('Click "Save & close".','The window closes.')]+complete(k)+OPEN+[
 (f'Click the chevron on the TP-{k} Ana row.',f'"TP-{k} Line 1" is listed with Estimated Hrs 1.50 and Labor Earned $150.00: half of the line, not a third and not all of it.'),
 ('Click the chevron on the "Deleted technician" row.',f'"TP-{k} Line 1" is listed with Estimated Hrs 1.50 and Labor Earned $150.00.')],
 HOLD,'B-15','Every test on a reopened line has one deleted technician. With two, both read "Deleted technician", and taking one off could take both off, or none.')

k='S4-59'
new(k,'A technician who replaces the deleted one on a reopened line gets all of it','SV-13757, S4-E5c, S4-R2',[EDIT,WIN,STD,techs(k,'Carl','Dan'),cust(k),wo2(k,'3.00','300.00'),
 f'"TP-{k} Line 1" is assigned to TP-{k} Dan, and nobody clocks into it.',done(k),f'After that, the staff record of TP-{k} Dan is deleted (Settings → Staff, Delete).'],
 reopen(k)+saved(k)+[(f'Click the title of "TP-{k} Line 1".',['The Edit Line window opens.','Under Technicians it shows "Deleted technician" with an X.']),
 (f'In "Add technician", pick TP-{k} Carl.',f'TP-{k} Carl and "Deleted technician" are both listed.'),('Click the X on "Deleted technician".',f'Only TP-{k} Carl is listed.'),('Click "Save & close".','The window closes.')]+complete(k)+OPEN+[
 (f'Click the chevron on the TP-{k} Carl row.',f'"TP-{k} Line 1" is listed with Estimated Hrs 3.00, Labor Earned $300.00 and the "Not clocked" tag: the whole line.'),
 (DEL,f'"TP-{k} Line 1" is not listed under it.')],
 HOLD,'G-11','This is the PO\'s own example (28 Dec 2026): a manager adds Carl and takes the deleted technician off, and Carl gets all 3.00 hours. No test did both in one go.')

k='S4-60'
new(k,'Parts Earned follows a part price changed before invoicing','SV-13757, S4-R16, S9-E1',[
 "Sign in as a user whose role has 'Page Access → Reports', 'Work Orders → View mode → Full View', 'See Financial Data' and 'Work order lines → Create & Edit', at the test location.",WIN,STD,techs(k,'Ana'),cust(k),
 f'Have work order 1 for "TP-{k} Customer" at this location with two approved lines, "TP-{k} Line 1" and "TP-{k} Line 2". Line 1 has Estimated time 1.00 hours, no labor, and 2 of one part at a sell price of $50.00 each.',
 f'TP-{k} Ana clocked into "TP-{k} Line 1" for exactly 1.00 hour today {HOW}.',f'"TP-{k} Line 1" is marked Complete today. "TP-{k} Line 2" is not complete, so the work order stays open and its parts can still be changed.',
 'Have work order 1 open in a second browser tab.'],
 OPEN+[(f'Click the chevron on the TP-{k} Ana row.',f'"TP-{k} Line 1" reads Parts Earned $100.00 (2 × $50.00).'),('Switch to the second tab.','Work order 1 shows.'),
 (f'Click the part on "TP-{k} Line 1".','The window with the part opens.'),('Change Sell price to 60.00.','Sell price reads 60.00.'),('Click "Save & close".','The window closes and the part is saved.'),
 ('Wait 30 seconds.','30 seconds have passed.'),('Go back to the report tab.','The report shows.'),('Reload the page.','The report shows on Completed.'),
 (f'Click the chevron on the TP-{k} Ana row.',f'"TP-{k} Line 1" now reads Parts Earned $120.00 (2 × $60.00).')],
 READY,'B-17','No test changes a part price after the line was made. A report that keeps the first price would pass every test.')

k='S4-61'
new(k,'Changing the technician on a finished line moves its credit','SV-13757, S4-R2, S9-E1',[EDIT,WIN,STD,techs(k,'Ana','Ben'),cust(k),wo2(k,'2.00','200.00'),
 f'"TP-{k} Line 1" is assigned to TP-{k} Ana, and nobody clocks into it. Nobody is assigned to "TP-{k} Line 2".',done(k)],
 reopen(k)+[(f'Click the X beside TP-{k} Ana under Technicians.',f'TP-{k} Ana is no longer listed.'),(f'In "Add technician", pick TP-{k} Ben.',f'TP-{k} Ben is listed.')]+saved(k)+complete(k)+OPEN+[
 (f'Click the chevron on the TP-{k} Ben row.',[f'"TP-{k} Line 1" is listed with Estimated Hrs 2.00, Labor Earned $200.00 and the "Not clocked" tag.',f'There is no TP-{k} Ana row.'])],
 READY,'B-19','A manager who corrects a wrong name on a finished line expects the credit to move. No test changed the technician of a line that was already Complete.')

# ---------- notes and rejected ----------
NOTES+=[
 dict(test=10006388,finding='B-22',owner='W1',change=[dict(where='step 7',old='Click "Save & Close".',new='Click "Save & close".'),dict(where='step 10',old='Click "Save & Close".',new='Click "Save & close".')],kind='wording'),
 dict(test=10006301,finding='B-22',owner='W3',change=[dict(where='step 16',old='Click "Save & Close".',new='Click "Save & close".')],kind='wording',keep='Step 11 stays "Save & Close": that is the New Labor Rate window, whose button really has a capital C.'),
 dict(test=10006262,finding='B-01 = A-09',note='REPORT-A names the same fault. If W1 also drafts this test, use this draft: it has the A-09 change plus the fee, discount and supplies of B-01.'),
 dict(test=10008402,finding='B-03',note='The record needs a developer (or a script) to make it. The app of 14 Dec shows a lock, not an X, on a technician who has clocked time on the line ("This technician has logged time on the line and cannot be removed."). The PRD says each deleted technician has an X; the test follows the PRD.'),
 dict(test='S4-53',finding='B-08',note='S3-11305 comes from the design board; it was not looked up on staging. Confirm the record before the hold is lifted.'),
 dict(test=10008100,finding='B-07',note='The report\'s day figures 18.72 and 4.07 leave out the seconds. 5:17 AM to 4:04 AM is 94.78 hours to the minute and the entry reads 94.79, so the first day can read 18.70 to 18.72 and the last 4.07 or 4.08. The draft allows that.'),
 dict(test='none',finding='B-14',note='For NOT_TESTABLE: S4-R8 "whatever location they clocked in at". In the app of 14 Dec a clock-in is stored with the work order\'s location, and Timesheet Activities → New lists only work orders of the location you are in, so no screen makes such a record.'),
 dict(test='none',finding='B-10',note='For NOT_TESTABLE or the automated tests: S4-E5 for a line never marked Complete whose work order is Invoiced, with a technician deleted afterwards. Such a line cannot be made on the screens (as in 10006229), so S4-55 uses a Complete line.')]
REJECTED+=[
 dict(finding='B-14 (the new setup)',reason='Entering the time from Location-B through Timesheet Activities → New is not possible: that window lists only work orders of the location you are in. The other half of the finding, the title, is drafted.'),
 dict(finding='B-10 (the never-Complete line)',reason='It cannot be made on the screens. The rest of the finding is drafted as S4-55.'),
 dict(finding='B-08 (a), the four existing tests',reason='Not touched, as you decided.')]

# ---------- checks ----------
from fx import LIVE
for i,d in E.items():
    a,b=load(i),d; assert dump(a)!=dump({k:d[k] for k in a}),i
    assert d['kind']!='wording' or any('Last checked against' in t for t in a['tail'])==any('Last checked against' in t for t in d['tail']),i
twice=re.compile(r'^(Click|Tick|Clear|Type|Set|Press|Pick|Change|Switch|Open)\b.*(, then| and (click|tick|type|press|pick|open|set)\b)',re.I)
for d in list(E.values())+N:
    w=d.get('id') or d['key']
    assert len(d['steps'])==len(d['exp']) and all(d['exp']),w
    assert len(d['title'])<=80 and ';' not in d['title'],(w,len(d['title']))
    al=' '.join(d['pre']+d['steps']+sum(d['exp'],[]))
    assert 'Blocked' not in al and not re.search(r'\bC?100\d{5}\b',al),w
    for s in d['steps']:
        if twice.search(s) and 'start the stopwatch' not in s: print('two actions?',w,s)
    if d.get('key','').startswith('S4-5') or d.get('key','').startswith('S4-6'):
        for m in set(re.findall(r'TP-(S4-\d+)',al)): assert m==d['key'] ,(w,m)
root=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))
assert all(os.path.exists(os.path.join(root,p)) for d in N for p in d['pics'])
live={c['title'] for c in LIVE.values()}; assert not [d for d in N if d['title'] in live]
c2=lambda x:round(x+1e-9,2)
assert (c2(17.61*2/3),c2(17.61/3))==(11.74,5.87) and c2(360*2/3)==240 and c2(200*2/3)==133.33 and c2(200/3)==66.67 and 16.67*2+16.66==50 and 300-50==250 and 100+10-20==90
json.dump(dict(edits=E,new=N,NOTES=NOTES,REJECTED=REJECTED),open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'drafts-W2.json'),'w'),ensure_ascii=False,indent=1)
kinds=[d['kind'] for d in E.values()]; print('edits',len(E),'content',kinds.count('content'),'wording',kinds.count('wording'),'new',len(N),'rejected',len(REJECTED),'notes',len(NOTES))
