import json,os,sys,re,subprocess,collections
from fx import *
sys.path.insert(0,P+'/authoring'); import tp_lib as L; L.load_design_text(); from new import E,N
txt=open(P+'/sources/PRD-v50-2026-12-31.txt').read(); C={a[1]:a[2] for a in (re.match(r'(S\d+-[RNE]\d+[a-z]?): (.*)',l) for l in txt.split('\n')[::-1]) if a}
L.CODE.clear(); L.CODE.update(C); NT=re.sub(r'\s+',' ',txt); LT=open(H+'/live-text.txt').read(); qo=L.quoted_ok; L.quoted_ok=lambda q,d:q in NT or qo(q,d) or q in LT
bad=[]; props={}; T={l.strip() for l in open(H+'/live-titles.txt')}
for d in E+N:
    cs=re.findall(r'\bS\d+-[RNE]\d+[a-z]?',d['refs']); bad+=[f"{d['key']}: {c}" for c in cs if c not in C]; bad+=L.check(collections.defaultdict(str,dict(key=d['key'],title=d['title'],design=False,steps=d['steps'],res=d['exp'],pre=d['pre'],codes=cs,marker=d['tail'][-1],pics=[],held=False,sec='',notes=[])))
    if d['title'] in T: bad.append('duplicate title '+d['title'])
    h=dump(dict(d,pics='')); props[d['key']]={'fields':dict(title=h['title'],custom_preconds=h['preconditions'],custom_steps=h['steps'],custom_expected=h['expected'],refs=h['refs'])}
os.makedirs('merged/authoring',exist_ok=True); json.dump(props,open('merged/authoring/proposals.json','w'),ensure_ascii=False,indent=1); print('problems',bad)
r=subprocess.run([sys.executable,P+'/../testing-tools/tester_readiness_check.py',os.path.abspath('merged'),'--sample','0'],capture_output=True,text=True); print('readiness',r.returncode,r.stdout[-1200:],r.stderr[-300:])
json.dump(dict(edits={str(e["id"]):e for e in E},new=N,move={},remove=[]),open('LIST.json','w'),ensure_ascii=False,indent=1)
for d in E+N: print('\n##',d['key'],d['title'],len(d['title'])); print('\n'.join('- '+x for x in d['pre'])); print('\n'.join(f'{i}. {a} => {b}' for i,(a,b) in enumerate(zip(d['steps'],d['exp']),1)))
