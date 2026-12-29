import json,subprocess
B='https://shopview.atlassian.net/rest/api/2/issue/'; U='https://shopview.atlassian.net/browse/'
def c(m,u,b=None):
    a=['curl','-s','-m','40','-X',m,'-w','\n%{http_code}','-H','Content-Type: application/json',u]+(['-d',json.dumps(b)] if b is not None else [])
    t,_,s=subprocess.run(a,capture_output=True,text=True).stdout.rpartition('\n'); return int(s),(json.loads(t) if t.strip().startswith(('{','[')) else t)
L=lambda k:f'[{k}|{U}{k}]'
M={'SV-15193':('LLM: Shop Coach: some job names are wrong or don\'t say what will be done ("Alternator", "Rear", the old refrigerant amount), also on the estimate',
 '*Also covered here:* a job name that keeps the old amount (from '+L('SV-15150')+').\n* A refrigerant job was planned with 3 pounds of R134a. After changing it to 2 pounds by message, the part changed but the job name still says 3 pounds (S2-72764, and S2-72772, which was added to the work order).\n* Changed to 40, then 42 ounces: the name still says 3 pounds (S2-72771).\n* Expected: the amount in the name changes with the part, as it already does for coolant (S2-72793, S2-72767).'),
 'SV-15195':('LLM: Shop Coach: text that isn\'t for the customer is printed on the customer\'s estimate (private remarks, ShopCoach\'s own assumptions)',
 '*Also covered here:* ShopCoach\'s own assumptions in the customer\'s description, after a draft is changed by message (from '+L('SV-15159')+'). It happened 4 of 4 times.\n||Work order||Change asked for||Text the customer reads||\n|S2-73042|Also replace the horn relay on that line|Estimate assumes the horn can be reached with routine access; asset configuration and horn location are not recorded.|\n|S2-73043|Also replace the starter relay on that line|Estimate assumes normal access to the starter after battery disconnection.|\n|S2-73045|Also replace the drive belt on that line|Assumes a conventional belt-driven alternator with no additional component removal for access.|\n|S2-67716|Also replace the horn relay on that line|Estimate assumes normal, direct access without additional teardown.|\n* Expected: the description says only what work will be done. Assumptions stay in the chat and in Details (S8-R3 and S10-R6).\n* In both cases the plan doesn\'t show the description, so the advisor only sees it before Add by opening Details.')}
O={'SV-15150':('SV-15193','Closing this one in favour of '+L('SV-15193')+'. Both are job names written by the LLM that end up wrong or unclear on the estimate. LLM findings are now kept together, one ticket for each kind of problem, so they can be handled as a group. The examples from here are now on that ticket.'),
 'SV-15159':('SV-15195','Closing this one in favour of '+L('SV-15195')+'. In both, the LLM puts text that is not meant for the customer into the line description, and it prints on the estimate. LLM findings are now kept together, one ticket for each kind of problem, so they can be handled as a group. All examples from here are now on that ticket.')}
for k,(t,b) in M.items():
    s,r=c('POST',B+k+'/comment',{'body':b}); print(k,'comment',s,r.get('id')); print(k,'title',len(t),c('PUT',B+k,{'fields':{'summary':t}})[0])
for k,(to,b) in O.items():
    s,r=c('POST',B+k+'/comment',{'body':b}); assert s==201; print(k,'comment',r['id']); print('link',c('POST',B[:-6]+'issueLink',{'type':{'name':'Relates'},'inwardIssue':{'key':k},'outwardIssue':{'key':to}})[0])
    t=[x for x in c('GET',B+k+'/transitions')[1]['transitions'] if x['to']['name'].upper()=='OBSOLETE'][0]; print('obsolete',c('POST',B+k+'/transitions',{'transition':{'id':t['id']}})[0])
A=['SV-'+n for n in '15150 15159 15151 15200 15201 15219 15231 15237 15249 15268 15274'.split()]
for k in A:
    s,r=c('PUT',B+k,{'fields':{'parent':None}})
    if s!=204: s,r=c('PUT',B+k,{'update':{'parent':[{'set':{'none':True}}]}})
    f=c('GET',B+k+'?fields=summary,status,resolution,parent,comment,issuelinks')[1]['fields']; print(k,s,'' if s==204 else str(r)[:200],f['status']['name'],(f.get('resolution')or{}).get('name'),'parent',(f.get('parent')or{}).get('key'),'links',len(f['issuelinks']),'last:',f['comment']['comments'][-1]['body'][:45],'|',f['summary'][:60])
