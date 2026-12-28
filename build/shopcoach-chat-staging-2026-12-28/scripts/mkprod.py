import sys,io,contextlib; sys.argv=['x','prod']
with contextlib.redirect_stdout(io.StringIO()): exec(open('/tmp/sv14735/seed.py').read().split("N={'low'")[0])
import json,os
O='72b2cc90-6964-4429-a207-76e55f946936'; WP='4c869c8b-fdad-4f16-a882-21de3dbd0748'
B=['catalogInventoryCreateAndEdit','catalogInventoryView','customerPortalPageAccess','customersCreateAndEdit','customersView','invoicingPaymentsCreateAndEdit','invoicingPaymentsView','partSalesCreateAndEdit','partSalesView','scheduleCreateAndEdit','scheduleDelete','scheduleView','seeFinancialData','seeLaborFinancials','timesheetsView','vendorOrderManagementCreateAndEdit','vendorOrderManagementView','viewHistoryLogs','woFullViewMode','woOrderParts','woPickParts','woReviewWorkOrders','woViewStats','workOrderLinesCreateAndEdit','workOrderLinesDelete','workOrdersCreateAndEdit','workOrdersView']
NP=[c for c in B if c not in('seeFinancialData','seeLaborFinancials')]
R={'manual':(B,'full',True),'noprice':(NP,'full',False),'viewonly':(['workOrdersView','woFullViewMode'],'full',False),'techview':([c for c in NP if c!='woFullViewMode']+['woTechViewMode'],'tech',False)}
def roles():
    r=api('GET',f'/api/organizations/{O}/roles?pagination[page]=1&pagination[rowsPerPage]=1000')[1]['data']; return r.get('collection',r) if isinstance(r,dict) else r
rl=roles(); print(len(rl)); mp={}; need=set(B+['woTechViewMode'])
for x in sorted(rl,key=lambda x:x['name'] not in('Technician','Admin','Service Manager')):
    mp.update({y['code']:y['id'] for y in api('GET','/api/roles/'+x['id'])[1]['data']['fe_permissions']})
    if need<=set(mp): break
print('missing',need-set(mp)); d=api('GET','/api/departments?limit=5')[1]; d=d.get('data',d); d=d.get('collection',d) if isinstance(d,dict) else d; dep=d[0]['id']
out=json.load(open('/tmp/coach/roles6p.json')) if os.path.exists('/tmp/coach/roles6p.json') else {}
for k,(c,vm,fin) in R.items():
    if k in out: continue
    nm='ZZAUTOTEST SC '+k; have=[x['id'] for x in rl if x['name']==nm]
    if not have: api('POST','/api/roles',{'name':nm,'fePermissions':[mp[i] for i in c if i in mp],'organization':O,'viewMode':vm,'crossToggles':{'seeFinancialData':fin,'seeApArData':False,'viewHistoryLogs':True},'description':'ShopCoach test role','templateId':None}); have=[x['id'] for x in roles() if x['name']==nm]
    s,u=api('POST','/api/iam/create',{'email':f'zzautotest.sc.{k}@example.com','first_name':'ZZAUTOTEST SC','last_name':k,'role_id':have[0],'departments':[dep],'workplace_id':WP,'work_place_id':WP}); print(k,s,str(u)[:160])
    if s<300: out[k]={'role':have[0],'user':u}; json.dump(out,open('/tmp/coach/roles6p.json','w'))
