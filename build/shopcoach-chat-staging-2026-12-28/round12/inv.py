import json,glob,re,collections
F=[f for f in glob.glob('/tmp/coach/q/st/api/*.json') if not f.endswith('_lines.json')]; H=collections.defaultdict(list); n=nl=0
W={v['id']:v['n'] for v in json.load(open('/tmp/coach/q/st/s.json'))['wo'].values()}
for f in F:
    try: t=json.load(open(f))
    except Exception: continue
    for p in t.get('plans') or []:
        n+=1; ls=(p.get('proposal') or {}).get('lines') or []; w=W.get(p['work_order_id'],'?'); by={l['number']:l for l in ls}
        for l in ls:
            if l.get('state')!='done': continue
            nl+=1; e=l.get('estimate'); tech=l.get('tech_time_hours'); rec=(l.get('labor') or {}).get('recommended') or {}; b=rec.get('basis') or ''; st=[s.get('hours') or 0 for s in l.get('job_story') or []]; ov=(rec.get('overlap') or {}).get('hours') or 0; pc=(rec.get('buffer') or {}).get('pct') or 0
            A=lambda k,*x: H[k].append((w,l['name'][:50],*x))
            hand=l.get('hours_set_by_user_id')
            if e is not None and tech is not None and abs(e-tech)>.01: A('tech!=est'+(' hand' if hand else ''),e,tech)
            m=re.search(r'steps add up to ([\d.]+) h',b)
            if m and abs(float(m[1])-sum(st))>.11: A('steps sum differs from basis',round(sum(st),2),b[:120])
            if e==0 and l.get('selected') and not hand: A('0 h ticked',b[:100])
            if ov and st and ov>=sum(st)*.8: A('overlap >=80% of steps',ov,round(sum(st),2))
            P=[q for q in l.get('parts') or [] if q.get('selected',True)]; nm=[re.sub(r'\W+',' ',q['part_name'].lower()).strip() for q in P]
            for a in range(len(nm)):
                for c in range(a+1,len(nm)):
                    x,y=set(nm[a].split()),set(nm[c].split())
                    if x==y or (len(x&y)>=2 and (x<=y or y<=x)): A('same part twice on a line',P[a]['part_name'],P[a]['quantity'],P[c]['part_name'],P[c]['quantity'])
            for q in P:
                if q['quantity']!=int(q['quantity']) and (q.get('unit') or 'each') in('each','kit','set','pair'): A('fraction of countable',q['part_name'],q['quantity'],q.get('unit'))
                if q['quantity']>=20 and (q.get('unit') or 'each') in ('each','kit','set'): A('>=20 countable',q['part_name'],q['quantity'],q.get('unit'))
                if len(q['part_name'])<4 or re.match(r'^(and|or|the|with|for|if)\b',q['part_name'],re.I) or q['part_name'].count('(')!=q['part_name'].count(')'): A('odd part name',q['part_name'])
            d=l.get('description') or ''
            if re.search(r'\b(\w{3,}) \1\b',l['name']+' | '+d,re.I): A('word twice',l['name'],d[:120])
            if re.search(r'^\W|\bundefined\b|\bnull\b|\{\{|\}\}|\s,|\(\s*\)|,,|\.\.',d): A('odd description',d[:140])
            if l.get('waits_for') and l.get('selected'): A('waiting but ticked')
        N=collections.Counter(l['name'].lower() for l in ls if l.get('state')=='done')
        for k,v in N.items():
            if v>1: H['same name twice in plan'].append((w,k))
print(n,'plans',nl,'lines')
for k,v in sorted(H.items(),key=lambda x:-len(x[1])): print('\n##',k,len(v)); [print('  ',x) for x in v[:12]]
print('\n=== exact/near same parts')
G=re.compile(r'\b(gasket|seal|o ring|ring|filter|clamp|kit|bolts?|hardware|hose|bracket|sensor|cap|screws?|nuts?|washers?|core|relay|belt|cover|lubricant|grease|fluid|clip|line|bulb|connector|pigtail|switch|cable|studs?|sealant|bearing|harness|valve|spring|adapter|retainer)\b')
for x in H['same part twice on a line']:
    a,c=re.sub(r'\W+',' ',x[2].lower()),re.sub(r'\W+',' ',x[4].lower())
    d=set(a.split())^set(c.split())
    if not G.search(' '.join(d)): print('  ',x)
