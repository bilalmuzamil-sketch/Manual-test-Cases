import sys; n=4; YR=['2010','2022','1995','2016']; sys.argv=['x','staging']; exec(open('/tmp/sv14735/seed.py').read().split("N={'low'")[0]); import json,time
D=json.load(open('/tmp/coach/wo.json')); c,ct=D['co'],D['ct']
for k in range(n):
    u='SC-%d'%(len(D['wo'])+1); v=api('POST','/api/vehicles/create',{'company_id':c,'customer_id':ct,'unit':u,'make':'Freightliner','model':'Cascadia','year':YR[k]})[1]['data']['id']
    i=api('POST','/api/work-orders/create',{'company_id':c,'customer_id':ct,'vehicle_id':v,'workplace_id':w['id'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True})[1]['data']['work_order_id']; x=api('GET','/api/work-orders/view/'+i)[1]['data']['work_order']; D['wo'].append({'id':i,'n':x['display_number'],'veh':v}); print(len(D['wo'])-1,x['display_number'])
json.dump(D,open('/tmp/coach/wo.json','w'))
for rid in ('50bf6a0d',):
    pass
s=api('GET','/api/staff?limit=2000&search=<email>')[1]; print(json.dumps(s)[:700])
