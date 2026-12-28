"""Every point to check, with one owner group: the 62 items and section F of the PRD comment of 27 Dec, and every new or reworded page answer."""
import json,re
H='fifth-list-2026-12-28/'; C='prd-comments-2026-12-28/'
own={}; 
for g,b in json.load(open(H+'groups.json')).items():
    for x in b: own[x]=g
D={d['key']:d for d in json.load(open('drafts/ALL-DRAFTS-2026-12-21.json'))}
P=[]; b=open(C+'COMMENT-1105199142-2026-12-27.md').read()
cur=re.split(r'(?m)^(?=\d{1,2}\. \*\*)',b)
def st(s,d='S1'):
    m=re.search(r'\bS(\d+)-[RNE]\d+',s); return 'S'+m[1] if m else d
FIX={10:'S15',13:'S5',34:'S16',43:'S7',52:'S9'}
for s in cur[1:]:
    n=int(s.split('.')[0]); body=re.split(r'(?m)^\*\*[A-F]\. ',s)[0].strip()
    if n==58:
        for j,x in enumerate(re.findall(r'(?m)^\* (.+)$',s.split('**E. Milan')[0]),1): P.append(dict(id=f'C58.{j}',owner=own[re.search(r'\(S\d+',x) and st(x) or {15:'S1',16:'S6'}.get(j,'S1')],text=x))
    else: P.append(dict(id=f'C{n}',owner=own[FIX.get(n) and FIX[n] or st(s)],text=body))
for j,x in enumerate(re.findall(r'(?m)^\* (.+)$',b.split('**F. For the Open API')[1]),1): P.append(dict(id=f'CF.{j}',owner='5',text=x))
held={}
for d in D.values():
    for q in re.findall(r'question (?:page )?(\d+)|questions? ([\d, and]+)',str(d.get('hold_reason')) if d.get('held') else ''):
        for y in re.findall(r'\d+',' '.join(q)): held.setdefault(y,[]).append(d['key'])
for a in json.load(open(C+'ANSWERS-NOW.json')):
    if a['status']=='SAME': continue
    pid=('Q' if a['page']=='question page' else 'R')+a['no']
    h=[k for k in held.get(a['no'],[])] if pid[0]=='Q' else []
    o='6' if h and all(k.startswith('PR-D') for k in h) else own[st(json.dumps(a.get('question') or '')+a['note'],'S1')]
    P.append(dict(id=pid,owner=o,status=a['status'],title=a['title'],holds=h))
json.dump(P,open(H+'POINTS.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
print(len(P),Counter(p['owner'] for p in P)); print('held covered',sorted({k for p in P for k in p.get('holds',[])}).__len__(), sum(1 for d in D.values() if d.get('held')))
print([ (d['key'],d['hold_reason']) for d in D.values() if d.get('held') and not any(d['key'] in p.get('holds',[]) for p in P)][:40])
