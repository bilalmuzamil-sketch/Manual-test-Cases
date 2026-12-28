"""Live tests -> cases-all.txt (to read and search) and BASE.json (every live test in draft form, checked against the live text)."""
import json,re,html,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
L=json.load(open('eighth-list-2026-12-28/live-cases.json')); K={v:k for k,v in json.load(open('TMS-ID-MAP.json')).items()}; print(len(L),[i for i in L if int(i) not in K][:5])
def tx(h):
    h=re.sub(r'<img[^>]*>','',h or ''); h=re.sub(r'<li>','\n- ',h); h=re.sub(r'</?(p|ul|ol|h\d|div)[^>]*>','\n',h); h=html.unescape(re.sub(r'<[^>]+>','',h)); return '\n'.join(l.strip() for l in h.split('\n') if l.strip())
B=[]
for i,c in sorted(L.items(),key=lambda x:K.get(int(x[0]),'zz')):
    if c['deleted_at']: continue
    B.append(f"=== {K.get(int(i),'?')} | {i} | section {c['section_id']} | refs {c['refs']}\nTITLE: {html.unescape(c['title'])}\nPRE:\n{tx(c['preconditions'])}\nSTEPS:\n{tx(c['steps'])}\nEXP:\n{tx(c['expected'])}\n")
open('eighth-list-2026-12-28/cases-all.txt','w').write('\n'.join(B)); print(len(B),sum(map(len,B)))
base={d['key']:d for d in json.load(open('drafts/ALL-DRAFTS-2026-12-21.json')) if not d.get('remove')}
for f in ('fifth-list-2026-12-28/FIFTH-LIST.json','sixth-list-2026-12-28/SIXTH-LIST.json','seventh-list-2026-12-28/SEVENTH-LIST.json'):
    for c in json.load(open(f))['cases']: base[c['key']]=dict(c)
n=lambda s:re.sub(r'\W+','',s.lower()); bad=[]; out={}; diff=[]
li=lambda h:[html.unescape(re.sub('<[^>]+>','',x)).strip() for x in re.findall(r'<li>(.*?)</li>',h or '',re.S)]
for i,c in L.items():
    k=K.get(int(i))
    if not k or k not in base or c['deleted_at']: bad.append((k,i)); continue
    d=dict(base[k],tms_id=int(i),action='update')
    for z in ('points','source','why','was','group','released','keep_before_block'): d.pop(z,None)
    m=re.match(r'(?s)\s*<ul>(.*?)</ul>',c['preconditions'] or ''); live=(html.unescape(c['title']),li(m[0]) if m else [],li(c['steps']),li(c['expected']))
    mine=(d['title'],d['preconditions'],d['steps'],[r for e in d['expected'] for r in e['results']]); a=re.search(r'AUTOMATION:[^<]*',c['expected'] or '')
    df=[j for j in range(4) if n(str(live[j]))!=n(str(mine[j]))]
    if df:
        diff.append((k,i,df)); d['title'],d['preconditions'],d['steps']=live[0],live[1],live[2]
        d['expected']=[{'step':int(x),'results':li(y)} for x,y in re.findall(r'Step (\d+):(?:</strong>)?</p><ul>(.*?)</ul>',c['expected'] or '',re.S)]
    d['automation']=html.unescape(a[0]).strip() if a else d.get('automation'); d['refs']=c['refs']; d['held']='HOLD' in (d['automation'] or ''); out[k]=d
json.dump(out,open('eighth-list-2026-12-28/BASE.json','w'),ensure_ascii=False,indent=1); print('base',len(out),'no base',len(bad),bad[:8],'taken from live',len(diff),diff[:8],'unpaired',[k for k,d in out.items() if len(d['steps'])!=len(d['expected'])][:8])
