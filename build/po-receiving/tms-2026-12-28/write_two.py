#!/usr/bin/env python3
"""PO and Receiving, QA lead's yes of 28 Dec 2026 ("Yes, do all three for PO and Receiving"): 10007646 rewritten on work order S2-62724; 10007617 moved to
"Developer or automated checks" with HOLD and out of run 99.  TMS_API_KEY=dummy python3 write_two.py [--apply]"""
import sys,os,json,re,html,subprocess
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); sys.path.insert(0,P+'/../testing-tools')
from tms_client import TMS,case_payload
APPLY='--apply' in sys.argv; e=lambda s:html.escape(s,quote=False); B=json.load(open(H+'/two-results-before.json')); SD=P+'/staging-seed-2026-12-28/PR-INV-083/'; A,N=10007646,10007617; DEV=10000257
t=TMS(log_path=H+'/ops-two.jsonl'); rd=lambda i:(lambda g:g.get('data',g))(t.case(i)); L={i:rd(i) for i in (A,N)}; stop=[]
def plain(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*src="([^"]*)"[^>]*>',r'[img \1]',h or '')))).strip()
for i,g in L.items():
    if g['updated_by']!=4 or g['version_no']!=B['case_state'][str(i)]['version_no'] or g['deleted_at'] or g['automation_status']==3: stop.append((i,'changed since the photograph'))
    if any(x['results'] or x['status']!=3 for x in B['items'].values() if x['case']==i): stop.append((i,'has a result'))
lis=lambda g:[html.unescape(x) for x in re.findall(r'(?s)<li>(.*?)</li>',re.match(r'(?s)\s*<ul>(.*?)</ul>',g['preconditions']).group(1))]
def sub(li,d):
    out=list(li)
    for k,v in d.items():
        h=[n for n,x in enumerate(out) if x and k in x]
        if len(h)!=1: stop.append((k,len(h))); continue
        out[h[0]]=v
    return [x for x in out if x]
UL=lambda l:'<ul>'+''.join('<li>%s</li>'%e(x) for x in l)+'</ul>'
pa=UL(sub(lis(L[A]),{'Make sure this staging location is connected':None,
 'Use the staging site for both sides':'Use the staging site for both sides, at the same location (Staging Heavy Duty - 9919) and signed in as the same user ("PR-INV-83 Tester") as when the "before" screenshots were taken, with the same app time-zone setting and the same browser and computer time zone.',
 'Have an inventory PO on staging':'Have work order S2-62724 for "PR-INV-83 Customer" on staging, made on 12/28/2026, before the deployment. Its PO holds "PR-INV-83 Filter" (part number PRINV83-FLT, quantity 1, cost $8.00), has no vendor and has not been received.'})+
 ['Have vendor invoice "PR-F5-3-31-INV" from "PR-F5-3-31 Napa" on staging, dated 12/28/2026 (America/Edmonton, Mountain Time), as the control record: the exported file must list it.'])
S=[('Click "Parts" in the top menu.',['The Parts page opens.']),('Click "Purchase Orders" in the Parts left navigation.',['The Purchase Orders list opens.']),
 ('Type "S2-62724" in the list\'s search.',['The PO of S2-62724 is listed and no vendor is named on its row, as in the "before" picture.']),('Click "Reports" in the top menu.',['The Reports page opens.']),
 ('Click "Export Reports" in the Reports left navigation.',['"Export Report" opens.']),('Choose "Vendor Bill" in "Report Name".',['"Report Name" shows "Vendor Bill".']),('Choose "Custom" in "Date Range".',['"Start" and "End" show.']),
 ('Choose 12/28/2026 in "Start".',['"Start" shows 12/28/2026.']),('Choose today\'s date in "End".',['"End" shows today\'s date.']),('Click "Export".',['A file downloads.']),
 ('Open the downloaded file.',['It has a row for vendor invoice "PR-F5-3-31-INV".','It has no row for S2-62724 and none for "PRINV83-FLT".'])]
steps='<ol>'+''.join('<li>%s</li>'%e(s) for s,_ in S)+'</ol>'
exp=''.join('<p><strong>Step %d:</strong></p><ul>%s</ul>'%(n,''.join('<li>%s</li>'%e(x) for x in r)) for n,(_,r) in enumerate(S,1))+'<p></p><p>AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026</p>'
ST=H+'/two-state.json'; st=json.load(open(ST)) if os.path.exists(ST) else {}; PICS=[('01-po-no-vendor.png','Purchase Orders searched for S2-62724: the PO has no vendor ("Vendor missing on 1 part")'),('02-vendor-bill-export-dialog.png','The "Export Report" window with "Vendor Bill"')]
before=lambda:'<p><strong>Before files</strong> (taken on staging on 12/28/2026, before the PO and Receiving release reached staging; staging version v26.52.3-11911a6; location Staging Heavy Duty - 9919; app time zone setting and browser time zone America/Edmonton (Mountain Time); signed in as PR-INV-83 Tester (role PR-INV-83 Role)):</p><p>Records made for this test on staging: Work order S2-62724 and its PO.</p><p>The Vendor Bill file exported on 12/28/2026 for that day had 17 rows. PR-F5-3-31-INV was one of them and there was none for S2-62724.</p>'+''.join('<p>%s</p><p><img src="/api/v1/attachments/%s" alt="PR-INV-083-before-12-28-%s" /></p>'%(e(c),st.get(f,'PIC'),f) for f,c in PICS)
hold='AUTOMATION: HOLD - a vendor invoice with no receiver cannot be made in the app, so a developer or an automated test has to make it'
g=L[N]; old=re.match(r'(?s)\s*<ul>.*?</ul>',g['preconditions']); pn=UL(sub(lis(g),{'with no receiver recorded':'Use the staging site. Have a vendor invoice with no receiver recorded, "PR-INV-62-1" from "PR-INV-62 Vendor". The app always records who received the parts, so a developer or an automated test has to make this record.'}))+g['preconditions'][old.end():]
xn,k=re.subn(r'AUTOMATION: [^<]*',e(hold),g['expected']); assert k==1
body={A:lambda:dict(title=L[A]['title'],preconditions=pa+before(),steps=steps,expected=exp,refs=L[A]['refs']),N:lambda:dict(title=g['title'],preconditions=pn,steps=g['steps'],expected=xn,refs=g['refs'])}
G=H+'/two-gate/authoring'; os.makedirs(G,exist_ok=True); json.dump({str(i):{'fields':{'title':b()['title'],'custom_preconds':b()['preconditions'],'custom_steps':b()['steps'],'custom_expected':b()['expected'],'refs':b()['refs']}} for i,b in body.items()},open(G+'/proposals.json','w'),ensure_ascii=False,indent=1)
r=subprocess.run([sys.executable,P+'/../testing-tools/tester_readiness_check.py',H+'/two-gate','--sample','0'],capture_output=True,text=True); print(r.stdout[-900:],r.stderr[-300:],'readiness exit',r.returncode,'| stop',stop)
for i,b in body.items(): print('\n##',i,plain(b()['preconditions']),'\nE',plain(b()['expected'])[-420:])
if stop or r.returncode: sys.exit('STOP')
if not APPLY: sys.exit('dry run: nothing written')
json.dump({str(k):v for k,v in L.items()},open(H+'/two-before-copy.json','w'),ensure_ascii=False,indent=1)
for f,_ in PICS:
    if f not in st:
        with open(SD+f,'rb') as fh: q=t.s.post(t.base+'/projects/1/case-images',files={'file':('PR-INV-083-before-'+f,fh,'image/png')},timeout=180)
        assert q.status_code<300,q.status_code; d=q.json(); st[f]=d.get('data',d)['id']; t.log('upload_image',st[f],q.status_code,f); json.dump(st,open(ST,'w'))
for i,b in body.items():
    z=L[i]; b=b(); code,_=t.update_case(i,case_payload(template=z['template'],priority=z['priority'],type=z['type'],test_layer=z['test_layer'],**b)); y=rd(i); bad=[f for f in b if plain(y[f])!=plain(b[f])]; t.log('verify',i,code,'OK' if not bad else str(bad)); print(i,code,'v',y['version_no'],bad or 'OK'); assert code<300 and not bad
print('move',t.move_case(N,DEV)); print('section',rd(N)['section_id'])
print('version',t.call('POST','/runs/99/items/update-version',{'case_ids':[A]})[0],'out of run',t.call('DELETE','/runs/99/items',{'case_ids':[N]}))
it={x['case_id']:x for x in t.get_all('/runs/99/items')}; print('run 99:',len(it),'| latest',it[A].get('is_latest_version'),'| N/A test in run',N in it)
