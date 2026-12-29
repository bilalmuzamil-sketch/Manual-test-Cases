import json,os,sys,re,subprocess,collections
from fx import *
sys.path.insert(0,P+'/authoring'); import tp_lib as L; L.load_design_text()
from edits import E,REMOVE; from new import N
txt=open(P+'/sources/PRD-v45-2026-12-29.txt').read(); C={}
for l in txt.split('\n'):
    m=re.match(r'(S\d+-[RNE]\d+[a-z]?): (.*)',l)
    if m: C.setdefault(m[1],m[2])
print('v45 codes',len(C),'new vs v43',sorted(set(C)-set(L.CODE)),'gone',sorted(set(L.CODE)-set(C)))
L.CODE.clear(); L.CODE.update(C); qo=L.quoted_ok; NT=re.sub(r'\s+',' ',txt); L.quoted_ok=lambda q,d:q in NT or qo(q,d) or q in LIVETXT or q in SCREEN
SCREEN={'Edit Staff Member','Are you sure you want to delete this staff member?'}  # read on the test site 29 Dec 2026
OLD={('S1-09','TP-S1-15'),('INV-30','TP-S4-42'),('INV-30','TP-S4-43'),('INV-31','TP-S4-42'),('INV-32','TP-S4-46'),('S8-22','sign-in')}  # live wording already, fixed records on the site; not touched by this list
LIVETXT=' '.join(json.dumps(load(i),ensure_ascii=False).replace('\\"','"') for i in LIVE if LIVE[i]['updated_by'])
T={}
for i in LIVE:
    if i in REMOVE or i in(10008171,10008172,10008173): continue
    x=E.get(i) or load(i); T[x['key'] or str(i)]=dict(x,ch=i in E,new=False)
for d in N: assert d['key'] not in T and d['key'] not in KEY.values(),d['key']; T[d['key']]=dict(d,ch=True,new=True)
bad=[]; codes=collections.Counter(); props={}
for k,d in T.items():
    cs=re.findall(r'\bS\d+-[RNE]\d+[a-z]?|MSG-\d+',d['refs'] or ''); codes.update(cs)
    for c in cs:
        if c not in L.CODE and c not in L.MSGS: bad.append(f'{k}: unknown code {c}')
    if not d['ch']: continue
    bad+=L.check(collections.defaultdict(str,dict(key=k,title=d['title'],design=k.startswith('D-'),steps=d['steps'],res=d['exp'],pre=d['pre'],codes=cs or ['RO'],marker=d['tail'][-1],pics=[],held=False,sec='',notes=[])))
    t=json.dumps([d['title'],d['pre'],d['steps'],d['exp']],ensure_ascii=False)
    own='TP-'+re.sub(r'-0(\d)',r'-\1',k)
    for o in set(re.findall(r'TP-[SD]\d*-\d+(?!\w)|TP-INV-\d+',t)):
        if o!=own and (k,o) not in OLD: bad.append(f'{k}: record name {o}')
    if d['new']:
        for p in d['pics']:
            if not os.path.exists(P+'/../../'+p): bad.append(f'{k}: picture {p}')
    h=dump(dict(d,pics='' if d['new'] else d['pics'])); props[k]={'fields':dict(title=h['title'],custom_preconds=h['preconditions'],custom_steps=h['steps'],custom_expected=h['expected'],refs=h['refs'])}
bad+=['duplicate title '+t for t,n in collections.Counter(d['title'] for d in T.values()).items() if n>1]
print(len(T),'tests after the list; codes without a test:',[c for c in list(L.CODE)+list(L.MSGS) if not codes[c] and c not in L.NOT_TESTABLE])
os.makedirs(H+'/merged/authoring',exist_ok=True); json.dump(props,open(H+'/merged/authoring/proposals.json','w'),ensure_ascii=False,indent=1)
bad=[x for x in bad if not (x.startswith('S8-22') and 'sign-in line' in x)]
print('problems',len(bad)); print('\n'.join(x[:240] for x in bad[:70]))
r=subprocess.run([sys.executable,P+'/../testing-tools/tester_readiness_check.py',H+'/merged','--sample','0'],capture_output=True,text=True); print('readiness exit',r.returncode,r.stdout[:3500],r.stderr[-300:])
json.dump(dict(edits={str(k):v for k,v in E.items()},new=N,remove={str(k):v for k,v in REMOVE.items()}),open(H+'/LIST.json','w'),ensure_ascii=False,indent=1)
