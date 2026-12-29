import json,glob,re,collections
W={v['id']:v['n'] for v in json.load(open('/tmp/coach/q/st/s.json'))['wo'].values()}; seen=set(); C=collections.Counter()
for f in glob.glob('/tmp/coach/q/st/api/*.json'):
    if f.endswith('_lines.json'): continue
    try: t=json.load(open(f))
    except Exception: continue
    for p in t.get('plans') or []:
        L=(p.get('proposal') or {}).get('lines') or []
        for l in L:
            for q in l.get('parts') or []:
                c=q.get('covered_by_line')
                if not c or c>len(L): continue
                o=L[c-1]; w=lambda s:{re.sub('s$','',x) for x in re.findall('[a-z]{3,}',s.lower())}
                if w(q['part_name'])&(w(o['name'])-{'replace','the','front','rear','left','right','axle','and','drive','both'}) and w(q['part_name']) - w(o['name'])<= {'assembly','set','accessory','drive','belt','engine','front','rear'}:
                    k=(q['part_name'],o['name'],l['name'])
                    if k in seen: continue
                    seen.add(k); print(W.get(p['work_order_id']),'|',l['name'][:45],'| has',q['part_name'],q['quantity'],'| from job',o['name'][:50])
