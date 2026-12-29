# gov.py <batch.json>: like go.py, but "vid" uses an existing truck (its history counts)
import json,sys; BF=sys.argv[1]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
B=json.load(open(BF)); assert not [k for k in B if k in W]
for k,v in B.items():
    i=api('POST','/api/work-orders/create',{'company_id':S['co'],'customer_id':S['ct'],'vehicle_id':v['vid'],'workplace_id':S['w'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True})[1]['data']['work_order_id']; x=api('GET','/api/work-orders/view/'+i)[1]['data']['work_order']; W[k]={'id':i,'n':x.get('number') or x.get('work_order_number'),'veh':v['vid']}
save()
with TP(8) as x:
    from concurrent.futures import as_completed
    for f in as_completed([x.submit(run,[k]+v['m']) for k,v in B.items()]): print(f.result(),flush=True)
