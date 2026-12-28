import sys; sys.argv=['x','staging']; exec(open('/tmp/sv14735/seed.py').read().split("N={'low'")[0]); import json
import glob
org='d55bc308-e61a-438d-b5f1-c7a73c89d49f'
import re,subprocess
st=open('/tmp/sv14735/seed.py').read()
r=api('GET',f'/api/organizations/{org}/roles')[1]; r=r.get('data',r); r=r.get('roles',r) if isinstance(r,dict) else r
for x in r:
    q=api('GET','/api/roles/'+x['id'])[1]; q=q.get('data',q); t=json.dumps(q); print(x['id'],x.get('name') or x.get('label'),'| coach:',[k for k in set(__import__('re').findall(r'"([A-Za-z_]*(?:[Cc]oach)[A-Za-z_]*)": ?(true|false)?',t))],'| seeFin',('seeFinancialData' in t), t.count('true'))
json.dump(q,open('/tmp/coach/role-sample.json','w'))
f=api('GET','/api/feature-flags')[1]; print(str(f)[:300])
s=api('GET','/api/staff?limit=300')[1]; s=s.get('data',s); s=s.get('staff') or s.get('items') or s.get('collection') or s if isinstance(s,dict) else s
for x in s[:80] if isinstance(s,list) else []: print(x.get('id'),x.get('first_name'),x.get('last_name'),x.get('role_label'),x.get('status') or x.get('is_active'))
