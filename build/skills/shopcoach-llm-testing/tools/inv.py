import json,glob,re,collections
C=collections.Counter(); ex=collections.defaultdict(list)
def bad(t,k,x): C[t]+=1; ex[t].append((k,str(x)[:150]))
n=m=0
for f in sorted(glob.glob('st/api/*_lines.json')):
    k=f.split('/')[-1][:-11]
    try: P=json.load(open(f'st/api/{k}.json')); L=json.load(open(f))['data']['collection']
    except Exception: continue
    W={l['line_id']:l for l in L}; ids=set()
    for p in P.get('plans') or []:
        a=p.get('added') or {}; rows=a if isinstance(a,list) else (a.get('lines') or [])
        for r in rows:
            wid=r.get('work_order_line_id') or r.get('line_id') or r.get('core_line_id'); pn=r.get('line')
            l=next((x for x in p['proposal']['lines'] if x['number']==pn),None); w=W.get(wid); n+=1
            if not l or not w: bad('unmatched',k,r); continue
            m+=1
            if l['name'].strip()!=w['line_name'].strip(): bad('name',k,(l['name'],w['line_name']))
            if l.get('estimate') is not None and abs(l['estimate']*60-w['time_estimate'])>0.6: bad('estimate',k,(l['estimate'],w['time_estimate']))
            if l.get('tech_time_hours') is not None and abs(l['tech_time_hours']*60-(w['tech_time'] or 0))>0.6: bad('tech',k,(l['tech_time_hours'],w['tech_time']))
            pp=sorted((round(float(q['quantity']),2)) for q in l['parts'] or [] if q.get('selected') and not q.get('covered_by_line')); wp=sorted(round(float(q['quantity']),2) for q in w['part_requests'] if not q.get('is_core'))
            if pp!=wp: bad('parts',k,(pp,wp))
print('plans lines',n,'compared',m,dict(C)); [print(t,v[:6]) for t,v in ex.items()]
