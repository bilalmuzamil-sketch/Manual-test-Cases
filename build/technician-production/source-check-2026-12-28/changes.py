"""Sales by Technician after Chris's answers 27, 13, 14 and SV-15130 (28 Dec 2026). QA lead, 28 Dec 2026: "Yes, do all of it for Sales by Technician"."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); F='Sales By Technician (12/14/2026) > Story '
XF='AUTOMATION: READY - EXPECT FAIL (SV-15130)'
TWO=lambda sym:['What you should see until defect SV-15130 is fixed (it was open on 12/28/2026): '+sym,'1. You see exactly that: mark the test Failed and link SV-15130. Do not report a new defect.','2. It fails in another way: that is a new problem, report it.','3. It passes: the fix is in. Mark it Passed and write in the comment that SV-15130 is fixed on that version.']
AUTO='AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026'; NC=' and the "Not clocked" tag.'
E=lambda S:dict(steps=[a for a,_ in S],expected=[{'step':i+1,'results':r} for i,(_,r) in enumerate(S)])
REP=('Click Reports in the top menu.',['The Reports menu opens.']); OPEN='Click Technician Production in the Performance group.'
WIN='Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.'
def base(k,lead):
    L=f'"{k} Line 1"'
    pre=["Sign in as a user whose role has 'Page Access → Reports', 'Work Orders → View mode → Full View', 'Work Orders → Create & Edit' and 'Work order lines → Create & Edit', at the test location.",WIN,
     f'Have a technician "{k} Ben": active staff member at this location with Time Clock on.']
    if lead: pre.append(f'Have a second technician "{k} Ana": active staff member at this location with Time Clock on.')
    return pre+[f'Have a customer named "{k} Customer".',f'Have work order 1 for "{k} Customer" at this location with one approved line, {L}: Estimated time 2.00 hours, labor $200.00 and no parts. The vehicle on it has a VIN.',
     f'{L} is assigned to {k} Ben only, and nobody clocks into it.',f'While {L} is still not complete, the staff record of {k} Ben is deleted (Settings → Staff, Delete).',f'After the delete, nobody has opened or edited {L}.']
def fin(k): return [(f'Click Complete on "{k} Line 1 edited".',['The "Tech stories" window opens.']),('Type a short text in Tech Story.',['The text shows.']),('Click Complete Line.',['The window closes and the line reads Complete.']),('Wait 30 seconds.',['30 seconds have passed.']),REP]
def edit(k): return [(f'Change Title to "{k} Line 1 edited". Change nothing else.',[f'Title reads "{k} Line 1 edited".']),('Click "Save & Close".',[f'The window closes and the line is now called "{k} Line 1 edited".'])]
C=[]
k='TP-S4-44'
C.append(dict(key='S4-44',action='create',folder_path=F+'4: How a line is credited',title='Editing an unfinished line does not put a deleted technician back on it',preconditions=base(k,0),
 **E([('Open work order 1.',[f'The work order opens with one line, "{k} Line 1".']),(f'Click the title of "{k} Line 1".',['The Edit Line window opens.'])]+edit(k)+fin(k)+[
  (OPEN,['The first row is "Unassigned".']),('Click the chevron on the "Unassigned" row.',[f'"{k} Line 1 edited" is listed with Estimated Hrs 2.00, Labor Earned $200.00'+NC]),
  ('If there is a "Deleted technician" row, click its chevron.',[f'"{k} Line 1 edited" is not listed under it.'])]),
 note=TWO('the line and its $200.00 are under "Deleted technician", not under "Unassigned".'),automation=XF,refs='SV-13757, SV-15130, S4-E5a, S4-R3',pictures=[],basis=['S4-E5a','S4-R3'],held=False))
k='TP-S4-45'
C.append(dict(key='S4-45',action='create',folder_path=F+'4: How a line is credited',title='A new lead technician keeps the line after a deleted technician and an edit',preconditions=base(k,1),
 **E([('Open work order 1.',[f'The work order opens with one line, "{k} Line 1".']),(f'In the Lead technician field of the work order, pick {k} Ana.',[f'Lead technician reads {k} Ana.']),
  (f'Click the title of "{k} Line 1".',[f'The Edit Line window opens. Under Technicians it lists {k} Ana.'])]+edit(k)+[
  (f'Click the title of "{k} Line 1 edited".',[f'The Edit Line window opens. Under Technicians it still lists {k} Ana.']),('Close the window with its X.',['The window closes. Nothing was changed.'])]+fin(k)+[
  (OPEN,[f'{k} Ana reads Estimated Hrs 2.00 and Labor Earned $200.00: the whole line.']),(f'Click the chevron on the {k} Ana row.',[f'"{k} Line 1 edited" is listed with Estimated Hrs 2.00, Labor Earned $200.00'+NC]),
  ('If there is a "Deleted technician" row, click its chevron.',[f'"{k} Line 1 edited" is not listed under it.'])]),
 note=TWO('after "Save & Close" TP-S4-45 Ana is no longer on the line, and the line and its $200.00 are under "Deleted technician".'),automation=XF,refs='SV-13757, SV-15130, S4-E5a, S4-R2',pictures=[],basis=['S4-E5a','S4-R2'],held=False))
k='TP-S11-29'
C.append(dict(key='S11-29',action='create',folder_path=F+'11: My Timesheets summary',title='When Completed and Invoiced Hours cannot load, My Timesheets says so',preconditions=[
 "Sign in as a user whose role has 'Page Access → Reports' and 'Work orders → View mode → Full View', and whose staff record has Time Clock on, on staging, after this feature is deployed to staging.",WIN,
 'Use a location with a year of finished work, so a download takes several seconds (for example Staging Heavy Duty - 9919).',
 f'Have a customer named "{k} Customer" and a work order for it with one approved line, "{k} Line 1". You clocked into that line for 0.50 hours today and clocked out.',
 'The Date Range of My Timesheets is "Today": open My Timesheets, pick "Today" and leave the page. ShopView remembers it.',
 "Be ready to turn off your computer's internet connection quickly (for example the Wi-Fi switch).",
 'The hours on My Timesheets wait until a running download of the report is finished. Steps 9 to 11 use that time, so do them quickly. If Completed Hours already shows figures in step 10, start again from step 1.'],
 **E([REP,(OPEN,['The "Technician Production" report opens on the Completed tab.']),('Click the Date chip.',['The Date panel opens.']),('Click "Last year".',['"Last year" is picked.']),
  ('Press Escape to close the panel.',['The table shows last year.']),('Reload the page.',['The report shows last year again.']),
  ('Click the three dots at the top right of the report.',['The menu opens.']),('Click "Download Expanded View (CSV)".',['The download starts.']),
  ('Right away, click your name at the top right.',['The menu opens.']),('Click My Timesheets.',['The card shows Clocked Hours with WO Hours 0.50 or more.','Completed Hours and Invoiced Hours are still loading: no figures yet.']),
  ('Turn off your internet connection.',['The card shows "Something went wrong loading this report. Please try again."','Completed Hours and Invoiced Hours are not on the card.','Clocked Hours still shows, with the same WO Hours.']),
  ('Turn the internet connection on again.',['The connection is back.'])]),
 automation=AUTO,refs='SV-14146, S11-R2, S11-R13',pictures=[],basis=['EH-S11','MSG-14','S11-R13'],held=False))
SW=[['preconditions',' and switched on for that shop.','.']]
ID={'S6-42':10008149,'S9-11':10008150,'S6-43':10008158,'S6-45':10008160,'S6-46':10008164,'S4-40':10008165,'S4-41':10008166,'S4-42':10008167,'S4-43':10008168}
ED={k:dict(id=v,rep=SW) for k,v in ID.items()}
ED['S1-09']=dict(id=10006205,rep=[['expected','AUTOMATION: HOLD - question 27 is with Chris Ward: will every shop have the report on release day? Can run when he has answered it',
 'AUTOMATION: HOLD - Chris Ward answered on 12/28/2026 that every shop has the report and there is no switch. Can run when the version without the switch is on the QA site']])
json.dump(dict(update=[],create=C,remove=[],edit=ED,staging_folder=['S11-29']),open(H+'/CHANGE-LIST.json','w'),ensure_ascii=False,indent=1); print([(c['key'],len(c['title']),len(c['steps'])) for c in C],len(ED))
