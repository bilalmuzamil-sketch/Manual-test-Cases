"""Compact text of every live case (from live-cases.json) with its draft key, split into 4 groups; plus title lists."""
import json,re,html,collections
L=json.load(open('techplan-2026-12-24/live-cases.json')); D=json.load(open('drafts/ALL-DRAFTS-2026-12-21.json'))
byid={int(x['tms_id']):x for x in D if x.get('tms_id')}
# key map from tms write states
import glob
keymap={}
for f in glob.glob('tms-2026-12-2*/**/*state*.json',recursive=True):
    try: s=json.load(open(f))
    except Exception: continue
    def w(o):
        if isinstance(o,dict):
            for k,v in o.items():
                if isinstance(k,str) and k.startswith('PR-') and isinstance(v,int): keymap[v]=k
                elif isinstance(k,str) and k.startswith('PR-') and isinstance(v,dict):
                    for kk in('id','case_id','tms_id'): 
                        if isinstance(v.get(kk),int): keymap[v[kk]]=k
                w(v)
        elif isinstance(o,list): [w(x) for x in o]
    w(s)
for i,x in byid.items(): keymap[i]=x['key']
dk={x['key']:x for x in D}
def txt(h):
    h=re.sub(r'<img[^>]*>','[picture]',h or ''); h=re.sub(r'</li>|</p>|<br\s*/?>','\n',h); h=re.sub(r'<li>','- ',h)
    h=html.unescape(re.sub(r'<[^>]+>','',h)); return re.sub(r'\n\s*\n+','\n',h).strip()
rows=[];miss=[]
for i,c in L.items():
    i=int(i); k=keymap.get(i); 
    if not k: miss.append((i,c['title']))
    d=dk.get(k,{}) 
    rows.append(dict(id=i,key=k,title=html.unescape(c['title']),refs=c.get('refs'),pre=txt(c['preconditions']),steps=txt(c['steps']),exp=txt(c['expected']),held=bool(d.get('held')),basis=d.get('basis',[]),section=c['section_id'],worker=d.get('_worker'),updated_by=c['updated_by'],created_by=c['created_by'],version=c['version_no']))
print(len(rows),'unmapped',miss[:10],len(miss)); print(collections.Counter(r['updated_by'] for r in rows),collections.Counter(r['created_by'] for r in rows))
json.dump(rows,open('techplan-2026-12-24/live-compact.json','w'),ensure_ascii=False,indent=0)
def st(k):
    m=re.match(r'PR-(S(\d+)|INV|D)',k or ''); return m.group(1) if m else '?'
print(collections.Counter(st(r['key']) for r in rows))
