import sys; sys.argv=['x','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
import uuid
print('login',login()); LL=api('GET','/api/staff/my-workplaces')[1]['data']['collection']; H=next(x for x in LL if 'Heavy Duty' in x['name']); O2=[x for x in LL if x['id']!=H['id']]
print([x['name'] for x in LL])
def busyw(w):
    T=time.time()
    while time.time()-T<150:
        c,t=th(w)
        if c==200 and not busy(t): return t
        time.sleep(2.5)
try:
    for x in O2[:2]:
        print('==',x['name'],api('POST','/api/iam/change-location',{'workplace_id':x['id'],'workplace_timezone':x['timezone']})[0])
        v=api('POST','/api/vehicles/create',{'company_id':S['co'],'customer_id':S['ct'],'unit':'ZZ-loc','maker_name':'Freightliner','model_name':'Cascadia','year':'2015'})[1]['data']['id']
        r=api('POST','/api/work-orders/create',{'company_id':S['co'],'customer_id':S['ct'],'vehicle_id':v,'workplace_id':x['id'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True}); 
        if r[0]>=300: continue
        i=r[1]['data']['work_order_id']; c,t=api('POST',f'/api/shopcoach/work-orders/{i}/thread',{}); print('thread',c,str(t)[:120])
        if c>=300: continue
        tid=t['thread']['id']; print(api('POST',f'/api/shopcoach/threads/{tid}/messages',{'content':'Replace the starter. Replace both steer tires.'})[0]); time.sleep(3); t=busyw(i); p=t['plans'][-1]
        for l in p['proposal']['lines']: print('  ',l['name'],l['estimate'],[q['part_name'] for q in l['parts']])
        c,r=api('POST',f"/api/shopcoach/plans/{p['id']}/commit",{'revision':p['revision'],'addAttemptId':str(uuid.uuid4())}); print('add',c)
        for l in api('GET',f'/api/work-orders/lines/{i}?limit=100')[1]['data']['collection']: print('  saved',l['line_name'],l['time_estimate'],l['labour_type'],l['labour_rate'],l['labour_type_cost'])
        w=api('GET','/api/work-orders/view/'+i)[1]['data']['work_order']; print('  ',w.get('number'),w.get('display_number'))
finally:
    print('back',api('POST','/api/iam/change-location',{'workplace_id':H['id'],'workplace_timezone':H['timezone']})[0])
