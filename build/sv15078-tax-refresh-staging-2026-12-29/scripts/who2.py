exec(open('/tmp/t78/flags.py').read())
L=[]
for q in ('search=ZZAUTOTEST SV-15078 A'.replace(' ','%20'),):
    for pg in (1,2):
        c,r=s.api('GET',f'/api/work-orders?{q}&pagination[rowsPerPage]=100&pagination[page]={pg}',q=True); d=r['data']; X=d.get('collection') or d.get('work_orders') or []; L+=X
m=[x for x in L if 'SV-15078' in json.dumps(x)]; print(len(L),len(m)); 
if L and not m: print(json.dumps(L[0])[:500])
ids=list(dict.fromkeys(x.get('id') or x.get('work_order_id') for x in m))
with TP(6) as x: V=list(x.map(s.view,ids))
hit=[(v['display_number'],v['status_value'],i) for v,i in zip(V,ids) if (v.get('ship_to') or {}).get('name')=='ZZ78 Yard Z']; print([h[:2] for h in hit],'of',len(ids)); op=[h for h in hit if h[1] not in('invoiced','paid')]
for h in op: ship(h[2],None)
if op: chk('open work orders let go of 03',set())
