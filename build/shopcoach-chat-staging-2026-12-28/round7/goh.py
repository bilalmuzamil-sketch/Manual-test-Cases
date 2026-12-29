# goh.py <batch.json> : {"key":{"past":[["line name",hours,"done"|"declined"]],"m":[..]}}: a past work order on the truck, then a new one with a chat
import json,sys; BF=sys.argv[1]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
B=json.load(open(BF)); lt='a2296198-4fdd-4e99-8829-a3bef455939a'; mk([k for k in B if k not in W])
def past(k):
    i=api('POST','/api/work-orders/create',{'company_id':S['co'],'customer_id':S['ct'],'vehicle_id':W[k]['veh'],'workplace_id':S['w'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True})[1]['data']['work_order_id']; o=[]
    for nm,h,end in B[k]['past']:
        have=set(re.findall(r'"line_id": "([0-9a-f-]{36})"',json.dumps(api('GET','/api/work-orders/lines/'+i)[1])))
        o.append(api('POST','/api/work-orders/lines/create',{'assigned_techs':[],'description':None,'line_name':nm,'tech_assigned_id':None,'is_diagnosis':False,'is_authorized_to_repair':False,'is_parts_required_are_authorized':False,'logged_techs':[],'deletable':False,'time_estimate':str(int(h*60)),'tech_time':str(int(h*60)),'work_order_id':i,'another':False,'labour_type_id':lt,'status':'authorization_required'})[0])
        l=(set(re.findall(r'"line_id": "([0-9a-f-]{36})"',json.dumps(api('GET','/api/work-orders/lines/'+i)[1])))-have).pop()
        api('POST','/api/work-orders/lines/change-story',{'line_id':l,'work_order_id':i,'tech_story':'Done and tested.'})
        for st in (['authorized','in_progress','complete'] if end=='done' else ['authorization_declined']): o.append(api('POST','/api/work-orders/lines/change-status',{'line_id':l,'status':st})[0])
    W[k]['past']=i; return o
def one(k): return str(past(k))+' '+run([k]+B[k]['m'])
with TP(8) as x:
    from concurrent.futures import as_completed
    for f in as_completed([x.submit(one,k) for k in B]): print(f.result(),flush=True)
save()
