# make_cases.py — turn run 70's section texts (../run70/sections/*.txt, read live from TMS by fetch_run70.py) into cases/<section>.json for engine.ts. Usage: python3 make_cases.py
import re,glob,json,os,html
H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(f'{H}/cases',exist_ok=True); tot=0
def bullets(t):
    out=[]
    for l in t.split('\n'):
        l=l.strip()
        if not l or l.startswith('[img]') or re.match(r'^[\w.\-]+\.(png|jpg|pdf)$',l) or l=='Attached pictures': continue
        out.append(html.unescape(re.sub(r'^- ','',l)))
    return out
for f in sorted(glob.glob(f'{H}/../run70/sections/*.txt')):
    cs=[]
    for b in open(f).read().split('### item ')[1:]:
        head,body=b.split('\n',1); item,case,title=re.match(r'(\d+) · case (\d+) · (.*)',head).groups()
        pre,rest=body.split('\nSTEPS:',1); steps,exp=rest.split('\nEXPECTED:',1); e={}; cur=None
        for l in bullets(exp):
            m=re.match(r'^Steps? (\d+)(?: (?:and|to|-) (\d+))?:?$',l)
            if m: cur=m.group(1); e[cur]=[]; continue
            if re.match(r'^(Decision \d|Last checked|Partly checked|Not yet checked|AUTOMATION|Source|Based on|Not checked)',l): cur=None
            if cur: e[cur].append(l)
        cs.append(dict(id=case,item=item,title=title,pre=bullets(pre.replace('PRE:','',1)),steps=bullets(steps),exp=e))
    n=os.path.basename(f)[:2]; json.dump(cs,open(f'{H}/cases/{n}.json','w'),indent=1,ensure_ascii=False); tot+=len(cs); print(n,len(cs))
print(tot)
