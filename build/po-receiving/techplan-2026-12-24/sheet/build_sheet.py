"""Rows for the differences sheet (Skill 23) from rows.py + the write result. Writes CSV per tab and a requests file."""
import json,csv,collections
H='/home/user/Manual-test-Cases/build/po-receiving/'; S=H+'techplan-2026-12-24/sheet/'
exec(open(S+'rows.py').read())
IDS={k:v for k,v in json.load(open(H+'tms-2026-12-21/write-result-2026-12-21.json'))['cases'].items()}
D={d['key']:d for d in json.load(open(H+'drafts/ALL-DRAFTS-2026-12-21.json'))}
WL={c['key'] for c in json.load(open(H+'tms-2026-12-24/NEXT-WRITE-LIST.json'))['cases']}
st=json.load(open(H+'tms-2026-12-24/write-all-state-2026-12-24.json'))
def tid(k): return int(st['created'].get(k) or D[k].get('tms_id') or IDS[k])
def tests(keys):
    g=collections.OrderedDict((x,[]) for x in ('Changed','New','On hold','Already right, no change'))
    for k in keys.split():
        n=str(tid(k)); held=D[k]['held']
        a='New' if k in st['created'] else 'Changed' if k in WL else 'Already right, no change'
        g[a].append(n+(' (on hold)' if held else ''))
    return '. '.join('%s: %s'%(x,', '.join(v)) for x,v in g.items() if v)+'.' if keys.split() else 'None. The cases already follow the settled behaviour.'
GN={'B':"B. Ammar's answer changed what the PRD describes",'C':'C. The answers or the tech plan covered a detail the PRD did not mention yet','D':'D. Same meaning in both, or our own test case needed correcting','E':'E. Waiting on the PO'}
F=[];T=[]
for n,r in enumerate(R,1):
    g,topic,ex,prd,plan,settled,op,on,keys,prot,risk,kind=r
    T.append([GN[g],n,topic,ex,prd,plan,settled,op,on]); F.append([n,topic,plan,prd,settled,tests(keys) if keys or g!='E' else 'None yet. The cases change if Ammar answers differently.',prot,risk,kind])
by=collections.defaultdict(list)
for i,r in enumerate(R,1): by[r[0]].append(i)
rk=collections.defaultdict(list)
for i,r in enumerate(R,1): rk[r[10]].append(i)
json.dump({'T':T,'F':F,'by':by,'rk':rk,'new':len(st['created']),'n':len(R)},open(S+'out.json','w'),indent=1,ensure_ascii=False)
csv.writer(open(S+'settled.csv','w')).writerows(T); csv.writer(open(S+'findings.csv','w')).writerows(F)
print({k:len(v) for k,v in by.items()},{k:len(v) for k,v in rk.items()},len(st['created']))
