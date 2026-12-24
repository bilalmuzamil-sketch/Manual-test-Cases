import json,copy,fixes,collections,re
A=json.load(open('../drafts/ALL-DRAFTS-2026-12-21.json')); live={r['key']:r for r in json.load(open('live-compact.json'))}
B={}
for g in 'ABCD':
    for d in json.load(open(f'out/DRAFTS-{g}.json')): d['_g']=g; B[d['key']]=d
B.pop('PR-TP-B-15')  # same check as PR-TP-A-21
out=[]; why=collections.Counter()
base={d['key']:d for d in A}
for k in list(live)+[k for k in B if k not in live]:
    b=B.get(k); x=copy.deepcopy(b or base[k])
    if b and b['action'] in('remove','retire','delete'): out.append(x); continue
    l=False if b else fixes.fix_lost(x); assert l is not None,k
    g=fixes.fix_groups(x)
    if not (b or l or g): continue
    x['action']='create' if k not in live else 'update'; x['tms_id']=live[k]['id'] if k in live else None
    r=[]
    if b and k in live: r.append('source')
    if l: r.append('lost check restored')
    if g: r.append('opens the Tasks group')
    if k not in live: r=['new']
    x['reasons']=r
    if l or g:
        x['change_note']=(x.get('change_note') or '')+(' Puts back a check lost on 22 December.' if l else '')+(' A step now opens the group on Tasks, because groups start closed (S1-R18).' if g and k in live else '')
        x['automation']='AUTOMATION: HOLD - '+x['automation'].split('HOLD - ')[1] if 'HOLD - ' in x['automation'] else 'AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026'
    for rr in r: why[rr]+=1
    out.append(x)
json.dump(out,open('MERGED.json','w'),ensure_ascii=False,indent=1)
print(len(out),collections.Counter(x['action'] for x in out),why)
rel=[x['key'] for x in out if x['action']=='update' and live[x['key']]['held'] and not x.get('held')]
print('released',len(rel),rel); print('held new',[x['key'] for x in out if x['action']=='create' and x['held']])
print('newly held',[x['key'] for x in out if x['action']=='update' and not live[x['key']]['held'] and x.get('held')])
