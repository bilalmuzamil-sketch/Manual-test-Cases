# do something to the order while a plan is being made. mid.py key action
import sys,json,uuid; ARGS=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
k,act=ARGS; w=W[k]['id']; out=[f'## {k} {W[k]["n"]} {act}']; t=api('POST',f'/api/shopcoach/work-orders/{w}/thread',{})[1]['thread']['id']; P=lambda x:max(x.get('plans') or [],key=lambda p:p['created_at'],default=None)
def show():
    x=th(w)[1]; p=P(x) if isinstance(x,dict) else None; out.append('  last: '+re.sub(r'\s+',' ',str((lambda z:z.get('text') or z.get('content'))((msgs(t) or [{}])[-1])))[:260]); 
    for l in ((p or {}).get('proposal') or {}).get('lines',[]): out.append(f"   {l['number']}{'[x]' if l.get('selected') else '[ ]'}{l['name'][:40]}|{l.get('state')}|{l.get('estimate')}|{(l.get('on_work_order') or '')}")
    return p
def add(p): r=api('POST',f"/api/shopcoach/plans/{p['id']}/commit",{'revision':p['revision'],'addAttemptId':str(uuid.uuid4())}); out.append(f'  Add -> {r[0]} {str(r[1])[:230] if r[0]!=200 else "ok"}')
def wait():
    T=time.time(); time.sleep(3)
    while time.time()-T<110 and busy(th(w)[1]): time.sleep(2)
api('POST',f'/api/shopcoach/threads/{t}/messages',{'content':'Replace the starter, the horn and the wiper blades.'}); time.sleep(8)
if act=='line':
    r=api('POST','/api/work-orders/lines/create',{'assigned_techs':[],'description':None,'line_name':'Replace the horn','tech_assigned_id':None,'is_diagnosis':False,'is_authorized_to_repair':False,'is_parts_required_are_authorized':False,'logged_techs':[],'deletable':False,'time_estimate':'60','tech_time':'60','work_order_id':w,'another':False,'labour_type_id':'a2296198-4fdd-4e99-8829-a3bef455939a','status':'authorization_required'}); out.append(f'  line by hand {r[0]}')
elif act=='delete': r=api('POST','/api/work-orders/delete',{'work_order_id':w}); out.append(f'  order deleted {r[0]}')
elif act=='truck':
    v=api('POST','/api/vehicles/create',{'company_id':S['co'],'customer_id':S['ct'],'unit':'ZZ-'+k+'2','maker_name':'Peterbilt','model_name':'389','year':'2010'})[1]['data']['id']; out.append('  truck changed '+str(api('POST','/api/work-orders/change-vehicle',{'work_order_id':w,'vehicle_id':v})[0]))
else: r=api('POST','/api/work-orders/change-status',{'id':w,'status':act}); out.append(f'  order {act} {r[0]} {str(r[1])[:120] if r[0]>201 else ""}')

try: wait()
except KeyError: out.append('  chat not reachable: '+str(th(w))[:200])
p=show()
if p: add(p)
r=api('GET',f'/api/work-orders/lines/{w}?limit=50'); 
try: out+= ['   saved: '+l['line_name']+' '+l['status'] for l in r[1]['data']['collection']]
except Exception as e: out.append('  lines '+str(r)[:150])
print('\n'.join(out),flush=True)
