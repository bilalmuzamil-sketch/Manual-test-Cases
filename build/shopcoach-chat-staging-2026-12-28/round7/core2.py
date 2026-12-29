import sys,json; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
lt='a2296198-4fdd-4e99-8829-a3bef455939a'
P={'h1':('Replace the rear brake shoes','86465f5b-cf10-4684-bc36-648978a1f6e6','FLTPRO4702QP23K','BRAKE SHOE',2,50.60),'h2':('Replace the alternator','0a3b8ff3-6d5d-40ff-a9a6-d12324c443f4','213-4760','Remanufactured Alternator',1,32.76)}
mk(list(P))
def line(i,nm,end):
    api('POST','/api/work-orders/lines/create',{'assigned_techs':[],'description':None,'line_name':nm,'tech_assigned_id':None,'is_diagnosis':False,'is_authorized_to_repair':False,'is_parts_required_are_authorized':False,'logged_techs':[],'deletable':False,'time_estimate':'120','tech_time':'120','work_order_id':i,'another':False,'labour_type_id':lt,'status':'authorization_required'})
    return re.search(r'"line_id": "([0-9a-f-]{36})"',json.dumps(api('GET','/api/work-orders/lines/'+i)[1])).group(1)
def wo(v): return api('POST','/api/work-orders/create',{'company_id':S['co'],'customer_id':S['ct'],'vehicle_id':v,'workplace_id':S['w'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True})[1]['data']['work_order_id']
def one(k):
    nm,pid,num,ds,q,core=P[k]; i=W[k]['id']; l=line(i,nm,[]); o=[]
    c,r=api('POST','/api/work-orders/part/make-request',{'work_order':i,'line':l,'description':ds,'quantity':q,'part_number':num,'inventory_part_id':pid,'part_source_type':'inventory','core_charge':core,'is_authorized':False}); o.append(('part',c,str(r)[:120]))
    for st in ('authorized',): o.append(api('POST','/api/work-orders/lines/change-status',{'line_id':l,'status':st})[0])
    n=wo(W[k]['veh']); x=api('GET','/api/work-orders/view/'+n)[1]['data']['work_order']; W[k+'n']={'id':n,'n':x.get('display_number'),'veh':W[k]['veh']}; W[k]['line']=l; return k,W[k]['n'],o,W[k+'n']['n']
with TP(2) as x: print(list(x.map(one,P)))
save(); t=api('GET','/api/work-orders/lines/'+W['h1']['id'])[1]; print(json.dumps(t)[:200]); m=re.search(r'"parts?(_requests)?": ?\[\{.*',json.dumps(t)); print(m and m.group(0)[:1800])
