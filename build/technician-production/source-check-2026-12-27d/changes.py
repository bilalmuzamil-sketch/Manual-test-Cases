"""Sales by Technician: two staging tests for S4-E5b (technicians deleted before the release). QA lead, 27 Dec 2026: "Yes, add question 34 and the two staging tests". Expected results are PRD v40 S4-E5b; on hold for question 34."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); REC='build/technician-production/staging-records-2026-12-27/'
AUTO="AUTOMATION: HOLD - waiting for Chris Ward's answer to question 34 (27 Dec 2026)"
def T(key,n,title,wo,spare,state,after):
    k='TP-'+key; S=[
     (f'In Work Orders, open work order {wo}.',[f'The work order of "{k} Customer" opens with one line, "{k} Line 1".']),
     (f'Click Complete on "{k} Line 1".',['The "Tech stories" window opens.']),
     ('Type a short text in Tech Story.',['The text shows.']),('Click Complete Line.',['The window closes and the line reads Complete.']),
     ('Wait 30 seconds.',['30 seconds have passed.']),('Click Reports in the top menu.',['The Reports menu opens.'])]+after
    pre=["Sign in as a user whose role has 'Page Access → Reports', 'Work Orders → View mode → Full View', 'Work Orders → Create & Edit' and 'Work order lines → Create & Edit', on staging, after this feature is deployed to staging and switched on for that shop.",
     'Switch to the location "Staging Heavy Duty - 9919".','Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.',
     f'Work order {wo} is already on staging. Do not make it again: it had to be made before the release. It has one approved line, "{k} Line 1": Estimated time 2.00 hours, labor $200.00 and no parts.']+state+[
     'Do not edit the line or clock into it before you start: nobody may clock this line.',
     f'The test uses the work order up. To run it once more, use work order {spare} with "{k} Spare Line 1" and read that name in the steps below.']
    return dict(key=key,action='create',folder_path='Sales By Technician (12/14/2026) > Story 4: How a line is credited',title=title,preconditions=pre,steps=[a for a,_ in S],
     expected=[{'step':i+1,'results':r} for i,(_,r) in enumerate(S)],automation=AUTO,refs='SV-13757, S4-E5b',pictures=[REC+f'before-{wo}-work-order.png',REC+f'after-{wo}-work-order.png'],basis=['S4-E5b'],held=True)
OPEN='Click Technician Production in the Performance group.'; DEL='Click the chevron on the "Deleted technician" row.'
C=[T('S4-40',40,'A technician deleted before the release keeps their share of a shared line','S2-54998','S2-54999',
  ['"TP-S4-40 Line 1" was assigned to TP-S4-40 Ana first and then TP-S4-40 Dan. The staff record of TP-S4-40 Dan was deleted on 12/27/2026, before the release (see the two attached pictures, before and after the delete).'],
  [(OPEN,['There is a TP-S4-40 Ana row and a "Deleted technician" row.']),('Click the chevron on the TP-S4-40 Ana row.',['"TP-S4-40 Line 1" is listed with Estimated Hrs 1.00, Labor Earned $100.00 and the "Not clocked" tag.']),
   (DEL,['"TP-S4-40 Line 1" is listed with Estimated Hrs 1.00, Labor Earned $100.00 and the "Not clocked" tag.'])]),
 T('S4-41',41,'A line only a technician deleted before the release had stays with them','S2-55000','S2-55001',
  ['"TP-S4-41 Line 1" was assigned to TP-S4-41 Dan only. The staff record of TP-S4-41 Dan was deleted on 12/27/2026, before the release (see the two attached pictures, before and after the delete).'],
  [(OPEN,['There is a "Deleted technician" row.']),(DEL,['"TP-S4-41 Line 1" is listed with Estimated Hrs 2.00, Labor Earned $200.00 and the "Not clocked" tag.']),
   ('If there is an "Unassigned" row, click its chevron.',['"TP-S4-41 Line 1" is not listed under it.'])])]
json.dump(dict(update=[],create=C,remove=[],edit={},staging_folder=['S4-40','S4-41'],why={}),open(H+'/CHANGE-LIST.json','w'),ensure_ascii=False,indent=1); print([(c['key'],len(c['title'])) for c in C])
