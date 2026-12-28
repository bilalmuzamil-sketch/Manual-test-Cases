import sys; sys.argv=['x','staging']; exec(open('/tmp/sv14735/seed.py').read().split("N={'low'")[0]); import json,time
D=json.load(open('/tmp/coach/wo.json')); H=[]
for old in (63,65,65): 
    i=api('POST','/api/work-orders/create',{'company_id':D['co'],'customer_id':D['ct'],'vehicle_id':D['wo'][old]['veh'],'workplace_id':w['id'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True})[1]['data']['work_order_id']; x=api('GET','/api/work-orders/view/'+i)[1]['data']['work_order']; D['wo'].append({'id':i,'n':x['display_number'],'veh':D['wo'][old]['veh']}); print(len(D['wo'])-1,x['display_number'],'same unit as',D['wo'][old]['n'])
json.dump(D,open('/tmp/coach/wo.json','w'))
