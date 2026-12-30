import json,subprocess,sys
B='https://shopview.atlassian.net/rest/api/2'; X=json.load(open('/tmp/coach/v/pr3.json')); O1,O2=[f'https://app.shopview.com/workorders/{o}/lines' for o in X['O']]; SHA='4f70edc5d63c84449f67cb3ad48c6ef762b38d2b'; GH=f'https://github.com/ShopView/shopview/blob/{SHA}/'
J=lambda k:f'[{k}|https://shopview.atlassian.net/browse/{k}]'
D1=f'''Found while testing {J('SV-15130')}

h3. Summary

When one of two technicians on an unfinished line is deleted, the *Lines* tab keeps a "Deleted user" in the line's *Labor*, next to the technician who is still there. When the deleted technician was alone on the line, it correctly says "Unassigned".

*Where it happens:* on production, and also on the QA site where it was found: [https://sv13755.qa.shopview.com|https://sv13755.qa.shopview.com].

h3. Steps to reproduce

Open production: [https://app.shopview.com|https://app.shopview.com/] (Admin, location Trucks Hill 2).

# Click your profile picture at the top right, then *Settings*, then *Staff* in the left menu. Add two test technicians with the role *Technician*.
# In the top menu, click *Work Orders* and open a work order. Click *New Line* at the top right.
# In *Title*, type "Replace mud flaps". Under *Technicians*, add both test technicians. Type 2 in *Estimated Time*, tick *Line Approved* and click *Save & Close*. Nobody clocks in on the line.
#* Labor lists both names.
# Go back to *Staff*. Click the pencil of one of the two technicians, click *Delete* and confirm.
# Open the work order again and read *Labor* on the *Lines* tab:
!deleted-user-stays.png|width=914,height=702!

*Fastest way to see it:* open [work order S2-2322|{O1}]. Lines 1 and 2 were shared, line 3 had only the deleted technician.

h3. Expected behaviour

Labor lists only the technician who is still on the line.

*Where this comes from:* [Technician Production Report requirements|https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=1042710552], version 47, S4-E5a: _"A technician who can still be deleted (S4-E5) is taken off every line they are assigned to."_ The technician here had no clocked time and no finished work, so this rule applies.

In 2025, "Deleted user" was accepted as the way to show a deleted technician ({J('SV-3883')}). The new rule is later, and it takes them off the line.

h3. Current behaviour

||Line||Work order||Labor after the delete||
|Two technicians, the first one deleted|[S2-2322|{O1}], line 1|The other technician and "Deleted user"|
|Two technicians, the second one deleted|[S2-2322|{O1}], line 2|"Deleted user" (with its own *Start* button) and the other technician|
|Two technicians, added on screen as in the steps|[S2-2323|{O2}], line 1|The same as line 2|
|Only the deleted technician|[S2-2322|{O1}], line 3|"Unassigned" (right)|

It happened on 3 of 3 shared lines on production, and on 3 of 3 on the QA site. On the QA site it went away once the line was opened in *Edit Line* and saved.

*In the code:* the name is written [here|{GH}app/src/components/ts/work-orders/work-order-lines/helpers.ts#L84-L100]. When a line has more than one labor row, the row of a deleted technician reads "Deleted user", and that row still carries the deleted person's id.

{J('SV-15300')} shows the same "Deleted user" for a different reason: there, nobody was deleted.

Production v26.52.5-725af6b, 30 December 2026.'''
D2=f'''Found while testing {J('SV-10548')}

h3. Summary

When the search at the top finds a work order by a part with a long description, the description takes the whole line. The unit number and the vehicle disappear, and only the two dots between them are left. So the person can't see which truck the work order is for.

*Where it happens:* on production, and also on Staging: [https://app.staging.shopview.com|https://app.staging.shopview.com].

h3. Steps to reproduce

Open production: [https://app.shopview.com|https://app.shopview.com/] (Admin, location Trucks Hill 2).

# Click the *Search* box at the top.
# Type _Mud flap bracket_. The result is work order S2-2323. Its second line shows ZZ-SHARED, 2022 Freightliner Cascadia and the part.
# Clear the box and type _gaskets and mounting_. This finds the same work order by another part, with a long description.
# Read the second line of S2-2323: the unit and the vehicle are gone.
!search-unit-gone.png|width=626,height=545!

h3. Expected behaviour

The unit number and the vehicle stay readable. The long part description is shortened instead.

*Where this comes from:* [Global Search requirements|https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=576978945], version 17, section 4, Work Orders: _"Displayed: WO number + customer name (primary), status badge, unit number + year/make/model."_

h3. Current behaviour

All four parts are on [work order S2-2323|{O2}]. The longer the description, the less is left of the unit and vehicle:

||Search for||Length of the description||Unit and vehicle||
|Mud flap bracket|16 characters|Shown in full|
|Quarter fender stainless|43 characters|"ZZ-SHAR..." and "2022 Freightliner Cas..."|
|Tandem axle torque|58 characters|"ZZ-S..." and "2022 Freigh..."|
|gaskets and mounting|95 characters|Gone, only the two dots are left|

Every search with the 95 character description did this, on S2-2323 and on S2-1943.

*In the code:* the matched part text is set never to shrink, so everything next to it has to ([here|{GH}app/src/components/ts/navigation/search/SearchResultRow.vue#L620-L648]).

Production v26.52.5-725af6b, Chrome, window 1600 wide, 30 December 2026. Not checked on a phone.'''
T=[dict(s='Work Orders: a deleted technician stays on a shared line as "Deleted user"',d=D1,a='712020:b18c1f84-d454-4a9d-9eff-1ffbe21550f6',pa='10120',p='SV-12778',img='deleted-user-stays.png',rel=['SV-15130','SV-15300']),
dict(s='Search: a long part description hides the unit and vehicle of a work order',d=D2,a='712020:7c79dca1-b373-4c8b-beb6-1556c2f8a4a1',pa='10139',p='SV-9160',img='search-unit-gone.png',rel=['SV-10548','SV-9170'])]
def c(*a):
    r=subprocess.run(['curl','-s','-m','45','-w','\n%{http_code}',*a],capture_output=True,text=True).stdout; b,_,s=r.rpartition('\n')
    try: b=json.loads(b)
    except Exception: pass
    return s,b
P=lambda m,u,b:c('-X',m,'-H','Content-Type: application/json','-d',json.dumps(b),u)
for t in T:
    print(len(t['s']),t['s'])
    if '--go' not in sys.argv: continue
    s,k=P('POST',B+'/issue',{'fields':{'project':{'key':'SV'},'issuetype':{'name':'Bug'},'priority':{'name':'Medium'},'parent':{'key':t['p']},'assignee':{'accountId':t['a']},'summary':t['s'],'description':t['d'],'customfield_10153':{'id':t['pa']}}}); print(s,k); k=k['key']
    print('img',c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@/tmp/coach/v/'+t['img'],f'{B}/issue/{k}/attachments')[0])
    for o in t['rel']: print(o,P('POST',B+'/issueLink',{'type':{'name':'Relates'},'inwardIssue':{'key':k},'outwardIssue':{'key':o}})[0])
    f=c(f'{B}/issue/{k}')[1]['fields']; a=json.dumps(c(f'https://shopview.atlassian.net/rest/api/3/issue/{k}?fields=description')[1]); print(f['summary'],'|',f['status']['name'],f['priority']['name'],f['assignee']['displayName'],f['parent']['key'],f['customfield_10153']['value'],[x['filename'] for x in f['attachment']],'media',a.count('"type": "media"'),a.count('"type": "file"'),[l['type']['name'] for l in f['issuelinks']])
