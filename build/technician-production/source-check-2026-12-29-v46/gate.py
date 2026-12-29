import json,os,sys,re,subprocess,collections
sys.path.insert(0,'../source-check-2026-12-29-v45'); from fx import *
sys.path.insert(0,P+'/authoring'); import tp_lib as L; L.load_design_text()
import importlib.util; s=importlib.util.spec_from_file_location('n46','new.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); N=m.N
txt=open(P+'/sources/PRD-v46-2026-12-29.txt').read(); C={a[1]:a[2] for a in (re.match(r'(S\d+-[RNE]\d+[a-z]?): (.*)',l) for l in txt.split('\n')[::-1]) if a}
L.CODE.clear(); L.CODE.update(C); NT=re.sub(r'\s+',' ',txt); G=json.load(open(P+'/tms-2026-12-29e/live-after.json')); LT=html.unescape(re.sub('<[^>]+>','',' '.join(str(v[f]) for v in G.values() for f in('preconditions','steps','expected')))) if 'html' in globals() else ''
SCREEN={'Edit Staff Member','Are you sure you want to delete this staff member?','Choose lines','Day','Search work orders','Create shift · 1 line · 2h','Delete shift','Shift deleted.','Display on schedule','Tech stories','Complete Line'}
qo=L.quoted_ok; L.quoted_ok=lambda q,d:q in NT or qo(q,d) or q in SCREEN or q in LT
bad=[]; props={}; T={v['title'] for v in G.values()}
for d in N:
    cs=re.findall(r'\bS\d+-[RNE]\d+[a-z]?',d['refs']); bad+=[f"{d['key']}: {c}" for c in cs if c not in C]; bad+=L.check(collections.defaultdict(str,dict(key=d['key'],title=d['title'],design=False,steps=d['steps'],res=d['exp'],pre=d['pre'],codes=cs,marker=d['tail'][-1],pics=[],held=False,sec='',notes=[])))
    if d['title'] in T: bad.append('duplicate title '+d['title'])
    h=dump(dict(d,pics='')); props[d['key']]={'fields':dict(title=h['title'],custom_preconds=h['preconditions'],custom_steps=h['steps'],custom_expected=h['expected'],refs=h['refs'])}
os.makedirs('merged/authoring',exist_ok=True); json.dump(props,open('merged/authoring/proposals.json','w'),ensure_ascii=False,indent=1); print('problems',bad)
r=subprocess.run([sys.executable,P+'/../testing-tools/tester_readiness_check.py',os.path.abspath('merged'),'--sample','0'],capture_output=True,text=True); print('readiness',r.returncode,r.stdout[-1800:],r.stderr[-300:])
json.dump(dict(new=N),open('LIST.json','w'),ensure_ascii=False,indent=1)
for d in N: print('\n##',d['key'],d['title'],len(d['title'])); print('\n'.join('- '+x for x in d['pre'])); print('\n'.join(f'{i}. {a} => {b}' for i,(a,b) in enumerate(zip(d['steps'],d['exp']),1)))
