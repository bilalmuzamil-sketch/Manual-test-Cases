"""PO and Receiving - third list, 25 Dec 2026: tests that follow from the question review of 25 Dec. Nothing goes to TMS before the QA lead's yes."""
import json,copy
P='/home/user/Manual-test-Cases/build/po-receiving/'
D={d['key']:d for d in json.load(open(P+'drafts/ALL-DRAFTS-2026-12-21.json'))}
IDS=json.load(open(P+'TMS-ID-MAP.json'))
NB='AUTOMATION: Not available on Build to test Yet - Last checked 12/25/2026'
out=[]
def E(*r): return [{'step':i+1,'results':x if isinstance(x,list) else [x]} for i,x in enumerate(r)]
def upd(k,why,**ch):
    c=copy.deepcopy(D[k]); c.update(ch); c.update(action='update',tms_id=c.get('tms_id') or IDS[k],held=False,hold_reason=None,automation=NB,why=why)
    assert len(c['steps'])==len(c['expected']) and len(c['title'])<=80; out.append(c)
c=copy.deepcopy(D['PR-S6-65'])
c['expected'][-1]['results']=['"Tax" still reads $10.00 (5% of the $200.00 of parts), not $12.00, because the freight is not taxed.','"Total" reads $250.00 ($200.00 + $10.00 + $40.00).']
upd('PR-S6-65','Released: vendor tax is worked out on the parts (and cores), not on freight (PRD S13-R37, PRD Validation answer 52).',title='Adding freight does not change the vendor tax on Receive Parts',expected=c['expected'],refs='SV-13719 (S6-R28 S6-R13), SV-13726 (S13-R37), PRD Validation Q52')
upd('PR-S3-30','Released: the Settings page keeps today\'s way of saving, with the "Save settings" button (answer 103).',title='A failed save of the numbering switch shows an error and changes nothing',
 steps=['Open "Settings".','Click "Work Orders".',"Turn off the computer's network connection.",'Turn on "Alternate purchase order numbering".','Click "Save settings".','Turn the network connection back on.','Refresh the page.'],
 expected=E('The Settings page opens.','The Work Orders settings show "Alternate purchase order numbering" off.','The computer shows it is offline.','The switch moves to on, not saved yet.',['An error message shows.','The message "Work order settings saved." does not show.'],'The computer is back online.','"Alternate purchase order numbering" is off, so nothing was saved.'))
c=copy.deepcopy(D['PR-S9-60'])
c['preconditions'][-1]='Have a work order created for this test for customer "PR-S9-60 Customer", with one approved line. Use "Quick Receive" on Tasks to receive the part "PR-S9-60 Gauge" (quantity 1) onto it, on vendor invoice 96001 from any vendor, with Cost left blank and Sell Price $0.00.'
c['preconditions'][0]="Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'See Financial Data' and 'Work order lines → Create & Edit'."
upd('PR-S9-60','Setup corrected: a user without See Financial Data cannot add a job part in Quick Receive (answer 116 and the 22 Dec comment), so the cost is left blank by a user who can.',preconditions=c['preconditions'],refs='SV-13722 (S9-R24), SV-13719 (S6-R46)')
rem=[{'key':'PR-S6-78','tms_id':IDS['PR-S6-78'],'title':D['PR-S6-78']['title'],'why':'Cannot happen: nobody without See Financial Data can add a job part in Quick Receive.'}]
json.dump({'cases':out,'remove':rem},open(P+'third-list-2026-12-25/THIRD-LIST.json','w'),ensure_ascii=False,indent=1)
for c in out: print(c['key'],c['tms_id'],c['title'],len(c['title']))
