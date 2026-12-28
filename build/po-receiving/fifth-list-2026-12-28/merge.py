"""Joins the six groups' files into FIFTH-LIST.json. Nothing goes to TMS before the QA lead's yes.
Checks: every live test has exactly one verdict; every change and retire is a live test; every point is answered; look-alike new tests."""
import json,os,re,sys,difflib,collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
G=[g for g in '123456' if os.path.exists('out/DRAFTS-%s.json'%g) and os.path.exists('out/VERDICTS-%s.json'%g)]
D={d['key']:d for d in json.load(open('../drafts/ALL-DRAFTS-2026-12-21.json'))}; live={int(k) for k in json.load(open('live-cases.json'))}
M=json.load(open('../TMS-ID-MAP.json')); own=json.load(open('groups.json')); C=[];R=[];conf=[];pts=[];bad=[]; FIX=json.load(open('fixes.json')) if os.path.exists('fixes.json') else {}
for g in G:
    v=json.load(open('out/VERDICTS-%s.json'%g)); dr=json.load(open('out/DRAFTS-%s.json'%g)); pts+=[dict(p,group=g) for p in json.load(open('out/POINTS-%s.json'%g))]
    ks={d['key'] for d in dr}; ch={x['key'] for x in v['change']}; conf+=v['confirmed']
    if ch-ks: bad.append((g,'change without draft',sorted(ch-ks)))
    if {d['key'] for d in dr if d['action']=='update'}-ch: bad.append((g,'draft without change verdict',sorted({d['key'] for d in dr if d['action']=='update'}-ch)))
    for d in dr: d['group']=g; C.append(d)
    R+=[dict(x,group=g) for x in v['retire']]
drop=FIX.get('drop',[]); C=[c for c in C if c['key'] not in drop]
for k,x in FIX.get('set',{}).items():
    if k not in {c['key'] for c in C}: # a confirmed live test that has to change after all: it joins the changes as an update
        if k not in conf: bad.append((k,'set names no draft and no confirmed test')); continue
        conf.remove(k); m=re.match(r'PR-(S\d+|D|INV)-',k); C.append(dict(D[k],action='update',tms_id=int(M[k]),released=False,group=next((g for g,v in own.items() if m and m[1] in v),'')))
        for p in pts:
            if p['id'] in x.get('points',[]) and k not in p['tests']: p['tests'].append(k)
    for c in C:
        if c['key']==k: c.update(x)
MV=FIX.get('moved',{}); bad+=[(a,'moved to a test that is not there',b) for a,b in MV.items() if b not in {c['key'] for c in C} and b not in conf] # dropped double -> the test that keeps its checks
for p in pts: p['tests']=list(dict.fromkeys(MV.get(t,t) for t in p['tests']))
seen=collections.Counter(conf+[c['key'] for c in C if c['action']=='update']+[r['key'] for r in R])
bad+=[('verdict count',k,n) for k,n in seen.items() if n!=1]
for c in C:
    if c['action']=='update' and (int(c['tms_id'])!=int(M[c['key']]) or int(c['tms_id']) not in live): bad.append((c['key'],'TMS number'))
    if c['action']=='update' and all(c[f]==D[c['key']][f] for f in('title','preconditions','steps','expected','automation','refs')): bad.append((c['key'],'no difference from live'))
    if c['action']=='create' and c['key'] in D: bad.append((c['key'],'key exists'))
print('groups',G,'| tests judged',len(seen),'of',len(live),'| confirmed',len(conf),'change',sum(c['action']=='update' for c in C),'remove',len(R),'new',sum(c['action']=='create' for c in C),'released',sum(bool(D[c['key']].get('held')) and not c['held'] for c in C if c['action']=='update'),'held',[c['key'] for c in C if c['held']])
P={p['id'] for p in json.load(open('POINTS.json'))}; got=collections.Counter(p['id'] for p in pts); print('points without entry',sorted(P-set(got)),'| verdicts',collections.Counter(p['verdict'] for p in pts))
print('problems',len(bad),bad[:30])
txt=lambda c:' '.join([c['title']]+c['preconditions'][1:]+c['steps']+[r for x in c['expected'] for r in x['results']]).replace(c['key'],'')
W=lambda c:set(re.findall(r'[a-z$0-9.]{4,}',txt(c).lower())); N=[c for c in C if c['action']=='create']; A={c['key']:W(c) for c in C}
upd={c['key']:c for c in C}; rk={r['key'] for r in R}; A.update({k:W(d) for k,d in D.items() if k not in upd and k not in rk and not d.get('remove')}); T={**{k:d['title'] for k,d in D.items()},**{c['key']:c['title'] for c in C}}
L=[]
for c in N:
    for k,w in A.items():
        if k!=c['key'] and (k<c['key'] or upd.get(k,{}).get('action')!='create'):
            j=len(A[c['key']]&w)/max(1,len(A[c['key']]|w))
            if j>.62: L.append((round(j,2),c['key'],T[c['key']],k,T[k]))
L.sort(reverse=True); json.dump(L,open('LOOKALIKES.json','w'),ensure_ascii=False,indent=1); print('look-alikes',len(L)); [print(*l,sep=' | ') for l in L[:40]]
json.dump({'cases':C,'remove':R,'points':pts},open('FIFTH-LIST.json','w'),ensure_ascii=False,indent=1)
sys.exit(1 if bad else 0)
