"""Applies the independent check (out/K*.json) to G: run by merge9.py after extra.py. OVERRIDE = my decisions on single points."""
import re
NEWG=set(); SKIP=set(); UNAPPLIED=[]
if os.path.exists('override.py'): exec(open('override.py').read())
for n in range(1,7):
    f=f'out/K{n}.json'
    if not os.path.exists(f): print('missing',f); continue
    J=json.load(open(f))
    for r in J['removed']:
        if r['verdict']=='KEEP' and r['key'] not in SKIP: keep[r['key']]=r['why']
        if r['verdict']=='ADD' and r['key'] not in SKIP:
            d=grab(r['into']); s=int(re.findall(r'\d+',str(r['step']))[0]); d['expected'][s-1]['results'].append(r['line']); cov[r['key']].append((r['into'],'the line: '+r['line']))
    ins=[]
    for i,x in enumerate(J['faults']+(J.get('outside_packet') or [])):
        if (n,i) in SKIP: continue
        if x['key']=='PR-N9-8-02' or x['key'].startswith('PR-TP-B-0'): continue
        if x['key'].startswith('PR-N9'): G[x['key']]=[c for c in NEW if c['key']==x['key']][0]; NEWG.add(x['key'])
        d=grab(x['key']); w=x['where'].lower(); num=re.findall(r'\d+',w); m=int(num[0]) if num else 0; now,new=x['now'],x['should_be']; ok=False
        def rep(L):
            for j,v in enumerate(L):
                if now and now in v:
                    if new=='DELETE': L[j]=v.replace(now,'').strip()
                    else: L[j]=v.replace(now,new)
                    if not L[j]: del L[j]
                    return True
        if w.startswith('after step'):
            if '=>' in new: ins.append((x['key'],m,new)); ok=True
        elif w.startswith('title'): ok=now==d['title']; d['title']=new if ok else d['title']
        elif w.startswith('precondition'): ok=rep(d['preconditions'])
        elif w.startswith('result'):
            if m<=len(d['expected']): ok=rep(d['expected'][m-1]['results'])
        elif w.startswith('step') and m<=len(d['steps']): L=[d['steps'][m-1]]; ok=rep(L) and bool(L); d['steps'][m-1]=L[0] if ok else d['steps'][m-1]
        elif 'ref' in w and now in d['refs']: d['refs']=d['refs'].replace(now,new); ok=True
        if ok: d['changed']=d.get('changed') or x['why']
        else: UNAPPLIED.append((n,i,x['key'],x['where'],now[:90],new[:160]))
    for k,m,new in sorted(reversed(ins),key=lambda z:-z[1]):
        s,r=[y.strip() for y in new.split('=>',1)]; G[k]['steps'].insert(m,s); G[k]['expected'].insert(m,{'step':0,'results':[y.strip() for y in r.split(' / ')]})
    for d in G.values():
        for y in d['expected']: y['results']=[q.strip() for v in y['results'] for q in v.split('\n') if q.strip()]
        for j,y in enumerate(d['expected'],1): y['step']=j
        if any(not y['results'] for y in d['expected']): UNAPPLIED.append(('empty result',d['key']))
for k in NEWG: G.pop(k)
print('checks not applied',len(UNAPPLIED)); [print('  ',u) for u in UNAPPLIED]
