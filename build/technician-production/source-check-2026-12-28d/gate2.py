"""Checks on the whole suite as it would be after this list: format, names, titles, codes covered, readiness (Rule 138)."""
import json,os,sys,re,subprocess,collections
from fx import *
sys.path.insert(0,P+'/authoring'); import tp_lib as L; L.load_design_text()
M=json.load(open(H+'/MERGED.json')); T={}
for i in LIVE:
    if i in(10008171,10008172,10008173): continue
    x=M['edits'].get(str(i)) or load(i); T[x['key'] or str(i)]=dict(x,new=False,edited=M['edits'].get(str(i),{}).get('kind'))
for d in M['new']:
    assert d['key'] not in T,('key used',d['key']); T[d['key']]=dict(d,new=True,edited='new')
only=[k for k,v in T.items() if v['edited'] and v['edited']!='line']; bad=[]; props={}; codes=collections.Counter()
for k,d in T.items():
    cs=re.findall(r'S\d+-[RNE]\d+[a-z]?|MSG-\d+',d['refs'] or ''); codes.update(cs)
    if k in only:
        for c in cs:
            if c not in L.CODE and c not in L.MSGS: bad.append(f'{k}: unknown code {c}')
        if len(d['steps'])!=len(d['exp']) or any(not e for e in d['exp']): bad.append(f"{k}: {len(d['steps'])} steps, {len(d['exp'])} results")
        if len(d['title'])>80 or ';' in d['title']: bad.append(f"{k}: title {len(d['title'])} {d['title']}")
        m=[x for x in d['tail'] if x.startswith('AUTOMATION')]; 
        if len(m)!=1 or d['tail'][-1]!=m[0]: bad.append(f'{k}: marker {d["tail"]}')
        try: bad+=[x for x in L.check(collections.defaultdict(str,dict(key=k,title=d['title'],design=k.startswith('D-'),steps=d['steps'],res=d['exp'],pre=d['pre'],codes=cs or ['RO'],marker=d['tail'][-1],pics=[],held='HOLD' in d['tail'][-1],sec='',notes=[])))]
        except Exception as ex: bad.append(f'{k}: check failed {ex!r}')
        t=json.dumps([d['title'],d['pre'],d['steps'],d['exp']],ensure_ascii=False)
        for o in set(re.findall(r'TP-[SD]\d*-\d+|TP-D-\d+|TP-INV-\d+',t)):
            if o not in {'TP-'+k,'TP-'+re.sub(r'-0(\d)',r'-\1',k)}: bad.append(f'{k}: record name {o}')
        for s in d['pre']+sum(d['exp'],[])+d['steps']:
            if re.search(r'C1000\d|\b(S\d+|INV|D)-\d\d\b(?<!TP-)',s) and not re.search(r'TP-|S\d-\d{4,}',s): bad.append(f'{k}: test number? {s[:90]}')
    h=dump(dict(d,pics='' if d['new'] else d['pics'])); props[k]={'fields':dict(title=h['title'],custom_preconds=h['preconditions'],custom_steps=h['steps'],custom_expected=h['expected'],refs=h['refs'])}
bad+=['duplicate title '+t for t,n in collections.Counter(d['title'] for d in T.values()).items() if n>1]
miss=[c for c in list(L.CODE)+list(L.MSGS) if not codes[c] and c not in L.NOT_TESTABLE]; print(len(T),'tests after the list; codes without a test:',miss)
os.makedirs(H+'/merged/authoring',exist_ok=True); json.dump(props,open(H+'/merged/authoring/proposals.json','w'),ensure_ascii=False,indent=1)
print('problems',len(bad)); print('\n'.join(x[:260] for x in bad[:int(sys.argv[1]) if len(sys.argv)>1 else 60]))
r=subprocess.run([sys.executable,P+'/../testing-tools/tester_readiness_check.py',H+'/merged','--sample','0'],capture_output=True,text=True); print('readiness exit',r.returncode,r.stdout[:3500],r.stderr[-300:])
