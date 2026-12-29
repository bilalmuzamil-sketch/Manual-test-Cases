# go.py <batch.json> : {"key":{"veh":{..}|null,"m":["..",".."]},...}
import json,sys; BF=sys.argv[1]; A_=sys.argv[2:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
B=json.load(open(BF)); setup() if not os.path.exists('/tmp/coach/q/.in') or time.time()-os.path.getmtime('/tmp/coach/q/.in')>3000 else None; open('/tmp/coach/q/.in','w').write('1')
old=[k for k in B if k in W]; assert not old or '--again' in A_,'used before: '+str(old)
for k,v in B.items(): mk([k],v.get('veh') or {'make':'Freightliner','model':'Cascadia','year':'2019'})
with TP(8) as x:
    from concurrent.futures import as_completed
    for f in as_completed([x.submit(run,[k]+v['m']) for k,v in B.items()]): print(f.result(),flush=True)
