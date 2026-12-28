#!/usr/bin/env python3
"""PO and Receiving: put the staging records made on 28 Dec 2026 and their "before" pictures into six tests of the fifth list (QA lead's yes of 28 Dec 2026).
Only record wording in Preconditions (and one count in Expected of PR-INV-074) and the Before files block change. Rule 138 gate, 142 photograph (seed-results-before.json), 161 re-read.
TMS_API_KEY=dummy python3 write_seed.py [--apply]"""
import sys,os,json,re,html,subprocess
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); sys.path.insert(0,P+'/../testing-tools')
from tms_client import TMS,case_payload
APPLY='--apply' in sys.argv; e=lambda s:html.escape(s,quote=False); B=json.load(open(H+'/seed-results-before.json')); SD=P+'/staging-seed-2026-12-28'
IDS=json.load(open(P+'/TMS-ID-MAP.json')); ST=H+'/seed-state.json'; st=json.load(open(ST)) if os.path.exists(ST) else {'pics':{},'done':[]}; save=lambda:json.dump(st,open(ST,'w'),indent=1)
HEAD='<p><strong>Before files</strong> (taken on staging on 12/28/2026, before the PO and Receiving release reached staging; staging version v26.52.3-11911a6; location Staging Heavy Duty - 9919; app time zone setting and browser time zone America/Edmonton (Mountain Time); signed in as %s):</p><p>Records made for this test on staging: %s</p>'
# key: tms id, signed in as, records, {part of an old bullet: new bullet}, [(picture, caption)], keep old block?
C={
'PR-S9-62':(10008113,'Admin Shopview','Vendor invoices 96202 on the POs S2-62698 (Customer F), S2-62699 (Customer G) and S2-62701 (Customer H).',{
 'On staging, before the feature was deployed there':'On staging, before the feature was deployed there, have three vendor invoices numbered 96202 from "PR-S9-62b Vendor", one for each of three work orders\' POs: S2-62698 of "PR-S9-62b Customer F" (part "PR-S9-62b Pad"), S2-62699 of "PR-S9-62b Customer G" (part "PR-S9-62b Belt") and S2-62701 of "PR-S9-62b Customer H" (part "PR-S9-62b Cap"). Each was first saved in a receipt of its own, in that order: F first, G second, H last. They were made on 12/28/2026.'},
 [('PR-S9-62/01-vendor-invoices-96202.png','Vendor Invoices searched for 96202: the three vendor invoices of PR-S9-62b Vendor')]),
'PR-S13-134':(10007307,'Admin Shopview','Vendor invoices PR-S13-134-PRE on the POs S2-62702 (Customer A) and S2-62703 (Customer B).',{
 'On staging, before the feature was deployed there':'On staging, before the feature was deployed there, have two vendor invoices numbered "PR-S13-134-PRE" from "PR-S13-134 Vendor", both unpaid, one for each of two work orders\' POs: S2-62702 of "PR-S13-134 Customer A" and S2-62703 of "PR-S13-134 Customer B". The one for Customer A was first saved before the one for Customer B, in a receipt of its own. They were made on 12/28/2026.',
 'Use the staging environment, at one location':'Use the staging environment, at Staging Heavy Duty - 9919. Do the steps after the feature is deployed to staging.'},
 [('PR-S13-134/01-vendor-invoices-pre.png','Vendor Invoices searched for PR-S13-134-PRE: the two vendor invoices of PR-S13-134 Vendor')]),
'PR-F5-3-30':(10008279,'PR-F5-3-30 Tester (role PR-F5-3-30 Role)','Work order S2-62704, inventory part PR-F5-3-30-332.34, vendor invoice PR-F5-3-30-INV.',{
 'Sign in on staging as a user':'Sign in on staging as "PR-F5-3-30 Tester", whose role has \'Vendor and order management → View\', \'Part Library and Inventory → View\' and \'See Financial Data\'.',
 'have an inventory part "PR-F5-3-30-332.34"':'Before the feature is deployed to staging, have an inventory part "PR-F5-3-30-332.34" (description "PR-F5-3-30 Seal A") and work order S2-62704 for customer "PR-F5-3-30 Customer" with a part typed as "PR-F5-3-30-33234" (description "PR-F5-3-30 Seal B", quantity 1, cost $5.00, vendor "PR-F5-3-30 Napa"), ordered and received on vendor invoice "PR-F5-3-30-INV". They were made on 12/28/2026.'},
 [('PR-F5-3-30/01-part-library-receipt-listed.png','Part Library page of PR-F5-3-30-332.34 with the location\'s row expanded: receipt PR-F5-3-30-INV is listed'),('PR-F5-3-30/02-vendor-invoice-list.png','Vendor Invoices searched for PR-F5-3-30-INV')]),
'PR-F5-3-31':(10008280,'PR-F5-3-31 Tester (role PR-F5-3-31 Role)','Inventory part PR-F5-3-31-332.34, inventory PO I2-1729, vendor invoice PR-F5-3-31-INV.',{
 'Sign in on staging as a user':'Sign in on staging as "PR-F5-3-31 Tester", whose role has \'Vendor and order management → View\', \'Part Library and Inventory → View\' and \'See Financial Data\'.',
 'with quantity on hand 3':'Before the feature is deployed to staging, have an inventory part "PR-F5-3-31-332.34" (description "PR-F5-3-31 Seal") with quantity on hand 3, then receive 2 more on inventory PO I2-1729 for "PR-F5-3-31 Napa", whose line was typed as "PR-F5-3-31-33234", so its quantity on hand reads 5. They were made on 12/28/2026.'},
 [('PR-F5-3-31/01-inventory-quantity-5.png','Inventory searched for PR-F5-3-31: PR-F5-3-31-332.34 with quantity on hand 5')]),
'PR-F5-5-33':(10008356,'Admin Shopview','Work order S2-62710, vendor invoice PR-F5-5-33-INV2.',{
 'Work at one location':'Work at Staging Heavy Duty - 9919.',
 'On staging, before the feature was deployed there':'On staging, before the feature was deployed there, have work order S2-62710 for "PR-F5-5-33 Customer" with one part, "PR-F5-5-33 Seal" (quantity 1, price $40.00), no labor, no shop supplies and no tax, received with its cost left at $0.00, and invoiced for $40.00 on 12/28/2026. "PR-F5-5-33 Customer" also has work order S2-62696: do not use it.'},
 [('PR-F5-5-33/01-invoiced-work-order.png','Work order S2-62710: invoiced, total $40')]),
'PR-INV-074':(10007637,'PR-INV-74 Tester (role PR-INV-74 Role)','Purchase orders I2-1730 (made on 12/28/2026), I2-1705, I2-1704 and I2-1703 (made on 12/21/2026).',{
 'Have three inventory POs':'Have four inventory POs on staging that the search "PR-INV-74 Vendor" finds: I2-1730 (made on 12/28/2026), I2-1705, I2-1704 and I2-1703 (made on 12/21/2026). All were made before the deployment and none has been received.'},
 [('PR-INV-074/01-po-list-2026-12-28.png','Purchase Orders searched for PR-INV-74 Vendor: the four POs, newest first')]),
}
EXP={'PR-INV-074':[('The three POs are listed.','The four POs are listed.')]}
def plain(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*src="([^"]*)"[^>]*>',r'[img \1]',h or '')))).strip()
t=TMS(log_path=H+'/ops-seed.jsonl'); rd=lambda i:(lambda g:g.get('data',g))(t.case(i)); live={v[0]:rd(v[0]) for v in C.values()}; stop=[]; new={}
def build(k):
    i,who,recs,sub,pics=C[k]; g=live[i]; m=re.match(r'(?s)\s*<ul>(.*?)</ul>',g['preconditions']); li=[html.unescape(x) for x in re.findall(r'(?s)<li>(.*?)</li>',m.group(1))]
    for old,nw in sub.items():
        h=[n for n,x in enumerate(li) if old in x]
        if len(h)!=1: stop.append((k,old,len(h))); continue
        li[h[0]]=nw
    tail=g['preconditions'][m.end():]; tail=re.sub(r'(?s)<p><strong>Before files</strong>.*$','',tail)
    x=g['expected']
    for a,b in EXP.get(k,[]):
        if x.count(a)!=1: stop.append((k,a))
        x=x.replace(a,b)
    img=lambda f:'%s-before-12-28-%s'%(k,os.path.basename(f))
    return '<ul>'+''.join('<li>%s</li>'%e(z) for z in li)+'</ul>'+tail+HEAD%(e(who),e(recs))+''.join('<p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>'%(e(c),st['pics'].get(f,'PIC'),img(f)) for f,c in pics),x
for k,(i,*_r) in C.items():
    g=live[i]; b=B['case_state'][str(i)]
    if i in st['done']: continue
    if IDS[k]!=i or g['updated_by']!=4 or g['version_no']!=b['version_no'] or g['deleted_at'] or g['automation_status']==3: stop.append((k,'changed since the photograph'))
    if any(x['results'] or x['status']!=3 for x in B['items'].values() if x['case']==i): stop.append((k,'has a result'))
    for f,_ in _r[3]:
        if not os.path.exists(SD+'/'+f): stop.append((k,f))
    new[k]=build(k)
G=H+'/seed-gate/authoring'; os.makedirs(G,exist_ok=True)
json.dump({k:{'fields':{'title':live[C[k][0]]['title'],'custom_preconds':v[0],'custom_steps':live[C[k][0]]['steps'],'custom_expected':v[1],'refs':live[C[k][0]]['refs']}} for k,v in new.items()},open(G+'/proposals.json','w'),ensure_ascii=False,indent=1)
r=subprocess.run([sys.executable,P+'/../testing-tools/tester_readiness_check.py',H+'/seed-gate','--sample','0'],capture_output=True,text=True); print(r.stdout[-1200:],r.stderr[-400:],'readiness exit',r.returncode,'| stop',stop)
for k,v in new.items(): print('\n##',k,plain(v[0])[:1900])
if stop or r.returncode: sys.exit('STOP')
if not APPLY: sys.exit('dry run: nothing written')
json.dump({str(k):v for k,v in live.items()},open(H+'/seed-before-copy.json','w'),ensure_ascii=False,indent=1) if not st['done'] else None
for k in new:
    for f,_ in C[k][4]:
        if f in st['pics']: continue
        with open(SD+'/'+f,'rb') as fh: q=t.s.post(t.base+'/projects/1/case-images',files={'file':('%s-before-%s'%(k,os.path.basename(f)),fh,'image/png')},timeout=180)
        assert q.status_code<300,(f,q.status_code); d=q.json(); st['pics'][f]=d.get('data',d)['id']; t.log('upload_image',st['pics'][f],q.status_code,f); save()
for k in new:
    i=C[k][0]; g=rd(i); assert g['version_no']==live[i]['version_no'],k; a,x=build(k); b={'title':g['title'],'preconditions':a,'steps':g['steps'],'expected':x,'refs':g['refs']}
    code,_=t.update_case(i,case_payload(template=g['template'],priority=g['priority'],type=g['type'],test_layer=g['test_layer'],**b)); y=rd(i); bad=[f for f in b if plain(y[f])!=plain(b[f])]+[f for f in ('section_id','priority','type','automation_status') if y[f]!=g[f]]
    t.log('verify',i,code,'OK' if not bad and code<300 else str(bad)); print(k,i,code,'v',y['version_no'],bad or 'OK'); assert not bad and code<300; st['done'].append(i); save()
it={x['case_id'] for x in t.get_all('/runs/99/items')}; ids=[v[0] for v in C.values() if v[0] in it]; print('in run 99',ids,t.call('POST','/runs/99/items/update-version',{'case_ids':ids})[0])
