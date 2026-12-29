# gol.py <batch.json> : {"key":{"lines":["name on the order"],"m":["message"]}}: lines made by hand first, then a new chat
import json,sys; BF=sys.argv[1]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
B=json.load(open(BF)); pass
lt='a2296198-4fdd-4e99-8829-a3bef455939a'; mk([k for k in B if k not in W])
def line(i,nm):
    r=api('POST','/api/work-orders/lines/create',{'assigned_techs':[],'description':None,'line_name':nm,'tech_assigned_id':None,'is_diagnosis':False,'is_authorized_to_repair':False,'is_parts_required_are_authorized':False,'logged_techs':[],'deletable':False,'time_estimate':'120','tech_time':'120','work_order_id':i,'another':False,'labour_type_id':lt,'status':'authorization_required'})
    return r
def one(k):
    for n in B[k]['lines']: r=line(W[k]['id'],n); 
    return str(r[0] if isinstance(r,tuple) else r)[:60]+' '+run([k]+B[k]['m'])
sys.path.insert(0,'/tmp')
with TP(8) as x:
    from concurrent.futures import as_completed
    for f in as_completed([x.submit(one,k) for k in B]): print(f.result(),flush=True)
