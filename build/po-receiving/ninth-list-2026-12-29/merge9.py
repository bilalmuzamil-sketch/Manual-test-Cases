"""Joins the nine groups, the eighth list and the folder moves into NINTH-LIST.json. Nothing goes to TMS from here."""
import json,re,os,glob,collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B=json.load(open('../eighth-list-2026-12-28/BASE.json')); EL=json.load(open('../eighth-list-2026-12-28/EIGHTH-LIST.json'))['cases']; E={c['key']:c for c in EL}
W=json.load(open('WORK.json')); D=json.load(open('DROP.json')); C={int(k):v for k,v in json.load(open('../size-review-2026-12-29/text.json')).items()}
FO=json.load(open('../tms-2026-12-21/state.json'))['folders']; NM={v:k for k,v in FO.items()}; HOLD='On hold - waiting for SV-14295'; DEV='Developer or automated checks'; STG='To be Run On Staging'
G={}; NEW=[]; bad=[]; keep={}; cov=collections.defaultdict(list)
for n in range(1,10):
    f=f'out/G{n}.json'
    if not os.path.exists(f): print('missing',f); continue
    ks=json.load(open(f'packets/G{n}-keys.json')); L=json.load(open(f))
    if sorted(x['key'] for x in L)!=sorted(ks): bad.append((f,'keys',set(ks)^{x['key'] for x in L}))
    for x in L:
        G[x['key']]=x
        for k in x.get('keep_after_all') or []: keep[k['from']]=k['why']
        for k in x.get('covers') or []: cov[k['from']].append((x['key'],k.get('step')))
    if os.path.exists(f'out/G{n}-new.json'): NEW+=json.load(open(f'out/G{n}-new.json'))
exec(open('extra.py').read()); exec(open('apply_checks.py').read())
inv={str(d['tms_id']):k for k,d in D.items() if d['tms_id']}; keep={inv.get(str(k),k):v for k,v in keep.items()}; cov={inv.get(str(k),k):v for k,v in cov.items()}
drop={k:d for k,d in D.items() if k not in keep}
for k,d in drop.items():
    if d['verdict']!='REPEAT' and k not in cov: bad.append((k,'deleted but in no covers list'))
MOVE={10006657:'Order work-order parts and inventory',10007784:'Order work-order parts and inventory',10008536:'Order work-order parts and inventory',10006682:'Obtain and share the PO reference',10006852:'Obtain and share the PO reference',10008232:'Obtain and share the PO reference',10008271:'Obtain and share the PO reference',10008272:'Order work-order parts and inventory',
 10007930:'Gather and follow parts needs',10008219:'Gather and follow parts needs',10008220:'Gather and follow parts needs',10008459:'Gather and follow parts needs',10008546:'Correct preparation and resolve actual commitments',10008548:'Correct preparation and resolve actual commitments',
 10008502:'Show work-order freight and vendor extras',10008503:'Show work-order freight and vendor extras',10007502:'Keep QuickBooks bills complete and recoverable',10007508:'Keep QuickBooks bills complete and recoverable',10007796:DEV}
for i in (10008460,10008461,10008462,10008463,10008465,10008471,10008472): MOVE[i]='Receive actual quantities in one flow'
SM=dict(zip([f'S{n}' for n in range(1,20)],['SV-13715','SV-13716','SV-6941','SV-13717','SV-13718','SV-13719','SV-13720','SV-13721','SV-13722','SV-13723','SV-13724','SV-13725','SV-13726','SV-13727','SV-13728','SV-13729','SV-13730','SV-13731','SV-13732']))
def addrefs(r,ids):
    for x in ids:
        if x in r: continue
        t=SM.get(x.split('-')[0])
        if not t: r+=' '+x; continue
        m=re.search(re.escape(t)+r' \(([^)]*)\)',r)
        r=r[:m.end()-1]+' '+x+r[m.end()-1:] if m else r+f' {t} ({x})'
    return r
FL=('title','preconditions','steps','expected','automation','refs'); out=[]
for k,b in B.items():
    if k in drop: continue
    i=b['tms_id']; d=dict(E.get(k) or b); src='eighth' if k in E else ''; g=G.get(k); live=NM[C[i]['sec']]; fo=live
    if k in E and E[k].get('folder_path') and b.get('folder_path') and E[k]['folder_path']!=b['folder_path']: fo=E[k]['folder_path'].split(' > ')[-1]
    if g:
        d.update({f:g[f] for f in FL}); src='ninth'; fo=g['folder'].split(' > ')[-1]
        if g['tms_id']!=i: bad.append((k,'id'))
    elif k in W and W[k]['refs']:
        d['refs']=addrefs(d['refs'],[x for r in W[k]['refs'] if inv.get(str(r['from'])) in drop for x in r['ids']]); src=src or 'refs'
    if i in MOVE and fo==live: fo=MOVE[i]
    if 'SV-14295' in d['automation'] and fo!=STG: fo=HOLD
    if fo not in FO and fo!=HOLD: bad.append((k,'folder?',fo)); continue
    ch=[f for f in FL if d[f]!=b[f]]
    if ch or fo!=live: out.append({**{f:d[f] for f in FL},'key':k,'action':'update','tms_id':i,'folder':fo,'from_folder':live,'changed_fields':ch,'src':src,'tail':(g or {}).get('tail','keep'),'pictures_add':(g or {}).get('pictures_add') or [],'why':(g or {}).get('changed') or d.get('why') or '','held':'HOLD' in d['automation']})
for c in EL+NEW:
    if c.get('tms_id') or c.get('action')=='update' or c['key'] in drop: continue
    g=G.get(c['key']); d=dict(c); 
    if g: d.update({f:g[f] for f in FL}); d['folder']=g['folder'].split(' > ')[-1]
    fo=(d.get('folder') or d['folder_path']).split(' > ')[-1]
    if 'HOLD' in d['automation'] and fo!=STG: fo=HOLD if 'SV-14295' in d['automation'] else DEV
    if fo not in FO and fo!=HOLD: bad.append((c['key'],'folder?',fo))
    out.append({**{f:d[f] for f in FL},'key':c['key'],'action':'create','tms_id':None,'folder':fo,'tail':'','pictures_add':d.get('pictures_add') or [],'pictures':d.get('pictures') or [],'why':d.get('why') or d.get('changed') or '','src':'new','held':'HOLD' in d['automation']})
rem=[{'key':k,'tms_id':d['tms_id'],'title':d['title'],'kept':d.get('kept_key'),'covers':cov.get(k)} for k,d in drop.items() if not d.get('draft')]
for c in out:
    if len(c['refs'])>250: bad.append((c['key'],'refs long',len(c['refs'])))
    t=' '.join([c['title']]+c['preconditions']+c['steps']+[r for x in c['expected'] for r in x['results']])
    if re.search(r'\b1000\d{4}\b',t): bad.append((c['key'],'test number in the text'))
    if c['folder']==STG and not re.search('(?i)staging',t): bad.append((c['key'],'staging folder without staging in the text'))
    if c['folder'] not in (STG,DEV) and re.search('(?i)staging',t.replace('a developer can do this on staging','')): bad.append((c['key'],'staging named outside the staging folder',c['folder']))
    if c['folder']!=HOLD and c['title'].startswith('Design')!=(c['folder']=='Design — how it looks') : bad.append((c['key'],'design folder/title',c['folder'],c['title']))
json.dump({'cases':out,'remove':rem,'keep_after_all':keep,'covers':cov},open('NINTH-LIST.json','w'),ensure_ascii=False,indent=1)
U=[c for c in out if c['action']=='update']
print('text or refs changed',sum(bool(c['changed_fields']) for c in U),'moved',sum(c['folder']!=c['from_folder'] for c in U),'new',len(out)-len(U),'remove',len(rem),'kept after all',len(keep),keep)
print('moves',collections.Counter((c['from_folder'],c['folder']) for c in U if c['folder']!=c['from_folder']).most_common()); print('PROBLEMS',len(bad)); [print(' ',b) for b in bad[:60]]

ids=lambda r:set(re.findall(r'S\d+-[A-Z]+\d+[a-z]?|INV-\d+|Q\d+|SV-\d+',r)); before=set().union(*(ids(b['refs']) for b in B.values())); A={k:b for k,b in B.items() if k not in drop}; A.update({c['key']:c for c in out}); after=collections.defaultdict(list)
for k,c in A.items():
    for x in ids(c['refs']): after[x].append(k)
lost=sorted(before-set(after)); print('requirement ids no test names any more',len(lost),[(x,[k for k,b in B.items() if x in ids(b['refs'])]) for x in lost])
