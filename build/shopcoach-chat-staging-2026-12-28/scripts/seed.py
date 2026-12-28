import sys; sys.argv=['x','staging']; exec(open('/tmp/sv14735/seed.py').read().split("N={'low'")[0]); import json,time
# four work orders, one per location rule; new customer
c=api('POST','/api/customers/create',{'name':'ZZAUTOTEST ShopCoach Fleet'})[1]['data']['company_id']; ct=api('POST','/api/contacts/create',{'company_id':c,'first_name':'Coach','last_name':'Tester'})[1]['data']['contact_id']; W=[]
for u in ('SC-1','SC-2','SC-3','SC-4'):
    v=api('POST','/api/vehicles/create',{'company_id':c,'customer_id':ct,'unit':u,'make':'Freightliner','model':'Cascadia','year':'2019'})[1]['data']['id']
    i=api('POST','/api/work-orders/create',{'company_id':c,'customer_id':ct,'vehicle_id':v,'workplace_id':w['id'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True})[1]['data']['work_order_id']; x=api('GET','/api/work-orders/view/'+i)[1]['data']['work_order']; W.append({'id':i,'n':x['display_number'],'veh':v}); print(W[-1], {k:x.get(k) for k in ('vehicle_make','make','model','year')})
json.dump({'co':c,'ct':ct,'wo':W},open('/tmp/coach/wo.json','w'))
