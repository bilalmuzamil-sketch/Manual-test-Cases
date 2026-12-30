# tickets that need a line on the order, another engine, a past job, a changed truck, or an untick
import sys; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
import uuid; LT='a2296198-4fdd-4e99-8829-a3bef455939a'; out=open('/tmp/coach/rr/ob.txt','a')
def order(k,v):
    if k in W: return
    i=api('POST','/api/work-orders/create',{'company_id':S['co'],'customer_id':S['ct'],'vehicle_id':v,'workplace_id':S['w'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True})[1]['data']['work_order_id']; x=api('GET','/api/work-orders/view/'+i)[1]['data']['work_order']; W[k]={'id':i,'n':x.get('number'),'veh':v}
def line(k,nm): return api('POST','/api/work-orders/lines/create',{'assigned_techs':[],'description':None,'line_name':nm,'tech_assigned_id':None,'is_diagnosis':False,'is_authorized_to_repair':False,'is_parts_required_are_authorized':False,'logged_techs':[],'deletable':False,'time_estimate':'60','tech_time':'60','work_order_id':W[k]['id'],'another':False,'labour_type_id':LT,'status':'authorization_required'})[0]
G=W['hy_b']['veh']; P_=W['fl_g']['veh']; ng=[k for k in W if k.startswith('rrng')]
C={'make':'Freightliner','model':'Cascadia','year':'2019'}
def veh(k,e):
    r=api('POST','/api/vehicles/create',{'company_id':S['co'],'customer_id':S['ct'],'unit':'ZZ-'+k,'maker_name':'Freightliner','model_name':'Cascadia','year':'2019','engine':e})[1]['data']['id']; return r
g12=veh('rrng','Cummins Westport ISX12 G'); jobs=[]
for n in range(2):
    order(f'rr_15238_{n}',g12); jobs.append([f'rr_15238_{n}','Replace the spark plugs'])
    order(f'rr_15301_{n}',P_); jobs.append([f'rr_15301_{n}','Replace the steer tires.'])
for n in range(4): order(f'rr_15323_{n}',G); jobs.append([f'rr_15323_{n}','Replace the glow plugs.'])
mk([f'rr_15204a_{n}' for n in range(2)]+[f'rr_15204b_{n}' for n in range(4)]+[f'rr_15320_{n}' for n in range(2)]+[f'rr_15341_{n}' for n in range(3)]+['rr_15133_0'],C); save()
for n in range(2): print('line',line(f'rr_15204a_{n}','Replace brake chamber on axle 1')); jobs.append([f'rr_15204a_{n}','Replace the brake chamber on axle 3'])
for n in range(4): line(f'rr_15204b_{n}','Diagnose air compressor'); jobs.append([f'rr_15204b_{n}','Replace the air compressor'])
def two(k):
    a=run([k,'Replace the wiper blades and the cabin filter.']); w=W[k]['id']; p=max(th(w)[1]['plans'],key=lambda p:p['created_at']); r=api('POST',f"/api/shopcoach/plans/{p['id']}/commit",{'revision':p['revision'],'addAttemptId':str(uuid.uuid4())}); time.sleep(4); return a+f'\n   ADD {r[0]}\n'+run([k,'Replace the horn, the starter, the mud flaps and the left mirror.','Drop 3 and 4.'])
def f(j): return two(j[0]) if j[0].startswith('rr_15341') else run(j)
from concurrent.futures import as_completed
with TP(4) as x:
    for q in as_completed([x.submit(f,j) for j in jobs+[[f'rr_15341_{n}'] for n in range(3)]+[['rr_15133_0','Replace the starter']]+[[f'rr_15320_{n}',"Truck won't start. Diagnose it, and replace the starter if it is bad."] for n in range(2)]]): out.write(q.result()+'\n'); out.flush()
out.write('DONE\n'); out.flush()
