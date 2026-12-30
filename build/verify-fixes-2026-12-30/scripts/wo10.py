import sys; sys.path.insert(0,'/tmp/coach'); from qa import *
c=C('sv12410'); W='b3c8c820-f815-4cf1-8938-10956c5ee71a'; c('POST','/api/iam/change-location',{'workplace_id':W,'workplace_timezone':'America/Edmonton'})
co=c('POST','/api/customers/create',{'name':'ZZAUTOTEST SV-12410'})[1]['data']['company_id']; ct=c('POST','/api/contacts/create',{'company_id':co,'first_name':'ZZ','last_name':'Parts'})[1]['data']['contact_id']
v=c('POST','/api/vehicles/create',{'company_id':co,'customer_id':ct,'unit':'ZZ-12410','maker_name':'Freightliner','model_name':'Cascadia','year':'2022'})[1]['data']['id']
o=c('POST','/api/work-orders/create',{'company_id':co,'customer_id':ct,'vehicle_id':v,'workplace_id':W,'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True})[1]['data']['work_order_id']
r=c('POST','/api/work-orders/lines/create',{'work_order_id':o,'lineName':'Replace seal ring','is_diagnosis':False,'is_authorized_to_repair':True,'is_parts_required_are_authorized':True,'status':'authorized'}); print(r[0],str(r[1])[:300])
n=c('GET',f'/api/work-orders/view/{o}')[1]; import re; print(o,re.findall(r"'number': '?(S[^',]*)",str(n))[:2]); json.dump({'o':o},open('/tmp/coach/v/wo10.json','w'))
