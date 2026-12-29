"""Three new tests for PRD version 46, S4-E5: being on a line from a shift on the Schedule counts the same as being picked in Edit Line. Screens read on sv13755 on 29 Dec 2026 with throwaway records (records/). Writes nothing outside this folder."""
import sys; sys.path.insert(0,'../source-check-2026-12-29-v45')
import new as O
O.N.clear(); A='No delete with finished work'; WIN,LAST=O.WIN,O.LAST
TIP='A tooltip reads "This person can\'t be deleted because they have work history. Deactivate the account instead."'
def who(k,extra=()): return [('Click your initials at the top right.','The profile menu opens.'),('Click Settings.','The Settings pages open.'),('Click Staff.','The Staff page opens on the Active tab.'),('Click Search at the top.','You can type in Search.'),(f'Type § {k}.',f'§ {k} is listed.'),(f'Click the pencil icon on the § {k} row.','The "Edit Staff Member" window opens.')]
STAFF='Have a technician "§ Ben": active staff member at this location with Time Clock on, in a department that has "Display on schedule" on (Settings → Departments).'
CUST='Have a customer named "§ Customer".'
WO='Have work order 1 for "§ Customer" at this location with two approved lines, "§ Line 1" and "§ Line 2", both assigned to nobody. Line 1 has Estimated time 2.00 hours, labor $200.00 and no parts. The vehicle on the work order has a VIN.'
SHIFT='Put § Ben on "§ Line 1" from the Schedule only, never in Edit Line: click Schedule in the top menu, click "Day", type § Customer in "Search work orders", drag the work order card onto the § Ben row, click "Choose lines", tick "§ Line 1" only and click "Create shift · 1 line · 2h".'
DONE='After that, "§ Line 1" is marked Complete today: click Complete on it, type a short text in Tech Story and click "Complete Line". "§ Line 2" is not complete, so the work order stays open. Nobody clocks into the lines.'
ROLE="Sign in as a user whose role has 'Settings → App Settings', 'Schedule → View', 'Schedule → Create & Edit'"
WOP="'Work Orders → View mode → Full View', 'Work Orders → Create & Edit', 'Work order lines → Create & Edit' and 'Page Access → Reports', at the test location."
DEL=[('Point at Delete.','Delete is not greyed out and has no tooltip.'),('Click Delete.','A confirmation asks "Are you sure you want to delete this staff member?".'),('Click Delete in the confirmation.','The window closes and § Ben is no longer on the Staff page.')]
REPORT=[O.M,O.R,('Click the chevron on the "Unassigned" row.','"§ Line 1" is listed with Estimated Hrs 2.00, Labor Earned $200.00 and the "Not clocked" tag.'),('If there is a "Deleted technician" row, click its chevron.','"§ Line 1" is not listed under it.')]
O.add('S4-79','A technician put on a finished line from the Schedule cannot be deleted','SV-13757, S4-E5',
 [ROLE+", 'Work Orders → View mode → Full View', 'Work Orders → Create & Edit' and 'Work order lines → Create & Edit', at the test location.",WIN,STAFF,CUST,WO,SHIFT,DONE],
 who('Ben')+[('Point at Delete.',['Delete is greyed out and cannot be clicked.',TIP,'The Deactivate Account button is beside it and can be clicked.'])],
 'Chris, question 45: a shift on the Schedule puts the technician on the line, the same as picking them in Edit Line.',A)
O.add('S4-80','Removing the shift lets a technician on a finished line be deleted','SV-13757, S4-E5, S4-R3',
 [ROLE+", 'Schedule → Delete', "+WOP,WIN,LAST,STAFF,CUST,WO,SHIFT,DONE,'§ Ben has no other work and no other shift.'],
 [('Click Schedule in the top menu.','The Schedule opens.'),('Click "Day" at the top right.','The Schedule shows today.'),('Click the § Customer shift in the § Ben row.','A window opens with "§ Line 1", marked Complete.'),('Click the trash icon ("Delete shift") at the top right of the window.','The shift is gone from the § Ben row and a message reads "Shift deleted.".')]+who('Ben')+DEL+REPORT,
 'Chris, question 45: if removing the shift takes the technician off the line, it no longer counts. The finished line then has nobody, so it goes to Unassigned.',A)
O.add('S4-81','A technician with only an unfinished line from the Schedule can be deleted','SV-13757, S4-E5, S4-E5a, S4-R3',
 [ROLE+', '+WOP,WIN,LAST,STAFF,CUST,WO,SHIFT,'Neither line is complete and nobody clocks into them. § Ben has no other work.','Have work order 1 open in a second browser tab.'],
 who('Ben')+DEL+[('In the second browser tab, reload the page.','Work order 1 shows.'),('Click Complete on "§ Line 1".','The "Tech stories" window opens.'),('Type a short text in Tech Story.','The text shows.'),('Click "Complete Line".','The line reads Complete.'),('Wait 30 seconds.','30 seconds have passed.')]+REPORT,
 'A shift alone must not block the delete: only a finished line does. The line then goes to whoever is left, here nobody.',A)
N=O.N
