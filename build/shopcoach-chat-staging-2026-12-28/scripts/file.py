import json,subprocess
B='https://shopview.atlassian.net/rest/api/2'
def c(*a): 
    o=subprocess.run(['curl','-s','-m','90','-w','\n%{http_code}',*a],capture_output=True,text=True).stdout; b,_,s=o.rpartition('\n'); return s,(json.loads(b) if b.strip() else {})
S='https://app.staging.shopview.com/workorders/'
W=json.load(open('wo.json'))['wo']
d=f"""Found while testing the new ShopCoach chat on staging ([SV-12805|https://shopview.atlassian.net/browse/SV-12805])

h3. Summary
ShopCoach asks "Diagnose it first?". When you answer *Diagnose first*, the plan comes back with the same diagnosis on two lines, both ticked. Clicking Add puts both on the work order, so the customer is charged for the diagnosis twice.
*Where it happens:* staging only. The new chat isn't on production yet.

h3. Steps to reproduce
# Sign in to [staging|https://app.staging.shopview.com] at *Staging Heavy Duty - 9919*.
# Open a work order that has a customer and a unit but no lines. Click the blue-outlined *ShopCoach Line Builder* button at the top right.
# Type this and press Enter: _Coolant is disappearing and there is white smoke, maybe the EGR cooler. Diagnose it or replace the EGR cooler_
# ShopCoach asks if it should diagnose first. Click *Diagnose first*. (If it builds a plan without asking, start again on another work order.)
# Wait about 30 seconds. *Draft 1* and *Draft 3* are both the same diagnosis, and the button says *Add 2 Lines*.
# Click *Add 2 Lines*, then *Show on the work order*. Both diagnosis lines are there, each with its own labor charge.

!double-diagnosis.png|width=1100,height=636!
_Left: the plan on S2-62659. Right: the two lines after Add on S2-62661._

*Fastest way to see it:* open [the chat on S2-62659|{S}{W[4]['id']}/lines?chat={W[4]['id']}]. The plan is still there, not added.

h3. Expected behaviour
One diagnosis line, with the repair waiting for it. From SV-12805: _"Given a diagnose-first answer, the plan has a selectable diagnosis line and an unticked After diagnosis repair."_

h3. Current behaviour
It happened every time *Diagnose first* was the answer (4 of 4), for two different repairs, in two shops:
||Work order||First diagnosis line||Second diagnosis line||
|S2-62659|Diagnose coolant disappearing and white smoke, 1.75 h|Diagnose coolant loss and white smoke, 2.5 h|
|S2-62661|Diagnose coolant disappearing and white smoke, 2.25 h ($337.39)|Diagnose coolant loss and white smoke, 1.75 h ($262.41)|
|S2-60456|Diagnose coolant disappearing and white smoke, 1.75 h|Diagnose coolant loss and white smoke, 2.0 h|
|Caliper job in a second test shop|Diagnose truck pulling to the left when braking, 1.5 h|Diagnose truck pulling to the left when braking, 1.75 h|

The repair itself is handled correctly: it's unticked and says it waits for the diagnosis.

*Tested on:* 28 December 2026, staging, version v26.52.3-11911a6, signed in as Admin."""
s,r=c('-X','POST','-H','Content-Type: application/json','-d',json.dumps({'fields':{'project':{'key':'SV'},'issuetype':{'name':'Bug'},'priority':{'name':'Medium'},'parent':{'key':'SV-13623'},'summary':'ShopCoach: answering "Diagnose first" adds the same diagnosis to the plan twice','description':d,'customfield_10153':{'id':'10141'}}}),B+'/issue'); print(s,r); k=r['key']
print(c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@double-diagnosis.png',f'{B}/issue/{k}/attachments')[0])
for o in ('SV-12805','SV-15092'): print(o,c('-X','POST','-H','Content-Type: application/json','-d',json.dumps({'type':{'name':'Relates'},'inwardIssue':{'key':k},'outwardIssue':{'key':o}}),B+'/issueLink')[0])
f=c(f'{B}/issue/{k}')[1]['fields']; print(k,f['issuetype']['name'],f['status']['name'],f['priority']['name'],f['parent']['key'],f['customfield_10153']['value'],[a['filename'] for a in f['attachment']],len(f['issuelinks']))
