"""PRD versions 48 and 49 (S4-E5, S4-E5a, S11-E1) = Chris Ward's answer to question 47 and to questions 15 and T17 on the PRD Review page, 30 Dec 2026.
Two tests rewritten (10008832, 10008833), ten new. QA lead, 30 Dec 2026: "If yes then do it and then at the end give me the list"."""
from fx import *
TIP='A tooltip reads "This person can\'t be deleted because they have work history. Deactivate the account instead."'
WIN='Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.'
RPT='Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on).'
ADMIN="Sign in as a user whose role has 'Settings → App Settings'{}, at the test location."
FULL=", 'Work Orders → View mode → Full View', 'Work Orders → Create & Edit', 'Work order lines → Create & Edit' and 'Page Access → Reports'"
VIEW=" and 'Work Orders → View mode → Full View'"
def staff(who):
    return [('Click your initials at the top right.','The profile menu opens.'),('Click Settings.','The Settings pages open.'),('Click Staff.','The Staff page opens on the Active tab.'),('Click Search at the top.','You can type in Search.'),(f'Type {who}.',f'{who} is listed.'),(f'Click the pencil icon on the {who} row.','The "Edit Staff Member" window opens.')]
blocked=lambda who:staff(who)+[('Point at Delete.',['Delete is greyed out and cannot be clicked.',TIP,'The Deactivate Account button is beside it and can be clicked.'])]
gone=lambda who:staff(who)+[('Point at Delete.','Delete is not greyed out and has no tooltip.'),('Click Delete.','A confirmation asks "Are you sure you want to delete this staff member?".'),('Click Delete in the confirmation.',f'The window closes and {who} is no longer on the Staff page.')]
def mk(d,pre,rows): return dict(d,pre=pre,steps=[a for a,_ in rows],exp=[[b] if isinstance(b,str) else b for _,b in rows],tail=['AUTOMATION: READY'])
def people(k): return [f'Have technicians "TP-{k} Ana", "TP-{k} Ben": active staff members at this location with Time Clock on.',f'Have a customer named "TP-{k} Customer".']
def two(k,end): return f'Have work order 1 for "TP-{k} Customer" at this location with two lines: "TP-{k} Line 1" approved and assigned to TP-{k} Ana, and "TP-{k} Line 2" declined and assigned to TP-{k} Ben only. Nobody clocks into them. "TP-{k} Line 1" is marked Complete today, {end}'
def declined(d,k,end):
    return mk(d,[ADMIN.format(VIEW),WIN]+people(k)+[two(k,end),f'TP-{k} Ben has no other work and has never clocked in.','Have work order 1 open in a second browser tab.'],
     gone(f'TP-{k} Ben')+[('In the second browser tab, reload the page.',f'"TP-{k} Line 2" still reads Declined, and it reads Unassigned instead of TP-{k} Ben.')])
E=[declined(dict(load(10008832),title='A technician only on a declined line of a Complete work order can be deleted',refs='SV-13757, S4-E5, S4-E5a'),'S4-66','and work order 1 has the status Complete and is not invoiced.'),
   declined(dict(load(10008833),title='A technician only on a declined line of an invoiced work order can be deleted',refs='SV-13757, S4-E5, S4-E5a'),'S4-67','and work order 1 is invoiced today (status Invoiced).')]
n=lambda key,title,refs,story,folder=None:dict(key=key,title=title,refs=refs,folder=folder or story,pics=[],story=story)
N=[declined(n('S4-82','A technician only on a declined line of a paid work order can be deleted','SV-13757, S4-E5, S4-E5a','S4'),'S4-82','and work order 1 is invoiced and paid in full today (status Paid).')]
def later(key,title,refs,who,row,also):
    k=key; ben=f'TP-{k} Ben'
    pre=[ADMIN.format(FULL),WIN,RPT]+people(k)+[f'Have work order 1 for "TP-{k} Customer" at this location with two lines, "TP-{k} Line 1" and "TP-{k} Line 2". Line 2 has Estimated time 2.00 hours, labor $200.00 and no parts. The vehicle on the work order has a VIN. Line 1 is approved and assigned to TP-{k} Ana. Line 2 is assigned to {who}. Nobody clocks into them.',
     f'"TP-{k} Line 2" was declined (the three-dot menu of the line, then Decline). After that, "TP-{k} Line 1" was marked Complete today, and work order 1 has the status Complete and is not invoiced.',f'{ben} has no other work and has never clocked in.','Have work order 1 open in a second browser tab.']
    return mk(n(key,title,refs,'S4'),pre,gone(ben)+[('In the second browser tab, reload the page.',f'"TP-{k} Line 2" reads Declined, and TP-{k} Ben is not on it.'),(f'Click Approve on "TP-{k} Line 2".','The line reads Approved.'),(f'Click Complete on "TP-{k} Line 2".','The line reads Complete. If a window opens first, type a short text in Tech Story and complete the line there.'),('Wait 30 seconds.','30 seconds have passed.'),('Click Reports in the top menu.','The Reports menu opens.'),('Click Technician Production in the Performance group.','The "Technician Production" report opens on the Completed tab.'),
     (f'Click the chevron on the {row} row.',[f'"TP-{k} Line 2" is listed with Estimated Hrs 2.00, Labor Earned $200.00 and the "Not clocked" tag.']+also),('If there is a "Deleted technician" row, click its chevron.',f'"TP-{k} Line 2" is not listed under it.')])
N+=[later('S4-83','A declined line approved after the delete goes to Unassigned','SV-13757, S4-E5, S4-E5a, S4-R3','TP-S4-83 Ben only','"Unassigned"',[]),
    later('S4-84','A declined line approved after the delete goes to the technician left on it','SV-13757, S4-E5a, S4-R2','TP-S4-84 Ana and TP-S4-84 Ben','TP-S4-84 Ana',[])]
k='S4-85'
N.append(mk(n(k,'A technician with clocked time on a declined line cannot be deleted','SV-13757, S4-E5','S4'),[ADMIN.format(''),WIN]+people(k)+[
 f'Have work order 1 for "TP-{k} Customer" at this location with two approved lines: "TP-{k} Line 1" assigned to TP-{k} Ana, and "TP-{k} Line 2" assigned to TP-{k} Ben only.',
 f'TP-{k} Ben clocked into "TP-{k} Line 2" for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart). TP-{k} Ben has no other clocked time.',
 f'After that, "TP-{k} Line 2" was declined (the three-dot menu of the line, then Decline).',f'After that, "TP-{k} Line 1" was marked Complete today, and work order 1 has the status Complete and is not invoiced.'],blocked(f'TP-{k} Ben')))
k='S4-86'
N.append(mk(n(k,'A technician still clocked into a declined line cannot be deleted','SV-13757, S4-E5','S4'),[ADMIN.format(''),WIN]+people(k)+[
 f'Have work order 1 for "TP-{k} Customer" at this location with two approved lines: "TP-{k} Line 1" assigned to TP-{k} Ana and not complete, and "TP-{k} Line 2" assigned to TP-{k} Ben only.',
 f'TP-{k} Ben is clocked into "TP-{k} Line 2" and has not clocked out. It is the first time TP-{k} Ben has ever clocked in.',
 f'After that, "TP-{k} Line 2" was declined (the three-dot menu of the line, then Decline) while the clock was still running.'],blocked(f'TP-{k} Ben')))
dep=lambda who:f'Have a department at this location with "Enable time clock?" on (Settings → Departments). {who} belongs to it (Settings → Staff, the department link on that row → Select Department → Enroll).'
N.append(mk(n('S4-87','An office user with only shop time cannot be deleted','SV-13757, S4-E5','S4'),[ADMIN.format(''),WIN,'Have a staff member "TP-S4-87 Pat" who is not a technician: active at this location, role Office User, with Time Clock on and Technician off.',dep('TP-S4-87 Pat'),
 'TP-S4-87 Pat has exactly 1.00 hour of internal time today (Reports → Timesheet Activities → New, with a department and no work order).','TP-S4-87 Pat is not on any work order line and has no other clocked time.'],blocked('TP-S4-87 Pat')))
N.append(mk(n('S4-88','A technician whose shop time is still running cannot be deleted','SV-13757, S4-E5','S4'),[ADMIN.format(''),WIN,'Have a technician "TP-S4-88 Ben": active staff member at this location with Time Clock on.',dep('TP-S4-88 Ben'),
 'TP-S4-88 Ben is clocked in on that department, not on a work order, and has not clocked out. It is the first time TP-S4-88 Ben has ever clocked in.','TP-S4-88 Ben is not on any work order line.'],blocked('TP-S4-88 Ben')))
def ana(k): return [f'Sign in as "TP-{k} Ana", a technician at this location whose staff record has Time Clock on, whose role has \'Work orders → View mode → Full View\'.',WIN,"Set your computer's time zone to the location's time zone. Every day named below is the location's own date.",f'Have a customer named "TP-{k} Customer".',
 f'Have work order 1 for "TP-{k} Customer" at this location with one approved line, "TP-{k} Line 1": Estimated time 2.00 hours, labor $200.00 and no parts.']
def rng(name,res): return [('Click the Date Range chip.','The Date Range panel opens.'),(f'Click "{name}".',res)]
MY=[('Click your name at the top right.','The profile menu opens.'),('Click My Timesheets.','My Timesheets opens.')]
FORG=lambda k:f'TP-{k} Ana clocked into "TP-{k} Line 1" yesterday, more than 24 hours ago, and has not clocked out.'
TAG='The "TP-{} Line 1" clock-in that is still open is listed with the "Forgotten" tag. Its hours are struck through, with "Not counted" under them.'
k='S11-41'
N.append(mk(n(k,'Yesterday does not list a clock still open after 24 hours','SV-14146, S11-E1, S11-E1a','S11'),ana(k)+['Prepare this case the day before, or add the clock-ins in Reports → Timesheet Activities → New (for the open one, leave End empty).',
 f'TP-{k} Ana clocked into "TP-{k} Line 1" yesterday for exactly 2.25 hours, before the open clock-in below (Reports → Timesheet Activities → New, with Start and End exactly that long apart).',FORG(k)+' For example: the finished one from 6:00 AM to 8:15 AM, the open one since 8:30 AM, and you run the test after 8:30 AM today.',f'TP-{k} Ana has no other clocked work yesterday or today.'],
 MY+rng('Yesterday',['Only the finished clock-in of 2.25 hours is listed. The clock-in that is still open is not listed.','WO Hours on the card and in the Totals row read 2.25.'])+rng('Today',[TAG.format(k),'WO Hours on the card reads 0.00: the open clock-in is not counted.'])))
FUT=[('Click the Date Range chip.','The Date Range panel opens.'),("In the calendar, click tomorrow's date. Use the arrow beside the month first if tomorrow is in the next month.",'The start date is set.'),("Click the date one week after tomorrow. Use the arrow beside the month first if it is in the next month.",'The end date is set.')]
def fut(k,title,refs,pre,today):
    return mk(n(k,title,refs,'S11'),ana(k)+pre,MY+rng('Today',today)+FUT+[('Click "Apply".',['The clock-in that is still open is not listed.','WO Hours on the card reads 0.00. It is not a negative number.'])])
N+=[fut('S11-42','A date range in the future leaves out a running clock','SV-14146, S11-E1b, S11-R10',['TP-S11-42 Ana clocked into "TP-S11-42 Line 1" about 30 minutes ago and has not clocked out.','TP-S11-42 Ana has no other clocked work today.'],['The running clock-in is listed.','WO Hours on the card reads the time since the clock-in (about 0.50 after 30 minutes).']),
    fut('S11-43','A date range in the future leaves out a clock open more than 24 hours','SV-14146, S11-E1, S11-E1a, S11-R10',[FORG('S11-43')+' You can add it in Reports → Timesheet Activities → New: Start more than 24 hours ago, End empty.','TP-S11-43 Ana has no other clocked work yesterday or today.'],[TAG.format('S11-43'),'WO Hours on the card reads 0.00: the open clock-in is not counted.'])]
