import json,collections,re
C=json.load(open('text.json')); R={}
for k in range(1,5):
    for r in json.load(open(f'out/C{k}.json')): r['part']=f'C{k}'; R[int(r['id'])]=r
print(len(R),collections.Counter(r['verdict'] for r in R.values()))
D={i for i,r in R.items() if r['verdict'] in('REPEAT','LOOK')}
bad=[(i,R[i]['target']) for i in D if int(R[i]['target']) in D]; print('target also dropped',bad)
# anything a verdict leans on
lean=collections.defaultdict(set)
for i in D:
    r=R[i]; t=json.dumps({k:v for k,v in r.items() if k not in('id','target')})
    for x in re.findall(r'\b1000\d{4}\b',t):
        if int(x)!=i and int(x) in D: lean[i].add(int(x))
print('leans on a dropped one',{k:v for k,v in lean.items()})
sec=collections.Counter(C[str(i)]['sec']-10000000 for i in D); print(len(D),sorted(sec.items()))
V={}
for n in range(1,11):
    for r in json.load(open(f'out/W{n}.json')): V[int(r['id'])]=r
F={}
for k in (1,2,3):
    for r in json.load(open(f'out/F{k}.json')): F[int(r['id'])]=r
real={i for i,r in F.items() if r['verdict'].startswith('VALID')}
print('\nreal',len(real),collections.Counter((r.get('severity')) for i,r in F.items() if i in real),'in eighth',sum(bool(F[i].get('in_eighth')) for i in real))
todo={i for i in real if not F[i].get('in_eighth')}
print('todo',len(todo),collections.Counter(F[i]['severity'] for i in todo),'todo in D',len(todo&D))
un=[i for i,r in V.items() if r.get('fix') and i not in F and i not in D]; print('kept with an unchecked fix note',un)
K=set(V)-D; print('keep',len(K),collections.Counter(V[i]['tier'] for i in K)); print('why',collections.Counter(V[i]['why_exists'] for i in K).most_common())
print('LOOK targets',len({int(R[i]['target']) for i in D if R[i]['verdict']=='LOOK'}))
