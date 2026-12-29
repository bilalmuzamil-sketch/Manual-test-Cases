# saved lines against the plan they came from: names, hours, tech, parts
import json,glob,os,re
bad=n=0; HR=[]
for f in glob.glob('/tmp/coach/q/st/api/*_lines.json'):
    k=f[:-11]+'.json'
    if not os.path.exists(k): continue
    try: x=json.load(open(f)); t=json.load(open(k)); S=(x.get('data') or x)['collection']
    except Exception: continue
    by={str(l.get('line_id')):l for l in S}
    for p in t.get('plans') or []:
        for l in (p.get('proposal') or {}).get('lines') or []:
            o=l.get('on_work_order'); lid=str(((o or {}).get('added_from_plan') or {}).get('core_line_id') or '')
            if lid not in by: continue
            n+=1; s=by[lid]
            import decimal
            if (s.get('line_name') or s.get('description'))!=l['name'] and l['name'] not in str(s.get('line_name'))+str(s.get('description')): print('NAME',os.path.basename(k),l['name'][:60],'|',s.get('line_name'),'|',str(s.get('description'))[:60])
            HR.append((os.path.basename(k),l['name'][:30],l.get('estimate'),l.get('tech_time_hours'),s.get('time_estimate'),s.get('tech_time')))
            P=sorted((float(q['quantity']),q['part_name'].strip()) for q in l.get('parts') or [] if q.get('selected',True) and not q.get('covered_by_line')); Q=sorted((float(q.get('quantity') or 0),(q.get('description') or '').strip()) for q in (s.get('part_requests') or s.get('parts') or []))
            if P!=Q: bad+=1; print(os.path.basename(k),l['name'][:40],'PLAN',P[:6],'SAVED',Q[:6])
print(n,'saved jobs compared,',bad,'with different parts')

print(HR[:3])
h=lambda v: float(v)/60 if v is not None else None
X=[r for r in HR if r[2] is not None and True and abs(h(r[4])-float(r[2]))>0.02]; print(len(X),'estimated differ',X[:6])
X=[r for r in HR if r[3] is not None and True and abs(h(r[5])-float(r[3]))>0.02]; print(len(X),'tech differ',X[:6])
