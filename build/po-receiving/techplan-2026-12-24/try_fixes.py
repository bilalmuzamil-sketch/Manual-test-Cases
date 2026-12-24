import json,copy,fixes,sys,os
A=json.load(open('../drafts/ALL-DRAFTS-2026-12-21.json')); live={r['key'] for r in json.load(open('live-compact.json'))}
gs=[g for g in 'ABCD' if os.path.exists(f'out/DRAFTS-{g}.json')]
B={d['key']:d for g in gs for d in json.load(open(f'out/DRAFTS-{g}.json'))}
res=[]
for d in [x for x in A if x['key'] in live]+[x for x in B.values() if x['action']=='create']:
    b=B.get(d['key']); 
    if b and b['action']=='remove': continue
    x=copy.deepcopy(b or d); l=fixes.fix_lost(x); g=fixes.fix_groups(x)
    if l is None: print('ANCHOR MISSING',x['key'])
    if l or g: res.append((x['key'],bool(l),g,x))
print('lost',sum(r[1] for r in res),'groups',sum(1 for r in res if r[2]),'total',len(res))
json.dump([(r[0],r[1],r[2]) for r in res],open('/tmp/claude-0/s/009377708766/scratchpad/fixed.json','w'))
for k,l,g,x in res:
    if k in sys.argv[1:]:
        print('##',k); e={i['step']:i['results'] for i in x['expected']}
        for i,s in enumerate(x['steps'],1): print('  ',i,s[:140],'=>',' + '.join(e.get(i,[]))[:260])
print(' '.join(r[0] for r in res if r[2]))
