import json,collections
from combine import C,V,T
sec=lambda i:C[str(i)]['sec']-10000000
D={i for i,r in V.items() if r['verdict'] in('DUPLICATE','MERGE')}
keepdesign=[]
# Rule 126: the look stays in the design folder: a design MERGE into a test outside it is not proposed
def cyc(i):
    t=T(i); return t in D and T(t)==i
for i in sorted(D):
    if i in D and cyc(i):
        t=T(i); rank=lambda x:{255:0,254:9,250:8}.get(sec(x),1)
        D.discard(min((i,t),key=rank))
for i in sorted(D):
    if sec(i)==255 and V[i]['verdict']=='MERGE' and sec(T(i))!=255: D.discard(i); keepdesign.append(i)
F={}
for i in D:
    s=[i]
    while s[-1] in D:
        n=T(s[-1]); assert n not in s,s; s.append(n)
    F[i]=s
print('proposed',len(D),collections.Counter(V[i]['verdict'] for i in D),'design left',len(keepdesign),'chains',sum(len(s)>2 for s in F.values()))
json.dump({str(i):dict(path=s,verdict=V[i]['verdict'],how=V[i].get('how'),proof=V[i].get('proof')) for i,s in F.items()},open('proposed.json','w'),indent=0)
O='/tmp/claude-0/s/009377708766/scratchpad/size/'
def show(c): return f"### {c['id']} | {c['title']}\nREFS: {c['refs']}\nPRE:\n{c['pre']}\nSTEPS:\n{c['steps']}\nEXPECTED:\n{c['exp']}\n"
P=sorted(D,key=lambda i:(sec(F[i][-1]),F[i][-1]))
n=4;ch=[P[k*len(P)//n:(k+1)*len(P)//n] for k in range(n)]
for k,l in enumerate(ch,1):
    buf='';fn=1;seen=set();fs=[]
    for i in l:
        t=F[i][-1]; r=V[i]
        b=f"=== PAIR: drop {i}, keep {t} ({r['verdict']}{', via '+str(F[i][1:-1]) if len(F[i])>2 else ''})\nREVIEWER HOW: {r.get('how')}\nREVIEWER PROOF: {r.get('proof')}\n--- TEST TO DROP\n{show(C[str(i)])}"+(f"--- KEPT TEST\n{show(C[str(t)])}" if t not in seen else f'--- KEPT TEST {t}: printed above\n')
        seen.add(t)
        if len(buf)+len(b)>70000: open(f'{O}C{k}-{fn}.md','w').write(buf); fs.append(fn); fn+=1; buf=''
        buf+=b
    open(f'{O}C{k}-{fn}.md','w').write(buf); json.dump(l,open(f'{O}C{k}-ids.json','w')); print('C',k,len(l),fn)
X=sorted((i for i,r in V.items() if r.get('fix') and i not in D),key=lambda i:(sec(i),i)); print('fixes',len(X))
E8={c.get('tms_id') for c in json.load(open('../eighth-list-2026-12-28/EIGHTH-LIST.json'))['cases'] if c.get('tms_id')}
n=3
for k in range(n):
    l=X[k*len(X)//n:(k+1)*len(X)//n]; buf='';fn=1
    for i in l:
        b=f"=== FIX NOTE for {i} ({V[i]['verdict']}){' [this test also has a new text in the eighth list]' if i in E8 else ''}\n{V[i]['fix']}\n--- TEST\n{show(C[str(i)])}"
        if len(buf)+len(b)>70000: open(f'{O}F{k+1}-{fn}.md','w').write(buf); fn+=1; buf=''
        buf+=b
    open(f'{O}F{k+1}-{fn}.md','w').write(buf); json.dump(l,open(f'{O}F{k+1}-ids.json','w')); print('F',k+1,len(l),fn)
print('fix also in 8th',len(set(X)&E8), 'E8 updates',len(E8))
