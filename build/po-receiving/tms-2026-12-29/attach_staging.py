#!/usr/bin/env python3
"""Put the staging "before" pictures and file rows of 29 Dec 2026 in their tests (after write_ninth.py). Dry run without --apply."""
import sys,json,os,re,csv,html
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../testing-tools')
from tms_client import TMS,case_payload
t=TMS(log_path=H+'/ops-attach.jsonl'); S=H+'/../staging-seed-2026-12-29/'; e=html.escape; APPLY='--apply' in sys.argv
HEAD=lambda u,extra='':'<p><strong>Before files</strong> (taken on staging on 12/29/2026, before the PO and Receiving release reached staging; staging version v26.52.4-487fd3d; location Staging Heavy Duty - 9919; app time zone setting and browser time zone America/Edmonton (Mountain Time); signed in as %s):</p>'%u+extra
def pic(folder,n,cap):
    if not APPLY: return '<p>[%s] %s</p>'%(n,cap)
    with open(S+folder+'/'+n,'rb') as fh: q=t.s.post(t.base+'/projects/1/case-images',files={'file':(n,fh,'image/png')},timeout=180)
    assert q.status_code<300,(n,q.status_code); d=q.json(); i=d.get('data',d)['id']; t.log('upload_image',i,q.status_code,n)
    return '<p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>'%(e(cap),i,e(n))
rows=list(csv.reader(open(S+'PR-INV-049-3/vendor_bill-12-21-2026-to-12-21-2026.csv'))); col=rows[0]; two=[r for r in rows if r[0].startswith('PR-INV-49c-88412')]; assert len(two)==2 and len(col)==12
cols='<p>Columns of the "Vendor Bill" file, from left to right:</p><ol>'+''.join('<li>%s</li>'%e(c) for c in col)+'</ol>'
rw=''.join('<p>Row of %s:</p><ul>%s</ul>'%(e(r[0]),''.join('<li>%s: %s</li>'%(e(c),e(v)) for c,v in zip(col,r))) for r in two)
def g(i): x=t.case(i); return x.get('data',x)
def cut(p): return p.split('<p><strong>Before files</strong>')[0]
ids=json.load(open(H+'/../TMS-ID-MAP.json')); W={}
a=g(10006621); W[10006621]=dict(preconditions=cut(a['preconditions'])+HEAD('an admin user','<p>Order times on that screen: S2-48296 on 12/29/2026 at 04:01 AM, S2-48297 on 12/29/2026 at 04:06 AM.</p>')+pic('PR-S1-53','01-S2-48296-early-ordered.png','Work order S2-48296: "PR-S1-53 Early Part" is ordered')+pic('PR-S1-53','04-S2-48296-audit-log.png','Audit Log of work order S2-48296 with the order time')+pic('PR-S1-53','02-S2-48297-late-ordered.png','Work order S2-48297: "PR-S1-53 Late Part" is ordered')+pic('PR-S1-53','05-S2-48297-audit-log.png','Audit Log of work order S2-48297 with the order time')+pic('PR-S1-53','03-purchase-orders.png','Purchase Orders searched for PR-S1-53'))
q=ids['PR-N9-8-02']; a=g(q); W[q]=dict(preconditions=cut(a['preconditions'])+HEAD('an admin user')+pic('PR-S1-133','01-S2-76998-quoted-not-ordered.png','Work order S2-76998: "PR-S1-133-BELT" is quoted and not ordered')+pic('PR-S1-133','02-S2-76998-audit-log.png','Audit Log of work order S2-76998: the part was quoted by PR-S1-133 Quoter'))
OLD='<li>Have the &#34;Vendor Bill&#34; export file for 12/21/2026 to 12/21/2026 attached to this test, made on staging before the deployment.</li>'
dlg=lambda:pic('PR-INV-049-3','01-vendor-bill-export-dialog.png','The export window used for the "before" file')
a=g(10007601); assert OLD in a['preconditions']; vi=re.search(r'<p>Vendor Invoices searched for PR-INV-49c-88412 \(both rows\)</p><p><img [^>]+></p>',a['preconditions']).group(0)
W[10007601]=dict(preconditions=cut(a['preconditions']).replace(OLD,'<li>Have the two &#34;before&#34; rows of the &#34;Vendor Bill&#34; export file for 12/21/2026 to 12/21/2026, made on staging before the deployment. They are written out below.</li>')+vi.replace('Vendor Invoices searched','Before picture, taken on staging on 12/21/2026: Vendor Invoices searched')+HEAD('PR-INV-49c Tester (role PR-INV-49c Role)')+rw+dlg(),
 expected=a['expected'].replace('Both rows read the same as in the attached file from before the deployment.','Both rows read the same as the two &#34;before&#34; rows in the preconditions.'))
b=g(10007618); assert OLD in b['preconditions']
W[10007618]=dict(preconditions=cut(b['preconditions']).replace(OLD,'<li>Have the column list of the &#34;Vendor Bill&#34; export file for 12/21/2026 to 12/21/2026, made on staging before the deployment. It is written out below.</li>')+HEAD('PR-INV-49c Tester (role PR-INV-49c Role)')+cols+dlg(),
 expected=b['expected'].replace('It has the same columns in the same order as the attached file from before the deployment.','It has the same 12 columns in the same order as the &#34;before&#34; column list in the preconditions.'))
assert 'two &#34;before&#34; rows' in W[10007601]['expected'] and '12 columns' in W[10007618]['expected']
P=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s or ''))).strip()
if not APPLY:
    for i,w in W.items(): print('##',i,{k:P(v) for k,v in w.items()})
    sys.exit('dry run')
json.dump({i:g(i) for i in W},open(H+'/before-attach.json','w'),ensure_ascii=False,indent=1)
for i,w in W.items():
    x=g(i); b={k:x[k] for k in ('title','preconditions','steps','expected','refs')}; b.update(w)
    c,_=t.update_case(i,case_payload(template=x['template'],priority=x['priority'],type=x['type'],test_layer=x['test_layer'],**b)); y=g(i); bad=[f for f in b if P(y[f])!=P(b[f])]; n=len(re.findall('<img',y['preconditions'])); t.log('verify',i,c,'OK' if not bad else str(bad)); print(i,c,bad,'pictures',n,'v',y['version_no'])
items={i['case_id']:i for i in t.get_all('/runs/99/items')}; k=[i for i in W if i in items and not items[i].get('latest_result')]; print('run versions',t.call('POST','/runs/99/items/update-version',{'case_ids':k})[0],k)
