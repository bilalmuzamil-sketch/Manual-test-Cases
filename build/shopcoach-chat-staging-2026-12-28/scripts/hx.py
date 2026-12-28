import sys; sys.argv=['x','[]']; exec(open('/tmp/coach/say.py').read().split("if __name__")[0])
D=json.load(open('/tmp/coach/wo.json')); wp='b3c8c820-f815-4cf1-8938-10956c5ee71a'; lt='a2296198-4fdd-4e99-8829-a3bef455939a'
def wo(v): 
    i=api('POST','/api/work-orders/create',{'company_id':D['co'],'vehicle_id':v,'workplace_id':wp,'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True,'customer_id':D['ct']})[1]['data']['work_order_id']; n=api('GET','/api/work-orders/view/'+i)[1]['data']['work_order']['display_number']; D['wo'].append({'id':i,'n':n,'veh':v}); return i,len(D['wo'])-1,n
def line(i,nm,est,tech,end):
    r=api('POST','/api/work-orders/lines/create',{'assigned_techs':[],'description':None,'line_name':nm,'tech_assigned_id':None,'is_diagnosis':False,'is_authorized_to_repair':False,'is_parts_required_are_authorized':False,'logged_techs':[],'deletable':False,'time_estimate':str(est),'tech_time':None if tech is None else str(tech),'work_order_id':i,'another':False,'labour_type_id':lt,'status':'authorization_required'})
    j=json.dumps(api('GET','/api/work-orders/lines/'+i)[1]); l=re.search(r'"line_id": "([0-9a-f-]{36})"',j).group(1); o=[r[0]]
    for st in end: o.append(api('POST','/api/work-orders/lines/change-status',{'line_id':l,'status':st})[0])
    x=json.loads(j); print('  line',nm,est,tech,o,re.findall(r'"tech_time": ?[^,]*',json.dumps(api('GET','/api/work-orders/lines/'+i)[1]))[:1],re.findall(r'"status": ?"[^"]*"',json.dumps(api('GET','/api/work-orders/lines/'+i)[1]))[:1])
V=[('tech 2.4 of 4',240,144,['authorized','in_progress','complete']),('no tech, est 3',180,None,['authorized','in_progress','complete']),('declined 5.5',330,330,['authorization_declined']),('still waiting 6',360,360,[])]
out=[]
for z,(nm,e,t,end) in enumerate(V):
    v=api('POST','/api/vehicles/create',{'company_id':D['co'],'unit':f'SCH-{z}{int(time.time())%1000}','make':'Freightliner','model':'Cascadia','year':'2023','customer_id':D['ct']})[1]['data']['id']
    a,ka,na=wo(v); line(a,'Replace the starter',e,t,end); b,kb,nb=wo(v); out.append(kb); print(nm,'past',na,'new',kb,nb)
json.dump(D,open('/tmp/coach/wo.json','w')); json.dump(out,open('/tmp/coach/hx.json','w')); print(out)
