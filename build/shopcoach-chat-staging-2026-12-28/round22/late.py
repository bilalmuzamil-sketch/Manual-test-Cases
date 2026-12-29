# during the build: Add, a second message, Stop after a hand edit
import sys,json,uuid; sys.argv=['x','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
mk(['gf_b'],{'make':'Freightliner','model':'Cascadia','year':'2024'}); w=W['gf_b']['id']; t=api('POST',f'/api/shopcoach/work-orders/{w}/thread',{})[1]['thread']['id']; print(W['gf_b']['n'])
api('POST',f'/api/shopcoach/threads/{t}/messages',{'content':'Replace the starter, the alternator, the water pump and the air dryer.'}); T=time.time()
while time.time()-T<60:
    x=th(w)[1]; p=max(x.get('plans') or [],key=lambda p:p['created_at'],default=None); ls=((p or {}).get('proposal') or {}).get('lines',[])
    if any(l.get('state')=='done' for l in ls) and busy(x):
        n=next(l for l in ls if l['state']=='done'); tok=n['progressive_edits']
        print('edit',api('PATCH',f"/api/shopcoach/plans/{p['id']}/lines/{n['number']}",{'action':'set_hours','value':4,'build_generation':p['turn']['build_generation'],'field_token':tok['hours'],'edit_id':str(uuid.uuid4())})[0])
        print('same token again',api('PATCH',f"/api/shopcoach/plans/{p['id']}/lines/{n['number']}",{'action':'set_hours','value':9,'build_generation':p['turn']['build_generation'],'field_token':tok['hours'],'edit_id':str(uuid.uuid4())})[0])
        print('add while building',str(api('POST',f"/api/shopcoach/plans/{p['id']}/commit",{'revision':p['revision'],'addAttemptId':str(uuid.uuid4())}))[:200])
        print('message while building',str(api('POST',f'/api/shopcoach/threads/{t}/messages',{'content':'Also replace the wipers.'}))[:220]); break
    time.sleep(.6)
while time.time()-T<90 and busy(th(w)[1]): time.sleep(1.5)
p=max(th(w)[1]['plans'],key=lambda p:p['created_at']); print([(l['name'],l['estimate'],l.get('tech_time_hours')) for l in p['proposal']['lines']])
