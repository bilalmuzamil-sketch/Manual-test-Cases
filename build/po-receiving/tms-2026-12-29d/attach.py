#!/usr/bin/env python3
"""PO and Receiving: the picture of control invoice PR-INV-36-C goes on test 10007583 (scheduled receipt of 29 Dec 2026). Only a caption and a picture are added at the end of the preconditions. Rules 142, 151, 161. usage: attach.py [--apply]"""
import sys,json,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../testing-tools')
from tms_client import TMS,case_payload
C=10007583; t=TMS(log_path=H+'/ops-write.jsonl'); PIC=H+'/../staging-seed-2026-12-29/PR-INV-036/01-vendor-invoices-PR-INV-36-C.png'; F=('title','preconditions','steps','expected','refs')
g=lambda:(lambda x:x.get('data',x))(t.case(C)); ph=lambda:{i['case_id']:{k:i[k] for k in('id','current_status','latest_result','assigned_to','case_version_id')} for i in t.get_all('/runs/99/items')}
c=g(); assert c['version_no']==6 and c['updated_by']==4 and not c['deleted_at'],'changed since it was read'; b=ph(); assert not b[C]['latest_result']; json.dump(dict(case=c,run=b),open(H+'/before.json','w'),ensure_ascii=False)
CAP='<p><strong>Control invoice PR-INV-36-C</strong> (PO I2-1731), received on staging on Dec 29, 2026 at 12:12 PM location time, before the PO and Receiving release reached staging (staging version v26.52.5-15cfb97). In this picture &#34;Today&#34; is Dec 29, 2026: Date Received Dec 29, 2026, Invoice Date Dec 29, 2026, Due Date Jan 5, 2027.</p>'
if '--apply' not in sys.argv: sys.exit('dry run ok, %d entries'%len(b))
with open(PIC,'rb') as fh: q=t.s.post(t.base+'/projects/1/case-images',files={'file':('07-vendor-invoice-PR-INV-36-C.png',fh,'image/png')},timeout=60)
assert q.status_code<300,(q.status_code,q.text[:200]); x=q.json(); x=x.get('data',x); import re; a=x.get('id') or int(re.search(r'attachments/(\d+)',json.dumps(x))[1])
n={f:c[f] for f in F}; n['preconditions']+=CAP+f'<p><img src="/api/v1/attachments/{a}" alt="07-vendor-invoice-PR-INV-36-C.png" /></p>'
code,x=t.update_case(C,case_payload(template=c['template'],priority=c['priority'],type=c['type'],test_layer=c['test_layer'],**n)); r=g(); print(code,'version',r['version_no'],'other fields same',all(r[f]==c[f] for f in F if f!='preconditions'),'start same',r['preconditions'].startswith(c['preconditions']),r['preconditions'][len(c['preconditions']):])
print('run',t.call('POST','/runs/99/items/update-version',{'case_ids':[C]})[0]); d=ph(); print('entries',len(b),len(d),'changed',[k for k in set(b)|set(d) if b.get(k)!=d.get(k)]); json.dump(dict(case=r,run=d),open(H+'/after.json','w'),ensure_ascii=False)
print('automation etc',[(k,c[k],r[k]) for k in c if c[k]!=r[k] and k not in('preconditions','version_no','updated_at')])
