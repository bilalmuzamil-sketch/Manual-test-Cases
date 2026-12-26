"""judge_design_staging.py — design tests (section 18) on Staging: after every picture was looked at beside the approved one (tiles_design.py), writes judged-staging.json from the wording kept for the test site (same screen, same words), with OVERRIDE for lines that read differently here and SKIP for tests not to be posted. Prints lines with no wording and lines naming the test site."""
import json,glob,os,re
SKIP={'10005812','10005867','10005833'}
OVERRIDE=json.load(open(os.path.join(os.path.dirname(__file__),'judge-design-override.json'))) if os.path.exists(os.path.join(os.path.dirname(__file__),'judge-design-override.json')) else {}
H=os.path.dirname(os.path.abspath(__file__));q=json.load(open(H+'/judged.json'));p=H+'/judged-staging.json';d=json.load(open(p));n=0
for c in json.load(open(H+'/../e2e/cases/18.json')):
    i=c['id']
    if i in SKIP: continue
    fs=[f for f in glob.glob(f'/tmp/claude-0/out/st-g18*/*{i}*/result.json') if not json.load(open(f)).get('stopped')]
    if not fs: print('NO RUN',i);continue
    r=json.load(open(max(fs,key=os.path.getmtime)))
    for l in r['lines']:
        if l['st']=='ok': continue
        k=f"{l['step']}.{l['k']}";t=OVERRIDE.get(i,{}).get(k) or q.get(i,{}).get(k)
        if l['st']=='fail': print('FAIL',i,k,l['exp'][:100],str(l.get('err'))[:150])
        if not t: print('NO TEXT',i,k,l['exp'][:160]);continue
        if re.search(r'Staging|test site|test location|sv13430|S13430|South Dallas|today.s app|22 Dec|23 Dec|24 Dec|Shop 1',t) and k not in OVERRIDE.get(i,{}): print('CHECK',i,k,t[:400])
        d.setdefault(i,{})[k]=t;n+=1
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False);print(n,'lines')
