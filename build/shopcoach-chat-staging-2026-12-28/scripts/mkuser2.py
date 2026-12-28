import sys; sys.argv=['x','staging']; exec(open('/tmp/sv14735/seed.py').read().split("N={'low'")[0]); import json,secrets,os
O='d55bc308-e61a-438d-b5f1-c7a73c89d49f'; N='ZZAUTOTEST Lines without ShopCoach'; R=[]
for q in ('?limit=1000','?pagination[page]=1&pagination[rowsPerPage]=1000','?page=2','?page=3','?search=ZZAUTOTEST%20Lines'):
    r=api('GET',f'/api/organizations/{O}/roles'+q)[1]['data']; r=r.get('collection',r) if isinstance(r,dict) else r; m=[x['id'] for x in r if x['name']==N]; print(q,len(r),m)
    if m: R=m; break
d=api('GET','/api/departments?limit=5')[1]; d=d.get('data',d); d=d.get('collection',d) if isinstance(d,dict) else d; dep=d[0]['id']; print('dep',dep,d[0].get('name'))
if R:
    q=api('GET','/api/roles/'+R[0])[1]['data']; c=[x['code'] for x in q['fe_permissions']]; print('role',R[0],len(c),'builder' ,'shopCoachLineBuilder' in c,'lines','workOrderLinesCreateAndEdit' in c,q['cross_toggles'])
    e='<qa-lead alias>'; s,b=api('POST','/api/iam/create',{'email':e,'first_name':'ZZAUTOTEST Coach','last_name':'NoBuilder','role_id':R[0],'departments':[dep],'workplace_id':w['id'],'work_place_id':w['id']}); print('user',s,str(b)[:200]); s,b=api('POST','/api/forgot-password',{'email':e}); print('mail',s,str(b)[:120])
    json.dump({'role':R[0],'email':e,'dep':dep},open('me.json','w'))
