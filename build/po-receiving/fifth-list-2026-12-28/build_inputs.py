"""Live tests as readable text in 6 groups, proof that drafts = live, and the list of points with an owner group."""
import json,re,html,collections
H='fifth-list-2026-12-28/'; C='prd-comments-2026-12-28/'
L=json.load(open(H+'live-cases.json')); IDS=json.load(open('TMS-ID-MAP.json')); key={v:k for k,v in IDS.items()}
D={d['key']:d for d in json.load(open('drafts/ALL-DRAFTS-2026-12-21.json'))}
def txt(h):
    h=re.sub(r'<img[^>]*>','',h or ''); h=re.sub(r'</li>|</p>|<br\s*/?>','\n',h); h=h.replace('<li>','- ')
    return re.sub(r'\n\s*\n+','\n',html.unescape(re.sub(r'<[^>]+>','',h))).strip()
n=lambda s:re.sub(r'\s+','',s)
G={**{f'S{i}':g for i,g in {1:'1',2:'2',3:'2',4:'3',5:'3',6:'4',7:'4',8:'4',12:'4',14:'5',15:'5',16:'5',9:'3',10:'6',11:'6',13:'6',17:'5',18:'5',19:'5'}.items()}}
buck=collections.defaultdict(list); diff=[]
for i,c in L.items():
    k=key[int(i)]; d=D.get(k)
    if not d: diff.append((k,'no draft')); continue
    if n(''.join('- '+s for s in d['steps']))!=n(txt(c['steps'])): diff.append((k,'steps'))
    if n(d['title'])!=n(html.unescape(c['title'])): diff.append((k,'title'))
    if not n(txt(c['preconditions'])).startswith(n(''.join('- '+s for s in d['preconditions']))): diff.append((k,'pre'))
    e=n(''.join(f"Step {b['step']}:"+''.join('- '+x for x in b['results']) for b in d['expected']))
    if not n(txt(c['expected'])).startswith(e): diff.append((k,'expected'))
    m=re.match(r'PR-(?:S(\d+)|(INV|D|TP|A2))',k); r=re.search(r'\(S(\d+)',c['refs'] or '') 
    st='S'+(m[1] or (r[1] if r else '0'))
    g=m[2] in('D',) and 'D' or m[2]=='INV' and 'INV' or st
    buck[g].append((k,int(i),c,d))
size=lambda v:sum(len(txt(c['preconditions'])+txt(c['steps'])+txt(c['expected'])) for _,_,c,_ in v)
print({g:(len(v),size(v)//1000) for g,v in sorted(buck.items())}); print('draft differs from live',len(diff),diff[:15])
json.dump(diff,open(H+'draft-vs-live.json','w'))
GR=json.loads(open(H+'groups.json').read()) if __import__('os').path.exists(H+'groups.json') else None
if GR:
    seen=0
    for g,bs in GR.items():
        out=[]
        for b in bs:
            for k,i,c,d in sorted(buck[b],key=lambda x:x[0]):
                seen+=1; out.append(f"### {k} | {i} | {'HELD: '+str(d.get('hold_reason'))+' | ' if d.get('held') else ''}{html.unescape(c['title'])} | {c['refs']} | {d['folder_path'].split(' > ')[-1]}\nPRE\n{txt(c['preconditions'])}\nSTEPS\n{txt(c['steps'])}\nEXPECTED\n{txt(c['expected'])}\n")
        open(H+f'cases-{g}.txt','w').write('\n'.join(out)); print(g,bs,len(out),len('\n'.join(out))//1000,'KB')
    print('tests in groups',seen)
