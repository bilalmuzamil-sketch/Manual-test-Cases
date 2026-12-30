import sys; sys.path.insert(0,'/tmp/coach'); from qa import *
c=C('sv13755'); W='b3c8c820-f815-4cf1-8938-10956c5ee71a'; c('POST','/api/iam/change-location',{'workplace_id':W,'workplace_timezone':'America/Edmonton'}); S=json.load(open('/tmp/coach/v/tp.json')); ROLE='af8d02b5-ecd1-4205-a82f-32a4d5bb1015'; DEP='277aefa7-f8ad-4a1e-9fc1-0c5eff1c979d'
n='Third'; r=c('POST','/api/iam/create',{'email':f'zz15130.{n.lower()}<email>','firstName':'ZZ15130','lastName':n+' 0516','roleId':ROLE,'departments':[DEP],'workPlaceId':W,'first_name':'ZZ15130','last_name':n+' 0516','role_id':ROLE,'work_place_id':W,'workplace_id':W}); print(n,r[0])
L=[x for x in c('GET','/api/staff?search=ZZ15130&limit=100')[1]['data']['collection'] if x['first_name']=='ZZ15130']; S['staff'].update({x['last_name'].split()[0]:{'id':x['id'],'staff_id':x['staff_id'],'name':x['first_name']+' '+x['last_name']} for x in L})
r=c('POST',f"/api/staff/{S['staff'][n]['staff_id']}/change",{'first_name':'ZZ15130','last_name':n+' 0516','email':f'zz15130.{n.lower()}<email>','role_id':ROLE,'workplace_id':W,'job_title':None,'salary_type':None,'salary':0,'billable':False,'clockable':True,'technician':True,'is_technician':True,'is_sales_rep':False}); print(r[0])
co='009ad029-80d6-4c75-afc6-3576b8f6fc3b'; ct=c('POST','/api/contacts/create',{'company_id':co,'first_name':'ZZ','last_name':'Tech3'})[1]['data']['contact_id']
for k in 'IJK':
    v=c('POST','/api/vehicles/create',{'company_id':co,'customer_id':ct,'unit':f'ZZ15130-{k}','maker_name':'Freightliner','model_name':'Cascadia','year':'2022'})[1]['data']['id']
    S['wo'][k]={'o':c('POST','/api/work-orders/create',{'company_id':co,'customer_id':ct,'vehicle_id':v,'workplace_id':W,'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True})[1]['data']['work_order_id']}
json.dump(S,open('/tmp/coach/v/tp.json','w')); print(list(S['wo']))
