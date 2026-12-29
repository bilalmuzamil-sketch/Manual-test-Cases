import json,re,html,os
O='/tmp/claude-0/s/009377708766/scratchpad/size/'; os.makedirs(O,exist_ok=True)
C=json.load(open('text.json')); P=json.load(open('pairs.json'))
G={'W1':[235],'W2':[236,237,238],'W3':[239,241,242,246,253],'W4':[240],'W5':[243,244],'W6':[245,248,249],'W7':[247],'W8':[250,251,252,257],'W9':[254,255],'W10':[256]}
def tx(s):
    s=re.sub(r'<(br|/p|/li|/div)[^>]*>','\n',s or ''); return re.sub(r'\n\s*\n+','\n',html.unescape(re.sub(r'<[^>]+>','',s))).strip()
def show(c): return f"### {c['id']} | {c['title']}\nREFS: {c['refs']}\nPRE:\n{c['pre']}\nSTEPS:\n{c['steps']}\nEXPECTED:\n{c['exp']}\n"
def wr(w,name,items):
    n=1;buf='';fs=[]
    for t in items+[None]:
        if t is None or len(buf)+len(t)>70000:
            f=f'{O}{w}-{name}{n}.md'; open(f,'w').write(buf); fs.append(f); n+=1; buf=''
        if t: buf+=t+'\n'
    return fs
names=json.load(open('/tmp/claude-0/s/009377708766/scratchpad/tree.json'))
for w,secs in G.items():
    cs=sorted((c for c in C.values() if c['sec']-10000000 in secs),key=lambda c:(c['sec'],c['title']))
    fs=wr(w,'cases',[show(c) for c in cs]); own={str(c['id']) for c in cs}
    pr=[p for p in P if (p['a'] in own or p['b'] in own) and p['text']>=.55]
    oth={x for p in pr for x in(p['a'],p['b'])}-own
    lines='PAIRS (text similarity | setup similarity)\n'+'\n'.join(f"{p['text']} | {p['setup']} | {p['a']} {p['ta']} <> {p['b']} {p['tb']}" for p in pr)+'\n\nTITLES OF EVERY OTHER TEST IN THE SUITE ARE IN all-titles.txt\n'
    pf=wr(w,'pairs',[lines]+[show(C[i]) for i in sorted(oth)])
    print(w,len(cs),len(pr),len(oth),len(fs),len(pf)); json.dump(sorted(own),open(f'{O}{w}-ids.json','w'))
open(O+'all-titles.txt','w').write('\n'.join(f"{c['id']} | {c['sec']} | {c['title']}" for c in sorted(C.values(),key=lambda c:(c['sec'],c['title']))))
E8=json.load(open('../eighth-list-2026-12-28/EIGHTH-LIST.json'))['cases']; print(len(E8),str(E8[0] if isinstance(E8,list) else list(E8.items())[0])[:900])
E8=json.load(open('../eighth-list-2026-12-28/EIGHTH-LIST.json'))['cases']
def j(x): return '\n'.join(map(str,x)) if isinstance(x,list) else str(x)
f=wr('W11','drafts',[f"### {c['key']} | {c['action']} {c.get('tms_id') or ''} | {c.get('folder_path')} | {c['title']}\nREFS: {c.get('refs')}\nPRE:\n{tx(j(c.get('preconditions')))}\nSTEPS:\n{tx(j(c.get('steps')))}\nEXPECTED:\n{tx(j(c.get('expected')))}\n" for c in E8]); print('W11',len(E8),len(f))
