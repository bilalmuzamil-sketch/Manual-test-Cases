import json,re,html,sys,os
sys.path.insert(0,os.path.dirname(__file__))
from stlib import st_library
def txt(h):
    h=h or ''
    h=re.sub(r'<img[^>]*>','',h)
    h=re.sub(r'</(li|p)>','\n',h); h=re.sub(r'<li>','  - ',h); h=re.sub(r'<[^>]+>','',h)
    return re.sub(r'\n+','\n',html.unescape(h)).strip()
keyof,drafts=st_library()
live=json.load(open('ship-to/tms-live-2026-12-08.json'))
out=open(sys.argv[1],'w')
for c in live:
    k=keyof[c['id']]; d=drafts[k]
    out.write(f"=== {c['id']} | {k} | sec={c['section_id']} | basis={','.join(d.get('basis',[]))} | held={d.get('held')} {d.get('hold_reason','')} | refs={c.get('refs')}\nTITLE: {c['title']}\nPRE:\n{txt(c['preconditions'])}\nSTEPS:\n{txt(c['steps'])}\nEXP:\n{txt(c['expected'])}\n\n")
