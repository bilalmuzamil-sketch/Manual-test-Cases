import sys; sys.path.insert(0,'/tmp/coach'); from qa import *
c=C('sv13755'); W='b3c8c820-f815-4cf1-8938-10956c5ee71a'; c('POST','/api/iam/change-location',{'workplace_id':W,'workplace_timezone':'America/Edmonton'}); DEP='277aefa7-f8ad-4a1e-9fc1-0c5eff1c979d'; ROLE='af8d02b5-ecd1-4205-a82f-32a4d5bb1015'
S={'staff':{},'wo':{}}; tag=time.strftime('%H%M')
L=[]
for p in ('search=ZZ15130&limit=100','filter=ZZ15130&limit=100','query=ZZ15130&limit=100'):
    L=[x for x in c('GET','/api/staff?'+p)[1]['data']['collection'] if x['first_name']=='ZZ15130']
    print(p,len(L))
    if L: break
if not L:
    T=c('GET',f'/api/technicians')[1]; print(str(T)[:300])
S['staff']={x['last_name'].split()[0]:{'id':x['id'],'staff_id':x['staff_id'],'name':x['first_name']+' '+x['last_name']} for x in L}; print(S['staff'])
r=c('GET','/api/labour-types'); print(r[0]); co='009ad029-80d6-4c75-afc6-3576b8f6fc3b'; ct=c('POST','/api/contacts/create',{'company_id':co,'first_name':'ZZ','last_name':'Tech'})[1]['data']['contact_id']; lt=next(x['id'] for x in c('GET','/api/labour-types')[1]['data']['collection'] if x['workplaceId']==W)
g=S['staff']['Gone']['staff_id']; st=S['staff']['Stay']['staff_id']
for k,te in (('A',[g]),('B',[g]),('C',[g,st]),('D',[g])):
    v=c('POST','/api/vehicles/create',{'company_id':co,'customer_id':ct,'unit':f'ZZ15130-{k}','maker_name':'Freightliner','model_name':'Cascadia','year':'2022'})[1]['data']['id']
    o=c('POST','/api/work-orders/create',{'company_id':co,'customer_id':ct,'vehicle_id':v,'workplace_id':W,'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True})[1]['data']['work_order_id']
    r=c('POST','/api/work-orders/lines/create',{'work_order_id':o,'lineName':f'Case {k} line','is_diagnosis':False,'is_authorized_to_repair':True,'is_parts_required_are_authorized':True,'status':'authorized','labour_type_id':lt,'estimated_hours':2,'time_estimate':2,'tech_time':2,'assigned_techs':te,'technicians':te}); S['wo'][k]={'o':o,'l':r[1]['data']['line_id'] if r[0]<300 else None}; print(k,r[0],str(r[1])[:120])
json.dump(S,open('/tmp/coach/v/tp.json','w')); r=c('GET',f"/api/work-orders/lines/{S['wo']['A']['o']}?limit=10")[1]['data']['collection'][0]; print({k:v for k,v in r.items() if 'tech' in k.lower() or 'time' in k.lower() or 'hours' in k.lower()})
