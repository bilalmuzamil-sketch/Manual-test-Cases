import json,collections
C=json.load(open('text.json')); V={}
for n in range(1,11):
    for r in json.load(open(f'out/W{n}.json')):
        r['part']=f'W{n}'; V[int(r['id'])]=r
print(len(V),collections.Counter(r['verdict'] for r in V.values()),collections.Counter(r['tier'] for r in V.values()))
print(collections.Counter(r['why_exists'] for r in V.values()))
D={i for i,r in V.items() if r['verdict'] in('DUPLICATE','MERGE')}
print('drop',len(D),'fix',sum(1 for i,r in V.items() if r.get('fix')),'fix kept',sum(1 for i,r in V.items() if r.get('fix') and i not in D))
def T(i):
    t=V[i].get('target'); return int(t) if t else None
def walk(i):
    s=[i]
    while s[-1] in D:
        t=T(s[-1])
        if t in s: return s,t
        s.append(t)
    return s,None
cyc=set();chain=0
for i in D:
    s,c=walk(i)
    if c: cyc.add(frozenset(s[s.index(c):]))
    elif len(s)>2: chain+=1
print('cycles',len(cyc),collections.Counter(len(c) for c in cyc),'chains',chain)
into=collections.Counter(T(i) for i in D if T(i) not in D); print('targets',len(into),into.most_common(12))
bysec=collections.Counter(C[str(i)]['sec'] for i in D); print(sorted(bysec.items()))
if __name__=='__main__':
    for c in list(cyc)[:40]: print([ (i,V[i]['verdict'][:3],C[str(i)]['sec']-10000000,C[str(i)]['title'][:70]) for i in c])
