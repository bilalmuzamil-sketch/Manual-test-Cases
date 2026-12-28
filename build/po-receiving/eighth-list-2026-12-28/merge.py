"""Joins the groups' drafts and my corrections into EIGHTH-LIST.json, against BASE.json (the live text). Nothing goes to TMS before the QA lead's yes."""
import json,re,os,collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A=json.load(open('BASE.json')); M=json.load(open('../TMS-ID-MAP.json')); C={}; bad=[]; G=[g for g in '1234' if os.path.exists(f'out/DRAFTS-{g}.json')]
for g in G:
    for d in json.load(open(f'out/DRAFTS-{g}.json')):
        if d['key'] in C: bad.append((d['key'],'in two groups'))
        if (d['action']=='create')==(d['key'] in A): bad.append((d['key'],'create/update against the live list'))
        C[d['key']]=dict(d,group=g)
R=[]
for g in G:
    p=json.load(open(f'out/POINTS-{g}.json'))
    for r in (p.get('retire',[]) if isinstance(p,dict) else []): R.append(r)
DEV='PO and Receiving > Developer or automated checks'
for d in C.values():
    if 'Open API' in d['automation'] and d['action']=='create': d['folder_path']=DEV
# ShopView gives See Financial Data with Order parts (question 116), so the person without it receives through Create & Edit.
d=C['PR-F8-2-36']; d['preconditions'][0]="Sign in as a user whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit', and does not have 'See Financial Data'."
if os.path.exists('fixes.py'): exec(open('fixes.py').read())
F=('title','preconditions','steps','expected','automation','refs')
for k,d in C.items():
    if d['action']=='update':
        d['tms_id']=int(M[k])
        if all(d[f]==A[k][f] for f in F): bad.append((k,'same as live'))
    d['held']='HOLD' in d['automation']
L=list(C.values()); W=lambda c:set(re.findall(r'[a-z$0-9.]{4,}',' '.join([c['title']]+c['preconditions'][1:]+c['steps']+[r for x in c['expected'] for r in x['results']]).replace(c['key'],'').lower()))
B={**A,**C}; ws={k:W(d) for k,d in B.items()}; out=[]
for c in L:
    if c['action']=='create':
        for k,w in ws.items():
            if k!=c['key'] and (k<c['key'] or C.get(k,{}).get('action')!='create'):
                j=len(ws[c['key']]&w)/max(1,len(ws[c['key']]|w))
                if j>.62: out.append((round(j,2),c['key'],c['title'],k,B[k]['title']))
json.dump({'cases':L,'remove':R},open('EIGHTH-LIST.json','w'),ensure_ascii=False,indent=1)
json.dump(sorted(out,reverse=True),open('look-alikes.json','w'),ensure_ascii=False,indent=1)
print('groups',G,dict(collections.Counter(d['action'] for d in L)),'remove',R,'held',sum(d['held'] for d in L),'look-alikes',len(out)); print('PROBLEMS',bad)
for x in sorted(out,reverse=True): print(*x,sep=' | ')
