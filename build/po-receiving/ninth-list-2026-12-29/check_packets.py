import json,os,difflib
os.chdir(os.path.dirname(os.path.abspath(__file__)))
L=json.load(open('NINTH-LIST.json')); B=json.load(open('../eighth-list-2026-12-28/BASE.json')); E={c['key']:c for c in json.load(open('../eighth-list-2026-12-28/EIGHTH-LIST.json'))['cases']}; DR=json.load(open('DROP.json'))
def T(d): return ['TITLE: '+d['title'],'REFS: '+d['refs']]+['- '+p for p in d['preconditions']]+[x for n,(s,r) in enumerate(zip(d['steps'],d['expected']),1) for x in [f'{n}. '+s]+['     => '+y for y in r['results']]]+[d['automation']]
N={c['key']:c for c in L['cases']}; A={**B,**N}; cov=L['covers']; keep=L['keep_after_all']; goes=[k for k in DR if k not in keep]
to={}
for k in goes: to.setdefault((cov.get(k) or [[DR[k].get('kept_key') or DR[k]['kept']]])[0][0],[]).append(k)
def block(k):
    c=N.get(k); o=[f"######## {k} | {'NEW TEST' if c and c['action']=='create' else 'STAYS'} | folder {c['folder'] if c else 'unchanged'} | TMS {A[k].get('tms_id')}"]; old=E.get(k) or B.get(k); new=T(A[k]); o+=new
    if old and T(old)!=new: o+=['','   what was changed (- old, + new):']+['   '+x for x in difflib.unified_diff(T(old),new,lineterm='',n=0) if not x.startswith(('---','+++','@@'))]
    if c and c.get('why'): o.append('   reason given: '+str(c['why']))
    for q in to.get(k,[]):
        o+=['',f">> TO BE REMOVED: {q} | {DR[q]['verdict']} | said to be covered in: {cov.get(q) or DR[q].get('kept_key')}"]+['   '+x for x in T(E.get(q) or B[q])]
        for kk,_ in (cov.get(q) or [])[1:]: o+=[f'   (also covered in {kk}:)']+['      '+x for x in T(A[kk])]
    return '\n'.join(o)
def nk(k): return k
ks=[k for k in A if k in to or (k in N and N[k]['action']=='update' and N[k]['src']=='ninth') or k.startswith('PR-N9')]; bl={k:block(k) for k in ks}; n=6; tot=sum(map(len,bl.values())); cur=0; G={i:[] for i in range(1,n+1)}
for k in ks: G[min(n,int(cur/tot*n)+1)].append(k); cur+=len(bl[k])
P='/tmp/claude-0/s/009377708766/scratchpad/ninth/'
for g,l in G.items():
    json.dump({'tests':l,'removed':[q for k in l for q in to.get(k,[])]},open(f'packets/K{g}-keys.json','w'),indent=1); parts=[]; b=''
    for k in l:
        if b and len(b)+len(bl[k])>85000: parts.append(b); b=''
        b+=bl[k]+'\n\n'
    parts.append(b); [open(f'{P}K{g}-{j}.md','w').write(x) for j,x in enumerate(parts,1)]; print(g,len(l),sum(len(to.get(k,[])) for k in l),len(parts),sum(map(len,parts)))
print('removed in packets',sum(map(len,to.values())),'of',len(goes),[k for k in to if k not in A])
