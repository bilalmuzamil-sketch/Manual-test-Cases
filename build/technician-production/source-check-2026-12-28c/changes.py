"""Sales by Technician: the version without the on/off switch is on the QA site. QA lead, 28 Dec 2026: "Yes, do all of it for Sales by Technician" (retire the two switched-off tests, add the new My Timesheets test to TMS and run 90, mark 10006205 ready)."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H)
B=json.load(open(P+'/authoring/FINAL-DRAFTS.json')); M={d['key']:d for d in B}
k='TP-S11-30'
C=[dict(key='S11-30',action='create',folder_path='Sales By Technician (12/14/2026) > Story 11: My Timesheets summary',title='A new shop sees the My Timesheets summary card with no setting to turn on',
 preconditions=["Sign in as the administrator of a second organization, made as below; its role Admin has 'Work orders → View mode → Full View'.",'Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.',
 f'Make a second organization (shop): signed in as Admin, open the address of the test site with /register at its end. Fill Administrator Email (an address whose inbox you can open and that no ShopView user has yet), Administrator First Name, Administrator Last Name, Company Name "{k} Organization" and Work Order Start Number 1, then click Register.',
 'Open the email that says you have been invited to join that organization, click Accept Invitation, type a password in Password and in Repeat Password, and click Login. You are now signed in as the administrator of the new organization, on its Locations page.',
 f'Make its first location: click New Location, fill Name "{k} Location", Shop Id "T1", Address 1, City, Country, then State/Province, ZIP/Postal Code, Timezone and Telephone, and click Save & Close.',
 'Make a department in it (Settings → Departments → New Department): a new organization has none.',
 'In Settings → Staff, on your own row, click "0 Department", pick that department in Select Department, click "Enroll" and close the window.',
 f'On the same row click the pencil icon, choose "{k} Location" in Location, turn Time Clock on and click "Save & Close". ShopView then signs you out: sign in again as the same administrator. My Timesheets is now in your profile menu.',
 'Change nothing else: nobody has changed any setting for this card in a new organization, and nobody has clocked in.'],
 steps=['Click your name at the top right.','Click My Timesheets.'],
 expected=[dict(step=1,results=['The profile menu opens.']),dict(step=2,results=['My Timesheets opens, with its Date Range chip and its table.','Above the table, one card shows three sections: "Clocked Hours", "Completed Hours" and "Invoiced Hours".',
  'Every figure on the card reads 0.00, because this shop has no hours yet.'])],
 automation='AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026',refs='SV-14146, S11-R1, S11-R10, ROLL-ALL',pictures=[],basis=['S11-R1','S11-R2','S11-R10'],held=False)]
s=dict(M['S1-09']); s['automation']='AUTOMATION: READY'
OLD='AUTOMATION: HOLD - Chris Ward answered on 12/28/2026 that every shop has the report and there is no switch. Can run when the version without the switch is on the QA site'
json.dump(dict(update=[s],create=C,remove=['S9-12','S11-27'],edit={'S1-09':dict(id=10006205,rep=[('expected',OLD,'AUTOMATION: READY')])},staging_folder=[]),open(H+'/CHANGE-LIST.json','w'),ensure_ascii=False,indent=1)
print(s['title'],s['automation'],len(C[0]['title']))
