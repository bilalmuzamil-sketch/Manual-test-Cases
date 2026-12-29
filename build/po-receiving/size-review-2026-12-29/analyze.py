import json,re,html,collections,os
D='size-review-2026-12-29/'
L=json.load(open(D+'live.json'))
def tx(s):
    s=re.sub(r'<(br|/p|/li|/div)[^>]*>','\n',s or ''); return re.sub(r'\n\s*\n+','\n',html.unescape(re.sub(r'<[^>]+>','',s))).strip()
m=json.load(open('TMS-ID-MAP.json')); print(type(m),list(m.items())[:2] if isinstance(m,dict) else m[:2])
one=next(iter(L.values())); print({k:str(v)[:160] for k,v in one.items()})
C={}
for i,c in L.items():
    st=c.get('steps_separated') or []
    steps=tx(c.get('steps')) or '\n'.join(tx(x.get('content') or x.get('step') or '')+' => '+tx(x.get('expected') or '') for x in st)
    C[i]=dict(id=int(i),sec=c['section_id'],title=c['title'],pre=tx(c.get('preconditions')),steps=steps,exp=tx(c.get('expected')),refs=c.get('refs') or '',cb=c.get('created_by'),ub=c.get('updated_by'),pr=c.get('priority'))
json.dump(C,open(D+'text.json','w'),ensure_ascii=False,indent=0)
print('chars',sum(len(c['pre'])+len(c['steps'])+len(c['exp'])+len(c['title']) for c in C.values()))
R=collections.defaultdict(list)
for c in C.values():
    for r in set(re.findall(r'S\d+-[A-Z]+\d+[a-z]?',str(c['refs']))): R[r].append(c['id'])
print('ids cited',len(R)); cnt=collections.Counter(len(v) for v in R.values()); print(sorted(cnt.items()))
print(sorted(((len(v),k) for k,v in R.items()),reverse=True)[:25])
print('no req ref',sum(1 for c in C.values() if not re.search(r'S\d+-[A-Z]+\d',str(c['refs']))))
print('nsteps',sorted(collections.Counter(len(re.findall(r'(?m)^\s*\d+[.)]',c['steps'])) for c in C.values()).items()))
print('cb',collections.Counter(c['cb'] for c in C.values()),'ub',collections.Counter(c['ub'] for c in C.values()),'prio',collections.Counter(c['pr'] for c in C.values()))
t=collections.Counter(c['title'].lower() for c in C.values()); print('same title',[k for k,v in t.items() if v>1])
