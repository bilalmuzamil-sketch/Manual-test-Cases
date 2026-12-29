import json,glob
W={v['id']:v['n'] for v in json.load(open('/tmp/coach/q/st/s.json'))['wo'].values()}; seen=set()
import re
for f in glob.glob('/tmp/coach/q/st/api/*.json'):
    if f.endswith('_lines.json'): continue
    try: t=json.load(open(f))
    except Exception: continue
    for p in t.get('plans') or []:
        for l in (p.get('proposal') or {}).get('lines') or []:
            for q in l.get('parts') or []:
                n=q['part_name']
                if re.search(r'\b(fitment|configuration|rating|output|specification|application|style|length|size|type|material|capacity|voltage|amperage|position|location|orientation|compatib\w+|requirements?|dimensions?|verified|matching|correct)\b',n,re.I) and len(n.split())<=4:
                    k=(p['work_order_id'],l['name'],n)
                    if k in seen: continue
                    seen.add(k); print(W.get(p['work_order_id']),'|',l['name'][:45],'|',n,'|',[x['part_name'][:70] for x in l['parts'] if x is not q][:3],q.get('selected'))
