#!/usr/bin/env python3
"""Merge CHANGE-LIST.json into the 298 drafts (merged/authoring/), run the suite's format checks, the readiness check and stale-word searches."""
import json,os,sys,re,subprocess,collections
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); sys.path.insert(0,P+'/authoring')
import tp_lib as L
L.load_design_text()
CL=json.load(open(H+'/CHANGE-LIST.json')); B=json.load(open(P+'/authoring/FINAL-DRAFTS.json'))
M={d['key']:d for d in B}; clash=[d['key'] for d in CL['create'] if d['key'] in M]; assert not clash or '--after-write' in sys.argv,('new key already used',clash); M.update({d['key']:d for d in CL['update']+CL['create']}); [M.pop(k) for k in CL['remove']]
os.makedirs(H+'/merged/authoring',exist_ok=True); bad=[]; props={}
for d in M.values():
    c=dict(key=d['key'],title=d['title'],design=d['key'].startswith('D-'),steps=d['steps'],res=[b['results'] for b in d['expected']],pre=d['preconditions'],codes=d['basis'],marker=d['automation'],pics=d['pictures'],held=d['held'],sec='',notes=[])
    try: bad+=[x for x in L.check(collections.defaultdict(str,c))]
    except Exception as ex: bad.append(f"{d['key']}: check failed {ex!r}")
    t=json.dumps([d['title'],d['preconditions'],d['steps'],d['expected']],ensure_ascii=False)
    for w in ('Click \\"Custom','\\"All locations\\"','There is no \\"Clear selection'):
        if w in t: bad.append(f"{d['key']}: stale wording {w} {t[max(0,t.index(w)-60):t.index(w)+60]}")
    if [b['step'] for b in d['expected']]!=list(range(1,len(d['steps'])+1)): bad.append(d['key']+': step numbers')
    r=L.render(d); props[d['key']]={'fields':dict(title=r['title'],custom_preconds=r['preconditions'],custom_steps=r['steps'],custom_expected=r['expected'],refs=r['refs'])}
    k=d['key']; own={'TP-'+re.sub(r'-0(\d)',r'-\1',k),'TP-'+k}
    for o in set(re.findall(r'TP-[SD]\d*-\d+|TP-D-\d+',t)): 
        if o not in own: bad.append(f'{k}: record name {o}')
dup=[t for t,n in collections.Counter(d['title'] for d in M.values()).items() if n>1]; bad+=['duplicate title '+t for t in dup]
json.dump(list(M.values()),open(H+'/merged/authoring/FINAL-DRAFTS.json','w'),ensure_ascii=False,indent=1)
json.dump(props,open(H+'/merged/authoring/proposals.json','w'),ensure_ascii=False,indent=1)
print(len(M),'tests, problems',len(bad)); print('\n'.join(bad[:40]))
r=subprocess.run([sys.executable,P+'/../testing-tools/tester_readiness_check.py',H+'/merged','--sample','0'],capture_output=True,text=True); print('readiness exit',r.returncode); print(r.stdout[:900])
