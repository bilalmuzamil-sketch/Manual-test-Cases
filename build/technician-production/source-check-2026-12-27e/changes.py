"""Sales by Technician after Chris's answer 34, PRD v41 and QA version bf6f0e9. QA lead, 27 Dec 2026: "Yes, do all of it for Sales by Technician"."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); REC='build/technician-production/staging-records-2026-12-27/'
B={d['key']:d for d in json.load(open(P+'/authoring/FINAL-DRAFTS.json'))}
AUTO='AUTOMATION: Not available on Build to test Yet - Last checked 12/27/2026'; NC=' and the "Not clocked" tag.'
E=lambda S:dict(steps=[a for a,_ in S],expected=[{'step':i+1,'results':r} for i,(_,r) in enumerate(S)])
OPEN='Click Technician Production in the Performance group.'; U=[]
d=B['S4-40']; S=[(a,e['results']) for a,e in zip(d['steps'],d['expected'])]; i=d['steps'].index(OPEN); S=S[:i]+[
 (OPEN,['TP-S4-40 Ana reads Estimated Hrs 2.00 and Labor Earned $200.00: the whole line, not half of it.']),
 ('Click the chevron on the TP-S4-40 Ana row.',['"TP-S4-40 Line 1" is listed with Estimated Hrs 2.00, Labor Earned $200.00'+NC]),
 ('If there is a "Deleted technician" row, click its chevron.',['"TP-S4-40 Line 1" is not listed under it.'])]
U.append({**d,**E(S),'title':'A technician deleted before the release leaves a shared line to the others','automation':AUTO,'held':False})
for k in ('S4-41',):  # S5-45, S5-48, S5-49 left out: passed by the other session 27 Dec 2026 15:45 UTC, before this write
    U.append({**B[k],'automation':AUTO,'held':False})
def fin(key,title,wo,assigned,after):
    k='TP-'+key; L=f'"{k} Line 1"'
    pre=["Sign in as a user whose role has 'Page Access → Reports', on staging, after this feature is deployed to staging and switched on for that shop.",
     'Switch to the location "Staging Heavy Duty - 9919".','Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.',
     f'Work order {wo} is already on staging. Do not make it again: it had to be made while staging did not have this feature. It has one approved line, {L}: Estimated time 2.00 hours, labor $200.00 and no parts.',
     f'{assigned} Nobody clocked into it. It was marked Complete on 12/27/2026 (the date at this location, time zone America/Edmonton, Mountain Time).',
     f'Later on 12/27/2026, when staging did not have this feature yet, the staff record of {k} Dan was deleted. The two attached pictures show the work order with him and without him.',
     f'Do not edit, reopen or invoice work order {wo}, and do not clock into its line.']
    S=[('Click Reports in the top menu.',['The Reports menu opens.']),(OPEN,['The "Technician Production" report opens on the Completed tab.']),('Click the Date chip.',['The Date panel opens.']),
     ('With the arrows beside the month and the year, show December 2026 in the calendar.',['The calendar shows December 2026.']),('In the calendar, click December 26.',['The start date is set.']),('In the calendar, click December 27.',['The end date is set.']),]+after
    return dict(key=key,action='create',folder_path='Sales By Technician (12/14/2026) > Story 4: How a line is credited',title=title,preconditions=pre,**E(S),automation=AUTO,refs='SV-13757, S4-E5b',
     pictures=[REC+f'before-{wo}-work-order.png',REC+f'after-{wo}-work-order.png'],basis=['S4-E5b'],held=False)
C=[fin('S4-42','A finished shared line goes to the others when one was deleted before release','S2-55003','"TP-S4-42 Line 1" was assigned to TP-S4-42 Ana first and then TP-S4-42 Dan.',[
   ('Click "Apply".',['TP-S4-42 Ana reads Estimated Hrs 2.00 and Labor Earned $200.00: the whole line, not half of it.']),
   ('Click the chevron on the TP-S4-42 Ana row.',['"TP-S4-42 Line 1" is listed with Estimated Hrs 2.00, Labor Earned $200.00'+NC]),
   ('If there is a "Deleted technician" row, click its chevron.',['"TP-S4-42 Line 1" is not listed under it.'])]),
 fin('S4-43','A finished line only a technician deleted before release had stays with them','S2-55004','"TP-S4-43 Line 1" was assigned to TP-S4-43 Dan only.',[
   ('Click "Apply".',['There is a "Deleted technician" row.']),
   ('Click the chevron on the "Deleted technician" row.',['"TP-S4-43 Line 1" is listed with Estimated Hrs 2.00, Labor Earned $200.00'+NC]),
   ('If there is an "Unassigned" row, click its chevron.',['"TP-S4-43 Line 1" is not listed under it.'])])]
k='TP-S5-50'; view=f'Only {k} Rate-A is selected in the Labor Rate filter. {k} Ana reads Labor Earned $100.00.'
line=lambda n,r,h,m:f'Have work order {n} for "{k} Customer" at this location with one approved line, "{k} Line {n}", on labor rate {k} {r}: Estimated time {h} hours, labor ${m} and no parts. {k} Ana is assigned to it, nobody clocks into it, and it is marked Complete today.'
C.append(dict(key='S5-50',action='create',folder_path=B['S5-48']['folder_path'],title='The report loads with only one labor rate selected from a long list',preconditions=[
  "Sign in as a user whose role has 'Page Access → Reports', at the test location.",'Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.',
  'Use a shop with at least 140 labor rates in the Labor Rate list of this report (for example the main test shop on the QA site, which had 141 on 12/27/2026).',
  f'Have a technician "{k} Ana": active staff member at this location with Time Clock on.',f'Have a customer named "{k} Customer".',
  f'Have a labor rate named "{k} Rate-A" at $100.00 per hour at this location.',f'Have a labor rate named "{k} Rate-B" at $150.00 per hour at this location.',line(1,'Rate-A','1.00','100.00'),line(2,'Rate-B','1.00','150.00')],
  **E([('Click Reports in the top menu.',['The Reports menu opens.']),(OPEN,['The "Technician Production" report opens on the Completed tab.',f'{k} Ana reads Labor Earned $250.00.']),
  ('Click the Labor Rate chip.',['The Labor Rate panel opens. Every labor rate is selected.']),('Click "Select all" to untick every labor rate.',['No labor rate is selected.']),
  (f'Type "{k} Rate-A" in "Search labor rates".',[f'{k} Rate-A is in the list.']),(f'Tick {k} Rate-A.',[f'Only {k} Rate-A is selected.']),
  ('Press Escape to close the panel.',[f'The report loads: {k} Ana reads Estimated Hrs 1.00 and Labor Earned $100.00.','No message says the report could not be loaded.']),
  (f'Click the chevron on the {k} Ana row.',[f'"{k} Line 1" is listed. "{k} Line 2" is not.']),
  ('Reload the page.',['The report loads again, not an error page.',view]),
  ('Copy the page link from the address bar.',['The link is copied.']),('Open a new browser tab.',['The new tab is empty.']),('Paste the copied link into its address bar.',['The copied link is in the address bar.']),
  ('Press Enter.',['The report loads, not an error page.',view]),
  ('Click the three dots at the top right of the report.',['The menu opens.']),('Click "Download Summary (CSV)".',['A CSV downloads.']),
  ('Open the downloaded file.',[f'The "Labor Rates:" line names {k} Rate-A only.',f'The {k} Ana row has Labor Earned $100.00.'])]),
  automation=AUTO,refs='SV-13758, SV-15044, S5-R15, S5-R21',pictures=[],basis=['S5-R15','S5-R21'],held=False))
json.dump(dict(update=U,create=C,remove=[],edit={},staging_folder=['S4-42','S4-43'],why={}),open(H+'/CHANGE-LIST.json','w'),ensure_ascii=False,indent=1); print([(c['key'],len(c['title'])) for c in U[:1]+C])
