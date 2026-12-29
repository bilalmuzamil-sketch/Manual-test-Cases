import sys; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:")); import uuid
w=W['dm_n4']['id']; p=th(w)[1]['plans'][-1]; T=time.time(); c,r=api('POST',f"/api/shopcoach/plans/{p['id']}/commit",{'revision':p['revision'],'addAttemptId':str(uuid.uuid4())}); print('add',c,f'{time.time()-T:.1f}s',str(r)[:120]); time.sleep(1)
L=api('GET',f'/api/work-orders/lines/{w}?limit=100')[1]['data']['collection']; P=[l for l in p['proposal']['lines'] if l['selected']]; print('plan',len(P),'saved',len(L),'hours plan',sum(l['estimate'] for l in P),'saved',sum(l['time_estimate'] for l in L)/60)
for a,b in zip(P,L):
    pa=sorted((q['part_name'],float(q['quantity'])) for q in a['parts'] if q.get('selected',True)); pb=sorted((q['description'],float(q['quantity'])) for q in b['part_requests'])
    if a['name']!=b['line_name'] or pa!=pb or abs(a['estimate']*60-b['time_estimate'])>.1: print('DIFF',a['name'],b['line_name'],[x for x in pa if x not in pb],[x for x in pb if x not in pa])
