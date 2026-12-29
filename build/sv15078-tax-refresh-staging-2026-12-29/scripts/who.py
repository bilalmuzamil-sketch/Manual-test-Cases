exec(open('/tmp/t78/flags.py').read())
seen=[]
for p in ('/api/work-orders?company_id='+A+'&pagination[rowsPerPage]=200','/api/customers/'+A+'/work-orders?pagination[rowsPerPage]=200'):
    c,r=s.api('GET',p,q=True)
    if c==200:
        d=r['data']; L=d.get('collection') or d.get('work_orders') or []; print(p[:40],len(L)); seen+=[x['id'] for x in L if 'SV-15078' in json.dumps(x)]
hit=[]
for i in dict.fromkeys(seen):
    v=s.view(i); 
    if (v.get('ship_to') or {}).get('name')=='ZZ78 Yard Z': hit.append((v['display_number'],v['status_value'],i))
print('ship to Yard Z:',[h[:2] for h in hit]); op=[h for h in hit if h[1] not in('invoiced','paid')]
if op:
    for h in op: ship(h[2],None)
    chk('open work orders let go of 03',set())
