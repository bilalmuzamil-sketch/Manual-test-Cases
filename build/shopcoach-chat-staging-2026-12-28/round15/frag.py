import json,glob,re,collections
W={v['id']:v['n'] for v in json.load(open('/tmp/coach/q/st/s.json'))['wo'].values()}; C=collections.defaultdict(set)
for f in glob.glob('/tmp/coach/q/st/api/*.json'):
    if f.endswith('_lines.json'): continue
    try: t=json.load(open(f))
    except Exception: continue
    for p in t.get('plans') or []:
        for l in (p.get('proposal') or {}).get('lines') or []:
            P=[q for q in l.get('parts') or []]
            for a,b in zip(P,P[1:]):
                x,y=a['part_name'],b['part_name']
                wx=x.split()
                # first piece of a split keeps the same quantity, why, source as the second
                if a.get('why')==b.get('why') and a.get('why') and str(a['quantity'])==str(b['quantity']) and a.get('source')==b.get('source'):
                    C[(x[:60],y[:60])].add(W.get(p['work_order_id'],'?'))
print(len(C))
for k,v in sorted(C.items(),key=lambda z:(len(z[0][0].split()),z[0])): print(' + '.join(k),'|',sorted(v)[:3],len(v))
