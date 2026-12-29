import json,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W=json.load(open('WORK.json')); B=json.load(open('../eighth-list-2026-12-28/BASE.json')); E={c['key']:c for c in json.load(open('../eighth-list-2026-12-28/EIGHTH-LIST.json'))['cases']}
C={int(k):v for k,v in json.load(open('../size-review-2026-12-29/text.json')).items()}
O=['Gather and follow parts needs','Order work-order parts and inventory','Obtain and share the PO reference','Hold estimates and confirm actual placement','Correct preparation and resolve actual commitments','Receive actual quantities in one flow','Track delivery problems and corrections','Receive when a packing slip comes before the vendor invoice','Open Receive Parts from Waiting On Parts','What must not change','Design — how it looks','Price parts at receipt and complete missing costs','Enter vendor and carrier freight on Receive','Show work-order freight and vendor extras','Keep one vendor invoice across POs','Keep confirmed alternate part numbers searchable','Find POs and trace purchasing history','Preserve page permissions and financial visibility','Keep QuickBooks bills complete and recoverable','Keep Accounting Hub bills and credits aligned','Developer or automated checks','To be Run On Staging']
def T(d):
    return 'TITLE: '+d['title']+'\nREFS: '+d['refs']+'\nPRE:\n'+'\n'.join('- '+p for p in d['preconditions'])+'\nSTEPS AND RESULTS:\n'+'\n'.join(f"{n}. {s}\n"+'\n'.join('     => '+r for r in x['results']) for n,(s,x) in enumerate(zip(d['steps'],d['expected']),1))+'\n'+d['automation']
def block(k):
    w=W[k]; d=E.get(k) or B[k]; o=[f"######## {k} | TMS {w['tms_id']} | folder: {w['folder']} | base: {w['base']}",T(d)]
    pics=re.findall(r'alt="([^"]+)"',B.get(k,{}).get('live_preconditions_tail_html') or '')+[p.split('/')[-1] for p in (d.get('pictures') or [])]
    o.append('PICTURES ATTACHED: '+(', '.join(dict.fromkeys(pics)) or 'see text.json' ))
    for f in w['fix']: o.append(f"\n>> CORRECTION ({f['severity']}): {f['text']}\n   source: {f['source']}\n   why: {f['reason']}")
    for l in w['lines']:
        s=E.get(l['from_key']) or B[l['from_key']]; o.append(f"\n>> LINE TO TAKE OVER from {l['from_key']} (TMS {l['from']}): {l['add']}\n   why safe: {l['reason']}\n   --- the test that goes away:\n   "+T(s).replace('\n','\n   '))
    for r in w['refs']: o.append(f"\n>> REFS to add: {r['ids']} (from {r['from']})")
    return '\n'.join(o)
ks=[k for k,w in W.items() if w['fix'] or w['lines']]; ks.sort(key=lambda k:(O.index(W[k]['folder']),str(W[k]['tms_id'])))
bl={k:block(k) for k in ks}; tot=sum(map(len,bl.values())); n=9; cur=0; G={i:[] for i in range(1,n+1)}
for k in ks: G[min(n,int(cur/tot*n)+1)].append(k); cur+=len(bl[k])
P='/tmp/claude-0/s/009377708766/scratchpad/ninth/'; os.makedirs(P,exist_ok=True)
for g,l in G.items():
    json.dump(l,open(f'packets/G{g}-keys.json','w')); parts=[]; b=''
    for k in l:
        if b and len(b)+len(bl[k])>85000: parts.append(b); b=''
        b+=bl[k]+'\n\n'
    parts.append(b)
    for j,x in enumerate(parts,1): open(f'{P}G{g}-{j}.md','w').write(x)
    print(g,len(l),sum(len(bl[k]) for k in l),len(parts),sorted({W[k]['folder'] for k in l},key=O.index))
