import json,re,collections,math
C=json.load(open('text.json')); ids=list(C)
def tok(s): return re.findall(r'[a-z]{3,}|\$?\d[\d.,]*',s.lower())
def clean(s): return re.sub(r'AUTOMATION:.*','',s)
def vec(f):
    T={i:collections.Counter(tok(f(C[i]))) for i in ids}; df=collections.Counter(w for t in T.values() for w in t); n=len(ids); V={}
    for i,t in T.items():
        v={w:(1+math.log(c))*math.log(n/df[w]) for w,c in t.items() if df[w]<n*0.5}; z=math.sqrt(sum(x*x for x in v.values())) or 1; V[i]={w:x/z for w,x in v.items()}
    return V
def nom(s): return re.sub(r'\b[A-Z]{2}-[\w-]+( [A-Z]\w+)?','',s)
A=vec(lambda c:nom(c['title']+' '+c['title']+' '+c['steps']+' '+clean(c['exp']))); S=vec(lambda c:nom(c['pre']+' '+c['steps']))
def sims(V):
    inv=collections.defaultdict(list)
    for i,v in V.items():
        for w,x in v.items(): inv[w].append((i,x))
    out=collections.Counter()
    for w,l in inv.items():
        if len(l)>400: continue
        for a in range(len(l)):
            for b in range(a+1,len(l)): out[(l[a][0],l[b][0])]+=l[a][1]*l[b][1]
    return out
a=sims(A); s=sims(S)
P=sorted(((round(x,2),round(s.get(k,0),2),*k) for k,x in a.items() if x>=.5),reverse=True)
for t in (.5,.6,.7,.8,.9): print(t,sum(1 for p in P if p[0]>=t),len({i for p in P if p[0]>=t for i in p[2:]}))
SS=[k for k,x in s.items() if x>=.8]; print('same setup+steps>=.8',len(SS),len({i for k in SS for i in k}))
json.dump([dict(text=p[0],setup=p[1],a=p[2],b=p[3],ta=C[p[2]]['title'],tb=C[p[3]]['title']) for p in P],open('pairs.json','w'),ensure_ascii=False,indent=0)
for p in P[:45]: print(p[0],p[1],p[2],C[p[2]]['title'],'|',p[3],C[p[3]]['title'])
