import sys,threading
from lib import *
from concurrent.futures import ThreadPoolExecutor as T
L=['7eea9a2b-8974-4c79-bb7e-72377a78b28e','c26656b5-a2e2-4d18-9b61-b15e4882f881','db469b36-c4e5-42cd-b9bc-20950e3d6940','ce1f2549-24a9-485c-a849-267f8918d66e']
WP='b3c8c820-f815-4cf1-8938-10956c5ee71a'
def make(co,ct,i,invoice=True,veh=None):
    out=[]
    def st(m,p,b):
        s,r=api(m,p,b); out.append((p.split('/api/')[1],s, '' if s<300 else str(r)[:200])); return r
    v=veh or st('POST','/api/vehicles/create',{'company_id':co,'customer_id':ct,'unit':f'SV12577-{co[:3]}-{i}'}) 
    if not isinstance(v,str): v=v['data'].get('vehicle_id') or v['data'].get('id')
    r=st('POST','/api/work-orders/create',{'company_id':co,'customer_id':ct,'vehicle_id':v,'workplace_id':WP,'start_date':'2026-12-24','is_vehicle_here':True}); w=r['data'].get('work_order_id') or r['data'].get('id')
    r=st('POST',f'/api/work-orders/{w}/lines/create-from-canned-line',{'canned_line_id':L[i%len(L)],'status':'authorized'}); st('POST','/api/work-orders/change-mileage',{'work_order_id':w,'mileage':'1000'})
    s,b=api('GET','/api/work-orders/lines/'+w); d=b['data']; lines=d if isinstance(d,list) else d.get('collection') or d.get('lines')
    if invoice:
        for ln in lines:
            lid=ln.get('line_id') or ln.get('id')
            st('POST','/api/work-orders/lines/change-story',{'line_id':lid,'tech_story':'Done','work_order_id':w})
            st('POST','/api/work-orders/lines/change-status',{'line_id':lid,'work_order_id':w,'status':'complete'})
        st('POST','/api/work-orders/change-status',{'id':w,'status':'complete'})
        r=st('POST','/api/invoices/create',{'work_order_id':w})
    s,b=api('GET','/api/work-orders/view/'+w); wo=b['data'].get('work_order',b['data'])
    return {'wo':w,'veh':v,'number':wo.get('display_number'),'total':wo.get('total_cost'),'status':wo.get('status'),'inv':(r['data'] if isinstance(r,dict) and 'data' in r else str(r)[:200]),'steps':out}
if __name__=='__main__':
    S=json.load(open('state.json')); jobs=[]
    for a in sys.argv[1:]:
        c,k,n=a.split(':'); jobs+=[(c,k,j) for j in range(int(n))]
    def run(x):
        c,k,j=x
        try: r=make(S['co'][c],S['ct'][k],j)
        except Exception as e: r={'error':repr(e)}
        r['co']=c; return r
    with T(5) as ex: R=list(ex.map(run,jobs))
    try: old=json.load(open('invoices.json'))
    except Exception: old=[]
    json.dump(old+R,open('invoices.json','w'),indent=1)
    for r in R: print(r['co'],r.get('number'),r.get('total'),r.get('status'),r.get('error') or [x for x in r['steps'] if x[1]>=300])
