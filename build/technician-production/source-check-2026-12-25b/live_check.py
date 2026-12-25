"""Read-only: every live case of the suite equals authoring/FINAL-DRAFTS.json, and who edited it last."""
import sys,json,os,re,html
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__));P=os.path.dirname(H);sys.path[:0]=[P+'/../testing-tools',P+'/authoring']
from tms_client import TMS
st=json.load(open(P+'/tms-2026-12-14/state.json'));D={d['key']:d for d in json.load(open(P+'/authoring/FINAL-DRAFTS.json'))}
def plain(h): return re.sub(r'\s+','',html.unescape(re.sub(r'<[^>]+>',' ',h or '')))
def one(kv):
    k,c=kv; t=TMS()
    try: g=t.case(c)
    except Exception as e: return k,c,'ERR '+str(e)[:80],None,None
    g=g.get('data',g); return k,c,g,None,None
with ThreadPoolExecutor(8) as ex: R=list(ex.map(one,st['cases'].items()))
json.dump({k:g for k,c,g,_,_ in R},open(H+'/live-cases.json','w'),ensure_ascii=False)
E=[(k,c,g) for k,c,g,_,_ in R if isinstance(g,str)]; print('cases',len(R),'errors',E[:6])
from collections import Counter
ok=[(k,c,g) for k,c,g,_,_ in R if not isinstance(g,str)]
print('last editor',Counter(g.get('updated_by') for _,_,g in ok)); print('keys',list(ok[0][2])[:40])
bad=[]
for k,c,g in ok:
    d=D.get(k)
    if not d: bad.append((k,'not in drafts')); continue
    blob=plain(json.dumps([v for v in g.values() if isinstance(v,(str,list,dict))],ensure_ascii=False).replace('\\"','"').replace('\\n',' '))
    miss=[x for x in [d['title']]+d['preconditions']+d['steps']+[r for e in d['expected'] for r in e['results']] if plain(html.escape(x,quote=False)) not in blob and plain(x) not in blob]
    if miss: bad.append((k,c,len(miss),miss[0][:120]))
print('different',len(bad)); [print(b) for b in bad[:12]]
