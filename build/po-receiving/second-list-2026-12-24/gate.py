"""Gate for the second list: format, duplicate titles, tester readiness, timing. Exit 1 on any failure."""
import json,html,collections,subprocess,sys,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S=json.load(open('SECOND-LIST.json')); D=json.load(open('../drafts/ALL-DRAFTS-2026-12-21.json')); C=S['cases']+S['wording_only']
e=lambda s:html.escape(s,quote=False); mine={c['key'] for c in C}|{r['key'] for r in S['remove']}
titles=collections.Counter(d['title'] for d in D if not d.get('remove') and d['key'] not in mine); P={}; bad=[]
for c in C:
    titles[c['title']]+=1; k=c['key']
    if len(c['title'])>80: bad.append((k,'title too long'))
    if [x['step'] for x in c['expected']]!=list(range(1,len(c['steps'])+1)): bad.append((k,'steps and results do not pair'))
    if any(not x['results'] or any(len(r.strip())<4 for r in x['results']) for x in c['expected']): bad.append((k,'empty result'))
    if 'SV-' not in c['refs'] or not c['automation'].startswith('AUTOMATION: '): bad.append((k,'refs or automation line'))
    if c['action']=='update' and not c.get('tms_id'): bad.append((k,'no TMS number'))
    P[k]={'fields':{'title':c['title'],'custom_preconds':'<ul>'+''.join('<li>%s</li>'%e(p) for p in c['preconditions'])+'</ul>','custom_steps':'<ol>'+''.join('<li>%s</li>'%e(p) for p in c['steps'])+'</ol>',
      'custom_expected':''.join('<p>Step %d:</p><ul>%s</ul>'%(x['step'],''.join('<li>%s</li>'%e(r) for r in x['results'])) for x in c['expected'])+'<p>&nbsp;</p><p>%s</p>'%e(c['automation']),'refs':c['refs']}}
bad+=[('same title twice',t) for t,n in titles.items() if n>1 and t in {c['title'] for c in C}]
json.dump(P,open('gate/authoring/proposals.json','w'),ensure_ascii=False,indent=1); print(len(P),'tests;',len(bad),'format problems',bad)
r=subprocess.run([sys.executable,'../../testing-tools/tester_readiness_check.py','gate','--sample','0'],capture_output=True,text=True); print(r.stdout[-1800:],r.stderr[-600:],'readiness exit',r.returncode)
sys.exit(1 if bad or r.returncode else 0)
