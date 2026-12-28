import json,subprocess,re
B='https://shopview.atlassian.net/rest/api/2'; ST='557058:17189c93-b223-4b4c-8efe-c508356d0492'
def c(*a):
    o=subprocess.run(['curl','-s','-m','90','-w','\n%{http_code}',*a],capture_output=True,text=True).stdout; b,_,s=o.rpartition('\n'); return s,(json.loads(b) if b.strip() else {})
J=lambda m,u,b: c('-X',m,'-H','Content-Type: application/json','-d',json.dumps(b),u)
print('ticket',J('PUT',B+'/issue/SV-15096',{'fields':{'summary':'Shop Coach: answering "Diagnose first" adds the same diagnosis to the plan twice','assignee':{'accountId':ST}}})[0]); f=c(B+'/issue/SV-15096?fields=summary,assignee,priority,issuetype')[1]['fields']; print(f['summary'],'|',f['assignee']['displayName'],f['priority']['name'],f['issuetype']['name'])
print('image',c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@no-question.png',B+'/issue/SV-15092/attachments')[0])
W=json.load(open('wo.json'))['wo']; S='https://app.staging.shopview.com/workorders/'
t=f"""I saw the same missing question with different wording. This time ShopCoach doesn't show its greeting: it builds the plan without asking, with both the diagnosis and the repair ticked and ready to add.

It happened on 2 new work orders on staging, as Admin at Staging Heavy Duty:
||Work order||Message||What came back||
|[S2-62660|{S}{W[5]['id']}/lines?chat={W[5]['id']}]|Coolant is disappearing and there is white smoke, maybe the EGR cooler. Diagnose it or replace the EGR cooler|Diagnosis 1.75 h and EGR cooler replacement 8.0 h, both ticked|
|[S2-62662|{S}{W[7]['id']}/lines?chat={W[7]['id']}]|Engine cranks but will not start. Diagnose it or replace the fuel pump|Diagnosis 1.25 h and fuel pump replacement 3.0 h, both ticked|

It doesn't happen every time. The same coolant message did get the question on 3 other work orders.

*To see it:* open the S2-62660 link. The plan is still there, not added. (On S2-62662 I have since changed the hours and added the diagnosis line.)

!no-question.png|width=640,height=HH!
_1: the diagnosis. 2: the repair that should have waited for an answer._

*Expected,* from SV-12805: _"Given a request that leaves "diagnose first or replace now" open, then a blocking question appears with Send Answers, no Add-able plan appears, and Skip and Build is unavailable."_

*Tested on:* 28 December 2026, staging, version v26.52.3-11911a6."""
from PIL import Image; w,h=Image.open('no-question.png').size; t=t.replace('HH',str(round(640*h/w)))
s,r=J('POST',B+'/issue/SV-15092/comment',{'body':t}); print('comment',s,r.get('id')); 
a=c('https://shopview.atlassian.net/rest/api/3/issue/SV-15092/comment/'+r['id'])[1]['body']; M=[]; T=[]
def wk(x):
    if x.get('type')=='media':M.append((x['attrs']['type'],x['attrs'].get('width')))
    if x.get('type')=='table':T.append(len(x['content']))
    for k in x.get('content',[]):wk(k)
wk(a); print(M,T)
