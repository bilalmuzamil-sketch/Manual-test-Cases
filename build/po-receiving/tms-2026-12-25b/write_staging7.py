#!/usr/bin/env python3
"""PO and Receiving: record numbers and 25 Dec "before" pictures into 7 "To be Run On Staging" tests. QA lead, 25 Dec 2026, "Yes" to
"update the seven PO and Receiving staging tests with their record numbers and pictures". Only Preconditions change.
Refuses a test edited by someone else, at another version, automated or holding a result (Rule 142).   TMS_API_KEY=dummy python3 write_staging7.py [--apply]"""
import sys,os,json,re,html
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); SD=P+'/staging-seed-2026-12-25/'; sys.path.insert(0,P+'/../testing-tools')
from tms_client import TMS,case_payload
APPLY='--apply' in sys.argv; S=json.load(open(SD+'CHANGE-LIST.json')); M=json.load(open(SD+'SEED-MANIFEST.json')); B=json.load(open(H+'/results-before.json'))
ST=H+'/state.json'; st=json.load(open(ST)) if os.path.exists(ST) else {'pics':{},'done':[]}; e=lambda s:html.escape(s,quote=False)
plain=lambda h:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*src="([^"]*)"[^>]*>',r'[img \1]',h or '')))).strip()
F=('title','preconditions','steps','expected','refs'); t=TMS(log_path=H+'/ops-staging7.jsonl'); live={}; plan={}
for c in S:
    i=int(c['case'][1:]); g=t.case(i); g=live[i]=g.get('data',g)
    if i in st['done']: continue
    assert g['updated_by']==4 and g['version_no']==c['version_no']==B['case_state'][str(i)]['version_no'] and not g['deleted_at'] and g['automation_status']!=3 and g['title']==c['title'],(i,'changed')
    assert not any(x['results'] or x['status']!=3 for x in B['items'].values() if x['case']==i),(i,'has a result')
    p=g['preconditions']
    for r in c['replace']:
        for f in (lambda s:s,lambda s:html.escape(s),lambda s:html.escape(s).replace('&quot;','&#34;'),lambda s:html.escape(s).replace('&quot;','&#34;').replace('&#x27;','&#039;')):
            if p.count(f(r['old']))==1: p=p.replace(f(r['old']),html.escape(r['new'],quote=False)); break
        else: raise SystemExit((i,'text not found once',r['old']))
    mp={x['file']:x for x in M['pictures'][c['key']]}; u={mp[x['file']]['user'] for x in c['pictures']}; v={mp[x['file']]['version'] for x in c['pictures']}; assert len(u)==len(v)==1,(i,u,v)
    head='taken on staging on 12/25/2026, before the PO and Receiving release reached staging; staging version %s; location Staging Heavy Duty - 9919; app time zone setting and browser time zone America/Edmonton (Mountain Time); signed in as %s'%(v.pop(),u.pop())
    imgs='@@IMGS@@'
    if i==10007420:
        old='<p>Part sale P2-3107 with the unordered PR-S15-S06 Filter (Require Ordering Parts off)</p><p><img src="/api/v1/attachments/12931" alt="02-part-sale.png" /></p>'
        assert p.count(old)==1,(i,'old picture'); p=p.replace(old,'<p>The next picture was %s:</p>'%head+imgs)
    else:
        assert 'Before files' not in p; p+='<p><strong>Before files</strong> (%s):</p>'%head+imgs
    plan[i]=(c,p); print('\n##',i,c['key'],'\n',plain(p)[-1150:] if i!=10008002 else plain(p)[:900]+' … '+plain(p)[-500:])
print('\nchecks pass for',len(plan))
if not APPLY: sys.exit('dry run')
save=lambda:json.dump(st,open(ST,'w'),indent=1)
json.dump({str(k):v for k,v in live.items()},open(H+'/before-copy.json','w'),ensure_ascii=False,indent=1) if not os.path.exists(H+'/before-copy.json') else None
for i,(c,p) in plan.items():
    im=''
    for x in c['pictures']:
        n=x['file'].replace('/','-before-')
        if x['file'] not in st['pics']:
            with open(SD+x['file'],'rb') as fh: q=t.s.post(t.base+'/projects/1/case-images',files={'file':(n,fh,'image/png')},timeout=180)
            assert q.status_code<300,(x['file'],q.status_code); d=q.json(); st['pics'][x['file']]=d.get('data',d)['id']; t.log('upload_image',st['pics'][x['file']],q.status_code,x['file']); save()
        im+='<p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>'%(e(x['caption']),st['pics'][x['file']],e(n))
    g=live[i]; b={f:g[f] or '' for f in F}; b['preconditions']=p.replace('@@IMGS@@',im)
    code,_=t.update_case(i,case_payload(template=g['template'],priority=g['priority'],type=g['type'],test_layer=g['test_layer'],**b))
    y=t.case(i); y=y.get('data',y); m=[f for f in F if plain(y[f])!=plain(b[f])]+[f for f in ('section_id','automation_status','priority','type') if y[f]!=g[f]]; t.log('verify',i,code,'OK' if not m else str(m)); print(i,code,'v%s'%y['version_no'],m or 'OK')
    assert code<300 and not m; st['done'].append(i); save()
it={x['case_id']:x for x in t.get_all('/runs/99/items')}; rep=[i for i in st['done'] if i in it]
if rep: print('run 99 versions',t.call('POST','/runs/99/items/update-version',{'case_ids':rep})[0])
it2={x['case_id']:x for x in t.get_all('/runs/99/items')}; print(dict(run_before=len(it),run_after=len(it2),in_run=len(rep),not_latest=[i for i in rep if not it2[i].get('is_latest_version')]))
