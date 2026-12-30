# every saved plan: does the last reply's "N lines, X h" match the plan? odd values?
import json,glob,re,collections
C=collections.Counter(); ex=collections.defaultdict(list); n=0
def bad(t,k,x): C[t]+=1; ex[t].append((k,str(x)[:170]))
for f in sorted(glob.glob('st/api/*.json')):
    if f.endswith('_lines.json'): continue
    k=f.split('/')[-1][:-5]
    try: P=json.load(open(f))
    except Exception: continue
    for p in P.get('plans') or []:
        for l in p['proposal']['lines'] if p.get('proposal') else []:
            if l.get('state')!='done': continue
            n+=1; e=l.get('estimate'); t=l.get('tech_time_hours')
            if e is None or e<0 or e>60: bad('hours odd',k,(l['name'],e))
            if e and t and abs(e-t)>0.01 and not l.get('hours_set_by_user_id'): bad('tech differs',k,(l['name'],e,t))
            js=sum(s['hours'] for s in l.get('job_story') or [] if s.get('hours')); 
            names=[q['part_name'].lower() for q in l['parts'] or [] if q.get('selected')]
            for a in set(names):
                if names.count(a)>1: bad('same part twice',k,(l['name'],a))
            for q in l['parts'] or []:
                if q.get('selected') and (float(q['quantity'])<=0 or float(q['quantity'])>200): bad('quantity odd',k,(q['part_name'],q['quantity'],q['unit']))
                if len(q['part_name'])<4 or re.search(r'[{}<>\[\]]|null|undefined',q['part_name']): bad('part name odd',k,q['part_name'])
            if re.search(r'[{}<>\[\]]|null|undefined',l['name']+(l.get('description') or '')): bad('text odd',k,(l['name'],l.get('description')))
            if len(l['name'])>90: bad('long name',k,l['name'])
print('lines',n,dict(C)); [print(t,v[-7:]) for t,v in ex.items()]
