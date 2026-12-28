import sys; sys.argv=['x','[]']; exec(open('/tmp/coach/say.py').read().split("if __name__")[0])
O='d55bc308-e61a-438d-b5f1-c7a73c89d49f'; me=json.load(open('me.json'))
src=api('GET','/api/roles/'+me['role'])[1]['data']; base=sorted(x['code'] for x in src['fe_permissions'])
full=base+['shopCoachLineBuilder']; HD='b3c8c820-f815-4cf1-8938-10956c5ee71a'; LB='f8a8b802-7780-4b16-bf10-343caeb616b2'
Q='pagination[page]=1&pagination[rowsPerPage]=1000'
def roles():
    r=api('GET',f'/api/organizations/{O}/roles?'+Q)[1]['data']; return r.get('collection',r) if isinstance(r,dict) else r
mp={}; rl=roles(); print(len(rl))
for x in sorted(rl,key=lambda x:x['name'] not in ('Technician','Admin','Service Advisor','ZZAUTOTEST Full Access','ZZAUTOTEST SC adv')):
    mp.update({y['code']:y['id'] for y in api('GET','/api/roles/'+x['id'])[1]['data']['fe_permissions']})
    if {'shopCoachLineBuilder','woTechViewMode','customersView'}<=set(mp): break
print('missing',[c for c in full+['woTechViewMode'] if c not in mp])
R={'adv':(full,'full',True,HD),'noprice':([c for c in full if c not in('seeFinancialData','seeLaborFinancials')],'full',False,HD),'viewonly':(['workOrdersView','woFullViewMode'],'full',False,HD),'other':(full,'full',True,LB),'techview':([c for c in full if c!='woFullViewMode']+['woTechViewMode'],'tech',False,HD),'manual':(base,'full',True,HD),'nowo':(['customersView'],None,False,HD)}
out=json.load(open('roles6.json')) if os.path.exists('roles6.json') else {}
for k,(c,vm,fin,wp) in R.items():
    if k in out: continue
    have=[x['id'] for x in rl if x['name']=='ZZAUTOTEST SC '+k]
    s,b=(201,None) if have else api('POST','/api/roles',{'name':'ZZAUTOTEST SC '+k,'fePermissions':[mp[i] for i in c],'organization':O,'viewMode':vm,'crossToggles':{'seeFinancialData':fin,'seeApArData':False,'viewHistoryLogs':True},'description':'ShopCoach test role','templateId':None})
    if s>=300: print(k,s,str(b)[:400]); continue
    rid=(have or [x['id'] for x in roles() if x['name']=='ZZAUTOTEST SC '+k])[0]
    e=f'zzautotest.sc.{k}@example.com'; s2,u=api('POST','/api/iam/create',{'email':e,'first_name':'ZZAUTOTEST SC','last_name':k,'role_id':rid,'departments':[me['dep']],'workplace_id':wp,'work_place_id':wp})
    print(k,s,rid,s2,str(u)[:200]); out[k]={'role':rid,'user':u}; json.dump(out,open('roles6.json','w'))
