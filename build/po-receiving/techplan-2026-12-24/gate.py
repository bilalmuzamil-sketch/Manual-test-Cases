import json,html,re,collections,subprocess
M=json.load(open('MERGED.json')); live={r['key']:r for r in json.load(open('live-cases.json'))} if 0 else {}
L=json.load(open('live-compact.json')); e=lambda s:html.escape(s,quote=False)
P={}; bad=[]
titles=collections.Counter(r['title'] for r in L if r['key'] not in {m['key'] for m in M})
for c in M:
    if c['action'] in('remove','retire'): continue
    if len(c['title'])>80: bad.append((c['key'],'title',len(c['title'])))
    titles[c['title']]+=1
    st=[x['step'] for x in c['expected']]
    if st!=list(range(1,len(c['steps'])+1)): bad.append((c['key'],'steps/results do not pair',len(c['steps']),st))
    if any(not x['results'] or any(len(r.strip())<4 for r in x['results']) for x in c['expected']): bad.append((c['key'],'empty result'))
    if any(len(s.strip())<4 for s in c['steps']): bad.append((c['key'],'empty step'))
    if not c['refs'] or 'SV-' not in c['refs']: bad.append((c['key'],'refs',c['refs']))
    if not c['automation'].startswith('AUTOMATION: '): bad.append((c['key'],'auto'))
    P[c['key']]={'fields':{'title':c['title'],'custom_preconds':'<ul>'+''.join('<li>%s</li>'%e(p) for p in c['preconditions'])+'</ul>','custom_steps':'<ol>'+''.join('<li>%s</li>'%e(p) for p in c['steps'])+'</ol>','custom_expected':''.join('<p>Step %d:</p><ul>%s</ul>'%(x['step'],''.join('<li>%s</li>'%e(r) for r in x['results'])) for x in c['expected'])+'<p>%s</p>'%e(c['automation']),'refs':c['refs']},'folder_path':c['folder_path'],'held':bool(c.get('held'))}
bad+=[('dup title',t) for t,n in titles.items() if n>1]
json.dump(P,open('gate/authoring/proposals.json','w'),ensure_ascii=False,indent=1)
print(len(P),'cases;',len(bad),'format problems'); [print(b) for b in bad]
